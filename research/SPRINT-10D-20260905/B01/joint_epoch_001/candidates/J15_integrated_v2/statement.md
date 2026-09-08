# Exact moving-state obstruction at critical analytic propagation width

This is a scoped theorem, not the original terminal uniqueness or counterexample statement. Every scalar input gauge below is a continuous real-linear functional ell on the real input Hilbert space, imposed by ell(h)=0. No assertion is made for arbitrary nonlinear scalar constraints.

At wavenumber one use the outgoing spherical Hankel functions

    h_l(r)=(-i)^(l+1) exp(ir)/r sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2r)]^m,

with j_l=Re h_l and y_l=Im h_l on positive real radii. Let psi_l=sqrt(2l+1)P_l(mu), orthonormal for normalized spherical area with mu=hat x dot d, and Y=P_3. For real s,sigma define the real or complex sequence space H^s_sigma by squared norm sum_l (1+l)^(2s)exp(2sigma l)|f_l|^2. Let

    P=(-15+sqrt(160pi^2-375))/4,
    a=-pi+sqrt(pi^2+P), b=a+2pi,
    f_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    U_0=f_0+i v f_3Y,             v in R, v!=0,
    q_0=-i h_0(a)j_0+v h_3(a)j_3Y.

Then 0<a<1, b>6, f_0 and f_3 vanish on both spheres. The incident part of U_0 is the regular field q_0 and its remainder is outgoing. There is epsilon>0 such that for |delta|<epsilon, setting

    A_delta=a+delta, B_delta=b+delta,
    e_delta=[cos a-sin a cot(a+delta)]/a,
    U_delta=U_0+e_delta h_0,
    C_delta=sin a/[a sin(a+delta)],
    c_(a,delta)=-C_delta/A_delta, c_(b,delta)=-C_delta/B_delta,
    r_a=A_delta, r_b=B_delta,
    Q_(j,delta)=u_(j,delta)+w_(j,delta)Y,
    u_(j,delta)=e_delta y_0'(r_j)/c_(j,delta),
    w_(j,delta)=v f_3'(r_j)/c_(j,delta),
    g_(j,delta)=c_(j,delta)(1+iQ_(j,delta)),
    rho_delta=A_delta/B_delta, eta_delta=log(B_delta/A_delta),
    p_(l,delta)=h_l(B_delta)/h_l(A_delta),

has the following properties.

1. U_delta is an actual Helmholtz field on r>0 with exactly unchanged auxiliary regular incidence q_0 and an outgoing remainder. Its two real-root spheres near a,b are exactly r=A_delta,B_delta. They are positive, strictly nested and bound admissible analytic balls. The imaginary residuals on them need not vanish. The moving width eta_delta is strictly decreasing. Every outgoing transfer P_delta=diag(p_(l,delta)) is an isomorphism H^s_sigma -> H^s_(sigma+eta_delta) on complex sequences, with upper and lower bounds by positive constant multiples of rho_delta.

2. Locate the two real roots of a nearby field on fixed finite complex radial and angular neighborhoods and evaluate its imaginary component there. These roots exist as actual analytic field maps. On real polynomial inputs h, take the actual outgoing variation with trace -g_(a,delta)h on r=A_delta and zero incident derivative. Its inner phase derivative vanishes and its outer phase derivative is

    L_delta h=-Im P_delta(g_(a,delta)h)
                         +Q_(b,delta) Re P_delta(g_(a,delta)h).

Its matrix has bandwidth at most six, entries bounded by a constant times rho_delta^n in column n, and

    (L_delta)_(n+3,n)/rho_delta^(n+1)
       -> K_delta=(5/16)c_(a,delta)[w_(b,delta)-w_(a,delta)rho_delta^3]!=0.

The bounds and nonzero limiting coefficient can be made uniform on a smaller compact delta interval.

