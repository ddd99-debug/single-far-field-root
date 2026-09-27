# Full shell splitting and physical exclusion for the specified nodal repair family

AUTHOR_RESEARCH, C088 R4, RH_MODE=RETHLAS_ONLY. This is a separate complete candidate for a bounded physical-return test. It does not alter the earlier frozen all-N/static proofs. The family below consists of actual whole nodal walls for an explicitly stated auxiliary finite incident field. The conclusion concerns their actual COMPLETE mixed-plane response. Neither the auxiliary pair nor this exclusion solves original arbitrary-obstacle uniqueness.

## 1. Definitions and exact complete reference eigenspace

Fix the original k>0 and d in S². Write c=sqrt(4pi), L=2pi,

    s=(-15+sqrt(40L²-375))/4,
    x=(-L+sqrt(L²+4s))/2, y=x+L,
    a=x/k, b=y/k,
    I0=c j0(kr), U0=c e^(-ix) sin(kr-x)/(kr).

The actual seed obstacles are the balls B_a,B_b. Their common scattered field is -c e^(-ix)sin(x)e^(ikr)/(kr), outgoing, nonzero and singular only at0 inside both materials. Let Omega0={a<r<b}. Put mu=theta·d and let P_l be the usual Legendre polynomial, P_l(1)=1. Define

    p_N(r,theta)=sum_(l=0)^N (2l+1)i^l j_l(kr)P_l(mu),
    alpha_l=(2l+1)i^l-c 1_(l=0), C_l=e^(ix)alpha_l,
    V_N=e^(-ix) sum_(l=0)^N [Re(C_l)j_l(kr)+Im(C_l)y_l(kr)]P_l(mu),
    I_(epsilon,N)=(1-epsilon)I0+epsilon p_N,
    I_epsilon=(1-epsilon)I0+epsilon exp(ikX·d).

Here epsilon is real, eta=|epsilon|, and N>=6. In particular alpha_0=1-c, not0. The seed amplitude agrees exactly with the accepted C088 seed and the R3 controls.

The complete reference real Dirichlet eigenspace at k² consists EXACTLY of degree0 and all seven degree3 modes. A precise carrying source is R3/RESONANT_SCHUR_ADDENDUM.md Sections3–6, read in full together with its complete exact script. Its proof does not assume this exhaustion: degrees0 and3 are exactly resonant; a rational interval computation bounds the other low-degree determinants by

    -2<D1<-1, -7<D2<-6, 412<D4<413,
    6727<D5<6728, 83336<D6<83337.

The exact bound y²<56 and radial energy identity exclude all l>=7. The determinant for degree3 vanishes because xy=s, y-x=2pi and 2s²+15s+75-5L²=0. Spherical-harmonic completeness then gives dimension8. The script uses standard-library Fraction arithmetic with outward dyadic rounding and rigorous Machin-series pi bounds. R4 read it completely and replayed a copy in its own directory; actual output is retained. This computation proves only the finite signs and bounds it explicitly tests, with the accompanying radial completeness argument carrying exhaustion.

Choose a real basis psi_0,...,psi_7 of this COMPLETE space with real orthonormal angular factors, psi_0=f0(r)Y00, f0=sin(k(r-a))/r, and psi_1,...,psi_7=f3(r)Y3m. Put G_ij=integral_Omega0 psi_i psi_j. G is positive diagonal, with one radial entry and a common positive degree3 entry.

Define the real wall velocities

    h_j^N(theta)=-r_j/c sum_(l<=N)
          [Re(C_l)j_l(kr_j)+Im(C_l)y_l(kr_j)]P_l(mu),
    r_a=a, r_b=b.

For every N>=6 the matrix

    B_mn=integral_S² [b² h_b^N f_m'(b)f_n'(b)
                     -a² h_a^N f_m'(a)f_n'(a)]Y_mY_n
                                                        (1.1)

