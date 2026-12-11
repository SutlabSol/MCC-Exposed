"""Recover x64 RIP-relative string cross-references from PE binaries and functions.tsv.

Used when Ghidra analysis hits a timeout before completing reference/string linking
(for example H4EK and H2AMPEK native executables). Scans `.text` for RIP-relative
`LEA reg, [RIP + disp32]` instructions targeting strings in `.rdata`/`.data`,
resolves the enclosing function from `Decompiler/<stem>/functions.tsv`, and emits
4-column TSV rows matching `ExportMcc.java`'s `workflow-strings.tsv` schema.
"""

import argparse
import bisect
import csv
from pathlib import Path
import re
import struct

WORKFLOW_RE = re.compile(
    r"(?i)(?:build[-_]cache|import[-_]structure|tag[-_ ](?:load|save|reload|group|reference|dependency|play|test)"
    r"|load[-_ ](?:scenario|map)|cache[-_ ]file|assertion failed|managedblam|foundation\.exe"
    r"|megaloedit|sapien(?:_play)?\.exe|guerilla(?:_play)?\.exe|tool(?:_fast)?\.exe"
    r"|game_start|game_save|scenario_load|scenario_path|verify[-_]tags|validate[-_]tags"
    r"|^map_name$|^game_variant$|^init\.txt$|debug_menu_init\.txt|debug_menu_user_init\.txt"
    r"|xsync|tag_persist|faux_lightmap|faux_data_sync|monolithic"
    r"|[a-z]:\\mcc\\[^\"'\r\n]{4,140}\.(?:cpp|c|h|inl)$)"
)


def parse_pe64(data: bytes):
    """Return (image_base, sections) for a 64-bit PE image."""
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe_off : pe_off + 4] != b"PE\0\0":
        raise ValueError("Invalid PE signature")
    machine = struct.unpack_from("<H", data, pe_off + 4)[0]
    if machine != 0x8664:
        raise ValueError(f"Expected x64 PE (0x8664), got {hex(machine)}")
    num_sections = struct.unpack_from("<H", data, pe_off + 6)[0]
    opt_size = struct.unpack_from("<H", data, pe_off + 20)[0]
    opt_off = pe_off + 24
    magic = struct.unpack_from("<H", data, opt_off)[0]
    if magic != 0x20B:
        raise ValueError(f"Expected PE32+ optional header (0x20B), got {hex(magic)}")
    image_base = struct.unpack_from("<Q", data, opt_off + 24)[0]
    sec_off = opt_off + opt_size
    sections = []
    for i in range(num_sections):
        hdr = sec_off + 40 * i
        name = data[hdr : hdr + 8].split(b"\0", 1)[0].decode("ascii", errors="replace")
        vsize, rva, raw_size, raw_ptr = struct.unpack_from("<IIII", data, hdr + 8)
        sections.append((name, rva, vsize, raw_ptr, raw_size))
    return image_base, sections


def extract_workflow_strings(data: bytes, image_base: int, sections):
    """Build {va: string_value} for matching ASCII and UTF-16LE strings in data sections."""
    va_to_str = {}
    for name, rva, _vsize, raw_ptr, raw_size in sections:
        if name not in (".rdata", ".data"):
            continue
        blob = data[raw_ptr : raw_ptr + raw_size]
        # Null-terminated ASCII strings
        for m in re.finditer(rb"[\x20-\x7e]{4,1024}\x00", blob):
            val = m.group(0)[:-1].decode("ascii", errors="ignore").strip()
            if val and WORKFLOW_RE.search(val):
                va = image_base + rva + m.start()
                va_to_str[va] = val
        # Null-terminated UTF-16LE strings (2-byte aligned)
        for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,512}\x00\x00", blob):
            if m.start() % 2 != 0:
                continue
            val = m.group(0)[:-2].decode("utf-16le", errors="ignore").strip()
            if val and WORKFLOW_RE.search(val):
                va = image_base + rva + m.start()
                va_to_str.setdefault(va, val)
    return va_to_str


def load_functions(functions_tsv: Path):
    """Load sorted (entry_va_list, name_list) from Ghidra's functions.tsv."""
    entries = []
    with functions_tsv.open("r", encoding="utf-8", errors="replace") as f:
        next(f, None)
        for line in f:
            parts = line.rstrip("\r\n").split("\t")
            if len(parts) < 2:
                continue
            try:
                va = int(parts[0], 16)
            except ValueError:
                continue
            entries.append((va, parts[1]))
    entries.sort(key=lambda x: x[0])
    return [e[0] for e in entries], [e[1] for e in entries]


