# Whole local original-plane Poisson hierarchy and actual-source selection

Worker max independent adoption. Frozen before native submission; not an acceptance record.

## Statement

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

## Proof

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