is the same fixed symmetric matrix, because every product of two reference angular modes has degree at most6. R3 proves its radial row and column vanish exactly by the complete-wall derivative Wronskian. Its degree3 block is invertible. After division by its common positive radial/normalization factor, its four eigenvalues, with multiplicities1,2,2,2, lie respectively in

    (165903,165904), (-129365,-129364),
    (55547,55548), (-9135,-9134).

Consequently H_*=-G^(-1/2) B G^(-1/2) has precisely one zero eigenvalue and seven fixed nonzero real eigenvalues mu_1,...,mu_7. Let mu_*=min_i|mu_i|>0. Normalizing by G is essential: the displayed numerical intervals are not themselves eigenvalue slopes in an arbitrarily normalized radial basis.

## 2. Uniform finite-field and whole-wall nodal estimates

Fix m>=5 and 0<beta<1. Choose a fixed compact radial annulus K containing [a,b] in its interior and bounded away from0. There exist constants C,K0>1, depending only on the seed, this annulus,m,beta, such that

    ||V_N||_(C^(m+2,beta)(K×S²)) <= C K0^N D_N,
    D_N=(2N-1)!!.                                  (2.1)

One direct proof uses the exact finite spherical Hankel formula

    h_l^(1)(z)=(-i)^(l+1)e^(iz)/z
       sum_(q=0)^l [(l+q)!/(q!(l-q)!2^q)](i/z)^q.

For 0<=q<=l its positive coefficient is at most the last coefficient (2l-1)!!: consecutive coefficients are nondecreasing, since their ratio is (l+q+1)(l-q)/(2(q+1))>=1. On the fixed positive z interval, each fixed number of radial derivatives introduces only a polynomial factor in l and an exponential factor depending on the fixed lower endpoint. Legendre angular derivatives of any fixed order have polynomial bounds in l, obtained from the polynomial derivative bounds on[-1,1] and smooth spherical coordinate charts; one additional derivative controls the stated Hölder norm. Since |C_l|<=2l+1+c, summing l<=N and absorbing every fixed polynomial factor into K0^N proves(2.1). j_l and y_l are the real and imaginary parts of h_l, so the same estimate applies to their real combination. No asymptotic replacement is involved.

Set w0=e^(ix)U0 and w_N=e^(ix)V_N, both REAL on K. At the two reference radii,

    w0(r_j)=0, q_j^real=w0'(r_j)=c/r_j>0.

There are constants rho0,C1 independent of N such that, whenever

    rho_(epsilon,N):=eta K1^N D_N < rho0             (2.2)

for one enlarged fixed K1>1, each equation

    w0(r_j+f_j(theta))+epsilon w_N(r_j+f_j(theta),theta)=0

has a unique small whole real graph branch f_j=f_(j,epsilon,N), and

    ||f_a||_(C^(m,beta))+||f_b||_(C^(m,beta)) <= C1 rho_(epsilon,N),
    ||f-epsilon h^N||_(C^(m,beta)×C^(m,beta)) <= C1 rho_(epsilon,N)².
                                                        (2.3)

Here and below product norms are sums. To verify uniformity, write z=epsilon w_N. Taylor expansion at r_j gives, exactly,

    q_j^real f_j+z(r_j,theta)
       =-[w0(r_j+f_j)-q_j^real f_j]
        -[z(r_j+f_j,theta)-z(r_j,theta)].           (2.4)

The first bracket has C^(m,beta) norm at most C||f_j||². The second equals

    f_j integral_0^1 partial_r z(r_j+t f_j,theta)dt

