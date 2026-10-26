# Source retrieval manifest — W7 literature helper, 2026-10-26

All new PDFs were fetched from exact arXiv version URLs and converted once with `pdftotext -layout`. No mathematical computation was run. Abstract/history pages were checked through web access on 2026-10-26.

| Local basename | Exact PDF source | SHA256 (PDF) |
|---|---|---|
| `0704.3244v1` | https://arxiv.org/pdf/0704.3244v1 | `8b963609af638533d81e2829bc4a3c740cf97b0b987107eed25506cc85c17b14` |
| `0903.3611v3` | https://arxiv.org/pdf/0903.3611v3 | `4b185999c744ecdb81cc917673e755063522617e684366eb0c01bb86fbbd910f` |
| `1504.05425v1` | https://arxiv.org/pdf/1504.05425v1 | `bf1ecf94abbd3d7a6e0805f7997c377ca12f5245f6b32eee62e28d0371c32977` |
| `1511.02376v2` | https://arxiv.org/pdf/1511.02376v2 | `0f7d2b31d3d96fa15e21ddb05373cb607cd9b4bcfa817339a02e2ef67ef1796d` |
| `2105.02058v1` | https://arxiv.org/pdf/2105.02058v1 | `ed9cfc6375fee29e14c8d39c67032c38e80d41b46fbe8fb050c68381e1f16c85` |

The adjacent `.txt` is the one-time extraction. These were the latest arXiv versions shown in their histories at the check. A published version is not asserted byte-identical to the arXiv PDF. The 0903.3611 history explicitly records a correction to Lemma 4.3 in v3; v2 excerpts were not used for its corrected estimate.

`W4_inherited` is a local symlink to this project's supplied `materials/W4_FIXED_3e77d171/project/literature/papers`; `W5_inherited` similarly points to `materials/W5_FIXED_b9a22aff/project/literature/papers`. They do not point to another project. Existing PDF/text pairs for 2203.10270v2, 2305.19853v2, 1105.2474v2 and Kirsch (1993) were reused and not downloaded or extracted again. The first three arXiv histories were rechecked and remain v2. The publisher scan of Kirsch was also inspected through its institutional URL; its inherited text and stored theorem-page image were used locally.

Only files named by the notes were personally read. The presence of other files behind an inherited directory symlink is not a reading or endorsement claim.

## Interface-architecture follow-up, 2026-10-26

Three additional exact-version PDF/text pairs were retrieved for the bounded common-interface audit: `1308.5998v1`, `1608.00034v1`, and `2103.14700v1`. Their URLs, hashes, version checks and partial-reading scope are recorded in [the interface reading ledger](../../results/interface_architecture/READING_LEDGER.md). No earlier PDF was downloaded or extracted again.
