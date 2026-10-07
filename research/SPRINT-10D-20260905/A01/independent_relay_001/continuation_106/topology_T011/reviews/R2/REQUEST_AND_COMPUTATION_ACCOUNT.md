# R2 request, exposure, and computation account

This account belongs only to the R2 independent reconstruction of T011 packet01. It records actual local requests, not the lead's or authors' reported activity. FIRST_REPORT.md is frozen separately and must not be changed. No peer or service evidence was consulted before or after that report in this review.

All shell calls used the current generation workspace, PowerShell, default permissions, and synchronous `exec_command`. No command returned a session ID. All eleven pre-report shell calls returned. One nonzero exit arose only from checking for the then-absent assigned output directory, as detailed below. Nothing is pending from those requests.

## Orchestration and responses before the first report

The first functions.exec also inspected enabled tool metadata matching `memory_append|memory_search|branch_update|search_arxiv|exec_command`; this did not call those mathematical tools or expose their stored data. It then ran requests 1 and 2 sequentially. Requests 3 and 4 were the only parallel batch (`Promise.allSettled`, both fulfilled). Requests 5 through 11 were sequential, with each result read before proceeding. Returned output was not truncated in any mathematical read.

| Request | Returned chunk | Exit code | Output budget | Purpose |
| --- | --- | ---: | ---: | --- |
| 1 | a0c294 | 0 | 1000 | Workspace and clock |
| 2 | 386762 | 0 | 3000 | Required-file metadata and hashes |
| 3 | 282685 | 0 | 7000 | Entire statement and dependency scope |
| 4 | b26735 | 0 | 6000 | Entire binding and review input; proof index |
| 5 | f0db08 | 0 | 14500 | FULL_PROOF lines 1–335 |
| 6 | cffc1c | 0 | 13000 | FULL_PROOF lines 336–642 |
| 7 | a60aa3 | 0 | 14000 | FULL_PROOF lines 643–808 |
| 8 | 2e385e | 0 | 16000 | FULL_PROOF lines 809–997 |
| 9 | 3a74a2 | 0 | 16000 | FULL_PROOF lines 998–1180 |
| 10 | 73814a | 1 | 5000 | Complete manifest check, exact containment, output-path check |
| 11 | ed2f39 | 0 | 1500 | Create exclusive directory and append reconstruction finding |

Individual wall-clock timestamps were not returned for requests 2–9. No guessed timestamps are supplied. Request 1 returned UTC 2026-10-03T18:45:39.3682418Z; request 10 recorded 2026-10-03T18:48:25.5974685Z; request 11 recorded 2026-10-03T18:50:09.0687859Z. The environment's local date was October 4 (Asia/Shanghai), consistent with these UTC readings.

## Exact shell requests

Request 1:

```powershell
Get-Location; Get-Date -AsUTC
```

Request 2:

```powershell
Get-Item results/c018_topology/T011/packet01/STATEMENT.md, results/c018_topology/T011/packet01/FULL_PROOF.md, results/c018_topology/T011/packet01/DEPENDENCY_SCOPE.md, results/c018_topology/T011/packet01/BINDING.json, results/c018_topology/T011/packet01/REVIEW_INPUT.md | Select-Object Name,Length; Get-FileHash -Algorithm SHA256 results/c018_topology/T011/packet01/STATEMENT.md, results/c018_topology/T011/packet01/FULL_PROOF.md, results/c018_topology/T011/packet01/DEPENDENCY_SCOPE.md, results/c018_topology/T011/packet01/BINDING.json, results/c018_topology/T011/packet01/REVIEW_INPUT.md | Format-List
```

Request 3:

```powershell
Get-Content -Raw results/c018_topology/T011/packet01/STATEMENT.md; Get-Content -Raw results/c018_topology/T011/packet01/DEPENDENCY_SCOPE.md
```

Request 4:

```powershell
Get-Content -Raw results/c018_topology/T011/packet01/BINDING.json; Get-Content -Raw results/c018_topology/T011/packet01/REVIEW_INPUT.md; rg -n '^#|^\\(section|subsection|begin\{theorem|begin\{lemma|begin\{proposition)' results/c018_topology/T011/packet01/FULL_PROOF.md
```

