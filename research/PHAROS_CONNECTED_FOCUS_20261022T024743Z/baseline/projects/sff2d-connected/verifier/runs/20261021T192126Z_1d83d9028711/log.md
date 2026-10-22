started_at_utc: 2026-10-21T19:21:26.289032+00:00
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
session id: 01a15fe9-4c05-7c02-841d-89b2d7f745b9
--------
user
Run_id: 20261021T192126Z_1d83d9028711. Statement: Let m>=1 and let B_1,...,B_m be nonempty bounded strictly convex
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
. Proof:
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



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json.
codex
I’ll use the three required verification skills, check the proof in order, and verify the cited facts and external statements before writing the verdict JSON.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat ../fact_graph/facts/0cd40f0fda527b7d.md ../fact_graph/facts/51d952a7eaff5c6e.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and
mixed second derivatives; the equation then controls u_tt because
omega^(-2)A is bounded away from zero. Lower-order terms are absorbed
with the interpolation bound for the H1 norm. This gives the
Dirichlet estimate, with constants independent of K after moving
K^2u to the right,

    ||u||_(H2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

This argument applies in periodic charts and at each flat cylinder end;
the same estimates follow by a partition in s. With (5), it proves

    ||P_K^(-1)f||_(H2)<=C K^(2/3)||f||_2.               (7)

These estimates use no field asymptotics, no incidence, and no curvature
analyticity. The strict positive curvature in (3)-(4) is indispensable.

## 2. An exponential tangential weight with a uniform inverse

The boundary distance ell to illumination is nonnegative, periodic and
1-Lipschitz. Smooth it by a fixed nonnegative periodic mollifier at
scale N^(-1), where N=K^(1/3), and call the result ell_N. Then

    |ell_N-ell|<=C/N, |ell_N'|<=1, |ell_N''|<=C N.         (8)

Put Phi=gamma N ell_N. The exact conjugation formula is

    exp(Phi)P_K exp(-Phi)=P_K+B_Phi,
    B_Phi=2 A^(-2)Phi' partial_s
        +A^(-1)partial_s(A^(-1)Phi')-A^(-2)(Phi')^2.     (9)

By (5)-(6),(8),

    ||B_Phi P_K^(-1)||_(L2->L2)
       <=C gamma+C(gamma+gamma^2)K^(-2/3).               (10)

Choose ONCE 0<gamma<=1 sufficiently small, and then K_0 large, so
that the right side is at most 1/2. A Neumann inverse gives

    (P_K+B_Phi)^(-1)
       =P_K^(-1)(I+B_Phi P_K^(-1))^(-1).                (11)

In particular, for P_Ku=f with zero traces at both cylinder ends,

    ||exp(Phi)u||_(H2)<=C K^(2/3)||exp(Phi)f||_2.        (12)

The H2 bound here follows directly from (7),(11); it does not assume
second derivatives of ell_N are uniformly bounded independent of K.
Their explicit O(N) size has already been included in (10).

The weight covers the full boundary and both glancing points. No
one-way propagation selection has occurred. The small gamma obtained
from (10) is a proved positive exponential-decay threshold, not the
optimal first creeping-wave attenuation constant.

## 3. Place the ACTUAL unit-plane solution on this cylinder

Let u=p+s_ext, p(x)=exp(iK alpha.x), be the actual total field. Set
q=partial_nu u and w=q/K. By fact_id 51d952a7eaff5c6e,

    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.

There is no mixed s,t second derivative in P_K. For beta=eta,
eta_s=chi_N'(eta_1-eta_0) and
eta_ss=chi_N''(eta_1-eta_0); the normal derivatives of eta are
(1-chi_N) times those of eta_0 plus chi_N times those of eta_1.
Thus the following four classes exhaust the exact residual,
including all coefficient derivatives and cutoff products.

* The first term has weighted L2 norm smaller than every inverse power
  of K by (16), since sup Phi=O(N).
* The eta_0 normal-cutoff terms have t-support O(1/K). Wherever
  1-chi_N is nonzero, ell<=2/N or the point is illuminated. The
  exponential weight is bounded there by (8). Formula (18) is bounded
  for t<=2/K, and derivatives of p_c of order a cost at most C_a K^a.
  The resulting L2 bound is C K^2 K^(-1/2)=C K^(3/2).
* Terms with s-derivatives of chi_N have ell in [1/N,2/N], where the
  weight is bounded and alpha.nu>=0, so |p_c|<=1. Their pointwise
  bound is C(NK+N^2), and their s-support has length O(1/N).
  Their L2 norm is at most C K^(7/6).
* Normal derivatives of eta_1 are supported at fixed positive t and
  in shadow. Uniform convexity gives alpha.nu>=c ell throughout
  shadow: in normal angle this is sin v>=2min(v,pi-v)/pi, and
  arclength and angle are uniformly comparable. Thus (18), even after
  multiplication by exp(Phi), is at most
  C exp[-(cK-gamma N)ell]. Since chi_N is supported at ell>=1/N,
  these terms are exponentially small in K^(2/3), times a polynomial.

These four bounds prove

    ||exp(Phi)f_K||_2<=C K^(3/2).                        (21)

Equations (12),(17),(19),(21) and the H2 normal-trace estimate give

    ||exp(Phi)q||_(L2(boundary B))
        <=C ||exp(Phi)U_c||_(H2)
        <=C K^(13/6).

Divide by K and use (8) to replace ell_N by ell. This proves (S).
The proof uses only the original coefficient-one wave, the actual
source (14), and exact PDE correction. All constants above are uniform
in alpha: tangency cutoffs use the normal angle, the reference
contours form a finite fixed list, and the compact similarities have uniform metric
and derivative bounds. There is no hidden source-location constant.

## 4. Actual Airy input, with its precise use

The high-frequency input is used with the following exact source
conventions and scopes. ER06 is Fatih Ecevit--Fernando Reitich,
Analysis of Multiple Scattering Iterations for High-frequency Scattering
Problems I: The Two-dimensional Case, MPI-MiS Preprint137/2006,
Theorem2.1, (2.12)-(2.13). It explicitly keeps incidence alpha.
ER09 is the published article with the same authors/title, Numerische
Mathematik114 (2009),271-354, DOI10.1007/s00211-009-0249-z,
Theorem2.1, Corollary2.1 and Remark2.1. Its displayed theorem suppresses
alpha, and its printed remainder exponent differs from the preprint.
We keep that distinction. Both concern the actual total-field normal
current on a fixed positive-curvature convex obstacle, not an
arbitrarily chosen density. ER09(2.5) defines that current with the
material-to-fluid normal and (2.6) explains how to avoid any reliance
on invertibility of the uncombined boundary integral equation at
interior resonances. Only fixed-body incidence and frequency vary here.

In the normalization

    q_B(K,alpha,x)=K exp(iK alpha.x)V_B(K,alpha,x),

their expansion near both tangencies has the form

    V_B=sum_(p=0)^P sum_(q=0)^Q
          K^(-1/3-2p/3-q)b_pq(alpha,x)Psi^(p)(N Z(alpha,x))
          +R_PQ.                                       (22)

For every prescribed M>0, finite P,Q can be chosen with
|R_PQ|<=C_M K^(-M), uniformly on fixed tangency charts and the fixed
incidence set. The coefficients and Z are smooth there, Z has simple
zeros, and Z is positive in illumination and negative in shadow.
The global absolute envelope needed below follows from the global
extension of this expansion. The source is the actual total-field
normal derivative for the unit plane wave, not a freely chosen density.
More explicitly, ER06 gives the normalized exponent
-1-min(2P/3,Q+1/3)+|a|/3 for partial_x^a R_PQ.
ER09 Theorem2.1 gives the weaker normalized exponent
-1-min(2P/3,Q)+|a|/3 (and the additional -2n/3 for n frequency
derivatives). Use this weaker exponent here. For any prescribed M,
choose fixed P,Q with 1+min(2P/3,Q)>=M. The direction parameter and
constants are supplied by ER06's explicit parameterized formulation;
we only weaken its error to the published rate. No estimate of the
growth of constants in P,Q is used. Only a=0 is needed for the
logarithmic matching. Smooth incidence-dependent coefficients, simple
zeros and the stated direction-uniform remainder yield uniform
constants on the compact incidence set.

The accompanying Fock function bounds used here are stated and explained
in Victor Dominguez--Ivan G. Graham--Valery P. Smyshlyaev,
A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering, Numerische Mathematik106 (2007),471-510,
DOI10.1007/s00211-007-0071-4 (DGS07), Section5, Theorem5.1,
Remark 5.2, Corollary 5.3 and its proof, especially (5.3)-(5.15):

    Psi(u)=a_0 u+O(u^(-2)) as u->+infinity, a_0 nonzero,
    Psi^(p)(u)=O_p((1+|u|)^(2p)exp(-b|u|)) as u->-infinity,
    a_0 b_00 Z=2i alpha.nu on illumination.             (23)

Here b>0 can be chosen independent of any FIXED finite list of p,
by decreasing the first-root exponent in DGS (5.5). Formula (5.5)
retains the highly oscillatory cubic phase; only its modulus is used
on shadow in this proof. Its sign convention has alpha_1 equal to
exp(-2pi i/3) times the rightmost negative Ai zero, giving positive
Im alpha_1 and therefore decay for negative u.

For the low-order estimate, DGS07 Corollary5.3 and its proof give
the global normalized remainder exponent
-min{2(P+1)/3,Q+1}, with a further +n/3 for n boundary derivatives.
Choose P=1,Q=0: the remainder is O(K^(-1)).
The p=1 term is K^(-1)b_10 Psi', also O(K^(-1)).
On illumination, the p=0 term differs from a_0 b_00 Z by
O(N^(-1)(1+N ell_g)^(-2)); this follows from the positive-side
expansion in (23), smoothness on a bounded argument interval, and
the simple zeros of Z. The identity a_0 b_00 Z=2i alpha.nu is
DGS07(5.15)'s leading coefficient identity, obtained by matching its
illuminated expansion (5.13). Consequently, with
V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[K^(-1)
           +N^(-1)(1+N ell_g)^(-2)],                    (24)

where ell_g is distance to the nearer tangency on either side.
We use (24) in illumination, not as a weighted shadow estimate.

The exact transformation under similarities is

    q_(LsRB)(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (25)

Thus only frequency and incidence on the same two reference bodies
vary. The asymptotic constants required in (22)-(24) have precisely
the explicit incidence scope in ER; no variable-shape asymptotic
theorem or DGS Remark 6.6 interpretation is used.

## 5. Quantitative logarithmic matching in the full-current norm

Apply (S) directly to the rescaled actual bodies
Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
Y_+(theta)=s_KR_(phi_K)X_+(theta+phi_K), at frequency K and incidence d.
Write w_j(theta)=q_(A_j)(LY_j(theta))/k. Define ell on each shadow
as its arclength distance to the nearer tangency. In what follows it
is this RESCALED arclength, not physical arclength.

For a suitable lambda>0, uniformly on the fixed shadow tangency
charts, (22)-(23) imply that any one sufficiently high finite
truncation A_(K,M) in (22) satisfies

    |A_(K,M)(x)|<=C_M N^(-1)exp(-lambda N ell(x)),
    |V_K(x)-A_(K,M)(x)|<=C_M K^(-M).                    (26)

The harmless finite polynomial powers in (23) have been absorbed by
decreasing lambda. The finite list of coefficients is bounded. We
choose lambda once from the simple zeros of Z and the positive Fock
decay rate, then use finite truncations; no uniformity in truncation
order is asserted.

Fix

    0<T<=min(1,gamma/4,lambda/4).

Choose fixed D>0 and M>0 so that

    2(gamma-T)D>=8, M>TD+3, and set ell_0=D log K/N.     (27)

For large K this lies inside the fixed tangency charts. On shadow
define the explicitly truncated current

    w_app=exp(iK d.Y) A_(K,M) for ell<=ell_0,
    w_app=0 for ell>ell_0.                              (28)

No PDE boundary condition is asserted for this approximation; its
purpose is a weighted current comparison. The current w itself
remains the complete actual current everywhere.

The geometry supplied by fact_id 459d8bd60c5aab79 gives
max_glancing |d.Y|=O(E_K^2). On shadow, |d.Y-d.Y_glancing|<=ell
along the nearer path. For sigma<=TN and a=a_(sigma,z), |z|<=Z,
the transverse part of sigma a.Y is bounded by C_Z, the difference
between the d coefficient and one contributes at most C_Z/sigma,
and sigma E_K^2=o(1). Thus

    exp(2sigma a.Y)<=C_Z exp(2sigma ell).                (29)

Using (S) and (27), the actual complete tail satisfies

    integral_(shadow,ell>ell_0) exp(2sigma a.Y)|w|^2 ds
       <=C_Z K^(7/3-2(gamma-T)D)
       <=C_Z K^(-17/3).                                (30)

On ell<=ell_0, (26),(29) bound the squared remainder integral by
C_Z K^(-2M+2TD). Since |a.nu|<=1, (27)-(30) give the promised
explicit weighted error

    integral_shadow exp(2sigma a.Y)|a.nu|
                    |w-w_app|^2 ds <=C_Z K^(-5),        (31)

uniformly for 2Z+1<=sigma<=TN, |z|<=Z. This is an actual full-current squared-error estimate. It is
not itself a linear pressure error of order K^(-5). For the positive
measure dmu=exp(2sigma a.Y)|a.nu|ds and r=w-w_app,
Cauchy--Schwarz gives, for either square encoding,

    integral ||w|^2-|w_app|^2| dmu,
    integral |w^2-w_app^2| dmu
       <= ||r||_(L2(dmu)) [2||w_app||_(L2(dmu))+||r||_(L2(dmu))].

Below we use an even simpler absolute bound on the complete shadow
current, which retains these factors and does not require linear
transfer of the K^(-5) exponent.

Moreover |a.nu|<=C_Z(ell+sigma^(-1)) near either tangency. Equations
(26),(29) and T<=lambda/4 therefore give

    integral_shadow exp(2sigma a.Y)|a.nu| |w|^2 ds
        <=C_Z[N^(-4)+N^(-3)/sigma]+C_Z K^(-5).           (32)

Indeed the two integrals of ell exp(-cNell) and exp(-cNell)/sigma
are O(N^(-2)) and O((N sigma)^(-1)), respectively, before the
N^(-2) current factor. The residual is controlled using
|w|^2<=2|w_app|^2+2|w-w_app|^2.

For the real rank-one matrix Q(w)Q(w)^T, trace is |w|^2 and
chi:=M_11-M_22+2iM_12 is w^2. Absolute values of BOTH are bounded by
|w|^2. Thus (30)-(32) bound the signed shadow contributions without
discarding their signs or any phase. Two-path competition elsewhere
on shadow is included in w in (30). We do not conclude that its chi
averages to zero; we prove its complete weighted contribution is small
in this restricted range. This distinction is necessary because the
two-path product in chi can be nonoscillatory.

## 6. Illuminated pressure error, with both encodings retained

Set Pi_j=P_(A_j)/(k^2L), with tau=sigma/L. On each rescaled wall
write w=exp(iK d.Y)V and V_0=2i min(d.nu,0). In either illuminated
endpoint chart use v>=0 for inward angular distance from tangency.
The accepted geometry, positive curvature, and bounded transverse
weight give

    exp(2sigma a.Y)<=C_Z exp(-c sigma v),
    |a.nu|<=C_Z(v+sigma^(-1)), |V_0|<=C v.               (33)

The compact illuminated remainder is exponentially suppressed in sigma.
Arclength and angular distance are uniformly comparable. By (24),

    ||V|^2-|V_0|^2|, |V^2-V_0^2|
      <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
             +K^(-2)+N^(-2)(1+Nv)^(-4)].                (34)

Multiplication by (33) and integration give, for 1<=sigma<=N,

    E_ill<=C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                         +N^(-4)+K^(-2)sigma^(-2)].     (35)

