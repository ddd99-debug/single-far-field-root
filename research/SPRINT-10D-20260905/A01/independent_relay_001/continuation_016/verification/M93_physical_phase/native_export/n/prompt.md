Run_id: 20260910T111007Z_b8ce28d06255. Statement: # Complete exact physical phase and local second-wall exclusion

# Physical two-ball phase: exact scoped statement

Status: CANDIDATE, independent fresh verification pending. The original fixed-incidence inverse obstacle problem remains UNRESOLVED.

Fix k=1,d=e_z, with incident field exactly exp(i z), coefficient one. For

 g0=2710564338967/10^12,
 mu0=7894904058377/10^13,
 epsilon=1/100000,
 D_g=B_3(0) union B_3((6+g)e_z),

let U_g be the genuine physical outgoing sound-soft total field and let q_g(mu)=partial_r U_g(3,mu) on the first ball, with exterior normal orientation. For EVERY real g in [g0−epsilon,g0+epsilon] and mu in [mu0−epsilon,mu0+epsilon], the claim is

 q_g'(mu) != 0,
 Im(q_g''(mu)*conjugate(q_g'(mu))) > 0,
 hence Im(q_g''(mu)/q_g'(mu)) > 0.

In particular, at every actual q_g(mu)=0 in this rectangle, the complete smooth spherical second-wall phase theorem applies: for that fixed g there exist positive delta,eta such that U_g(r,nu) != 0 for 3<r<3+eta and |nu−mu|<delta. By axial symmetry this applies around the entire critical latitude. The statement excludes all sufficiently nearby exterior zeros, not merely graphs. It is local and does not assert a quantitative universal neighborhood size.

The preceding root certificate supplies existence of at least one such critical circle. The present phase certificate does not need to assume a floating root is exact; its inequalities are uniform on the full parameter rectangle. Scaling by 1/k and rotating e_z to any already fixed d preserves coefficient-one plane incidence and the sign of the ratio, so the same scoped physical conclusion transfers to the original fixed k>0,d.

This is not a pair of distinct equal-far-field obstacles, not a global uniqueness theorem, and not a claim excluding other configurations or roots outside this rectangle.

# Full original endpoint context (OPEN, not claimed)

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
. Proof:
# Complete current phase proof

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



# Complete dependency: two_ball_phase_certificate/ROOT_CERTIFICATE_PROOF.md

# Two sound-soft balls: complete candidate computer-assisted proof of a physical critical circle

Scope/status: this is an author-side, reproducible integer-interval certificate for an intermediate physical statement. It is NOT a same-far-field obstacle counterexample and does NOT resolve either alternative of ORIGINAL_PROBLEM.md. Independent Rethlas review is pending in the parent task. No Lean verification is claimed. The earlier N64 enclosure failure and the N80 pre-audit output are retained; only the final `certificate_output.txt` corresponds to the corrected final code.

## Exact statement

Let g0=2710564338967/10^12 and m0=7894904058377/10^13. There exist real parameters

    |g−g0| ≤ 1/100000,       |μ−m0| ≤ 1/100000,

such that the unique physical total field for coefficient-one exp(i z), k=1, and

    D_g = B_3(0) ∪ B_3((6+g)e_z)

has ∂νU=0 at every point of the latitude circle on the first ball with xhat·e_z=μ. The normal points from the obstacle into its exterior. The two balls are disjoint since g>0. Their union is bounded and open with real-analytic boundary, and its exterior is connected. The circle is nondegenerate since −1<μ<1. Since the Dirichlet trace U is identically zero, the tangential derivatives also vanish on this circle, so the full spatial gradient vanishes there.

For any already fixed original k>0 and d∈S², rotate e_z to d and divide every length by k. The obstacle is B_(3/k)(0)∪B_(3/k)(((6+g)/k)d). Composing the normalized solution with k times the inverse rotation gives incident exp(ik X·d), still with coefficient one; its normal derivative is k times the normalized derivative. Thus the same critical-circle assertion holds for the original fixed k,d.

## 1. Exact multiple-scattering equation

Use φ_l(μ)=sqrt(2l+1)P_l(μ), an orthonormal basis of H=L²([-1,1],dμ/2). Write H⊕H with its Hilbert direct-sum norm. For a source ball of radius a=3 centered at c_j, a boundary coefficient sequence β_j generates its outgoing field

    (S_j β_j)(X)=Σ_(l≥0) β_jl sqrt(2l+1) h_l(r_j)/h_l(a) P_l(μ_j),

where h_l=h_l^(1), r_j=|X−c_j| and μ_j=(X−c_j)·e_z/r_j. For r_j>a, the series converges locally uniformly for β_j∈ℓ², with differentiated convergence away from the sphere; the estimates below prove this directly. Let K_ij map this outgoing field to the other ball's boundary and let K have these two off-diagonal blocks and zero diagonal.

The exact boundary equation is

    Aβ=f,     A=I+K,
    f_(0,l)=−sqrt(2l+1)i^l j_l(3),
    f_(1,l)=−exp(iR)sqrt(2l+1)i^l j_l(3),       R=6+g.             (1)

Once A is proved invertible, this equation yields the physical solution. Indeed K maps ℓ² data to analytic boundary data since the closed balls are separated. Thus β=f−Kβ is analytic, the reconstructed sum has the required smooth traces, satisfies Helmholtz and the outgoing condition, and has Dirichlet total trace zero. The outgoing condition can also be checked directly: for any fixed r_*>a, the absolute polynomial bound used in (6) dominates r exp(−ir)S_j and its radial-polynomial derivatives for every r≥r_* by summable terms C(r_*)|β_jl|sqrt(2l+1)(l+1)(a/r_*)^l. The finite Hankel polynomial then gives ∂_r S_j−iS_j=O(r^(−2)) uniformly in angle. Translation of the fixed center preserves the Sommerfeld condition. Uniqueness of the exterior outgoing Dirichlet problem identifies the resulting total field with the physical field. Axial symmetry also follows from uniqueness (or directly from this construction).

## 2. Exact finite entries, without quadrature

Let P_N project each block to l=0,…,N. Put A_N=I+P_NKP_N, understood as the identity on the infinite complement. Only its 2(N+1) square finite block needs inversion.

When the source center is above the target center, its matrix entry in the normalized basis is

    T_nl(R)=sqrt((2n+1)(2l+1)) i^(n−l) (−1)^(n+l) j_n(3)/h_l(3)
             ×Σ_p (2p+1)i^p W(n,l,p) h_p(R),                  (2)

where p=|n−l|,|n−l|+2,…,n+l and, with s=(n+l+p)/2,

    W(n,l,p)=(s!)²(2s−2n)!(2s−2l)!(2s−2p)!
             /[(s−n)!²(s−l)!²(s−p)!²(2s+1)!].                (3)

This is the square of the all-zero Wigner 3j symbol. Reversing source/target direction multiplies the entry by (−1)^(n+l).

For completeness, (2) is the scalar outgoing-to-regular addition theorem specialized to azimuthal orders zero and translation vector −Re_z, followed by division by h_l(3) and multiplication by j_n(3). In Dufva–Sarvas–Sten, PIER B 4 (2008), equation (49) gives the general coefficient as a finite sum of an outgoing spherical harmonic at the translation vector times the integral of three harmonics. Substitute Y_l0=sqrt((2l+1)/(4π))P_l, and use ∫_(−1)^1 P_nP_lP_p=2W(n,l,p). The factor at translation −Re_z is P_p(−1)=(−1)^p=(−1)^(n+l), and (−i)^(l−n−p)=i^(n−l+p), giving (2). DLMF 34.3.5 gives (3). Thus the finite matrix used for certification has no numerical integration error.

Differentiating (2) in R replaces h_p(R) by h_p'(R); a and the other factors are constant. The opposite parity relation is unchanged. All these derivatives are included by the interval program.

### All-degree normalization and independent differential identity

There is no truncation or fitted coefficient in (2). The exact Legendre product is

    P_n(t)P_l(t)=Σ_p(2p+1)W(n,l,p)P_p(t),

and orthogonality gives ∫_(−1)^1 P_nP_lP_p dt=2W(n,l,p). These are DLMF 34.3.19 and 34.3.21. Equivalently, the all-zero spherical Gaunt integral is

    ∫_(S²)Y_l0 Y_n0 Y_p0 dΩ
      =sqrt((2l+1)(2n+1)(2p+1)/(4π)) W(n,l,p).

In the scalar addition coefficient, 4π times this integral times Y_p0(−e_z) equals

    sqrt((2l+1)(2n+1))(2p+1)(−1)^p W(n,l,p).

Together with the factor (−i)^(l−n−p)=i^(n−l+p) and the parity p≡n+l mod2, this gives exactly (2), for every nonnegative n,l. The finite support follows from the triangle and parity conditions, not from neglecting higher terms.

An independent all-degree differential form explains the signs. Put H_l(X)=|X|^l P_l(z/|X|), a homogeneous harmonic polynomial, and write P_l(t)=Σ_j c_lj t^(l−2j). For a radial smooth f away from zero, harmonicity cancels the trace contractions in its l-fold chain rule and gives the Hobson identity

    H_l(∇)f(r)=H_l(X)(r^(−1)∂_r)^l f(r).

One can see the cancellation directly by writing f(r)=F(r²): the term with no contracted indices is 2^l H_l(X)F^(l)(r²); every contracted term is a derivative of ΔH_l=0. This proves the identity for arbitrary smooth radial f locally away from r=0. The Rayleigh identity h_l(r)=r^l(−r^(−1)∂_r)^l h_0(r), obtained by induction from the spherical Hankel derivative recurrence, implies

    H_l(∇)h_0(r)=(−1)^l h_l(r)P_l(z/r).

For a source at Re_z, ∂_R=−∂_z and Δh_0=−h_0 away from the source. As H_l(∇)=Σ_j c_lj ∂_z^(l−2j)Δ^j, it follows that

    h_l(|X−Re_z|)P_l((z−R)/|X−Re_z|)
       =L_l(∂_R)h_0(|X−Re_z|),
    L_l(D)=Σ_j c_lj(−1)^j D^(l−2j).

The scalar monopole addition theorem is

    h_0(|X−Re_z|)=Σ_n(2n+1)j_n(r)h_n(R)P_n(μ),  r<R.

Apply the finite-order operator L_l to this locally convergent expansion. Its normalized trace coefficient is sqrt((2l+1)(2n+1))j_n(3)L_l(∂_R)h_n(R)/h_l(3). It equals (2) by uniqueness of the regular spherical expansion. Thus the Wigner formula and the all-degree differential representation agree analytically, independently of the numerical Gauss comparisons.

## 3. Universal radial and operator-tail estimates

The exact positive identity

    |h_l(x)|²=Σ_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)²(l−n)!)] x^(−2n−2)   (4)

holds for real x>0. Consequently |h_l(x)| is decreasing in x, and

    |h_l(a)|≥(2l−1)!!/a^(l+1).                                  (5)

The finite polynomial formula for h_l has coefficients

    a_n(l)=(l+n)!/[2^n n!(l−n)!].

For t=0,…,l, a_(l−t)(l)/a_l(l) equals

    (1/t!) ∏_(j=0)^(t−1) [2(l−j)/(2l−j)] ≤ 1/t!.

Taking absolute values in that polynomial and using (5) therefore gives, for 0<a<s,

    |h_l(s)/h_l(a)| ≤ exp(s)(a/s)^(l+1).                         (6)

Let the minimum parameter-box separation be Rmin. Define once and for all

    b=87/20=4.35,       s=Rmin−3,       s_aux=Rmin−b.

Throughout the certified box, 3<b<R−3, s<6 and s_aux<5. For any target sphere whose minimum distance from the source center is s_*, the squared norm of the lth transferred normalized basis vector is bounded by

    (2l+1)|h_l(s_*)/h_l(3)|².                                  (7)

This follows directly from |P_l|≤1, radial monotonicity, and integration with measure dμ/2. Summing (7) gives a Hilbert-Schmidt operator bound. In particular, for transfer B to the auxiliary target sphere of radius b, the script proves B_HS<3 by exact rational evaluation of (4) for l=0,…,40, followed by the tail bound (6) with exp(s_aux)<3^5. This treats the whole source coefficient space, not only retained modes.

The regular spherical Bessel series is

    j_l(t)=t^l/(2l+1)!! × [1−t²/(2(2l+3))+…].

For l>N, both t=3 and t=b have decreasing alternating terms. Let

    γ=1−b²/[2(2N+5)]>0,       ρ=3/b=20/29.

It follows that j_l(b)≥γ b^l/(2l+1)!! and 0<j_l(3)≤3^l/(2l+1)!!. The lth regular coefficient at radius 3 is therefore at most γ^(−1)ρ^l times its coefficient at radius b. Hence

    ||(I−P_N)K|| ≤ ε_out := 3 ρ^(N+1)/γ.                       (8)

Only high regular modes are divided by j_l(b); no assumption about low-mode zeros of j_l(b) is made. This argument is first valid for finite source data and extends by the Hilbert-Schmidt bounds.

Also (6)–(7) imply

    ||K(I−P_N)|| ≤ ε_in
       :=3^6 (3/s) sqrt[Σ_(l>N)(2l+1)(3/s)^(2l)].              (9)

The norm of the off-diagonal two-block operator is the maximum of the two block norms. Thus no extra factor two is needed in (8) or (9). Splitting K−P_NKP_N=(I−P_N)K+P_NK(I−P_N) yields

    ||K−P_NKP_N||≤ε_K:=ε_out+ε_in.                            (10)

## 4. Finite inverse, full solution and its error

The final interval run uses N=80 and proves uniformly over the exact R interval that the finite matrix is invertible and

    ||A_N^(-1)||_2 < 16,       ||β_N||_2<2,                    (11)

where β_N=A_N^(-1)P_N f, embedded by zero on the complement. The same inverse bound holds after the identity complement is added.

The exact arithmetic also proves 16ε_K<1. By the Banach perturbation lemma, A=I+K is invertible and

    ||A^(-1)||≤16/(1−16ε_K).                                  (12)

For t_l=(2l+1)3^(2l)/[(2l+1)!!]²,

    t_(l+1)/t_l =9/[(2l+1)(2l+3)].

The plane-wave coefficient tail consequently satisfies

    ||(I−P_N)f|| ≤ ε_f
       :=sqrt[2 t_(N+1)/(1−9/((2N+3)(2N+5)))].               (13)

The residual of β_N in the complete equation is confined to the omitted output modes, with norm at most 2ε_out+ε_f. Thus

    ||β−β_N||≤δ_β:=16(2ε_out+ε_f)/(1−16ε_K).                 (14)

The exact run checks ||β||≤2+δ_β<3.

## 5. Pointwise normal-derivative error, including the self DN tail

Define

    D_l=i/[9 j_l(3)h_l(3)].

For l≥1 the alternating series gives j_l(3)≥[1−9/(2(2l+3))]3^l/(2l+1)!!>0. The interval Taylor computation separately proves j_0(3)>1/24 (equivalently sin3>1/8). Thus none of these denominators vanishes.

Write the regular exciting field on the first ball as w=p+S_1β_1. Its lth regular radial coefficient is α_l and the first boundary equation gives β_(0,l)=−α_l j_l(3). The Wronskian identity j_l h_l'−j_l'h_l=i/9 then gives the exact physical normal coefficient

    q_l = α_l[j_l'(3)−j_l(3)h_l'(3)/h_l(3)] =D_l β_(0,l).      (15)

This is an equality for the genuine full solution. Define the finite comparison function

    q_N(R,μ)=Σ_(l=0)^N D_l (β_N)_(0,l) φ_l(μ).                 (16)

For γ_l=1−9/[2(2l+3)] and l≥1, |D_l|≤(2l+1)/(3γ_l), while |D_0|=1/sin3<8. Therefore, uniformly for real μ∈[−1,1],

    κ_N²=64+Σ_(l=1)^N (2l+1)^3/(9γ_l²)

bounds the squared norm of the retained point-evaluation functional in (16). The low-mode physical error is at most κ_N δ_β.

For the true exciting field, its auxiliary-sphere trace norm is ≤1+||B||·||β_1||<10. Let c_l=α_l j_l(b) denote its normalized auxiliary trace coefficients. By (5) and the lower bound for j_l(b), the factor mapping c_l to q_l has magnitude at most

    (2l+1)ρ^l/(3γ).

