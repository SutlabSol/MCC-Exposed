# MCC Editing Kits — Complete `tool.exe` Command Matrix

Generated from each kit's `Information/tool-usage.txt` and `Information/tool_fast-usage.txt` (**476** unique verbs across 7 kits).

| Kit | `tool.exe` verbs | `tool_fast.exe` verbs | Key difference |
| --- | ---: | ---: | --- |
| HCEEK | 38 | — | N/A (single binary) |
| H2EK | 111 | 2 | Only `structure-from-jms` & `structure-new-from-ass` |
| H3EK | 254 | 253 | Omits build-cache-file-profile |
| H3ODSTEK | 257 | 256 | Omits build-cache-file-profile |
| HREK | 303 | 302 | Omits build-cache-file-profile |
| H4EK | 256 | 255 | Omits build-cache-file-profile |
| H2AMPEK | 262 | 261 | Omits build-cache-file-profile |

## 1. Cache Building & Shared Layouts (50 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `analyze-cache-file-sharing` | · | · | Y | Y | Y | Y | Y | `analyze-cache-file-sharing <starting-cache-file> <ending-cache-file>` |
| `analyze-dvd-cache-files` | · | · | Y | Y | Y | Y | Y | `analyze-dvd-cache-files <tag-list>` |
| `analyze-implicit-sharing` | · | · | Y | Y | Y | Y | Y | `analyze-implicit-sharing <tag-list>` |
| `build-cache-file` | Y | Y | Y | Y | Y | Y | Y | `build-cache-file <scenario> <platform> <dedicated-server-(optional)> <compress-more\|compres...` |
| `build-cache-file-append-used-strings` | · | · | · | · | · | Y | Y | `build-cache-file-append-used-strings` |
| `build-cache-file-cache` | · | · | · | · | Y | Y | Y | `build-cache-file-cache` |
| `build-cache-file-cache-campaign-second` | · | · | Y | Y | Y | Y | Y | `build-cache-file-cache-campaign-second <target-language> <minor-version-number> <platform> <...` |
| `build-cache-file-cache-custom` | · | · | Y | Y | Y | Y | Y | `build-cache-file-cache-custom <shared-manifest-list> <campaign-manifest-list>` |
| `build-cache-file-cache-language-version` | · | · | · | · | Y | Y | Y | `build-cache-file-cache-language-version <target-language> <minor-version-number>` |
| `build-cache-file-cache-multiplayer-only` | · | · | · | · | · | Y | Y | `build-cache-file-cache-multiplayer-only` |
| `build-cache-file-cache-shared-first` | · | · | Y | Y | Y | Y | Y | `build-cache-file-cache-shared-first <target-language> <minor-version-number> <platform> <ded...` |
| `build-cache-file-cache-shared-first-custom` | · | · | · | · | · | Y | Y | `build-cache-file-cache-shared-first-custom <target-language> <minor-version-number> <additio...` |
| `build-cache-file-cache-sounds` | · | · | Y | Y | Y | · | · | `build-cache-file-cache-sounds <platform> <target-language> <minor-version-number> <dedicated...` |
| `build-cache-file-cache-sounds-index` | · | · | Y | Y | Y | · | · | `build-cache-file-cache-sounds-index <scenario> <append> <sound-configuration> <platform>` |
| `build-cache-file-cache-version` | · | · | · | · | Y | · | · | `build-cache-file-cache-version <minor-version-number> <platform>` |
| `build-cache-file-custom` | · | · | · | · | Y | Y | Y | `build-cache-file-custom <scenario> [optimizable]` |
| `build-cache-file-dlc-package-from-manifest` | · | · | · | · | · | Y | Y | `build-cache-file-dlc-package-from-manifest <tag>` |
| `build-cache-file-for-cubemaps` | · | · | Y | Y | Y | Y | Y | `build-cache-file-for-cubemaps <scenario>` |
| `build-cache-file-generate-dlc-layout` | · | · | · | · | Y | · | · | `build-cache-file-generate-dlc-layout <map-name> <platform> <dedicated-server-(optional)> <us...` |
| `build-cache-file-generate-main-menu-layout` | · | · | · | · | Y | Y | Y | `build-cache-file-generate-main-menu-layout <map-name>` |
| `build-cache-file-generate-new-layout` | · | · | Y | Y | Y | Y | Y | `build-cache-file-generate-new-layout <map-name> <target-platform-(xbox360,-pc,-etc.)> <dedic...` |
| `build-cache-file-generate-used-string-table` | · | · | · | · | · | Y | Y | `build-cache-file-generate-used-string-table` |
| `build-cache-file-language` | · | · | · | · | Y | Y | Y | `build-cache-file-language <target-language> <scenario>` |
| `build-cache-file-language-version` | · | · | · | · | Y | Y | Y | `build-cache-file-language-version <target-language> <minor-version-number> <scenario>` |
| `build-cache-file-language-version-optimizable-use-sharing` | · | · | Y | Y | Y | Y | Y | `build-cache-file-language-version-optimizable-use-sharing <target-language> <minor-version-n...` |
| `build-cache-file-language-version-optimizable-use-sharing-nonewstringids` | · | · | · | · | · | Y | Y | `build-cache-file-language-version-optimizable-use-sharing-nonewstringids <target-language> <...` |
| `build-cache-file-language-version-sharing-main-menu` | · | · | · | · | Y | Y | Y | `build-cache-file-language-version-sharing-main-menu <target-language> <minor-version-number>...` |
| `build-cache-file-language-version-use-sharing` | · | · | · | · | · | Y | Y | `build-cache-file-language-version-use-sharing <target-language> <minor-version-number> <scen...` |
| `build-cache-file-link` | · | · | Y | Y | Y | Y | Y | `build-cache-file-link <scenario> <platform> <dedicated-server-(optional)>` |
| `build-cache-file-optimize` | · | · | Y | Y | Y | Y | Y | `build-cache-file-optimize <map-name>` |
| `build-cache-file-optimize-post-link` | · | · | Y | Y | Y | Y | Y | `build-cache-file-optimize-post-link <map-name>` |
| `build-cache-file-package` | · | · | · | · | Y | · | · | `build-cache-file-package <package-manifest>` |
| `build-cache-file-package-from-tag` | · | · | · | · | Y | · | · | `build-cache-file-package-from-tag <tag>` |
| `build-cache-file-pilot` | · | · | · | · | Y | Y | Y | `build-cache-file-pilot <scenario>` |
| `build-cache-file-profile` | · | · | Y | Y | Y | Y | Y | `build-cache-file-profile <scenario>` |
| `build-cache-file-use-sharing` | · | · | Y | Y | Y | Y | Y | `build-cache-file-use-sharing <scenario>` |
| `build-cache-file-version-use-sharing` | · | · | · | · | · | Y | Y | `build-cache-file-version-use-sharing <minor-version-number> <scenario>` |
| `build-imposter-cache-file` | · | · | · | · | Y | Y | Y | `build-imposter-cache-file <render-model-list-txt-file>` |
| `build-modular-cache-file` | · | · | · | · | · | Y | Y | `build-modular-cache-file <scenario> <global-tag-manifest>` |
| `build-resource-list` | Y | · | · | · | · | · | · | `build-resource-list <scenario-name>` |
| `dump-cache-file-header` | · | · | · | · | Y | · | · | `dump-cache-file-header <map-file>` |
| `dump-cache-file-header-info` | · | · | · | · | Y | · | · | `dump-cache-file-header-info <map-file>` |
| `dump-cache-file-section-info` | · | · | · | · | Y | Y | Y | `dump-cache-file-section-info <map-file>` |
| `generate-scenario-streaming-report` | · | · | · | · | · | Y | Y | `generate-scenario-streaming-report <scenario-tag> <csv-file>` |
| `generate-zone-set-streaming-report` | · | · | · | · | · | Y | Y | `generate-zone-set-streaming-report <scenario-tag> <zone-set> <csv-file>` |
| `prepare-dvd-cache-gestalts` | · | · | · | · | Y | Y | Y | `prepare-dvd-cache-gestalts <tag-list>` |
| `scenario-set-link-streamingdata` | · | · | · | · | · | Y | Y | `scenario-set-link-streamingdata <scenario-tag>` |
| `update-cache-file-cache` | · | · | · | · | Y | Y | Y | `update-cache-file-cache` |
| `update-cache-file-cache-campaign-only` | · | · | · | · | Y | · | · | `update-cache-file-cache-campaign-only <target-language> <minor-version-number>` |
| `update-cache-file-cache-shared-only` | · | · | · | · | Y | · | · | `update-cache-file-cache-shared-only <target-language> <minor-version-number>` |

