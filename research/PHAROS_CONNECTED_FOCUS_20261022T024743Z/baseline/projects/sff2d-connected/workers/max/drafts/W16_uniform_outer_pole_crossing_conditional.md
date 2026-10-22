# Uniform signed comparison across the outer first pole

Author argument by max. **UNVERIFIED AND CONDITIONAL.**
No fact_submit is authorized or performed. The sole additional source
premise below is the explicit sharp complete-current estimate (SA), whose
whole candidate is GM a0b22cfba2c22004. That GM entry is not a fact.
The argument uses neither the pending all-p sign gate nor another
worker's compact-weight diagnosis.

## 1. Statement and dependency boundary

Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta set

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,  0<delta<=epsilon/40000,
    H_+=1+epsilon h,  H_-=1+delta p,
    X_j=H_j n+H_j' T,  rho_j=H_j+H_j'',  j in {+,-}.

A prime means differentiation in theta. Let B_j be the bounded interiors
of these analytic, strictly convex support curves. Write R=1+epsilon,
r_+=R and r_-=1. Fix delta before selecting the sequence below and before
any transverse bound or weight interval.

Choose ONCE any exact balanced sequence supplied by fact_id
459d8bd60c5aab79 for these data. For every sufficiently large selected
K=K_m put

    L=K/k,  N=K^(1/3),  E=log(2+K)/K,
    A_+=L s_K R_(phi_K)B_+,  A_-=L R_(psi_K)B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K).

Here R_omega is counterclockwise rotation and the chosen roots satisfy
|s_K-1|+|phi_K|+|psi_K|<=C_*E for a fixed C_*. They also satisfy the
frequency localization

    |K_m-pi m/(161epsilon/60)|
                      <=C_*log(2+pi m/(161epsilon/60))

for all sufficiently large integers m, so K_m tends to infinity.
One has closure(A_-) contained in A_+. The constants in that selection
do not depend on the parameters chosen later. The whole selected
sequence is retained.

Let U_j be the independently solved sound-soft total field in the complete
exterior of A_j for the same incident plane exp(ikd.x), with coefficient
exactly one: (Delta+k^2)U_j=0 there, its boundary trace is zero, and
U_j-exp(ikd.x) satisfies the outgoing two-dimensional Sommerfeld condition.
Let nu_j point into the exterior, set q_j=partial_(nu_j)U_j, and define

    Q(v)=(Re v,Im v)^T for a complex number v,
    P_j(tau,a)=integral_(boundary A_j)
                exp(2tau a.x)(a.nu_j)Q(q_j)Q(q_j)^T ds,
    w_j(theta)=q_j(LY_j(theta))/k,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L).

The selected sequence has P_+(0,a)=P_-(0,a) for every unit vector a.
Positive arclength is used in every boundary integral. Let rho_(K,j)>0
be defined by Y_j'=rho_(K,j)T, and write ds_Y for rescaled arclength.
Thus

    Pi_j(sigma,a)=integral exp(2sigma a.Y_j)(a.n)
                                  Q(w_j)Q(w_j)^T ds_Y.       (1)

Let Ai be the standard Airy function, a_1 its smallest positive zero
parameter Ai(-a_1)=0, and define

    beta=(sqrt(3)/2)a_1,  lambda=beta/2^(1/3),
    t_c(r)=lambda r^(-2/3).

On each rescaled actual wall, illumination means d.n<=0. On shadow,
let ell_j be arclength distance to illumination. There are two shadow
paths from the two tangencies to a given shadow point. For their lengths
and curvature actions use the actual complete wall, and define

    Gamma_(K,j)=lambda min_paths integral_path rho_(K,j)^(-2/3)ds_Y

on shadow and Gamma_(K,j)=0 on illumination.

**Explicit additional premise (SA).** For every fixed eta in (0,1),
there are constants C_eta,K_eta>0, independent of the selected K, such that
both complete actual currents satisfy

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                         <=C_eta K^(7/3),  K>=K_eta.          (SA)

