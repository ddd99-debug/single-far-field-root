started_at_utc: 2026-10-22T02:21:44.221714+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1616a-17d3-7842-a450-42d267d0db22
--------
user
Run_id: 20261022T022144Z_d67e3162eab9. Statement: Fix k>0 and d in S^1 before choosing any geometry, and let e be the counterclockwise quarter-turn of d. For phi in R/(2pi Z) define
    n(phi)=cos(phi)d+sin(phi)e, t(phi)=-sin(phi)d+cos(phi)e,
    h_eta(phi)=1+eta sin(3phi), rho_eta=h_eta+h_eta''=1-8eta sin(3phi),
    X_eta(phi)=h_eta(phi)n(phi)+h_eta'(phi)t(phi).
There exists eta_0 in (0,1/8) such that the following holds for every fixed eta in (0,eta_0). Let B_eta be the bounded interior of X_eta. This is a nonempty bounded connected analytic strictly convex obstacle with a complete embedded one-sided connected boundary and connected complete exterior.

For every K>0 set D_K=(K/k)B_eta. Let U_(D_K) be the actual solution of
    (Delta+k^2)U_(D_K)=0 in R^2\closure(D_K),
    U_(D_K)=0 on the complete boundary,
    U_(D_K)-exp(ikd.x) satisfies the two-dimensional outgoing Sommerfeld condition.
The incident coefficient is exactly one. Let nu be the material-to-fluid normal and q_(D_K)=partial_nu U_(D_K).

Parametrize the reference wall counterclockwise by arclength s modulo 2pi, starting at g_1=X_eta(-pi/2). The shadow arc is 0<s<pi, ending at g_2=X_eta(pi/2). Write kappa(s)=1/rho_eta(phi(s)). Let Ai be the standard decaying Airy solution of Ai''(z)=z Ai(z), let a_1>0 be the smallest number with Ai(-a_1)=0, and put
    lambda=sqrt(3)a_1/2^(4/3), N=K^(1/3),
    S_1(s)=integral_0^s kappa(v)^(2/3)dv,
    S_2(s)=integral_s^pi kappa(v)^(2/3)dv (0<=s<=pi),
    Gamma(s)=lambda min(S_1,S_2) on shadow, Gamma=0 on illumination.
Let U_K solve (Delta+K^2)U_K=0 on the complete exterior of B_eta, with zero complete wall trace and U_K-exp(iK d.X) outgoing. Define
    w_K(s)=K^(-1)partial_nu U_K(X_eta(s)).
Then q_(D_K)((K/k)X_eta(s))=k w_K(s).

There exist a fixed compact arc J=[s_-,s_+] contained in (0,pi), constants c>0 and K_0>1, an integer m_0, and infinitely many pairwise disjoint closed intervals [K_m^-,K_m^+], m>=m_0, with K_m^- and K_m^+ tending to infinity, with these properties:

(T1) For every real K>=K_0, on the complete complementary wall,
    inf_(s outside int J) exp(N Gamma(s)) |w_K(s)| >= c K^(-1/3).

(T2) The map w(s,K):=w_K(s) is continuous on the complete reference wall times [K_0,infinity). On the entire boundary of each rectangle J x [K_m^-,K_m^+] it satisfies
    exp(K^(1/3)Gamma(s)) |w_K(s)| >= c (K_m^-)^(-1),
and
    deg(w,(s_-,s_+) x (K_m^-,K_m^+),0)=-1
with domain orientation ds wedge dK and target orientation d(Re w) wedge d(Im w). The same degree holds for (s,K)->q_(D_K)((K/k)X_eta(s)). Actual zeros inside may be multiple or degenerate.

(T3) Both endpoint sources q_(D_(K_m^-)) and q_(D_(K_m^+)) are everywhere nonzero on their respective COMPLETE walls, and
    wind_CCW q_(D_(K_m^+)) - wind_CCW q_(D_(K_m^-)) = +1.
The winding is the degree of the normalized complex source as its complete wall is traversed counterclockwise. In particular the universal assertion that every nowhere-zero original-plane normal source has winding zero is false.

All constants may depend on the fixed eta,k,d. The theorem imposes no nonresonance condition, modified incident wave, free density or launch, canonical nonvanishing assumption, or parameter derivative bound on an actual approximation error. It makes no assertion that the winding is monotone or unbounded across the gaps between the displayed intervals. It constructs no second obstacle, isolated rank-two two-wall kernel, or equality of complete far fields.
. Proof:
# Actual original-plane normal-source winding jumps on complete convex walls

Complete AUTHOR candidate by max4, project sff2d-connected, 2026-10-22.
**UNVERIFIED. No fact_submit turn is held or used.**
This is one physical-source theorem with all new supporting arguments
inside the same proof. Direct native predecessors are only
f5e1683a4b201c5b and 209e370a8eed8fc1.
The earlier e92562aa3feda679 and f49a02a53515063f author pieces and
the complete-complement advice are provenance, not accepted premises.

## 1. Complete theorem statement

Fix k>0 and d in S^1 before choosing any geometry, and let e be the counterclockwise quarter-turn of d. For phi in R/(2pi Z) define
    n(phi)=cos(phi)d+sin(phi)e, t(phi)=-sin(phi)d+cos(phi)e,
    h_eta(phi)=1+eta sin(3phi), rho_eta=h_eta+h_eta''=1-8eta sin(3phi),
    X_eta(phi)=h_eta(phi)n(phi)+h_eta'(phi)t(phi).
There exists eta_0 in (0,1/8) such that the following holds for every fixed eta in (0,eta_0). Let B_eta be the bounded interior of X_eta. This is a nonempty bounded connected analytic strictly convex obstacle with a complete embedded one-sided connected boundary and connected complete exterior.

For every K>0 set D_K=(K/k)B_eta. Let U_(D_K) be the actual solution of
    (Delta+k^2)U_(D_K)=0 in R^2\closure(D_K),
    U_(D_K)=0 on the complete boundary,
    U_(D_K)-exp(ikd.x) satisfies the two-dimensional outgoing Sommerfeld condition.
The incident coefficient is exactly one. Let nu be the material-to-fluid normal and q_(D_K)=partial_nu U_(D_K).

Parametrize the reference wall counterclockwise by arclength s modulo 2pi, starting at g_1=X_eta(-pi/2). The shadow arc is 0<s<pi, ending at g_2=X_eta(pi/2). Write kappa(s)=1/rho_eta(phi(s)). Let Ai be the standard decaying Airy solution of Ai''(z)=z Ai(z), let a_1>0 be the smallest number with Ai(-a_1)=0, and put
    lambda=sqrt(3)a_1/2^(4/3), N=K^(1/3),
    S_1(s)=integral_0^s kappa(v)^(2/3)dv,
    S_2(s)=integral_s^pi kappa(v)^(2/3)dv (0<=s<=pi),
    Gamma(s)=lambda min(S_1,S_2) on shadow, Gamma=0 on illumination.
Let U_K solve (Delta+K^2)U_K=0 on the complete exterior of B_eta, with zero complete wall trace and U_K-exp(iK d.X) outgoing. Define
    w_K(s)=K^(-1)partial_nu U_K(X_eta(s)).
Then q_(D_K)((K/k)X_eta(s))=k w_K(s).

There exist a fixed compact arc J=[s_-,s_+] contained in (0,pi), constants c>0 and K_0>1, an integer m_0, and infinitely many pairwise disjoint closed intervals [K_m^-,K_m^+], m>=m_0, with K_m^- and K_m^+ tending to infinity, with these properties:

(T1) For every real K>=K_0, on the complete complementary wall,
    inf_(s outside int J) exp(N Gamma(s)) |w_K(s)| >= c K^(-1/3).

(T2) The map w(s,K):=w_K(s) is continuous on the complete reference wall times [K_0,infinity). On the entire boundary of each rectangle J x [K_m^-,K_m^+] it satisfies
    exp(K^(1/3)Gamma(s)) |w_K(s)| >= c (K_m^-)^(-1),
and
    deg(w,(s_-,s_+) x (K_m^-,K_m^+),0)=-1
with domain orientation ds wedge dK and target orientation d(Re w) wedge d(Im w). The same degree holds for (s,K)->q_(D_K)((K/k)X_eta(s)). Actual zeros inside may be multiple or degenerate.

(T3) Both endpoint sources q_(D_(K_m^-)) and q_(D_(K_m^+)) are everywhere nonzero on their respective COMPLETE walls, and
    wind_CCW q_(D_(K_m^+)) - wind_CCW q_(D_(K_m^-)) = +1.
The winding is the degree of the normalized complex source as its complete wall is traversed counterclockwise. In particular the universal assertion that every nowhere-zero original-plane normal source has winding zero is false.

All constants may depend on the fixed eta,k,d. The theorem imposes no nonresonance condition, modified incident wave, free density or launch, canonical nonvanishing assumption, or parameter derivative bound on an actual approximation error. It makes no assertion that the winding is monotone or unbounded across the gaps between the displayed intervals. It constructs no second obstacle, isolated rank-two two-wall kernel, or equality of complete far fields.

## 2. Geometry, unequal optical actions, and physical scaling

Direct differentiation gives X_eta'=rho_eta t. For eta<1/8 the speed is positive. The curve closes and has perimeter

    integral_0^(2pi) rho_eta(phi)dphi=2pi.

For completeness, each of its tangent lines is a strict supporting line. Fix phi and take phi<psi<phi+pi. Then

    [X_eta(psi)-X_eta(phi)].n(phi)
      =integral_phi^psi rho_eta(v)sin(phi-v)dv<0.

For phi+pi<=psi<phi+2pi use closedness to write the same difference as minus the integral from psi to phi+2pi; its integrand has positive normal component. The result is again strictly negative. Consequently every normal direction has a unique contact point, the curve is embedded and bounds a strictly convex body with that support function. Since h_eta>0, this body has nonempty interior. The Jordan interior and exterior are connected. All data are analytic, and kappa=1/rho_eta>0.

At the tangencies h_eta'=0 and

    g_1=-(1+eta)e,  g_2=(1-eta)e,
    d.g_1=d.g_2=0.                                         (P1)

The two shadow arclengths and actions are

    ell_1(phi)=integral_(-pi/2)^phi rho_eta(v)dv,
    ell_2(phi)=integral_phi^(pi/2) rho_eta(v)dv,
    S_1(phi)=integral_(-pi/2)^phi rho_eta(v)^(1/3)dv,
    S_2(phi)=integral_phi^(pi/2) rho_eta(v)^(1/3)dv.

The shadow arclength is pi exactly. With s=ell_1, define

    H(s)=S_1(s)-S_2(s),  L(s)=d.(g_1-g_2)+ell_1-ell_2=2s-pi.

Then H'=2kappa^(2/3)>0 and there is one action tie s_t with H(s_t)=0.

The dependence on eta near zero is ordinary differentiation of smooth integrals on a fixed finite interval. Uniformly for phi in a neighborhood of zero,

    rho_eta^(1/3)=1-(8eta/3)sin(3phi)+O(eta^2),
    S_1-S_2=2phi+(16eta/9)cos(3phi)+O(eta^2),
    ell_1-ell_2=2phi+(16eta/3)cos(3phi).                     (P2)

The last identity is exact. At eta=0 the derivative with respect to phi of S_1-S_2 is 2, so the implicit function theorem gives

    phi_t(eta)=-8eta/9+O(eta^2),
    Delta_eta:=L(s_t)=32eta/9+O(eta^2)>0                   (P3)

for every sufficiently small fixed positive eta. Choose eta_0 accordingly and then fix eta. No later limit changes it.

Choose s_-<s_t<s_+ so close to s_t that their closed interval J lies in shadow, both action fractions S_g/(S_1+S_2) are strictly below 3/4 throughout J, and

    H'(s)L(s)-(2/3)H(s)>c_J>0,  s in J.                    (P4)

This is possible since the left side at s_t is H'(s_t)Delta_eta>0. These action fractions make both terminal cutoffs of Section 3 equal one throughout J; the glancing cutoffs eventually vanish there.

The physical scaling is exact. Define

    U_(D_K)(x)=U_K((k/K)x).

It solves the physical problem at the original k with incident exp(ik d.x) of coefficient one, has zero trace on the whole scaled wall and has outgoing scattered part. Exterior uniqueness identifies it with the actual solution. Dilation preserves the material-to-fluid normal and gives

    q_(D_K)((K/k)X_eta(s))
       =(k/K)partial_nu U_K(X_eta(s))=k w_K(s).              (P5)

For each fixed K the scaled scattered field satisfies
    (partial_r-ik)s_(D_K)(r theta)
      =(k/K)(partial_R-iK)s_K(R theta), R=(k/K)r,
which is o(r^(-1/2)) as r tends to infinity. Thus the complete two-dimensional
Sommerfeld condition is preserved, not merely a local Helmholtz equation.
With the problem's far-field convention the same scaling reads
F_(D_K)^(2)(theta;d,k)=sqrt(K/k)F_(B_eta)^(2)(theta;d,K);
no equality between two such far fields is claimed or used.
Every D_K is a positive dilation of the legal fixed body, so its whole
boundary and complete exterior retain all the geometry and topology checked
above. The incident field in physical coordinates remains exactly exp(ikd.x).
The positive factor k preserves the degree. All subsequent estimates concern
the fixed reference body and real frequency K.

## 3. Accepted complete construction and exact inverse interface

Both native statements allow an arbitrary finite list of fixed analytic strictly convex reference bodies of everywhere positive curvature and a compact family of positive similarities. We use the list consisting of the one body B_eta, reference scale interval [1,1], and zero translation bound. Its orientation and incidence d are fixed. The physical dilation K/k is handled by the exact change of variables in Section 2, not by extending the native compact-similarity quantifier to unbounded reference scales.

Let U_K be the actual reference-body solution with incident exp(iK d.x), and set

    w_K=K^(-1) partial_nu U_K,  N=K^(1/3),  epsilon=N^(-1),
    omega=exp(i pi/3),  D_A=Ai'(-a_1),
    lambda=sqrt(3)a_1/2^(4/3),  mu=a_1/2^(4/3),
    c(s)=(2kappa(s))^(1/3).

Here Ai is the standard normalized Airy function used in the native statements. Write 0<a_1<a_2<... for all its negative-zero moduli, Ai(-a_n)=0. Curvature is the reference curvature. In the shadow let S_g be the integral of kappa^(2/3) along the path from g_g to the observation point, and put

    Gamma_g=lambda S_g, Gamma=min(Gamma_1,Gamma_2) in shadow;
    Gamma=0 on illumination,
    Gamma_*=(lambda/2) integral_(boundary B_eta) kappa^(2/3) ds.

Then 0<=Gamma<=Gamma_*.

Fix A_0>0 and one positive c_b admissible for both native inputs. The one construction used below takes A_0=1. Define

    delta_K=A_0 log(K)/N,  b_K=c_b delta_K,
    C_(b_K)=(R/(2pi Z)) x (0,b_K),
    a(s,t)=A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2)a^(-1)partial_t(a partial_t)
                  -a^(-1)partial_s(a^(-1)partial_s)-K^2.    (P6)

The measure is the real measure ds dt. The periodic domain is H^2(C_(b_K)) with zero Dirichlet traces at both normal endpoints. The physical normalized wall derivative on this complex-normal contour is omega^(-1)K^(-1)partial_t at t=0.

For every fixed M>0, fact_id f5e1683a4b201c5b supplies a complete finite approximation S_M to the scattered field and its complete current approximation w_M. All its orders, normal profiles, tangential cutoffs and constants are fixed before K. We retain exactly that construction, including the actual original-plane launches at every retained order.

Here is the exact error interface, native G1--G3. With the native normal cutoff zeta_b and original incident cutoff theta_K, set

    U_c=zeta_b s_c+theta_K p_c,
    V_M=zeta_b S_M+theta_K p_c,
    e_K=U_c-V_M=zeta_b(s_c-S_M),
    w_M=omega^(-1)K^(-1)partial_t V_M|_0.

The exact continued plane is p_c(s,t)=exp(iK d.[X(s)+omega t nu(s)]); s_c is the complete outgoing layer displayed in Section 3.2. Both U_c and V_M belong to the periodic two-ended domain in (P6). In particular

    r_K=P_K e_K
       =[P_K,zeta_b](s_c-S_M)-zeta_b P_K S_M,
    ||exp(N Gamma)r_K||_(L2(C_(b_K)))<=C_M K^(-M),
    w_K-w_M=omega^(-1)K^(-1)partial_t e_K|_0.               (P7)

This is the entire forcing on the entire cylinder. The two copies of [P_K,theta_K]p_c cancel only in the displayed subtraction. The first term in r_K still contains the complete actual source and every actual return.

More explicitly, the native scattered approximation is the complete partition

    S_M=h_I S_GO+sum_g h_g mathcalS_g+h_S(C_sh-p_c),
    C_sh=sum_g beta_g C_g,
    beta_g=beta_cut(lambda S_g/A_sh),
    A_sh=lambda(S_1+S_2),

where beta_cut=1 on (-infinity,3/4] and beta_cut=0 on [7/8,infinity). The native h_g are the two glancing cutoffs, h_I the illuminated cutoff, and h_S the shadow cutoff; their sum is one. The fields mathcalS_g include their exact wall lifts, S_GO its complete finite reflected construction, and C_g its full finite normal transport. No term of this partition is removed in (P7). On a fixed shadow arc near the action tie, h_S=beta_1=beta_2=1 and the other h's vanish for all sufficiently large K.

On such an arc, native G4 gives the exact restriction of this finite approximation:

    w_M=z_1+z_2,
    z_g=N^(-1) B_g(s,N)
           exp{-lambda N S_g(s)
                 +iK[d.g_g+ell_g(s)]+i mu N S_g(s)},
    B_g(s,N)=sum_(j=0)^(Q) N^(-j)b_(g,j)(s),
    b_(g,j)(s)=omega^(-1)partial_y a_(g,j)(u_g(s),0),
    b_(g,0)(s)=omega^(-1)c(s)^(3/2)/(D_A sqrt(c(g_g))).     (P8)

Here u_g=ell_g is directed arclength from the indicated tangency into shadow, y=N^2t, and every a_(g,j) is the coefficient defined by native f5 C1--C5: the entire-real outgoing Poisson hierarchy, its ground/complement launch selection, and its variable-curvature transport. The finite order Q is the one selected for (P7); the sum in (P8) is not subsequently shortened. The first coefficient is native C6. Every retained coefficient and its needed fixed s derivatives are bounded on the fixed shadow interval, independently of K. The reversed direction of the second path does not reverse the material-to-fluid normal derivative. Both leading coefficients have the same complex phase.

The additional native estimate used here is the carrying estimate in fact_id 209e370a8eed8fc1, proof (1), (16), (25), whose width-uniform derivation is in its Sections 1--2. It is stronger than that fact's stated L2 wall conclusion, and we identify it explicitly. There are fixed geometric constants b_0,C_*,C_err such that, if

    0<vartheta<=1/2, 0<b<=b_0, C_*b<=vartheta/4,
    vartheta N>=2C_err/lambda,
    |Phi'|<=(1-vartheta)lambda N kappa^(2/3),
    |Phi''|<=C_0 N^2,

then for real smooth periodic Phi, Q_K=exp(Phi)P_K exp(-Phi), and every v in the same two-ended H^2 domain,

    ||v||_(H^2(C_b))
       <=C vartheta^(-1)[K^(2/3)+1+(1+C_0)K^(-2/3)]
                                             ||Q_K v||_2. (P9)

The constant is independent of b,vartheta,K; C_0 is fixed before K. This native estimate applies to arbitrary complete L2 forcing, with no tangential-frequency or normal-frequency restriction. Its proof rescales t=b tau, estimates tangential difference quotients without differentiating the forcing, and solves the equation for the second normal derivative. Thus it tracks the width before the choice b=b_K. We use (P9), not an untracked thin-domain elliptic constant.

### 3.1 Explicit identification of the one finite construction

The following are the definitions in fact_id f5e1683a4b201c5b, specialized
to this fixed body; they are recorded to identify every retained coefficient.
Their existence, estimates, and global residual are that accepted result,
not separate author assumptions. In this section B=B_eta and X is its
reference arclength parametrization. For each tangency g, X_g(u) follows
the wall into shadow with X_g(0)=g and X_g'(0)=d;
nu_g(u)=nu(X_g(u)), kappa_g(u)=kappa(X_g(u)), and L_sh=pi.
The two shadow distances are u_1=s and u_2=pi-s.
Here I={d.nu<=0}, L_B=2pi, z=-i omega/2,
and the native normal variable y=t/epsilon^2 will be called y_o in Section 6.
The canonical normal variable in Section 4 is c_g y_o. The integer Q is
the full Poisson and shadow-transport order; L_GO is the reflected order.

Fix smooth real normal profiles zeta_*,eta_(1,*) on [0,1], equal
to one near 0 and zero near 1, with derivatives supported in
[theta,1-theta] for some fixed 0<theta<1/2. Fix a smooth profile
eta_base on [0,infinity), equal to one near zero and zero for
arguments at least 2. Let ell(s)=dist_(boundary B)(X(s),I).
Fix smooth real chi_base on [0,infinity), zero on [0,1] and one on [2,infinity),
and set
  zeta_b(t)=zeta_*(t/b_K), chi_N(s)=chi_base(N ell(s)),
  theta_K(s,t)=(1-chi_N(s))eta_base(Kt)
                                      +chi_N(s)eta_(1,*)(t/b_K).
For large K these are smooth periodic functions; every normal
factor is constant near the two normal endpoints where it is used.
For an operator P and multiplier h, [P,h]v=P(hv)-hPv.

Here are complete definitions of the finite coefficient fields.
At each g use sigma=u/epsilon, y=t/epsilon^2 and
  E_g(u)=exp(iK[d.g+u]), c_g=(2kappa_g(0))^(1/3),
  H_g=-partial_y^2+2kappa_g(0)y, E_(n,g)=a_n c_g^2.
Whenever a semigroup, inverse or projection is used, H_g is its
positive self-adjoint Dirichlet realization in L2(0,infinity),
with domain {v in H^2: v(0)=0, yv in L2}. Otherwise H_g denotes
the differential expression. Let Pi_g be its orthogonal ground
projection and Q_g=1-Pi_g; the L2 inner product is linear in its
second argument. Put A_epsilon=1+omega epsilon^2 kappa_g(epsilon sigma)y
and define L_j as the formal epsilon^j coefficient of
  L_epsilon=-omega^(-2)A_epsilon^(-1)partial_y(A_epsilon partial_y)
     -2i A_epsilon^(-2)partial_sigma
     +epsilon^(-2)(A_epsilon^(-2)-1)
     -epsilon^2 A_epsilon^(-2)partial_sigma^2
     +i omega epsilon^3 kappa_g'(epsilon sigma)y A_epsilon^(-3)
     +omega epsilon^5 kappa_g'(epsilon sigma)y
                                      A_epsilon^(-3)partial_sigma.
Thus P_K(E_g v)=E_g epsilon^(-4)L_epsilon v and
L_0=-2i(partial_sigma+zH_g). Define p_j and f_j as the formal
epsilon^j coefficients of, respectively,
  p_epsilon(sigma,y)=
   exp(i epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma])
           exp(i omega epsilon^(-1)d.nu_g(epsilon sigma)y),
and p_epsilon(sigma,0). These formal singularities are removable
at a tangency. In particular
  p_0=exp(-i kappa_g(0)^2 sigma^3/6+i omega kappa_g(0)sigma y).