## 2. Lightmapping ("Faux" GI), Cubemaps & Imposters (80 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `build-all-object-imposters` | · | · | · | · | · | · | Y | `build-all-object-imposters <source-oss-directory>` |
| `build-instance-imposter` | · | · | · | · | Y | Y | Y | `build-instance-imposter <source-oss-path/name>` |
| `build-instance-imposter-fullpath` | · | · | · | · | Y | Y | Y | `build-instance-imposter-fullpath <source-metadata-path> <stored-metadata-path>` |
| `build-object-imposter` | · | · | · | · | Y | Y | Y | `build-object-imposter <source-oss-path/name>` |
| `cubemap-farm` | · | · | · | · | Y | Y | Y | `cubemap-farm <scenario>` |
| `cubemap-farm-new` | · | · | Y | Y | · | · | · | `cubemap-farm-new <scenario> <branch>` |
| `cubemap_dynamic_generate` | · | · | · | · | · | · | Y | `cubemap_dynamic_generate <scenario>` |
| `cubemaps` | · | · | Y | Y | Y | Y | Y | `cubemaps <scenario> <input-folder>` |
| `dump-instance-imposter-budget` | · | · | · | · | Y | Y | Y | `dump-instance-imposter-budget <instance_imposter_definition>` |
| `faux-build-linear-textures-with-intensity-from-quadratic` | · | · | Y | Y | · | · | · | `faux-build-linear-textures-with-intensity-from-quadratic <scenario> <bsp-name>` |
| `faux-build-vmf-textures-from-quadratic` | · | · | · | · | Y | · | · | `faux-build-vmf-textures-from-quadratic <scenario> <bsp-name> <per-pixel> <per-vertex>` |
| `faux-compress-scenario-bitmaps-dxt5` | · | · | Y | Y | Y | · | · | `faux-compress-scenario-bitmaps-dxt5 <scenario> <bsp-name>` |
| `faux-farm-compression-merge` | · | · | Y | Y | Y | · | · | `faux-farm-compression-merge <scenario> <bsp-name>` |
| `faux-reorganize-mesh-for-analytical-lights` | · | · | · | · | Y | · | · | `faux-reorganize-mesh-for-analytical-lights <scenario> <bsp-name>` |
| `faux-test-build-pervertex-lightmaps-from-last-run` | · | · | Y | Y | Y | · | · | `faux-test-build-pervertex-lightmaps-from-last-run <scenario> <bsp-name>` |
| `faux-unit-tests` | · | · | Y | Y | Y | · | · | `faux-unit-tests` |
| `faux_atlaser` | · | · | · | · | · | Y | Y | `faux_atlaser <source-mesh-.x-file> <destination-mesh-.x-file> <max-stretch-(0-1)>` |
| `faux_check_forge_lightmap_space_requirements` | · | · | · | · | · | Y | Y | `faux_check_forge_lightmap_space_requirements <scenario>` |
| `faux_checkerboard` | · | · | Y | Y | Y | Y | Y | `faux_checkerboard <scenario> <bsp-name>` |
| `faux_data_sync` | · | · | Y | Y | Y | Y | Y | `faux_data_sync <scenario> <bsp-name> <packer-mode-[original\|new_draft\|new_high]> <force-re...` |
| `faux_data_sync_per_vertex_all` | · | · | Y | Y | Y | · | · | `faux_data_sync_per_vertex_all <scenario> <bsp-name>` |
| `faux_data_sync_with_settings` | · | · | · | · | · | Y | Y | `faux_data_sync_with_settings <scenario> <bsp-name> <force-re-atlas> <settings-tag-file>` |
| `faux_debug_dump_geometry` | · | · | · | · | Y | Y | Y | `faux_debug_dump_geometry <faux_debug_dump_geometry-path>` |
| `faux_debug_dump_lighting_info` | · | · | · | · | Y | Y | Y | `faux_debug_dump_lighting_info <scenario_structure_lighting_info-path>` |
| `faux_dxt_compression_speed_test` | · | · | · | · | · | Y | Y | `faux_dxt_compression_speed_test <use-high-quality>` |
| `faux_farm_begin` | · | · | Y | Y | Y | · | · | `faux_farm_begin <scenario> <bsp-name> <light-group-name> <quality-setting> <job-id> <analyti...` |
| `faux_farm_begin_per_vertex_all` | · | · | Y | Y | Y | · | · | `faux_farm_begin_per_vertex_all <scenario> <bsp-name> <light-group-name> <quality-setting> <j...` |
| `faux_farm_dillum` | · | · | Y | Y | Y | · | · | `faux_farm_dillum <blob-path> <client-index> <client-count>` |
| `faux_farm_dillum_merge` | · | · | Y | Y | Y | · | · | `faux_farm_dillum_merge <blob-path> <client-count>` |
| `faux_farm_extillum` | · | · | Y | Y | Y | · | · | `faux_farm_extillum <blob-path> <client-index> <client-count>` |
| `faux_farm_extillum_merge` | · | · | Y | Y | Y | · | · | `faux_farm_extillum_merge <blob-path> <client-count>` |
| `faux_farm_fgather` | · | · | Y | Y | Y | · | · | `faux_farm_fgather <blob-path> <client-index> <client-count>` |
| `faux_farm_fgather_merge` | · | · | Y | Y | Y | · | · | `faux_farm_fgather_merge <blob-path> <client-count>` |
| `faux_farm_finish` | · | · | Y | Y | Y | · | · | `faux_farm_finish <blob-path>` |
| `faux_farm_pcast` | · | · | Y | Y | Y | · | · | `faux_farm_pcast <blob-path> <client-index> <client-count>` |
| `faux_farm_pcast_merge` | · | · | Y | Y | Y | · | · | `faux_farm_pcast_merge <blob-path> <client-count>` |
| `faux_farm_radest` | · | · | Y | Y | Y | · | · | `faux_farm_radest <blob-path> <client-index> <client-count>` |
| `faux_farm_radest_extillum` | · | · | Y | Y | Y | · | · | `faux_farm_radest_extillum <blob-path> <client-index> <client-count>` |
| `faux_farm_radest_extillum_merge` | · | · | Y | Y | Y | · | · | `faux_farm_radest_extillum_merge <blob-path> <client-count>` |
| `faux_farm_radest_merge` | · | · | Y | Y | Y | · | · | `faux_farm_radest_merge <blob-path> <client-count>` |
| `faux_farm_relightmap_begin` | · | · | Y | Y | Y | · | · | `faux_farm_relightmap_begin <scenario> <bsp-name> <light-group-name> <quality-setting> <job-i...` |
| `faux_lightmap` | · | · | Y | Y | · | Y | Y | `faux_lightmap <scenario> <bsp-name> <suppress-lightmapper-dialog> <force-re-atlas>` |
| `faux_lightmap_attempt_lighting_relink` | · | · | · | · | · | Y | Y | `faux_lightmap_attempt_lighting_relink <scenario> <bsp-name> [force]` |
| `faux_lightmap_farm` | · | · | · | · | · | Y | Y | `faux_lightmap_farm <scenario> <bsp-name> <suppress-lightmapper-dialog> <force-re-atlas>` |
| `faux_lightmap_farm_for_all` | · | · | · | · | · | Y | Y | `faux_lightmap_farm_for_all <scenario> <bsp-name> <suppress-lightmapper-dialog> <force-re-atlas>` |
| `faux_lightmap_forge_model` | · | · | · | · | · | Y | Y | `faux_lightmap_forge_model <model> <force-re-atlas> <lightmap-base-resolution>` |
| `faux_lightmap_from_blob` | · | · | Y | Y | · | · | · | `faux_lightmap_from_blob <blob-name>` |
| `faux_lightmap_model` | · | · | · | · | · | Y | Y | `faux_lightmap_model <model> <suppress-lightmapper-dialog> <force-re-atlas>` |
| `faux_lightmap_with_settings` | · | · | · | · | · | Y | Y | `faux_lightmap_with_settings <scenario> <bsp-name> <suppress-lightmapper-dialog> <force-re-at...` |
| `faux_lightmap_with_settings_for_all` | · | · | · | · | · | Y | Y | `faux_lightmap_with_settings_for_all <scenario> <bsp-name> <suppress-lightmapper-dialog> <for...` |
| `faux_match` | · | · | Y | Y | Y | · | · | `faux_match <scenario> <bsp-name>` |
| `faux_packer` | · | · | · | · | · | Y | Y | `faux_packer <source-mesh-.x-file> <destination-mesh-.x-file> <texture-width> <texture-height...` |
| `faux_perform_texture_analysis` | · | · | · | · | · | Y | Y | `faux_perform_texture_analysis <scenario> <zone-set-name> <update-scenario-tag> <create-snaps...` |
| `faux_settings` | · | · | · | · | · | Y | Y | `faux_settings <settings-file-path-(relative-to-tag-directory)>` |
| `faux_stats` | · | · | Y | Y | Y | · | · | `faux_stats <scenario>` |
| `faux_update_forge_lightmaps` | · | · | · | · | · | Y | Y | `faux_update_forge_lightmaps <changelist-number>` |
| `faux_update_model_lightmaps` | · | · | · | · | · | Y | Y | `faux_update_model_lightmaps <check-out-and-update-lightmaps> <changelist-number>` |
| `faux_x_to_obj` | · | · | · | · | · | Y | Y | `faux_x_to_obj <source-mesh-.x-file> <destination-.obj-file>` |
| `imposter_object_generate` | · | · | · | · | · | · | Y | `imposter_object_generate <scenario> <path_to_list_of_files-path>` |
| `imposter_structure_generate` | · | · | · | · | · | · | Y | `imposter_structure_generate <scenario>` |
| `instance-imposter-farm` | · | · | · | · | Y | Y | Y | `instance-imposter-farm <scenario> <bsp-name>` |
| `lightmap-farm` | · | Y | Y | Y | Y | Y | Y | `lightmap-farm <scenario> <bsp-name> <light-group> <quality-setting> <relightmap> <subchart-o...` |
| `lightmap-farm-debug` | · | · | Y | Y | Y | Y | Y | `lightmap-farm-debug <scenario> <bsp-name> <light-group> <quality-setting> <relightmap> <subc...` |
| `lightmap-farm-per-vertex` | · | · | Y | Y | Y | Y | Y | `lightmap-farm-per-vertex <scenario> <bsp-name> <light-group> <quality-setting>` |
| `lightmap-farm-update-sql` | · | Y | · | · | · | · | · | `lightmap-farm-update-sql <scenario-directory> <bsp-name> <sql_record_id>` |
| `lightmap-rendermodel` | · | Y | · | · | · | · | · | `lightmap-rendermodel <render-model>` |
| `lightmaps` | Y | Y | · | · | · | · | · | `lightmaps <scenario> <bsp-name> <quality-setting>` |
| `lightmaps-debug` | · | Y | · | · | · | · | · | `lightmaps-debug <scenario> <bsp-name> <quality-setting> <begin-light-index> <end-light-index>` |
| `lightmaps-farm-merge` | · | Y | · | · | · | · | · | `lightmaps-farm-merge <scenario> <bsp-name> <worker-count>` |
| `lightmaps-farm-worker` | · | Y | · | · | · | · | · | `lightmaps-farm-worker <scenario> <bsp-name> <quality-setting> <worker-index> <worker-count>` |
| `local-lightmap-checker-board` | · | · | · | · | Y | · | · | `local-lightmap-checker-board <scenario> <bsp-name>` |
| `object-imposter-farm` | · | · | · | · | · | Y | Y | `object-imposter-farm <model_path>` |
| `process-imposter` | · | · | · | · | Y | Y | Y | `process-imposter <source-oss-path/name>` |
| `process-imposters` | · | · | · | · | Y | Y | Y | `process-imposters <snapshot-directory>` |
| `process-imposters-multiprocess` | · | · | · | · | · | · | Y | `process-imposters-multiprocess <snapshot-directory> <initial-starting-index> <total-process-...` |
| `process-map-instance-imposters` | · | · | · | · | · | · | Y | `process-map-instance-imposters <directory-containing-the-oss-and-tiff-files-to-process>` |
| `prt-simulation` | · | Y | · | · | · | · | · | `prt-simulation <render-model>` |
| `scenario-set-link-lightmap` | · | · | Y | Y | Y | Y | Y | `scenario-set-link-lightmap <scenario-tag>` |
| `structure-with-lightmap-matching` | · | · | Y | Y | · | · | · | `structure-with-lightmap-matching <ass-file>` |
| `update-instance-imposter` | · | · | · | · | Y | Y | Y | `update-instance-imposter <instance-imposter-tag>` |

