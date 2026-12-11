# MCC-Exposed — Halo MCC Mod Tools Clean-Room Reference & Analysis Scripts

> **Disclaimer & Distribution Notice:** This is an independent community documentation and reverse-engineering tooling repository (**not affiliated with or endorsed by Microsoft Corporation or Halo Studios**). It contains **zero proprietary executables, DLLs, game tag assets, or bulk decompiled source/disassembly dumps** (`Decompiler/` and `Information/traces/` are omitted from Git). Anyone who owns the official Steam Halo MCC Editing Kits can run the included scripts (`managed_mcc.ps1`, `recover_x64_xrefs.py`, `run_mcc.py`, `retry_failed_mcc.py`, `TraceMcc.java`) locally to regenerate full C/C# outputs and traces. See [SANITIZATION-REPORT.md](SANITIZATION-REPORT.md) and [LICENSE](LICENSE).

This clean-room reference repository covers all **49 executables** (**2,087,042 / 2,087,143** native functions mapped — **99.9952%**) and **26 managed companion libraries** across the seven official Steam Halo: The Master Chief Collection (MCC) Editing Kits. Start with [MCC-Decomp-Guide.md](MCC-Decomp-Guide.md) for a walkthrough, then explore [Cross-kit findings](Cross-kit-findings.md), [Tool commands matrix](Tool-commands-matrix.md), [Tag groups matrix](Tag-groups-matrix.md), and [MCC-Failed-Function-Audit.md](MCC-Failed-Function-Audit.md).

## Coverage Summary

| Game | Kit | Native / EXE entries | Recovered Functions / Notes | Managed DLLs exported |
| --- | --- | ---: | --- | ---: |
| Halo: Combat Evolved | `HCEEK` | 4 | `48,300 / 48,334` (`34` failed, mostly bundled FMOD 4 / OpenSSL) + `Native-tables/` JSON | — |
| Halo 2 | `H2EK` | 5 | `137,179 / 137,180` (**4/5 EXEs at 0 failed**, `1` CRT helper left) + `Information/traces/` | — |
| Halo 3 | `H3EK` | 8 | `342,217 / 342,220` (**5/8 EXEs at 0 failed**, all `tool`/`guerilla`/`sapien` complete) + `traces/` | 1 (`ManagedBlam`) |
| Halo 3: ODST | `H3ODSTEK` | 8 | `356,922 / 356,923` (**7/8 EXEs at 0 failed**, only 1 `tool_fast` helper left) + `traces/` | 1 (`ManagedBlam`) |
| Halo: Reach | `HREK` | 8 | `416,412 / 416,424` (`12` failed; layout optimizer + Granny recovered) + Foundation/MegaloEdit C# | 8 (`ManagedBlam`, `ManagedMegalo`, Bonobo/Schema) |
| Halo 4 | `H4EK` | 8 | `391,838 / 391,873` (**99.991%** recovered + PE x64 xref recovery + Faux GI/HaloScript traces) | 8 (`ManagedBlam`, `ManagedMegalo`, Bonobo/Schema) |
| Halo 2 Anniversary MP | `H2AMPEK` | 8 | `394,174 / 394,189` (**99.996%** recovered + PE x64 xref recovery + Faux GI/Granny/HaloScript traces) | 8 (`ManagedBlam`, `ManagedMegalo`, Bonobo/Schema) |

Executable hashes, architectures, and embedded PDB names are recorded in [inventory.csv](inventory.csv); live per-executable recovery counts are in [Coverage.csv](Coverage.csv); managed companion DLL metadata is in [managed-libraries.csv](managed-libraries.csv).

## Directory Layout & Key Files

- `MCC-Decomp-Guide.md` — Onboarding guide explaining how the archive is organized, how the 7 Halo engines work, what the failed-function recovery pass resolved, and practical search recipes.
- `Cross-kit-findings.md` — Architecture synthesis across all 7 kits (tag headers, `tbfd`/`blay` formats, cache builders, live Tag Test/Telnet/`xsync` hooks, `ManagedBlam`/`ManagedMegalo`/`BlamPlugin` findings).
- `Tool-commands-matrix.md` — Categorized comparison of all **476** unique `tool.exe` / `tool_fast.exe` commands across all 7 kits.
- `Tag-groups-matrix.md` — Full **344**-group comparison table from each kit's `bin/!public_tags.txt`.
- `MCC-Failed-Function-Audit.md` — Post-retry audit of the original 377 failed exports (`276` recovered -> `101` remaining; `22/49` binaries at 0 failed).
- `<KIT>/Information/traces/` *(generated locally via `TraceMcc.java`; omitted from Git)* — Disassembly, caller/callee graphs, and recovered C traces for high-value cache builders, Faux GI lightmappers, `.gr2` importers, and HaloScript registration functions.
- `<KIT>/Information/Installed-build.md` — Build tag, binary sizes, paired Test vs Play diffs, and tag index summary.
- `<KIT>/Information/binary-evidence.tsv` — Raw PE section string offsets & RVAs.
- `<KIT>/Information/*-usage.txt` & `*-help.txt` — Captured Tool command syntax transcripts.
- `HCEEK/Information/Native-tables/` — Recovered Halo CE descriptor, command, and HaloScript registration JSON tables.
- `<KIT>/Decompiler/<program>/` & `<KIT>/Decompiler/<managed>/managed-csharp/` *(generated locally via `run_mcc.py` / `managed_mcc.ps1`; omitted from Git)* — Ghidra function/pseudocode outputs and ILSpy C# exports.

## Quick Search Examples

PowerShell (`Select-String`):

```powershell
# Find Tool CLI verbs across captured transcripts
Select-String -Path .\*\Information\tool-usage.txt -Pattern 'build-cache-file'

# Inspect Halo CE native script/command registrations
Select-String -Path .\HCEEK\Information\Native-tables\tool\*.json -Pattern 'build-cache-file'

# After running local generation scripts (`run_mcc.py` / `managed_mcc.ps1`):
Get-ChildItem .\*\Decompiler\*\managed-csharp -Recurse -Filter '*MegaloLimits*.cs'
Select-String -Path .\H3EK\Decompiler\guerilla\pseudocode\functions-*.c -Pattern '0x74677263'
```

## Reproducing Locally

1. **Managed C# exports** (requires `ilspycmd` and local Steam MCC Editing Kits):
   ```powershell
   .\managed_mcc.ps1 -Steam 'C:\Program Files (x86)\Steam\steamapps\common'
   ```
2. **PE x64 string cross-references** (`H4EK` / `H2AMPEK`):
   ```powershell
   python .\recover_x64_xrefs.py --steam 'C:\Program Files (x86)\Steam\steamapps\common'
   ```
3. **Ghidra analysis & packaging** (requires Ghidra 12.1.4, JDK 21, Python 3):
   ```powershell
   python .\run_mcc.py --work <WORK_DIR> --workers 4 --cpus 2 --heap 4G --fast-analysis
   python .\package_mcc.py --archive MCC-Decomp-snapshot.zip
   ```

## References

- [Microsoft MCC tools overview](https://learn.microsoft.com/en-us/halo-master-chief-collection/general/overview-tools)
- [Reclaimers mod tools overview](https://www.reclaimers.net/general/mod-tools/)
- [Ghidra releases](https://github.com/NationalSecurityAgency/ghidra/releases)