This is precisely the restriction of the full actual-current estimate in
the UNVERIFIED W15 candidate to these two compact-similarity families.
It includes both propagation paths and their interference. In the proof
below only its j=- case is consumed. No lower shadow bound is assumed.

**Conditional conclusion.** Put

    m_delta=1+96delta,
    T_delta=lambda m_delta^(-2/3),
    t_p=t_c(R),
    t_1=(t_p+T_delta)/2.                                    (2)

For every fixed finite Z>=0 there are t_0=t_0(Z), K_0=K_0(Z), with

    0<t_0<t_p<t_1<T_delta<t_c(1),                            (3)

such that for every selected K>=K_0, all t in [t_0,t_1] and all |z|<=Z,
the direction

    a(t,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e

is defined and

    P_+(tN/L,a(t,z))-P_-(tN/L,a(t,z))
                          >= k^2 L N^(-4) I_2.             (4)

I_2 is the real two by two identity, and the inequality is in real
quadratic forms. Thus the requested c_Z can be taken to be 1 after
choosing the interval and frequency threshold. All constants may depend
on the fixed delta, k, d and the selected sequence. The upper endpoint
t_1 in (2) is independent of Z. No uniformity as Z tends to infinity
or as delta tends to zero is asserted.

The geometry restriction used to obtain the strict gap is 96delta<epsilon.
The stated subrange delta<=epsilon/40000 satisfies it and every hypothesis
of 459d. No geometry is selected or altered in response to Z.

The actual inner whole-action threshold is not identified with t_c(1).
Section 2 derives a sufficient global threshold T_delta, bounds the
reference whole-action infimum between T_delta and t_c(1), and gives
the actual action inequality needed after root motion.

Direct accepted inputs are fact_id 459d8bd60c5aab79 and fact_id
4a6b18fc73ef4082. The latter's proof supplies its actual local expansion,
complete algebraic envelope and simple-pole normalization. Its two-body
subcritical convergence statement does not cover [t_0,t_1]; the inner
absolute bound needed here is established in Section 4.

## 2. A threshold paid by the whole inner curvature action

Differentiation of the displayed support function gives

    rho_-(theta)=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)].

Consequently

    1-96delta<=rho_(K,-)(theta)=rho_-(theta+psi_K)<=1+96delta=m_delta
                                                               (5)

for every theta and every member of the selected sequence. There is no
scale error in (5): the actual inner body is a rotation of B_-.

For either complete shadow path, of rescaled length s_path,

    lambda integral_path rho_(K,-)^(-2/3)ds_Y
                       >=lambda m_delta^(-2/3)s_path.

Taking the minimum over BOTH paths yields the exact global inequality

    Gamma_(K,-)>=T_delta ell_-.                            (6)

This estimate is not confined to a glancing neighborhood.

For comparison with the reference whole-action threshold, parametrize
either reference shadow path by its positive normal angle v from its
starting tangency. Put

    S(v)=integral_0^v rho_-(u)^(1/3)du,
    X_d(v)=integral_0^v rho_-(u)cos(u)du.

Here rho_-(u) denotes the curvature radius along that oriented path.
Both tangencies of the reference inner wall have d.X_-=0, so X_d(v)
is the longitudinal coordinate of the endpoint. Let

    Theta_-=inf {lambda S(v)/X_d(v):
                  either path, 0<v<pi, X_d(v)>0}.           (7)

Since S(v)>=m_delta^(-2/3) integral_0^v rho_-(u)du and
X_d(v)<=integral_0^v rho_-(u)du, (7) is at least T_delta.
At either tangency rho_-(0)=1, so S(v)/X_d(v) tends to 1 as v decreases
to zero. Therefore

    T_delta<=Theta_-<=lambda=t_c(1).                       (8)

No equality at the right endpoint is assumed. In particular (2) is
strictly below a threshold justified by both full reference actions.

