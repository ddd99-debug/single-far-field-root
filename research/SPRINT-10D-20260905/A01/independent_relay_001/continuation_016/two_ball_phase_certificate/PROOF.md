# Complete candidate phase certificate and its physical implication

## 1. Precise dependency boundary

The new statement is STATEMENT.md. We read the parent second-wall theorem and proof in full, then copied them here as SECOND_WALL_STATEMENT.md and SECOND_WALL_PROOF.md. The full analytic bridge from exact finite multipoles to the genuine infinite physical problem is copied here as ROOT_CERTIFICATE_PROOF.md. Source SHA256 values are retained. The present argument proves additional derivative bounds; it never differentiates the preceding pointwise q-error estimate.

The numerical library `root_certificate_library.py` is a byte-for-byte copy of the frozen root `certify.py`; `dyadic_interval.py` is likewise copied unchanged. Both source hashes are in SOURCE_SHA256.txt. Importing the library does not execute its main certificate or write in its source directory; its ROOT now names this new directory. The phase program recomputes the exact finite inverse and validates the infinite-operator scalar bounds rather than trusting floating solution residuals.

## 2. Retained notation and analytic facts

Put a=3, R=6+g, b=87/20, N=80, rho=a/b=20/29. Use phi_l(mu)=sqrt(2l+1)P_l(mu) in L²(dmu/2), and the Hilbert direct sum for the two balls. Let beta denote the exact normalized outgoing boundary coefficient vector, and beta_N the exact retained Galerkin solution embedded by zero outside l<=N. The finite comparison function is

 q_N(R,mu)=sum_(l=0)^N D_l (beta_N)_(0,l) phi_l(mu),
 D_l=i/[9 j_l(3)h_l^(1)(3)].                                    (1)

These coefficients represent the actual normal derivative for the full exact beta, by the physical exciting-field relation and Wronskian. The corresponding field is the genuine coefficient-one plane-wave scattering solution, with the original radiation and smoothness conditions. This is established in ROOT_CERTIFICATE_PROOF.md, Sections 1–5, including all-degree translation entries, compact transfer operators, inverse construction, pointwise normal trace and outgoing reconstruction.

For explicit clarity, the root analytic estimates used here are:

- The auxiliary-sphere transfer operator has norm <3. This is a bound for each off-diagonal block; the full two-block operator norm is the maximum of the two block norms, so no missing factor sqrt(2) is involved.
- With gamma=1−b²/[2(2N+5)]>0, epsilon_out=3 rho^(N+1)/gamma bounds the output-high transfer. The input-high bound is

 epsilon_in=3^6(a/s) sqrt[sum_(l>N)(2l+1)(a/s)^(2l)],
 s=R_min−a.

- The whole tail perturbation is epsilon_K=epsilon_out+epsilon_in, and the finite inverse has norm <16 uniformly on the entire R box. The exact program checks 16 epsilon_K<1.
- The finite solution norm is <2, and the full solution error is bounded by

 ||beta−beta_N||_2 <= delta_beta
  :=16(2 epsilon_out+epsilon_f)/(1−16 epsilon_K),                (2)

where epsilon_f is the explicit geometric majorant of the two-plane-wave coefficient tail. The full coefficient norm is <3.
- On the auxiliary sphere, the exciting field p+scatter_from_other_ball has trace norm at most 1+3*3=10. Its regular expansion coefficients c_l there map to the first-ball true normal coefficients by a multiplier bounded by

 (2l+1)rho^l/(3 gamma),  l>N.                                  (3)

These facts use the positive exact Hankel-modulus identity and the alternating regular spherical-Bessel series. They apply to every R in the parameter interval. The phase program actually rechecks the finite inverse, beta_N norm, positive denominators and exact rational auxiliary-transfer/tail inequalities using the copied validated implementation.

## 3. Independent Legendre derivative bounds

Let

 w_1(l)=l(l+1)/2,
 w_2(l)=(l−1)l(l+1)(l+2)/8.

For every real mu in [−1,1],

 |P_l'(mu)|<=w_1(l),   |P_l''(mu)|<=w_2(l).                    (4)

One direct proof starts from P_(m+1)'−P_(m−1)'=(2m+1)P_m. Summing with fixed parity expresses P_l' as a sum of Legendre polynomials with nonnegative coefficients. Differentiating this expansion once more and applying the same identity expresses P_l'' in the same way. Since |P_m|<=1, their absolute values are bounded by their values at 1. The Legendre ODE at 1 gives P_l'(1)=l(l+1)/2; differentiating that ODE before setting mu=1 gives P_l''(1)=(l−1)l(l+1)(l+2)/8. This also covers the zero derivatives of degrees 0 and 1.

The exponential tail rho^l in (3), with the polynomial weights in (4), proves absolute uniform convergence after either derivative. Thus differentiating the infinite q series is valid; no derivative is inferred merely from a small undifferentiated error.

## 4. Full infinite first- and second-derivative errors

For l>=1 let gamma_l=1−9/[2(2l+3)]>0. The exact spherical Bessel and Hankel bounds give

 |D_l| <= (2l+1)/(3 gamma_l).

D_0 does not contribute to either derivative because P_0'=P_0''=0. Define for r=1,2

 kappa_(r,N)^2
   =sum_(l=1)^N (2l+1)^3 w_r(l)^2/(9 gamma_l^2).               (5)

Using |phi_l^(r)|<=sqrt(2l+1)w_r(l), Cauchy–Schwarz and (2) bound the retained-mode derivative error by kappa_(r,N)delta_beta.

