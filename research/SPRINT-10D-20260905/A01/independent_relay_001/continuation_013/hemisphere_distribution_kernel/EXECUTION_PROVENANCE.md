# Execution provenance

Environment: Windows PowerShell, workspace G:/. Lane root is .runtime/c013_hemisphere_nodal below the authorized independent_relay_001 research root. All writes were confined to that lane root.

Clock read during final audit: 2026-09-09 07:17:21 UTC (2026-09-09 15:17:21 Asia/Shanghai).

The first content read was continuation_013/inputs/ORIGINAL_PROBLEM.md. INITIAL_JUDGEMENT.md was then created before the full read of the explicitly authorized continuation_012/physical_distribution_kernel/STATEMENT.md and PROOF.md. No other lane output or private project history was read.

Public-source tools: web search/open; one public institute PDF downloaded with PowerShell Invoke-WebRequest. Existing D:/texlive/2023/bin/windows/pdftotext.exe extracted that PDF. The complete relevant Theorem 3.2 proof was read in that text. Precise reading/fetch-failure scope is in PUBLIC_SOURCES.md.

Runtime discovery: the generic WindowsApps python alias was present but `python --version` exited 1 without output. The read-only workspace dependency locator then returned the existing bundled Python. No installation or upgrade was attempted.

Actual successful arithmetic runtime:

    C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
    Python 3.12.14

Executed check_exact_bounds.py with that runtime, retaining stdout in check_exact_bounds.output.txt. It uses only standard-library Fraction arithmetic and checks the rational inequalities in the analytic proof. It does not evaluate the 200th derivatives, solve scattering numerically, certify the entire theorem, or call an LLM.

Model provenance: parent instruction required Device A, Astra / ultra. This worker inherited its orchestration context and did not change the model, but the tool outputs available here do not independently attest the actual backend. No Device B, new native proof verifier, Lean process, paid API, nested agent, goal, Git operation, or publishing operation was used.

The final freeze script hashes the finalized packet and the retained source files. The manifest excludes itself and its subsequent verification output, so its dependency graph is acyclic. It is an integrity record, not a proof certificate.
