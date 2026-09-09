# Formal extension of the two-boundary construction, and the convergence obstruction

RH_MODE = RETHLAS_ONLY. Problem id: `relay001/continuation_009_second_pass`.
This is a complete scoped candidate argument for a separate fresh check. It does not resolve either original alternative. No whole-problem verifier has been invoked.

## Why this is a further original-target attempt

The retained phase proof is already present in the supplied references. Repeating it does not advance the original problem. The optional M51 bundle instead exhibits a finite-order auxiliary continuation from a dipole incident field towards a plane wave. The question tested here is whether its finite-order solvability can be continued, and whether that supplies an exact pair for the fixed plane wave. The new calculation removes every finite-order *formal* resonance obstruction under explicit seed hypotheses. A separate exact example then shows why even entire Helmholtz coefficients do not justify the global analytic realization needed by this route.

Only the main M51 argument and the relevant embedded M47 second-order/first-order material were inspected. The full upstream certificate chain was not independently rerun. In particular, this packet does not assert that an optional seed has passed a fresh check. The recursion theorem is stated for any seed satisfying the explicit hypotheses below; application to that supplied seed remains conditional.

## Definitions and exact source boundary

All calculations through the formal theorem use auxiliary frequency 1. Put `r=|x|`, `theta=x/r`, `Psi(theta)=theta_x+i theta_y`, and `U_0=j_1(r)Psi`. Let a and b be the first two positive zeros of the spherical Bessel function j_1. Write

`kappa_R=j_1'(R)=cos R`, for R=a,b,

`tau=y_1(b)/y_1(a)=a^2 kappa_a/(b^2 kappa_b)`.

Both kappas and tau are nonzero. Here `j_l=sqrt(pi/(2r))J_(l+1/2)`, `y_l=sqrt(pi/(2r))Y_(l+1/2)`, and `h_l=j_l+i y_l`. The Y_lm below are an orthonormal complex spherical-harmonic basis; P_1 is the orthogonal degree-one projection. These are ordinary spherical waves, not a new convention for Herglotz densities or for physical incidence.

Let A be the class of sphere functions whose coefficients satisfy

`|F_lm| <= C B^l/l!` for some finite C,B, uniformly in m.

Constants may depend on F. A is closed under conjugation, finite products, and differentiation by the sphere's infinitesimal rotation fields. Arbitrary smooth-coefficient differential operators are not asserted to preserve A. To verify the product assertion, expand both factors, use the bound `||Y_lm||_infinity <= sqrt((2l+1)/(4pi))`, and use the fact that a product of degrees l and j has no harmonic degree larger than l+j. The coefficient of degree n is bounded by

`C sum_(s>=n) (1+s)^M (B_1+B_2)^s/s! <= C' H^n/n!`.

The finitely many indices, multiplicities, and polynomial factors are absorbed in M and H. Rotation differentiation has polynomial spectral growth and hence the same bound with a larger H. Functions in A are real analytic; real-valued ones are permitted as graph coefficients.

Two standard primary-reference formulas are used with their exact scope:

* paper_id `NIST_DLMF_10_19`; theorem_id `10.19.1–10.19.2`, fixed nonzero argument and positive real order tending to infinity; arXiv id: not applicable. For fixed z, `J_nu(z) ~ (2pi nu)^(-1/2)(ez/(2nu))^nu` and `Y_nu(z) ~ -(2/(pi nu))^(1/2)(ez/(2nu))^(-nu)`. At our fixed positive R, the definitions above and Stirling give `j_l(R) ~ R^l/(2l+1)!!` and `y_l(R) ~ -(2l-1)!! R^(-l-1)`. The section's derivation notes reduce these to the defining series, connection formulas and Stirling. This is large *order*, not large argument. [Source](https://dlmf.nist.gov/10.19).
* paper_id `NIST_DLMF_10_49`; theorem_id `10.49.17–10.49.18`; arXiv id: not applicable. For integer l>=0 and z!=0,
  `j_l(z)^2+y_l(z)^2 = sum_(m=0)^l [(2m)!(l+m)!/(2^(2m)(m!)^2(l-m)!)] z^(-2m-2)`.
  We use it only at positive real r, where the left side is `|h_l(r)|^2`. A derivation is also given below. [Source](https://dlmf.nist.gov/10.49).

The downloaded HTML and extracted mathematical text are in the new `lead_sources` reference directory. No unexamined numerical tail certificate is used in the shell argument.

# lemma lem:shell_resonances

## statement

`Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a)` vanishes exactly for l=1. For all sufficiently large l,

`|Delta_l| >= (b/a)^l/[8a(2l+1)]`.

## proof

Write a=pi+delta_1 and b=2pi+delta_2, where `0<delta_i<pi/2`. The root equation is `tan(delta_i)=i pi+delta_i`. The strictly increasing function `tan delta-delta` gives delta_2>delta_1. Consequently `pi<b-a<3pi/2`.

The Wronskian is `j_l y_l'-j_l' y_l=1/r^2`. Since h_l never vanishes for positive real r, it has a continuous phase alpha_l with

`alpha_l'(r)=1/(r^2 |h_l(r)|^2)>0`.

For completeness the finite square formula above can be reconstructed without a numerical calculation. The spherical-Hankel recurrence gives `r h_l(r)=(-i)^(l+1)e^(ir)` times a polynomial in `i/r` of degree l, with real coefficients and constant 1. Its modulus square W is therefore an even polynomial in 1/r with constant 1. The radial equation for z=r h_l is `z''+(1-l(l+1)/r^2)z=0`; thus

`W'''+4(1-l(l+1)/r^2)W'+4l(l+1)W/r^3=0`.

Equating coefficients in `W=sum c_m r^(-2m)` yields

`c_0=1`, `c_(m+1)/c_m=(2m+1)(l(l+1)-m(m+1))/(2(m+1))`,

which gives exactly the displayed positive coefficients, terminating at m=l. They strictly increase with l when m>=1. Hence alpha_l'<alpha_1' for every l>=2. The increment of alpha_1 between a and b is a positive integer multiple of pi since h_1 is purely imaginary at both roots. It is less than `b-a<3pi/2`, so is pi. All increments for l>=2 are strictly between zero and pi. For l=0 the increment is b-a, strictly between pi and 3pi/2. A determinant vanishes exactly when the corresponding increment is an integer multiple of pi. This proves the first assertion for every degree.

For the tail, set D_l=(2l-1)!! and E_l=(2l+1)!!. The stated fixed-radius asymptotics put each normalized absolute value within [1/2,2] for large l, at both radii. Then

`|j_l(a)y_l(b)|/|j_l(b)y_l(a)| <= 16(a/b)^(2l+1) < 1/2`.

The second term has magnitude at least `(b/a)^l/[4a(2l+1)]`. Subtracting the first leaves the asserted lower bound. The finitely many remaining nonzero determinants require no uniform numerical estimate. ∎

# lemma lem:real_quadratic_correction

## statement

The image of the real quadratic functions h under `h -> P_1(Psi h)` is exactly the real hyperplane

`{c_x theta_x+c_y theta_y+c_z theta_z : Im(c_x-i c_y)=0}`.

An explicit right inverse is available.

## proof

For `h=theta^T A theta`, A a real symmetric matrix, the sphere fourth-moment identity gives

`P_1(Psi h) = [((tr A)I+2A)(e_x+i e_y)/5] dot theta`.

The equality of the off-diagonal real matrix entries forces `Im c_x=Re c_y`. Conversely, for c with this equality, form a real symmetric M by

`M_xx=Re c_x`, `M_xy=Im c_x=Re c_y`, `M_yy=Im c_y`,

`M_xz=Re c_z`, `M_yz=Im c_z`, `M_zz=0`.

Take `A=(5M-(tr M)I)/2`. Its trace is tr M, so `((tr A)I+2A)/5=M`, and the displayed projection is the prescribed c. This also proves the necessity. The script `lead_exact_checks.py` independently integrates the sphere monomials with exact rational arithmetic on a five-element basis; it agrees with this calculation. That finite check does not certify the subsequent infinite-dimensional argument. ∎

# lemma lem:two_trace_extension

## statement

If F_a,F_b belong to A and `P_1(F_b-tau F_a)=0`, there is a Helmholtz solution U=v+s on R^3\{0}, where v extends to an entire Helmholtz function and s is outgoing, with U(R theta)=F_R(theta). Its traces and every finite radial derivative on every fixed positive radius belong to A.

## proof

For l!=1 solve exactly

`A_lm=(F_a,lm y_l(b)-F_b,lm y_l(a))/Delta_l`,

`B_lm=(j_l(a)F_b,lm-j_l(b)F_a,lm)/Delta_l`.

For l=1 take A_1m=0 and B_1m=F_a,1m/y_1(a). The compatibility gives the outer trace. Lemma shell_resonances and its asymptotic estimates imply, after enlarging a finite constant H,

`|A_lm| <= C H^l`, `|B_lm| <= C H^l/(l!)^2`.

For example the large term y_l(a) in the numerator for A is at most `2D_l a^(-l-1)`; division by Delta and multiplication by the factorial trace coefficient gives a geometric bound since `D_l/l! <= 2^l`. For B use `E_l=(2l+1)D_l`, `D_l>=l!`, and the same bound. Finite degrees are harmless.

Now define

`v=sum_(l,m) (A_lm+i B_lm)j_l(r)Y_lm(theta)`,

`s=sum_(l,m) (-i B_lm)h_l(r)Y_lm(theta)`.

Regular spherical waves on each fixed complex spatial compact have a bound `C_K^l/l!` times a polynomial in l, as follows from their plane-wave integral and cancellation of Taylor terms of degree below l. Thus the series for v converges with all derivatives on every complex compact. At every fixed r>0, the outgoing series and all its radial/spherical derivatives converge by the factorial coefficient estimates and the fixed-radius Bessel estimates. The estimates are locally uniform on positive radial annuli; derivative estimates follow as well from the Bessel recurrences. Consequently U is Helmholtz there and its traces lie in A.

The outgoing assertion does not require an unjustified interchange of an r->infinity limit. On any fixed sphere, s has smooth data. Its harmonic series is the separated-variable solution of the unique outgoing exterior Dirichlet problem with those data: `s_lm(r)=s_lm(R)h_l(r)/h_l(R)`. Therefore the sum agrees with that outgoing solution outside R. Finally `(A+iB)j-iB(j+iy)=Aj+By`, proving both traces. ∎

# theorem thm:formal_extension

## statement

Suppose a first-order auxiliary seed is given: real functions f_a,1 and f_b,1 in A, and U_1=v_1+s_1 of the type in the preceding lemma, such that

`U_1(R theta)+kappa_R Psi(theta) f_R,1(theta)=0`, for R=a,b.

Assume its traces and all finite radial derivatives at positive radii belong to A. Then it extends to formal sequences of real graph coefficients f_R,n in A and fields U_n=v_n+s_n of the same type, n>=2, for which the two formal boundary traces vanish at every order. One may choose f_b,n=0 and f_a,n real quadratic for every n>=2. For every finite N the polynomial truncations have boundary residual O(t^(N+1)) in every fixed smooth norm on the two compact surfaces. No convergence as N->infinity is asserted.

## proof

Inductively suppose coefficients through n-1 have been chosen. On the actual finite-order radial surfaces

`r=R+sum_(j=1)^(n-1) t^j f_R,j(theta)`,

the finite Helmholtz sum `U^<n=sum_(j=0)^(n-1)t^j U_j` has trace

`t^n Q_R,n(theta)+O(t^(n+1))`.

Its leading normal derivative is `kappa_R Psi` on the outer surface and the negative of that on the inner surface, with O(t) errors. The residual Q_R,n is a finite sum of products of graph coefficients and radial derivatives, hence belongs to A. For sufficiently small real t the surfaces are disjoint smooth real graphs and bound a shell avoiding the origin. The field is an actual smooth Helmholtz solution in that shell. Its current `Im(conj(U^<n) grad U^<n)` is divergence free exactly, not merely formally.

Integrating the flux, using that the surface area factor is R^2+O(t) and that the trace vanishes to order n, gives at the coefficient of t^n

`b^2 kappa_b Im integral_(S2) conj(Psi) Q_b,n = a^2 kappa_a Im integral_(S2) conj(Psi) Q_a,n`.

Indeed `Im(conj(Q)Psi)=-Im(conj(Psi)Q)`; the common minus sign cancels between the two sides. The gradient of U_0 is radial on the unperturbed zero spheres, so no leading tangential term has been omitted. Set `L=P_1(Q_b,n-tau Q_a,n)`. Since `integral conj(Psi)(c dot theta)=(4pi/3)(c_x-i c_y)`, the flux identity is exactly the hyperplane condition of real_quadratic_correction.

Choose its real quadratic right inverse h and put

`f_b,n=0`, `f_a,n=h/(tau kappa_a)`,

`F_R=-Q_R,n-kappa_R Psi f_R,n`.

Then

`P_1(F_b-tau F_a)=-L+P_1(Psi h)=0`.

Lemma two_trace_extension supplies U_n. Adding t^n U_n and the new graph terms cancels precisely the coefficient of order n; every lower coefficient is unchanged. This completes the induction. Smooth Taylor expansion on the compact shell gives the stated remainder for every finite N, with constants and a parameter interval allowed to depend on N. ∎

## What the theorem does and does not supply

The seed is an explicit hypothesis of a scoped theorem. The supplied optional M47 construction is a proposed way to meet it with `v_1=p-U_0`; its full upstream checks have not been certified here. The zero seed certainly meets it but gives only the undeformed auxiliary example, so it is not evidence for the original alternative B. In the nontrivial-seed application, even an eventual proof of every seed hypothesis would leave the original target unresolved.

For a fixed N, exterior Dirichlet well-posedness transfers these small boundary residuals to small far-field differences for the truncated auxiliary incidence: choose the two radial graphs as obstacles and use the same s^N as the approximate scattered field. The outgoing correction is bounded by its boundary data uniformly for small t after pulling back to fixed domains. This gives only O(t^(N+1)) equality, not exact equality. No such estimate is used as evidence of a physical pair in this packet.

The coefficient-one fixed plane wave is still missing. The formal incident field starts at U_0, not p. No convergent series, common parameter neighborhood for all spatial compacts, continuation to a plane-wave endpoint, or preservation of two distinct admissible boundaries along that continuation has been proved. Auxiliary normalization to k=1 is therefore not being used to claim an answer at the original k,d; no terminal pair exists to transform back.

# lemma lem:escaping_source_countertest

## statement

There are entire Helmholtz functions V_n at the original fixed k,d such that their formal power series is analytic on each fixed spatial compact for a sufficiently small, compact-dependent parameter range, but no positive common Taylor radius realizes the series as globally smooth entire Helmholtz fields. In particular, coefficientwise entire solvability does not imply the analytic realization needed by the formal-extension route.

## proof

Put z=x dot d and use the germ at t=0 of

`s(t,x)=sqrt(1+2tz+t^2|x|^2)`,

`F(t,x)=exp(ik(s(t,x)-1)/t)/s(t,x)`.

The apparent singularity at t=0 is removable on each fixed spatial compact and F(0,x)=exp(ikz). The Taylor coefficient V_n is a polynomial in x times exp(ikz): this follows by expanding s, `(s-1)/t`, the exponential and reciprocal at t=0. For each coefficient only finitely many polynomial operations occur. For positive small t and x near a fixed compact,

`F(t,x)=e^(-ik/t) exp(ik|x+d/t|)/(t|x+d/t|)`.

It solves Helmholtz away from `x=-d/t`. Differentiating the analytic germ in t proves `(Delta+k^2)V_n=0` on every spatial compact, hence globally; the polynomial-times-plane expression is entire.

The obstruction is explicit already on the axis. With x=z d and the branch at t=0, `s=1+tz`, and hence

`F(t,z d)=exp(ikz)/(1+tz)`, `V_n(z d)=(-z)^n exp(ikz)`.

On a compact containing z=-R, the Taylor radius is at most 1/R. Thus no positive common Taylor radius exists as R grows. Moreover, for each positive t the continued spatial germ has a genuine pole at `-d/t`: its numerator has nonzero limit there. Unique continuation prohibits replacing it by a globally smooth Helmholtz function agreeing with that germ. ∎

This is an auxiliary counterexample to a proposed inference, not an original counterexample. It has no obstacle pair, and at nonzero t it is deliberately not an admissible entire incident field. It rules out automatic *analytic Taylor realization* of these coefficients; it does not rule out smooth families with the same jets and flat modifications. Nor does it prove that the particular shell recursion diverges.

## Actual further attempt at convergence

The radial inverse above is well controlled for each angular degree at each fixed order. However its constants depend on the factorial type B of the load, and finite products can add such types. Iteration supplies C_n and B_n with no proved exponential bound in n on every spatial compact. A Banach analytic implicit-function theorem is therefore not justified in the global-entire function space used here. Restricting to a fixed ball would evade the precise incident-field condition of the target. Restricting to distribution-Herglotz jets would instead reinstate an extra hypothesis diagnosed by the separate topology packet. Neither move resolves the original problem.

The escaping-source example satisfies the coefficientwise entire and Helmholtz conditions yet violates the conclusion, so the omitted majorant is mathematically substantive. The present derivation does not establish any obstruction at a finite Taylor order once the seed is allowed general entire corrections. It moves the question to global analytic realization and endpoint admissibility; it does not silently declare them true.

## Verification, first open arrow, and reproducibility

The finite moment-map check passed in exact rational arithmetic; its source and real output are `lead_exact_checks.py` and `logs/.../lead_exact_checks.json`. The shell phase proof is analytic and checks all harmonic degrees without a finite numerical grid. An independent lane agent checked the flux sign, the moment-map right inverse, and the escaping-source example; that is a scoped mathematical review, not the fresh whole-problem service and not final certification.

The first unproved implication in this selected construction route is:

`formal auxiliary two-boundary solvability with order-dependent entire-field estimates => a convergent globally entire incident-field family with exact two-boundary zeros`.

Even after that implication, reaching the exact coefficient-one plane at the specified k,d and keeping two distinct admissible obstacles would remain separate terminal requirements. These are not additional assumptions inserted into the original theorem. Run the installed Python on `lead_exact_checks.py` to reproduce only its declared finite check and source extraction. No numerical output purports to verify any infinite-order or original-goal assertion.

Terminal verdict: **CHECKPOINT**.