## 3. Structure BSP, Collision & Physics (40 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `analyze-havok-collision-filters` | · | · | · | · | · | Y | Y | `analyze-havok-collision-filters <root-path>` |
| `bulk-collision` | · | Y | Y | Y | Y | · | · | `bulk-collision <jmi-file>` |
| `bulk-physics` | · | Y | Y | Y | Y | · | · | `bulk-physics <jmi-file>` |
| `collision` | · | Y | Y | Y | Y | · | · | `collision <source-directory>` |
| `collision-geometry` | Y | · | · | · | · | · | · | `collision-geometry <source-directory> [fix-phantom-bsp]` |
| `copy-detail-objects` | Y | · | · | · | · | · | · | `copy-detail-objects <source scenario> <destination scenario>` |
| `decorator-set-link-render-model` | · | · | Y | Y | Y | Y | Y | `decorator-set-link-render-model <decorator-set> <base-render-model> <lod-1-render-model> <lo...` |
| `export-structure-mesh` | · | · | Y | Y | · | Y | Y | `export-structure-mesh <structure_bsp> <export-name-prefix> <options>` |
| `export-structure-mesh-obj` | Y | · | Y | Y | Y | Y | Y | `export-structure-mesh-obj <scenario>` |
| `extract-collision-data` | · | Y | · | · | · | · | · | `extract-collision-data <collision_model>` |
| `extract-physics-data` | · | Y | · | · | · | · | · | `extract-physics-data <physics_model>` |
| `extract-structure-data` | · | Y | · | · | · | · | · | `extract-structure-data <scenario_structure_bsp>` |
| `import-decorator-set` | · | Y | · | · | · | · | · | `import-decorator-set <jmi-file>` |
| `midnight-analyze-bsp-tag-memory` | · | · | · | · | · | Y | Y | `midnight-analyze-bsp-tag-memory <scenario> <structure-bsp>` |
| `monitor-structures` | · | Y | Y | Y | · | · | · | `monitor-structures` |
| `old-physics` | · | Y | Y | Y | Y | · | · | `old-physics <source-directory>` |
| `physics` | Y | Y | Y | Y | Y | · | · | `physics <source-directory>` |
| `rebuild-structure-audibility` | · | Y | Y | Y | Y | · | · | `rebuild-structure-audibility <structure>` |
| `render-decorators` | · | · | Y | Y | Y | · | · | `render-decorators <source-directory>` |
| `structure` | Y | Y | Y | Y | · | · | · | `structure <ass-file>` |
| `structure-analyze` | · | Y | · | · | · | · | · | `structure-analyze <scenario_structure_bsp>` |
| `structure-breakable-surfaces` | Y | · | · | · | · | · | · | `structure-breakable-surfaces <bsp-name>` |
| `structure-compatible` | · | Y | · | · | · | · | · | `structure-compatible <scenario-directory> <bsp-name>` |
| `structure-compatible-from-jms` | · | Y | · | · | · | · | · | `structure-compatible-from-jms <jms-file>` |
| `structure-design` | · | · | Y | Y | · | · | · | `structure-design <ass-file>` |
| `structure-dump-instance-physics-stats` | · | · | · | · | Y | · | · | `structure-dump-instance-physics-stats <structure-bsp>` |
| `structure-from-jms` | · | Y | · | · | · | · | · | `structure-from-jms <jms-file> [verbose?]` |
| `structure-import-farm` | · | · | · | · | Y | Y | Y | `structure-import-farm <scenario> [lighting_info] [update_imposters] <structure-pieces>` |
| `structure-import-farm-debug` | · | · | · | · | Y | Y | Y | `structure-import-farm-debug <scenario> [use_test_farm] [lighting_info] [use_test_farm] <stru...` |
| `structure-lens-flares` | Y | · | · | · | · | · | · | `structure-lens-flares <bsp-name>` |
| `structure-new` | · | Y | · | · | · | · | · | `structure-new <scenario-directory> <bsp-name> [verbose?]` |
| `structure-new-from-ass` | · | Y | · | · | · | · | · | `structure-new-from-ass <ass-file> [verbose?]` |
| `structure-plane-debug` | · | Y | Y | Y | · | · | · | `structure-plane-debug <ass-file>` |
| `structure-plane-debug-generate` | · | Y | Y | Y | · | · | · | `structure-plane-debug-generate <ass-file>` |
| `structure-reparameterize` | · | · | Y | Y | Y | · | · | `structure-reparameterize <scenario-directory> <bsp-name>` |
| `structure-reparameterize-subchart` | · | · | Y | Y | Y | · | · | `structure-reparameterize-subchart <scenario-directory> <bsp-name> <regular-or-subchart>` |
| `structure-seams` | · | · | Y | Y | · | · | · | `structure-seams <scenario-directory>` |
| `structure-slam` | · | · | Y | Y | · | · | · | `structure-slam <scenario-directory> <bsp-name> <bitmap-prefix>` |
| `structure-verbose` | · | · | Y | Y | · | · | · | `structure-verbose <ass-file>` |
| `structures-from-scenario` | · | · | Y | Y | · | · | · | `structures-from-scenario <scenario>` |