For clarity, the potentially largest term comes from

    N^(-1)integral_0^infinity
       exp(-c sigma v)(v+sigma^(-1))v(1+Nv)^(-2)dv.

Putting u=Nv, its v^2 piece is O((K sigma)^(-1)); its
v/sigma piece is O(log(2+N/sigma)/(K sigma)), by splitting u at
1 and N/sigma. The square term has integrable u(1+u)^(-4) and
(1+u)^(-4), yielding O(N^(-4)+(K sigma)^(-1)). The remaining
constant cross term and square term are O(K^(-1)sigma^(-3)) and
O(K^(-2)sigma^(-2)); these are covered by (35).

Define the geometric illuminated scalar

    J_j=integral_(-pi/2)^(pi/2)
       exp(2sigma a.Y_j)(a.n)cos(theta)^2 rho_(K,j)dtheta.

Combining (32),(35), with t=sigma/N, controls both the actual
trace error relative to 4J_j and the actual chi error relative to
the geometrical complex-square integral:

    sigma^4 E_source
       <=C_Z[t^3 log(2+1/t)+t^4]+o_K(1).                (36)

The o_K(1) is uniform for S<=sigma<=TN and any fixed S>=2Z+1.
The shadow term sigma^3/K=t^3 is absorbed by the logarithm in (36).
The K^(-5) term in (32) and K^(-2)sigma^2 in (35) tend uniformly
to zero after the stated scaling. No differentiation of an actual
remainder was needed.

## 7. Complete signed geometric margin and the remaining chi

The following signed endpoint calculation is proved here. No W10 result is a predecessor.
The accepted glancing jets imply, at theta_top=pi/2 and theta_bottom=-pi/2,

    d.Y_j(theta_top/bottom)=O(E_K^2),
    e.Y_j(theta_top)=r_j+O(E_K),
    e.Y_j(theta_bottom)=-r_j+O(E_K),
    rho_(K,j)(theta_top/bottom)=r_j+O(E_K),              (37)

with uniform finite derivative bounds. For sigma<=TN,
sigma E_K^2=o(1). At the top set theta=pi/2-u/sigma. Then

    sigma d.Y=-r_j u+o(1), e.Y=r_j+o(1),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho_(K,j)=r_j+o(1).

The upper contribution to sigma^4 J_j tends to

    exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].

At the lower endpoint z is replaced by -z. Thus define

    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).         (38)

Here is also a two-parameter bound for the endpoint limit.
Let v be inward angle and v=u/sigma. Taylor's theorem with the
uniform geometric jets in (37) gives, for 0<=u<=v_0 sigma,

    sigma d.Y = -r_j u
      +O(sigma E_K^2+E_K u+u^2/sigma),
    e.Y = +/- r_j+O(E_K+u/sigma),
    sigma(a.n)=+/- z-u+O_Z(u^2/sigma+u/sigma^2),
    sigma^2 cos(theta)^2=u^2+O(u^4/sigma^2),
    rho_(K,j)=r_j+O(E_K+u/sigma).

The constants depend only on the fixed chart and Z.
The coefficient sqrt(1-z^2/sigma^2) of d differs from one by
O_Z(sigma^(-2)). Use the negative linear bound (33) for both
interpolated endpoint exponents, reducing v_0 if necessary.
Integration against (1+u)^m exp(-cu), plus the exponentially small
complement of the fixed endpoint charts, bounds the geometric error
by C_Z[sigma^(-1)+E_K+sigma E_K^2]
+C_Z sigma^4 exp(-c sigma). Since sigma<=TN,
E_K+sigma E_K^2 tends to zero uniformly. Thus a decreasing bound
omega_Z(S) tending to zero can be chosen so that

    sup_(S<=sigma<=TN,|z|<=Z)|sigma^4 J_j-F_(r_j)(z)|
         <=omega_Z(S)+o_K(1).                           (39)

The leading chi integral is

    -4 integral_illumination exp(2sigma a.Y)(a.n)
            cos(theta)^2 rho_(K,j) exp(2iK d.Y)dtheta.   (40)

After the same endpoint substitution, its scaled amplitude and its
u derivative have integrable bounds C_Z(1+u)^m exp(-cu). The phase
derivative has modulus at least cK/sigma in fixed endpoint charts,
because d.Y'=rho sin(theta); its second u derivative is O(K/sigma^2).
Integration by parts with a fixed angular cutoff bounds the scaled
endpoint integrals by C_Z sigma/K. The u=0 boundary term vanishes
because cos(theta)^2 does, and the other cutoff boundary term vanishes.
The middle illuminated arc has the absolute exponentially small bound.
Therefore the scaled (40) is at most omega_Z(S)+o_K(1) in (39)'s range.
This averaging is applied ONLY to the explicit illuminated GO current.

For a real symmetric 2 by 2 matrix, its eigenvalues are
(trace +/- |chi|)/2. Equations (36),(39),(40) consequently give

    ||sigma^4 Pi_j-2F_(r_j)(z)I_2||
      <=C_Z[t^3 log(2+1/t)+t^4]+omega_Z(S)+o_K(1).       (41)

This is a quantitative comparison, not a claim that the exact Airy
limit equals the GO limit at fixed positive t.

Differentiate (38), put w=rz, and use |sinh(2w)|<=cosh(2w):

    partial_r F_r(z)
      =r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
      >=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
      >=(11/16)r^(-4).

The last quadratic has minimum 11/16. Hence, for every real z,

    F_(1+epsilon)(z)-F_1(z)>=c_epsilon.                 (42)

## 8. Fixed positive t interval, quantitative overlap, and scope

Fix the constants gamma,lambda,T,D,M above and the resulting C_Z in
(41). The function

    b(t)=t^3 log(2+1/t)+t^4

is increasing for t>0 and tends to zero as t decreases to zero.
Choose a FIXED t_* with

    0<t_*<=T, 2C_Z b(t_*)<=c_epsilon/3.                 (43)

Choose S_*>=2Z+1 so that 2omega_Z(S_*)<=c_epsilon/3,
then K_* so the sum of the two uniform o_K(1) errors is at most
c_epsilon/3. Subtract (41) for the two walls and apply (42).
The limiting signed margin is at least 2c_epsilon I_2, and the
combined error is at most c_epsilon. This proves (T).

This includes a genuine nonzero fixed interval of Airy-scale parameters:
for every fixed 0<t<=t_*, sigma=tK^(1/3) eventually satisfies the
theorem. The threshold in (43) may be small and depends on Z and the
geometric gap. It is not a claimed optimal action threshold.