and has norm at most C||z||_(C^(m+1,beta))||f_j||_(C^(m,beta)) on a fixed small graph ball. Product and composition constants depend only on that ball and the fixed chart. The corresponding fixed-point equation is a contraction on a ball of radius C||z||_(C^(m+1,beta)) when this norm is sufficiently small. Equivalently, apply the quantitative implicit function theorem with the fixed nonzero multiplier q_j^real; the stronger norm in(2.1) supplies any needed composition derivatives. This proves the first bound in(2.3). Substitute it into(2.4) and use h_j^N=-w_N(r_j)/q_j^real to obtain the second. Each field w_N is a finite analytic sum away from0, so the small entire graph branch is smooth by the pointwise implicit function theorem and compactness.

For small rho these two complete walls have positive radii and a positive radial gap. The corresponding star-shaped obstacles D_a(f),D_b(f) are distinct, nested, smooth, and have connected exteriors. The intervening shell Omega_f is connected. The common nodal total field is

    U_(epsilon,N)=U0+epsilon V_N.

Its incident/outgoing split is exact. In each degree the scattered coefficient in V_N is

    t_l=-i e^(-ix) Im(C_l),
    V_N=(p_N-I0)+sum_(l<=N)t_l h_l^(1)(kr)P_l(mu).

Thus U_(epsilon,N)-I_(epsilon,N) is outgoing and has poles only at0, strictly inside both materials. Since it vanishes on both entire actual walls, exterior uniqueness identifies it as the actual total response to I_(epsilon,N) for BOTH obstacles. No free boundary source was chosen. The real field e^(ix)U_(epsilon,N) is nonzero on Omega_f: by(2.1) it is uniformly close to the nonzero w0 on some fixed interior compact patch. It is therefore an actual Dirichlet eigenfunction of Omega_f at the EXACT eigenvalue k².

## 3. A uniform full Riesz reduction in one fixed graph chart

We now prove the perturbation statement needed for moving N. A separate one-parameter expansion with constants depending on N would be insufficient.

For every small real f=(f_a,f_b), choose the shell diffeomorphism T_f=Id+X_f, where X_f is a fixed continuous linear radial extension of the two wall displacements, using disjoint fixed collars. It maps Omega0 onto Omega_f. Work in the FIXED real Hilbert space H=H0^1(Omega0), with inner product a0(u,v)=integral grad u·grad v. Poincaré makes this a Hilbert norm. Set

    a_f(u,v)=integral J_f DT_f^(-1)DT_f^(-T) grad u·grad v,
    b_f(u,v)=integral J_f u v,
    J_f=det DT_f.

Let A_f and B_f be their bounded representing operators relative to a0. A_0=Id, A_f is uniformly positive, B_f is positive compact, and both maps are real analytic in the C^1 graph norm near0. This follows directly from the convergent matrix inverse series and determinant polynomial for DT_f, bounded coefficient multiplication, and compact H0^1→L2 inclusion. On a fixed smaller graph ball their first and second derivatives are uniformly bounded. The same is true for

    C_f=A_f^(-1/2) B_f A_f^(-1/2),                 (3.1)

by the norm-convergent binomial series for A_f^(-1/2) about Id. C_f is compact selfadjoint on the FIXED H. Its nonzero eigenvalues are exactly 1/lambda_j(Omega_f), with multiplicity, because the equation C_f v=t v is equivalent under u=A_f^(-1/2)v to a_f(u,.)=t^(-1)b_f(u,.).

Let t0=1/k². The complete t0 eigenspace has dimension8 by Section1. Choose a fixed small circle Gamma centered at t0 enclosing no other point of the compact selfadjoint spectrum of C0 and not enclosing0. If f is small in C^1, the resolvent on Gamma is uniformly bounded by its reference bound and a Neumann series. Therefore

    P_f=(2pi i)^(-1) integral_Gamma (z-C_f)^(-1)dz

is analytic in operator norm with uniformly bounded second derivative. For real f it is the orthogonal spectral projection of C_f onto the ENTIRE cluster. Its rank is8, since ||P_f-P_0||<1 makes their ranges isomorphic. This keeps all shell modes and prevents any outside eigenvalue from being mistaken for an unexamined k² mode.

