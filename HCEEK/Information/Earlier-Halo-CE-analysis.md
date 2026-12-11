# Earlier Halo CE Ghidra work

The earlier Ghidra log records four completed exports on 19 October 2026. The full MD5 fingerprints in the import messages match the binaries in the current Steam installation.

| Executable | Matching MD5 | Earlier project |
| --- | --- | --- |
| guerilla.exe | b113bbf5cdcc48065dce2f1e20a7dc5d | Proj_Guerilla_MCC |
| halo_tag_test.exe | 9baa8cd92ca15b1e01e615f4522acbc6 | Proj_Halo_Tag_Test_MCC |
| sapien.exe | f4628accadfc1d6068d4b2992d71de35 | Proj_Sapien_MCC |
| tool.exe | 8e876344324648309e79ab0f5857fb69 | Proj_Tool_MCC |

Those earlier local Ghidra project folders were not reused during this pass; the current work uses newly analysed copies of the matching installed Steam executables and reuses the PE table reader script for the native table evidence.
