# Exact candidate O composition and bindings

Standalone mathematical statement: CANDIDATE_O_STATEMENT.md, SHA256 `a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518`.

Standalone mathematical proof: CANDIDATE_O_PROOF.md, SHA256 `9cee821dcf706549ced9f576a3f615c0a68c2497156328714588ffe5d5fe114b`.

| Required part | Exact location in standalone proof | Source and packaging detail |
|---|---|---|
| Actual geometry/source/full residual | Definitions; final theorem statement | Same q_z, real c_j, lambda and p. Only inner radius is restricted to V_N; outer is arbitrary smooth. |
| Complete fixed-radius estimates | lemma R | Exact convergent Frobenius-series proof, checked against the full lead/RADIAL_DEPENDENCY_CHECK.md and C095 an:radial-asymptotics. No numerical bound or verdict used. |
| C1 | lemma C1 | Exact original seed/control-denominator proof. |
| C2 | lemma C2 | Actual forward CFIE, physical outgoing solution and real-Hilbert analyticity. Scope clarified to each finite-parameter analytic trial outer family; O1 subsequently eliminates the unrestricted outer graph. |
| C3 | lemma C3 | All actual source, center, lambda and control derivatives; only inner wall has the finite-degree hypothesis. |
| C3b | lemma C3b and displayed recurrence (4) | Full one-sided thin-fluid-collar proof; recurrence reproduced in this object so it has no external numbered-formula dependency. |
| C5 | lemma C5 | Complete primary BM theorem statement/definitions and the general compact-lift quadrant proof of analytic curve selection, without assuming the finite-block conclusion. |
| O1 | lemma O1 | Exact all-angular real outer-root elimination, scalar analytic contraction, full phase residual. |
| O2 | lemma O2 | Actual plane response and exact nonvanishing infinite phase tail. |
| O3 | lemma O3 | All-order genuine-inner-field induction, real unrestricted outer radius, and infinite phase-tail contradiction. Finite-support induction is written explicitly. |
| Final theorem | final theorem O | Complete statement copied from standalone statement; compactness/uniform delta and original-k,d similarity spelled out, with no reference to an omitted theorem C. |

Preserved prior files:

- PROOF.md: `9478b8cef8bf8824e7d153cd94fe6cfc34cdac01c436ea333adb99095a6c7fa9`.
- INFINITE_OUTER_WALL_TEST.md: `d006ff067a749da9d9b43b3522f57dc8ef4fd138d0ee9b39c6ecb9ef40a9f3d3`.

evidence/ASSEMBLE_CANDIDATE_O.ps1 checks these hashes before assembling the new object. It copies the required exact sections, applies the explicit scope/numbering changes above, adds lemma R and the exact standalone statement, and saves evidence/CANDIDATE_O_BINDING.json. No old file is edited. Assembly is file composition only, not mathematical computation or proof verification.

An initial assembly draft is preserved as evidence/CANDIDATE_O_PROOF_v0.md, with its original binding in evidence/CANDIDATE_O_BINDING_v0.json. Its proof hash was `b95ae24b2cf29c765d7a730b440e1a984f72d544e03aaf7537d5723df869e21a`. The standalone repair corrected LF title stripping, inserted recurrence (4) after extracting it from the finite-block proof, expanded the inner support induction, clarified C2's parameter scope, and replaced the now-omitted theorem-C reference with the actual compactness/delta argument. The prior two original proofs were unaffected. Neither draft has a verifier or nonauthor verdict.

Public full PDFs/texts are LOCAL_ONLY. Exact downloaded-source hashes and explicit read scopes are in evidence/READ_HASHES.json; the statement and proof name the sole public imported theorem and its full hypotheses. The lead alone freezes for independent reviews and decides any later service request. Author service status remains NOT_SUBMITTED.
