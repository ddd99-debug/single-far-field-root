# Independent audit of the screen and thickening dependencies

Run: `20260908T161119Z_ef4855ebad17`.

RH_MODE: `AUDIT_RH`. History visibility: the exact user-provided statement, appended proof, and verifier instructions only. The audit does not use a historical verdict, author status label, or the truth of the main critical-bright bridge as a premise. No installation, branch change, canonical-state edit, numerical computation, native submission, or recursive helper was used.

This component audit reads the assigned appendices in their displayed order. It finds no definite critical mathematical error or missing load-bearing argument in the assigned material. This is not an adjudication of the main critical-bright bridge or of the external bibliographic references, which are audited separately by the root verifier.

## 1. Denominator-isolation appendix

- At a positive root of `tan z=z`, the displayed identities `j_0(z)=cos z` and `j_1'(z)=j_0(z)` follow from the explicit formulas and derivative recurrence. The roots are simple.
- The recurrence gives the stated signs of `j_2(beta)`, `j_3(beta)`, and `j_4(beta)`. In particular `beta^2>35` and `cos beta>0` make `j_4(beta)>0`.
- Hardy's inequality puts the one-dimensional forms on the same `H^1_0(0,1)` domain. Increasing angular degree increases the potential by a strictly positive amount, so the fixed-index eigenvalues, and hence the positive radial zeros, strictly increase.
- Since the second zero of `j_4` is greater than `beta`, positivity both near zero and at `beta` excludes a first zero below `beta`; the displayed nonzero value excludes equality. Higher angular degrees then have first zero above `beta`.
- Only degree one is resonant at `beta`. A common neighborhood excluding all remaining denominators exists: the large degrees are excluded by the first-zero bound, leaving finitely many low degrees to separate. The same argument at `alpha` excludes every degree except one.

## 2. Synchronous second-radial resonance appendix

### Sections 1–3: statement, pole isolation, and regular operator

The nondegenerate companion theorem has a different, explicitly stated detuning hypothesis; it is not silently substituted for the critical-bright target. Its proof is checked on that stated scope.

The degree-one functions `sqrt(3/(4*pi*R^2))*theta_j` are orthonormal for physical surface area. Consequently `Pi_1=E_R E_R^*` and the rank-three pole subtraction are correctly normalized. The logarithmic-derivative recurrences give a uniformly bounded `L^2` remainder after subtraction of the degree-one pole. The finite remaining modes are regular on the chosen radius interval.

The coefficient `1/(2*pi)` in the displayed double-integral form is correct. The interior Laplace DtN has PV coefficient `1/(2*pi)` and its quadratic form acquires the symmetrization factor `1/2`; multiplying the DtN by two in `B_0=2 Lambda_int,0+1/R` produces precisely the stated coefficient. The planar rescaled form is therefore the form of `2|D|`, not `|D|`.

The interaction with a zero-valued exterior annulus supplies the small-support inequality `||h||_2^2 <= C epsilon q_0(h)`. The bounded operator remainder can then be absorbed uniformly, including at the removed pole. Lax--Milgram applies on the stated closed aperture space.

### Section 4: exact finite-dimensional equation

Away from the pole, elimination with `t=gamma_R E_R^*h` gives the exact displayed system. At the pole, the interior formula has trace `sigma_R E_R t+(I-Pi_1)h=h` and normal derivative with resonant part `E_R t`. Thus the same finite-dimensional system imposes both the compatibility condition and normal matching without evaluating a divergent logarithmic derivative.

The sign in the invertibility argument is correct under pairings linear in the first slot. If `v=S E_R c`, then `a_R(v,v)=conjugate(c^* M c)`. Since `Im A_R=-J_R`, it follows that `Im(c^* M c)=<J_R v,v>>0`. The load `E_R c` cannot vanish on an open window for nonzero `c`. Hence the matrix has no kernel for real `sigma_R`. The Bessel equation gives `sigma_R=(R-R_*)+O((R-R_*)^2)` as stated.

### Section 5: aperture moments

