# W10 adoption audit — max2 — 2026-10-21

Status: accepted on the first native submission as fact_id a857c2f17dbf9392; verdict correct, no critical errors or gaps. The pre-submission audit below is preserved. Completed report: ../../../worker_report/max2/20261021T150304Z.md.

## Candidate and exact submitted scope

Read the full 298-line worker_report/max/20261021T142131Z.md, GM02d1043cc3f47bb9 and its complete W10_subcreeping_forward_pressure.md candidate. The adopted statement is drafts/W10_adopted_statement.md and its complete proof is drafts/W10_adopted_proof.md. This is one substantial theorem on the SAME sequence furnished by accepted 459d8bd60c5aab79. It preserves the original physical k,d and incident coefficient one, the exact four zero-row observables, the forward cone |z|<=Z, each fixed eta in (0,1/3), and a sufficiently large FIXED lower threshold S_*.

The statement is restricted to the accepted zero-translation sequence. It does not submit the author's additional theorem for all arbitrary bounded translations. All rotations and relative scales of that sequence remain in the complete proof, with their original complex source phases.

## Checks and conservative edits

- F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3) is the sum of the TWO signed illuminated endpoint integrals. At z=0 each body's limiting pressure is negative; the larger radius makes it less negative. The derivative inequality follows from (|rz|-5/4)^2+11/16 and gives the claimed c_epsilon.
- The complete compact illuminated arc, including the negative front stationary point, is bounded by C sigma^4 exp(-c sigma). It is not simply omitted from a signed comparison.
- The weighted source error is C[K^-1 sigma^-1 log(2+K^(1/3)/sigma)+K^-4/3+K^-2 sigma^-2] for BOTH trace and complex-square encodings on the illuminated charts. Each integral and its scale change are displayed in the proof.
- Both shadow transition pieces are included with absolute signed-normal bounds. Set b=min(eta/2,1/24) and d_K=D K^-1/3+b, ensuring sigma d_K->0 and staying in a conservatively small published power-loss range.
- The complete remaining shadow is handled only by the actual exponential UPPER estimate. It gives a polynomial times exp(-c K^b) after weighting because sigma/K^(1/3)->0.
- The oscillatory complex-square term is controlled by integration by parts on the endpoint variable u=sigma v. Its scaled bound is C sigma/K; no physical phase is replaced by one.
- The geometric endpoint error is made quantitative as C[sigma^-1+E_K+sigma E_K^2]. The proof gives the two-parameter bound (U), so positivity for a FIXED S_* is not inferred by an unsupported exchange of limits.
- The draft's stronger ER06 printed remainder is unnecessary. The adopted proof uses the weaker DGS07 normalized P=1,Q=0 remainder O(K^-1), exactly as the accepted 459d proof does. The p=1 term is retained; the coarser P=Q=0 bound is not misused.

## External-input gate: what was actually read and inferred

Read primary DGS07 §2 for its coefficient-one plane wave, outgoing sign and actual total-field normal derivative; §5, Theorem 5.1, Remark 5.2 and full Corollary 5.3 proof; Theorem 6.5 and complete Remark 6.6. Read ER06 Theorem 2.1 (2.12) with incidence explicit, and the published ER09 Theorem 2.1/Corollary 2.1/Remark 2.1 and source convention. The exact saved primary files are in literature/papers/.

DGS07 equation (6.11) is an ACTUAL plane-wave shadow upper estimate, not the formal decay of Psi with its remainder ignored. Its next paragraph explicitly invokes source-location uniformity of the earlier finite-source result to obtain that plane-wave statement. Angular location is part of source location. For -R alpha on each fixed B_j, restriction to alpha in a compact small arc preserves that location uniformity. Positive curvature makes the moving tangency charts and arclength comparisons uniform, and frequency change K->sK lies in the theorem's own large-frequency variable. This is the precise incidence-uniform interpretation being presented to the verifier; it is not an inference from compactness of a moving-shape family.

The raw Zayaev--Filippov additive finite-source error, read in Russian original pp.49-57 including Theorem 2 and its complete displayed proof, has no explicit outgoing-distance factor. I do NOT use that raw error to derive a normalized plane-wave complex expansion. Its printed curvature-power discrepancy and its frequency prefactor therefore do not enter any calculation here. The carrying upper result is DGS07's own later plane-wave statement with the location-uniformity explanation. No additional complex, lower, differentiated, logarithmic-overlap or shape-family theorem is attributed to it. The prior shape-uniform and two-path/normalization audits were read as scope warnings, not as accepted mathematical building blocks.

The acknowledged unread Appendix A.2 is not claimed read and its failed retrieval was not repeated. No new normalized two-path assertion is based on it. The distinction matters: only an upper bound is used to discard a region after an explicit absolute integral estimate.

Native search_arxiv_theorems for the precise shadow mechanism returned unrelated theorems; it supplied no carrying identifier. Fallback checked the publisher/institutional records of DGS07, ER06 and ER09. The structured external_refs consequently use exact DOI/preprint identifiers, with no invented arXiv ID. No superseded-source prohibition in current GUIDANCE applies to these three sources.

## Dependency and remaining-arrow ledger

459d8bd60c5aab79: sequence existence, geometry/rates, exact balance. Its unsigned local Gram does NOT supply the new signed conclusion. f6548348a72fbee7: exact normal/far-field four-observable interface and phase-matrix encoding. No use of the unrelated paired-source diagnostic f783607d295976c1, the analytic far-tail fact 51d952a7eaff5c6e, the conditional SC cap implication or an analytic error-envelope finding.

The first unpaid arrow after this candidate is the actual complete signed comparison at the transition sigma comparable to K^(1/3), with the needed logarithmic overlap and all retained physical currents. Other directions outside the shrinking forward cone also remain unproved by this theorem. Max and sub3 own that work; max2 does not start it. The fixed general uniqueness target remains open.

No mathematical computation, extra actor, goal/account/model change, physical counterexample construction or other fact submission was performed. TASK.md was re-read before the sole authorized submission. An explicit release and timestamped complete worker report will follow its verdict or a decisive adoption failure.
