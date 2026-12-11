# Halo CE native command and tag evidence

| Executable | Recovered table entry | Handler in the installed build |
| --- | --- | --- |
| Tool | build-cache-file | `004090a0` |
| Tool | build-resource-list | `0040d050` |
| Tool | check-map | `004105c0` |
| Tool | structure | `0044de90` |
| Tag Test | map_name | `005aae00` |
| Tag Test | game_variant | `005a7af0` |
| Tag Test | map_reset | `005a8440` |

The extracted table roots are fixed addresses in the exact binaries listed in the project inventory. `Native-tables/` contains 82 tag-group descriptors per executable, 527 HaloScript registrations each for Sapien, Tool and Tag Test, and 38 Tool command records.

All four executables have matching group codes, names, versions and root block sizes across the 82 extracted descriptors. That links tag editing, scenario editing, cache compilation and runtime tag loading to the same recorded CE schema. Details still differ by executable where the descriptors point to local callbacks or global addresses.

The `map_name` and `game_variant` VM wrappers share argument/result helpers at `005b9790`, `005b3c90` and `005b9ab0`. Their operation differs at the inner call. `map_name` passes the resolved value to `006118f0`; `game_variant` calls `0054e510`. Disassembly and pseudocode for those addresses can be reproduced locally with `TraceMcc.java` (`map-name-005aae00.txt` and `game-variant-005a7af0.txt`; raw disassembly dumps are excluded from Git). These wrapper entry points were seeded from the recovered registration table for the focused trace.

The Tool cache handler sets up the maps path and build state. The successful tutorial build provides runtime evidence of the downstream work, including predicted resources, geometry and tag streaming, and copying out the finalized cache. See [Tutorial smoke test](Tutorial-smoke-test.md).