For the omitted physical normal modes, (3), the auxiliary exciting-field norm <10 and the same Cauchy–Schwarz argument give

 high_r <= 10/(3 gamma)
       *sqrt[sum_(l>N)(2l+1)^3 w_r(l)^2 rho^(2l)].             (6)

Consequently, uniformly for the complete parameter rectangle (indeed all real mu in [−1,1]),

 |q_mu−(q_N)_mu| <= kappa_(1,N)delta_beta+high_1,
 |q_mumu−(q_N)_mumu| <= kappa_(2,N)delta_beta+high_2.            (7)

The actual exact arithmetic outputs respectively less than 6.705393e−5 and 0.09071660. The finite-vs-physical errors used for interval inflation are the exact rational slack bounds

 e_1=1/10000,      e_2=1/10.                                  (8)

Both inequalities against these rational bounds are tested using integer endpoints, not decimal displays.

The sums in (6) are complete infinite sums. Their weights are polynomials of degrees 7 and 11. For any polynomial p of degree d and 0<t<1, the exact identity

 sum_(l>N) p(l)t^l
  =t^(N+1) sum_(k=0)^d Delta^k p(N+1) t^k/(1−t)^(k+1)

follows from Newton's finite-difference formula and sum_(j>=0)binomial(j,k)t^j=t^k/(1−t)^(k+1). `poly_tail` evaluates this rational identity. Hence there is neither a hidden truncation nor the omission of higher Legendre derivatives in (7).

## 5. Actual finite interval calculation and sign test

The program `phase_certificate.py` recomputes the exact all-degree Wigner translation entries restricted to N=80, validates the entire finite inverse on the full R interval, and encloses beta_N there using the integer Neumann residual method. This uses Q=2^1024 and the unchanged outward interval implementation documented in ROOT_CERTIFICATE_PROOF.md. NumPy inverse/solution outputs are only numerical guesses converted to exact dyadics before validation.

For second Legendre derivatives the independent recurrence is

 P_(l+1)''=[(2l+1)(2P_l'+mu P_l'')−lP_(l−1)'']/(l+1),

with P_0''=P_1''=0. Its interval results are intersected with the mathematically valid bounds in (4). The first-derivative recurrence is the one already present in the frozen library. The program then forms exact complex rectangular enclosures Z_1,Z_2 of the finite sums (q_N)_mu,(q_N)_mumu over the full R,mu box.

Inflating the real and imaginary components of Z_1 by e_1 and those of Z_2 by e_2 yields enclosures Q_1,Q_2 for the true physical q_mu,q_mumu, by (7)–(8). Using separate component intervals is a conservative enclosure of the corresponding complex error disk.

The script verifies Im(Q_1)<−2, which in particular proves q_mu!=0. It also computes the interval

 H=Im(Q_2*conjugate(Q_1))
   =Im(Q_2)Re(Q_1)−Re(Q_2)Im(Q_1),

and verifies H has strictly positive lower endpoint. Since |q_mu|²>0, division of H by the positive interval enclosing |q_mu|² certifies Im(q_mumu/q_mu)>0. Every acceptance assertion uses integer interval endpoints. The raw endpoint certificate is `phase_certificate_exact.json`; terminal decimals are only readable displays.

The independently executed raw-JSON Fraction check proves the convenient rational corollaries 9<|q_mu|²<10, 23<Im(q_mumu conjugate(q_mu))<25, and 5/2<Im(q_mumu/q_mu)<27/10. These exact inequalities follow from the saved dyadic endpoint fractions, not from rounding the terminal decimals.

This argument is uniform throughout the parameter rectangle. It does not assume any numerically supplied parameter pair is a physical zero, and it makes no continuity leap between sampled values.

## 6. Applying the complete second-wall theorem

Fix any parameter pair in the rectangle for which the actual q_g(mu)=0. The obstacle is a union of separated analytic balls and its physical field is smooth up to the first spherical boundary. Axial symmetry holds because both the coefficient-one incident wave and the geometry are invariant under rotations about e_z. The first-ball local field satisfies

 U_rr+(2/r)U_r+r^(−2)[(1−mu²)U_mumu−2mu U_mu]+U=0,
 U(3,mu)=0.

The small first-ball exterior annulus may be chosen with r−3<g/2, so it is disjoint from the second closed ball and lies in the true common exterior. Section 5 proves q_g'(mu)!=0 and Im(q_g''(mu)/q_g'(mu))>0. Thus all hypotheses of the spherical assertion in SECOND_WALL_STATEMENT.md hold with a=3,k=1. Its complete proof uses U/(r−3), the one-sided smooth Taylor expansion, and the real implicit function theorem; it excludes all additional exterior zeros in a sufficiently small product neighborhood, not just a proposed C² graph.

The preceding physical-root certificate supplies at least one such parameter pair. For every such root in this box, the critical circle therefore has a neighboring exterior region containing no second zero wall. Azimuthal symmetry makes the conclusion uniform around the whole circle. This is an actual physical test of the proposed second-wall mechanism, subject to independent verification of the candidate certificates and the local phase theorem.

For a fixed original k>0 and direction d, rotate and scale the entire configuration by 1/k. The field composition preserves coefficient-one exp(ik X·d); q_mu and q_mumu are both multiplied by the real number k. Their quotient is unchanged and Im(q_mumu conjugate(q_mu)) is multiplied by k²>0. The local exclusion therefore transfers to the original fixed incidence.

This conclusion is local to this certified family and these roots. It neither establishes global injectivity nor rules out a different critical curve, a phase-compatible configuration, or a second boundary produced by some other mechanism.

