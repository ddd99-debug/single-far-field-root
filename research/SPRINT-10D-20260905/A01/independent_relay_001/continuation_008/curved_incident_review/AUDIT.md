# Independent hostile review of the complete curved-incident construction

Reviewer: `/root/azimuthal_audit`, 2026-09-08 UTC. The full reviewed proof is `curved_incident_test/PROOF.md`, SHA-256 `47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab`; its final standalone statement is SHA-256 `982211459ab41295e284ff4eecdf28aab3ba2c0407937e895aeb8fcb268ae581`. The final author manifest is SHA-256 `7630e6513b1d3f6231d1fa210012a716cbe8c6b14b8406936112cd58f0e5d4ad`.

**Conclusion:** no material mathematical gap or false scope claim was found in this complete candidate. The globally entire quadratic incident correction can realize the common second-order field while preserving real analytic boundary displacements. The proof establishes actual scattered far-field agreement with O(epsilon^3) error near the specified auxiliary base. It does not establish exact equal data, continuation to epsilon=1, a finite-measure Herglotz correction, or any conclusion resolving the original fixed-plane uniqueness problem.

This reviewer did not participate in writing this curved-incident candidate. The reviewer did author the earlier M33 first-order construction and the Bessel-symbol proof, and wrote the earlier collar regularity supplement. Those contributions are disclosed: this is an independent review of the new construction, not a claim of history-blind independence for every dependency. Complete carrying proofs were used as mathematical arguments; no native correct status is used as a premise.

## 1. Scope and full inputs

The complete draft was read and snapshotted before the author froze it. The final proof hash is unchanged from that snapshot. The full final statement, source/scope record, source-binding JSON, manifest, authoring-failure record and freeze program were then read. Every final author file and every declared carrying source is hash-bound in the review's final evidence.

The following complete proofs were re-read during this task: M33's canonical first-order construction; M36's paired second-order block; the full `HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md`; the full `SECOND_ORDER_RANGE_AUDIT.md`; the M39 physical two-jet proof; its whole collar/strong Taylor supplement; and the smooth far-field topology addendum. The complete Bessel-symbol proof was authored and checked earlier by this reviewer and is explicitly bound as the source for fixed-radius normalized j/y limits. The original M33 finite certificate/code hashes were checked, but no numerical replay was repeated here. Its existing finite inverse and the full analytic infinite-tail proof remain explicit dependencies.

Two independent proof companions are included:

- `INDEPENDENT_RESONANCE_AND_TAIL_DERIVATION.md`, worked out before the new author manuscript was available. It chooses the correction at b instead of a and independently derives the same compatibility, whole-tail inversion and physical realization.
- `CURVED_RIGHT_HAND_SIDE_ADDENDUM.md`, which spells out the quadratic/cubic incident right sides in the fixed-domain argument. In particular the cubic path has a nonzero order-three incident remainder at the artificial sphere, and the addendum handles it explicitly.

Neither companion changes the author's frozen bytes. There was no mathematical repair request. The author's recorded rejected patch was a file-authoring syntax error before the proof was written, not a mathematical failure; its record is preserved as such.

## 2. Full canonical load and its actual A1 tail

