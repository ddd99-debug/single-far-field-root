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
