"""Record raw PE strings relevant to the MCC tool workflow, with byte offsets."""

import argparse
import csv
from pathlib import Path
import re
import struct


MATCHERS = {
    "tool_command": re.compile(
        r"^(?:[a-z0-9_]+[-_])?(?:build[-_](?:cache|tag|map)[a-z0-9_-]*"
        r"|import[-_](?:structure|model|bitmap|tag)[a-z0-9_-]*|verify[-_]tags|validate[-_]tags)$", re.I
    ),
    "runtime_command": re.compile(
        r"^(?:game_start|map_name|game_variant|scenario_load|tag_reload|tag_load|reload_tags"
        r"|debug_menu_init\.txt|init\.txt|[-/]tags_dir|[-/]data_dir|[-/]maps_dir)$", re.I
    ),
    "tool_link": re.compile(
        r"(?:managed(?:blam|megalo)(?:\.dll)?|(?:foundation|megaloedit|guerilla(?:_play)?"
        r"|sapien(?:_play)?|tool(?:_fast)?|\w+_tag_(?:test|play))\.exe)", re.I
    ),
    "assertion_text": re.compile(r"assertion failed|assertion failure|assertion triggered", re.I),
    "tag_subsystem": re.compile(
        r"(?:^|[\\/])(?:tag_groups|tag_files|tag_file|tag_load|tag_save|tag_resources|tag_cache"
        r"|tag_dependency|scenario_load|scenario|cache_file|cache_files)[a-z0-9_]*\.(?:cpp|c|h)$", re.I
    ),
}


def pe_regions(data):
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    section_count = struct.unpack_from("<H", data, pe + 6)[0]
    optional_size = struct.unpack_from("<H", data, pe + 20)[0]
    section_table = pe + 24 + optional_size
    for index in range(section_count):
        header = section_table + 40 * index
        section = data[header:header + 8].split(b"\0")[0].decode("ascii")
        rva, length, start = struct.unpack_from("<III", data, header + 12)
        if section in (".text", ".rdata", ".data", ".rsrc"):
            yield section, rva, start, data[start:start + length]


def inspect(path):
    for section, rva, start, data in pe_regions(path.read_bytes()):
        for mode, pattern, decoder in (
            ("ascii", rb"[ -~]{5,}", "ascii"),
            ("utf16le", rb"(?:[ -~]\x00){5,}", "utf-16le"),
        ):
            for match in re.finditer(pattern, data):
                if len(match[0]) > 4096:
                    continue
                value = match[0].decode(decoder).strip()
                for category, matcher in MATCHERS.items():
                    if matcher.search(value):
                        yield category, section, mode, hex(start + match.start()), hex(rva + match.start()), value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--destination", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    with (args.destination / "inventory.csv").open(encoding="utf-8", newline="") as file:
        inventory = list(csv.DictReader(file))
    kits = sorted({row["kit"] for row in inventory})
    for kit in kits:
        filename = args.destination / kit / "Information" / "binary-evidence.tsv"
        with filename.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, delimiter="\t")
            writer.writerow(("executable", "category", "section", "encoding", "file_offset", "rva", "value"))
            for row in inventory:
                if row["kit"] == kit:
                    name = row["installed_name"]
                    writer.writerows((name, *observation) for observation in inspect(args.inputs / kit / name))
        print(filename, flush=True)


if __name__ == "__main__":
    main()