For every fixed 0<eta<1/3, the earlier power-loss upper endpoint obeys

    K^(1/3-eta)<=t_*K^(1/3) whenever K>=t_*^(-1/eta).

Thus the new band contains the old S<=sigma<=K^(1/3-eta) range after
the explicit threshold above and an increase of the fixed lower cutoff.
Their overlap is nonempty once K^(1/3-eta) exceeds that lower cutoff.
This is one and the same exact-balanced sequence; no roots, shapes or
physical k,d have been reselected as a function of eta or t.

The first remaining forward-cone range is t>t_*: even below T, (41)
need not keep an error smaller than the outer-minus-inner margin.
A signed Fock-profile comparison or a sharper actual argument is then
needed. Above the proved decay thresholds a remote shadow action can
compete with glancing, and both creeping paths and the nonoscillatory
cross term in chi must be retained. This proof makes no sign claim
there. The accepted all-direction tail from 51d952a7eaff5c6e still
begins at sigma>=A K, and general directions outside the stated forward
cone remain outside (T). Neither S_W nor the original single-wave
uniqueness problem is settled.

## intuition
An exact two-dimensional complex-normal collar estimate is attached to the complete actual outgoing source and a cut-off copy of the same coefficient-one plane wave. It gives a polynomial-loss exponential current norm at glancing. Fixed-order Airy matching on a logarithmic strip and the actual weighted tail control both signed pressure encodings, allowing the geometric two-endpoint margin to survive for one small fixed positive sigma/K^(1/3).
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
Fix the dimension and an analytic uniformly elliptic second-order operator
L on a coordinate half-box. Impose homogeneous Dirichlet trace on its flat
face; this is a complementing elliptic boundary condition. On a smaller
box around an interior point of that face, every smooth solution of
Lv=0 with that trace extends real-analytically through the face. The
extension radius and its supremum bound depend only
on the fixed coordinate boxes, ellipticity constants, and analytic
coefficient bounds, not on the solution. Specializing to the Laplacian
and zero Dirichlet trace on a fixed analytic hypersurface patch gives:
a harmonic function v on a one-sided real collar, smooth to the patch and
zero there, extends harmonically through a smaller fixed patch/collar, and

    ||v_extended||_(L-infinity, smaller collar)
       <= C ||v||_(L-infinity, original one-sided collar).        (7)

Here the norm on the right is taken over a larger fixed one-sided
neighborhood of the patch on the left. The estimate is local: no boundary
condition is required on the artificial remaining collar boundary. The
extended analytic function is harmonic because its Laplacian is analytic
and zero on the original open side. Subsequent interior harmonic
derivative estimates give a holomorphic extension to a still smaller
fixed complex neighborhood, also controlling any one fixed derivative.

We use the parameter-free analytic boundary regularity step as explicitly
implemented in Lin--Zhu, *Upper bounds of nodal sets for eigenfunctions of
eigenvalue problems*, arXiv:2005.04079v3, proof of Proposition 1,
(2.3)--(2.7), pp.5--6, particularly the local estimate (2.6), and Remark 1
on p.7. That proof
flattens the analytic boundary, applies analytic elliptic boundary
regularity to the parameter-free equation, and obtains a fixed extension
radius and a norm bound. Here the operator is the Laplacian and the
boundary operator is its homogeneous Dirichlet trace, rather than the
fourth-order operator used in their application. Remark 1 expressly
includes Laplace Dirichlet problems in this continuation mechanism. The
adaptation needed here is local and can be checked in coordinates, as
follows; it does not identify an exterior scattering solution with a
bounded-domain eigenfunction.

Let s be arclength on an analytic planar curve X(s), with outward normal
nu(s), positive curvature kappa(s), and nu'(s)=kappa(s)X'(s). In the
three-dimensional cylindrical chart

    (s,r,t) -> (X(s)+r nu(s),t),

put J(s,r)=1+r kappa(s). Choose the chart so that 1/2<J<3/2. The
three-dimensional Euclidean Laplacian becomes exactly

    L=partial_r^2 + (kappa/J) partial_r + J^(-2) partial_s^2
         -(r kappa'/J^3) partial_s + partial_t^2.

Its coefficients are analytic on a fixed neighborhood of r=0 and its
principal matrix is diag(1,J^(-2),1). It is uniformly elliptic. These
coefficients and their analytic radii are independent of the frequency
and of the function. The boundary operator is trace at r=0. Freezing
at r=0 and Fourier transforming the two tangential variables (s,t), a
decaying solution at a nonzero tangential covector xi has the form
c exp(-|xi|r). Its trace is c, so zero trace forces c=0. This is the
Dirichlet complementing condition. Thus the local analytic estimate
underlying Lin--Zhu (2.6) applies in real dimension THREE to this
second-order operator with precisely one boundary condition. Artificial
chart edges lie outside the smaller box. A fixed finite collection of
these charts gives constants depending only on the fixed analytic curve.

This uses the local analytic estimate as stated and implemented in the
inspected Lin--Zhu proof. Its global eigenfunction Proposition 1 is not
applied as a theorem about scattering. No independent assertion is
inferred from the unread Morrey--Nirenberg article cited by Lin--Zhu.

For comparison, Toth--Zelditch, arXiv:0710.0101v4, Section 6, Lemma 14
and Section 7, gives an exponential complex-growth estimate for analytic
boundary Cauchy data of interior eigenfunctions. Its closed-domain
eigenfunction statement is NOT applied to exterior scattering here.
The local lifting argument below supplies the appropriate exterior
version. This comparison source is not an extra premise.

### 2. Polynomial physical bounds and a global lower bound for every phase

First work with one fixed B_j, denoted B, and K large. Bounds are uniform
in alpha. Equations (5)--(6) imply

    |w|<=C,
    w(x)=2i(alpha.nu_B(x)) exp(iK alpha.x)+O_eta(K^(-1))
           on alpha.nu_B(x)<=-eta.                              (8)

For a real unit vector b=(b_1,b_2), let

    f_(K,alpha,b)(x)=b_1 Re w(x)+b_2 Im w(x).

We claim, with constants independent of K,alpha,b,

    integral_boundary(B) f_(K,alpha,b)^2 ds >= c_0>0.             (9)

Parametrize the boundary by its normal angle theta. Its radius of
curvature rho(theta)>0 is smooth; ds=rho(theta)dtheta. If alpha has angle
phi, choose a fixed small interval about theta=phi+2pi/3 and a smooth
cutoff 0<=chi_phi<=1 supported there. Its translated profile does not
depend on phi. Choose its width so that alpha.nu<=-1/4 and
|alpha.t|>=1/2 throughout the interval, where t is the unit tangent.
Also choose chi_phi equal to one on a smaller interval of fixed positive
width. There is psi with b_1=cos(psi), b_2=sin(psi). The leading term of
f from (8) is

    -2(alpha.nu) sin(K alpha.x-psi).

Its square equals

    2(alpha.nu)^2 [1-cos(2K alpha.x-2psi)].

The integral of the first term against chi_phi ds is uniformly bounded
below, because rho has a positive minimum. For the cosine term, integrate
by parts in arclength using |partial_s(alpha.x)|=|alpha.t|>=1/2.
The cutoff kills both endpoint terms. The amplitude, its first derivative,
the reciprocal phase derivative, and its derivative are uniformly bounded
in phi. The oscillatory integral is therefore O(K^(-1)), uniformly also
in psi. The O(K^(-1)) error in (8) changes the squared integral by
O(K^(-1)). This proves (9) after increasing K_0. In particular,

    sup_boundary(B) |f_(K,alpha,b)| >= c_1>0.                    (10)

To control the field in a real collar, use the actual exterior Green
representation, with Phi_K(x)=(i/4)H_0^(1)(K|x|):

    u(x)=exp(iK alpha.x)-integral_boundary(B) Phi_K(x-y) q(y)ds_y,
    q=partial_nu u.                                            (11)

The sign in (11) corresponds to the material-to-fluid normal. It is also
obtained by applying Green's identity to the outgoing scattered field and
using the entire incident wave to combine its two boundary terms.
For K>=1, in a fixed bounded real region,

    |Phi_K(x-y)|<=C(1+|log|x-y||) when |x-y|<=1,
    |Phi_K(x-y)|<=C when |x-y|>=1.

Indeed the small-argument Hankel bound is logarithmic and the
large-argument bound is O((K|x-y|)^(-1/2)). The logarithmic majorant is
uniformly integrable over the fixed smooth curve as x approaches it:
in a tubular chart distance dominates a constant times tangential
distance, and integral_0^epsilon |log s|ds is finite. Away from this
chart the kernel is uniformly bounded. Since |q|<=CK by (5), (11) gives

    ||u/K||_(L-infinity, fixed exterior collar)<=C.              (12)

Every real phase of u/K obeys the same estimate. This is an estimate for
the complete independently solved exterior field, not for frozen wall
data.

### 3. A fixed analytic strip for the normalized actual source

Let

    v(x)=b_1 Re(u(x)/K)+b_2 Im(u(x)/K),
    H(x,t)=exp(K t) v(x).

In the three real variables (x_1,x_2,t),

    (Delta_x+partial_t^2)H=0,
    H=0 on boundary(B) times a fixed t-interval.                 (13)

On the fixed exterior collar times |t|<t_0, (12) gives

    |H|<=C exp(K t_0).                                         (14)

The surface boundary(B) times the t-interval is analytic. Apply (7) on
a finite cover near t=0. Its local coefficients and Dirichlet condition
are independent of K,alpha,b. This extends H harmonically to fixed real
balls through the wall, bounded there by C exp(CK).

For completeness, the next complexification step needs no boundary
theorem. On any smaller ball, the Poisson formula for a harmonic function
gives derivative bounds of the form

    |D^beta H|<=C_2^(|beta|+1) |beta|! exp(C_3 K).

Taylor series therefore extend H holomorphically to fixed smaller complex
balls, with norm at most C_4 exp(C_3 K). The same conclusion holds for its
first derivatives after reducing the ball radius once more.

Let X(theta) be the real-analytic 2pi-periodic parametrization of
boundary(B) by normal angle, and nu(theta)=(cos theta,sin theta).
Positive curvature makes the normal-angle inverse analytic, so X and nu
extend holomorphically to a strip of fixed positive width. Compose the
complex extensions just obtained at t=0 with X(theta), and form
nu(theta).grad_x H(X(theta),0). On the real axis this is precisely f.
The local holomorphic expressions agree on overlaps by their equality
on real intervals. A finite cover, followed by a fixed shrinking of the
strip, gives constants eta,C_5,C_6>0 such that f extends to a
2pi-periodic holomorphic function on |Im theta|<eta and

    sup_(|Im theta|<eta) |f(theta)| <= M_K:=C_5 exp(C_6 K).        (15)

Enlarge C_5 so that M_K>=1. This bound is uniform in the REAL phase b,
including phases that vary with K. This is the step missing from an
argument based only on a shadow amplitude upper bound.

### 4. Quantitative propagation from the complete wall to any fixed arc

We give the scalar holomorphic argument explicitly. Let f be any
2pi-periodic holomorphic function satisfying (15) and (10). Fix a short
real interval I of length 2ell, where 0<ell<pi/8, on the periodic real
axis. Its center is
arbitrary. Take a wider interval J with the same center and length 4ell.
We will later put J inside a support cap.

On the finite cylinder |Im theta|<eta/2 with the closed slit I removed,
let omega be harmonic measure of the slit: omega=1 on its two sides and
omega=0 on the two horizontal boundary circles. The slit endpoints are
regular boundary points, as may be checked using a square-root local
barrier. The strong maximum principle gives omega>0 in the domain, and
omega tends to one at the slit endpoints. Consequently

    omega(theta)>=omega_0>0

on the entire real axis outside I. The constant depends only on eta and
ell, and is independent of the center of I, since translations of the
cylinder preserve this boundary problem.

Put m_I=max_I |f|. It cannot be zero: the identity theorem and (10)
would otherwise contradict one another. Apply the maximum principle to
the subharmonic function log|f|, using its boundary bounds log m_I on
the slit and log M_K on the horizontal circles. Zeros of f are harmless,
or one can first truncate the logarithm from below. At a real point
outside I,

    |f(theta)| <= m_I^(omega(theta)) M_K^(1-omega(theta))
               <= m_I^omega_0 M_K^(1-omega_0).                  (16)

If a point realizing (10) belongs to I, m_I>=c_1 already. Otherwise (16)
gives, after reducing c_1 to at most one,

    m_I>=c_2 M_K^(-(1-omega_0)/omega_0).                         (17)

Cauchy's estimate from the original strip gives |f'|<=C_eta M_K on the
real axis. Let theta_* be a point of I where |f|=m_I. Inside J there is
an interval of length at least c_3 m_I/M_K adjacent to theta_* on which
|f|>=m_I/2. To see this, take its radius to be the smaller of ell and
m_I/(2C_eta M_K); since m_I/M_K<=1 this radius is at least a fixed
positive multiple of m_I/M_K. Thus

    integral_J |f(theta)|^2 dtheta
      >= c_4 m_I^3/M_K
      >= c_5 M_K^(-(3/omega_0-2))
      >= c_6 exp(-C_7 K).                                     (18)

On the real axis f is real, so |f|^2 is its real-phase square.

For a fixed r>0, every cap Gamma_B(a,r) contains such a J of uniform
normal-angle length. In fact X'(theta)=rho(theta)t(theta), with
t(theta)=(-sin(theta),cos(theta)). If a=nu(theta_a), integration gives,
for 0<=phi<=pi,

    h_B(a)-a.X(theta_a+phi)
       =integral_0^phi rho(theta_a+t) sin(t)dt
       <=rho_max(1-cos(phi))<=rho_max phi^2/2,

where rho_max=max_theta rho(theta). For -pi<=phi<=0, changing variable
to -t gives the same upper bound. Choose

    0<ell<=min(pi/16,sqrt(r/(2rho_max))).

Then J={theta:|theta-theta_a|<=2ell} lies in the cap. The positive
minimum of rho converts (18) into

    integral_Gamma_B(a,r) (b.W)^2 ds >= c exp(-CK)

for every unit b, uniformly in a and alpha. This proves (1) for each
fixed reference body. Estimate (2) follows immediately from (5).

### 5. Exact transformations and uniformity over calC

If B=s R B_j+z, put alpha'=R^(-1)alpha and K'=Ks. Direct substitution
in the outgoing boundary problem gives

    u_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) u_(B_j,K',alpha')(y),
    w_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) w_(B_j,K',alpha')(y).                    (19)

