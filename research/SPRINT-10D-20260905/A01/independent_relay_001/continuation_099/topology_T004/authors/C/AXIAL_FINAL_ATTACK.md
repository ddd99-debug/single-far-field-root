# Final bounded axial physical attack

Evidence level: exact geometry/source/parity bookkeeping plus UNCERTIFIED numerical exploration. No source-specific equal-data pair, small residual certificate, inverse, or nonlinear correction has been obtained.

## Actual surviving geometry and source

Keep the original k,d. Now choose the bowl axis e=d, not an oblique axis. In dimensionless coordinates X=kx, let r=|X|, t=d.X/r and

D_sigma={X : (r-4)^2<1/2-sigma t}, sigma=+1,-1.

Physical materials are the inverse-scaled sets X/k. They are the smooth nonnested ball-like bowls certified in PROOF.md Lemma C5, with no shared open wall. Their common fluid has exactly

E={r>4+sqrt(1/2+|t|)},
H={r<4-sqrt(1/2+|t|)},

and the origin belongs to H. Each individual exterior is connected. All actual walls remain. The physical incident is exactly exp(ik d.x)=exp(iZ); nondimensionalization does not change k or its coefficient.

Both actual problems are (Delta_X+1)U_sigma=0 on their own complete fluids, with U_sigma=0 on every actual wall and U_sigma=exp(iZ)+s_sigma, only s_sigma outgoing. Full outgoing DtN realization is as in REAL_PAIR_AND_FIELDS.md. A true source normal density, if used, is always that of its own physical problem.

The entire physical setup is axisymmetric for this axial incidence, so uniqueness of the forward problem makes every nonzero azimuthal order identically zero. This is exact symmetry of the ORIGINAL source, not a selected-mode approximation. All meridional variation remains unsolved and must be retained. The C097 B high-character mechanism is therefore silent here.

## Exact source-specific two-channel condition

Let JX=X-2(d.X)d reflect Z. Then D_-=JD_+. On D_+ define the actual responses to the fixed algebraic components cos Z and sin Z by linearity:

U_c=(U_+^(+d)+U_+^(-d))/2,
U_s=(U_+^(+d)-U_+^(-d))/(2i).

These are diagnostic linear combinations of responses, not free incident controls or substitutes for the coefficient-one original p. Reflection determines the actual positive-incidence response of D_- from U_+^(-d).

Let f_c,f_s denote the corresponding far fields of these fixed combinations on D_+, and let E_J g=(g+g composed J)/2, O_J g=(g-g composed J)/2 on the observation sphere. The original physical difference is exactly

f_+^(+d)-f_-^(+d)=2 O_J f_c+2i E_J f_s.

The two terms have opposite reflection parity. Thus, in the full L2 sphere norm,

||f_+^(+d)-f_-^(+d)||^2
 =4(||O_J f_c||^2+||E_J f_s||^2).

Equality requires BOTH complete actual channels to vanish. They cannot cancel each other by a phase choice. This is a necessary and sufficient source-specific condition for this reflected finite family, not proof that either channel can be controlled or has a root.

All field comparisons implied by hypothetical data equality remain confined to E. No equality is assumed on H. This identity concerns full far fields and requires no evaluation through either actual material.

## Bounded actual-response diagnostic

The script axial_attack/mfs_diagnostic.js approximates the actual outgoing forward problems using axisymmetric ring fundamental solutions, with every ring strictly inside its own material. In the explicit ball-coordinate certificate, source rings lie at a contraction factor kappa<1 of the parameter ball, so their singularities never enter the physical fluid.

For a source point (rho_s,z_s), its basis is

G_ring(rho,z)=(1/(2pi)) integral_0^(2pi)
 exp(i sqrt(rho^2+rho_s^2-2rho rho_s cos(phi)+(z-z_s)^2))
 /[4pi sqrt(rho^2+rho_s^2-2rho rho_s cos(phi)+(z-z_s)^2)] dphi.