## 4. Models, FBX / JMS / ASS / GR2 & Bulk Import (67 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `bulk-import-crates` | · | Y | Y | Y | Y | · | · | `bulk-import-crates <jmi-file>` |
| `bulk-import-crates-draft` | · | · | Y | Y | Y | · | · | `bulk-import-crates-draft <jmi-file>` |
| `bulk-import-crates-folder` | · | Y | Y | Y | Y | · | · | `bulk-import-crates-folder <source-directory>` |
| `bulk-import-crates-folder-draft` | · | · | Y | Y | Y | · | · | `bulk-import-crates-folder-draft <source-directory>` |
| `bulk-import-model-folder` | · | Y | Y | Y | Y | · | · | `bulk-import-model-folder <source-directory>` |
| `bulk-import-model-folder-draft` | · | · | Y | Y | Y | · | · | `bulk-import-model-folder-draft <source-directory>` |
| `bulk-import-models` | · | Y | Y | Y | Y | · | · | `bulk-import-models <jmi-file>` |
| `bulk-import-models-draft` | · | · | Y | Y | Y | · | · | `bulk-import-models-draft <jmi-file>` |
| `bulk-import-scenery` | · | Y | Y | Y | Y | · | · | `bulk-import-scenery <jmi-file>` |
| `bulk-import-scenery-draft` | · | · | Y | Y | Y | · | · | `bulk-import-scenery-draft <jmi-file>` |
| `bulk-import-scenery-folder` | · | Y | Y | Y | Y | · | · | `bulk-import-scenery-folder <source-directory>` |
| `bulk-import-scenery-folder-draft` | · | · | Y | Y | Y | · | · | `bulk-import-scenery-folder-draft <source-directory>` |
| `bulk-render` | · | Y | Y | Y | Y | · | · | `bulk-render <jmi-file>` |
| `bulk-render-final` | · | · | Y | Y | Y | · | · | `bulk-render-final <jmi-file>` |
| `cache-asset-depot-thumbnails` | · | · | Y | Y | Y | Y | Y | `cache-asset-depot-thumbnails <tag-file>` |
| `cache-asset-depot-thumbnails-from-directory` | · | · | Y | Y | Y | Y | Y | `cache-asset-depot-thumbnails-from-directory <tag-directory>` |
| `cache-asset-depot-thumbnails-list` | · | · | Y | Y | Y | Y | Y | `cache-asset-depot-thumbnails-list <tag-list>` |
| `count-all-class-sounds` | · | Y | Y | Y | Y | · | · | `count-all-class-sounds <root-path>` |
| `count-class-looping-sounds` | · | · | · | · | Y | · | · | `count-class-looping-sounds <sound-class>` |
| `count-class-sounds` | · | Y | Y | Y | Y | · | · | `count-class-sounds <sound-class>` |
| `create-pruned-render-model` | · | · | · | · | · | Y | Y | `create-pruned-render-model <model-file-(referencing-the-complete-render-model)> <pruned-rend...` |
| `dump-render-method-options` | · | · | Y | Y | Y | Y | Y | `dump-render-method-options` |
| `export-render-model-mesh` | · | · | Y | Y | Y | · | · | `export-render-model-mesh <render-model> <output-mesh-file>` |
| `extract-render-data` | · | Y | Y | Y | Y | · | · | `extract-render-data <render-model>` |
| `fbx-to-ass` | · | Y | Y | Y | · | · | · | `fbx-to-ass <fbx> <ass>` |
| `fbx-to-gr2` | · | · | · | · | Y | Y | Y | `fbx-to-gr2 <fbx-file> <json-file> <gr2-file> <json-recreation-flag>` |
| `fbx-to-jma` | Y | Y | Y | Y | · | · | · | `fbx-to-jma <fbx> <jma> <Start-frame> <Last-frame>` |
| `fbx-to-jmi` | · | Y | Y | Y | · | · | · | `fbx-to-jmi <fbx> <jmi>` |
| `fbx-to-jms` | Y | Y | Y | Y | · | · | · | `fbx-to-jms <render,collision,physics-or-all> <fbx> <jms>` |
| `find-model-bitmaps-by-size` | · | · | · | · | Y | Y | Y | `find-model-bitmaps-by-size <model-compare-op> <model-size> <bitmap-compare-op> <bitmap-width...` |
| `fix-model-materials` | · | Y | · | · | · | · | · | `fix-model-materials <root-directory> <material-name>` |
| `fix_model_materials` | · | · | Y | Y | Y | Y | Y | `fix_model_materials <root-directory> <material-name>` |
| `fp-model-animations` | · | Y | Y | Y | Y | · | · | `fp-model-animations <source-directory> <character-directory> <weapon-directory>` |
| `fp-model-animations-reimport-all` | · | · | Y | Y | Y | · | · | `fp-model-animations-reimport-all <source-directory> <character-directory> <weapon-directory>` |
| `fp-model-animations-reset` | · | · | Y | Y | Y | · | · | `fp-model-animations-reset <source-directory> <character-directory> <weapon-directory>` |
| `fp-model-animations-uncompressed` | · | · | Y | Y | Y | · | · | `fp-model-animations-uncompressed <source-directory> <character-directory> <weapon-directory>` |
| `fp-model-animations-verbose` | · | · | Y | Y | Y | · | · | `fp-model-animations-verbose <source-directory> <character-directory> <weapon-directory>` |
| `gr2-to-json` | · | · | · | · | Y | Y | Y | `gr2-to-json <gr2-file> <json-file>` |
| `import-particle-model` | · | Y | Y | Y | Y | · | · | `import-particle-model <jmi-file>` |
| `merge-scenery` | Y | · | · | · | · | · | · | `merge-scenery <source scenario> <destination scenario>` |
| `model` | Y | · | · | · | · | · | · | `model <source-directory> [use-halo2-permutation-lod-selection-logic?]` |
| `model-analyze` | · | · | · | · | · | Y | Y | `model-analyze <model> <variation-subset-or-summary> <output2csv>` |
| `model-animation-count` | · | Y | · | · | · | · | · | `model-animation-count <source-directory>` |
| `model-animation-reset-compression` | · | Y | Y | Y | Y | · | · | `model-animation-reset-compression <model-animation-graph>` |
| `model-animation-status` | · | Y | Y | Y | Y | Y | Y | `model-animation-status <source-directory>` |
| `model-animations` | · | Y | Y | Y | Y | · | · | `model-animations <source-directory>` |
| `model-animations-force-medium` | · | · | · | · | Y | · | · | `model-animations-force-medium <source-directory>` |
| `model-animations-force-rough` | · | · | · | · | Y | · | · | `model-animations-force-rough <source-directory>` |
| `model-animations-reimport-all` | · | · | Y | Y | Y | · | · | `model-animations-reimport-all <source-directory>` |
| `model-animations-reset` | · | · | Y | Y | Y | · | · | `model-animations-reset <source-directory>` |
| `model-animations-uncompressed` | · | · | Y | Y | Y | · | · | `model-animations-uncompressed <source-directory>` |
| `model-animations-verbose` | · | · | Y | Y | Y | · | · | `model-animations-verbose <source-directory>` |
| `monitor-models` | · | Y | Y | Y | Y | · | · | `monitor-models` |
| `monitor-models-draft` | · | · | Y | Y | Y | · | · | `monitor-models-draft` |
| `muffin-link-render-model` | · | · | Y | Y | Y | Y | Y | `muffin-link-render-model <muffin> <render-model>` |
| `process-class-looping-sounds` | · | · | · | · | Y | · | · | `process-class-looping-sounds <sound-class> <command> <value> [checkout_tags]` |
| `process-class-sounds` | · | · | · | · | Y | · | · | `process-class-sounds <sound-class> <command> <value> [checkout_tags]` |
| `reimport-model-animations` | · | Y | Y | Y | Y | · | · | `reimport-model-animations` |
| `render` | · | Y | Y | Y | Y | · | · | `render <source-directory> <final-or-draft>` |
| `render-accurate` | · | · | Y | Y | Y | · | · | `render-accurate <source-directory> <final-or-draft>` |
| `render-model-analyze` | · | · | Y | Y | Y | Y | Y | `render-model-analyze <render-model>` |
| `render-overwrite` | · | · | Y | Y | Y | · | · | `render-overwrite <source-directory> <final-or-draft>` |
| `render-pda` | · | · | · | Y | · | · | · | `render-pda <source-directory>` |
| `render-sky` | · | · | Y | Y | Y | · | · | `render-sky <source-directory>` |
| `render-verbose` | · | · | Y | Y | Y | · | · | `render-verbose <source-directory> <final-or-draft>` |
| `set-sound-class` | · | Y | Y | Y | Y | · | · | `set-sound-class <source-directory> <path-spec> <new-sound-class> [checkout_tags]` |
| `sound-looping-scenery` | · | Y | Y | Y | Y | · | · | `sound-looping-scenery <source-directory> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-su...` |

