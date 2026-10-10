# R2 exact execution record

The permitted existing executable was invoked once:

```powershell
& 'C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' 'results/c018_topology/T038/reviewers/R2/independent_exact_checks.py' 2>&1 | Tee-Object -FilePath 'results/c018_topology/T038/reviewers/R2/independent_exact_checks.log'
$runExit=$LASTEXITCODE
Set-Content -LiteralPath 'results/c018_topology/T038/reviewers/R2/independent_exact_checks.exit.txt' -Value $runExit -Encoding utf8
exit $runExit
```

Working directory: the current generation workspace specified in the request. Actual return: exit code 0, all seventeen exact checks true. Raw output is preserved in independent_exact_checks.log. No execution error, approval refusal, tool retry, or alternate-runtime fallback occurred for this check. Script imports only Python standard-library fractions and json; it neither reads mathematical input files nor executes supplied author code. There is no floating arithmetic, scattering computation, geometry scan, or package installation.

Other tool use consisted of read-only file enumeration/reads/hashes inside the workspace, current UTC time reads, and creation of this role's own files. The packet and all original sources were unchanged. No memory/search/verification service call was submitted, following the explicit refusal boundary. No tool or subprocess remains in flight.

Before the initial report was bound, report-notation QA found one tab produced by an escaped tfrac, omitted inline math delimiters, and the review's phrase "norm" where "squared norm" was meant. These report-only presentation/wording issues were corrected before freezing. No candidate formula or proof file was edited.

Two documentation/formatting tool wrappers failed to parse before any nested tool or command ran. Both returned exactly:

    Script failed
    Wall time 0.0 seconds
    Script error:
    SyntaxError: missing ) after argument list

The first wrapper embedded a PowerShell newline backtick in a JavaScript String.raw template. The intended formatter is retained as format_report.ps1; the corrected wrapper replaced its join delimiter with [Environment]::NewLine and executed it normally. The second wrapper attempted to append this execution note and create review-closeout files but contained Markdown backticks in the same JavaScript template syntax. Removing those inline-code delimiters corrected that documentation wrapper. Neither failure submitted a mathematical, memory, search, verification, approval, or external request.

The successful formatter command was:

    & 'results/c018_topology/T038/reviewers/R2/format_report.ps1'

Actual return, exit code zero:

    Report notation formatted before INITIAL_BINDING; no candidate file changed.

These were ordinary source-syntax corrections, not approval/service retries. The mathematical-check executable was invoked exactly once, with its original successful return preserved.