For the actual wall the two starting longitudinal coordinates are
O(E^2), by 459d. A unit-speed boundary path changes d.Y by at most its
arclength. Choosing the shorter path gives

    d.Y_-(theta)<=ell_-(theta)+C E^2 on shadow.             (9)

Equations (6) and (9), rather than a literal uncentered ratio at a moved
tangency, control the actual exponential weight. The factor produced by
the glancing offset is exp(O(NE^2)), which tends to 1.

Because 96delta<epsilon, one has m_delta<R and hence T_delta>t_p.
Also delta>0 gives T_delta<lambda. This proves every strict inequality
in (3) except the later choice of t_0.

Fix the compact interval, independent of that choice,

    J=[a_*,t_1],  a_*=t_p/2,
    gamma=(t_1+T_delta)/2,
    eta=1-gamma/T_delta in (0,1).                          (10)

By (6) and (SA), the complete actual inner current satisfies

    integral exp(2gamma N ell_-) |w_-|^2 ds_Y
                                      <=C_eta K^(7/3).    (11)

All margins in (10) are fixed before K grows.

## 3. Actual local input and physical phases

This section records the accepted input from fact_id 4a6b18fc73ef4082,
proof Sections 2.1, 2.4 and 3, equations (10), (11), (15)--(19).
The normalization and its applicability to these actual unit-plane
currents are established there.

Write V_j=exp(-iK d.Y_j)w_j. At the upper tangency use
theta=pi/2+u/N, and at the lower use theta=-pi/2-u/N; in both charts
u>0 is shadow. If r=r_j and b_r=(r/2)^(1/3), then

    N V_j(u/N) -> A_r(u)=(-2i/b_r)F(-b_r u)                (12)

uniformly on fixed compact u intervals, with the fixed derivative
control needed below. Here F is the normalized reciprocal-Airy profile
from 4a: with a_0=4pi exp(-i pi/3),

    F(y)=a_0^(-1) exp(-iy^3/3)
                 integral_c exp(-i zeta y)/Ai(exp(2pi i/3)zeta) dzeta.

For a fixed angle theta_c in (0,pi/6), the contour c travels from
infinity to zero on arg(zeta)=pi-theta_c and then to infinity along
the positive real ray. Its relevant accepted properties are

    |A_r(u)|^2=O(1+u^2) as u->-infinity,
    |A_r(u)|^2=c_r exp(-2beta b_r u)(1+O(exp(-c u)))
                                                   as u->+infinity,
    c_r=1/[b_r^2 Ai'(-a_1)^2]>0.                         (13)

On every fixed logarithmic strip u_p<=u<=D'log K with u_p sufficiently
large, (12) holds as a relative complete-current asymptotic. D' is fixed
first; the finite algebraic expansion order is then chosen sufficiently
large. Its higher terms, coordinate error and additive remainder are
included in this assertion. It supplies no global shadow asymptotic.

The same accepted global envelope is

    |V_j-2i min(d.n,0)|
          <=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],             (14)

where ell_g is arclength distance to the nearer tangency on either side.
In particular |V_j|<=C globally, and near an illuminated tangency at
normal-angle distance v>=0, |V_j|<=C(v+N^(-1)).

For fixed u intervals, uniformly on J x [-Z,Z], the geometric limits are

    N d.Y_j -> r u,        e.Y_j -> +r at the top and -r at the bottom,
    N a(t,z).n -> u+z/t at the top and u-z/t at the bottom,
    ds_Y=(r+o(1))du/N.                                   (15)

The exact exponent is

    tN a(t,z).Y_j=sqrt((tN)^2-z^2)d.Y_j+z e.Y_j.           (16)

Thus it tends to tr u plus or minus rz. Equations (15)--(16) retain
the entire t dependence of the direction.

The original physical phases are retained in the complex-square
encoding chi(B)=B_11-B_22+2iB_12:

    chi(Q(w_j)Q(w_j)^T)=w_j^2
                         =exp(2iK d.Y_j)V_j^2.           (17)

