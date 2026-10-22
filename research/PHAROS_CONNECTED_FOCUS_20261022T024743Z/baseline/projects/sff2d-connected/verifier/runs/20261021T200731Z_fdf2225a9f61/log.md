started_at_utc: 2026-10-21T20:07:31.212360+00:00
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
session id: 01a16013-7c4c-7cc2-86f0-b8552df34c99
--------
user
Run_id: 20261021T200731Z_fdf2225a9f61. Statement: Let m>=1 and let B_1,...,B_m be nonempty bounded strictly convex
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
. Proof:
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

    T_n+S_n+K^2V_n<=C(K^(4/3)H+R_f),
    D<=C(K^2H+R_f),
    2lambda[eta_aux-C_*b_K(2-eta_aux)]K^(4/3)H
                                      <=C_err KH+C_R F sqrt(H).

The constants do not depend on the value or sign of phi. Since
b_K->0, eventually C_*b_K<=eta_aux/4, and since N->infinity,
eta_aux N>=2C_err/lambda. Thus the final inequality gives
sqrt(H)<=C K^(-4/3)F. Substitution in the first two inequalities
gives ||u_t||_2<=C K^(-2/3)F and ||u_s||_2<=C K^(-1/3)F.
These calculations apply in the same periodic two-ended H^2 domain;
the accepted difference-quotient/regularity argument justifies the
integration identities there. Consequently

    ||exp(phi)v||_2<=C K^(-4/3)||f||_2,
    ||partial_t(exp(phi)v)||_2<=C K^(-2/3)||f||_2,
    ||partial_s(exp(phi)v)||_2<=C K^(-1/3)||f||_2.            (38)

The sign or size of phi itself is unrestricted in those energy
identities; only its stated derivatives enter. The H^2 and domain
arguments in native209 justify their use for the smooth localized
fields below. Only this low-order estimate is needed. No claim
about all higher weighted Sobolev norms is imported from local
section 9.

### 5.2 A buffer that dominates every fixed polynomial loss

Around the interval -2rho_K<=u<=-rho_K, choose a smooth cutoff
chi_o supported in -4rho_K<u<-rho_K/2, equal to one on a slightly
larger neighborhood of that target interval. Its first two derivatives
are O(rho_K^(-1)), O(rho_K^(-2)). Both S_g and S_GO are defined
throughout its support. Let

    E=S_g-S_GO, v=chi_o E.

Then v belongs to D_K: its bottom trace is zero, its top trace is
zero, and extension by zero across the tangential support gives
a smooth periodic field. There is a real nonpositive phi, zero
on a neighborhood of the target interval, such that

    |phi'|<=gamma N, |phi''|<=C N^2,
    exp(phi)<=exp(-c gamma N rho_K) on supp d chi_o.          (39)

For instance smooth the circle distance to a slightly larger closed
target interval at scale N^(-1), preserving an inner zero region,
and multiply its negative by gamma N. Since rho_K/N^(-1) tends
to infinity, the two separated buffers can be fixed as above.

Exactly,

    P_Kv=chi_o(P_KS_g-P_KS_GO)+[P_K,chi_o]E.                 (40)

The first term in exp(phi) norm is O(K^(-T)) by (22),(37).
The second is bounded by a fixed power K^C times

    exp(-c gamma N rho_K)=exp(-c gamma K^(delta/3)).          (41)

Here C may depend on J,L and the selected finite derivative orders;
it need not be independent of them. They are all fixed, and (41)
dominates every such polynomial. Applying (38), and using phi=0
near the target, yields there

    ||S_g-S_GO||_2
       +K^(-1)||grad_(u,t)(S_g-S_GO)||_2=O(K^(-T)).          (42)

The norms cover 0<t<b_K. Both scattered fields are zero above
their paid normal cutoff. This is a comparison of two completely
specified constructed fields, with no actual s_c at its outer buffer.
It does not rely on a polynomial exponent uniform in arbitrarily
large logarithmic buffer widths. A cutoff switching the fields on
this target interval costs at most CK/rho_K+C/rho_K^2<=CK^(4/3),
and is paid by the reserve T>M+10 in (42).

## 6. Finite variable-curvature shadow transport over a fixed arc

Fix either tangency g and use its directed arclength u into the
whole shadow arc, 0<=u<=L_sh. Write

    c(u)=(2kappa(u))^(1/3), E(u)=a_1 c(u)^2,
    phi_u(y)=sqrt(c(u)) Ai(c(u)y-a_1)/Ai'(-a_1),
    H_u=-partial_y^2+2kappa(u)y,
    Pi_u=projection onto phi_u, Q_u=1-Pi_u.                 (43)

Use the L2(dy) inner product linear in the second argument. The
accepted Airy identity quoted in section 2 gives ||phi_u||_2=1;
phi_u is real, so differentiating that identity gives
<phi_u,partial_u phi_u>=0. The gap of H_u-E(u) on Q_u is
bounded below uniformly by (a_2-a_1)min c(u)^2>0. Let

    C_g^raw(u,t)=exp{iK(alpha.X(g)+u)
                       -z epsilon^(-1)int_0^u E(v)dv}
                         sum_(j=0)^J epsilon^j a_j(u,y).     (44)

The modulus of the carrier is exactly exp(-N Gamma_g(u)), where
Gamma_g=lambda int_0^u kappa^(2/3)dv. Both its optical phase and
the real part of its Airy phase are retained.

### 6.1 The exact operator that generates the hierarchy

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

Both cutoffs are one at every action tie. On their derivative
supports and wherever a branch is removed,

    Gamma_g-Gamma>=A_sh/2>=a_*/2.                            (58)

All fixed derivatives of beta_g are uniformly bounded. First
physical tangential derivatives of the branch cost at most CK
times the finite bounded profiles, and its normal derivatives have
only polynomial K costs. Thus the exact terminal commutators are
O(K^(-T)) for every fixed T, by exp(-a_*N/2). The discarded
branch itself has the same property near the opposite tangency.
This uses the *actual path integral*, not an assumed equal-length
geometry. In particular C_sh equals the field launched from g in
a full neighborhood of that tangency, apart from its own local
glancing replacement.

The complete sum (57) is retained on the central shadow arc, including
the equal-action point. Gamma is only its norm weight. Neither
carrier in (44) is replaced by a phase containing min(Gamma_1,Gamma_2).

### 7.1 Tangential partition and the scattered, rather than total, field

Choose a smooth partition on the physical boundary circle consisting
of h_I, h_1, h_2, h_S, with sum one, as follows. Each h_g equals
one near its tangency; on its illuminated side it is zero for
u<=-2rho_K and one for u>=-rho_K, with its transition between
these endpoints. On its shadow side it decreases from one to zero
on D epsilon log K<=u<=2D epsilon log K.
The two glancing supports are disjoint for all large K. Set
h_I=1-h_1-h_2 on illumination and zero on shadow, and
h_S=1-h_1-h_2 on shadow and zero on illumination. These are smooth
because h_g=1 near each endpoint of the two arcs. They have first
and second derivatives bounded by CN and CN^2. Let

    S_sh=C_sh-p_c,
    S_M=h_I S_GO+h_1 S_1+h_2 S_2+h_S S_sh.                 (59)

Each component has bottom value -p_c, so S_M|_0=-p_c exactly.
The h_g fields are the explicit lifted scattered patches (18).
The shared -p_c in S_sh is subtracted once, after summing the two
total creeping branches. On a shadow seam it cancels in the
difference S_g-S_sh=G_g-C_sh.

The domain of (59) is the boundary circle, not an unrolled interval.
The illuminated GO field is defined by the unique local analytic ray
construction throughout the connected illuminated arc. Place a
coordinate seam in its interior. All other pieces vanish near this
seam. Their carriers are only used on their supported proper arcs;
they are never required to satisfy exp(iK L_B)=1. Thus S_M is a
smooth periodic field, with matching values and derivatives across
the chosen coordinate seam.

### 7.2 Complete laps and returning waves

There is no claim that the actual solution contains no complete lap
or that its monodromy is a prescribed scalar. The periodic comparison
will instead be made directly between the exact U_c and the periodic
V_M. Every actual return is inside their exact difference. The
finite outgoing branches are stopped where (58) pays their full
residual. After the complete residual is estimated, native209's
injective, surjective periodic realization and (3) bound that exact
difference. This is a comparison on the actual periodic boundary circle.
It requires no unproved denominator estimate for an infinite lap
series, and it does not infer actual attenuation from a formal carrier
before the global comparison has been paid.

## 8. Exhaustive residual and endpoint ledger

For any scalar cutoff h, the commutator for (1) is exactly

    [P_K,h]v=-omega^(-2){2h_t v_t+(h_tt+A^(-1)A_t h_t)v}
       -2A^(-2)h_s v_s-A^(-2)h_ss v+A^(-3)A_s h_s v,
    A_t=omega kappa, A_s=omega kappa't.                     (60)

There is no mixed second derivative in P_K. The following list
accounts for every term in P_K S_M.

* Interior illuminated field: (37), with Gamma=0.
* Interior glancing fields, including both explicit bottom lifts:
  (22), with the exact action on the shadow halves.
* Interior directed shadow fields: (54); P_K p_c=0 exactly.
* Their terminal tangential cutoffs: (58),(60).
* Illuminated/glancing seams: (42),(60), with costs bounded by
  CK/rho_K+C/rho_K^2, and Gamma=0.
* Glancing/shadow seams: (55),(60), with costs at most
  CK N/log K+CN^2/(log K)^2+Cb_K N/log K.
  The other branch is identically removed there for all large K
  by its terminal cutoff, whose cost has already been included.
* All normal cutoffs and their full normal complement: included in
  (20),(35)--(37),(54),(55). The latter explicitly covers p_c
  above the active layer on each shadow seam.

Indeed, applying P_K to (59) gives the component residuals plus
sum [P_K,h_j]S_j. Since the cutoffs sum to one, on each transition
the latter sum is the single commutator against the corresponding
field difference. There is no third field there. The displayed
seam bounds therefore exhaust the partition derivatives, including
the A_s term. With T>M+10 they prove the first bulk bound in (5).

### 8.1 The outer normal cutoff of the approximation

All constructed scattered glancing and GO parts vanish below the
support of [P_K,zeta_b], as do all constructed creeping profiles.
Thus (59) gives the *exact* identity on that support

    S_M=-h_S p_c,
    [P_K,zeta_b]S_M=-h_S[P_K,zeta_b]p_c.                    (61)

No tangential derivative of h_S occurs in this commutator, because
zeta_b depends only on t and P_K has no mixed derivative.
Where h_S is nonzero, the distance ell to the illuminated arc
satisfies ell>=D epsilon log K, and strict positive curvature gives

    alpha.nu>=c ell, Gamma<=C ell,
    exp(N Gamma)|p_c|<=exp[-(cK b_K-CN)ell]                 (62)

on the outer cutoff support. Normal derivatives of the plane cost
at most CK; normal cutoff derivatives cost b_K^(-1),b_K^(-2).
Since K b_K/N is a positive constant times N log K, (62) bounds
(61) by every prescribed negative power of K. This proves the
second bound in (5). It also explains why S_M need not itself
have zero top trace: its remaining top value is the explicitly
controlled shadow term -h_S p_c, and zeta_b gives V_M its exact
zero top trace.

### 8.2 The source cutoff is retained until its accepted bound is used

For clarity, the incident cutoff in (6) is the one used in native209:

    theta_K=(1-chi_N)eta_(0,K)+chi_N eta_(1,b),
    eta_(0,K)(t)=eta_base(Kt), eta_(1,b)(t)=eta_(1,*)(t/b_K).

Here chi_N is zero on illumination and shadow ell<=1/N, one on
shadow ell>=2/N, with the stated smooth transition; all normal
cutoffs equal one near zero and vanish near b_K. In particular
theta_K is different from the deficit delta_K and from the
partition h_I,h_g,h_S. The exact incident forcing [P_K,theta_K]p_c
occurs identically in P_KU_c and P_KV_M, including its generally
polynomially large illuminated part. It cancels only upon subtraction.

The entire exact error identity is

    e=U_c-V_M=zeta_b(s_c-S_M),
    P_K e=[P_K,zeta_b](s_c-S_M)-zeta_b P_K S_M.               (63)

The unknown s_c is still present here. Its term is bounded by (4),
whose proof used the complete actual density and the all-source
distance bound Im sqrt((X+omega t nu-y)^2)>=ct^(3/2).
For b_K in (2),

    K b_K^(3/2) is a positive constant times
                     K^(1/2)(log K)^(3/2) >> N Gamma_*.

This is the reason (4) is sufficient, rather than an assertion that
the actual field can be discarded. The other outer-cutoff term is
paid by (61),(62), and the full bulk term by the preceding ledger.
Thus (63) gives (7) exactly.

At t=0 the lower traces cancel, both common cutoffs have zero normal
derivative, and partial_t U_c|_0=omega partial_nu U. At t=b_K
both fields in (6) are identically zero near the end. All components
are smooth at each finite K and periodic, so e belongs to D_K.
Applying the accepted estimate (3) proves the wall conclusion (8)
for the complete actual current. No new endpoint lift or unidentified boundary datum
is left after (18),(19),(59),(61).

## 9. The complete wall approximation and fixed-order choices

The formula for the wall is explicit: at the bottom, the derivatives
of the source cutoffs vanish and the tangential partition sums to one,
so

    w_M=h_I K^(-1)omega^(-1)partial_t(p_c+S_GO)|_0
       +sum_g h_g K^(-1)omega^(-1)partial_t G_g|_0
       +h_S sum_g beta_g K^(-1)omega^(-1)partial_t C_g|_0.    (64)

Each bottom lift in G_g has zero normal derivative. In the fixed
central shadow portion, the contribution of each directed branch is

    epsilon omega^(-1)
       exp{iK(alpha.X(g)+u_g)
                  +i omega a_1 2^(-1/3)N int_0^(u_g)kappa^(2/3)dv}
          sum_(j=0)^J epsilon^j partial_y a_(g,j)(u_g,0).    (65)

