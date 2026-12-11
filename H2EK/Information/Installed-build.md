# H2EK installed build and tool inventory

Build tag **2023.06.20.176294.1-Release**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| guerilla.exe | x86 | Native PE | 11,893,488 | guerilla_test_dx11.pdb |
| halo2_tag_test.exe | x86 | Native PE | 12,364,016 | halo2_test_dx11.pdb |
| sapien.exe | x86 | Native PE | 12,361,968 | sapien_test_dx11.pdb |
| tool.exe | x86 | Native PE | 13,000,944 | tool_test_dx11.pdb |
| tool_fast.exe | x86 | Native PE | 8,804,592 | tool_release_dx11.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -32.3% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Published tag index

The installed **bin/!public_tags.txt** lists 28,716 paths and 98 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
