# MCC-Exposed Guide: Understanding & Reproducing This Clean-Room Reference

Welcome to **MCC-Exposed** — a clean-room reverse-engineering reference, binary inventory, and local tooling suite covering all **7 official Halo: The Master Chief Collection (MCC) Mod Tools**:

- **HCEEK** (Halo: Combat Evolved / Anniversary)
- **H2EK** (Halo 2 Classic)
- **H3EK** (Halo 3)
- **H3ODSTEK** (Halo 3: ODST)
- **HREK** (Halo: Reach)
- **H4EK** (Halo 4)
- **H2AMPEK** (Halo 2 Anniversary Multiplayer)

> **Privacy & Clean-Room Notice:** This repository contains **zero proprietary executables, DLLs, game tag assets, or bulk decompiled C/C#/disassembly dumps** (`Decompiler/` and `Information/traces/` are omitted from Git via `.gitignore`). Only clean-room documentation, matrices, CSV indices, PE evidence/transcripts, and reproducible local scripts are committed, and every file has been sanitized of local usernames, hostnames, and host paths (see [SANITIZATION-REPORT.md](SANITIZATION-REPORT.md)). Run the included scripts against your own Steam MCC Editing Kits to regenerate full `Decompiler/` and `traces/` outputs locally.

---

## 1. What Is Inside (By Numbers)

- **49 native/managed executables analyzed** (`inventory.csv`): Guerilla, Sapien, Sapien Play, Tool, Tool Fast, Tag Test, Tag Play, Foundation, MegaloEdit across all 7 kits.
- **2,087,042 / 2,087,143 functions recovered (`99.9952%`)** (`Coverage.csv`):
  - **22 of 49 executables have 0 failed functions**.
  - **H2EK (`137,179/137,180`)**, **H3EK (`342,217/342,220`)**, and **H3ODSTEK (`356,922/356,923`)** are effectively 100% exported across Tool, Guerilla, Sapien, and Tag Test.
- **26 managed companion libraries decompiled to C# via ILSpy** (`managed-libraries.csv`):
  - `ManagedBlam.dll` (H3, ODST, Reach, H4, H2A) — C++/CLI wrapper exposing tag blocks, fields, definitions, and postprocess dispatch.
  - `ManagedMegalo.dll` (Reach, H4, H2A) — Full C# gametype bytecode compiler (`MegaloCompiler`, `MegaloLimits`, `e_action_type`, `e_condition_type`).
  - `BlamPlugin.dll`, `*.Schema.Blam.dll`, `TAE.Shared.Tags.dll` (Reach, H4, H2A) — Foundation editor plugins & schema readers.
- **476 unique Tool CLI verbs** mapped side-by-side in [Tool-commands-matrix.md](Tool-commands-matrix.md).
- **344 tag group classes** compared across all kits in [Tag-groups-matrix.md](Tag-groups-matrix.md).
- **Extended traces** for high-value functions (`cache_file_builder`, Faux GI, Granny `.gr2`, HaloScript/console tables) in `<KIT>/Information/traces/`.

---

## 2. How the 7 Engines Differ Architecturally