The leading profile derivative in (65) is
c(u_g)^(3/2)/(Ai'(-a_1)sqrt(c_g)), by (53). Every higher
profile and its launch value is fixed by (47)--(52), with the local
Poisson data of LP. Both complex expressions (65) remain at an
action tie. Formulas (64),(65),(8), rather than a phase constructed
from Gamma, are the claimed complete actual wall approximation.
They preserve the original factor exp(iK alpha.X(g)) at each
tangency, and exp(iK alpha.v) under translation of the obstacle.
In a fixed orientation the two path derivatives of the real phase
have opposite signs. Their phase sum can be constant, since their
arclengths and curvature integrals each sum to the full shadow
quantity. No oscillatory cancellation of their product is used;
both branches remain in (64) at a tie. Also S_M, not its individual
unrolled carriers, is the periodic object required by (3).

One admissible acyclic order of choices is:

1. Fix the finite analytic geometry, A_0, c_b, the exact source
   cutoffs, and desired bulk precision M. Fix a reserve T>M+10.
2. Choose D so its uniform first/second spectral gap times D exceeds
   T+12. This determines the finite local action exponent C_D.
3. Choose a finite J with (J+1)/3>T+C_D+12. Construct the LP
   coefficients and the global transport through this order. Record
   the finite polynomial exponent P_J actually used in (20).
4. Choose delta by (21), then L so delta L>T+12. Construct the
   illuminated reflected GO through that finite order. There is no
   feedback from L to the previously selected Poisson order J.
5. Choose H large enough for all finitely many local and transport
   normal tails; these choices also cover the harmless polynomial
   losses of the finite construction. GO's cutoff has the stronger
   decay (36) for every positive fixed H.
6. Choose K_M large so the charts, disjoint tangency supports,
   scale separations (16),(34), all logarithmic-power estimates,
   analytic disk reductions, and native209 conditions hold together.

All constants are uniform over the stated family and all incidences:
the curvature bounds, fixed finite jets and analytic radii are uniform;
the two tangencies are smooth functions of incidence by the nonsingular
Gauss map; and arclength and curvature action have bounded periods.
This does not claim uniformity in an arbitrary moving analytic shape
family or differentiate measured data with respect to incidence.

## 10. Stress tests, status, and the first unverified arrow

The following checks are part of the author reasoning, not native
verification.

* If a free first mode epsilon^r exp(-zE_g^1 sigma)phi_g were added
  to the local scattered hierarchy, it would grow exponentially
  as sigma tends to negative infinity. It violates LP's entire-real
  polynomial growth. On the widened illuminated buffer its growth
  is exp(c K^(delta/3)), so the computed-field localization cannot
  silently treat it as a polynomial error. Thus the old free-launch
  warning remains respected.
* If a branch were cut at the action tie, its action excess would
  be zero. On a constant-curvature arc the carrier after weighting
  has modulus one there, and the derivative part of its cutoff
  commutator is of order K times its nonzero profile. Formula (58)
  fails. The cutoffs in (57) deliberately retain both branches until
  the actual excess is uniformly positive.
* The negative-distance comparison is only between two constructed
  scattered fields in illumination. It uses a polynomial norm whose
  exponent may depend on the fixed finite orders. The buffer is
  algebraic, so exp(-c K^(delta/3)) pays that exponent. The proof
  does not repeat the delicate buffer-independent exponent claim
  in the frozen local selector.
* A homogeneous periodic field with zero boundary at both normal
  ends and very small residual cannot independently prescribe
  nonzero launches: native209 would force its complete current to
  be small. Our nonzero launch normalization is compatible with
  that fact because V_M retains the original incident forcing in
  (6),(63). That forcing is never declared negligible.
* No complete-lap assumption, real-phase Gram lower bound, cap
  lower asymptotic, or signed all-weight comparison enters (8).

The former provisional input LP(12)--(15) is now supplied by the
accepted D1,D2,(i),D4 of fact_id 2c70d48633464a58, with the exact
match in section 2. The independently adopted global implication
(5)--(8),(64)--(65) is complete at author level and remains UNVERIFIED.
No advisory opinion, older pending draft or status label is a premise.
No gap requiring a new source, nonresonance, arbitrary-family
analyticity or return-operator hypothesis was found in this audit.

## 11. Native and external dependency ledger

The direct predecessor list for this one proposed theorem is exactly
[2c70d48633464a58,209e370a8eed8fc1].

* 2c70d48633464a58: D1, D2, (i), D4, and its proof's Airy spectral
  normalization/gap supply the constructed coefficients and launches.
  We use neither D3's external real-wall expansion nor (ii)/(iii)'s
  local actual-source comparison or ID_J. In particular there is no
  inference from a boundary Airy asymptotic to a fixed-shadow field.
* 209e370a8eed8fc1: statement (R) and bijectivity, proof (1)--(17)
  specialized explicitly in section 5, and proof (32)--(43),(47)
  for the complete shrinking-depth source and physical traces.
  Its exact domain, full action, factor K^(A_0 Gamma_*) and 1/log K
  are unchanged. The theorem's current upper estimate (A) is not
  needed separately in this proof.

The relevant inherited dependencies are 0cd40f0fda527b7d, for the
exact outgoing Green layer, contour operator, fixed-K H^2 membership
and physical traces, and 51d952a7eaff5c6e conclusion (2), for the
whole-source bound ||q||_2<=CK. They are already direct predecessors
of the cited native inputs; this adoption does not import their cap
lower bounds, pressure comparisons or other conclusions. We do not
add redundant edges or any pending draft to the direct predecessor
list. Both native input statements/proofs were read in full; native0cd
section 3 and native51d's statement/source-scope paragraphs were
separately checked.

No new external result is a direct proof premise. All Airy/Hankel
ingredients used here have the stated scope inside those verified
predecessors. The accompanying structured ledger retains their
original exact primary-source metadata and distinguishes them from
new direct citations:

- DLMF-Airy: Ai''=x Ai, its real negative simple zeros and positive
  real-axis asymptotic. Fact2c itself proves the Airy norm identity,
  compact resolvent, ground gap and required normal weighted estimates.
- DLMF-Hankel: fixed-order outgoing H_0^(1) expansion and first
  derivative uniformly on 0<=arg z<=pi/3, and the local logarithmic
  series for the qualitative fixed-K trace. The complete source
  branch and all-source t^(3/2) minimum are established inside 209.
- ER09, DGS07 and ER06: the arbitrarily high-order real-wall expansion
  and ID_J parts of fact2c are not used here. Their physical-current
  bound and incidence uniformity also underlie native51d(2), inherited
  through 209 for the complete source. We use that accepted conclusion,
  not a new application of an external wall expansion. The stronger
  preprint remainder and an interior nonresonance restriction are not
  imported.
- The analytic-current strip/cap proof and Lin--Zhu source in native51d
  are not used: only its physical upper bound (2) is needed.

The source author's Taylor diffraction reading and the advisory
MT/Laubin/HL/ZF discussion are methodological context only. We do
not import a real smoothing remainder onto the complex-normal
contour. Section 4's ray inverse, finite analytic amplitudes and
normal cutoff estimates are internal calculations.

The fixed R009/R017 source, phase and covariance discipline and
C093--C095 local construction followed by same-plane full-feedback
comparison are preserved as methodological context. They motivate
the exact comparison (63), not an extra native theorem. No historical
corpus was reproved, three-dimensional formula imported, or physical
equal-data construction reopened.

## 12. Adoption status and preserved scope

All conclusions of the frozen source's single whole theorem have been
retained, including the full normal cylinder, all boundary points,
both complex branches at ties, higher original launches, the complete
actual source and the explicit wall formula. The only removed
mathematical condition is LP, paid by the exact accepted local fact.
The definitions and proof have been clarified without a stronger
actual-source or shape-family premise.

The independent audit, exact edit ledger and unified source diff
accompany this whole statement/proof. The global result itself is an
author proof attempt, not a fact. This assignment authorizes no
fact_submit. No computation, extra actor, goal/model/account change,
or outward publication occurred. The bounded assignment ends after
the complete shared proof attempt and timestamped round report.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json.
codex
I’ll use the required verification skills to check the proof in order, read the cited facts, and write the verdict to the specified JSON file.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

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

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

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
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/facts/209e370a8eed8fc1.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/facts/2c70d48633464a58.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 2c70d48633464a58
problem_id: sff2d-connected
author: max
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual exterior Dirichlet unit-plane boundary-current expansion; real-wall derivative remainder after normalization by K with exponent -1-min(2P/3,Q)+a/3; physical normal/source conventions and no interior nonresonance restriction. No complex-normal remainder is imported.", "grounding": "Targeted search_arxiv_theorems query returned unrelated statements, not an arXiv identifier. Exact saved formal paper read pp.277-282; primary MPI record confirms formal publication.", "local_pdf": "literature/papers/ecevit-reitich-2009.pdf", "paper_id": "ER09", "pdf_sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "source_url": "https://doi.org/10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1; Corollary 2.1; Remark 2.1; equations (2.5)-(2.7)"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual normalized current, exact outgoing Airy contour/Psi, differentiated boundary-symbol meaning and local finite-truncation proof. Alternative normalized remainder exponent -min(2(L+1)/3,M+1)+a/3. No field or normal-remainder theorem is inferred.", "grounding": "No matching arXiv theorem from targeted Matlas query. Exact saved formal source, section5 through local Corollary5.3 proof, read. University of Bath research portal publication record consulted; old author URL redirects to homepage and is not counted as paper retrieval.", "local_pdf": "literature/papers/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "DGS07", "pdf_sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "source_url": "https://doi.org/10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1; Remark 5.2; Corollary 5.3; equations (5.1)-(5.12)"}, {"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Only incidence-explicit smooth coefficient dependence and uniform-in-alpha constants on each fixed reference body. Use the weaker formal ER09 remainder; the preprint's stronger printed rate and simple-integral-equation nonresonance assumption are not imported.", "grounding": "Exact saved preprint actual phase/current setup and Theorem2.1 read; primary MPI metadata opened. No arXiv identifier asserted.", "local_pdf": "literature/papers/ecevit-reitich-2006.pdf", "paper_id": "ER06", "pdf_sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "source_url": "https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137", "theorem_id": "Theorem 2.1, equations (2.12)-(2.13), MPI-MiS Preprint 137/2006"}, {"key": "DLMF-Airy", "authors": ["NIST"], "title": "Digital Library of Mathematical Functions, Chapter 9: Airy and Related Functions", "year": 2026, "cited_for": "Airy ODE, initial values, oscillatory integral fixing Fourier normalization, sectorial and negative-real asymptotics, and negative-real zeros. Compact resolvent, spectral gap, weighted resolvent/semigroup and normal-moment arguments are internal.", "grounding": "Primary NIST pages and formula passages read; standard reference has no arXiv identifier.", "paper_id": "DLMF-Airy", "source_url": "https://dlmf.nist.gov/9", "theorem_id": "9.2.1, 9.2.3-4, 9.5.1, 9.7.5-6, 9.7.9-10, 9.9(i)", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.5", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"], "version": "Current DLMF pages accessed during this round, version 1.2.8 (2026-09-15)"}, {"key": "DLMF-Hankel", "authors": ["NIST"], "title": "Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "year": 2026, "cited_for": "Outgoing H_0^(1) large-argument expansion and fixed derivatives on the actual positive-imaginary square-root contour; convergent local series yielding analytic-logarithmic kernel for physical trace. The full trace argument is reproduced from native0cd.", "grounding": "Primary NIST formula passages read; no arXiv identifier asserted.", "paper_id": "DLMF-Hankel", "source_url": "https://dlmf.nist.gov/10.17", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17(ii)", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"], "version": "Current DLMF pages accessed during this round, version 1.2.8 (2026-09-15)"}]
---

## statement
Let m>=1 and let B_1,...,B_m be nonempty bounded strictly convex
open subsets of R^2 with complete real-analytic embedded Jordan
boundaries of everywhere positive curvature. Fix 0<a_-<=a_+<infinity
and Z_0>=0. Let
  C={a R B_j+v: 1<=j<=m, a_-<=a<=a_+, R in SO(2), |v|<=Z_0}.
For B in C, K>0 and alpha in S^1, let U=p+s_ext be the actual
sound-soft total field for p(x)=exp(iK alpha.x): (Delta+K^2)U=0
in R^2\closure(B), U=0 on the complete boundary, and s_ext satisfies
the outgoing two-dimensional Sommerfeld condition. Let nu point
from B into its exterior, q=partial_nu U, and w_actual=q/K.

The following definitions specify one local construction at each of
the two tangencies g, uniformly over B and alpha. Write X(s) for
arclength on the boundary, with X(0)=g and increasing into the
adjacent shadow arc {alpha.nu>0}; thus X'(0)=alpha. Write kappa(s)>0
for curvature, X''=-kappa nu and nu'=kappa X'. At the other tangency
use its own orientation into shadow. All derivatives of curvature
below are in this orientation. Put
  N=K^(1/3), epsilon=N^(-1), omega=exp(i*pi/3),
  sigma=s/epsilon, y=t/epsilon^2, kappa_0=kappa(0),
  A(s,t)=1+omega kappa(s)t,
  P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
      -A^(-1)partial_s(A^(-1)partial_s)-K^2,
  p_c(s,t)=exp(iK alpha.[X(s)+omega t nu(s)]),
  E_g(s)=exp(iK[alpha.g+s]).
Here t is real and nonnegative; X(s)+omega t nu(s) is the outgoing
complex-normal contour. P_K is its exact pulled-back Helmholtz
operator. The physical normalized wall derivative of a field V
on this contour is omega^(-1)K^(-1)partial_t V(s,0).
All bulk L2 and Sobolev norms below use real measure ds dt; wall
norms use positive arclength ds. Sobolev orders are integer orders
in the real coordinates s,t. A bulk gradient means both components
(partial_s,partial_t).

Let Ai be the standard Airy function, satisfying Ai''(z)=z Ai(z)
and Ai(x)~exp(-2x^(3/2)/3)/(2sqrt(pi)x^(1/4)) as x->+infinity.
Let 0<a_1<a_2<... be defined by Ai(-a_n)=0. Set
  c=(2kappa_0)^(1/3), delta=c^2/2, x=delta sigma, eta=c y,
  H_0=-partial_y^2+2kappa_0 y, z=-i omega/2,
  E_n=c^2 a_n, d_n=(Re z)E_n=(sqrt(3)/4)c^2 a_n,
  A_F(q)=Ai(omega^2 q), W=exp(-i*pi/6)/(2pi),
  a_0=4pi exp(-i*pi/3).
H_0 denotes the differential expression, or its positive self-adjoint
Dirichlet realization in L2(0,infinity), as explicitly indicated.
This realization has domain {v in H^2(0,infinity): v(0)=0,
yv in L2}. Its ground eigenspace is spanned by Ai(cy-a_1).
Let Pi be the orthogonal projection onto that eigenspace and Q=1-Pi.

Fix theta_c in (0,pi/6). The contour c_out travels from infinity
to zero on arg q=pi-theta_c and then to infinity on the positive
real ray. Define
  Psi(u)=exp(-iu^3/3) integral_(c_out) exp(-iqu)/A_F(q) dq.
This is equivalently its outgoing real-line Fourier distribution.
Use the Fourier convention f(x)=integral_R exp(iqx) fhat(q)dq.

The exact envelope p_epsilon=E_g^(-1)p_c, written in sigma,y, is
  exp(i epsilon^(-3)[alpha.X(epsilon sigma)-alpha.g-epsilon sigma])
     exp(i omega epsilon^(-1)alpha.nu(epsilon sigma)y).
Let p_j(sigma,y)=[epsilon^j]p_epsilon be its formal Taylor
coefficients at epsilon=0 and f_j(sigma)=p_j(sigma,0).
The apparent singularities at epsilon=0 are removable as formal
series at the tangency. In particular
  p_0=exp(-i kappa_0^2 sigma^3/6+i omega kappa_0 sigma y)
     =exp(-ix^3/3+i omega x eta).
For the operator on envelopes define L_epsilon by
  P_K(E_g v)=E_g N^4 L_epsilon v.
More explicitly, with kappa_epsilon=kappa(epsilon sigma) and
A_epsilon=1+omega epsilon^2 kappa_epsilon y,
  L_epsilon=
   -omega^(-2)A_epsilon^(-1)partial_y(A_epsilon partial_y)
   -2i A_epsilon^(-2)partial_sigma
   +epsilon^(-2)(A_epsilon^(-2)-1)
   -epsilon^2 A_epsilon^(-2)partial_sigma^2
   +i omega epsilon^3 A_epsilon^(-3)kappa'(epsilon sigma)y
   +omega epsilon^5 A_epsilon^(-3)kappa'(epsilon sigma)y partial_sigma.
Let L_j=[epsilon^j]L_epsilon. These are finite polynomial
differential operators in sigma,y, and
  L_0=-2i(partial_sigma+zH_0).

Define the frozen scattered field by
  S_0(sigma,y)=-integral_R exp(iqx) Ai(q)
                   Ai(eta+omega^2 q)/Ai(omega^2 q) dq,
using its oscillatory trace at y=0. Define the higher scattered
coefficients, successively, by
  L_0 S_j=-sum_(h=1)^j L_h S_(j-h), S_j(sigma,0)=-f_j(sigma).
The selection in this definition is: S_j is tempered on the entire
real sigma axis with values in L2_y and is the decaying normal
solution on the real Fourier axis. Equivalently, putting
rho_0(y)=Ai(cy)/Ai(0) and using the Dirichlet H_0 semigroup,
  F_j^S=(2i)^(-1)sum_(h=1)^j L_h S_(j-h),
  S_j=-f_j rho_0
      +integral_0^infinity exp(-z tau H_0)
              [F_j^S(sigma-tau)+f_j'(sigma-tau)rho_0]dtau.       (D1)
For j=0 set F_0^S=0; this formula agrees with the displayed S_0.
Every integral and selector used here is asserted to exist uniquely
as part of the theorem. Nonzero-boundary terms are not placed in
the Dirichlet operator domain.

Define G_j=p_j+S_j. The first-mode hierarchy is computed from these
same fields, as follows. Set
  W_0(y)=Ai(cy-a_1)/Ai'(-a_1)^2,
  T_0(sigma,y)=exp(-zE_1 sigma)W_0(y), R_0=G_0-T_0.
For j>=1, having defined T_h,R_h for h<j, put
  F_j(sigma)=(2i)^(-1)exp(zE_1 sigma)
                  sum_(h=1)^j L_h T_(j-h),
  r_j(sigma)=(2i)^(-1)sum_(h=1)^j L_h R_(j-h),
  B_Q=z(H_0-E_1)|_(range Q),
  Q W_j^part=sum_(v=0)^(deg F_j) (-1)^v B_Q^(-v-1)Q F_j^(v),
  Pi W_j^part=integral_0^sigma Pi F_j(u)du,
  T_j^part=exp(-zE_1 sigma)W_j^part,
  A_j=exp(2zE_1)Pi(G_j-T_j^part)(2)
             +integral_2^infinity exp(zE_1 u)Pi r_j(u)du,
  W_j=W_j^part+A_j, T_j=exp(-zE_1 sigma)W_j, R_j=G_j-T_j.       (D2)
The superscript (v) on F_j denotes v sigma derivatives. The sum
for a zero polynomial is zero. Each W_j is polynomial in
sigma with normal profiles. A_j is a vector in the one-dimensional
ground eigenspace; it is determined by D1, not by an unknown
physical current or independently prescribed launch data.

For comparison with the physical wall expansion, use the actual
Dirichlet boundary-symbol functions b_lm(alpha,s) and Z(alpha,s)
of ER09 Theorem 2.1/Corollary 2.1 and DGS07 Theorem 5.1/Corollary
5.3, in the following precise normalization. These are smooth
functions, Z real, Z(0)=0, Z'(0)<0, positive in illumination and
negative in shadow. For every T>0 and fixed derivative order r
there are finite L_1,L_2 such that
  V=exp(-iK alpha.X)w_actual
   =sum_(l=0)^L_1 sum_(m=0)^L_2
       K^(-1/3-2l/3-m)b_lm(alpha,s)Psi^(l)(NZ(alpha,s))
        +R_(L_1,L_2),
  |partial_s^a R_(L_1,L_2)|<=C_(T,r)K^(-T+a/3), 0<=a<=r.     (D3)
This is the known real-wall expansion for the stated actual
scattering problem, available for every body in C; it is not an
additional hypothesis on B or on U. The constants are uniform over
the fixed finite family and all incidence after compact similarity
covariance. Only its real-wall remainder is used. Denote its finite
sum multiplied by exp(iK alpha.X(s)) by w_Fock,L, where
L=(L_1,L_2). Define Q_j^F to be the epsilon^j coefficient of
  exp(i epsilon^(-3)[alpha.X(epsilon sigma)-alpha.g-epsilon sigma])
   sum_(l,m>=0) epsilon^(2l+3m)b_lm(alpha,epsilon sigma)
       Psi^(l)(epsilon^(-1)Z(alpha,epsilon sigma)).
For each coefficient this uses only finitely many terms and Taylor
jets. Define Q_j^P=omega^(-1)partial_y G_j(sigma,0).

Define the exact action as follows. Put
lambda=(sqrt(3)/2)a_1/2^(1/3). At a shadow point x_b on the boundary,
let Gamma_+(x_b),Gamma_-(x_b) be lambda times the integral of
kappa^(2/3) with respect to positive arclength along each of the
two shadow paths from its starting tangency to x_b. Set
Gamma=min(Gamma_+,Gamma_-) in shadow and Gamma=0 in illumination.
In a local coordinate use Gamma(s)=Gamma(X(s)); this weight is
independent of t. No minimum of complex wave phases is taken.

The conclusions for this one hierarchy and its local realizations
are the following.

(i) For every finite j and nonnegative integers a,b there exist
C,P,c_j>0 such that
  |partial_sigma^a partial_y^b S_j(sigma,y)|
       <=C(1+|sigma|)^P                         (0<=y<=1),
  |partial_sigma^a partial_y^b S_j(sigma,y)|
       <=C(1+|sigma|)^P exp(-c_j y^(3/2))         (y>=1).
A positive common c_j can be chosen for any prescribed finite set
of indices and derivatives. The frozen total field has exactly
  G_0=exp(-zE_1 sigma)Ai(cy-a_1)/Ai'(-a_1)^2+R_0,
and its normalized leading wall coefficient is
  Q_0^P=cW exp(-ix^3/3)Psi(-x), x=delta sigma.
For every finite j and nonnegative integers v,b,a,
  ||(1+y)^v partial_y^b partial_sigma^a R_j(sigma,.)||_L2_y
        <=C(1+sigma)^P exp(-d_2 sigma), sigma>=2.            (D4)
The corresponding wall traces have the same exponential rate
and a finite polynomial loss. Every profile in W_j has zero
Dirichlet trace and normal decay bounded by a polynomial times
exp(-c_j y^(3/2)). Thus D4 controls the complete normal half-line
and the entire higher-mode complement, with gap d_2-d_1>0.

(ii) Fix any c_b>0,A_0>0,M>0 and integer r>=2. There exist fixed
D,H>0, a finite construction order J, a finite boundary truncation
L, constants C,K_0>1, uniformly over B and alpha, with the following
properties for K>=K_0 at both tangencies. All these choices precede
the limit K->infinity. Put
  b_K=c_b A_0 logK/N,
  I_g={s: |s|<=2D logK/N},
  O_g={(s,t): D logK/N<=s<=2D logK/N, 0<t<b_K},
  Y_K=H(logK)^(2/3), h_K=Y_K/N^2.
Choose fixed smooth real cutoffs chi,rho on [0,infinity), equal
to one on [0,1] and zero on [2,infinity). Set
  g_J(s)=p_c(s,0)-E_g(s)sum_(j=0)^J epsilon^j f_j(s/epsilon),
  B_J(s,t)=rho(Kt)g_J(s),
  S_g=E_g(s)chi(y/Y_K)sum_(j=0)^J epsilon^j S_j(sigma,y)-B_J,
  G_g=p_c+S_g,
  C_g=E_g(s)chi(y/Y_K)sum_(j=0)^J epsilon^j T_j(sigma,y).     (D5)
G_g is used on I_g x (0,b_K) and C_g on O_g. Their physical
Dirichlet traces at t=0 are exactly zero. The lift B_J has zero
wall normal derivative. S_g vanishes for t>=2h_K+2/K, which is
less than b_K/2 for large K. The defect from its normal truncation
is included in the estimates below; multiplying S_g by a further
cutoff whose derivatives are supported near t=b_K introduces zero
commutator.

With all bulk norms taken on the explicitly indicated domains,
  ||exp(NGamma)P_K G_g||_(L2(I_g x (0,b_K)))
    +||exp(NGamma)P_K C_g||_(L2(O_g))<=C K^(-M),             (a)
  ||exp(NGamma)(G_g-C_g)||_(L2(O_g))
    +K^(-1)||exp(NGamma)grad_(s,t)(G_g-C_g)||_(L2(O_g))
                                      <=C K^(-M-2),        (b)
  sum_(a=0)^r K^(-a)
     ||exp(NGamma)partial_s^a[
       omega^(-1)K^(-1)partial_t G_g(s,0)-w_Fock,L(s)]
                                      ||_(L2(I_g))
                                      <=C K^(-M).          (c)
The same estimate (c) holds with w_actual in place of w_Fock,L.
These estimates include all normal cutoffs, the exact boundary
lift, the entire normal complement 0<t<b_K, and both physical
gradient components. The field definitions D1,D2,D5 use only
the original coefficient-one plane and geometry, not U or q.

(iii) For every fixed finite J_* and every fixed finite derivative
order,
  Q_j^P=Q_j^F on the entire real sigma axis, 0<=j<=J_*.      (ID_J)
These identities include the differentiated coefficients. More
precisely, for t>0 the actual scattered layer on the outgoing contour
is the following integral, with its one-sided physical trace at t=0:
  s_c(s,t)=-integral_(boundary B) (i/4)
    H_0^(1)(K sqrt([X(s)+omega t nu(s)-X(v)].
                         [X(s)+omega t nu(s)-X(v)]))q(v)dv,
where the dot product is complex bilinear, the square root has
positive imaginary part, and H_0^(1) is
the Hankel function of order zero and first kind. For any finite
integer J_*>=0 and any fixed derivatives, on every compact set
in R_sigma x [0,infinity)_y one has
  E_g(epsilon sigma)^(-1)s_c(epsilon sigma,epsilon^2 y)
       =sum_(j=0)^J_* epsilon^j S_j(sigma,y)
                       +O(epsilon^(J_*+1)),
with the same assertion after those derivatives. Construction
orders and constants may depend on J_* and the derivative orders;
there is no assertion of an all-sigma uniform finite-K expansion.

All source phases in D5 are exp(iK alpha.g) at the actual tangency.
Under x=aR y+v the exact covariance is
  w_(aRB_j+v,K,alpha)(aRy+v)
      =exp(iK alpha.v)w_(B_j,aK,R^(-1)alpha)(y).
Neither tangency receives a free phase or an independently assigned
higher launch. The conclusions concern logarithmic tangency
patches. They assert no fixed-shadow-arc transport, periodic
assembly, lower interference bound, signed-pressure comparison,
or general smooth connected-obstacle uniqueness theorem.

## proof
## 1. Exact premises and external statements used

The direct native predecessors are fact_id 0cd40f0fda527b7d
and fact_id 51d952a7eaff5c6e. The latter, conclusion (2), gives
||q||_L2(boundary B)<=CK for the entire current of the actual
coefficient-one plane on the whole finite-reference compact-similarity
family, uniformly over incidence. The former supplies the exact
operator/outgoing-layer/physical-trace mechanism. Its fixed-collar
inverse and the needed fixed-K trace argument are reproduced below;
the negative-distance weight and every fixed Sobolev order are
proved here. No other native theorem, pending candidate or audit
opinion is a premise.

Here are the precise external boundary statements being used,
with their conventions expanded. ER09 means Fatih Ecevit and Fernando
Reitich, "Analysis of multiple scattering iterations for high-frequency
scattering problems. I: The two-dimensional case", Numerische
Mathematik 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
paper_id ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1, pp.277--282.
For a smooth planar strictly convex body of positive curvature, its
actual exterior Dirichlet plane-wave current is
eta=partial_nu(U)=exp(iK alpha.X)eta_slow, with exterior normal.
Near either tangency it has an asymptotic expansion
  eta_slow ~ sum_(p,q>=0) K^(2/3-2p/3-q)b_pq Psi^(p)(N Z).
The functions b_pq,Z are smooth, Z real with a simple zero, positive
in illumination and negative in shadow. For truncation through p=P,
q=Q, the real-wall derivative remainder is bounded by
C_a K^(-min(2P/3,Q)+a/3). Dividing by K gives the weaker formal
normalized exponent -1-min(2P/3,Q)+a/3. Arbitrarily high fixed
orders suffice here. ER09 (2.5)--(2.7) identify this as the actual
total-field current; the CFIE discussion removes any interior
nonresonance restriction.

DGS07 means V. Dominguez, I. G. Graham and V. P. Smyshlyaev,
"A hybrid numerical-asymptotic boundary integral method for
high-frequency acoustic scattering", Numerische Mathematik 106
(2007), 471--510, DOI 10.1007/s00211-007-0071-4, paper_id DGS07,
Theorem 5.1, Remark 5.2 and Corollary 5.3, pp.493--497.
For the same physical problem their V is eta_slow/K. Their (5.3)
specifies exactly the outgoing Psi contour used in the statement.
The expansion for V is D3, and the rectangular L_1,L_2 remainder
has derivative exponent
  -min(2(L_1+1)/3,L_2+1)+a/3.
Their symbol meaning permits every fixed derivative; near glancing
this follows from Theorem 5.1 and Remark 5.2, with the local
Corollary 5.3 proof explicitly controlling the discarded finite terms.
Only real-wall errors are imported.

For uniform incidence, ER06 denotes the same authors' MPI-MiS
preprint 137/2006, paper_id ER06, Theorem 2.1 (2.12)--(2.13):
the source coefficients b_pq(alpha,x), Z(alpha,x) are smooth in
the incident direction and the displayed derivative constants do
not depend on alpha. We use that parameter-explicit formulation
on each fixed reference boundary, with the weaker published ER09
remainder rate. Compactness of the incidence circle and the exact
similarity covariance give the uniform D3 used here. We do not
use ER06's stronger printed exponent or its simple-integral-equation
nonresonance convention. There are no incidence derivatives in
the conclusion and no extra incident data.

These results are real-boundary current expansions, not complex-normal
bulk expansions. Section 9 proves bulk attachment independently from
the complete actual layer and then compares the two expansions of
the same current. Thus the external sources do not assume ID_J or
the new local theorem.

The standard special-function inputs have the following precise
content. NIST DLMF, paper_id DLMF-Airy, §§9.2,9.5,9.7,9.9:
Ai solves Ai''=z Ai; Ai(0)=1/(3^(2/3)Gamma(2/3)),
Ai'(0)=-1/(3^(1/3)Gamma(1/3)); its zeros are simple negative real
numbers, and the large-argument Airy expansion
Ai(z)=z^(-1/4)exp(-2z^(3/2)/3)(1+O(z^(-3/2)))/(2sqrt(pi))
holds in closed sectors |arg z|<=pi-delta. The negative-real
expansion is the sum of the two oscillatory symbols with phases
+/-2|z|^(3/2)/3. Their differentiated versions follow from the
same expansions on slightly larger sectors and Cauchy estimates.
Simplicity also follows from ODE uniqueness. These inputs fix the
Airy signs and justify the contour and oscillatory estimates below;
the spectral, weighted coercive and semigroup estimates are proved.

NIST DLMF, paper_id DLMF-Hankel, (10.17.2),(10.17.5),
and §10.17(ii) gives, for fixed order zero,
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(z^(-1)))
on closed subsectors of -pi<arg z<2pi. All fixed derivatives have
the same exponential factor and polynomial bounds. Here the
outgoing layer has arg z in (0,pi/2) and |z|>=cK on a fixed
positive normal interval. DLMF (10.2.2),(10.8.2) give the convergent
local Bessel series, hence the analytic-logarithmic kernel form
used in the fixed-K trace argument. These claims are also precisely
the special-function input already used in native 0cd40f0fda527b7d.

The symbol J in the proof is the finite construction order, not the
number of reference bodies m. The function rho used as a boundary
lift in section 5 is rho_0 of the statement; the compactly supported
cutoff rho in section 7 is the cutoff of D5. Section 9's D_0 is the
final target constant D and D_1 is only its larger comparison buffer.
Every constant c_J is chosen for the actual finite derivative set.
The formula labels (20)--(70) are internal labels of this proof.

## 2. Geometry, scaling, exact operator, and phase conventions

Let the family consist of finitely many analytic strictly convex planar
bodies of positive curvature and their similarities with scale in a
fixed compact positive interval, rotation arbitrary, and translation
bounded. Let `alpha` be any unit incidence direction. At each tangency
`g`, orient arclength `s` into its adjacent shadow arc, and set `s=0`
at `g`. This orientation has `X'(0)=alpha`. Write the exterior normal
as `nu`, so `X''=-kappa nu` and `nu'=kappa X'`. All occurrences of
`kappa'` below are derivatives in this oriented coordinate. At the
other tangency the orientation reverses relative to a fixed periodic
coordinate; it is not a new choice of incident phase.

Put

```
N=K^(1/3), epsilon=N^(-1), omega=exp(i*pi/3),
sigma=s/epsilon, y=t/epsilon^2,
A=1+omega*kappa(s)*t,
P_K=-omega^(-2) A^(-1) d_t(A d_t)
    -A^(-1) d_s(A^(-1)d_s)-K^2.
```

This is the exact operator attached to physical outgoing scattering in
native `0cd40f0fda527b7d`. A physical normalized current is
`omega^(-1) K^(-1) d_t G|_0`. No source convention is changed.

Factor out only the specified carrier

```
E_g(s)=exp(iK(alpha.X(g)+s)).
```

If `G=E_g v(sigma,y)`, write `P_K G=E_g N^4 L_epsilon v`.
With `kappa_epsilon=kappa(epsilon sigma)` and
`A_epsilon=1+omega epsilon^2 kappa_epsilon y`, direct differentiation gives

```
L_epsilon = -omega^(-2) A_epsilon^(-1) d_y(A_epsilon d_y)
 -2i A_epsilon^(-2) d_sigma
 +epsilon^(-2)(A_epsilon^(-2)-1)
 -epsilon^2 A_epsilon^(-2) d_sigma^2
 +i omega epsilon^3 A_epsilon^(-3) kappa'(epsilon sigma)y
 +omega epsilon^5 A_epsilon^(-3) kappa'(epsilon sigma)y d_sigma.       (20)
```

In particular, writing `kappa_0=kappa(0)`,

```
H_0=-d_y^2+2 kappa_0 y,
L_0=-2i d_sigma-omega H_0,
z=-i omega/2,                 Re z=sqrt(3)/4>0,
L_0=-2i(d_sigma+z H_0).                                          (21)
```

The sign in (21) is essential. It gives decay into shadow, rather than
a backward heat evolution. It follows from `omega^(-2)=-omega`.

For checking the first perturbations, the expansion
`L_epsilon=L_0+epsilon L_1+epsilon^2 L_2+...` has

```
L_1=-2 omega kappa'_0 sigma y,
L_2=-omega kappa''_0 sigma^2 y
    +3 omega^2 kappa_0^2 y^2+omega^2 kappa_0 d_y
    +4i omega kappa_0 y d_sigma-d_sigma^2.                        (22)
```

All later `L_j` are defined by Taylor expansion of the exact expression
(20). They are finite polynomial differential operators in `sigma,y`.
This definition includes the `A_s` terms; they have not been discarded.

The exact incident envelope is

```
p_epsilon(sigma,y)
 = exp(i epsilon^(-3)[alpha.X(epsilon sigma)-alpha.X(0)-epsilon sigma])
   exp(i omega epsilon^(-1) alpha.nu(epsilon sigma)y).
```

Its leading term is

```
p_0(sigma,y)=exp(-i kappa_0^2 sigma^3/6+i omega kappa_0 sigma y).   (23)
```

The first exponent in (23) follows from `alpha.X'''(0)=-kappa_0^2`.
The full plane, rather than its Taylor expansion, will be retained in
the final field. Taylor expansion of the plane in the *illuminated bulk*
is specifically not used for a uniform remainder estimate.

## 3. A directly plane-excited frozen Poisson field

Set

```
c=(2 kappa_0)^(1/3), delta=c^2/2,
x=delta sigma, eta=c y,
H=-d_eta^2+eta, A_F(q)=Ai(omega^2 q).
```

`H` has the Dirichlet condition at zero on the half-line. Its eigenvalues
are `a_n>0`, where `Ai(-a_n)=0`, ordered increasingly. Its eigenfunctions
are `phi_n(eta)=Ai(eta-a_n)`, with

```
integral_0^infinity phi_n^2 d_eta=Ai'(-a_n)^2.
```

In equations for a field with nonzero boundary data, H and H_0
denote the differential expressions. Their Dirichlet realizations
are used only after removing the boundary lift, or on the total
zero-boundary field, in resolvents and semigroups. In particular
the scattered S_j is not asserted to belong to the Dirichlet
operator domain.

The latter identity follows by integrating
`(Ai'(r)^2-r Ai(r)^2)'=-Ai(r)^2` from `-a_n` to infinity.
The confining potential gives compact resolvent: bounded form balls
are compact on finite intervals by the one-dimensional Rellich theorem,
and their mass beyond `R` is at most `R^(-1) integral eta |v|^2`.
Solving the decaying eigenfunction ODE then identifies all eigenvalues
and eigenfunctions as above. In particular the spectral gap is positive.

Use the Fourier convention

```
f(x)=integral_R exp(i q x) fhat(q) dq.
```

DLMF (9.5.1), paper_id DLMF-Airy, gives the oscillatory representation
Ai(q)=(2pi)^(-1)integral_R exp(i[t^3/3+qt])dt. Fourier transformation
in q, tested first against Schwartz functions, therefore gives in our
convention `exp(-ix^3/3)=integral_R exp(i q x) Ai(q)dq`.
This fixes the Fourier multiplier without an unspecified constant. Define

```
S_0(x,eta)=-integral_R exp(i q x) Ai(q)
              Ai(eta+omega^2 q)/Ai(omega^2 q) dq,
p_0(x,eta)=exp(i omega x eta-ix^3/3),
G_0=p_0+S_0.                                                     (24)
```

For positive `eta` the scattered integral is convergent; at zero use
its oscillatory trace. The denominator has no real zero. A Fourier
component solves `(H-q/omega)u=0`, and `Ai(eta+omega^2 q)` is its
decaying normal solution. Thus (24) is the outgoing normal Dirichlet
Poisson field of the boundary data `-exp(-ix^3/3)`. It satisfies

```
(d_x-i omega H)S_0=0, S_0(x,0)=-exp(-ix^3/3),
(d_x-i omega H)G_0=0, G_0(x,0)=0.                               (25)
```

This construction starts from the coefficient-one plane. No exact
unknown current occurs in it.

### Normal decay and regularity of the scattered field

For every fixed derivative order there are finite constants `C,P,c_*>0`
such that the derivatives of `S_0` are bounded by `C(1+|x|)^P` on
`0<=eta<=1`, and by `C exp(-c_* eta^(3/2))` on `eta>=1`.
Here and below constants can depend on the finite derivative order.

One can see both assertions directly from (24). On the negative real
`q` axis, `Ai(q)` is a sum of two oscillatory symbols with phases
`+/-2|q|^(3/2)/3`; on the positive axis it decays exponentially.
The quotient of Airy functions in (24) decays in `eta` at least as
`exp[-c(eta sqrt(1+|q|)+eta^(3/2))]`, with polynomial factors for
derivatives. For `eta>=1` this gives an absolutely integrable majorant
after any fixed number of derivatives. For `0<=eta<=1`, split the
negative axis at `|q|=C(1+|x|)^2`. Bound the finite part by its length
and polynomial amplitude. On its complement, the phase derivative is
bounded below by a positive multiple of `sqrt(|q|)`; repeated
integration by parts makes the tail integrable with a polynomial
bound in `x`. This also gives the smooth oscillatory trace at zero.

A useful non-WKB derivation of the quotient bound, used again below,
is a rotated coercive estimate for `H-q/omega`. For `q>0`, multiply
the quadratic form by `exp(-i*pi/3)`; its real part is

```
(1/2) integral (|u'|^2+(eta+q)|u|^2)d_eta.
```

For `q<0`, the unrotated real part already dominates
`integral (|u'|^2+(eta+|q|/2)|u|^2)`.
Insert the real weight
`Phi=c_*(eta sqrt(1+|q|)+eta^(3/2))` and choose `c_*` small.
The terms containing `Phi'` are absorbed because
`|Phi'|^2<=C c_*^2(1+|q|+eta)`. The Dirichlet ground-state inequality
also absorbs the constant for bounded `q`. Truncated weights give
the estimate first without an integrability assumption at infinity,
then monotone convergence removes the truncation.

For boundary value one, use a smooth lift supported in
`eta<=2/sqrt(1+|q|)` and correct its residual by the zero-Dirichlet
resolvent. This proves the same weighted estimate for the outgoing
quotient and its normal derivatives. It fixes the decaying solution
without an unverified normal Cauchy extension.

### Exact complex normalization

Let `W=Ai A_F'-Ai' A_F`. The Airy equation makes it constant.
At zero it equals (omega^2-1)Ai(0)Ai'(0); the initial values and
Gamma(1/3)Gamma(2/3)=2pi/sqrt(3) give Ai(0)Ai'(0)=-sqrt(3)/(6pi), hence

```
W=exp(-i*pi/6)/(2pi)=-2i/a_0,     a_0=4pi exp(-i*pi/3).
```

Differentiating (24) at zero and using `omega^(-2)=-omega` gives

```
d_eta G_0(x,0)=omega W integral_R exp(i q x)/A_F(q)dq.           (26)
```

Define `Psi(u)=exp(-iu^3/3) integral exp(-iqu)/A_F(q)dq` with
the outgoing DGS contour, or its real-line distributional value.
The current of `E_g G_0` is therefore

```
omega^(-1) K^(-1)d_t(E_g G_0)|_0
 =E_g N^(-1)c W exp(-ix^3/3) Psi(-x).                          (27)
```

Since `x=delta sigma`, `x^3/3=kappa_0^2 sigma^3/6`.
Consequently (27), when written relative to the incident phase (23),
has precisely the constructed multiplier `c W=-2i/(a_0 b_r)` and
`b_r=1/c=(r/2)^(1/3)`, `r=1/kappa_0`.
The original factor `exp(iK alpha.X(g))` is retained. By definition
`Psi(-x)=exp(ix^3/3) integral exp(iqx)/A_F(q)dq`, which fixes the
negative cubic factor in (27). This computes the original-plane
Poisson normalization directly. Section 9 identifies this and every
higher coefficient with the actual boundary expansion for the whole
family, using the precise external input in section 1. The
special-body statement of fact_id 4a6b18fc73ef4082 is not used as a
general-family premise.

## 4. Full-half-line first-mode extraction, not boundary matching

For `x>0`, both `p_0(x,.)` and `S_0(x,.)` are in `L^2(0,infinity)`.
The first decays as `exp[-(sqrt(3)/2)x eta]`, and the second has the
normal estimate just proved. On every interval `x>=x_0>0`, (25) and
the Dirichlet condition give

```
G_0(x)=exp(i omega (x-x_0)H)G_0(x_0).                           (28)
```

This follows either by the eigenfunction expansion or the energy
uniqueness estimate. The real part of `i omega` is `-sqrt(3)/2`.
Thus, after removing the first spectral projection, the entire
normal `L^2` remainder decays at rate `beta_2=(sqrt(3)/2)a_2`.
Applying `H^m exp(i omega H)` for a fixed positive time also bounds
any fixed time derivative and the normal derivatives or traces
needed here. The associated physical Sobolev bounds can equivalently
be obtained from `-u''+eta u=Hu` and the energy identity.

For completeness the first projection is fixed, not left as a
nonzero unspecified constant. Shift the contour in (26) to a fixed
line between the first and second poles `q_n=omega a_n`.
The reciprocal Airy asymptotics on the ends permit this shift for
`x>=x_0>0`. The first residue is

```
2pi i exp(i omega a_1 x)/(omega^2 Ai'(-a_1)).
```

Multiplication by `omega W` makes its coefficient `1/Ai'(-a_1)`.
The derivative at zero of `phi_1` is `Ai'(-a_1)`, so (28) gives

```
G_0(x,eta)
 = exp(i omega a_1 x) Ai(eta-a_1)/Ai'(-a_1)^2 + R_0(x,eta).    (29)
```

For every fixed set of the derivatives under discussion and `x>=2`,

```
||d_x^a R_0||_2+||d_eta d_x^a R_0||_2
 +|d_eta d_x^a R_0(x,0)| <= C_a exp(-beta_2 x).                (30)
```

Constants in (30) absorb a fixed initial interval. To justify the
trace estimate without an unjustified termwise boundary limit, first
insert a fixed positive semigroup time. The resulting series is in
`Dom H^m` for all `m`; the one-dimensional trace estimate then applies.

In the original scaled coordinate, put

```
d_n=(sqrt(3)/4)c^2 a_n,
gap=d_2-d_1>0.
```

Then (30) has exponential `exp(-d_2 sigma)` and the first mode has
modulus `exp(-d_1 sigma)`. The whole higher-mode remainder, including
arbitrarily large transverse indices, is controlled by the spectral
projection. A separate assertion that each fixed pole is small would
not have been sufficient.

On `sigma in [D logK,2D logK]`, multiplication by the frozen action
weight leaves the bound `C K^(-gap D)` times fixed logarithmic powers.
This is a full normal field estimate. The measure is
`ds dt=N^(-3) d_sigma dy=K^(-1)d_sigma dy`, and

```
K^(-1)d_s(E_g v)=E_g(i v+N^(-2)d_sigma v),
K^(-1)d_t(E_g v)=E_g N^(-1)d_y v.                              (31)
```

These formulas explicitly pay both physical gradients in statement (b).

## 5. Finite forced Poisson corrections: explicit definition and estimates

Expand the **boundary** incident envelope, where it has modulus one,
as

```
p_epsilon(sigma,0)=sum_(j=0)^J epsilon^j f_j(sigma)
                   +epsilon^(J+1) remainder,
f_0=exp(-i kappa_0^2 sigma^3/6).
```

Each `f_j` is a polynomial in `sigma` times `f_0`; its coefficients
are finite curvature jets. On a logarithmic interval the remainder
and any fixed derivatives are bounded by a fixed power of `logK`.
This follows by Taylor's formula for `X` and then for the exponential;
`epsilon (logK)^4` tends to zero. Uniform finite-jet bounds suffice.

For `j>=1` define successively

```
L_0 S_j=-sum_(m=1)^j L_m S_(j-m),
S_j(sigma,0)=-f_j(sigma).                                    (32)
```

The selector is part of the definition: `S_j` is polynomially bounded
as a distribution in the *entire real* `sigma` axis and is the decaying
normal solution on the real Fourier axis. This is stronger than
normal decay on a finite logarithmic chart.

Here is a concrete way to solve (32), rather than a formal invocation
of transport. Fourier transform in `x=delta sigma`. Let

```
R(q)=(H-q/omega)^(-1)_Dirichlet,
F(q,eta)=Ai(eta+omega^2 q)/Ai(omega^2 q).
```

If `B_j` denotes the right hand side of (32) after the change to
`x,eta`, then

```
Shat_j(q,eta)=-fhat_j(q) F(q,eta)
             - (omega c^2)^(-1) R(q) Bhat_j(q,eta).           (33)
```

The sign follows from `L_0=-omega c^2(H-q/omega)` after Fourier
transformation. Formula (33) is recursive and uses only the geometry
and the plane. A polynomial in `sigma` becomes a finite number of
`q` derivatives. Normal powers and derivatives in `L_m` act on the
already constructed functions. `fhat_j` is a finite linear combination
of derivatives of `Ai(q)`. No unknown exact solution is an input.

The following estimates explain why the recursion is meaningful.
For real `q`, the coercive argument in section 3 gives weighted
resolvent bounds with polynomial parameter losses. In particular,
parameter differentiation gives

```
d_q R(q)=omega^(-1)R(q)^2,
d_q^r F(q,.)=r! omega^(-r) R(q)^r F(q,.), r>=1.               (34)
```

In the second identity parameter derivatives have zero boundary
trace. With Q=(1+q^2)^(1/2), the same energy estimate gives
`||R(q)||_(2->2)<=C Q^(-1)` and hence
`||partial_q^a R(q)||_(2->2)<=C_a Q^(-a-1)`.
A boundary lift of width Q^(-1/2) has L2 size O(Q^(-1/4))
and residual O(Q^(3/4)); its Dirichlet correction gives
`||F(q,.)||_2<=C Q^(-1/4)`. Formula (34) gives the corresponding
q-derivative bounds, and the scalar ODE gives polynomial bounds
for any required fixed normal derivatives. These explicit bounds
make the real-frequency operations legitimate tempered-distribution
multipliers. To avoid leaving higher closure implicit,
here is a separate time-domain construction proving all estimates
actually used. Work in the unnormalized normal coordinate y, with
`H_0=-partial_y^2+2kappa_0 y`, Dirichlet at zero, and
`z=-i omega/2`. Put `rho(y)=Ai(cy)/Ai(0)`. As a differential
expression `H_0 rho=0`, but rho has boundary value one and is not
an element of the Dirichlet operator domain. For j>=1 set

```
F_j^S=(2i)^(-1) sum_(m=1)^j L_m S_(j-m),
R_j^S=F_j^S+f_j' rho,
S_j(sigma)=-f_j(sigma)rho
       +integral_0^infinity exp(-z tau H_0)R_j^S(sigma-tau)dtau. (34a)
```

For j=0 use the same formula with `F_0^S=0`. The ground-state
lower bound makes the integral converge in L2 whenever the input
has polynomial tangential growth. Its zero-boundary integral term
is in `Dom H_0`: differentiating the source in sigma and integrating
by parts in tau gives
`zH_0 V=R_j^S-partial_sigma V`. This also proves its boundary
trace and equation, without taking an unjustified trace under the
tau integral. Repetition handles every fixed sigma derivative.

To retain a normal exponential weight, take
`Phi_c(y)=c_*[(1+y)^(3/2)-1]` with c_*>0 small. On a smooth
zero-boundary test function the real part of the form of
`z e^(Phi_c)H_0 e^(-Phi_c)` is bounded below by

```
(Re z)[||v'||_2^2+2kappa_0||sqrt(y)v||_2^2-||Phi_c'v||_2^2]
       -2|Im z| ||v'||_2 ||Phi_c'v||_2.
```

Since `|Phi_c'|^2<=C c_*^2(1+y)`, the ground-state inequality
and Cauchy--Schwarz absorb the last two terms for small fixed c_*.
The bound is at least a positive multiple of the H_0 quadratic
form, hence at least `c_0||v||_2^2`, uniformly in the curvature
interval. The weighted evolution bound can be proved directly from the already
constructed spectral semigroup, without importing a new generation theorem.
Put Phi_R=R Phi_c/(R+Phi_c), R>0. These bounded smooth weights increase
to Phi_c and satisfy |Phi_R'|<=|Phi_c'|. For initially smooth compactly
supported data u, set v_R(tau)=exp(Phi_R)exp(-z tau H_0)u.
The unweighted spectral theorem supplies this evolution; for tau>0
it is in the Dirichlet operator domain. Its weighted energy derivative is
  d_tau ||v_R||_2^2
   =-2 Re <z exp(Phi_R)H_0 exp(-Phi_R)v_R,v_R>
   <=-2c_0||v_R||_2^2.
The preceding form bound is uniform in R. Integration gives
||exp(Phi_R)exp(-z tau H_0)u||_2<=exp(-c_0 tau)||exp(Phi_R)u||_2.
Let R increase to infinity and then use density in the weighted L2
space. This proves the same bound with Phi_c, for the unweighted
spectral evolution used in (34a). In particular polynomially growing
weighted sources are integrable in (34a); no different extension of
H_0 or unexplained weighted semigroup is involved.

Each L_m has finite polynomial coefficients in sigma,y and
finite derivatives. Induction in j, reducing the positive c_*
when polynomial normal weights are inserted, makes R_j^S and
all its fixed derivatives polynomially bounded in sigma in a
weighted L2 space. Formula (34a) gives the same bound for S_j
and its sigma derivatives. The equation and the one-dimensional
weighted elliptic estimate give all ordinary normal derivatives.
Explicitly, for a zero-boundary v, `H_0v=g` controls both v''
and yv in L2. Apply this to y^m v, using
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v`, and then
differentiate the equation in y. Iteration controls every finite
normal moment and derivative; the terms from Phi_c are absorbed
after reducing c_* once more. The nonzero boundary term
`-f_j rho` is explicit and has the same estimates. Local
one-dimensional Sobolev bounds then give, for fixed J,a,b,

```
|d_sigma^a d_y^b S_j(sigma,y)| <= C(1+|sigma|)^P, 0<=y<=1,
|d_sigma^a d_y^b S_j(sigma,y)|
             <= C(1+|sigma|)^P exp(-c_J y^(3/2)), y>=1,
                                              0<=j<=J.     (35)
```

The positive constant c_J may depend on J and on the prescribed finite
set of derivative orders. A common positive choice is taken after that
finite set is fixed. The polynomial sigma factor is sufficient for
every logarithmic cutoff cost.
It supplies tempered L2_y-valued functions on the entire real
sigma axis. Taking their Fourier transforms in (32), subtracting
the prescribed boundary lift and using the real-frequency Dirichlet
resolvent proves (33). Thus the time-domain construction and the
outgoing-resolvent definition are the same hierarchy. For uniqueness,
the difference at its first nonzero order has zero boundary data;
each H_0 eigenprojection solves v_n'+zE_n v_n=0. Its only
polynomially bounded entire-real solution is zero, because
Re(zE_n)>0. Completeness removes the difference. The j=0
formula therefore also agrees with the explicit field (24).
No actual-current remainder is extended by a normal Cauchy problem.

The family constants in (33)–(35) are uniform: `kappa_0` lies in a
compact positive interval, and every fixed construction uses only
finitely many uniformly bounded curvature jets. The two tangencies
depend smoothly on incidence because the Gauss map is nonsingular.

## 6. Higher launch coefficients from this same field

For the purpose of matching on the **shadow** side, expand the full
incident envelope formally as `sum epsilon^j p_j(sigma,y)`.
Here `p_j` is a polynomial in `sigma,y` times (23), and
`p_j(sigma,0)=f_j(sigma)`. On `sigma>=1` each `p_j` and every
fixed derivative is square integrable in the normal variable.
Set

```
G_j=p_j+S_j.
```

The exact plane equation and (32) give

```
G_j|_(y=0)=0,
(d_sigma+z H_0)G_j
   =(2i)^(-1) sum_(m=1)^j L_m G_(j-m).                        (36)
```

For each finite `j` there is a polynomial in `sigma` with
normal profiles, denoted `W_j(sigma,y)`, such that

```
T_j=exp(-z E_1 sigma) W_j(sigma,y), E_1=c^2 a_1,
G_j=T_j+R_j,
||R_j||_2+||d_y R_j||_2+||d_sigma R_j||_2
       <= C(1+sigma)^P exp(-d_2 sigma), sigma>=2.             (37)
```

The same assertion holds after any fixed additional tangential
derivatives actually used, and with the wall normal trace. Every
profile in `W_j` has zero Dirichlet trace and a normal tail bounded
by a polynomial times `exp(-c_J y^(3/2))`.

The stronger induction estimate used below is, for each fixed finite
triple of nonnegative integers v,b,a,

```
||(1+y)^v d_y^b d_sigma^a R_j(sigma,.)||_2
          <=C(1+sigma)^P exp(-d_2 sigma), sigma>=2.          (37a)
```

Constants and polynomial powers depend on that finite triple and j.
This is a normal moment bound, not a pointwise Airy-tail claim for
the complete higher-mode remainder.

Here is the complete recursive mechanism behind (37). Let `Pi` be
the orthogonal ground-state projection of `H_0`, and `Q=1-Pi`.
For `j=0`, section 4 proves it with
`W_0=Ai(cy-a_1)/Ai'(-a_1)^2`.
Suppose it holds below `j`. The right side of (36) is a sum of
`exp(-zE_1 sigma)` times a polynomial in `sigma` with decaying
normal profiles, plus a remainder `r_j` bounded by
`C(1+sigma)^P exp(-d_2 sigma)`, including its required derivatives.
Write its polynomial part as `F_j(sigma)`.

On the complementary subspace put `B=z(H_0-E_1)|_Q`. It is
invertible. A polynomial particular solution is the finite sum

```
Q W_j=sum_(r=0)^degree(F_j) (-1)^r B^(-r-1) Q F_j^(r).        (38)
```

On the ground state choose initially
`Pi W_j^part=integral_0^sigma Pi F_j(u)du`.
The remaining ground constant is fixed by the **constructed field**:

```
A_j=exp(zE_1 sigma_0) Pi(G_j-T_j^part)(sigma_0)
       +integral_(sigma_0)^infinity exp(zE_1 u) Pi r_j(u)du,
sigma_0=2.                                                  (39)
```

Add `A_j` to `Pi W_j`. The integral converges because `d_2>d_1`.
The remaining ground component is the tail of that integral; the
complementary component is estimated by Duhamel's formula and the
second spectral decay rate. A polynomial loss in `sigma` absorbs
the possible resonance at the second eigenvalue.

The induction retains, in addition, every fixed polynomial normal
moment and every fixed ordinary normal derivative of R_j with the
same exponential rate and a finite polynomial loss in sigma. Here
are the regularity details needed for applying L_m to a remainder.
First differentiate its Duhamel and ground-tail formulas in sigma;
all fixed time derivatives have the asserted L2 rate, because
their forcing derivatives have it and the initial section is smooth.
For a zero-boundary v, integration by parts in ||H_0v||_2^2 gives
`||v''||_2+||yv||_2<=C||H_0v||_2`. Apply the equation
`H_0v=z^(-1)(F-v_sigma)` first to v, then to y^m v. The commutator
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v` allows induction
in m, simultaneously for the finite time derivatives needed at the
next step. Interpolation controls the intermediate first derivatives.
Differentiating this scalar equation in y gives higher ordinary
normal derivatives. Since F and its required moments/derivatives
have the same exponential rate, each estimate preserves that rate.
The one-dimensional trace inequality gives the wall derivatives.
This argument does not assert that an inhomogeneous solution lies
in every power of the Dirichlet operator domain; nonzero forcing
traces would generally prevent that assertion.
For the profiles in (38), the unweighted inverse of H_0-E_1 on Q is
bounded by the positive spectral gap. Outside y>=R with 2kappa_0 R>2E_1,
the potential 2kappa_0 y-E_1 is positive and comparable to 1+y.
Apply the real weighted energy estimate there to a cutoff of the
solution, with weight c[(1+y)^(3/2)-1] and c small. Terms from the
cutoff are supported on a fixed compact interval and controlled by
the unweighted gap inverse and the scalar equation. The inequality
|Phi'|^2<=C c^2(1+y) absorbs the weight terms. Each Q projection
subtracts a multiple of the exponentially decaying ground state.
Iteration for the finite inverse powers in (38), and differentiation
of the scalar equation, gives all the asserted normal tails and
ordinary derivatives. This also explains why the resonant inverse is
used only on Q.

Thus (38)–(39) are finite transport equations and a specified launch
selection from the same Poisson field. They do not choose a new
phase, use the actual `U`, or read a current coefficient as an entire
normal profile.

## 7. Exact-metric construction on the logarithmic patch

Fix a requested error order `M>0` and a finite number of derivatives.
Let `kappa_min,kappa_max` be the uniform positive curvature bounds and
define

```
d_max=lambda kappa_max^(2/3),
gap_min=(sqrt(3)/4)(2 kappa_min)^(2/3)(a_2-a_1)>0,
lambda=(sqrt(3)/2)a_1/2^(1/3).
```

Choose a fixed `D` with

```
gap_min D>M+8,
B_D=2 d_max D+1,
(J+1)/3>M+B_D+8.                                             (40)
```

After the finite order `J` is fixed and its positive normal-decay
constant in (35), (37), (38) is known, choose fixed `H` sufficiently
large that every retained normal-cutoff cost is paid; for example,
after reducing that constant to a common `c_J>0`, require

```
c_J H^(3/2)>M+B_D+12.
```

All constants and orders precede the large-`K` limit. Any fixed power
of `logK` appearing subsequently is bounded by `K` once `K` exceeds
a threshold depending on that power. There is no frequency-dependent
number of equations or modes.

Set `Y_K=H(logK)^(2/3)`, `h_K=Y_K/N^2`. Take smooth real cutoffs
`chi=1` on `[0,1]`, `chi=0` on `[2,infinity)`, and `rho=1` near
zero, `rho=0` on `[2,infinity)`. The cutoff `rho` is constant near
zero, so its first derivative there is zero. Define the computed
boundary mismatch

```
g_J(s)=p_c(s,0)-E_g(s) sum_(j=0)^J epsilon^j f_j(s/epsilon),
B_J(s,t)=rho(Kt) g_J(s),
S_g=E_g chi(y/Y_K) sum_(j=0)^J epsilon^j S_j(sigma,y)-B_J(s,t),
G_g=p_c+S_g,
C_g=E_g chi(y/Y_K) sum_(j=0)^J epsilon^j T_j(sigma,y).          (41)
```

These functions are defined on `|s|<=2D logK/N`, with `C_g` used
on the positive overlap. They depend only on the original plane,
the local curvature jets, the finite Poisson equations (32), and
the transport/launch equations (38)–(39).

Both total fields in (41) have **exactly zero** physical Dirichlet
trace. `B_J` has zero wall normal derivative. This does not pretend
that the mismatch was zero before the lift.

The normal support of the constructed scattered part and the lift
is below `2h_K+2/K`. For any fixed positive `c_b,A_0`, this is
smaller than `b_K/2`, where `b_K=c_b A_0 logK/N`, for large `K`.
Thus the scattered top-cutoff commutator at the top of this collar
is identically zero. Its replacement near `h_K` has a quantified
cost, estimated below. This is an outgoing coefficient field with
a paid normal truncation, not the exact outgoing physical scattered
solution in the full exterior.

### Use of the exact action

Let `Gamma` be the function defined in the statement: lambda times
the smaller integral of kappa^(2/3) along the two shadow paths, and
zero on illumination. On the local shadow patch, the
short action is the one issuing from `g` for all sufficiently large
`K`, uniformly in the compact family. The other path has a uniformly
positive action at `g`; positive curvature and the fixed compact
family give this separation. Consequently

```
N Gamma(s)=d_1 sigma+O(epsilon sigma^2), 0<=sigma<=2DlogK,
exp(N Gamma)<=K^B_D on the whole local patch.                 (42)
```

No weight is differentiated and no minimum is substituted for a
complex phase. In particular the frozen-action cancellation in (37)
remains valid up to a bounded factor in the **exact** weighted norm.

The local first-mode field can be written with the exact carrier

```
exp{iK(alpha.X(g)+s)+i omega a_1 2^(-1/3) N
                         integral_0^s kappa(u)^(2/3)du}.     (43)
```

Factoring (43) from (41) multiplies its profiles by the known ratio
of the frozen and exact carriers, which is `1+O(epsilon sigma^2)`
on this patch. It does not change the field, the source phase, or
any estimate. This is a *local jet transport construction*.
Extending it as a uniform finite transport expansion on a fixed
shadow arc is still a later task. That extension has not been
smuggled in by writing (43).

### Exact bulk residual and the lift

On `y<=2Y_K`, Taylor's formula applied to (20), (32), and (36)
leaves `epsilon^(J+1)` times finitely many polynomial factors in
`sigma,y`, and the fixed derivatives of the constructed coefficients.
The exact metric stays uniformly nonsingular there. Multiplication
by `N^4`, by the weight at most `K^B_D`, and by the square root of
the measure `K^(-1)d_sigma dy` gives, with a harmless logarithmic
factor, at most

```
C K^(4/3-1/2+B_D-(J+1)/3) (logK)^P.                          (44)
```

The same estimate works for `C_g`, using (36) for its polynomial
transport part. It is stronger than `O(K^(-M))` by (40).

Normal cutoff commutators have at most two physical normal
derivatives. Their coefficients cost powers no larger than `N^4`
times fixed powers of `Y_K` and its inverse, while their fields
have the factor `exp(-c_J Y_K^(3/2))=K^(-c_J H^(3/2))`.
For the scattered field include `K^B_D`; for the creeping field
the leading tangential action cancels in the weight. This pays
the entire normal cutoff defect by the choice of `H`.

For the boundary lift, direct differentiation and integration in
`0<t<2/K` give the sufficient bound

```
||exp(NGamma)P_K B_J||_2
 <= C [K^(3/2)||exp(NGamma)g_J||_(L2_s)
       +K^(-1/2)(||exp(NGamma)d_s g_J||_(L2_s)
                         +||exp(NGamma)d_s^2 g_J||_(L2_s))]. (45)
```

The derivatives of `g_J` include its original `K`-carrier, so they
are not counted as merely slow derivatives. The boundary Taylor
remainder gives

```
K^(-a)|d_s^a g_J|<=C epsilon^(J+1)(logK)^P, a=0,1,2,
```

and the interval length is `O(logK/N)`. Formula (45), (40), and
(42) pay the lift with reserve. It follows, for the constructed
fields, that

```
||exp(NGamma)P_K G_g||_(local collar)
 +||exp(NGamma)P_K C_g||_(overlap)=O(K^(-M)).                 (46)
```

This estimate uses the exact fact `P_K p_c=0`; no estimate of the
possibly large incident field in the illuminated complex collar
was substituted for that identity.

## 8. Full overlap mismatch and its exact commutator consumer

On `DlogK<=sigma<=2DlogK` the difference in (41) is exactly

```
G_g-C_g
 =chi E_g sum_(j=0)^J epsilon^j R_j
  +(1-chi)p_c
  +chi[p_c-E_g sum_(j=0)^J epsilon^j p_j]-B_J.                (47)
```

Each term has a separate quantitative estimate.

1. The first term is controlled on the *whole* normal half-line by
   (37), (42), and (31). After weighting its exponential factor is
   at most `K^(-gap_min D)`. The cutoff's normal derivative is
   polynomial and is paid with the reserve in (40).
2. In the second term `y>=Y_K`, while
   `alpha.nu(epsilon sigma)>=c epsilon sigma` on the overlap.
   Thus its modulus is at most `exp(-c sigma y)`. Its full weighted
   normal integral, including either physical first derivative,
   is smaller than every fixed inverse power of `K`, since
   `sigma Y_K>=c D H(logK)^(5/3)`. This treats the normal region
   from the active layer all the way to `b_K`.
3. The third term is a Taylor remainder only on the shadow side,
   where the incident field decays normally. Its derivatives are
   bounded by `epsilon^(J+1)(logK)^P exp(-c sigma y)` on the active
   range. Here `epsilon sigma^2 y` tends to zero, so Taylor's
   remainder for the exponent is uniform. The weight is paid by
   (40).
4. The lift term is already estimated in (45), and its value and
   first derivatives have smaller costs.

Together these estimates give the actual sufficient norm requested
by the architecture,

```
||exp(NGamma)(G_g-C_g)||_2
 +K^(-1)||exp(NGamma)grad_(s,t)(G_g-C_g)||_2
                               =O(K^(-M-2)).               (48)
```

This estimate concerns the explicitly constructed coefficient fields
in (41). Actual-field comparison is proved separately in section 9.

For a tangential gluing cutoff `h`, with
`|h_s|<=CN/logK` and `|h_ss|<=CN^2/(logK)^2`, the exact identity is

```
[P_K,h]v=-2A^(-2)h_s v_s-A^(-2)h_ss v+A^(-3)A_s h_s v.       (49)
```

For a general cutoff there are additionally

```
-omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v].                 (50)
```

Equations (48)–(50) give the entire tangential commutator as
`O(K^(-M))`; for example its largest displayed first-derivative
cost is `K N K^(-M-2)/logK=K^(-M-2/3)/logK`.
The normal cutoff terms have already been included in (46).
Thus statement (b) includes exactly the two physical gradient components
needed by the full commutator.

## 9. Actual-source selection by a localized fixed-collar comparison

This supplies a direct-layer alternative to conjugating the MT boundary
inverse. We prove an approximation to the **actual scattered field**
first. Finite coefficient identification is a consequence, not a
premise. Only a fixed-collar small-weight inverse is used.

### 9.1. Actual outgoing layer and its polynomial norm

Choose a fixed sufficiently small b>0 uniformly over the family.
On the periodic cylinder C_b={(s,t): 0<t<b} use the exact P_K of
section 2 and real measure ds dt. The actual scattered layer is

~~~
s_c(s,t)=- integral_boundary(B)
  (i/4)H_0^(1)(K sqrt((X(s)+omega t nu(s)-X(v))^2)) q(v)dv,
q=partial_nu U,  U=exp(iK alpha.x)+s_ext.                     (55)
~~~

The square root has positive imaginary part. Native
0cd40f0fda527b7d, proof section 3, attaches this layer to the
physical scattered solution and its one-sided traces. Native
51d952a7eaff5c6e, conclusion (2), gives ||q||_2<=CK. For clarity,
the parts of this attachment needed here are as follows. With
v=X(s)-X(v'), convexity gives v.nu(s)>=0, and

~~~
Im[(v+omega t nu(s))^2]=sqrt(3)(t v.nu(s)+t^2/2)>0.
~~~

On any fixed closed positive normal interval the square root has
uniformly positive imaginary part. The outgoing Hankel expansion
and its fixed derivatives, integrated against the complete source,
give C_r K^(m_r)exp(-cK) bounds there. The layer satisfies
P_K s_c=0, has bottom trace -p(s,0), and
omega^(-1)partial_t s_c|_0=partial_nu s_ext. The trace argument from fact_id 0cd40f0fda527b7d is included explicitly
here. Fix K. Smooth physical boundary regularity gives a smooth q.
In an analytic arclength chart put
  D(s,v,r)=[X(s)+r nu(s)-X(s+v)].[X(s)+r nu(s)-X(s+v)],
with complex bilinear dot product. The functions X_1+iX_2 and
X_1-iX_2 have nonzero derivatives near a real point. The analytic
inverse function theorem factors D as
  (v-v_+(s,r))(v-v_-(s,r))c(s,v,r),
where c is analytic and nonzero and v_+=ir+O(r^2), v_-=-ir+O(r^2),
up to interchanging the labels for the tangent orientation.
At r=omega t these roots approach the real v axis from opposite
half-planes, with imaginary parts +/-t/2+O(t^2). These are the same
half-plane labels as for positive real r. At fixed K the local Hankel
kernel has the form a_K(D)log D+b_K(D), with analytic a_K,b_K and
a_K(0)=-1/(4pi); the convergent Bessel series give this expression.
Continue the logarithms from positive real r. The local integral is
a sum of smooth terms and logarithmic integrals with these two roots.
After a derivative the latter are Cauchy integrals. Higher derivatives
in a root parameter are moved to their smooth compactly supported
amplitudes by integration by parts in v. For a Cauchy integral at
z approaching the real axis from a fixed half-plane, subtract
f(Re z) times a cutoff equal to one nearby. The remaining quotient
is integrably bounded by the smooth amplitude derivative, and the
constant-cutoff term has an explicit logarithmic endpoint limit.
Applying this argument also to the differentiated amplitudes proves
smooth one-sided limits of every fixed order. The limits depend only
on the half-plane, hence equal the real exterior limits. Farther
source portions are smooth by direct differentiation. Consequently
the continuation is in every fixed Sobolev space on the closed
collar at this fixed K, its bottom trace is -p, and its t derivative
is omega times the physical exterior normal derivative. This is a
qualitative fixed-K trace argument; the quantitative high-frequency
bounds are derived from the inverse and exact lift below.
The actual layer is used only for comparison; it never defines
the proposed fields (41).

Let theta(t) equal one for t<=b/3 and zero for t>=2b/3, and put
W_K=theta s_c. Its bottom trace is -p, its top trace is zero, and
P_K W_K=[P_K,theta]s_c is exponentially small with each fixed
derivative. We shall use the loose bounds

~~~
||W_K||_(H^(r+2)(C_b)) <= C_r K^(3r+4),  r=0,1,... .        (56)
~~~

Here is the full mapping argument needed both for (56) and for
the comparison. For zero-Dirichlet periodic u, integration gives

~~~
B(u,u)= integral A(P_Ku) conjugate(u)
      = integral [omega^(-2)A|u_t|^2+A^(-1)|u_s|^2-K^2A|u|^2],
-Im B(u,u)=(sqrt(3)/2) integral [(1+kappa t)|u_t|^2
                  +kappa t|A|^(-2)|u_s|^2+K^2 kappa t|u|^2]. (57)
~~~

Splitting the normal interval at t=K^(-2/3), using u(0)=0
on the first part, gives
||u_t||_2^2+K^2 kappa_min ||sqrt(t)u||_2^2
>=cK^(4/3)||u||_2^2. Taking imaginary and then real parts of
(57) yields

~~~
||u||_2<=CK^(-4/3)||P_Ku||_2,
||u_t||_2<=CK^(-2/3)||P_Ku||_2,
||u_s||_2<=CK^(-1/3)||P_Ku||_2,
||u||_H2<=CK^(2/3)||P_Ku||_2.                               (58)
~~~

Existence is included: the form (i+cK^(-2/3))B is coercive
for small fixed c>0. Its negative mass and normal terms are
absorbed by (57) and the scale inequality; its remaining
tangential term is positive. Lax--Milgram gives the inverse.
For the H2 bound, multiplication of the principal divergence
form by exp(i*pi/3) makes both principal coefficients uniformly
accretive. Fixed-collar Dirichlet elliptic regularity gives
||u||_H2<=C(||P_Ku||_2+(1+K^2)||u||_2).

Let phi=phi_K(s) be real, smooth, periodic, and satisfy

~~~
|phi'|<=gamma N, |phi''|<=C gamma N^2,
|partial_s^l phi|<=C_l gamma N^l, l>=1.                     (59)
~~~

The exact conjugation formula is

~~~
e^phi P_K e^(-phi)=P_K+B_phi,
B_phi=2A^(-2)phi' partial_s
       +A^(-1)partial_s(A^(-1)phi')-A^(-2)(phi')^2.          (60)
~~~

By (58), ||B_phi P_K^(-1)||_(2->2)<=C gamma+o(1).
Choose gamma>0 small, then K large, to make this at most 1/2.
The sign and maximum size of phi do not enter this bound.
Neumann inversion and (58) give the conjugated H2 bound.
For every fixed integer r>=0 the following looser bound suffices:

~~~
||e^phi u||_(H^(r+2))
 <= C_r K^(2r+2)||e^phi P_Ku||_(H^r).                       (61)
~~~

To check derivatives, write the conjugated operator as
P^0-K^2+b_1 partial_s+b_0, with P^0 the fixed elliptic
principal operator. Its coefficients obey
||b_1||_(C^l)<=C_l N^(l+1) and
||b_0||_(C^l)<=C_l N^(l+2). Apply the fixed-cylinder H^(r+2) Dirichlet estimate for P^0.
It follows by tangential difference quotients up to order r+1,
the coercive principal form, and solving the equation for the two
normal derivatives; interpolation absorbs lower derivative terms.
The only K-dependent lower terms in the resulting estimate are
K^2||v||_H^r and the product-rule terms from b_1 v_s and b_0 v,
where v=exp(phi)u. For r>=1 the term with l differentiated coefficients
is bounded by C_r N^(l+2)||v||_H^(r-l+1), a loose bound covering both
b_1 and b_0. If l<=r-1, the already proved estimate at index r-l-1
bounds this by C_r K^((l+2)/3+2(r-l))||exp(phi)P_Ku||_H^r.
This exponent is at most 2r+2. If l=r, the H1 norm is bounded by
the base H2 estimate, giving an exponent at most 2+(r+2)/3<=2r+2.
For the mass term, when r>=2 the index r-2 gives an exponent at
most 2r, and when r=1 the base bound gives 4=2r+2. The base r=0
is the Neumann H2 bound, which is stronger than K^2. This proves
(61) by induction with no missing differentiated-weight term. The tangential variable is periodic
and there are no corners. No uniform-in-r estimate is asserted.

To obtain (56), lift the bottom trace by
ell_K=-rho(Kt)p(s,0), with rho supported in [0,2] and rho(0)=1.
Then ||P_K ell_K||_H^r<=C_rK^(r+2). Apply (61) with phi=0
to W_K-ell_K. This derives the actual polynomial bound from
the complete outgoing source rather than assuming it from
the word "outgoing."

### 9.2. A larger logarithmic buffer identifies the actual field

Fix a wall derivative order r>=2 and final accuracy M>0.
Let D_0 be the constant D in sections 7--8, increased as needed
for their overlap estimates. The target patch is
I_0={|s|<=2D_0 logK/N}; set B_0=2d_max D_0+1, so
e^(N Gamma)<=K^B_0 there. Choose a second fixed D_1>2D_0.
Construct (41) on |s|<=2D_1 logK/N. No creeping matching is
demanded on this enlarged illuminated buffer.

Let zeta_K be one for |s|<=D_1 logK/N, zero for
|s|>=2D_1 logK/N, and a fixed rescaled smooth cutoff between.
Its l-th derivative is bounded by C_l(N/logK)^l. For large K
its support is inside one chart. Let S_app be (41)'s scattered
field with finite order J and normal-cutoff constant H. The
exact lift is retained:

~~~
S_app(s,0)=-p(s,0),
S_app(s,t)=0 for t>=2H N^(-2)(logK)^(2/3)+2/K.              (62)
~~~

On this larger interval, Taylor's formula for the exact
operator and (32)--(35) give, for each fixed r,

~~~
||P_K S_app||_H^r
 <= C K^(r+2)(logK)^P
       [K^(-(J+1)/3)+K^(-c_J H^(3/2))],
||S_app||_(H^(r+2)) <= C K^(r+3)(logK)^P.                  (63)
~~~

The norms are over this interval times (0,b). The first
bound includes the boundary lift and every normal-cutoff
commutator. Each physical derivative costs at most K, and
the second-order operator at most K^2. The finite coefficients
have polynomial tangential growth and normal exponential
decay. Thus the K exponent in the second bound is independent
of J,D_1; only constants, logarithmic powers and the threshold
depend on these fixed choices. The full incident plane is
never Taylor-expanded in the illuminated complex bulk. Only
its modulus-one boundary value is expanded in the lift.

Take the periodic distance from a 2/N enlargement of I_0 and
smooth it with a nonnegative kernel supported within 1/N.
Call the result d_K. It vanishes on I_0; its first derivative
is at most one and its l-th derivative is O(N^(l-1)).
Set phi=-gamma N d_K. It satisfies (59), is nonpositive,
and is zero on I_0. On the support of derivatives of zeta_K,

~~~
e^phi<=C K^(-gamma(D_1-2D_0)).                              (64)
~~~

This distance is a localization weight, not the physical
curvature action and not a choice between propagation phases.

Define E_K=zeta_K(W_K-S_app), extended periodically by zero.
Both its bottom and top traces vanish exactly. Its forcing is

~~~
P_K E_K=zeta_K([P_K,theta]s_c-P_K S_app)
             +[P_K,zeta_K](W_K-S_app).                    (65)
~~~

Use (56),(63),(64), the exact commutator (49), and their
derivatives through order r. Derivatives of the weight cost
fixed powers of N. Once all choices are fixed, each fixed
logarithmic power is bounded by K. A deliberately oversized
common exponent C_r=6r+10, independent of J,D_0,D_1,H, gives

~~~
||e^phi P_K E_K||_H^r <= C K^C_r [K^(-(J+1)/3)
       +K^(-c_J H^(3/2))+K^(-gamma(D_1-2D_0))+exp(-cK)].    (66)
~~~

For instance the actual cutoff term uses the H^(r+1) norm
bounded by (56), at most K^(r+2) for differentiated cutoffs,
and K^r for differentiated weight; the product is at most
K^(5r+6). The approximate-field term has a smaller power.
The last term is supported at fixed positive normal distance,
where the exact layer controls every derivative directly.

Set L=M+B_0+2r+2+C_r+6. Choose, in this order,

~~~
gamma(D_1-2D_0)>L,
(J+1)/3>L and all finite-order requirements of section 7,
c_J H^(3/2)>L and all normal-tail requirements of sections 7--8.
~~~

These choices are acyclic. The power C_r does not depend on
the later choices J,H. Then (61),(66), and phi=0 on I_0 give

~~~
||s_c-S_app||_(H^(r+2)(I_0 x (0,b/3)))
                                      <=C K^(-M-B_0-5).   (67)
~~~

This is the actual source comparison. It uses no ER/DGS
coefficient, unknown launch constant, time-frequency limit,
or rotation of a smooth parametrix remainder. The exact layer
has already put the actual solution on the required contour.

### 9.3. Wall derivatives and all finite coefficients

The fixed-cylinder trace inequality gives
||partial_s^a partial_t E_K|_0||_2<=C||E_K||_H^(r+2)
for a<=r. Apply it globally to e^phi E_K, which equals E_K
with all derivatives on I_0. Since the physical action is at
most K^B_0, (67) yields

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t(p_c+S_app)|_0-w_actual]||_2
                                                    =O(K^(-M)), (68)
w_actual=K^(-1)partial_nu U.
~~~

All carrier derivatives are included, at cost K rather than N.

The bulk comparison also identifies the finite rescaled
scattered coefficients. On any fixed compact set of real sigma
and y>=0, remove E_g and set s=epsilon sigma, t=epsilon^2 y.
Use (67) with sufficiently high r,M, Sobolev embedding and the
chain rule. Every finite carrier/rescaling power is absorbed.
The normal cutoff is one there for large K. A lift at
truncation order J has size epsilon^(J+1) and its b-th scaled
normal derivative costs at most epsilon^(-b). Taking J larger
than the desired coefficient and derivative orders makes it
invisible at those orders. Thus

~~~
E_g^(-1)s_c(epsilon sigma,epsilon^2 y)
                    ~sum_(j>=0)epsilon^j S_j(sigma,y)      (69)
~~~

means every fixed finite expansion with every fixed finite
derivative on compact sets. These are precisely (32)--(33)'s
coefficients. They satisfy the same boundary loads and forced
equations, are tempered on the entire real tangential axis,
and select the decaying real-frequency normal solution.
This is a conclusion for scattered coefficients. The total
incident-plus-scattered field is not placed in L2 on the
illuminated normal half-line.

Here is uniqueness in that class. Subtract two hierarchies and
induct on j. The first difference V has zero boundary trace
and L_0V=0. It is tempered in sigma with values in L2_y; the
normal regularity in (35) allows the equation to be tested on
each eigenfunction. Each coefficient solves
v_n'+zE_n v_n=0, hence v_n=C_n exp(-zE_n sigma).
Its positive decay rate makes a nonzero such function
non-tempered at minus infinity. All C_n vanish, and completeness
gives V=0. In Fourier language q/omega misses the positive
Dirichlet spectrum, and the polynomial resolvent bounds of
section 5 permit multiplication of tempered distributions.
This supplies the growth-class part of real-frequency
uniqueness, not just a pointwise ODE argument.

Put G_j=p_j+S_j and Q_j^P=omega^(-1)partial_y G_j(sigma,0).
Expanding the exact plane at the wall, (69) implies

~~~
epsilon^(-1)E_g^(-1)w_actual ~sum_(j>=0)epsilon^j Q_j^P.
~~~

Separately expand the actual finite ER/DGS boundary sum at
s=epsilon sigma and call its coefficients Q_j^F. Its
arbitrary fixed-order real-wall remainder, with all fixed
derivatives, and the smooth coefficient Taylor expansions give
a second expansion of the same actual quantity on every compact
sigma interval. Power asymptotic expansions have unique
coefficients: subtract, divide by the first unremoved power,
and let epsilon tend to zero. Inductively,

~~~
Q_j^P=Q_j^F on R for every fixed j>=0,                       (ID_J)
~~~

including all finite derivatives. Arbitrary compact intervals
cover R. No uniform all-sigma expansion at finite K is being
asserted; the coefficient functions are globally defined and
are identified on each compact set.

Finally use the actual ER09/DGS remainder to a sufficiently
high fixed order. Relative to the incident factor it has
bounds C K^(-T+a/3) for arbitrarily large fixed T. Restore
the incident factor and multiply the a-th derivative by
K^(-a); the bound is then C K^(-T). Take T>M+B_0+2.
Combining with (68) proves exactly

~~~
sum_(a=0)^r K^(-a)
 ||e^(N Gamma)partial_s^a[
 omega^(-1)K^(-1)partial_t G_g|_0-w_Fock,L]||_2
                                                    =O(K^(-M)). (54)
~~~

No uncontrolled remainder is differentiated. Equations
(48)--(50) remain the complete overlap and commutator consumer.

### 9.4. The old free launch fails the new buffer bound

The earlier local ambiguity remains valid in its stated scope.
For an integer r_*>0 one can add to G_g and C_g a corrected
homogeneous field whose leading term is

~~~
a epsilon^(r_*)E_g exp(-zE_1 sigma)Ai(cy-a_1), a!=0.         (70)
~~~

It preserves the old local homogeneous boundary condition,
normal decay and overlap difference, while changing the
normalized wall current by
a omega^(-1)c Ai'(-a_1)epsilon^(r_*+1)E_g exp(-zE_1 sigma).
On a fixed sigma interval its wall L2 norm is a nonzero
constant times K^(-r_*/3-1/2).

The new proof additionally uses (63)'s polynomial bound on an
arbitrarily enlarged illuminated buffer, with a K exponent
independent of buffer width. At sigma=-D_1 logK, (70) is
K^(-r_*/3+d_1D_1). Choose the small inverse slope gamma below
the uniform positive minimum of d_1. Its backward exponential
then overcomes the distance attenuation in (64). Its cutoff
commutator cannot be made small by increasing D_1 as in (66).
Thus (70) fails the precise added hypothesis, where actual
polynomial source control and the tempered hierarchy enter.

### 9.5. Source and remainder ledger for this alternative

* The actual source is the complete layer (55) for the original
  coefficient-one plane. Its fixed positive normal cutoff has
  error O(K^m exp(-cK)), with every finite derivative.
* Metric and boundary Taylor errors have the factor
  K^(-(J+1)/3), with their physical derivative costs in (63).
  Finite J follows the target, derivative order and buffer.
* The normal cutoff has factor K^(-c_J H^(3/2)); its derivatives
  appear in (63),(66). The incident normal complement is still
  treated by (47), not removed.
* The tangential cutoff is paid by (64)--(66) against the actual
  polynomial norm. It is not declared smoothing.
* The ER/DGS remainder stays on the real wall in (54), after
  actual source attachment has already been proved.
* No MT smoothing kernel, almost-analytic extension in physical
  normal position, three-dimensional Kirchhoff theorem, or
  time-cutoff Fourier limit is used as a premise. The relevant
  positive MT mechanisms retain their narrower source scope.

Therefore (69) gives statement (iii), including every fixed ID_J;
(41),(46),(48),(54),(68) give the complete local conclusions
(a)--(c) of statement (ii). The first-mode and forced-hierarchy
estimates give statement (i).

## 10. Both tangencies, source covariance, and scope

At each tangency use its oriented coordinate X'(0)=alpha, its
curvature jets in that orientation, and exp(iK alpha.X(g)).
A similarity x=aRy+v sends frequency to aK and incidence to
R^(-1)alpha, and multiplies the normalized physical current
by exp(iK alpha.v). The construction and the comparison use
these exact transformations. Neither launch phase is adjusted.
All family constants depend on compact similarity bounds and
finitely many curvature derivatives.

This theorem candidate concerns the two local logarithmic
patches. It does not select one global shadow branch by minimum
action. Eventual global transport must retain both phases,
their sum, complete laps and the periodic seam. No interference
lower bound, real-phase Gram estimate or signed-pressure
conclusion is claimed here. The exact-action inverse of
fact_id 209e370a8eed8fc1 is not a premise of this local proof.

The entire result consists of (41),(46),(48),(54),(68), the finite
coefficient identity ID_J, and the frozen/forced full-normal bounds,
with the actual comparison and mapping estimates proved in section 9.
All remain parts of this single local theorem.

## intuition
The entire-real tempered Poisson hierarchy has a buffer-independent polynomial frequency bound. Comparing it with the complete actual outgoing layer through a negative-distance fixed-collar inverse selects every finite coefficient, while the forward Airy spectral gap gives full-normal first-mode matching.

exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc "sed -n '241,500p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '250,540p' ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
Under x=aR y+v the exact covariance is
  w_(aRB_j+v,K,alpha)(aRy+v)
      =exp(iK alpha.v)w_(B_j,aK,R^(-1)alpha)(y).
Neither tangency receives a free phase or an independently assigned
higher launch. The conclusions concern logarithmic tangency
patches. They assert no fixed-shadow-arc transport, periodic
assembly, lower interference bound, signed-pressure comparison,
or general smooth connected-obstacle uniqueness theorem.

## proof
## 1. Exact premises and external statements used

The direct native predecessors are fact_id 0cd40f0fda527b7d
and fact_id 51d952a7eaff5c6e. The latter, conclusion (2), gives
||q||_L2(boundary B)<=CK for the entire current of the actual
coefficient-one plane on the whole finite-reference compact-similarity
family, uniformly over incidence. The former supplies the exact
operator/outgoing-layer/physical-trace mechanism. Its fixed-collar
inverse and the needed fixed-K trace argument are reproduced below;
the negative-distance weight and every fixed Sobolev order are
proved here. No other native theorem, pending candidate or audit
opinion is a premise.

Here are the precise external boundary statements being used,
with their conventions expanded. ER09 means Fatih Ecevit and Fernando
Reitich, "Analysis of multiple scattering iterations for high-frequency
scattering problems. I: The two-dimensional case", Numerische
Mathematik 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
paper_id ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1, pp.277--282.
For a smooth planar strictly convex body of positive curvature, its
actual exterior Dirichlet plane-wave current is
eta=partial_nu(U)=exp(iK alpha.X)eta_slow, with exterior normal.
Near either tangency it has an asymptotic expansion
  eta_slow ~ sum_(p,q>=0) K^(2/3-2p/3-q)b_pq Psi^(p)(N Z).
The functions b_pq,Z are smooth, Z real with a simple zero, positive
in illumination and negative in shadow. For truncation through p=P,
q=Q, the real-wall derivative remainder is bounded by
C_a K^(-min(2P/3,Q)+a/3). Dividing by K gives the weaker formal
normalized exponent -1-min(2P/3,Q)+a/3. Arbitrarily high fixed
orders suffice here. ER09 (2.5)--(2.7) identify this as the actual
total-field current; the CFIE discussion removes any interior
nonresonance restriction.

DGS07 means V. Dominguez, I. G. Graham and V. P. Smyshlyaev,
"A hybrid numerical-asymptotic boundary integral method for
high-frequency acoustic scattering", Numerische Mathematik 106
(2007), 471--510, DOI 10.1007/s00211-007-0071-4, paper_id DGS07,
Theorem 5.1, Remark 5.2 and Corollary 5.3, pp.493--497.
For the same physical problem their V is eta_slow/K. Their (5.3)
specifies exactly the outgoing Psi contour used in the statement.
The expansion for V is D3, and the rectangular L_1,L_2 remainder
has derivative exponent
  -min(2(L_1+1)/3,L_2+1)+a/3.
Their symbol meaning permits every fixed derivative; near glancing
this follows from Theorem 5.1 and Remark 5.2, with the local
Corollary 5.3 proof explicitly controlling the discarded finite terms.
Only real-wall errors are imported.

For uniform incidence, ER06 denotes the same authors' MPI-MiS
preprint 137/2006, paper_id ER06, Theorem 2.1 (2.12)--(2.13):
the source coefficients b_pq(alpha,x), Z(alpha,x) are smooth in
the incident direction and the displayed derivative constants do
not depend on alpha. We use that parameter-explicit formulation
on each fixed reference boundary, with the weaker published ER09
remainder rate. Compactness of the incidence circle and the exact
similarity covariance give the uniform D3 used here. We do not
use ER06's stronger printed exponent or its simple-integral-equation
nonresonance convention. There are no incidence derivatives in
the conclusion and no extra incident data.

These results are real-boundary current expansions, not complex-normal
bulk expansions. Section 9 proves bulk attachment independently from
the complete actual layer and then compares the two expansions of
the same current. Thus the external sources do not assume ID_J or
the new local theorem.

The standard special-function inputs have the following precise
content. NIST DLMF, paper_id DLMF-Airy, §§9.2,9.5,9.7,9.9:
Ai solves Ai''=z Ai; Ai(0)=1/(3^(2/3)Gamma(2/3)),
Ai'(0)=-1/(3^(1/3)Gamma(1/3)); its zeros are simple negative real
numbers, and the large-argument Airy expansion
Ai(z)=z^(-1/4)exp(-2z^(3/2)/3)(1+O(z^(-3/2)))/(2sqrt(pi))
holds in closed sectors |arg z|<=pi-delta. The negative-real
expansion is the sum of the two oscillatory symbols with phases
+/-2|z|^(3/2)/3. Their differentiated versions follow from the
same expansions on slightly larger sectors and Cauchy estimates.
Simplicity also follows from ODE uniqueness. These inputs fix the
Airy signs and justify the contour and oscillatory estimates below;
the spectral, weighted coercive and semigroup estimates are proved.

NIST DLMF, paper_id DLMF-Hankel, (10.17.2),(10.17.5),
and §10.17(ii) gives, for fixed order zero,
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(z^(-1)))
on closed subsectors of -pi<arg z<2pi. All fixed derivatives have
the same exponential factor and polynomial bounds. Here the
outgoing layer has arg z in (0,pi/2) and |z|>=cK on a fixed
positive normal interval. DLMF (10.2.2),(10.8.2) give the convergent
local Bessel series, hence the analytic-logarithmic kernel form
used in the fixed-K trace argument. These claims are also precisely
the special-function input already used in native 0cd40f0fda527b7d.

The symbol J in the proof is the finite construction order, not the
number of reference bodies m. The function rho used as a boundary
lift in section 5 is rho_0 of the statement; the compactly supported
cutoff rho in section 7 is the cutoff of D5. Section 9's D_0 is the
final target constant D and D_1 is only its larger comparison buffer.
Every constant c_J is chosen for the actual finite derivative set.
The formula labels (20)--(70) are internal labels of this proof.

## 2. Geometry, scaling, exact operator, and phase conventions

Let the family consist of finitely many analytic strictly convex planar
bodies of positive curvature and their similarities with scale in a
fixed compact positive interval, rotation arbitrary, and translation
bounded. Let `alpha` be any unit incidence direction. At each tangency
`g`, orient arclength `s` into its adjacent shadow arc, and set `s=0`
at `g`. This orientation has `X'(0)=alpha`. Write the exterior normal
as `nu`, so `X''=-kappa nu` and `nu'=kappa X'`. All occurrences of
`kappa'` below are derivatives in this oriented coordinate. At the
other tangency the orientation reverses relative to a fixed periodic
coordinate; it is not a new choice of incident phase.

