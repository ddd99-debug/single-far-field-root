# Independent bound review: PHYSICS auxiliary static diagnostic

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY; role SPECTRAL_GEOMETRY_NONAUTHOR; history-aware separate reviewer.
Requested model gpt-6-astra/ultra; effective backend UNVERIFIED.
The original whole target remains UNRESOLVED. No verifier service was called.

## Frozen input and exact review scope

Reviewed the COMPLETE file:
results/c018_original/C018_NATIVE_LEAD_001/phase_080/reviews/PHYSICS/EARLY_STATIC_DIAGNOSTIC.md
SHA256 24d40a21370eede9303326c69b6d056f916af6f9db62039c3634d554696f7482.

The digest was computed from disk immediately before the complete read. This report concerns precisely those bytes. No verdict from C085 or another reviewer was used as evidence for the calculations.

Scoped conclusion: the exact auxiliary matched-ball construction, its nonzero scattering, its complete annular multiplicity m=3, its two independent phases, the whole-wall compact source, and separation of those same balls by EVERY coefficient-one traveling plane are supported. One nonmaterial phase-description ambiguity should be corrected before carrying, as recorded below. None of this proves existence or nonexistence of an original fixed-plane non-diagonal pair.

## Independently reconstructed calculations

1. With h=j+i y=-exp(it)(t+i)/t^2, the unwrapped Hankel argument is 3pi/2+psi(t), psi=t-arctan(t). Thus conjugate(h)/h=-exp(-2i psi), and c=-j/h=(exp(-2i psi)-1)/2. The strictly positive derivative psi'=t^2/(1+t^2), its zero limit at 0 and infinite limit establish the unique beta with psi(beta)=psi(1)+pi. Since beta>1, the exact bound 1+pi<beta<1+5pi/4 follows. Both are positive legal distinct radii.

2. The field v=j_1(kr)(theta_1+i theta_2) extends regularly through the origin, because j_1(kr)/r is an entire even power series in r. Its Cartesian expression is (x_1+i x_2) times a power series in x_1^2+x_2^2+x_3^2. It is an entire auxiliary Helmholtz incidence, explicitly different from the original plane.

3. For every ball, F_R=j+c(kR)h has complete zero Dirichlet trace and outgoing scattered part c(kR)h. Exterior uniqueness therefore identifies the displayed formula as its actual scattering field. This is not a density selected from a first-kind kernel. The Wronskian yields
j'-j h'/h=-i/(t^2 h),
so q_R=-ikY/[(kR)^2h(kR)] is the actual, nonzero, whole-wall normal density. The chosen beta makes c(beta)=c(1), nonzero because 0<psi(1)<pi. The far-field normalization -cY/k agrees with h(kr)=-exp(ikr)/(kr)+O(r^-2).

4. The outer-sphere affine Cauchy relation is exact. On the l=1 channel Lambda_out acts as k h'(kR)/h(kR), and the actual forcing is
partial_r v-Lambda_out v=-ikY/[(kR)^2h(kR)].
This statement needs no resonant interior DtN inverse, and uses the entire complete outer sphere.

5. The real radial factor R=j(t)y(1)-j(1)y(t) satisfies
F=iR/h(1) and R=|h(t)||h(1)|sin(psi(1)-psi(t)).
It has no zero between 1 and beta and simple endpoint zeros. The angular functions theta_1+i theta_2 and theta_1-i theta_2 are complex-linearly independent, so U and conjugate(U) are independent on the annulus. This does not identify either as another original physical incident experiment. Direct differentiation gives the stated azimuthal current |F|^2(-x_2,x_1,0)/r^2; it vanishes on the complete zero spheres.

6. The m=3 calculation is COMPLETE, not three displayed modes mistakenly called a basis. For every spherical harmonic degree l, radial testing of any shell eigenfunction yields -z''+l(l+1)t^-2z=z. The sign-definite l=1 solution yields the nonnegative form via the ground-state identity on compact tests and density in H_0^1. Every l>=2 has a strictly positive additional potential, excluding the eigenvalue in all those infinitely many channels. The l=0 Dirichlet eigenvalues are (n pi/(beta-1))^2: the exact beta interval puts n=1 strictly below 1 and all n>=2 strictly above 1. The l=1 radial Dirichlet eigenspace is one dimensional by ODE uniqueness. Angular multiplicity is exactly 3. This complex dimension equals the real dimension of the real eigenspace, not twice that number.