The two literal backslashes before the opening parenthesis match a literal TeX backslash. This indexing command does not affect the complete read.

Request 5:

```powershell
$lines=Get-Content results/c018_topology/T011/packet01/FULL_PROOF.md; for($i=0;$i -lt 335;$i++){ '{0:D4}: {1}' -f ($i+1),$lines[$i] }
```

Request 6:

```powershell
$lines=Get-Content results/c018_topology/T011/packet01/FULL_PROOF.md; for($i=335;$i -lt 642;$i++){ '{0:D4}: {1}' -f ($i+1),$lines[$i] }
```

Request 7:

```powershell
$lines=Get-Content results/c018_topology/T011/packet01/FULL_PROOF.md; for($i=642;$i -lt 808;$i++){ '{0:D4}: {1}' -f ($i+1),$lines[$i] }
```

Request 8:

```powershell
$lines=Get-Content results/c018_topology/T011/packet01/FULL_PROOF.md; for($i=808;$i -lt 997;$i++){ '{0:D4}: {1}' -f ($i+1),$lines[$i] }
```

Request 9:

```powershell
$lines=Get-Content results/c018_topology/T011/packet01/FULL_PROOF.md; for($i=997;$i -lt $lines.Count;$i++){ '{0:D4}: {1}' -f ($i+1),$lines[$i] }
```

Request 10:

```powershell
$packet=Join-Path (Get-Location) 'results/c018_topology/T011/packet01'; $binding=Get-Content -Raw (Join-Path $packet 'BINDING.json') | ConvertFrom-Json; $checks=foreach($entry in $binding.files){$p=Join-Path $packet $entry.path; $item=Get-Item -LiteralPath $p; $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant(); [pscustomobject]@{path=$entry.path;bytes=$item.Length;sha256=$hash;bytes_match=($item.Length -eq $entry.bytes);sha256_match=($hash -eq $entry.sha256)}}; $checks | ConvertTo-Json -Depth 4; $full=[IO.File]::ReadAllText((Join-Path $packet 'FULL_PROOF.md')); $src=[IO.File]::ReadAllText((Join-Path $packet 'dependencies/torus_operator.tex')); $a=[IO.File]::ReadAllText((Join-Path $packet 'PROOF_A.md')); $b=[IO.File]::ReadAllText((Join-Path $packet 'PROOF_B.md')); $s=[IO.File]::ReadAllText((Join-Path $packet 'STATEMENT.md')); [pscustomobject]@{source_exact_text_contained=$full.Contains($src); source_LF_text_contained=$full.Replace("`r`n","`n").Contains($src.Replace("`r`n","`n"));A_exact_text_contained=$full.Contains($a);B_exact_text_contained=$full.Contains($b);statement_exact_text_contained=$full.Contains($s);checked_utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json; Get-Item -ErrorAction SilentlyContinue results/c018_topology/T011/reviews/R2 | Select-Object FullName
```

All seven manifest entries had bytes_match=true and sha256_match=true. All five containment booleans were true. The separate BINDING digest was already computed in request 2. The final optional Get-Item found no R2 directory, emitted no item, and caused exit code 1. This was not a hash failure, mathematical rejection, pending operation, or suppressed request for approval.

Request 11:

```powershell
$review=Join-Path (Get-Location) 'results/c018_topology/T011/reviews/R2'; New-Item -ItemType Directory -Path $review -Force | Out-Null; $entry=[ordered]@{role='R2';object='c018_topology/T011 packet01';utc=[DateTime]::UtcNow.ToString('o');stage='independent_reconstruction_completed_before_first_report';full_proof_read_ranges=@('1-335','336-642','643-808','809-997','998-1180');statement_sha256='7ccb98e6f93ca1f1049b7a4758bbad4dfabebaabdd2c1f424f5be5cd6654753c';full_proof_sha256='325f0532cc3fc40766613c0e788438bf251dd0116109c0f9fed8ad4b5b4e4364';finding_A='No unsupported carrying implication identified';finding_B='No unsupported carrying implication identified';exposure='Required BINDING.json contains removed AUTHOR_RESEARCH and NO_NEW_TERMINAL_BRIDGE strings. Not used as evidence. No peer/reviewer/service outcome read.';proof_computation='Manual symbolic and functional-analysis reconstruction only; SHA256 and exact-text containment checks returned matches; no numerical scattering or special-function evaluation';owned_children=0;pending_requests=0;backend='UNKNOWN'}; Add-Content -LiteralPath (Join-Path $review 'RECONSTRUCTION_LOG.jsonl') -Value ($entry | ConvertTo-Json -Compress -Depth 5) -Encoding utf8; $entry | ConvertTo-Json -Depth 5
```

