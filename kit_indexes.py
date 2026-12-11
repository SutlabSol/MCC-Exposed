"""Summarize installed tool variants, companion DLLs, and published tag groups."""

import argparse
from collections import Counter
import csv
import hashlib
from pathlib import Path, PureWindowsPath

from run_mcc import pe_info


PAIRINGS = (
    ("tool.exe", "tool_fast.exe"),
    ("sapien.exe", "sapien_play.exe"),
    ("guerilla.exe", "guerilla_play.exe"),
    ("halo3_tag_test.exe", "halo3_tag_play.exe"),
    ("atlas_tag_test.exe", "atlas_tag_play.exe"),
    ("reach_tag_test.exe", "reach_tag_play.exe"),
    ("halo4_tag_test.exe", "halo4_tag_play.exe"),
    ("halo2a_tag_test.exe", "halo2a_tag_play.exe"),
)
SAMPLE_GROUPS = ("scenario", "bitmap", "biped", "globals")


def index_tag_samples(tags, published_paths, notes):
    paths_by_group = {group: [] for group in SAMPLE_GROUPS}
    for relative in published_paths:
        group = PureWindowsPath(relative).suffix.lstrip(".").lower()
        if group in paths_by_group:
            paths_by_group[group].append(relative)
    with (notes / "tag-header-samples.tsv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter="\t")
        writer.writerow(("group", "tag_path", "file_bytes", "signature_at_0x3c", "first_64_bytes_hex"))
        for group, paths in paths_by_group.items():
            for relative in paths:
                source = tags / relative
                if not source.is_file():
                    continue
                with source.open("rb") as tag:
                    header = tag.read(64)
                if len(header) == 64:
                    writer.writerow((group, relative, source.stat().st_size, header[60:64].decode("ascii"),
                        header.hex()))
                    break


def build_kit_index(kit, entries, steam, destination):
    notes = destination / kit / "Information"
    installed = steam / kit
    files = {row["installed_name"].lower(): row for row in entries}
    lines = [
        f"# {kit} installed build and tool inventory", "",
        f"Build tag **{(notes / 'build_tag.txt').read_text().splitlines()[0].strip()}**.", "",
        "| Executable | Architecture | Format | Bytes | Embedded PDB name |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for row in entries:
        name, arch, clr, size, pdb = (row[key] for key in (
            "installed_name", "architecture", "clr", "bytes", "pdb_name"
        ))
        format_type = "CLR" if clr == "True" else "Native PE"
        lines.append(f"| {name} | {arch} | {format_type} | {int(size):,} | {pdb or 'none found'} |")
    variants = [(files[left], files[right]) for left, right in PAIRINGS if left in files and right in files]
    if variants:
        lines.extend((
            "", "## Build variant comparison", "",
            "| Base executable | Paired executable | Paired file size difference |",
            "| --- | --- | ---: |",
        ))
        for left, right in variants:
            difference = (int(right["bytes"]) / int(left["bytes"]) - 1) * 100
            lines.append(f"| {left['installed_name']} | {right['installed_name']} | {difference:+.1f}% |")
        lines.extend(("", "The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run."))
    companions = sorted((installed / "bin").glob("Managed*.dll"))
    if companions:
        lines.extend((
            "", "## Managed companion libraries", "",
            "| DLL | Architecture | CLR header | SHA-256 |", "| --- | --- | --- | --- |",
        ))
        for path in companions:
            data = path.read_bytes()
            arch, clr = pe_info(data)
            sha = hashlib.sha256(data).hexdigest()
            lines.append(f"| bin/{path.name} | {arch} | {clr} | {sha} |")
    public_index = installed / "bin" / "!public_tags.txt"
    if public_index.is_file():
        paths = [line.strip() for line in public_index.read_text(encoding="utf-8-sig", errors="replace").splitlines() if line.strip()]
        groups = Counter(PureWindowsPath(path).suffix.lstrip(".").lower() for path in paths)
        with (notes / "published-tag-extensions.csv").open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(("extension", "index_entries"))
            writer.writerows(sorted(groups.items()))
        lines.extend((
            "", "## Published tag index", "",
            f"The installed **bin/!public_tags.txt** lists {len(paths):,} paths and {len(groups):,} extensions.",
            "See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.",
            "See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.",
        ))
        index_tag_samples(installed / "tags", paths, notes)
    lines.extend((
        "", "See the root inventory.csv for executable SHA-256 hashes.",
        "See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.",
    ))
    (notes / "Installed-build.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steam", type=Path, default=Path(r"C:\Program Files (x86)\Steam\steamapps\common"))
    parser.add_argument("--destination", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    with (args.destination / "inventory.csv").open(encoding="utf-8", newline="") as file:
        entries = list(csv.DictReader(file))
    for kit in sorted({row["kit"] for row in entries}):
        build_kit_index(kit, [row for row in entries if row["kit"] == kit], args.steam, args.destination)


if __name__ == "__main__":
    main()