## 5. Animation & Cinematics (9 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `animations` | Y | · | · | · | · | · | · | `animations <source-directory>` |
| `build-animation-database` | · | · | Y | Y | Y | Y | Y | `build-animation-database` |
| `camera-track` | Y | Y | Y | Y | Y | Y | Y | `camera-track <source-file> [xsync]` |
| `dump-animated-node-data` | · | · | · | · | · | Y | Y | `dump-animated-node-data` |
| `dump-cinematics-script` | · | · | · | · | · | Y | Y | `dump-cinematics-script <cinematic> [open_script] [all_scenario]: Writes cinematics script to...` |
| `rebucket-animation-resources` | · | · | · | · | Y | Y | Y | `rebucket-animation-resources` |
| `report-anim-frame-events-to-file` | · | · | · | · | · | Y | Y | `report-anim-frame-events-to-file <source-directory> <output-file-name>` |
| `scenario-empty-cinematics` | · | · | Y | Y | Y | Y | Y | `scenario-empty-cinematics <scenario>` |
| `write-animation-stats-to-file` | · | · | · | · | · | Y | Y | `write-animation-stats-to-file <source-directory> <output-file-name>` |

## 6. Bitmaps, Procedural Maps & Shaders (63 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `analyze-shader` | · | · | · | · | Y | Y | Y | `analyze-shader <tag-containing-render-method>` |
| `analyze-shaders` | · | · | Y | Y | Y | Y | Y | `analyze-shaders` |
| `atlas-bitmaps` | · | · | · | · | · | Y | Y | `atlas-bitmaps` |
| `bitmap` | Y | · | · | · | · | · | · | `bitmap <source-file> [2d\|3d\|cubemaps\|sprites\|interface] [debug-plate?]` |
| `bitmap_single` | · | · | Y | Y | Y | · | · | `bitmap_single <image-file>` |
| `bitmaps` | Y | Y | Y | Y | Y | Y | Y | `bitmaps <source-directory> [xsync]` |
| `bitmaps-debug` | · | · | Y | Y | Y | Y | Y | `bitmaps-debug <source-directory> [xsync]` |
| `bitmaps-with-type` | · | · | Y | Y | Y | Y | Y | `bitmaps-with-type <source-directory> <type> [xsync]` |
| `build-convolution-map` | · | Y | · | · | · | · | · | `build-convolution-map <tiff-file> <passes> <blur-subpasses> <e> <scale>` |
| `build-gradient-map` | · | Y | · | · | · | · | · | `build-gradient-map <tiff-file> <width> <height> <exponent> <options>` |
| `build-noise-map` | · | Y | · | · | · | · | · | `build-noise-map <tiff-file> <width> <height> <low-freq-skip> <high-freq-skip> <roughness> <b...` |
| `build-plasma-control-map` | · | Y | · | · | · | · | · | `build-plasma-control-map <tiff-file> <k> <e>` |
| `build-quadratic-map` | · | Y | · | · | · | · | · | `build-quadratic-map <tiff-file>` |
| `build-trace-map` | · | Y | · | · | · | · | · | `build-trace-map <tiff-file> <options> <time-bias> <time-scale> <min-delta-time> <max-delta-t...` |
| `check-shaders` | Y | · | · | · | · | · | · | `check-shaders <root-directory>` |
| `compile-shader` | · | · | Y | Y | Y | Y | Y | `compile-shader <render-method>` |
| `compile-shaders` | Y | · | · | · | · | · | · | `compile-shaders <xbox1\|xbox1_debug\|dx11\|dx11_debug> <fx\|psh\|vsh\|all>` |
| `convert-pc-bitmap` | · | · | · | Y | · | · | · | `convert-pc-bitmap <tag-name> <flags-(optional:-fromxenon)>` |
| `convert-pc-bitmaps` | · | · | Y | Y | · | · | · | `convert-pc-bitmaps` |
| `convert-pixel-shaders` | · | Y | · | · | · | · | · | `convert-pixel-shaders` |
| `convert-tiff-to-targa` | · | · | · | · | Y | Y | Y | `convert-tiff-to-targa <input-tiff-file> <output-targa-file>` |
| `convert-tiled-tiff` | · | Y | Y | Y | Y | Y | Y | `convert-tiled-tiff <input-tiff-file> <output-tiff-file>` |
| `dump-tiff-to-header` | · | Y | Y | Y | Y | Y | Y | `dump-tiff-to-header <quantization-factor> <tiff-file> <constant-prefix-string> <output-file>` |
| `export-bitmap-dds` | · | Y | Y | Y | Y | Y | Y | `export-bitmap-dds <bitmap-tag> <output-path-prefix>` |
| `export-bitmap-pfm` | · | · | Y | Y | Y | Y | Y | `export-bitmap-pfm <bitmap-tag> <output-path-prefix>` |
| `export-bitmap-tga` | · | Y | Y | Y | Y | Y | Y | `export-bitmap-tga <bitmap-tag> <output-path-prefix>` |
| `export-bitmaps-single` | · | · | · | · | · | Y | Y | `export-bitmaps-single <bitmap>` |
| `export-dxt5-array-from-bitmap-array` | · | · | Y | Y | · | Y | Y | `export-dxt5-array-from-bitmap-array <bitmap-tag> <output-path-prefix>` |
| `export-xenon-bitmap-pfm` | · | · | Y | Y | · | Y | Y | `export-xenon-bitmap-pfm <bitmap-tag> <output-path-prefix>` |
| `fix-compressed-bitmap` | · | · | · | Y | · | · | · | `fix-compressed-bitmap <-nomips-(optional)> <bitmap> <data-path-(used-when-floatmap-data-is-m...` |
| `fix-compressed-bitmaps` | · | · | Y | Y | · | · | · | `fix-compressed-bitmaps <data-path-(used-when-floatmap-data-is-missing-in-tag)>` |
| `force-compile-and-xsync-shader` | · | · | · | · | · | Y | Y | `force-compile-and-xsync-shader <render-method>` |
| `generate-explicit-shader` | · | · | Y | Y | Y | · | · | `generate-explicit-shader <platform> <shader> <-debug-(optional)> <-pdb-path=<the_path>-(opti...` |
| `generate-mathematical-bitmap` | · | · | · | · | · | Y | Y | `generate-mathematical-bitmap <bitmap-type> <output-file> <texture-size>` |
| `generate-shared-shaders` | · | · | Y | Y | Y | · | · | `generate-shared-shaders <platform> <render-method-definition> <-debug-(optional)> <-pdb-path...` |
| `generate-specified-template` | · | · | Y | Y | Y | · | · | `generate-specified-template <platform> <render-method-definition> <template-name> <-debug-(o...` |
| `generate-strings-bitmap` | · | · | · | · | · | Y | Y | `generate-strings-bitmap <text-description-file-for-localized-strings>` |
| `generate-templates` | · | · | Y | Y | Y | Y | Y | `generate-templates <render-method-definition>` |
| `generate-templates-binary-from-text-file` | · | · | Y | Y | Y | Y | Y | `generate-templates-binary-from-text-file <render-method-definition-(tag)> <template-text-lis...` |
| `generate-templates-farm` | · | · | Y | Y | Y | Y | Y | `generate-templates-farm <render-method-definition> <client-index> <total-client-count> <shad...` |
| `generate-templates-from-tag` | · | · | Y | Y | Y | Y | Y | `generate-templates-from-tag <tag-file>` |
| `generate-templates-from-tag-list` | · | · | Y | Y | Y | Y | Y | `generate-templates-from-tag-list <tag-list-file>` |
| `generate-templates-from-text-template-list` | · | · | Y | Y | Y | Y | Y | `generate-templates-from-text-template-list <render-method-definition> <template-text-list-file>` |
| `generate-templates-partial` | · | · | Y | Y | · | · | · | `generate-templates-partial <render-method-definition> <platform> <template-name>` |
| `import-bitmap-folder-as-single-tag` | · | · | Y | Y | Y | · | · | `import-bitmap-folder-as-single-tag <source_directory>` |
| `import-xenon-bitmap-array-from-pfm` | · | · | Y | Y | · | Y | Y | `import-xenon-bitmap-array-from-pfm <input-folder> <pfm-root-name> <number-of-pfms> <output-p...` |
| `inspect-shader` | · | · | Y | Y | Y | Y | Y | `inspect-shader <render-method>` |
| `material-shaders` | · | · | · | · | · | Y | Y | `material-shaders [force] [bank] [branch] [single] <shader-build-parameters>` |
| `material-shaders-farm` | · | · | · | · | · | Y | Y | `material-shaders-farm <UPDB-path>` |
| `monitor-bitmaps` | · | Y | Y | Y | Y | Y | Y | `monitor-bitmaps` |
| `monitor-data-and-tags-bitmaps` | · | Y | · | · | · | · | · | `monitor-data-and-tags-bitmaps` |
| `plate` | Y | Y | Y | Y | Y | Y | Y | `plate <source-directory>` |
| `plate-raw` | · | · | Y | Y | Y | Y | Y | `plate-raw <source-directory>` |
| `reimport-bitmaps-list` | · | · | Y | Y | Y | Y | Y | `reimport-bitmaps-list <list> [xsync]` |
| `reimport-bitmaps-single` | · | · | Y | Y | Y | Y | Y | `reimport-bitmaps-single <bitmap> <type> [xsync] [quick_preview]` |
| `shader` | · | · | Y | Y | Y | Y | Y | `shader <shader>` |
| `shaders` | · | · | Y | Y | Y | Y | Y | `shaders <UPDB-path>` |
| `shaders-farm` | · | · | Y | Y | Y | Y | Y | `shaders-farm <shader-symbols-path>` |
| `strip-bitmaps-source` | · | · | Y | Y | Y | Y | Y | `strip-bitmaps-source` |
| `templates` | · | · | · | · | · | Y | Y | `templates <structure-templates-output-file>` |
| `vertex-shader` | · | Y | · | · | · | · | · | `vertex-shader <platform> <src-platform> <shader>` |
| `vertex-shaders` | · | Y | · | · | · | · | · | `vertex-shaders <platform> <src-platform>` |
| `video-from-bitmaps` | · | · | Y | Y | Y | Y | Y | `video-from-bitmaps <output-name> <source-directory> <frame-rate> <seconds>` |