The material-to-fluid normal transforms by R and arclength by s.
Multiplication by exp(iK alpha.z) is an orthogonal rotation of the
two real phase coordinates, preserving all eigenvalue bounds. A cap of
depth r on B corresponds to a cap of depth r/s on B_j, which contains
one of depth r/s_1. Also K'=Ks is between s_0K and s_1K. Applying the
fixed-body result with depth r/s_1 and using finiteness of the list
proves (1)--(2) uniformly throughout calC. More explicitly, if its
constants for B_j are c_j,C_j,M_j,K_(0,j), take

    c=s_0 min_j c_j,  C=s_1 max_j C_j,
    M=s_1 max_j M_j,  K_0=max(1,(max_j K_(0,j))/s_0).

No arbitrary variation of analytic
norms or unproved uniformity over an infinite-dimensional shape class is
being used.

### 6. Complete comparison estimate in the physical variables

Let rho_min=rho_*>0 be the lower bound in the statement for curvature
radii of members of calC. For a support normal a, use the principal normal-angle difference
phi in [-pi,pi]. The supporting height deficit satisfies

    h_B(a)-a.X(theta_a+phi)
       >=rho_min(1-cos phi).                                  (20)

For phi>=0 this follows by integrating rho(theta_a+t) sin t from 0 to
phi; for phi<=0 use the integral in the opposite direction. In
particular a.nu<=1/2 implies a height deficit of at least rho_min/2.

Choose r=r_delta=min(delta/4,rho_min/16), as in the statement.

Then every outer point in Gamma_(B_+)(a,r) has a.nu>1/2, every outer
point with a.nu<=0 has height at most h_(B_+)(a)-4r, and every inner
point has height at most h_(B_+)(a)-4r by (3). We do not compare the
two sources pointwise.

Set K=kL, sigma=L tau, h=h_(B_+)(a), and use W_+,W_- for the two
normalized sources at frequency K and incidence d. Exact physical
scaling yields

    [P_Omega_L(tau,a)-P_D_L(tau,a)]/(k^2 L)
      = integral_boundary(B_+) exp(2sigma a.x)(a.nu_+)W_+W_+^T ds
        -integral_boundary(B_-) exp(2sigma a.x)(a.nu_-)W_-W_-^T ds.

Keep the outer cap, discard the other nonnegative outer terms, bound
the negative outer terms using (20), and bound the subtracted inner
integral in absolute quadratic-form value. By (1)--(2), for each unit b,

    b^T [P_Omega_L-P_D_L] b/(k^2 L)
       >=(c/2) exp(2sigma(h-r)-CK)
                    -2M exp(2sigma(h-4r)).                    (21)

Every actual phase and every negative boundary contribution has been
retained in this estimate. In particular no outer trace mismatch has
been set to zero, and no incident or scattered part of q has been deleted.

For the fixed r just chosen, set K_1=max(K_0,1) and choose

    A=[C+1+max(0,log(8M/c))]/(6r).

For sigma>=AK, one has 6r sigma-CK>=log(8M/c), so (21) gives the
strict bound

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L exp(2L tau(h-r)-CkL) I_2>0.                 (22)

The condition sigma>=AK is exactly tau>=Ak. This proves (4).

## intuition
A real phase of the normalized actual total field has uniformly positive boundary mass on an illuminated arc. Its harmonic lift across the analytic wall gives a fixed holomorphic strip with exp(CK) growth. Two-constants propagation gives exp(-CK) mass on every fixed support cap, uniformly over the real phase. The support gap then dominates both full negative outer contributions and the entire inner source for sigma=L tau>=A K.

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
/bin/bash -lc "sed -n '1,190p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and

exec
/bin/bash -lc "sed -n '1,170p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
Fix the dimension and an analytic uniformly elliptic second-order operator
L on a coordinate half-box. Impose homogeneous Dirichlet trace on its flat
face; this is a complementing elliptic boundary condition. On a smaller
box around an interior point of that face, every smooth solution of
Lv=0 with that trace extends real-analytically through the face. The
extension radius and its supremum bound depend only
on the fixed coordinate boxes, ellipticity constants, and analytic
coefficient bounds, not on the solution. Specializing to the Laplacian
and zero Dirichlet trace on a fixed analytic hypersurface patch gives:
a harmonic function v on a one-sided real collar, smooth to the patch and
zero there, extends harmonically through a smaller fixed patch/collar, and

    ||v_extended||_(L-infinity, smaller collar)
       <= C ||v||_(L-infinity, original one-sided collar).        (7)

Here the norm on the right is taken over a larger fixed one-sided
neighborhood of the patch on the left. The estimate is local: no boundary
condition is required on the artificial remaining collar boundary. The
extended analytic function is harmonic because its Laplacian is analytic
and zero on the original open side. Subsequent interior harmonic

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 
web search: Ecevit Reitich 2009 Theorem 2.1 Corollary 2.1 eta slow strictly convex Airy expansion min remainder ...
web search: site:dlmf.nist.gov 9.2 9.5 9.7 9.9 Airy Ai zeros asymptotic integral representation ...
codex
The two cited predecessor facts cover the actual-current bound and complex-normal layer used here. I’m checking the Airy normalization and the published wall-expansion conventions, since the coefficient identities depend on their signs and constants.
web search: 
web search: "Ecevit" "Reitich" "2009" pdf ...
web search: 
web search: https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.pdf
web search: 
web search: "s00211-009-0249-z" pdf ...
web search: 
exec
/bin/bash -lc "curl -L --fail --silent 'https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137' | rg -n 'pdf|Download full' " in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
web search: "DoGrSm06.pdf" ...
 succeeded in 2579ms:
2735:                                href="https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"
2740:                                    Download full preprint

web search: 
exec
/bin/bash -lc "curl -L --fail --silent 'https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf' | pdftotext -layout -f 2 -l 7 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1910ms:
  ANALYSIS OF MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY
        SCATTERING PROBLEMS. I: THE TWO-DIMENSIONAL CASE

                                      FATIH ECEVIT AND FERNANDO REITICH


        Abstract. We present an analysis of a recently proposed integral-equation method for the solution of
        high-frequency electromagnetic and acoustic scattering problems that delivers error-controllable solutions in
        frequency-independent computational times. Within single scattering configurations the method is based on
        the use of an appropriate ansatz for the unknown surface densities and on suitable extensions of the method
        of stationary phase. The extension to multiple-scattering configurations, in turn, is attained through consid-
        eration of an iterative (Neumann) series that successively accounts for further geometrical wave reflections.
        As we show, for a collection of two-dimensional (cylindrical) convex obstacles, this series can be rearranged
        into a sum of periodic orbits (of increasing period), each corresponding to contributions arising from waves
        that reflect off a fixed subset of scatterers when these are transversed sequentially in a periodic manner.
        Here, we analyze the properties of these periodic orbits in the high-frequency regime, by deriving precise
        asymptotic expansions for the “currents” (i.e. the normal derivative of the fields) that they induce on the
        surface of the obstacles. As we demonstrate these expansions can be used to provide accurate estimates of
        the rate at which their magnitude decreases with increasing number of reflections, which defines the over-
        all rate of convergence of the multiple-scattering series. Moreover, we show that the detailed asymptotic
        knowledge of these currents can be used to accelerate this convergence and, thus, to reduce the number of
        iterations necessary to attain a prescribed accuracy.




                                                   1. Introduction
   The problem of simulating the behavior of wave-like processes has provided a particularly sustained,
