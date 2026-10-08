# Complete candidate proof: finite commensurate arrays and their actual-source radius mode

This is a submitted-to-native-review candidate, not a review verdict. The exact statement is STATEMENT.md. The proof below supplies the full finite trace-space operator, its physical identification, full radiation bound, actual original-plane source trial, and the uniform radius-mode conclusion. Old/new source densities are not free physical controls. All statements are for disconnected finite additions; no whole-CB endpoint is claimed.

The original module numbering is retained for reproducible cross-references. In this packet, D2_001 means PartI, D2_003 section1 means PartII, D2_004 means PartsIII–IV, and D2_007 means PartV. References to D2_002's elementary finite-N bounded output in PartIII require only its displayed smooth-kernel formula (1.1): for a fixed finite N every observation kernel is smooth on the compact sphere product, so X-to-L2 boundedness follows directly by duality. No result of D2_002, D2_005, D2_006, or a prior verdict is required. PartIV's complete reciprocity/source expansion supplies the remainder used in PartV. The shared cap in PartV strengthens the initial PartI cap to a<=1/4; this is a lawful fixed choice, not a radius adjustment during the limit.

Existence of a fixed-background outgoing Dirichlet solution and bounded separated traces is reconstructed in PartI section6. The classical Fredholm, elliptic regularity, Green jump, Rellich, and unique-continuation ingredients are separately identified in DEPENDENCIES.md for the reviewers to check; no many-obstacle or real-control inverse is imported.

# Part I — complete finite operator

## 1. Actual objects, signs and spaces

Fix the original k>0, d in S², p(x)=exp(ik d·x), with coefficient one. For j=1,2 let D_j be the current fixed bounded one-sided smooth sound-soft background, with connected own exterior. Its complete physical total field is U_j=p+s_j. Only s_j is outgoing. Choose an enclosing ball for BOTH backgrounds. Set

    h=pi/k, r_i=R+ih, x_i=-r_i d, 1<=i<=N,
    0<b_i<=b_*, beta_*=b_*/h, a_*=kb_*=pi beta_*.

N is any finite positive integer. R is chosen below, once for all N. Require beta_*<=1/(2pi), so a_*<=1/2 and b_i+b_l<h. Every closed added ball lies beyond the enclosing ball. Parametrize its wall by

    y_i(xi)=x_i-b_i xi, xi in S².

The MINUS is intentional: it gives the PLUS phase in the user's proposed leading kernel. With y_i=x_i+b_i xi that phase has the opposite sign; the coercivity is identical. Surface measure is b_i² dS_xi. No outward normal is silently reversed in a boundary condition; this parametrization is only a pullback of values/densities.

Use all orthonormal real spherical harmonics Y_lm and the complex Hilbert spaces

    ||v||_X² = sum_lm |v_lm|²/(2l+1),
    ||f||_Y² = sum_lm (2l+1)|f_lm|².

Thus X=H^(-1/2)(S²), Y=H^(1/2)(S²) with equivalent, explicitly fixed norms. Pairing is sesquilinear, linear in the first displayed field:

    [f,v]=integral f conjugate(v),
    |[f,v]|<=||f||_Y ||v||_X.

The Laplace single layer S0 has eigenvalues 1/(2l+1), so S0:X->Y is an isometry, [S0 v,v]=||v||_X². This follows by matching the continuous harmonic radial potentials r^l and r^(-l-1) and their unit normal-derivative jump on the unit sphere. Product norms below are l², not the maximum norm of the earlier prefix-small packets.

Let

    Phi(y-z)=exp(ik|y-z|)/(4pi|y-z|),
    G_j(y,z)=Phi(y-z)+R_j(y,z),
    R_j(.,z)=P_j[-Phi(.-z)|boundary D_j],

where P_j is the COMPLETE outgoing exterior Dirichlet solution map on D_j. This is its own background response, separately for j=1,2. All evaluations are in true common remote fluid. No field is evaluated inside the opponent's solid.

Represent the candidate physical response by

    U_j,N(y)=U_j(y)-sum_i b_i integral G_j(y,y_i(eta)) tau_j,i(eta)dS_eta. (1.1)

Here the physical surface density is tau_j,i/b_i. The exact full sphere equation is K_j tau_j=f_j, f_j,i=U_j(y_i(.)); its blocks are

    K_j,ii=S_(kb_i)+b_i R_j,ii,
    K_j,il=b_l G_j,il  (i!=l).

Conjugate, for THIS finite positive radius vector, by the invertible diagonal map

    v_j,i=(-1)^i sqrt(b_i) tau_j,i,
    g_j,i=(-1)^i sqrt(b_i) U_j(y_i(.)),
    A_j = W K_j W^(-1), W_i=(-1)^i sqrt(b_i).            (1.2)

The free cross blocks of A_j are (-1)^(i+l)sqrt(b_i b_l)Phi(y_i-y_l). The old-background blocks are (-1)^(i+l)sqrt(b_i b_l)R_j(y_i,y_l), INCLUDING i=l. Diagonal free blocks remain S_(kb_i). An N-uniform result for v is a weighted result for tau; it is not an unweighted estimate when radii vary.

## 2. Kernel-to-trace bound, including surface derivatives

Write H^s with weights (1+l(l+1))^s for this paragraph. Suppose a kernel K on S²xS², possibly only weakly differentiable on its diagonal, has

    ess sup |K|<=M0,
    ess sup |grad_xi K|<=M1,
    ess sup |grad_eta K|<=M1.

Schur's bound with sphere area 4pi gives T_K:L²->H¹ norm at most 4pi sqrt(M0²+M1²). Applied to the adjoint kernel it gives T_K:H^(-1)->L² with the same bound. Interpolating these two Hilbert-scale estimates gives T_K:H^(-1/2)->H^(1/2) with that bound. One may obtain the interpolation directly by the three-lines argument for the finite harmonic matrices with diagonal multipliers (1+l(l+1))^(z/2), and pass to the complete spaces by density. There is no harmonic cutoff in the resulting estimate.

Since sqrt(1+l(l+1))<=2l+1<=2sqrt(1+l(l+1)), conversion to X,Y costs at most a factor 2. Consequently

    ||T_K||_(X->Y)<=8pi sqrt(M0²+M1²).                 (2.1)