3. For any real s,t,sigma,tau and lambda=tau-sigma, L_delta:H^s_sigma -> H^t_tau is compact if lambda<eta_delta, has no bounded extension from its polynomial restriction if lambda>eta_delta, and is bounded if lambda=eta_delta and s=t. In the compact case there is no bounded left inverse even after imposing any fixed finite number of continuous real-linear scalar input gauges; adjoining finite target-space control columns cannot give a bounded right inverse onto the infinite-dimensional target. In the unbounded case the restriction to the common kernel of any fixed finite number of continuous real-linear scalar gauges is still unbounded. These strict-inequality conclusions survive fixed finite Sobolev losses and bounded invertible linear coordinate changes of the specified norms. No inverse at the moving critical threshold is asserted.

4. At the frozen seed gain eta_0, delta>0 gives unboundedness and delta<0 gives compactness. No fixed gain lambda supplies both boundedness and a bounded left-inverse estimate with fixed finite gauges at every state of a two-sided interval about zero. For Pi_N the projection to degrees 0,...,N, the frozen diagonal corrector R_N=P_0^(-1)Pi_N has relative defect exactly |1-p_(N,delta)/p_(N,0)| on a normalized degree-N output vector. At fixed delta>0 it tends to infinity with N, and at fixed delta<0 it tends to one. A constant C on a fixed small delta interval satisfies

    sup_(0<=l<=N)|p_(l,delta)/p_(l,0)-1|
          <=C|delta|(N+1) exp[C|delta|(N+1)].

These defect statements are about actual outgoing trace transfer on polynomial data, not a claim that those data are the actual nonlinear residual of a proposed iteration.

5. Pullback by y=kx gives the identical conclusions at the originally fixed k>0,d, with candidate radii A_delta/k,B_delta/k, unchanged logarithmic widths, incidence q_0(kx), and the outgoing Sommerfeld condition at k. These candidate balls have smooth boundaries and connected exteriors. The theorem tests a fixed critical-width continuation implementation. It does not assert that U_delta satisfies both sound-soft boundary conditions, exclude geometry-dependent nonlinear inversion, or establish either original pure-plane alternative A or B.


# Additional exact statements in the integrated bundle

Use all exact definitions and hypotheses of the preceding moving-width statement. The following claims are additional to J14, with their complete supporting proofs in this same request.

1. For fixed real s,sigma and real small delta, let X=H^s_sigma, Y_delta=H^s_(sigma+eta_delta) and (J_delta y)_l=exp(eta_delta l)y_l. Then J_delta:Y_delta->X is an isometry. J_delta P_delta and its inverse extend to uniformly bounded holomorphic operator families on a common complex delta disk. J_delta L_delta is real analytic in bounded-operator norm on the real X, with a holomorphic complexification. No inverse of L_delta is asserted. Concentric outgoing transfers telescope exactly, P_(r2,r3)P_(r1,r2)=P_(r1,r3). The analogous physical transfer identity on three nested smooth admissible surfaces holds wherever the outgoing Dirichlet solutions exist, by exterior uniqueness; it is not a nonspherical inverse estimate. Positive input analytic width gives actual analytic traces; arbitrary real-width conclusions are sequence-space statements.

2. At the original fixed k,d let p(x)=exp(ik x dot d), coefficient one. Let D_-,D_+ be admissible with closure(D_-) contained in D_+, positive boundary separation, Gamma_+=partial D_+, and U=U_(D_-,p) the actual physical inner solution. Define R=U|Gamma_+. For a differentiable family with real purely normal velocities h_-nu_-,h_+nu_+, assume the fields are differentiable on fixed compact exterior subsets, the Eulerian derivative V is outgoing and solves Helmholtz, and material inner-boundary traces obey the classical differentiable chain rule with boundary traces for V and grad U. With g_j=partial_(nu_j)U and P_(-,+) the actual outgoing inner-to-outer Dirichlet trace transfer,

       DR[h_-,h_+]=-P_(-,+)(g_-h_-)+g_+h_+.

   If the actual full trace R is zero, the two strictly nested distinct obstacles have exactly identical full complex pure-plane far fields. No such zero is constructed. This is a sufficient nested construction, not an equivalence for all possible collisions.

