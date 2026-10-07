# Execution provenance

Date: 2026-09-09. Helper task: discrepancy_geometry. RH_MODE = RETHLAS_ONLY.

The helper read only local AGENTS.md, data/relay001/continuation_015.md, the current local obtain-immediate-conclusions, construct-counterexamples, and search-math-results skill files, and its own newly downloaded public literature and newly written outputs. The root's initial memory initialization and preliminary judgment preceded this helper. No old proof or another task's memory was read. The root subsequently supplied its fresh phase-lift test and asked for a geometry/regularity compatibility check, recorded in PHASE_COMPOSITION_NOTE.md.

Requested model and reasoning: gpt-6-astra / ultra; effective backend UNVERIFIED. No helper was spawned. No verifier, Lean, Git modification, control-state modification, installation, runtime replacement, or external paid API was used.

Two native search_arxiv_theorems calls were made: the first for the full discrepancy-region construction; the second for zero-boundary-value H^1 truncation on arbitrary open sets. Native append-only memory records preserve the queries, findings, proof steps, decisions, and counterexamples under problem_id relay001/continuation_015 and branch_id helper_geometry. The second search's general elliptic Theorem 3.9 from arXiv:2305.07714 was not imported; the actual proof uses the elementary explicit truncation lemma.

The public author source was downloaded with PowerShell Invoke-WebRequest from https://oa.tib.eu/renate/server/api/core/bitstreams/acadb14e-dce1-496a-9971-0ac6d5e852fa/content to kress_obstacle_history.pdf. It was extracted with the already installed pdftotext executable using:

    pdftotext -layout kress_obstacle_history.pdf kress_obstacle_history.txt

The title, author data, section 2 definitions, Rellich statement, complete Theorem 2.2 proof, and relevant subsequent spectral discussion were read. This source is David Colton and Rainer Kress, Looking Back on Inverse Scattering Theory, OWP 2017-24, DOI 10.14760/OWP-2017-24. Its extra obstacle-boundary connectivity is expressly not imported. Its bibliography numbering around Gintides is inconsistent between text and reference list; no theorem depending on that citation was imported.

The mathematical result is analytic, with no numerical claim, computation, or execution-based mathematical certificate. CHECKSUMS.sha256 covers the fixed files in this helper directory and excludes the manifest itself. It is an artifact-integrity record only.