Choose an isometry E:R^8→H onto range(P0), using the basis phi_i/k, where phi_i=sum_j psi_j(G^(-1/2))_ji is L2-orthonormal. Define

    Q_f=P_f E (E*P_f E)^(-1/2),
    M_f=Q_f* C_f Q_f, L_f=M_f^(-1).                (3.2)

The inverse square root is defined by its finite matrix power series near Id. Q_f is an isometry onto the full range(P_f), since P_f is orthogonal. M_f is symmetric and positive, and its eight eigenvalues are the complete reciprocal cluster. L_f is a real symmetric8×8 analytic matrix whose eigenvalues are EXACTLY all eight Dirichlet eigenvalues of Omega_f in this reference cluster. L0=k²Id. All maps in(3.2) have uniform second derivative on one fixed small graph ball. Hence

    ||L_f-k²Id-DL_0[f]|| <= C ||f||_(C^1×C^1)²,  (3.3)

with C independent of f, N and epsilon.

The derivative has the standard complete Hadamard form, which can be derived here without importing a multiple-eigenvalue differentiability theorem:

    (DL_0[h])_ij=a'_0[h](phi_i,phi_j)-k²b'_0[h](phi_i,phi_j)
       =-integral_partialOmega0 (X_h·nu) partial_nu phi_i partial_nu phi_j.
                                                        (3.4)

For the first equality, C'_0=B'_0-(A'_0 B0+B0 A'_0)/2. Restricted to E, B0=t0Id. The derivatives of Q_f in Q_f*C_fQ_f cancel because C0=t0Id there and Q_f*Q_f=Id. Differentiating the inverse M_f^(-1) then gives the first equality with the factor k normalization in E as specified above.

For the second equality expand J'=div X_h and (DT^-1DT^-T)'=-DX_h-DX_h^T. The volume integrand is the divergence of

    X_h(grad phi_i·grad phi_j-k²phi_i phi_j)
      -(X_h·grad phi_i)grad phi_j-(X_h·grad phi_j)grad phi_i.

The eigenfunction equations cancel the remaining interior terms. On the complete Dirichlet boundary the tangential derivatives vanish, and the normal component of this vector is -(X_h·nu)partial_nu phi_i partial_nu phi_j. This proves(3.4). At the inner sphere nu=-e_r and X_h·nu=-h_a; at the outer sphere nu=e_r and X_h·nu=h_b. Therefore

    DL_0[h^N]=-G^(-1/2) B G^(-1/2)=H_*           (3.5)

for every N>=6, with the sign and both wall contributions retained.

## 4. Uniform spectral separation on the actual nodal walls

Apply(3.3) to the actual f_(epsilon,N) from Section2. By the bounded linearity of DL0, (2.3) and(3.5),

    L_(f_(epsilon,N))=k²Id+epsilon H_*+R_(epsilon,N),
    ||R_(epsilon,N)|| <= C eta² K2^(2N) D_N²       (4.1)

for an enlarged fixed K2>1. This is a uniform two-parameter estimate. The intrinsic spectral Taylor remainder is O(||f||²); the additional nodal-graph correction is bounded by the displayed budget. We do NOT replace that budget by O(delta_actual²) without an independent lower comparison for the actual graph norm.

Suppose a sequence of nonzero real epsilon tending to0 and integers N>=6 satisfies

    eta K2^(2N) D_N² ->0.                         (4.2)

Then eta K2^N D_N→0, so the actual nodal graphs and the fixed cluster construction both exist eventually. Weyl's finite symmetric-matrix eigenvalue inequality, following immediately from min-max, bounds each ordered eigenvalue perturbation in(4.1) by ||R||. The seven nonzero eigenvalues of epsilon H_* have absolute value at least eta mu_*. Consequently seven of the eight cluster eigenvalues lie a distance at least eta mu_*/2 from k² for all sufficiently small eta. This conclusion holds for either sign of epsilon; only ordering reverses.

