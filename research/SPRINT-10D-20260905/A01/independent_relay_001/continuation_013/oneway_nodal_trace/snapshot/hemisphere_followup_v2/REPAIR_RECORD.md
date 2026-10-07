# V2 normalization repair record

## Trigger and scope

The actual completed native audit of v1, run 20260909T075013Z_e3123c8a6ebb, returned **wrong**: two errors, zero gaps, 82 sequential checks, and all 23 arithmetic assertions passed. The four requested report artifacts were read completely, including all sequential checks and all foundational sections. Their byte-for-byte copies are in prior_native_report. Their original and copied SHA256 values are recorded in repair_artifacts.json.

The author has not invoked another verifier. V2 is an author-repaired candidate awaiting the controller's complete fresh verification. The old wrong verdict remains attached to v1; it is not overwritten, omitted, or represented as a verdict on v2. M74, v1, and the source native-report directory are unmodified.

## Exact mathematical changes

1. General-v scope in STATEMENT.md is explicit: v is any fixed real vector, not assumed unit; partial_v=v dot grad; nonzero g and a>0 force v!=0. Constants may depend on fixed v. This clarifies the existing quantifiers rather than restricting them.
2. PROOF.md section 1 replaces a<=1 by a<=|v|, with the reason: a nonzero distribution has nonempty support and omega dot v<=|v| on S^2. The same paragraph records v!=0 and the unnormalized directional derivative convention.
3. Section 1 explicitly allows fixed-v dependence of the angular-derivative constants, while retaining independence from t. The cutoff, polynomial order and exact exponential threshold a are unchanged.
4. Section 7 uses the nonzero v already forced by the support hypothesis. At a maximizing boundary point the outward unit normal is v/|v| and v dot n=|v|>0. The remaining Cauchy-data argument is unchanged.

REPAIR.diff is the complete unified textual diff of STATEMENT.md and the entire eight-section PROOF.md against the frozen v1 files. repair_artifacts.json supplies the old/new byte hashes and line-ending counts, so the diff does not obscure byte provenance. No example, radius, direction, coefficient, beta, energy identity, root bracket, or conclusion was changed. The exact-check source is byte-identical to v1.

Accompanying RESULT.md, RESUME.md, ATTACK_LEDGER.md, AUTHOR_AUDIT.md and SOURCES_AND_PROVENANCE.md are updated only to identify the new v2 paths, the prior wrong verdict, and the repair/verification boundary. The freeze script lists the new repair and prior-report artifacts. REPAIR_RECORD.md, REPAIR.diff, check_repair.py, its log, repair_artifacts.json, and the separate raw rerun logs are new. These provenance changes are not hidden mathematical changes to the candidate.

## Full-proof normalization audit

| Location | Normalization dependency checked | V2 conclusion |
| --- | --- | --- |
| Statement/general hypotheses | No assumption | v may have any positive length; v=0 is excluded by the existing support premise. |
| Section 1/PDE | Unit length of omega, not v | Delta W=-k^2 W uses omega in S^2. partial_t=i partial_v remains valid for every real v. |
| Section 1/support bound | Upper bound for omega dot v | The correct maximum is |v|; a can exceed one. |
| Section 1/cutoff | Derivatives of s=omega dot v | Factors depending on |v| enter constants; total t-degree stays at most m. The exact exp(-ka t) estimate is unchanged. |
| Section 1/injectivity | Invertibility of s near support | Uses s>=a>0, with no unit-vector assumption. |
| Section 2/current and commutator | Directional derivative and x dot v | Identities are homogeneous in v and require no normalization. |
| Section 2/second derivative | Two occurrences of v | Both derivative energy and boundary term scale quadratically; the coefficient four is unchanged. |
| Section 3/ball Fourier integral | Arbitrary Fourier vector xi | Rotational invariance concerns xi/|xi| only when xi!=0; xi=0 is separately defined. No general-v assumption occurs. |
| Sections 4-5/first example | Explicit unit vector | v=(1,2,3)/sqrt(14) is actually unit; beta and all computations remain valid. |
| Section 6/phase direction | Explicit unit vector w | w=(1,1,1)/sqrt(3) is defined directly. It is not the unnormalized general v. |
| Section 7/diagonal comparison | Real lambda_j and positive norm | The scalar algebra is independent of normalization. Its spatial counterexample uses the explicit first-example v. |
| Section 7/boundary geometry | Outward unit normal | n=v/|v| and v dot n=|v|>0; continuity yields a nonzero factor on an open patch. |
| Section 7/noninvariance | Nonzero direction | Already follows from the support premise; no new hypothesis has been inserted. |
| Section 8/second example | Explicit construction and proof of unit norm | Equations (17)-(19) normalize v and give projections (h,2h,3h). No change is needed. |
| Section 8/rotation | Explicitly prescribed unit target | That stated special construction remains correct; it is not used to restrict the general theorem. |

No further hidden unit-v dependence was found in the complete proof.

## Independent scaling consistency check

Write L=|v|>0 and u=v/L. Without changing g or the spatial domain,

    W_v,t(x)=W_u,Lt(x), H_v(t)=H_u(Lt), partial_v=L partial_u.

The support threshold for u is a/L. Hence the unit-direction decay, if expressed in these variables, has exponential exp(-2k(a/L)(Lt))=exp(-2ka t). The polynomial factor (1+kLt)^{2m} is at most max(1,L)^{2m}(1+kt)^{2m}, absorbed into a fixed constant. H'_v=L H'_u and H''_v=L^2 H''_u. In the boundary term both v dot n and partial_v acquire L, giving the same L^2 scaling as the derivative energy. This check confirms the general formulas without imposing L=1.

The verifier's explicit counterexample to the old unused bound is preserved: g=delta_e1, v=2e1, a=3/2 has nonempty supported spectrum and violates a<=1, while satisfying a<=|v|. At the support point of a ball in direction v, n=e1=v/|v| and v dot n=2. The repair check also tests the exact nonunit vector (-3,4,0) and its normal (-3/5,4/5,0). These finite arithmetic tests supplement the general derivation; they do not replace it.

## Evidence and history

The unchanged 23-check executable and its old final .log.txt file are preserved. A new raw-byte rerun writes separate stdout/stderr logs and reports exact equality with the old log, retaining any mismatch honestly. The normalization checks and original/copy integrity checks are also recorded. No third-party literature PDF, HTML or extracted full text is included. All new reports are original local verification/repair records.

The repaired result remains an exact countertest of an intermediate scalar-energy bridge. Neither constructed field has a complete bounded zero boundary. The strict-hemisphere whole-boundary theorem and the original fixed-plane inverse obstacle problem remain unresolved.
