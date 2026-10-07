# Public-source and execution record

RH_MODE = RETHLAS_ONLY. Device A lead; Device B was neither started nor contacted.
History visibility: current task and original mathematical problem; fresh lane artifacts; public primary literature after PRELIMINARY_JUDGMENT.md was written.

## Retrieval record

1. Native search_arxiv_theorems: physical single-plane-wave phase independence and nested Dirichlet multiplicity. Full response: ARXIV_SEARCH_RAW.json. No returned theorem imported; the nearest item concerns several incidence directions for the 2D elastic system, not this scalar claim.
2. Built-in web fallback queries: '"inverse obstacle" "real and imaginary" "eigenvalue"' and '"acoustic scattering" "Rellich" "far field" Colton Kress pdf'.
3. One primary manuscript selected and read locally: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon and Euan A. Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering, Acta Numerica 21 (2012), 89–305. DOI https://doi.org/10.1017/S0962492912000037. Author manuscript https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
4. Native search_arxiv_theorems: explicit l=1 complex ball eigenfunction at fixed k. Returned arXiv:2005.04676 Lemma 3.4, arXiv:2201.00252 Lemma 2.2 and arXiv:1507.08674 Definition 1. These do not establish the queried 3D identity; none imported. The identity is proved directly. Search failure is not evidence of impossibility.

The manuscript was downloaded to downloads/relay001/high_frequency_acoustic_scattering.pdf, extracted with installed pdftotext -layout, and its context and relevant proof passages in Sections 2.1 and 2.4 were read. Complete applied statements and terminology checks are in FIRST_DEDUCTION.md. Lemmas 2.5 and 2.7 cite the classical literature rather than reproduce full proofs; the local deduction supplies the representation-asymptotic calculation and a spherical harmonic reconstruction of Rellich. Theorem 2.21's displayed statement and its truncation/Green-formula proof passage were read.

No all-incidence uniqueness theorem is used. Exterior well-posedness for a fixed obstacle is not inverse uniqueness. The source's boundary uniqueness discussion near Theorem 2.4 is not imported as an all-components statement for a disconnected domain; the local proof uses connected open-set interior unique continuation.

## Execution and isolation

- Workspace-only reads: AGENTS.md; explicit data/relay001 inputs; three local skill files; newly produced results, memory and download files.
- The named main.refs directory was absent at the initial check. It appeared during this invocation (creation time 12:05:36 UTC) and was noticed at final validation. Only its filenames/metadata were inspected, after the initial-stage artifacts were saved; no reference contents were read. See REFERENCE_ARRIVAL.json.
- Initial exact-path checks for the workspace's control and handoff files returned no contents. No parent directory, GitHub history, personal configuration or private transcript was read.
- No runtime installation, model fallback, paid API fallback, daemon, Device B dispatch, global formalization, or external message was performed.
- One scoped audit subagent was explicitly requested with model gpt-6-astra and reasoning_effort ultra. It is an in-session independent reconstruction, not a blind repository lane or final global nonauthor certification.
- No verify_proof_service invocation was made: the original full proof is incomplete, and the task's staging contract forbids submission of such a draft.
- No numerical or executable mathematical computation is claimed. The ball test is an exact analytic proof recorded in FIRST_DEDUCTION.md.
- Mathematical reasoning, decisions, rejected bridge and audit findings are persisted through native memory tools under memory/relay001/main.

## Reproduction commands

Run from the workspace, using installed binaries only:

~~~powershell
Invoke-WebRequest -Uri 'https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf' -OutFile 'downloads/relay001/high_frequency_acoustic_scattering.pdf'
pdftotext -layout 'downloads/relay001/high_frequency_acoustic_scattering.pdf' 'downloads/relay001/high_frequency_acoustic_scattering.txt'
~~~

The mathematical reproduction consists of the formulas in FIRST_DEDUCTION.md; no numerical root-finding or approximation is used. CHECKSUMS.sha256 freezes the local input, output, memory and selected-source snapshot.