## 7. Audio, FMOD & Dialogue (36 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `count-looping-sound-tags` | · | · | · | · | Y | · | · | `count-looping-sound-tags <root-path>` |
| `count-sound-tags` | · | Y | Y | Y | Y | · | · | `count-sound-tags <root-path>` |
| `dialogue-globals-import` | · | Y | Y | Y | Y | Y | Y | `dialogue-globals-import` |
| `dialogue-import` | · | Y | Y | Y | Y | Y | Y | `dialogue-import <root-directory>` |
| `dump-uncompressed-sounds` | · | Y | · | · | · | · | · | `dump-uncompressed-sounds <root-path>` |
| `export-fmod-banks` | · | · | Y | Y | Y | · | · | `export-fmod-banks <csv-file.> <platform> <bank-type> <-bank:suffix-where-suffix-is-a-fmod-ba...` |
| `export-sounds-to-fsb` | Y | · | · | · | · | · | · | `export-sounds-to-fsb sound\sfx` |
| `find-dialogue` | Y | · | · | · | · | · | · | `find-dialogue <dialogue tag> <directory>` |
| `import-dialogue-data` | · | · | · | · | · | Y | Y | `import-dialogue-data <source-directory> <is-external-source>` |
| `mission-dialogue-import` | · | Y | Y | Y | Y | Y | Y | `mission-dialogue-import <root-directory>` |
| `process-looping-sounds` | · | · | · | · | Y | · | · | `process-looping-sounds <source-directory> <path-spec> <command> <value> [checkout_tags]` |
| `process-sounds` | Y | Y | Y | Y | Y | · | · | `process-sounds <source-directory> <path-spec> <command> <value> [checkout_tags]` |
| `process-sounds-bounds` | · | · | Y | Y | Y | · | · | `process-sounds-bounds <source-directory> <path-spec> <command> <lower-bound> <upper-bound> [...` |
| `process-sounds-check-language-sizes` | · | · | · | · | Y | · | · | `process-sounds-check-language-sizes <root-path>` |
| `reimport-sounds` | · | Y | Y | Y | Y | · | · | `reimport-sounds <source-directory> <compressor> <downmix> <import-facial-animation> <type> <...` |
| `reimport-sounds-for-senario` | · | · | Y | Y | Y | · | · | `reimport-sounds-for-senario <scenario> <compressor> <downmix> <import-facial-animation> <typ...` |
| `reimport-sounds-single` | · | Y | Y | Y | Y | · | · | `reimport-sounds-single <source-file> <compressor> <downmix> <import-facial-animation> <type>...` |
| `reimport-sounds-to-opus` | · | Y | · | · | · | · | · | `reimport-sounds-to-opus <source-directory>` |
| `reimport-sounds-to-opus-single` | · | Y | · | · | · | · | · | `reimport-sounds-to-opus-single <source-directory>` |
| `report-invalid-multilingual-sounds` | · | · | · | Y | · | · | · | `report-invalid-multilingual-sounds <source-directory,-tag,-senario-or-csv-file.> <append>` |
| `report-missing-sounds` | · | · | Y | Y | Y | · | · | `report-missing-sounds <source-directory,-tag,-senario-or-csv-file.> <append>` |
| `report-sounds` | · | · | Y | Y | Y | · | · | `report-sounds <source-directory,-tag,-senario-or-csv-file.> <append> <compression> <platform>` |
| `report-sounds-tags` | · | · | Y | Y | Y | · | · | `report-sounds-tags <source-directory,-tag,-senario-or-csv-file.> <append>` |
| `sound-export` | · | · | Y | Y | Y | · | · | `sound-export <sound-tag-name> <export-directory-root>` |
| `sound-looping` | · | Y | Y | Y | Y | · | · | `sound-looping <source-directory> <type> <master-track> <-bank:suffix-where-suffix-is-a-fmod-...` |
| `sound-multi-layer` | · | Y | Y | Y | Y | · | · | `sound-multi-layer <source-directory> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-suffix...` |
| `sound-single` | · | Y | Y | Y | Y | · | · | `sound-single <source-file> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-suffix-(optional)>` |
| `sound-test` | · | · | Y | Y | Y | · | · | `sound-test <sound-tag-root> <maximum-concurrent-sounds> <maximum-continuous-permutations>` |
| `sounds` | Y | · | · | · | · | · | · | `sounds <directory-name> <xbox\|wav\|ogg> [ogg_only_value_flag<quality or bitrate>]` |
| `sounds-by-type` | Y | · | · | · | · | · | · | `sounds-by-type <directory-name> <type> <round to 64 samples?>` |
| `sounds-music` | · | Y | Y | Y | · | · | · | `sounds-music <source-directory> <type> <bank>` |
| `sounds-one-shot` | · | Y | Y | Y | Y | · | · | `sounds-one-shot <source-directory> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-suffix-(...` |
| `sounds-single-layer` | · | Y | Y | Y | Y | · | · | `sounds-single-layer <source-directory> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-suff...` |
| `sounds-single-mixed` | · | Y | Y | Y | Y | · | · | `sounds-single-mixed <source-directory> <type> <-bank:suffix-where-suffix-is-a-fmod-bank-suff...` |
| `verify-sound-folder` | · | Y | · | · | · | · | · | `verify-sound-folder <root-path>` |
| `zero-sounds-samples` | · | · | Y | Y | Y | · | · | `zero-sounds-samples` |

