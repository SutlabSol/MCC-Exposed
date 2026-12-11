# H3ODSTEK installed build and tool inventory

Build tag **2023.09.08.177386.1-QFE1**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| atlas_tag_play.exe | x64 | Native PE | 28,217,584 | atlas_tag_play.pdb |
| atlas_tag_test.exe | x64 | Native PE | 28,510,448 | atlas_tag_test.pdb |
| guerilla.exe | x64 | Native PE | 23,675,120 | guerilla_test.pdb |
| guerilla_play.exe | x64 | Native PE | 23,416,560 | guerilla_play.pdb |
| sapien.exe | x64 | Native PE | 25,756,912 | sapien_test.pdb |
| sapien_play.exe | x64 | Native PE | 25,484,016 | sapien_play.pdb |
| tool.exe | x64 | Native PE | 28,634,352 | tool_test.pdb |
| tool_fast.exe | x64 | Native PE | 28,259,568 | tool_play.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -1.3% |
| sapien.exe | sapien_play.exe | -1.1% |
| guerilla.exe | guerilla_play.exe | -1.1% |
| atlas_tag_test.exe | atlas_tag_play.exe | -1.0% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Managed companion libraries

| DLL | Architecture | CLR header | SHA-256 |
| --- | --- | --- | --- |
| bin/ManagedBlam.dll | x64 | True | db71470b67f723d5109683291bdce173a221f3a77a2143a01780703c985802d4 |

C# exports for `ManagedBlam.dll` can be generated locally under `Decompiler/ManagedBlam/managed-csharp/` via `managed_mcc.ps1` (excluded from Git; indexed in [managed-libraries.csv](../../managed-libraries.csv)).

## Published tag index

The installed **bin/!public_tags.txt** lists 56,389 paths and 162 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