Put

```
N=K^(1/3), epsilon=N^(-1), omega=exp(i*pi/3),
sigma=s/epsilon, y=t/epsilon^2,
A=1+omega*kappa(s)*t,
P_K=-omega^(-2) A^(-1) d_t(A d_t)
    -A^(-1) d_s(A^(-1)d_s)-K^2.
```

This is the exact operator attached to physical outgoing scattering in
native `0cd40f0fda527b7d`. A physical normalized current is
`omega^(-1) K^(-1) d_t G|_0`. No source convention is changed.

Factor out only the specified carrier

```
E_g(s)=exp(iK(alpha.X(g)+s)).
```

If `G=E_g v(sigma,y)`, write `P_K G=E_g N^4 L_epsilon v`.
With `kappa_epsilon=kappa(epsilon sigma)` and
`A_epsilon=1+omega epsilon^2 kappa_epsilon y`, direct differentiation gives

```
L_epsilon = -omega^(-2) A_epsilon^(-1) d_y(A_epsilon d_y)
 -2i A_epsilon^(-2) d_sigma
 +epsilon^(-2)(A_epsilon^(-2)-1)
 -epsilon^2 A_epsilon^(-2) d_sigma^2
 +i omega epsilon^3 A_epsilon^(-3) kappa'(epsilon sigma)y
 +omega epsilon^5 A_epsilon^(-3) kappa'(epsilon sigma)y d_sigma.       (20)
```