3. In fixed phase coordinates tilde U=exp(-i theta)U=A+iB, suppose A=0 on the specified Gamma_+ and c_+=partial_(nu_+)A is nowhere zero. Then sufficiently small C^1 field perturbations on a compact tubular neighborhood have unique nearby real-zero graphs. For the conditional inner variation in item 2 their outer velocity and remaining phase derivative are

       h_+=Re[P_(-,+)(tilde g_-h_-)]/c_+,
       L_ph h_-=-Im[P_(-,+)(tilde g_-h_-)]
                +(partial_(nu_+)B/c_+)Re[P_(-,+)(tilde g_-h_-)].

   The phase is a coordinate convention; physical incidence stays p. Such a real-zero surface has not been supplied for the concrete pure ball pair below. For a C^1 map F:X->Y on an open subset of real Banach spaces, v=TF(x), and a segment x-sv remaining in that domain,

       F(x-v)=(I-DF(x)T)F(x)
                  +integral_0^1[DF(x-sv)-DF(x)](-v) ds.

   This is a Taylor identity, not a high-mode-tail estimate or a claim of convergence in moving analytic spaces.

4. In dimensionless variables y=kx, let V be an actual smooth full-exterior Helmholtz field for r>=R>0 and phi_lm a real spherical harmonic basis orthonormal for normalized area. If f_lm,g_lm are its Dirichlet and radial Neumann coefficients at R, then

       Lambda_(R,lm)(V)=i R^2[h_l(R)g_lm-h_l'(R)f_lm]

   is its regular j_l coefficient in the unique radial decomposition a_lm j_l+b_lm h_l. For every V with V-exp(ir mu) outgoing, Lambda_(R,lm)(V)=i^l phi_lm(d) for all l,m. In the zonal degree-one component psi_1=sqrt(3)mu this equals i sqrt(3), while it equals zero for any constant complex multiple of the auxiliary seed U_0. Thus E=V-U_0 satisfies

       (||E(R,.)||_2^2+||partial_r E(R,.)||_2^2)^(1/2)
       >= c_R=sqrt(3)/(R^2 sqrt(|h_1(R)|^2+|h_1'(R)|^2))>0.

   The statement includes arbitrary infinite or distributed outgoing fields and all other angular modes. For measurable sphere subsets C_n of normalized area alpha_n->0, let epsilon_n be the combined Cauchy L2 error off C_n and M_n an essential upper bound for its combined pointwise magnitude on C_n. Then M_n sqrt(alpha_n)>=sqrt(max(c_R^2-epsilon_n^2,0)). In particular vanishing complement error requires unbounded seam amplitude. This is an obstruction to approximating this fixed auxiliary full collar, not every possible pure-plane construction.

5. At the saved radii a,b, the actual inner-ball pure-plane total field is

       U_a(r,mu)=sum_l i^l sqrt(2l+1)
                   [j_l(r)-j_l(a)h_l(r)/h_l(a)]psi_l(mu).

   Its inner radial derivative coefficients are -i i^l sqrt(2l+1)/(a^2 h_l(a)); its actual outer trace obeys

       |(U_a(b,.))_1|=sqrt(3)(b-a)/(b^2 sqrt(1+a^2))>0.

   With g_a=partial_r U_a(a,.), g_b=partial_r U_a(b,.), P=P_(a,b), there is no pair of polynomials h_a(mu),h_b(mu), even with complex coefficients, for which

       U_a(b,mu)-P(g_a h_a)(mu)+g_b(mu)h_b(mu)=0

   for every real mu in [-1,1]. This is an all-degree exclusion only of finite polynomial corrections in the full actual Newton equation. It is neither a uniform lower bound as the polynomial degree grows nor an exclusion of general smooth or analytic corrections.

6. The tempting extension of the preceding ray-growth proof to all real-entire h_b is invalid. The explicit real-entire even function

       H(z)=-(2/sqrt(pi))integral_0^1 exp(s^2 z^2)ds

   has 1+T H(-iT)=erfc(T) and

       0<exp(bT)[1+T H(-iT)]
         <=exp(bT-T^2)/(sqrt(pi)T),             T>0.

   Thus reality and entirety alone do not force an exponential-b lower bound for the incoming factor exp(ibz)(1+iz h_b(z)) on z=-iT. H is an admissible smooth real infinitesimal radial graph direction; it is not asserted to solve the full Newton equation.

Every dimensionless physical identity maps back by y=kx and radii divided by k, with normal derivatives multiplied by k and the same coefficient-one incident plane. Pure-field gap norms are stated in pulled-back dimensionless Cauchy coordinates. All listed results are scoped or explicitly conditional. No exact nonzero nonlinear correction, no pure equal-data obstacle pair, no simultaneous compact approximate-purity sequence, no universal uniqueness theorem, and neither original terminal alternative A nor B is asserted. The finite floating projection probe is not a proof premise. The complete proofs, not generation-side path references or prior acceptance, are provided for every new claim.


# Additional exact physical nonlinear range test

Retain the exact radii a,b, eta=log(b/a), normalized zonal Legendre spaces H^s_sigma, actual outgoing extension E_a and physical coefficient-one pure inner-ball field U_a from the complete integrated proof. Fix any real s and sigma>0. Choose sigma<beta<sigma+eta and set

    z0=cosh(beta), H(mu)=1/(z0-mu),
    r_epsilon(mu)=b+epsilon H(mu),                 epsilon>0.

Let D_- be the ball of radius a, and D_+(epsilon) the bounded domain inside the radial graph r=r_epsilon(omega dot d). For every positive epsilon these are strictly nested distinct admissible real-analytic obstacles; for epsilon tending to zero their outer displacement tends to zero in H^s_sigma and in every fixed C^m norm. In particular H belongs to H^s_sigma.

Define the actual physical residual and the actual moving outgoing transfer, both pulled back to the real angular interval, by

    R_epsilon(mu)=U_a(r_epsilon(mu),mu),
    (P_epsilon f)(mu)=(E_a f)(r_epsilon(mu),mu).

Then for every epsilon>0,

    R_epsilon not in P_epsilon(H^s_sigma).

For every real t, R_epsilon and R_epsilon-R_0 also do not belong to H^t_(sigma+eta). By contrast R_0=U_a(b,.) is angular-entire and belongs to P_0(H^s_sigma). More generally for every concentric B>a the pure residual U_a(B,.) belongs to P_(a,B)(H^s_sigma), with unique preimage coefficients

    i^l sqrt(2l+1)[j_l(B)h_l(a)/h_l(B)-j_l(a)].

The precise supporting continuation estimate is included: for any f in H^s_sigma and beta<sigma+eta, E_a f has a joint holomorphic continuation near all real pairs r>=b, z in [-1,cosh beta], and is uniformly O(1/r) on that angular segment. The same statement holds for U_a-exp(ir z) for every finite beta. Hence a hypothetical moving-range equality continues along z tending to z0 from below, where r_epsilon(z) tends to positive infinity, and would equate the coefficient-one plane factor of modulus one to a quantity tending to zero. Bernstein-ellipse coefficient and continuation lemmas are supplied in full.

The theorem refutes a specific actual nonlinear residual-membership claim in a proposed moving analytic range. It neither supplies equal-data obstacles nor proves universal uniqueness. It does not assert nonmembership for every possible input space, for beta>=sigma+eta, for negative epsilon, or for outer surfaces constrained by an independently solved real-root equation. It does not exclude formulations that move the inner continuation domain and its singularities, provided they prove their own membership and convergence estimates. The original k,d are recovered exactly by y=kx and division of every radius by k, preserving coefficient-one incidence, outgoing radiation and all geometric admissibility conditions.
