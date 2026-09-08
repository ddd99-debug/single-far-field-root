# Reproduction of supplied finite algebra certificates

The two supplied programs were copied byte for byte from their fenced accompanying-file blocks in this run's frozen `prompt.md`. No source edits were made. Both ran using `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe` with exit code 0 and empty stderr. A separate executed assertion probe confirms optimization level 0 and enabled assertions. No packages, runtimes, or environments were installed or changed.

| Program | Exit | Raw stdout bytes | Raw stderr bytes | Generated output bytes | Quoted expected bytes |
|---|---:|---:|---:|---:|---:|
| `check_complex_algebra.py` | 0 | 700 | 0 | 700 | 702 |
| `check_complex_green_amplitudes.py` | 0 | 635 | 0 | 635 | 637 |

Every substantive output byte agrees with the quoted output. Exact byte equality fails in each case because the quoted fenced block contains precisely one extra terminal CRLF (one extra blank line). Both actual and expected artifacts use CRLF; there is no additional line-ending discrepancy. `comparison_details_v2.json` records the exact comparison and corrects an explanatory sentence in the preserved earlier `comparison_details.json`; the earlier numeric counts were already correct. The original scripts, logs, expected blocks, and earlier reports remain unchanged.

The initial `reproduce.py` driver exited 1 because it intentionally treats exact text mismatches as failures. This is separate from both certificate exit codes, which were 0. The two format-comparison helpers and assertion probe exited 0. Raw certificate stdout and stderr are saved under the corresponding `.stdout.txt` and `.stderr.txt` filenames. `reproduction.json` records the actual invocations, interpreter version, return codes, and SHA-256 hashes.

For a fresh reproduction, create an unused sibling directory of `computation` under this same run directory, copy only `reproduce.py` into it, and invoke it with the installed interpreter above. The driver reads the unchanged `prompt.md` in its parent, creates fresh exclusive-write artifacts, and runs the unedited certificates. Its final exit code is expected to be 1 because the supplied quoted blocks retain their extra trailing blank lines. Do not rerun it in this completed artifact directory: exclusive writes deliberately preserve prior outputs.

The certificates use exact integer sparse-polynomial arithmetic. The phase coefficient and conjugation checks cover M=2 through 8; the derivative consistency checks cover 35 multiindices through total order four. The orphan-variable check certifies the formal numerator identity. The programs do not prove all-M or all-order conclusions, geometric dimension statements, Ax's theorem or its application, analytic continuation, C1/Nash regularization, slice synchronization, or Sommerfeld asymptotics. Those claims require the independent mathematical proof audit.

`CHECKSUMS_DELIVERY.sha256` is the final manifest for this computation directory. Earlier checksum manifests are preserved as run-stage artifacts.