On either fixed chart the derivative in u of 2K d.Y_j has magnitude
2N^2 rho_(K,j)cos(u/N)>=cN^2. A fixed smooth cutoff and the actual
derivative bounds in (12) therefore give an O(N^(-2)) complex-square
integral after the pressure scaling. The two patches are handled
separately. No relative phase choice or cancellation between them is
used. Any constant physical phase factor has modulus one.

## 4. Uniform bound for the COMPLETE inner absolute matrix

Define the positive semidefinite matrix

    B_(K,-)(t,z)=N^4 integral exp(2tN a(t,z).Y_-)
                          |a(t,z).n| Q(w_-)Q(w_-)^T ds_Y. (18)

We prove that there is C_-(Z)<infinity such that

    B_(K,-)(t,z)<=C_-(Z) I_2
                         for all (t,z) in J x [-Z,Z]      (19)

and all sufficiently large selected K.

First treat all illumination. Near either tangency, the reference
longitudinal coordinate decreases with illuminated normal-angle
distance v, with derivative bounded away from zero on a fixed small
neighborhood. The actual glancing displacement is O(E^2). By (14)--(16),
for large K and t in J,

    exp(2tN a.Y_-)<=C_Z exp(-c a_*Nv),
    |a.n|<=C_Z(v+N^(-1)),  |V_-|<=C(v+N^(-1)).

After multiplying by N^4 and substituting u=Nv, the illuminated trace
tail is bounded by a constant times

    integral_Q^infinity (1+u)^3 exp(-c a_*u)du,

which tends to zero as Q tends to infinity. On the compact remainder
of illumination, d.Y_- is bounded above by a fixed negative constant
for all large K; its scaled integral is O(N^4 exp(-cN)).

Next, on the ENTIRE shadow, (9) and (16), together with the uniform
boundedness of e.Y_-, imply

    exp(2tN a.Y_-)<=C_Z exp(2t_1 N ell_-).                (20)

The small possible negative values of d.Y_- near a moved tangency do
not invalidate this upper bound. For ell_->D log K/N, (11), (20) and
|a.n|<=1 bound the absolute trace by

    C_Z K^(11/3-2(gamma-t_1)D).                          (21)

Choose a fixed D with 2(gamma-t_1)D>11/3+2. This part tends to zero
uniformly on J x [-Z,Z].

The remaining shadow lies in the two logarithmic charts
0<=u<=D'log K, for a fixed D', because rho_(K,-)>=1-96delta>0.
For large u, (12)--(13) give the relative estimate for the full actual
current after choosing the finite expansion order for this D'.
The geometric errors in (15)--(16) on these strips are bounded by
a fixed polynomial in log K times N^(-1)+E+NE^2, and tend to zero.
The limiting scalar trace on the inner charts has integrand

    exp(2tu) [exp(2z)|u+z/t|+exp(-2z)|u-z/t|] |A_1(u)|^2. (22)

Because t_1<lambda=t_c(1), its positive-u tail has a uniform bound
C_Z(1+u)exp(-2(lambda-t_1)u). The relative actual errors preserve
an integrable bound with a fixed positive exponential margin.
On fixed u intervals use the additive convergence in (12), without
dividing by A_1. The illuminated estimates already control the
negative-u tail. These facts, together with (21), show uniform convergence
of the COMPLETE trace of (18) to the integral of (22) over the real line.
In particular no shadow path or interference term has been discarded.

For an explicit finite choice define

    E_J(u)=exp(2a_*u) for u<0, and exp(2t_1u) for u>=0,
    C_-(Z)=1+2exp(2Z) integral_R
                     (|u|+Z/a_*) E_J(u)|A_1(u)|^2 du.    (23)

The integral is finite by (13). The integral of (22) is at most the
second term in (23). Uniform convergence and the elementary inequality
||B||<=tr B for a positive semidefinite matrix prove (19).
This argument obtains an absolute matrix bound for the inner body
on an interval extending beyond the OUTER threshold; its own strict
subcritical margin has been established by (6)--(11).