In particular, writing `kappa_0=kappa(0)`,

```
H_0=-d_y^2+2 kappa_0 y,
L_0=-2i d_sigma-omega H_0,
z=-i omega/2,                 Re z=sqrt(3)/4>0,
L_0=-2i(d_sigma+z H_0).                                          (21)
```

The sign in (21) is essential. It gives decay into shadow, rather than
a backward heat evolution. It follows from `omega^(-2)=-omega`.

For checking the first perturbations, the expansion
`L_epsilon=L_0+epsilon L_1+epsilon^2 L_2+...` has

```
L_1=-2 omega kappa'_0 sigma y,
L_2=-omega kappa''_0 sigma^2 y
    +3 omega^2 kappa_0^2 y^2+omega^2 kappa_0 d_y
    +4i omega kappa_0 y d_sigma-d_sigma^2.                        (22)
```

All later `L_j` are defined by Taylor expansion of the exact expression
(20). They are finite polynomial differential operators in `sigma,y`.
This definition includes the `A_s` terms; they have not been discarded.

The exact incident envelope is

```
p_epsilon(sigma,y)
 = exp(i epsilon^(-3)[alpha.X(epsilon sigma)-alpha.X(0)-epsilon sigma])
   exp(i omega epsilon^(-1) alpha.nu(epsilon sigma)y).
```

