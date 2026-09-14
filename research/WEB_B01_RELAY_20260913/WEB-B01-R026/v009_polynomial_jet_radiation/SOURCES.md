# Sources and exact scope — R026/v009

## Frozen project sources

[S1] `sources/R026_v008_AUXILIARY_RESULT_original.md` is the original attached `v008_auxiliary_uniform_radiation/RESULT.md` (335 lines, Git blob `6967d39f7f2bbf62a401e497d3e46086bbfd2df7`). Used: sections 1–2, exact original auxiliary fields, the whole spherical plane-wave response, its entire complex-angle growth gap, and its positive-radial continuation. The new inhomogeneous polynomial relation and the parameter-jet exclusion are proved in the present RESULT. No old script was executed. This is not the remote adjoint-v008 paper.

[S2] `sources/R002_RESULT_original.md` is the 603-line original R002 result, Git blob `dbe9b032e0bba3ca2eb73c6a8e9ea00abfb710ea`. Used only for exact frozen source definitions and the auxiliary double-sphere fields (sections 1 and 3.1); its numerical root/spectral protection computations are not rerun or used as a new result.

All byte lengths, SHA-256 and Git blob identities are in INPUT.json. The old NOT_PUBLISHED/history text within source copies remains original. Its presence does not describe the new version's publication state.

## External primary source checked this batch

[E1] E. Bierstone and P. D. Milman, *Semianalytic and subanalytic sets*, Publications Mathematiques de l'IHES 67 (1988), 5–42. DOI: 10.1007/BF02699126.

```
https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf
```

Theorem 0.2 (printed page 6, PDF index 2): finitely many analytic maps with compact lifting sets covering a neighborhood, and preimages given by coordinate quadrants. RESULT section 5 explains explicitly how this yields an analytic arc in the particular semianalytic set {J=0, x^2+y^2>0}. No infinite-dimensional curve-selection assertion is used.

Theorem 6.4 (printed page 34, PDF index 30): for subanalytic functions with compact graphs and a specified zero-set inclusion, a power inequality holds. Applied only to J and x^2+y^2 on a compact finite-dimensional parameter box. The statement and proof were checked in parsed full text; the PDF image of printed page 34 was also inspected. Rendering PDF index 2 failed in the web tool, so its successful text read is not called a successful screenshot.

No claim of global novelty, independent mathematical audit, or numerical certification follows from these citations.

## Current remote increment retained, not a bearing theorem for the exclusion

Input commit `35ab56ee03ce3f02ddb99653769d3dc82a09969e` has `v008_adjoint_nonlinear_obstruction/RESULT.md`, blob `c5c81c34638cf92919985b974ee5d04bcc01275b`. Its real-Sobolev adjoint and weak-radiation sequence are retained unchanged. They are not used as a closed-range inverse, and the new proof does not reclassify them as a full-zero construction.