Cauchy–Schwarz, including |φ_l(μ)|≤sqrt(2l+1), proves the high normal-derivative tail bound

    |Σ_(l>N)q_l φ_l(μ)|
       ≤10/(3γ) sqrt[Σ_(l>N)(2l+1)^3 ρ^(2l)].                 (17)

Combining (14), (16), and (17), the script proves by exact integer/rational inequalities the uniform bound

    |q_physical(R,μ)−q_N(R,μ)| < 1/10000000.                  (18)

Its computed upper enclosure is about 2.866×10^(−8), with deliberate slack to 10^(−7). Equation (17) is essential: a mere L² boundary-trace error would not control pointwise self-normal differentiation.

All polynomially weighted geometric tails in this proof are computed as exact rational infinite sums. For an integer power p, Newton's finite-difference identity for the polynomial (2(N+1+j)+1)^p gives

    Σ_(l>N)(2l+1)^p t^l
      = t^(N+1) Σ_(k=0)^p [Δ^k((2(N+1+j)+1)^p)|_(j=0)] t^k/(1−t)^(k+1).

This is the `exact_tail_sums` routine. There is no finite-tail substitution in (8)–(18).

## 6. How the finite arithmetic is certified

`dyadic_interval.py` represents a real interval by integer endpoints divided by Q=2^1024. Addition/subtraction are exact; multiplication and division use integer floor/ceiling outward rounding; square roots use integer `isqrt` bounds. Complex intervals are rectangular pairs with the usual outward operations. No NumPy floating result is trusted as a function enclosure.

For exp(ix), the exact dyadic midpoint is evaluated with 180 Taylor terms. The absolute remainder is bounded by 3^10·10^181/181!, since |x|≤10 and e<3; this bound is constructed as one exact Fraction before conversion to the interval. Sine and cosine at other points of the real interval differ from their midpoint values by at most the interval radius, which is added. Hankel functions and derivatives then follow from their exact initial formulas and three-term recurrence. Spherical j_l(3) uses its power series through term 120 and a symmetric bound by the first omitted term. The remaining alternating tail is decreasing. All factorial ratios in (2)–(3) are exact Fractions; square-root normalization factors are enclosed by integer square roots.

NumPy supplies only approximate inverse and solution vectors. Every such floating entry is converted to its exact dyadic value; the code asserts exact representability of the inverse entries. Let Rhat be that point matrix and let [A_N] enclose the full parameter interval. Every entry of E=I−Rhat[A_N] is enclosed using sums of raw integer products before the final outward division. The program checks ||E||_∞<1 and ||E||_F<1 (using complex absolute-value upper bounds |Re|+|Im|). It also encloses ||Rhat||_F. Thus

    ||A_N^(-1)||_2 ≤ ||Rhat||_F/(1−||E||_F).

For a solution enclosure around any approximate vector x0, let d bound |Rhat(f−A_Nx0)| componentwise and let Eabs bound the complex entry magnitudes. The error is bounded componentwise by

    Σ_(j=0)^23 Eabs^j d + e^24 ||d||_∞/(1−e)·1,
    e=||Eabs||_∞<1.

All these are outward integer operations. This is a genuine Neumann enclosure of the entire finite solution, not a residual-only assertion.

The derivative β_N' is enclosed with the same validated inverse by solving

    A_N β_N' = f'−A_N'β_N.

Differentiating (16) then supplies interval enclosures of q_N,R and q_N,μ over the whole parameter rectangle. The Legendre and derivative recurrences are intersected with their valid bounds |P_l|≤1 and |P_l'|≤l(l+1)/2 on [−1,1]. The center q_N has its own point-parameter interval computation.

The old N64 failed attempt used a wider rectangle and could not bound the finite Jacobian tightly enough. During author-side audit, the initial N80 scalar κ_0² bound was corrected from 64/9 to 64; the final code adds the explicit j_0(3)>1/24 check and was rerun. The final output, not `certificate_output_N80_pre_audit.txt`, is the audit object. The final program explicitly asserts positive γ, 16ε_K<1, positive rectangle half-width, the real/geometry domain restrictions, c<1, and nonzero dyadic determinant of C0. The two JSON files `certificate_core_exact.json` and `certificate_tail_exact.json` record the raw integer interval endpoints and denominator 2^1024 for the core inequalities; decimal displays in the terminal are for readability only.

## 7. Brouwer enclosure of a genuine physical zero

Let X=[g0−ε,g0+ε]×[m0−ε,m0+ε], ε=10^(−5), and F_N=(Re q_N,Im q_N). The program chooses a real dyadic point matrix C0 from a floating inverse of the midpoint finite Jacobian. It then encloses the whole matrix I−C0 DF_N(X) using integer intervals, with row-sum norm c<0.079. Let F=(Re q_physical,Im q_physical).

For x∈X, the mean-value estimate for F_N and the uniform physical error (18) give, componentwise,

    |[x−C0F(x)]_i−[x_center]_i|
       ≤ |[C0F_N(x_center)]_i| + c ε
         +10^(−7) Σ_j |(C0)_ij|.                              (19)

The final code proves both right-hand sides strictly below ε; their displayed upper enclosures are approximately 1.410×10^(−6) and 8.603×10^(−7). Thus the continuous map T(x)=x−C0F(x) maps X into itself. Continuity follows from the uniform inverse construction and the convergent analytic multipole reconstruction. Brouwer's fixed-point theorem gives x*∈X with C0F(x*)=0.

C0 is nonsingular: since ||I−C0DF_N(x)||_∞≤c<1, C0DF_N(x) is invertible at every x∈X, so C0 is invertible. Therefore F(x*)=0. By axial symmetry this is the claimed whole latitude circle of genuine physical boundary critical points. Notice that no physical Jacobian or higher normal derivative was substituted by a finite approximation in this existence argument; only the full uniform function error (18) is needed.

## 8. Source basis and verification boundary

Primary sources actually opened/read in this new branch:

- Dufva, Sarvas and Sten, PIER B 4 (2008), 79–99, DOI 10.2528/PIERB07121203. Publisher full PDF https://www.jpier.org/ac_api/download.php?id=07121203, specifically scalar definitions and Section 4, equations (41), (46)–(49), pages 86–89. Equation (49) supports the exact finite translation identity; this source supplies no critical-circle theorem.
- NIST DLMF https://dlmf.nist.gov/34.3, especially 34.3.5 (all-zero 3j factorial formula) and the Gaunt/Legendre relations.
- NIST DLMF https://dlmf.nist.gov/10.53, spherical Bessel power series.
- The exact identities already independently read in the immediately preceding sphere branch are DLMF 10.49.1, 10.49.6, 10.49.17–18, 10.50.1 and 10.60.7. That frozen branch was not modified.

Only these exact special-function identities, standard orthogonal-expansion facts, the elementary Banach perturbation lemma, and Brouwer's fixed-point theorem are external analytic ingredients. The existence of a critical circle is a new scoped conclusion of the present candidate certificate. Independent verification must audit both this proof and the two integer-interval scripts with their actual final output.

No obstacle with equal far-field data to a distinct obstacle has been constructed here. In particular, a critical circle by itself does not prove that a second real zero surface exists or can be used as a new sound-soft boundary.




# Complete dependency: two_ball_phase_certificate/SECOND_WALL_STATEMENT.md

# Smooth simple critical curve: a second-wall phase obstruction

Status: CANDIDATE, fresh verification pending. Original problem UNRESOLVED.

**General smooth-wall assertion.** Let Sigma be a C∞ one-sided boundary
patch in R³ and let U be a complex C∞ solution of (Delta+k²)U=0 up to its
exterior side, with U=0 on the whole patch. Let q=partial_nu U on Sigma,
where nu points to that side. Suppose C is a smooth curve in Sigma on
which q vanishes, and p belongs to C. Choose a smooth unit tangent vector
tau to Sigma normal to C, and write c=partial_tau q on C. Suppose c(p)!=0.
If

 Im(Delta_Sigma q(p)/c(p)) != 0,

then U has no zeros on the exterior side in a sufficiently small tubular
neighborhood of p, apart from the original wall itself. The expression's
nonvanishing is unchanged by reversing tau. In particular no second
complex zero hypersurface can emerge from this simple critical curve
into that exterior neighborhood. No symmetry or analyticity of Sigma is
assumed in this local assertion.

The following spherical version includes its explicit numerical diagnostic.

Let a>0, k>0 and mu0 in (-1,1). Let a complex axisymmetric C∞ function
U(r,mu), defined for r>=a in a neighborhood of (a,mu0), satisfy

 U_rr+(2/r)U_r+r^(-2)L_mu U+k² U=0,
 L_mu f=(1-mu²)f''-2mu f',
 U(a,mu)=0.

