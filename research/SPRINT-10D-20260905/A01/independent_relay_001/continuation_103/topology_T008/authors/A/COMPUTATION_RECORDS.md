# Computation and exact command record

No floating scattering, MFS, collocation, optimization, parameter scan, numerical continuation, large sweep or historical certificate replay was performed. The mathematical evidence in this packet is the written derivation plus the explicitly identified old directed premises.

## Optional rational polynomial check: unsuccessful execution

Source: exact_legendre_check.py. Intended work: rational Legendre recurrence, polynomial products and exact integrals only. Intended integral matrix on [-1,1], with rows (1,P3,P3^2) and columns (P0,P3,P6):

    [[2,0,0],[0,2/7,0],[2/7,0,200/3003]].

The P7 column is zero and integral P7^2=2/15. These values are independently derived from orthogonality and the displayed P3^2 coefficient in SPECTRAL_CHART_SOURCE_REJECTION.md.

The attempted PowerShell command was:

```powershell
python 'results/c018_topology/T008/authors/A/exact_legendre_check.py' > 'results/c018_topology/T008/authors/A/exact_legendre_check.stdout.txt' 2> 'results/c018_topology/T008/authors/A/exact_legendre_check.stderr.txt'
$taskCode=$LASTEXITCODE
Get-Content -Raw -LiteralPath 'results/c018_topology/T008/authors/A/exact_legendre_check.stdout.txt'
'ExitCode='+$taskCode
```

Observed tool wrapper exit_code: 0. Observed output: `ExitCode=9009`. Both redirected files are zero bytes. The wrapper's success does not mean the child computation succeeded. No assertion result was produced; no interpreter diagnosis, installation or rerun was performed. The failed command and its source are preserved, and no successful computational claim is attached to them.

## Public source acquisition

The public PDF was fetched with Invoke-WebRequest from `https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf` into this author's downloads directory. The returned execution session was 6338, subsequently joined; final exit was 0. Existing pdftotext performed layout-preserving extraction to the adjacent .txt file; the actual extraction return is in RETRIEVAL_RAW_CAPTURE.json. This is source preparation, not a proof computation. The download command is identified by its URL and destination; no reconstructed shell wrapper is represented as a complete raw transcript.

## Evidence packaging

finalize_evidence.ps1 records the exact local byte-hash and exposure-manifest construction. Its return is retained in EVIDENCE_BUILD_RETURN.json. Hashing is integrity bookkeeping, not proof validation. CHECKSUMS.sha256 covers the final authored files except itself. No successful algebra run, independent reviewer or verifier acceptance is inferred from successful packaging.