Coefficients are fitted to the ACTUAL full-meridian data -exp(+iZ) and, for the reflected second material, -exp(-iZ) on the reference bowl. They are not chosen to make a preferred target wall vanish. Both real and imaginary equations are retained. Each approximate scattered field is outgoing and solves Helmholtz outside the interior sources, but its actual-wall condition is only approximate.

Complex column-pivoted reorthogonalized QR fits 2n+2 wall samples; disjoint 6n+3 holdout meridian samples and the poles test the actual wall. Azimuthal integration uses a periodic trapezoidal rule. This is a small diagnostic, not a boundary-element certificate or a global scattering optimization. No new package was installed; the already available JavaScript tool runtime executed the code. The failed Python availability probe is recorded and was not bypassed by installation.

| Run | Interior rings n | Angular quadrature | Source contraction | Max wall holdout errors (+,-) | Sampled rms k(f_+-f_-) |
|---|---:|---:|---:|---|---:|
| 001 | 32 | 256 | 0.80 | 0.239901, 0.245557 | 48.7347 |
| 002 | 64 | 512 | 0.80 | 0.038383, 0.153564 | 48.8906 |
| 003 | 96 | 1024 | 0.92 | 0.072390, 0.012050 | 48.9317 |
| 004 | 144 | 1024 | 0.96 | 0.069729, 0.014617 | 48.8988 |

The rms is the sampled approximation to the sphere-average norm; its squared definition is (1/2) integral_-1^1 |k delta f(mu)|^2 dmu. Physical far fields have the project's 1/(4pi) normalization, and scale as f_physical=f_dimensionless/k.

The last run's sampled rms parity components were approximately 17.4167 for O_J f_c and 17.1590 for E_J f_s, in dimensionless kf units. Their exact algebraic recombination gives the reported 48.8988 diagnostic. Agreement of this identity to floating precision is an arithmetic check only.

A sampled exposed target-wall pole of D_-, which is in actual G_+, gave U_+ approximately 0.01390+0.23851i. This is not asserted to be a certified nonzero physical trace: the whole-wall forward error was not bounded. The arrays retain all sampled locations, complex values, source positions, fitted coefficients and solver diagnostics.

## Strongest countertest and rejection

The plus-incident wall holdout error did not converge to a small controlled value under the limited changes; the final error remains about 7e-2 and the scaled QR diagonal ratio is about 1.20e8. That ratio is NOT a condition-number certificate. Changing source placement also changes the approximation space, so the displayed refinement is not an error estimator.

The finite diagnostic therefore fails its own gate for a quantitative physical response. It would be invalid to call its stable far-field digits a proof, to claim a same-data near-root, or to feed these solves into a justified Newton/implicit-function correction. The sampled mismatch is large rather than suggestive of matching, but it is not an exact exclusion theorem. No bounded real-parameter correction was performed after this failed forward gate.

Neither a meridional tail estimate, a uniform full-wall residual bound, nor the source-to-response error amplification was certified. No general positive current, reciprocity obstruction, simple eigenvalue, high-angular threshold, or unproved degree was substituted.

## Exact boundary reached

The one first open arrow is:

sampled outgoing ring-source approximation -> validated full-wall original-plane axial response.

The subsequent need to make both actual parity channels vanish by real finite geometry is also unsolved. No attainable matched input was obtained. This finite attack ends here without a new model role, fresh submission, threshold refinement, or automatic next stage.



## Final additive C033 correction

The heading "Actual surviving geometry" above meant survival only of the high-character source obstruction. It is superseded by the complete contact-scope check in SCOPE_CORRECTION_003_C033.md. C033 assertion3 already excludes this exact axial pair by its irrational exposed outer angle. The numerical full-wall validation gap remains a separate limitation of the recorded diagnostic; closing it cannot make this pair a collision. RESULT_FINAL.md gives the single current target boundary. No more optimization, family or physical solve is pending.

Storage precision correction: all source points, coefficients, far-field and exposed-target samples were serialized; individual fit/holdout wall samples are deterministically reproducible but only their error summaries were serialized. See axial_attack/REPRODUCTION.md.