demanding and motivating challenge for the development of efficient and accurate numerical methods since
the advent of computers. The classical issues present in most other applications, such as those related to
the environmental and/or geometrical intricacies of the media in which quantities of interest are defined, are
augmented in the context of wave propagation by the intrinsic complexities (i.e. oscillations) of the quantities
themselves. In the realm of acoustic or electromagnetic waves, which concerns the present paper, very efficient
methodologies have been devised, particularly in the last twenty years, to simulate their propagation in rather
complicated settings. These techniques can be based, for instance, on finite elements (see e.g. [17, 16, 28]
and the references therein), finite differences [25, 29] or boundary integral equations [8, 3, 10, 4], and they
can, today, effectively address these problems, with a high degree of accuracy, in domains that can span
tens or perhaps even a few hundred wavelengths. The very nature of these classical approaches, however,
limits their applicability at higher frequencies since the numerical resolution of field oscillations translates
in a commensurately higher number of degrees of freedom and this, in turn, can easily lead to impractical
computational times. Recently, a new approach that bypasses these limitations was proposed in [6] to deal
with single-scattering configurations, which was shown to deliver error-controllable solutions with a number
of operations that is frequency independent. The method was extended in [7] to iteratively include multiple
scattering effects and, again, each iteration (corresponding to a geometrical reflection in the limit of infinite
frequency) was shown to be attainable to within any prescribed accuracy with a computational cost that
does not increase with increasing frequency. Although every numerical experiment in [7] suggests that the
iterative procedure does converge spectrally (with varying rates), this issue was not explicitly addressed
and, perhaps more importantly, the dependence of the rate of convergence on the specific configuration
remains unknown. Here, we take on this very question as we develop a framework for the analysis of the
multiple-scattering iterations in the context of a set of smooth (convex) interacting scatterers.

  1991 Mathematics Subject Classification. Primary 65N38; Secondary 45M05, 65B99.
  Key words and phrases. Multiple scattering, high-frequency, integral equations, asymptotic expansions.
                                                              1
2                                          F. ECEVIT AND F. REITICH


    As we mentioned, our work is based on the recent developments of [6] which rely on a combination of a few
ideas to efficiently resolve the integral equation formulation of the scattering problem. First, as in previous
attempts (see e.g. [21, 20, 2, 13, 26]), the method resorts to high-frequency asymptotics (geometrical optics)
to pre-determine the phase of the unknown field variables, which reduces the problem to one of evaluating
slowly varying modulations. In contrast with prior work, however, the scheme rigorously accounts for the
sharp transitions that may be present in these slow envelopes (e.g. across shadow boundaries) and it further
uses novel quadrature formulas that result in frequency independent evaluations. More precisely, a second
element in the procedure consists of the use of appropriately refined grids to capture boundary layers, with
increasing densities in their vicinity but with a fixed, frequncy-independent overall number of nodes. The
integration scheme, finally, is based on the realization that the extraction of the phase from the unknown
fields has the additional implication of allowing for a complete determination of the phase of the integrands.
Indeed, as shown in [6], this characteristic enables the design of a method of “localized integration” around
critical points (i.e. singular and stationary points) which provides a mechanism for the evauation of the
integrals to any desired accuracy using a number of quadrature points that remians constant for arbitrarily
high wavenumbers k. Within single-scattering configurations (i.e. those wherein reflected rays do not return
to the scatterer) the results in [6] show that these prescriptions lead to a most efficient scattering     solver.
An actual proof that provides a rigorous upper bound for the operation count (of O k 1/9 ) to maintain
                                                                                                  
a prescribed accuracy with increasing frequency in the case of circular/spherical boundaries was recently
established in [14] for a p-version of a boundary element implementation of this approach. Also, the design
and implementation of a related methodology (also based on an appropriate “ansatz” and on suitably refined
discretizations) that is applicable to the treatment of convex polygons has been presented in [9]; in this
case, the main theoretical result guarantees that, within the framework proposed therein, the error in best
approximation of the surface current grows at most logarithmically in k.
    Work on the rigorous incorporation of multiple-scattering effects, on the other hand, reduces to that in [7].
A basic observation that is exploited in this work concerns a relation between an iterative solution procedure
for the integral equation and successive geometrical wave reflections in the limit of infinite frequency. More
precisely, the m-th term in the Neumann series solution of a suitable re-formulation of the integral equation
(cf. Sect. 2.3 below) can be shown to correspond to the contributions to the overall solution that arise from
waves that have, in the infinite-frequency limit, reflected precisely m times. As demonstrated in [7], the
relevance of this interpretation lies in the fact that it allows for the reduction of the full problem to the
iterated solution of single-scattering problems, to which the methods described above can be readily applied.
These guarantee that each successive reflection can be accounted for to any desired accuracy in times that do
not increase with increasing wavenumber, but they do not elucidate the relative size of these contributions
or their dependence on the geometrical configuration. Here we shed some light on precisely these issues. To
this end, we begin by showing that the aforementioned series can be rearranged into a sum of periodic orbits
(of increasing period), each corresponding to contributions arising from waves that reflect off a fixed subset
of scatterers when these are transversed sequentially in a periodic manner. Thus, these orbits constitute a
fundamental building block for the multiple-scattering effects, and we proceed to analyze their properties in
the high-frequency regime. Our approach is based on a derivation of precise asymptotic expansions for the
“currents” (i.e. the normal derivative of the total fields) that they induce on the surface of the obstacles.
As we demonstrate these expansions can be used to provide accurate estimates of the rate at which their
magnitude decreases with increasing number of reflections, which impacts the overall rate of convergence of
the multiple-scattering series. Moreover, we show that the detailed asymptotic knowledge of these currents
can be used to accelerate this convergence and, thus, to reduce the number of iterations necessary to attain
a prescribed accuracy. Finally, our theoretical developments are complemented by a variety of numerical
results that confirm the accuracy of the high-frequency expansions as well as the benefits of the proposed
acceleration strategies.
    The rest of the paper is organized as follows. In Sect. 2 we introduce the scattering problem and its integral
equation formulations (Sect. 2.1), and we review the basic ideas behind the methods of [6, 7] to resolve these in
the high-frequency regime (Sects. 2.2 and 2.3, respectively). Further, in Sect. 2.4, we derive a reformulation
of the multiple scattering series in the form of a sum of contributions arising from periodic orbits which
highlights the relevance of these paths. Periodic orbits are analyzed in Sects. 3 and 4, where we derive
asymptotic expansions for the currents induced on the surface of the obstacles and for the rate of decrease
                          MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                      3


of their amplitude as the number of reflections increases. The results of these analyses are exemplified in
Sect. 5. Sample evaluations of convergence rates and comparisons with the derived asymptotic formulas are
presented in Sect. 5.1. Finally, in Sect. 5.2 we introduce and illustrate a strategy to accelerate the evaluation
of the contribution of periodic orbits by incorporating the knowledge garnered from the considerations in
Sects. 3 and 4. These numerical results demonstrate the sharp characteristics of the analytical derivations,
and the practical consequences that they may have in evaluating high-frequency scattering returns.

                                                  2. Preliminaries
   In this section we collect some preliminary results that will provide the framework for the developments
that follow. We begin with a statement of the scattering problem and recall its integral equation formulation.
We then review some recently introduced methods for its solution at high frequencies that incorporate
multiple scattering effects; finally, we show that these effects can be fully accounted for through consideration
of periodic orbits.

2.1. The scattering problem and integral equations. We consider the problem of evaluating the scat-
tering of an incident (acoustic / electromagnetic) plane wave uinc (x) = eikα·x , |α| = 1, from a smooth
impenetrable obstacle K. Throughout this paper we concentrate on two-dimensional configurations for
which the relevant (frequency-domain) problem is modeled by the scalar Helmholtz equation
(2.1)                                 ∆u(x) + k 2 u(x) = 0,      x ∈ Ω = R2 \K,
where the scattered field u is required to satisfy the Sommerfeld radiation condition
                                                                   
                                                   x
(2.2)                               lim |x|1/2        , ∇u(x) − iku(x) = 0.
                                  |x|→∞           |x|
For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K (TE polarization in
electromagnetics)
(2.3)                                 u(x) = −uinc (x) = −eikα·x ,       x ∈ ∂K.
As will be clear from the derivations that follow, extensions to other boundary conditions are rather straight-
forward. The treatment of fully three-dimensional geometries and vector scattering models (e.g. Maxwell’s
equations) can be carried over with a similar strategy. For these latter cases, however, the actual derivations
are significantly more involved and the results display some distinct characteristics; their detailed discussion
is therefore left for future work.
    The problem (2.1)–(2.3) can be recast in the form of an integral equation in a variety of ways (see e.g. [11]).
For our purposes, a most convenient form is that derived from the Green identities
                                       Z                                   
                                              ∂u(y)                ∂Φ(x, y)
(2.4)                         −u(x) =               Φ(x, y) − u(y)            ds(y)
                                        ∂K    ∂ν(y)                 ∂ν(y)
and
                                            ∂uinc (y)
                                                                                   
                                                                         ∂Φ(x, y)
                                  Z
(2.5)                        0=                       Φ(x, y) − uinc (y)                ds(y)
                                   ∂K        ∂ν(y)                        ∂ν(y)
valid for all x ∈ Ω, where ν(y) denotes the vector normal to ∂K and exterior to K, and
                                                  i (1)
                                              Φ(x, y) =
                                                    H (k|x − y|)
                                                  4 0
is the outgoing Green function. Adding (2.4) and (2.5), and using (2.3), it follows that
                                          Z
(2.6)                            u(x) = −     Φ(x, y)η(y) ds(y), x ∈ Ω,
                                                  ∂K
where
                                                     ∂ u(y) + uinc (y)
                                                                      
(2.7)                                         η(y) =
                                                          ∂ν(y)
4                                            F. ECEVIT AND F. REITICH



          1
                                      1000                                      1000

          0
                                       500                                       500

         −1

                                         0                                         0
         −2

                                      −500                                     −500
         −3


                                     −1000                                     −1000
         −4
              −2   −1   0   1   2        0      1    2     3    4     5    6       0   1   2   3   4   5   6



                                        30
                                                                                1000
                                        25

                                        20                                       500

                                        15
                                                                                   0
                                        10

                                         5                                     −500


                                         0
                                                                               −1000
                                       −5
                                         0      1    2     3    4     5    6       0   1   2   3   4   5   6




         Figure 1. A single-scattering configuration: the incidence is a plane wave aligned with the
         x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution η
         to (2.8); bottom row: real and imaginary parts of η slow as defined in (2.9).

represents the total induced current in the electromagnetic case. Using (2.6), (2.7) and the jump relations
for the derivatives of single-layer potentials [11] we obtain the second-kind integral equation
                                        ∂G(x, y)                 ∂uinc (x)
                                    Z
(2.8)                       η(x) −                η(y) ds(y) = 2           , x ∈ ∂K
                                     ∂K ∂ν(x)                      ∂ν(x)
