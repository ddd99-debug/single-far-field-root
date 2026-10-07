# Phase attack: developed routes, exact checks and remaining boundary

The original fixed k,d, coefficient-one plane wave and full smooth obstacle class were retained. The continuation input manifest was read. No earlier frozen proof was modified. No new native verifier, paid API, installation, B process or publication was started by this helper.

## Selected route and why it advances the earlier necessary condition

The earlier phase-period theorem forced nonzero winding in a bounded Dirichlet discrepancy domain of any hypothetical nonunique pair. The outgoing monopole example then showed only that the PDE, incident normalization and radiation condition did not eliminate vortices. It lacked a complete physical boundary.

The present construction specifically addresses that missing physical realization. Two small apertures couple the exterior field of a sphere into its cavity. Close to the first l=1 interior eigenfrequency, but off it, the interior Poisson response has an isolated three-dimensional pole. Two complex coefficients are forced to be independent at suitable aperture positions by Cauchy uniqueness and the prescribed plane-wave asymptotics. The resulting rank-two zero is robust under the exact window limit and subsequent smooth thickening.

The small-aperture limit was developed rather than assumed: q0=O(epsilon^3), ||h||2^2=O(epsilon^4), weak H^(1/2) profile convergence, positive mass kappa, and smooth-kernel moment convergence give the precise epsilon^3 transmission law. Large-order spherical coefficients justify the bounded lower-order operator perturbation. The resonance, aperture and thickness limits are taken sequentially.

## Exact hostile check: physical s-wave monopole repair fails

For a sound-soft sphere of radius R, the l=0 scattered coefficient in the full plane-wave expansion is

    C_R= -exp(-ikR) sin(kR)/k.

If all higher modes are discarded, the putative total field is p+C_R exp(ikr)/r. Any zero of that truncated field must have r=|C_R|=|sin(kR)|/k<R. The strict inequality follows from |sin a|<a for every a>0. If C_R=0 there is no zero at all. Thus simply replacing the previous arbitrary monopole strength by the physical sphere's monopole coefficient cannot produce an exterior vortex. This is an exact failure of that repair, not a claim about the full sphere series. It motivated a cavity response rather than another exterior sphere scan.

## Checks against hidden hypotheses

- The two complex aperture drives are actual values of one physical closed-sphere normal derivative, not freely prescribed boundary controls or two incident waves.
- The radius approaches an l=1 pole only after the exact screen transmission result is proved at fixed nonresonant R. Constants may depend on R; no pole-uniform coercivity is needed.
- The screen is auxiliary. The final obstacle is a smooth solid thickening with open windows and connected exterior, and its own exact physical solution supplies the vortex.
- The comparison normalization changes no physical problem; the final field is unnormalized, with coefficient-one incident plane and outgoing scattered part.
- The existence proof gives sequential thresholds, not a numerical residual or an explicit numeric parameter certificate.
- A local vortex curve and linking phase loop are proved. A globally closed zero curve or an additional complete zero surface is not.

## Precise next physical question

The presence of a physical vortex would eliminate a broad no-vortex strategy but leave the original problem open. The sharper remaining issue is whether an equal-data competitor can produce a bounded region whose entire boundary is a zero set while trapping such winding. In this construction the cavity apertures have nonzero transmitted trace, so they cannot simply be capped and called a second sound-soft obstacle. A proof or exact construction controlling those complete boundary values would be a new required step.

The complete normalized candidate is STATEMENT.md plus PROOF.md, with SOURCE_AUDIT.md identifying standard dependencies. It remains author-side and unverified until the controller obtains an actual fresh native report.

## Contribution and check provenance

The phase author developed the two-window transmission, independent physical driving coefficients, isolated degree-one projection, sequential limiting choices and local vortex persistence. The controller independently reconstructed the window energy and weak-profile scaling in `../phase_window_check/WINDOW_ENERGY_CHECK.md`.

The helper `/root/finite_span_attack` independently reconstructed the complete screen-to-smooth bridge in `../thickening_check/SCREEN_THICKENING_BRIDGE.md`. Its explicit smooth defining function and exact positive Hankel polynomial estimate were incorporated into sections 6 and 7 of this candidate. These are mathematical contributions to the submitted proof, not a claim that the helper remains an independent fresh verifier of those final contributed passages. Its separate capacity, density, Mosco and convergence checks found no further gap. Disjointness of the closed window disks is retained explicitly; allowing tangent rims would invalidate the asserted regular-level geometry.

The exact rational program `exact_hankel_check.py` independently multiplied the finite Hankel polynomial and its conjugate for l=0,...,12, recovering the positive coefficients used by the all-l ODE recurrence. The saved JSON reports success for these finite algebra checks only. It does not certify a physical zero, prove the limiting PDE theorem computationally, or constitute a native verifier result.

No numerical threshold is asserted. No Lean theorem or axiom audit is claimed for this candidate. The exact standalone mathematical input will be frozen for the controller's fresh native submission; any later correction must use a new version rather than overwriting that frozen input.
