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
