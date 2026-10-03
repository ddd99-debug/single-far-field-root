# Final bounded joint test: all real u/chi rates, actual core and complete geometry

AUTHOR_RESEARCH / NOT_SUBMITTED. Same B context, branch and fixed-v old attained-state set. All mature monopole files and their checksum lists are preserved. This is the one requested follow-through on arbitrary rates, not a new discovery family, numerical optimization or service submission.

## 1. Statement and exact permitted source

Use the complete old state hypotheses, norms, actual high/real reconstruction and explicit comparison limits in PROOF.md and EXACT_COMPARISON_AND_FINITE_COLUMNS_002.md. In particular these are ACTUAL centered selected zero states, with fixed v=1/10, u in [2/25,9/100], complete zero-control source g=epsilon H+t p, positive t tending to zero, and uniformly bounded normalized C3 geometry and source center. No new positive-v inverse or differentiable SECTION is assumed.

Let X_S(f) be the pair of actual CENTERED physical normal velocities from the complete high solve and real outer recovery, C_S(f) its two real core coordinates, and s_S(f) the recovered true source-center speed. Their exact residual is

    L_S X_S(f)+M_S f+s_S(f)W_S=J_S C_S(f),
    W_S=epsilon M_S H_z,
    J_S C=-(e^(i chi)zeta/c0)sum_j C_j(Pj-omega_jP0), c0=v a/b. (G1)

All normals, angular pullbacks, real/conjugate projection, area factors, weighted constant and tail-to-core feedback in (G1) are the actual ones. The real source-center sign is positive in the left side. No source on the inner wall or true normal zero is removed.

For t_dot=1 and arbitrary real rates a_u=u_dot, b_chi=chi_dot, keeping v fixed and both artificial controls identically zero, the source before centering is exactly

    f_all=p-H+epsilon(a_u H_u+b_chi iH).

Put D=u^2+v^2, kappa=D/u>0 and

    alpha=epsilon t u a_u/D,
    beta=epsilon t(v a_u/D-b_chi),
    f0=H0/zeta=e^(i chi)h0,z/zeta.

Writing Z for any of X,C,s, real linearity and the null responses of g and ig give

    Z(f_all)=(1-alpha)Z(p-H)+beta Z(i(p-H))
                         -alpha kappa Z(f0)/t.                (G2)

The diagnostic quadrature i(p-H) is not an added complex control. Its coefficient beta is fixed by the two legal real rates above. Every alpha,beta in R corresponds algebraically to real a_u,b_chi at a state with t>0,u>0; one-sided restrictions at the u endpoints only reduce this set. We allow all real values in the necessary bound below, including unbounded sequences of rates.

The exact zero-control compatibility requirement remains

    (1-alpha)r+beta r_i-alpha kappa m/t=0 in R^2,
    r=C_S(p-H), r_i=C_S(i(p-H)), m=C_S(f0).          (G3)

It is not replaced by one spectral moment. The conclusion proved below is: there exist old-budget constants delta>0, K<infinity and t0>0 such that on every such attained state with 0<t<t0, ALL real rate choices obey

    ||X_S(f_all)||_(L2 pair)+|C_S(f_all)| >= delta,  (G4)

and, more precisely, the left side controls sqrt(1+alpha^2+beta^2+s_S(f_all)^2) up to an old uniform factor. Therefore ANY rate choice that actually satisfies both equations (G3) has

    ||X_S(f_all)||_(L2 pair) >= delta.             (G5)

This does not assert that (G3) is solvable. It is a source-specific lower bound for geometry per unit t speed IF it is solvable, and a full wall-plus-core bound for every rate. No upper nonlinear step or state outside SECTION follows.

## 2. The whole actual four-column family

Define complete outer-wall functions, with their true physical pullbacks,

    F_S=M_S p/epsilon,
    B_S=M_S f0/t,
    G_S=-F_S-kappa B_S,
    I_S=i F_S,
    W_S=epsilon M_S H_z.                           (G6)

B_S here is a trace column, not the earlier high-row matrix; that matrix is not used in this notation. The exact source identity (G2), or direct source expansion modulo g and ig, gives

    F_S+alpha G_S+beta I_S+s W_S
                         =J_S C-L_S X.           (G7)

The coefficients 1,alpha,beta,s are REAL. In particular a complex multiple of the original plane is only an algebraic way to combine these real columns, not a permitted independent plane loading. All functions in (G6) are full actual responses, not finite moments.

