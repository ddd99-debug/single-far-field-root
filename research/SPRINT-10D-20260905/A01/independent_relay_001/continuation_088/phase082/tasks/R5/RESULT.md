# C088 R5 realization lane

Terminal verdict: **CHECKPOINT**.

Original problem remains **UNRESOLVED**. No exact physical same-data pair, controlled non-diagonal near-root, or new general static restriction was obtained. RH_MODE=RETHLAS_ONLY. Fresh history-aware author context, inherited gpt-6-astra/ultra; effective hidden backend UNVERIFIED. No descendants, verifier/model launches, service changes, Git or Goal actions.

## Actual new work and its limits

The final concrete realization input was the pair of strictly nested, nonaxisymmetric analytic radial obstacles in `GEOMETRY.md`, of dimensionless radii approximately 5 and 8 with exact radial gap pi. These are finite legal original geometries, with the coefficient-one original plane restored by the explicit k,d scaling. The full exterior problem was approximated using real interior source points; these sources are numerical basis functions, not a purported exact finite-source physical endpoint.

`ERROR_BOUND.md` derives a complete-boundary H1-error-to-actual-far-field bound by the star-shaped Morawetz multiplier. It retains the whole wall and all outgoing modes and supplies explicit geometry constants. This is a classical direct-scattering estimate specialized here, not a new inverse result. Its full sign derivation has been supplied for independent review; no verifier or formalization was called by R5.

The one bounded pure-stdlib computation ran on the authorized installed interpreter. Per obstacle it used 160 point-source basis functions, 160 collocation points and 960 different holdout points. Its outgoing approximate far-field difference was integrated with the complete sinc Gram kernel, not a finite angular-mode equality condition. Results:

| Quantity | Inner geometry | Outer geometry |
|---|---:|---:|
| Collocation maximum residual, floating | 8.89e-15 | 1.42e-14 |
| Holdout maximum residual, floating | 0.017360 | 0.062054 |
| Holdout RMS residual, floating | 0.005143 | 0.022737 |
| Coarse physical far-field error upper bound | 4,523,897 | 3,598,656 |

The approximate outgoing-field difference has full-kernel L2 norm 21.8961193; an independent 1600-direction sampling gives 21.8958300. Both are ordinary floating diagnostics of the chosen approximate fields. The combined physical error upper bound is 8,122,553, more than 370,000 times the computed signal. Its arithmetic is exact rational arithmetic on the selected dyadic source coordinates and coefficients, conditional on the separately stated multiplier proof; it is far too weak to certify a physical near-root or even the sign of this computed difference for the actual fields.

The authorized stop rule was therefore applied immediately. There was no real nonlinear geometry update, no iteration campaign, no invented Taylor bound, and no claim that collocation accuracy controls the physical response. The two source lists and coefficients, code, logs and exact-rational bound inputs are preserved. This diagnostic identifies a failed certification route, not a mathematical obstruction to an original pair.

## Other paths actually examined and rejected

1. **Actual sphere and concentric return.** The full plane-wave response requires every angular radial factor to vanish on a second radius. For j_l,y_l the spherical Bessel functions, the l=0 condition is sin(b-a)=0. If b-a=n pi!=0, then
   j_1(b)y_1(a)-j_1(a)y_1(b)=(-1)^n(b-a)/(a^2 b^2)!=0.
   Thus the exact physical concentric return fails. This lies within known sphere-scope obstructions and was not re-registered as a new result.
2. **Cavity/throat sealing.** Two complete Dirichlet cross-sections would remove all evanescent modes in a straight separable throat; smooth attached-cap implementations also face complete-wall geometry and source compatibility. Narrow historical inspection confirmed that C033 exposed-component rigidity and the stronger phase066 actual resonator/error analysis already govern the proposed implementation. The route was dropped before treating a cornered or disconnected limit as legal.
3. **Phase winding and toroidal doublets.** The weighted-current phase-lift argument and exact toroidal doublet construction were developed as candidate alternatives. Root identified the phase-winding result as old C081/B4 and the doublet construction as old phases063-065. No novelty, physical return, or inherited acceptance is claimed. The useful primary source arXiv:2403.08341v2 was downloaded and its Lemma3.6 proof read; it supports local amplitude/phase identities only and does not solve exterior original-plane matching.

These discarded routes and the actual exposure are recorded in memory. A narrow phase-string query returned oversized old memory records; therefore this context is explicitly broader history-aware. Those records are not mathematical premises.

## Tool limitations

The permitted Python environment lacks numpy/scipy/mpmath/sympy. The installed MATLAB executable failed before executing the preserved script, with license error -8; no license/configuration action was taken. The final bounded diagnostic used only the authorized Python standard library. `TOOL_LIMITS.md` separates these operational facts from mathematical findings.

## First open arrow and terminal connection

**One first open arrow:** construct a real deformation of a finite, distinctly separated legal obstacle pair for which the complete original-plane wall residual has a rigorous physical error bound and a controlled real nonlinear correction reaching zero.

For the selected pair, the present full-response certification fails before a Newton or other real correction is justified. The classical error estimate and the negative numerical diagnostic do not provide the missing arrow. No new implementation is recommended solely from this packet, and no large numerical campaign is justified by its evidence.

## Reproducibility and evidence grade

Run `bounded_diagnostic.py` with the explicitly permitted installed interpreter. It writes `bounded_result.json`, `inner_raw.json`, `outer_raw.json`; preserve stdout as `bounded_raw.log`. Exact geometry and scaling are in `GEOMETRY.md`, complete analytic bound in `ERROR_BOUND.md`, and raw native search returns in `SEARCH_02_RAW.json`, `SEARCH_03_RAW.json`, `SEARCH_04_RAW.json`. The earlier sphere search is summarized in memory; no synthetic raw return has been generated for it.

Evidence grade: **AUTHOR_DERIVATION_PENDING_INDEPENDENT_REVIEW + EXPLORATORY_NUMERICS**. No RETHLAS_VERIFIED, CERTIFIED_NUMERIC or formal proof is claimed. The MATLAB optimization source is explicitly unexecuted; only the pure-stdlib baseline ran.
