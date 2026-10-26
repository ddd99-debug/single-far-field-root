# W5: complete parameter dependence and retained-root composition

2026-10-24 · exploratory interface note · no fact/review.

## Exact literature assumptions newly checked

**Spence–Wunsch, [2203.10270v2](https://arxiv.org/abs/2203.10270v2), Theorem 1.1(i), Assumption 2.1.** Dimension 2 or 3; bounded Lipschitz obstacle with connected open exterior; bounded real symmetric uniformly positive base matrix and positive bounded base scalar coefficient, equal to their free-space values outside a bounded region; base matrix piecewise Lipschitz. Perturbations are holomorphic in finitely many complex parameters, vanish at zero, and have fixed support inside the truncation sphere (matrix support strictly separated from it). The exact DtN is used. In the paper's `k`-weighted weak norm, the hypothesis is

`||A0^-1|| max(||Apert||Linf,||npert||Linf) <= 1/2`.

The inverse is holomorphic there with norm at most `2||A0^-1||`. The proof factors the complete operator and uses a uniformly convergent Neumann series. Part (ii) additionally uses `C1,1` obstacle, `W1,infinity` base matrix and holomorphic perturbations in that coefficient norm for its stronger-space result. No nontrapping condition is part of (i).

**Dölz–Henríquez, [2305.19853v2](https://arxiv.org/abs/2305.19853v2), Corollaries 4.8–4.9.** Assumption 2.8: affine surface maps `r_y=phi_0+sum y_j phi_j`, each bijective and bi-Lipschitz onto a bounded Lipschitz boundary, with `(||phi_j||C0,1)` in `ell^p`, `0<p<1`. Assumption 4.4 requires a patch decomposition with `r_y o chi_tau` of class `C1,1`. For the sound-soft problem, positive frequency and real nonzero combined-field coupling, the pulled operators and actual solution densities are holomorphic in fixed `L2`. The proof retains the normal and composed incident-plane trace in the load. Lemma 4.10 adds holomorphic density and yields each fixed-direction far-field functional. General Corollary 3.3 also expressly requires invertibility at every real parameter and a holomorphic load.

Original PDFs/texts are reused under `../../materials/W4_FIXED_3e77d17/project/literature/papers/`. Current arXiv histories still identify v2 for both, checked this session. Their W4 notes retain prior provenance. No new download was needed.

## Transfer analysis: the distinction that matters here

The reference obstacle may be complicated and the full physical inverse large. The weak proof of the first paper is compatible with retaining channels, hidden fluid and exact radiation once the actual domain and spaces meet its assumptions. It cannot provide a favorable inverse norm without that input. Its `k`-weighted norm must be converted to the fixed project norm; it does not permit renormalizing `X`.

Finite-dimensionality makes the summability condition harmless for a genuinely affine finite chart, but the retained source path is not asserted affine. Composition through `beta(t)` and the six-root function must be justified. AFFC supplies smooth fixed-`h` composition, which is enough for finite derivatives. It does not assert analytic dependence of the rounded `C-infinity` min construction on its parameters. An ambient analytic solution map composed with a smooth path is only guaranteed smooth. Likewise a root equation involving `Re Z` is a real system; one cannot simply call that expression holomorphic in complex variables. A real-analytic extension and a uniform inverse-Jacobian neighborhood would have to be supplied before Cauchy estimates were used.

The inherited non-affine alternative, Henríquez [2610.14888v1](https://arxiv.org/abs/2610.14888v1), Assumption 2.1/Theorem 3.1, requires a compact collection of `C1,1` diffeomorphisms whose reference and image bodies are bounded, simply connected, and have connected boundaries. It gives a holomorphic Calderón projector on `H1/2 x H-1/2`, not a solution inverse. Its topology has not been established for the W5 retained design by this helper. It also does not make the path analytic merely because dependence on ambient shapes is analytic.

## Inherited interface and unpaid price

AFFC §§6,8 and W4 submitted proof §5 already differentiate the exact complementary inverse, pulled moment Gram and six-root equations. They do not differentiate the uniform `C0` source transfer. On fixed pulled spaces, use the complete identities

`u_t-u_s = A_t^-1[(f_t-f_s)-(A_t-A_s)u_s]`,

`u'_t = A_t^-1(f'_t-A'_t u_t)`.

At the fixed outer-sphere formulation `f'_t=0`; a boundary-integral load generally varies although the incident field is unchanged. Observation pullbacks must also be accounted for unless fixed near the observer. These are proposed interfaces for worker proof, not new accepted estimates.

The unpaid input is a small **combined** observed action after adding back the leading `Sl`, or its target pairings, on the actual root branch. A bound obtained by multiplying independent full inverse/coefficient/load norms can be finite and still fail at the resonance scale. Neither paper establishes a bound on `epsilon'_t` relative to `S` or `e_in`, nor a second-half endpoint.

Do-not-cite check: current GUIDANCE has no excluded paper list. No changed `h,n`, topology, nontrapping, mode deletion, incoming/outgoing substitution, or exterior-to-interior continuation is inferred.
