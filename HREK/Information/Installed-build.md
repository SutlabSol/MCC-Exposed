# HREK installed build and tool inventory

Build tag **2023.07.17.176677.1-QFE1**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| Foundation.exe | x64 | CLR | 104,688 | Foundation.pdb |
| MegaloEdit.exe | x64 | CLR | 195,824 | MegaloEdit.pdb |
| reach_tag_play.exe | x64 | Native PE | 26,092,784 | reach_tag_play.pdb |
| reach_tag_test.exe | x64 | Native PE | 36,935,408 | reach_tag_test.pdb |
| sapien.exe | x64 | Native PE | 40,796,912 | sapien_test.pdb |
| sapien_play.exe | x64 | Native PE | 28,841,712 | sapien_play.pdb |
| tool.exe | x64 | Native PE | 46,212,848 | tool_test.pdb |
| tool_fast.exe | x64 | Native PE | 33,310,448 | tool_play.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -27.9% |
| sapien.exe | sapien_play.exe | -29.3% |
| reach_tag_test.exe | reach_tag_play.exe | -29.4% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Managed companion libraries

| DLL | Architecture | CLR header | SHA-256 |
| --- | --- | --- | --- |
| bin/ManagedBlam.dll | x64 | True | 2d09f01a8edd63feeb8b58d257ae2d3f0739341213f0cf08955c0e841285d131 |
| bin/ManagedMegalo.dll | x64 | True | 4035145872578daae43d0fe704706869d58da10fcbaf58e65651a67b7fd11c99 |

C# exports for `ManagedBlam.dll`, `ManagedMegalo.dll`, and the core Foundation Bonobo tag/schema assemblies (`BlamPlugin`, `BonoboManagedBlamInterfaces`, `Bungie.Blam`, `Bungie.Schema.Blam`, `TAE.Shared.Tags`, `TAE.Shared.Tags.ManagedBlam`) can be generated locally under `Decompiler/<Library>/managed-csharp/` via `managed_mcc.ps1` (excluded from Git; indexed in [managed-libraries.csv](../../managed-libraries.csv)).

## Published tag index

The installed **bin/!public_tags.txt** lists 62,017 paths and 192 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
