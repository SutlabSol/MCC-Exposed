"""Create a verified snapshot of the MCC decompilation project."""

import argparse
import csv
from io import StringIO
from pathlib import Path
import zipfile


def coverage(root):
    with (root / "inventory.csv").open(encoding="utf-8", newline="") as file:
        inventory = list(csv.DictReader(file))
    for row in inventory:
        kit, name = row["kit"], row["installed_name"]
        folder = root / kit / "Decompiler" / Path(name).stem
        summary, status = folder / "export-summary.tsv", folder / "status.txt"
        managed = folder / "managed-status.txt"
        state = status.read_text().strip() if status.is_file() else "Queued"
        numbers = ["", "", ""]
        if summary.is_file():
            numbers = summary.read_text().splitlines()[-1].split("\t")
            if not status.is_file() and kit == "HCEEK" and Path(name).stem == "guerilla":
                state = "Complete (pilot)"
        yield {
            "kit": kit, "executable": name, "ghidra_status": state, "ghidra_functions": numbers[0],
            "ghidra_exported": numbers[1], "ghidra_failed": numbers[2],
            "csharp_export": managed.read_text().strip() if managed.is_file() else "",
        }


def write_snapshot(root, projects, archive, coverage_csv, entries):
    pending = archive.with_suffix(".partial")
    with zipfile.ZipFile(pending, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=4) as zip_file:
        zip_file.writestr("MCC-Decomp/Coverage.csv", coverage_csv)
        for path in sorted(root.iterdir()):
            if path.is_file() and path.name != "Coverage.csv":
                zip_file.write(path, "MCC-Decomp/" + path.name)
        for kit in sorted({row["kit"] for row in entries}):
            info = root / kit / "Information"
            for path in sorted(info.rglob("*")):
                if path.is_file():
                    zip_file.write(path, "MCC-Decomp/" + path.relative_to(root).as_posix())
            decomp_root = root / kit / "Decompiler"
            if decomp_root.is_dir():
                for subdir in sorted(decomp_root.iterdir()):
                    cs_dir = subdir / "managed-csharp"
                    managed_status = subdir / "managed-status.txt"
                    if subdir.is_dir() and managed_status.is_file() and cs_dir.is_dir():
                        zip_file.write(managed_status, "MCC-Decomp/" + managed_status.relative_to(root).as_posix())
                        for path in sorted(cs_dir.rglob("*")):
                            if path.is_file():
                                zip_file.write(path, "MCC-Decomp/" + path.relative_to(root).as_posix())
        for row in entries:
            kit, name = row["kit"], row["executable"]
            stem = Path(name).stem
            folder = root / kit / "Decompiler" / stem
            has_saved_partial = (
                "analysis timeout True" in row["ghidra_status"]
                and bool(row["ghidra_exported"])
                and (folder / "analysis.log").is_file()
                and "Save succeeded" in (folder / "analysis.log").read_text(errors="replace")
            )
            if row["ghidra_status"].startswith("Complete") or has_saved_partial:
                for filename in ("export-summary.tsv", "functions.tsv", "workflow-strings.tsv", "workflow-strings-pe-recovered.tsv", "status.txt"):
                    path = folder / filename
                    if path.is_file():
                        zip_file.write(path, "MCC-Decomp/" + path.relative_to(root).as_posix())
                pseudocode = folder / "pseudocode"
                for path in sorted(pseudocode.glob("functions-*.c")):
                    zip_file.write(path, "MCC-Decomp/" + path.relative_to(root).as_posix())
                if projects:
                    project = projects / kit / f"{stem}.gpr"
                    if row["ghidra_status"] == "Complete (pilot)":
                        project = projects / "HCEEK-guerilla.gpr"
                    repo = project.with_suffix(".rep")
                    if project.is_file() and repo.is_dir() and not project.with_suffix(".lock").exists():
                        prefix = f"MCC-Decomp/{kit}/Ghidra/"
                        zip_file.write(project, prefix + project.name)
                        for path in sorted(repo.rglob("*")):
                            if path.is_file():
                                member = (Path(repo.name) / path.relative_to(repo)).as_posix()
                                zip_file.write(path, prefix + member)
    with zipfile.ZipFile(pending) as zip_file:
        corrupted_file = zip_file.testzip()
        if corrupted_file:
            raise OSError(f"Archive verification failed for {corrupted_file}")
    pending.replace(archive)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--projects", type=Path)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    entries = list(coverage(args.root))
    with StringIO(newline="") as content:
        writer = csv.DictWriter(content, fieldnames=list(entries[0]))
        writer.writeheader()
        writer.writerows(entries)
        coverage_csv = content.getvalue()
    with (args.root / "Coverage.csv").open("w", encoding="utf-8", newline="") as file:
        file.write(coverage_csv)
    ghidra = sum(row["ghidra_status"].startswith("Complete") for row in entries)
    csharp = sum(bool(row["csharp_export"]) for row in entries)
    native = sum(row["ghidra_status"].startswith("Complete") and not row["csharp_export"] for row in entries)
    print(f"Inventory {len(entries)} | Ghidra passes {ghidra} | Native pseudocode exports {native} | C# exports {csharp}")
    if args.archive:
        write_snapshot(args.root, args.projects, args.archive, coverage_csv, entries)
        print(f"Verified {args.archive} ({args.archive.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