7. For material-to-fluid normal nu, the extension of an actual zero-Dirichlet exterior field by zero into its OWN solid satisfies L W=q dS distributionally. Thus w=W_b-W_a is -U_a on the annulus, zero elsewhere, belongs to H^1, and satisfies
Lw=q_b dS_b-q_a dS_a.
Both whole walls are retained; the right side is a nonzero distribution because its smooth-surface supports are disjoint and each density is nonzero. Compact support makes its outgoing radiation zero. Pairing Lw with an entire Helmholtz test vanishes by distributional integration by parts. This uses genuine zero extension through each field's own wall, not free Helmholtz extension through material.

8. For an arbitrary traveling plane with the original k and any direction d, its angular mean is j_0(kr). Averaging the actual ball response retains precisely the actual l=0 outgoing coefficient c_0(t)=(exp(-2it)-1)/2. Equal full far fields would require c_0(beta)=c_0(1), hence beta-1 in pi Z. The strict interval pi<beta-1<5pi/4 excludes it. The implication is full equality => projection equality; it never promotes one matching projection to full equality.

9. The initial radial alternative also checks: beta=x+pi produces identical radial total fields for auxiliary j_0 incidence. Expansion of the elementary j_1,y_1 formulas gives exactly
j_1(x)y_1(x+pi)-j_1(x+pi)y_1(x)
=pi/[x^2(x+pi)^2]>0,
which separates the l=1 plane projections of that simpler pair.

10. In the separate conditional retained-C discussion, the compact actual difference remains supported in K and is zero near retained C. For L G_C=-delta, uniqueness gives G_C zeta=-w, not +w. The imaginary Green formula with pairing conjugate-linear in zeta gives
Im<zeta,G_C zeta>=k ||(G_C zeta)^infinity||^2.
Surface densities are in H^-1 locally and their potentials in H^1 locally, so the indicated dual pairing has the right regularity. This is a conditional nullspace identity for a hypothetical pair, not a constructed original pair. It neither deletes C nor identifies fields in hidden fluid components.

## Precise wording issue in the frozen bytes

Immediately following equation (1), “Its phase is strictly increasing” has an ambiguous antecedent. If it means the scattering coefficient c_1, it is false: between its zeros,
c_1=-i exp(-i psi)sin(psi),
so a continuous argument has derivative -psi', not +psi'. The preceding unwrapped HANKEL phase 3pi/2+psi is the increasing quantity.

Recommended exact clarification:
“The unwrapped Hankel phase 3pi/2+psi(t) is strictly increasing because psi'(t)>0.”

This is not an unsupported implication in the construction: all subsequent radius and no-interior-zero deductions explicitly use psi and its positive derivative. The diagnostic theorem survives this clarification unchanged. This report records the issue instead of silently rewriting the frozen file.

## Original-scope and geometry limits

The example has C empty, a permitted subcase for testing a proposed incidence-independent assertion. It supplies no reduction of arbitrary retained C, no simplification of infinite crossings, and no finite list of hidden fluid components. The annulus is exactly the true nonempty defect of these nested balls; the other defect is empty.

Two independent complex vectors U and conjugate(U), complete Dirichlet eigenspace m=3, nonzero radiation, actual whole-wall sources, exact Cauchy data and two complete zero walls coexist here only for the specified auxiliary entire incident field. The proof independently checks the original plane fails for precisely the same pair. Therefore its useful passed scope is a countertest against an incidence-independent static exclusion, not against original single-plane uniqueness.

First open original arrow: use a property of the fixed coefficient-one traveling plane to exclude complete actual static Cauchy compatibility on an arbitrary unchanged hypothetical same-data pair, retaining all common material and hidden geometry.

## Reproducibility

Recompute the input SHA256, read the complete input, differentiate its explicit j_1,y_1,h_1 formulas, check the positive psi derivative and exact beta interval, and reproduce all-channel radial separation as above. No floating roots, finite angular truncation, new incident experiment on an original pair, or author verdict is needed.

This review is independent of PHYSICS authorship and of the root's suggestion, though the current reviewer already knew the construction's intended role. Terminal verdict: CHECKPOINT.