Coercivity, aperture area `O(epsilon^2)`, and the small-support inequality give the stated energy, `L^2`, and `L^1` estimates. The physical geodesic rescaling `h=epsilon H` has principal energy scale `epsilon^3`. The bounded `L^2` remainder has scale `epsilon^4`; the second window remains at positive physical separation; and the local fractional-kernel errors are controlled by the bounded energy. The specified tail control and weak testing therefore identify the disk equation.

The supported disk space equals the closure of compactly supported smooth disk functions by contraction and mollification. Weak convergence in that space gives the integral moments, and the `L^1` estimate gives uniform total variation. The physical-area point masses and the matrix limits consequently have the displayed constants.

### Sections 6–7: nondegenerate companion exclusion

The limiting matrix is invertible under the companion theorem's exclusions. Its real invertible map on the two complex window values preserves nonzero imaginary cross product up to its nonzero determinant. The limiting resonant coefficient and regular transfer both have the stated normalization.

The phase residual calculation has the correct sign. If its two-variable bracket vanished, the image of the angular map contains a neighborhood of `(0,0)`, forcing the scalar kernel to be linear near zero and then everywhere by analyticity. Its nonzero degree-zero coefficient rules this out. The exact resonant term cancels under the phase projection. Convergence on an interior annulus gives the fixed-direction nonvanishing conclusion. The first radial exit argument requires no boundary regularity and is valid for the stated concentric sandwich.

### Section 8: normal odd mode

Reflection in the window-center plane makes the exact mixed matrix blocks zero. A load vanishing at the centers has size `O(epsilon)` on the disks; rescaling its solution by `epsilon^2` yields the linear disk load, energy scale `epsilon^5`, and the stated bilinear moment limit. The physical gradient of the normal degree-one load is `sqrt(C_*) n/R_*`. Complex bilinear symmetry of the regular operator and oddness eliminate the even part of the incident load in `b_n`. These facts give the stated `c_5`, `b_5`, and noncritical dark-scale formula. The text correctly limits what that formula establishes.

### Sections 9–10: radiation and scope

The positive outgoing imaginary DtN multipliers decay superalgebraically, so its physical-surface kernel is smooth. The `epsilon^-3` measure convergence and bounded total variation permit passage through its quadratic kernel, producing an imaginary matrix scale `epsilon^6`. Positivity of the two-point kernel matrix follows from completeness of spherical harmonics applied to a nonzero finite atomic distribution. This validates the distinction between the real shift scale and the radiative width. The scope paragraph does not promote the companion result to a critical or dark-resonance conclusion.

## 3. Complete physical exterior phase-vortex appendix

### Sections 1–3: fixed-radius screen formulation and transmission

For the initially fixed nonresonant ball radius, the interior and outgoing exterior Poisson maps and their normal traces have the stated multipliers and signs. The Hankel Wronskian excludes real-positive Hankel zeros. The recurrences and fixed-argument asymptotics give the claimed bounded remainder.

The aperture variational equation matches the two traces and their normal derivatives on the open windows. Since both traces vanish on the screen, the resulting finite-energy field is globally `H^1` locally after joining the two regions; it solves Helmholtz off the screen with the original coefficient-one incident wave. The connected complement and outgoing uniqueness argument apply.

The energy estimates, fractional-space localization, tail bounds, weak disk inversion, positivity of `kappa`, and interior-kernel integration yield the exact `epsilon^3` transmission limit at fixed radius. The apparent critical trace-space point is handled by the stated contraction argument and does not need an additional edge trace hypothesis.

### Sections 4–5: first-pole comparison and actual screen vortex

The first degree-one pole is isolated by the radial comparison. The closed-sphere exterior normal derivative remains regular there and has the correct `-i` Wronskian sign. If its values all lay on one real line, a phase-rotated imaginary part would have zero Cauchy data on the sphere. The zero extension and harmonic lift give unique continuation, while the prescribed plane wave along a suitable sequence of points contradicts its vanishing. Nonparallel directions with independent complex loads can therefore be selected.

