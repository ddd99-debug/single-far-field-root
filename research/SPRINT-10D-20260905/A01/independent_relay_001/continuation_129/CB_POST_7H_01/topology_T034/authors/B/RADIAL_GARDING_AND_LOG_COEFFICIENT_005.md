# Fixed-body radial Gårding bound and the actual logarithmic-coefficient lower bound

AUTHOR_RESEARCH lemma chain for M003 step3. M explicitly requested this test and shared lead/M003_ACTUAL_FOCAL_CHAIN_TO_ATTACK.md; it was read FULL. No source-annihilator, quotient, support-subtraction or final sign conclusion is assumed. The actual bodies remain c=2, a=5/4 and a=3, normalized k=1. Physical restoration is given at the end. This is a forward bound, with no new-domain real control inverse.

## 1. Claim with precise constants

Let H_n be the outgoing axial radial solution from the FULL T025 proof, normalized H_n(xi)=exp(icxi)/xi+O(xi^-2). Let lambda_n and S_n be its real unit-L2(-1,1) angular eigenpair; S_n(1)>0. Define

    p_a=a^2-1, d_n(a)=H_n'(a)/H_n(a),
    mu_n=lambda_n-c^2,
    gamma_a=tanh(1/sqrt(p_a))/sqrt(p_a)>0.

For each of the two FIXED bodies there is an explicitly specified finite constant C_a below such that

    Re d_n(a)<=-gamma_a n+C_a,  n>=4.                 (1.1)

In fact, for every mu_n>0 the stronger inequality proved here is

    Re d_n(a)<=-sqrt(mu_n/p_a)
                  tanh[(1/4)sqrt(mu_n/p_a)]+C_a.      (1.2)

All n below4 may be included by replacing C_a with

    C_a^all=max(C_a, max_(0<=n<4){Re d_n(a)+gamma_a n}).

Those finitely many exact radial values are retained, not declared favorable. No estimate is uniform in changing a or k; a and c have already been fixed by the task.

Let B_n denote the logarithmic coefficient of H_n at xi=1, and P_n the real regular radial solution P_n(1)=1 (NOT a plane projection). Put

    b_a=a+(1/2)sqrt(p_a)>1,
    N_a=max{4, ceil(2ca), ceil(2C_a/gamma_a)}.

For every integer n>=N_a,

    |B_n/H_n(a)| >= (p_a gamma_a/12) n b_a^floor(n/2).
                                                            (1.3)

Thus b_(5/4)=13/8 and b_3=3+sqrt(2). The onset N_a depends on the fixed-body forward constant, whose size has NOT been numerically evaluated. The bound is a genuine exponential lower bound with a stated finite onset; it is not a numerical gain certificate.

## 2. The needed L2-to-L2 forward estimate, reconstructed by transposition

Fix Omega_a=B_10(0) minus closure(D_a), with complete inner wall Gamma_a. All objects in this paragraph are fixed, smooth, and connected in the actual own exterior. For smooth f on Gamma_a let u solve

    (Delta+1)u=0 in Omega_a,
    u=f on Gamma_a,
    partial_r u=Lambda_10^out u on the COMPLETE outer sphere.

The outer operator includes every spherical harmonic, with multiplier h_ell^(1)'(10)/h_ell^(1)(10). This is the exact outgoing solution in the whole own exterior. The usual weak Fredholm construction is reconstructed in the FULL read T025/PROOF_A section1: coercive shift plus compact perturbation, zero outgoing flux and Rellich/unique continuation establish invertibility. It applies to weak volume forcing with zero inner trace as well, by the same variational operator. The adjoint uses the incoming DtN Lambda_10^in=(Lambda_10^out)^* and is also invertible.

For each F in L2(Omega_a), let v_F solve the ADJOINT zero-inner-trace problem

    (Delta+1)v_F=F,
    v_F=0 on Gamma_a,
    partial_r v_F=Lambda_10^in v_F on |y|=10.

The global weak inverse bounds ||v_F||H1 by a fixed multiple of ||F||L2. Local Dirichlet H2 regularity on a fixed collar of the SMOOTH INNER wall bounds its material-normal trace in L2. This local estimate needs no outer H2 claim and no source at the inner boundary. Consequently the exact operator norm

    P_a=||F -> partial_nu v_F|Gamma_a||_(L2(Omega_a)->L2(Gamma_a))

