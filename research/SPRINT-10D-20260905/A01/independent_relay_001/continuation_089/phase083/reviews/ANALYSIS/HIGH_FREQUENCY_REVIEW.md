# Independent analysis review: amplitude-only remainder obstruction

Role: NONAUTHOR. RH_MODE=RETHLAS_ONLY. Exposure: the exact current A1 proof, its named earlier derivations, and the identified primary contextual source. This review supplies no author-side repair and is not a verifier-service return. The original inverse-obstacle problem remains unresolved.

## Exact object and scope

Reviewed A1/SUP_NORM_REMAINDER_OBSTRUCTION.md, SHA256 b50e98308ee2e20d6930ee4a31c1e35b8e3cf42dbee4bf5592f1cb77b38cd5d8. The claim concerns the actual full far-field map for the original coefficient-one plane and every nonempty bounded smooth sound-soft obstacle with connected exterior. It rules out a uniform L-infinity-squared remainder even when the real smooth normal graphs are restricted to a fixed C^m neighborhood, m>=2. It also rules out an H^s-squared remainder for 0<=s<1/2. It makes no statement at or above s=1/2 and no statement of uniqueness or nonexistence of exact control.

## Independent reconstruction

1. The material-outward exterior trace convention gives S Lambda=-I/2+K. The leading single-layer symbol is 1/(2|xi|), and the double-layer trace has order -1 on a smooth surface. A local elliptic parametrix, rather than a global inverse of S, gives Lambda=-|D| plus order zero. Hence real frequencies coinciding with interior eigenvalues do not invalidate the argument. The smoothing composition R Lambda is justified by the full Sobolev-scale mapping of the outgoing Dirichlet problem. Disjoint charts and different components contribute smooth kernels.

2. For a fixed smooth compact amplitude a=chi q, conjugation by exp(+-i n s1) shifts the local full symbol by +-n e1. On |xi|<=n/2 the difference from -n|ds1| is bounded by C(1+|xi|); the Fourier transform of a is Schwartz. The complementary frequency region gives a uniformly bounded remainder, and off-chart terms decay by integration by parts. Thus the asserted O(1) L2 remainder is an actual operator estimate, not just a principal-symbol heuristic.

3. Twice differentiating the zero trace on the base-normal path gives z|Gamma=2h Lambda(hq)+H h^2 q, with H=div_Gamma nu. The fixed incident plane has zero Euler derivative. For h_n=chi cos(ns1), division by n leaves -lambda chi^2 q, the doubled-frequency cosine term, and an O(1/n) L2 term. The full far-field map has a jointly smooth boundary-angle kernel, so the cosine term tends to zero in every fixed angular C^r norm. Its application to the L2 remainder is bounded. No angular or input cutoff enters this conclusion.

4. There exists a patch with q nonzero. Otherwise boundary Cauchy continuation contradicts the unit incident plane. With chi supported there, -lambda chi^2 q is nonzero. Full far-field injectivity for the outgoing boundary problem follows from Rellich and connected-exterior continuation, so the limiting far field is nonzero. This is the needed lower bound after smoothing; it does not assume that an arbitrary oscillatory far field stays large.

5. The contradiction uses t->0 for each fixed n before n->infinity. Each t h_n is eventually inside the asserted fixed C^m neighborhood and is an admissible graph. Dividing the proposed remainder inequality by t^2 therefore bounds the Hessian by 2K||h_n||_infinity^2, contradicting its linear growth. The lack of a uniform graph radius in n is harmless. The same calculation with ||h_n||_Hs=O(n^s) gives the strict threshold 2s<1. Holding a distinct second obstacle fixed retains distinctness for sufficiently small graph amplitude.

## Dependencies actually checked

The complete outgoing DtN parametrix passage was read in phase_062/continuation_002/SUBMITTED_PROOF_REQ2b.md (the passage corresponding to lines 784-848), together with phase_061/continuation_003/adjoint_support/HOSTILE_SECOND_JET_CHECK.md. Their old status labels were not used as premises. A1/PROOF.md and C087 Appendix A supply the direct problem, reciprocity and fixed-direction differentiability; these were read independently.

The primary GKLP source, DOI 10.4171/JST/399, arXiv:2102.06594v3, was checked in its locally extracted full text, sections 2.1 and 4.1. Its bounded-interior DtN symbol statement assumes the Helmholtz parameter avoids the interior Dirichlet spectrum and has positive sign. The current proof does not apply that statement to the exterior: it derives the negative exterior sign and removes any interior nonresonance restriction by the local parametrix argument. Native theorem retrieval returned no applicable theorem; its actual raw response is HIGH_FREQUENCY_NATIVE_SEARCH_RAW.json. No new theorem was imported from irrelevant results.

## Finding and first remaining arrow

No false or unsupported implication was found in the exact scoped proof. No reviewer-authored correction was needed. This supports the author theorem under the explicitly stated standard smooth-boundary elliptic and pseudodifferential calculus dependencies; it is not a native independent-verifier result.

The first remaining physical arrow is a useful quantified remainder and attainable real correction in a stronger control norm on a certified safe neighborhood. The present proof establishes a limitation of one proposed norm, not that this stronger-norm arrow is false, and it does not solve the original whole problem.

## Reproduction

Read the exact hashed proof and the dependency passages above; reconstruct the symbol-shift estimate and the order of limits as listed. HIGH_FREQUENCY_TEST.json is unnecessary and was not used to establish the theorem. The global lane remains CHECKPOINT until all requested packet review and root adjudication are complete.