## 5. Uniform bound for the ENTIRE outer negative signed portion

Put

    D_(K,+)(t,z)=N^4 integral_(a(t,z).n<0)
          exp(2tN a(t,z).Y_+) |a(t,z).n|
                                      Q(w_+)Q(w_+)^T ds_Y. (24)

There is C_neg(Z)<infinity such that

    0<=D_(K,+)(t,z)<=C_neg(Z) I_2 on J x [-Z,Z]            (25)

for all sufficiently large selected K. This is the full negative-part
estimate in the accepted proof of 4a, Section 5, equation (23);
the following details establish its uniform compact-parameter use here.

On illumination the same estimates used in Section 4 apply, now with
outer glancing radius R and displacement O(E^3). They give a uniform
finite bound for the entire illuminated absolute trace, including the
compact remainder where the weight decays as exp(-cN).

On shadow, take K large enough that sqrt(1-z^2/(tN)^2)>=1/2.
If a.n<0, then 0<d.n<=2Z/(a_*N). On the shadow semicircle this places
the point within O_Z(N^(-1)) normal angle of one of the two tangencies.
On those fixed rescaled strips, (12) bounds N|w_+|, (15) bounds N|a.n|,
and (16) bounds the exponential uniformly on J x [-Z,Z].
The length is O_Z(N^(-1)), so the N^4-scaled integral is bounded.
This accounts for the entire shadow part of (24).

The constants in (19) and (25) are fixed on J before t_0, any long
positive strip, or its cutoff are chosen. They therefore do not increase
as t_0 is moved toward t_p. Let

    C(Z)=C_-(Z)+C_neg(Z).                                (26)

## 6. A fixed positive outer strip, with both matrix phases

By (13), choose u_p>0 so that, for all u>=u_p,

    exp(2t_p R u)|A_R(u)|^2>=c_R/2.                      (27)

Fix u_0>max(u_p,2Z/a_*+2). For U>u_0+2 choose a smooth real cutoff
chi_U supported in [u_0,U+1], equal to one on [u_0+1,U], and taking
values in [0,1]. Use this same cutoff in BOTH outer shadow charts.
For each fixed U and all large K its supports are disjoint.
By (15), a.n>0 on both supports, uniformly on J x [-Z,Z].

Let G_(K,U)(t,z) be the N^4-scaled outer pressure restricted to these
two charts with cutoff chi_U. Every such matrix is positive semidefinite.
Equations (12)--(17) give, uniformly on J x [-Z,Z],

    G_(K,U)(t,z) -> g_U(t,z) I_2,                        (28)

where

    g_U(t,z)=R integral chi_U(u) exp(2tRu)
             [u cosh(2Rz)+(z/t)sinh(2Rz)] |A_R(u)|^2 du. (29)

To check the factor in (29), the complete trace limit before halving is

    R integral chi_U exp(2tRu)
       [(u+z/t)exp(2Rz)+(u-z/t)exp(-2Rz)] |A_R|^2 du.

The complex square tends to zero by the separate physical-phase
integration by parts in Section 3. A real symmetric two by two matrix
is recovered from its trace and complex square by

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
            [Im chi(B), tr B-Re chi(B)]].

This proves the full matrix assertion (28), rather than a trace bound.
The compact strip is fixed before K tends to infinity, so (28) is valid
even when the compact t interval crosses t_p.

For every real z, cosh(2Rz)>=1 and z sinh(2Rz)>=0. Hence

    g_U(t,z)>=g_U(t,0)
       =R integral chi_U(u) u exp(2tRu)|A_R(u)|^2 du.     (30)

The right side is nondecreasing in t, since u is positive on the
cutoff. This supplies the required uniform comparison despite the
t dependence of a(t,z). No monotonicity of the finite-K full signed
matrix is assumed.

At t=t_p, equations (27) and the core of the cutoff imply

    g_U(t_p,0)>=R c_R/4 [U^2-(u_0+1)^2].                (31)