The explicit comparison proof (E1)-(E3) gives B_S=O(1) in whole-wall L2; ordinary source continuity gives F_S,W_S=O(1). For any sequence of states t_n->0, take compact normalized graph/source limits h_A,h_B,Z and compact parameters. Set k=(h_A+Z mu,h_B+Z mu), with both k_i REAL. After a subsequence and using one consistent reference-wall pullback, the limits are

    F_*=F=M0p,
    B_*=e^(i chi)/zeta L0 k,
    W_*=e^(i chi) M0D(h0+zeta h3),
    G_*=-F-kappa e^(i chi)/zeta L0 k,
    I_*=i F.                                      (G8)

They satisfy the independently known ACTUAL BASE-STATE identity

    L0 k+zeta L3 k+e^(-i chi)F=0,                 (G9)

where L0 k=-gamma E0 k_A+alpha0 k_B and L3 k=-gamma E0(P3 k_A)+beta0 P3 k_B; gamma=-a^-2, alpha0=-(ab)^-1, beta0=-1/(b^2E3). These constants alpha0,beta0 are unrelated to the rate coordinates alpha,beta. The complete comparison fields have their prescribed singularities inside A; neither (G8) nor (G9) differentiates a selected branch or evaluates an unknown solution in a solid.

## 3. A specific plane-versus-real-monopole high-mode lemma

Claim. If k_A,k_B are real bounded functions on the sphere and

    L0 k=c F+Q                                  (G10)

for a complex constant c and a function Q supported in degrees at most4, then c=0. Equality is in the WHOLE function space. This claim does not assert that a finite number of high rows suffices.

Proof. Write unnormalized Legendre coefficients k_A,l,k_B,l, which are real. For every l>=5 the complete seed enumeration gives phi_l(b)!=0. Also

    Im E_l=-phi_l(b)/|H_l(a)|^2,
    F_l=(2l+1)i^(l+1)phi_l(b)/H_l(a).

Taking the imaginary part of (G10), canceling the exact nonzero phi_l(b), gives

    gamma k_A,l=(2l+1) Im[c i^(l+1) conjugate(H_l(a))]. (G11)

No lower numeric bound on phi_l(b) is used. If c i^(l+1)=A_l+i B_l, the right side is

    (2l+1)[B_l j_l(a)-A_l y_l(a)].                (G12)

Boundedness of k_A gives |k_A,l|<=(2l+1)||k_A||_infinity by the integral coefficient formula. On the other hand the complete radial-series proof in C095 an:radial-asymptotics gives

    j_l(a)=a^l/(2l+1)!! (1+O(1/l)),
    y_l(a)=-(2l-1)!!a^(-l-1)(1+O(1/l)).           (G13)

The second magnitude grows faster than every polynomial, while the first tends to zero. On odd l, A_l is plus or minus Re c; hence a nonzero Re c contradicts (G11)-(G13). On even l, A_l is plus or minus Im c; hence a nonzero Im c gives the same contradiction. Thus c=0. This is an all-mode boundedness test. It is not a computation of an inverse, a scan or an assumption that the actual walls have finite support.

For clarity the source of (G13) is explicit: the regular and irregular radial power-series recursions have successive absolute ratio O(1/l) on a fixed compact radius, and the irregular sum is 1+O(1/l). The leading factors displayed in (G13) follow from the fixed Wronskian normalization. Its full local proof was reread for this test; no external theorem is imported.

## 4. Real independence at every admissible state limit

We now prove that the FOUR full limit columns F,G_*,iF,W_* are linearly independent over R for every possible actual-state limit (G8)-(G9). Let real A0,A1,A2,A3 satisfy

    A0 F+A1 G_*+A2 iF+A3 W_*=0.

If A1!=0, rearrangement gives

    L0 k=c F+Q,
    c=zeta e^(-i chi)(A0-A1+i A2)/(A1 kappa),
    Q=(A3 zeta/(A1 kappa)) M0D(h0+zeta h3).        (G14)

The last function has degree<=4, with all synchronized source terms retained. Section3 forces c=0, so A0=A1 and A2=0. Equation (G14) then says L0 k has degree<=4. For each l>=5, its zero coefficient and the nonzero Im E_l, together with reality of BOTH wall coefficients, force k_A,l=k_B,l=0. Thus k has degree<=4. In (G9), L0 k+zeta L3 k has degree<=7. But the complete plane has

    F_8=17 i^9 phi_8(b)/H_8(a)!=0,

by the radial energy identity with 72-r^2>0 for a<r<b<7. This contradicts (G9). Therefore A1 cannot be nonzero.