Section2 supplies a nonzero actual nodal eigenfunction at EXACT k². Thus the remaining cluster eigenvalue is k², and it is simple. Because P_f accounts for the entire isolated cluster and no other eigenvalue can enter its fixed spectral window, the COMPLETE real Dirichlet eigenspace of Omega_f at k² has dimension exactly1. No modes outside degrees0,3 were discarded after the geometry moved: the full Riesz projection, rather than an angular truncation of the moving shell, supplies this assertion.

For the cutoff regime requested in the task, let fixed 0<aExp<1/2 and choose N=N(eta)>=6 with

    D_N=eta^(-aExp+o(1)).                         (4.3)

This convention allows the unavoidable jumps of the factorial sequence; the stronger interpretation D_N asymptotic to a constant times eta^(-aExp) also suffices. For example take the largest integer N with D_N<=eta^(-aExp). The ratio D_(N+1)/D_N=2N+1 gives(4.3). Since log D_N is of order N log(N+1), (4.3) implies N=o(log(1/eta)), and hence every fixed K2^(2N)=eta^(-o(1)). Therefore

    eta K2^(2N) D_N²=eta^(1-2aExp-o(1))->0,

which proves(4.2). At aExp=1/2 this argument gives no decay; it does not exclude the critical cutoff used in the sharper nodal residual upper bound. That limit is outside the theorem.

## 5. Complete physical return from simple E

Consider these SAME actual nodal obstacles, now illuminated by the COMPLETE I_epsilon=(1-epsilon)I0+epsilon p_d. Suppose their entire complex far fields agreed. By Rellich and exterior uniqueness their actual total fields would agree on the outer exterior. The field U from the inner obstacle is defined throughout Omega_f, has zero trace at the inner wall, and by its smooth continuation to the outer wall and the actual outer-obstacle zero trace also vanishes there. Both Re U and Im U therefore belong to the COMPLETE real eigenspace at k².

When that space is one-dimensional, U=z psi on Omega_f for a real eigenfunction psi and one complex constant z. U is not identically zero: otherwise unique continuation would make the whole exterior total zero, whereas its nonzero plane coefficient epsilon cannot be canceled by the radial I0 plus an outgoing field at infinity. Hence z!=0. Let z=|z|e^(i theta0). The real Helmholtz solution Im(e^(-i theta0)U) vanishes on the open shell and thus throughout the connected actual inner exterior by unique continuation. But there

    Im(e^(-i theta0)U(X))
      =Im(e^(-i theta0)epsilon exp(ikX·d))+O(1/|X|).

The auxiliary radial I0 and the physical outgoing scattered field both contribute only O(1/|X|). Along X=r d the first term reaches the fixed positive amplitude eta along an unbounded sequence. It cannot vanish identically. This is a contradiction involving the actual complete incident field and all actual outgoing modes. Neither p_N nor the auxiliary same-data fact has been substituted for the complete return illumination.

## 6. Sources, evidence and limits

The new uniform estimate is proved directly in Sections2–4. Native directed theorem search was performed and its raw result retained. As a primary comparison, Takashi Suzuki and Takuya Tsuchiya, *Hadamard variation of eigenvalues with respect to general domain perturbations*, paper_id `SuzukiTsuchiya2309.00273v2`, arXiv `2309.00273v2`, theorem_id `Theorem1 / abstract Theorems10 and12`, was downloaded and read. Complete comparison statement: for real Hilbert spaces V compactly embedded in X, uniformly bounded coercive symmetric energy forms A_t on V and mass forms B_t on X, operator-norm differentiability at t, and an isolated eigenvalue of multiplicity q of A_t u=lambda B_t u, the q one-sided ordered eigenvalue derivatives are the ordered eigenvalues of A'_t-lambda B'_t restricted to that full eigenspace with B_t-orthonormal basis; ordering reverses for the left derivative. The paper's domain formulation uses bi-Lipschitz deformations with uniformly differentiable Jacobian and inverse Jacobian. Its definitions, complete first-derivative statement and proof via Lemma11/Theorem12 were read from the extracted primary text. Our bounded smooth shell, complete Dirichlet condition and pullback forms meet these hypotheses. This comparison does NOT by itself give the required moving-N uniform quadratic estimate: Sections2–4 prove that additional estimate through one fixed Banach chart and full compact-operator projection.

