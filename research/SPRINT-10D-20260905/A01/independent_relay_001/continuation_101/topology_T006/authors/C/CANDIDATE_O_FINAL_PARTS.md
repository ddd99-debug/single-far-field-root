# Final candidate O: exact object and actual revision provenance

The selected author-return object is CANDIDATE_O_STATEMENT_final.md and CANDIDATE_O_PROOF_final.md. This is an author candidate for independent reconstruction; no acceptance or service result is claimed.

| Object | SHA256 |
|---|---|
| Final statement | a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518 |
| Final proof | 3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23 |
| Final diff from first bound proof | 166690aa9c7ba44f046c2ae483757026dc47c3d13572d9fc224d7ade51590903 |
| Pre-review assembly repair diff | 8bb5eea86231eeba5087ac19e54c9edfe3d60f156f4e6f004d6cf90a81805d61 |
| Preserved first binding | 511a2834b0dda06d4bcc993e686c23e0f3c162710aa8024c4de884e59163f185 |

The exact parts mapping in CANDIDATE_O_PARTS.md applies unchanged to the final proof: Definitions; radial lemma R; C1, C2, C3, C3b and displayed recurrence (4); primary curve-selection lemma C5; O1, O2, O3; and the full final theorem O. C1 now additionally proves that phi_l(b)=0 makes E_l real and nonzero, evaluates phi_l'(b) by the Wronskian for l=0,3, computes E_0=a/b, and identifies the actual outer normal q_b and beta0. No other proof text changed from the first bound 9cee821d object. The final statement is byte-identical to the first bound statement and appears in full in the final proof.

## Actual revision chain

1. The original finite-block PROOF.md and INFINITE_OUTER_WALL_TEST.md remain unchanged. Their hashes are in both PARTS and the final binding.
2. Initial standalone assembly b95ae24b is preserved in evidence/CANDIDATE_O_PROOF_v0.md with its original binding_v0. The pre-review assembly repair produced 9cee821d: LF title stripping, explicit recurrence (4), expanded finite-support induction, finite trial-observation parameter scope, and explicit compact-lambda neighborhood argument. CANDIDATE_O_pre_review_repair.diff records the complete text difference. This was an author assembly repair, not a service rejection or a nonauthor verdict.
3. The 9cee821d proof, a9937bea statement, CANDIDATE_O_PARTS.md and their original binding remain unchanged. An additional v2 expansion (81e02294 proof) was saved in response to the earlier completeness request before the lead clarified that 9cee821d already addressed those points. Its own S/P, diff and binding remain preserved. It is not the base selected for final return.
4. Following the latest request, the final proof is exactly 9cee821d plus the short C1 radial-normal derivation. CANDIDATE_O_final.diff is the complete difference; evidence/CANDIDATE_O_BINDING_final.json binds it and records preservation checks. No original assembly script was rerun against the first bound files.

All revisions precede independent nonauthor review and any verifier service submission. No service rejection, previous acceptance, review verdict or historical verdict is a premise or provenance event. The lead alone freezes this object and decides subsequent eligibility and review.

## Artifact reproduction and actual failures

evidence/FINALIZE_CANDIDATE_O.ps1 performs only hash checks, the single displayed text insertion, diff production and artifact-marker checks. Its actual run returned exit 0. These checks establish assembly and byte facts, not mathematical correctness. Do not rerun an assembly script to refresh a frozen object; inspect its bound bytes and diff instead.

An earlier attempt to invoke the newly authored artifact-only Python helper returned exit 1 with empty stdout and no diagnostic. It produced no final binding or candidate files; the helper is retained as evidence and was not retried. PowerShell completed the same artifact operation. A closeout lookup used the wrong location data/c018_topology/T006.refs/BOUNDARY_C101.json and returned path-not-found; the actual root BOUNDARY_C101.json was then read. These are local packaging/read failures, not mathematical or verification rejections. evidence/CLOSEOUT_TOOL_FAILURES.json records their observed scope.

All complete public source PDFs/texts stay LOCAL_ONLY under downloads/. CHECKSUMS.sha256 excludes that directory; their exact source hashes/read scopes remain in evidence/READ_HASHES.json. No mathematical computation, numerical search, old-code replay, certificate replay, descendant, reviewer or verifier request was initiated during closeout.
