"""Retry failed Ghidra function exports in MCC-Decomp using extended timeouts & payload caps.

Supports:
- `--mode intact`: opens existing saved Ghidra `.gpr` projects via `-process <exe> -noanalysis -readOnly`
  so saved databases are never mutated or locked.
- `--mode empty-seeded`: imports the matching EXE from Steam into a disposable temp Ghidra project
  with `-noanalysis` and seeds only the failed entry points (`seed` mode).
- `--mode trace-high-value`: targets key editing-kit functions (cache builders, Faux GI, Granny, tag
  serialization) with extended timeout and writes full TraceMcc-format reports to `<KIT>/Information/traces/`.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


HIGH_VALUE_TARGETS = {
    ("HCEEK", "sapien"): ["00505690", "00625770"],
    ("HCEEK", "tool"): ["0064c690"],
    ("H2EK", "tool"): ["006c0f20"],
    ("H3EK", "tool"): ["1408cfe20"],
    ("H3EK", "tool_fast"): ["1408c2110", "1408ef840", "140a88e60", "140b3a830"],
    ("H3EK", "halo3_tag_test"): ["1405a4fa0"],
    ("H3EK", "halo3_tag_play"): ["140599bf0"],
    ("H3ODSTEK", "tool"): ["14092a720"],
    ("H3ODSTEK", "tool_fast"): ["14091c940"],
    ("H3ODSTEK", "atlas_tag_test"): ["140603bc0"],
    ("H3ODSTEK", "atlas_tag_play"): ["1405f4760"],
    ("HREK", "reach_tag_test"): ["140600400"],
    ("H4EK", "halo4_tag_test"): ["14029a6f0"],
    ("H4EK", "sapien"): ["1407856b0"],
    ("H4EK", "tool"): ["14011c950", "1403d6bd0", "140939a00"],
    ("H4EK", "tool_fast"): ["1403423c0", "14074e700"],
    ("H2AMPEK", "halo2a_tag_test"): ["140295eb0"],
    ("H2AMPEK", "sapien"): ["1407840e0"],
    ("H2AMPEK", "tool"): ["14011c8e0", "1403d8980", "140966dc0"],
    ("H2AMPEK", "tool_fast"): ["140342b30", "14046f770", "1407566a4"],
}


def norm_addr(hex_str: str) -> str:
    s = hex_str.strip().lower()
    if s.startswith("0x"):
        s = s[2:]
    return s.lstrip("0") or "0"


def count_failed(functions_tsv: Path) -> int:
    if not functions_tsv.is_file():
        return 0
    cnt = 0
    with functions_tsv.open("r", encoding="utf-8", errors="replace") as f:
        f.readline()
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) >= 4 and parts[3].strip().lower() == "failed":
                cnt += 1
    return cnt


def project_has_db(project_dir: Path, stem: str) -> bool:
    rep = project_dir / f"{stem}.rep"
    idata = rep / "idata"
    if not idata.is_dir():
        return False
    return any(idata.rglob("*.gbf"))


def load_vm_args(ghidra_dir: Path) -> list[str]:
    vm = []
    props = ghidra_dir / "support" / "launch.properties"
    if props.is_file():
        for line in props.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith(("VMARGS=", "VMARGS_WINDOWS=")):
                val = line.split("=", 1)[1].strip()
                if val:
                    vm.append(val)
    return vm


def clear_stale_locks(project_dir: Path, stem: str) -> None:
    for ext in (".lock", ".lock~"):
        p = project_dir / f"{stem}{ext}"
        if p.is_file():
            try:
                p.unlink()
            except OSError:
                pass


def append_unique_c_functions(existing_c: Path, new_c: Path, program_name: str) -> int:
    if not new_c.is_file():
        return 0
    new_text = new_c.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"(?=^/\* [0-9a-fA-F]+ )", new_text, flags=re.MULTILINE)
    parsed_blocks: list[tuple[str, str]] = []
    for blk in blocks:
        m = re.match(r"^/\* ([0-9a-fA-F]+) [^\n]*\*/\s*\n", blk)
        if m:
            parsed_blocks.append((norm_addr(m.group(1)), blk))
    if not parsed_blocks:
        return 0

    already: set[str] = set()
    if existing_c.is_file():
        ex_text = existing_c.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"^/\* ([0-9a-fA-F]+) ", ex_text, flags=re.MULTILINE):
            already.add(norm_addr(m.group(1)))
    else:
        existing_c.write_text(
            f"/* Extended-timeout recovered pseudocode for {program_name}. */\n",
            encoding="utf-8",
        )

    added = 0
    with existing_c.open("a", encoding="utf-8") as out:
        for k, blk in parsed_blocks:
            if k in already:
                continue
            already.add(k)
            out.write("\n" + blk.rstrip() + "\n")
            added += 1
    return added


def merge_retry_output(root: Path, kit: str, stem: str, installed_name: str, scratch_out: Path) -> tuple[int, int, int]:
    retry_tsv = scratch_out / "retry-results.tsv"
    if not retry_tsv.is_file():
        return 0, 0, 0

    decomp_dir = root / kit / "Decompiler" / stem
    functions_tsv = decomp_dir / "functions.tsv"
    pseudo_dir = decomp_dir / "pseudocode"
    pseudo_dir.mkdir(parents=True, exist_ok=True)
    recovered_c = pseudo_dir / "functions-recovered.c"

    recovered_map: dict[str, tuple[str, str, str]] = {}
    attempted = 0
    recovered_count = 0
    still_failed = 0
    with retry_tsv.open("r", encoding="utf-8", errors="replace") as f:
        f.readline()
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) < 5:
                continue
            attempted += 1
            k = norm_addr(parts[0])
            st = parts[3].strip().lower()
            detail = parts[4].strip()
            file_col = parts[6].strip() if len(parts) > 6 else ""
            if st == "exported":
                recovered_count += 1
                recovered_map[k] = ("exported", detail, file_col or "pseudocode/functions-recovered.c")
            else:
                still_failed += 1

    if recovered_map:
        append_unique_c_functions(recovered_c, scratch_out / "pseudocode" / "functions-recovered.c", installed_name)
        lines = functions_tsv.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True)
        out_lines = [lines[0]]
        total_fns = 0
        total_exported = 0
        total_failed = 0
        for line in lines[1:]:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) >= 4:
                total_fns += 1
                k = norm_addr(parts[0])
                if parts[3].strip().lower() == "failed" and k in recovered_map:
                    st, detail, fcol = recovered_map[k]
                    parts = [parts[0], parts[1], fcol, st, detail]
                if parts[3].strip().lower() == "exported":
                    total_exported += 1
                else:
                    total_failed += 1
                out_lines.append("\t".join(parts) + "\n")
            else:
                out_lines.append(line)
        functions_tsv.write_text("".join(out_lines), encoding="utf-8")
        summary_tsv = decomp_dir / "export-summary.tsv"
        summary_tsv.write_text(
            f"functions\texported\tfailed\n{total_fns}\t{total_exported}\t{total_failed}\n",
            encoding="utf-8",
        )

    src_traces = scratch_out / "traces"
    if src_traces.is_dir():
        dst_traces = root / kit / "Information" / "traces"
        dst_traces.mkdir(parents=True, exist_ok=True)
        for tf in src_traces.glob("*.txt"):
            shutil.copyfile(tf, dst_traces / f"{stem}-{tf.name}")

    return attempted, recovered_count, still_failed


def run_single(task: dict, args: argparse.Namespace) -> tuple[str, str, int, int, int, int]:
    kit = task["kit"]
    stem = task["stem"]
    installed_name = task["installed_name"]
    use_seeded = task["seeded"]
    functions_tsv = args.root / kit / "Decompiler" / stem / "functions.tsv"

    runtime_dir = args.work / "retry-runtime" / kit / stem
    log_dir = args.work / "retry-logs" / kit
    runtime_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / f"{stem}.log"

    scratch_out = Path(tempfile.mkdtemp(prefix=f"mcc-out-{kit}-{stem}-"))
    scratch_proj: Path | None = None
    try:
        trace_csv = task.get("trace_csv") or "NONE"
        only_csv = task.get("only_csv") or "ALL"
        vm_args = load_vm_args(args.ghidra)
        script_dir = Path(__file__).resolve().parent

        if use_seeded:
            exe_path = args.steam / kit / installed_name
            if not exe_path.is_file():
                return kit, installed_name, 1, 0, 0, 0
            scratch_proj = Path(tempfile.mkdtemp(prefix=f"mcc-gpr-{kit}-{stem}-"))
            proj_args = [
                str(scratch_proj),
                stem,
                "-import",
                str(exe_path),
                "-noanalysis",
            ]
            seed_flag = "seed"
        else:
            proj_dir = args.work / "projects" / kit
            clear_stale_locks(proj_dir, stem)
            proj_args = [
                str(proj_dir),
                stem,
                "-process",
                installed_name,
                "-noanalysis",
                "-readOnly",
            ]
            seed_flag = "noseed"

        cmd = [
            str(args.java),
            *vm_args,
            f"-Xmx{args.heap}",
            f"-XX:ActiveProcessorCount={args.cpus}",
            f"-Dapplication.settingsdir={runtime_dir}",
            f"-Dapplication.cachedir={runtime_dir}",
            f"-Dapplication.tempdir={runtime_dir}",
            "-cp",
            str(args.ghidra / "Ghidra/Framework/Utility/lib/Utility.jar"),
            "ghidra.Ghidra",
            "ghidra.app.util.headless.AnalyzeHeadless",
            *proj_args,
            "-max-cpu",
            str(args.cpus),
            "-scriptPath",
            str(script_dir),
            "-postScript",
            "RetryFailedMcc.java",
            str(functions_tsv),
            str(scratch_out),
            str(args.timeout),
            str(args.max_payload_mb),
            seed_flag,
            trace_csv,
            only_csv,
        ]
        env = os.environ.copy()
        env["APPDATA"] = env["LOCALAPPDATA"] = str(runtime_dir)

        print(f"START {kit}/{installed_name} ({'seeded' if use_seeded else 'intact'})", flush=True)
        with log_path.open("w", encoding="utf-8") as lf:
            res = subprocess.run(cmd, env=env, stdout=lf, stderr=subprocess.STDOUT, check=False)

        attempted, rec, fail = merge_retry_output(args.root, kit, stem, installed_name, scratch_out)
        print(
            f"DONE {kit}/{installed_name}: exit={res.returncode} attempted={attempted} recovered={rec} failed={fail}",
            flush=True,
        )
        return kit, installed_name, res.returncode, attempted, rec, fail
    finally:
        shutil.rmtree(scratch_out, ignore_errors=True)
        if scratch_proj is not None:
            shutil.rmtree(scratch_proj, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--steam", type=Path, default=Path(r"C:\Program Files (x86)\Steam\steamapps\common"))
    parser.add_argument("--ghidra", type=Path, default=Path(r"C:\tools\ghidra_12.1.4_PUBLIC"))
    parser.add_argument("--java", type=Path, default=Path(r"C:\tools\jdk-21\bin\java.exe"))
    parser.add_argument("--mode", choices=("intact", "empty-seeded", "trace-high-value", "all"), default="intact")
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--max-payload-mb", type=int, default=256)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cpus", type=int, default=3)
    parser.add_argument("--heap", default="4G")
    parser.add_argument("--only", action="append", metavar="KIT/STEM")
    args = parser.parse_args()

    args.root = args.root.resolve()
    args.work = args.work.resolve()

    with (args.root / "inventory.csv").open("r", encoding="utf-8", newline="") as f:
        inv = list(csv.DictReader(f))

    only_set = set(args.only or [])
    tasks: list[dict] = []
    for row in inv:
        if row["clr"] == "True":
            continue
        kit = row["kit"]
        installed_name = row["installed_name"]
        stem = Path(installed_name).stem
        if only_set and f"{kit}/{stem}" not in only_set:
            continue
        funcs_tsv = args.root / kit / "Decompiler" / stem / "functions.tsv"
        failed_n = count_failed(funcs_tsv)
        if failed_n == 0:
            continue
        has_db = project_has_db(args.work / "projects" / kit, stem)

        if args.mode == "intact" and not has_db:
            continue
        if args.mode == "empty-seeded" and has_db:
            continue
        if args.mode == "trace-high-value":
            targets = HIGH_VALUE_TARGETS.get((kit, stem))
            if not targets:
                continue
            tasks.append({
                "kit": kit,
                "stem": stem,
                "installed_name": installed_name,
                "seeded": not has_db,
                "trace_csv": ",".join(targets),
                "only_csv": ",".join(targets),
            })
            continue

        hv = HIGH_VALUE_TARGETS.get((kit, stem))
        tasks.append({
            "kit": kit,
            "stem": stem,
            "installed_name": installed_name,
            "seeded": not has_db,
            "trace_csv": ",".join(hv) if hv else "NONE",
            "only_csv": "ALL",
        })

    print(f"Queued {len(tasks)} executable tasks (mode={args.mode}, timeout={args.timeout}s, workers={args.workers})", flush=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = [job.result() for job in [pool.submit(run_single, t, args) for t in tasks]]

    tot_att = sum(r[3] for r in results)
    tot_rec = sum(r[4] for r in results)
    tot_fail = sum(r[5] for r in results)
    print(f"SUMMARY attempted={tot_att} recovered={tot_rec} still_failed={tot_fail}", flush=True)
    return 0 if all(r[2] == 0 for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