Only a finite-strip integral is evaluated in (31). No finite limit
for the complete pressure at the pole is used.

Choose a finite U>u_0+2 large enough that the right side of (31) is
at least 2(C(Z)+2). Next set

    h_Z=min(t_p/4, log(2)/(2R(U+1))),
    t_0=t_p-h_Z.                                        (32)

Then a_*<t_0<t_p, and exp(-2R h_Z u)>=1/2 throughout the cutoff.
Thus (30)--(32) give

    g_U(t,z)>=g_U(t_0,0)>=C(Z)+2
                         for t_0<=t<=t_1, |z|<=Z.       (33)

All choices in this paragraph are fixed finite choices. In particular,
U does not grow with K.

## 7. Complete signed-wall comparison and order of quantifiers

Choose K_0 so large that the directions are defined, the cutoff supports
are disjoint and positive, (19) and (25) hold, and the uniform norm error
in (28) is at most 1. Then (33) implies

    G_(K,U)(t,z)>=(C(Z)+1) I_2                           (34)

throughout the requested parameter rectangle.

All outer portions outside the cutoff on which a.n>=0 are positive
semidefinite. The entire negative portion is exactly the negative
of (24). Because 0<=chi_U<=1 on its positive support, (1) gives

    N^4 Pi_+(tN,a(t,z))>=G_(K,U)(t,z)-D_(K,+)(t,z).      (35)

For the inner body, pointwise a.n<=|a.n| implies

    N^4 Pi_-(tN,a(t,z))<=B_(K,-)(t,z).                  (36)

Combining (19), (25), (26), and (34)--(36) gives

    N^4[Pi_+(tN,a(t,z))-Pi_-(tN,a(t,z))]>=I_2.

Multiplication by k^2 L N^(-4) proves (4). This is a comparison of the
complete signed matrices; no two individual lower bounds are subtracted.

The order of choices is:

1. Fix k,d,epsilon,delta and then the entire 459d sequence.
2. Fix the geometric constants m_delta,T_delta,t_p,t_1,a_*,gamma,eta.
3. Given Z, establish C_-(Z) and C_neg(Z) uniformly on J. In the inner
   proof choose a fixed logarithmic cutoff D and then an algebraic
   expansion order; both are independent of K.
4. Choose u_0, the finite U and chi_U, then the fixed t_0 in (32).
5. Increase K_0 to meet the finitely many uniform requirements.

Discarding a finite prefix of the already selected sequence is the only
frequency restriction. There is no reselection of roots after Z, t_0,
t_1, U or any source-expansion order.

## 8. Scope, historical interface and first unpaid arrow

The new result is a conditional uniform COMPARISON on a fixed interval
crossing the outer first pole. Its new mechanism is asymmetric: the
complete inner current remains below a threshold paid by both full
curvature actions, while a fixed outer positive strip can dominate its
entire absolute matrix and the entire outer negative signed portion.
The original phases, both glancing patches and all remaining wall
contributions are accounted for.

The explicit unpaid source premise is (SA), even though a whole
candidate proof of it is preserved in GM a0b22cfba2c22004. This argument
does not promote that candidate. The present conditional argument also
has not been submitted to the verifier. Native4a's unconditional
individual barriers and native0cd's unspecified small positive rate
alone do not supply (11) with gamma>t_1.

No all-p Airy radius monotonicity, global creeping lower bound,
growing-Z estimate, all-weight separator, equality of full far fields,
or uniqueness theorem is concluded. The fixed original smooth connected
planar uniqueness problem remains open.

The R017 complete pressure/source compensation and C093--C095 original
unit-plane feedback baselines were read through the assigned shared
history passages. Their relevant discipline is implemented by (35)--(36):
the whole outer negative source and whole inner source remain in the
comparison. No three-dimensional construction or theorem is imported,
no new illumination is introduced, and no physical equal-far-field
construction is attempted. No computation is used.