## Report write, computations, and request counts

After request 11, a single `apply_patch` request added FIRST_REPORT.md. It returned `{}` with no error. The precise report bytes are bound in the local closeout manifest and CHECKSUMS.sha256; that write did not change any packet input. This account was added by a second `apply_patch` request. Local file-publishing and readback bookkeeping after the reconstruction boundary are recorded in CLOSEOUT.json and the tool transcript. They do not initiate mathematical work or expose new sources.

At the boundary before this account write: shell requests 11 returned, patch requests 1 returned; total nested execution requests 12 returned, zero pending. Their functions.exec wrappers numbered ten; wrapper/tool metadata inspection is not an extra mathematical request. No asynchronous wait/poll was used. Returned author/reviewer/model requests owned by R2: zero; pending such requests: zero. No descendants were created or closed by R2. Hidden global queues: UNKNOWN.

Mathematical work consisted of manual independent analytic reconstruction of both complete chains. The explicit checks included the spherical-Hankel squared-polynomial recurrence and weights; Sobolev zero extension, retained trace and compactness uses; the limiting injectivity and uniform inverse contradiction; the exposed-ray interval; the ring-kernel substitution and its constants; first-derivative near/tail/stationary estimates and finite-part concentration; the physical normal/area correction; complete disk CFIE multipliers; separated-circle derivative bounds; the degree-3 Wronskian sign and ODE inequality; and physical scaling. These are reconstruction notes, not newly authored carrying replacements.

There was no executable mathematical computation. SHA256, file sizes, line enumeration, and exact text containment were the only machine computations. There are no numerical residuals, interval certificates, special-function values, external model responses, rejected service requests, or pending jobs to supply. No external web or theorem search was needed for the self-contained carrying arguments; the external method citation was not used as an uninspected black box. Memory tools, service tools, Goal APIs, Git/GitHub, account/configuration/database/platform tools, installations, and Lean were not invoked.

Only the assigned R2 output directory was written. The files named by BINDING outside packet01 were not opened. The required packet's removed status strings are the sole outcome-label exposure, expressly disclosed in FIRST_REPORT; no peer or service verdict was seen.

## Local publication bookkeeping after the above boundary

The second patch added this account. A third patch corrected only the literal backslash representation of request 4 in this account; FIRST_REPORT was untouched. Then shell request 12 read back the first report header, hash, size, modification time, and its part assessments, and checked the corrected request-account line. It returned chunk `971e38`, exit 0, with first-report size 21343 and SHA256 `7ce70970cc9f35643f0cebdd086eebcd86f7776cf4c17347f9e6a29470c67469`.

Its exact command was:

```powershell
Get-Content -TotalCount 12 results/c018_topology/T011/reviews/R2/FIRST_REPORT.md; Get-FileHash -Algorithm SHA256 results/c018_topology/T011/reviews/R2/FIRST_REPORT.md; Get-Item results/c018_topology/T011/reviews/R2/FIRST_REPORT.md | Select-Object Length,LastWriteTimeUtc; rg -n 'rg -n|Terminal verdict|Part A assessment|Part B assessment|First unsupported arrow' results/c018_topology/T011/reviews/R2/FIRST_REPORT.md results/c018_topology/T011/reviews/R2/REQUEST_AND_COMPUTATION_ACCOUNT.md
```

A fourth patch added the local bookkeeping script FINALIZE.ps1 and this publication note. The finalizer's exact operation is saved in that script; its invocation is `& './results/c018_topology/T011/reviews/R2/FINALIZE.ps1'`. It verifies the frozen report and unchanged packet, records input bindings and accurately scoped counters, and writes and checks the output checksums. This script contains no mathematical experiment. A subsequent read-only checksum/readback request, if made, is reflected in the tool transcript; CLOSEOUT explicitly timestamps its counts at finalizer entry rather than claiming future requests had already returned.
