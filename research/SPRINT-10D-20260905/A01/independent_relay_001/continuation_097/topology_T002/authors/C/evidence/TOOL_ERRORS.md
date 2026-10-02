# Actual author tool errors and disposition

These are faithful records of observed errors, not mathematical verdicts. Native conversation/MCP records preserve the original calls. No verification request was submitted.

1. Initial memory_search request: problem_id c018_topology/T002, query C097, channels [meta,events,branch_states], limit_per_channel5. Response: `Error calling tool 'memory_search': Unknown channel 'meta'. Allowed channels: big_decisions, branch_states, counterexamples, events, failed_paths, immediate_conclusions, proof_steps, subgoals, toy_examples, verification_reports`. Corrected request used events and branch_states and returned existing author-start records. No memory initialization or claim was fabricated.

2. Web open of https://arxiv.org/html/1909.10174v3 returned `Failed to fetch ... (404) Not Found`. The source hasv1; https://arxiv.org/pdf/1909.10174 downloaded successfully to the author directory and pdftotext extracted it. The failed URL supplies no premise.

3. Initial exact-arithmetic command was `python results/c018_topology/T002/authors/C/geometry_check.py` piped to Set-Content for evidence/geometry_check.json. The command produced no stdout, and the subsequent file read failed with `Cannot find path 'results/c018_topology/T002/authors/C/evidence/geometry_check.json' because it does not exist.` Get-Command had shown the WindowsApps python.exe alias. No claim is made that this Python script executed successfully. The PowerShell BigInteger equivalent geometry_check.ps1 then executed with exit_code0 and produced the current complete exact-rational JSON log.

4. Search relevance limitations: the first built-in web search returned unrelated results, which were not used. A second generic theorem query about homogeneous harmonic polynomials returned unrelated polynomial results, also unused. A native memory query of predecessor T001 for transverse irrational-angle crossings returned no matches. These are absence/relevance findings, never evidence that a mathematical claim is false or new.

5. Early author arithmetic error: cos(beta)=3/sqrt(29) at the x1=0 endpoint was wrong. The corrected value is sqrt(3/8), derived from |Ax|^2/a^2=8/3. Both the wrong value and its correction are preserved in ATTEMPTS_AND_FAILURES.md and native failed_paths. The exact-rational successful check validates the corrected value only.