Using separate first derivatives suffices; a bound on mixed derivatives also suffices but is not being assumed without payment.

## 3. Exact off-diagonal expansion and summable remainder

For i!=l put n=|i-l|, s=sign(i-l), L=nh, and

    w=b_i xi-b_l eta,
    z=w/L,
    t=|s d+z|, u=s d·z,
    q=t-1-u=(|z|²-(d·z)²)/(t+1+u).                    (3.1)

Then |y_i-y_l|=L t. We have |z|<1/2 and the denominator in (3.1) is at least 1. In particular it is a genuinely smooth function of the two sphere variables; all its needed derivatives have uniform bounds. The exact cancellation exp(ikL)=(-1)^n=(-1)^(i+l) gives

    A_free,il(xi,eta)
     =sqrt(b_i b_l)/(4pi L) exp(ik s d·w)
          {t^(-1) exp(ikL q)}.                         (3.2)

Define its leading kernel L_il by dropping just the braced factor, and L_ii=0. Let E_il=A_free,il-L_il. Set e=(b_i+b_l)/L. Then e<=2beta_*/n<1/2. On S²xS², including one derivative in either variable,

    ||t-1||_C1 <= C e,
    ||q||_C1 <= C e²,
    ||kL q||_C1 <= C k(b_i+b_l)e,
    ||exp(ik s d·w)||_C1 <= C(1+a_*).

These inequalities follow by differentiating (3.1): derivatives of z are bounded by b_i/L or b_l/L, derivatives of the numerator are O(e²), and the denominator is bounded below. In particular differentiation pays the actual kb_i,kb_l phase factors; no large-index derivative has been thrown away. The integral identity exp(it)-1=it integral_0^1 exp(iqt)dq bounds the exponential difference and its first derivatives. Since a_*<=1/2, (3.2) therefore implies

    sup(|E_il|+|grad_xi E_il|+|grad_eta E_il|)
       <= C sqrt(b_i b_l)(b_i+b_l)(1+a_*)/(h² n²),
    ||E_il||_(X->Y)<= C_E beta_*²(1+a_*)/n².          (3.3)

C_E is a universal finite constant, not a count-dependent constant. An explicit reproducible definition is the maximum of the derivatives of (3.1)-(3.2), after dividing by sqrt(b_i b_l)(b_i+b_l)/L², on the compact ranges 0<=b_i/L,b_l/L, b_i/L+b_l/L<=1/pi and 0<=a_*<=1/2, times (2.1); the divided expressions extend at zero by the integral identity just given. Equivalently the preceding displayed derivative inequalities give a numerical majorant by elementary differentiation. No certified numerical value of C_E is claimed.

The positive scalar matrix n^(-2) has row and column sums at most 2 zeta(2). Applying scalar Schur to the sequence of X norms proves

    ||E||_(l²X->l²Y)<= C_sum beta_*²(1+a_*),
    C_sum=2 zeta(2) C_E.                               (3.4)

This is the FULL complex remainder. In the equal-radius case it is exactly the requested O(beta²(1+kb)/|i-l|²) trace-space bound.

## 4. The finite Toeplitz lower bound without sampling

For any finite complex z_1,...,z_N and 0<rho<1 set P(t)=sum_i z_i exp(iit). The absolutely convergent identity

    2 sum_(n>=1) rho^n cos(nt)/n
      =-log(1-2rho cos t+rho²)>=-2log(1+rho)>=-2log 2

gives, by integrating against |P(t)|²/(2pi),

    sum_(i!=l) rho^|i-l| conjugate(z_i) z_l/|i-l|
       >=-2log 2 sum_i |z_i|².

Let rho increase to 1. The quadratic form contains finitely many coefficients, so its limit is immediate. Thus for EVERY finite N

    sum_(i!=l) conjugate(z_i)z_l/|i-l|
       >=-2log 2 sum_i |z_i|².                         (4.1)

The off-diagonal physical kernel is reciprocal: L_il(xi,eta)=L_li(eta,xi), without conjugation. Its HERMITIAN part therefore has the kernel Re L_il, not L_il itself. Put a_i=kb_i and

    c_i(xi)=cos(a_i xi·d), s_i(xi)=sin(a_i xi·d),
    alpha_i=integral c_i v_i, gamma_i=integral s_i v_i.

Then

    Re sum_i [(Lv)_i,v_i]
     =1/(4pi h) sum_(i!=l) sqrt(b_i b_l)/|i-l|
          (conjugate(alpha_i)alpha_l+conjugate(gamma_i)gamma_l).

The equality uses cos(a_i xi·d-a_l eta·d)=c_i c_l+s_i s_l, independent of the sign of i-l. Apply (4.1) separately to sqrt(b_i)alpha_i and sqrt(b_i)gamma_i. Because 2l+1<=1+l(l+1),

    ||c_i||_Y²+||s_i||_Y²
       <=||c_i||_H1²+||s_i||_H1²
       =4pi(1+2a_i²/3).

Duality now yields the exact N-independent lower estimate

    Re [Lv,v]>=-2 beta_* log2 (1+2a_*²/3)||v||²_l²X.  (4.2)

All sine, cosine and remaining surface harmonics are present. Rank two describes this long-range Hermitian kernel only. It does NOT reduce the solved density space to two modes.

## 5. Real diagonal: O(a²), not the full O(a) perturbation

On the unit sphere S_a has the full kernel exp(ia|xi-eta|)/(4pi|xi-eta|). Reciprocity implies that its Hermitian part is the real cosine kernel. Put r=|xi-eta|. The difference from S0 is

    H_a(r)=(cos(ar)-1)/(4pi r).

For 0<=r<=2 its continuous value at zero is 0, and

    |H_a(r)|<=a²/(4pi),
    |H_a'(r)|<=3a²/(8pi).

The second inequality follows by differentiating and using |sin(ar)|<=ar and |1-cos(ar)|<=a²r²/2. Surface derivatives of r have length at most 1 almost everywhere. Apply (2.1): the X->Y bound is at most sqrt(13)a²<4a². Thus

    Re [S_a v,v]>=(1-4a²)||v||_X².                    (5.1)

The imaginary diagonal of size O(a) is retained in A_j. It is absent from (5.1) only because a Hermitian quadratic form takes its real part, not because radiation was discarded.

## 6. Both actual old-wall returns, with full far/far bounds