The R3 finite rank/exhaustion computation is a separate newly read carrying dependency, not part of the earlier accepted A–E proof. The exact script was replayed in R4 with actual successful output. The present full proof has not been submitted to a verifier by this worker. Reviewer or author agreement is not verifier acceptance.

The conclusion is a route exclusion only for the explicitly specified nodal repair family. Its critical-cutoff aExp=1/2 return remains undecided by this estimate. It does not assert a lower bound for the nonzero residual, apply to arbitrary perturbations of equal norm, prove a uniform inverse, or settle original unit-plane uniqueness. For aExp<1/3 the earlier gamma>2/3 graph-rate exclusion already implies nonmatching; the range1/3<=aExp<1/2 is the substantive extra specified-family test here. No conclusion at the endpoint aExp=1/2 is obtained by continuity.

# theorem: subcritical moving-cutoff nodal repairs cannot exactly return to the complete plane mixture

## statement

Use the exact seed, finite fields and real whole nodal graph branches defined in Sections1–2, with the original fixed k>0,d and c=sqrt(4pi). Fix m>=5 and0<beta<1. There is a fixed K2>1 such that, for every sequence epsilon_n∈R\{0} tending to0 and integers N_n>=6 satisfying |epsilon_n| K2^(2N_n) ((2N_n-1)!!)^2→0, the complete real shell eigenspace at k² for these ACTUAL nodal graph obstacles has dimension exactly1 for all sufficiently large n. Their exact full complex far fields for the SAME COMPLETE illumination (1-epsilon_n)I0+epsilon_n exp(ikX·d) are therefore unequal.

In particular this holds for every fixed0<aExp<1/2 and every moving cutoff satisfying (2N_n-1)!!=|epsilon_n|^(-aExp+o(1)). Each pair remains an exact same-data pair for its explicitly auxiliary finite illumination (1-epsilon_n)I0+epsilon_n p_(N_n), with its full actual incident/outgoing decomposition retained. The statement excludes a specified physical return mechanism; it makes no original all-obstacle uniqueness assertion and no assertion at aExp=1/2.

## proof

Section1 retains the complete reference eigenspace and proves the fixed rank7 leading form through its exact recorded dependency. Section2 constructs the actual whole nodal walls, supplies their uniform quadratic displacement expansion and exact physical auxiliary response. Section3 constructs a full rank8 Riesz reduction in one fixed graph chart and proves the uniform quadratic spectral estimate with the exact two-wall Hadamard derivative. Section4 applies these estimates at the moving cutoff: seven cluster eigenvalues separate from k² by a fixed positive multiple of |epsilon_n|, while the actual nodal field keeps one eigenvalue exactly k². The complete eigenspace is consequently one-dimensional. Section5 applies the full physical return argument and contradicts the nondecaying plane component. The factorial estimate in Section4 proves the stated subcritical cutoff consequence. This proves the selected theorem.

First open original arrow: an incidence-specific static exclusion or exact admissible realization for an arbitrary unchanged original-plane pair, without the specified auxiliary seed and nodal construction.

Reproduction: inspect and replay `replay_nodal_rank_exact.py`; verify the nodal estimates(2.1)–(2.4); check the full projection and inverse constructions(3.1)–(3.4); compare the graph error budget to |epsilon|; then apply the actual complete-field argument in Section5. All old frozen proof files remain untouched.

Terminal verdict: CHECKPOINT.
