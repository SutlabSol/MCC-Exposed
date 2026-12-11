# H4EK installed build and tool inventory

Build tag **2023.06.27.176405.1-Release**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| Foundation.exe | x64 | CLR | 101,616 | Foundation.pdb |
| MegaloEdit.exe | x64 | CLR | 196,336 | MegaloEdit.pdb |
| halo4_tag_play.exe | x64 | Native PE | 36,419,824 | halo4_tag_play.pdb |
| halo4_tag_test.exe | x64 | Native PE | 41,664,752 | halo4_tag_test.pdb |
| sapien.exe | x64 | Native PE | 44,788,976 | sapien_test.pdb |
| sapien_play.exe | x64 | Native PE | 39,568,112 | sapien_play.pdb |
| tool.exe | x64 | Native PE | 47,460,592 | tool_test.pdb |
| tool_fast.exe | x64 | Native PE | 41,327,344 | tool_play.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -12.9% |
| sapien.exe | sapien_play.exe | -11.7% |
| halo4_tag_test.exe | halo4_tag_play.exe | -12.6% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Managed companion libraries

| DLL | Architecture | CLR header | SHA-256 |
| --- | --- | --- | --- |
| bin/ManagedBlam.dll | x64 | True | d2048a593399da022bfc930d52a5cba22b9197663f6416c20522e2b5235810cc |
| bin/ManagedMegalo.dll | x64 | True | 43cbab8ebf32f5dab72994c54866c046cbb6b2cb5eee4e0bbb7ee3a537d31a2a |

C# exports for `ManagedBlam.dll`, `ManagedMegalo.dll`, and the core Foundation Bonobo tag/schema assemblies (`BlamPlugin`, `BonoboManagedBlamInterfaces`, `Corinth.Blam`, `Corinth.Schema.Blam`, `TAE.Shared.Tags`, `TAE.Shared.Tags.ManagedBlam`) can be generated locally under `Decompiler/<Library>/managed-csharp/` via `managed_mcc.ps1` (excluded from Git; indexed in [managed-libraries.csv](../../managed-libraries.csv)).

## Published tag index

The installed **bin/!public_tags.txt** lists 85,634 paths and 217 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
