# H3EK installed build and tool inventory

Build tag **2024.01.12.177927.2-Release**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| tool.exe | x64 | Native PE | 27,731,512 | tool_test.pdb |
| tool_fast.exe | x64 | Native PE | 27,369,416 | tool_play.pdb |
| halo3_tag_test.exe | x64 | Native PE | 27,525,168 | halo3_tag_test.pdb |
| halo3_tag_play.exe | x64 | Native PE | 27,250,120 | halo3_tag_play.pdb |
| guerilla.exe | x64 | Native PE | 22,885,840 | guerilla_test.pdb |
| guerilla_play.exe | x64 | Native PE | 22,634,040 | guerilla_play.pdb |
| sapien.exe | x64 | Native PE | 24,677,936 | sapien_test.pdb |
| sapien_play.exe | x64 | Native PE | 24,405,448 | sapien_play.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -1.3% |
| sapien.exe | sapien_play.exe | -1.1% |
| guerilla.exe | guerilla_play.exe | -1.1% |
| halo3_tag_test.exe | halo3_tag_play.exe | -1.0% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Managed companion libraries

| DLL | Architecture | CLR header | SHA-256 |
| --- | --- | --- | --- |
| bin/ManagedBlam.dll | x64 | True | 74fb79949c7038d503f2314a8dc1c27ae48e44b9fd6ddbb019d71dbab056abfe |

C# exports for `ManagedBlam.dll` can be generated locally under `Decompiler/ManagedBlam/managed-csharp/` via `managed_mcc.ps1` (excluded from Git; indexed in [managed-libraries.csv](../../managed-libraries.csv)).

## Published tag index

The installed **bin/!public_tags.txt** lists 57,419 paths and 149 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