Its leading term is

```
p_0(sigma,y)=exp(-i kappa_0^2 sigma^3/6+i omega kappa_0 sigma y).   (23)
```

The first exponent in (23) follows from `alpha.X'''(0)=-kappa_0^2`.
The full plane, rather than its Taylor expansion, will be retained in
the final field. Taylor expansion of the plane in the *illuminated bulk*
is specifically not used for a uniform remainder estimate.

## 3. A directly plane-excited frozen Poisson field

Set

```
c=(2 kappa_0)^(1/3), delta=c^2/2,
x=delta sigma, eta=c y,
H=-d_eta^2+eta, A_F(q)=Ai(omega^2 q).
```

`H` has the Dirichlet condition at zero on the half-line. Its eigenvalues
are `a_n>0`, where `Ai(-a_n)=0`, ordered increasingly. Its eigenfunctions
are `phi_n(eta)=Ai(eta-a_n)`, with

```
integral_0^infinity phi_n^2 d_eta=Ai'(-a_n)^2.
```

In equations for a field with nonzero boundary data, H and H_0
denote the differential expressions. Their Dirichlet realizations
are used only after removing the boundary lift, or on the total
zero-boundary field, in resolvents and semigroups. In particular
the scattered S_j is not asserted to belong to the Dirichlet
operator domain.

