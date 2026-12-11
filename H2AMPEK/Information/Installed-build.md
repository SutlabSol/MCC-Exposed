# H2AMPEK installed build and tool inventory

Build tag **2024.01.12.177927.2-Release**.

| Executable | Architecture | Format | Bytes | Embedded PDB name |
| --- | --- | --- | ---: | --- |
| Foundation.exe | x64 | CLR | 104,496 | Foundation.pdb |
| MegaloEdit.exe | x64 | CLR | 196,152 | MegaloEdit.pdb |
| halo2a_tag_play.exe | x64 | Native PE | 36,450,864 | halo2a_tag_play.pdb |
| halo2a_tag_test.exe | x64 | Native PE | 41,679,312 | halo2a_tag_test.pdb |
| sapien.exe | x64 | Native PE | 44,812,744 | sapien_test.pdb |
| sapien_play.exe | x64 | Native PE | 39,602,224 | sapien_play.pdb |
| tool.exe | x64 | Native PE | 48,337,456 | tool_test.pdb |
| tool_fast.exe | x64 | Native PE | 41,929,152 | tool_play.pdb |

## Build variant comparison

| Base executable | Paired executable | Paired file size difference |
| --- | --- | ---: |
| tool.exe | tool_fast.exe | -13.3% |
| sapien.exe | sapien_play.exe | -11.6% |
| halo2a_tag_test.exe | halo2a_tag_play.exe | -12.5% |

The sizes and CodeView names identify distinct builds. Runtime behaviour requires a trace or a controlled run.

## Managed companion libraries

| DLL | Architecture | CLR header | SHA-256 |
| --- | --- | --- | --- |
| bin/ManagedBlam.dll | x64 | True | d9cea540c14d0d2949e99dbeb9bf0944480cd8ac0747d55de0a1ba49cf34e94a |
| bin/ManagedMegalo.dll | x64 | True | fe3ee6e6a17f92b968735d7aa94b1666b300007ea8fbf01c3f69d397f734b500 |

C# exports for `ManagedBlam.dll`, `ManagedMegalo.dll`, and the core Foundation Bonobo tag/schema assemblies (`BlamPlugin`, `BonoboManagedBlamInterfaces`, `Corinth.Blam`, `Corinth.Schema.Blam`, `TAE.Shared.Tags`, `TAE.Shared.Tags.ManagedBlam`) can be generated locally under `Decompiler/<Library>/managed-csharp/` via `managed_mcc.ps1` (excluded from Git; indexed in [managed-libraries.csv](../../managed-libraries.csv)).

## Published tag index

The installed **bin/!public_tags.txt** lists 23,140 paths and 197 extensions.
See published-tag-extensions.csv for counts. The list describes the shipped content index. An extension shared across kits gives no guarantee of a compatible schema.
See tag-header-samples.tsv for raw 64-byte prefixes sampled from the installed scenario, bitmap, biped and globals tags.

See the root inventory.csv for executable SHA-256 hashes.
See binary-evidence.tsv for observations with PE section, encoding, file offset and RVA.
