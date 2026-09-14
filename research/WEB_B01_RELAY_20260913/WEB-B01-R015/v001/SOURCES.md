# R015 sources and exact use

## Frozen research inputs

Repository: ddd99-debug/single-far-field-root.
Mathematical ref: 4bb6c4d5158b7ab438e3005011f223e639820ead.
All paths below begin research/SPRINT-10D-20260905/A01/independent_relay_001/.

- continuation_038/native_phase_024/A.md; blob 906c8fade76bb4a7934f6a63fffb38a39c1a23ff. Full previously read proof reused; this batch reread the exact finite-jet/exterior certificate and regular tensor definitions. Uses the terminal-width outgoing construction, full Green identities, positive-width Fourier equivalence and finite-derivative bounds. Does not infer certificate validity from arbitrary analytic walls.
- continuation_038/native_phase_024/B.md; blob a2faf01f7a3070761c33b2f63f25716e03fb8a5f. Previously fully read exact coefficient-Schwarz/Fredholm criterion reused. No independent recertification or claim that the symbol remains nonzero on the unknown branch.
- continuation_038/native_phase_024/C2.md; blob ba2e40a8f4d57215ab15ae646ffa841091f156ff. Final complete version, not an earlier sketch. The batch reread actual finite bordering, full moving-geometry estimates, all-mode normalized Q discussion, scale iteration and retained-width completeness. Existing continuous/C1 status is not silently upgraded; R015 supplies the complex-domain and common complex-parameter-ball argument.
- continuation_039/native_phase_025/A.md; blob 89eb30ce10cfda97832759bbb7a05fccb7b7de21. Full file reread this batch. Sections 3–4 provide already existing coefficient-free physical records with z nonzero approaching an auxiliary base, in a fixed annulus. This is an inherited author-candidate existence premise, not a new numerical result.

R014/v001 RESULT and R013/v001 RESULT are locally hash-bound in INPUT for the exact continuation gap and earlier analytic-field comparison. Their solvers are not run. R009/R011 are scope/orientation comparisons only. No earlier PASS replaces a proof.

## Primary external material

1. NIST DLMF §10.49(i), equations 10.49.1, 10.49.6 and 10.49.7.
   https://dlmf.nist.gov/10.49
   Read the explicit finite spherical Hankel formulas. R015 reverses the finite sum and proves its own uniform complex-radius O(1/l) bound. That bound is not imported from a floating-point calculation.

2. E. Bierstone and P.D. Milman, Semianalytic and subanalytic sets, Publications Mathématiques de l'IHÉS 67 (1988), 5–42; Theorem 5.1, printed pages 30–32.
   DOI: 10.1007/BF02699126
   https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf
   https://pmihes.centre-mersenne.org/articles/10.1007/BF02699126/
   Exact theorem and proof text read, reusing R013's already identified theorem. This batch's successful page images are printed pages 30 and 32; the page-31 screenshot returned a cache miss, but its parsed proof text was available. No claim that all three screenshots succeeded.
   Used only for the CLOSED finite-dimensional analytic set c^{-1}(0) in an actual finite parameter ball. Properness lifts a convergent sequence. R015 explicitly gives the subsequent nonconstant analytic direction and complete physical lifting. It is not applied directly to the infinite-dimensional geometry space.

A broad method search also returned Nash–Moser abstract papers. No theorem from an unread paper, no generic no-loss inverse theorem, and no Sobolev theorem is used as a replacement for the actual complex scale argument. No global novelty/priority claim is made.

## What the script does not verify

verify_analytic_chart.py checks only newly derived exact coefficient identities, exponent cancellation and abstract dyadic-majorant algebra. It does not verify the general PDE regularity, Fredholm theorem, all-angle complex geometric certificates, proper uniformization theorem, or a numeric parameter box. All scientific claims remain author-checked proof candidates; independent review and local RH are NOT_RUN/NONE.