for the unknown current η, where we have set G = −2Φ. The solution of the integral equation (2.8) is not
unique when the wavenumber k is an internal resonance and thus, in practical implementations, a “combined
field” integral equation (CFIE) formulation is traditionally used [11]. However, the ideas that follow clearly
extend to the CFIE formulation and thus, for the sake of simplicity in presentation, we shall assume that
the wave number k is not an internal resonance and work with the integral equation (2.8).
2.2. High-frequency integral-equation method: single scattering [6]. As recognized in [6, 7], the
advantages of (2.8) over alternative formulations (e.g. such as those based on the “indirect approach” [11])
in the numerical simulation of high-frequency applications stem from the physical nature of the unknown
density η. Indeed, in the absence of multiple scattering, physical considerations suggest that the actual
current should oscillate in-sync with the incident radiation, which allows for the pre-determination of its
phase. More precisely, in this case, the current admits a factorization
(2.9)                                         η(x) = η slow (x) eikα·x ,
where η slow is “slowly oscillatory”, that is, its variations do not accentuate with increasing frequency and,
therefore, its numerical approximation demands a significantly reduced number of degrees of freedom (see
Figure 1). In fact, in case K is convex, a very precise form of (2.9) has been shown to hold [23], which
provides accurate descriptions for the behavior of the slow envelope in the illuminated and shadow regions
(2.10)                                ∂K IL = {x ∈ ∂K : α · ν(x) < 0}
(2.11)                                ∂K SR = {x ∈ ∂K : α · ν(x) > 0}
(see Figure 2), and for the transition between these through the shadow boundaries
                                     ∂K SB = {x ∈ ∂K : α · ν(x) = 0}.
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.

web search: https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf?pdf=button
exec
/bin/bash -lc "curl -L --fail --silent 'https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf' | pdftotext -layout -f 7 -l 12 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -L --fail --silent 'https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf' | pdftotext -layout -f 23 -l 28 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2199ms:
Syntax Warning: Invalid shared object hint table offset
A hybrid numerical-asymptotic boundary integral method                                  493


with
                                               Sk (s, t)
                      Wk (s, t) :=         (1)
                                                                   .
                                     (i/4)H0 (2k| sin((s − t)/2)|)

Here we have used a “singularity division” trick: the denominator in Wk (s, t) is the
(convolution kernel) which results from evaluating the numerator on the unit circle
γ (s) = (cos s, sin s). The singularity as s → t on the top and bottom of Wk are
the same, and the asymptotic behaviour as k → ∞, for s = t are also the same.
A little analysis shows that |Wk (s, t)| can be bounded independent of k ≥ 1, and
s, t ∈ [0, 2π ]2 . Hence
                             2      ⎡                                  ⎤2
       2π 2π                   2π 2π
                             
            Sk (s, t)v(t) dt  ≤ C ⎣ M0 (2k| sin((s − t)/2)|) |v(t)| dt ⎦ ds
                             
                             
       0   0                           0       0
                                       2π                            2
                                 ≤C            M0 (2k| sin(t/2)|) dt        v2 ,
                                           0

with C independent of k, where we have used the standard convolution estimate:
 f ∗ g ≤  f  L 1 (0,2π ) g. The required estimate for the second integral in (4.27) is
now a consequence of Lemma 4.13 with m = 0.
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
translations of his earlier papers written in Russian, in particular Chap. 7 (1948) and
Chap. 12 (1949).]
   The asymptotics in (5.5) are not given explicitly in [37] but may be deduced easily
by applying the theory of residues to the contour integral in (5.3)—see, e.g., [5, p.393],
[15, Lemma 8]. The function Z (s) can be found explicitly in the two-dimensional case,
see e.g., [15, (45.1)].
   The precise meaning of the asymptotic expansion in (5.2) can be made clear
using the symbol classes of Hörmander (see, e.g., [27, p. 236, Definition 7.8.1], [37,
p. 249]). In the context of our problem, a function p = p(s, k) (where s ∈ [0, 2π ] and
                                              µ
k ∈ (0, ∞)), is said to lie in the class Sρ,δ (for all (s, k) in some subdomain of
[0, 2π ] × (0, ∞)), if
              α n           
              D D p(s, k) ≤ Cα,n (1 + k)µ−ρα+δn , α, n ∈ N ∪ {0}.
                k s

Using this formalism, (5.2) can be written more explicitly as follows: Choose any
µ < 0. Then, for all L , M ∈ N∪{0} sufficiently large (depending on µ), the remainder

                                    L ,M
            R L ,M := V (s, k) −           k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),
                                    ,m=0

satisfies
                                   µ
                       R L ,M ∈ S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞)                        (5.6)

                                                                                        123
496                                                                                    V. Domínguez et al.

                                                                                                   µ
(i.e., ρ = 2/3, δ = 1/3 in this case). Note that although the symbol class S2/3,1/3
is explicit in [37, (1.17)], it remains implicit in much of the rest of [37]. The above
interpretation of (5.2) is equivalent to saying that (5.2) is a conventional asymptotic
expansion and remains so under term-by-term differentiation on both sides with respect
to both s and k. This standard use of the ∼ symbol is prevalent throughout the rigorous
asymptotics and microlocal analysis literature and it always has the same meaning.
    In view of our explicit definition, the functions b ,m , Ψ and Z are all necessarily
smooth (C ∞ ) functions of their arguments.
    It is also clear that the function Z can be extended (nonuniquely) to a C ∞ 2π -
periodic function which is positive-valued on (t1 , t2 ) and negative-valued on
(t2 − 2π, t1 ) and from now on we assume this extension has been made.
Corollary 5.3 With the same notation as Theorem 5.1, the functions b ,m can be
extended to 2π -periodic C ∞ functions such that, for all L , M ∈ N ∪ {0}, the decom-
position
                   ⎡                                                         ⎤
                        L ,M
       V (s, k) = ⎣             k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s))⎦ + R L ,M (s, k).            (5.7)
                        ,m=0

holds for all s ∈ [0, 2π ], with remainder term satisfying, for all n ∈ N ∪ {0},
                     n              
                     D R L ,M (s, k) ≤ C L ,M,n (1 + k)µ+n/3 , where
                       s
                                                 (                   )
                                                   2
                                    µ := − min       (L + 1), (M + 1) .                                (5.8)
                                                   3

and C L .M,n is independent of k.
Proof Our first step is to derive the result for s ∈ I∆ from Theorem 5.1. To do this,
simply choose any L , M ∈ N ∪ {0} and µ as in (5.8) and, for convenience, set

                   a ,m (s, k) = k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)).

Then, by Remark 5.2, there exist integers L  ≥ L and M  ≥ M such that R L  ,M  ∈
 µ
S2/3,1/3 and (by (5.7) written in two different ways),
                        ⎧                                   ⎫
                        ⎨      L       M       L   M     ⎬
      R L ,M (s, k) =                        +                  a ,m (s, k) + R L  ,M  (s, k).       (5.9)
                        ⎩                                   ⎭
                            =L+1 m=0             =0 m=M+1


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

 succeeded in 2457ms:
Syntax Warning: Invalid shared object hint table offset
Multiple scattering iterations for high-frequency scattering problems                277

                                              x
                         lim |x|1/2              , ∇u(x) − iku(x) = 0.             (2.2)
                        |x|→∞                |x|

For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K
(TE polarization in electromagnetics)

                           u(x) = −u inc (x) = −eikα·x , x ∈ ∂ K .                 (2.3)

As will be clear from the derivations that follow, extensions to other boundary
conditions are rather straightforward. The treatment of fully three-dimensional geom-
etries and vector scattering models (e.g. Maxwell’s equations) can be carried over
with a similar strategy. For these latter cases, however, the actual derivations are sig-
nificantly more involved and the results display some distinct characteristics; their
detailed discussion is therefore left for future work.
   The problem (2.1–2.3) can be recast in the form of an integral equation in a variety
of ways (see e.g. [12]). For our purposes, a most convenient form is that derived from
the Green identities, resulting in the equation

                              ∂G(x, y)                ∂u inc (x)
                η(x) −                 η(y) ds(y) = 2            , x ∈ ∂K          (2.4)
                               ∂ν(x)                   ∂ν(x)
                         ∂K


for the unknown density
                                                            
                                          ∂ u(y) + u inc (y)
                                   η(y) =                                          (2.5)
                                               ∂ν(y)

where ν(y) denotes the vector normal to ∂ K and exterior to K ,

                                                i (1)
                                  (x, y) =      H (k|x − y|)
                                                4 0

is the outgoing Green function and

                                              G = −2.

The solution of the integral equation (2.4) is not unique when the wavenumber k is an
internal resonance and thus, in practical implementations, a “combined field” integral
equation (CFIE) formulation
                                                            
                                         ∂G(x, y)
                       η(x) −                     + ikG(x, y) η(y) ds(y)
                                          ∂ν(x)
                                ∂K
                                                                
                                         ∂u inc (x)
                               =2                   + iku inc (x) , x ∈ ∂ K        (2.6)
                                          ∂ν(x)

                                                                              123
278                                                                                                             F. Ecevit, F. Reitich


                                      1000                                                      1000
 0
                                             500                                                 500




                           Re(η(x))




                                                                                  Im(η(x))
                                              0                                                    0
 −2
                                      −500                                                      −500

 −4                               −1000                                                         −1000
      −2     −1       0                            0       2        4     6                             0   2           4        6
                                                                θ                                                  θ

                                              30                                                 1000




                                                                                 Im(ηslow(x))
                              Re(ηslow(x))


                                                                                                  500
                                              15                                                   0

                                                                                                 −500
                                               0                                                −1000
                                                   0       2        4      6                            0   2           4        6
                                                                θ                                                   θ

Fig. 2 A single-scattering configuration: the incidence is a plane wave coming in from left and with wave-
number k = 400. Top row real and imaginary parts of the solution η(x) to (2.4) at x = (cos θ, sin θ ) plotted
against θ . Bottom row real and imaginary parts of ηslow as defined in (2.7)


is traditionally used [12]. For the sake of simplicity, the derivations that follow for
the asymptotic expansions of multiple scattering iterates (cf. Sect. 3) are based upon
(2.4), as these do not depend on its invertibility. Our numerical results, on the other
hand, rely upon an implementation of (2.6) to ensure the uniqueness of solutions.

2.2 High-frequency integral-equation method: single scattering [6]

As recognized in [6,7], the advantages of (2.4) over alternative formulations (e.g. such
as those based on the “indirect approach” [12]) in the numerical simulation of high-fre-
quency applications stem from the physical nature of the unknown density η (cf. 2.5).
Indeed, in the absence of multiple scattering, physical considerations suggest that the
actual current should oscillate in-sync with the incident radiation, which allows for
the pre-determination of its phase. More precisely, in this case, the current admits a
factorization

                                                       η(x) = ηslow (x) eikα·x                                                (2.7)

where ηslow is “slowly oscillatory” in the region of direct illumination (that is, its varia-
tions do not accentuate with increasing frequency therein) and, therefore, its numerical
approximation demands a significantly reduced number of degrees of freedom (see
Fig. 2). In fact, in case K is strictly convex, a very precise form of (2.7) has been
shown to hold [32], which provides accurate descriptions for the behavior of the slow
envelope in the illuminated and shadow regions

                                             ∂ K I L = {x ∈ ∂ K : α · ν(x) < 0}
                                             ∂ K S R = {x ∈ ∂ K : α · ν(x) > 0}

123
Multiple scattering iterations for high-frequency scattering problems                             279