If A1=0, the equation becomes (A0+i A2)F+A3 W_*=0. All coefficients of W_* above degree4 vanish, whereas F_8!=0. Thus A0=A2=0. Finally W_* is nonzero: its explicit degree4 coefficient is -(4/7)e^(i chi)zeta H_3(a)phi_4(b)/H_4(a). Hence A3=0. This proves the claimed REAL independence.

The argument covers the special alpha=1,beta=0 cancellation only as one forced subcase. The new input for general rates is (G11)-(G13): a nonzero surviving plane coefficient cannot be absorbed by any bounded real monopole wall variation plus the actual finite source-center term. No free complex beta is used.

## 5. Uniform full-function distance, including unbounded rates

There are sigma_*>0 and t0>0 such that for every actual old state with 0<t<t0 and every real coefficient vector a in R4,

    ||a0 F_S+a1 G_S+a2 I_S+a3 W_S||_L2
                                      >= sigma_* |a|_R4.     (G15)

Proof. Otherwise choose a sequence t_n->0, actual states and real unit vectors a_n for which the left side tends to zero. Compact normalized C3 state bounds give a C2 subsequence, compact source parameters give their limits, and the explicit comparison and complete forward continuity give (G8) in L2. Pass also to a_n->a with |a|=1. This contradicts Section4. This proves the uniform existential lower bound; it does not compute a numerical Gram matrix.

Equivalently, in the actual real whole-function span,

    dist_R(-F_S, span_R{G_S,I_S,W_S}) >= sigma_*.   (G16)

Taking a=(1,alpha,beta,s) in (G15) and then using the EXACT reconstruction (G7), with actual uniformly bounded J_S and L_S, gives

    sigma_* sqrt(1+alpha^2+beta^2+s^2)
           <= ||J_S C-L_S X||_L2
           <= K_J |C|+K_L ||X||_(L2 pair).         (G17)

This proves (G4)-(G5). It also shows why diverging scaled rates cannot hide a cancellation: the full residual norm would have to grow at least as their real coefficient norm. No prior boundedness assumption on u_dot,chi_dot,alpha,beta or the recovered center speed was made. The original rates may still be of order 1/t; (G17) addresses their exact scaled physical combination, not a sum of separate column norms. Analytic wall norms inherit the lower bound through their uniform L2 embedding.

The true core condition (G3) remains a separate feasibility problem. When it holds, the weighted constant row also vanishes exactly, and the complete real tangent satisfies the full spectral compatibility by the actual Green/Hadamard identity already reconstructed. The spectrum is not used as three extra free controls, and adding a geometry-only spectral correction then re-solving all high equations cannot alter this exact source-dependent response. All infinite rows and their feedback are inside (G1)-(G3) and the actual traces in (G6).

## 6. Outcome and the first remaining arrow

This bounded test therefore gives an affirmative LOCAL cost conclusion: on the actual old selected zero set, no arbitrary legal real u/chi-rate choice can make BOTH the centered geometry and full core small for t_dot=1. If the two actual core equations are solved, the whole centered wall pair has a uniform existential nonzero cost. The result holds without assuming a simple branch, bounded rates, or the special cancellation alpha=1,beta=0. It uses a genuine all-mode radial obstruction and actual-state compactness.

It is NOT a core-only lower bound. It does not make the finite source matrix invertible, prove that (G3) is solvable or insoluble, exclude a legitimate O(1)-cost tangent, integrate any tangent, or give a nonlinear step toward 1/2 or 1. The old graph and source budgets are unchanged. No normal-radiation norm estimate is asserted. Thus the main beyond-SECTION arrow remains open: complete legal-source core cancellation, with full nonlinear tail/analytic/geometry estimates on an attained larger region and a useful cumulative budget.

## 7. Dependencies, exposure and reproduction

The latest root/lead message supplied the exact alpha,beta organization and asked this one bounded test. Formula (G2) was checked against the actual SOURCE_LAMBDA_CLOSURE_TEST equations, reread in full. The complete radial-asymptotics proof was reread from the staged C095 analytic_foundations.tex. The exact comparison identities, all-degree C103 enumeration, physical forward continuity, true constant/center signs and old actual-state hypotheses are the previously fully scoped B006 sources; no verdict is used as a premise.

No new A/C result, reviewer output, service response or external paper was read. No new source query or mathematical executable was run. Reproduction is the exact real source expansion, the Legendre coefficient identity (G11), both parity subsequences in (G13), and compactness of the complete actual functions. Do not replace this argument by finite numerical singular values. All earlier drafts/checksums remain intact.