is finite. It is a specified fixed forward/adjoint quantity, not a real matching inverse or an independently adjustable physical load.

Green's formula and the outgoing/incoming adjoint relation cancel the ENTIRE outer-sphere term and give, up to an immaterial sign,

    integral_Omega_a u conjugate(F)
           =-integral_Gamma_a f conjugate(partial_nu v_F).

The inner normal for Omega_a is minus the material-outward normal; this accounts for the minus sign. Duality yields the exact bound

    ||u||_L2(Omega_a)<=P_a ||f||_L2(Gamma_a).         (2.1)

Density extends the estimate from smooth test F; here f is always a smooth actual separated trace. The auxiliary forcing F is solely a proof of the forward norm and is not introduced into either physical original-plane problem.

## 3. Sign of the complete outer-sphere term

For real R>0,

    Re[h_ell^(1)'(R)/h_ell^(1)(R)]
           =(1/2)partial_R log|h_ell^(1)(R)|^2 <=-1/R.

One direct proof uses the exact positive polynomial

    |h_ell^(1)(R)|^2=R^-2 sum_(r=0)^ell
       [(ell+r)!(2r)!/((ell-r)!(r!)^2)] (2R)^(-2r).

All coefficients are positive, so the remaining logarithmic derivative is nonpositive. The identity follows by substituting the elementary outgoing finite series

    h_ell^(1)(R)=(-i)^(ell+1) exp(iR)/R
                  sum_(r=0)^ell i^r (ell+r)!/[r!(ell-r)!(2R)^r]

and multiplying by its conjugate (or by the elementary Bessel recurrence); odd inverse powers cancel. This is an all-ell identity, not a sampled tail. It gives

    Re integral_|y|=10 (Lambda_10^out u)conjugate(u) <=0.   (3.1)

The sphere is only an exact enclosing boundary for the fixed-body proof; neither actual material is replaced by a sphere.

## 4. Actual prolate collar energy and all area/pole factors

Take Phi_n(t)=S_n(t)/sqrt(2pi), unit L2(S2). For the full separated outgoing solution with inner trace f=Phi_n,

    u_n(xi,t,phi)=v_n(xi)Phi_n(t),
    v_n(xi)=H_n(xi)/H_n(a),   v_n(a)=1.

This is defined only on the actual exterior xi>=a. Its physical normal on Gamma_a is h_a^-1 d_n(a)Phi_n, and

    h_a=c sqrt((a^2-t^2)/p_a),
    dS_y=w_a dOmega,  w_a=c p_a h_a.

Therefore the exact complete inner pairing is

    integral_Gamma_a partial_nu u_n conjugate(f)dS_y
                           =c p_a d_n(a).           (4.1)

No missing 2pi or pole factor occurs. h_a and w_a are smooth strictly positive functions on the round-sphere parametrization; apparent coordinate degeneration at t=+/-1 has already been removed by the full dOmega and unit normalized Phi_n.

The collar a<=xi<=a+1/4 lies inside B_10 for both actual bodies. The orthogonal-coordinate gradient integral there is exactly

    integral_collar |grad u_n|^2dy
      =c integral_a^(a+1/4) [P(xi)|v_n'|^2
              +|v_n|^2 integral_S2 |grad_S2 Phi_n|^2 dOmega]dxi
      >=c integral_a^(a+1/4)[p_a |v_n'|^2+mu_n |v_n|^2]dxi.
                                                            (4.2)

Indeed integral |grad_S2 Phi_n|^2=lambda_n-c^2 integral t^2|Phi_n|^2>=lambda_n-c^2. No assumed angular polynomial or suppressed pole term was used. For general m there is the ADDITIONAL nonnegative term c integral m^2/P |v|^2; the same estimate consequently applies to every m with its own lambda_nm. Only m=0 is needed for B_n.

The exact minimum of the right radial quadratic form among complex v with v(a)=1 and free endpoint at a+1/4 is

    sqrt(p_a mu_n) tanh[(1/4)sqrt(mu_n/p_a)].        (4.3)

To verify it, the real minimizer is cosh(kappa(a+1/4-xi))/cosh(kappa/4), kappa=sqrt(mu_n/p_a), with zero derivative at the free endpoint. Subtracting it from any admissible complex v cancels the mixed term by its ODE and boundary conditions and leaves a nonnegative quadratic form. Thus (4.3) is a lower bound for the ACTUAL outgoing v_n, without assuming it minimizes or choosing a shell eigenstate.

Green's identity over Omega_a, taking real parts and using (3.1), gives

    -c p_a Re d_n(a)
      =integral_Omega_a (|grad u_n|^2-|u_n|^2)
          -Re integral_|y|=10 (partial_r u_n)conjugate(u_n)
      >=integral_collar |grad u_n|^2-||u_n||L2(Omega_a)^2.

By (2.1) and w_a<=c^2 a sqrt(p_a),

    ||u_n||L2(Omega_a)^2 <=P_a^2 c^2 a sqrt(p_a).

Combining these displays proves (1.2), with the explicit fixed-body definition

    C_a=P_a^2 c a/sqrt(p_a).                        (4.4)

For n>=4, lambda_n>=n(n+1) gives mu_n>=n^2 because c^2=4. Hence kappa>=n/sqrt(p_a) and tanh(kappa/4)>=tanh(1/sqrt(p_a)), proving (1.1). This is the requested Gårding/trace-energy estimate specialized to each actual spheroid, with a strictly positive explicit slope. The additive constant is a fixed, specified finite forward norm; no positivity or useful-step conclusion is inferred from its mere finiteness.

## 5. Exponential lower bound from the complete old Wronskian

For n>=ceil(2ca), on the full interval [1,a],

    lambda_n-c^2xi^2 >=3n^2/4+n >=ell(ell+1), ell=floor(n/2).

The regular radial Volterra equation has positive kernel there. It gives P_n>0, P_n'>=0 and comparison with the Legendre regular solution:

    P_n(a)>=P_ell^Legendre(a)
           >=(1/3)[a+(1/2)sqrt(a^2-1)]^ell.

The last inequality follows by integrating the positive Laplace representation over 0<=theta<=pi/3. It is not an oscillatory asymptotic estimate.

The exact logarithmic Wronskian read and reconstructed from T025 is

    B_n/H_n(a)=(p_a/2)[P_n(a)d_n(a)-P_n'(a)].

For n>=ceil(2C_a/gamma_a), (1.1) implies Re d_n(a)<=-gamma_a n/2. Since P_n,P_n' are real and nonnegative,

    Re[B_n/H_n(a)]<=-(p_a gamma_a/4)n P_n(a).

Taking absolute values and using the preceding lower bound gives (1.3). Thus no cancellation between P_n d_n and P_n' defeats this lower bound: their REAL parts have the required common sign. The old exponential upper bound alone would not have justified this inference.

## 6. A polynomial lower bound for S_n(1), needed in the distribution contradiction

The logarithmic-coefficient bound enters Q_an/eta_n multiplied by S_n(1). This factor cannot simply be dropped. The following direct angular energy identity supplies a uniform lower bound at high degree.

Write S=S_n, lambda=lambda_n and

    W(t)=(1-t^2)S'(t)^2+(lambda-c^2 t^2)S(t)^2.

The angular ODE gives W'(t)=2t[S'(t)^2-c^2S(t)^2]. Therefore, on 0<=t<=1,

    W(t)<=W(1)+2c^2 integral_t^1 s S(s)^2 ds.

Parity gives integral_0^1 S^2=1/2. The integrated angular eigenidentity on this half interval has no boundary term, since at0 either S or S' vanishes and at1 the regular flux vanishes. Consequently

    integral_0^1 W=2 integral_0^1(1-t^2)S'^2
                 =lambda-2c^2 integral_0^1 t^2 S^2 >=lambda-c^2,
    integral_0^1 W <=(lambda-c^2)S(1)^2+c^2.

For lambda>c^2 this proves

    S_n(1)^2 >=(lambda_n-2c^2)/(lambda_n-c^2).

In particular S_n(1)>=1/sqrt(2) for n>=3, since lambda_n>=12=3c^2. This bound is deliberately weaker than the familiar endpoint asymptotic, but is exact, sufficient, and requires no unproved asymptotic or simple three-dimensional shell spectrum.

## 7. Precisely the M003 step3 that this closes

Use the complete exact identities from M003, independently checked against the old Wronskian:

    eta_n=I_n(1)/S_n(1), epsilon_n=(-1)^n,
    eta_n B_n=-epsilon_n,
    Q_an/eta_n=-2 S_n(1)[B_n/H_n(a)]/p_a.

It follows from sections5–6 that, for n>=N_a,

    |Q_an/eta_n| >= [gamma_a/(6sqrt(2))]
                          n b_a^floor(n/2).         (7.1)

Therefore the ACTUAL Q_a cannot be the transform

    Q_a(z)=<rho(t),exp(iczt)>

of a finite-order distribution rho supported in [-1,1]. To check that exact implication, integrate Q_a(z) against S_n(z) over -1<=z<=1, interchange the finite-order distribution with this smooth compact integral, and use the regular finite-Fourier identity

    integral_-1^1 exp(iczt)S_n(z)dz=eta_n S_n(t).

It gives Q_an/eta_n=<rho,S_n>. A compact distribution of fixed finite order r bounds this by C max_(j<=r)||S_n^(j)||infinity on a fixed neighborhood of its support (or by a fixed C^r extension bound on the interval). Those derivative seminorms on [-1,1] grow at most polynomially in n. For completeness: the initial supremum bound follows from spherical elliptic H2 and embedding; differentiating the regular angular ODE r times gives

    (1-t^2)S^(r+2)-2(r+1)t S^(r+1)
      +[lambda-c^2t^2-r(r+1)]S^(r)
      -2r c^2t S^(r-1)-r(r-1)c^2 S^(r-2)=0.

Multiplication by (1-t^2)^r and integration from the nearer regular endpoint bounds S^(r+1) by a fixed polynomial in lambda times the lower derivative suprema; the quotient of the integrated endpoint weight by (1-t^2)^(r+1) is uniformly bounded on each half interval. Induction gives a polynomial bound for every FIXED r, including both endpoints. Smooth extension from the interval to a fixed neighborhood can be chosen with a C^r norm controlled by those finitely many seminorms. Since the distribution is supported on the interval, its pairing depends only on those jets there. This contradicts (7.1).

The finite-Fourier identity itself follows from the exact plane radial projection and regular continuation of the same ODE to the angular interval: P_n(t)=S_n(t)/S_n(1). Its normalization eta_n is nonzero because the physical plane has a nonzero incoming coefficient. No arbitrary Fourier density is identified with a physical source.

## 8. Limits, first remaining arrow, and reproduction

What is established here as an author derivation: the complete fixed-body negative high-degree logarithmic derivative, an exponential lower bound for the actual logarithmic coefficient ratio, and the resulting exclusion of a [-1,1]-supported finite-order distribution representation for the ACTUAL Q_a. Both actual walls satisfy it. No new body, illumination, shell coefficient or physical response is chosen.

What is NOT established: M003's entire-quotient polynomial real-axis growth; convolution support subtraction for the proposed bracket; or the zero-bracket source-sign branch. Thus this file does not prove nonannihilation, a>0, a useful a/B comparison, a near-root or CB/SC completion. The first remaining arrow in the M003 chain lies BEFORE the distribution conclusion: justify that stationarity actually forces the compact-distribution representation (and separately handle the vanishing bracket).

Physical scaling: the radial derivative d_n is with respect to dimensionless xi. Physical normal DtN has the factor k/h_a; physical surface measure has k^-2. The proof was normalized with the SAME fixed k via y=kO^Tx, so it does not vary k as a control. The quantities B_n/H_n and the support statement concern this fixed normalized object. Report003 retains physical k^-2 in the energy and finite remainder.

Dependencies read in full: T025 prolate proof/statement/endpoint/dependency packet; T033 source-chain baseline; current A interface, M001 and now M003 after sharing. Standard weak Fredholm/Rellich and local zero-Dirichlet H2 estimates are used with exact hypotheses in section2; no theorem/service/reviewer verdict is a premise. The positive finite spherical Hankel identity is printed and algebraically reconstructible above, not imported from the unread S1 moment proof. No external search or floating scattering was needed for this specified fixed-body argument.

Reproduction: verify the exact metric pairing (4.1), all-mode outer sign (3.1), transposed fixed-body norm (2.1), scalar collar minimum (4.3), and the stated Wronskian; the rest is explicit comparison/energy algebra. C_a and the finite onset must be bounded quantitatively before treating this as a numerical or useful finite-step certificate. No such bound is claimed here.