The latter identity follows by integrating
`(Ai'(r)^2-r Ai(r)^2)'=-Ai(r)^2` from `-a_n` to infinity.
The confining potential gives compact resolvent: bounded form balls
are compact on finite intervals by the one-dimensional Rellich theorem,
and their mass beyond `R` is at most `R^(-1) integral eta |v|^2`.
Solving the decaying eigenfunction ODE then identifies all eigenvalues
and eigenfunctions as above. In particular the spectral gap is positive.

Use the Fourier convention

```
f(x)=integral_R exp(i q x) fhat(q) dq.
```

DLMF (9.5.1), paper_id DLMF-Airy, gives the oscillatory representation
Ai(q)=(2pi)^(-1)integral_R exp(i[t^3/3+qt])dt. Fourier transformation
in q, tested first against Schwartz functions, therefore gives in our
convention `exp(-ix^3/3)=integral_R exp(i q x) Ai(q)dq`.
This fixes the Fourier multiplier without an unspecified constant. Define

```
S_0(x,eta)=-integral_R exp(i q x) Ai(q)
              Ai(eta+omega^2 q)/Ai(omega^2 q) dq,
p_0(x,eta)=exp(i omega x eta-ix^3/3),
G_0=p_0+S_0.                                                     (24)
```

For positive `eta` the scattered integral is convergent; at zero use
its oscillatory trace. The denominator has no real zero. A Fourier
component solves `(H-q/omega)u=0`, and `Ai(eta+omega^2 q)` is its
decaying normal solution. Thus (24) is the outgoing normal Dirichlet
Poisson field of the boundary data `-exp(-ix^3/3)`. It satisfies

```
(d_x-i omega H)S_0=0, S_0(x,0)=-exp(-ix^3/3),
(d_x-i omega H)G_0=0, G_0(x,0)=0.                               (25)
```

This construction starts from the coefficient-one plane. No exact
unknown current occurs in it.

### Normal decay and regularity of the scattered field

For every fixed derivative order there are finite constants `C,P,c_*>0`
such that the derivatives of `S_0` are bounded by `C(1+|x|)^P` on
`0<=eta<=1`, and by `C exp(-c_* eta^(3/2))` on `eta>=1`.
Here and below constants can depend on the finite derivative order.

One can see both assertions directly from (24). On the negative real
`q` axis, `Ai(q)` is a sum of two oscillatory symbols with phases
`+/-2|q|^(3/2)/3`; on the positive axis it decays exponentially.
The quotient of Airy functions in (24) decays in `eta` at least as
`exp[-c(eta sqrt(1+|q|)+eta^(3/2))]`, with polynomial factors for
derivatives. For `eta>=1` this gives an absolutely integrable majorant
after any fixed number of derivatives. For `0<=eta<=1`, split the
negative axis at `|q|=C(1+|x|)^2`. Bound the finite part by its length
and polynomial amplitude. On its complement, the phase derivative is
bounded below by a positive multiple of `sqrt(|q|)`; repeated
integration by parts makes the tail integrable with a polynomial
bound in `x`. This also gives the smooth oscillatory trace at zero.

A useful non-WKB derivation of the quotient bound, used again below,
is a rotated coercive estimate for `H-q/omega`. For `q>0`, multiply
the quadratic form by `exp(-i*pi/3)`; its real part is

```

codex
The two direct predecessor facts are present and match the cited statements. I’m checking the new arguments that connect them: the widened illuminated overlap, the shadow transport recursion, and the full collar residual.

exec
/bin/bash -lc "sed -n '501,800p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '541,860p' ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
(1/2) integral (|u'|^2+(eta+q)|u|^2)d_eta.
```

For `q<0`, the unrotated real part already dominates
`integral (|u'|^2+(eta+|q|/2)|u|^2)`.
Insert the real weight
`Phi=c_*(eta sqrt(1+|q|)+eta^(3/2))` and choose `c_*` small.
The terms containing `Phi'` are absorbed because
`|Phi'|^2<=C c_*^2(1+|q|+eta)`. The Dirichlet ground-state inequality
also absorbs the constant for bounded `q`. Truncated weights give
the estimate first without an integrability assumption at infinity,
then monotone convergence removes the truncation.

For boundary value one, use a smooth lift supported in
`eta<=2/sqrt(1+|q|)` and correct its residual by the zero-Dirichlet
resolvent. This proves the same weighted estimate for the outgoing
quotient and its normal derivatives. It fixes the decaying solution
without an unverified normal Cauchy extension.

### Exact complex normalization

Let `W=Ai A_F'-Ai' A_F`. The Airy equation makes it constant.
At zero it equals (omega^2-1)Ai(0)Ai'(0); the initial values and
Gamma(1/3)Gamma(2/3)=2pi/sqrt(3) give Ai(0)Ai'(0)=-sqrt(3)/(6pi), hence

```
W=exp(-i*pi/6)/(2pi)=-2i/a_0,     a_0=4pi exp(-i*pi/3).
```

Differentiating (24) at zero and using `omega^(-2)=-omega` gives

```
d_eta G_0(x,0)=omega W integral_R exp(i q x)/A_F(q)dq.           (26)
```

Define `Psi(u)=exp(-iu^3/3) integral exp(-iqu)/A_F(q)dq` with
the outgoing DGS contour, or its real-line distributional value.
The current of `E_g G_0` is therefore

```
omega^(-1) K^(-1)d_t(E_g G_0)|_0
 =E_g N^(-1)c W exp(-ix^3/3) Psi(-x).                          (27)
```

Since `x=delta sigma`, `x^3/3=kappa_0^2 sigma^3/6`.
Consequently (27), when written relative to the incident phase (23),
has precisely the constructed multiplier `c W=-2i/(a_0 b_r)` and
`b_r=1/c=(r/2)^(1/3)`, `r=1/kappa_0`.
The original factor `exp(iK alpha.X(g))` is retained. By definition
`Psi(-x)=exp(ix^3/3) integral exp(iqx)/A_F(q)dq`, which fixes the
negative cubic factor in (27). This computes the original-plane
Poisson normalization directly. Section 9 identifies this and every
higher coefficient with the actual boundary expansion for the whole
family, using the precise external input in section 1. The
special-body statement of fact_id 4a6b18fc73ef4082 is not used as a
general-family premise.

## 4. Full-half-line first-mode extraction, not boundary matching

For `x>0`, both `p_0(x,.)` and `S_0(x,.)` are in `L^2(0,infinity)`.
The first decays as `exp[-(sqrt(3)/2)x eta]`, and the second has the
normal estimate just proved. On every interval `x>=x_0>0`, (25) and
the Dirichlet condition give

```
G_0(x)=exp(i omega (x-x_0)H)G_0(x_0).                           (28)
```

This follows either by the eigenfunction expansion or the energy
uniqueness estimate. The real part of `i omega` is `-sqrt(3)/2`.
Thus, after removing the first spectral projection, the entire
normal `L^2` remainder decays at rate `beta_2=(sqrt(3)/2)a_2`.
Applying `H^m exp(i omega H)` for a fixed positive time also bounds
any fixed time derivative and the normal derivatives or traces
needed here. The associated physical Sobolev bounds can equivalently
be obtained from `-u''+eta u=Hu` and the energy identity.

For completeness the first projection is fixed, not left as a
nonzero unspecified constant. Shift the contour in (26) to a fixed
line between the first and second poles `q_n=omega a_n`.
The reciprocal Airy asymptotics on the ends permit this shift for
`x>=x_0>0`. The first residue is

```
2pi i exp(i omega a_1 x)/(omega^2 Ai'(-a_1)).
```

Multiplication by `omega W` makes its coefficient `1/Ai'(-a_1)`.
The derivative at zero of `phi_1` is `Ai'(-a_1)`, so (28) gives

```
G_0(x,eta)
 = exp(i omega a_1 x) Ai(eta-a_1)/Ai'(-a_1)^2 + R_0(x,eta).    (29)
```

