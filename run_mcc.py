"""Inventory installed MCC tools and produce one Ghidra project per executable."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile


TOOLSETS = {
    "HCEEK": "guerilla halo_tag_test sapien tool",
    "H2EK": "guerilla halo2_tag_test sapien tool tool_fast",
    "H3EK": "tool tool_fast halo3_tag_test halo3_tag_play guerilla guerilla_play sapien sapien_play",
    "H3ODSTEK": "atlas_tag_play atlas_tag_test guerilla guerilla_play sapien sapien_play tool tool_fast",
    "HREK": "Foundation MegaloEdit reach_tag_play reach_tag_test sapien sapien_play tool tool_fast",
    "H4EK": "Foundation MegaloEdit halo4_tag_play halo4_tag_test sapien sapien_play tool tool_fast",
    "H2AMPEK": "Foundation MegaloEdit halo2a_tag_play halo2a_tag_test sapien sapien_play tool tool_fast",
}
ALIASES = {
    ("H2AMPEK", "tool_fast"): "toolfast.exe",
    ("H3EK", "sapien_play"): "spaien_play.exe",
    ("H3ODSTEK", "guerilla_play"): "guerilla.play.exe",
}
PRIORITY = [
    ("H2AMPEK", "Foundation"), ("H4EK", "MegaloEdit"), ("HREK", "Foundation"),
    ("H2EK", "tool"), ("H3EK", "tool"), ("H3EK", "tool_fast"),
    ("HCEEK", "halo_tag_test"), ("H3EK", "halo3_tag_test"), ("H3EK", "halo3_tag_play"),
    ("H3ODSTEK", "atlas_tag_test"), ("H3ODSTEK", "atlas_tag_play"),
    ("H2AMPEK", "halo2a_tag_test"), ("H2AMPEK", "halo2a_tag_play"),
    ("H4EK", "halo4_tag_test"), ("H4EK", "halo4_tag_play"),
    ("HREK", "reach_tag_test"), ("HREK", "reach_tag_play"),
]


def pe_info(data):
    offset = struct.unpack_from("<I", data, 0x3C)[0]
    if data[offset:offset + 4] != b"PE\0\0":
        raise ValueError("No PE signature")
    machine = struct.unpack_from("<H", data, offset + 4)[0]
    optional = offset + 24
    magic = struct.unpack_from("<H", data, optional)[0]
    directory = optional + {0x10B: 96, 0x20B: 112}[magic]
    count = struct.unpack_from("<I", data, directory - 4)[0]
    clr = count > 14 and bool(struct.unpack_from("<I", data, directory + 14 * 8)[0])
    return {0x14C: "x86", 0x8664: "x64"}.get(machine, hex(machine)), clr


def codeview(data):
    for match in re.finditer(b"RSDS", data):
        start = match.start() + 24
        end = data.find(b"\0", start, start + 512)
        if end < 0:
            continue
        value = data[start:end].decode("ascii", errors="ignore")
        if value.endswith(".pdb") and value.isprintable():
            return value.replace("\\", "/").rsplit("/", 1)[-1]
    return ""


def inventory(steam, work, destination):
    entries = []
    for kit, stems in TOOLSETS.items():
        location = steam / kit
        notes = destination / kit / "Information"
        notes.mkdir(parents=True, exist_ok=True)
        for name in ("build_tag.txt", "README_MODDING.txt"):
            source = location / name
            if source.is_file():
                shutil.copyfile(source, notes / name)
        files = {p.name.casefold(): p for p in location.glob("*.exe")}
        for stem in stems.split():
            source = files[stem.casefold() + ".exe"]
            data = source.read_bytes()
            arch, clr = pe_info(data)
            row = {
                "kit": kit, "installed_name": source.name, "requested_alias": ALIASES.get((kit, stem), ""),
                "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                "architecture": arch, "clr": clr, "pdb_name": codeview(data),
            }
            stage = work / "inputs" / kit / source.name
            stage.parent.mkdir(parents=True, exist_ok=True)
            if not stage.is_file() or hashlib.sha256(stage.read_bytes()).hexdigest() != row["sha256"]:
                stage.write_bytes(data)
            entries.append((row, stem))
    with (destination / "inventory.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(entries[0][0]))
        writer.writeheader()
        writer.writerows(row for row, _ in entries)
    return entries


def run_single(entry, args):
    row, stem = entry
    kit, name = row["kit"], row["installed_name"]
    source = args.work / "inputs" / kit / name
    target = args.destination / kit / "Decompiler" / stem
    runtime = args.work / "runtime" / kit / stem
    project = args.work / "projects" / kit
    for directory in (target, runtime, project):
        directory.mkdir(parents=True, exist_ok=True)
    summary = target / "export-summary.tsv"
    status = target / "status.txt"
    previous_status = status.read_text().strip() if status.is_file() else ""
    if summary.is_file() and (
        previous_status == "Complete"
        or (kit == "HCEEK" and stem == "guerilla" and (args.work / "projects" / "HCEEK-guerilla.gpr").is_file())
    ):
        return kit, name, True
    marker = project / f"{stem}.gpr"
    analysis_timeout = ["-analysisTimeoutPerFile", str(args.analysis_timeout)]
    importing = ["-import", str(source), *analysis_timeout]
    if kit == "H3EK" and stem == "tool" and not marker.exists():
        pilot = args.work / "projects" / "H3-Tool-Pilot.gpr"
        if pilot.is_file() and (args.work / "pilot.log").is_file():
            if "Save succeeded" in (args.work / "pilot.log").read_text(errors="replace"):
                shutil.copytree(pilot.with_suffix(".rep"), marker.with_suffix(".rep"))
                shutil.copyfile(pilot, marker)
    if marker.is_file() and "analysis timeout True" in previous_status:
        importing += ["-overwrite"]
    elif marker.is_file() and (target / "analysis.log").is_file():
        previous = (target / "analysis.log").read_text(errors="replace")
        if "Save succeeded" in previous and "Analysis succeeded" in previous:
            importing = ["-process", name, "-noanalysis"]
        else:
            importing += ["-overwrite"]
    elif marker.is_file():
        importing = ["-process", name, *analysis_timeout]
    vm = []
    for line in (args.ghidra / "support" / "launch.properties").read_text(encoding="utf-8").splitlines():
        if line.startswith(("VMARGS=", "VMARGS_WINDOWS=")):
            vm.append(line.split("=", 1)[1])
    command = [
        str(args.java), *vm, f"-Xmx{args.heap}", f"-XX:ActiveProcessorCount={args.cpus}",
        f"-Dapplication.settingsdir={runtime}", f"-Dapplication.cachedir={runtime}",
        f"-Dapplication.tempdir={runtime}", "-cp",
        str(args.ghidra / "Ghidra/Framework/Utility/lib/Utility.jar"),
        "ghidra.Ghidra", "ghidra.app.util.headless.AnalyzeHeadless", str(project), stem,
        *importing, "-max-cpu", str(args.cpus),
        "-scriptPath", str(Path(__file__).resolve().parent),
        *(["-preScript", "PrepareMcc.java"] if args.fast_analysis else []),
        "-postScript", "ExportMcc.java", str(target),
        "-log", str(target / "analysis.log"), "-scriptlog", str(target / "script.log"),
    ]
    environment = os.environ.copy()
    environment["APPDATA"] = environment["LOCALAPPDATA"] = str(runtime)
    print(f"START {kit}/{name}", flush=True)
    if summary.is_file() and previous_status.startswith("Review required"):
        backup_root = args.work / "prior-exports" / kit / stem
        backup_root.mkdir(parents=True, exist_ok=True)
        backup = Path(tempfile.mkdtemp(prefix="attempt-", dir=backup_root))
        shutil.copytree(target, backup / "export")
        if marker.is_file() and marker.with_suffix(".rep").is_dir():
            shutil.copyfile(marker, backup / marker.name)
            shutil.copytree(marker.with_suffix(".rep"), backup / marker.with_suffix(".rep").name)
        print(f"Preserved earlier export in {backup}", flush=True)
    status.write_text("Running\n", encoding="utf-8")
    if summary.exists():
        summary.unlink()
    with (target / "console.log").open("w", encoding="utf-8") as log:
        outcome = subprocess.run(command, env=environment, stdout=log, stderr=subprocess.STDOUT, check=False)
    transcript = (target / "console.log").read_text(errors="replace")
    completed = outcome.returncode == 0 and summary.is_file() and "MCC_EXPORT_COMPLETE" in transcript
    timed_out = "Analysis timed out" in transcript or "analysis timeout" in transcript.lower()
    completed = completed and not timed_out
    message = "Complete" if completed else f"Review required (exit {outcome.returncode}, analysis timeout {timed_out})"
    status.write_text(message + "\n", encoding="utf-8")
    print(f"{message} {kit}/{name}", flush=True)
    return kit, name, completed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steam", type=Path, default=Path(r"C:\Program Files (x86)\Steam\steamapps\common"))
    parser.add_argument("--ghidra", type=Path, default=Path(r"C:\tools\ghidra_12.1.4_PUBLIC"))
    parser.add_argument("--java", type=Path, default=Path(r"C:\tools\jdk-21\bin\java.exe"))
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--destination", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cpus", type=int, default=2)
    parser.add_argument("--heap", default="3G")
    parser.add_argument("--only", action="append", metavar="KIT/STEM")
    parser.add_argument("--skip", action="append", default=[], metavar="KIT/STEM")
    parser.add_argument("--inventory-only", action="store_true")
    parser.add_argument("--fast-analysis", action="store_true")
    parser.add_argument("--analysis-timeout", type=int, default=1800, metavar="SECONDS")
    args = parser.parse_args()
    args.destination, args.work = args.destination.resolve(), args.work.resolve()
    entries = inventory(args.steam, args.work, args.destination)
    if args.inventory_only:
        return 0
    if args.only:
        selected = set(args.only)
        entries = [entry for entry in entries if f"{entry[0]['kit']}/{entry[1]}" in selected]
        if len(entries) != len(selected):
            parser.error("An --only name did not match the installed inventory")
    entries = [entry for entry in entries if f"{entry[0]['kit']}/{entry[1]}" not in args.skip]
    priority = {key: index for index, key in enumerate(PRIORITY)}
    entries.sort(key=lambda entry: priority.get((entry[0]["kit"], entry[1]), len(priority)))
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(run_single, entry, args) for entry in entries]
        results = [job.result() for job in jobs]
    print(f"Completed {sum(ok for _, _, ok in results)}/{len(results)} Ghidra runs", flush=True)
    return int(not all(ok for _, _, ok in results))


if __name__ == "__main__":
    raise SystemExit(main())
