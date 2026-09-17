# Sources and scope

All parent PDE claims retain AUTHOR_CHECKED_PARTIAL_RESULT / author-candidate status. No independent audit or canonical promotion is asserted.

## Direct continuation

- GOAL20B_20260916/rankone_resolvent_v001/RESULT.md, §§6–7: exact original rank-one inverse, rowwise known-error bounds, and remaining amplitude/phase/feedback obligations. The original proof text and numerical raw are carried unchanged.
- GOAL20B_20260916/inner_geometry_transport_v001/RESULT.md, §§1–4: the same comparison R_g=a+kappa_g, source lambda_g, Bg, and physical amplitude definition. Original proof and raw are carried unchanged.
- GOAL20B_20260916/density_jet_v001/run1/density_jet_certificate.json: all259 original amplitude preconditioner coefficients, checked again against the actual Rhat array.

## Exact original numeric objects

All old paths below are under research/WEB_B01_RELAY_20260913/WEB-B01-R026/v031_goal20_schur_feedback at fixed input commit bdc5b66b35475e3b9ff58c4ebe64ab176985a286:

- inputs/generator_input.txt and head128_source_outgoing.txt;
- run1/mixed384/mixed_amplitude_quadrature.txt and mixed_matrix.txt;
- run1/feedback256/schur_L.txt, schur_B.txt, schur_X.txt, schur_xf.txt, schur_inverse.txt;
- run1/check256/finite_feedback_certificate.json;
- code/assemble_mixed_feedback.cpp, inspected to establish array ordering and the physical quadrature meaning, not executed.

Original mounted/archived bytes were used without research regeneration. Individual sizes/SHA256 are in INPUT_FILES.json. This does not claim a fresh current-HEAD read or a rerun of the original solver.
The amplitude comparison is independently made against the exact saved last row; the old program is not trusted to have bounded its own rounding errors.

## Public primary references checked2026-09-17

[EXT1] NIST DLMF §10.49, especially the finite spherical-Hankel formulas and sums of squares: `https://dlmf.nist.gov/10.49`.

[EXT2] NIST DLMF §18.3: classical Legendre polynomial normalization and orthogonality: `https://dlmf.nist.gov/18.3`.

[EXT3] NIST DLMF §3.5, Gauss quadrature: degree of exactness, positive Gaussian weights and Gauss–Legendre formulas: `https://dlmf.nist.gov/3.5`.

These sources supply standard formulas, not the new numerical certificate. The analytic amplitude domain, complete evaluation/tail bounds, real-root residual certification, signed trial assembly and the current matrix/RHS error channels are derived in RESULT and executed by this increment's code.
