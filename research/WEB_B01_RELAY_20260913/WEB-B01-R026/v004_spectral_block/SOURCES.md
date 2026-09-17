# Sources and exact scope

## Frozen project inputs

[S1] sources/R025_JORDAN_RESULT_original.md: general Jordan full-load outgoing response; used without repeating the mode proof.
[S2] sources/R026_v002_RESULT_original.md: actual radial derivative, complete source and moving-output terms; the scalar-symbol nondegeneracy tests are not assumed to pass.
[S3] sources/R026_v003_RESULT_original.md, section 3: nonzero plane-wave term excludes constant phase for the same total field.
[S4] sources/R026_v001_RESULT_original.md: existing full finite-mismatch graph, only for the interface preserving all c_fin=0. The new spectral decomposition does not rely on a good-circle inverse from it.
INPUT.json gives bytes, SHA256 and Git blob for all four. Their candidate status is unchanged. No old script was executed.

## Primary external reference, not an independent audit

[E1] T. Suzuki and T. Tsuchiya, Hadamard variation of eigenvalues with respect to general domain perturbations, arXiv:2309.00273v2 (5 June 2024).
https://arxiv.org/abs/2309.00273v2
https://arxiv.org/pdf/2309.00273

Read scope: abstract/introduction, physical-domain pullback formulas (13)--(14) on printed page 4, and the finite symmetric matrix in Theorem 1 on printed page 7, including a page-7 screenshot. The page-4 screenshot attempt failed; its parsed equations were readable. The paper studies one-parameter first/second spectral variations; it is not cited for an unproved multivariate ordered eigenbasis. RESULT section 2 constructs the local Riesz cluster and matrix in the actual smooth shell, and section 4 derives the needed Hadamard matrix directly. No second-order eigenvalue theorem or numerical spectral data is imported.

A search also located Lamberti--Lanza de Cristoforis (2002), DOI 10.1017/S0017089502010157. Only its bibliographic description was located; full text retrieval did not succeed. It is not a load-bearing source here.

Green identities, compact-resolvent spectral projections, finite-dimensional analytic implicit functions, polynomial density and unique continuation are used in the explicit forms proved or instantiated in RESULT. No priority claim is made for classical spectral transversality.