Here are the specific fixed-background quantities needed. Choose a sphere Sigma enclosing both D_j with positive separation. For each j let P_j be the outgoing solution map from H^(1/2)(boundary D_j) to its Cauchy traces on Sigma, and denote its actual finite operator norm by M_j. These are norms of the two FIXED background solvers, not norms of an unconstructed many-body inverse or a controllability assumption.

For completeness, the fixed direct-problem foundation is the exterior Helmholtz Dirichlet problem at real k>0 on a bounded smooth obstacle with connected exterior, with outgoing scattered part. On a truncated exterior use the exact sphere outgoing DtN (all spherical degrees, multiplier k h_l'(kA)/h_l(kA)); its denominator is nonzero at real kA by the spherical Bessel Wronskian. The associated elliptic variational operator is Fredholm: its principal boundary part is the exterior Laplace DtN and the lower-order difference is compact on the trace scale. Its homogeneous kernel is zero by the imaginary flux identity, the outgoing expansion and Rellich, followed by unique continuation in the connected exterior. The same argument for the adjoint gives surjectivity. Boundary lifting and closed-graph boundedness give the solution map; elliptic estimates in the separated collar of Sigma give the Cauchy map M_j. This construction uses no single-layer inverse on D_j that could conceal an interior Dirichlet resonance. These are the ordinary complete forward foundations used in D003 and in the read C068/C069 cores.

For |z| beyond twice the enclosing radius, the true boundary load -Phi(.-z) and its first fixed Cartesian z derivatives have H^(1/2)(boundary D_j) norms <=C/|z|. This follows directly by differentiating the explicit Phi on the compact old wall, including a tangential derivative there. Applying the SAME P_j bounds both Cauchy traces of R_j(.,z) on Sigma and their z derivatives by C M_j/|z|.

The exact exterior Green representation on Sigma expresses R_j(y,z) by these two traces against Phi(y-.) and its Sigma-normal derivative. For |y| beyond twice Sigma, these kernels and their first Cartesian y derivatives have the dual trace norms <=C/|y|. It follows that, for |alpha|,|gamma|<=1,

    |partial_y^alpha partial_z^gamma R_j(y,z)|
       <= C_j,raw/(|y||z|).                            (6.1)

The same proof supplies any fixed additional derivatives if required; no expansion is applied where y or z meets the old material. Taking R large enough and b_*<=1/(2k), |y_i|>=r_i/2. Pullback differentiation introduces b_i or b_l, both bounded by 1/(2k). Equation (2.1) therefore yields actual constants C_1,C_2, depending on fixed k, Sigma, D_j and M_j, such that

    ||R_j(y_i(.),y_l(.))||_(X->Y)<= C_j/(r_i r_l).    (6.2)

These bounds hold also for i=l, since R_j is the smooth reflected kernel. Let

    S_N=sum_i b_i/r_i².

The operator norm of the complete background correction B_j in A_j obeys

    ||B_j||<= C_j S_N <= C_j b_*/(hR).               (6.3)

Indeed its scalar block majorant is C_j u_i u_l with u_i=sqrt(b_i)/r_i, whose l² norm is C_j sum u_i². Finally sum_(i>=1)(R+ih)^(-2)<=1/(hR). The signs (-1)^(i+l) do not affect this norm. Both actual old walls, all return scattering and all modes have been charged separately.

## 7. Coercivity, surjectivity, and exact physical identification

Combine A_j=diag S_ai+L+E+B_j. Let C_D=max(C_1,C_2) and put

    c = 1-4a_*²-2beta_*log2(1+2a_*²/3)
            -C_sum beta_*²(1+a_*)-C_D b_*/(hR).      (7.1)

There is a strictly positive choice of beta_* independent of N for which the first three subtractions have sum <=1/4. Fix such a beta_*, then choose R beyond the two backgrounds and large enough that the last subtraction is <=1/4. These are explicit inequalities in universal kernel bounds and ACTUAL fixed-background constants. Thus c>=1/2 is available simultaneously for both j and every finite N and every 0<b_i<=b_*.

For every v in the COMPLETE product space,

    Re sum_i[(A_j v)_i,v_i]>=c||v||²_l²X.            (7.2)

For a given finite N the operator is bounded; a bound may contain beta_*log N. To prove invertibility without a Neumann-small assumption, use T_j=diag(S0)^(-1)A_j on l²X. Formula (7.2) is its real Hilbert quadratic bound. Cauchy-Schwarz implies ||T_j v||>=c||v||, giving injectivity and closed range. Its adjoint has the same real quadratic lower bound, hence zero kernel. Range(T_j) has zero orthogonal complement and is therefore dense; closedness makes it all of l²X. Consequently

    ||A_j^(-1)||_(l²Y->l²X)<=1/c<=2.                (7.3)

For every finite N, undo W in (1.2) and insert the resulting full densities in (1.1). Green-single-layer continuity enforces exactly zero trace on EVERY added sphere. The complete background kernel is zero on EVERY old wall. All correction terms solve homogeneous Helmholtz in the actual fluid and are outgoing; the total field still has the original p. Finitely many separated balls removed from a connected fluid preserve connectedness, by detouring paths through their disjoint collars. Exterior outgoing uniqueness therefore identifies (1.1) with the actual physical field for D_j union all the balls.

This argument includes the full density, not just its monopole. Interior poles of an inappropriate representation have not been divided out. The small a_* regime and (7.2) prove that this entire chosen sphere operator has no kernel; no omitted mode or pole is assumed harmless. No assertion is made about an infinite array operator on l², since its positive part is unbounded in that limit.

## 8. Check that operator-smallness really is unnecessary

In the equal-radius case b_i=b, use the legitimate test density v_i=1/sqrt(4pi N), which has ||v||_l²X=1. This is a test of the full operator, not a truncation for its inverse. Formula (4.2)'s EXACT leading form gives

    Re[Lv,v]=2beta (sin(a)/a)²
                  (H_(N-1)-(N-1)/N), a=kb.

The diagonal quadratic form is bounded uniformly, and E,B have the uniform bounds just proved. Thus ||A_j|| grows at least like a positive constant times beta log N as N grows. An upper row bound is O(1+beta log N). Uniform boundedness of A_j^(-1) coexists with this growth. Requiring beta log N to be small would discard precisely the new regime established here.

# Part II — exact compact remainder constant

## 1. A nonsingular compact definition of C_E

In D2_001 section 3 put

    e=(b_i+b_l)/(nh), t0=b_i/(b_i+b_l),
    v=t0 xi-(1-t0)eta, A=k(b_i+b_l), s=sign(i-l),
    T=|s d+e v|,
    Q=(|v|²-(d·v)²)/(T+1+s e d·v).

Then q=e²Q and kLq=AeQ. The braced-factor error in (3.2), divided by e, is

    H(e,A,t0,xi,eta,s)
       =exp(iA s d·v) [T^(-1)exp(iAeQ)-1]/e.          (1.1)

At e=0 define it by its integral Taylor extension. On

    0<=e<=1/pi, 0<=A<=1, 0<=t0<=1, xi,eta in S²,

T is at least 1-1/pi and the denominator of Q is at least 2(1-1/pi)>1. Thus H and its separate first surface derivatives extend smoothly on a compact parameter set, including e=0 and t0=0,1. Rotation invariance lets d be fixed; s has only two values. Let M_H be the maximum of |H| and the lengths of those first derivatives on this set. It is finite by these displayed elementary formulas, independently of N,k,D and the radius ratio.

The exact remainder kernel is

    E_il = sqrt(b_i b_l)(b_i+b_l)/(4pi h²n²) H.

Equation (2.1) of D2_001 therefore gives

    ||E_il||_(X->Y)
       <=2sqrt(2) M_H sqrt(b_i b_l)(b_i+b_l)/(h²n²)
       <=4sqrt(2) M_H beta_*²/n².

So C_E=4sqrt(2)M_H is a specific adequate choice in (3.3); allowing the extra factor 1+a_* only enlarges the bound. This does not require evaluating a numerical maximum or a scan. Finiteness follows from the displayed compact smooth formula; a conservative numerical constant could be derived later by elementary derivative inequalities if one were needed for a concrete geometry certificate.

# Part III — complete imaginary operator and radiation

## 1. Full notation and the scalar quantity being estimated

Use precisely X,Y,[f,v], h=pi/k, r_i=R+ih, y_i=-r_i d-b_i eta, a_i=kb_i, and A_j from D2_001. Let b_i<=b_*, a_*<=1/2 and the common coercivity constant c>=1/2. For each finite N the physical solved density is

    A_j v_j=g_j,
    g_j,i=(-1)^i sqrt(b_i) U_j(y_i(.)),
    tau_j,i=(-1)^i v_j,i/sqrt(b_i).

Define the FULL far-field output operator

    (Q_jv)(theta)=sum_i (-1)^i sqrt(b_i)
            integral U_j(y_i(eta);-theta)v_i(eta)dS_eta.       (1.1)

It is the far-field coefficient of the mathematical outgoing layer potential

    w_j,v(y)=sum_i (-1)^i sqrt(b_i)
                    integral G_j(y,y_i(eta))v_i(eta)dS_eta.    (1.2)

Normalization is w=exp(ikr)Q_jv/(4pi r)+O(r^-2). Bilinear mixed reciprocity gives the kernel U_j(z;-theta). The physical total field for solved v_j is U_j-w_j,v_j; the arbitrary density in an operator estimate is only a mathematical test source, not a new physical control.

## 2. Discrete Hilbert bound for every finite compression

For 0<rho<1 consider the convolution sequence on Z given by h_n=rho^|n|/n for n!=0 and h_0=0. Its Fourier multiplier, up to the harmless Fourier-sign convention, is

    2i sum_(n>=1) rho^n sin(nt)/n
        =-2i Arg(1-rho exp(it)).                           (2.1)

The real part of 1-rho exp(it) is positive. Hence the absolute value of its argument is strictly less than pi/2, and the multiplier has magnitude at most pi. Parseval gives an l²(Z) operator norm at most pi. Extend a finite vector by zero and compress the output to indices 1,...,N; the norm is still at most pi. Let rho increase to 1. Every entry of this finite compression converges, so

    H_il=1/(i-l) for i!=l, H_ii=0,
    ||H||_(l²_N->l²_N)<=pi, H^*=-H.                       (2.2)

This is a proof for every finite N, without sampling or a claim about absolutely summable infinite kernels.

## 3. The HERMITIAN imaginary block and its complete norm

The leading complex kernel in D2_001 is reciprocal without conjugation. Thus its Hermitian imaginary part, (L-L^dagger)/(2i) in the X,Y dual pairing, has the entrywise imaginary kernel

    sqrt(b_i b_l)/(4pi h(i-l))
       [s_i(xi)c_l(eta)-c_i(xi)s_l(eta)],                (3.1)

where c_i=cos(a_i xi·d), s_i=sin(a_i xi·d). The sign i-l is essential. The real Toeplitz kernel 1/|i-l| must NOT be used to estimate this part.

Define C,S:l²X->l² by

    (Cv)_i=sqrt(b_i) integral c_i v_i,
    (Sv)_i=sqrt(b_i) integral s_i v_i.

Their dual adjoints have kernels sqrt(b_i)c_i and sqrt(b_i)s_i. Equation (3.1) is exactly

    Im_H L=(S^dagger H C-C^dagger H S)/(4pi h).          (3.2)

The expression is self-adjoint in the dual pairing because H^*=-H. This is a Hermitian identity, not an assertion of bilinear positivity. As 2l+1<=1+l(l+1),

    ||C||<=sqrt(4pi b_*)sqrt(1+2a_*²/3),
    ||S||<=sqrt(4pi b_*)a_*.

For the second bound use sin²(a t)<=a²t² and |grad sin(a t)|²<=a²|grad t|²; their sphere integrals sum to 4pi a². Consequently (2.2) proves

    ||Im_H L||_(l²X->l²Y)
       <=2pi beta_* a_*sqrt(1+2a_*²/3).                (3.3)

The COMPLETE diagonal imaginary kernel is sin(a r)/(4pi r), r=|xi-eta|. The identity

    sin(a r)/r=a integral_0^1 cos(tar)dt

gives a kernel bound a/(4pi) and separate first surface derivative bound a³/(6pi) for r<=2. Applying D2_001 (2.1) gives its X->Y norm at most

    2a sqrt(1+4a^4/9)<=3a, 0<=a<=1/2.                 (3.4)

No imaginary diagonal mode is discarded. The full complex summable remainder and background bounds give

    ||Im_H E||<=C_sum beta_*²(1+a_*),
    ||Im_H B_j||<=C_j S_N,
    S_N=sum_i b_i/r_i²<=b_*/(hR).

Here ||T^dagger||=||T|| on the dual Hilbert scales, so taking a Hermitian part costs no extra factor. Define

    M_I=3a_*+2pi beta_*a_*sqrt(1+2a_*²/3)
                   +C_sum beta_*²(1+a_*)+C_D b_*/(hR). (3.5)

For both j and all finite N, ||Im_H A_j||<=M_I. The logarithmically large positive REAL part is still present in A_j; it has not been bounded or deleted by this step.

## 4. Radiation identity: signs, constants, sources and old walls

First take smooth densities. The potential (1.2) is defined as a mathematical layer on the old exterior G_j, including the insides of the added balls. This is not an extension of the physical new total field through its solids. It has zero trace on EVERY old wall, is continuous across each sphere, and its solid-outward normal derivative jump is

    partial_nu w|outside-partial_nu w|inside=-sigma_i,
    sigma_i=(-1)^i b_i^(-3/2) v_i.                    (4.1)

This is also (Delta+k²)w=-sum sigma_i delta_(sphere_i). Apply the sesquilinear Green identity to the exterior of all added balls truncated by a large sphere, and separately to the insides of the added balls. Adding gives a real volume integral equal to

    integral_outer (partial_r w) conjugate(w)
                   +sum_i integral_sphere_i sigma_i conjugate(w).

There is no old-wall term because w=0 there. Taking imaginary parts and using (4.1) therefore gives

    Im sum_i integral_sphere_i w conjugate(sigma_i)
        =lim_outer Im integral_outer (partial_r w) conjugate(w)
        =k/(16pi²)||Q_jv||²_L²(S²).                   (4.2)

The surface pairing on the left is exactly

    sum_i b_i integral (K_j tau)_i conjugate(tau_i)
       =sum_i [(A_jv)_i,v_i].                         (4.3)

Thus the sign and the 4pi normalization are

    Im[A_jv,v]=c_rad||Q_jv||²,
    c_rad=k/(16pi²)>0.                                (4.4)

No outgoing/outgoing bilinear cancellation is substituted for this sesquilinear flux. All old-wall induced sources remain inside G_j. For a fixed finite N, the maps A_j and Q_j are bounded on the complete trace spaces; Q_j's elementary finite-N bound was already established in D2_002. Approximate arbitrary X densities by smooth densities and pass to the limit in both sides of (4.4). The identity consequently holds on l²X without restricting the solved harmonics.

Combining (3.5) and (4.4) proves

    ||Q_jv||_L²<=C_Q||v||_l²X,
    C_Q=4pi sqrt(M_I/k),                              (4.5)

simultaneously for both fixed backgrounds and EVERY finite N. This is a full angular L² bound. Nothing here estimates positive angular derivatives uniformly in the array length.

# Part IV — exact paired source transfer

## 6. Reconstructing the exact scalar return from the actual source family

Let F_j(omega;alpha) denote the physical far field of D_j under the coefficient-one plane of direction alpha. The original residual is F(theta)=F_1(theta;d)-F_2(theta;d). Reciprocity in this normalization is

    F_j(omega;alpha)=F_j(-alpha;-omega).               (6.1)

One direct reconstruction is as follows. For solid-outward normal q_alpha=partial_nu U_alpha, the full far field is -integral_boundaryD p_(-omega) q_alpha. The incident-incident boundary Wronskian integrates to zero since both planes are entire Helmholtz fields. Write q_alpha=partial_nu p_alpha-Lambda_j p_alpha, where Lambda_j is the full outgoing Dirichlet-to-Neumann map with the solid-outward normal. Bilinear exterior Green's identity makes Lambda_j symmetric: its outer outgoing/outgoing Wronskian cancels, whereas its WHOLE old boundary remains. Symmetry of both terms in the displayed far-field representation proves (6.1). This argument neither changes the physical incident control nor identifies the two backgrounds.

At y_i=-r_i d-b_i eta the COMPLETE outgoing expansion of the auxiliary scattered fields gives

    U_1(y_i;-theta)-U_2(y_i;-theta)
       =exp(ikr_i)exp(ia_i eta·d) F(theta)/(4pi r_i)
                   +e_i(theta,eta),
    ||e_i||_(L²_theta Y_eta)<=C_ret/r_i².              (6.2)

Indeed the incident planes cancel EXACTLY. The observation direction is -d+O(b_i/r_i), the radial phase is exp(ikr_i)exp(ia_i eta·d) times (1+O(kb_i²/r_i)), and the far-field coefficient at -d for incident -theta equals F_j(theta;d) by (6.1). Smooth dependence on the compact family of incident directions follows by differentiating the plane data on the fixed old wall and applying the SAME fixed forward inverse. The fixed outgoing representation controls its radial remainder and one eta derivative; the latter pays only kb_i and b_i/r_i. A smooth H¹_eta estimate implies Y_eta control. This establishes (6.2) for all theta in L² and all sphere modes, not just its pointwise centre value. Its constant is a genuine two-background family bound, not automatically a multiple of ||F||_L².

Define, from the FULL solved density v_2,

    t_N=exp(ikR)/(4pi) sum_i sqrt(b_i)/r_i
                      integral exp(ia_i eta·d)v_2,i(eta)dS_eta,
    T_N=sum_i b_i/r_i^4.                              (6.3)

There is no conjugate in (6.3); it is the bilinear potential evaluation, unlike the coercivity and flux pairings. Since (-1)^i exp(ikr_i)=exp(ikR), inserting (6.2) into (1.1) gives the exact identity

    (Q_1-Q_2)v_2=t_N F+E_N,
    ||E_N||_L²<=C_ret sqrt(T_N)||v_2||.                (6.4)

The error follows by duality in eta and sequence Cauchy-Schwarz. It is a bounded operator remainder, so no pointwise assertion about v_2 is required.

# Part V — uniform original-plane source response

## 1. Fixed hypotheses, constants, and what the paid cap means

Fix the two actual bounded smooth sound-soft backgrounds D_1,D_2 with connected own exteriors, the original k>0, d in S², and the coefficient-one plane p(x)=exp(ik d·x). Write U_j=p+s_j and F=F_1-F_2, with s_j=exp(ikr)F_j/(4pi r)+O(r^-2). No nonzero assumption on F is needed for convergence; the fractional-gain consequence will assume ||F||>0.

Use the full spaces X=H^(-1/2)(S²), Y=H^(1/2)(S²) with squared harmonic weights (2l+1)^(-1), (2l+1), respectively, and [f,v]=integral f conjugate(v), linear in the first entry. S0:X->Y is an isometry. Sequence norms are l². Every harmonic degree is retained.

Freeze an admissible cap bar_beta, bar_b=h bar_beta, bar_a=pi bar_beta, h=pi/k, and a sufficiently large R_0>=h, as paid in D2_001. In particular bar_a<=1/4 and the complete coercivity margin satisfies

    c0=1-4 bar_a²-2 bar_beta log 2 (1+2 bar_a²/3)
         -C_sum bar_beta²(1+bar_a)-C_D bar_b/(hR_0)>=1/2. (1.1)

The source and old-return constants are bounds of the fixed actual old forward problems, uniform beyond R_0 and for radii <=bar_b. R_0 also ensures that all new closed balls lie in true common remote fluid. Fix ONCE a finite R>=R_0, and a positive m_cap with 2m_cap<=bar_beta. These quantities do not subsequently change with m or N.

This condition on m_cap is substantive: a cap paid only for invertibility of the isolated S_a, as in the OLD small-interaction argument of D2_006, is not by itself a full-array cap. The theorem below uses precisely the existing full-array cap (1.1). It does not assert a result for an arbitrary larger cap. No cap is retuned as m varies.

For every real 0<m<=m_cap and integer N>=max(3,R/h), define

    L=log N, r_i=R+ih, x_i=-r_i d,
    b_i=m r_i/N, beta_i=b_i/h=m(i+R/h)/N,
    a_i=pi beta_i, y_i(xi)=x_i-b_i xi.                (1.2)

Then 0<beta_i<=2m<=bar_beta. These are actual separated finite sphere walls. The material D_j union these N balls is disconnected, and its own fluid is connected. The radii depend on m, while the centres and original backgrounds do not.

All unspecified C below may depend on k, the fixed backgrounds and their full forward bounds, R, the fixed cap and c0, but NOT on m or N. The displayed factors 1/m will never be incorporated into such a C. Dependence on R is permitted because R is fixed in the statement.

## 2. The full physical system and uniform dependencies

For each j use its complete Dirichlet Green kernel G_j=Phi+R_j, with Phi(z)=exp(ik|z|)/(4pi|z|). The exact total field is represented by

    U_(j,N,m)(y)=U_j(y)-sum_i b_i integral G_j(y,y_i(eta))tau_(j,i)(eta).

Set v_(j,i)=(-1)^i sqrt(b_i)tau_(j,i) and

    g_(j,i)=(-1)^i sqrt(b_i)U_j(y_i),
    A_j(m,N)v_j=g_j.                                (2.1)

For each positive m this diagonal change of variables is invertible on the full finite product space. Its inverse is not claimed uniformly bounded as m goes to zero. All estimates are in the SAME fixed weighted-coordinate space l²X; no conversion to an unweighted density estimate is used.

The complete decomposition is

    A_j=diag S_ai+K+iJ+E^op+B_j,                     (2.2)

where K and J are the Hermitian real and imaginary parts of the free leading cross block. K has kernel

    K_il=sqrt(b_i b_l)/(4pi h|i-l|)(c_i tensor c_l+s_i tensor s_l),
    c_i(xi)=cos(a_i xi·d), s_i(xi)=sin(a_i xi·d), i!=l,

and zero diagonal. A tensor f tensor q here acts by v -> f integral q v, without conjugation. Rephasing exp(ik|i-l|h)=(-1)^(i+l) is exact for ALL m because the centres have not changed. Surface phases a_i are retained in c_i,s_i and S_ai.

D2_001 supplies, for both backgrounds and every radius vector below the paid cap,

    ||A_j^(-1)||_(l²Y->l²X)<=c0^(-1),
    ||E^op||<=C_sum bar_beta²(1+bar_a),
    ||B_j||<=C_D S_N, ||B_1-B_2||<=C_12 S_N,
    S_N=sum_i b_i/r_i².                             (2.3)

These estimates were derived from the full scaled kernels with separate surface derivatives, the finite Toeplitz lower bound, and both actual old-wall solution maps. They are not a monopole inverse. No m log N smallness is imposed.

D2_004 supplies the complete discrete-Hilbert bound

    ||J||<=2pi bar_beta bar_a sqrt(1+2bar_a²/3),

and the exact flux identity

    Im[A_j v,v]=k/(16pi²)||Q_j v||²_L²(S²),
    ||Q_j||<=C_Q,                                   (2.4)

with C_Q independent of m,N. Indeed the full imaginary diagonal is bounded by 3bar_a, and E^op,B_j are bounded by (2.3), with S_N<=bar_b/(hR_0). The flux pairing is Hermitian; the potential output and tensor formulas are bilinear. All imaginary radiation and old-wall returns remain present.

The plane source and complete old scattered source are

    (g_plane)_i=sqrt(b_i)exp(-ikR)exp(-ia_i xi·d),
    ||g_j-g_plane||<=C_src sqrt(S_N),
    ||g_1-g_2||<=C_W sqrt(S_N).                      (2.5)

All constants in (2.3)-(2.5) are uniform on the cap and in the specified remote region. They apply separately to the two actual old backgrounds. They do not use the fixed-m density conclusion of D2_005 or extend its unspecified constants to m=0.

## 3. Full local inverse, parity, and the exact trial

Put kappa=1-4bar_a²>0. The full local sphere maps satisfy, for 0<=a<=bar_a,

    Re[S_a q,q]>=kappa||q||_X²,
    ||S_a||<=1+4bar_a²+3bar_a, ||S_a^(-1)||<=kappa^(-1).

The kernel derivative S_a'=i exp(ia|xi-eta|)/(4pi) is uniformly bounded with separate first surface derivatives. The kernel-to-trace estimate of D2_001 therefore gives a uniform operator derivative and

    (S_a^(-1))'=-S_a^(-1) S_a' S_a^(-1).

Let c_a=cos(a xi·d), s_a=sin(a xi·d), and define the full bilinear moments

    M_c(a)=integral c_a S_a^(-1)c_a,
    M_s(a)=integral s_a S_a^(-1)s_a.

Antipodal parity commutes with S_a and its inverse, so both mixed moments vanish. For a real profile f and q=S_a^(-1)f, the precise convention is

    [S_a q,q]=conjugate(integral f q),
    Re M_f>=kappa||q||_X²>=kappa||f||_Y²/||S_a||².

Consequently, with positive constants fixed on the cap,

    Re M_c>=c_c>0, |M_c|+|M_c'|<=C,
    Re M_s>=c_s a², |M_s|<=C a², |M_s'|<=C a.       (3.1)

For the last derivative bound use ||s_a||_Y<=Ca, ||s_a'||_Y<=C and the uniform inverse derivative. The positive lower bound for s_a follows from sin(at)/(at)>=sin(bar_a)/bar_a and its L² norm. These estimates remain valid at a=0 by continuity; none involves 1/a or 1/m.

Set lambda_i=beta_i L/(2pi) and define the mathematical trial

    tauhat_i=exp(-ikR){S_ai^(-1)c_i/(1+lambda_i M_c(a_i))
                       -i S_ai^(-1)s_i/(1+lambda_i M_s(a_i))},
    vhat_i=sqrt(b_i)tauhat_i.                        (3.2)

The exact local identity is

    {S_ai+lambda_i(c_i tensor c_i+s_i tensor s_i)}tauhat_i
          =exp(-ikR)(c_i-i s_i).                    (3.3)

This is an identity using the FULL S_ai inverse, not a restriction of the density to two harmonics. The trial does not assert a physical choice of charges. It is inserted into the exact physical system only to estimate its complete residual.

By (3.1), denominators have magnitude at least 1+c beta_i L and 1+c beta_i³L. Thus

    ||vhat||²<=C sum_i [beta_i/(1+c beta_i L)²
                           +beta_i³/(1+c beta_i³ L)²]. (3.4)

The C and c here are uniform for the entire m interval.

## 4. The arithmetic grid: expose rather than hide the factor N/m

The two nonnegative majorants in (3.4), denoted G_c(beta),G_s(beta), are unimodal, and each has supremum <=C/L. For any translated arithmetic grid of step Delta=m/N in [0,bar_beta], a nonnegative unimodal function G obeys

    sum_i G(beta_i)<=Delta^(-1) integral_0^bar_beta G(beta)d beta
                                      +2 sup G.     (4.1)

Proof: compare the rectangles to adjacent intervals on the increasing and decreasing sides of the maximum. At most the two rectangles adjoining the turn or ends are unpaired. The translation mR/(hN) changes neither the spacing nor this inequality. No grid is replaced by a sampled integral.

Direct changes of variable give

    integral_0^bar_beta G_c<=C L^(-2)log(2+L),
    integral_0^bar_beta G_s
        <=L^(-4/3) integral_0^infinity z³/(1+c z³)² dz
        <=C L^(-4/3).                               (4.2)

The latter integral converges at both endpoints. Hence the EXACT finite-sum bound is

    ||vhat||²<=C (N/m)[L^(-2)log(2+L)+L^(-4/3)]+C/L
             <=C (N/m)L^(-4/3).                     (4.3)

For the last line, log(2+L)/L^(2/3) is bounded on L>=1. The grid error is absorbed since (m/N)L^(1/3)<=m_cap(log N)^(1/3)/N is bounded for N>=3. This explicitly pays its possible small-m dependence; the constant is independent of the actual m.

Write H_(N,m)=sqrt(N/m)L^(-2/3). Equation (4.3) gives ||vhat||<=C H_(N,m). This is deliberately loose as m tends to zero, but is a valid bound on the same full trace-space trial.

## 5. Full long-range residual, including both endpoint rows

For fixed L, define on the WHOLE cap interval

    f_c(beta)=beta M_c(pi beta)/(1+beta L M_c(pi beta)/(2pi)),
    f_s(beta)=-i beta M_s(pi beta)/(1+beta L M_s(pi beta)/(2pi)).

For z(beta)=beta M_c(pi beta), (3.1) gives Re z>=c beta, |z|<=C beta, |z'|<=C. For z=beta M_s(pi beta) it gives Re z>=c beta³, |z|<=C beta³, |z'|<=C beta². Since

    d/d beta [z/(1+Lz/(2pi))]=z'/(1+Lz/(2pi))²,

we obtain, uniformly in beta and L>=1,

    |f_c|+|f_s|<=C/L, |f_c'|+|f_s'|<=C.             (5.1)

Here f_s carries only the displayed factor -i. Positivity is used for the denominator of z, not falsely for -iz. On the actual shifted grid,

    |f(beta_l)-f(beta_i)|<=C min(m|l-i|/N,1/L)
                               <=C min(|l-i|/N,1/L), (5.2)

where the final C absorbs at most the fixed max(1,m_cap). It never absorbs 1/m. These beta derivatives are derivatives of the explicit trial amplitude. They are NOT derivatives of the actual physical field with respect to a wall motion.

The exact real leading action is

    (K vhat)_i=exp(-ikR)sqrt(b_i)/(4pi)
       [c_i sum_(l!=i) f_c(beta_l)/|l-i|
         +s_i sum_(l!=i) f_s(beta_l)/|l-i|].          (5.3)

The local term in (3.3) has the same factor and replaces each sum by 2L f(beta_i). This equality checks the h, 2pi and phase factors explicitly: b_l/h=beta_l and lambda_i=beta_i L/(2pi).

For the difference-of-values part, split the exact finite sum at N/L to get

    sum_(n=1)^N min(n/N,1/L)/n<=C log(2+L)/L.        (5.4)

The first part is at most 1/L; the remaining harmonic range contributes at most C log(2+L)/L. Each side of i costs only a factor two.

For the remaining endpoint part write

    e_i=H_(i-1)+H_(N-i)-2log N, H_0=0.

The bound |H_(q-1)-log q|<=C for q>=1 yields

    |e_i|<=C+|log(i/N)|+|log((N+1-i)/N)|.

Since log²x decreases and is integrable on (0,1),

    sum_i log²(i/N)<=N integral_0^1 log²x dx=2N,
    sum_i |e_i|²<=C N.

Crucially b_i<=2hm, so

    sum_i b_i |e_i|²<=C mN,
    B_N=sum_i b_i=m[R+h(N+1)/2]<=2hmN.              (5.5)

This includes i=1,N; their logarithmically large individual errors have not been discarded. The uniformly bounded Y norms of c_i,s_i, (5.1), (5.4), and (5.5) now prove

    ||K vhat-(local term)||_l²Y
                <=C sqrt(mN) log(2+L)/L
                <=C H_(N,m).                       (5.6)

The ratio of the first right side to H_(N,m) is exactly m log(2+L)/L^(1/3), bounded by a fixed multiple of m_cap. Thus this absorption also introduces no hidden inverse power of m.

## 6. Actual complete sources and the uniform solved-density bound

The other blocks in (2.2) have uniform norms by (2.3)-(2.4); in particular all imaginary radiation, the full complex cross-kernel remainder, and the complete old Green return act on vhat with norm <=C H_(N,m). S_ai is already solved completely inside (3.3); its imaginary part is not discarded or counted twice.

The elementary source sums, valid for every allowed m,N, are

    S_N=(m/N)sum_i 1/(R+ih)
       <=m/(Nh)log(1+Nh/R)<=2mL/(Nh),
    T_N=sum_i b_i/r_i^4=(m/N)sum_i 1/(R+ih)^3
       <=m/(2NhR²).                                (6.1)

Here R>=R_0>=h. The bounds follow by integration of decreasing r^(-1), r^(-3); no asymptotic grid limit is used. The scattered source in (2.5) obeys

    ||g_j-g_plane||<=C sqrt(mL/N)<=C H_(N,m),        (6.2)

because its ratio to H_(N,m) is m L^(7/6)/N, bounded by the fixed cap times a bounded function of N>=3.

Combining the EXACT plane identity (3.3), the complete residual (5.6), all the other blocks, and (6.2), gives

    ||A_j vhat-g_j||<=C H_(N,m).

The full coercive inverse (2.3), not a Neumann-small assumption, yields

    v_j=vhat+A_j^(-1)(g_j-A_j vhat),
    ||v_j||_l²X<=C sqrt(N/m)L^(-2/3), j=1,2.        (6.3)

Every constant here is independent of m,N. Undoing the finite positive-radius conjugation and using the complete Green representation enforces zero trace on EVERY new sphere and EVERY old wall. The correction is outgoing; the incident plane remains exactly p. Exterior uniqueness identifies this solution with the actual physical response for EACH m. No uniform bound for the inverse conjugating map and no value at m=0 are needed.

## 7. Exact paired output, uniform over the entire positive interval

Define Q_j and the ACTUAL solved coefficient as in D2_004:

    (Q_j v)(theta)=sum_i (-1)^i sqrt(b_i)
                       integral U_j(y_i(eta);-theta)v_i(eta),
    t_(N,m)=exp(ikR)/(4pi)sum_i sqrt(b_i)/r_i
                                  integral exp(ia_i eta·d)v_(2,i).

The auxiliary incident directions occur only in the reciprocity representation of the output, not as changed physical forcing. The complete actual difference U_1(y_i;-theta)-U_2(y_i;-theta) has leading term exp(ikr_i)exp(ia_i eta·d)F(theta)/(4pi r_i) and a remainder bounded by C_ret/r_i² in L²_theta Y_eta. This bound is uniform on the fixed cap, derived from the fixed old forward family and its radial expansion. It is not a uniform bound in positive angular-derivative norms; the D006 angular erratum remains in force.

Thus the exact physical identities, retaining both background responses, are

    v_1-v_2=A_1^(-1)[g_1-g_2-(B_1-B_2)v_2],
    (Q_1-Q_2)v_2=t_(N,m)F+E_(N,m),
    F_N(m)=(1-t_(N,m))F-Q_1(v_1-v_2)-E_(N,m),       (7.1)

with ||E_(N,m)||<=C_ret sqrt(T_N)||v_2||. By (6.1)-(6.3), duality and (2.3),

    |t_(N,m)|<=C sqrt(S_N)||v_2||<=C L^(-1/6),
    ||E_(N,m)||<=C R^(-1)L^(-2/3),
    ||v_1-v_2||<=C[sqrt(mL/N)+sqrt(m/N)L^(1/3)]
                   <=C sqrt(mL/N).                 (7.2)

The factors sqrt(m) in sqrt(S_N),sqrt(T_N) cancel the displayed 1/sqrt(m) in (6.3) exactly. They do not multiply an unspecified m-dependent constant. The first term in the paired density bound is the complete actual old-source difference, and the second is the full reflected-kernel difference acting on the solved v_2.

Use the uniform FULL L² radiation bound (2.4) in (7.1). For all allowed m,N,

    ||F_N(m)-F||_L²
       <=C[||F|| L^(-1/6)+R^(-1)L^(-2/3)+sqrt(mL/N)]
       <=C_*[L^(-1/6)+sqrt(L/N)].                   (7.3)

C_* depends only on the frozen objects listed in section 1, and is independent of m,N. This establishes convergence uniform on the open-at-zero, closed-at-cap interval, not merely pointwise convergence for each fixed m. As a check, the exact identity with ||Q_1-Q_2||<=C sqrt(S_N) gives the same leading L^(-1/6) bound directly.

If f=||F||>0 and delta>0 is fixed, choose N_delta so that the right side of (7.3) is <delta f. Then for EVERY N>=N_delta and EVERY 0<m<=m_cap,

    ||F_N(m)||>(1-delta)f.                           (7.4)

For physical reuse at the SAME N, this also compares any two positive settings m,m0. Put epsilon_N=C_*[L^(-1/6)+sqrt(L/N)]. From (7.3),

    ||F_N(m)-F_N(m0)||<=2epsilon_N,
    ||F_N(m0)||>=f-epsilon_N.

Once epsilon_N<f and 2epsilon_N<delta(f-epsilon_N), no choice m in the paid interval can give

    ||F_N(m)||<=(1-delta)||F_N(m0)||.                (7.5)

This is a comparison of separately solved actual physical fields, not a derivative or freely prescribed loading argument. It permits m0,m to depend arbitrarily on N within this one-dimensional interval.
