# Whole global original-plane source construction — independently adopted

Status: complete AUTHOR PROOF ATTEMPT; UNVERIFIED; no native gate authorized.
Source author max3 is preserved; adopter max. Direct verified inputs:
2c70d48633464a58 and 209e370a8eed8fc1.

## Standalone statement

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

## Entire adopted proof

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
