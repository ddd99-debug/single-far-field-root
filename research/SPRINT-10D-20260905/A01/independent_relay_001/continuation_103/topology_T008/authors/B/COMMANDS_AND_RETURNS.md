# Actual computational commands and returned evidence

All paths below are relative to this generation workspace. Native source-read
commands are preserved in the conversation/tool transcript; READ_LOG.jsonl
binds their source bytes. This record lists computational/download commands
and their actual return limitations. No mathematical service was invoked.

## Python attempt: execution not certified

Exact command submitted:

```powershell
python results/c018_topology/T008/authors/B/exact_checks.py 1> results/c018_topology/T008/authors/B/exact_checks.stdout.txt 2> results/c018_topology/T008/authors/B/exact_checks.stderr.txt
Get-Content -Raw results/c018_topology/T008/authors/B/exact_checks.stdout.txt
```

Tool chunk75b7b5 reported wrapper exit0 with empty output. Both redirected
streams were empty and no EXACT_CHECKS.json was produced by this attempt.
The underlying python exit was NOT captured: UNKNOWN. Subsequent
Get-Command resolved python/python3 to WindowsApps aliases and found no py;
that combined discovery command returned exit1. No Python computation or
symbolic success is claimed. The Python source and both empty streams are
preserved. No install, config change or interpreter search outside the
workspace was undertaken.

## Exact PowerShell replacement: successful

Exact command submitted:

```powershell
& ./results/c018_topology/T008/authors/B/exact_checks.ps1 1> results/c018_topology/T008/authors/B/exact_checks_powershell.stdout.txt 2> results/c018_topology/T008/authors/B/exact_checks_powershell.stderr.txt
if (-not $?) { exit 1 }
Get-Content -Raw results/c018_topology/T008/authors/B/exact_checks_powershell.stdout.txt
```

Tool chunk87270f returned exit0. Exact output and stdout are saved; stderr
is empty. BigInteger rational arithmetic checked Rtail<130,
Stail<600*10^-18, the extended seed tail<1/20, and the kinematic integral
int mu(P2+P3)^2=12/35 (center factor54/35). The source contains the full
calculations. It computes no physical state, scattering solve, root,
optimization or scan. The original interval certificate was not rerun.

## Public source download and extraction

Exact commands:

```powershell
New-Item -ItemType Directory -Force -Path results/c018_topology/T008/authors/B/downloads | Out-Null
Invoke-WebRequest -Uri 'https://publikationen.bibliothek.kit.edu/1000118089/100668579' -OutFile 'results/c018_topology/T008/authors/B/downloads/Hagemann_Hettlich_second_domain_derivative.pdf'
Get-Command pdftotext -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source
```

Tool chunkb80fb9 returned exit0. The existing pdftotext command was found.
No executable or package was installed. Then:

```powershell
pdftotext -layout 'results/c018_topology/T008/authors/B/downloads/Hagemann_Hettlich_second_domain_derivative.pdf' 'results/c018_topology/T008/authors/B/downloads/Hagemann_Hettlich_second_domain_derivative.txt'
```

The extraction/read wrapper chunkb5d3da returned exit0. Setup and the full
Theorem4.5 proof were read from the local text. Its vector Maxwell boundary
problem is not the scalar full two-wall reduction, and no theorem was
imported. The full public PDF/text remain LOCAL_ONLY.

## Search and request counts

Two actual search_arxiv_theorems requests, each returned successfully.
One actual web search request, returned successfully. Exact queries,
available raw results and the explicitly labeled second-response structured
transcription are in SEARCH_RECORDS_LOCAL_ONLY.json; the original raw
second response remains in the native transcript. One native memory_search
request returned no T008 hits at the initial query. No request remains
pending. No independent reviewer, verify_proof_service, model test or
descendant request was made. No request was rejected by a proof service.

The center sign error and constant-row scope clarification are mathematical
author checks, not tool/service failures. Their original files and narrow
corrections are preserved separately.

## Incidental closeout source-path lookup

One closeout Get-Content call used
data/c018_topology/T008.refs/BOUNDARY_C103.json and returned a path-not-found
error (chunk1d83e0, wrapper exit1). READ_LOG.jsonl identified the correct
workspace-root BOUNDARY_C103.json. A subsequent complete root-file read
returned exit0 (chunk92c418). This was a read-path mistake, not missing
mathematical input, a symbolic failure or a service rejection. The original
root boundary had already been read and hash-recorded before mathematics.

## Final artifact integrity check

The exact closeout command is
`& ./results/c018_topology/T008/authors/B/finalize_artifacts.ps1`.
Its source and FINAL_ARTIFACT_CHECK.json preserve the required-file check,
JSON parsing, recorded-source hash comparison and generated SHA256 list.
This checks artifact integrity only; it is not mathematical verification.