## 8. Strings, Fonts & Localization (22 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `analyze-font` | · | · | Y | Y | Y | Y | Y | `analyze-font <font-file>` |
| `analyze-font-table` | · | · | Y | Y | Y | Y | Y | `analyze-font-table <font-table-to-analyze>` |
| `analyze-fonts` | · | · | Y | Y | Y | Y | Y | `analyze-fonts` |
| `dump-cache-resource-gestalt-file-locations` | · | · | Y | Y | Y | Y | Y | `dump-cache-resource-gestalt-file-locations <cache-resource-gestalt>` |
| `dump-enhanced-cache-resource-gestalt-file-locations` | · | · | · | · | · | Y | Y | `dump-enhanced-cache-resource-gestalt-file-locations <gestalt_dir> <map_dir> <output_file>` |
| `export-windows-font` | · | Y | Y | Y | Y | Y | Y | `export-windows-font <output-directory> <font-file-(optional)> <typeface-name> <point-size>` |
| `extract-unicode-strings` | · | Y | Y | Y | Y | Y | Y | `extract-unicode-strings <multilingual_unicode_string_list>` |
| `font-package` | · | · | Y | Y | Y | Y | Y | `font-package <font-table-to-package>` |
| `generate-fallback-font` | · | · | Y | Y | Y | Y | Y | `generate-fallback-font <font-file>` |
| `hud-messages` | Y | · | · | · | · | · | · | `hud-messages <path> [scenario-name]` |
| `monitor-strings` | · | · | Y | Y | Y | Y | Y | `monitor-strings` |
| `multiplayer-generate-all-string-lists` | · | · | · | · | Y | Y | Y | `multiplayer-generate-all-string-lists <output_folder>` |
| `new-strings` | · | Y | · | · | · | · | · | `new-strings <source-directory>` |
| `replace-font-char` | · | Y | · | · | · | · | · | `replace-font-char <font-file> <tiff-file> <utf16-code>` |
| `strings` | · | · | Y | Y | Y | Y | Y | `strings <source-directory>` |
| `strings-clean` | · | · | · | · | · | Y | Y | `strings-clean <source-directory>` |
| `strings-localized` | · | · | Y | Y | Y | Y | Y | `strings-localized <source-directory>` |
| `unicode-strings` | Y | · | · | · | · | · | · | `unicode-strings <source-directory>` |
| `unicodedata` | · | · | Y | Y | · | · | · | `unicodedata <src-file> <dst-file>` |
| `upgrade-font-package` | · | · | Y | Y | Y | · | · | `upgrade-font-package <font-package-to-upgrade>` |
| `windows-font` | Y | Y | Y | Y | Y | Y | Y | `windows-font <font-file> <icon-folder> <-ea:n-where-n-is-a-number-(optional)>` |
| `windows-font-from-settings` | · | · | Y | Y | Y | Y | Y | `windows-font-from-settings <settings-file> <destination-directory> <settings-starting-index-...` |

## 9. Scripts, XML, Diagnostics, Variants & Misc (109 verbs)