Fig. 3 The regions outside a
convex object determined by an
incident field                                           Reflected                     Penumbra
                                                            Rays


                                           Incident                                 Deep
                                             Rays                                  Shadow



                                                         Reflected
                                                            Rays                       Penumbra




(see Fig. 3), and for the transition between these through the shadow boundaries

                              ∂ K S B = {x ∈ ∂ K : α · ν(x) = 0}.

To present this result, we need to introduce some relevant terminology from microlocal
analysis [24].

Definition 2.1 [Symbol classes of Hörmander] Let M be an open subset of R p , and
let be an open conic subset of M × Rq (i.e. (x, ξ ) ∈ implies (x, tξ ) ∈ when
t > 0). The symbol class of order µ ∈ R and type , δ ∈ [0, 1] of Hörmander, denoted
    µ
as S ,δ ( ), is defined to be the collection of all complex-valued functions a ∈ C ∞ ( )
such that, for any compact set W ⊂ and all multi-indices β, γ , the estimate
                             
                β γ          
               Dx Dξ a(x, ξ ) ≤ Cβ,γ ,W (1 + |ξ |)µ− |γ |+δ|β| , (x, ξ ) ∈ W c             (2.8)

holds for some constant Cβ,γ ,W where W c = {(x, tξ ) : (x, ξ ) ∈ W, t ≥ 1}. Note that,
        µ
if a ∈ S ,δ ( ), then

                                     γ                µ− |γ |+δ|β|
                               Dxβ Dξ a(x, ξ ) ∈ S ,δ                ( ).

  The condition (2.8) is clearly invariant for diffeomorphisms in the x variable,
                                                     µ
which allows for the extension of the definition of S ,δ ( ) to the case where M is a
p-dimensional C ∞ manifold [24]. In this case, fixing a C ∞ atlas of charts

                               {(Uα , χα )|χα : Uα ⊂ M → R p }

           β     γ
on M, Dx Dξ a(x, ξ ) stands for
                                 
                     γ                  γ
                Dxβ Dξ a(x, ξ ) = D βy Dξ a(χα−1 (y), ξ ) : (Uα , χα )
                                                                                   
                                         is any coordinate chart with χα (x) = y


                                                                                        123
280                                                                                  F. Ecevit, F. Reitich


and
                                                   
         β γ                       γ                         γ
        Dx Dξ a(x, ξ ) = max D βy Dξ a(χα−1 (y), ξ ) : D βy Dξ a(χα−1 (y), ξ )
                                             
                                    γ
                            ∈ Dxβ Dξ a(x, ξ ) .

Definition 2.2 [Asymptotic expansions in the sense of Hörmander] Let M be a
                                                                         ν
p-dimensional C ∞ manifold, an open conic subset of M × Rq , and a j ∈ S ,δj ( )
                                             µ
where ν j → −∞ as j → ∞. We say that a ∈ S ,δ ( ) admits the asymptotic expan-
sion
                                               ∞
                                               
                                       a∼            aj
                                               j=0

if
                                                      µ
                                  a−          ai ∈ S ,δj ( )
                                       i< j

for every j = 0, 1, 2, . . . where µ j = maxi≥ j 
                                                 νi and µ = µ0 . Moreover, the function
                                                       µ
a is uniquely determined modulo S −∞   ,δ ( ) = µ S ,δ ( ) and has the same property
relative to every rearrangement of the series a j .
     With these definitions we can now state the main results from [32].
Theorem 2.1 [32] Let K ⊂ R p be a compact, convex set with smooth boundary ∂ K
having all principal curvatures everywhere positive. Then the asymptotic behavior of
ηslow (x) = ηslow (x, k) is as follows:
 (i) On the illuminated region ∂ K I L , ηslow (x, k) belongs to S1,0
                                                                  1 (∂ K I L × (0, ∞))

     and admits the asymptotic expansion [32, equation (1.15)]
                                                     
                                  ηslow (x, k) ∼            k 1− j a j (x)                         (2.9)
                                                      j≥0

       where a j (x) are complex-valued C ∞ functions. More precisely (cf. Defini-
       tion 2.2), for any N ∈ N ∪ {0} the difference

                                                              
                                                              N
                           r N (x, k) = η   slow
                                                   (x, k) −         k 1− j a j (x)
                                                              j=0

                   −N
       belongs to S1,0 (∂ K I L × (0, ∞)), and thus it satisfies the estimates
                            β n           
                            D D r N (x, k) ≤ Cβ,n,S (1 + k)−N −n                               (2.10)
                              x   k

       on any compact subset S of ∂ K I L for any multi-index β and n ∈ N ∪ {0}.

123
Multiple scattering iterations for high-frequency scattering problems                                     281


(ii) Moreover, in a vicinity of the shadow boundary ∂ K S B , ηslow (x, k) admits the
     asymptotic expansion [32, Theorem 9.27]
                                          
                     ηslow (x, k) ∼                k 2/3−2 p/3−q b p,q (x)  ( p) (k 1/3 Z (x))        (2.11)
                                          p,q≥0


      where b p,q and  are complex-valued C ∞ functions and Z is a real-valued
      C ∞ function that is positive on ∂ K I L , negative on ∂ K S R , and vanishes pre-
      cisely to first order on ∂ K S B . Moreover, the function  admits the asymptotic
      expansion [32, Lemma 9.9]

                                                  ∞
                                                  
                                     (τ ) ∼             c j τ 1−3 j as τ → ∞,
                                                   j=0


      and  is rapidly decreasing in the sense of Schwartz as τ → −∞; that is, for
      all N , n ∈ N ∪ {0},
                           ⎧                                  ⎫
                           ⎨             
                                         N −1                 ⎬
                     Dτn       (τ ) −          c j τ 1−3 j       = O(τ 1−3N −n ) as τ → ∞             (2.12)
                           ⎩                                  ⎭
                                         j=0


      and

                                    Dτn (τ ) = O(τ −N )              as τ → −∞.                       (2.13)

   Note that, on account of Definition 2.2, the asymptotic expansion (2.11) means
that, for any P, Q ∈ N ∪ {0}, the difference

                                                  
                                                  P,Q
        R P,Q (x, k) = ηslow (x, k) −                    k 2/3−2 p/3−q b p,q (x) ( p) (k 1/3 Z (x))
                                                 p,q=0

                −µ
belongs to S2/3,1/3 , µ = min {2P/3, Q}, in a vicinity of the shadow boundary and
thus
                       β n             
                       D D R P,Q (x, k) ≤ Cβ,n (1 + k)−µ−2n/3+|β|/3
                           x    k

for any multi-index β and n ∈ N ∪ {0}. As it turns out [16], this result can be combined
with that in (2.9) and with the exponential decay of ηslow in the deep shadow to deliver
the following corollary [16, Corollary 5.3].

Corollary 2.1 [16] Let K ⊂ R2 be a compact, strictly convex set with smooth
boundary ∂ K . Then the functions b p,q (x) can be suitably extended so that ηslow (x) =
ηslow (x, k) admits the asymptotic expansion (2.11) over the entire boundary ∂ K .


                                                                                                  123
282                                                                    F. Ecevit, F. Reitich


Remark 2.1 We note in connection with Corollary 2.1 that [16, Corollary 5.3] actually
states that
                        r             
                        D R P,Q (x, k) ≤ Cβ (1 + k)−µ+r/3 .
                          x


However, Corollary 2.1 as stated above follows exactly as in the proof of [16, Corollary
5.3] by noting that [16, inequality (5.14)] therein has the more general form (2.10)
above.

   As was shown in [6], the representations (2.7), (2.9) and (2.11) can be used as the
basis for an efficient (spectral) numerical scheme for the solution of the scattering
problem, which can deliver answers within any prescribed accuracy in frequency-
independent computational times. The procedure is based on the determination of the
slow envelope ηslow which, from (2.4) and (2.7), clearly solves

                 ∂G(x, y) ikα·(y−x) slow
ηslow (x) −              e         η (y) ds(y) = 2ik α · ν(x), x ∈ ∂ K . (2.14)
                  ∂ν(x)
            ∂K

The method of [6] relies on the iterative solution of a discretized version of (2.14),
which reduces the problem to (1) the determination of an appropriate finite-
dimensional representation of the unknown ηslow and (2) the design of an effective
quadrature formula for the integral in the left-hand side. The expansions (2.9) and
(2.11) provide the theoretical grounds to resolve the first problem: the discretization
is chosen to be equispaced, and frequency-independent, in the illuminated region and
it is refined in a neighborhood of the shadow boundaries to capture the corresponding
boundary layers. In accordance with (2.11), this neighborhood covers a region of size
proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (rapidly decaying) contributions
arising from the remaining, deep shadow region (cf. 2.13). Moreover, equations (2.12–
2.13) guarantee that a fixed, frequency-independent number of points can be placed
in these transition regions to obtain uniformly accurate solutions.
    The integration scheme, on the other hand, is based on an error controllable
extension of the Method of Stationary Phase [5]. More precisely, the non-oscillatory
nature of ηslow and the asymptotic behavior [20]

           G(x, y) = −2(x, y)
                      i
                   = − H0(1) (k|x − y|)
                      2
                         i         2
                    ∼−                   eik|x−y|−iπ/4 as k → ∞, x = y,
                         2    π k|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each
fixed value of the “target point” x. And, as shown in [6], this can be used to suitably
localize the integral around critical points (i.e. singular points of the integrand, and

123

codex
The published ER09 and DGS07 statements support the wall-remainder orders and normalization used in D3. I’m now checking the higher-coefficient recursion and the collar estimates that connect the constructed fields to the actual scattered field.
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

exec
/bin/bash -lc "sed -n '250,385p' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.


exec
/bin/bash -lc "curl -L --fail --silent 'https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf' | pdftotext -layout -f 2 -l 5 - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2151ms:
Syntax Warning: Invalid shared object hint table offset
472                                                                      V. Domínguez et al.


of freedom. Numerical solutions with a relative error of about 10−5 are obtained on
domains of size O(1) for k up to 800 using about 60 degrees of freedom.
Mathematics Subject Classification (2000) High frequency · Acoustic scattering ·
Boundary integral method · Hybrid numerical-asymptotic · Wave-number robust

1 Introduction

In this paper we devise, analyse and implement an algorithm for computing the scat-
tering of plane waves in two space dimensions by an arbitrary smooth convex scatterer.
Our method is based on the direct boundary integral method and the Galerkin approx-
imation, but instead of using ansatz functions constructed directly from (piecewise)
polynomials, we use an ansatz which incorporates the rigorously known asymptotic
properties of the normal derivative of the total field, obtainable from e.g., [37]—see
also [15,17].
   If the incident field is a plane wave exp(ikx · a), for some unit vector a, and if the
scatterer is supposed to be of “sound soft” type, then the scattered field everywhere
exterior to the object can be determined by computing the “surface current” v := ∂ν u,
on the boundary Γ of the scatterer, where ∂ν denotes the normal derivative on Γ ,
directed outward from the scatterer, and u is the total field (incident plus scattered
fields). It is also known that, in the case of a convex scatterer, v can be expressed as

                       v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
                                                             a ),                     (1.1)