| Family | Kits | Editor / Script / Variant | Loose Tag Format (`0x3C`) | Live Runtime Hook Highlights |
|---|---|---|---|---|
| **Gen 1** | `HCEEK` | Guerilla, Sapien, HaloScript (`.hsc`) | `blam` (Big-Endian) | `map_name <rel>`, `-window` / `-vidmode` |
| **Gen 2** | `H2EK` | Guerilla, Sapien, HaloScript (`.hsc`) | `!MLB` / `BLAM` / `BMAL` / `lbma` / `blam` + `tbfd` blocks | `game_start <rel>`, Telnet TCP **`:4600`**, `-tags_dir`, `-data_dir`; `tool_fast` only exposes `.JMS`/`.ASS` structure builds |
| **Gen 3** | `H3EK`, `H3ODSTEK` | Guerilla, Sapien (+ `_play` variants), HaloScript | `MALB` (`0x28 = 1`) + `tag!` / `want` / `blay` v1–v3 (`tgrf`, `tgrc`, `tgsi`, `tgda`, `tgdt`, `tgxc`) | `scenario_load_all_tags true` + `game_start`, `xsync`, `debug_menu_init.txt` / `debug_menu_user_init.txt`, Faux GI SH |
| **Gen 3.5 / 4** | `HREK`, `H4EK`, `H2AMPEK` | **Foundation** (WPF + Bonobo C# plugins), **MegaloEdit** + `ManagedMegalo`, Sapien (+ standalone `hsc` tags in H4/H2A) | `MALB` (`0x28 = 2`) + `blv2` / `tgly` / `stv2` (Reach) or `stv4` / `tgin` / `chdr` (H4 / H2A) | Granny `.gr2` models, VMF / Atlaser Faux GI, Forge lightmap budgeting; `H2AMPEK` removes 22 campaign/AI tag groups vs `H4EK` |

---

## 3. Failed-Function Audit & Extended Recovery Pass

During the initial Ghidra export (which enforced a strict **10-second** per-function timeout), **377 functions** across the 49 EXEs timed out or hit decompiler limits (documented in [MCC-Failed-Function-Audit.md](MCC-Failed-Function-Audit.md)).

To close that gap without modifying proprietary files or saved `.gpr` databases, two targeted passes were run:
1. **x64 PE RIP-Relative String Xref Recovery (`recover_x64_xrefs.py`)**: Scans `H4EK` and `H2AMPEK` `.text` sections for `LEA r64, [RIP + disp32]` references into `.rdata`/`.data` strings (mapping **10k–17k xrefs per binary**). This immediately clarified **44 failed rows** (e.g., pinning unattributed functions to `weapons.cpp`, `bitstream.h`, `player_control.cpp`, `faux_texture_analysis.cpp`, `faux_gpu_indirect.cpp`, `granny_map.cpp`, and proving the giant 400 KB+ function across H4/H2A is the **HaloScript/console command registration initializer**, not tag serialization).
2. **Extended-Timeout Ghidra Retry (`RetryFailedMcc.java` + `retry_failed_mcc.py`)**: Raised the decompiler timeout from `10s` -> `90s` (`256 MB` payload) and then `240s` (`512 MB` payload) on high-value targets, using `-readOnly` on intact saved projects and `-import -noanalysis` seeding on the 6 aborted projects:
   - **Result**: **`276 / 377` (`73.2%`) recovered into full C pseudocode** (written to `<KIT>/Decompiler/<exe>/pseudocode/functions-recovered.c` and merged into `functions.tsv` and `Coverage.csv`).
   - **Why `101` remain un-decompiled (non-blocking)**:
     - **`30` in `HCEEK/tool.exe`** + a few in Guerilla/Sapien are bundled **FMOD 4** audio codecs (`fmod_codec_dls/it/midi/xm/s3m/flac`) and **OpenSSL** `ecx_meth.c`.
     - **H2EK (`1` remaining)**, **H3EK (`3` remaining)**, and **H3ODSTEK (`1` remaining)** have recovered 100% of Tool, Guerilla, Tag Test, and cache-builder coordinators; only single CRT `_atexit` / varnode-overlap edge cases remain.
     - **HREK (`12`)**, **H4EK (`35`)**, and **H2AMPEK (`15`)** remain mostly on `Forced merge caused intersection` or dynamic switch-table chunks under `-noanalysis` — all high-value cache builders, Faux GI lightmappers, `.gr2` importers, and HaloScript registration initializers recovered cleanly.

---

## 4. Where to Find Things Fast

- **Compare Tag Groups across all 7 games:** [Tag-groups-matrix.md](Tag-groups-matrix.md)
- **Compare CLI Commands across `tool.exe` & `tool_fast.exe`:** [Tool-commands-matrix.md](Tool-commands-matrix.md)
- **Check exact `tbfd` / `blay` chunk readers & Telnet ports:** [Cross-kit-findings.md](Cross-kit-findings.md)
- **Inspect Megalo gametype limits & opcodes** *(after running `managed_mcc.ps1`)*: `<KIT>/Decompiler/ManagedMegalo/managed-csharp/` (`MegaloLimits.cs`, `MegaloCompiler.cs`)
- **Inspect Tag Definitions / Bonobo C# plugins** *(after running `managed_mcc.ps1`)*: `<KIT>/Decompiler/ManagedBlam/managed-csharp/` and `<KIT>/Decompiler/BlamPlugin/managed-csharp/`
- **Inspect recovered pseudocode for previously timed-out functions** *(after running `retry_failed_mcc.py`)*: `<KIT>/Decompiler/<program>/pseudocode/functions-recovered.c`
- **Inspect high-value call graphs & disassembly** *(after running `TraceMcc.java`)*: `<KIT>/Information/traces/<program>-<address>.txt`

---

## 5. Useful Search Commands (PowerShell)

```powershell
# Find all remaining failed functions (only 101 total!)
Select-String -Path .\*\Decompiler\*\functions.tsv -Pattern "\tfailed\t"

# Inspect recovered H3 cache builder pseudocode
Get-Content .\H3EK\Decompiler\tool\pseudocode\functions-recovered.c -TotalCount 80

# Search all recovered string xrefs in Halo 4 / H2A MP Tool
Select-String -Path .\H4EK\Decompiler\tool\workflow-strings-pe-recovered.tsv -Pattern "faux_|granny|cache_file"

# Compare Reach vs Halo 4 Megalo engine limits
Get-ChildItem .\HREK\Decompiler\ManagedMegalo\managed-csharp, .\H4EK\Decompiler\ManagedMegalo\managed-csharp -Recurse -Filter '*.cs' | Select-String -Pattern "MaxTriggers|MaxActions"
```

---

## 6. Reproducing From Your Own Steam Editing Kits

All helper scripts in the root directory accept portable paths (`--steam`, `--ghidra`, `--java`, `--work`) with zero hardcoded user credentials:

```powershell
# 1. Decompile managed DLLs (requires ilspycmd)
.\managed_mcc.ps1 -Steam "C:\Program Files (x86)\Steam\steamapps\common"

# 2. Recover x64 PE RIP-relative string cross-references for H4EK / H2AMPEK
python .\recover_x64_xrefs.py --steam "C:\Program Files (x86)\Steam\steamapps\common"

# 3. Retry timed-out Ghidra functions on existing or freshly imported projects
python .\retry_failed_mcc.py --work <WORK_DIR> --mode intact --timeout 90 --max-payload-mb 256
```