For every fixed set of the derivatives under discussion and `x>=2`,

```
||d_x^a R_0||_2+||d_eta d_x^a R_0||_2
 +|d_eta d_x^a R_0(x,0)| <= C_a exp(-beta_2 x).                (30)
```

Constants in (30) absorb a fixed initial interval. To justify the
trace estimate without an unjustified termwise boundary limit, first
insert a fixed positive semigroup time. The resulting series is in
`Dom H^m` for all `m`; the one-dimensional trace estimate then applies.

In the original scaled coordinate, put

```
d_n=(sqrt(3)/4)c^2 a_n,
gap=d_2-d_1>0.
```

Then (30) has exponential `exp(-d_2 sigma)` and the first mode has
modulus `exp(-d_1 sigma)`. The whole higher-mode remainder, including
arbitrarily large transverse indices, is controlled by the spectral
projection. A separate assertion that each fixed pole is small would
not have been sufficient.

On `sigma in [D logK,2D logK]`, multiplication by the frozen action
weight leaves the bound `C K^(-gap D)` times fixed logarithmic powers.
This is a full normal field estimate. The measure is
`ds dt=N^(-3) d_sigma dy=K^(-1)d_sigma dy`, and

```
K^(-1)d_s(E_g v)=E_g(i v+N^(-2)d_sigma v),
K^(-1)d_t(E_g v)=E_g N^(-1)d_y v.                              (31)
```

These formulas explicitly pay both physical gradients in statement (b).

## 5. Finite forced Poisson corrections: explicit definition and estimates

Expand the **boundary** incident envelope, where it has modulus one,
as

```
p_epsilon(sigma,0)=sum_(j=0)^J epsilon^j f_j(sigma)
                   +epsilon^(J+1) remainder,
f_0=exp(-i kappa_0^2 sigma^3/6).
```

Each `f_j` is a polynomial in `sigma` times `f_0`; its coefficients
are finite curvature jets. On a logarithmic interval the remainder
and any fixed derivatives are bounded by a fixed power of `logK`.
This follows by Taylor's formula for `X` and then for the exponential;
`epsilon (logK)^4` tends to zero. Uniform finite-jet bounds suffice.

For `j>=1` define successively

```
L_0 S_j=-sum_(m=1)^j L_m S_(j-m),
S_j(sigma,0)=-f_j(sigma).                                    (32)
```

The selector is part of the definition: `S_j` is polynomially bounded
as a distribution in the *entire real* `sigma` axis and is the decaying
normal solution on the real Fourier axis. This is stronger than
normal decay on a finite logarithmic chart.

Here is a concrete way to solve (32), rather than a formal invocation
of transport. Fourier transform in `x=delta sigma`. Let

```
R(q)=(H-q/omega)^(-1)_Dirichlet,
F(q,eta)=Ai(eta+omega^2 q)/Ai(omega^2 q).
```

If `B_j` denotes the right hand side of (32) after the change to
`x,eta`, then

```
Shat_j(q,eta)=-fhat_j(q) F(q,eta)
             - (omega c^2)^(-1) R(q) Bhat_j(q,eta).           (33)
```

The sign follows from `L_0=-omega c^2(H-q/omega)` after Fourier
transformation. Formula (33) is recursive and uses only the geometry
and the plane. A polynomial in `sigma` becomes a finite number of
`q` derivatives. Normal powers and derivatives in `L_m` act on the
already constructed functions. `fhat_j` is a finite linear combination
of derivatives of `Ai(q)`. No unknown exact solution is an input.

The following estimates explain why the recursion is meaningful.
For real `q`, the coercive argument in section 3 gives weighted
resolvent bounds with polynomial parameter losses. In particular,
parameter differentiation gives

```
d_q R(q)=omega^(-1)R(q)^2,
d_q^r F(q,.)=r! omega^(-r) R(q)^r F(q,.), r>=1.               (34)
```

In the second identity parameter derivatives have zero boundary
trace. With Q=(1+q^2)^(1/2), the same energy estimate gives
`||R(q)||_(2->2)<=C Q^(-1)` and hence
`||partial_q^a R(q)||_(2->2)<=C_a Q^(-a-1)`.
A boundary lift of width Q^(-1/2) has L2 size O(Q^(-1/4))
and residual O(Q^(3/4)); its Dirichlet correction gives
`||F(q,.)||_2<=C Q^(-1/4)`. Formula (34) gives the corresponding
q-derivative bounds, and the scalar ODE gives polynomial bounds
for any required fixed normal derivatives. These explicit bounds
make the real-frequency operations legitimate tempered-distribution
multipliers. To avoid leaving higher closure implicit,
here is a separate time-domain construction proving all estimates
actually used. Work in the unnormalized normal coordinate y, with
`H_0=-partial_y^2+2kappa_0 y`, Dirichlet at zero, and
`z=-i omega/2`. Put `rho(y)=Ai(cy)/Ai(0)`. As a differential
expression `H_0 rho=0`, but rho has boundary value one and is not
an element of the Dirichlet operator domain. For j>=1 set

```
F_j^S=(2i)^(-1) sum_(m=1)^j L_m S_(j-m),
R_j^S=F_j^S+f_j' rho,
S_j(sigma)=-f_j(sigma)rho
       +integral_0^infinity exp(-z tau H_0)R_j^S(sigma-tau)dtau. (34a)
```

For j=0 use the same formula with `F_0^S=0`. The ground-state
lower bound makes the integral converge in L2 whenever the input
has polynomial tangential growth. Its zero-boundary integral term
is in `Dom H_0`: differentiating the source in sigma and integrating
by parts in tau gives
`zH_0 V=R_j^S-partial_sigma V`. This also proves its boundary
trace and equation, without taking an unjustified trace under the
tau integral. Repetition handles every fixed sigma derivative.

To retain a normal exponential weight, take
`Phi_c(y)=c_*[(1+y)^(3/2)-1]` with c_*>0 small. On a smooth
zero-boundary test function the real part of the form of
`z e^(Phi_c)H_0 e^(-Phi_c)` is bounded below by

```
(Re z)[||v'||_2^2+2kappa_0||sqrt(y)v||_2^2-||Phi_c'v||_2^2]
       -2|Im z| ||v'||_2 ||Phi_c'v||_2.
```

Since `|Phi_c'|^2<=C c_*^2(1+y)`, the ground-state inequality
and Cauchy--Schwarz absorb the last two terms for small fixed c_*.
The bound is at least a positive multiple of the H_0 quadratic
form, hence at least `c_0||v||_2^2`, uniformly in the curvature
interval. The weighted evolution bound can be proved directly from the already
constructed spectral semigroup, without importing a new generation theorem.
Put Phi_R=R Phi_c/(R+Phi_c), R>0. These bounded smooth weights increase
to Phi_c and satisfy |Phi_R'|<=|Phi_c'|. For initially smooth compactly
supported data u, set v_R(tau)=exp(Phi_R)exp(-z tau H_0)u.
The unweighted spectral theorem supplies this evolution; for tau>0
it is in the Dirichlet operator domain. Its weighted energy derivative is
  d_tau ||v_R||_2^2
   =-2 Re <z exp(Phi_R)H_0 exp(-Phi_R)v_R,v_R>
   <=-2c_0||v_R||_2^2.
The preceding form bound is uniform in R. Integration gives
||exp(Phi_R)exp(-z tau H_0)u||_2<=exp(-c_0 tau)||exp(Phi_R)u||_2.
Let R increase to infinity and then use density in the weighted L2
space. This proves the same bound with Phi_c, for the unweighted
spectral evolution used in (34a). In particular polynomially growing
weighted sources are integrable in (34a); no different extension of
H_0 or unexplained weighted semigroup is involved.

Each L_m has finite polynomial coefficients in sigma,y and
finite derivatives. Induction in j, reducing the positive c_*
when polynomial normal weights are inserted, makes R_j^S and
all its fixed derivatives polynomially bounded in sigma in a
weighted L2 space. Formula (34a) gives the same bound for S_j
and its sigma derivatives. The equation and the one-dimensional
weighted elliptic estimate give all ordinary normal derivatives.
Explicitly, for a zero-boundary v, `H_0v=g` controls both v''
and yv in L2. Apply this to y^m v, using
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v`, and then
differentiate the equation in y. Iteration controls every finite
normal moment and derivative; the terms from Phi_c are absorbed
after reducing c_* once more. The nonzero boundary term
`-f_j rho` is explicit and has the same estimates. Local
one-dimensional Sobolev bounds then give, for fixed J,a,b,

```
|d_sigma^a d_y^b S_j(sigma,y)| <= C(1+|sigma|)^P, 0<=y<=1,
|d_sigma^a d_y^b S_j(sigma,y)|
             <= C(1+|sigma|)^P exp(-c_J y^(3/2)), y>=1,
                                              0<=j<=J.     (35)
```

The positive constant c_J may depend on J and on the prescribed finite
set of derivative orders. A common positive choice is taken after that
finite set is fixed. The polynomial sigma factor is sufficient for
every logarithmic cutoff cost.
It supplies tempered L2_y-valued functions on the entire real
sigma axis. Taking their Fourier transforms in (32), subtracting
the prescribed boundary lift and using the real-frequency Dirichlet
resolvent proves (33). Thus the time-domain construction and the
outgoing-resolvent definition are the same hierarchy. For uniqueness,
the difference at its first nonzero order has zero boundary data;
each H_0 eigenprojection solves v_n'+zE_n v_n=0. Its only
polynomially bounded entire-real solution is zero, because
Re(zE_n)>0. Completeness removes the difference. The j=0
formula therefore also agrees with the explicit field (24).
No actual-current remainder is extended by a normal Cauchy problem.

The family constants in (33)–(35) are uniform: `kappa_0` lies in a
compact positive interval, and every fixed construction uses only
finitely many uniformly bounded curvature jets. The two tangencies
depend smoothly on incidence because the Gauss map is nonsingular.

## 6. Higher launch coefficients from this same field

For the purpose of matching on the **shadow** side, expand the full
incident envelope formally as `sum epsilon^j p_j(sigma,y)`.
Here `p_j` is a polynomial in `sigma,y` times (23), and
`p_j(sigma,0)=f_j(sigma)`. On `sigma>=1` each `p_j` and every
fixed derivative is square integrable in the normal variable.
Set

```
G_j=p_j+S_j.
```

The exact plane equation and (32) give

```

exec
/bin/bash -lc "sed -n '1,150p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.
All constants below can be uniform over the indicated compact
similarities: kappa has a positive lower bound, and every fixed finite
geometric derivative and the boundary length have uniform bounds.

Put omega=exp(i*pi/3), fix a small b>0, and consider the cylinder
C_b=(R/length Z) x (0,b). Its normal coordinate is r=omega t. Write

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is the exact pullback of -Delta-K^2 to the complex-normal contour.
Require Dirichlet data at t=0,b and periodicity in s. Norms in this
section use the real measure ds dt. For u smooth with these boundary
conditions, integration by parts gives the EXACT identity

    B_K(u,u):=integral A(P_Ku) conjugate(u)
      =integral[omega^(-2)A |u_t|^2
                +A^(-1)|u_s|^2-K^2 A|u|^2].             (2)

No kappa' term is lost: both differential terms in (1) are in the
divergence form needed for (2). Taking the imaginary part yields

    -Im B_K(u,u)=(sqrt(3)/2) integral[
        (1+kappa t)|u_t|^2
        +(kappa t/|A|^2)|u_s|^2
        +K^2 kappa t |u|^2].                            (3)

In particular, EVERY term on the right is nonnegative. The positive
K^2 kappa t term is essential; this is an identity for the full
Helmholtz operator with the complex density A, not just its principal
normal part.

Here is an elementary Airy-scale inequality sufficient for our purpose.
If v(0)=0, a>0, and a^(-1/3)<b, split its L2 norm at h=a^(-1/3).
The fundamental theorem of calculus and Cauchy-Schwarz give

    integral_0^h |v|^2 <=(h^2/2) integral_0^h |v'|^2,
    integral_h^b |v|^2 <=h^(-1) integral_h^b t|v|^2.


exec
/bin/bash -lc "sed -n '1,150p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 51d952a7eaff5c6e
problem_id: sff2d-connected
author: max3
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Theorem 2.1, (2.12)-(2.13), with incident direction alpha explicit: smooth joint coefficients on S^1 times the complete fixed wall and the uniform remainder. The P=Q=0 case yields the global O(K) current bound and the uniform illuminated expansion after identifying its leading coefficient in DGS07/ER09. The exact preprint was read together with the published revision. Matlas search did not return this non-arXiv result; source and bibliographic record were checked directly.", "paper_id": "MPI-MiS preprint 137/2006", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Theorem 2.1, Corollary 2.1 and Theorem 3.3 (3.43) with m=0: the actual normal-current expansion and illuminated leading coefficient 2i alpha dot nu after division by K. Read definitions (2.5)-(2.7), the physical-source and integral-equation scope at pp.277-282, and the m=0 statement. No multiple-reflection estimate or nonresonance assumption is used. Direction uniformity is retained in the explicit ER06 formulation."}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5, Theorem 5.4 n=0 and (5.13)-(5.15) with proof: uniform boundedness of the normalized actual source and its leading illuminated coefficient. The complete global extension and source normalization were read. No relative creeping-wave estimate is imported."}, {"key": "LZ20-local", "authors": ["Fanghua Lin", "Jiuyi Zhu"], "title": "Upper bounds of nodal sets for eigenfunctions of eigenvalue problems", "arxiv": "2005.04079v3", "year": 2020, "cited_for": "Proof of Proposition 1, local parameter-free analytic boundary extension step (2.3)-(2.7), especially (2.6), pp.5-6, and Remark 1 p.7 including Laplace Dirichlet problems. Only the local analytic regularity estimate is used. The proof gives the explicit cylindrical Fermi-coordinate three-dimensional second-order operator, its analytic coefficient bounds, uniform ellipticity, Dirichlet complementing condition, and artificial-boundary separation. The global eigenfunction theorem is not applied to an exterior solution. Matlas exact-statement search returned Proposition 1; primary arXiv page confirmed v3 is latest."}, {"key": "TZ07-scope-only", "authors": ["John A. Toth", "Steve Zelditch"], "title": "Counting Nodal Lines Which Touch the Boundary of an Analytic Domain", "arxiv": "0710.0101v4", "year": 2007, "cited_for": "Scope comparison only, not a mathematical premise: Section 6 Lemma 14 and Section 7 concern complexified Cauchy data of bounded-domain eigenfunctions. Their Volterra proof and boundary normalizations were read; no eigenfunction bound is imported into exterior scattering. The primary arXiv page confirmed v4 is latest."}]
---

## statement
Let m>=1 be an integer, and let B_1,...,B_m be a finite collection of
nonempty bounded strictly convex open subsets of R^2 whose complete
boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and 0<=Z<infinity. Let calC be the collection of all bodies

    B=s R B_j+z,
    1<=j<=m, s_0<=s<=s_1, R in SO(2), |z|<=Z.

For B in calC, K>0, and alpha in S^1, let u_(B,K,alpha) be the actual total
sound-soft field for the coefficient-one incident wave exp(iK alpha.x):
it solves (Delta+K^2)u=0 in R^2\closure(B), has zero trace on the entire
boundary, and u-exp(iK alpha.x) satisfies the outgoing Sommerfeld condition.
Let nu_B be the material-to-fluid normal and put

    w_(B,K,alpha)=K^(-1) partial_nu_B u_(B,K,alpha),
    W_(B,K,alpha)=(Re w_(B,K,alpha), Im w_(B,K,alpha))^T,
    h_B(a)=max_(x in closure(B)) a.x,
    Gamma_B(a,r)={x in boundary(B): h_B(a)-a.x<=r}.

All matrix inequalities below are inequalities of real symmetric quadratic
forms. The identity matrix of order two is I_2.

For every fixed r>0 there are constants c,C,M,K_0>0, depending only on the
finite reference list, s_0,s_1,Z and r, such that, for every B in calC,
K>=K_0 and alpha,a in S^1,

    integral_Gamma_B(a,r) W_(B,K,alpha) W_(B,K,alpha)^T ds
        >= c exp(-C K) I_2,                                      (1)
    integral_boundary(B) |w_(B,K,alpha)|^2 ds <= M.                 (2)

Moreover, fix a separation delta>0. For each reference boundary let
kappa_j(x)>0 denote its curvature, and define

    rho_* = s_0 min_(1<=j<=m) min_(x in boundary(B_j)) 1/kappa_j(x),
    r_delta=min(delta/4,rho_*/16).

Use the constants c,C,M,K_0 from (1)--(2) with r=r_delta, and set

    K_1=max(K_0,1),
    A=[C+1+max(0,log(8M/c))]/(6r_delta).

These constants depend only on the reference list, s_0,s_1,Z and delta.
Fix any original k>0 and d in S^1, any L>0 with kL>=K_1, and any
B_-,B_+ in calC satisfying

    h_(B_+)(a)-h_(B_-)(a)>=delta for every a in S^1.               (3)

Set D_L=L B_- and Omega_L=L B_+. For j in {D_L,Omega_L}, let
U_j(x)=exp(ik d.x)+s_j(x) be its independently solved total field:
(Delta+k^2)U_j=0 in R^2\closure(j), U_j=0 on boundary(j), and s_j
satisfies the outgoing two-dimensional Sommerfeld condition. Let nu_j
point from j into its exterior, and define

    q_j=partial_nu_j U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_boundary(j)
                    exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

Then

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L
           exp(2L tau(h_(B_+)(a)-r_delta)-CkL) I_2>0
       for every tau>=A k and every a in S^1.                    (4)

In (4), >0 means positive definite, simultaneously for every nonzero real
phase vector. The constants are independent of k,L, of the chosen members
of calC, of d, and of tau in this entire tail. No zero-weight equality is
assumed. No equality of full far fields is asserted. The additional
analyticity and convexity here restrict this auxiliary result only; they
are not added to the project's original target.

## proof
### 1. Exact scope of the external input

We use the following two local/physical estimates, with their meanings
expanded here. Neither is a theorem about an arbitrary assigned density.

**Physical convex-current estimate.** On one fixed C-infinity strictly
convex planar body B with positive curvature, write its actual normal
derivative as

    partial_nu u_(B,K,alpha)(x)
      =K exp(iK alpha.x) V_B(K,alpha,x).

For K sufficiently large, uniformly in alpha and x,

    |V_B(K,alpha,x)|<=C_B.                                      (5)

For every eta>0, on alpha.nu_B(x)<=-eta one has

    V_B(K,alpha,x)=2i alpha.nu_B(x)+O_eta(K^(-1)),                 (6)

uniformly in alpha and x. The normal is outward from the obstacle. V is
the demodulated total-field normal derivative, not an arbitrary potential
density. Here and below an illuminated margin eta can be restricted to
0<eta<1; larger margins either reduce to this case or give an empty set.

Sources: Ecevit--Reitich, *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*, MPI-MiS
preprint 137/2006, Theorem 2.1 and (2.12), with incidence alpha explicit;
published Numer. Math. 114 (2009), 271--354, DOI
10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1, and Theorem 3.3
(3.43). Dominguez--Graham--Smyshlyaev, *A hybrid numerical-asymptotic
boundary integral method for high-frequency acoustic scattering*, Numer.
Math. 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Section 5:
Theorem 5.4 with n=0 gives (5); (5.13)--(5.15), with their proof, identify
the leading illuminated coefficient in (6). All these source sections have
been read. In DGS07 (1.1) and (5.1), their v is partial_nu of the TOTAL
field and their V is exactly the V defined here. In ER09 (2.5)--(2.7),
their eta is the same normal derivative and eta^slow=K V. Thus (3.43)
is precisely an O(K^(-1)) remainder after our normalization. The
nonuniqueness at interior resonances of ER09's integral equation (2.4)
does not change the actual exterior current. ER09 pp.277--278 gives the
combined-field equation (2.6) and states that the expansions do not depend
on invertibility of (2.4). No nonresonance hypothesis is imported.

The incident-direction uniformity is contained in the parameter-explicit
ER06 Theorem 2.1 (2.12). In its notation the coefficient functions
b_(p,q)(alpha,x) and Z(alpha,x) are smooth, Z is positive on the
illuminated side and has a simple zero at each tangency, and its remainder
bounds have constants independent of alpha. In particular the P=Q=0
case is

    K V=K^(2/3)b_(0,0)(alpha,x) Psi(K^(1/3)Z(alpha,x))+R_(0,0),
    |R_(0,0)|<=C_B.

