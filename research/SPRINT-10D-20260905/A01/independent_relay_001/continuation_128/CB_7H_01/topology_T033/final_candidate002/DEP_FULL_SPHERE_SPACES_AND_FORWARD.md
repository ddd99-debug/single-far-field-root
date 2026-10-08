# D2/001 — full commensurate array: author coercivity derivation

AUTHOR_RESEARCH. Scope: a forward tool for finite DISCONNECTED additions to each of the two fixed actual backgrounds. Not an independent review, a connected realization, a matched pair, or a terminal bridge. No numerical calculation or angular truncation is used. This file includes the natural variable-radius extension requested after D007.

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

## 9. Scope and the first unpaid physical arrow

The additional material has N+1 components (or retains every old component if a more general background were used). It is not CB. The same sphere walls occur in both problems. Preserving those walls as exposed common walls after attachments cannot yield an exact DISTINCT whole-CB same-data endpoint; that qualification is retained, not supplied by this forward lemma.

N is finite, but arbitrary. The enclosing support radius R+Nh+b_* grows with N. No bounded-support N-to-infinity limit, connected realization, geometry correction, real shape inverse, target attenuation, matched state or canonical promotion follows.

The first unpaid physical arrow is a source-specific estimate for the fully solved pair response that turns the D006/D007 formal weighted return into a useful complete residual contraction. In particular inverse boundedness does not imply isolated-ball charges; see D2_002 for the actual original-plane test and the variable-radius costs.

## 10. Author theorem statement (last)

For each fixed pair of bounded smooth sound-soft backgrounds with connected own exteriors, at the same fixed real k>0 and original unit plane p, there exist beta_*>0 and R_*>0 depending only on k and the two fixed complete forward bounds, such that the following holds. For every R>=R_*, every finite N>=1, centers x_i=-(R+i pi/k)d and every positive radius vector with b_i<=(pi/k)beta_*, the exact full Green single-layer matrix, after conjugation by diag((-1)^i sqrt(b_i)), is coercive from l²H^(-1/2)(S²) to l²H^(1/2)(S²) with the common constant in (7.1), which can be chosen at least 1/2. Its inverse norm in the stated energy trace norms is at most 2. It yields the exact outgoing physical corrections on all old and new walls for each disconnected finite array. For equal radii this is also the unweighted density inverse estimate. No beta_*log N smallness is required. The proof is sections 1–8; limitations and the first unpaid physical arrow are section 9. This is an AUTHOR-only forward theorem proposal, not an independently accepted CB theorem.