def sanitize_field(s: str) -> str:
    return s.replace("\t", " ").replace("\r", " ").replace("\n", " ")


def scan_rip_relative_leas(data: bytes, image_base: int, sections, va_to_str: dict, fn_vas, fn_names):
    """Scan `.text` for x64 `LEA r64, [RIP + disp32]` referencing workflow strings."""
    rows = []
    seen = set()
    for name, rva, _vsize, raw_ptr, raw_size in sections:
        if name != ".text":
            continue
        code = data[raw_ptr : raw_ptr + raw_size]
        mv = memoryview(code)
        n = len(code) - 7
        base_va = image_base + rva
        i = 0
        while i <= n:
            b0 = mv[i]
            if (b0 == 0x48 or b0 == 0x4C) and mv[i + 1] == 0x8D and (mv[i + 2] & 0xC7) == 0x05:
                disp = struct.unpack_from("<i", mv, i + 3)[0]
                instr_va = base_va + i
                target_va = instr_va + 7 + disp
                s = va_to_str.get(target_va)
                if s is not None:
                    idx = bisect.bisect_right(fn_vas, instr_va) - 1
                    owner = ""
                    if idx >= 0 and (instr_va - fn_vas[idx]) <= 0x40000:
                        owner = fn_names[idx]
                    key = (target_va, instr_va)
                    if key not in seen:
                        seen.add(key)
                        rows.append((f"{target_va:x}", sanitize_field(s), f"{instr_va:x}", sanitize_field(owner)))
                i += 7
                continue
            i += 1
    rows.sort(key=lambda r: (int(r[0], 16), int(r[2], 16)))
    return rows


def count_data_rows(tsv_path: Path) -> int:
    if not tsv_path.is_file():
        return 0
    with tsv_path.open("r", encoding="utf-8", errors="replace") as f:
        return max(0, sum(1 for _ in f) - 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--steam", type=Path, default=Path(r"C:\Program Files (x86)\Steam\steamapps\common"))
    parser.add_argument("--kits", nargs="*", default=["H4EK", "H2AMPEK"])
    parser.add_argument("--force", action="store_true", help="Overwrite workflow-strings.tsv even if >10 rows exist.")
    args = parser.parse_args()

    inv_path = args.root / "inventory.csv"
    with inv_path.open("r", encoding="utf-8", newline="") as f:
        inventory = list(csv.DictReader(f))

    target_kits = set(args.kits)
    for row in inventory:
        kit = row["kit"]
        if kit not in target_kits or row["clr"] == "True":
            continue
        exe_name = row["installed_name"]
        stem = Path(exe_name).stem
        decomp_dir = args.root / kit / "Decompiler" / stem
        funcs_tsv = decomp_dir / "functions.tsv"
        ws_tsv = decomp_dir / "workflow-strings.tsv"
        if not funcs_tsv.is_file():
            continue

        exe_path = args.steam / kit / exe_name
        if not exe_path.is_file():
            print(f"SKIP {kit}/{exe_name}: binary not found at {exe_path}")
            continue

        data = exe_path.read_bytes()
        image_base, sections = parse_pe64(data)
        va_to_str = extract_workflow_strings(data, image_base, sections)
        fn_vas, fn_names = load_functions(funcs_tsv)
        rows = scan_rip_relative_leas(data, image_base, sections, va_to_str, fn_vas, fn_names)

        rec_tsv = decomp_dir / "workflow-strings-pe-recovered.tsv"
        with rec_tsv.open("w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            writer.writerow(("address", "string", "reference_address", "referencing_function"))
            writer.writerows(rows)

        existing_rows = count_data_rows(ws_tsv)
        replaced = False
        if (args.force or existing_rows <= 10) and len(rows) >= 100:
            with ws_tsv.open("w", encoding="utf-8", newline="") as out:
                writer = csv.writer(out, delimiter="\t", lineterminator="\n")
                writer.writerow(("address", "string", "reference_address", "referencing_function"))
                writer.writerows(rows)
            replaced = True

        print(f"{kit}/{stem}: strings={len(va_to_str)}, xrefs={len(rows)}, prev_ws={existing_rows}, replaced_ws={replaced}")


if __name__ == "__main__":
    main()
