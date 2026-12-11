# Sanitization & Redistribution Audit Report

This archive (`MCC-Decomp`) was scrubbed and audited before packaging for public sharing.

## Scrub Actions Applied

- **Removed bytecode/temp artifacts:** Deleted `4` `__pycache__` / `.pyc` / `.tmp` items.
- **Username redaction (`8,861` replacements):** Replaced every occurrence of the local Windows account name across all logs, scripts, and reports with `**USER**` (e.g., `C:\Users\**USER**`).
- **Workspace path redaction (`8,727` replacements):** Replaced local staging workspace paths with `<WORK_ROOT>`.
- **Host environment PATH redaction (`725` replacements):** Replaced Ghidra `Library Search Path` and host-installed tool `%PATH%` listings in `analysis.log`, `console.log`, and `ilspy.log` with `[REDACTED_HOST_PATH]` / `[REDACTED_HOST_PATH_LINE]`.
- **Portable scripts:** Updated `managed_mcc.ps1` to resolve `ilspycmd` dynamically from `PATH` or `$env:USERPROFILE` instead of a hardcoded user path.

## Post-Retry Additions & Second Audit Pass

After adding extended-timeout recovery outputs (`276` recovered functions across `pseudocode/functions-recovered.c`, `31` call-graph/disassembly trace files in `<KIT>/Information/traces/`, PE x64 RIP-relative xref tables, `MCC-Decomp-Guide.md`, and `RetryFailedMcc.java` / `retry_failed_mcc.py` / `recover_x64_xrefs.py`):

- **Removed temporary artifacts:** Cleaned `4` empty `0 KB` aborted trace files and kept `32` intentional `0 KB` `ilspy.log` capture logs; verified `0` `__pycache__`, `.pyc`, `.tmp`, or temp Ghidra project directories in the archive.
- **Zero-hardcoded-path retry scripts:** All helper scripts (`retry_failed_mcc.py`, `RetryFailedMcc.java`, `recover_x64_xrefs.py`, `run_mcc.py`, `managed_mcc.ps1`) accept CLI arguments or default Steam install paths with no local user account, hostname, or API keys.

## Post-Sanitization Verification Audit

- **Total files in archive:** `12,962` (`12,351` text/code/table/markdown files scanned)
- **Local account name / standalone username matches:** `0`
- **Machine hostname matches (`**HOST**`):** `0`
- **Host `%PATH%` / local tool-directory remnants:** `0`
- **Windows SIDs (`S-1-5-21-...`), Steam64 IDs (`7656119...`), API tokens:** `0`
- **`__pycache__` / `.pyc` / `.tmp` leftovers:** `0`
- **Third-party emails in decompiled binaries:** Only `qhull_bug@geom.umn.edu` (embedded inside Halo 2's compiled Qhull geometry library in `H2EK/tool` and `H2EK/tool_fast`) and `343pipe@microsoft.com` (embedded inside binary build telemetry strings).

## Public GitHub Distribution (`MCC-Exposed`)

When publishing cleanly to GitHub (`MCC-Exposed`), bulk generated decompiler artifacts (`<KIT>/Decompiler/`), raw disassembly/pseudocode trace dumps (`<KIT>/Information/traces/`, `cache-builder-*.txt`, `game-variant-*.txt`, `map-name-*.txt`), and verbatim shipped kit readmes (`README_MODDING.txt`) are excluded and ignored via `.gitignore`, keeping the public repository strictly clean-room documentation, metadata indices, and local reproduction scripts.
