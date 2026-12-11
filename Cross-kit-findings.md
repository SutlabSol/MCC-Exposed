# How the MCC mod tools fit together

## From assets to a playable map

| Stage | Program | Typical handoff |
| --- | --- | --- |
| Import content | Tool | Source assets in the data tree become individual tag files |
| Edit tag data | Guerilla or Foundation | Game-specific tag values and references are saved back to the tags tree |
| Edit the scenario | Sapien | Object placement, encounters, objectives and scenario setup are saved to the scenario and associated tags |
| Test loose content | Tag Test and, where shipped, Tag Play | A standalone engine build loads the scenario and supporting tag data for iteration |
| Build and test the cache | Tool, then retail MCC | A scenario and its dependencies are processed into a map cache for the matching MCC game |

This is primarily a file-based workflow. Public documentation describes who reads and writes tags and caches. A reference to a sibling EXE in a native binary can be a diagnostic, a data constant or a launch path. Trace its reference through a call site before treating it as process-to-process integration. [Microsoft tools overview](https://learn.microsoft.com/en-us/halo-master-chief-collection/general/overview-tools) · [Reclaimers mod tools](https://www.reclaimers.net/general/mod-tools/)

## Game-by-game observations

| Kit | Main editor | Standalone evidence | Tool difference |
| --- | --- | --- | --- |
| HCEEK | Guerilla, Sapien | `halo_tag_test.exe`. Documented CE launch command `map_name` takes a scenario tag path. The binary contains `map_name`, `game_variant` and `init.txt`. | `tool.exe` advertises classic and remastered cache targets and a tag-load logging option. |
| H2EK | Guerilla, Sapien | `halo2_tag_test.exe`. Published instructions use `game_start` and a full scenario tag path. The binary contains `game_start`, `map_name` and `-tags_dir`. | `tool.exe` advertises cache building. `tool_fast.exe --help` lists two structure-import verbs, even though its binary retains cache-build phase strings. |
| H3EK | Guerilla and Sapien, with play variants of each | `halo3_tag_test.exe` and `halo3_tag_play.exe` both contain `game_start` and `init.txt`. The published H3 Tag Test procedure uses `game_start` with a full scenario tag path. | Both Tool variants expose a cache build verb and the same cache-build signature. |
| H3ODSTEK | Guerilla and Sapien, with play variants of each | `atlas_tag_test.exe` and `atlas_tag_play.exe` both contain `game_start` and `init.txt`. Published ODST Tag Test instructions refer to H3’s workflow. | Both Tool variants expose a cache build verb and the same cache-build signature. |
| HREK | Foundation, Sapien and Sapien Play | Both standalone builds contain `game_start` and `init.txt`. The Test executable retains named cache-build stages and `debug_menu_init.txt` that the selected raw scan did not find in Play. | The fast binary is 27.9% smaller and embeds `tool_play.pdb`. |
| H4EK | Foundation, Sapien and Sapien Play | Both standalone builds contain `scenario_load`, `game_start` and `init.txt`. The Test executable also exposes `debug_menu_init.txt` in the selected scan. | Both Tool builds contain named cache stages for tag optimization, resource attachment and header finalization. |
| H2AMPEK | Foundation, Sapien and Sapien Play | Both standalone builds contain `scenario_load`, `game_start` and `init.txt`. The Test executable also exposes `debug_menu_init.txt` in the selected scan. | Like Halo 4, both builds contain named cache stages for optimizing tags and resources. This kit targets Anniversary multiplayer. |

The observations are anchored in each kit's `Information/binary-evidence.tsv`, usage transcripts and the SHA-256 inventory. For documented standalone invocation see [CE](https://www.reclaimers.net/h1/h1-ek/h1-standalone-build/), [Halo 2](https://www.reclaimers.net/h2/tools/h2-ek/h2-standalone-build/), [H3](https://www.reclaimers.net/h3/h3-ek/h3-standalone-build/), [ODST](https://reclaimers.net/h3odst/h3odst-ek/h3odst-standalone-build/) and [Reach](https://www.reclaimers.net/hr/hr-ek/hr-standalone-build/).

## Native function anchors

| Binary | Ghidra entry | What to inspect |
| --- | --- | --- |
| HCEEK `guerilla.exe` | `0042a610` | The tag-group initialization candidate clears global state, walks group data and has a duplicate four-character group diagnostic. |
| HCEEK `guerilla.exe` | `0042d9d0` | The function references an invariant requiring the tag-reference setter when changing a reference name or group. This is a useful anchor for tag reference edits. |
| HCEEK `halo_tag_test.exe` | `008ae5a0` | Tag-group initialization candidate referenced by the group-global allocation diagnostic. Compare with the Guerilla anchor before assuming type layouts match. |
| H2EK `tool.exe` | `006d3630` | This function refers to `cache_file_builder.cpp` and coordinates scenario loading, tag-block size validation, tag culling, tag insertion and header write/compression. Ghidra identifies a direct caller at `006d8fb0`. The extended trace is under H2EK Information and pseudocode in `functions-recovered.c`. |
| H2EK `tool.exe` | `006c0f20` | `sound_cache_file_definitions.cpp` gestalt & custom sound cache builder; recovered into `functions-recovered.c` + `H2EK/Information/traces/tool-006c0f20.txt`. |
| H3EK `tool.exe` / `tool_fast.exe` | `1408cfe20` / `1408ef840` | Halo 3 `cache_file_builder.cpp` & `cache_file_builder_tag_resource_manager.cpp` coordinators (zone set hints, `[zone]`/`[play]` paging, resource attachment, header finalization). Recovered C + traces under `H3EK/Information/traces/`. |
| H3ODSTEK `tool.exe` / `tool_fast.exe` | `14092a720` / `14091c940` | ODST `cache_file_builder.cpp` coordinators. Recovered C + traces under `H3ODSTEK/Information/traces/`. |
| HREK `reach_tag_test.exe` | `140600400` | Reach `cache_file_builder_layout_optimizer.cpp` (`unshared: required:%s:%s.%s`). Recovered C + trace in `HREK/Information/traces/reach_tag_test-140600400.txt`. |
| H4EK / H2AMPEK `tool.exe` | `14011c950` / `14011c8e0` | Faux GI `faux_texture_analysis.cpp` + decorator/streaming-volume resolution. Recovered C + traces in `Information/traces/`. |
| H4EK / H2AMPEK `tool.exe` | `1403d6bd0` / `1403d8980` | Faux GI `faux_gpu_indirect.cpp` GPU indirect lightmapper pass. Recovered C + traces in `Information/traces/`. |
| H4EK / H2AMPEK `tool_fast.exe` | `1403423c0` / `140342b30` | Granny3D `.gr2` importer (`granny_map.cpp`). Recovered C + traces in `Information/traces/`. |
| H4EK / H2AMPEK (Test, Sapien, Tool, Tool Fast) | `14029a6f0` / `140966dc0` (H4/H2A families) | Giant HaloScript / debug console command & globals registration table (`game_start`, `map_name`, `game_save`, etc.; confirmed via PE x64 RIP-relative xrefs and recovered C + 1.8 MB trace files). |

## Extended Timeout Recovery Summary (`377` -> `101` Remaining Failed)

An extended-timeout retry (`90s`/`240s`, `256`/`512 MB` max payload via `RetryFailedMcc.java` and `retry_failed_mcc.py`) plus x64 PE xref recovery (`recover_x64_xrefs.py`) recovered **276 / 377 (`73.2%`)** of the functions that originally timed out under the initial 10s per-function limit — bringing total archive recovery to **2,087,042 / 2,087,143 functions (`99.9952%`)** with **22 / 49 executables at 0 failed exports**. See [MCC-Failed-Function-Audit.md](MCC-Failed-Function-Audit.md) and [MCC-Decomp-Guide.md](MCC-Decomp-Guide.md) for the complete breakdown.

These addresses apply to the installed binaries fingerprinted in `inventory.csv`. The labels describe observed code or cross-references. Symbols such as `FUN_006d3630` are Ghidra placeholders.

## What the build names establish

The Halo 2 fast Tool embeds `tool_release_dx11.pdb`. Halo 3, ODST, Reach, Halo 4 and H2A use `tool_test.pdb` in Tool and `tool_play.pdb` in Tool Fast. Test and Play standalone binaries share many engine strings, but the installed pairs have different hashes, sizes and embedded debug filenames. Several pairs retain matching counts of generic assertion strings. Those counts cannot establish whether the same assertion checks execute. Inventory size and string differences are leads for a controlled comparison of startup, diagnostics and content loading.

Reclaimers describes Play as optimized with logging and many assertions, and Test as having additional checking and debugging. It also identifies AI editor functionality omitted in Sapien Play. [Blam engine build types](https://www.reclaimers.net/general/blam/#build-types)

| Kit | Tool advertised commands | Tool Fast advertised commands | Difference |
| --- | ---: | ---: | --- |
| H2EK | 111 | 2 | Fast lists `structure-from-jms` and `structure-new-from-ass`. |
| H3EK | 254 | 253 | Tool adds `build-cache-file-profile`. |
| H3ODSTEK | 257 | 256 | Tool adds `build-cache-file-profile`. |
| HREK | 303 | 302 | Tool adds `build-cache-file-profile`. |
| H4EK | 256 | 255 | Tool adds `build-cache-file-profile`. |
| H2AMPEK | 262 | 261 | Tool adds `build-cache-file-profile`. |

These counts reflect unique command verbs displayed after invoking the EXEs with no arguments (excluding duplicate overloads and indented help-text continuation lines, matching [Tool-commands-matrix.md](Tool-commands-matrix.md)). HREK, H4EK and H2AMPEK interpret `--help` as an unknown global switch and show a different list of switches. See the paired `*-usage.txt` transcripts for the full command and argument syntax.

## Foundation and MegaloEdit

The three Foundation and three MegaloEdit EXEs have CLR headers. ILSpy recovered the managed code, including the Foundation launcher and the MegaloEdit CLI entry points.

- Foundation’s `Bonobo/Application/Program.cs` parses project settings, can redirect to the Foundation executable at another configured project root, and uses the app/plugin set, user and project to construct the instance mutex. `VerifyAssemblies.cs` checks the ManagedBlam assembly. Reach’s recovered verification code names `BlamPlugin/ManagedBlam.dll` while H4 and H2A name `bin/ManagedBlam.dll`. The installed Reach kit also ships a `bin/ManagedBlam.dll`. Establish how project configuration resolves it before mapping that source string to an actual loaded path.
- MegaloEdit’s `MegaloEdit/Program.cs` implements `--cli --compile` and `--compile-directory`, accepts `.txt` script inputs, and advertises `.mglo` or `.bin` output. `ManagedMegaloSystemAutoInitAndDisposer.cs` handles managed compiler initialization and shutdown. The editor calls `MegaloCompiler.Compile`, so the EXE exposes orchestration and argument handling while the compiler implementation belongs to its companion library.
- The supplied ManagedBlam, ManagedMegalo, and Bonobo companion DLLs have been decompiled with ILSpy and fingerprinted in each relevant kit’s installed build notes (see the companion-library breakdown below and [managed-libraries.csv](managed-libraries.csv)).

## Reproducing a tag-load comparison

The installed samples reveal three header families. The bytes at offset `0x3c` are `blam` in CE, `!MLB` in Halo 2, and `MALB` in Halo 3, ODST, Reach, Halo 4 and H2A MP. At offset `0x28`, the sampled H3/ODST files contain `01 00 00 00`; the sampled Reach/H4/H2A MP files contain `02 00 00 00`. These are raw observations from four published tag groups per kit. They corroborate a split between the H3/ODST and Reach/H4/H2A families and give concrete offsets to trace in their readers. A matching header signature is insufficient to establish that two tools accept the same tag. [CE header layout](https://reclaimers.net/h1/tags/) · [Halo 2 tag file layout](https://www.reclaimers.net/h2/engine/tag-files/) · [H2A MP tools relationship to Halo 4](https://www.reclaimers.net/h2amp/h2amp-ek/)

For a given kit, use the same local scenario and dependency tree in both standalone variants. Keep the same startup command, input files and simulation settings. Compare the console and logs for map startup, missing references, reported tag loads and debug menu registration. Compare the resulting cache separately by building the same scenario via Tool and loading it in the corresponding MCC game. The current observations come from static analysis and Tool help probes. No paired gameplay or cache equivalence tests are recorded here.

## Cross-checking the managed source

| Tool family | Kit pair | Shared C# paths | Byte-identical exports at matching paths |
| --- | --- | ---: | ---: |
| Foundation | H2AMPEK and H4EK | 14 | 12 |
| Foundation | H4EK and HREK | 14 | 5 |
| MegaloEdit | H2AMPEK and H4EK | 20 | 18 |
| MegaloEdit | H4EK and HREK | 19 | 7 |

Counts use byte hashes of ILSpy's C# output, keyed by relative path. Reach emitted one additional Foundation file and a different MegaloEdit path. This agrees with the documented close relationship between the Anniversary multiplayer kit and Halo 4. It measures the managed executable code emitted by ILSpy, excluding imported code in each companion DLL. [H2A MP Mod Tools](https://www.reclaimers.net/h2amp/h2amp-ek/)

## Managed companion libraries (`ManagedBlam`, `ManagedMegalo`, Bonobo plugins)

All shipped managed companion libraries in `H3EK`, `H3ODSTEK`, `HREK`, `H4EK`, and `H2AMPEK` have now been decompiled with ILSpy (`managed-libraries.csv` records file sizes, SHA-256 hashes, and `.cs` counts).

| Library | Kits | Key contents recovered |
| --- | --- | --- |
| `bin/ManagedBlam.dll` | H3, ODST, Reach, H4, H2A | C++/CLI mixed-mode assembly exposing `Bungie.Tags` / `Corinth.Tags` (`TagFile`, `TagField`, `TagFieldBlock`, `TagFieldArray`, `TagFieldAttributedDefinitions`), custom string editors (`c_ai_activities_string_editor`, `c_object_marker_string_editor`, `c_material_string_editor`), and native `postprocess_proc` / `postprocess_on_sync` dispatch (`HasPostprocessProc`, `HasPostprocessOnSyncProc`). |
| `bin/ManagedMegalo.dll` | Reach, H4, H2A | C++/CLI mixed-mode MegaloScript compiler (`MegaloCompiler.Compile`, `c_bitstream`, `c_action`, `c_condition`) and exact engine limits (`MegaloLimits`: Reach `320` triggers / `512` conditions / `1024` actions / `e_action_type 0..107` / `e_condition_type 0..18` / `20,480` encoded bytes; H4 & H2A `128` triggers / `576` conditions / `1088` actions / `e_action_type 0..211` / `e_condition_type 0..26` / `31,744` encoded bytes). |
| `bin/tools/bonobo/BlamPlugin/BlamPlugin.dll` | Reach, H4, H2A | Pure-C# Foundation editor plugins (33 plugins in Reach; 38 in H4 & H2A including `AssetAnalysisPlugin`, `ContentSync`, `FarmJob`, `ImportMonitor`, `LaunchScenario`, `MaterialEffectsView`, `RemoteConsole`, `RenderModel`, `TagDiffView`, `TagFunctionEditor`, `TagGuiView`, `TagPolyartImporter`, `TagQuickPreview`, `TagSearch`, `TagTemplateView`, `TagUsurpPreview`). |
| `Bungie.Schema.Blam.dll` / `Corinth.Schema.Blam.dll` | Reach / H4, H2A | Pure-C# tag file handle/reader/editor abstractions (`BlamFileReader`, `BlamFileEditor`, `DataAccessor_TagFieldBlockIndex_*`). |
| `TAE.Shared.Tags*.dll` | Reach, H4, H2A | Shared tag field, bitmap channel, and shader parameter/material interfaces (`ICustomShaderAsset`, `MaterialShaderInfo`, `ShaderCategoryInfo`). |

Cross-kit byte-identity checks across the decompiled companion libraries confirm the H4/H2A shared codebase and H3/ODST lineage:

| Library | Kit pair | Shared C# paths | Byte-identical files |
| --- | --- | ---: | ---: |
| `Corinth.Schema.Blam.dll` | H4EK and H2AMPEK | 93 | 93 |
| `BlamPlugin.dll` | H4EK and H2AMPEK | 743 | 735 |
| `TAE.Shared.Tags.dll` | H4EK and H2AMPEK | 133 | 131 |
| `ManagedBlam.dll` | H4EK and H2AMPEK | 1,071 | 834 |
| `ManagedMegalo.dll` | H4EK and H2AMPEK | 805 | 643 |
| `ManagedBlam.dll` | H3EK and H3ODSTEK | 487 | 380 |
| `ManagedMegalo.dll` | HREK and H4EK | 459 | 337 |

## Loose tag container formats traced in Guerilla & Tool

- **H2EK (`guerilla.exe` `0053f6c0`, `0056b8b0`)**: Header `0x3C` accepts Big-Endian `blam` (`0x6d616c62`) or Little-Endian `!MLB`, `BLAM`, `BMAL`, `lbma`. Body blocks are framed by `tbfd` (`0x74626664`) `(version, count, elementSize)` records bound to versioned field-set definitions.
- **H3EK / H3ODSTEK (`guerilla.exe` `functions-0015.c`, `functions-0016.c`)**: Header `0x28 = 1`, `0x3C = MALB`. `tag_persist_layout` supports layout versions 1–3 (`14045b870`, `14045b8a0`, `14045b8d0`) and chunk FourCCs `tag!` (`140470d30`), `want`, `blay` (`1404732c0`), `bdat` (`1404716e0`), `tgbl`, `tgst`, `tgrf` (`14046e250`), `tgda` (`14046dc20`, raw data), `tgdt` (`14046eef0`, typed data), `tgrc` (`14046ed30`, embedded pageable resource), `tgsi` (`14046e880`, string_id), and `tgxc` (`14046eb30`, tag_interop).
- **HREK / H4EK / H2AMPEK (`tool.exe`)**: Header `0x28 = 2`, `0x3C = MALB`, adding `blv2`, `tgly`, `tgft`, `str*`, `stli`, `sthd`, `stft`, `stse`, `stv2`, `tgd@` (Reach) and `stv4`, `tgin`, `tg->`, `chdr`/`chdt`/`chdg` (Halo 4 / H2A MP).

## Cache-file builder & live runtime hooks

- **Cache builders**:
  - `HCEEK/tool.exe`: `cache_file_builder.c`, `cache_file_builder_patching.c`, and `cache_file_builder_s3d.c` (remastered `.s3dpak`/`.ipak` integration).
  - `H2EK/tool.exe` (`006d3630`): 19-stage builder (`verify_cache_file_block_sizes` -> shared index load -> `scenario_load` -> `apply_bungie_multiplayer_tag_patches` -> `process_all_structure_bsps` -> `hs_scenario_postprocess` -> `cull_tags` -> `postprocess_animation_data` -> `build_*_predicted_resources` -> `strip_debug_geometry` -> `build_simulation_definition_table` -> `prepare_sound_gestalt` -> `begin_sharing` / `add_*` / `end_sharing` -> `write_header_and_compress`).
  - `H3EK` / `H3ODSTEK` / `HREK`: Modular 4-section builder (`cache_file_builder_sectioned.cpp`), `[zone]`/`[play]` resource pager (`cache_file_builder_tag_resource_manager.cpp`), `shared.map`/`campaign.map` layout optimizer, FMOD sound cache, and RSA/content hash signing (`140b2f940` in H3EK).
  - `H4EK` / `H2AMPEK`: Adds `build_cache_file_optimize_tags`, `attach_resources_to_zones`, `process_zone_set_lightmaps`, `strip_unused_collision_model_physics`, `shader_optimize`, and modular cache builds (`build-modular-cache-file`).
- **Live Tag Test & Telnet / xsync hooks**:
  - `HCEEK/halo_tag_test.exe` accepts `-tags_dir`, `-data_dir`, `-game_root_dir`, `-exec`, `-wndpos`, `-vidmode`, `-window`, `-windowed`, `-nosound`, `-nonetwork`, `-pause`, `-verbose`, `-expert_mode`.
  - `H2EK/halo2_tag_test.exe` (`00762be0`, `00763120`) binds a TCP Telnet console on **Port `4600` (`0x11f8`)** with `remote_command.cpp`, supports `-tags_dir`, `-data_dir`, `-windowed`, `-novsync`, `-debugshaders`, `debug_menu_user_init.txt`, and `tag_files_sync_pc.cpp`.
  - `H3EK`–`H2AMPEK` standalone builds include `xsync` live tag hot-reloading (`tag_files_sync.cpp` / `tag_groups_sync.cpp`), `tag_file_remote_backend.cpp`, `debug_menu_init.txt` / `debug_menu_user_init.txt`, and `Test` vs `Play` builds (`cache_file_xor_codec.cpp` in Reach Play).

## H4EK & H2AMPEK string cross-reference recovery

During the initial Ghidra batch, all 12 native `H4EK` and `H2AMPEK` executables exported 99.97%+ of detected functions (56k–74k functions per binary) but timed out inside `TypeDescriptorModel` / PE RTTI analysis before Ghidra populated `workflow-strings.tsv`. To resolve that gap, [recover_x64_xrefs.py](recover_x64_xrefs.py) parses each PE32+ image's `.rdata`/`.data` workflow strings and scans `.text` for x64 RIP-relative `LEA reg, [RIP + disp32]` instructions, mapping each hit back to its enclosing function in `functions.tsv` and writing `workflow-strings-pe-recovered.tsv` (and populating `workflow-strings.tsv` with 10,379–17,279 resolved cross-references per binary).

See [Tool-commands-matrix.md](Tool-commands-matrix.md) (476 unique Tool CLI verbs) and [Tag-groups-matrix.md](Tag-groups-matrix.md) (344 published tag groups) for complete cross-kit comparisons.