Removing the one resonant degree from the Poisson series leaves a uniformly bounded smooth kernel on every strictly interior compact set. The degree-one limit has an invertible transverse real derivative near the origin, giving a small circle of winding one. The sequential choices of radius and aperture size transfer the quantitative `C^1` tolerance to the exact screen field. Multiplication by the fixed nonzero comparison scalar preserves the physical field's zero set and winding; it does not alter the incident-wave specification of the underlying problem.

### Section 6: explicit solids and energy-space density

Because the two disk closures are disjoint, the product `F=f_1 f_2` has precisely the stated sign regions and nonzero gradient at its zero level. The function `q` is smooth and strictly increasing on positive arguments. The solid `D_eta` is confined to the indicated shell. On its boundary either the radial derivative is nonzero or, at `r=R`, the nonzero angular derivative at `F=-b eta` supplies regularity. It contains the screen and converges to it in the stated neighborhood sense.

The radial interval description proves connectedness of the whole complement, using a surviving window cone to connect the inner and outer regions. It also ensures fixed interior compacts remain in the physical exterior for small thickness.

The weak-limit property of the spaces follows from the continuous trace on the fixed sphere. The recovery property is justified: a logarithmic transverse cutoff around each smooth edge curve has gradient-square integral tending to zero; bounded Sobolev truncation controls the product error; and the remaining smooth screen pieces have zero trace, so the normal-coordinate Hardy inequality permits strip removal with vanishing `H^1` error. A finite cover, partition of unity, and diagonal choice yield functions vanishing near the entire screen and hence admissible for the small solids. These arguments handle the edge instead of assuming its regularity.

### Section 7: scattering convergence

The outer-sphere Hankel polynomial formula and coefficient recurrence are consistent. The logarithmic derivative gives exactly the stated negative real part and positive imaginary part of the DtN multipliers. They imply boundedness of the DtN map and the obstacle-independent Garding inequality.

The same bounded variational form and forcing represent each solid and the screen. Compact embedding and the shifted coercive form give Fredholm solvability on the closed spaces after outgoing uniqueness. The contradiction argument with norm-one solutions correctly gives a uniform `H^1` bound. The recovery sequence permits passage to the screen equation, and the displayed difference identity plus Garding gives strong `H^1` convergence. Interior elliptic estimates then upgrade it to every fixed `C^m` norm away from the screen.

Although the physical appendix initially constructs its screen field at a nonresonant ball radius, its fixed-screen convergence proof uses only the existence and uniqueness of that finite-energy screen field. The pole-removed appendix supplies exactly that input at a resonant ball radius. The proof therefore also applies there. In the actual critical-bright target, the nonzero negative limit of `(R_epsilon-R_*)/epsilon^3` already ensures `R_epsilon != R_*` for all sufficiently small epsilon.

### Section 8 and scope audit

Choosing thickness last preserves the fixed screen field's nonzero loop minimum and its transverse derivative bound. The physical total field therefore has the stated regular local vortex and phase period. The geometry and incident normalization remain those specified in the construction. The text correctly makes no equal-data second-obstacle claim.

For the current annular exclusion, only the fixed-screen convergence from Section 7 is needed: a continuous physical screen field nonzero on its selected compact radial segment has a strictly positive minimum there. `C^0` convergence preserves that minimum for sufficiently small thickness depending on the fixed epsilon. No uniform thickness rate is required or derived.

## Findings and reproducibility

Critical errors in the assigned appendices: none detected.

Gaps in the assigned appendices: none detected.

There is no first unsupported mathematical implication within this assigned dependency boundary. The first still-unadjudicated arrow for this component reviewer is the separately assigned main critical-bright real-linear normalization bridge. External source matching remains the root verifier's separate check; this audit does not certify historical claims that particular webpages were opened in an earlier run.

Reproduction requires reading the displayed appendices in the same order and checking the explicit spherical recurrences, variational identities, scaling exponents, and density/convergence arguments described above. No numerical evidence or unrecorded executable computation supports these findings.