Let rho_(0,g)(y)=Ai(c_g y)/Ai(0). Define the local scattered
coefficients S_(g,j), for all finite j in succession, by
  F_(g,j)^S=(2i)^(-1)sum_(h=1)^j L_h S_(g,j-h),
  S_(g,j)(sigma)=-f_j(sigma)rho_(0,g)
       +integral_0^infinity exp(-z tau H_g)
          [F_(g,j)^S(sigma-tau)+f_j'(sigma-tau)rho_(0,g)]dtau.       (native C1)
For j=0 the sum is zero. The semigroup acts on the source in L2;
the nonzero-boundary lift is not in its Dirichlet domain. Equivalently
this is the entire-real tempered, normally decaying real-frequency
solution of
  L_0 S_(g,j)=-sum_(h=1)^j L_h S_(g,j-h), S_(g,j)(sigma,0)=-f_j(sigma).
In the normalization x=c_g^2 sigma/2, y_can=c_g y its first field is
  S_(g,0)=-integral_R exp(iqx)Ai(q)
                          Ai(y_can+omega^2 q)/Ai(omega^2 q)dq,
with outgoing oscillatory wall trace and Fourier convention
f(x)=integral_R exp(iqx)fhat(q)dq.

The launch data are defined from these same coefficients. Set
  G_(g,j)=p_j+S_(g,j), W_(g,0)=Ai(c_g y-a_1)/Ai'(-a_1)^2,
  T_(g,0)=exp(-z E_(1,g)sigma)W_(g,0), R_(g,0)=G_(g,0)-T_(g,0).
For j>=1, with lower T and R already defined, put
  F_(g,j)=(2i)^(-1)exp(z E_(1,g)sigma)sum_(h=1)^j L_h T_(g,j-h),
  r_(g,j)=(2i)^(-1)sum_(h=1)^j L_h R_(g,j-h),
  B_(Q,g)=z(H_g-E_(1,g))|_(range Q_g),
  Q_g W_(g,j)^part=sum_(v=0)^(deg F_(g,j))
                      (-1)^v B_(Q,g)^(-v-1)Q_g partial_sigma^v F_(g,j),
  Pi_g W_(g,j)^part=integral_0^sigma Pi_g F_(g,j)(r)dr,
  T_(g,j)^part=exp(-z E_(1,g)sigma)W_(g,j)^part,
  A_(g,j)=exp(2z E_(1,g))Pi_g(G_(g,j)-T_(g,j)^part)(2)
           +integral_2^infinity exp(z E_(1,g)r)Pi_g r_(g,j)(r)dr,
  W_(g,j)=W_(g,j)^part+A_(g,j),
  T_(g,j)=exp(-z E_(1,g)sigma)W_(g,j), R_(g,j)=G_(g,j)-T_(g,j).    (native C2)
The polynomial-zero sum is zero. Each W_(g,j) is a polynomial
in sigma with normal profiles. W_(g,j)(0) below is its polynomial
value at zero; it is not the value of the full total field at sigma=0.

The fixed-shadow transport uses u in [0,L_sh]. Suppress g in the
following displayed recursion and use that path's curvature. Set
  c(u)=(2kappa(u))^(1/3), E(u)=a_1 c(u)^2,
  H_u=-partial_y^2+2kappa(u)y,
  phi_u(y)=sqrt(c(u))Ai(c(u)y-a_1)/Ai'(-a_1),
  Pi_u v=phi_u <phi_u,v>, Q_u=1-Pi_u.
H_u has the same Dirichlet domain {v in H^2:v(0)=0,yv in L2}.
This ground profile has L2 norm one. Put D_epsilon=partial_u-zE(u)/epsilon,
A=1+omega epsilon^2 kappa(u)y and define T_r=[epsilon^r]T_epsilon by
  T_epsilon=-omega^(-2)A^(-1)partial_y(A partial_y)
      +epsilon^(-2)(A^(-2)-1)-2i epsilon A^(-2)D_epsilon
      -epsilon^4 A^(-2)D_epsilon^2+i omega epsilon^3 kappa' y A^(-3)
      +omega epsilon^6 kappa' y A^(-3)D_epsilon.                    (native C3)
In particular T_0=-omega(H_u-E(u)) and T_1=-2i partial_u.
For a chosen finite order Q, define a_(g,j)=b_j phi_u+q_j,
q_j perpendicular to phi_u, by the following triangular procedure.
Start q_0=0. For n=1,...,Q+1 solve
  b_(n-1)'=-<phi_u,partial_u q_(n-1)>
        +(1/(2i))sum_(r=2)^n <phi_u,T_r a_(g,n-r)>,
  b_(n-1)(0)=<phi_0,W_(g,n-1)(0,.)>.                            (native C4)
After this integration, if n<=Q, define
  F_n=2i partial_u a_(g,n-1)-sum_(r=2)^n T_r a_(g,n-r),
  q_n=-omega^(-1)(H_u-E(u))^(-1)Q_u F_n.                         (native C5)
The inverse is only on the orthogonal complement, with zero
Dirichlet trace. Empty sums vanish. No q_(Q+1) is retained.
In particular
  a_(g,0)(u,y)=sqrt(c(u)/c_g)Ai(c(u)y-a_1)/Ai'(-a_1)^2,
  partial_y a_(g,0)(u,0)=c(u)^(3/2)/(Ai'(-a_1)sqrt(c_g)).         (native C6)

For the illuminated field let T(u)=X'(u), mu(u)=d.nu(u)<0,
a(u)=-mu(u), v(u)=d-2mu(u)nu(u), F(u,l)=X(u)+l v(u),
J_r(u,l)=a(u)+2kappa(u)l. The analytic inverse ray charts used
below are the branches equal to (u,l)=(s,0) at X(s). On them set
  psi(F(u,l))=d.X(u)+l,
  A_0^r(u,l)=-sqrt(a(u)/J_r(u,l)),
  A_j^r(u,l)=i/(2sqrt(J_r(u,l)))
            integral_0^l sqrt(J_r(u,v))Delta_x A_(j-1)^r(u,v)dv,
                                                        1<=j<=L_GO. (native C7)
The square roots continue the positive root at l=0, Delta_x
is the Euclidean Laplacian expressed through that inverse chart,
and the integrals stay in the local analytic chart. Their values
agree on overlaps. The reflected outgoing normal sign is
partial_nu psi(s,0)=a(s)>0.

Here are the finite fields and their cutoffs. Choose finite orders
Q,L_GO, positive constants D,H_norm and a fixed 0<delta<1/8, as provided
by the conclusion, and put
  rho_K=epsilon^(1-delta), Y_K=H_norm(log K)^(2/3), h_K=epsilon^2Y_K.
Fix smooth real chi_n,rho_b on [0,infinity), equal to one near
zero, with chi_n=1 on [0,1], and both zero on [2,infinity).
At either tangency, on -5rho_K<u<3D epsilon log K, define
  g_(g,Q)(u)=p_c(u,0)-E_g(u)sum_(j=0)^Q epsilon^j f_j(u/epsilon),
  B_(g,Q)(u,t)=rho_b(Kt)g_(g,Q)(u),
  mathcalS_g=E_g(u)chi_n(y/Y_K)sum_(j=0)^Q epsilon^j S_(g,j)(sigma,y)
                                                         -B_(g,Q),
  mathcalG_g=p_c+mathcalS_g.                                      (native C8)
The lift B_(g,Q) has zero wall normal derivative. On the illuminated
arc at distance at least rho_K/4 from either tangency, set
  S_GO(s,t)=chi_n(t/h_K)exp(iK psi(X(s)+omega t nu(s)))
                sum_(j=0)^L_GO K^(-j)A_j^r(X(s)+omega t nu(s)).       (native C9)
This definition is needed only for t<=2h_K, inside the inverse
ray charts; set it equal to zero above that range. On each complete
directed shadow arc define
  C_g(u,t)=chi_n(y/Y_K)
       exp(iK[d.g+u]-z N integral_0^u E(v)dv)
                         sum_(j=0)^Q epsilon^j a_(g,j)(u,y).      (native C10)
Fix a smooth beta_cut:R->[0,1], equal to one for x<=3/4 and zero for
x>=7/8, and set beta_g(s)=beta_cut(Gamma_g(s)/A_sh),
  C_sh=sum_(g=g_1,g_2) beta_g C_g.

Choose smooth cutoffs h_g on the boundary circle, supported in
the respective disjoint tangency charts, equal to one near g,
increasing from zero to one on -2rho_K<=u<=-rho_K on illumination,
and decreasing from one to zero on D epsilon log K<=u<=2D epsilon log K
on shadow. Take them constant outside these transition intervals
within their respective charts. Put h_I=1-h_(g_1)-h_(g_2) on I
and zero on shadow, and h_S=1-h_(g_1)-h_(g_2) on shadow and zero
on I. These are smooth because h_g=1 near the tangencies. Extend
each supported product by zero off its defining chart, and define
  S_M=h_I S_GO+sum_(g=g_1,g_2)h_g mathcalS_g+h_S(C_sh-p_c).       (native C11)
All uses of a path coordinate in this formula are on its specified
proper arc of the boundary circle. The plane is subtracted once
after summing the two shadow total fields.


### 3.2 Accepted coefficient bounds and a single acyclic choice

We use the complete finite-order bounds in fact_id f5e1683a4b201c5b,
proof Section 2 (LP2, LP3), Sections 3--6, and Section 9. Precisely, for
each fixed finite Q and fixed finite derivative/moment table there are
finite P,C and c_Q>0 such that every retained S_(g,j) obeys
    |partial_sigma^a partial_y^b S_(g,j)|
       <= C(1+|sigma|)^P exp(-c_Q y^(3/2)), y>=1,
with the analogous polynomial bound for 0<=y<=1. Normal L2 bounds
with all fixed polynomial moments follow as part of that accepted input.

For sigma>=2 the TOTAL coefficients, not merely the scattered ones, obey
    G_(g,j)=p_j+S_(g,j)
       =exp(-z a_1 c_g^2 sigma)W_(g,j)(sigma,y)+R_(g,j),
    ||(1+y)^v partial_y^b partial_sigma^a R_(g,j)||_2
       <=C(1+sigma)^P exp(-d_(2,g)sigma),
    d_(n,g)=(sqrt(3)/4)c_g^2 a_n,
    W_(g,0)=Ai(c_g y-a_1)/D_A^2.                         (N1)
Every W_(g,j) is polynomial in sigma with zero-Dirichlet decaying
normal profiles. The full higher-mode complement in (N1) includes
the first two normal derivatives used for a wall trace below.
The variable-curvature profiles a_(g,j), with all required fixed
u and y derivatives, have polynomial times exp(-c_Q y^(3/2))
bounds on the ENTIRE fixed directed shadow path. The reduced inverse
has the gap (a_2-a_1)min c(u)^2>0. The two local-to-shadow hierarchies
have the same complete finite Taylor polynomials, as proved in f5
Section 6.3 from their exact recursions and launch values.

The fixed parameters are chosen once in the following order.
The letter J continues to denote the fixed physical shadow arc,
not a construction order.

1. Fix eta,k,d,J, beta=pi/2, A_0=1, an admissible c_b and all smooth
   cutoff profiles (all with values in [0,1]) and the action mollifier. Set M=Gamma_*+2 and
   fix a reserve T>M+10.
2. Put Delta_d=min_g(d_(2,g)-d_(1,g))>0. Choose D so that
   D Delta_d>T+12, and fix C_D=3lambda max(kappa^(2/3))D+1.
3. Choose the finite Q so that (Q+1)/3>T+C_D+12. Form all native
   coefficients through this order. Let P be a finite common
   exponent for their needed glancing bulk remainders, wall normal
   derivatives, first tangential wall derivatives, the complete
   normal complement in (N1), and the exact incident wall-normal
   Taylor remainder proved in Section 6.1.
4. Choose one fixed
       0<delta<min(1/8,1/[2(P+1)]),
   and use rho_K=epsilon^(1-delta). Then fix L_GO with
   delta L_GO>T+12. Any larger polynomial exponent coming from
   these reflected coefficients will be denoted separately and
   will enter only a critical logarithm or the final threshold.
   It does not feed back into P,delta,Q.
5. Choose the fixed normal height H_norm large enough that all finitely
   many factors exp(-c_Q H_norm^(3/2)log K) absorb the reserved powers;
   Y_K=H_norm(log K)^(2/3), h_K=epsilon^2Y_K. The reflected normal
   cutoff has the stronger exp(-cK rho_K h_K) decay, so its
   polynomial losses impose no reverse condition on delta.
6. Finally enlarge one K_0 to satisfy all domain, chart, support,
   and absorption conditions. The hierarchy and cutoffs do not
   change thereafter. Only then choose the endpoints in Section 8
   from the complete coefficient ratio of this same w_M.

The native construction explicitly permits this enlargement of a
finite derivative table and smaller fixed delta. All logarithmic
powers are absorbed only after the finite orders are fixed.
In particular epsilon << D epsilon log K << rho_K << 1 and
2h_K+2/K<b_K/2 eventually. Its two glancing supports are disjoint.

For clarity the exhaustive native residual ledger retained in (P7) is:
the complete GO bulk, both lifted glancing bulks, both transported
shadow bulks, both illumination seams, both shadow seams, all normal
cutoffs and their full normal complements, and every terminal
branch cutoff. The exact scalar commutator is
    [P_K,h]v=-omega^(-2){2h_t v_t+(h_tt+A^(-1)A_t h_t)v}
             -2A^(-2)h_s v_s-A^(-2)h_ss v+A^(-3)A_s h_s v,
    A_t=omega kappa, A_s=omega kappa' t.                  (N2)
Thus curvature-derivative terms are retained. Where the outer normal
cutoff is differentiated, S_M=-h_S p_c exactly; S_M need not vanish
at the upper end, whereas U_c,V_M,e_K do. The exact source layer is
    s_c(s,t)=-integral_(boundary B_eta)(i/4)H_0^(1)(K R(s,Y,t))
                                      q_K(Y)ds_Y,
    R(s,Y,t)=sqrt([X(s)+omega t nu(s)-Y].[X(s)+omega t nu(s)-Y]),
with bilinear dot product and the continued branch of positive
imaginary part. Here q_K=partial_nu U_K is the actual full source.
The source in this formula and all its returns remain in (P7).
The two occurrences of [P_K,theta_K]p_c cancel only upon subtracting
the two exact equations. The native periodic inverse estimates that
entire difference, without a nonresonance condition on a lap series.

## 4. Internal canonical lemma: exact function and both complete real half-axes

Let Ai be the entire Airy solution of Ai''(z)=z Ai(z), normalized by
Ai(t)~t^(-1/4)exp(-2t^(3/2)/3)/(2sqrt(pi)) as real t tends to +infinity.
Let 0<a_1<a_2<... enumerate its negative zeros as Ai(-a_n)=0. Define

    omega=exp(i*pi/3), gamma=-i*omega=exp(-i*pi/6),
    D_n=Ai'(-a_n), b_n=1/|D_n|,
    nu_0=-Ai'(0)/Ai(0)=3^(1/3)Gamma(2/3)/Gamma(1/3)>0,
    beta_0=sqrt(6/7),
    c_star=1-(beta_0/2)(1+2/sqrt(3))>0,
    C_star=1+beta_0(1/sqrt(3)-1/2).

Here Gamma in the formula for nu_0 is Euler's gamma function. The physical curvature-action function Gamma is the one defined in the theorem.
Use the Fourier pair

    fhat(q)=(1/(2pi)) integral_R exp(-iqx)f(x)dx,
    f(x)=integral_R exp(iqx)fhat(q)dq.

For real x and y>=0 define the outgoing canonical total field by

    G_0(x,y)=exp(-ix^3/3+i*omega*x*y)
       -integral_R exp(iqx)Ai(q)Ai(y+omega^2*q)/Ai(omega^2*q)dq,
    F(x)=omega^(-1) partial_y G_0(x,0).                         (F1)

The Fourier integral at the wall and its normal derivative have their tempered
oscillatory meaning. Equivalently they are the limits with a Gaussian Fourier
regularizer. For y>0 the scattered integral converges absolutely; the wall
trace is obtained as y decreases to zero. Section 4.1 proves that the *combined*
normal derivative has an absolutely convergent outgoing contour representation.
No separate incident/scattered contour deformation is part of definition (F1).

Fix 0<theta<pi/6 and let C_theta travel from exp(i(pi-theta))*infinity to zero,
then from zero to positive real infinity. Define

    Psi(tau)=exp(-i*tau^3/3)
              integral_(C_theta) exp(-iq*tau)/Ai(omega^2*q)dq,
    Hcan(z)=(1/(2pi*i)) integral_(upward iR) exp(z*zeta)/Ai(zeta)d zeta.
                                                                    (F2)

Both define entire functions. The orientation of iR is from -i infinity to
+i infinity. The exact dictionaries are

    F(x)=(-i*omega/(2pi))exp(-ix^3/3)Psi(-x)
        =omega^(-1)Hcan(gamma*x).                                 (F3)

Thus the entire extension of F is fixed without a scalar ambiguity.

**A. Illuminated half-axis, with a stronger sector representation.** For t>0 put

    Theta_A(t)=sum_(n>=1) exp(-a_n*t),
    Q_can(s,t)=s^2*t+s*t^2+t^3/3.

For every complex s the following compensated integral converges and is entire:

    exp(s^3/3)Hcan(-s)
      =s+nu_0+integral_0^infinity Theta_A(t)[1-exp(-Q_can(s,t))]dt.     (F4)

The two terms in the bracket are never integrated separately. On
|arg s|<=pi/4, including s=0, it follows that

    Re[exp(s^3/3)Hcan(-s)] >= nu_0+Re s.

In particular, for every real x<=0,

    Re[omega*exp(ix^3/3)F(x)] >= nu_0+(sqrt(3)/2)|x|,
    |F(x)| >= c_minus(1+|x|),
    c_minus=min(nu_0,sqrt(3)/2)>0.                             (F5)

There is a finite constant C_minus such that |F(x)|<=C_minus(1+|x|) there.
The illuminated matching asymptotic is

    F(x)=exp(-ix^3/3)[2ix+O(|x|^(-2))], x -> -infinity.        (F6)

No numerical root search or finite-interval enclosure is needed for (F5).

**B. Entire shadow half-axis, including its endpoint.** For every real x>=0,

    Re[omega*exp(gamma*a_1*x)F(x)] >= c_star*b_1,
    c_star*b_1*exp(-sqrt(3)*a_1*x/2) <= |F(x)|
       <= C_star*b_1*exp(-sqrt(3)*a_1*x/2).                    (F7)

In particular F has no real zeros. More generally, the real-part bound in
(F7) holds for exp(a_1*z)Hcan(z) on |arg z|<=pi/6, including z=0.

### 4.1 Combine the normal terms before rotating the reciprocal integral

Put A(q)=Ai(q), B(q)=Ai(omega^2*q), f(x)=exp(-ix^3/3). Since omega^6=1,
A and B satisfy the same equation v''=qv. The Airy initial values give

    A(0)A'(0)=-1/(2pi*sqrt(3)),
    A'B-AB'=A(0)A'(0)(1-omega^2)=i*omega/(2pi).               (F8)

The initial values used here are Ai(0)=1/(3^(2/3)Gamma(2/3)) and
Ai'(0)=-1/(3^(1/3)Gamma(1/3)); Euler's reflection formula supplies their
product. These are the standard initial values, not a choice of incident phase.
The standard Airy Fourier identity with the convention above is

    integral_R exp(iqx)Ai(q)dq=f(x).

Distributional integration by parts gives ix*f=-integral exp(iqx)A'(q)dq.
Since omega^(-1)=-omega^2, the other normal term in (F1) is
+integral exp(iqx)A(q)B'(q)/B(q)dq. Consequently their sum is exactly

    F(x)=(-i*omega/(2pi)) integral_R exp(iqx)/B(q)dq.           (F9)

The outgoing distribution on the right equals its contour deformation to
C_theta. Indeed B has poles in its reciprocal only at q=omega*a_n, all on
arg q=pi/3. Rotating the negative end to arg q=pi-theta crosses none.
The Airy sector expansion makes the reciprocal decrease as
C|q|^(1/4)exp(-c|q|^(3/2)) on the rotated negative end and on the positive end.
The real negative-end integral is oscillatory with amplitude O(|q|^(1/4))
and phase derivative comparable to |q|^(1/2); its integrated endpoint is
O(|q|^(-1/4)). More explicitly, multiply the combined integrand by
exp(-h*q^2), h>0, and rotate. Since theta<pi/6, Re(q^2)>=|q|^2/2 on
the connecting sector, so this regularizer decays there. The connecting
arcs vanish, and dominated convergence on C_theta permits h to decrease
to zero. Its original real-line limit is the outgoing Fourier distribution.
Polynomial derivatives are interpreted distributionally
before the convergent contour is used. This proves the first equality in (F3).

Under zeta=omega^2*q the contour starts with argument -pi/3-theta and ends
with argument 2pi/3. Rotating these ends respectively to -pi/2 and pi/2
crosses no negative real Airy zero. Both connecting sectors have uniform
reciprocal Airy decay. The Jacobian and phase are

    (-i*omega/(2pi))*omega^(-2)=omega^(-1)/(2pi*i),
    i*omega^(-2)=gamma.

This proves the second equality in (F3), with the upward orientation in (F2).
Along zeta=iv,

    |1/Ai(iv)| <= C(1+|v|)^(1/4)exp(-c|v|^(3/2)).

Thus Hcan and every derivative are uniformly absolutely convergent on compact
z-sets, and Hcan is entire. The same holds for the C_theta integral and Psi.
This argument never deforms the two original normal contributions separately.

### 4.2 Complete Airy spectrum and an integrable normal trace

For clarity write L_A=-partial_y^2+y for the positive self-adjoint Dirichlet
operator on L2(0,infinity), with domain

    {v in H2(0,infinity): v(0)=0 and yv in L2}.

Its quadratic form is integral(|v'|^2+y|v|^2)dy. Form-bounded sequences have
uniformly small L2 tails, because the tail beyond R is at most R^(-1) times
the form. Rellich compactness on finite intervals then gives compact resolvent.
An L2 solution of L_A v=a v is a multiple of Ai(y-a); the other Airy solution
grows. Hence its complete simple eigenvalue list is precisely a_n, and

    phi_n(y)=Ai(y-a_n)/D_n,
    ||phi_n||_2=1, phi_n(0)=0, phi_n'(0)=1.                   (F10)

The norm follows by integrating the derivative of
Ai'(y-a_n)^2-(y-a_n)Ai(y-a_n)^2, which equals -Ai(y-a_n)^2.

Several bounds needed for convergence can be established without root tables.
Put f_*(t)=Ai(-t), t>=0, and

    E_A(t)=f_*'(t)^2+t*f_*(t)^2, E_A'(t)=f_*(t)^2.               (F11)

At t=a_n, E_A(a_n)=D_n^2. Thus |D_n| strictly increases and D_1>0, with
D_n=(-1)^(n-1)|D_n|. If 0<=y<=a_n, (F11) gives
|Ai'(y-a_n)|<=|D_n|. If y>=a_n, Ai'(y-a_n) is negative with decreasing
absolute value, so its absolute value is at most |Ai'(0)|<=|D_n|. Therefore

    sup_(y>=0)|phi_n'(y)|<=1.                                (F12)

For the eigenvalue count, on any interval between consecutive zeros lying
in [0,A], normalize the solution to have derivative 1 at its left zero and
to be positive until its right zero. Duhamel comparison with Y''+AY=0
shows that the next zero cannot occur before pi/sqrt(A): the sine kernel
and (A-t)Y are nonnegative up to that distance, and the free sine is positive
strictly before it. Applying this to the n-1 gaps before a_n gives

    a_n >= [pi(n-1)]^(2/3), n>=2.                            (F13)

Let rho_0(y)=Ai(y)/Ai(0), which belongs to L2 and has rho_0(0)=1. It is not
in the Dirichlet domain. Green integration, with its endpoint retained, gives

    a_n <phi_n,rho_0>=phi_n'(0)rho_0(0)=1.

The inner product is the ordinary real integral in this calculation. Consequently
for Re v>0,

    e^(-v L_A)rho_0=sum_n e^(-a_n*v)phi_n/a_n,
    B_0(v):=partial_y(e^(-v L_A)rho_0)(0)
           =sum_n e^(-a_n*v)/a_n,
    -B_0'(v)=Theta_A(v):=sum_n e^(-a_n*v).                      (F14)

The derivative series converges uniformly in y on every Re v>=r>0 by (F12).
From (F13), comparison with the elementary integrals after u=n^(2/3) gives,
for 0<t<=1,

    B_0(t)<=C t^(-1/2), Theta_A(t)<=C t^(-3/2).                 (F15)

For real t>=1 both are at most C exp(-a_1*t/2).
On each fixed sector |arg v|<=theta_0<pi/2 the small-time bounds hold
with |v| in place of t and a sector-dependent constant. The large-time
bound is C_(theta_0) exp(-c_(theta_0)|v|), where one may take
c_(theta_0)=a_1 cos(theta_0)/2>0. This follows by bounding each complete
sum by its value at Re v>=|v|cos(theta_0). No sector-independent
large-time exponent is asserted.
Also |partial_y(e^(-v L_A)rho_0)(y)|<=B_0(Re v) for every y>=0.
All these are complete sums. In particular B_0's singularity at zero is
integrable, although Theta_A's is not.

### 4.3 Exact causal lift, time rotation, and compensated heat trace

We next identify the full scattered field, rather than assuming a new selector.
For real x define the L2-valued function

    S(x,.)=-f(x)rho_0
           +integral_0^infinity e^(-gamma*t*L_A)f'(x-t)rho_0 dt.
                                                                    (F16)

The integral converges in L2: f' grows only quadratically and the semigroup
decays exponentially. Its wall derivative also converges, uniformly on compact
x-sets and locally uniformly in y>=0, by (F12)-(F15). Its integral term has
zero wall trace. This last assertion also follows from (F12): subtracting the
wall value of each eigenfunction bounds it by y*B_0(Re(gamma*t)), integrable
in t after multiplication by f'(x-t).

Take its Fourier transform as an L2-valued tempered distribution. The transform
of the integral is iq*(gamma*L_A+iq)^(-1)rho_0 times Ai(q). Therefore

    Shat(q,.)=-Ai(q)[rho_0-iq*(gamma*L_A+iq)^(-1)rho_0].         (F17)

The bracket has wall value 1 and satisfies

    (L_A+omega^2*q)v=0,

because iq/gamma=omega^2*q, L_A rho_0=0 as a differential expression, and
the resolvent term has zero Dirichlet trace. Its normally decaying solution is
Ai(y+omega^2*q)/Ai(omega^2*q). The denominator cannot vanish for real q.
Equation (F17) is exactly the scattered term of (F1). This proves (F16) for the
specified original field and also checks the time-selector normalization in
fact_id f5e1683a4b201c5b, clause C1, after sigma=2x at c_g=1.

Let p(z)=exp(z^3/3). Since f(x)=p(gamma*x), differentiating the complete
field at the wall using (F16) yields, with z=gamma*x,

    Hcan(z)=-z*p(z)+nu_0*p(z)
         +integral_(gamma R+) B_0(v)p'(z-v)dv.                (F18)

The change of variable is v=gamma*t. The factor gamma from f' cancels
its Jacobian. Equality to Hcan follows independently from (F3). Thus there is
neither an omitted 2pi factor nor a leftover gamma multiplying the integral.

Now let x=-r, r>=0, and s=gamma*r=-z. Rotate v from gamma R+ to R+ inside
the sector -pi/6<=arg v<=0. On this sector, s+v has argument in the same
interval. Hence Re((s+v)^3)>=0 and

    |p'(-s-v)|=|(s+v)^2 exp(-(s+v)^3/3)| <= (r+|v|)^2.

The large closing arc therefore contributes at most
C R(r+R)^2 exp(-cR), tending to zero. On the small closing arc the bound
B_0(v)=O(|v|^(-1/2)) makes the integral O(delta^(1/2)(r+delta)^2).
There are no poles inside this time sector. We have proved

    Hcan(-s)=(s+nu_0)exp(-s^3/3)
          +integral_0^infinity B_0(t)p'(-s-t)dt              (F19)

on the entire illuminated ray, including r=0. This is a rotation of an
integrable boundary-trace kernel after the exact field has been identified.
It is not a continuation of the divergent shadow residue series.

Integrate by parts only after forming

    Q_0(t)=p(-s-t)-p(-s), Q_0'(t)=-p'(-s-t).

Near zero, B_0(t)Q_0(t)=O(t^(1/2)); at infinity the product tends to zero.
Since B_0'=-Theta_A, the integral in (F19) equals

    integral_0^infinity Theta_A(t)[p(-s)-p(-s-t)]dt.

After division by exp(-s^3/3), this is (F4). Its right-hand side is entire:
on compact s-sets the compensated bracket is O(t) near zero, and for large
t the cubic term dominates every quadratic and linear term uniformly. The
identity theorem extends the equality from the illuminated ray to all s.

If |arg s|<=pi/4, then

    Re Q_can(s,t)=(Re s^2)t+(Re s)t^2+t^3/3 >= t^3/3,
    Re[1-exp(-Q_can(s,t))]
       =1-exp(-Re Q_can(s,t))*cos(Im Q_can(s,t)) >= 1-exp(-t^3/3)>0.

Since Theta_A(t)>0, (F4) proves A's real-part bound. For s=-gamma*x with
x<=0, s^3=i*x^3 and Re s=(sqrt(3)/2)|x|. Multiplication by omega and the
cubic phase in (F3) gives exactly (F5). The strict positivity of nu_0 is an
initial-value fact, not a numerical approximation.

An upper growth bound also follows directly. On the illuminated ray Re Q_can>=0,
so |1-exp(-Q_can)|<=min(|Q_can|,2). For r=|s|>=1, split the integral at t=r^(-2)
and use Theta_A(t)<=C t^(-3/2). On the small interval use
|Q_can|<=r^2*t+r*t^2+t^3/3; the resulting integral is at most C r. On the
remaining interval use the bound 2, again giving at most C r. Compact r
are handled by the convergent integral. This proves the upper bound in A.

### 4.4 Illuminated matching with a controlled remainder

This also fixes the illuminated matching phase. Section 6 proves the stronger complete-field seam comparison directly from the residual.
For Re zeta_0>0 the same Dirichlet resolvent calculation, now with
rho_0-zeta_0*(L_A+zeta_0)^(-1)rho_0, gives

    -Ai'(zeta_0)/Ai(zeta_0)
       =nu_0+zeta_0 sum_n 1/[a_n(a_n+zeta_0)]
       =nu_0+integral_0^infinity Theta_A(t)(1-exp(-zeta_0*t))dt. (F20)

All sums in (F20) are absolutely convergent by (F13). Set s=gamma*r, r>=1,
so Re s^2=r^2/2, and subtract (F20) with zeta_0=s^2 from (F4). This gives

    exp(s^3/3)Hcan(-s)=s-Ai'(s^2)/Ai(s^2)+I(s),
    I(s)=integral_0^infinity Theta_A(t)exp(-s^2*t)
                           [1-exp(-s*t^2-t^3/3)]dt.

Since Re(s*t^2+t^3/3)>=0, (F15) implies the actual bound

    |I(s)| <= C integral_0^infinity
            t^(-3/2) exp(-r^2*t/2)(r*t^2+t^3/3)dt
            <= C_1*r^(-2)+C_2*r^(-5).                       (F21)

The standard sector expansions of Ai and Ai' at arg(s^2)=-pi/3 give
-Ai'(s^2)/Ai(s^2)=s+O(r^(-2)), with a bounded remainder for all sufficiently
large r. They apply strictly inside their |arg z|<=pi-delta range. Together
with (F21), this proves (F6), with an actual remainder estimate, rather than
formal term matching. If an explicit finite threshold is wanted it can be
specified from these sector-error constants; no such threshold is needed
to cover a missing interval because (F5) already holds everywhere.

### 4.5 Complete shadow closure, derivative ratio, and Abel bound

For Re z>0 close the upward imaginary-axis integral in (F2) to the left.
Here are estimates for the whole closure. Choose R_j tending to infinity by

    (2/3)R_j^(3/2)+pi/4=pi/2+j*pi,

and use the rectangle with real coordinates -R_j and 0 and imaginary
coordinates -R_j and R_j. On its horizontal sides, the principal argument
of zeta is in [pi/2,3pi/4] or its negative. The Airy sector expansion gives

    |1/Ai(zeta)| <= C R_j^(1/4)exp(-c R_j^(3/2)).

This dominates the factor exp(z*zeta) uniformly for z in any compact set.
On the left side write zeta=-R_j+iv and w=R_j-iv. The oscillatory Airy
expansion, uniform on |arg w|<=pi/4, has the form

    Ai(-w)=pi^(-1/2)w^(-1/4)
       [sin(Phi(w))+O(R_j^(-3/2)exp(|Im Phi(w)|))],
    Phi(w)=(2/3)w^(3/2)+pi/4.                                (F22)

For |v|<=R_j^(-1/2), Re Phi(w) differs from pi/2+j*pi by O(R_j^(-3/2));
its imaginary part is bounded. Thus the sine has a uniform positive modulus.
For R_j^(-1/2)<=|v|<=R_j,

    |Im Phi(R_j-iv)|>=sqrt(R_j)|v|,

as follows by differentiating in v and using Re sqrt(R_j-iv)>=sqrt(R_j).
The inequality |sin(a+ib)|>=|sinh b| now dominates the error in (F22).
Both regions give, for some fixed c,C>0,

    |1/Ai(-R_j+iv)| <= C R_j^(1/4)exp(-c sqrt(R_j)|v|).        (F23)

In particular the left line contains no pole for all sufficiently large j.
If z stays in a compact subset of Re z>0, its whole left-edge integral has
absolute value at most

    C R_j^(1/4)exp(-R_j Re z)
      integral_(-R_j)^(R_j)exp[-(c sqrt(R_j)-|Im z|)|v|]dv
      <= C_z R_j^(-1/4)exp(-R_j Re z),

which tends to zero. The top and bottom integrals are bounded by a polynomial
times exp(-c R_j^(3/2)+C_z R_j), also tending to zero. Residue orientation
is positive. Every enclosed simple pole contributes exp(-a_n*z)/D_n, so

    Hcan(z)=sum_(n>=1)exp(-a_n*z)/D_n, Re z>0.                  (F24)

Absolute locally uniform convergence follows from (F13) and b_n<=b_1. This
also checks the exact shadow launch: F(x)=omega^(-1)sum exp(i*omega*a_n*x)/D_n
for x>0. The residues involve D_n, not D_n squared.

We now prove the required quantitative two-root ratio without a table.
With f_* as in (F11), put xi=2t^(3/2)/3 and v(xi)=t^(1/4)f_*(t). Direct
differentiation yields

    v''+(1+5/(36xi^2))v=0.

Define a continuous Pruefer angle by v=R sin(theta_0), v'=R cos(theta_0).
Near zero v is a positive constant times xi^(1/6), hence theta_0 tends to
zero (indeed theta_0~6xi). Its derivative satisfies

    theta_0'=1+[5/(36xi^2)]sin(theta_0)^2.

It exceeds 1 away from the discrete zeros. The second zero has angle 2pi,
so its xi coordinate is strictly less than 2pi. Therefore

    a_2^(3/2)<3pi.                                         (F25)

The same reasoning for the nth zero gives a_n^(3/2)<3pi*n/2. In particular
sum_n 1/a_n diverges, so Tonelli's theorem shows that Theta_A is not integrable
at zero. The compensation in (F4) is essential, rather than just convenient.

Normalize f_* on [a_1,a_2] so Y(a_1)=0, Y'(a_1)=1, Y>0 inside. With
b=a_2, its Duhamel equation is

    Y(a_1+tau)=sin(sqrt(b)*tau)/sqrt(b)
       +integral_0^tau sin(sqrt(b)*(tau-r))/sqrt(b)
                       *(b-a_1-r)*Y(a_1+r)dr.

If a_2-a_1<pi/sqrt(b), evaluation at its first zero contradicts positivity
of the first term and nonnegativity of the integral. Thus the gap is at
least pi/sqrt(b), and on that initial subinterval
Y(a_1+tau)>=sin(sqrt(b)*tau)/sqrt(b). Integrating (F11) then gives

    D_2^2/D_1^2-1=integral_(a_1)^(a_2)Y(t)^2dt
       >=pi/(2a_2^(3/2))>1/6,
    b_2/b_1<sqrt(6/7).                                     (F26)

Define the right-continuous partial sum

    A_sum(u)=sum_(a_n-a_1<=u)1/D_n, u>=0.

The signs alternate starting positive, and magnitudes decrease strictly by
(F11). Thus b_1-b_2<=A_sum(u)<=b_1 for every u>=0. Termwise integration in
Re z>0, justified by the absolute series, gives

    exp(a_1*z)Hcan(z)=z integral_0^infinity exp(-z*u)A_sum(u)du.

For m=b_1-b_2/2 this yields the disk estimate

    |exp(a_1*z)Hcan(z)-m| <= (b_2/2)*|z|/Re z.                 (F27)

On |arg z|<=pi/6 the real part is at least
b_1-(b_2/2)(1+2/sqrt(3)), which is at least c_star*b_1 by (F26).
The modulus is at most b_1+(1/sqrt(3)-1/2)b_2<=C_star*b_1.
The positive constant is checked exactly:

    [(beta_0/2)(1+2/sqrt(3))]^2=1/2+2sqrt(3)/7<1,

because 48<49. Continuity of the entire Hcan supplies z=0. Substituting
gamma*x proves (F7). No limit of (F24) with Re z<0 was used anywhere.

## 5. Full-action pointwise error from the entire residual

This internal argument upgrades the accepted full residual (P7) and H^2 interface (P9). It does not assume a pointwise consequence of the native L2 wall estimate.

### 5.1 Smooth weight on the full boundary circle

Let x be the curvature-action coordinate, dx/ds=kappa^(2/3), on the circle of length integral kappa^(2/3)ds. The illuminated arc has a connected image I_a. Its distance function d_(I_a) on that circle is nonnegative, 1-Lipschitz, zero on illumination, and equals min(S_1,S_2) in shadow.

Periodically convolve it with a nonnegative smooth unit-mass mollifier of width N^(-1), obtaining d_N. The bounded weak first derivative gives

    |d_N-d_(I_a)|<=C/N, |d_N'|<=1, |d_N''|<=CN.

Set

    Phi_K(s)=(1-delta_K)lambda N d_N(x(s)).

The chain rule, including the derivative of kappa^(2/3), gives

    |Phi_K-(1-delta_K)N Gamma|<=C,
    |Phi_K'|<=(1-delta_K)lambda N kappa^(2/3),
    |Phi_K''|<=C_0 N^2,                                    (P10)
    exp(Phi_K)<=C exp(N Gamma),
    exp(N Gamma-Phi_K)<=C K^(A_0 Gamma_*).

One constant C_0 works for all sufficiently large K. This construction treats both tangencies and the action tie; it never differentiates the nonsmooth minimum twice.

The c_b already fixed in Section 3.2 is chosen to satisfy c_b<=b_0, c_b<=1, C_*c_b<=1/8 and the native f5 admissible range. Since delta_K N=A_0 log K, all the hypotheses of (P9) hold for sufficiently large K, including the positive energy margin. Define v_K=exp(Phi_K)e_K. Equations (P7), (P9), (P10) yield

    ||v_K||_(H^2(C_(b_K)))
          <=C_M delta_K^(-1)K^(2/3-M).                     (P11)

The exponential multiplier preserves both zero end traces and periodicity. No part of the source or forcing domain was restricted.

### 5.2 The correctly scaled H^(1/2) trace

Here is an explicit fixed-width trace argument. On the circle of length 2pi use Fourier norms

    ||f||_(H^r)^2=2pi sum_(n in Z)(1+n^2)^r |fhat(n)|^2.

For a scalar function h on [0,1] and a>=1, averaging the fundamental-theorem estimate over [0,1/a] gives

    a|h(0)|^2
        <=2a^2 integral_0^1 |h|^2+2 integral_0^1 |h'|^2.

Apply this to each tangential Fourier coefficient of a function G(s,tau), with a=(1+n^2)^(1/2), and sum. The resulting fixed-cylinder trace is

    ||G(.,0)||_(H^(1/2))<=C||G||_(H^1((R/2pi Z)x(0,1))).

For v in H^2(C_b), 0<b<=1, take G(s,tau)=v_t(s,b tau). Change variables exactly:

    ||G||_(H^1)^2
       =b^(-1)(||v_t||_2^2+||v_st||_2^2)+b||v_tt||_2^2
       <=b^(-1)||v||_(H^2(C_b))^2.

Thus

    ||v_t(.,0)||_(H^(1/2))<=C b^(-1/2)||v||_(H^2(C_b)).     (P12)

There is no unidentified dependence on b. Because Phi_K is independent of t, (P7) gives

    f_K:=exp(Phi_K)(w_K-w_M)=omega^(-1)K^(-1)v_(K,t)|_0.

Combining (P11), (P12), b_K=c_b delta_K and delta_K=A_0 log K/N proves

    a_K:=||f_K||_(H^(1/2))
       <=C_M K^(-1)b_K^(-1/2)delta_K^(-1)K^(2/3-M)
       <=C_M K^(1/6-M)(log K)^(-3/2).                      (P13)

The rotation factor omega^(-1) has modulus one. H^(1/2) has not been embedded into C^0.

### 5.3 Coarse H^1 control of the complete actual and finite currents

The only direct external high-frequency input is the following precise clause of Dominguez--Graham--Smyshlyaev, A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering, Numerische Mathematik 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Theorem 5.4, equation (5.16), n=0,1:

For a fixed simple convex C-infinity planar contour of nonvanishing curvature, the actual normal derivative v of the sound-soft total field for coefficient-one incidence exp(iK alpha.x), with outward normal, can be written, in a fixed parametrization proportional to arclength, as

    v(gamma(theta),K)=K V(theta,K)exp(iK alpha.gamma(theta)).

For n=0 and n=1 there are constants C_n, independent of theta and sufficiently large K, such that |partial_theta^n V|<=C_n.

This is the normal derivative of the actual exterior total field: DGS07 Sections 2 and 5, especially (2.1)--(2.4), (5.1), fix that meaning. It is not a density of a chosen incoming field, not the numerical Galerkin solution, and not their circular-domain coercivity result. The formal published text and the proof of Theorem 5.4 were read. The proof derives these two bounds from its complete wall expansion, the bounds |Psi(tau)|<=C(1+|tau|), |Psi'(tau)|<=C, and an arbitrarily accurate remainder. Our body has exactly the required fixed positive-curvature geometry. Its perimeter is 2pi, so a translated proportional-arclength parameter is the same arclength parameter used here.

Applying the clause with alpha=d gives, after differentiating the original carrier,

    ||w_K||_(H^1(boundary B_eta))<=C(1+K).                  (P14)

We also need the whole finite approximation, not only its two central-shadow terms. There exists a finite exponent P_M with

    ||w_M||_(H^1(boundary B_eta))<=C_M K^(P_M).              (P15)

Here are the checks in the three parts of native G3.

* On illumination, the finite analytic reflected amplitudes and their needed derivatives have fixed inverse powers of a=-d.nu. Their support has a>=c rho_K, where the native rho_K=K^(-(1-delta)/3) and its fixed construction parameter delta is chosen after the finite coefficient order. Each inverse power, the carrier derivatives, and the cutoff derivatives cost a fixed power of K.
* In the glancing patches, |sigma| is at most a fixed multiple of K^(delta/3)+log K. The native finite Poisson coefficients have polynomial bounds in sigma for every fixed derivative, including the wall derivatives needed for the current and its first s derivative. Conversion between sigma,y and s,t, the original carrier, and the finitely many cutoffs again cost fixed powers of K. The exact wall lift has zero normal derivative.
* On the shadow portions, every retained profile and its needed s derivatives are bounded on a fixed path. The attenuation factor has modulus at most one. Differentiating either original optical carrier costs O(K), and differentiating its Airy action costs O(N). The complete branch and partition cutoffs have only polynomial costs.

These are precisely the finite coefficient bounds established in f5 proof Sections 2, 4, 6 and 9. They include all glancing, illuminated and shadow terms. The exponent P_M may depend on the fixed construction order, and no uniformity in M is asserted or needed.

Since |Phi_K'|<=CN and exp(Phi_K)<=C exp(N Gamma_*), the product rule with (P14), (P15) gives a finite exponent Q_M such that

    b_K^hi:=||f_K||_(H^1)
             <=C_M exp(N Gamma_*)K^(Q_M).                 (P16)

This is allowed to be exponentially large. It will enter only a logarithm.

### 5.4 Critical Fourier inequality and exact-action recovery

For f in periodic H^1, split its absolutely convergent Fourier series at an integer R>=2. Cauchy--Schwarz on the two parts gives

    ||f||_infinity
       <=C||f||_(H^(1/2))sqrt(1+log R)
                          +C||f||_(H^1)R^(-1/2).           (P17)

Indeed the squared reciprocal weights on the low modes sum as sum_(|n|<=R)(1+n^2)^(-1/2)<=C(1+log R), while the high-mode sum of (1+n^2)^(-1) is at most C/R.

If a=||f||_(H^(1/2)) is nonzero and b=||f||_(H^1), choosing R comparable to 2+(b/a)^2 gives

    ||f||_infinity<=C a sqrt(1+log(1+b/a)).                 (P18)

If a=0 then f=0. There is no need for a lower bound on a. For example, the function a sqrt(1+log(1+b/a)) is increasing in both positive variables: its derivative in a is

    sqrt(L)-b/[2(a+b)sqrt(L)]>0,  L=1+log(1+b/a)>=1.

Alternatively choose R using upper bounds for a and b in (P17).

Insert (P13), (P16). All orders are fixed, so the logarithm is bounded by

    C_M[1+N Gamma_*+(M+Q_M+1)log K]<=C_M N

after increasing the single large-K threshold. Its square root costs at most C_M K^(1/6). Therefore

    ||f_K||_infinity
          <=C_M K^(1/3-M)(log K)^(-3/2).

The last comparison in (P10) yields the full-wall estimate

    ||exp(N Gamma)(w_K-w_M)||_infinity
       <=C_M K^(A_0 Gamma_*+1/3-M)(log K)^(-3/2).           (P19)

This is a conclusion of the present internal proof, not a new interpretation of a native L2 statement. It preserves the exact action after a known polynomial loss. The already selected A_0=1 and M=Gamma_*+2 give

    ||exp(N Gamma)(w_K-w_M)||_infinity
                  <=C_M K^(-5/3)(log K)^(-3/2)=o(K^(-1)). (P20)

The dependence of Q_M on M does not create a circular choice: it changes constants and the final threshold through a logarithm, not the power of K in (P19).

## 6. The complete physical complement, with both complex seams

This section proves (T1) using the SAME w_M fixed in Section 3.
In particular no finite coefficient or endpoint sequence is reselected.
The canonical estimates are the internally proved (F5) and (F7), with
    c_minus=min(nu_0,sqrt(3)/2)>0, c_plus=c_star/|D_1|>0.
They are conclusions of Section 4, not premises.

### 6.1 Exact local normal value and the retained incident remainder

At tangency g use the native arclength u increasing into shadow.
At g_1, du/ds=+1; at g_2, du/ds=-1. Both have X_g'(0)=d and
    d.nu_g(u)=kappa_g(0)u+O(u^2).
Put
    sigma=u/epsilon, y_o=t/epsilon^2,
    c_g=(2kappa_g(0))^(1/3), x=c_g^2 sigma/2, y=c_g y_o,
    E_g(u)=exp(iK[d.g+u]).
Here c_1=(2/(1-8eta))^(1/3) and
c_2=(2/(1+8eta))^(1/3). Since c_g^6/24=kappa_g(0)^2/6
and c_g^3/2=kappa_g(0), the leading incident envelope p_0
in Section 3 becomes exactly exp(-ix^3/3+i omega x y).
The scattered field becomes precisely the Fourier field in (F1).
The physical normalized normal derivative is
    omega^(-1)K^(-1)partial_t
       =epsilon omega^(-1)partial_(y_o).
Consequently the leading current at EACH tangency is
    j_(g,0)(u,K)=epsilon c_g E_g(u) F(c_g^2 sigma/2).       (W1)
Reversing the second tangential coordinate has not reversed the
material-to-fluid normal; there is no second minus sign in (W1).

The exact finite glancing field is mathcalG_g=p_c+mathcalS_g,
not the finite Taylor sum of its incident part. Both the normal
cutoff and bottom lift have zero normal derivative at the wall.
Writing G_(g,j)=p_j+S_(g,j), its wall current is exactly
    j_g=epsilon omega^(-1)E_g
        [sum_(j=0)^Q epsilon^j partial_(y_o)G_(g,j)(sigma,0)
                              +r^p_(g,Q)(epsilon,sigma)],       (W2)
where
    r^p_(g,Q)=partial_(y_o)p_epsilon(sigma,0)
              -sum_(j=0)^Q epsilon^j partial_(y_o)p_j(sigma,0),
    partial_(y_o)p_epsilon(sigma,0)
       =i omega epsilon^(-1)[d.nu_g(epsilon sigma)]
          exp(i epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma]).
                                                               (W3)

Here is a uniform real-parameter Taylor proof of its needed bound.
The functions epsilon^(-1)d.nu_g(epsilon sigma) and
epsilon^(-3)[d.X_g(epsilon sigma)-d.g-epsilon sigma] have
removable singularities at epsilon=0. Indeed d.nu_g(0)=0,
d.X_g'(0)=1 and d.X_g''(0)=0. Taylor's integral formula and
fixed geometric derivative bounds give, for every fixed r,
bounds C_r(1+|sigma|)^(r+1) and C_r(1+|sigma|)^(r+3)
for their rth epsilon derivatives. The second expression is real
on the real wall, so its exponential has modulus one.
Repeated differentiation produces only a finite polynomial in
sigma. Taylor's integral remainder therefore yields
    |r^p_(g,Q)|<=C epsilon^(Q+1)(1+|sigma|)^P.              (W4)
The same reasoning includes the finite derivatives placed in
the table of Section 3.2. No exponential cost in |sigma| appears.
The estimate is uniform while |epsilon sigma| lies in a fixed
tangency chart. This covers both growing windows actually used.

For later use the complete finite wall decomposition is
    w_M=h_I j_GO+sum_g h_g j_g+h_S sum_g beta_g Z_g,        (W5)
where
    j_GO=omega^(-1)K^(-1)partial_t(p_c+S_GO)|_0,
    Z_g=epsilon B_g(u,epsilon) E_g(u)
                  exp(-z N integral_0^u E(v)dv),
    B_g=sum_(j=0)^Q epsilon^j omega^(-1)partial_y a_(g,j)(u,0),
    E(v)=a_1(2kappa_g(v))^(2/3), z=-i omega/2.
This is (P8) on J and the entire native G3 elsewhere. Every cutoff
is real, nonnegative and bounded, and h_I+h_1+h_2+h_S=1.
The two original carriers and every finite coefficient are retained.

### 6.2 Growing illuminated and shadow glancing windows

On -2rho_K<=u<=0, Gamma=0 and |sigma|<=2epsilon^(-delta).
The full-real LP2 bounds in Section 3.2 control every scattered
wall coefficient. The incident coefficients are derivatives at
epsilon=0 of (W3), so they too have finite polynomial growth.
Using the same finite P and delta P<1/2, (W2)--(W4) give
    |sum_(j=1)^Q epsilon^j partial_(y_o)G_(g,j)+r^p_(g,Q)|
       <=C epsilon(1+|sigma|)^P
          +C epsilon^(Q+1)(1+|sigma|)^P
       =O(epsilon^(1-delta P))=o(1).                      (W6)
By (F5) and (W1) the whole leading modulus is at least
c epsilon(1+|sigma|). Subtracting the error in (W6) proves
    |j_g(u,K)|>=c epsilon(1+|sigma|)
                    >=c'(epsilon+|u|), -2rho_K<=u<=0.    (W7)
Thus no finite illuminated interval is left unexamined.

A different estimate is essential on the shadow side. From (N1),
for sigma>=2 all TOTAL coefficients have
    G_(g,j)=exp(-z a_1c_g^2 sigma)W_(g,j)+R_(g,j),
    ||partial_(y_o)R_(g,j)||_2
          +||partial_(y_o)^2R_(g,j)||_2
       <=C(1+sigma)^P exp(-d_(2,g)sigma).                  (W8)
If h,h' are in L2(0,infinity), integration of (|h|^2)' to a
sequence tending to infinity on which h tends to zero gives
|h(0)|^2<=2||h||_2||h'||_2. Apply this to
h=partial_(y_o)R_(g,j). Thus (W8) controls its full wall
normal derivative; it is not a finite-pole approximation.
The polynomial W_(g,j) and its decaying normal profiles then give
    exp(d_(1,g)sigma)|partial_(y_o)G_(g,j)(sigma,0)|
       <=C(1+sigma)^P, sigma>=2.                          (W9)
Smoothness on 0<=sigma<=2 supplies a common finite bound there.

By (F7), the leading normal value satisfies
    |c_g F(c_g^2 sigma/2)|>=c_g c_plus exp(-d_(1,g)sigma).
On 0<=sigma<=2D log K, (W9) bounds the normalized sum of all
higher TOTAL terms by C epsilon(1+log K)^P. Formula (W4)
adds at most C epsilon^(Q+1)K^(C_D)(1+log K)^P after the
same exponential weight. Their sum tends to zero by the already
fixed Q. This argument does not use an absolute polynomial bound
for scattered terms next to an exponentially small leading field.

On this entire window the path from g is the shorter one, and
    N Gamma(u)=lambda epsilon^(-1)
                    integral_0^(epsilon sigma) kappa_g(v)^(2/3)dv
               =d_(1,g)sigma+O(epsilon sigma^2).           (W10)
Hence exp(N Gamma-d_(1,g)sigma)=exp(O(epsilon log^2 K))=1+o(1).
This restores the exact physical action rather than introducing
a new frozen-curvature weight. We obtain, at both tangencies,
    inf_(0<=u<=2D epsilon log K) exp(N Gamma(u))|j_g(u,K)|
                   >=c epsilon.                         (W11)

### 6.3 Entire illumination and its complex overlap

On illumination let mu_I=d.nu<0 and a=-mu_I>0. The reflected
coefficients have wall values A_0^r=-1 and A_j^r=0 for j>=1;
psi|_0=d.X and partial_nu psi=a. Differentiating the exact
finite reflected field at the wall therefore gives
    j_GO=exp(iK d.X)
        [2i mu_I+sum_(j=0)^(L_GO) K^(-j-1)partial_nu A_j^r|_0].
                                                               (W12)
The native ray charts have relative u,l radius comparable to a,
normal spatial radius comparable to a^2, and
|A_j^r|<=C_j a^(-3j). Cauchy's bound for one physical normal
derivative gives |partial_nu A_j^r|<=C_j a^(-3j-2).
Relative to 2a, its jth contribution is at most
C_j(Ka^3)^(-j-1). Since a>=c rho_K throughout the GO support
and K rho_K^3=K^delta, the full finite sum satisfies
    j_GO=T_I(1+O(K^(-delta))),
    T_I=2i(d.nu)exp(iK d.X), |j_GO|>=a                    (W13)
after increasing K_0. This covers a fixed illumination core and
its tails up to the glancing overlaps.

It remains to control the complex difference of j_g and j_GO,
because separate lower bounds would not control their mixture.
For each g choose chi_o supported in
    -4rho_K<u<-rho_K/2,
equal to one on a neighborhood of [-2rho_K,-rho_K], with
first two derivatives O(rho_K^(-1)), O(rho_K^(-2)).
Both native scattered fields are defined on this full buffer.
Let
    E_diff=mathcalS_g-S_GO, v=chi_o E_diff.
Their lower traces are both exactly -p_c, and both fields vanish
above 2h_K+2/K<b_K/2. Thus v has both zero end traces and its
zero extension is smooth and periodic on the entire collar.

Fix 0<gamma_0<(lambda/2)min kappa^(2/3).
There is a smooth real periodic varphi<=0, identically zero
near the target interval, such that
    |varphi'|<=gamma_0 N, |varphi''|<=C_0 N^2,
    exp(varphi)<=exp(-cN rho_K) on supp d chi_o.             (W14)
For an explicit construction, take a fixed smooth nonnegative
profile of u/rho_K, zero on a slightly enlarged target, bounded
below on the two cutoff buffers and constant beyond the chart.
Multiply its negative by a sufficiently small fixed multiple of
N rho_K, and extend the constant to the rest of the circle.
Its second derivative is O(N/rho_K)<=C N^2 because N rho_K
tends to infinity. All constants in (W14) are fixed.

The COMPLETE equation, including every forcing term, is
    P_Kv=chi_o(P_K mathcalS_g-P_K S_GO)+[P_K,chi_o]E_diff,
    [P_K,chi_o]E_diff
       =-2A^(-2)chi_o' partial_u E_diff
         -A^(-2)chi_o'' E_diff+A^(-3)A_u chi_o' E_diff.     (W15)
The first term in exp(varphi)-weighted L2 norm is O(K^(-T))
by f5 proof (22),(37); on this illuminated buffer Gamma=0.
All fields and derivatives in the second term are bounded by a
fixed K power because they are finite constructions. By (W14)
their weighted contribution is at most
K^(C_(Q,L_GO))exp(-cK^(delta/3)), hence O(K^(-T)).
There is no unknown actual source at the buffer in (W15).

Apply the native H^2 estimate (P9) with energy deficit 1/2,
the SAME width b_K=c_b log K/N, and weight varphi.
All its domain, slope and second-derivative hypotheses hold:
eventually C_* b_K<=1/8 and N/2>=2C_err/lambda.
For V=exp(varphi)v it gives
    ||V||_(H^2)<=C K^(2/3-T).
Using the explicitly scaled trace (P12) yields
    f=omega^(-1)K^(-1)V_t|_0
        =exp(varphi)chi_o(j_g-j_GO),
    ||f||_(H^(1/2))<=C K^(-T-1/6)(log K)^(-1/2).           (W16)
The full finite currents and their first tangential derivatives
are polynomially bounded; exp(varphi)<=1 and
|varphi'|<=C N. Consequently ||f||_(H^1)<=C K^(Q_0)
for one finite Q_0, allowed to depend on the already fixed L_GO,Q.
It enters no earlier choice. The critical Fourier inequality
(P18), proved internally, now loses only O(sqrt(log K)).
On the target varphi=0 and chi_o=1, so
    sup_(-2rho_K<=u<=-rho_K)|j_g-j_GO|
           <=C K^(-T-1/6)=o(rho_K).                       (W17)

This is a difference of FULL complex values, with both exact
carriers, every finite amplitude and (W3) included. On this
overlap (W5) is
    j_GO+h_g(j_g-j_GO)=T_I(1+o(1)),
and has margin c rho_K. This pays the illumination seam with
the actual finite construction, independently of any formal
phase identification. Formula (F6) supplies a compatible check:
K[d.X_g(u)-d.g-u]=-x^3/3+O(epsilon sigma^4), and
epsilon sigma^4 tends to zero because delta<1/8.

### 6.4 Shadow matching to the identical complete launch

On D log K<=sigma<=2D log K compare j_g to the same Z_g
in (W5). Expanding the native transport at u=epsilon sigma
and factoring exp(-z a_1c_g^2 sigma), its coefficients through
order Q are precisely the W_(g,j). To recall the carrying
identity from fact_id f5e1683a4b201c5b, proof Section 6.3:
if lower coefficients agree, the difference at order j is a
polynomial V_j-W_(g,j) satisfying
    (partial_sigma+z(H_g-a_1c_g^2))(V_j-W_(g,j))=0.
The reduced spectral gap kills its complementary highest
coefficient and then every lower coefficient. The remaining
ground component is constant. Its value is zero because native
C4 uses b_j(0)=<phi_0,W_(g,j)(0,.)>. Thus the comparison
includes every finite launch, not just the first coefficient.

The extra exponential in this Taylor expansion is
    exp(-z sum_(r>=1) E^(r)(0)epsilon^r sigma^(r+1)/(r+1)!).
The finite-profile derivative bounds along the full path justify
normal differentiation of its Taylor remainder. After the common
first-mode exponential, the remainder is bounded by
C epsilon^(Q+1)(1+log K)^P, with the harmless additional
exp(O(epsilon sigma^2)) factor. Keep also the entire R_(g,j)
in (W8), and the exact incident remainder (W4). Restoring the
exact action by (W10) gives
    sup_(D epsilon log K<=u<=2D epsilon log K)
       exp(N Gamma)|j_g-Z_g|
    <=C epsilon[
        epsilon^(Q+1)(1+log K)^P
        +(1+log K)^P K^(-Delta_d D)
        +epsilon^(Q+1)K^(C_D)(1+log K)^P]
      =o(epsilon).                                       (W18)
These are respectively the complete finite matching error,
the full spectral-complement normal trace, and the exact-plane
Taylor remainder. No term is replaced by a scattered-only
polynomial error. Normal cutoffs are one near the wall and the
bottom lift has zero wall normal derivative; their bulk defects
and the full off-layer incident field were already included in
the exact global residual (P7).

Uniformly along each entire fixed directed shadow path,
    B_g(u,epsilon)=B_(g,0)(u)+O(epsilon),
    B_(g,0)(u)=omega^(-1)c(u)^(3/2)/(D_A sqrt(c_g)),
    0<b_lo<=|B_g(u,epsilon)|<=b_hi<infinity.                 (W19)
This follows from the full finite coefficient bounds and native
C6; all their u derivatives needed later are also bounded.
At u=0, its leading value is omega^(-1)c_g/D_A, agreeing
with the derivative of W_(g,0)=Ai(c_g y_o-a_1)/D_A^2.
The modulus of the exact carrier of Z_g is exp(-N Gamma_g).

On the logarithmic seam, beta_g=1 and beta_(other)=0,
because their action fractions tend respectively to zero and
one. Formula (W5) is therefore exactly
    Z_g+h_g(j_g-Z_g).
By (W18),(W19) its exp(N Gamma)-weighted modulus is at least
b_lo epsilon-o(epsilon). The mixture is controlled only after
the two complete complex fields have been matched.

### 6.5 All other shadow points, terminal branches, and periodicity

On the shadow outside int J, the fixed difference between actions
has a positive minimum
    Delta_J=lambda min(-H(s_-),H(s_+))>0,
    |Gamma_1-Gamma_2|>=Delta_J, H=S_1-S_2.                 (W20)
At points beyond both shadow seams, h_S=1. The short branch has
action fraction at most 1/2, so its terminal cutoff is exactly one.
The long branch remains in the expression whether its cutoff
equals one, is transitioning, or is zero. Equations (W19),(W20)
give
    exp(N Gamma)|Z_short|>=b_lo epsilon,
    exp(N Gamma)|beta_long Z_long|
                      <=C epsilon exp(-N Delta_J).        (W21)
Thus the COMPLETE sum has margin b_lo epsilon/2 eventually.
On the derivative support of each terminal cutoff, the native
gap Gamma_g-Gamma>=A_sh/2 pays its full commutator; none
of those forces has been omitted from (P7).

The following covers the entire complementary wall, with one
and the same exact action weight throughout:
- the fixed illuminated core has a fixed positive margin by (W13);
- its GO tails have margin c rho_K by (W13);
- both illuminated seams have margin c rho_K by (W17);
- both growing illuminated glancing intervals have margin
  c(epsilon+|u|) by (W7);
- both shadow glancing intervals have weighted margin
  c epsilon by (W11);
- both shadow seams have weighted margin c epsilon by (W18),(W19);
- the remaining shadow complement, including every terminal
  transition, has weighted margin c epsilon by (W21).

These regions include all their endpoints. Their supports are
eventually disjoint except for the specified two-field overlaps.
To check periodicity, cut the boundary chart inside the illuminated
core, where only the single globally defined reflected construction
is active. This chart choice does not change s modulo 2pi.
Every original tangency carrier is used only on its proper
supported arc. No condition exp(iK 2pi)=1 is required.
We have proved for this entire finite approximation that
    inf_(s outside int J) exp(N Gamma(s))|w_M(s)|
                    >=c_0 epsilon.                       (W22)

Finally the global bound (P20) holds on the complete wall for
every real K>=K_0. Subtracting it from (W22) yields
    exp(N Gamma)|w_K|>=c_0 epsilon
                          -C K^(-5/3)(log K)^(-3/2)
                       >=(c_0/2)epsilon
on the entire complement. This proves (T1). Its error-to-margin
ratio is O(K^(-4/3)(log K)^(-3/2)).
The separate K^(-1) rectangle margin remains essential below;
it is not replaced by this stronger complement margin.

## 7. Actual scale continuity, including interior Dirichlet frequencies

No derivative in K of the small error is needed, but continuity of the actual current must be justified.

Use the direct combined-field equation from DGS07 (2.3)--(2.4), with the same outward normal and fundamental solution G_K(x)=(i/4)H_0^(1)(K|x|). On the fixed boundary define the single-layer boundary operator S_K and the average normal derivative K'_K. Then the full reference source q_K=partial_nu U_K solves

    R_K q_K=g_K,
    R_K=(1/2)I+K'_K-iK S_K,
    g_K=partial_nu exp(iK d.X)-iK exp(iK d.X).              (P21)

The sign can also be checked from the native actual representation U_K=exp(iK d.x)-S_K q_K in the exterior: its trace gives S_K q_K=exp(iK d.X), and the exterior normal jump gives (I/2+K'_K)q_K=partial_nu exp(iK d.X).

For K in any compact positive interval the kernels of S_K and K'_K are square integrable on the product boundary and depend continuously on K in that norm. Near the diagonal the single-layer kernel is a smooth coefficient times log|s-s'| plus a continuous remainder. For the normal kernel, nu(s).(X(s)-X(s'))=O(|s-s'|^2) cancels the leading radial derivative singularity. The remaining terms are bounded by a fixed multiple of 1+|log|s-s'||, uniformly on the K interval. Off the diagonal the Hankel kernels are smooth. Dominated convergence proves the asserted square-integrable kernel continuity. Thus their operators are compact on L2 and norm-continuous there; R_K is Fredholm of index zero.

We can first bootstrap a null vector to smoothness. In periodic arclength, each of these kernels has the form a_K(s,s')log|2sin((s-s')/2)|+b_K(s,s'), with smooth periodic coefficients. The Hankel logarithmic expansion gives this form for S_K. For K'_K, differentiate that expansion and use the smooth extension of nu(s).(X(s)-X(s'))/|X(s)-X(s')|^2 across the diagonal. The nonconstant Fourier coefficients of the displayed logarithm are -1/(2|n|). Expanding the smooth amplitude in its rapidly decreasing double Fourier series consequently proves that the corresponding operator maps H^r to H^(r+1) for each fixed r>=0; the smooth remainder has that property as well. Thus R_K sigma=0 and sigma in L2 imply sigma in H^1, and iteration gives sigma smooth.

Here is the injectivity check, including possible interior Dirichlet frequencies. For this null vector let v=S_K sigma be the single-layer potential in the interior and exterior. The interior normal trace is (I/2+K'_K)sigma, so

    partial_nu^- v-iK v=0 on the boundary.

The imaginary part of the interior Green identity is K integral_boundary |v|^2=0. Hence both the Dirichlet and normal traces are zero. Extending the interior solution by zero across the wall gives a compactly supported distributional Helmholtz solution with no boundary delta term. Its Fourier transform is an L2 function supported on {|xi|=K}, a measure-zero set, so it vanishes. The interior solution is zero. Its trace is zero on the exterior side too, and outgoing exterior uniqueness gives the zero exterior solution. The normal-derivative jump is sigma, so sigma=0.

The null-vector bootstrap makes the trace and Green calculations classical; they are justified without an extra regularity assumption on the initial L2 null vector. This auxiliary potential is used only to prove invertibility and does not prescribe a new physical illumination. Fredholm index zero now makes R_K invertible for every K>0.

Fix a positive reference scale K_c. Norm continuity gives

    R_K^(-1)=[I+R_(K_c)^(-1)(R_K-R_(K_c))]^(-1)R_(K_c)^(-1)

for K sufficiently close to K_c, by a convergent operator Neumann series. The smooth right side of (P21) then proves L2 continuity of q_K, and therefore of w_K=q_K/K.

For the sufficiently large K used in this theorem, (P14) bounds w_K locally in H1. Fourier Holder interpolation gives

    ||w_K-w_(K_c)||_(H^(3/4))
       <=||w_K-w_(K_c)||_2^(1/4)
                         ||w_K-w_(K_c)||_(H^1)^(3/4) ->0.

The Cauchy--Schwarz Fourier embedding H^(3/4) into C^0 follows because sum_n(1+n^2)^(-3/4)<infinity. Hence K maps continuously into w_K in C^0, and (s,K) maps continuously into w_K(s). Equation (P5) proves the required continuity of the physical source map. There is no uniform inverse bound in K or small-error K derivative hidden in this argument.

## 8. The same complete finite equal-modulus curve and phase

Use the fixed M in (P20) and the entire finite B_g in (P8). Each leading coefficient is nonzero, and their ratio is the positive constant

    r_0=sqrt(c(g_2)/c(g_1))
       =[(1-8eta)/(1+8eta)]^(1/6)>0.

For clarity write mathcalB_g(s,epsilon)=sum_(j=0)^(Q)epsilon^j b_(g,j)(s), so B_g(s,N)=mathcalB_g(s,N^(-1)). For sufficiently small epsilon>=0 these functions are nonzero uniformly on J and their ratio has a smooth logarithm

    mathcalL(s,epsilon)=log(mathcalB_1(s,epsilon)/mathcalB_2(s,epsilon))
                      =log r_0+O(epsilon).

The logarithm is taken in a fixed neighborhood of the positive number r_0. Its required s and epsilon derivatives are bounded because mathcalB_g are finite polynomials in epsilon with smooth coefficients and nonzero denominators. In particular its s derivative is O(epsilon), and its partial K derivative at fixed s is O(K^(-4/3)).

Define the two real control functions, retaining all finite terms,

    A(s,K)=Re mathcalL(s,epsilon)-lambda N H(s),
    B(s,K)=K L(s)+mu N H(s)+Im mathcalL(s,epsilon).          (P22)

Then z_1/z_2=exp(A+iB), so w_M=0 exactly when

    A=0,  B is an odd multiple of pi.                      (P23)

On J, uniformly for large K,

    A_s=-lambda N H'(s)+O(N^(-1))< -c_A N,
    B_s=2K+mu N H'(s)+O(N^(-1)),
    0<B_s<C_B K.                                          (P24)

At the fixed endpoints of J the sign of A is positive at s_- and negative at s_+ for large K. There is exactly one equal-modulus point s_A(K).

To retain its displacement and its derivative, solve

    H(s_A)=epsilon Re mathcalL(s_A,epsilon)/lambda

by the implicit function theorem at (s_t,0). This gives a smooth function s_A of epsilon, with

    s_A=s_t+c_A^0 epsilon+O(epsilon^2),
    c_A^0=(log r_0)/(lambda H'(s_t)),
    d s_A/dK=-(c_A^0/3)K^(-4/3)+O(K^(-5/3)).              (P25)

The constant c_A^0 is negative for eta>0. In particular s_A is not silently replaced by s_t.

Along this curve the real phase is

    Theta(K)=B(s_A(K),K)
       =K L(s_A(K))+(mu/lambda)Re mathcalL(s_A,epsilon)
                                  +Im mathcalL(s_A,epsilon).

Since L'=2, (P25) yields, with differentiable finite expansions,

    Theta(K)=Delta_eta K+2c_A^0 K^(2/3)+O(K^(1/3)),
    Theta'(K)=Delta_eta+(4c_A^0/3)K^(-1/3)
                                      +O(K^(-2/3))>0.     (P26)

Alternatively differentiating the exact preceding expression gives the weaker sufficient bound Delta_eta+O(K^(-1/3)) without differentiating an asymptotic remainder. Either calculation differentiates only the explicitly finite construction, not the actual small error.

The sign of the full real Jacobian can be checked throughout J. Since N'=N/(3K), expansion of (P22) gives

    det D_(s,K)(A,B)
       =-lambda N[H'(s)L(s)-(2/3)H(s)]+O(N^(-1))<0        (P27)

by (P4). The two terms containing lambda mu N N' H H' cancel exactly. At A=0 there is the particularly transparent identity

    det D_(s,K)(A,B)=A_s Theta'(K)<0.                       (P28)

These signs use the given orientation ds wedge dK.

Use the already fixed beta=pi/2. Because Theta is eventually strictly increasing and tends to infinity, for every sufficiently large integer m there are unique K_m^-<K_m<K_m^+ with

    Theta(K_m^-)=(2m+1)pi-beta,
    Theta(K_m)=(2m+1)pi,
    Theta(K_m^+)=(2m+1)pi+beta.                            (P29)

The intervals are disjoint, their endpoints tend to infinity, and the mean value theorem with (P26) gives

    K_m^+-K_m^- -> 2beta/Delta_eta.                        (P30)

The approximant has exactly one zero in each open rectangle, at (s_A(K_m),K_m). At that zero,

    d w_M=-z_2(dA+i dB).

Complex multiplication by -z_2 has real determinant |z_2|^2>0. Thus its zero is nondegenerate with negative real Jacobian, and the approximant's degree is -1 once boundary nonvanishing is checked quantitatively below.

## 9. The complete rectangle boundary and its K^(-1) margin

Put W=w_M=z_1+z_2 on J. The shorter-action term in (P8) has no remaining attenuation after multiplication by exp(N Gamma). Since both B_g have a fixed positive lower bound and finite upper bound, there are c_1,C_1>0 such that

    c_1 N^(-1)<=exp(N Gamma)max(|z_1|,|z_2|)
                                      <=C_1 N^(-1).       (P31)

This is uniform on J for large K. It uses the larger actual finite term, regardless of which path has the smaller action.

Let t_A=|A|. The exact identity

    |z_1+z_2|^2/max(|z_1|,|z_2|)^2
       =(1-exp(-t_A))^2+4exp(-t_A)cos^2(B/2)               (P32)

handles both possible orderings of the moduli. In particular, a modulus gap bounds the sum without phase assumptions.

On either vertical side s=s_- or s=s_+, |A|>=cN eventually, since H at that endpoint is a fixed nonzero number. Equations (P31), (P32) give

    exp(N Gamma)|W|>=cN^(-1)                               (P33)

on both entire sides, for all K in the chosen interval.

Consider a horizontal edge K=K_m^- or K_m^+. Let c_A,C_B be the uniform constants in (P24), and choose a fixed epsilon_0>0 so small that C_B epsilon_0/c_A<=beta/2. If

    |A(s,K)|>=epsilon_0 N/K,

then 1-exp(-|A|)>=c min(|A|,1) and (P31), (P32) yield

    exp(N Gamma)|W|>=cK^(-1).                              (P34)

If |A|<epsilon_0 N/K, strict monotonicity and (P24) imply

    |s-s_A(K)|<=epsilon_0/(c_A K),
    |B(s,K)-Theta(K)|<=C_B epsilon_0/c_A<=beta/2.

At the horizontal endpoint Theta is at distance exactly beta from the odd multiples of pi. The distance of B to that set is therefore at least beta/2. Also |A|<=1 for large K. The second term in (P32) now bounds the normalized sum below by a fixed positive number. With (P31) this is at least cN^(-1), hence at least cK^(-1).

Together with (P30), which makes K comparable to K_m throughout the rectangle, this proves

    inf_(boundary(J x [K_m^-,K_m^+]))
        exp(K^(1/3)Gamma(s))|W(s,K)|>=c K_m^(-1).          (P35)

The exponent K^(-1) is the sharp weakest order, not merely a convenient coarse bound. At either horizontal edge, (P24) gives a unique point s_* at distance comparable to beta/K from s_A where B(s_*,K)=(2m+1)pi. It lies inside J for large K. The mean value theorem applied to A gives |A(s_*,K)| comparable to N/K. Equations (P31), (P32) then give

    exp(N Gamma(s_*))|W(s_*,K)|<=C K^(-1).

Thus a relative o(1) one-branch estimate or a weighted L2 error alone would not suffice for the whole-boundary homotopy.

## 10. Degree of the full actual source on every rectangle

The full-wall estimate (P20) holds for every sufficiently large real K. In particular, uniformly for K between K_m^- and K_m^+,

    sup_(s in J) exp(N Gamma(s))|w_K(s)-W(s,K)|
                                      =o(K_m^(-1)).       (P36)

The comparison uses W=w_M exactly on J, with the complete finite construction order fixed in Section 3. No term from that construction is truncated at this point.

For sufficiently large m, (P36) is less than half the right side of (P35). The continuous homotopy

    H_t(s,K)=W(s,K)+t(w_K(s)-W(s,K)), 0<=t<=1,

is nonzero on every point of the entire rectangle boundary. Indeed multiply its modulus estimate by the positive continuous exp(N Gamma(s)) and use (P35), (P36). The nonsmoothness of Gamma is harmless here: it is only a positive norm multiplier and no derivative is taken.

The approximant's unique interior zero has negative local degree by (P28), and (P35) excludes boundary zeros. Additivity and homotopy invariance of Brouwer degree therefore give

    deg(w_K,(s_-,s_+) x (K_m^-,K_m^+),0)
       =deg(W,(s_-,s_+) x (K_m^-,K_m^+),0)=-1.

Finally (P5) multiplies the actual map by the positive constant k, with positive real determinant k^2, proving (T2) for q_(D_K). Nonzero degree ensures an interior actual zero in each rectangle. The actual degree conclusion allows multiple and degenerate zeros.

## 11. Whole-wall endpoint nonvanishing and the winding jump

Increase m_0 so that every chosen scale interval lies above the common K_0.
Section 6 excludes zeros on the whole complement of int J for EVERY
K in each interval. Section 10 excludes zeros on the complete boundary
of J x [K_m^-,K_m^+] and gives the actual interior degree -1.
The homotopy estimate also gives the asserted actual weighted boundary
margin, with at least half the finite margin (P35). Since the interval
length tends to the finite positive value in (P30), K_m^- and K_m
are comparable; this is the boundary inequality in (T2).

Consider the compact cylinder
    C_m=(R/(2pi Z)) x [K_m^-,K_m^+],
oriented by ds wedge dK. Its two complete boundary circles are
zero-free: use (T2) on J and (T1) on its complement. Its entire
zero set is a compact subset of
    int J x (K_m^-,K_m^+).
Degree excision therefore identifies its total zero degree with
the degree in Section 10, namely -1. This conclusion does not
require isolated, nondegenerate, or finitely many actual zeros.

Here is an explicit way to reduce to an ordinary planar boundary.
Choose a fixed s_0 in the illuminated complement, and cut C_m
along {s_0} x [K_m^-,K_m^+]. The resulting rectangle has no
zeros on the two added vertical sides, and they represent the
same complex path with opposite orientations. They cancel in
the winding of its boundary image. Its degree is still -1 by
excision. The boundary winding equals this degree: for a
continuous map nonzero on the boundary this is the defining
boundary characterization of planar Brouwer degree, or follows
by uniformly approximating it by a smooth map on a neighborhood
without changing the nonzero boundary homotopy. This use does
not differentiate the actual error or assume its zero set is
transverse.

The orientation signs are as follows. On the lower boundary
K=K_m^-, outward normal is -partial_K, so the positive boundary
tangent is +partial_s. On the upper boundary K=K_m^+, outward
normal is +partial_K and positive tangent is -partial_s.
Both physical walls are traversed counterclockwise by +partial_s.
It follows that
    wind_CCW w_(K_m^-) - wind_CCW w_(K_m^+)=-1,
and hence
    wind_CCW w_(K_m^+) - wind_CCW w_(K_m^-)=+1.             (W23)
Equation (P5) multiplies the complex source by the positive real
constant k and parametrizes the physical wall by a positive
dilation. Neither changes this winding or the wall orientation.
This proves (T3) for the original physical sources.

In every displayed interval the two endpoint integers differ,
so they cannot both be zero. This refutes the universal zero-
winding assertion for nowhere-zero ORIGINAL-plane normal sources,
within this author's proposed theorem. The argument has made no
degree calculation in the gaps between intervals; it entails no
monotonicity or unboundedness claim across those gaps.

## 12. Dependency ledger, self-audit, and precise status

This manuscript is one complete proposed physical-source theorem.
The canonical lemma, critical pointwise upgrade, complementary-wall
transfer, continuity and rectangle argument are proved internally.
The three earlier author/advice pieces have been read and their
carrying arguments adopted into this proof; their unverified status
is not used as a premise. The only direct native predecessors are:

- fact_id f5e1683a4b201c5b: original coefficient-one finite hierarchy
  C1--C11, complete LP2/LP3 normal bounds as specified in its proof,
  both original launches, exact global periodic residual G1--G4,
  and all finite construction bounds. The singleton fixed B_eta
  uses reference similarity interval [1,1]; the unbounded physical
  dilation is handled by (P5), not inserted into that compact family.
- fact_id 209e370a8eed8fc1: the exact periodic two-ended complex
  collar, arbitrary complete forcing, and specifically the internal
  width-uniform H^2 estimate (25) under its (1),(16).
  Its full strong conjugation retains the drift and curvature
  derivatives. The H^(1/2) trace, critical logarithm and stronger
  weighted C0 consequence here are new internal arguments, not
  asserted to be clauses already present in its L2 statement.

The direct external references are restricted to carrying formulas
and the one coarse actual-current theorem:

1. **DGS07.** V. Dominguez, I. G. Graham and V. P. Smyshlyaev,
   *A hybrid numerical-asymptotic boundary integral method for
   high-frequency acoustic scattering*, Numerische Mathematik 106
   (2007), 471--510, DOI
   [10.1007/s00211-007-0071-4](https://doi.org/10.1007/s00211-007-0071-4).
   The precise n=0,1 clause of Theorem 5.4, (5.16), is stated in
   Section 5.3: the amplitude V in q=K exp(iK d.X)V and its first
   arclength derivative are uniformly bounded on the full wall
   of a fixed simple convex smooth planar obstacle of positive
   curvature. Sections 2 and 5, (2.1)--(2.4),(5.1), identify q
   as the actual total-field outward normal derivative and fix
   the coefficient-one plane and direct combined-field signs.
   Theorem 5.1, Remark 5.2, and the complete proofs of Corollary 5.3
   and Theorem 5.4 were read in the saved formal publication.
   Theorem 5.1's displayed expansion is quoted there;
   its proof-level interpretation and the subsequent full-wall
   extension and derivative proof were checked, not attributed
   to a numerical approximation. The circular-obstacle-only
   coercivity assertion elsewhere in DGS07 is not used.
   The formal PDF/TXT are
   literature/papers/dominguez-graham-smyshlyaev-2007.pdf and .txt.
2. **DLMF-Airy.** NIST Digital Library of Mathematical Functions,
   Chapter 9, current primary pages checked on 2026-10-22:
   [9.2](https://dlmf.nist.gov/9.2),
   [9.5](https://dlmf.nist.gov/9.5),
   [9.7](https://dlmf.nist.gov/9.7),
   [9.9](https://dlmf.nist.gov/9.9).
   Equations 9.2.1, 9.2.3, 9.2.4 fix the Airy ODE and initial
   values. Equation 9.5.1 gives the Fourier identity in the
   convention explicitly checked in Section 4.1. Ai is entire
   and has only simple negative real zeros; simplicity also
   follows from ODE uniqueness. Equations 9.7.5, 9.7.6 give
   Ai(z)=z^(-1/4)exp(-2z^(3/2)/3)/(2sqrt(pi))
   times 1+O(|z|^(-3/2)) and the corresponding derivative
   -z^(1/4)exp(-2z^(3/2)/3)/(2sqrt(pi)), uniformly on each
   |arg z|<=pi-delta_0. Equation 9.7.9 gives (F22) on the
   strict sub-sector |arg w|<=pi/4, with error
   O(|w|^(-3/2)exp(|Im(2w^(3/2)/3+pi/4)|)).
   All roots and fractional powers here use the stated
   real normalization and principal branches. The paper's
   negative root notation is converted to positive moduli a_n.

The targeted theorem search for the DGS actual-current statement
returned unrelated results. They are not cited; no arXiv ID is
invented for the formal journal article or DLMF. The Bath primary
institutional record confirms its formal publication metadata.
A targeted correction/erratum search returned no applicable
correction; that is a retrieval outcome, not proof of absence.
The heat-trace identity is established here by the complete
spectral, boundary-lift and time-rotation argument. No unproved
probability identity, rotated real PF-infinity theorem, or
partial external author reading is a premise.

The independent whole canonical audit became available during
this round. Its one identified textual defect has been corrected
in Section 4.2: on |arg v|<=theta_0<pi/2 the large-time rate is
c_(theta_0)=a_1 cos(theta_0)/2, not a fixed a_1/2 for every
sector. The actual rotation uses only [-pi/6,0], where a fixed
positive rate suffices. Original source artifacts are preserved.

The following checks were made against possible invalid shortcuts.

- The lift rho_0 has wall value one and is not in the Dirichlet
  domain. Its spectral coefficient 1/a_n comes from the retained
  boundary term. The full derivative series is justified by
  sup_y|phi_n'|<=1 and an integrable t^(-1/2) bound.
- The reciprocal Airy contour is formed after incident and
  scattered normal terms are combined. Both contour orientations,
  the 2pi factor, and omega^(-1) are explicitly checked.
- The heat-trace integral is compensated before integration by
  parts. Its positivity uses Re s>=0 AND Re s^2>=0. The wider
  half-plane-only claim is false: at s=2i,t=1/2 its bracket has
  real part 1-exp(47/24)cos(1/2)<0, since cos(1/2)>=7/8 and
  exp(47/24)>=71/24. No such wider sector is used.
- Shadow residues are closed only in Re z>0, with the whole
  contour estimated and complete tail retained in the Abel disk.
  Endpoint continuity, not a divergent continuation, handles zero.
- The original plane is kept EXACT in every physical field; its
  wall-normal Taylor remainder (W3) survives both growing windows.
- Complete higher TOTAL fields and full normal spectral traces
  are used against the small shadow leading term. Frozen curvature
  is restored to the exact action by exp(O(epsilon log^2 K)).
- Each seam compares complex fields before partitioning them.
  In particular (W15) contains every buffer commutator term and
  both end traces are zero before the inverse estimate is used.
- The thin-domain trace costs b_K^(-1/2). H^(1/2) is never
  embedded directly into C0. The finite GO exponent appears
  only in a logarithm or a final threshold, preventing circular
  order choices.
- Actual continuity uses interior impedance injectivity of the
  exact direct combined-field operator, including every positive
  interior Dirichlet frequency. No uniform high-frequency inverse
  norm and no derivative of an actual small error are assumed.
- The full finite B_1/B_2 controls the equal-MODULUS shift
  O(K^(-1/3)) and phase correction O(K^(2/3)). The scale
  endpoints are chosen once from this ratio. Every horizontal
  and vertical boundary point has the required K^(-1) margin.
- The terminal long branch stays in the complete sum until its
  actual action gap bounds it. Complete returns remain in (P7);
  no false carrier periodicity is imposed.
- The cylinder boundary orientation is lower CCW and upper
  clockwise. The degree -1 therefore gives the endpoint jump
  +1, while allowing all multiple or degenerate interior zeros.

The AUTHOR proof is unconditional at its mathematical statement:
there is no remaining assumed canonical bound or assumed actual
weighted C0 error. Its correctness status remains UNVERIFIED.
No fact_submit was authorized or called, and no new native fact
has been created. The next legitimate step is whole-unit main
review and a separately assigned serialized native gate.

This auxiliary theorem does not establish or refute the original
fixed-plane far-field uniqueness assertion. It supplies no second
wall or complete isolated rank-two kernel required in R016/R017.
No altered incident p+h construction, finite-mode far-field match,
or three-dimensional formula is used. The C093--C095 method of
retaining the entire physical source and closing a joint degree
argument is reused at the present two-dimensional scope.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json.
2026-10-22T02:21:49.364194Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
codex
I’ll use the three required verification skills to check the proof in order, validate its cited premises, and write the verdict JSON to the specified path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g '*f5e1683a4b201c5b*' -g '*209e370a8eed8fc1*' -g '*dominguez*' -g '*d67e3162eab9*' .." in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../fact_graph/facts/209e370a8eed8fc1.md
../fact_graph/facts/f5e1683a4b201c5b.md
../workers/max3/drafts/W_all_weight_gate/native_f5e1683a4b201c5b.md
../workers/max3/drafts/W_all_weight_gate/native_209e370a8eed8fc1.json
../workers/max3/drafts/W_all_weight_gate/native_209e370a8eed8fc1.md
../workers/max3/drafts/W_all_weight_gate/native_f5e1683a4b201c5b.json
../expert_guidance/GUIDANCE.md
../literature/papers/dominguez-graham-smyshlyaev-2007.pdf
../materials/history-preservation-20261021/archive/AGENTS.md
../workers/max/downloads/dominguez-graham-smyshlyaev-2007.txt
../workers/max/downloads/dominguez-graham-smyshlyaev-2007.pdf
../literature/papers/dominguez-graham-smyshlyaev-2007.txt
../workers/max/drafts/W18_native_accepted_209e370a8eed8fc1.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
../materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "sed -n '1,230p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f5e1683a4b201c5b
problem_id: sff2d-connected
author: max
predecessors: [2c70d48633464a58, 209e370a8eed8fc1]
glossary_introduces: {}
external_refs: []
---

## statement
Let m>=1 and let B_1,...,B_m be nonempty bounded strictly convex
open subsets of R^2 whose complete boundaries are real-analytic
embedded Jordan curves with everywhere positive curvature. Fix
0<a_-<=a_+<infinity and Z_0>=0, and put
  C={a R B_j+v: 1<=j<=m, a_-<=a<=a_+, R in SO(2), |v|<=Z_0}.
For B in C, alpha in S^1 and K>0, let U=p+s_ext be the actual
sound-soft total field for p(x)=exp(iK alpha.x): (Delta+K^2)U=0
in R^2\closure(B), U=0 on the complete boundary, and s_ext
satisfies the outgoing two-dimensional Sommerfeld condition.
Let nu point from B to its exterior, q=partial_nu U and w=q/K.
All incident coefficients equal one.

The following definitions specify the approximation in the theorem.
Let X(s) parametrize the boundary by arclength modulo its perimeter
L_B, with curvature kappa(s)>0, X''=-kappa nu and nu'=kappa X'.
All wall integrals use positive arclength ds. Let Ai be the standard
Airy function, characterized by Ai''(x)=x Ai(x) and
Ai(x)~exp(-2x^(3/2)/3)/(2sqrt(pi)x^(1/4)) as x->+infinity.
Write 0<a_1<a_2<... for the numbers satisfying Ai(-a_n)=0. Put
  N=K^(1/3), epsilon=N^(-1), omega=exp(i*pi/3), z=-i omega/2,
  lambda=(sqrt(3)/2)a_1/2^(1/3).
Let I={X:alpha.nu(X)<=0}. The complementary open shadow arc has
two endpoints g_1,g_2. At either endpoint g, write X_g(u) for
arclength starting at g and increasing into shadow; thus X_g(0)=g
and X_g'(0)=alpha. Its shadow range is 0<=u<=L_sh, where L_sh
is the shadow arclength; extend this chart into illumination for u<0
near g. Put nu_g(u)=nu(X_g(u)). Curvature derivatives in this coordinate
are taken with this orientation. For a shadow point X(s) define
u_g(s) as its distance from g along this path, and put
  Gamma_g(s)=lambda integral_0^(u_g(s)) kappa_g(v)^(2/3)dv,
  A_sh=lambda integral_(shadow) kappa^(2/3)ds,
  Gamma(s)=min(Gamma_(g_1)(s),Gamma_(g_2)(s)) on shadow,
  Gamma(s)=0 on I,
  Gamma_*=(lambda/2)a_+^(1/3)
                 max_(1<=j<=m) integral_(boundary B_j) kappa_j^(2/3)ds.
Here kappa_g(u)=kappa(X_g(u)) and kappa_j is reference curvature.
One has Gamma_(g_1)+Gamma_(g_2)=A_sh and 0<=Gamma<=Gamma_*.

There is a constant c_*>0 depending only on the fixed family such
that the conclusions below hold for every fixed M>0,A_0>0 and
0<c_b<=c_*. Define
  b_K=c_b A_0 log(K)/N, C_K=(R/(L_B Z)) x (0,b_K),
  A(s,t)=1+omega kappa(s)t,
  P_K=-omega^(-2)A^(-1)partial_t(A partial_t)
            -A^(-1)partial_s(A^(-1)partial_s)-K^2.
The complex-normal contour is X(s)+omega t nu(s). All bulk norms
and Sobolev spaces use real coordinates s,t and real measure ds dt.
Let D_K be the periodic H^2(C_K) functions with zero Dirichlet
traces at both t=0 and t=b_K. Extend Gamma constantly in t.
The physical normalized normal derivative on the contour is
omega^(-1)K^(-1)partial_t at t=0.

The exact continued plane and complete continued scattered layer are
  p_c(s,t)=exp(iK alpha.[X(s)+omega t nu(s)]),
  s_c(s,t)=-integral_(boundary B) (i/4)H_0^(1)(K R(s,x,t))q(x)ds_x,
  R(s,x,t)=sqrt([X(s)+omega t nu(s)-x].[X(s)+omega t nu(s)-x]).
The dot product is complex bilinear, the square root is the branch
continued from real exterior normal distance and has positive
imaginary part for t>0, and H_0^(1) is the Hankel function of order
zero and first kind. At t=0 use the one-sided physical traces.

Fix smooth real normal profiles zeta_*,eta_(1,*) on [0,1], equal
to one near 0 and zero near 1, with derivatives supported in
[theta,1-theta] for some fixed 0<theta<1/2. Fix a smooth profile
eta_base on [0,infinity), equal to one near zero and zero for
arguments at least 2. Let ell(s)=dist_(boundary B)(X(s),I).
Fix smooth real chi_base on [0,infinity), zero on [0,1] and one on [2,infinity),
and set
  zeta_b(t)=zeta_*(t/b_K), chi_N(s)=chi_base(N ell(s)),
  theta_K(s,t)=(1-chi_N(s))eta_base(Kt)
                                      +chi_N(s)eta_(1,*)(t/b_K).
For large K these are smooth periodic functions; every normal
factor is constant near the two normal endpoints where it is used.
For an operator P and multiplier h, [P,h]v=P(hv)-hPv.

Here are complete definitions of the finite coefficient fields.
At each g use sigma=u/epsilon, y=t/epsilon^2 and
  E_g(u)=exp(iK[alpha.g+u]), c_g=(2kappa_g(0))^(1/3),
  H_g=-partial_y^2+2kappa_g(0)y, E_(n,g)=a_n c_g^2.
Whenever a semigroup, inverse or projection is used, H_g is its
positive self-adjoint Dirichlet realization in L2(0,infinity),
with domain {v in H^2: v(0)=0, yv in L2}. Otherwise H_g denotes
the differential expression. Let Pi_g be its orthogonal ground
projection and Q_g=1-Pi_g; the L2 inner product is linear in its
second argument. Put A_epsilon=1+omega epsilon^2 kappa_g(epsilon sigma)y
and define L_j as the formal epsilon^j coefficient of
  L_epsilon=-omega^(-2)A_epsilon^(-1)partial_y(A_epsilon partial_y)
     -2i A_epsilon^(-2)partial_sigma
     +epsilon^(-2)(A_epsilon^(-2)-1)
     -epsilon^2 A_epsilon^(-2)partial_sigma^2
     +i omega epsilon^3 kappa_g'(epsilon sigma)y A_epsilon^(-3)
     +omega epsilon^5 kappa_g'(epsilon sigma)y
                                      A_epsilon^(-3)partial_sigma.
Thus P_K(E_g v)=E_g epsilon^(-4)L_epsilon v and
L_0=-2i(partial_sigma+zH_g). Define p_j and f_j as the formal
epsilon^j coefficients of, respectively,
  p_epsilon(sigma,y)=
   exp(i epsilon^(-3)[alpha.X_g(epsilon sigma)-alpha.g-epsilon sigma])
           exp(i omega epsilon^(-1)alpha.nu_g(epsilon sigma)y),
and p_epsilon(sigma,0). These formal singularities are removable
at a tangency. In particular
  p_0=exp(-i kappa_g(0)^2 sigma^3/6+i omega kappa_g(0)sigma y).

Let rho_(0,g)(y)=Ai(c_g y)/Ai(0). Define the local scattered
coefficients S_(g,j), for all finite j in succession, by
  F_(g,j)^S=(2i)^(-1)sum_(h=1)^j L_h S_(g,j-h),
  S_(g,j)(sigma)=-f_j(sigma)rho_(0,g)
       +integral_0^infinity exp(-z tau H_g)
          [F_(g,j)^S(sigma-tau)+f_j'(sigma-tau)rho_(0,g)]dtau.       (C1)
For j=0 the sum is zero. The semigroup acts on the source in L2;
the nonzero-boundary lift is not in its Dirichlet domain. Equivalently
this is the entire-real tempered, normally decaying real-frequency
solution of
  L_0 S_(g,j)=-sum_(h=1)^j L_h S_(g,j-h), S_(g,j)(sigma,0)=-f_j(sigma).
In the normalization x=c_g^2 sigma/2, eta=c_g y its first field is
  S_(g,0)=-integral_R exp(iqx)Ai(q)
                          Ai(eta+omega^2 q)/Ai(omega^2 q)dq,
with outgoing oscillatory wall trace and Fourier convention
f(x)=integral_R exp(iqx)fhat(q)dq.

The launch data are defined from these same coefficients. Set
  G_(g,j)=p_j+S_(g,j), W_(g,0)=Ai(c_g y-a_1)/Ai'(-a_1)^2,
  T_(g,0)=exp(-z E_(1,g)sigma)W_(g,0), R_(g,0)=G_(g,0)-T_(g,0).
For j>=1, with lower T and R already defined, put
  F_(g,j)=(2i)^(-1)exp(z E_(1,g)sigma)sum_(h=1)^j L_h T_(g,j-h),
  r_(g,j)=(2i)^(-1)sum_(h=1)^j L_h R_(g,j-h),
  B_(Q,g)=z(H_g-E_(1,g))|_(range Q_g),
  Q_g W_(g,j)^part=sum_(v=0)^(deg F_(g,j))
                      (-1)^v B_(Q,g)^(-v-1)Q_g partial_sigma^v F_(g,j),
  Pi_g W_(g,j)^part=integral_0^sigma Pi_g F_(g,j)(r)dr,
  T_(g,j)^part=exp(-z E_(1,g)sigma)W_(g,j)^part,
  A_(g,j)=exp(2z E_(1,g))Pi_g(G_(g,j)-T_(g,j)^part)(2)
           +integral_2^infinity exp(z E_(1,g)r)Pi_g r_(g,j)(r)dr,
  W_(g,j)=W_(g,j)^part+A_(g,j),
  T_(g,j)=exp(-z E_(1,g)sigma)W_(g,j), R_(g,j)=G_(g,j)-T_(g,j).    (C2)
The polynomial-zero sum is zero. Each W_(g,j) is a polynomial
in sigma with normal profiles. W_(g,j)(0) below is its polynomial
value at zero; it is not the value of the full total field at sigma=0.

The fixed-shadow transport uses u in [0,L_sh]. Suppress g in the
following displayed recursion and use that path's curvature. Set
  c(u)=(2kappa(u))^(1/3), E(u)=a_1 c(u)^2,
  H_u=-partial_y^2+2kappa(u)y,
  phi_u(y)=sqrt(c(u))Ai(c(u)y-a_1)/Ai'(-a_1),
  Pi_u v=phi_u <phi_u,v>, Q_u=1-Pi_u.
H_u has the same Dirichlet domain {v in H^2:v(0)=0,yv in L2}.
This ground profile has L2 norm one. Put D_epsilon=partial_u-zE(u)/epsilon,
A=1+omega epsilon^2 kappa(u)y and define T_r=[epsilon^r]T_epsilon by
  T_epsilon=-omega^(-2)A^(-1)partial_y(A partial_y)
      +epsilon^(-2)(A^(-2)-1)-2i epsilon A^(-2)D_epsilon
      -epsilon^4 A^(-2)D_epsilon^2+i omega epsilon^3 kappa' y A^(-3)
      +omega epsilon^6 kappa' y A^(-3)D_epsilon.                    (C3)
In particular T_0=-omega(H_u-E(u)) and T_1=-2i partial_u.
For a chosen finite order J, define a_(g,j)=b_j phi_u+q_j,
q_j perpendicular to phi_u, by the following triangular procedure.
Start q_0=0. For n=1,...,J+1 solve
  b_(n-1)'=-<phi_u,partial_u q_(n-1)>
        +(1/(2i))sum_(r=2)^n <phi_u,T_r a_(g,n-r)>,
  b_(n-1)(0)=<phi_0,W_(g,n-1)(0,.)>.                            (C4)
After this integration, if n<=J, define
  F_n=2i partial_u a_(g,n-1)-sum_(r=2)^n T_r a_(g,n-r),
  q_n=-omega^(-1)(H_u-E(u))^(-1)Q_u F_n.                         (C5)
The inverse is only on the orthogonal complement, with zero
Dirichlet trace. Empty sums vanish. No q_(J+1) is retained.
In particular
  a_(g,0)(u,y)=sqrt(c(u)/c_g)Ai(c(u)y-a_1)/Ai'(-a_1)^2,
  partial_y a_(g,0)(u,0)=c(u)^(3/2)/(Ai'(-a_1)sqrt(c_g)).         (C6)

For the illuminated field let T(u)=X'(u), mu(u)=alpha.nu(u)<0,
a(u)=-mu(u), v(u)=alpha-2mu(u)nu(u), F(u,l)=X(u)+l v(u),
J_r(u,l)=a(u)+2kappa(u)l. The analytic inverse ray charts used
below are the branches equal to (u,l)=(s,0) at X(s). On them set
  psi(F(u,l))=alpha.X(u)+l,
  A_0^r(u,l)=-sqrt(a(u)/J_r(u,l)),
  A_j^r(u,l)=i/(2sqrt(J_r(u,l)))
            integral_0^l sqrt(J_r(u,v))Delta_x A_(j-1)^r(u,v)dv,
                                                        1<=j<=L. (C7)
The square roots continue the positive root at l=0, Delta_x
is the Euclidean Laplacian expressed through that inverse chart,
and the integrals stay in the local analytic chart. Their values
agree on overlaps. The reflected outgoing normal sign is
partial_nu psi(s,0)=a(s)>0.

Here are the finite fields and their cutoffs. Choose finite orders
J,L, positive constants D,H and a fixed 0<delta<1/8, as provided
by the conclusion, and put
  rho_K=epsilon^(1-delta), Y_K=H(log K)^(2/3), h_K=epsilon^2Y_K.
Fix smooth real chi_n,rho_b on [0,infinity), equal to one near
zero, with chi_n=1 on [0,1], and both zero on [2,infinity).
At either tangency, on -5rho_K<u<3D epsilon log K, define
  g_(g,J)(u)=p_c(u,0)-E_g(u)sum_(j=0)^J epsilon^j f_j(u/epsilon),
  B_(g,J)(u,t)=rho_b(Kt)g_(g,J)(u),
  mathcalS_g=E_g(u)chi_n(y/Y_K)sum_(j=0)^J epsilon^j S_(g,j)(sigma,y)
                                                         -B_(g,J),
  mathcalG_g=p_c+mathcalS_g.                                      (C8)
The lift B_(g,J) has zero wall normal derivative. On the illuminated
arc at distance at least rho_K/4 from either tangency, set
  S_GO(s,t)=chi_n(t/h_K)exp(iK psi(X(s)+omega t nu(s)))
                sum_(j=0)^L K^(-j)A_j^r(X(s)+omega t nu(s)).       (C9)
This definition is needed only for t<=2h_K, inside the inverse
ray charts; set it equal to zero above that range. On each complete
directed shadow arc define
  C_g(u,t)=chi_n(y/Y_K)
       exp(iK[alpha.g+u]-z N integral_0^u E(v)dv)
                         sum_(j=0)^J epsilon^j a_(g,j)(u,y).      (C10)
Fix a smooth beta on R, equal to one for x<=3/4 and zero for
x>=7/8, and set beta_g(s)=beta(Gamma_g(s)/A_sh),
  C_sh=sum_(g=g_1,g_2) beta_g C_g.

Choose smooth cutoffs h_g on the boundary circle, supported in
the respective disjoint tangency charts, equal to one near g,
increasing from zero to one on -2rho_K<=u<=-rho_K on illumination,
and decreasing from one to zero on D epsilon log K<=u<=2D epsilon log K
on shadow. Take them constant outside these transition intervals
within their respective charts. Put h_I=1-h_(g_1)-h_(g_2) on I
and zero on shadow, and h_S=1-h_(g_1)-h_(g_2) on shadow and zero
on I. These are smooth because h_g=1 near the tangencies. Extend
each supported product by zero off its defining chart, and define
  S_M=h_I S_GO+sum_(g=g_1,g_2)h_g mathcalS_g+h_S(C_sh-p_c).       (C11)
All uses of a path coordinate in this formula are on its specified

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

main执行补记2026-10-22 02:09UTC（非新人类原话）：当前实际C=max2/xhigh3/sub6，U=xhigh2/sub5/sub1，3工人＋3原生助手，实际3C3U；旧max/max4/sub7/sub2/xhigh已自然结束，不计在途。C1/max2全逆与C2/xhigh3真实端点响应为同一已接受9b物理实现的不同消费者；C3整件边界提升审读；U1整件各阶局部一维性明确复用已审R001平坦零排除；U2整件实际绕数审读；U3原平面特有自由边界文献接口。完整428/259/395行返回已读，具体启动/完整报告门禁/未用容量0见control/EVENT_20261022T0209.md和HALF顶部。gate归main且无在途验证；总6/单gate/固定原题/历史基线不变。下一控制与宏审计均02:15:51UTC。


main执行补记2026-10-22 01:38UTC（非新人类原话）：四份完整451/575/258/448行助手返回已读并自然结束；当前C=max/sub2/xhigh，U=sub7/max4/sub1，3证明工人＋3原生助手，实际3C3U。xhigh首任务于09:31:12.347单个assign/cmp/start修复实际短边seam源域；sub7/sub1于09:34:23接续有限阶局部障碍和双障碍原源架构，sub2于09:35:23接续非嵌套完整构造。C1/max实际验证已启动，其他无gate；自然交接与具体数学见control/EVENT_20261022T0138.md及HALF顶部。旧小扰动回路的全源失配只关闭该消费者；完整历史正面机制、固定原题和29接受事实不变。下一控制01:45:51、宏02:15:51UTC。

main执行补记2026-10-22 01:20UTC（非新人类原话）：sub5完整565行补弧转移已读并自然结束；已读完整257行最新工人报告后，09:19:05.606单个assign/cmp/start max4 round8，承担整体无条件实际源绕数定理的证明，内部采用完整555／743／565单元，只有f5/209可作原生前驱。当前C=max/sub2/sub6，U=sub7/max4/sub1，2工人＋4助手，实际3C3U；max4现在U2而非旧U3，sub5不计在途。C1/max唯一gate不变。29事实刷新，01:15控制完成，下一01:45:51／宏02:15:51UTC，0116检查点只读不改。

main执行补记2026-10-22 01:15UTC（非新人类原话）：max3 U1自然完成，完整915行固定非零epsilon候选交sub7整稿审读；main当前读完整188行交接／清单及初始定义，未伪称1372行全读。当前C=max/sub2/sub6，U=sub7/sub5/sub1，1工人＋5原生助手，实际3C3U；唯一gate仍C1/max。新局部障碍为AUTHOR，不是一般唯一性或原题C。原题、历史、29事实及预算保持，下一控制01:15:51照常执行。

main执行补记2026-10-22 01:11UTC（非新人类原话）：max4 U3完整257行报告已读且自然结束；新743行完整Fock实轴非消失候选交sub1整体独立审读。当前C=max/sub2/sub6，U=max3/sub5/sub1，2工人＋4原生助手，仍实际3C3U；唯一gate仍C1/max。新热迹正性机制为AUTHOR，未当接受或全壁实际绕数。旧max4不计在途，具体时间见HALF顶部。

main执行补记2026-10-22 01:07UTC（非新人类原话）：C1完整350行审读与C3完整933行工人报告已读，均自然完成后接续。当前C=max/sub2/sub6，U=max3/sub5/max4，3工人＋3原生助手。max现在C1完整grazing修正采用／唯一gate，sub6现在C3完整固定时间窗传播审读，不能沿用旧侧别。实际09:04:30／09:06:49启动及门禁见HALF顶部。C3新整稿为AUTHOR，固定局部时间窗不等于全图长时返回；29接受事实、历史、原题及预算不变。

main执行补记2026-10-22 00:57UTC（不是新人类原话）：当前实际C=sub6/sub2/max，U=max3/sub5/max4，3工人＋3原生助手。旧max2的整体原plane照射／正厚度单元已原生接受b878930cfbe3181a，00:50:52明确释放gate并自然结束；不再把它列为在途。新任务分别为C1完整grazing修正审读、C2原题全局传播通道基点探针、C3短边完整传播证明，U1固定非零epsilon两壁障碍、U2完整实际补弧转移、U3完整Fock实轴定理。自然结束和完整报告门禁后逐个native启动，详见HALF08:57及ROUTES。29事实已刷新；历史基线、固定原题、各半与总6不变。无在途验证，gate归main；未接受候选不当事实。下一控制09:15:51、宏审计10:15:51香港时间。

main执行补记2026-10-22 00:38UTC（非新增人类原话）：max3 U2自然完成后，完整555行实际源零点度候选交sub5整体独立审读。当前C=max4/max2/max；U=sub1/sub5/sub7，3工人＋3原生助手。C2max2唯一验证已实际启动run20261022T003714Z_0049b62290ee，未推断结果；28事实刷新不变。完整任务/实际时间/读取范围见HALF08:38与ROUTES，不沿用结束的旧角色标签。

main执行补记2026-10-22 00:34UTC（非新增人类原话）：完整564行C3和1149行U1返回已读，自然结束后C3交max单个assign/cmp/start短边过渡证明，U1交sub1整体独立审读。当前C=max4/max2/max；U=sub1/max3/sub7，4工人＋2助手，唯一gate仍C2max2。max不再按旧U1归属计数；具体08:34回执。新接口仍AUTHOR/ADVICE，历史/28事实/固定目标/各半/总6不变。

main执行补记2026-10-22 00:28UTC（非新增人类原话）：完整924行max2报告、native483bc1 statement/proof/verdict/release和实际payload已读/核对，旧U3自然结束；完整148行C2独立审读/自然结束后接续。当前C=max4/max2/sub6，U=max/max3/sub7，4工人＋2助手。max2现在是C2整体plane/thickness唯一gate，不沿用旧U3侧别；sub7于08:25:07接续U3精确glancing源接口。全部28事实刷新；历史高可信基线、原题、各半/总6/单gate不变。完整任务、实际进程和研究边界见HALF08:28/ROUTES顶部。

## 当前最高优先策略覆盖：原题反例C／唯一性U各半（2026-10-22香港时间）

main执行补记00:17UTC（非新增人类原话）：完整新126/236/348/508行返回已读，当前C=max4/sub5/sub6；U=max/max3/max2，4工人＋2助手。max和max3现在分别是U1/U2，不沿用旧C侧home标签；实际native启动、round/PID和自然交接见HALF08:17。max2唯一gate实际在途，其余无提交权。C2的新501行整体稿以已接受7408为唯一前驱，交独立完整审读；新U1线性解析邻域与U2实际源零度均是各自原唯一性路线的较小探针，不算原题C。各半/总6/历史复用/固定目标不变。

main执行补记2026-10-22 00:03UTC（非新增人类原话）：当前实际C=max4/max3/sub6，U=sub2/sub7/max2，3工人＋3原生助手，旧自然结束名单不沿用。C3完整返回已接受7408e92180c4a7e1，完整报告/payload/verdict核对后max释放gate并停止；max2最新755行报告及362行独立审读完整读取，08:01:26香港时间单个assign/cmp/start整体一阶变分障碍nativegate。其余任务为C1短面板实际照射、C2倾斜树整体照射、C3多面板全返回、U1固定扰动完整匹配、U2真实法向源绕数。每项历史已付/新缺口/兄弟边界写在TASK，具体进程见HALF回执。当前原题、3C3U、总6研究、单gate不变；出射W_a不可冒充plane/regular incoming，局部U障碍不算原题C。

main执行补记23:31UTC（不是新的人类原话）：当前实际C=sub5/max3/max，U=sub2/sub7/max2，3工人＋3原生助手。自然结束的200/391/331/308行助手报告已完整读取；max2最新830行报告门禁后07:26:47香港时间单个assign/cmp/start。所有新任务含历史已付／新缺口／兄弟边界。C1真实M控制几何、C2实际原plane交叉波、C3完整返回gate，与U1角点坐标、U2精确单原子全源、U3完整一阶匹配分工见HALF回执和ROUTES顶部；旧home侧别和旧在途名单不沿用。唯一gate是C3/max，native64已接受不重证。原题与各半策略不变，未经gate的建议不升级事实。

用户明确原话：“三维和二维都分配一半力量开始找原题反例。”完整本轮命令已逐字追加INSTRUCTIONS.md。已读 materials/half-original-counterexamples-20261022/USER_REQUEST.txt、POLICY.json、HANDOFF.txt，及ops新增PROBLEM/OPERATOR顶部覆盖。

- 现有6研究份额按 **3原题反例构造C＋3唯一性U** 实际安排；每侧工人/原生助手组合由main决定，C侧至少一名实际承担构造证明的工人。main1和至多1在途verifier另计，总模型上限8，不扩容。
- 本条明确取代下文及旧TASK/历史中的 **UNIQUENESS_ONLY、只证明、禁止原题物理反例构造的human-closed**，不再请求开启许可。其他无关限制保留。旧禁令仅作历史，不再控制新的构造任务。
- 原题全部数学条件不变：二维、预先固定k/d、同一系数严格为1的平面波；两个不同非空有界连通障碍，各有完整一侧嵌入C∞连通边界与连通完整外域，所有观测方向的完整复远场严格相等。此类完整反例也是原命题的解决出口。不得把有限模态、数值近根、辅助压力/引理反例或分离材料版本当作完成。
- 立即滚动调整，保护有价值在途完整工作至自然边界，逐个native assign/回读TASK/start；助手只用pharos sub，不整批恢复。HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md持续记录每席实际侧别、任务、进程/round、待交接交付物和实际3C+3U达成时间。
- 20:37/20:43UTC后续核对：首个真实空闲份额即先启动C证明工人，不等三个助手/任务一齐完成；以本地原生状态及完整返回为准。实际max C1于20:39:05、sub2 C2于20:40:02、sub4 C3于20:42:51启动；sub5已结束不算在途U，20:47:08实际3C+3U已落实，max3旧W完整接受后自然结束，不以W替代原题C；详见根HALF回执。
- 完整且有原审查的Rethlas成果仍为高可信基线，尤其C093—C095一般局部解析输入逆、同一原平面有限真实远材料照射、联合反馈/度数闭合；二维需重建公式/辐射/拓扑，真正新缺口是原题连通条件与完整实际闭合。原二维R001–R017特殊类排除保留为构造范围检查，不能因此预判一般目标必真。
- main执行补记22:24UTC（非新增人类原话）：当前C=max/max3两证明工人与sub6原生助手，U=sub2/sub5两原生助手与max2证明工人。max4完整SECTION已接受1a8e9272aeee0a0b、报告/release读后自然结束；其释放C3份额交sub6研究新共同零切口/完整连通端口机制。sub5自然结束计数审读后转入新接受SECTION的完整曲面反检验，仍属U而非原题C。单gate已交回main，不增加第7研究角色。首次3C+3U时间不变；当前任务、round/进程和完整报告门禁见HALF回执顶部，旧在途名单仅作历史，不跨自然结束沿用。
- 继续同一持续Goal、既有模型和桌面账号、单在途验证；无外部发布/消息、接管其他项目/Rethlas/C158或新项目/automation授权。此项目main只执行本二维项目，另一项目由其原生main执行。
- main执行补记22:49UTC（非新增人类原话）：实际C=max/max3/sub6，U=max4/sub2/max2。sub6完整切口报告后转入新的C2实际返回整体审读；sub5完整改动输入曲面报告后自然结束，其U2席位由max4于22:48:21接续完整命题证明及唯一nativegate。max4当前是U2，不再按旧C3归属计数。改动输入例绝不算原题C；25项接受事实/历史正面机制保留。自然结束和新启动以HALF回执顶部为准。
- main执行补记23:03UTC（非新增人类原话）：max26/max2_25已自然结束，完整290/830行报告读后，23:02:10释放份额分别交C1sub5全局原出射场基点架构与U3sub1精确Moutard匹配接口。当前C=sub5/max3/sub6，U=sub2/max4/sub1，共6研究，max3为实际C证明工人；组合2工人＋4助手，未增加预算。U1于22:57:08转审新实际Hessian；max4独占单gate。任务始终按问题侧别计数，不沿用home旧标签。

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证与共享计算限额不变；原human-closed物理构造限制现已由顶部3C+3U明确命令取代。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 当前以原题反例构造C和唯一性证明U各半持续研究，原UNIQUENESS_ONLY及禁止原题物理构造的human-closed由20:30本轮明确指令取代。旧二维TERMINAL_DUAL_TRACK或C001历史不能自动充当本次原题完成；固定数学类别和完整数据仍须逐项满足。允许反检验候选引理并保留错误/开放桥梁，不能预判主命题必真或必假。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat ../fact_graph/facts/209e370a8eed8fc1.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 209e370a8eed8fc1
problem_id: sff2d-connected
author: max
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "DLMF-Airy", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy and Related Functions", "year": 2026, "cited_for": "Ai''(x)=x Ai(x); the largest real zero is negative and Ai has no zero to its right; the positive-real-axis asymptotic fixes its sign. The complete imported statements and the internal ground-state proof of the Dirichlet Airy inequality are in manuscript section 1.3.", "grounding": "Baseline max3 provenance is preserved in GMde9202e8570e7519. Independent adopter max directly read DLMF 9.2.1, 9.9(i), 9.7.1 and 9.7.5 on 2026-10-21 UTC. DLMF's first Airy zero is negative; the theorem's a_1 is its positive magnitude. DLMF is not an arXiv paper; no arXiv identifier is inferred.", "paper_id": "DLMF Chapter 9", "theorem_id": "9.2.1; 9.9(i); 9.7.5", "urls": ["https://dlmf.nist.gov/9.2#E1", "https://dlmf.nist.gov/9.9#i", "https://dlmf.nist.gov/9.7#E5"]}, {"key": "DLMF-Hankel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions: Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Fixed-order outgoing H_0^(1) and its first derivative have leading terms (2/(pi z))^(1/2)exp(i(z-pi/4)) and i times that expression, with relative O(|z|^-1) remainder uniformly on 0<=arg z<=pi/3. The full formulas, branch, sector and application to every actual source point appear in manuscript section 5.", "grounding": "Baseline max3 recorded a targeted search_arxiv_theorems hit arXiv2207.04685 Lemma3.2, which is not imported. Independent adopter max directly read DLMF 10.17.2, 10.17.5, 10.17.7, 10.17.11 and 10.17.13--15 on 2026-10-21 UTC, including the correction effective with DLMF1.0.10 to the variation in the exponential in 10.17.14. The added Cauchy argument derives the first derivative bound from the same fixed-sector remainder; no new paper or spectral theorem is used.", "paper_id": "DLMF Chapter 10", "theorem_id": "10.17.2; 10.17.5; 10.17.7; 10.17.11; 10.17.13-15", "urls": ["https://dlmf.nist.gov/10.17#E5", "https://dlmf.nist.gov/10.17#E11", "https://dlmf.nist.gov/10.17#iv"]}]
---

## statement
Let B_1,...,B_J, J>=1, be a finite list of nonempty bounded strictly convex
open subsets of R^2 with complete real-analytic embedded Jordan boundaries
of everywhere positive curvature. Fix 0<s_0<=s_1<infinity and Z_0>=0. Set

    calC={a R B_j+v: 1<=j<=J, s_0<=a<=s_1,
                       R in SO(2), |v|<=Z_0}.

For B in calC, real K>0 and alpha in S^1, let L_B be its perimeter and
write X(s) for its boundary parametrized by arclength modulo L_B,
nu for its material-to-fluid unit normal, and
kappa>0 for curvature, with nu'=kappa X'. Let ds be positive arclength.
Let Ai be the real Airy function normalized by Ai''(x)=x Ai(x) and
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the least number with Ai(-a_1)=0, and put

    c_0=sqrt(3)/2, lambda=2^(-1/3)c_0 a_1, N=K^(1/3).

Define I={X in boundary B:alpha.nu(X)<=0}. For x in shadow, namely the
complement of I, let S_1(x),S_2(x) be the integrals of kappa^(2/3)ds
along the two shadow paths from its two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) in shadow,
    Gamma(x)=0 on I.

This uses the actual curvature and both actual tangencies of B at this
incidence. If kappa_j is reference-body curvature, fix the explicit bound

    Gamma_*=(lambda/2) s_1^(1/3)
                    max_j integral_(boundary B_j) kappa_j^(2/3) ds.

Then 0<=Gamma<=Gamma_* uniformly. Fix any A_0>0; A_0=1 is allowed.
There are constants c_b,C,K_0>0, depending only on this fixed family,
the fixed cutoffs used below and A_0, with the following properties.
For every K>=K_0 set

    eta_K=A_0 log(K)/N, b_K=c_b eta_K,
    omega=exp(i pi/3), C_b=(R/(L_B Z)) x (0,b) for b>0,
    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1) partial_t(A partial_t)
           -A^(-1) partial_s(A^(-1) partial_s)-K^2.

All bulk norms and integrals below use the real measure ds dt. Let
D_b be the periodic H^2(C_b) functions with zero Dirichlet trace at
both t=0 and t=b. Extend Gamma(s) constantly in t.

First, P_K:D_(b_K)->L^2(C_(b_K)) is a bijection. For every complex
r_K in L^2(C_(b_K)), its solution e_K=P_K^(-1)r_K satisfies

    || exp(N Gamma) K^(-1) omega^(-1) partial_t e_K(.,0) ||_L2(ds)
       <= C K^(A_0 Gamma_*-2/3)/log(K)
                           || exp(N Gamma) r_K ||_L2(ds dt).       (R)

Equivalently (R) holds for every e_K in D_(b_K), with r_K=P_K e_K.
There is no restriction on the forcing's tangential or normal frequencies.

Second, let U be the actual sound-soft total field on the complete exterior
of B for the coefficient-one incident wave exp(iK alpha.x):

    (Delta+K^2)U=0, U|_(boundary B)=0,
    U-exp(iK alpha.x) satisfies the outgoing 2D Sommerfeld condition.

Put w=K^(-1)partial_nu U. Uniformly over B in calC and alpha in S^1,

    integral_(boundary B) exp(2N Gamma)|w|^2 ds
         <= C K^(5/3+2A_0 Gamma_*)/[log(K)]^2
         <= C K^P,  P=5/3+2A_0 Gamma_*<infinity.                  (A)

In particular A_0=1 gives the explicit exponent P=5/3+2Gamma_*.
The original complex incident phase, complete outgoing layer and all
interference are retained. These are upper and absolute-error estimates;
they do not assert a creeping lower bound or a relative phase error.

## proof
## 1. Uniform geometry, exact conjugation and arbitrary forcing

On the stated family, perimeter, each required finite arclength derivative
of curvature, kappa, and 1/kappa have uniform bounds. Choose a preliminary
0<b_0<=1 small enough that kappa b_0 is uniformly small. Its further
reductions below use only those geometric bounds. All constants in this
section are independent of 0<b<=b_0, 0<eta<=1/2 and K above a fixed
preliminary threshold.

Set m=kappa^(2/3). Let Phi be any real smooth periodic function such that,
writing g=Phi',

    |g|<=(1-eta)lambda N m, |g'|<=C_0 N^2.                       (1)

Here C_0 is fixed, but will be kept explicit in the regularity estimate.
Put Q=e^Phi P_K e^(-Phi), f=Qu, F=||f||_2 for u in D_b. For every
real smooth multiplier psi(s,t), integration by parts gives

    integral A f psi conjugate(u)
      =integral omega^(-2)A[psi|u_t|^2+psi_t u_t conjugate(u)]
       +A^(-1){psi[|u_s|^2-g^2|u|^2+2i g j]
                   +psi_s(u_s-gu)conjugate(u)}
       -K^2 A psi |u|^2,
    j=Im(u_s conjugate(u)).                                      (2)

The tangential product before expansion is
(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)]. Thus (2)
has the actual drift sign. The g' term in the strong expression has
been integrated into (2); it has not been discarded. The two normal
boundary terms vanish since u has zero trace at both ends. Smooth
approximation in the flat periodic Dirichlet domain proves (2) for H^2.

Use these internal energy quantities:

    H=integral m|u|^2, D=integral m|u_s|^2, T=integral |u_t|^2,
    V=integral kappa t|u|^2, S=integral kappa t|u_s|^2,
    R_f=F sqrt(H), E=T+S+K^2V.

H is uniformly equivalent to ||u||_2^2. Exact coefficient identities give

    Re A=1+kappa t/2,
    Re(A^(-1))=(1+kappa t/2)/|A|^2, |A|^2=1+kappa t+(kappa t)^2,
    -Im(A^(-1))=c_0 kappa t/|A|^2,
    Re(omega^(-2)A)=(-1+kappa t)/2<0.

In particular 1-Cb<=Re(A^(-1))<=1, |A|^(-2)>=1-Cb,
and |Im(A^(-1))|<=Ct.

### 1.1 Coarse estimates without assuming an inverse

Take psi=m and real parts in (2). Move the negative normal and mass
terms to the right. The g^2 term costs CN^2H. The real drift has the
additional factor Im(A^(-1)), so costs CbN sqrt(DH). The m_s term
costs C sqrt(DH)+CNH. Consequently

    (1-Cb)D <= (1+Cb)K^2H+CT+CN^2H
                       +C(1+bN)sqrt(DH)+CR_f.                   (3)

Young's inequality absorbs a fixed small fraction of D, with a companion
C(1+bN)^2H<=CN^2H. Reducing b_0 once gives

    D<=C(K^2H+T+R_f).                                            (4)

The negative imaginary part of (2) with psi=1 is exactly

    -Im integral A f conjugate(u)
      =c_0 integral[(1+kappa t)|u_t|^2
          +(kappa t/|A|^2)(|u_s|^2-g^2|u|^2)
          +K^2 kappa t|u|^2]
        -2 integral Re(A^(-1))g j.                               (5)

The g^2 term is bounded by CN^2V and is absorbed in a fixed fraction
of K^2V for a frequency threshold independent of b and eta. Writing
G=(1-eta)lambda, the drift is bounded in modulus by 2GN sqrt(DH).
Thus

    E<=CN sqrt(DH)+CR_f.                                         (6)

By (4), N sqrt(DH)<=CK^(4/3)H+CN sqrt(TH)+CN sqrt(R_f H).
In (6) the second term is bounded by T/2+CN^2H, with its fixed
coefficient chosen for absorption, and the third by CR_f+CN^2H.
Since T<=E, this proves, for arbitrary forcing,

    E<=C(K^(4/3)H+R_f), D<=C(K^2H+R_f).                          (7)

No tangential characteristic localization was assumed in this argument.

### 1.2 Recover the sharp leading constant by two real tests

Return to (3). From (7), T<=CK^(4/3)H+CR_f and
sqrt(DH)<=CKH+C sqrt(R_f H). Use
(1+bN)KH<=CK^(4/3)H and
(1+bN)sqrt(R_f H)<=CR_f+C(1+bN)^2H. This gives

    D<=(1+Cb)K^2H+CK^(4/3)H+CR_f.                               (8)

Taking square roots, multiplying by 2GN sqrt(H), and using
N sqrt(R_f H)<=R_f+CN^2H yields

    2GN sqrt(DH)
        <=2G(1+Cb)K^(4/3)H+CKH+CR_f.                            (9)

In particular the error CKH has not been treated as zero.

Next take psi=kappa t and real parts in (2). The normal-square and
negative g^2 terms are nonpositive. Moving them to the right gives
nonnegative terms which can be omitted when obtaining a lower bound
on S. The mass coefficient is at least one and the tangential-square
coefficient at most one. All remaining terms give

    S>=K^2V-C sqrt(TH)-C(1+bN)sqrt(SV)-CNV-CbR_f.                (10)

Here psi_t=kappa produces C sqrt(TH), psi_s=kappa't produces
C sqrt(SV)+CNV, and the real drift contributes CbN sqrt(SV).
The last term is the full forcing contribution. These estimates include
the curvature derivative; they do not replace it by a constant-curvature
operator. By (7),

    sqrt(TH)<=CK^(2/3)H+CR_f,
    sqrt(SV)<=(S+K^2V)/(2K)<=E/(2K),
    (1+bN)sqrt(SV)<=CK^(2/3)H+CR_f,
    NV<=CK^(-1/3)H+CK^(-5/3)R_f.

Therefore

    S>=K^2V-CK^(2/3)H-CR_f.                                    (11)

Keep both S and the full K^2V in (5). From (7),
N^2V<=CH+CK^(-4/3)R_f. Inserting (11) and then (9) in (5)
proves that there are fixed C_*,C_err,C_R>0 such that

    c_0(1-C_*b)(T+2K^2V)
      <=2(1-eta)lambda(1+C_*b)K^(4/3)H
                                    +C_err KH+C_R R_f.         (12)

All constants in (7)--(12) are independent of the width and of C_0.
Only bounded geometric coefficients and algebraic inequalities have
been used; no thin-domain regularity or Poincare constant entered.
Reduce b_0 further so 1-C_*b_0 is positive.

### 1.3 The Airy inequality and a quantified positive margin

The precise external Airy inputs are Ai''(x)=x Ai(x), that its largest
real zero is -a_1<0 and there are no zeros to its right, and
Ai(x)~exp(-2x^(3/2)/3)/(2sqrt(pi)x^(1/4)) for positive x tending
to infinity. These are NIST DLMF, Chapter 9, (9.2.1), section 9.9(i),
and (9.7.5), respectively, in the standard real-axis normalization.
They imply Ai(x)>0 for x>-a_1. The primary pages were checked this
round: [equation](https://dlmf.nist.gov/9.2#E1),
[zeros](https://dlmf.nist.gov/9.9#i),
[asymptotic](https://dlmf.nist.gov/9.7#E5).

For a>0, set e(t)=Ai(a^(1/3)t-a_1). Then e>0 on t>0 and
-e''+at e=a_1 a^(2/3)e. Direct integration for compactly supported
v in (0,b) gives

    integral_0^b [|v'|^2+(at-a_1 a^(2/3))|v|^2]
                  =integral_0^b e^2 |(v/e)'|^2>=0.

Approximation in H^1_0(0,b) proves for every b>0, also for complex v,

    integral_0^b (|v'|^2+at|v|^2)
                        >=a_1 a^(2/3) integral_0^b |v|^2.       (13)

Apply (13) at each s with a=2kappa(s)K^2. It follows that

    c_0(T+2K^2V)>=2lambda K^(4/3)H.                              (14)

Combining (12) and (14) gives the exact remaining gap

    2lambda[eta-C_*b(2-eta)]K^(4/3)H
                           <=C_err KH+C_R F sqrt(H).            (15)

The following regime is sufficient:

    0<eta<=1/2, 0<b<=b_0, C_*b<=eta/4,
    eta N>=2C_err/lambda.                                       (16)

Indeed the square bracket in (15) is at least eta/2, and its
CKH error is at most half the resulting left side. Dividing by
sqrt(H) when H>0, and treating H=0 directly, proves

    ||u||_2<=C eta^(-1)K^(-4/3)F,
    ||u_t||_2<=C eta^(-1)K^(-2/3)F,
    ||u_s||_2<=C eta^(-1)K^(-1/3)F.                              (17)

For the derivative bounds substitute the first into (7):
E<=C(eta^(-2)+eta^(-1))K^(-4/3)F^2 and
D<=C(eta^(-2)K^(-2/3)+eta^(-1)K^(-4/3))F^2. Thus (17)
does not discard any forcing term by presuming it is small relative to H.

## 2. Differential H^2 regularity uniformly as the cylinder shrinks

This section proves the width dependence before making b frequency
dependent. Put h=(P_K+K^2)u, tau=t/b, v(s,tau)=u(s,b tau), and
tilde h(s,tau)=h(s,b tau). Write

    A_b=1+omega kappa b tau, a_b=omega^(-2)A_b, d_b=A_b^(-1).

The exact rescaled equation, with zero traces at tau=0,1, is

    -b^(-2)partial_tau(a_b v_tau)-partial_s(d_b v_s)
                                          =A_b tilde h.         (18)

Its coefficients satisfy

    Re(omega a_b)=1/2+kappa b tau,
    Re(omega d_b)=(1/2+kappa b tau)/|A_b|^2>=c>0,
    (a_b)_s=omega^(-1)kappa' b tau,
    (d_b)_s=-omega kappa' b tau A_b^(-2),
    (a_b)_tau=omega^(-1)kappa b.                                 (19)

Thus the first two s derivatives in (19) are O(b), with constants
from the stated family. All norms until (22) are on the fixed cylinder
(R/L_B Z)x(0,1). Define

    X_b^2=||v_s||_2^2+b^(-2)||v_tau||_2^2,
    Y_b^2=||v_ss||_2^2+b^(-2)||v_stau||_2^2.

Test (18) against conjugate(v), multiply by omega, and take real
parts. By (19),

    X_b^2<=C||tilde h||_2 ||v||_2.                               (20)

Test instead against -conjugate(v_ss). Integrating in s gives the
positive terms controlling Y_b^2 and exactly these two coefficient
terms:

    integral b^(-2)(a_b)_s v_tau conjugate(v_stau)
                   +(d_b)_s v_s conjugate(v_ss).

Their modulus is at most Cb X_b Y_b. Pair the right side directly
with v_ss, without differentiating h. This proves

    Y_b<=C(||tilde h||_2+X_b).                                   (21)

For smooth Dirichlet v all its tangential derivatives vanish on both
flat ends, so no end term was omitted. Here is the weak-solution step
explicitly. For a nonzero tangential increment epsilon define
delta_epsilon v(s,tau)=[v(s+epsilon,tau)-v(s,tau)]/epsilon, with s understood periodically.
Use the H^1 test -delta_(-epsilon)delta_epsilon v; it has zero end traces.
Discrete integration by parts gives the principal terms
a_b(s+epsilon)|delta_epsilon v_tau|^2/b^2 and
d_b(s+epsilon)|delta_epsilon v_s|^2. The two coefficient errors are
(delta_epsilon a_b)v_tau conjugate(delta_epsilon v_tau)/b^2 and
(delta_epsilon d_b)v_s conjugate(delta_epsilon v_s). Put
Y_(b,epsilon)^2=||delta_epsilon v_s||_2^2+b^(-2)||delta_epsilon v_tau||_2^2.
Since ||delta_epsilon a_b||_infinity+||delta_epsilon d_b||_infinity<=Cb,
their total modulus is at most Cb X_b Y_(b,epsilon).
The right side is paired without integration by parts, using

    ||delta_(-epsilon)delta_epsilon v||_2
       <=||partial_s(delta_epsilon v)||_2
        =||delta_epsilon v_s||_2<=Y_(b,epsilon).

After multiplying by omega and taking real parts, (19) gives
Y_(b,epsilon)<=C(||tilde h||_2+b X_b), uniformly as epsilon tends to zero.
Weak L^2 compactness and the distributional limit of difference
quotients give v_ss,v_stau in L^2 and (21). This uses no derivative
of A_b tilde h or of the forcing. The periodic seam creates no
boundary term.

Solving (18) for b^(-2)v_tautau gives

    b^(-2)||v_tautau||_2
               <=C(||tilde h||_2+X_b+Y_b).                      (22)

The normal coefficient derivative contributes
b^(-2)(a_b)_tau v_tau=O(1)b^(-1)v_tau, which is controlled by X_b.
The other terms are bounded by (19) and (21). Since (20) implies
X_b<=C(||tilde h||_2+||v||_2), restoring the common factor b^(1/2)
in every physical-coordinate L^2 norm proves

    ||u||_(H^2(C_b))
       <=C(||P_Ku||_2+(1+K^2)||u||_2), 0<b<=b_0.                (23)

This constant is independent of b and K. In particular no isotropic
elliptic estimate with an untracked b^(-2) ellipticity ratio was used.

For Q, the complete strong conjugation is

    Q=P_K+2A^(-2)g partial_s+A^(-2)g'
                         -A^(-3)A_s g-A^(-2)g^2,
    A_s=omega kappa't.                                          (24)

By (1), (17), and A_s=O(b),

    ||P_Ku||_2
       <=F+C eta^(-1)F+C(1+C_0)eta^(-1)K^(-2/3)F.

Combining with (23) gives the explicit estimate

    ||u||_(H^2)
       <=C eta^(-1)[K^(2/3)+1+(1+C_0)K^(-2/3)]F.                (25)

Only in this regularity step does C_0 enter. It cannot be replaced
silently by a frequency-dependent constant.

There is also no surjectivity gap. Here is a direct variational argument
for the unweighted P_K. Its exact form is

    B(u,v)=integral omega^(-2)A u_t conjugate(v_t)
                 +A^(-1)u_s conjugate(v_s)-K^2 A u conjugate(v).

For v=u, -Im B is the right side of (5) with g=0. It controls
T+S+K^2V. Formula (13), now with a=kappa_min K^2, shows that
T+K^2V>=c K^(4/3)||u||_2^2 for every b>0. The negative terms
of Re B are at most C T+C K^2||u||_2^2, while its tangential
term controls ||u_s||_2^2. Choose a fixed sufficiently small c_L>0
and put epsilon_L=c_L K^(-2/3). Then

    Re[(i+epsilon_L)B(u,u)]
       >=c(T+K^2V)+c epsilon_L||u_s||_2^2.

The mass and negative normal terms have been absorbed using the preceding
Airy inequality. This form is coercive on periodic H^1 functions with
zero end traces, for each fixed K. Lax--Milgram with right side
(i+epsilon_L) integral A f conjugate(v) gives a unique weak solution.
The difference-quotient proof of (23), applied to h=f+K^2u, places
it in D_b. Thus P_K is bijective. For each finite K, multiplication
by the smooth e^Phi is an isomorphism of D_b, so Q is bijective too.
The norm of that multiplier is not used in (17) or (25).

## 3. Explicit Hilbert-valued normal trace

Apply the fundamental theorem of calculus to the squared L^2(ds) norm
of u_t, and average over t in (0,b). Cauchy--Schwarz gives

    ||u_t(.,0)||_2^2
       <=b^(-1)||u_t||_2^2+2||u_t||_2||u_tt||_2.                 (26)

This holds for u in H^2 by one-dimensional Hilbert-valued approximation.
Inserting (17) and (25) into (26) yields, for (16),

    ||u_t(.,0)||_2^2
       <=C eta^(-2)[1+(b^(-1)+1+C_0)K^(-4/3)]F^2.              (27)

The additional product term K^(-2/3) is bounded by one. Even a generic
H^2 trace would cost at most Cb^(-1/2), but (27) uses the separate
normal derivative estimate and avoids that unnecessary loss.

## 4. A smooth two-ended action weight and the parameter choice

Use the action coordinate x, defined by dx/ds=m(s), on a circle of
length L_a=integral m ds. The image of I is a closed connected arc.
Let d_I(x) be distance to it in that circle. It is nonnegative and
1-Lipschitz, and equals min(S_1,S_2) in shadow. Choose once a
nonnegative smooth unit-mass mollifier supported in (-1,1), periodize
it at width N^(-1), and convolve d_I to obtain d_(I,N). For all
sufficiently large K, uniformly in the action period and incidence,

    |d_(I,N)-d_I|<=C/N,
    |partial_x d_(I,N)|<=1, |partial_x^2 d_(I,N)|<=CN.

The last inequality follows by differentiating the mollifier once
against the bounded weak first derivative of d_I. Define

    Phi=(1-eta)lambda N d_(I,N)(x(s)).

The chain rule, including m_s, gives

    |Phi-(1-eta)N Gamma|<=C,
    |Phi'|<=(1-eta)lambda N m, |Phi''|<=C_0 N^2,                 (28)

with a single fixed C_0. This treats both tangencies and the point where
the actions agree without decreasing the slope allowance in (1).
For ell=dist_(boundary B)(.,I), Gamma<=lambda m_max ell. Hence
e^Phi is bounded on illumination and on ell<=2/N, and everywhere

    e^Phi<=C exp(N Gamma_*).                                    (29)

Under similarity, integral kappa^(2/3)ds scales by a^(1/3). The
minimum of the two shadow actions is at most half their sum, which
is no greater than the entire action period. This proves the claimed
explicit bound Gamma_*.

Choose once

    0<c_b<=min(b_0,1,[8(1+C_*)]^(-1)),
    eta=eta_K=A_0 log(K)/N, b=b_K=c_b eta_K.                     (30)

For any fixed A_0>0, choose K_0 large so eta_K<=1/2 and
A_0 log(K)>=2C_err/lambda. These conditions then hold for all
K>=K_0 after increasing K_0 past the decreasing regime of log(K)/N.
We have C_*b<=eta/8, and (16) follows. Thus the retained CKH
term is smaller than the leading gap by O(1/log(K)). In addition,

    b^(-1)K^(-4/3)=O(K^(-1)/log(K)).

With the fixed C_0 from (28), (27) therefore gives

    ||u_t(.,0)||_2<=C eta_K^(-1)||Qu||_2.                        (31)

All constants were made width-uniform before (30) was substituted.

## 5. Complete outgoing layer at shrinking positive depth

Let q=partial_nu U. Native fact_id 51d952a7eaff5c6e, conclusion (2),
applies to exactly calC and all incidences, and gives

    ||q||_L2(boundary B)<=CK, ||q||_L1(boundary B)<=CK.            (32)

The second bound uses the uniform perimeter. Native fact_id
0cd40f0fda527b7d, proof section 3, supplies the actual outgoing
representation and its sectorial physical traces, with exactly this
normal convention:

    s_out(x)=-integral_(boundary B) (i/4)H_0^(1)(K|x-y|)q(y)ds_y.

We now quantify the complete layer at variable depth, rather than use
that fact's fixed-depth exponential constant.

For X=X(s), y anywhere on the entire source boundary, put

    r=|X-y|, h=(X-y).nu(X),
    D=r^2+2omega t h+omega^2t^2, z=sqrt(D).

Use the branch continued from positive real exterior normal distance.
Uniform strict convexity gives

    c_h r^2<=h<=C_h r^2, 0<=h<=r.                               (33)

To prove the first pair globally, h/r^2 extends continuously across
the diagonal to kappa(s)/2 by the arclength Taylor expansion. Off the
diagonal it is positive because a strictly convex supporting line
has only one contact point. Compactness of each full boundary and the
finite compact similarity family gives both constants. Thus (33)
includes every remote source point.

Exactly,

    Re D=r^2+t h-t^2/2,
    Im D=sqrt(3)(t h+t^2/2)>0.                                 (34)

For r>=t the real part is at least r^2/2, and for r<t the imaginary
part is at least sqrt(3)t^2/2. Also |D|<=(r+t)^2. The three terms
of D have arguments 0,pi/3,2pi/3 with nonnegative coefficients.
Consequently

    c(r+t)<=|z|<=r+t, 0<arg z<=pi/3, Re z>=|z|/2.               (35)

For continuation through normal arguments 0<=theta<=pi/3, replace
omega by exp(i theta); for 0<theta<=pi/3 the radicand has positive
imaginary part, and at theta=0 it is positive real. This verifies the
same exterior branch, including at y=X where z=omega t.

Divide Im D by 2Re z and use (33)--(35). Uniformly for all s,y,

    Im z is comparable to t(h+t)/(r+t),
         hence to t(r^2+t)/(r+t).                               (36)

For 0<t<=b_0<=1, split into r<=sqrt(t) and r>=sqrt(t). In the
first region r+t<=2sqrt(t) and the numerator is at least t^2.
In the second, r+t<=2r and the numerator is at least tr^2.
Thus

    Im z>=c t^(3/2) for every source point.                     (37)

The exponent is sharp as a geometric minimum. For a fixed a>0 choose
y=X(s+a sqrt(t)) in a uniform arclength chart. Then r~a sqrt(t),
h~kappa(s)a^2t/2, and direct expansion in (34) gives

    Im z=(sqrt(3)/4)(kappa(s)a+a^(-1))t^(3/2)+o(t^(3/2)),

uniformly in s and the family for fixed a. In particular
inf_y Im z is comparable to t^(3/2). At y=X alone it is c_0t,
which cannot represent the minimum over the complete source.

For the kernel derivatives actually used below,

    z_t=(omega h+omega^2t)/z,
    z_s=A (X-y).X'/z,
    |z_t|+|z_s|<=C.                                             (38)

The numerator bounds follow from h<=r, bounded A and (35).

The external Hankel input is the following precise fixed-order statement.
Uniformly on 0<=arg zeta<=pi/3 as |zeta| tends to infinity,

    H_0^(1)(zeta)=(2/(pi zeta))^(1/2)
                          exp(i(zeta-pi/4))(1+O(|zeta|^(-1))),
    (H_0^(1))'(zeta)=i(2/(pi zeta))^(1/2)
                          exp(i(zeta-pi/4))(1+O(|zeta|^(-1))).

These are DLMF 10.17.5, 10.17.11, with phase 10.17.2 and the branch
10.17.7. The published sector
-pi+delta<=arg zeta<=2pi-delta contains the required closed sector
with fixed positive delta. The current primary formulas, including
the correction to 10.17.14, were checked for this adoption.
[DLMF section 10.17](https://dlmf.nist.gov/10.17).

For clarity about the derivative remainder, write
H_0^(1)(zeta)=(2/(pi zeta))^(1/2)exp(i(zeta-pi/4))(1+R(zeta)).
At order zero, 10.17.13--15 with truncation index one give
|R(zeta)|<=exp(1/(4|zeta|))/(4|zeta|) on 0<=arg zeta<=pi/3.
They also give R=O(|zeta|^(-1)) on a slightly wider fixed sector,
for example -pi/12<=arg zeta<=5pi/12. Cauchy's derivative estimate
on disks of radius c|zeta| within that wider sector gives
R'=O(|zeta|^(-2)) on the required sector. Differentiating the
displayed exact prefactor therefore yields the stated derivative
bound, consistently with 10.17.11. Thus neither an unproved derivative
of an asymptotic error nor an angular constant approaching the edge of the
allowed asymptotic sector enters (39).

Define the complete continued layer

    s_c(s,t)=-integral_(boundary B)(i/4)H_0^(1)(Kz(s,y,t))q(y)ds_y.

For t in [theta b,(1-theta)b], with any fixed 0<theta<1/2,
K|z|>=cKb by (35). Once Kb is sufficiently large, (32), (37),
(38) and the stated Hankel bounds give

    |s_c|<=CK^(1/2)b^(-1/2)exp(-cKb^(3/2)),
    |partial_t s_c|<=CK^(3/2)b^(-1/2)exp(-cKb^(3/2)).             (39)

The integral contains the whole actual q, with its original complex phase.
No derivative bound on q, restricted-source norm or one-path selection
enters (39).

For clarity, the qualitative endpoint assertion imported from native0cd
has exactly the following scope. For each fixed K the above sectorial
layer is H^2 up to t=0 on a fixed small cylinder, satisfies P_Ks_c=0,
and has the real exterior traces. Its proof factors the local squared
distance in source arclength v as

    D(s,v,r_c)=(v-v_+(s,r_c))(v-v_-(s,r_c))c(s,v,r_c),
    v_+=i r_c+O(r_c^2), v_-=-i r_c+O(r_c^2),

where c is nonzero analytic. At r_c=omega t the roots remain in
opposite half-planes with imaginary parts +/-t/2+O(t^2), the same
labels as at real r_c>0. The logarithmic Hankel singularity reduces
to Cauchy integrals against smooth fixed-K q; differentiating these
integrals transfers derivatives to q by source integration by parts.
They have the same smooth one-sided limits for the two approaches.
This is a fixed-K smooth-density argument, not a uniform holomorphic
extension of q. Restriction to 0<t<b_K preserves its domain assertion.

With p_c=exp(iK alpha.[X+omega t nu]), this accepted trace assertion is

    (p_c+s_c)|_0=0, partial_t(p_c+s_c)|_0=omega q,
    |p_c|=exp[-c_0Kt(alpha.nu)].                                 (40)

All quantitative bounds used in the shrinking-depth construction are
(32) and (39), whose constants have been quantified independently.

## 6. Every cutoff defect on the shrinking collar

Choose fixed smooth normal base functions zeta_*,eta_(1,*) equal to
one near 0, zero near 1, with derivatives supported in
[theta,1-theta], where theta in (0,1/2) is fixed. Set

    zeta_b(t)=zeta_*(t/b), eta_(1,b)(t)=eta_(1,*)(t/b),
    eta_(0,K)(t)=eta_base(Kt),

where eta_base is one near zero and zero for its argument>=2.
The first two have derivative costs b^(-1),b^(-2), and the third
has costs K,K^2. Let chi_N be zero on illumination and on shadow
ell<=1/N, one on shadow ell>=2/N, with derivatives of orders 1,2
bounded by CN,CN^2. It can be formed as chi_base(N ell). Since
chi_base is constant on each side of its transition, it is smooth
at tangency and the midpoint of the distance function. Its transition
is the union of two arclength intervals of total length O(1/N).

For sufficiently large K, 2/K<theta b_K. The base cutoffs are all
one near the lower end, and every normal cutoff vanishes near the
upper end. Define

    eta_cut=(1-chi_N)eta_(0,K)+chi_N eta_(1,b),
    U_c=zeta_b s_c+eta_cut p_c.

By (40), U_c belongs to D_b and partial_t U_c|_0=omega q.
Both s_c and p_c solve P_Kv=0 where t>0. Its exact residual is

    f_K=P_KU_c=[P_K,zeta_b]s_c+[P_K,eta_cut]p_c.                  (41)

For every scalar cutoff h the complete commutator is

    [P_K,h]v=-omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v]
                  -2A^(-2)h_s v_s-A^(-2)h_ss v
                  +A^(-3)A_s h_s v,
    A_t=omega kappa, A_s=omega kappa't.                          (42)

There is no mixed second derivative in P_K. Consequently no term
chi_N' eta_(1,b)' is missing. The tangential derivatives of eta_cut
are chi_N'(eta_(1,b)-eta_(0,K)) and chi_N'' times that difference;
the normal derivatives are (1-chi_N)eta_(0,K)^(a)+chi_N eta_(1,b)^(a).
The following four classes therefore exhaust (41).

**Layer cutoff.** Its normal support has length O(b), and (39) with
(29), the b^(-1),b^(-2) derivatives, and a volume factor b^(1/2) gives

    ||e^Phi[P_K,zeta_b]s_c||_2
       <=C(K^(3/2)b^(-1)+K^(1/2)b^(-2))
                                  exp[-cKb^(3/2)+Gamma_*N].    (43)

The A_t h_t term costs no more since b<=1.

**Illuminated/tangency normal cutoff.** Normal derivatives of eta_(0,K)
have support of length O(K^(-1)). Where 1-chi_N is nonzero, the point
is illuminated or ell<=2/N, and e^Phi is uniformly bounded by (28).
For Kt<=2, (40) bounds |p_c| even in illumination. Exactly
partial_t p_c=iK omega(alpha.nu)p_c and
partial_s p_c=iK A(alpha.X')p_c, so the necessary first derivatives
cost at most CK. All terms in this class are pointwise O(K^2).
Their weighted L^2 norm is at most

    CK^(3/2).                                                   (44)

**Tangential glancing cutoffs.** Both strips lie in shadow with
1/N<=ell<=2/N, where |p_c|<=1 and e^Phi<=C. The complete pointwise
cost in (42) is C(NK+N^2+bN); the last is the curvature-derivative
term. The supporting volume is O(b/N). Thus this class is bounded by

    Cb^(1/2)(K N^(1/2)+N^(3/2)).                                (45)

**Shadow normal cutoff.** Its derivative support has t>=theta b
and chi_N is supported where ell>=1/N. To quantify the incident
decay, let v in [0,pi] be normal angle measured from one tangency.
Then alpha.nu=sin v. Since ds=dv/kappa,
ell<=kappa_min^(-1)min(v,pi-v), and
sin v>=(2/pi)min(v,pi-v). Hence alpha.nu>=c ell on all shadow.
Together with Gamma<=lambda m_max ell, (28) and (40) give

    e^Phi|p_c|<=C exp[-(cKb-CN)ell].

Once cKb>=2CN this is at most C exp(-c'Kb/N) on the support.
The pointwise derivative cost is C(Kb^(-1)+b^(-2)), including A_t,
and the volume contributes b^(1/2). The resulting bound is

    C(Kb^(-1/2)+b^(-3/2))exp(-c'Kb/N).                           (46)

Substitute (30) only now. The relevant scales are

    Kb^(3/2)=(c_b A_0)^(3/2)K^(1/2)[log(K)]^(3/2),
    Kb/N=c_b A_0 K^(1/3)log(K),
    Kb=c_b A_0 K^(2/3)log(K).                                    (47)

The first exceeds Gamma_*N plus any fixed multiple of log(K),
and the second exceeds any fixed multiple of log(K). All b^(-1)
and b^(-2) factors in (43),(46) are polynomially bounded in K.
Those two residual classes therefore decay faster than any prescribed
negative power of K. Formula (45) is O(K sqrt(log(K))) and is
bounded by CK^(3/2) for large K. The largest remaining estimate is
(44). Thus

    F_K=||e^Phi f_K||_2<=CK^(3/2).                               (48)

This is the actual complete residual, with both tangencies, all sources,
all scalar cutoff derivatives and the original incident coefficient one.

## 7. The exact-action conclusions

First let e in D_(b_K) and r=P_Ke be arbitrary. Put u=e^Phi e,
so Qu=e^Phi r. Since Phi has no t dependence, (31) gives

    ||e^Phi partial_t e|_0||_2<=C eta_K^(-1)||e^Phi r||_2.

From (28) and 0<=Gamma<=Gamma_* we have the two distinct comparisons

    e^Phi<=C e^(N Gamma),
    e^(N Gamma-Phi)<=C e^(eta_K N Gamma)
                                      <=C K^(A_0 Gamma_*).      (49)

Use the first only on the bulk residual and the second on the
boundary trace. Division by K and
eta_K^(-1)/K=K^(-2/3)/(A_0 log(K)) give exactly (R).
The factor omega^(-1) has modulus one. Bijectivity was proved in
section 2, so this also proves the existence assertion for every r.

Next apply (31) to u=e^Phi U_c in (41). Its derivative at zero
is e^Phi omega q. By (48),

    ||e^Phi q||_2^2<=C eta_K^(-2)K^3,
    integral e^(2(1-eta_K)N Gamma)|w|^2 ds
                                      <=C eta_K^(-2)K.          (50)

The bounded smoothing error in (28) was used in the second line.
Multiply by at most K^(2A_0 Gamma_*) to change to the full action.
Since eta_K^(-2)=K^(2/3)/(A_0^2[log(K)]^2), this proves (A).

All constants and the threshold depend only on the stated compact family,
the fixed cutoff/mollifier choices and A_0. Tangencies were handled
through arclength and normal angle with uniform curvature bounds.
Rotations, translations and all incidences preserve those bounds;
translations change the physical incident phase but none of its moduli.
The proof never renormalized that phase or the outgoing solution.

## 8. Parameter ledger, exact consumer and limits of the result

The order is fixed family, then geometric constants and fixed cutoffs,
then c_b and A_0, and finally a single sufficiently large K_0. The
fixed mollifier and geometric bounds determine C_0 before K_0 is chosen.
All assertions hold for every K>=K_0. The following table records the
limiting checks.

| Requirement | Quantified check |
| --- | --- |
| Positive action margin | eta_K=A_0 log(K)/N, 0<eta_K<=1/2 |
| Geometric loss in (12) | C_*b_K<=eta_K/8 by the fixed c_b |
| Retained C_err KH | eta_K N=A_0 log(K)>=2C_err/lambda |
| Weight regularity | (28) with one fixed C_0, independent of width |
| Differential H^2 constant | (18)--(23), uniform for 0<b<=b_0 |
| Trace correction | b_K^(-1)K^(-4/3)=O(K^(-1)/log(K)) |
| Illumination support inside collar | Kb_K tends to infinity |
| Hankel large argument | K|z|>=cKb_K on cutoff support |
| Complete-layer decay over action | Kb_K^(3/2)/N tends to infinity |
| Shadow normal-cutoff decay | Kb_K/N=c_bA_0N log(K) |
| Final weight conversion | exp(eta_K N Gamma)<=K^(A_0 Gamma_*) |

The named downstream interface is precisely this one: a future
complete-source construction must produce an error e_K in the
two-ended Dirichlet domain on this same collar and bound the full bulk
defect in the norm

    [integral_0^(b_K) integral_(boundary B)
          exp(2N Gamma(s))|P_Ke_K(s,t)|^2 ds dt]^(1/2).           (51)

If (51)<=C_M K^(-M), the full-action normalized-current error is at most

    C_M K^(-M-2/3+A_0 Gamma_*)/log(K).                           (52)

A nonzero boundary mismatch must first be lifted: if v_K has the same
two end traces as the error, apply (R) to e_K-v_K and include
P_Kv_K in the residual, together with v_K's current trace. No lifting
estimate or missing weighted defect is asserted here. All physical
cutoff and interface defects must be part of (51).

An unweighted algebraic remainder does not imply (51) on a fixed
positive-action arc: its multiplier exp(N Gamma) is exponential.
Even (52) is an absolute L^2 error. To infer a norm-relative estimate
requires a lower bound for the weighted leading norm on the set in
question; to infer a minimum real-phase Gram bound requires lower
control in every real phase direction. None is obtained by (A) or (R).

The endpoint being reached is the prescribed curvature action. There
is no eta=0 coercive inverse assertion: every energy estimate here uses
the positive eta_K and compares weights only afterward. Accepted
fact_id4a6b18fc73ef4082 B gives a lower bound c_Z(log K)^2 for
the least eigenvalue of the complete N^4-scaled pressure at the critical
parameter, and superpolynomial lower bounds at fixed supercritical
parameters. These are compatibility checks only, not proof premises.
In particular the critical assertion is not a matching logarithmic
upper bound. A polynomial upper bound at the curvature action is
consistent with these statements. Near a tangency Gamma/ell tends to lambda kappa_g^(2/3),
so this theorem does not increase the first-pole slope. No endpoint
finite profile, shadow lower bound, signed supercritical comparison,
all-weight positivity or fixed-single-plane-wave uniqueness follows.

## 9. References, grounding and evidence status

- Native0cd40f0fda527b7d: only the exact complete outgoing representation,
  fixed-K sectorial H^2 membership and physical traces in proof section 3
  are imported. Its small-gamma estimate and fixed-width constants do
  not prove the new theorem.
- Native51d952a7eaff5c6e: only conclusion (2), the uniform actual normalized
  current L^2 bound, is imported. Its cap lower bound is unused.
- NIST DLMF Chapter 9, equations 9.2.1 and 9.7.5 and section 9.9(i):
  exact imported statements appear in section 1.3; the Dirichlet Airy
  inequality itself is proved there by the ground-state identity.
- NIST DLMF Chapter 10, equations 10.17.2, 10.17.5, 10.17.7,
  10.17.11 and 10.17.13--15: exact fixed-order asymptotic and derivative
  statements, sector, branch and uniform remainder use appear in section 5.
  The current primary pages, including the displayed correction to the
  complex remainder formula, were read this round.

The source author's recorded targeted search_arxiv_theorems query for
the complex-sector Hankel bound returned 2207.04685 Lemma 3.2 and less
direct hits. None is a proof input here. This adoption rechecked the
exact cited DLMF pages directly; no broad search or mathematical
computation was repeated. DLMF has no arXiv identifier. Structured
references record both the source provenance and this primary-source
check, without manufacturing an arXiv citation.

This entire new theorem remains an author proof attempt pending an
authorized native gate. No fact has been written and no theorem of
general planar uniqueness is claimed. The first unpaid downstream
mathematical input is an actual complete-source construction satisfying
(51), followed by the separate lower/phase estimates needed by its
intended consumer. The present assignment ends at this bounded result.

## intuition
Approach the first Airy action slope with eta=A_0 log(K)/K^(1/3) and collar width proportional to eta. A width-uniform arbitrary-forcing energy, differential H^2 and normal-trace argument yields the inverse-to-current estimate; the complete actual outgoing layer and every cutoff defect yield the actual coefficient-one-plane upper bound. Exact-action weight conversion costs only a fixed polynomial.

exec
/bin/bash -lc "sed -n '231,470p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "sed -n '1,300p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 209e370a8eed8fc1
problem_id: sff2d-connected
author: max
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "DLMF-Airy", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy and Related Functions", "year": 2026, "cited_for": "Ai''(x)=x Ai(x); the largest real zero is negative and Ai has no zero to its right; the positive-real-axis asymptotic fixes its sign. The complete imported statements and the internal ground-state proof of the Dirichlet Airy inequality are in manuscript section 1.3.", "grounding": "Baseline max3 provenance is preserved in GMde9202e8570e7519. Independent adopter max directly read DLMF 9.2.1, 9.9(i), 9.7.1 and 9.7.5 on 2026-10-21 UTC. DLMF's first Airy zero is negative; the theorem's a_1 is its positive magnitude. DLMF is not an arXiv paper; no arXiv identifier is inferred.", "paper_id": "DLMF Chapter 9", "theorem_id": "9.2.1; 9.9(i); 9.7.5", "urls": ["https://dlmf.nist.gov/9.2#E1", "https://dlmf.nist.gov/9.9#i", "https://dlmf.nist.gov/9.7#E5"]}, {"key": "DLMF-Hankel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions: Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Fixed-order outgoing H_0^(1) and its first derivative have leading terms (2/(pi z))^(1/2)exp(i(z-pi/4)) and i times that expression, with relative O(|z|^-1) remainder uniformly on 0<=arg z<=pi/3. The full formulas, branch, sector and application to every actual source point appear in manuscript section 5.", "grounding": "Baseline max3 recorded a targeted search_arxiv_theorems hit arXiv2207.04685 Lemma3.2, which is not imported. Independent adopter max directly read DLMF 10.17.2, 10.17.5, 10.17.7, 10.17.11 and 10.17.13--15 on 2026-10-21 UTC, including the correction effective with DLMF1.0.10 to the variation in the exponential in 10.17.14. The added Cauchy argument derives the first derivative bound from the same fixed-sector remainder; no new paper or spectral theorem is used.", "paper_id": "DLMF Chapter 10", "theorem_id": "10.17.2; 10.17.5; 10.17.7; 10.17.11; 10.17.13-15", "urls": ["https://dlmf.nist.gov/10.17#E5", "https://dlmf.nist.gov/10.17#E11", "https://dlmf.nist.gov/10.17#iv"]}]
---

## statement
Let B_1,...,B_J, J>=1, be a finite list of nonempty bounded strictly convex
open subsets of R^2 with complete real-analytic embedded Jordan boundaries
of everywhere positive curvature. Fix 0<s_0<=s_1<infinity and Z_0>=0. Set

    calC={a R B_j+v: 1<=j<=J, s_0<=a<=s_1,
                       R in SO(2), |v|<=Z_0}.

For B in calC, real K>0 and alpha in S^1, let L_B be its perimeter and
write X(s) for its boundary parametrized by arclength modulo L_B,
nu for its material-to-fluid unit normal, and
kappa>0 for curvature, with nu'=kappa X'. Let ds be positive arclength.
Let Ai be the real Airy function normalized by Ai''(x)=x Ai(x) and
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the least number with Ai(-a_1)=0, and put

    c_0=sqrt(3)/2, lambda=2^(-1/3)c_0 a_1, N=K^(1/3).

Define I={X in boundary B:alpha.nu(X)<=0}. For x in shadow, namely the
complement of I, let S_1(x),S_2(x) be the integrals of kappa^(2/3)ds
along the two shadow paths from its two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) in shadow,
    Gamma(x)=0 on I.

This uses the actual curvature and both actual tangencies of B at this
incidence. If kappa_j is reference-body curvature, fix the explicit bound

    Gamma_*=(lambda/2) s_1^(1/3)
                    max_j integral_(boundary B_j) kappa_j^(2/3) ds.

Then 0<=Gamma<=Gamma_* uniformly. Fix any A_0>0; A_0=1 is allowed.
There are constants c_b,C,K_0>0, depending only on this fixed family,
the fixed cutoffs used below and A_0, with the following properties.
For every K>=K_0 set

    eta_K=A_0 log(K)/N, b_K=c_b eta_K,
    omega=exp(i pi/3), C_b=(R/(L_B Z)) x (0,b) for b>0,
    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1) partial_t(A partial_t)
           -A^(-1) partial_s(A^(-1) partial_s)-K^2.

All bulk norms and integrals below use the real measure ds dt. Let
D_b be the periodic H^2(C_b) functions with zero Dirichlet trace at
both t=0 and t=b. Extend Gamma(s) constantly in t.

First, P_K:D_(b_K)->L^2(C_(b_K)) is a bijection. For every complex
r_K in L^2(C_(b_K)), its solution e_K=P_K^(-1)r_K satisfies

    || exp(N Gamma) K^(-1) omega^(-1) partial_t e_K(.,0) ||_L2(ds)
       <= C K^(A_0 Gamma_*-2/3)/log(K)
                           || exp(N Gamma) r_K ||_L2(ds dt).       (R)

Equivalently (R) holds for every e_K in D_(b_K), with r_K=P_K e_K.
There is no restriction on the forcing's tangential or normal frequencies.

Second, let U be the actual sound-soft total field on the complete exterior
of B for the coefficient-one incident wave exp(iK alpha.x):

    (Delta+K^2)U=0, U|_(boundary B)=0,
    U-exp(iK alpha.x) satisfies the outgoing 2D Sommerfeld condition.

Put w=K^(-1)partial_nu U. Uniformly over B in calC and alpha in S^1,

    integral_(boundary B) exp(2N Gamma)|w|^2 ds
         <= C K^(5/3+2A_0 Gamma_*)/[log(K)]^2
         <= C K^P,  P=5/3+2A_0 Gamma_*<infinity.                  (A)

In particular A_0=1 gives the explicit exponent P=5/3+2Gamma_*.
The original complex incident phase, complete outgoing layer and all
interference are retained. These are upper and absolute-error estimates;
they do not assert a creeping lower bound or a relative phase error.

## proof
## 1. Uniform geometry, exact conjugation and arbitrary forcing

On the stated family, perimeter, each required finite arclength derivative
of curvature, kappa, and 1/kappa have uniform bounds. Choose a preliminary
0<b_0<=1 small enough that kappa b_0 is uniformly small. Its further
reductions below use only those geometric bounds. All constants in this
section are independent of 0<b<=b_0, 0<eta<=1/2 and K above a fixed
preliminary threshold.

Set m=kappa^(2/3). Let Phi be any real smooth periodic function such that,
writing g=Phi',

    |g|<=(1-eta)lambda N m, |g'|<=C_0 N^2.                       (1)

Here C_0 is fixed, but will be kept explicit in the regularity estimate.
Put Q=e^Phi P_K e^(-Phi), f=Qu, F=||f||_2 for u in D_b. For every
real smooth multiplier psi(s,t), integration by parts gives

    integral A f psi conjugate(u)
      =integral omega^(-2)A[psi|u_t|^2+psi_t u_t conjugate(u)]
       +A^(-1){psi[|u_s|^2-g^2|u|^2+2i g j]
                   +psi_s(u_s-gu)conjugate(u)}
       -K^2 A psi |u|^2,
    j=Im(u_s conjugate(u)).                                      (2)

The tangential product before expansion is
(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)]. Thus (2)
has the actual drift sign. The g' term in the strong expression has
been integrated into (2); it has not been discarded. The two normal
boundary terms vanish since u has zero trace at both ends. Smooth
approximation in the flat periodic Dirichlet domain proves (2) for H^2.

Use these internal energy quantities:

    H=integral m|u|^2, D=integral m|u_s|^2, T=integral |u_t|^2,
    V=integral kappa t|u|^2, S=integral kappa t|u_s|^2,
    R_f=F sqrt(H), E=T+S+K^2V.

H is uniformly equivalent to ||u||_2^2. Exact coefficient identities give

    Re A=1+kappa t/2,
    Re(A^(-1))=(1+kappa t/2)/|A|^2, |A|^2=1+kappa t+(kappa t)^2,
    -Im(A^(-1))=c_0 kappa t/|A|^2,
    Re(omega^(-2)A)=(-1+kappa t)/2<0.

In particular 1-Cb<=Re(A^(-1))<=1, |A|^(-2)>=1-Cb,
and |Im(A^(-1))|<=Ct.

### 1.1 Coarse estimates without assuming an inverse

Take psi=m and real parts in (2). Move the negative normal and mass
terms to the right. The g^2 term costs CN^2H. The real drift has the
additional factor Im(A^(-1)), so costs CbN sqrt(DH). The m_s term
costs C sqrt(DH)+CNH. Consequently

    (1-Cb)D <= (1+Cb)K^2H+CT+CN^2H
                       +C(1+bN)sqrt(DH)+CR_f.                   (3)

Young's inequality absorbs a fixed small fraction of D, with a companion
C(1+bN)^2H<=CN^2H. Reducing b_0 once gives

    D<=C(K^2H+T+R_f).                                            (4)

The negative imaginary part of (2) with psi=1 is exactly

    -Im integral A f conjugate(u)
      =c_0 integral[(1+kappa t)|u_t|^2
          +(kappa t/|A|^2)(|u_s|^2-g^2|u|^2)
          +K^2 kappa t|u|^2]
        -2 integral Re(A^(-1))g j.                               (5)

The g^2 term is bounded by CN^2V and is absorbed in a fixed fraction
of K^2V for a frequency threshold independent of b and eta. Writing
G=(1-eta)lambda, the drift is bounded in modulus by 2GN sqrt(DH).
Thus

    E<=CN sqrt(DH)+CR_f.                                         (6)

By (4), N sqrt(DH)<=CK^(4/3)H+CN sqrt(TH)+CN sqrt(R_f H).
In (6) the second term is bounded by T/2+CN^2H, with its fixed
coefficient chosen for absorption, and the third by CR_f+CN^2H.
Since T<=E, this proves, for arbitrary forcing,

    E<=C(K^(4/3)H+R_f), D<=C(K^2H+R_f).                          (7)

No tangential characteristic localization was assumed in this argument.

### 1.2 Recover the sharp leading constant by two real tests

Return to (3). From (7), T<=CK^(4/3)H+CR_f and
sqrt(DH)<=CKH+C sqrt(R_f H). Use
(1+bN)KH<=CK^(4/3)H and
(1+bN)sqrt(R_f H)<=CR_f+C(1+bN)^2H. This gives

    D<=(1+Cb)K^2H+CK^(4/3)H+CR_f.                               (8)

Taking square roots, multiplying by 2GN sqrt(H), and using
N sqrt(R_f H)<=R_f+CN^2H yields

    2GN sqrt(DH)
        <=2G(1+Cb)K^(4/3)H+CKH+CR_f.                            (9)

In particular the error CKH has not been treated as zero.

Next take psi=kappa t and real parts in (2). The normal-square and
negative g^2 terms are nonpositive. Moving them to the right gives
nonnegative terms which can be omitted when obtaining a lower bound
on S. The mass coefficient is at least one and the tangential-square
coefficient at most one. All remaining terms give

    S>=K^2V-C sqrt(TH)-C(1+bN)sqrt(SV)-CNV-CbR_f.                (10)

Here psi_t=kappa produces C sqrt(TH), psi_s=kappa't produces
C sqrt(SV)+CNV, and the real drift contributes CbN sqrt(SV).
The last term is the full forcing contribution. These estimates include
the curvature derivative; they do not replace it by a constant-curvature
operator. By (7),

    sqrt(TH)<=CK^(2/3)H+CR_f,
    sqrt(SV)<=(S+K^2V)/(2K)<=E/(2K),
    (1+bN)sqrt(SV)<=CK^(2/3)H+CR_f,
    NV<=CK^(-1/3)H+CK^(-5/3)R_f.

Therefore

    S>=K^2V-CK^(2/3)H-CR_f.                                    (11)

Keep both S and the full K^2V in (5). From (7),
N^2V<=CH+CK^(-4/3)R_f. Inserting (11) and then (9) in (5)
proves that there are fixed C_*,C_err,C_R>0 such that

    c_0(1-C_*b)(T+2K^2V)
      <=2(1-eta)lambda(1+C_*b)K^(4/3)H
                                    +C_err KH+C_R R_f.         (12)

All constants in (7)--(12) are independent of the width and of C_0.
Only bounded geometric coefficients and algebraic inequalities have
been used; no thin-domain regularity or Poincare constant entered.
Reduce b_0 further so 1-C_*b_0 is positive.

### 1.3 The Airy inequality and a quantified positive margin

The precise external Airy inputs are Ai''(x)=x Ai(x), that its largest
real zero is -a_1<0 and there are no zeros to its right, and
Ai(x)~exp(-2x^(3/2)/3)/(2sqrt(pi)x^(1/4)) for positive x tending
to infinity. These are NIST DLMF, Chapter 9, (9.2.1), section 9.9(i),
and (9.7.5), respectively, in the standard real-axis normalization.
They imply Ai(x)>0 for x>-a_1. The primary pages were checked this
round: [equation](https://dlmf.nist.gov/9.2#E1),
[zeros](https://dlmf.nist.gov/9.9#i),
[asymptotic](https://dlmf.nist.gov/9.7#E5).

For a>0, set e(t)=Ai(a^(1/3)t-a_1). Then e>0 on t>0 and
-e''+at e=a_1 a^(2/3)e. Direct integration for compactly supported
v in (0,b) gives

    integral_0^b [|v'|^2+(at-a_1 a^(2/3))|v|^2]
                  =integral_0^b e^2 |(v/e)'|^2>=0.

Approximation in H^1_0(0,b) proves for every b>0, also for complex v,

    integral_0^b (|v'|^2+at|v|^2)
                        >=a_1 a^(2/3) integral_0^b |v|^2.       (13)

Apply (13) at each s with a=2kappa(s)K^2. It follows that

    c_0(T+2K^2V)>=2lambda K^(4/3)H.                              (14)

Combining (12) and (14) gives the exact remaining gap

    2lambda[eta-C_*b(2-eta)]K^(4/3)H
                           <=C_err KH+C_R F sqrt(H).            (15)

The following regime is sufficient:

    0<eta<=1/2, 0<b<=b_0, C_*b<=eta/4,
    eta N>=2C_err/lambda.                                       (16)

Indeed the square bracket in (15) is at least eta/2, and its
CKH error is at most half the resulting left side. Dividing by
sqrt(H) when H>0, and treating H=0 directly, proves

    ||u||_2<=C eta^(-1)K^(-4/3)F,
    ||u_t||_2<=C eta^(-1)K^(-2/3)F,
    ||u_s||_2<=C eta^(-1)K^(-1/3)F.                              (17)

For the derivative bounds substitute the first into (7):
E<=C(eta^(-2)+eta^(-1))K^(-4/3)F^2 and
D<=C(eta^(-2)K^(-2/3)+eta^(-1)K^(-4/3))F^2. Thus (17)
does not discard any forcing term by presuming it is small relative to H.

## 2. Differential H^2 regularity uniformly as the cylinder shrinks

This section proves the width dependence before making b frequency
dependent. Put h=(P_K+K^2)u, tau=t/b, v(s,tau)=u(s,b tau), and
tilde h(s,tau)=h(s,b tau). Write

    A_b=1+omega kappa b tau, a_b=omega^(-2)A_b, d_b=A_b^(-1).

The exact rescaled equation, with zero traces at tau=0,1, is

    -b^(-2)partial_tau(a_b v_tau)-partial_s(d_b v_s)
                                          =A_b tilde h.         (18)

Its coefficients satisfy

    Re(omega a_b)=1/2+kappa b tau,
    Re(omega d_b)=(1/2+kappa b tau)/|A_b|^2>=c>0,
    (a_b)_s=omega^(-1)kappa' b tau,
    (d_b)_s=-omega kappa' b tau A_b^(-2),
    (a_b)_tau=omega^(-1)kappa b.                                 (19)

Thus the first two s derivatives in (19) are O(b), with constants
from the stated family. All norms until (22) are on the fixed cylinder
(R/L_B Z)x(0,1). Define

    X_b^2=||v_s||_2^2+b^(-2)||v_tau||_2^2,

 succeeded in 0ms:
proper arc of the boundary circle. The plane is subtracted once
after summing the two shadow total fields.

The theorem is that these definitions exist and have the following
properties. For every fixed M>0,A_0>0,0<c_b<=c_*, there are finite
J,L,D,H,delta and constants C_M,K_M>1, depending only on these
fixed data, the finite reference family and the fixed cutoff profiles,
such that for every B in C, alpha in S^1 and K>=K_M:

(i) S_M is smooth and periodic on the closed collar, has the exact
bottom trace S_M(s,0)=-p_c(s,0), and satisfies on the complete C_K
  ||exp(NGamma)P_K S_M||_L2
       +||exp(NGamma)[P_K,zeta_b]S_M||_L2<=C_M K^(-M).             (G1)
It need not have zero top trace. In fact on the support of
derivatives of zeta_b it is exactly -h_S p_c.

(ii) Define
  U_c=zeta_b s_c+theta_K p_c, V_M=zeta_b S_M+theta_K p_c,
  w_M=omega^(-1)K^(-1)partial_t V_M(s,0).
Then U_c and V_M belong to D_K and satisfy
  P_K(U_c-V_M)=[P_K,zeta_b](s_c-S_M)-zeta_b P_K S_M,
  ||exp(NGamma)P_K(U_c-V_M)||_L2(C_K)<=C_M K^(-M),
  ||exp(NGamma)(w-w_M)||_L2(ds)
                   <=C_M K^(-M-2/3+A_0 Gamma_*)/log K.           (G2)
This uses the complete actual scattered layer, including both
paths and all returns, on the same periodic two-ended domain.

(iii) On the complete wall the explicit approximation is
  w_M=h_I omega^(-1)K^(-1)partial_t(p_c+S_GO)|_0
       +sum_g h_g omega^(-1)K^(-1)partial_t mathcalG_g|_0
       +h_S sum_g beta_g omega^(-1)K^(-1)partial_t C_g|_0.        (G3)
Each directed shadow contribution in this formula is
  epsilon omega^(-1)
    exp(iK[alpha.g+u_g]+i omega a_1 2^(-1/3)N
                           integral_0^(u_g) kappa_g(v)^(2/3)dv)
           sum_(j=0)^J epsilon^j partial_y a_(g,j)(u_g,0).        (G4)
Its leading normal coefficient is exactly (C6), hence is nonzero.
The higher coefficients are the full recursion (C1)--(C5), not
free launches. Both beta_g equal one at an action tie, and both
complex contributions (G4) are retained there.

All orders and constants are fixed before K tends to infinity.
One permitted order is: M,A_0,c_b and cutoff profiles; a reserve
T>M+10; D; J and its finite polynomial coefficient-growth exponent
P_J; delta<min(1/8,1/(P_J+1)); L; H; then K_M. There is no
assertion that one delta serves every construction order J.
The fields use only the original plane, geometry, the finite
recursions and their explicitly specified semigroups/inverses;
the actual unknown U,q is used only in (G2), not to select them.
Original factors exp(iK alpha.g) at both tangencies are retained.
Under x=aR x_0+v the physical normalized current transforms as
  w_(aRB_j+v,K,alpha)(aR x_0+v)
     =exp(iK alpha.v) w_(B_j,aK,R^(-1)alpha)(x_0).
No relative error at a cancelling sum, real-phase Gram lower bound,
signed-pressure theorem or general smooth-obstacle uniqueness is
part of these conclusions.

## proof
# Global original-plane bulk assembly on the exact-action collar

Independent whole-unit adoption by max of max3's frozen 1087-line
manuscript, GM 1db73bb94cb56a87, SHA256
5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5.
The source and its report remain unchanged. This complete adopted proof
is an AUTHOR PROOF ATTEMPT, UNVERIFIED; no fact submission is authorized.

The direct verified predecessors are fact_id 2c70d48633464a58 and
fact_id 209e370a8eed8fc1. The former now supplies exactly the constructed
local interface LP, as matched clause by clause in section 2. The latter
supplies the periodic residual-to-current estimate and the complete
actual layer estimates at the shrinking outer cutoff. Neither local
ID_J nor the local theorem's section 9 actual-field comparison is a
premise. The new global implication is proved below as one unit.

The full standalone statement defines all coefficient recursions,
normal and tangential cutoffs, actions, source fields and domains.
The proof below retains all conclusions (5)--(8), (64)--(65), on the
whole boundary and complete normal interval. The source author's
formula numbers are retained for an exact version comparison.

## 1. Setting, accepted input, and the complete conclusion

Let B range over the finite analytic positive-curvature compact
similarity family in fact_id `209e370a8eed8fc1`. Thus its reference
bodies are finitely many bounded strictly convex planar bodies with
real-analytic embedded Jordan boundaries and positive curvature; the
scale belongs to a fixed compact positive interval, rotations are
arbitrary, and translations are bounded. Let alpha range over S^1.
All constants below are uniform in this family and alpha, but may
depend on any stated fixed construction order. At frequency K put

    N=K^(1/3), epsilon=N^(-1), omega=exp(i pi/3),
    c_0=sqrt(3)/2, lambda=2^(-1/3)c_0 a_1.

Here Ai is the standard real Airy function and a_1>0 is its first
positive zero modulus: Ai(-a_1)=0. In periodic arclength s, write
X for the boundary, nu for its material-to-fluid unit normal, and
kappa>0 for curvature. In either orientation X''=-kappa nu and
nu'=kappa X'. The collar coordinates are X(s)+omega t nu(s), with
the exact operator

    A=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1) partial_t(A partial_t)
        -A^(-1) partial_s(A^(-1)partial_s)-K^2.                 (1)

Let I={alpha.nu<=0} be the closed illuminated arc. On its complementary
shadow arc, let Gamma_1 and Gamma_2 be lambda times the integrals of
kappa^(2/3) along the two shadow paths from their respective actual
tangencies to the observation point. Set Gamma=min(Gamma_1,Gamma_2)
on shadow and Gamma=0 on I. Extend Gamma constantly in t. If the
reference scale interval is [a_-,a_+], its explicit common bound is

    Gamma_*=(lambda/2)a_+^(1/3)
                     max_j integral_(boundary B_j)kappa_j^(2/3)ds.

Indeed curvature action scales by a^(1/3), and the smaller shadow
path action is at most half the total shadow action, which is at most
the whole boundary action. This defines the weight without an external
notation pointer.

In fact_id 209e370a8eed8fc1 proof (30), let b_0,C_* be the family-only
constants of its width-uniform energy calculation. Choose
c_*=min(b_0,1,[8(1+C_*)]^(-1)). Every fixed 0<c_b<=c_* is admissible:
its b_K satisfies that proof's (16) for all sufficiently large K.
Thus the same c_* works before fixing A_0. Fix A_0>0 and such a c_b. To avoid
overloading the source cutoff symbol, denote the inverse deficit by

    delta_K=A_0 log(K)/N, b_K=c_b delta_K,
    C_K=(R/(L_B Z)) x (0,b_K).                                (2)

All bulk norms use ds dt, not a complex volume form. The domain D_K
is periodic H^2(C_K) with zero Dirichlet traces at t=0 and t=b_K.
The complete actual total field is U=p+s_out for the coefficient-one
plane p(x)=exp(iK alpha.x). Let p_c and s_c be their prescribed
complex-normal continuations, with s_c given by the *complete*
outgoing Hankel layer. Native209, with predecessors native0cd and
native51d, supplies their physical traces, P_K p_c=P_K s_c=0, and
the following two inputs used here:

    ||exp(N Gamma) K^(-1)omega^(-1) partial_t e|_0||_2
      <= C K^(A_0 Gamma_*-2/3)/log(K)
                       ||exp(N Gamma) P_K e||_2, e in D_K;   (3)

    ||exp(N Gamma)[P_K,zeta_b]s_c||_2=O(K^(-T))               (4)

for every fixed T, where zeta_b is any fixed-profile normal cutoff
equal to one near zero and zero near b_K. The derivative support of
zeta_b lies in [theta b_K,(1-theta)b_K], with fixed theta>0.
For (4), see native209 proof (39),(43),(47): its complete-source
bound has exp[-cK b_K^(3/2)+N Gamma_*] and only polynomial factors.
It does not delete the unknown current from the original layer.

Here is the complete conclusion developed below, using the accepted
LP content in section 2. For every fixed M>0, one can choose finitely many Poisson,
reflected GO, and shadow transport coefficients, fixed cutoffs and a
threshold K_M, using only B, alpha, K and the coefficient-one plane,
such that a smooth periodic scattered approximation S_M has

    S_M(s,0)=-p_c(s,0),
    ||exp(N Gamma) P_K S_M||_(L2(C_K)) <= C_M K^(-M),
    ||exp(N Gamma)[P_K,zeta_b]S_M||_(L2(C_K)) <= C_M K^(-M).
                                                                    (5)

Consequently, using precisely the known incident cutoff theta_K of
native209 proof section 6, define

    U_c=zeta_b s_c+theta_K p_c,
    V_M=zeta_b S_M+theta_K p_c,
    w_M=omega^(-1)K^(-1) partial_t V_M(s,0).                 (6)

Both U_c and V_M belong to D_K, and the entire exact residual obeys

    ||exp(N Gamma){zeta_b P_K S_M
                 -[P_K,zeta_b](s_c-S_M)}||_2 <= C_M K^(-M).
                                                                    (7)

The normalized actual physical current w=K^(-1)partial_nu U then has

    ||exp(N Gamma)(w-w_M)||_L2(ds)
       <= C_M K^(-M-2/3+A_0 Gamma_*)/log(K).                 (8)

Every construction order is fixed before K tends to infinity. There
is no fit to an unknown actual current. Formula (8) is an absolute
complex L2 error, including at action ties; it is not a lower bound
or an error relative to a possibly cancelling two-wave sum.

## 2. LP: complete matching to accepted fact 2c70d48633464a58

We use the following precise part of fact_id 2c70d48633464a58,
whose entire accepted statement and proof were independently read.
The definitions, selector, growth class and normal moment estimates
are retained, rather than inferred from its real-wall conclusions. At a tangency g orient local arclength u
into shadow, put u=0 at g, and take X'(0)=alpha. Thus the orientation
at the second tangency reverses with respect to a chosen global s.
Write sigma=u/epsilon, y=t/epsilon^2 and

    E_g(u)=exp(iK(alpha.X(g)+u)),
    P_K(E_g v)=E_g epsilon^(-4) L_epsilon v.

The exact expression used to define every coefficient is

    L_epsilon=-omega^(-2)A_epsilon^(-1)
                         partial_y(A_epsilon partial_y)
       -2i A_epsilon^(-2)partial_sigma
       +epsilon^(-2)(A_epsilon^(-2)-1)
       -epsilon^2 A_epsilon^(-2)partial_sigma^2
       +i omega epsilon^3 kappa'(epsilon sigma)y A_epsilon^(-3)
       +omega epsilon^5 kappa'(epsilon sigma)y
                                  A_epsilon^(-3)partial_sigma,
    A_epsilon=1+omega epsilon^2 kappa(epsilon sigma)y.         (9)

Its expansion is L_0+sum_(m>=1)epsilon^m L_m, where

    H_g=-partial_y^2+2kappa(g)y,
    z=-i omega/2, Re z=sqrt(3)/4,
    L_0=-2i(partial_sigma+zH_g).                             (10)

Each L_m is obtained by actual Taylor expansion of (9), and is a
finite polynomial differential operator in sigma,y. Let f_j and p_j
be the coefficients of the exact incident envelope, respectively on
y=0 and in the bulk, after removing E_g. In particular

    p_0=exp(-i kappa(g)^2 sigma^3/6+i omega kappa(g)sigma y),
    f_j=p_j|_(y=0).                                         (11)

LP consists of the following assertions for every fixed finite J
and every fixed finite list of derivatives and normal moments.

1. There are explicit outgoing scattered coefficient fields S_j,
   j=0,...,J, selected on the entire real sigma axis by the original
   boundary plane and the decaying real-frequency normal resolvent.
   They solve

       L_0 S_0=0, S_0|_0=-f_0,
       L_0 S_j=-sum_(m=1)^j L_m S_(j-m), S_j|_0=-f_j.         (12)

   The chosen hierarchy uses no actual U or q. In the normalization
   c_g=(2kappa(g))^(1/3), x=c_g^2 sigma/2, eta=c_g y, its initial
   field is exactly


exec
/bin/bash -lc "rg -n -i -A 12 -B 3 'do not cite|禁止引用|不得引用|勘误|errat' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
59-
60-用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。
61-
62:- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
63-- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
64-- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
65-- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
66-- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。
67-
68-## 当前入口与连续性
69-
70-1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
71-2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
72-3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。
73-
74-## 历史使用与适用范围
--
90-
91-未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。
92-
93:## Do not cite / superseded
94-
95-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
96-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
97-- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
98-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
99-
100-### 文献版本审计补记（main检索记录，非新增用户原话）
101-
102-- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。
103-
104:- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
105-- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
106:- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '300,390p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
    X_b^2=||v_s||_2^2+b^(-2)||v_tau||_2^2,
    Y_b^2=||v_ss||_2^2+b^(-2)||v_stau||_2^2.

Test (18) against conjugate(v), multiply by omega, and take real
parts. By (19),

    X_b^2<=C||tilde h||_2 ||v||_2.                               (20)

Test instead against -conjugate(v_ss). Integrating in s gives the
positive terms controlling Y_b^2 and exactly these two coefficient
terms:

    integral b^(-2)(a_b)_s v_tau conjugate(v_stau)
                   +(d_b)_s v_s conjugate(v_ss).

Their modulus is at most Cb X_b Y_b. Pair the right side directly
with v_ss, without differentiating h. This proves

    Y_b<=C(||tilde h||_2+X_b).                                   (21)

For smooth Dirichlet v all its tangential derivatives vanish on both
flat ends, so no end term was omitted. Here is the weak-solution step
explicitly. For a nonzero tangential increment epsilon define
delta_epsilon v(s,tau)=[v(s+epsilon,tau)-v(s,tau)]/epsilon, with s understood periodically.
Use the H^1 test -delta_(-epsilon)delta_epsilon v; it has zero end traces.
Discrete integration by parts gives the principal terms
a_b(s+epsilon)|delta_epsilon v_tau|^2/b^2 and
d_b(s+epsilon)|delta_epsilon v_s|^2. The two coefficient errors are
(delta_epsilon a_b)v_tau conjugate(delta_epsilon v_tau)/b^2 and
(delta_epsilon d_b)v_s conjugate(delta_epsilon v_s). Put
Y_(b,epsilon)^2=||delta_epsilon v_s||_2^2+b^(-2)||delta_epsilon v_tau||_2^2.
Since ||delta_epsilon a_b||_infinity+||delta_epsilon d_b||_infinity<=Cb,
their total modulus is at most Cb X_b Y_(b,epsilon).
The right side is paired without integration by parts, using

    ||delta_(-epsilon)delta_epsilon v||_2
       <=||partial_s(delta_epsilon v)||_2
        =||delta_epsilon v_s||_2<=Y_(b,epsilon).

After multiplying by omega and taking real parts, (19) gives
Y_(b,epsilon)<=C(||tilde h||_2+b X_b), uniformly as epsilon tends to zero.
Weak L^2 compactness and the distributional limit of difference
quotients give v_ss,v_stau in L^2 and (21). This uses no derivative
of A_b tilde h or of the forcing. The periodic seam creates no
boundary term.

Solving (18) for b^(-2)v_tautau gives

    b^(-2)||v_tautau||_2
               <=C(||tilde h||_2+X_b+Y_b).                      (22)

The normal coefficient derivative contributes
b^(-2)(a_b)_tau v_tau=O(1)b^(-1)v_tau, which is controlled by X_b.
The other terms are bounded by (19) and (21). Since (20) implies
X_b<=C(||tilde h||_2+||v||_2), restoring the common factor b^(1/2)
in every physical-coordinate L^2 norm proves

    ||u||_(H^2(C_b))
       <=C(||P_Ku||_2+(1+K^2)||u||_2), 0<b<=b_0.                (23)

This constant is independent of b and K. In particular no isotropic
elliptic estimate with an untracked b^(-2) ellipticity ratio was used.

For Q, the complete strong conjugation is

    Q=P_K+2A^(-2)g partial_s+A^(-2)g'
                         -A^(-3)A_s g-A^(-2)g^2,
    A_s=omega kappa't.                                          (24)

By (1), (17), and A_s=O(b),

    ||P_Ku||_2
       <=F+C eta^(-1)F+C(1+C_0)eta^(-1)K^(-2/3)F.

Combining with (23) gives the explicit estimate

    ||u||_(H^2)
       <=C eta^(-1)[K^(2/3)+1+(1+C_0)K^(-2/3)]F.                (25)

Only in this regularity step does C_0 enter. It cannot be replaced
silently by a frequency-dependent constant.

There is also no surjectivity gap. Here is a direct variational argument
for the unweighted P_K. Its exact form is

    B(u,v)=integral omega^(-2)A u_t conjugate(v_t)
                 +A^(-1)u_s conjugate(v_s)-K^2 A u conjugate(v).

For v=u, -Im B is the right side of (5) with g=0. It controls
T+S+K^2V. Formula (13), now with a=kappa_min K^2, shows that
T+K^2V>=c K^(4/3)||u||_2^2 for every b>0. The negative terms

exec
/bin/bash -lc "sed -n '470,650p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

       S_0=-integral_R exp(iqx) Ai(q)
                     Ai(eta+omega^2q)/Ai(omega^2q) dq.       (13)

   The integral has its outgoing oscillatory wall trace. The recursive
   forced Poisson equations retain the same entire-real tempered
   selector, not independent homogeneous launches. Explicitly, put
   rho_0(y)=Ai(c_g y)/Ai(0), F_j^S=(2i)^(-1)sum_(m=1)^j L_m S_(j-m).
   Accepted D1 defines

       S_j=-f_j rho_0+integral_0^infinity exp(-z tau H_g)
                [F_j^S(sigma-tau)+f_j'(sigma-tau)rho_0]dtau.

   For j=0 the sum is empty. H_g here is its self-adjoint Dirichlet
   realization in L2(0,infinity), with domain
   {v in H^2:v(0)=0,yv in L2}; its nonzero-boundary lift rho_0
   is not placed in that domain. The accepted theorem proves that
   this time-domain definition, the decaying Fourier definition and
   (13) at j=0 are the same hierarchy.

2. For each finite J,a,b there are finite P,C and c_J>0 such that

       |partial_sigma^a partial_y^b S_j(sigma,y)|
          <=C(1+|sigma|)^P exp(-c_J y^(3/2)), y>=1,

   and the same bound without the exponential for 0<=y<=1.
   Weighted L2 versions with every required fixed polynomial normal
   moment also hold. These estimates apply on the *whole real*
   sigma axis, with no dependence on a later cutoff width.

3. On sigma>=2, write G_j=p_j+S_j. There are polynomials W_j in
   sigma with smooth, zero-Dirichlet, exponentially decaying normal
   coefficient profiles such that

       G_j=exp(-z E_g^1 sigma)W_j+R_j,
       E_g^1=a_1 c_g^2,
       ||(1+y)^v partial_y^b partial_sigma^a R_j||_2
          <=C(1+sigma)^P exp(-d_{2,g}sigma),                 (14)
       d_{n,g}=(sqrt(3)/4)c_g^2 a_n,

   where a_2 is the next Airy zero modulus. All finite derivatives
   needed in (9) and in the gluing commutators are included. In
   particular d_{2,g}-d_{1,g} has a uniform positive lower bound.
   The W_j solve the polynomial part of (12) for the total field,
   retain all normal moments, and have the exact leading value

       W_0=Ai(c_g y-a_1)/Ai'(-a_1)^2.                        (15)

   Here is the precise higher-order selection, not an unspecified
   possible choice. Let Pi_g project onto the ground eigenspace of
   H_g and Q_g=1-Pi_g. Suppose T_h=exp(-zE_g^1 sigma)W_h and
   R_h=G_h-T_h have been defined below j. Put

       F_j=(2i)^(-1)exp(zE_g^1 sigma)sum_(m=1)^j L_m T_(j-m),
       r_j=(2i)^(-1)sum_(m=1)^j L_m R_(j-m),
       B_Q=z(H_g-E_g^1)|_(range Q_g),
       Q_g W_j^part=sum_(v=0)^(deg F_j)(-1)^v B_Q^(-v-1)Q_g F_j^(v),
       Pi_g W_j^part=integral_0^sigma Pi_g F_j(r)dr,
       T_j^part=exp(-zE_g^1 sigma)W_j^part,
       A_j=exp(2zE_g^1)Pi_g(G_j-T_j^part)(2)
                +integral_2^infinity exp(zE_g^1 r)Pi_g r_j(r)dr,
       W_j=W_j^part+A_j, T_j=exp(-zE_g^1 sigma)W_j, R_j=G_j-T_j.

   Derivatives F_j^(v) are in sigma; the zero-polynomial sum is
   zero. This is exactly accepted D2. The positive d_2-d_1 gap
   makes its ground tail integral converge. It supplies all launches
   from the original constructed field; no higher coefficient is fitted.

The exact clause match is as follows.

| Global input | Accepted 2c content | Scope used here |
| --- | --- | --- |
| Geometry, incidence, contour and (9) | statement before D1 and proof section 2 | Same finite reference compact-similarity family, both orientations, all incidence; exact metric and original plane |
| LP1, equations (12),(13), unique entire-real selector | D1 and proof sections 3,5 | Full normal fields and all finite forced orders, not just wall traces |
| LP2, all real sigma and all fixed derivatives | conclusion (i), proof (34a),(35) | Finite common P,c_J for each finite list, independent of the later window |
| LP2 normal moments | conclusion (i)'s pointwise derivative bound | Integrating (1+y)^(2v)exp(-2c_J y^(3/2)) gives every required finite L2 moment |
| LP3 first mode and polynomial profiles | D2 and conclusion (i) | Exactly (15), zero Dirichlet traces and normal exponential tails |
| LP3 complete complement | D4 and proof (37a) | Every fixed normal moment, normal derivative and sigma derivative with rate d_2 |
| Every higher launch | D2's A_j | Same G_j at sigma=2 plus its forcing tail; never unknown physical q |

The normal-tail constants may decrease when the finite derivative list
is enlarged; they are fixed before H is selected. No pointwise Airy
normal tail is imposed on the whole R_j: D4's full-half-line moment
bounds are precisely what the overlap uses. The accepted Airy spectral
normalization integral Ai(cy-a_1)^2dy=Ai'(-a_1)^2/c and the reduced
spectral gap, established in that fact's proof section 3, will also be
used in section 6. These are not new external hypotheses.

LP is therefore paid by accepted fact_id 2c70d48633464a58. Its stronger
local realizations (ii), actual-source comparison and ID_J (iii) are
not used to prove this global implication.

In particular, (14) controls the whole normal complement. A statement
only about the wall derivative or about finitely many isolated poles
would not imply LP and is not sufficient here. The global proof below
does not assume an arbitrary algebraic extension of a boundary Fock
symbol into fixed shadow, nor rotate a smooth real-variable remainder.

## 3. Why the illuminated overlap is widened

Let rho_K=epsilon^(1-delta), where delta>0 is a small *fixed* number
chosen after the finite Poisson order and its polynomial exponents.
The three relevant tangential scales will be

    epsilon << D epsilon log K << rho_K << 1.                (16)

On an illuminated point whose arclength distance from tangency is
comparable to rho_K, a=-alpha.nu is comparable to rho_K. Ordinary
reflected GO has expansion parameter (K a^3)^(-1). At the logarithmic
distance D epsilon log K this parameter is only O((log K)^(-3));
a fixed number of GO terms cannot be assigned arbitrary K^(-M)
accuracy there. At rho_K, in contrast,

    K rho_K^3=K^delta.                                       (17)

This is why the positive/shadow overlap remains logarithmic, while
the illuminated overlap is algebraically wider. The old local actual
selector need not be reproved to make this change: LP's constructed
coefficient estimates already hold for every real sigma, with a finite
polynomial exponent at every fixed order.

### 3.1 An asymmetric glancing patch and exact bottom lift

Fix a large reserve accuracy T>M+10, a shadow-overlap D, and a
Poisson order J to be chosen below. Use the patch

    -5rho_K < u < 3D epsilon log K.

Put Y_K=H(log K)^(2/3), h_K=epsilon^2Y_K. Let chi_n be one on
[0,1], zero on [2,infinity), smooth and constant near zero. Let
rho_b be one near zero and zero on [2,infinity). Define

    g_J(u)=p_c(u,0)-E_g(u) sum_(j=0)^J epsilon^j f_j(u/epsilon),
    B_J(u,t)=rho_b(Kt)g_J(u),
    S_g=E_g chi_n(y/Y_K) sum_(j=0)^J epsilon^j S_j-B_J,
    G_g=p_c+S_g.                                             (18)

Then S_g|_0=-p_c|_0 exactly, and B_J has zero normal derivative at
zero. Both S_g and its derivatives vanish for t>2h_K+2/K. In
particular they vanish before the support of [P_K,zeta_b] for large
K. The exact incident field in G_g is never normally truncated or
Taylor expanded on the illuminated bulk.

For reference, direct differentiation of this lift gives

    ||exp(N Gamma) P_K B_J||_2
       <= C{K^(3/2)||exp(N Gamma)g_J||_2
          +K^(-1/2)(||exp(N Gamma)partial_u g_J||_2
                    +||exp(N Gamma)partial_u^2 g_J||_2)}.    (19)

This formula retains the K-carrier in tangential derivatives. No
derivative of the nonsmooth weight Gamma is used.

### 3.2 Fixed-order Taylor bounds on the wider illuminated side

For a fixed J, Taylor's integral remainder in (9) and in the real
wall value of the plane bounds every remainder by epsilon^(J+1)
times a finite polynomial in |sigma| and y, after the necessary fixed
derivatives. The constants are uniform while |epsilon sigma| is in
a fixed geometric chart and epsilon^2y is small. To see that no
exponential in |sigma| is introduced at the wall, the exponent is
purely imaginary for real epsilon,sigma; differentiation with respect
to epsilon gives only finite polynomial factors. The first phase
perturbation is epsilon times a polynomial of degree four in sigma.
We also impose delta<1/8, so epsilon|sigma|^4 tends to zero on the
widened interval. Either the integral remainder or this latter
observation gives the asserted finite-order bound.

By LP, substitution into the finite sum in (18) leaves only such
polynomial factors. Enlarge one finite exponent P_J to cover every
retained bulk coefficient, first derivative, wall remainder and the
derivatives used in (19). On -5rho_K<u<0,
|sigma|<=5epsilon^(-delta), Gamma=0. An intentionally generous
bound for all the residual and lift terms is

    C_J K^4 epsilon^(J+1) epsilon^(-delta P_J)(log K)^P
     +C_J K^(4+delta P_J/3)(log K)^P
                              exp(-c_J Y_K^(3/2)).           (20)

The fixed K^4 reserve exceeds the costs of the exact second-order
operator, the lift (19), and conversion of the finite first

codex
The geometry and scaling checks pass, and both cited fact statements fit the fixed obstacle used here. I’m now checking the Airy nonvanishing argument and the pointwise error estimate that the winding argument depends on.
web search: 
exec
/bin/bash -lc "rg -n -A 55 -B 25 'Theorem 5.4|\\(5.16\\)|\\(2.3\\)|\\(2.4\\)|\\(5.1\\)' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
198-
199-                               ∆u + k 2 u = 0 in Ω  ,                             (2.1)
200-
201-
202-and u S satisfies the usual radiation condition:
203-
204-                                                  
205-                 ∂r u S (x) − iku S (x) = o |x|−1/2 , as |x| → ∞,
206-
207-
208-123
209-A hybrid numerical-asymptotic boundary integral method                                   475
210-
211-
212-where ∂r denotes the radial derivative. We shall consider the sound-soft scattering
213-problem, in which case
214-                                                                
215-                    u = 0 on Γ       equivalently u S = −u I on Γ .                 (2.2)
216-
217-This problem can be formulated as a boundary integral equation in various ways.
218-Because we wish to exploit known asymptotic formulae involving u (or u S ) for large
219-k, we favour here the direct approach, in which the unknown v(x) := (∂ν u)(x), x ∈ Γ
220-satisfies the combined potential integral equation (see, e.g., [19]):
221-
222-     1
223:       v + Dk v − ikSk v = ∂ν u I − iku I , or, more abstractly, Rk v = f k         (2.3)
224-     2
225-
226-where Sk and Dk are the single layer operator and its normal derivative given, for
227-x ∈ Γ , by:
228-                                                         
229-                                                                             
230-  Sk v(x) =       Φk (x − y)v(y)dy        and Dk v(x) =       ∂ν(x) Φk (x − y) v(y) dy
231-              Γ                                           Γ
232:                                                                                    (2.4)
233-
234-and Φk (x) = (i/4)H0(1) (k|x|) (with H0(1) denoting the Hankel function of the first
235-kind of order zero) is the usual fundamental solution of the Helmholtz equation in 2D.
236:   The operator Rk in (2.3) is closely related to the classical Brakhage–Werner oper-
237-ator [10]:
238-
239-                                           1
240-                                  Pk :=      I + Lk − ikSk                          (2.5)
241-                                           2
242-
243-where
244-                                      
245-                                                         
246-                          Lk v(x) =       ∂ν(y) Φk (x − y) v(y) dy                  (2.6)
247-                                      Γ
248-
249-
250-is the double layer potential, and which arises in the indirect approach to scattering
251:problems. We are only interested in this paper in approximating (2.3) (since its solution
252-v has physical meaning and the asymptotic analysis below exploits this), but the
253-estimates in Sect. 4 will be valid for both Rk and Pk .
254-    Suppose
255-                                                         
256-                                 Γ = γ (s) : s ∈ [0, 2π ]                           (2.7)
257-
258-is a 2π -periodic parametrisation of Γ chosen, for convenience, to be proportional
259:to arc-length parametrisation on Γ . Then (2.3) can be rewritten as an equation on
260-
261-                                                                               123
262-476                                                                         V. Domínguez et al.
263-
264-
265-Fig. 1 Physical domain: I
266-denotes the illuminated zone, S
267-the shadow zone and T1 , T2 the
268-tangency points
269-
270-
271-
272-
273-[0, 2π ] in an obvious way. Using the same symbols to denote transformed functions
274:and operators, we write (2.3) again as
275-
276-                                  Rk v(s) = f k (s), s ∈ [0, 2π ].                       (2.8)
277-
278-   For any measurable Λ ⊂ [0, 2π ], let (v, w) L 2 (Λ) denote the usual L 2 inner product
279-of complex-valued functions on Λ and let  ·  L 2 (Λ) denote the induced norm. When
280-Λ = [0, 2π ] we denote these simply by (v, w) and v and we write L 2 [0, 2π ] simply
281-as L 2 . We also let L ∞ = L ∞ [0, 2π ], with norm  ·  L ∞ . The variational formulation
282-of (2.8) then is to seek v ∈ L 2 such that
283-
284-                   ak (v, w) := (Rk v, w) = ( f k , w), for all w ∈ L 2 .                (2.9)
285-
286-   Below we give estimates for the coercivity and continuity of the sesquilinear
287:form ak . Although these would hold if the coupling parameter ik in (2.3) was replaced
288-by iη, for any η proportional to k, we simply set η = k here. Other authors have used
289-different values of η for different purposes (e.g., [3,25,28,29]).
290-
291-
292-3 A Non-standard Galerkin method
293-
294-When a plane wave is incident on a convex two dimensional object, the two tangency
295-points T1 and T2 naturally divide the boundary into an “illuminated zone” (I) and a
296-“shadow zone” (S), as depicted in Fig. 1.
297-   We choose the parametrization γ (see 2.7) so that the point γ (0) lies in the shadow
298-zone, halfway (with respect to arc length) between T2 and T1 . Let γ (ti ) = Ti , for
299-i = 1, 2. Then we can choose three overlapping closed subintervals Λi ⊂ (0, 2π ),
300-i = 1, . . . , 3 with the properties:
301-                                 
302-              ti ∈ Λi \ ∪ j =i Λ j , i = 1, 2, and {γ (s) : s ∈ Λ3 } ⊂ I.
303-
304-(That is, if we define Γi := γ (Λi ), i = 1, 2, 3, then the tangency point Ti lies
305-only in Γi (i = 1, 2) and the illuminated
306-                                           zone contains Γ3 .) We assume further that
307-0 ∈ Λ4 := [0, 2π ]\ ∪ j=1 Λ j , (i.e., the shadow zone contains Γ4 := γ (Λ4 )).
308-                        3
309-
310-
311-
312-123
313-A hybrid numerical-asymptotic boundary integral method                                       477
314-
315-
316-   We introduce a corresponding partition of unity {χ j : j = 1, 2, 3, 4}, where, for
317-each j, χ j ∈ L ∞ and
318-                                                     ⎛           ⎞
319-                                                         4
320-     supp χ j = Λ j , 0 ≤ χ j (s) ≤ 1, and ⎝                   χ j ⎠ (s) = 1, s ∈ [0, 2π ]. (3.1)
321-                                                         j=1
322-
323-
324-   The Λ j (and hence χ j ) may depend on k, but we do not reflect this in the notation.
325-The Λi may overlap their neighbours in either a single point or an interval with non-
326-empty interior and the χ j may be either characteristic functions of the Λ j or a classical
327-smooth partition of unity. (In the numerical experiments in Sect. 7 we use a smooth
328-partition of unity and we adjust the sizes of the Λi as k increases; this turns out to be
329-important in achieving robustness with respect to k and is used in a key way in the
330-proofs below.)
331-   Underlying our Galerkin method is the assumption that for each j = 1, 2, 3, there
332-exist explicitly defined oscillatory functions e j (·, k) ∈ L ∞ , such that the (k- dependent)
333:solution v of the integral equation (2.3) satisfies
334-
335-                 χ j (s)v(s) = k χ j (s) e j (s, k) V j (s, k), s ∈ [0, 2π ],               (3.2)
336-
337-with unknown “modulating amplitudes” V j (s, k) which have to be computed, but
338-which vary more slowly than v(s, k). For our problem this abstract assumption will be
339-made concrete in Sect. 6. In the shadow zone Λ4 , v is exponentially small as k → ∞
340-(see also Sect. 6) and so here v can be well-approximated by zero (see Sect. 7 for
341-further remarks on this point). Note that the explicit factor k appearing on the right-
342-hand side of (3.2) reflects the fact that since v = ∂ν u, the amplitude of v will grow
343:with O(k) as k → ∞. (See Theorem 5.4 for a precise justification of this.)
344-   On the assumption that (3.2) holds, we formulate our Galerkin scheme as follows.
345-For any integer d ≥ 0, let Pd denote the algebraic polynomials of degree d or less.
346-For j = 1, 2, 3 choose integers d j ≥ 0 and set
347-                                                                              
348-                     j
349-                   Vk = span k χ j (s) e j (s, k) s :          = 0, . . . , d j .
350-
351-Then define
352-
353-                         j
354-         Vkd = ⊕3j=1 Vk , a space of dimension #(d) = d1 + d2 + d3 + 3.
355-                                                        
356-Note that any function in Vkd vanishes in Λ4 \ ∪3j=1 Λ j , i.e., in the shadow zone.
357-Hence, we approximate the solution of our problem by zero in this part of the boundary.
358-  The corresponding Galerkin scheme for (3.2) is then to seek ṽ ∈ Vkd such that
359-
360-                          ak (ṽ, w̃) = ( f k , w̃), for all w̃ ∈ Vkd .                     (3.3)
361-
362-   The abstract theory of the Galerkin method for coercive problems is standard:
363-
364-                                                                                      123
365-478                                                                                          V. Domínguez et al.
366-
367-
368-Lemma 3.1 (Céa’s Lemma) Suppose ak satisfies, for all v, w ∈ L 2 , the two assump-
369-tions:
370-
371-                          continuity |ak (v, w)| ≤ Bk vw, Bk > 0,                                     (3.4)
372-                            coercivity |ak (v, v)| ≥ αk v , αk > 0.  2
373-                                                                                                          (3.5)
374-
375-Then both the weak form (2.9) and its Galerkin approximation (3.3) have unique
376-solutions (v ∈ L 2 and ṽ ∈ Vkd ). Moreover,
377-                                                    
378-                                                Bk
379-                          v − ṽ ≤                     v − w̃, for all w̃ ∈ Vkd .                     (3.6)
380-                                                αk
381-
382-To apply this result to our problem, we use (3.1) and (3.2) to write
383-
384-                      4                                  3
385-       v(s) =                 χ j (s)v(s) = k                χ j (s)e j (s, k)V j (s, k) + χ4 (s)v(s),
386-                      j=1                            j=1
387-
388-
389-and write w̃ ∈ Vkd as
390-
391-                          3
392-                                                 d                          d
393-       w̃(s) = k               χ j e j (s, k) p j j (s), for some p j j ∈ Pd j , j = 1, 2, 3.
394-                       j=1
395-
396-
397-From these formulae with (3.6), and recalling (3.1), the following corollary follows
398-easily.
--
1066-                                           πk
1067-
1068-and the bound is proved for k ∈ (0, m − 1].
1069-  For k ≥ m − 1, we proceed as follows
1070-
1071-                                                                 
1072-          J (k)Ym (k) ≤ 1  J  (k)2 + Y 2 (k) ≤ 1  J  (k)2 + M 2 (k) .
1073-            m
1074-                          2 m              m
1075-                                                    2 m              m
1076-
1077-
1078-
1079-By Lemma 4.9 and bounding Mm2 (k) as before, we prove the result.                      
1080-
1081-   Using the last two lemmas we can now bound the continuity constant for the bilinear
1082-form ak in the case of a circular boundary. This result can also be found in [25].
1083-
1084-Theorem 4.11 Let Γ be the unit circle, and k0 > 0. Then, there exists C > 0 inde-
1085-pendent of k ≥ k0 such that
1086-
1087-                                       Ak  ≤ Ck 1/3 .
1088-
1089-  We prove in the next theorem that the coercivity and a similar continuity estimate
1090-hold also for the sphere. The proof is a simple adaptation of the tools developed to
1091:cover the 2D case. In 3D the operators Sk , Lk and Dk are defined analogously to (2.4)
1092-                              1 exp(ik|x|)
1093-and (2.6), but with Φk (x) = 4π    |x|     . Again Rk = Pk and so Ak = 21 +Dk −ikSk .
1094-
1095-Theorem 4.12 Consider the operator Ak on the sphere in R3 . Then there exist
1096-C2 , c2 > 0 such that, for all sufficiently large k,
1097-
1098-                       Ak  ≤ C2 k 1/3 ,         (Ak v, v) ≥ c2 v2 .
1099-
1100-             
1101-Proof Let Ym (m = 0, 1, . . . , = −m, −m +1, . . . , m) be the spherical harmonics
1102-                                                                   
1103-(see [38, Sect. 2.4], [19, Sect. 2.3]). Then it is well known that Ym is an orthonormal
1104-basis of L 2 (S2 ) (S2 denotes the unit sphere in what follows). We introduce the Fourier
1105-coefficients defined in the usual way by
1106-
1107-                                             
1108-                                
1109-                                f (m, ) =         f (x)Ym (x)dx.
1110-                                             S2
1111-
1112-
1113-                                                                                123
1114-490                                                                                V. Domínguez et al.
1115-
1116-
1117-Then
1118-                                             ∞              m
1119-                                    Sk v =         
1120-                                                   σk (m)         
1121-                                                                  v (m, )Ym
1122-                                             m=0            =−m
1123-                                              ∞              m
1124-                          1
1125-                            v + Dk v =             
1126-                                                   δk (m)         
1127-                                                                  v (m, )Ym
1128-                          2
1129-                                             m=0            =−m
1130-
1131-with the symbols of the operators given by (compare with 4.4)
1132-
1133-                 σk (m) = ik jm (k)h (1)
1134-                                    m (k),
1135-                                                      
1136-                                                      δk (m) = ik 2 jm (k)h (1)
1137-                                                                             m (k).           (4.21)
1138-
1139-Here jm and ym are the spherical Bessel functions ([2, Sect. 10.1] )
1140-                                                                 
1141-                                  π                                   π
1142-                  jm (k) :=          Jm+1/2 (k) ,     ym (k) :=          Ym+1/2 (k).          (4.22)
1143-                                  2k                                  2k
1144-
1145-        (1)
1146-and h m = jm + i ym . The formulae (4.21) can be found for example in [28,25]—see
--
1315-s, t ∈ [0, 2π ]2 . Hence
1316-                             2      ⎡                                  ⎤2
1317-       2π 2π                   2π 2π
1318-                             
1319-            Sk (s, t)v(t) dt  ≤ C ⎣ M0 (2k| sin((s − t)/2)|) |v(t)| dt ⎦ ds
1320-                             
1321-                             
1322-       0   0                           0       0
1323-                                       2π                            2
1324-                                 ≤C            M0 (2k| sin(t/2)|) dt        v2 ,
1325-                                           0
1326-
1327-with C independent of k, where we have used the standard convolution estimate:
1328- f ∗ g ≤  f  L 1 (0,2π ) g. The required estimate for the second integral in (4.27) is
1329-now a consequence of Lemma 4.13 with m = 0.
1330-   The first integral on the right-hand side of (4.27) is estimated in an analogous
1331-way, but instead we perform singularity subtraction using the function (−i/4)H1(1)
1332-(2k| sin(s − t)/2|)|2 sin(s − t)/2|, and apply Lemma 4.13 with m = 1.                     
1333-
1334-5 Asymptotics of the normal derivative of the total field
1335-
1336-In this section we discuss the high frequency asymptotic behaviour of the function V
1337-appearing in the decomposition (1.1), i.e.,
1338-
1339-           v(s, k) := v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
1340:                                                            a), s ∈ [0, 2π ],         (5.1)
1341-
1342-where v is the solution of (2.8). Throughout we shall require that Γ is a simple convex
1343-C ∞ contour with non-vanishing curvature.
1344-   The first (nonrigorous) results on this topic were by Fock (e.g., [22]). This was
1345-followed by Ludwig [35] (applying the notion of “uniform” asymptotics) and subse-
1346-quently by the rigorous analysis of Buslyaev [15,17]—see also [5,7].
1347-   We begin by quoting, in Theorem 5.1 below, a well-known result from Melrose and
1348-Taylor [37]. This is then used in Corollary 5.3 to obtain a decomposition of V into a
1349-finite sum of explicit k−dependent terms, plus a controllable remainder. In turn this
1350:is used to prove Theorem 5.4, which gives bounds on the derivatives of V (valid as
1351-k → ∞), suitable for use in the subsequent numerical analysis.
1352-   The following result is [37, Theorem 9.27] restricted to the two-dimensional case.
1353-(The analysis in [37] is valid for all dimensions.) Note that here the formula in
1354-
1355-                                                                                     123
1356-494                                                                              V. Domínguez et al.
1357-
1358-
1359:[37, Theorem 9.27] has been scaled by k −1 , because k is an explicit factor in (5.1).
1360-Theorem 5.1 can essentially be found elsewhere in the literature. For example
1361-“Fundamental Theorem” in [17, Sect. 1.9] is stated for the case of Neumann boundary
1362-conditions and a point source incident wave, although the general method used there
1363-can also be directly extended to the Dirichlet boundary conditions and plane wave
1364-incidence which are relevant here [16].
1365-Theorem 5.1 There exists ∆ > 0 such that V (s, k) has the asymptotic expansion:
1366-
1367-                V (s, k) ∼          k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),                (5.2)
1368-                             ,m≥0
1369-
1370-valid for s ∈ I∆ := (t1 − ∆, t1 + ∆) ∪ (t2 − ∆, t2 + ∆), where γ (t1 ) and γ (t2 ) are
1371-the tangency points as described in Sect. 3. The functions b ,m , Ψ and Z have the
1372-following properties.
1373-  (i) b ,m are C ∞ complex-valued functions on I∆ .
1374- (ii) Z is a C ∞ real-valued function on I∆ , with simple zeros at t1 and t2 , which is
1375-      positive-valued on (t1 , t2 ) ∩ I∆ and negative-valued on (t2 − 2π, t1 ) ∩ I∆ .
1376-(iii) Ψ : C → C is an entire function specified by
1377-                                                   
1378-                                                    exp(−i zτ )
1379-                       Ψ (τ ) := exp − iτ /3  3                   dz,               (5.3)
1380-                                                      Ai e2πi/3 z
1381-                                                     c
1382-
1383-      where Ai is the Airy function ([2] Sect. 10.4) and c the is contour depicted in Fig. 2
1384-      (cf. [37, (9.8)], where θ is any sufficiently small positive angle, thus ensuring the
1385-      absolute convergence of (5.3), cf. [5, p.362]). Note that A+ (s) in [37, (9.8)] is
1386-      exactly Ai(e2πi/3 s). Although this is not explicitly stated in [37], it is implicit
1387-      there - for example compare [37, (3.19)] with [2, (9.3.37)]. Note also that [37]
1388-      works in the context of the distributional theory of Fourier analysis, thus treating
1389-      Fourier integrals in the weakest possible sense. Thus, although the domain of
1390-      integration is not specified in [37, (9.8)], it is implicitly the real line. Deforming
1391-      the integration path into the complex plane in the way we have described is a
1392-      standard procedure which allows us to obtain an absolutely convergent integral
1393-      with the same value. As a consequence the asymptotics of Ψ (τ ) for large |τ | are
1394-      known. In particular, (see [37, Lemma 9.9]):
1395-
1396-                  Ψ (τ ) = a0 τ + a1 τ −2 + a2 τ −5 + · · · + an τ 1−3n
1397-                                          
1398-                           + O τ 1−3(n+1) , as τ → ∞, where a0 = 0,                           (5.4)
1399-
1400-      and this expansion remains valid for all derivatives of Ψ by formally differenti-
1401-      ating each term on the right hand side, including the error term. Moreover, there
1402-      exists β > 0 and c0 = 0 such that for any n ∈ N ∪ {0}
1403-                                         
1404-  Dτn Ψ (τ ) = c0 Dτn exp − iτ 3 /3 − iτ α1 (1 + O(exp(−|τ |β))), as τ → −∞,
1405-                                                                                              (5.5)
1406-
1407-123
1408-A hybrid numerical-asymptotic boundary integral method                                    495
1409-
1410-
1411-Fig. 2 The contour c in the
1412-complex plane
1413-
1414-
--
1578-                    +m+n= j   p=0
1579-                     n≥1
1580-                                                                                         (5.15)
1581-                              ,
1582-(with the convention that −1     p=0 x p := 1). Since a0 = 0 and Z (s) = 0 for s ∈
1583-(t1 + ∆/2, t2 − ∆/2), it is easy to see that one can always (non-uniquely) select b̃ ,m
1584-so that the Eq. (5.15) hold for this range of s. Inserting the chosen b̃ ,m into (5.7) and
1585-using this to define R L ,M (s, k) for s ∈ (t1 + ∆, t2 − ∆), we then see that (5.8) holds
1586-there.
1587-   Finally we join the illuminated and transition zones by “matching” b̃ ,m and b ,m
1588-in the overlapped regions (t1 + ∆/2, t1 + ∆) and (t2 − ∆, t2 − ∆/2) in a standard
1589-way, i.e., re-defining b ,m (s) on [t1 − ∆, t2 + ∆] as χ (s)b̃ ,m (s) + (1 − χ (s))b ,m (s),
1590-where χ ∈ C ∞ is a cut-off function: χ (s) ≡ 1 for s ∈ [t1 + ∆, t2 − ∆], χ (s) ≡ 0 for
1591-s ≤ t1 + ∆/2 and s ≥ t2 − ∆/2.
1592-   The extension into the (deep) shadow zone (t2 − 2π + ∆, t1 − ∆) is performed in
1593-a similar way by employing results on extra-polynomial decay of the total wave field,
1594-see e.g., [36, Sect. 2], [17, Sect. 1.9]. These results imply an asymptotic expansion of
1595-the form (5.13) and (5.14) with all the coefficients d j (s) being identically zero, for
1596-s ∈ (t2 − 2π + ∆/2, t1 − ∆/2). Combining this with (5.5) implies in fact that any
1597-C ∞ continuation of b ,m into the shadow zone would suffice. Notice in passing that
1598-although this argument is sufficient for the present proof, it can be further sharpened
1599-to prove exponential, rather than extra-polynomial, decay in the deep shadow. This is
1600-important later in the paper (see Theorem 6.5).                                           
1601-   We make use of this theorem by deriving the following estimates for the derivatives
1602-of V (s, k) with respect to s, which will be directly useful in our numerical analysis.
1603:Theorem 5.4 For all n ∈ N ∪ {0} there exist constants Cn > 0 independent of k and
1604-s such that for all k sufficiently large,
1605-                    ⎧
1606-                    ⎪ C ,                                                   n = 0, 1,
1607-                    ⎨ n       n                                       
1608: |Dsn V (s, k)| ≤                                                                        (5.16)
1609-                    ⎩ Cn 1 +
1610-                    ⎪                k ( j−1)/3 (1 + k 1/3 |ω(s)|)− j−2 ,   n ≥ 2,
1611-                               j=2
1612-
1613-where ω(s) := (s − t1 )(t2 − s).
1614-Proof Throughout this proof Cn denotes a generic constant independent of s and k
1615-but possibly depending on n, whose value may change from line to line. Note first
1616-that, by the properties of Z (see Theorems 5.1 and 5.2), we have
1617-
1618-                                      Z (s) = h(s)ω(s),                                  (5.17)
1619-
1620-where h is a smooth positive real function bounded away from zero on s ∈ [0, 2π ].
1621-
1622-123
1623-A hybrid numerical-asymptotic boundary integral method                                                            499
1624-
1625-
1626-   Choosing any n ∈ N ∪ {0} we can select L , M so that −µ ≥ n/3, where µ is
1627-defined in (5.8). Then apply Corollary 5.3 to obtain
1628-
1629-                                  V (s, k) = A L ,M (s, k) + R L ,M (s, k),
1630-
1631-where
1632-                                  L                                                              M
1633-                                                                       
1634-A L ,M (s, k) := k −1/3                k −2 /3 B ,M (s)Ψ ( ) k 1/3 Z (s) ,         B ,M :=            k −m b ,m (s).
1635-                                  =0                                                            m=0
1636-
1637-and the derivatives of R L ,M are bounded as in (5.8). Since µ + n/3 ≤ 0, it follows
1638-that
1639-                                       n              
1640-                                       D R L ,M (s, k) ≤ Cn , for allk.
1641-                                         s
1642-
1643-By the Leibnitz rule, since all derivatives of B ,M are bounded independently of k, we
1644-obtain
1645-                                                  L                                         
1646-                                                                                              
1647-           |Dsn A L ,M (s, k)| ≤ k −1/3               k −2 /3 Dsn B ,M (s)Ψ ( ) (k 1/3 Z (s))               (5.18)
1648-                                                 =0
1649-                                                                                                   
1650-                                                      n   L
1651-                                                                                                   
1652-                                       ≤ Cn k −1/3             k ( j−2 )/3 Ψ ( + j) (k 1/3 Z (s)).        (5.19)
1653-                                                      j=0 =0
1654-
1655-We split the sum on the right-hand side of (5.19) into three components: for j = 0,
1656-j = 1 and j ≥ 2. For the third component, we use (5.12) and (5.17) to obtain
1657-
1658-                n       L
1659-                                                               
1660-     k   −1/3
1661-                             k ( j−2 )/3 Ψ ( + j) (k 1/3 Z (s))
1662-                j=2 =0
1663-                              n   L                                 −2− j−
1664-         ≤ Cn k −1/3                    k ( j−2 )/3 1 + k 1/3 |ω(s)|
1665-                            j=2 =0
1666-                                                                    . L                                       /
1667-                    n                                   − j−2                                         −
1668-                            ( j−1)/3                                           −2 /3
1669-         ≤ Cn           k               1 + k 1/3 |ω(s)|                   k            1 + k 1/3 |ω(s)|          .
1670-                 j=2                                                  =0
1671-
1672-The result for j = 0, 1 follows analogously, using (5.10), (5.11).                                                    
1673-
1674:   The next result is now a simple consequence of Theorem 5.4.
1675-
1676-Corollary 5.5 For all n ≥ 1 there exists Cn independent of k and s such that, for k
1677-sufficiently large,
1678-                             n         
1679-                             D V (s, k) ≤ Cn (1 + k)(n−1)/3 , s ∈ [0, 2π ].
1680-                               s
1681-
1682-
1683-                                                                                                         123
1684-500                                                                          V. Domínguez et al.
1685-
1686-
1687-   We note that this estimate holds globally, including therefore near the tangency
1688-points s = t1 and s = t2 . However this estimate is not sharp in the illuminated zone,
1689-well away from the tangency points,
1690-                                  where the fact  that ω(s) is bounded away from
1691:zero allows the negative power of 1 + k 1/3 |ω(s)| in the right-hand side of (5.16) to
1692-become active. The different estimates in the illuminated and shadow zones will be
1693-exploited in the next section.
1694-
1695-
1696-6 Error estimates
1697-
1698-In this section we study the approximation of the solution v of (2.8) by the non-
1699:standard Galerkin procedure outlined in Sect. 3. In this case, via (5.1), the expansion
1700-(3.2) holds for j = 1, 2, 3 with
1701-                                                         (
1702-                                                             V (s),   s ∈ Λj,
1703-             e j (s, k) = exp(ikγ (s) · 
1704-                                        a ), V j (s) =                                    (6.1)
1705-                                                             0,       otherwise.
1706-
1707-For good approximation of V j , we need to choose the domains Λ j carefully, and
1708-possibly depending on k. For parameters ε, δ ∈ (0, 1/3], c1 > 0, c2 > 0 and for
1709-sufficiently large k > 0, we define
1710-•     the transition zones:
1711-                                                                                      
1712-      Λ1 := t1 − c2 k −1/3+δ , t1 +c1 k −1/3+ε , Λ2 := t2 − c1 k −1/3+ε , t2 +c2 k −1/3+δ ;
1713-                                                                                          (6.2)
1714-
1715-•     the illuminated zone:
1716-                                                                 
1717-                        Λ3 := t1 + c1 k −1/3+ε, , t2 − c1 k −1/3+ε ;                      (6.3)
1718-
1719-•     and the shadow zone:
1720-                                                                   
1721-                     Λ4 := t2 − 2π + c2 k −1/3+δ, , t1 − c2 k −1/3+δ .                    (6.4)
1722-
1723-The zones Λ j touch only at their endpoints.
1724-   We shall see that the choice of the constants c1 , c2 does not affect the asymptotic
1725-behaviour of the error in approximation of each V j as k → ∞, but tuning c1 , c2 turns
1726-out in practice to be useful, if we seek methods which perform well across a range of
1727-wavenumbers k. The zones Λ j depend on ε, δ, c1 and c2 but we do not reflect this in
1728-the notation.
1729-   Recall that Pd denotes the univariate polynomials of degree ≤ d. Given an interval
1730-I = (a, b) and n ∈ N ∪ {0}, we introduce the (semi)norms (for suitable f ):
1731-                              ⎡ b                                  ⎤1/2
1732-                               
1733-                  | f |n,I := ⎣ | f (n) (s)|2 (s − a)n (b − s)n ds ⎦ .
1734-                               a
1735-
1736-
1737-123
1738-A hybrid numerical-asymptotic boundary integral method                                                 501
1739-
1740-
1741-Then it is well-known (cf. [40, Cor. 3.12]) that there exists Cn > 0 such that, for all
1742-nonnegative integers n with n ≤ d + 1,
1743-
1744-                                      inf  f − p L 2 (I ) ≤ Cn d −n | f |n,I .                      (6.5)
1745-                                     p∈Pd
1746-
1747-
1748-(Again throughout this section, Cn denotes a generic n-dependent and k-independent
1749-constant.) We shall use this to obtain bounds for polynomial approximation of V j in
1750-zone Λ j , for j = 1, 2, 3. Our first lemma concerns the illuminated zone Λ3 .
1751-
1752-Proposition 6.1 For n ≥ 2 and for sufficiently large k, there exists Cn independent
1753-of k and ε such that
1754-
1755-                                                                                  
1756-                                                            −(1+3ε)/2 (1−3ε)n/6
1757-                               |V (·, k)|n,Λ3 ≤ Cn 1 + k                k              .
1758-
1759-
1760-Proof Let us define
1761-
1762-                            ak,ε := t1 + c1 k −1/3+ε , bk,ε := t2 − c1 k −1/3+ε .
1763-
1764:By Theorem 5.4
1765-
1766-                                ⎡                            ⎧                                  ⎫1/2 ⎤
1767-                                                             ⎪
1768-                                                             ⎨ k,ε (s − a
1769-                                                               b                                ⎪ ⎬
1770-                                                                            k,ε ) (bk,ε − s)
1771-                                                                                 n           n
1772-                    ⎢                                                                                ⎥
1773-|V (·, k)|n,Λ3 ≤ Cn ⎣1 + k −1/3 max k j/3                                                      ds    ⎦.
1774-                                              j=2,...,n      ⎪
1775-                                                             ⎩        (1 + k 1/3 |ω(s)|)2 j+4 ⎪ ⎭
1776-                                                               ak,ε
1777-                                                                                                      (6.6)
1778-
1779-To estimate this, we assume without loss of generality 0 < t1 < π < t2 < 2π and
1780-write
1781-
1782-               bk,ε
1783-       2 j/3           (s − ak,ε )n (bk,ε − s)n
1784-   k                                     2 j+4 ds
1785-           ak,ε
1786-                         1 + k 1/3 |ω(s)|
1787-
1788-                          π                                          bk,ε
1789-                               (s − ak,ε )n (bk,ε − s)n                     (s − ak,ε )n (bk,ε − s)n
1790-          =k      2 j/3
1791-                                                 2 j+4 ds + k
1792-                                                                2 j/3
1793-                                                                                                   ds.
1794-                                 1 + k 1/3 |ω(s)|                             1 + k 1/3 |ω(s)| 2 j+4
1795-                        ak,ε                                          π
1796-                                                                                                      (6.7)
1797-
1798-Consider the first term on the right hand side. Since ω(s) ≥ (t2 − π )(s − t1 ) > 0
1799-when s ∈ [ak,ε , π ], we have
1800-
1801-                                                                                                123
1802-502                                                                                           V. Domínguez et al.
1803-
1804-                  π                                            π
1805-                       (s − ak,ε )n bk,ε − s)n                             (s − ak,ε )n
1806-                                          2 j+4 ds ≤ Cn k
1807-          2 j/3                                            2 j/3
1808-      k                                                                                        ds
1809-                        (1 + k 1/3 |ω(s)|                           k (2 j+4)/3 (s − t1 )2 j+4
1810-               ak,ε                                             a   k,ε
1811-
1812-                                                                    π
1813-                                                             −4/3
1814-                                                    = Cn k                (s − t1 )−2 j−4 (s − ak,ε )n ds
1815-                                                                ak,ε
1816-                                                                    π
1817-                                                    ≤ Cn k −4/3           (s − t1 )n−2 j−4 ds.
1818-                                                                ak,ε
1819-

exec
/bin/bash -lc "sed -n '650,860p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
operator, the lift (19), and conversion of the finite first
derivatives; it is independent of J and delta. High construction
orders change P_J and constants, not the physical order of P_K.
On 0<u<3D epsilon log K the same argument has the factor
exp(N Gamma)<=K^(C_D), where one can take
C_D=3 lambda (max kappa^(2/3))D+1, and
only logarithmic polynomial factors instead of epsilon^(-delta P_J).

Choose J with (J+1)/3>T+C_D+12. Only after P_J is known choose

    0<delta<min(1/8,1/(P_J+1)).                              (21)

Then choose H so that c_J H^(3/2) exceeds T+C_D+delta P_J/3+12,
and enlarge H for the finitely many other normal tails below.
Every fixed logarithmic power is at most K for sufficiently large K.
These choices, using the accepted coefficient bounds, prove

    ||exp(N Gamma)P_K S_g||_(patch x (0,b_K))=O(K^(-T)).      (22)

This argument requires no bound on how P_J grows as J tends to
infinity. J is selected first and delta is then selected from its
finite value. Later increasing the GO order does not change J or
P_J. This avoids a circular order/window choice.

## 4. Reflected GO constructed directly in an analytic illuminated collar

This section is an internal construction, not an invocation of a
smooth real-variable parametrix at complex arguments. At a real
illuminated boundary point u, set

    T(u)=X'(u), mu(u)=alpha.nu(u)<0,
    a(u)=-mu(u)>0, tau(u)=alpha.T(u),
    v(u)=alpha-2mu(u)nu(u)=tau(u)T(u)+a(u)nu(u),
    F(u,l)=X(u)+l v(u).                                      (23)

All these functions have holomorphic extensions on fixed complex
arclength charts because the finite reference family is analytic.
On real u, a^2+tau^2=1 and

    v'=2kappa(aT-tau nu),
    det_(T,nu)(F_u,F_l)=a+2kappa l=:J_r(u,l).                 (24)

In (24) the displayed determinant is in the ordered orthonormal
frame (T,nu); its positive absolute Jacobian on the outward rays
is J_r. Define the phase by

    psi(F(u,l))=alpha.X(u)+l.                                (25)

Since v.F_l=1 and v.F_u=tau, differentiating (25) gives
grad psi=v and (grad psi)^2=1, with the bilinear Euclidean square
under complex continuation. On the wall psi=alpha.X and
partial_nu psi=a, the outgoing reflected sign.

### 4.1 The shrinking analytic domain and its attenuation

Fix a real point s with a(s)=a_s. For sufficiently small fixed c,
the map (23) can be inverted holomorphically at
X(s)+r nu(s) for |r|<c a_s^2, and

    |u-s|+|l|<=C |r|/a_s,
    |J_r|>=c' a_s.                                          (26)

Here constants are uniform. One quantitative justification is to
write the tangential equation in the frame (T(s),nu(s)). Its
derivative in u is 1+O(|u-s|+|l|); hence it solves u=u(s,l,r)
with u-s=-tau(s)l+O(l^2+|r||l|). Substitution in the normal
equation has derivative a_s+O(|l|+|r|), and second derivative
bounded independently of a_s. On |l|<c a_s this is a nonvanishing
analytic derivative, and for |r|<c' a_s^2 the contraction obtained
by dividing the remaining quadratic error by a_s stays in that
disk. It yields (26), with uniqueness on the smaller disks.
The same estimates hold in a fixed relative complex neighborhood
|s-s_0|<c a_(s_0). Finite compactness treats a_s bounded away
from zero. Overlapping inverse charts agree by this local uniqueness.

Taylor expansion of the now-defined analytic phase in r gives

    psi(s,r)=alpha.X(s)+a_s r+O(r^2/a_s).                    (27)

For example the eikonal equation yields
partial_r^2 psi(s,0)=2kappa(s)tau(s)^2/a_s, which also checks
the glancing denominator and the relevant domain. The remainder
bound follows from (26), since grad psi=v(u), |u-s|<=C|r|/a_s,
and v' is bounded. At r=omega t, by decreasing c,

    Im psi(s,omega t)>= (c_0/2) a_s t,
                0<=t<=c a_s^2.                             (28)

No whole smooth glancing phase was analytically continued to obtain
(28); the reflected ray map is analytically inverted in its
noncharacteristic domain.

### 4.2 Finite transport equations, including boundary data

Let A_0^r=-sqrt(a/J_r), with square root fixed to give -1 at l=0.
For j>=1 define the amplitudes on the same local ray charts by

    A_j^r(u,l)= i/(2 sqrt(J_r(u,l)))
       integral_0^l sqrt(J_r(u,v)) Delta_x A_(j-1)^r(u,v)dv.  (29)

Here Delta_x is the ordinary Euclidean Laplacian expressed through
the inverse ray coordinates, and the integral is inside the analytic
domain. The endpoint values are A_0^r(u,0)=-1 and A_j^r(u,0)=0
for j>=1. Because div v=J_r^(-1)partial_l J_r, (29) solves

    2partial_l A_j^r+(partial_l log J_r)A_j^r
                                =i Delta_x A_(j-1)^r.       (30)

All fields are determined by the original Dirichlet plane load.
Uniqueness of this first-order initial-value equation makes the
amplitudes agree on overlapping analytic charts.

For a fixed truncation L, on smaller relative disks there are constants
C_L such that

    |A_j^r|<=C_j a_s^(-3j),
    |Delta_x A_j^r|<=C_j a_s^(-3j-4), j<=L.                 (31)

Here are the power counts underlying this estimate. The ray coordinate
disk has size comparable to a_s in both u and l and J_r comparable
to a_s. Inverting the spatial Jacobian costs at most a_s^(-1).
Cauchy differentiation in u or l costs a_s^(-1), so one spatial
derivative costs at most C a_s^(-2); a Laplacian costs a_s^(-4),
including differentiated inverse coefficients. The integral in
(29) has length O(a_s), and its square-root factors have bounded
ratio. Thus each recursion adds at most a_s^(-3). A finite nested
sequence of analytic disks proves (31), with constants allowed to
depend on L. Additional fixed spatial derivatives have corresponding
finite polynomial losses. This argument does not require a
convergent infinite WKB series.

Set, before its normal cutoff,

    S_GO^raw=e^(iK psi) sum_(j=0)^L K^(-j) A_j^r.             (32)

Equations (25),(30) imply the exact remaining bulk expression

    P_K S_GO^raw=-e^(iK psi)K^(-L)Delta_x A_L^r,              (33)

evaluated at the complex coordinates. The sign is immaterial for
the norm but recorded: P_K=-(Delta_x+K^2) in these coordinates.
The wall value of (32) is exactly -p_c(s,0).

Use S_GO=chi_n(t/h_K)S_GO^raw on the illuminated arc at distance
at least rho_K/4 from either tangency. There a_s>=c rho_K, and

    h_K/a_s^2<=C H epsilon^(2delta)(log K)^(2/3) ->0.         (34)

Thus the entire support of the normal cutoff lies inside the analytic
domain for all sufficiently large K, even after the finite disk
reductions required by L. By (17),(28),(31),(33),

    |P_K S_GO^raw|<=C_L K^(-delta L+4/3),                    (35)

with harmless fixed constants from a_s>=c rho_K. Every normal
cutoff error contains exp(-cK rho_K h_K), where

    K rho_K h_K=H K^(delta/3)(log K)^(2/3).                  (36)

This exceeds any fixed multiple of log K. It pays all finite
polynomial derivative costs of (32) and the cutoff. Choosing the
fixed L so delta L>T+12 gives

    ||P_K S_GO||_2=O(K^(-T))                                (37)

on its entire illuminated domain. Its value and any needed fixed
derivative are polynomially bounded in K there. The amplitude
sum itself is uniformly bounded for large K, since
K^(-j)a_s^(-3j)=O(K^(-delta j)); derivatives need only polynomial
bounds. This construction includes a complete outgoing reflected
normal field before its explicitly estimated normal cutoff.

There is a useful direct wall-sign check. At l=0, A_0^r=-1,
partial_l A_0^r=kappa/a and partial_u A_0^r=0. The inverse ray
map has partial_r l=1/a at the wall. Thus
partial_r A_0^r=kappa/a^2 and partial_r psi=a=-mu. The first
two normalized physical wall terms are consequently

    exp(iK alpha.X){2i mu+K^(-1)kappa/mu^2}.

This calculation keeps the unit incident coefficient and the
material-to-fluid normal sign. It is consistent with the actual
illuminated normalization recalled in native4a; it is an internal
check of (23)--(33), not an import of that fact at broader scope.

## 5. Paying the illuminated seam by comparison of computed fields

An all-order stationary-phase identification of (13) with (32) is
not needed for this seam. Both have exact boundary -p_c, small exact
P_K residuals on the same illuminated overlap, normal support below
2h_K+2/K, and polynomial K norms. These properties permit a local
comparison using the *accepted* collar energy argument.

### 5.1 The localized estimate from native209

Let phi be real, periodic and smooth, with

    |phi'|<=gamma N, |phi''|<=C N^2,

where 0<gamma<(lambda/2)min kappa^(2/3) is fixed. Here is the
explicit specialization of the general-weight calculation in accepted
fact_id 209e370a8eed8fc1; it is not a substitution for Gamma in that
fact's statement. Set eta_aux=1/2, u=exp(phi)v, f=exp(phi)P_Kv,
F=||f||_2 and m=kappa^(2/3). In the notation of its proof put

    H=integral m|u|^2, D=integral m|u_s|^2,
    T_n=integral |u_t|^2, V_n=integral kappa t|u|^2,
    S_n=integral kappa t|u_s|^2, R_f=F sqrt(H).

The slope bound is |phi'|<=(1-eta_aux)lambda N m. Its weak
identity (2), the two real tests and its Airy inequality give exactly

web search: Dominguez Graham Smyshlyaev 2007 Theorem 5.4 (5.16) normal derivative v k V convex smooth nonvanishing curvature bounded first derivative ...
exec
/bin/bash -lc "sed -n '1500,1673p' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

    Now, using the expansions (5.4), (5.5) and the fact that Ψ ∈ C ∞ (R), we obtain, for
all τ ∈ R, the estimates

                               |Ψ (τ )| ≤ C0 (1 + |τ |),                                           (5.10)
                                    
                             |Ψ (τ )| ≤ C1 ,                                                       (5.11)
                            |Ψ ( ) (τ )| ≤ C (1 + |τ |)−2− , for            ≥ 2,                   (5.12)

123
A hybrid numerical-asymptotic boundary integral method                                  497


with C independent of k. Using (5.10)–(5.12), a direct calculation shows that
                  −m                          −1/3−2 /3−m
a0,m (s, k) ∈ S2/3,1/3    and a ,m (s, k) ∈ S2/3,1/3        , when ≥ 1. Hence for the
                                                                              µ
range of and m in the double summations in (5.9), we have a ,m ∈ S2/3,1/3 , with µ
                                                                         
as chosen above. Combining this and the stated property of L , M with (5.9) shows
                                                           µ
that the first term on the right-hand side of (5.9) is in S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞).
Since R L  ,M  has the same property, the required result follows.
   To complete the proof we shall extend the result to all s ∈ [0, 2π ], with appropriate
2π -periodic C ∞ complex-valued functions b ,m . A way to establish this is, for example,
by employing known asymptotic results in the illuminated zone (t1 + ∆/2, t2 − ∆/2)
(“geometrical optics”) and in the shadow zone (t2 − 2π + ∆/2, t1 − ∆/2) (“extra-
polynomial decay”—i.e., decay faster that any inverse power of k).
   Consider first the illuminated zone. The required asymptotics can be found (for
example) in [37, (1.15)], stated there without
                                           *      proof or a precise reference as a com-
monly well-known fact as V (s, k) ∼ j≥0 k − j d j (s), with d j ∈ C ∞ (t1 + ∆/2,
t2 − ∆/2). Interpreting this as in Corollary 5.3, this may be written:


                                         N
                          V (s, k) =          k − j d j (s) + r N (s, k),            (5.13)
                                        j=0



where, for all n ≥ 0,

           n           
           D r N (s, k) ≤ c N ,n (1 + k)−N −1 , s ∈ (t1 + ∆/2, t2 − ∆/2),          (5.14)
             s



with c N ,n independent of k (but dependent on ∆). (The first term in (5.13) is the
well-known geometric optics approximation d0 (s) = 2iν(s).â, where ν is the out-
ward unit normal to the scatterer Γ .) For additional statements and proofs, see e.g.,
[36, Theorem II], [18], [17, Theorem 8] and [45]. (The reference [17] discusses the
Neumann boundary condition and point source incidence; the extension to Dirichlet
conditions is straightforward while plane wave incidence can be handled by viewing
it as a limit of a sequence of increasingly remote and appropriately magnified point
sources, as in e.g., [6, Sect. A.2].)
    We argue next that (5.13) implies the validity of (5.7) on all of (t1 , t2 ), with b ,m
replaced by a suitable C ∞ extension. To see this, first suppose that such an exten-
sion does exist and denote it b̃ ,m . Then, for s ∈ (t1 + ∆/2, t2 − ∆/2), replacing
Ψ ( ) (k 1/3 Z (s)) in (5.7) by its asymptotics as k → ∞ (using 5.4), and performing
a straightforward re-arrangement, we see that (5.7) adopts the form (5.13) for suffi-
ciently large L and M, provided the b̃ ,m satisfy the equations (with an as in 5.4):


     d0 (s) = a0 b̃0,0 (s)Z (s),
                                      
     d1 (s) = a0 b̃0,1 (s)Z (s) + b̃1,0 + a1 b̃0,0 (s)(Z (s))−2 ,


                                                                                 123
498                                                                           V. Domínguez et al.

                                             
      d j (s) = a0 b̃0, j (s)Z (s) + b̃1, j−1
                             ⎡                  ⎤
                               +−1
                +            ⎣ (1 − 3n − p)⎦ an b̃ ,m (s)(Z (s))1−3n− ,           j ≥ 2,
                    +m+n= j   p=0
                     n≥1
                                                                                         (5.15)
                              ,
(with the convention that −1     p=0 x p := 1). Since a0 = 0 and Z (s) = 0 for s ∈
(t1 + ∆/2, t2 − ∆/2), it is easy to see that one can always (non-uniquely) select b̃ ,m
so that the Eq. (5.15) hold for this range of s. Inserting the chosen b̃ ,m into (5.7) and
using this to define R L ,M (s, k) for s ∈ (t1 + ∆, t2 − ∆), we then see that (5.8) holds
there.
   Finally we join the illuminated and transition zones by “matching” b̃ ,m and b ,m
in the overlapped regions (t1 + ∆/2, t1 + ∆) and (t2 − ∆, t2 − ∆/2) in a standard
way, i.e., re-defining b ,m (s) on [t1 − ∆, t2 + ∆] as χ (s)b̃ ,m (s) + (1 − χ (s))b ,m (s),
where χ ∈ C ∞ is a cut-off function: χ (s) ≡ 1 for s ∈ [t1 + ∆, t2 − ∆], χ (s) ≡ 0 for
s ≤ t1 + ∆/2 and s ≥ t2 − ∆/2.
   The extension into the (deep) shadow zone (t2 − 2π + ∆, t1 − ∆) is performed in
a similar way by employing results on extra-polynomial decay of the total wave field,
see e.g., [36, Sect. 2], [17, Sect. 1.9]. These results imply an asymptotic expansion of
the form (5.13) and (5.14) with all the coefficients d j (s) being identically zero, for
s ∈ (t2 − 2π + ∆/2, t1 − ∆/2). Combining this with (5.5) implies in fact that any
C ∞ continuation of b ,m into the shadow zone would suffice. Notice in passing that
although this argument is sufficient for the present proof, it can be further sharpened
to prove exponential, rather than extra-polynomial, decay in the deep shadow. This is
important later in the paper (see Theorem 6.5).                                           
   We make use of this theorem by deriving the following estimates for the derivatives
of V (s, k) with respect to s, which will be directly useful in our numerical analysis.
Theorem 5.4 For all n ∈ N ∪ {0} there exist constants Cn > 0 independent of k and
s such that for all k sufficiently large,
                    ⎧
                    ⎪ C ,                                                   n = 0, 1,
                    ⎨ n       n                                       
 |Dsn V (s, k)| ≤                                                                        (5.16)
                    ⎩ Cn 1 +
                    ⎪                k ( j−1)/3 (1 + k 1/3 |ω(s)|)− j−2 ,   n ≥ 2,
                               j=2

where ω(s) := (s − t1 )(t2 − s).
Proof Throughout this proof Cn denotes a generic constant independent of s and k
but possibly depending on n, whose value may change from line to line. Note first
that, by the properties of Z (see Theorems 5.1 and 5.2), we have

                                      Z (s) = h(s)ω(s),                                  (5.17)

where h is a smooth positive real function bounded away from zero on s ∈ [0, 2π ].

123
A hybrid numerical-asymptotic boundary integral method                                                            499


   Choosing any n ∈ N ∪ {0} we can select L , M so that −µ ≥ n/3, where µ is
defined in (5.8). Then apply Corollary 5.3 to obtain

                                  V (s, k) = A L ,M (s, k) + R L ,M (s, k),

where
                                  L                                                              M
                                                                       
A L ,M (s, k) := k −1/3                k −2 /3 B ,M (s)Ψ ( ) k 1/3 Z (s) ,         B ,M :=            k −m b ,m (s).
                                  =0                                                            m=0

and the derivatives of R L ,M are bounded as in (5.8). Since µ + n/3 ≤ 0, it follows
that
                                       n              
                                       D R L ,M (s, k) ≤ Cn , for allk.
                                         s

By the Leibnitz rule, since all derivatives of B ,M are bounded independently of k, we
obtain
                                                  L                                         
                                                                                              
           |Dsn A L ,M (s, k)| ≤ k −1/3               k −2 /3 Dsn B ,M (s)Ψ ( ) (k 1/3 Z (s))               (5.18)
                                                 =0
                                                                                                   
                                                      n   L
                                                                                                   
                                       ≤ Cn k −1/3             k ( j−2 )/3 Ψ ( + j) (k 1/3 Z (s)).        (5.19)
                                                      j=0 =0

We split the sum on the right-hand side of (5.19) into three components: for j = 0,
j = 1 and j ≥ 2. For the third component, we use (5.12) and (5.17) to obtain

                n       L
                                                               
     k   −1/3
                             k ( j−2 )/3 Ψ ( + j) (k 1/3 Z (s))
                j=2 =0
                              n   L                                 −2− j−
         ≤ Cn k −1/3                    k ( j−2 )/3 1 + k 1/3 |ω(s)|
                            j=2 =0
                                                                    . L                                       /
                    n                                   − j−2                                         −
                            ( j−1)/3                                           −2 /3
         ≤ Cn           k               1 + k 1/3 |ω(s)|                   k            1 + k 1/3 |ω(s)|          .
                 j=2                                                  =0

The result for j = 0, 1 follows analogously, using (5.10), (5.11).                                                    


exec
/bin/bash -lc "sed -n '180,370p' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
respect to the polynomial degrees used and does not degrade at all as k → ∞.



2 The scattering problem

Suppose that Ω ⊂ R2 is a closed bounded convex domain with a C ∞ boundary Γ and
that Ω  := R2 \Ω is the corresponding exterior domain. We shall consider an acoustic
incident plane wave:


                          u I (x) := exp(ikx · â), x ∈ R2 ,


with direction given by the unit vector â ∈ R2 . This is scattered by Ω to produce
a scattered wave u S . The total wave u := u I + u S is a solution of the Helmholtz
equation:


                               ∆u + k 2 u = 0 in Ω  ,                             (2.1)


and u S satisfies the usual radiation condition:

                                                  
                 ∂r u S (x) − iku S (x) = o |x|−1/2 , as |x| → ∞,


123
A hybrid numerical-asymptotic boundary integral method                                   475


where ∂r denotes the radial derivative. We shall consider the sound-soft scattering
problem, in which case
                                                                
                    u = 0 on Γ       equivalently u S = −u I on Γ .                 (2.2)

This problem can be formulated as a boundary integral equation in various ways.
Because we wish to exploit known asymptotic formulae involving u (or u S ) for large
k, we favour here the direct approach, in which the unknown v(x) := (∂ν u)(x), x ∈ Γ
satisfies the combined potential integral equation (see, e.g., [19]):

     1
       v + Dk v − ikSk v = ∂ν u I − iku I , or, more abstractly, Rk v = f k         (2.3)
     2

where Sk and Dk are the single layer operator and its normal derivative given, for
x ∈ Γ , by:
                                                         
                                                                             
  Sk v(x) =       Φk (x − y)v(y)dy        and Dk v(x) =       ∂ν(x) Φk (x − y) v(y) dy
              Γ                                           Γ
                                                                                    (2.4)

and Φk (x) = (i/4)H0(1) (k|x|) (with H0(1) denoting the Hankel function of the first
kind of order zero) is the usual fundamental solution of the Helmholtz equation in 2D.
   The operator Rk in (2.3) is closely related to the classical Brakhage–Werner oper-
ator [10]:

                                           1
                                  Pk :=      I + Lk − ikSk                          (2.5)
                                           2

where
                                      
                                                         
                          Lk v(x) =       ∂ν(y) Φk (x − y) v(y) dy                  (2.6)
                                      Γ


is the double layer potential, and which arises in the indirect approach to scattering
problems. We are only interested in this paper in approximating (2.3) (since its solution
v has physical meaning and the asymptotic analysis below exploits this), but the
estimates in Sect. 4 will be valid for both Rk and Pk .
    Suppose
                                                         
                                 Γ = γ (s) : s ∈ [0, 2π ]                           (2.7)

is a 2π -periodic parametrisation of Γ chosen, for convenience, to be proportional
to arc-length parametrisation on Γ . Then (2.3) can be rewritten as an equation on

                                                                               123
476                                                                         V. Domínguez et al.


Fig. 1 Physical domain: I
denotes the illuminated zone, S
the shadow zone and T1 , T2 the
tangency points




[0, 2π ] in an obvious way. Using the same symbols to denote transformed functions
and operators, we write (2.3) again as

                                  Rk v(s) = f k (s), s ∈ [0, 2π ].                       (2.8)

   For any measurable Λ ⊂ [0, 2π ], let (v, w) L 2 (Λ) denote the usual L 2 inner product
of complex-valued functions on Λ and let  ·  L 2 (Λ) denote the induced norm. When
Λ = [0, 2π ] we denote these simply by (v, w) and v and we write L 2 [0, 2π ] simply
as L 2 . We also let L ∞ = L ∞ [0, 2π ], with norm  ·  L ∞ . The variational formulation
of (2.8) then is to seek v ∈ L 2 such that

                   ak (v, w) := (Rk v, w) = ( f k , w), for all w ∈ L 2 .                (2.9)

   Below we give estimates for the coercivity and continuity of the sesquilinear
form ak . Although these would hold if the coupling parameter ik in (2.3) was replaced
by iη, for any η proportional to k, we simply set η = k here. Other authors have used
different values of η for different purposes (e.g., [3,25,28,29]).


3 A Non-standard Galerkin method

When a plane wave is incident on a convex two dimensional object, the two tangency
points T1 and T2 naturally divide the boundary into an “illuminated zone” (I) and a
“shadow zone” (S), as depicted in Fig. 1.
   We choose the parametrization γ (see 2.7) so that the point γ (0) lies in the shadow
zone, halfway (with respect to arc length) between T2 and T1 . Let γ (ti ) = Ti , for
i = 1, 2. Then we can choose three overlapping closed subintervals Λi ⊂ (0, 2π ),
i = 1, . . . , 3 with the properties:
                                 
              ti ∈ Λi \ ∪ j =i Λ j , i = 1, 2, and {γ (s) : s ∈ Λ3 } ⊂ I.

(That is, if we define Γi := γ (Λi ), i = 1, 2, 3, then the tangency point Ti lies
only in Γi (i = 1, 2) and the illuminated
                                           zone contains Γ3 .) We assume further that
0 ∈ Λ4 := [0, 2π ]\ ∪ j=1 Λ j , (i.e., the shadow zone contains Γ4 := γ (Λ4 )).
                        3



123
A hybrid numerical-asymptotic boundary integral method                                       477


   We introduce a corresponding partition of unity {χ j : j = 1, 2, 3, 4}, where, for
each j, χ j ∈ L ∞ and
                                                     ⎛           ⎞
                                                         4
     supp χ j = Λ j , 0 ≤ χ j (s) ≤ 1, and ⎝                   χ j ⎠ (s) = 1, s ∈ [0, 2π ]. (3.1)
                                                         j=1


   The Λ j (and hence χ j ) may depend on k, but we do not reflect this in the notation.
The Λi may overlap their neighbours in either a single point or an interval with non-
empty interior and the χ j may be either characteristic functions of the Λ j or a classical
smooth partition of unity. (In the numerical experiments in Sect. 7 we use a smooth
partition of unity and we adjust the sizes of the Λi as k increases; this turns out to be
important in achieving robustness with respect to k and is used in a key way in the
proofs below.)
   Underlying our Galerkin method is the assumption that for each j = 1, 2, 3, there
exist explicitly defined oscillatory functions e j (·, k) ∈ L ∞ , such that the (k- dependent)
solution v of the integral equation (2.3) satisfies

                 χ j (s)v(s) = k χ j (s) e j (s, k) V j (s, k), s ∈ [0, 2π ],               (3.2)

with unknown “modulating amplitudes” V j (s, k) which have to be computed, but
which vary more slowly than v(s, k). For our problem this abstract assumption will be
made concrete in Sect. 6. In the shadow zone Λ4 , v is exponentially small as k → ∞
(see also Sect. 6) and so here v can be well-approximated by zero (see Sect. 7 for
further remarks on this point). Note that the explicit factor k appearing on the right-
hand side of (3.2) reflects the fact that since v = ∂ν u, the amplitude of v will grow
with O(k) as k → ∞. (See Theorem 5.4 for a precise justification of this.)
   On the assumption that (3.2) holds, we formulate our Galerkin scheme as follows.
For any integer d ≥ 0, let Pd denote the algebraic polynomials of degree d or less.
For j = 1, 2, 3 choose integers d j ≥ 0 and set
                                                                              
                     j
                   Vk = span k χ j (s) e j (s, k) s :          = 0, . . . , d j .

Then define

                         j
         Vkd = ⊕3j=1 Vk , a space of dimension #(d) = d1 + d2 + d3 + 3.
                                                        
Note that any function in Vkd vanishes in Λ4 \ ∪3j=1 Λ j , i.e., in the shadow zone.
Hence, we approximate the solution of our problem by zero in this part of the boundary.
  The corresponding Galerkin scheme for (3.2) is then to seek ṽ ∈ Vkd such that

                          ak (ṽ, w̃) = ( f k , w̃), for all w̃ ∈ Vkd .                     (3.3)

   The abstract theory of the Galerkin method for coercive problems is standard:

                                                                                      123
478                                                                                          V. Domínguez et al.


Lemma 3.1 (Céa’s Lemma) Suppose ak satisfies, for all v, w ∈ L 2 , the two assump-
tions:


exec
/bin/bash -lc "sed -n '1160,1300p' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
all m = 0, 1, . . . , and for all sufficiently large k,

      πk  2            
                                            π
          Jm+1/2 (k) − Jm+1/2 (k)Ym+1/2 (k) + Jm+1/2 (k)Ym+1/2 (k) ≥ c2 > 0.
      2                                      4
By Theorem 4.2 (see also Lemma 4.3 item (i)) we know that there exists ξ > 0 such
that, for all k ≥ ξ ,

                        πk  2            
                                                              1
                            Jm+1/2 (k) − Jm+1/2 (k)Ym+1/2 (k) ≥ .
                        2                                      2
On the other hand, by Lemma 4.10, there exists C independent of k such that
                                                   
                               Jm+1/2 (k)Ym+1/2 (k) ≤ Ck −2/3 .

Collecting both inequalities, we conclude that αk ≥ 1/2 − Ck −2/3 and taking k large
enough, the result follows readily.                                                

123
A hybrid numerical-asymptotic boundary integral method                                               491


   The extension of the proof of coercivity to an arbitrary boundary Γ remains as an
open question at the moment and certainly deserves further investigation.
   In the next subsection we shall prove an estimate of Ak  when Γ is an arbitrary,
sufficiently smooth closed curve. For this we must abandon Fourier analysis and adopt
more flexible methods.


4.2 General boundaries

Our main result is Theorem 4.14, for which we need the following technical lemma.
Recall the function Mm defined in (4.10).

Lemma 4.13 For each m = 0, 1, . . . , there exists Cm > 0 independent of k such that

     2π
           Mm (2k| sin t/2|) | sin t/2|m dt ≤ Cm k −1/2 , for k sufficiently large.
     0


Proof The integral may be written

           2π                                                 π/2
                 Mm (2k| sin t/2|) | sin t/2|   m
                                                    dt = 4            Mm (2k sin t) sinm t dt.
            0                                                  0


Since (see [2, (9.2.4)]),
                                         
                                             2
                           Mm (z) =             + O(z −1 ), as z → ∞.                             (4.25)
                                             πz

we conclude

                           π/2
                                  Mm (2k sin t) sinm t dt ≤ Cm k −1/2 ,
                           π/6


with Cm > 0 independent of k. Moreover, with the change of variable x = 2k sin t,
we obtain

            π/6                                           k
                                                    −1−m                        xm
                   Mm (2k sin t) sin t = (2k)
                                     m
                                                                Mm (x)                    dx
                                                                             1 − (x/2k)2
            0                                              0
                                                                k
                                                    2
                                         ≤           √                Mm (x)x m dx =: Im (k).
                                              (2k)m+1 3
                                                                0


                                                                                                 123
492                                                                              V. Domínguez et al.


To bound Im (k), note that, for any fixed L > 0, and k sufficiently large, we can write:
                                  ⎧ L                                               ⎫
                          2       ⎨                            k                  ⎬
           Im (k) =             √              Mm (x)x m dx +        Mm (x)x m dx       .   (4.26)
                      (2k)m+1    3⎩                                                 ⎭
                                       0                        L

We notice that Mm (x)x m is locally integrable in [0, ∞) (cf. [2, (9.1.7)–(9.1.9)]).
Hence, using again (4.25), we conclude
                                   ⎡                            ⎤
                                                 k
             Im (k) ≤ Cm k −m−1 ⎣1 +                  x m−1/2 dx ⎦ , as k → ∞,
                                                 L

from which the result follows readily.                                                            

    Now we can prove the required continuity estimate for general boundaries.

Theorem 4.14 Let Γ be a C ∞ closed curve. Then there exists C > 0 independent of
k such that

                                   Ak  ≤ Ck 1/2 ,

where Ak = Rk or Pk .

Proof We shall give the proof for Ak = Rk . The other case is analogous. Let γ
be the parameterisation in (2.7). Then, with the notational convention in (2.8), the
transformed operator Rk has the form:

                                           2π
                        1
             (Rk v)(s) = v(s) + k                {Dk (s, t) − i Sk (s, t)} v(t) dt,         (4.27)
                        2
                                           0

where

                       i (1)
           Sk (s, t) :=  H (k|γ (s) − γ (t)|)|γ  (t)|, and
                       4 0
                         i (γ (s) − γ (t)) · ν(s) (1)
          Dk (s, t) := −                         H1 (k|γ (s) − γ (t)|)|γ  (t)|.
                         4     |γ (s) − γ (t)|

The result is obtained by estimating the L 2 norm of each of the integral operators
appearing on the right-hand side of (4.27). Taking the second operator first, we write
                      2                                                     2
2π 2π                        2π 2π                                      
                             1                (1)                           
     Sk (s, t)v(t) dt  ds =         Wk (s, t)H (2k| sin((s − t)/2)|)v(t) dt  ds
                                              0                             
                            16                                              
0     0                            0       0


123

2026-10-22T02:26:24.367531Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
codex
The Airy argument’s constants, contour orientations, and bounds check out so far. The cited DGS theorem also gives the required bounds for the actual current. I’m finishing the seam estimates and the degree-to-winding sign check.
web search: 
exec
/bin/bash -lc "sed -n '1330,1425p' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
   The first integral on the right-hand side of (4.27) is estimated in an analogous
way, but instead we perform singularity subtraction using the function (−i/4)H1(1)
(2k| sin(s − t)/2|)|2 sin(s − t)/2|, and apply Lemma 4.13 with m = 1.                     

5 Asymptotics of the normal derivative of the total field

In this section we discuss the high frequency asymptotic behaviour of the function V
appearing in the decomposition (1.1), i.e.,

           v(s, k) := v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
                                                            a), s ∈ [0, 2π ],         (5.1)

where v is the solution of (2.8). Throughout we shall require that Γ is a simple convex
C ∞ contour with non-vanishing curvature.
   The first (nonrigorous) results on this topic were by Fock (e.g., [22]). This was
followed by Ludwig [35] (applying the notion of “uniform” asymptotics) and subse-
quently by the rigorous analysis of Buslyaev [15,17]—see also [5,7].
   We begin by quoting, in Theorem 5.1 below, a well-known result from Melrose and
Taylor [37]. This is then used in Corollary 5.3 to obtain a decomposition of V into a
finite sum of explicit k−dependent terms, plus a controllable remainder. In turn this
is used to prove Theorem 5.4, which gives bounds on the derivatives of V (valid as
k → ∞), suitable for use in the subsequent numerical analysis.
   The following result is [37, Theorem 9.27] restricted to the two-dimensional case.
(The analysis in [37] is valid for all dimensions.) Note that here the formula in

                                                                                     123
494                                                                              V. Domínguez et al.


[37, Theorem 9.27] has been scaled by k −1 , because k is an explicit factor in (5.1).
Theorem 5.1 can essentially be found elsewhere in the literature. For example
“Fundamental Theorem” in [17, Sect. 1.9] is stated for the case of Neumann boundary
conditions and a point source incident wave, although the general method used there
can also be directly extended to the Dirichlet boundary conditions and plane wave
incidence which are relevant here [16].
Theorem 5.1 There exists ∆ > 0 such that V (s, k) has the asymptotic expansion:

                V (s, k) ∼          k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),                (5.2)
                             ,m≥0

valid for s ∈ I∆ := (t1 − ∆, t1 + ∆) ∪ (t2 − ∆, t2 + ∆), where γ (t1 ) and γ (t2 ) are
the tangency points as described in Sect. 3. The functions b ,m , Ψ and Z have the
following properties.
  (i) b ,m are C ∞ complex-valued functions on I∆ .
 (ii) Z is a C ∞ real-valued function on I∆ , with simple zeros at t1 and t2 , which is
      positive-valued on (t1 , t2 ) ∩ I∆ and negative-valued on (t2 − 2π, t1 ) ∩ I∆ .
(iii) Ψ : C → C is an entire function specified by
                                                   
                                                    exp(−i zτ )
                       Ψ (τ ) := exp − iτ /3  3                   dz,               (5.3)
                                                      Ai e2πi/3 z
                                                     c

      where Ai is the Airy function ([2] Sect. 10.4) and c the is contour depicted in Fig. 2
      (cf. [37, (9.8)], where θ is any sufficiently small positive angle, thus ensuring the
      absolute convergence of (5.3), cf. [5, p.362]). Note that A+ (s) in [37, (9.8)] is
      exactly Ai(e2πi/3 s). Although this is not explicitly stated in [37], it is implicit
      there - for example compare [37, (3.19)] with [2, (9.3.37)]. Note also that [37]
      works in the context of the distributional theory of Fourier analysis, thus treating
      Fourier integrals in the weakest possible sense. Thus, although the domain of
      integration is not specified in [37, (9.8)], it is implicitly the real line. Deforming
      the integration path into the complex plane in the way we have described is a
      standard procedure which allows us to obtain an absolutely convergent integral
      with the same value. As a consequence the asymptotics of Ψ (τ ) for large |τ | are
      known. In particular, (see [37, Lemma 9.9]):

                  Ψ (τ ) = a0 τ + a1 τ −2 + a2 τ −5 + · · · + an τ 1−3n
                                          
                           + O τ 1−3(n+1) , as τ → ∞, where a0 = 0,                           (5.4)

      and this expansion remains valid for all derivatives of Ψ by formally differenti-
      ating each term on the right hand side, including the error term. Moreover, there
      exists β > 0 and c0 = 0 such that for any n ∈ N ∪ {0}
                                         
  Dτn Ψ (τ ) = c0 Dτn exp − iτ 3 /3 − iτ α1 (1 + O(exp(−|τ |β))), as τ → −∞,
                                                                                              (5.5)

123
A hybrid numerical-asymptotic boundary integral method                                    495


Fig. 2 The contour c in the
complex plane




     where α1 = exp(−2πi/3)ν1 and ν1 < 0 is the right-most root of Ai. (Recall
     that the roots of Ai(z) are all real and negative cf. [2] Sect. 10.4). Hence, when
     τ → −∞ the function Ψ , as well as its derivatives decrease exponentially but
     in a very oscillating way.

Remark 5.2 We would like to make several clarifying remarks about Theorem 5.1.
   The function Ψ defined in (5.3) is often called “Fock’s integral” and can be found
in the works of Fock e.g., [22, Sect. 7, 12]. Its properties were studied in detail in
e.g., [15, Sect. 3]. [Note that Fock’s 1965 book [22] is in fact a collection of English

exec
/bin/bash -lc "sed -n '1,65p' ../literature/papers/dominguez-graham-smyshlyaev-2007.txt" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
Numer. Math. (2007) 106:471–510                                               Numerische
DOI 10.1007/s00211-007-0071-4                                                 Mathematik


A hybrid numerical-asymptotic boundary integral
method for high-frequency acoustic scattering

V. Domínguez · I. G. Graham · V. P. Smyshlyaev




Received: 27 January 2006 / Revised: 18 January 2007 / Published online: 3 April 2007
© Springer-Verlag 2007



Abstract We propose a new robust method for the computation of scattering of high-
frequency acoustic plane waves by smooth convex objects in 2D. We formulate this
problem by the direct boundary integral method, using the classical combined potential
approach. By exploiting the known asymptotics of the solution, we devise particular
expansions, valid in various zones of the boundary, which express the solution of the
integral equation as a product of explicit oscillatory functions and more slowly varying
unknown amplitudes. The amplitudes are approximated by polynomials (of minimum
degree d) in each zone using a Galerkin scheme. We prove that the underlying bilinear
form is continuous in L 2 , with a continuity constant that grows mildly in the wavenum-
ber k. We also show that the bilinear form is uniformly L 2 -coercive, independent of
k, for all k sufficiently large. (The latter result depends on rather delicate Fourier
analysis and is restricted in 2D to circular domains, but it also applies to spheres in
higher dimensions.) Using these results and the asymptotic expansion of the solution,
we prove superalgebraic convergence of our numerical method as d → ∞ for fixed
k. We also prove that, as k → ∞, d has to increase only very modestly to maintain a
fixed error bound (d ∼ k 1/9 is a typical behaviour). Numerical experiments show that
the method suffers minimal loss of accuracy as k → ∞, for a fixed number of degrees




V. Domínguez (B)
Dep. Matemática e Informática, Universidad Pública de Navarra, Campus de Arrosadía s/n,
Pamplona 31006, Spain
e-mail: victor.dominguez@unavarra.es

I. G. Graham · V. P. Smyshlyaev
Department of Mathematical Sciences, University of Bath, Bath, BA2 7AY, UK
e-mail: I.G.Graham@bath.ac.uk

V. P. Smyshlyaev
e-mail: vps@maths.bath.ac.uk


                                                                                          123
472                                                                      V. Domínguez et al.


of freedom. Numerical solutions with a relative error of about 10−5 are obtained on
domains of size O(1) for k up to 800 using about 60 degrees of freedom.
Mathematics Subject Classification (2000) High frequency · Acoustic scattering ·
Boundary integral method · Hybrid numerical-asymptotic · Wave-number robust

1 Introduction

In this paper we devise, analyse and implement an algorithm for computing the scat-
tering of plane waves in two space dimensions by an arbitrary smooth convex scatterer.
Our method is based on the direct boundary integral method and the Galerkin approx-

exec
/bin/bash -lc "sed -n '960,1160p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

Put D_epsilon=partial_u-zE(u)/epsilon, A=1+omega epsilon^2kappa y.
After removing the carrier and multiplying P_K by epsilon^4, the
operator acting on the amplitude is exactly

    T_epsilon=-omega^(-2)A^(-1)partial_y(A partial_y)
       +epsilon^(-2)(A^(-2)-1)-2i epsilon A^(-2)D_epsilon
       -epsilon^4 A^(-2)D_epsilon^2
       +i omega epsilon^3 kappa' y A^(-3)
       +omega epsilon^6 kappa' y A^(-3)D_epsilon.            (45)

Thus T_epsilon=T_0+epsilon T_1+sum_(r>=2)epsilon^r T_r, with

    T_0=-omega(H_u-E(u)), T_1=-2i partial_u,
    T_2=omega^2{kappa partial_y+3kappa^2y^2
                              -2kappa E y+E^2/4},
    T_3=4i omega kappa y partial_u+2zE partial_u
                                      +zE'+i omega kappa' y. (46)

The higher coefficients are defined by (45), so curvature derivatives,
detuning, second tangential derivatives, and all exact metric terms
remain in the finite equations. This display also checks the two
leading correction orders against a frozen glancing calculation.

### 6.2 Ground/complement recursion with fixed launch values

Write a_j=b_j phi_u+q_j, with Pi_u q_j=0. At order zero q_0=0.
For n>=1 the coefficient equation is

    T_0 a_n=2i partial_u a_(n-1)
                         -sum_(r=2)^n T_r a_(n-r)=:F_n.      (47)

It is solved in the following order. Suppose q_(n-1) and all lower
amplitudes are known. The solvability equation is

    b_(n-1)'=-<phi_u,partial_u q_(n-1)>
                +(1/(2i))sum_(r=2)^n
                                      <phi_u,T_r a_(n-r)>.  (48)

Give b_(n-1) its launch value at u=0, integrate (48), and define

    q_n=-omega^(-1)(H_u-E(u))^(-1)Q_u F_n.                  (49)

For j=J one may solve (48) at n=J+1 to define b_J on the whole
arc; q_(J+1) need not be retained. This produces a finite system
in which every right side is known when it is used. In particular
b_0 is constant, rather than a freely fitted slowly varying amplitude.

The profiles and every required fixed u,y derivative have uniform
bounds by a polynomial in y times exp(-c_J y^(3/2)), with one
positive c_J for the selected finite list. For clarity, smooth
parameter dependence of the reduced inverse can be obtained by
inverting H_u-E(u)+Pi_u: this operator is invertible on all L2,
with a uniform bound from the ground normalization and spectral gap.
Its domain {v in H^2:v(0)=0,yv in L2} is independent of u.
The scalar equation bounds the inverse into that common graph norm.
The resolvent identity therefore differentiates in operator norm from
L2 to this domain: the derivative is minus the inverse, times
2kappa' y-E'+Pi_u', times the inverse. This also differentiates the
reduced inverse Q_u(H_u-E+Pi_u)^(-1)Q_u. The factors involving y
have the normal moment bounds proved below. Repeating only finitely often supplies the u derivatives
in the recursion, without an assumption on infinitely many orders.
Here is a
functional justification of this assertion. The uniformly bounded
reduced inverse in (49) is furnished by the real spectral gap.
For its normal tail use the scalar equation
-q''+(2kappa y-E)q=F outside a fixed large Y_0. Conjugating by
exp(c y^(3/2)), with c sufficiently small, leaves a positive
multiple of y in its real quadratic form. An outer cutoff and
integration by parts bound the tail by its forcing and its L2 norm
on [0,2Y_0]. The latter is controlled by the reduced inverse. Reduce
c for finitely many polynomial normal factors. Differentiating
in u gives the same scalar equation with forcing terms involving
2kappa' y-E' and derivatives of the projection; normalization
Pi_u q=0 supplies the differentiated ground component. The ground
profile and its derivatives have the same tail. Scalar elliptic
regularity then gives all fixed normal derivatives. Inducting on
the finite hierarchy proves the stated bounds. The coefficients in
(48) are bounded smooth functions on an interval of bounded length,
and integration with fixed initial values keeps each b_j bounded.
No estimate on infinitely many transport orders is asserted.

### 6.3 Matching the actual finite local launch construction

The b_j(0) in (48) are fixed by the polynomials W_j of LP. This is
an algebraic identification of two *constructed* finite hierarchies,
not a wall-jet continuation of an unknown physical remainder.
Substitute u=epsilon sigma in (44), and expand its profile and its
additional phase relative to exp(-z E(0)sigma). The coefficient
of epsilon^j is a polynomial V_j(sigma,y). The extra phase is

    exp{-z sum_(m>=1) E^(m)(0)
                       epsilon^m sigma^(m+1)/(m+1)!}.        (50)

Here V_j is the polynomial after the factor exp(-zE_g^1 sigma)
has been removed: the expanded total coefficient is
exp(-zE_g^1 sigma)V_j. Expansion of the exact (45) therefore
shows that these total coefficients solve the local total hierarchy
(12), with the signs for G_j=p_j+S_j. If V_m=W_m below j,
the polynomial difference at order j
satisfies

    (partial_sigma+z(H_g-E_g^1))(V_j-W_j)=0.                 (51)

It is a polynomial in sigma with decaying zero-Dirichlet normal
profiles. Its complementary part is zero: its highest polynomial
coefficient is killed by the invertible reduced H_g-E_g^1, and
descending induction kills all the others. Its ground part is a
constant. The remaining freedom in V_j is precisely b_j(0)phi_g.
Choose that constant to make V_j=W_j. Equivalently,

    b_j(0)=<phi_g,W_j(0,.)>.                                (52)

All nonconstant phase terms in (50) vanish at sigma=0, as do
positive Taylor displacement terms from a_m(epsilon sigma).
Hence V_j(0)=a_j(0)=b_j(0)phi_g+q_j(0), and the remaining
constant in (51) is exactly its ground projection. W_j(0) denotes
the value of the already defined polynomial, not a claim that G_j(0)
is an L2 normal field. The complementary compatibility follows from
(51), rather than being a new matching condition. At leading order,

    b_0=1/(Ai'(-a_1)sqrt(c_g)),
    a_0(u,y)=sqrt(c(u)/c_g)
                         Ai(c(u)y-a_1)/Ai'(-a_1)^2.          (53)

These nonzero values and all higher constants carry the original
unit-plane phase at their own tangency; no phase choice is made
after transport and no exact unknown q is read off to choose them.

Taylor's remainder, uniform for 0<=u<=2D epsilon log K and on
the active normal interval, then compares the two finite coefficient
fields to epsilon^(J+1) times fixed logarithmic powers, after their
common first exponential factor. The decaying normal profile bounds
give the same statement for the full L2 normal profiles and the
first physical derivatives used below.

### 6.4 Exact weighted residual and the full normal complement

Set C_g=chi_n(y/Y_K) C_g^raw. On y<=2Y_K, Taylor expansion of
the rational coefficients in (45), using equations (47), leaves
epsilon^(J+1) times finitely many polynomial normal coefficients
and uniformly bounded profile derivatives. Its physical operator
factor is epsilon^(-4). Since Gamma<=Gamma_g,

    ||exp(N Gamma)P_K C_g||_2
       <=C_J epsilon^(J-3)(log K)^P
                        +C_J K^4(log K)^P exp(-c_JY_K^(3/2)). (54)

This intentionally discards a favorable normal volume factor and
uses a polynomial reserve for the normal cutoff. The order and H
choices in section 3, enlarged finitely if necessary, make (54)
O(K^(-T)) on the *entire fixed shadow arc*. The error is weighted
before estimation; an unweighted fixed-arc algebraic error is not
being used. All corrected profiles vanish at y=0 exactly.

On D epsilon log K<=u<=2D epsilon log K the original local patch
and the global first-mode field satisfy

    ||exp(N Gamma)(G_g-C_g)||_2
       +K^(-1)||exp(N Gamma)grad_(u,t)(G_g-C_g)||_2
                                                   =O(K^(-T)). (55)

To verify this on 0<t<b_K, decompose the difference into:
the LP remainder sum sum epsilon^j R_j; the finite Taylor difference
between W_j and the variable-curvature field just matched; the
shadow-side Taylor remainder of the *exact* p_c in the active
normal range; (1-chi_n)p_c above that range; and the bottom lift
B_J. The first term, after the exact action weight, is bounded by
K^(-(min_g(d_2-d_1))D) times logarithmic powers. On this
logarithmic interval the short path is the one issuing from g and
N Gamma=d_(1,g)sigma+O(epsilon sigma^2); the latter error tends
to zero. Thus this cancellation uses the actual weight, with a
bounded factor, and does not replace it by a frozen weight. The second and
third are epsilon^(J+1) times logarithmic powers, with the
already budgeted polynomial weight where needed. The lift is paid
by (19). For the fourth term alpha.nu>=c epsilon sigma and
y>=Y_K; hence its modulus is at most exp(-c sigma y), while the
action factor on this overlap is at most exp(C sigma). Since
sigma Y_K>=c D H(log K)^(5/3), its value and first physical
derivatives are smaller than any prescribed algebraic order on
the whole complementary normal interval. Choose D so the spectral
gap times D exceeds T+12. This proves (55), with no restriction
to a bounded y interval and no omission of the higher modes.

## 7. Both paths, terminal action gaps, and a genuinely periodic field

Let A_sh be the total shadow curvature action,

    A_sh=lambda integral_(shadow arc) kappa^(2/3)ds.

The normal angle traverses pi on this arc. Therefore

    A_sh>=lambda pi kappa_max^(-1/3)=:a_*>0.                 (56)

At every shadow point Gamma_1+Gamma_2=A_sh. Choose a fixed smooth
function beta(x) equal to one for x<=3/4 and zero for x>=7/8.
Define terminal cutoffs

    beta_g(s)=beta(Gamma_g(s)/A_sh),
    C_sh=beta_1 C_1+beta_2 C_2.                              (57)


web search: https://dlmf.nist.gov/9.2
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: site:dlmf.nist.gov/9.7 "9.7.9" "2" "pi" Airy oscillatory asymptotic
exec
/bin/bash -lc "rg -n -A 5 -B 2 'far.field|Sommerfeld|F_D|one.sided|complete exterior' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The final checks support the rectangle degree −1 and the resulting winding jump +1. I found no errors or gaps requiring rejection and am writing the verification JSON now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a5f3c48174f931e97ac0eada815debdf55e7a627
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a5f3c48174f931e97ac0eada815debdf55e7a627
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a5f3c48174f931e97ac0eada815debdf55e7a627
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..a5f3c48174f931e97ac0eada815debdf55e7a627
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T022144Z_d67e3162eab9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
156,405
{
  "verification_report": {
    "summary": "The proof establishes the stated theorem. All twelve sections were checked in textual order using text-only reasoning. The statement is self-contained; no violation of P1, P3, P5, P6, or the P3 chain check was found.\n\nSection 2 correctly proves strict convexity, embeddedness, the perimeter and shadow length, the positive optical difference Delta_eta=32 eta/9+O(eta^2), and the exact physical scaling q=k w. Section 3 accurately specializes fact f5e1683a4b201c5b to one fixed reference body. Its complete residual, finite coefficients, launches, and coefficient bounds match the cited fact. Estimate (P9) matches the width-uniform estimate (25), with hypotheses (1) and (16), in the proof of fact 209e370a8eed8fc1. Neither predecessor's statement contains an unproven residual-narrowing premise. The unbounded physical dilation is handled separately and does not exceed the predecessors' compact-family scope.\n\nSection 4 preserves the Airy normalization, Fourier factors, and contour orientations. The spectral boundary trace is integrable, the compensated heat-trace formula is justified, and the time rotation stays within its stated sector. The complete residue closure, derivative-ratio estimate, and Abel bound prove nonvanishing on both real half-axes, including zero. The external Airy inputs agree with [DLMF initial values](https://dlmf.nist.gov/9.2), [integral representations](https://dlmf.nist.gov/9.5), [sector expansions](https://dlmf.nist.gov/9.7), and [zero distribution](https://dlmf.nist.gov/9.9).\n\nSection 5 correctly includes the b_K^(-1/2) trace loss and uses the critical Fourier inequality instead of an invalid H^(1/2)-to-C0 embedding. It obtains the full-wall weighted error O(K^(-5/3)(log K)^(-3/2))=o(K^(-1)). The required actual-current H^1 bound follows from the n=0,1 clauses of Theorem 5.4, equation (5.16), with the physical unknown and normalization identified in equations (2.3)-(2.4) and (5.1), of [DGS07](https://doi.org/10.1007/s00211-007-0071-4). The external references were checked through arXiv theorem search followed by primary-source retrieval; unrelated search results were not used as premises.\n\nSection 6 covers the complete complementary wall, including both complex seams, exact incident remainders, higher total-field modes, and terminal branch transitions, proving T1. Section 7 correctly establishes actual-current continuity through combined-field invertibility, including interior Dirichlet frequencies.\n\nSections 8-10 retain the complete finite coefficient ratio, its equal-modulus displacement, and the eventually increasing phase. The approximant has one zero of degree -1 per selected rectangle, and the entire rectangle boundary has the required K^(-1) margin. The smaller actual error therefore transfers the degree and boundary nonvanishing without differentiating that error. Section 11 combines this with T1 to obtain complete-wall endpoint nonvanishing. With orientation ds wedge dK, the lower boundary runs counterclockwise and the upper boundary clockwise, so degree -1 gives the claimed winding jump +1. Positive physical scaling preserves both degree and winding. Thus T1-T3 and the stated counterexample to universal zero winding follow.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
