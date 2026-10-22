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