Write q(mu)=U_r(a,mu). Suppose q(mu0)=0 and c=q'(mu0)!=0.
If Im(q''(mu0)/q'(mu0))!=0, there are eps,delta>0 such that

 U(r,mu)!=0 for a<r<a+eps and |mu-mu0|<delta.

Thus a simple critical latitude can coexist with a local absence of any
second complex zero wall in the exterior side. More precisely, a C² real
graph mu(t), mu(0)=mu0, t=r-a>=0, satisfying U(a+t,mu(t))=0 for all small
t>0 would require

 mu'(0)=0,
 mu''(0)/2 = L_mu q(mu0)/(6 a² q'(mu0)).

The right side would have to be real, so the displayed nonzero-imaginary-part
condition rules it out. The stronger no-other-zero conclusion above follows
from the real implicit function theorem, not just from excluding graphs.

The spherical PDE assertion applies to a genuine axisymmetric physical total
field when its stated q values have been established. The general version
above does not require symmetry but retains its specified simple critical
curve hypotheses. Neither version settles the case where the phase ratio
is real or imposes a new restriction on the original uniqueness target.

There is also an exact auxiliary Helmholtz example on a spherical annulus
with k=a=1 whose q(mu)=mu+i mu². It has a whole critical equatorial circle
and satisfies this phase obstruction. This auxiliary field is not claimed
to have coefficient-one plane incidence plus an outgoing scattered part.

The numerical two-ball root and its approximate ratio in OUTPUT.json remain
DIAGNOSTIC_ONLY. Neither its exact existence nor the sign of its exact ratio
is certified by the numerical file. No physical equal-far-field pair is claimed.


# Complete dependency: two_ball_phase_certificate/SECOND_WALL_PROOF.md

# Complete proof and the next-step physical diagnostic

## 0. Coordinate-invariant smooth-boundary version

We first prove the general smooth-wall assertion of STATEMENT.md. Let
y(s,z) be surface Fermi coordinates near p, with C given by s=0 and s the
signed surface-normal arclength to C. Write the exterior tubular coordinates
as x=y(s,z)+t nu(y(s,z)), t>=0. The Euclidean Laplacian has the form

 Delta=partial_t²+H_t partial_t+Delta_(Sigma_t),

where H_t=partial_t log J_t and J_t is the volume Jacobian of the normal
map. This identity follows from the block diagonal tubular metric and the
coordinate divergence formula for the Laplacian. The tangential metric on
Sigma_t is smooth in t; the symbols H_t and Delta_(Sigma_t) have real smooth
coefficients. At t=0, all tangential derivatives of U vanish because its
boundary trace vanishes identically. Consequently

 U_tt|_0=-H_0 q,
 U_ttt|_0=(H_0²-partial_t H_t|_0-k²)q-Delta_Sigma q.     (G1)

To obtain the second line, differentiate the PDE before restricting to0.
The t derivative of the tangential operator applied to U contributes zero
there because all tangential derivatives of the zero trace are zero. Its
remaining term is Delta_Sigma U_t=Delta_Sigma q. Formula(G1) needs no sign
convention for principal curvatures beyond the definition of H_t, and the
coefficient multiplying q is real. In particular it drops out on C.

As in Section1 below, F(t,s,z)=U(t,s,z)/t extends smoothly from t>0. Put
c(z)=q_s(0,z), which is nonzero after shrinking around p. Because q(0,z)=0
on the whole curve, the real function Re(F/c(z)) at t=0 has derivative1
in s and derivative0 in t. The real implicit function theorem with
parameters (t,z) represents all its nearby zeros by s=psi(t,z), with
psi(0,z)=0 and psi_t(0,z)=0. Write psi(t,z)=alpha(z)t²+O(t³), uniformly in
a smaller z interval, where alpha is real. Formula(G1) and the Taylor
expansion give

 F(t,psi(t,z),z)/c(z)
   =t²[alpha(z)-Delta_Sigma q(0,z)/(6c(z))]+O(t³).     (G2)

All terms proportional to q in(G1), and the term -H_0 t q/2 in F, have
order at least3 after substitution. The real part of(G2) is zero, while
its imaginary part has nonzero t² coefficient at p by hypothesis. By
continuity this coefficient stays bounded away from zero on a smaller z
interval, and smooth Taylor bounds are uniform there. Hence for all small
t>0 the imaginary part does not vanish on this entire real-zero graph.
Any complex zero would have to lie on it, a contradiction. This proves
absence of all other exterior zeros in a sufficiently small coordinate
product neighborhood. The smooth extension used for the implicit function
theorem, if desired, is not required to solve the PDE at negative t.

The conclusion is a local necessary-condition test on a candidate zero wall,
not a global uniqueness theorem. In particular the vanishing of the phase
quantity would leave this test inconclusive; it would not construct another
wall. At an actual simple transverse intersection curve of two zero walls,
the absence conclusion shows that this quantity must vanish wherever both
walls would supply exterior zeros in the neighborhood covered by the
statement. No assertion is made about an unexposed wall hidden entirely on
the other side or about a critical curve whose transverse derivative c is0.

## 1. Normal expansion with all coefficients fixed

Put t=r-a. Since U(a,mu)=0 identically, its tangential derivatives vanish
on that whole local spherical patch. The stated PDE gives

 U_rr(a,mu)=-2q(mu)/a.

Differentiate the PDE once in r before setting r=a. The derivative of
2U_r/r is 2U_rr/r-2U_r/r², and the derivative of r^(-2)L_mu U is
r^(-2)L_mu U_r-2r^(-3)L_mu U. Substituting the boundary identities gives

 U_rrr(a,mu)=(6/a²-k²)q(mu)-L_mu q(mu)/a².

The quotient F(t,mu)=U(a+t,mu)/t for t>0 extends smoothly to t=0 by

 F(t,mu)=integral_0^1 U_r(a+s t,mu) ds.

Its one-sided Taylor expansion, locally uniform in mu with all needed
derivatives, is therefore

 F(t,mu)=q(mu)-t q(mu)/a
   +(t²/6)[(6/a²-k²)q(mu)-L_mu q(mu)/a²]+O(t³).       (1)

Only smoothness on the closed exterior side is used. No continuation as a
Euclidean Helmholtz solution through the physical wall is assumed.

## 2. A real graph containing every possible additional zero

Divide F by the fixed nonzero complex number c=q'(mu0). This is solely an
algebraic device in the proof; it does not change the physical illumination.
Let A(t,mu)=Re(F(t,mu)/c) and B(t,mu)=Im(F(t,mu)/c). At (0,mu0),

 A=0,  A_mu=1,  A_t=0.

The real implicit function theorem on a sufficiently small neighborhood
therefore represents all the zeros of A there by a unique real smooth graph
mu=psi(t), psi(0)=mu0. One may use a smooth extension of F to t<0 to apply
the usual theorem, or its parameter version on the closed half-neighborhood.
Such an extension is only a smooth extension, never an asserted PDE
continuation. Restrict the resulting graph to t>=0. The uniqueness can also
be seen from A_mu being bounded away from zero and the intermediate value
theorem in a small mu interval, uniformly for small t.

The first derivative gives psi'(0)=0. Write
psi(t)=mu0+alpha t²+O(t³), alpha real. Substituting into (1), using q(mu0)=0,
q'(mu0)=c and psi'(0)=0, gives

 F(t,psi(t))/c
   =t²[alpha-L_mu q(mu0)/(6a² c)]+O(t³).             (2)

Since its real part is zero by construction,

 alpha=Re(L_mu q(mu0)/(6a² c)),
 B(t,psi(t))=-t² Im(L_mu q(mu0)/(6a² c))+O(t³).      (3)

Now

 Im(L_mu q(mu0)/c)
   =(1-mu0²) Im(q''(mu0)/q'(mu0)),                  (4)

because -2mu0 is real. By hypothesis this is nonzero. After shrinking the
positive t interval, the right side of (3) has a fixed nonzero sign whenever
t>0. A complex zero of F would first have to lie on the graph A=0 and then
have B=0, which is impossible. Taking a smaller product neighborhood gives
the stated absence of additional exterior zeros of U=tF. Axisymmetry makes
the result uniform in the azimuthal coordinate along the whole latitude.

If instead a C² zero graph were given, differentiating its real-part equation
would identify it with psi, and the full complex version of (2) would force
alpha=L_mu q/(6a² c) to be real. Equivalently mu''(0)/2 equals that number.
This proves the necessary condition as well as the stronger exclusion.

## 3. Exact auxiliary critical circle without a second wall

Take k=a=1. For l=0,1,2 let j_l and y_l be the real spherical Bessel
solutions of the radial Helmholtz equation, normalized by
W(j_l,y_l)(r)=j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r². Define, for r>0,

 w_l(r)=j_l(1)y_l(r)-y_l(1)j_l(r).

Then w_l solves w_l''+2w_l'/r+[1-l(l+1)/r²]w_l=0,
w_l(1)=0, and w_l'(1)=1. These statements follow by linearity and the
displayed Wronskian; no small-frequency approximation is involved. Set

 U(r,mu)=w_1(r)P_1(mu)
           +i[(2/3)w_2(r)P_2(mu)+(1/3)w_0(r)P_0(mu)].       (5)

The Legendre identity L_mu P_l=-l(l+1)P_l shows term by term that (5)
solves the three-dimensional axisymmetric Helmholtz equation on r>0.
It is analytic in any annulus about r=1 and vanishes on the whole sphere.
Since P_0=1, P_1=mu, P_2=(3mu²-1)/2,

 q(mu)=U_r(1,mu)=mu+i mu².

Thus q(0)=0, q'(0)=1 and Im(q''(0)/q'(0))=2. The gradient of U vanishes
along the equator, while Sections1–2 prove that no second zero surface lies
in its nearby exterior side. This is an exact countertest to the implication
“a boundary critical circle automatically produces an additional zero wall.”
It is an auxiliary annular field and is not represented as a physical
coefficient-one plane-wave scattering example or a same-data obstacle pair.

## 4. Actual physical diagnostic, without upgrading its evidence

The current numerical two-ball solution uses k=1, d=e_z, equal radii3 and
centers0 and (6+g)e_z. Root's independent diagnostic.py reads the current
two_ball.py implementation without modifying it, uses g approximately
2.71056433896696 and mu approximately0.789490405837654, and differentiates
the physical q (not its varying complex normalization) by five-point formulas.
Modes22,28,36,48 and four difference steps are all preserved in OUTPUT.json.

For the more stable modes28–48 and step0.001, the computed ratio is close to

 q''/q' = 1.93471336 + 2.60904102 i,

and L_mu q/(6a²q') is close to

 -0.0157437928 + 0.0182007136 i.

This sizable imaginary part suggests that the first numerical physical
critical-circle candidate fails the second-wall condition. It is still a
floating computation from a finite approximation at approximate parameters;
neither the physical root nor this exact ratio is certified here. The
complete local theorem above is independent of these numbers. An interval
certificate for the physical root and its phase ratio would be required
before applying the theorem conclusively to that actual obstacle.

The first remaining original-target issue is to exclude or realize a second
whole physical zero boundary, not merely a critical curve. A real ratio would
only pass this necessary second-order test; higher-order compatibility and
global boundary closure, incidence and radiation would still have to be proved.

Root also performed a finite Newton continuation of this two-equal-ball
candidate in the common radius, keeping k=1 and the same incident field.
branch_scan.py and BRANCH_SCAN.json preserve the actual run. Along the
computed branch from radii2.1 to8 the sampled imaginary ratios were positive,
approximately2.11 to4.28; the decreasing-radius continuation failed to
converge at2.05. This is not a connected-branch existence theorem, a proof
of phase nonvanishing between samples, or an exclusion of other branches.
The finite search only tests whether this immediate continuation readily
produces a candidate passing the necessary phase condition; it did not.


# Complete dependency: translation_identity/STATEMENT.md

# Exact coaxial outgoing-to-regular translation, k=1

Use standard Legendre polynomials P_n with P_n(1)=1, spherical Bessel
j_n, and outgoing spherical Hankel h_n=h_n^(1)=j_n+i y_n. Thus
h_0(r)=-i exp(i r)/r. All polar axes in this statement point along the
same fixed global +e_z direction.

Put the target center at zero and the source center at +R e_z. Let
a_i,a_j>0 and R>a_i+a_j. For x=r omega write mu=omega dot e_z,
rho=|x-R e_z|, and mu_s=(x_z-R)/rho. The unit source surface mode is

    f_m^+(x)=h_m(rho) P_m(mu_s)/h_m(a_j),      m>=0.

Its value on the source sphere is P_m(mu_s), so a source surface
Legendre coefficient b_m multiplies this function without any further
angular normalization factor. The denominator h_m(a_j) is nonzero.

Write

    P_m(t)=sum_{j=0}^{floor(m/2)} c_mj t^(m-2j),
    c_mj=(-1)^j (2m-2j)!/[2^m j!(m-j)!(m-2j)!],
    L_m(D)=sum_j c_mj (-1)^j D^(m-2j).

Then for every m>=0 and every 0<=r<R,

    f_m^+(r,mu)
      = sum_{l=0}^infinity (2l+1) j_l(r)
          [L_m(partial_R) h_l(R)/h_m(a_j)] P_l(mu).       (T1)

The series is absolutely and uniformly convergent on every compact
r<=a<R, mu in [-1,1]. For fixed m, all finitely many R derivatives
used to obtain (T1) can be interchanged with the full series. A radial
derivative can also be interchanged on compact positive-r intervals.
The center value at r=0 is interpreted by continuous extension.

In particular the target surface Legendre coefficient, with normalization
T_lm^+=(2l+1)/2 integral_{-1}^1 f_m^+(a_i,mu)P_l(mu)dmu, is exactly

    T_lm^+=(2l+1) j_l(a_i) L_m(partial_R)h_l(R)/h_m(a_j). (T2)

The coefficient of the outward radial derivative on that target sphere
is the same expression with j_l(a_i) replaced by j_l'(a_i).

For a source center at -R e_z, still keeping both local Legendre axes
along the same global +e_z direction, the corresponding coefficients are

    T_lm^-=(-1)^(l+m) T_lm^+,                           (T3)

with the identical parity rule for the radial derivative coefficients.

There is also a finite expression suitable for interval implementation.
With A_lq=(l+q)!/[2^q q!(l-q)!],

    h_l(R)=exp(iR) sum_{q=0}^l i^(q-l-1) A_lq R^(-q-1).

Applying L_m(partial_R) gives exp(iR) times a finite Laurent polynomial
with exact Gaussian-rational coefficients. The code constructs those
coefficients using Fraction arithmetic; its subsequent floating evaluations
are diagnostics, not certified interval evaluations.

These statements remove angular quadrature from each individual transfer
entry. They do not establish boundedness of an infinite matrix in a
chosen norm, a truncation-error certificate, invertibility of the full
two-ball scattering system, or existence of a physical zero circle.
The original fixed-plane inverse problem remains unresolved by this lemma.


# Complete dependency: translation_identity/PROOF.md

# Complete translation proof and derivative-exchange bounds

All wavenumbers in this proof equal 1. The Hankel choice is h^(1), with
exp(+i r) outgoing convention. The surface basis is the unnormalized
Legendre basis, P_n(1)=1, not orthonormal spherical harmonics.

## 1. Basic identities and their normalizations

The finite Hankel expression and regular Bessel series are

    h_l(z)=exp(i z) sum_{q=0}^l i^(q-l-1) A_lq z^(-q-1),
    A_lq=(l+q)!/[2^q q!(l-q)!],                        (1.1)

    j_l(z)=sum_{p=0}^infinity
             (-1)^p z^(l+2p)/[2^p p!(2l+2p+1)!!].    (1.2)

Here (-1)!!=1. These are the standard normalizations in DLMF 10.49.1,
10.49.6 and 10.53.1. In particular (1.1) gives

    h_0(z)=-i exp(i z)/z,
    h_1(z)=-exp(i z)(1+i/z)/z.

For an algebraic check of all orders, the factorial coefficients satisfy,
for l>=1,

    A_{l+1,q}=(2l+1)A_{l,q-1}+A_{l-1,q}

with out-of-range coefficients zero. Substitution in (1.1) gives the
standard three-term Hankel recurrence starting at h_0,h_1. The factorial
identity A_{l+1,q}=A_lq+(l+q)A_{l,q-1} likewise gives

    h_l'(r)=l h_l(r)/r-h_{l+1}(r),       l>=0.         (1.3)

Both identities can also be checked by putting the stated factorials
over a common denominator. Thus induction in (1.3) gives the exact
radial differentiation identity

    [(1/r)d/dr]^m h_0(r)=(-1)^m r^(-m)h_m(r).        (1.4)

Indeed differentiate r^(-m)h_m(r) and use (1.3); the two terms involving
m r^(-m-1)h_m cancel. This establishes the Rayleigh identity with its
sign for every m, not only m=1. The same first-derivative identity holds
for j_l (DLMF 10.51.2), and can also be verified term by term in (1.2).

The real spherical functions solve

    f''+2f'/r+[1-l(l+1)/r^2]f=0.

Their Wronskian is W(j_l,y_l)=1/r^2 and consequently
W(j_l,h_l)=i/r^2. One direct normalization check is that the ODE gives
W'= -2W/r, while their leading real-axis large-r terms are
j_l=sin(r-l*pi/2)/r+O(r^-2) and
y_l=-cos(r-l*pi/2)/r+O(r^-2), fixing the constant to 1. These leading
terms follow from (1.1) and h_l=j_l+i y_l. In particular real j_l and
y_l cannot vanish simultaneously at any positive r. Hence h_m(a_j)!=0.
This check agrees with DLMF 10.50.1 and does not assume that j_m(a_j)
itself is nonzero.

## 2. Uniform all-l bounds, including every fixed R derivative

Fix a>0 and a real reference separation R_0>a. Choose delta>0 such that
b=R_0-delta>a, and put B=R_0+delta. For complex z with
|z-R_0|<=delta, we have b<=|z|<=B.

From (1.2), for 0<=r<=a,

    |j_l(r)| <= r^l/(2l+1)!!
                  * exp(r^2/[2(2l+3)])
              <= exp(a^2/6) a^l/(2l+1)!!.            (2.1)

For (1.1), the last coefficient A_ll=(2l-1)!!. If 0<=d<=l, cancellation
of factorials gives

    A_{l,l-d}/A_ll
      = (1/d!) product_{t=0}^{d-1} [2(l-t)/(2l-t)]
      <= 1/d!.                                      (2.2)

The empty product equals 1, so this also covers l=d=0. Consequently

    |h_l(z)| <= exp(|Im z|+|z|) (2l-1)!! |z|^(-l-1).

The standard real-interval bound |P_l(mu)|<=1, mu in [-1,1], then yields

    |(2l+1) j_l(r) h_l(z) P_l(mu)|
      <= C_0 (a/b)^l,
    C_0=exp(a^2/6+delta+B)/b.                        (2.3)

The double-factorial ratio has canceled exactly; no l-dependent
constant is hidden in C_0. This is an absolutely summable geometric
majorant, uniform in the stated r,mu,z ranges.

Each term is holomorphic in z on this disk. The Cauchy estimate on its
boundary gives, for every fixed integer p>=0,

    |(2l+1)j_l(r)partial_R^p h_l(R_0)P_l(mu)|
       <= p! delta^(-p) C_0(a/b)^l.                 (2.4)

Equivalently, uniform convergence on a slightly larger disk gives a
locally uniformly convergent holomorphic sum whose derivatives are the
termwise sums. Thus every fixed finite number of R derivatives can be
interchanged with the complete l series. The argument works locally
around every R_0>a. Constants are not claimed uniform as m tends to
infinity or as the separation margin shrinks to zero.

For the radial derivative needed later, fix 0<r_min<=r<=a. The identity
j_l'=l j_l/r-j_{l+1} and (2.1) replace the right side of (2.3) by at
most C(l+1)(a/b)^l. This is again summable. Applying the same complex-z
argument also permits the mixed radial derivative and any fixed finite
number of R derivatives. Angular derivatives are not needed for the
surface-coefficient or radial-derivative assertions.

## 3. The base h_0 addition formula, with its coefficient derived

We prove

    h_0(|x-R e_z|)
       =sum_{l=0}^infinity (2l+1)j_l(r)h_l(R)P_l(mu),
       r=|x|<R, mu=x_z/r.                            (3.1)

First, distributionally,

    (Delta+1)h_0(|x-R e_z|)=4*pi*i delta_{R e_z}.     (3.2)

For normalization, Delta(1/|x|)=-4*pi delta_0 follows by integration
of its normal derivative on a small sphere. The pointwise Helmholtz
equation holds away from zero and exp(i|x|)/|x| has the same 1/|x|
singular coefficient. Multiplication by -i gives (3.2).

Let f_l(r) be the Legendre coefficient of the left side of (3.1),
namely (2l+1)/2 times its integral against P_l on [-1,1]. Projection of
(3.2) onto P_l gives

    (r^2 f_l')'+[r^2-l(l+1)]f_l
        =i(2l+1)delta_R.                            (3.3)

Here the squared L2 norm of P_l on the sphere is 4*pi/(2l+1), and its value at
the north pole is 1. These are exactly the two angular normalization
factors in (3.3). The angular projection can be justified distributionally
by testing with a smooth compactly supported radial factor times P_l.

The kernel is smooth at the target center, so f_l is a constant multiple
of the regular solution j_l for r<R. The large-r outgoing condition
selects a constant multiple of h_l for r>R. Across r=R, (3.3) imposes
continuity and the flux jump

    R^2[f_l'(R+)-f_l'(R-)]=i(2l+1).

These matching conditions also follow directly by integrating (3.3);
a jump in f_l would produce a delta derivative, which is absent. The
projected kernel is locally integrable, and its smooth homogeneous
radial forms on either side have finite limits at the positive radius R.
The Wronskian in Section 1 is nonzero, so the unique matched solution is

    f_l(r)=(2l+1)j_l(min(r,R))h_l(max(r,R)).          (3.4)

Indeed its derivative jump is (2l+1)W(j_l,h_l)(R), giving (3.3) exactly.

For fixed r<R, the right side of (3.1) converges uniformly by (2.3) and
has precisely these Legendre coefficients, by their usual orthogonality
integral 2/(2l+1) on [-1,1]. Completeness of the Legendre polynomials
(equivalently, density of polynomials in continuous functions on this
compact interval) shows equality in L^2, and continuity makes equality
pointwise. The r=0 value follows by continuity from (1.2).

As an independent primary-source normalization check, combine NIST DLMF
10.60.1 and 10.60.2 with u=R, v=r, cos(alpha)=mu and
w=sqrt(R^2+r^2-2Rr mu). Their real-argument condition is r<R. Their
sine formula plus i times their spherical-y sum is exactly
sin(w)/w-i cos(w)/w=h_0(w), confirming (3.1). No extra i, 4*pi,
or source-degree factor is missing.

## 4. Solid harmonic differentiation in the center variable

The Legendre coefficients in the statement follow by expanding Rodrigues'
formula P_m(t)=(2^m m!)^(-1)d^m/dt^m (t^2-1)^m. Define its homogeneous
solid harmonic polynomial

    H_m(y)=|y|^m P_m(y_z/|y|)
           =sum_j c_mj y_z^(m-2j)(y dot y)^j.        (4.1)

This is a polynomial, including at y=0, homogeneous of degree m.
The Legendre ODE shows Delta H_m=0: the polar-coordinate Laplacian
equals |y|^(m-2) times
m(m+1)P_m+[(1-t^2)P_m''-2t P_m'], which vanishes.

We now prove the radial solid-harmonic differential identity rather
than appealing to an unspecified normalization of Hobson's formula.
For any homogeneous harmonic polynomial H of degree m, write
H(y)=C_{i_1...i_m}y_{i_1}...y_{i_m}, with C symmetric. Harmonicity
says every contraction of a pair of indices in C is zero. If f(r) is
smooth for r>0, put F(s)=f(sqrt(s)). In m derivatives of F(y dot y),
the term in which every derivative hits F is

    2^m F^(m)(y dot y)y_{i_1}...y_{i_m}.

Every other term contains a Kronecker delta joining at least two of
these derivative indices: it arises when a derivative hits one of the
existing y factors. After contraction with C all such terms vanish.
Therefore

    H(partial_y) f(|y|)
       =H(y)[(1/r)d/dr]^m f(r),     r=|y|>0.        (4.2)

The cases m=0 and m=1 are included. There is no additional m!, double
factorial or phase factor in (4.2).

Apply this identity to y=c-x and f=h_0, differentiating with respect
to the full three-dimensional center c. By (1.4) and the parity of
the homogeneous polynomial,

    H_m(partial_c)h_0(|x-c|)
      =H_m(c-x)(-1)^m h_m(rho)/rho^m
      =h_m(rho)P_m((x_z-c_z)/rho),   rho=|x-c|.      (4.3)

The (-1)^m from the radial raising operator cancels the (-1)^m from
reversing x-c to c-x. The source polar direction in (4.3) is always
the fixed global +e_z direction.

On the other hand, (4.1) gives the constant-coefficient operator

    H_m(partial_c)=sum_j c_mj
                     partial_{c_z}^{m-2j} Delta_c^j. (4.4)

For c!=x, the kernel solves Delta_c h_0=-h_0. All these derivatives
commute on its smooth region. Apply that equation in (4.4) first,
and only then restrict c=R e_z. The result is

    [H_m(partial_c)h_0(|x-c|)]_{c=R e_z}
       =L_m(partial_R)h_0(|x-R e_z|).               (4.5)

It is essential that (4.5) concerns a center-Helmholtz solution. The
statement H_m(partial_c)=L_m(partial_R) is not an operator equality
on arbitrary functions of c. In particular one must not restrict to
the axis and then simply discard the transverse center derivatives.

## 5. Applying the differential polynomial and projecting

Apply the finite operator L_m(partial_R) to (3.1). The termwise
operation is rigorously allowed by (2.4) for each of its degrees.
Equations (4.3)--(4.5) yield

    h_m(rho)P_m(mu_s)
      =sum_l (2l+1)j_l(r)L_m(partial_R)h_l(R)P_l(mu).

Divide by the nonzero h_m(a_j) to prove (T1). In applying partial_R,
a_j and the source surface amplitude are held fixed. At r=a_i the
strict gap hypothesis gives a_i<R, and also rho>=R-a_i>a_j, so the
entire target sphere is in the physical exterior of the source sphere.

Uniform convergence permits integration against P_l. The orthogonality
normalization gives (T2). Thus multiplication by b_m produces b_m T_lm,
with no extra 2m+1, phase or 4*pi factor. The regular expansion coefficient
before multiplication by j_l(r) is (2l+1)L_m h_l(R)/h_m(a_j); it is
important to distinguish it from the target surface coefficient T_lm.

The radial derivative exchange in Section 2 gives the stated formula
with j_l'(a_i). Neither derivation divides by j_l(a_i), so zeros of
the target regular Bessel function cause no exceptional case.

## 6. Source below the target and the parity factor

Let f_m^- denote the same source surface mode centered at -R e_z,
again with its polar axis along global +e_z. Direct substitution and
P_m(-t)=(-1)^m P_m(t) give

    f_m^- (x)=(-1)^m f_m^+(-x).                     (6.1)

Changing x to -x leaves r fixed and replaces target mu by -mu.
Apply the target Legendre parity P_l(-mu)=(-1)^l P_l(mu) in (T1).
Equation (6.1) yields the factor (-1)^(l+m), proving (T3). Radial
differentiation keeps this parity factor. Reversing one of the local
polar-axis conventions would change the corresponding parity rule;
the stated rule is for the common fixed +e_z convention only.

## 7. Finite Gaussian-rational evaluation and exact low-order checks

Since c_mj already has sign (-1)^j, the coefficients of L_m are
positive rational numbers. In particular,

    L_0=1,                    L_1=D,
    L_2=(3D^2+1)/2,           L_3=(5D^3+3D)/2,
    L_4=(35D^4+30D^2+3)/8.

Write h_l=exp(iR)Q_l(R) using the finite Laurent polynomial in (1.1).
One ordinary derivative acts as

    d/dR[exp(iR)Q]=exp(iR)(iQ+Q').                  (7.1)

Repeated application and the exact rational coefficients of L_m give
a finite Laurent polynomial Q_lm such that

    L_m(partial_R)h_l(R)=exp(iR)Q_lm(R).             (7.2)

All its coefficients are exact pairs of rational real and imaginary
parts. Functions lm_coefficients, hankel_laurent,
differentiate_exp_laurent and translation_numerator in diagnostic.py
implement precisely (1.1) and (7.1)--(7.2) using Fraction objects. No
finite differences or angular quadrature enter these coefficient
constructions. Exponentials, divisions, j_l values and final products
still need controlled evaluation when used in a rigorous certificate.

Two analytic checks of the sign are useful. At x=0, (4.3)--(4.5)
give L_m(D)h_0(R)=(-1)^m h_m(R), agreeing with the fact that the
origin lies at the south pole as seen from the upper source. At m=1,
the left side is h_0'(R)=-h_1(R), consistent with that value. At m=2,
(3h_0''+h_0)/2=3h_1/R-h_0=h_2, using the recurrence. These checks
are consequences of, and consistent with, the all-order proof.

## 8. Precisely what has been established

The proof establishes each exact transfer entry for every pair l,m
and the full regular expansion in l for each fixed source mode m,
including the derivative exchanges needed for target radial traces.
Finite linear combinations of source modes follow by linearity. An
infinite sum over source modes requires its own convergence or operator
norm argument and is not silently interchanged here.

The numerical Gauss comparisons are independent diagnostics for finite
orders and specified geometries; their errors do not enter this proof.
No conclusion is drawn here about full-system inversion, infinite-source
tails, a normal-trace root, or an exact same-far-field obstacle pair.


# Complete accompanying file: root_certificate_library.py

```python
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from dyadic_interval import *
import numpy as np,time,json
from pathlib import Path
ROOT=Path(__file__).parent
def rawI(v):return {"lo":str(v.lo),"hi":str(v.hi),"denominator_power_of_two":1024}
def rawC(v):return {"real":rawI(v.re),"imag":rawI(v.im)}

def point(z):
 w=asC(complex(z));assert w.re.lo==w.re.hi and w.im.lo==w.im.hi
 return (w.re.lo,w.im.lo)

def pdot(row,vec):
 # Point dyadics times complex intervals; raw products are summed exactly before outward division.
 lr=hr=li=hi=0
 for (u,v),w in zip(row,vec):
  if u>=0:urlo=u*w.re.lo;urhi=u*w.re.hi;uilo=u*w.im.lo;uihi=u*w.im.hi
  else:urlo=u*w.re.hi;urhi=u*w.re.lo;uilo=u*w.im.hi;uihi=u*w.im.lo
  if v>=0:vrlo=v*w.re.lo;vrhi=v*w.re.hi;vilo=v*w.im.lo;vihi=v*w.im.hi
  else:vrlo=v*w.re.hi;vrhi=v*w.re.lo;vilo=v*w.im.hi;vihi=v*w.im.lo
  lr+=urlo-vihi;hr+=urhi-vilo;li+=uilo+vrlo;hi+=uihi+vrhi
 return C(I(lr//Q,-((-hr)//Q),raw=True),I(li//Q,-((-hi)//Q),raw=True))

def imatvec(A,v):return [sum((x*y for x,y in zip(row,v)),C()) for row in A]
def pmatvec(A,v):return [pdot(row,v) for row in A]
def posmatvec(E,z):return [-((-sum(a*b for a,b in zip(row,z)))//Q) for row in E]

def enclose_solution(A,f,x0,Rp,E,e,K=24):
 xc=[asC(complex(v)) for v in x0]
 residual=[x-y for x,y in zip(f,imatvec(A,xc))]
 d=[v.abs1up() for v in pmatvec(Rp,residual)]
 z=d.copy();term=d.copy()
 for step in range(1,K):
  term=posmatvec(E,term);z=[x+y for x,y in zip(z,term)]
 ee=I(e,e,raw=True);dd=I(max(d),max(d),raw=True)
 remainder=(ee**K*dd/(1-ee)).hi
 z=[v+remainder for v in z]
 return [v+C(I(-r,r,raw=True),I(-r,r,raw=True)) for v,r in zip(xc,z)],z

def make(R,N):
 T,Td,j,h,rt=translation(R,N);n=N+1;dim=2*n
 assert j[0].lo>I(Fraction(1,24)).hi and all(v.lo>0 for v in j)
 A=[[C(int(i==l)) for l in range(dim)] for i in range(dim)]
 Ad=[[C() for l in range(dim)] for i in range(dim)]
 for i in range(n):
  for l in range(n):
   A[i][l+n]=T[i][l];A[i+n][l]=T[i][l]*((-1)**(i+l))
   Ad[i][l+n]=Td[i][l];Ad[i+n][l]=Td[i][l]*((-1)**(i+l))
 v=[rt[l]*j[l]*i_pow(l) for l in range(n)];ex=expi(R)
 f=[-z for z in v]+[-ex*z for z in v]
 fd=[C() for z in v]+[C(0,-1)*ex*z for z in v]
 D=[C(0,1)/(9*j[l]*h[l]) for l in range(n)]
 return A,Ad,f,fd,D,rt

def exact_tail_sums(N,t,p):
 # Rational infinite sum of polynomial weight using finite differences of (2(N+1+j)+1)^p.
 vals=[(2*(N+1+j)+1)**p for j in range(p+1)]
 s=Fraction(0)
 for k in range(p+1):
  s+=vals[0]*t**k/(1-t)**(k+1)
  vals=[vals[j+1]-vals[j] for j in range(len(vals)-1)]
 return t**(N+1)*s

def scalar_tail_certificate(N,Rmin,M,betanorm):
 a=Fraction(3);b=Fraction(87,20);s=Rmin-a;saux=Rmin-b
 # Certify ||B||<3 by finite exact Hankel-modulus ratios plus the explicit exp bound 3^5.
 def modulus_sq(x,l):
  return sum(Fraction(factorial(2*n)*factorial(l+n),2**(2*n)*factorial(n)**2*factorial(l-n))/x**(2*n+2) for n in range(l+1))
 hs2=sum(Fraction(2*l+1)*modulus_sq(saux,l)/modulus_sq(a,l) for l in range(41))
 hs2+=3**10*(a/saux)**2*exact_tail_sums(40,(a/saux)**2,1)
 assert hs2<9 and saux<5 and s<6
 gamma=1-b*b/(2*(2*N+5));rho=a/b
 assert gamma>0 and 0<a<b<Rmin-a and saux>a
 out=I(3*rho**(N+1)/gamma)
 inp=I(3**6*a/s)*(I(exact_tail_sums(N,(a/s)**2,1))).sqrt()
 E=out+inp
 assert (I(M)*E).hi<Q
 # Plane-wave tail using |j_l(3)|<=3^l/(2l+1)!!. Ratio of squared weighted terms decreases.
 l=N+1;df=mathprod(range(1,2*l+2,2));t0=Fraction((2*l+1)*3**(2*l),df*df)
 ratio=Fraction(9,(2*l+1)*(2*l+3))
 ftail=I(2*t0/(1-ratio)).sqrt()
 db=I(M)/(1-I(M)*E)*(out*I(betanorm)+ftail)
 assert (I(betanorm)+db).hi<3*Q
 kappa2=Fraction(64) # |D_0|=1/sin(3)<8, checked by j_0(3)>1/24.
 for l in range(1,N+1):
  gam=1-Fraction(9,2*(2*l+3));kappa2+=Fraction((2*l+1)**3,9)/gam**2
 kappa=I(kappa2).sqrt()
 qlow=kappa*db
 qhigh=I(exact_tail_sums(N,rho*rho,3)).sqrt()/(3*I(gamma))*10
 err=qlow+qhigh
 print('EXACT_TAIL',{'B_HS_squared_upper_float':float(hs2),'out':str(out),'in':str(inp),'kappa':str(kappa),'beta_error':str(db),'q_low_error':str(qlow),'q_high_error':str(qhigh),'q_error':str(err)},flush=True)
 assert err.hi<I(Fraction(1,10000000)).lo # exact uniform physical |q-q_N| < 1e-7
 tailraw={"B_HS_squared":rawI(I(hs2)),"gamma":str(gamma),"out":rawI(out),"in":rawI(inp),"M_E":rawI(I(M)*E),"beta_error":rawI(db),"kappa":rawI(kappa),"q_low_error":rawI(qlow),"q_high_error":rawI(qhigh),"q_total_error":rawI(err),"asserted_q_error": "1/10000000"}
 (ROOT/"certificate_tail_exact.json").write_text(json.dumps(tailraw,indent=2))
 return Fraction(1,10000000)
def mathprod(it):
 r=1
 for x in it:r*=x
 return r

if __name__=='__main__':
 N=80;g0=Fraction('2.710564338967');m0=Fraction('.7894904058377');eps=Fraction(1,100000)
 assert eps>0 and g0-eps>0 and -1<m0-eps<m0+eps<1
 R0=6+g0;Rbox=I(R0-eps,R0+eps);mubox=I(m0-eps,m0+eps)
 t=time.time();print('START exact interval certificate N=',N,'R=',Rbox,'mu=',mubox,flush=True)
 A,Ad,f,fd,D,rt=make(Rbox,N);print('made interval matrix',time.time()-t,flush=True)
 Ac,Adc,fc,fdc,Dc,rtc=make(I(R0),N);print('made center interval matrix',time.time()-t,flush=True)
 Af=np.array([[v.midcomplex() for v in row] for row in Ac]);ff=np.array([v.midcomplex() for v in fc]);Rf=np.linalg.inv(Af)
 Rp=[[point(z) for z in row] for row in Rf];dim=len(A);cols=list(zip(*A))
 Ec=[]
 for i in range(dim):
  Ec.append([C(int(i==j))-pdot(Rp[i],cols[j]) for j in range(dim)])
  if i%32==0:print('inverse residual row',i,time.time()-t,flush=True)
 E=[[z.abs1up() for z in row] for row in Ec];e=max(sum(row) for row in E)
 ef=I(sum(v*v for row in E for v in row),sum(v*v for row in E for v in row),raw=True)/Q
 ef=ef.sqrt()
 rf=I(sum(u*u+v*v for row in Rp for u,v in row),sum(u*u+v*v for row in Rp for u,v in row),raw=True)/Q
 rf=rf.sqrt()
 print('INVERSE_CERT','E_infty=',e/Q,'E_Frob=',ef,'R_Frob=',rf,flush=True)
 assert e<Q and ef.hi<Q
 M=rf/(1-ef);print('finite inverse bound',M,flush=True)
 assert M.hi<16*Q
 x0=np.linalg.solve(Af,ff)
 beta,z=enclose_solution(A,f,x0,Rp,E,e)
 bnorm=sum((v.abs2() for v in beta),I()).sqrt();print('beta_norm',bnorm,flush=True);assert bnorm.hi<2*Q
 betac,zc=enclose_solution(Ac,fc,x0,Rp,E,e)
 Admid=np.array([[v.midcomplex() for v in row] for row in Adc]);fdmid=np.array([v.midcomplex() for v in fdc]);xp0=np.linalg.solve(Af,fdmid-Admid@x0)
 rhsprime=[x-y for x,y in zip(fd,imatvec(Ad,beta))]
 betap,zp=enclose_solution(A,rhsprime,xp0,Rp,E,e)
 P,DP=legendre(mubox,N);Pc,DPc=legendre(I(m0),N)
 qg=sum((D[l]*rt[l]*P[l]*betap[l] for l in range(N+1)),C())
 qm=sum((D[l]*rt[l]*DP[l]*beta[l] for l in range(N+1)),C())
 qc=sum((Dc[l]*rtc[l]*Pc[l]*betac[l] for l in range(N+1)),C())
 print('FINITE_Q_CENTER',qc,flush=True);print('FINITE_JACOBIAN_g',qg,'mu',qm,flush=True)
 J=np.array([[qg.re.midfloat(),qm.re.midfloat()],[qg.im.midfloat(),qm.im.midfloat()]])
 C0=np.linalg.inv(J);Ci=[[I(Fraction(float(v))) for v in row] for row in C0]
 JI=[[qg.re,qm.re],[qg.im,qm.im]]
 Bj=[[I(int(i==j))-sum((Ci[i][k]*JI[k][j] for k in range(2)),I()) for j in range(2)] for i in range(2)]
 c=max(sum(v.absup() for v in row) for row in Bj)
 print('NEWTON_DERIVATIVE_ROWS',Bj,'row_inf=',c/Q,flush=True)
 assert c<Q
 detC=Ci[0][0]*Ci[1][1]-Ci[0][1]*Ci[1][0]
 assert detC.hi<0 or detC.lo>0
 qerror=scalar_tail_certificate(N,R0-eps,16,2)
 qcvec=[qc.re,qc.im]
 mapping=[]
 for i in range(2):
  center=sum((Ci[i][k]*qcvec[k] for k in range(2)),I())
  rownorm=sum(v.absup() for v in Ci[i])
  deviation=I(center.absup(),center.absup(),raw=True)+I(eps)*I(c,c,raw=True)+I(qerror)*I(rownorm,rownorm,raw=True)
  mapping.append(deviation)
 print('BROUWER_MAPPING_DEVIATION',mapping,'radius=',float(eps),flush=True)
 assert all(v.hi<I(eps).lo for v in mapping)
 core={"N":N,"Q":str(Q),"g0":str(g0),"mu0":str(m0),"halfwidth":str(eps),"R_interval":rawI(Rbox),"mu_interval":rawI(mubox),"inverse_E_infty":rawI(I(e,e,raw=True)),"inverse_E_Frobenius":rawI(ef),"inverse_R_Frobenius":rawI(rf),"finite_inverse_bound":rawI(M),"beta_norm":rawI(bnorm),"q_center":rawC(qc),"q_R":rawC(qg),"q_mu":rawC(qm),"C0":[[rawI(v) for v in row] for row in Ci],"C0_det":rawI(detC),"newton_matrix":[[rawI(v) for v in row] for row in Bj],"newton_row_norm":rawI(I(c,c,raw=True)),"mapping_deviations":[rawI(v) for v in mapping],"passed":True}
 (ROOT/"certificate_core_exact.json").write_text(json.dumps(core,indent=2))
 print('EXACT_DYADIC_CERTIFICATE_PASS',time.time()-t,flush=True)
 print('Exists g in [',g0-eps,',',g0+eps,'] and mu in [',m0-eps,',',m0+eps,'] with physical q(g,mu)=0, conditional on the complete analytic lemmas documented in CERTIFICATE_PROOF.md.',flush=True)




```


# Complete accompanying file: dyadic_interval.py

```python
# Exact dyadic outward interval arithmetic; no floating arithmetic in enclosure operations.
from fractions import Fraction
from math import isqrt,factorial
Q=1<<1024
class I:
 __slots__=('lo','hi')
 def __init__(self,x=0,y=None,raw=False):
  if raw:self.lo=int(x);self.hi=int(y);return
  x=Fraction(x);y=x if y is None else Fraction(y)
  self.lo=(x.numerator*Q)//x.denominator
  self.hi=-((-y.numerator*Q)//y.denominator)
 def __add__(a,b):
  if isinstance(b,C):return NotImplemented
  if not isinstance(b,I):b=I(b)
  return I(a.lo+b.lo,a.hi+b.hi,raw=True)
 __radd__=__add__
 def __neg__(a):return I(-a.hi,-a.lo,raw=True)
 def __sub__(a,b):return a+-asI(b)
 def __rsub__(a,b):return asI(b)+-a
 def __mul__(a,b):
  if isinstance(b,C):return NotImplemented
  b=asI(b);v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
  return I(min(v)//Q,-((-max(v))//Q),raw=True)
 __rmul__=__mul__
 def inv(a):
  assert not a.lo<=0<=a.hi
  return I((Q*Q)//a.hi,-((-Q*Q)//a.lo),raw=True)
 def __truediv__(a,b):
  if isinstance(b,C):return NotImplemented
  return a*asI(b).inv()
 def __rtruediv__(a,b):return asI(b)*a.inv()
 def __pow__(a,n):
  assert n>=0
  v=I(1)
  while n:
   if n&1:v=v*a
   a=a*a;n//=2
  return v
 def sq(a):
  lo=0 if a.lo<=0<=a.hi else min(a.lo*a.lo,a.hi*a.hi)
  hi=max(a.lo*a.lo,a.hi*a.hi)
  return I(lo//Q,-((-hi)//Q),raw=True)
 def sqrt(a):
  assert a.lo>=0
  l=isqrt(a.lo*Q);h=isqrt(a.hi*Q)
  if h*h<a.hi*Q:h+=1
  return I(l,h,raw=True)
 def absup(a):return max(abs(a.lo),abs(a.hi))
 def midfloat(a):return (a.lo+a.hi)/(2*Q)
 def widthfloat(a):return (a.hi-a.lo)/Q
 def __repr__(a):return '[%.17g, %.17g]'%(a.lo/Q,a.hi/Q)
def asI(x):return x if isinstance(x,I) else I(x)
class C:
 __slots__=('re','im')
 def __init__(self,re=0,im=0):self.re=asI(re);self.im=asI(im)
 def __add__(a,b):
  b=asC(b);return C(a.re+b.re,a.im+b.im)
 __radd__=__add__
 def __neg__(a):return C(-a.re,-a.im)
 def __sub__(a,b):return a+-asC(b)
 def __rsub__(a,b):return asC(b)+-a
 def __mul__(a,b):
  b=asC(b);return C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re)
 __rmul__=__mul__
 def inv(a):
  den=a.re.sq()+a.im.sq();return C(a.re/den,-a.im/den)
 def __truediv__(a,b):return a*asC(b).inv()
 def __rtruediv__(a,b):return asC(b)*a.inv()
 def abs1up(a):return a.re.absup()+a.im.absup()
 def abs2(a):return a.re.sq()+a.im.sq()
 def midcomplex(a):return complex(a.re.midfloat(),a.im.midfloat())
 def __repr__(a):return str(a.re)+' + i '+str(a.im)
def asC(z):
 if isinstance(z,C):return z
 if isinstance(z,complex):return C(Fraction(z.real),Fraction(z.imag))
 return C(z)
def i_pow(n):return [C(1),C(0,1),C(-1),C(0,-1)][n%4]
def expi(x):
 # Taylor remainder exp(|x|)|x|^(L+1)/(L+1)!; |x|<=10, exp(10)<3^10.
 assert x.absup()<=10*Q
 mid=(x.lo+x.hi)//2;rad=max(mid-x.lo,x.hi-mid)
 xc=I(mid,mid,raw=True);t=C(1);v=t
 for n in range(1,181):t=t*C(0,xc)/n;v=v+t
 rem=I(Fraction(3**10*10**181,factorial(181)))
 rr=I(-rem.hi-rad,rem.hi+rad,raw=True)
 return v+C(rr,rr)
def hank(x,N):
 ex=expi(x);h=[C(0,-1)*ex/x]
 if N:h.append(-ex*(C(1)+C(0,1)/x)/x)
 for l in range(1,N):h.append((2*l+1)/x*h[l]-h[l-1])
 hp=[h[0]*(C(0,1)-1/x)]
 for l in range(1,N+1):hp.append(h[l-1]-(l+1)/x*h[l])
 return h,hp

def js(x,N):
 assert x.lo==3*Q and x.hi==3*Q and N>=0
 vals=[];lead=I(1)
 for l in range(N+1):
  if l:lead=lead*x/(2*l+1)
  t=I(1);s=t
  for n in range(1,121):t=t*(-x*x)/(2*n*(2*l+2*n+1));s=s+t
  # x=3 only: after 120 terms the alternating remainder <= next positive magnitude.
  nxt=t*(-x*x)/(2*121*(2*l+2*121+1));rr=I(-nxt.absup(),nxt.absup(),raw=True)
  vals.append(lead*(s+rr))
 return vals

def legendre(mu,N):
 assert -Q<=mu.lo<=mu.hi<=Q and N>=0
 p=[I(1)];d=[I(0)]
 if N:p.append(mu);d.append(I(1))
 for l in range(1,N):
  pp=((2*l+1)*mu*p[l]-l*p[l-1])/(l+1)
  dd=((2*l+1)*(p[l]+mu*d[l])-l*d[l-1])/(l+1)
  # valid for real mu in [-1,1], via standard Legendre bounds
  p.append(I(max(pp.lo,-Q),min(pp.hi,Q),raw=True))
  bd=(l+1)*(l+2)//2*Q
  d.append(I(max(dd.lo,-bd),min(dd.hi,bd),raw=True))
 return p,d

def translation(R,N):
 a=I(3);fac=[factorial(t) for t in range(4*N+2)];h,hp=hank(R,2*N);ha,_=hank(a,N);j=js(a,N)
 rt=[I(2*n+1).sqrt() for n in range(N+1)]
 T=[];Td=[]
 for n in range(N+1):
  row=[];drow=[]
  for l in range(N+1):
   v=C();vd=C()
   for p in range(abs(n-l),n+l+1,2):
    s=(n+l+p)//2
    w=Fraction(fac[s]**2*fac[2*s-2*l]*fac[2*s-2*n]*fac[2*s-2*p],fac[s-l]**2*fac[s-n]**2*fac[s-p]**2*fac[2*s+1])
    ww=i_pow(p)*I((2*p+1)*w)
    v=v+ww*h[p];vd=vd+ww*hp[p]
   lead=rt[n]*rt[l]*j[n]/ha[l]*i_pow(n-l)*((-1)**(n+l))
   row.append(lead*v);drow.append(lead*vd)
  T.append(row);Td.append(drow)
 return T,Td,j,ha,rt




```


# Complete accompanying file: derivative_budget.py

```python
from root_certificate_library import *

def poly_tail(N,t,fun,degree):
 vals=[fun(N+1+j) for j in range(degree+1)];s=Fraction(0)
 for k in range(degree+1):
  s+=vals[0]*t**k/(1-t)**(k+1)
  vals=[vals[j+1]-vals[j] for j in range(len(vals)-1)]
 return t**(N+1)*s

def w1(l):return Fraction(l*(l+1),2)
def w2(l):return Fraction((l-1)*l*(l+1)*(l+2),8)

def derivative_budgets(N=80):
 a=Fraction(3);b=Fraction(87,20);g0=Fraction('2.710564338967');eps=Fraction(1,100000)
 Rmin=6+g0-eps;s=Rmin-a;rho=a/b;gam=1-b*b/(2*(2*N+5))
 assert gam>0
 out=I(3*rho**(N+1)/gam)
 inp=I(3**6*a/s)*I(exact_tail_sums(N,(a/s)**2,1)).sqrt()
 E=out+inp;assert (16*E).hi<Q
 l=N+1;df=mathprod(range(1,2*l+2,2));v0=Fraction((2*l+1)*3**(2*l),df*df)
 ratio=Fraction(9,(2*l+1)*(2*l+3));ftail=I(2*v0/(1-ratio)).sqrt()
 db=16/(1-16*E)*(2*out+ftail)
 result={}
 for name,w,p in [('mu',w1,7),('mumu',w2,11)]:
  kap2=Fraction(0)
  for l in range(1,N+1):
   gamma=1-Fraction(9,2*(2*l+3));kap2+=Fraction((2*l+1)**3,9)*w(l)**2/gamma**2
  kap=I(kap2).sqrt()
  low=kap*db
  high=I(poly_tail(N,rho*rho,lambda l:(2*l+1)**3*w(l)**2,p)).sqrt()*10/(3*I(gam))
  total=low+high
  print('DERIVATIVE_BUDGET',name,'low',low,'high',high,'total',total,flush=True)
  result[name]={'kappa':rawI(kap),'low':rawI(low),'high':rawI(high),'total':rawI(total)}
 return result

if __name__=='__main__':
 data=derivative_budgets()
 (ROOT/'derivative_budget_exact.json').write_text(json.dumps(data,indent=2))

```


# Complete accompanying file: phase_certificate.py

```python
from derivative_budget import *

def second_legendre(mu,N):
 p,dp=legendre(mu,N);dd=[I(0)]
 if N:dd.append(I(0))
 for l in range(1,N):
  z=((2*l+1)*(2*dp[l]+mu*dd[l])-l*dd[l-1])/(l+1)
  bd=I(w2(l+1))
  dd.append(I(max(z.lo,-bd.hi),min(z.hi,bd.hi),raw=True))
 return p,dp,dd

if __name__=='__main__':
 N=80;g0=Fraction('2.710564338967');m0=Fraction('.7894904058377');eps=Fraction(1,100000)
 assert eps>0 and g0-eps>0 and -1<m0-eps<m0+eps<1
 R0=6+g0;Rbox=I(R0-eps,R0+eps);mubox=I(m0-eps,m0+eps)
 tstart=time.time();print('START PHYSICAL PHASE CERTIFICATE',N,Rbox,mubox,flush=True)
 A,Ad,f,fd,D,rt=make(Rbox,N);print('made interval matrix',time.time()-tstart,flush=True)
 Ac,Adc,fc,fdc,Dc,rtc=make(I(R0),N);print('made center interval matrix',time.time()-tstart,flush=True)
 Af=np.array([[v.midcomplex() for v in row] for row in Ac]);ff=np.array([v.midcomplex() for v in fc]);Rf=np.linalg.inv(Af)
 Rp=[[point(z) for z in row] for row in Rf];dim=len(A);cols=list(zip(*A));Ec=[]
 for i in range(dim):
  Ec.append([C(int(i==j))-pdot(Rp[i],cols[j]) for j in range(dim)])
  if i%32==0:print('inverse residual row',i,time.time()-tstart,flush=True)
 E=[[z.abs1up() for z in row] for row in Ec];e=max(sum(row) for row in E)
 esum=sum(v*v for row in E for v in row);ef=(I(esum,esum,raw=True)/Q).sqrt()
 rsum=sum(u*u+v*v for row in Rp for u,v in row);rf=(I(rsum,rsum,raw=True)/Q).sqrt()
 assert e<Q and ef.hi<Q
 M=rf/(1-ef);assert M.hi<16*Q
 x0=np.linalg.solve(Af,ff);beta,z=enclose_solution(A,f,x0,Rp,E,e)
 bnorm=sum((v.abs2() for v in beta),I()).sqrt();assert bnorm.hi<2*Q
 print('INVERSE_AND_BETA',M,bnorm,flush=True)
 # Recheck the analytic B_HS<3, positive denominators, and whole-system scalar bridge.
 scalar_tail_certificate(N,R0-eps,16,2)
 budgets=derivative_budgets(N)
 def fromraw(v):return I(int(v['lo']),int(v['hi']),raw=True)
 e1=Fraction(1,10000);e2=Fraction(1,10)
 assert fromraw(budgets['mu']['total']).hi<I(e1).lo
 assert fromraw(budgets['mumu']['total']).hi<I(e2).lo
 p,dp,ddp=second_legendre(mubox,N)
 q1N=sum((D[l]*rt[l]*dp[l]*beta[l] for l in range(N+1)),C())
 q2N=sum((D[l]*rt[l]*ddp[l]*beta[l] for l in range(N+1)),C())
 q1=q1N+C(I(-e1,e1),I(-e1,e1))
 q2=q2N+C(I(-e2,e2),I(-e2,e2))
 phase=q2.im*q1.re-q2.re*q1.im
 norm2=q1.abs2();assert norm2.lo>0
 ratio=phase/norm2
 print('FINITE_Q_MU',q1N,flush=True);print('FINITE_Q_MUMU',q2N,flush=True)
 print('PHYSICAL_Q_MU',q1,flush=True);print('PHYSICAL_Q_MUMU',q2,flush=True)
 print('PHYSICAL_Q_MU_NORM_SQUARED',norm2,flush=True)
 print('PHYSICAL_IM_Q2_CONJ_Q1',phase,flush=True)
 print('PHYSICAL_IM_Q2_OVER_Q1',ratio,flush=True)
 assert q1.im.hi<-2*Q
 assert phase.lo>0 and ratio.lo>0
 data={'N':N,'Q':str(Q),'g0':str(g0),'mu0':str(m0),'halfwidth':str(eps),'R_box':rawI(Rbox),'mu_box':rawI(mubox),'inverse_bound':rawI(M),'inverse_residual_infty':rawI(I(e,e,raw=True)),'inverse_residual_Frobenius':rawI(ef),'beta_norm':rawI(bnorm),'derivative_budgets':budgets,'inflation_mu':str(e1),'inflation_mumu':str(e2),'q_mu_finite':rawC(q1N),'q_mumu_finite':rawC(q2N),'q_mu_physical':rawC(q1),'q_mumu_physical':rawC(q2),'q_mu_norm_squared':rawI(norm2),'phase':rawI(phase),'imag_ratio':rawI(ratio),'passed':True}
 (ROOT/'phase_certificate_exact.json').write_text(json.dumps(data,indent=2))
 print('EXACT_DYADIC_PHASE_CERTIFICATE_PASS',time.time()-tstart,flush=True)
 print('Uniform over the full real parameter box: q_mu != 0 and Im(q_mumu/q_mu)>0. Applying the separately proved smooth spherical second-wall theorem at any true q=0 in this box excludes all nearby exterior zeros except the original wall. No global uniqueness assertion.',flush=True)

```


# Complete accompanying file: check_phase_exact.py

```python
from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).parent
c=json.loads((p/'phase_certificate_exact.json').read_text())
def lo(v):return F(int(v['lo']),1<<v['denominator_power_of_two'])
def hi(v):return F(int(v['hi']),1<<v['denominator_power_of_two'])
assert c['N']==80 and c['passed'] is True and int(c['Q'])==1<<1024
assert hi(c['inverse_bound'])<16 and hi(c['beta_norm'])<2
assert hi(c['inverse_residual_infty'])<1 and hi(c['inverse_residual_Frobenius'])<1
assert hi(c['derivative_budgets']['mu']['total'])<F(1,10000)
assert hi(c['derivative_budgets']['mumu']['total'])<F(1,10)
assert hi(c['q_mu_physical']['imag'])<-2
assert 9<lo(c['q_mu_norm_squared']) and hi(c['q_mu_norm_squared'])<10
assert 23<lo(c['phase']) and hi(c['phase'])<25
assert F(5,2)<lo(c['imag_ratio']) and hi(c['imag_ratio'])<F(27,10)
print('EXACT_PHASE_JSON_ASSERTIONS_PASS')
print('All comparisons use Fraction(raw_integer, 2**1024); no decimal-display inference.')
print('Uniform rational corollaries: 9<|q_mu|^2<10; 23<Im(q_mumu*conj(q_mu))<25; 5/2<Im(q_mumu/q_mu)<27/10.')

```


# Complete accompanying file: phase_certificate_output.txt

```text
START PHYSICAL PHASE CERTIFICATE 80 [8.7105543389670004, 8.7105743389669996] [0.78948040583769996, 0.78950040583769998]
made interval matrix 13.01804494857788
made center interval matrix 25.464208364486694
inverse residual row 0 25.71021342277527
inverse residual row 32 28.796324968338013
inverse residual row 64 31.759053468704224
inverse residual row 96 34.73458647727966
inverse residual row 128 37.76577353477478
inverse residual row 160 40.72990965843201
INVERSE_AND_BETA [12.860095332286152, 12.860095332286152] [1.1283579726697219, 1.1290886711068606]
EXACT_TAIL {'B_HS_squared_upper_float': 7.843692777237117, 'out': '[2.70369945510577e-13, 2.70369945510577e-13]', 'in': '[1.3070306741789746e-19, 1.3070306741789746e-19]', 'kappa': '[3210.41939699246, 3210.41939699246]', 'beta_error': '[8.6518382563758922e-12, 8.6518382563758922e-12]', 'q_low_error': '[2.7776029357910588e-08, 2.7776029357910588e-08]', 'q_high_error': '[8.7811974816420331e-10, 8.7811974816420331e-10]', 'q_error': '[2.8654149106074791e-08, 2.8654149106074791e-08]'}
DERIVATIVE_BUDGET mu low [6.4065115359040196e-05, 6.4065115359040196e-05] high [2.9888055788857349e-06, 2.9888055788857349e-06] total [6.7053920937925932e-05, 6.7053920937925932e-05]
DERIVATIVE_BUDGET mumu low [0.085618924963901014, 0.085618924963901014] high [0.0050976664271851924, 0.0050976664271851924] total [0.090716591391086204, 0.090716591391086204]
FINITE_Q_MU [1.1642836275200374, 1.1767896513359863] + i [-2.7875674586232528, -2.7751259378404236]
FINITE_Q_MUMU [9.4776019241448548, 9.5650460724885669] + i [-2.3706971902555161, -2.2835050067517955]
PHYSICAL_Q_MU [1.1641836275200375, 1.1768896513359863] + i [-2.787667458623253, -2.7750259378404234]
PHYSICAL_Q_MUMU [9.3776019241448552, 9.6650460724885665] + i [-2.4706971902555162, -2.1835050067517954]
PHYSICAL_Q_MU_NORM_SQUARED [9.0560924742728357, 9.1561591112887655]
PHYSICAL_IM_Q2_CONJ_Q1 [23.115350619447621, 24.400933642902388]
PHYSICAL_IM_Q2_OVER_Q1 [2.5245684722700328, 2.6944218725926468]
EXACT_DYADIC_PHASE_CERTIFICATE_PASS 41.99034833908081
Uniform over the full real parameter box: q_mu != 0 and Im(q_mumu/q_mu)>0. Applying the separately proved smooth spherical second-wall theorem at any true q=0 in this box excludes all nearby exterior zeros except the original wall. No global uniqueness assertion.

```


# Complete accompanying file: phase_certificate_exact.json

```text
{
  "N": 80,
  "Q": "179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137216",
  "g0": "2710564338967/1000000000000",
  "mu0": "7894904058377/10000000000000",
  "halfwidth": "1/100000",
  "R_box": {
    "lo": "1565890373600613412420976654212749515569835072611862690749388691151587309961481556182711328179400685063427154907790926415494794121432483534437921434879408913565889153102385282781814351808847041692163314909269024359174379224442291763651735285241750194674757543795098473701329198398606360806602829119559833039057",
    "hi": "1565893968986883137052792112823131093619302308565820575362534159753210464614997666201973982348947133214147577310068523843361947297227859822770371291828021703048376708460253780091519877853239066614045703970928066059289755987455938612909364763503961011219500810805312165427293997343525130400928925826686425523541",
    "denominator_power_of_two": 1024
  },
  "mu_box": {
    "lo": "141924350568274832114623652829756047457570359996782797993640797809542040762493264124168914239697508565986788984419308373087037414204230194300222103806719733347468043488315804708466430249149074250057791351376513537771288912702472770961773075255279068930803988903962740792402280937749379435290978921991623966986",
    "hi": "141927945954544556746439111440137625507037595950740682606786266411165195416009374143431568409243956716707211386696905800954190589999606482632671960755332522829955598846184302018171956293541099171940180413035555237886665675716119620219402553517489885475547255914176432518367079882668149029617075629118216451470",
    "denominator_power_of_two": 1024
  },
  "inverse_bound": {
    "lo": "2311850509252572939647809907993478029055582929441363014042971181101412502951092987424885311541401932930138929523853947630004740978453564465540211232476135646545325555009133286429282269001769286091362372583337658793990341567246492238998594906693821513827964311219013603840457722072835645841397262666271081471069",
    "hi": "2311850509252572939647809907993478029055582929441363014042971181101412502951092987424885311541401932930138929523853947630004740978453564465540211232476135646545325555009133286429282269001769286091362372583337658793990341567246492238998594906693821513827964311219013603840457722072835645841397262666271081487268",
    "denominator_power_of_two": 1024
  },
  "inverse_residual_infty": {
    "lo": "124484179520908737025205685866059569758100912731600678463450954048801839758132492646134152359392408254087935927424608041609225684167509028397208073937104566215956883892863828717899103222085876832419304320365968204573708057530363278992350432737580310395805920542136004401007476341225093030038640840063555921",
    "hi": "124484179520908737025205685866059569758100912731600678463450954048801839758132492646134152359392408254087935927424608041609225684167509028397208073937104566215956883892863828717899103222085876832419304320365968204573708057530363278992350432737580310395805920542136004401007476341225093030038640840063555921",
    "denominator_power_of_two": 1024
  },
  "inverse_residual_Frobenius": {
    "lo": "71510310849961708950427578786581546577162139826508943066188582843965739292383585520277699579134091238389252107428989823741396716796675445625195489371513201968790859216046671322112255430761585061389978141066929992874729729713513386561593944114021204252263467339937980447599065617814411603415064742827000896",
    "hi": "71510310849961708950427578786581546577162139826508943066188582843965739292383585520277699579134091238389252107428989823741396716796675445625195489371513201968790859216046671322112255430761585061389978141066929992874729729713513386561593944114021204252263467339937980447599065617814411603415064742827002154",
    "denominator_power_of_two": 1024
  },
  "beta_norm": {
    "lo": "202844138113551984301109059466666712507453170399178069574765692823923536165676604871070059695031265389202862844889332712779299260916312080433187903396845277533002678574278613683086272161193433876787048739504243830642723796950279187905431319124916033322339259708478811017765315538706880595433815844003367379171",
    "hi": "202975495269961851516158792402720539589201531040920306429137150043979930104579283612956347546800519174111739088850511613756427192575337139064117471079959096078288770686243132428794377946838994917953596325825647049966281537455325129768379389643360321818443873372346672349876063301426956671900554817774434564436",
    "denominator_power_of_two": 1024
  },
  "derivative_budgets": {
    "mu": {
      "kappa": {
        "lo": "1331155468379634223811823361683834047570028050371575555106310765970692895843572970817844306589077212613049033406690972647318638415801815232597922207463881187071641913538676673214235447053752309845963002747955113025976416345677239246652521448924382163134884865804529306871281004501223896768829423914740876776086088747",
        "hi": "1331155468379634223811823361683834047570028050371575555106310765970692895843572970817844306589077212613049033406690972647318638415801815232597922207463881187071641913538676673214235447053752309845963002747955113025976416345677239246652521448924382163134884865804529306871281004501223896768829423914740876776086088748",
        "denominator_power_of_two": 1024
      },
      "low": {
        "lo": "11516941806510887959460441715859230246532504217806094420503251328764888347526343272138552873089114496850588337220986350497259782808033888214886222608436204554174011654713069439112691084836020878497449944823472011207183801549591166413161637517425525301218272542430765427028407067450884674212201597123527854",
        "hi": "11516941806510887959460441715859230246532504217806094420503251328764888347526343272138552873089114496850588337220986350497259782808033888214886222608436204554174011654713069439112691084836021936392155616400541601511736487402548978335700807712235012459140688621763752545613195370239619464791537303096076007",
        "denominator_power_of_two": 1024
      },
      "high": {
        "lo": "537295527060107575785702240838161681508691563494250572514070608538158056579309413837844029735360373523557388077551192710585469913130486184358825828092351444736279996108159358086107373325219462046638929592241010365298874023065364083143620163164190237654247132410590822384413243230648139675217729362693027",
        "hi": "537295527060107575785702240838161681508691563494250572514070608538158056579309413837844029735360373523557388077551192710585469913130486184358825828092351444736279996108159358086107373325219462046638929592241010365298874023065364083143620163164190237654247132410590822384413243230648139675217729364784834",
        "denominator_power_of_two": 1024
      },
      "total": {
        "lo": "12054237333570995535246143956697391928041195781300344993017321937303046404105652685976396902824474870374145725298537543207845252721164374399245048436528555998910291650821228797198798458161240340544088874415713021572482675572656530496305257680589715538872519674841356249412820310681532813887419326486220881",
        "hi": "12054237333570995535246143956697391928041195781300344993017321937303046404105652685976396902824474870374145725298537543207845252721164374399245048436528555998910291650821228797198798458161241398438794545992782611877035361425614342418844427875399202696794935754174343367997608613470267604466755032460860841",
        "denominator_power_of_two": 1024
      }
    },
    "mumu": {
      "kappa": {
        "lo": "1779004057414841843721948091305664924458759917973182321825885950571623567158867563432718381700629192454379346845182196313698837758310199299437934017824616782037535331435184860835297766770677549781731118176559285842510182749437819968638531711358560346349348370816151725980616567554372421701489692783484776821094351469826",
        "hi": "1779004057414841843721948091305664924458759917973182321825885950571623567158867563432718381700629192454379346845182196313698837758310199299437934017824616782037535331435184860835297766770677549781731118176559285842510182749437819968638531711358560346349348370816151725980616567554372421701489692783484776821094351469827",
        "denominator_power_of_two": 1024
      },
      "low": {
        "lo": "15391655362189661929856548037481411666829883885911884706711832747140208667811521596652513565189532698883150703404424683380448077614844573979003700915544883378745379931732401524103633803801371712852388774660797682784266865366859883344394094751689642255391593735581897834845376456665072957038223405856451318002",
        "hi": "15391655362189661929856548037481411666829883885911884706711832747140208667811521596652513565189532698883150703404424683380448077614844573979003700915544883378745379931732401524103633803801373126660932113556054044246055311531449230227723768182705923187454169301641095756163419565653616010569636480928101028751",
        "denominator_power_of_two": 1024
      },
      "high": {
        "lo": "916403993996893033855170516445088314475035808930800960806834714782593175339914269914305985090758138431097454537569761193437603233508844705642434809264041833974617906134409606179824365781362819184563349168698296776146643524863929176132668720153039271119344128325612181905541342119866364112921767723581529299",
        "hi": "916403993996893033855170516445088314475035808930800960806834714782593175339914269914305985090758138431097454537569761193437603233508844705642434809264041833974617906134409606179824365781362819184563349168698296776146643524863929176132668720153039271119344128325612181905541342119866364112921767723581530531",
        "denominator_power_of_two": 1024
      },
      "total": {
        "lo": "16308059356186554963711718553926499981304919694842685667518667461922801843151435866566819550280290837314248157941994444573885680848353418684646135724808925212719997837866811130283458169582734532036952123829495979560413508891723812520526763471842681526510937863907510016750917798784939321151145173580032847301",
        "hi": "16308059356186554963711718553926499981304919694842685667518667461922801843151435866566819550280290837314248157941994444573885680848353418684646135724808925212719997837866811130283458169582735945845495462724752341022201955056313159403856436902858962458573513429966707938068960907773482374682558248651682559282",
        "denominator_power_of_two": 1024
      }
    }
  },
  "inflation_mu": "1/10000",
  "inflation_mumu": "1/10",
  "q_mu_finite": {
    "real": {
      "lo": "209302468422536525103112468999822497420511002941572793384127065062612263257406325749425865792629578838472624594062338680425220782031758856130244924636166454847334930173115844938206521907477488610238593288588362501808951483130428296450040838730073505574322070053641460767921140610282843975637798644127267073904",
      "hi": "211550667738372115361694974129617261222100837547324694932513788631455395851178003175514499995578070987156486159015911149154445958911033903840384905590526368328782246240990932739080736338375529565165851739924993706108791115276413971489067540110737923571012215568300573010882314621034935591480259678622902065998",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-501119088333261484476347865162900302748541740589071987834439884817991764681116807325004727395108968872125436976085547495917674114261518120278381417708950404162736673189216859975251463104603577427131167099402609522610177803410258809437705580114010102769192188321534004892364073141998485793120972332564378312554",
      "hi": "-498882484683407534661218937679125265985209690141509873750727996437313204363916699608047889374779426283142139946864214999353644086238978176259185431283097572651209405990475503955324587779683349036338647646619408848179899824298687843246002661605297375235415360472441022905973548915829212059181574292847027169132",
      "denominator_power_of_two": 1024
    }
  },
  "q_mumu_finite": {
    "real": {
      "lo": "1703781991399308141591270563310426128839600203546594014551627499973269539056369089469125391452360703933336873383872099141210321676953425108310109133995809473239007500204206725015262773941254498264841295440579298584009718175914896870915025065397591751297055184657148823328742783525043050218845554305506455764518",
      "hi": "1719501765915445525653716887378874702553377610161335998265705831508569246865156753511292494137811210962154658300753408348909053118237867011668555715436759163170118547237853391387296021275986698357180539979369996110161430878948320301698531914044607619792651729818617041805642346963976603787495582623069423612769",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-426178606375972298839056696409051329824034396025479633463142975529980271238484368111877919250750991344472041423315392243054314029020133920902227880465334905105080808574586111842039359650260697165308385896245621370897791766866573146422023904503159288536609753356978691720282451995178918308923462594330520884971",
      "hi": "-410504127406142902792854128284782186122143528721984142800982459986539210748100663203952845736305378220272690012576457422887119514681673240964595089306615281504163712000665215351873452058562609736404479880838605843427637245605307717074933123168821687616993084016760522337659669522391645038681203517746679428268",
      "denominator_power_of_two": 1024
    }
  },
  "q_mu_physical": {
    "real": {
      "lo": "209284491491187901944035175947914607173174823171783370318399722054496489989825775653112594944897338084870512582674351541089454903054877414467995639893102507434897153383773358389678891685517364000826647980293154001232067668062194050161893447419019422850605735002573002138097145885688996004007315108494304651490",
      "hi": "211568644669720738520772267181525151469437017317114117998241131639571169118758553271827770843310311740758598170403898288490211837887915345502634190333590315741220023030333419287608366560335654174577797048220202206685674930344648217777214931421792006294728550619369031640706309345628783563110743214255864488412",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-501137065264610107635425158214808192995877920358861410900167227826107537948697357421317998242841209625727548987473534635253439993238399561940630702452014351575174449978559346523779093326563702036543112407697818023187061618478493055725852971425064185492908523372602463522188067866592333764751455868197340734968",
      "hi": "-498864507752058911502141644627217375737873510371720450685000653429197431096336149511734618527047185529540027935476227860017878207262096734596936146540033625238771629201133017406796957557723224426926702338324200347603016009230453596957855270294243292511699025421372564276149554191235364087551090757214064746718",
      "denominator_power_of_two": 1024
    }
  },
  "q_mumu_physical": {
    "real": {
      "lo": "1685805060050684982513977511402535881503420433757170948824284491857496271475818993155854543720119950331224861995884959805444442700071983446060824390931862060801230710861720176487632551981129888852895987145370798007125903107680650582767633754343509027580720133588690193504748058931195078588362018672544033350796",
      "hi": "1737478697264068684731009939286764949889557379950759063993048839624342514445706849824563341870051964564266669688740547684674932095119308673917840458500706575607895336580339939914926243236111307769125848274578496687045245947182566589845923225098690343508986780887075671629637071557824575417979118256031846026491",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-444155537724595457916349748316941577160214165814902699190485983645753538819034464425148766982991744946584052811302531578820193005901575583151512623529282317542857597917072660369669581610385306577253694191454121947781606835100819434569415215557242012252944804425437321544277176589026889939406998227292943298693",
      "hi": "-392527196057519743715561076376891938785963758932561077073639451870765943167550566890681998004064624618160678624589318087121240537800231578715310346242667869066386922658178666824243230098438000324459171585630105266543822177371061428927541812114738963900658032948301892513664944928543673408197667884784257014546",
      "denominator_power_of_two": 1024
    }
  },
  "q_mu_norm_squared": {
    "lo": "1628007526967856062894052405380168076510892909563964470804528023093157847799849520647654919687324697492580989737314621686400834377547498329458973005098000247493309760413293661035850873138091824863285876843329093676110536436745558061813038358192271024854480794925761714091732182061528153986510885344586572346063",
    "hi": "1645996437607085797167246168168781751556423490775618655213780794668071744551360465397158475895800812238741423762954010148296927661084763941540325706115420868870109224723251389243051345606174123196456270810424962365567893215280782519805073367036211415266259810804409715930718259760804264042811236583917894604608",
    "denominator_power_of_two": 1024
  },
  "phase": {
    "lo": "4155430711851636829070038636035581535206188770346356179750236359390143301273627634553454959704267058515744294368482485841809352784743986489205189967102573745461008668711863238689198104681257256223527082959881592324688194797907414546620288878277584164657148977551454307685836607852384074292927127025269785985864",
    "hi": "4386539089407654465020158818917201609875542253967641024477054633138833740443530234630044819194746037493436142628785772061879863523655654725802032837500443185815317152161296768430546460839377946893394612746881952704620435867272557543954780249591009187948810804171946472880049374938870063873075847487173203058455",
    "denominator_power_of_two": 1024
  },
  "imag_ratio": {
    "lo": "453839941108968277568183854668414982446539344979241354682181896036008735303271075846375587158710415380586389177972494259087583910884345465726819701106303260275744175480620306749374994877952660560559556178389962081569729690056683594909488347526283296412842833429254387583386659839096335334203935199617418305198",
    "hi": "484374370278266654993383197861915474345307334636849079299377433425076993539431947185969116022184950303437815148010724359772524006955016502873185283725951466201534739500151400314226520747390436996876922123016714240264144352844028125868117206832434173030138192135551253594558663300480550318180530348345195438695",
    "denominator_power_of_two": 1024
  },
  "passed": true
}
```


# Complete accompanying file: check_exported_assertions.py

```python
from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).parent
c=json.loads((p/'certificate_core_exact.json').read_text())
t=json.loads((p/'certificate_tail_exact.json').read_text())
def lo(x):return F(int(x['lo']),1<<x['denominator_power_of_two'])
def hi(x):return F(int(x['hi']),1<<x['denominator_power_of_two'])
assert int(c['Q'])==1<<1024
assert c['N']==80 and c['passed'] is True
assert hi(c['inverse_E_infty'])<1 and hi(c['inverse_E_Frobenius'])<1
assert hi(c['finite_inverse_bound'])<16
assert hi(c['beta_norm'])<2
assert hi(t['B_HS_squared'])<9
assert 0<F(t['gamma'])
assert hi(t['M_E'])<1
assert hi(t['q_total_error'])<F(1,10_000_000)
assert hi(c['newton_row_norm'])<1
assert hi(c['C0_det'])<0 or lo(c['C0_det'])>0
assert all(hi(v)<F(c['halfwidth']) for v in c['mapping_deviations'])
print('EXACT_JSON_ASSERTIONS_PASS: all comparisons used Fraction(raw_integer, 2**1024), no decimal-display inference.')

```


# Complete accompanying file: certificate_output.txt

```text
START exact interval certificate N= 80 R= [8.7105543389670004, 8.7105743389669996] mu= [0.78948040583769996, 0.78950040583769998]
made interval matrix 12.894245624542236
made center interval matrix 25.323257446289062
inverse residual row 0 25.56737208366394
inverse residual row 32 28.64431118965149
inverse residual row 64 31.606443881988525
inverse residual row 96 34.58604669570923
inverse residual row 128 37.611692905426025
inverse residual row 160 40.52470111846924
INVERSE_CERT E_infty= 0.0006924662341242289 E_Frob= [0.00039778930821493422, 0.00039778930821493422] R_Frob= [12.854979723860344, 12.854979723860344]
finite inverse bound [12.860095332286152, 12.860095332286152]
beta_norm [1.1283579726697219, 1.1290886711068606]
FINITE_Q_CENTER [-1.4157021622966223e-13, -1.4122482475247058e-13] + i [-8.5762244397843524e-14, -8.541685292065186e-14]
FINITE_JACOBIAN_g [0.035942598454366301, 0.048534475462881872] + i [0.43328991829048397, 0.44588098682737137] mu [1.1642836275200374, 1.1767896513359863] + i [-2.7875674586232528, -2.7751259378404236]
NEWTON_DERIVATIVE_ROWS [[[-0.039365704343823957, 0.039365704343824012], [-0.039038316376496733, 0.039038316376493583]], [[-0.0047996342644728591, 0.0047996342644728608], [-0.0047647811478888826, 0.0047647811478886267]]] row_inf= 0.07840402072032075
EXACT_TAIL {'B_HS_squared_upper_float': 7.843692777237117, 'out': '[2.70369945510577e-13, 2.70369945510577e-13]', 'in': '[1.3070306741789746e-19, 1.3070306741789746e-19]', 'kappa': '[3210.41939699246, 3210.41939699246]', 'beta_error': '[8.6518382563758922e-12, 8.6518382563758922e-12]', 'q_low_error': '[2.7776029357910588e-08, 2.7776029357910588e-08]', 'q_high_error': '[8.7811974816420331e-10, 8.7811974816420331e-10]', 'q_error': '[2.8654149106074791e-08, 2.8654149106074791e-08]'}
BROUWER_MAPPING_DEVIATION [[1.4093084209195265e-06, 1.4093084209195265e-06], [8.602745464693536e-07, 8.602745464693536e-07]] radius= 1e-05
EXACT_DYADIC_CERTIFICATE_PASS 44.25652027130127
Exists g in [ 2710554338967/1000000000000 , 2710574338967/1000000000000 ] and mu in [ 7894804058377/10000000000000 , 7895004058377/10000000000000 ] with physical q(g,mu)=0, conditional on the complete analytic lemmas documented in CERTIFICATE_PROOF.md.

```


# Complete accompanying file: certificate_core_exact.json

```text
{
  "N": 80,
  "Q": "179769313486231590772930519078902473361797697894230657273430081157732675805500963132708477322407536021120113879871393357658789768814416622492847430639474124377767893424865485276302219601246094119453082952085005768838150682342462881473913110540827237163350510684586298239947245938479716304835356329624224137216",
  "g0": "2710564338967/1000000000000",
  "mu0": "7894904058377/10000000000000",
  "halfwidth": "1/100000",
  "R_interval": {
    "lo": "1565890373600613412420976654212749515569835072611862690749388691151587309961481556182711328179400685063427154907790926415494794121432483534437921434879408913565889153102385282781814351808847041692163314909269024359174379224442291763651735285241750194674757543795098473701329198398606360806602829119559833039057",
    "hi": "1565893968986883137052792112823131093619302308565820575362534159753210464614997666201973982348947133214147577310068523843361947297227859822770371291828021703048376708460253780091519877853239066614045703970928066059289755987455938612909364763503961011219500810805312165427293997343525130400928925826686425523541",
    "denominator_power_of_two": 1024
  },
  "mu_interval": {
    "lo": "141924350568274832114623652829756047457570359996782797993640797809542040762493264124168914239697508565986788984419308373087037414204230194300222103806719733347468043488315804708466430249149074250057791351376513537771288912702472770961773075255279068930803988903962740792402280937749379435290978921991623966986",
    "hi": "141927945954544556746439111440137625507037595950740682606786266411165195416009374143431568409243956716707211386696905800954190589999606482632671960755332522829955598846184302018171956293541099171940180413035555237886665675716119620219402553517489885475547255914176432518367079882668149029617075629118216451470",
    "denominator_power_of_two": 1024
  },
  "inverse_E_infty": {
    "lo": "124484179520908737025205685866059569758100912731600678463450954048801839758132492646134152359392408254087935927424608041609225684167509028397208073937104566215956883892863828717899103222085876832419304320365968204573708057530363278992350432737580310395805920542136004401007476341225093030038640840063555921",
    "hi": "124484179520908737025205685866059569758100912731600678463450954048801839758132492646134152359392408254087935927424608041609225684167509028397208073937104566215956883892863828717899103222085876832419304320365968204573708057530363278992350432737580310395805920542136004401007476341225093030038640840063555921",
    "denominator_power_of_two": 1024
  },
  "inverse_E_Frobenius": {
    "lo": "71510310849961708950427578786581546577162139826508943066188582843965739292383585520277699579134091238389252107428989823741396716796675445625195489371513201968790859216046671322112255430761585061389978141066929992874729729713513386561593944114021204252263467339937980447599065617814411603415064742827000896",
    "hi": "71510310849961708950427578786581546577162139826508943066188582843965739292383585520277699579134091238389252107428989823741396716796675445625195489371513201968790859216046671322112255430761585061389978141066929992874729729713513386561593944114021204252263467339937980447599065617814411603415064742827002154",
    "denominator_power_of_two": 1024
  },
  "inverse_R_Frobenius": {
    "lo": "2310930879837801015278115468297929985627334246935040580196438171707447216063153949012623387097665883249526224874948210780452736999827212050382247788308853855577466776082680296333227254563558722142858618450122497156725858125742911195085436915243766501775087705925816576451167446311927219316756682914553975641212",
    "hi": "2310930879837801015278115468297929985627334246935040580196438171707447216063153949012623387097665883249526224874948210780452736999827212050382247788308853855577466776082680296333227254563558722142858618450122497156725858125742911195085436915243766501775087705925816576451167446311927219316756682914553975641213",
    "denominator_power_of_two": 1024
  },
  "finite_inverse_bound": {
    "lo": "2311850509252572939647809907993478029055582929441363014042971181101412502951092987424885311541401932930138929523853947630004740978453564465540211232476135646545325555009133286429282269001769286091362372583337658793990341567246492238998594906693821513827964311219013603840457722072835645841397262666271081471069",
    "hi": "2311850509252572939647809907993478029055582929441363014042971181101412502951092987424885311541401932930138929523853947630004740978453564465540211232476135646545325555009133286429282269001769286091362372583337658793990341567246492238998594906693821513827964311219013603840457722072835645841397262666271081487268",
    "denominator_power_of_two": 1024
  },
  "beta_norm": {
    "lo": "202844138113551984301109059466666712507453170399178069574765692823923536165676604871070059695031265389202862844889332712779299260916312080433187903396845277533002678574278613683086272161193433876787048739504243830642723796950279187905431319124916033322339259708478811017765315538706880595433815844003367379171",
    "hi": "202975495269961851516158792402720539589201531040920306429137150043979930104579283612956347546800519174111739088850511613756427192575337139064117471079959096078288770686243132428794377946838994917953596325825647049966281537455325129768379389643360321818443873372346672349876063301426956671900554817774434564436",
    "denominator_power_of_two": 1024
  },
  "q_center": {
    "real": {
      "lo": "-25449980581703740599815210839350750962284545013132786052377059302263151380068116889616008008494902007455756715592391567417220904557378014402288092972968475473112379807168489948091421534559937395272500102921543174412610526300340946851175812499660272999535082249158589678097671365593643504533889851",
      "hi": "-25387889792965000337397864740496543510018879307186210915650936538751628038328041106268518352462160090974755857673213515685906215000827014196257873213015507462754495377338436593240954523728830500493231857361423971970203095795361083554307277668701671371746653232441666902217621582067959081197132226",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-15417419798438740622230947857150785197298068032625074443031935440849710495769235785185029381689636015161890967642810215914911761994528848741379509695974219327237494070106236509557020963414188586774442136774394170104869082327022942288122721032008447079648779160724069591250410304389144752654520763",
      "hi": "-15355329009700000359813601758296577745032402326678499306305812677338187154029160001837539725656894098680890109723632164183597072437995460849204434720950906531648434314101413350270236493773019556525714855888863172219810375319428515254667488522942485358013855565321078843194170379859511499495028797",
      "denominator_power_of_two": 1024
    }
  },
  "q_R": {
    "real": {
      "lo": "6461376249052718643574767340284185976325798924382392422921488528144641072212374923255495300694883067523966096427047783126984690027662942934798263376648832518843073344135152997038864402133166015211908652629266009998134202632672024162782094960023425893718828916373322035836788691957610802962136667791308380643",
      "hi": "8725009334376626017014858928780806905978568177715933642256341968426013630348567902435746405755464079093434337764589670224522267220871897790083643031642047750154889438608299634866189489347758295007981598277853397830635109053547384203003977467161065864069960661030651390984838634322223585961668156347568926304",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "77892231151585684060859076887460618123002388334941470643024424719009971259655548999009122708793908715013154050294445794135067087952772308396951955694736213759866801835187514586732668533842906178473241538336298248420013458152050833702730405424265767523546483034723475380317510806619684802840226565536249989870",
      "hi": "80155718898520019177520987239732218086441330521203960812782183886351186386969368660242680474036243649652656399523777345127824395238816332694705167331403266241916643575360221158130997384010422362475116116806822073438766130992278403735060139416818767907234069273151215055912926080660188237311955607501860811845",
      "denominator_power_of_two": 1024
    }
  },
  "q_mu": {
    "real": {
      "lo": "209302468422536525103112468999822497420511002941572793384127065062612263257406325749425865792629578838472624594062338680425220782031758856130244924636166454847334930173115844938206521907477488610238593288588362501808951483130428296450040838730073505574322070053641460767921140610282843975637798644127267073904",
      "hi": "211550667738372115361694974129617261222100837547324694932513788631455395851178003175514499995578070987156486159015911149154445958911033903840384905590526368328782246240990932739080736338375529565165851739924993706108791115276413971489067540110737923571012215568300573010882314621034935591480259678622902065998",
      "denominator_power_of_two": 1024
    },
    "imag": {
      "lo": "-501119088333261484476347865162900302748541740589071987834439884817991764681116807325004727395108968872125436976085547495917674114261518120278381417708950404162736673189216859975251463104603577427131167099402609522610177803410258809437705580114010102769192188321534004892364073141998485793120972332564378312554",
      "hi": "-498882484683407534661218937679125265985209690141509873750727996437313204363916699608047889374779426283142139946864214999353644086238978176259185431283097572651209405990475503955324587779683349036338647646619408848179899824298687843246002661605297375235415360472441022905973548915829212059181574292847027169132",
      "denominator_power_of_two": 1024
    }
  },
  "C0": [
    [
      {
        "lo": "791101814012482753220666366903153990829933391613584688279678731202343508993715800813363426203787504933924368729172452909946326605066917298088753505024813816162931622672026671885411395447399872831776113947040140768795332761055009079920512672277466761089741045731940721983068572953681710898070932487665564516352",
        "hi": "791101814012482753220666366903153990829933391613584688279678731202343508993715800813363426203787504933924368729172452909946326605066917298088753505024813816162931622672026671885411395447399872831776113947040140768795332761055009079920512672277466761089741045731940721983068572953681710898070932487665564516352",
        "denominator_power_of_two": 1024
      },
      {
        "lo": "332937155734041419960817460270466901657350542510750504203951234247332193314517321980837834838207115736491033562546041824698209153245624327230863228085081479124522199821761112480743289239594898670244831318643688510420994728406013094516399529408146069351723966837023201881776189203408346994813874429274842202112",
        "hi": "332937155734041419960817460270466901657350542510750504203951234247332193314517321980837834838207115736491033562546041824698209153245624327230863228085081479124522199821761112480743289239594898670244831318643688510420994728406013094516399529408146069351723966837023201881776189203408346994813874429274842202112",
        "denominator_power_of_two": 1024
      }
    ],
    [
      {
        "lo": "125031823308450651923775836982200830871138724045767712507707822580552788892445139246760505269311200985925218468421564710841825518915558131067744715663174695221422053594751058762140085381617171026319816551050059649109358637115104119304832254257995880034878183113749112360486555437602746318064132503991526359040",
        "hi": "125031823308450651923775836982200830871138724045767712507707822580552788892445139246760505269311200985925218468421564710841825518915558131067744715663174695221422053594751058762140085381617171026319816551050059649109358637115104119304832254257995880034878183113749112360486555437602746318064132503991526359040",
        "denominator_power_of_two": 1024
      },
      {
        "lo": "-12013958285187326487607314157848706938254947904094882933336864928845249355356443170877532581083102274383774204253253488165169422518882379260555652357868390240330954461159506080104442560284877939203854800260680105482226145506502072490352011157469477848500035995792316587675331934932745633035785087186594955264",
        "hi": "-12013958285187326487607314157848706938254947904094882933336864928845249355356443170877532581083102274383774204253253488165169422518882379260555652357868390240330954461159506080104442560284877939203854800260680105482226145506502072490352011157469477848500035995792316587675331934932745633035785087186594955264",
        "denominator_power_of_two": 1024
      }
    ]
  ],
  "C0_det": {
    "lo": "-284431212590434354379135012316544084769771266515045409311209852229444658014084385498646740437587280027801154590279587465124386244605351737342773736005453515164157833232953832999544333864334625383427630088931720725180337794873398932910974458680533861069231340978056797107899089782793070509644133598656083263488",
    "hi": "-284431212590434354379135012316544084769771266515045409311209852229444658014084385498646740437587280027801154590279587465124386244605351737342773736005453515164157833232953832999544333864334625383427630088931720725180337794873398932910974458680533861069231340978056797107899089782793070509644133598656083263488",
    "denominator_power_of_two": 1024
  },
  "newton_matrix": [
    [
      {
        "lo": "-7076745644791197262410514131897533391537643323612976923749151689766436000878158788374171775809644431186091175705279280676772497796662645079447961972737001066210265298037490009777482720225899833658780536215593053511121642528157984523250057364877945965840926196011487088658734878646323406914635650665829496435",
        "hi": "7076745644791207463916707784400625071262891813293382522015873118263379722716940449156944003863134270791231297199856013164592247767334048490697783852714981782564082740702465455426666515641719364003907853076640894349948554712083197843268090751914340811055393576665601049479174020001985660134496809641677841425",
        "denominator_power_of_two": 1024
      },
      {
        "lo": "-7017891334661130039008621245473398388714706560959021302131590802987269305539428490121005154188674289142027859500062499345231565734941446322823926366894121712969225530743302328734813816934247106560247612741989947128725082831113378568783120825393507152837042718976636674524511698883221878444612826982880200207",
        "hi": "7017891334660563911718779245311748095766552249496903476446646279677667833010309200413513733669130044933956965020167423375260563773806638344657637774027790998475009892983031167965127322944956451624738522209009236949581812338140279683382741645300156962579810512607231323152842810370454057123858219125546167932",
        "denominator_power_of_two": 1024
      }
    ],
    [
      {
        "lo": "-862826956709280048367893551440667125240525628941503505613090011563758976193550122626931473490462432075582539957102668522188502207964656834248454417657102564585058498493483558423292458216521051223848847850766198307478824332973067905214247997568461579149206613997284087416731317695105915461491642609868366918",
        "hi": "862826956709280369443050716304171761784240275831177102589126393279517264779519991455496932291608841592055002887480447784731554655136431298314626141354076024012255221462010107216715342269897109627800941513855149038013900553852445377929320347790017353891176974718045383553797947188782298249215111586568575573",
        "denominator_power_of_two": 1024
      },
      {
        "lo": "-856561435868122919091796269857973477259445483974005206446376479606952607981022562801593381287596379618899159553549477328665219969216822385546865633833210840854191244538543536633676262691681567456684452061577477595146548978796056997917423416184957449592759802171732903086140673307154389210456714118129652740",
        "hi": "856561435868077009253273253880510468828603348956108428445831824732968773642945684018803590179340924004491245444250761324309311250839382629659190208620748874853764847936343637006679175303717362552354574370354279865100802242834546067957813226606799604444536528976328630015177735048981906588565559017066871714",
        "denominator_power_of_two": 1024
      }
    ]
  ],
  "newton_row_norm": {
    "lo": "14094636979452337502925329029874023459977598374252403824147463921250649028256368939277949158051808559933259156699918512509823813502275494813521710219609103495533308271445767784161480332575966470564155465818630841478673637543196576412051211577307847963892436295642237724003685718885207538579109636624558041632",
    "hi": "14094636979452337502925329029874023459977598374252403824147463921250649028256368939277949158051808559933259156699918512509823813502275494813521710219609103495533308271445767784161480332575966470564155465818630841478673637543196576412051211577307847963892436295642237724003685718885207538579109636624558041632",
    "denominator_power_of_two": 1024
  },
  "mapping_deviations": [
    {
      "lo": "253350407319068380958366856896446328405873309720385682396958484559116157387880573744191824892393116591168612433947294277606632910321364582352798149053231605443815618320837671926119317058613563819500781686083784276890578429348795797742104429499012760772665738389752912063963456212350064672703576985981053",
      "hi": "253350407319068380958366856896446328405873309720385682396958484559116157387880573744191824892393116591168612433947294277606632910321364582352798149053231605443815618320837671926119317058613563819500781686083784276890578429348795797742104429499012760772665738389752912063963456212350064672703576985981061",
      "denominator_power_of_two": 1024
    },
    {
      "lo": "154650964628474926395979599241613746636751190016178189051454476397666185095948777486237394344347350875328007496159349810215269115936158220940053970031128247353415985894185434888567031359161104362709969130619795590389949644151642976710119962780902687838798770305020836080214527305576799874802134537348248",
      "hi": "154650964628474926395979599241613746636751190016178189051454476397666185095948777486237394344347350875328007496159349810215269115936158220940053970031128247353415985894185434888567031359161104362709969130619795590389949644151642976710119962780902687838798770305020836080214527305576799874802134537348251",
      "denominator_power_of_two": 1024
    }
  ],
  "passed": true
}
```


# Complete accompanying file: certificate_tail_exact.json

```text
{
  "B_HS_squared": {
    "lo": "1410055265760829803009850363849049752637738039895323983166615029394060145025873679268353503512842118472457392262733648940395847328899121947813962487723790981703645391987904444703420858265676150577621603590064237472849072604594461046749716767053742625055789579197010572086065513146491984655079863032677250982004",
    "hi": "1410055265760829803009850363849049752637738039895323983166615029394060145025873679268353503512842118472457392262733648940395847328899121947813962487723790981703645391987904444703420858265676150577621603590064237472849072604594461046749716767053742625055789579197010572086065513146491984655079863032677250982005",
    "denominator_power_of_two": 1024
  },
  "gamma": "41477/44000",
  "out": {
    "lo": "48604219491746273025282293375353438107656748802490815184342937414263456267376260491786527879090285278320420761640767564709240190029892317980986774314450810028234305757216465842488259153009553753301019970893385434795270973480684739970049800692641481486262318353383138652448130734430771738378298792",
    "hi": "48604219491746273025282293375353438107656748802490815184342937414263456267376260491786527879090285278320420761640767564709240190029892317980986774314450810028234305757216465842488259153009553753301019970893385434795270973480684739970049800692641481486262318353383138652448130734430771738378298793",
    "denominator_power_of_two": 1024
  },
  "in": {
    "lo": "23496400700260068875621528227292739757298616412163806601465501944108717899932048710262691700523630632570446310509887994516077472371547811336421453456349603989017059978720039184579474050481046811818123129867608802692744669627073466763603930628362491568750944160774281762126540489849847777324",
    "hi": "23496400700260068875621528227292739757298616412163806601465501944108717899932048710262691700523630632570446310509887994516077472371547811336421453456349603989017059978720039184579474050481046811818123129867608802692744669627073466763603930628362491568750944160774282323207141555113629693164",
    "denominator_power_of_two": 1024
  },
  "M_E": {
    "lo": "777667887810351572565618703950106646406344097617715637570392622076246406017506566781363810268511772831216853313393249193555755297717835032460769771774468262045412716388423113000439099719737667749565308624264244838465178659605669872696265028745153757580062193669236790827678285775540185411617217856",
    "hi": "777667887810351572565618703950106646406344097617715637570392622076246406017506566781363810268511772831216853313393249193555755297717835032460769771774468262045412716388423113000439099719737667749565308624264244838465178659605669872696265028745153757580062193669236790827687263065157229632127871312",
    "denominator_power_of_two": 1024
  },
  "beta_error": {
    "lo": "1555335023742608993591546022699855909761165420861183522306173449846388071005047304184034555548341944787858297620653461211349915915946102860493552342618176636521502466959422603475887486947282617336020518135642288180836941525546211891861159735437747793057072367517641554081808869652717819769828977888",
    "hi": "1555335023742608993591546022699855909761165420861183522306173449846388071005047304184034555548341944787858297620653461211349915915946102860493552342618176636521502466959422603475887486947282760202131574865774621392859610631681797280629194512931351461114053760261962971481633768749647371867683155719",
    "denominator_power_of_two": 1024
  },
  "kappa": {
    "lo": "577134891000216138741643848377634579202058709037510870842674261819017495198325125842845542098422135286552286358982921935377320506856378685941698420954503790846983339866868527728644609301618549409819203560974785943666086552075746238246002622763365062915547282546254326605108717938020162141205570332875159506732426",
    "hi": "577134891000216138741643848377634579202058709037510870842674261819017495198325125842845542098422135286552286358982921935377320506856378685941698420954503790846983339866868527728644609301618549409819203560974785943666086552075746238246002622763365062915547282546254326605108717938020162141205570332875159506732427",
    "denominator_power_of_two": 1024
  },
  "q_low_error": {
    "lo": "4993277729045000290802393648335432460493198567649158347320270337002490589666532914728078539523488112709694845159441580132385613827419906377954194755300264926828370688524775204345200275603970841782546329096718931535916434504595438434737472614386658612415657473824827558906504320448715510125132360391750",
    "hi": "4993277729045000290802393648335432460493198567649158347320270337002490589666532914728078539523488112709694845159441580132385613827419906377954194755300264926828370688524775204345200275603971300442680438502098980295522550270397888529325395211772066216592161923077061147719511708789885954227256321403623",
    "denominator_power_of_two": 1024
  },
  "q_high_error": {
    "lo": "157858984286181409336685389049269297147197017581658351104871107059543557078361951969633036547705517974941495362157901952973930116278878986529283247103460918125878975344849173615264687287552619643190299251181012511073149590236047472139123205261315057064757271979197663941192686767469780470599918836040",
    "hi": "157858984286181409336685389049269297147197017581658351104871107059543557078361951969633036547705517974941495362157901952973930116278878986529283247103460918125878975344849173615264687287552619643190299251181012511073149590236047472139123205261315057064757271979197663941192686767469780470607038580910",
    "denominator_power_of_two": 1024
  },
  "q_total_error": {
    "lo": "5151136713331181700139079037384701757640395585230816698425141444062034146744894866697711576071193630684636340521599482085359543943698785364483478002403725844954249663869624377960464962891523461425736628347899944046989584094831485906876595819647973669480414745804025222847697007216185290595732279227790",
    "hi": "5151136713331181700139079037384701757640395585230816698425141444062034146744894866697711576071193630684636340521599482085359543943698785364483478002403725844954249663869624377960464962891523920085870737753279992806595699860633936001464518417033381273656919195056258811660704395557355734697863359984533",
    "denominator_power_of_two": 1024
  },
  "asserted_q_error": "1/10000000"
}
```


# Fresh complete verification boundary

Independently verify the entire exact physical phase statement and its application to every genuine critical circle in the parameter box, using the COMPLETE supplied dependency proofs and code rather than a historical PASS. The new core assertions are uniform over all real (g,mu) in the exact box: 9<|q_mu|^2<10, 23<Im(q_mumu conjugate(q_mu))<25, and 5/2<Im(q_mumu/q_mu)<27/10. Reproduce phase_certificate.py and its exact-JSON checker in a NEW verifier-owned directory with the existing installed Python/NumPy only; the script writes JSON beside its library, so do not run inside frozen author directories. Audit derivative_budget.py completely: separate retained functional norms, Legendre first and second derivative bounds and recurrences, complete polynomial geometric tails of degrees7 and11, uniform differentiated series, whole physical resolvent and normal-trace interpretation. A small undifferentiated q error does not bound derivatives. Check actual raw endpoint inequalities, not displayed floats. root_certificate_library.py is the complete original root certificate renamed without byte changes; its main can also be executed in the new directory to reproduce the physical root if needed. The complete physical-root, translation and smooth second-wall arguments are supplied, and the final application must justify geometry, real pole coordinates, axisymmetry, one-sided smoothness, all-nearby-zero exclusion and scaling to already fixed k,d with coefficient-one incidence. The auxiliary annular example is not a physical counterpair. The later unequal/two/three-ball floating searches are not part of these claims. No global uniqueness or pair of distinct equal-farfield obstacles is claimed; preserve the exact original endpoint as OPEN. Keep all failures/repairs and scopes; do not weaken a statement to obtain PASS. Configured fresh roles gpt-6-astra/ultra, effective backend UNVERIFIED.


Use AGENTS.md to verify the above proof for the statement.