I recomputed the product from

    f_R=-(Psi K_R+bar(Psi)K_R#)/kappa_R,
    partial_r W_p=A_R+Psi^2 L_R.

It has exactly the three sectors in author (2.1): m=-1,1,3. Its m=1 term includes the full `(1-t^2)K_R# L_R` contribution. No output transfer, angular projection or multiplication has been moved through a nonlinear product.

The particular A1 estimate is essential. The M33 row estimate gives `S_l` bounded by an A1 forcing plus a shifted A2 error times the bounded infinite solution norm. Explicitly `(2l-3)!! >= (l-1)!`; fixed polynomial factors are absorbed into a larger geometric constant. Subtraction to obtain Y, the entire parity tail in B, and the incident coefficients to obtain X all preserve A1. Thus author (2.2) follows from the complete inverse proof, not from its weaker qualitative supergeometric conclusion.

At a and b, the Hankel transfer and one radial derivative cost at most a geometric factor and a polynomial in l. The finite Legendre coefficient formula then makes K, A and L entire of finite exponential type in t. Their actual pointwise products remain in that entire-function class. To recover full spherical coefficients, subtract the Taylor polynomial through degree `l-|m|-1` from each `exp(im phi)s^|m| F_m(t)` component. Its product with the fixed solid harmonic has degrees strictly below l; orthogonality leaves only the full Taylor remainder. Optimized Cauchy bounds give A1 after fixed shifts. The L2 norm of the orthonormal test harmonic does not introduce a growing factorial. This establishes (2.3), including all high-degree-to-low-degree contributions, without truncating the angular product.

## 3. All finite shell resonances and the exact 4/5 factor

The degree-one basis Psi and bar(Psi) is orthogonal, with both squared norms `8pi/3`. The third degree-one direction theta_z has zero projection because the complete load has no m=0 component. The definitions of delta_+ and delta_- in (3.2) therefore match the complete degree-one projection.

For the exact field W_p in the annulus, `div Im(bar(W_p)grad W_p)=0`. Substitution of its complete boundary value `-kappa_R Psi f_R`, with f_R real, gives author (3.3), including the weights `R^2 kappa_R`. The Wronskian at a j_1 zero gives `y_1(R)=-1/(R^2 kappa_R)`, so tau in (3.4) is exactly the conversion between the two weighted fluxes. This proves delta_+ real and imposes no unjustified condition on delta_-.

I independently evaluated

    integral |Psi|^4 / integral |Psi|^2
       =(32pi/15)/(8pi/3)=4/5.

Consequently the bar(Psi)^2 term in real h_a controls the complete complex m=-1 degree-one coefficient, while its conjugate Psi^2 term supplies only m=3 after multiplication by Psi. The real constant controls the real m=1 coefficient. The imaginary m=1 condition was already supplied by flux. The h_a in author (3.5) is real, and its sign is correct:

    F_b-tau F_a=-(Q_b-tau Q_a)+tau kappa_a Psi h_a,

whose whole degree-one projection vanishes. This is not merely a pointwise phase equation divided by Psi. The polynomial correction is globally defined and smooth at both poles.

For l=0, `Delta_0=sin(b-a)/(ab)` is nonzero. The exact root branches give `b-a=pi+atan b-atan a`, in `(pi,3pi/2)`. For l>=2 the positive Hankel-square coefficients strictly increase from l=1, so the phase derivative is strictly smaller than that for h_1. Its increment between consecutive j_1 zeros is therefore strictly between zero and pi. This proves `Delta_l=|h_l(a)|^2 Im tau_l>0` at every l>=2. Independently, the l=1 positive ground-state form rules out a zero determinant at l>=2. No additional shell eigenvalue or untested finite exceptional order is hidden.

## 4. Actual radial inversion, factorial scales and global entire extension

The two Cramer's-rule formulas (4.1) were checked by substitution into both boundary equations. The l=1 choice in (4.3) gives both values because the entire resonance compatibility has already been enforced. The regular l=1 freedom may be set to zero without affecting solvability.

From the complete fixed-radius limits J_l,U_l->1, both are eventually between 1/2 and 2. The smaller determinant term divided by the larger is at most `16xi^(2l+1)`. Once this is below 1/2, the larger product is at least one fourth of its leading normalization; hence the determinant lower bound is precisely the valid conservative constant

    Delta_l >= (b/a)^l/[8a(2l+1)].

The full formulas then yield the estimates displayed before (4.6). Combining A1 boundary data with `D_l/l!<=2^l` and `E_l>=(l+1)!` gives regular coefficients bounded by `CH^l` and singular coefficients bounded by `CH^l/(l!)^2`. Finitely many low indices are harmless because every nonresonant determinant was separately proved nonzero. The conclusion is stronger than one based only on real-analytic data or supergeometric coefficients and does not confuse an annulus solution with an entire continuation.

The sign in the split is correct:

    (A+iB)j+(-iB)(j+iy)=Aj+By.

For each fixed azimuthal order, the homogeneous solid harmonic is a polynomial with coefficients bounded geometrically, up to a fixed power of l. Formula (4.8) is the entire normalized j_l series with leading denominator `(2l+1)!!`. It has no radial branch singularity after writing its variable as the complex bilinear `x.x`. On every compact complex ball the bound in the proof gives a normally convergent series. Cauchy estimates on slightly larger balls justify convergence of all complex derivatives. Thus the claim really is holomorphic extension to all C^3 and the global Helmholtz equation, including the origin.

This does not give a finite-measure Herglotz representation. The statement correctly refrains from that claim and from a bound on all of real space. An entire incident field of this class has smooth Cauchy data on every fixed enclosing sphere, which is what the physical argument needs.

The A2 singular coefficients multiplied by h_l and any fixed radial derivative give A1 traces on every compact interval `[a,M]`, with all angular derivatives as well. Identifying the complete series with the outgoing Dirichlet solution of its smooth trace at a proves radiation. This avoids exchanging its infinite modal sum with a nonuniform limit as r tends to infinity. Both reconstructed sphere traces are the complete F_R and vanish correctly at polar zeros; no quotient by Psi needs to be imposed afterward.

## 5. Actual radial graphs and polynomial incident paths

I verified the coefficient convention and shift in (5.1)--(5.3). Since the incident first derivative is `p-U_0`, the first whole field is `W_p-U_0`. At either sphere, `partial_r U_0=kappa_R Psi` and `partial_r^2 U_0=-2kappa_R Psi/R`. Therefore the genuine second-order trace is exactly

    Z_R+Q_R+kappa_R Psi(g_R-f_R-f_R^2/R),

and `g_R=h_R+f_R+f_R^2/R` gives the constructed zero trace. The term linear in f_R must be present for this interpolation; it is present. The quantities g_R are real analytic, not merely real away from the poles.

The exact outgoing DtN on a fixed enclosing sphere has bounded H^(1/2)-to-H^(-1/2) multipliers and the sign properties used in M39. The fixed-domain form is invertible by the positive-mass coercive form, compact mass perturbation, and zero-kernel argument from the imaginary boundary form and Cauchy uniqueness. This is an exact exterior scattering formulation, not an approximate absorbing condition.

Adding an entire incident coefficient v_2 changes the second coefficient equation to

    A_0u_2=L_2-A_1u_1-A_2u_0.

It does not change the invertibility proof. The full right side remains smooth in epsilon. The M39 material/strong Taylor argument and the explicit curved-right-side addendum establish the actual H1 and smooth trace expansions. The cubic endpoint-preserving path has incident remainder `-epsilon^3 v_2`; extending the remainder across the outer sphere must include that incident remainder. The addendum supplies this step rather than applying the linear-path zero-remainder sentence to it.

Outgoing Dirichlet uniqueness then identifies each actual scattered first and second coefficient with the same V_p and Z^s respectively. The smooth-kernel far-field map sends the H^(1/2) remainder to O(epsilon^3) in every fixed C^m norm. Constants may depend on m; no uniform bound over all m is claimed. The small interval guaranteeing real radial diffeomorphisms and strict nesting exists because f_R,g_R are fixed smooth functions and b-a is positive. The same graphs and second coefficients work for both polynomial incident paths because their coefficients through degree two coincide.

## 6. What has and has not been reviewed

The final standalone statement agrees with the complete construction. Its first velocities are the specified canonical ones. It does not claim this construction for an unspecified first-order direction, arbitrary radii, every smooth incident load, or every entire incident field. The root intervals, consecutive j_1 roots, actual canonical A1 bound, and true flux identity are all used.

The second path has the exact plane as its incident formula at epsilon=1. The proof gives no graph control or far-field agreement there. For nonzero small epsilon the result is an error estimate, not equality of the two complete data sets. Altering the incident second coefficient is exactly why this construction need not satisfy the purely outgoing second-order range condition of the frozen *linear* path. No linear-path noncancellation or native verdict is used to establish existence here.

No new numerical experiment, installation, verifier request, Git/GitHub, Goal, B, paid action or publication was performed by this reviewer. Exact source/hash capture is the only executable operation. The final freeze report records the inspected bytes and all dependency comparisons. The parent may decide whether to submit the complete candidate and these independent details for fresh verification; this review itself is not that native verification.