with γ denoting arc-length parametrisation on Γ , where V (·, k) oscillates less rapidly
than v(·, k), for large k. The asymptotic analysis for k → ∞ also implies that Γ
can be decomposed into four zones: the illuminated zone, the shadow zone and the
transition or “Fock” domains which lie between these [22]. In each of these regions,
explicit estimates can be given for the rate of growth of V (s, k). The choice of precise
boundaries between the transition zones and the other zones turns out to be of particular
importance in practice.
   Our Galerkin method only approximates the slowly varying amplitudes V (s, k) in
each zone, and in computational experiments suffers negligible loss of accuracy for
a fixed number of degrees of freedom as k → ∞. This should be compared to the
usual boundary element methods, which approximate the complete oscillatory solution
v by (piecewise) polynomials. Although these can be very effective for moderate
frequencies (e.g., [23]), to preserve accuracy as k grows, it is normally necessary to
increase the number of degrees of freedom with at least O(k), leading to a growth in
complexity as k increases. The method in the present paper avoids such a growth of
complexity.
   The model problem considered here is chosen because it contains enough features
of more general scattering problems to be of general interest, but is also simple enough
to allow a substantial amount of rigorous analysis. Extensions to more general scat-
tering geometries may have to take account of more complicated asymptotics, such
as diffraction from edges or corner points (see [6,8,9] and the references therein)
or multiple scattering [11,12,20]. The idea of this paper is to show that k-robust

123
A hybrid numerical-asymptotic boundary integral method                                 473


numerical methods with a complete error analysis are possible, and to prepare the
ground for further developments.
    We remark that several other authors have considered the introduction of oscilla-
tory ansatz functions into numerical boundary element schemes. Our method is most
closely related to those of Abboud et al. [1], Bruno et al. [11] and Giladi and Keller
[26]. In [1] (which considered a different boundary integral equation with spurious
frequencies), an ansatz similar to (1.1) was used globally on Γ , the analogue of V
was approximated by a boundary element Galerkin method and an estimate for the
consistency error was then stated. This suggested that h must be chosen proportional
to k −1/3 to preserve accuracy as k → ∞. In [11] the ansatz (1.1) was used directly,
the resulting integral equation for V (·, k) was solved by a Nyström scheme, and
k-independent convergence was observed experimentally. In the Nyström method, a
cube root change of variable was employed in the transition zones [where V (·, k)
still oscillates, but more moderately than v(γ (·), k)] in order to achieve robustness as
k → ∞. In the Galerkin scheme of the present paper the oscillation in the transition
zones is handled by allowing these zones to shrink with k (according to a delicate
formula described below) and using polynomial approximations there which are inde-
pendent of the polynomials employed in the illuminated part. Neither Abboud et al.
[1] nor Bruno et al. [11] attempt a rigorous error analysis. The paper [26] considers a
collocation method also based on an ansatz similar to (1.1) but with a more particular
treatment of “creeping waves” just behind the shadow boundary. Numerical results are
given showing good robustness properties, but again no error analysis is given. Since
Giladi and Keller [26] considers only single layer potential formulations it also suffers
from spurious frequencies and so a full error analysis will not be possible without
modifications.
    In related work, Langdon and Chandler-Wilde [31] consider the case of scatter-
ing from an infinite impedance line, where the asymptotics of the scattered wave
can be derived directly from the mathematical model. They were able to then pro-
pose an algorithm based on approximation only of slow variables and moreover to
prove rigorously its robustness with respect to k, i.e., the constants in the stability and
consistency estimates were shown not to blow up if k → ∞. More recent work of
Arden, Chandler-Wilde and Langdon [4,32] has extended the results of Langdon and
Chandler-Wilde [31] to convex polygons. An extensive survey of other approaches to
the use of oscillatory ansatz functions in high-frequency scattering is given in [31].
    In this paper we devise approximations of v(·, k) in (1.1) by using algebraic poly-
nomial approximations of V (·, k) in certain carefully chosen illuminated, shadow and
shadow boundary-zones of Γ . That is, we use a non-standard variant of the p-version
of the boundary element method to approximate V (·, k). The resulting finite dimen-
sional subspaces are then used inside a Galerkin scheme to obtain approximations
of v. We undertake a complete error analysis of this type of approximation and prove
its stability and superalgebraic convergence for fixed k. Most importantly, by a careful
analysis of the k dependence of the constants appearing in the error analysis, we also
prove that, to obtain bounded discretisation error as k → ∞, the polynomial degrees
need to grow only very mildly with k, with k 1/9 being typical theoretical growth rate.
Under an assumption on the coercivity of the integral operator (which is satisfied by
circular scatterers), we prove that the actual Galerkin error enjoys the same property.

                                                                                123
474                                                                   V. Domínguez et al.


In practice the error appears to be essentially independent of k, for the range of k
which we have tested.
   The plan of this paper is as follows. In Sect. 2 we review the scattering problem
and its reformulation as a boundary integral equation (using the combined potential
approach). In Sect. 3 we briefly explain the Galerkin scheme for the boundary integral
equation and present the necessary ingredients for its error analysis. In Sect. 4 we
show that the bilinear form underlying the Galerkin method is continuous in L 2 , for
any suitably smooth 2D boundary, and that the continuity constant grows at worst
with O(k 1/2 ), as k → ∞. We also show using a more delicate Fourier analysis that,
for the case of spherical geometries (in 2D or 3D), the bilinear form is L 2 -coercive,
with coercivity constant independent of k, as k → ∞ and the O(k 1/2 ) bound on
the continuity constant can be improved to O(k 1/3 ). These results apply to both the
Brakhage-Werner combined potential operator and the closely related formal adjoint
of it (sometimes called the Burton-Miller operator [14]).
   The latter operator is the one of chief interest in this paper, since it appears in
the integral equation with the physically relevant solution v in (1.1). In Sect. 5 we
summarise the rigorous asymptotics of v and in particular we obtain estimates for the
derivatives of the slowly varying amplitude V which is approximated in the Galerkin
scheme. In Sect. 6 we use the results from Sect. 5 to derive error estimates for our
Galerkin scheme, in which the dependence on the wave number k is made explicit.
   In Sect. 7 we describe numerical experiments which illustrate the convergence
of our algorithm. In our experiments the method converges superalgebraically with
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

web search: 
web search: https://dlmf.nist.gov/9.2.E3.tex
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The collar comparison accounts for the boundary lift, normal truncation, and buffer cutoff, including the derivative costs. I’m finishing the report by checking that these estimates establish each stated conclusion and that every cited result is used within its verified scope.
exec
/bin/bash -lc "curl -L --fail --silent 'https://dlmf.nist.gov/9.2.E3.tex'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -L --fail --silent 'https://dlmf.nist.gov/9.2.E4.tex'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -L --fail --silent 'https://dlmf.nist.gov/10.2.E2.tex'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -L --fail --silent 'https://dlmf.nist.gov/10.8.E2.tex'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 726ms:
\[\operatorname{Ai}\left(0\right)=\frac{1}{3^{2/3}\Gamma\left(\tfrac{2}{3}\right%
)}=0.35502\;80538\ldots,\]
 succeeded in 854ms:
\[J_{\nu}\left(z\right)=(\tfrac{1}{2}z)^{\nu}\sum_{k=0}^{\infty}(-1)^{k}\frac{(%
\tfrac{1}{4}z^{2})^{k}}{k!\Gamma\left(\nu+k+1\right)}.\]
 succeeded in 858ms:
\[Y_{0}\left(z\right)=\frac{2}{\pi}\left(\ln\left(\tfrac{1}{2}z\right)+\gamma%
\right)J_{0}\left(z\right)+\frac{2}{\pi}\left(\frac{\tfrac{1}{4}z^{2}}{(1!)^{2%
}}-(1+\tfrac{1}{2})\frac{(\tfrac{1}{4}z^{2})^{2}}{(2!)^{2}}+(1+\tfrac{1}{2}+%
\tfrac{1}{3})\frac{(\tfrac{1}{4}z^{2})^{3}}{(3!)^{2}}-\dotsi\right),\]
 succeeded in 924ms:
\[\operatorname{Ai}'\left(0\right)=-\frac{1}{3^{1/3}\Gamma\left(\tfrac{1}{3}%
\right)}=-0.25881\;94037\ldots,\]
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6520693d30ed3646e04c03d9b1152dd2f3ccce36
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6520693d30ed3646e04c03d9b1152dd2f3ccce36
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6520693d30ed3646e04c03d9b1152dd2f3ccce36
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..6520693d30ed3646e04c03d9b1152dd2f3ccce36
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T192126Z_1d83d9028711/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
178,893
{
  "verification_report": {
    "summary": "Verified the statement and proof sections 1–10 sequentially using text-only reasoning. The statement specifies its hypotheses and constructions. The cited facts 0cd40f0fda527b7d and 51d952a7eaff5c6e were inspected: their geometric and physical assumptions match, and conclusion (2) of the latter supplies the required whole-boundary current bound. No inherited unproven narrowing premise or other hard-prohibition violation was found.\n\nExternal statements were checked through arXiv theorem search followed by primary-source retrieval. The actual-current convention, positive-curvature hypotheses, and arbitrarily high fixed derivative remainder orders agree with [ER09, Theorem 2.1, Corollary 2.1 and Remark 2.1](https://link.springer.com/article/10.1007/s00211-009-0249-z) and [DGS07, Theorem 5.1, Remark 5.2 and Corollary 5.3](https://link.springer.com/article/10.1007/s00211-007-0071-4). The incidence-parameter formulation was checked in [ER06, Theorem 2.1](https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137). The Airy identities, sectorial asymptotics and zero locations, and the Hankel asymptotics and logarithmic kernel expansion, agree with the cited [DLMF Airy sections](https://dlmf.nist.gov/9) and [DLMF Bessel sections](https://dlmf.nist.gov/10). These references supply real-wall information and special-function inputs; the proof establishes the complex-normal comparison separately.\n\nSections 2–6 correctly derive the exact scaled operator, the sign of the dissipative evolution, the Fourier and Wronskian normalization, and the first-mode residue. The boundary-lift semigroup construction establishes existence and uniqueness of D1 in the stated tempered class, with the required normal decay and derivatives. The spectral gap, polynomial particular solutions, and convergent ground-component tail integral establish D2 and D4, including normal moments and wall traces. Nonzero boundary values are consistently kept outside the Dirichlet operator domain.\n\nSections 7–8 account for the exact boundary lift, normal-cutoff defects, the incident field beyond the active normal layer, and both physical gradient components. The local expansion of the exact action preserves the spectral-gap estimate. The choices of D, J and H provide sufficient powers of K for the residual and overlap estimates, including their logarithmic losses.\n\nSection 9 establishes the physical layer traces, the fixed-collar inverse and its weighted Sobolev bounds, and the comparison with the actual scattered field. The enlarged-buffer argument uses polynomial bounds whose frequency exponents are independent of the subsequently chosen construction order and buffer width, so the parameter choices close without circularity. Increasing the construction and comparison orders absorbs the rescaled derivatives of the boundary lift and gives the compact-set expansion in (iii). Uniqueness of asymptotic coefficients then proves ID_J; the real-wall remainder gives both versions of (c). Exact similarity covariance supplies uniformity and preserves the prescribed phase at each tangency. All stated local conclusions are established; no critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