On the real line Psi(t)=O(1+|t|); this follows from its positive-side
expansion and its negative-side decay in ER06 (2.13), with boundedness on
a compact t-interval. Compactness of S^1 times boundary(B) then gives (5).
On {alpha.nu<=-eta}, the continuous positive function Z has a positive
minimum. There Psi(t)=a_0 t+O(t^(-2)), so the preceding formula gives
V=a_0 b_(0,0)Z+O_eta(K^(-1)) uniformly in alpha. The illuminated
coefficient identification in DGS07 (5.13)--(5.15), or equivalently
ER09 (3.43), is a_0 b_(0,0)Z=2i alpha.nu. This proves the stated uniform
form of (6). Only these two consequences of the full current expansion
are used; no relative shadow asymptotics or lower creeping estimate is used.

**Local analytic homogeneous-boundary estimate.** The local analytic
elliptic boundary estimate used here has the following precise form.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "sed -n '710,950p' ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
If `B_j` denotes the right hand side of (32) after the change to
`x,eta`, then

```
Shat_j(q,eta)=-fhat_j(q) F(q,eta)
             - (omega c^2)^(-1) R(q) Bhat_j(q,eta).           (33)
```

The sign follows from `L_0=-omega c^2(H-q/omega)` after Fourier
transformation. Formula (33) is recursive and uses only the geometry
and the plane. A polynomial in `sigma` becomes a finite number of
`q` derivatives. Normal powers and derivatives in `L_m` act on the
already constructed functions. `fhat_j` is a finite linear combination
of derivatives of `Ai(q)`. No unknown exact solution is an input.

The following estimates explain why the recursion is meaningful.
For real `q`, the coercive argument in section 3 gives weighted
resolvent bounds with polynomial parameter losses. In particular,
parameter differentiation gives

```
d_q R(q)=omega^(-1)R(q)^2,
d_q^r F(q,.)=r! omega^(-r) R(q)^r F(q,.), r>=1.               (34)
```

In the second identity parameter derivatives have zero boundary
trace. With Q=(1+q^2)^(1/2), the same energy estimate gives
`||R(q)||_(2->2)<=C Q^(-1)` and hence
`||partial_q^a R(q)||_(2->2)<=C_a Q^(-a-1)`.
A boundary lift of width Q^(-1/2) has L2 size O(Q^(-1/4))
and residual O(Q^(3/4)); its Dirichlet correction gives
`||F(q,.)||_2<=C Q^(-1/4)`. Formula (34) gives the corresponding
q-derivative bounds, and the scalar ODE gives polynomial bounds
for any required fixed normal derivatives. These explicit bounds
make the real-frequency operations legitimate tempered-distribution
multipliers. To avoid leaving higher closure implicit,
here is a separate time-domain construction proving all estimates
actually used. Work in the unnormalized normal coordinate y, with
`H_0=-partial_y^2+2kappa_0 y`, Dirichlet at zero, and
`z=-i omega/2`. Put `rho(y)=Ai(cy)/Ai(0)`. As a differential
expression `H_0 rho=0`, but rho has boundary value one and is not
an element of the Dirichlet operator domain. For j>=1 set

```
F_j^S=(2i)^(-1) sum_(m=1)^j L_m S_(j-m),
R_j^S=F_j^S+f_j' rho,
S_j(sigma)=-f_j(sigma)rho
       +integral_0^infinity exp(-z tau H_0)R_j^S(sigma-tau)dtau. (34a)
```

For j=0 use the same formula with `F_0^S=0`. The ground-state
lower bound makes the integral converge in L2 whenever the input
has polynomial tangential growth. Its zero-boundary integral term
is in `Dom H_0`: differentiating the source in sigma and integrating
by parts in tau gives
`zH_0 V=R_j^S-partial_sigma V`. This also proves its boundary
trace and equation, without taking an unjustified trace under the
tau integral. Repetition handles every fixed sigma derivative.

To retain a normal exponential weight, take
`Phi_c(y)=c_*[(1+y)^(3/2)-1]` with c_*>0 small. On a smooth
zero-boundary test function the real part of the form of
`z e^(Phi_c)H_0 e^(-Phi_c)` is bounded below by

```
(Re z)[||v'||_2^2+2kappa_0||sqrt(y)v||_2^2-||Phi_c'v||_2^2]
       -2|Im z| ||v'||_2 ||Phi_c'v||_2.
```

Since `|Phi_c'|^2<=C c_*^2(1+y)`, the ground-state inequality
and Cauchy--Schwarz absorb the last two terms for small fixed c_*.
The bound is at least a positive multiple of the H_0 quadratic
form, hence at least `c_0||v||_2^2`, uniformly in the curvature
interval. The weighted evolution bound can be proved directly from the already
constructed spectral semigroup, without importing a new generation theorem.
Put Phi_R=R Phi_c/(R+Phi_c), R>0. These bounded smooth weights increase
to Phi_c and satisfy |Phi_R'|<=|Phi_c'|. For initially smooth compactly
supported data u, set v_R(tau)=exp(Phi_R)exp(-z tau H_0)u.
The unweighted spectral theorem supplies this evolution; for tau>0
it is in the Dirichlet operator domain. Its weighted energy derivative is
  d_tau ||v_R||_2^2
   =-2 Re <z exp(Phi_R)H_0 exp(-Phi_R)v_R,v_R>
   <=-2c_0||v_R||_2^2.
The preceding form bound is uniform in R. Integration gives
||exp(Phi_R)exp(-z tau H_0)u||_2<=exp(-c_0 tau)||exp(Phi_R)u||_2.
Let R increase to infinity and then use density in the weighted L2
space. This proves the same bound with Phi_c, for the unweighted
spectral evolution used in (34a). In particular polynomially growing
weighted sources are integrable in (34a); no different extension of
H_0 or unexplained weighted semigroup is involved.

Each L_m has finite polynomial coefficients in sigma,y and
finite derivatives. Induction in j, reducing the positive c_*
when polynomial normal weights are inserted, makes R_j^S and
all its fixed derivatives polynomially bounded in sigma in a
weighted L2 space. Formula (34a) gives the same bound for S_j
and its sigma derivatives. The equation and the one-dimensional
weighted elliptic estimate give all ordinary normal derivatives.
Explicitly, for a zero-boundary v, `H_0v=g` controls both v''
and yv in L2. Apply this to y^m v, using
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v`, and then
differentiate the equation in y. Iteration controls every finite
normal moment and derivative; the terms from Phi_c are absorbed
after reducing c_* once more. The nonzero boundary term
`-f_j rho` is explicit and has the same estimates. Local
one-dimensional Sobolev bounds then give, for fixed J,a,b,

```
|d_sigma^a d_y^b S_j(sigma,y)| <= C(1+|sigma|)^P, 0<=y<=1,
|d_sigma^a d_y^b S_j(sigma,y)|
             <= C(1+|sigma|)^P exp(-c_J y^(3/2)), y>=1,
                                              0<=j<=J.     (35)
```

The positive constant c_J may depend on J and on the prescribed finite
set of derivative orders. A common positive choice is taken after that
finite set is fixed. The polynomial sigma factor is sufficient for
every logarithmic cutoff cost.
It supplies tempered L2_y-valued functions on the entire real
sigma axis. Taking their Fourier transforms in (32), subtracting
the prescribed boundary lift and using the real-frequency Dirichlet
resolvent proves (33). Thus the time-domain construction and the
outgoing-resolvent definition are the same hierarchy. For uniqueness,
the difference at its first nonzero order has zero boundary data;
each H_0 eigenprojection solves v_n'+zE_n v_n=0. Its only
polynomially bounded entire-real solution is zero, because
Re(zE_n)>0. Completeness removes the difference. The j=0
formula therefore also agrees with the explicit field (24).
No actual-current remainder is extended by a normal Cauchy problem.

The family constants in (33)–(35) are uniform: `kappa_0` lies in a
compact positive interval, and every fixed construction uses only
finitely many uniformly bounded curvature jets. The two tangencies
depend smoothly on incidence because the Gauss map is nonsingular.

## 6. Higher launch coefficients from this same field

For the purpose of matching on the **shadow** side, expand the full
incident envelope formally as `sum epsilon^j p_j(sigma,y)`.
Here `p_j` is a polynomial in `sigma,y` times (23), and
`p_j(sigma,0)=f_j(sigma)`. On `sigma>=1` each `p_j` and every
fixed derivative is square integrable in the normal variable.
Set

```
G_j=p_j+S_j.
```

The exact plane equation and (32) give

```
G_j|_(y=0)=0,
(d_sigma+z H_0)G_j
   =(2i)^(-1) sum_(m=1)^j L_m G_(j-m).                        (36)
```

For each finite `j` there is a polynomial in `sigma` with
normal profiles, denoted `W_j(sigma,y)`, such that

```
T_j=exp(-z E_1 sigma) W_j(sigma,y), E_1=c^2 a_1,
G_j=T_j+R_j,
||R_j||_2+||d_y R_j||_2+||d_sigma R_j||_2
       <= C(1+sigma)^P exp(-d_2 sigma), sigma>=2.             (37)
```

The same assertion holds after any fixed additional tangential
derivatives actually used, and with the wall normal trace. Every
profile in `W_j` has zero Dirichlet trace and a normal tail bounded
by a polynomial times `exp(-c_J y^(3/2))`.

The stronger induction estimate used below is, for each fixed finite
triple of nonnegative integers v,b,a,

```
||(1+y)^v d_y^b d_sigma^a R_j(sigma,.)||_2
          <=C(1+sigma)^P exp(-d_2 sigma), sigma>=2.          (37a)
```

Constants and polynomial powers depend on that finite triple and j.
This is a normal moment bound, not a pointwise Airy-tail claim for
the complete higher-mode remainder.

Here is the complete recursive mechanism behind (37). Let `Pi` be
the orthogonal ground-state projection of `H_0`, and `Q=1-Pi`.
For `j=0`, section 4 proves it with
`W_0=Ai(cy-a_1)/Ai'(-a_1)^2`.
Suppose it holds below `j`. The right side of (36) is a sum of
`exp(-zE_1 sigma)` times a polynomial in `sigma` with decaying
normal profiles, plus a remainder `r_j` bounded by
`C(1+sigma)^P exp(-d_2 sigma)`, including its required derivatives.
Write its polynomial part as `F_j(sigma)`.

On the complementary subspace put `B=z(H_0-E_1)|_Q`. It is
invertible. A polynomial particular solution is the finite sum

```
Q W_j=sum_(r=0)^degree(F_j) (-1)^r B^(-r-1) Q F_j^(r).        (38)
```

On the ground state choose initially
`Pi W_j^part=integral_0^sigma Pi F_j(u)du`.
The remaining ground constant is fixed by the **constructed field**:

```
A_j=exp(zE_1 sigma_0) Pi(G_j-T_j^part)(sigma_0)
       +integral_(sigma_0)^infinity exp(zE_1 u) Pi r_j(u)du,
sigma_0=2.                                                  (39)
```

Add `A_j` to `Pi W_j`. The integral converges because `d_2>d_1`.
The remaining ground component is the tail of that integral; the
complementary component is estimated by Duhamel's formula and the
second spectral decay rate. A polynomial loss in `sigma` absorbs
the possible resonance at the second eigenvalue.

The induction retains, in addition, every fixed polynomial normal
moment and every fixed ordinary normal derivative of R_j with the
same exponential rate and a finite polynomial loss in sigma. Here
are the regularity details needed for applying L_m to a remainder.
First differentiate its Duhamel and ground-tail formulas in sigma;
all fixed time derivatives have the asserted L2 rate, because
their forcing derivatives have it and the initial section is smooth.
For a zero-boundary v, integration by parts in ||H_0v||_2^2 gives
`||v''||_2+||yv||_2<=C||H_0v||_2`. Apply the equation
`H_0v=z^(-1)(F-v_sigma)` first to v, then to y^m v. The commutator
`[H_0,y^m]v=-2m y^(m-1)v'-m(m-1)y^(m-2)v` allows induction
in m, simultaneously for the finite time derivatives needed at the
next step. Interpolation controls the intermediate first derivatives.
Differentiating this scalar equation in y gives higher ordinary
normal derivatives. Since F and its required moments/derivatives
have the same exponential rate, each estimate preserves that rate.
The one-dimensional trace inequality gives the wall derivatives.
This argument does not assert that an inhomogeneous solution lies
in every power of the Dirichlet operator domain; nonzero forcing
traces would generally prevent that assertion.
For the profiles in (38), the unweighted inverse of H_0-E_1 on Q is
bounded by the positive spectral gap. Outside y>=R with 2kappa_0 R>2E_1,
the potential 2kappa_0 y-E_1 is positive and comparable to 1+y.
Apply the real weighted energy estimate there to a cutoff of the
solution, with weight c[(1+y)^(3/2)-1] and c small. Terms from the

web search: 
web search: site:dlmf.nist.gov/9.9 Ai zeros negative real no other zeros ...
codex
The illuminated seam comparison and shadow launch matching check out. The residual list covers the partition terms, normal cutoffs, and both shadow paths; I have found no mathematical error or gap. I’m completing the source checks before writing the report.

exec
/bin/bash -lc "sed -n '190,265p' ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
properties for K>=K_0 at both tangencies. All these choices precede
the limit K->infinity. Put
  b_K=c_b A_0 logK/N,
  I_g={s: |s|<=2D logK/N},
  O_g={(s,t): D logK/N<=s<=2D logK/N, 0<t<b_K},
  Y_K=H(logK)^(2/3), h_K=Y_K/N^2.
Choose fixed smooth real cutoffs chi,rho on [0,infinity), equal
to one on [0,1] and zero on [2,infinity). Set
  g_J(s)=p_c(s,0)-E_g(s)sum_(j=0)^J epsilon^j f_j(s/epsilon),
  B_J(s,t)=rho(Kt)g_J(s),
  S_g=E_g(s)chi(y/Y_K)sum_(j=0)^J epsilon^j S_j(sigma,y)-B_J,
  G_g=p_c+S_g,
  C_g=E_g(s)chi(y/Y_K)sum_(j=0)^J epsilon^j T_j(sigma,y).     (D5)
G_g is used on I_g x (0,b_K) and C_g on O_g. Their physical
Dirichlet traces at t=0 are exactly zero. The lift B_J has zero
wall normal derivative. S_g vanishes for t>=2h_K+2/K, which is
less than b_K/2 for large K. The defect from its normal truncation
is included in the estimates below; multiplying S_g by a further
cutoff whose derivatives are supported near t=b_K introduces zero
commutator.

With all bulk norms taken on the explicitly indicated domains,
  ||exp(NGamma)P_K G_g||_(L2(I_g x (0,b_K)))
    +||exp(NGamma)P_K C_g||_(L2(O_g))<=C K^(-M),             (a)
  ||exp(NGamma)(G_g-C_g)||_(L2(O_g))
    +K^(-1)||exp(NGamma)grad_(s,t)(G_g-C_g)||_(L2(O_g))
                                      <=C K^(-M-2),        (b)
  sum_(a=0)^r K^(-a)
     ||exp(NGamma)partial_s^a[
       omega^(-1)K^(-1)partial_t G_g(s,0)-w_Fock,L(s)]
                                      ||_(L2(I_g))
                                      <=C K^(-M).          (c)
The same estimate (c) holds with w_actual in place of w_Fock,L.
These estimates include all normal cutoffs, the exact boundary
lift, the entire normal complement 0<t<b_K, and both physical
gradient components. The field definitions D1,D2,D5 use only
the original coefficient-one plane and geometry, not U or q.

(iii) For every fixed finite J_* and every fixed finite derivative
order,
  Q_j^P=Q_j^F on the entire real sigma axis, 0<=j<=J_*.      (ID_J)
These identities include the differentiated coefficients. More
precisely, for t>0 the actual scattered layer on the outgoing contour
is the following integral, with its one-sided physical trace at t=0:
  s_c(s,t)=-integral_(boundary B) (i/4)
    H_0^(1)(K sqrt([X(s)+omega t nu(s)-X(v)].
                         [X(s)+omega t nu(s)-X(v)]))q(v)dv,
where the dot product is complex bilinear, the square root has
positive imaginary part, and H_0^(1) is
the Hankel function of order zero and first kind. For any finite
integer J_*>=0 and any fixed derivatives, on every compact set
in R_sigma x [0,infinity)_y one has
  E_g(epsilon sigma)^(-1)s_c(epsilon sigma,epsilon^2 y)
       =sum_(j=0)^J_* epsilon^j S_j(sigma,y)
                       +O(epsilon^(J_*+1)),
with the same assertion after those derivatives. Construction
orders and constants may depend on J_* and the derivative orders;
there is no assertion of an all-sigma uniform finite-K expansion.

All source phases in D5 are exp(iK alpha.g) at the actual tangency.
Under x=aR y+v the exact covariance is
  w_(aRB_j+v,K,alpha)(aRy+v)
      =exp(iK alpha.v)w_(B_j,aK,R^(-1)alpha)(y).
Neither tangency receives a free phase or an independently assigned
higher launch. The conclusions concern logarithmic tangency
patches. They assert no fixed-shadow-arc transport, periodic
assembly, lower interference bound, signed-pressure comparison,
or general smooth connected-obstacle uniqueness theorem.

## proof
## 1. Exact premises and external statements used

The direct native predecessors are fact_id 0cd40f0fda527b7d
and fact_id 51d952a7eaff5c6e. The latter, conclusion (2), gives
||q||_L2(boundary B)<=CK for the entire current of the actual
coefficient-one plane on the whole finite-reference compact-similarity

exec
/bin/bash -lc "sed -n '1,110p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.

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
web search: https://dlmf.nist.gov/9.2.E1.tex
web search: 
web search: https://dlmf.nist.gov/9.2
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c9821d2b1dfed1228c816a5f168fb269aa3ebed4
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c9821d2b1dfed1228c816a5f168fb269aa3ebed4
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c9821d2b1dfed1228c816a5f168fb269aa3ebed4
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..c9821d2b1dfed1228c816a5f168fb269aa3ebed4
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T200731Z_fdf2225a9f61/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
123,378
{
  "verification_report": {
    "summary": "Verified the statement and all twelve proof sections sequentially. The statement is self-contained, and the geometry, incidence, normal convention, coefficient-one plane, and real-coordinate norms match the cited predecessors. Fact 2c70d48633464a58 supplies precisely C1, C2, the entire-real coefficient bounds, and the complete normal remainder estimate D4. Fact 209e370a8eed8fc1 supplies the required periodic residual-to-current estimate, the general-weight energy calculation used in section 5, and the complete scattered-layer cutoff estimates. The cited statements contain no inherited unproven conditional premise. The width restriction for every fixed admissible c_b follows from the predecessor's width-uniform proof. Sections 3–5 correctly control the widened glancing patch, its exact boundary lift, the analytic reflected-ray construction, and the illuminated seam: choosing J before delta controls the finite polynomial losses, while the negative-distance weight suppresses the outer comparison commutator. In section 6, expansion of the exact operator gives C3; the ground/complement solvability equations give C4–C5 with the stated signs. Polynomial uniqueness establishes the launch matching, and the profile estimates control both the fixed-shadow residual and the complete normal overlap. Sections 7–8 retain both branches at action ties and remove branches only with a uniform positive action excess. The partition commutators, normal truncations, boundary lifts, and outer cutoff terms are all accounted for. The assembled scattered field has the exact bottom trace and is periodic. The exact difference belongs to the two-ended Dirichlet domain, so applying the cited estimate proves G2 with the stated power of K and logarithmic factor. Differentiation gives G3–G4 and the nonzero coefficient C6; similarity covariance follows by pulling back the scattering problem. The construction order is consistent and uniform over the specified family. Airy and Hankel source checks used arXiv theorem search first, followed by the primary DLMF formulas: [Airy equation](https://dlmf.nist.gov/9.2), [zeros](https://dlmf.nist.gov/9.9), [Airy asymptotics](https://dlmf.nist.gov/9.7), and [Hankel asymptotics and derivatives](https://dlmf.nist.gov/10.17). No critical error, reasoning gap, prohibited substantive citation, or unsupported narrowing was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