| Command | HCE | H2 | H3 | ODST | HR | H4 | H2A | Sample Syntax |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | --- |
| `build-module` | · | · | · | · | · | Y | Y | `build-module <package-manifest> <global-tag-manifest>` |
| `build-module-simple` | · | · | · | · | · | Y | Y | `build-module-simple <global-tag-manifest>` |
| `build_path_texture` | · | · | · | · | · | Y | Y | `build_path_texture <bitmap-tag>` |
| `check-all-tags` | · | · | Y | Y | Y | · | · | `check-all-tags` |
| `check-map` | Y | · | · | · | · | · | · | `check-map <scenario-name>` |
| `compare-mode-and-state-graphs` | · | · | · | · | · | Y | Y | `compare-mode-and-state-graphs <graph-a> <graph-b> <output-file-name>` |
| `compile-all-scripts` | · | · | · | · | · | Y | Y | `compile-all-scripts [verbose] [dump] [export] [validation_only] <scenario-list-file>` |
| `compile-scripts` | · | · | · | · | · | Y | Y | `compile-scripts [verbose] [dump] [export] [validation_only] <scenario> <layer>` |
| `convert-tag-files-explicit-pilot` | · | · | Y | Y | Y | Y | Y | `convert-tag-files-explicit-pilot <source-backend> <dest-backend> <optional:-tag-list>` |
| `convert-tag-files-pilot` | · | · | Y | Y | Y | Y | Y | `convert-tag-files-pilot <optional:-tag-list>` |
| `crash` | · | · | Y | Y | Y | Y | Y | `crash <crash-type>` |
| `data_access_unit_tests` | · | · | Y | Y | Y | Y | Y | `data_access_unit_tests` |
| `data_access_verify_all_game_variants_in_directory` | · | · | · | · | Y | · | · | `data_access_verify_all_game_variants_in_directory <directory>` |
| `dump-binary` | · | · | Y | Y | Y | Y | Y | `dump-binary <binary-file> <output-file>` |
| `dump-cache-resource-gestalt` | · | · | Y | Y | Y | Y | Y | `dump-cache-resource-gestalt <cache-resource-gestalt>` |
| `dump-gestalt-links` | · | · | Y | Y | Y | Y | Y | `dump-gestalt-links <cache-resource-gestalt> <tag/resource-substring> <tag-type>` |
| `dump-gestalt-links-from-file` | · | · | Y | Y | Y | Y | Y | `dump-gestalt-links-from-file <cache-resource-gestalt> <file-of-tag/resource-substrings-(one-...` |
| `dump-granny-file` | · | · | · | · | Y | Y | Y | `dump-granny-file <gr2-file>` |
| `dump-granny-file-verbose` | · | · | · | · | Y | Y | Y | `dump-granny-file-verbose <gr2-file>` |
| `dump-metagame-info` | Y | · | · | · | · | · | · | `dump-metagame-info` |
| `dump-tag-file-index` | · | · | Y | Y | Y | Y | Y | `dump-tag-file-index <index-file>` |
| `dump-tag-table` | · | Y | · | · | · | · | · | `dump-tag-table <tag-type>` |
| `dump_tag_tree_with_sizes` | · | · | · | · | Y | Y | Y | `dump_tag_tree_with_sizes <dump_tag_tree_with_sizes-path>` |
| `estimate-overdraw-threshold` | · | · | Y | Y | Y | Y | Y | `estimate-overdraw-threshold <effect>` |
| `export-built-in-game-variants` | · | · | · | · | Y | Y | Y | `export-built-in-game-variants` |
| `export-game-variant-settings` | · | · | Y | Y | Y | Y | Y | `export-game-variant-settings` |
| `export-game-variants-info` | · | · | Y | · | Y | Y | Y | `export-game-variants-info <directory> <Localized>` |
| `export-importer-properties` | · | · | · | · | Y | Y | Y | `export-importer-properties <granny-properties-output-file>` |
| `export-scenario-script-data-to-debug-text` | Y | · | · | · | · | · | · | `export-scenario-script-data-to-debug-text <scenario tag> <output file>` |
| `export-shipping-game-variants` | · | · | Y | Y | · | · | · | `export-shipping-game-variants` |
| `export-spops-variants` | · | · | · | · | · | Y | Y | `export-spops-variants` |
| `export-tag-to-xml` | Y | Y | Y | Y | Y | Y | Y | `export-tag-to-xml <tag-file> <output-file>` |
| `export-tags-to-xml` | Y | Y | · | · | · | · | · | `export-tags-to-xml <export-tag-to-xml-params-listing>` |
| `extract-hs-scripts` | · | Y | · | · | · | · | · | `extract-hs-scripts <scenario_hs_source_file-name-substring>` |
| `extract-import-info` | · | · | Y | Y | Y | Y | Y | `extract-import-info <tag-file>` |
| `extract-lpc-data` | · | Y | Y | Y | Y | Y | Y | `extract-lpc-data <sound-file>` |
| `find-field` | · | · | · | · | Y | Y | Y | `find-field <string-array>` |
| `find-unused-mips` | · | · | · | · | · | Y | Y | `find-unused-mips <streamingzoneset-tag> <csv-file>` |
| `fix-materials-for-d3d11` | · | · | Y | Y | · | Y | Y | `fix-materials-for-d3d11` |
| `fix-single-tag-gamma-correction` | · | · | Y | Y | Y | Y | Y | `fix-single-tag-gamma-correction` |
| `fix-tags` | Y | Y | Y | Y | Y | Y | Y | `fix-tags <action>` |
| `fix-tags-gamma-correction` | · | · | Y | Y | Y | Y | Y | `fix-tags-gamma-correction` |
| `fix-tags-with-list` | · | · | Y | Y | Y | Y | Y | `fix-tags-with-list <action> <for-people-who-aren't-lazy>` |
| `fix-tags-with-list-and-parameter` | · | · | · | · | · | Y | Y | `fix-tags-with-list-and-parameter <action> <tag-list-.txt-file> <sound-bank-tag-or-fallback-e...` |
| `generate-external-sources` | · | · | · | · | · | Y | Y | `generate-external-sources <wsources-file>` |
| `generate-final-shared-layout` | · | · | Y | Y | Y | Y | Y | `generate-final-shared-layout <tag-list> <platform> <dedicated-server-(optional)>` |
| `generate-loadscreen` | · | · | · | · | · | Y | Y | `generate-loadscreen <tag-containing-load-screen-data>` |
| `generate-pathfinding` | · | · | · | · | Y | Y | Y | `generate-pathfinding <scenario>` |
| `generate-unit-sphere-dictionary` | · | · | Y | Y | Y | Y | Y | `generate-unit-sphere-dictionary` |
| `get-tag-field-value` | · | · | Y | Y | Y | Y | Y | `get-tag-field-value <tag-file-f.e-objects\characters\masterchief\shaders\mp_markv.shader> <f...` |
| `import` | · | · | · | · | Y | Y | Y | `import <sidecar-file> [check] [force] [force_errors] [verbose] [repro] [bungie_geometry] [pr...` |
| `import-bink` | · | · | Y | Y | Y | Y | Y | `import-bink <bink-file>` |
| `import-damage-table` | · | Y | Y | Y | Y | Y | Y | `import-damage-table` |
| `import-device-defaults` | Y | · | · | · | · | · | · | `import-device-defaults <defaults\|profiles> <savegame path>` |
| `import-lip-sync-data` | · | · | · | · | · | Y | Y | `import-lip-sync-data <source-directory> <is-external-source> <refresh-lip-sync-(preserves-fl...` |
| `import-particle-emitter-custom-points` | · | · | · | Y | Y | Y | Y | `import-particle-emitter-custom-points <custom-points> <source-data>` |
| `import-scene` | · | · | Y | Y | Y | Y | Y | `import-scene <ubercam-file> <export-pipeline>` |
| `lightprobes` | · | Y | · | · | · | · | · | `lightprobes <scenario> <bsp-name> <quality-setting>` |
| `map-variant-generate-scenario-built-in-report` | · | · | · | · | · | Y | Y | `map-variant-generate-scenario-built-in-report <scenario> <csv-file>` |
| `map-variant-generate-tag-path-palette-table` | · | · | · | · | Y | Y | Y | `map-variant-generate-tag-path-palette-table <scenario> <output_file>` |
| `megalo-convert-variant-files` | · | · | · | · | Y | Y | Y | `megalo-convert-variant-files <source-directory> <destination-directory>: converts .mglo file...` |
| `migrate-game-events` | · | · | · | · | · | Y | Y | `migrate-game-events` |
| `multiplayer-generate-object-type-list` | · | · | · | · | Y | Y | Y | `multiplayer-generate-object-type-list <object_type_list> <output_folder>` |
| `multiplayer-generate-scenario-object-type-bitvector` | · | · | · | · | Y | Y | Y | `multiplayer-generate-scenario-object-type-bitvector <scenario> <cache_file_gestalt> <output_...` |
| `multiplayer-generate-variant-globals-tag` | · | · | · | · | Y | Y | Y | `multiplayer-generate-variant-globals-tag <output_file> <shipping-megalo-list-(optional)>` |
| `multiplayer-mapinfo-replace-object-type-bitvector` | · | · | · | · | Y | Y | Y | `multiplayer-mapinfo-replace-object-type-bitvector <mapinfo-file> <multiplayer-object-type-li...` |
| `multiplayer-populate-object-type-list-from-scenario` | · | · | · | · | Y | Y | Y | `multiplayer-populate-object-type-list-from-scenario <object_type_list> <scenario>` |
| `mux-generate` | · | · | · | · | Y | Y | Y | `mux-generate <mux-generator>` |
| `network-blf-decompress-all-files-in-directory` | · | · | Y | Y | Y | Y | Y | `network-blf-decompress-all-files-in-directory <directory>` |
| `patch-tag-field` | · | · | Y | Y | Y | Y | Y | `patch-tag-field <tag-file-f.e-objects\characters\masterchief\shaders\mp_markv.shader> <field...` |
| `patch-tag-field-batched` | · | · | Y | Y | Y | Y | Y | `patch-tag-field-batched <path-to-file-with-batched-arguments>` |
| `postprocess-tag-force` | · | · | · | · | · | Y | Y | `postprocess-tag-force <tag-file> <output-file>` |
| `print-tag-to-xml` | Y | · | Y | Y | Y | Y | Y | `print-tag-to-xml <tag-file>` |
| `process-final-shared-layout` | · | · | Y | Y | Y | Y | Y | `process-final-shared-layout <sharing-layout> <final-sharing-layout>` |
| `progress-quest` | · | · | Y | Y | Y | Y | Y | `progress-quest` |
| `rebuild-scenario-scripts` | · | Y | · | · | · | · | · | `rebuild-scenario-scripts <scenario>` |
| `report-cheap-particle-type-usage` | · | · | · | · | · | Y | Y | `report-cheap-particle-type-usage <type-of-interest>` |
| `report-object-functions` | · | · | Y | Y | Y | Y | Y | `report-object-functions` |
| `report-tag-counts` | · | · | · | · | · | Y | Y | `report-tag-counts` |
| `reprocess-tag-files` | · | · | Y | Y | Y | Y | Y | `reprocess-tag-files <directory>` |
| `save-as-xml` | · | · | · | · | · | Y | Y | `save-as-xml <granny-file> <frame-event-file>` |
| `save-as-xml-no-events` | · | · | · | · | · | Y | Y | `save-as-xml-no-events <granny-file>` |
| `scenario-analyze` | · | Y | Y | Y | Y | Y | Y | `scenario-analyze <scenario> <inspection-type> <platform> <dedicated-server-(optional)>` |
| `scenario-empty` | · | · | Y | Y | Y | Y | Y | `scenario-empty <scenario>` |
| `scenario-fix-fog` | · | · | · | · | Y | · | · | `scenario-fix-fog <scenario-tag>` |
| `scenario-manually-update-air-probes` | · | · | · | · | Y | · | · | `scenario-manually-update-air-probes <scenario-tag> <xsync>` |
| `scenario-merge` | · | · | Y | Y | Y | Y | Y | `scenario-merge <scenario>` |
| `scenario-merge-and-empty` | · | · | Y | Y | Y | Y | Y | `scenario-merge-and-empty <scenario>` |
| `scenario-tags-merge` | · | · | · | · | · | Y | Y | `scenario-tags-merge <left-side-file> <right-side-file> <output-file>` |
| `script-doc` | Y | Y | Y | Y | Y | Y | Y | `script-doc <function-or-global-name>` |
| `shrink-scenario-for-graphics` | · | · | · | · | Y | Y | Y | `shrink-scenario-for-graphics <scenario-tag>` |
| `strip-single-tag-file` | · | Y | Y | Y | Y | Y | Y | `strip-single-tag-file <tag>` |
| `strip-tag-files` | · | · | Y | Y | Y | Y | Y | `strip-tag-files` |
| `tag-file-report` | · | Y | Y | Y | Y | Y | Y | `tag-file-report <tag-file>` |
| `test-crash-dynamic-thread` | · | · | · | · | Y | Y | Y | `test-crash-dynamic-thread <crash-type>` |
| `test-error-aggregator` | · | · | · | · | · | Y | Y | `test-error-aggregator` |
| `test-events-output` | · | · | · | · | Y | Y | Y | `test-events-output` |
| `test-events-output-spam` | · | · | · | · | Y | Y | Y | `test-events-output-spam <count> <message>` |
| `test-quaternion-quantizers` | · | · | · | · | · | Y | Y | `test-quaternion-quantizers` |
| `test-tag-stuff` | · | · | Y | Y | Y | Y | Y | `test-tag-stuff` |
| `type-library-compile` | · | · | · | · | Y | Y | Y | `type-library-compile <type-library>` |
| `upload-crash-files` | · | · | · | · | Y | · | · | `upload-crash-files <sessionid>` |
| `verify-shipped-map-variants-upgrade-for-mcc` | · | · | Y | · | · | · | · | `verify-shipped-map-variants-upgrade-for-mcc <directory>` |
| `verify-tag-files` | · | · | Y | Y | Y | Y | Y | `verify-tag-files` |
| `verify-tag-load` | · | Y | Y | Y | Y | Y | Y | `verify-tag-load <tag-file>` |
| `version` | · | Y | Y | Y | Y | Y | Y | `version` |
| `voiceover-import-directory` | · | · | · | · | · | Y | Y | `voiceover-import-directory <root-directory>` |
| `wet-mask-generate` | · | · | · | · | Y | Y | Y | `wet-mask-generate <scenario> <bsp-name>` |
| `write-out-hlsl-include-files` | · | · | Y | Y | Y | · | · | `write-out-hlsl-include-files` |
