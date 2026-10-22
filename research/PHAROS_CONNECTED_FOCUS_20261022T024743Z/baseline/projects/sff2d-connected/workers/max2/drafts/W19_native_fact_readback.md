---
fact_id: 243aa2f84cb97272
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: []
---

## statement
## 1. Statement and fixed physical sequence

Fix k>0 and d in S^1, and let e be its counterclockwise quarter-turn.
Fix epsilon=1/1000 and 0<delta<=epsilon/40000. For real theta put

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

Primes denote theta derivatives. Let B_j be the bounded interiors of
these analytic strictly convex support curves. Choose ONCE any complete
balanced sequence supplied by fact_id 459d8bd60c5aab79 for these data.
For each sufficiently large integer m write K=K_m, L=K/k,
N=K^(1/3), E=log(2+K)/K. Its parameters s_K>0,phi_K,psi_K obey

    |s_K-1|+|phi_K|+|psi_K|<=C_* E,
    |K_m-pi m/(161epsilon/60)|
                    <=C_* log(2+pi m/(161epsilon/60)).

The constant C_* is fixed. With R_omega the counterclockwise rotation,
the actual physical obstacles and rescaled walls are

    A_+=L s_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K).

Then closure(A_-) is contained in A_+, Y_j'=rho_(K,j)T, and
ds_Y=rho_(K,j)dtheta is positive rescaled arclength. The inner radius
is exactly rho_(K,-)(theta)=rho_-(theta+psi_K); the outer radius is
s_K rho_+(theta+phi_K). The sequence is fixed before every constant,
angle, cutoff, expansion order, and weight interval used below.

Let U_j be the independently solved sound-soft total field in the
complete exterior of A_j for the SAME coefficient-one plane exp(ikd.x).
Thus (Delta+k^2)U_j=0, U_j has zero boundary trace, and U_j-exp(ikd.x)
is outgoing in the two-dimensional Sommerfeld sense. Let nu_j point
from material into the exterior. For tau,sigma>=0 and a in S^1 define

    q_j=partial_(nu_j)U_j, Q(v)=(Re v,Im v)^T,
    P_j(tau,a)=integral_(boundary A_j)
          exp(2tau a.x)(a.nu_j)Q(q_j)Q(q_j)^T ds,
    w_j(theta)=q_j(LY_j(theta))/k, W_j=Q(w_j),
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L)
       =integral exp(2sigma a.Y_j)(a.n)W_jW_j^T ds_Y.

The sequence has P_+(0,a)=P_-(0,a) for all a. No equality of full
far fields is assumed. Matrix inequalities are inequalities of real
quadratic forms, and I_2 is the real identity matrix of order two.

Let Ai solve Ai''(x)=x Ai(x), with
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the least zero modulus Ai(-a_1)=0. Define

    beta=sqrt(3)a_1/2, lambda=beta/2^(1/3),
    R=1+epsilon, r_b=1+2epsilon/3, m_delta=1+96delta,
    t_p=lambda R^(-2/3), T_g=lambda r_b^(-2/3),
    T_delta=lambda m_delta^(-2/3),
    T_hi=(T_g+T_delta)/2.

The candidate conclusion is that there exist fixed t_lo,c_*,K_0 with

    0<t_lo<t_p<T_g<T_hi<T_delta<lambda, c_*>0,

such that for EVERY selected K>=K_0, EVERY t in [t_lo,T_hi],
and EVERY a in S^1,

    P_+(tN/L,a)-P_-(tN/L,a)>=c_* k^2 L N^(-4) I_2.       (1)

Constants may depend on the already fixed geometry, k,d and sequence,
but not on K,t,a. In particular all direction sequences depending on K
are included. Only a finite prefix of the original sequence is removed.

## proof
## 2. Accepted inputs and attribution

The direct proposed predecessors are exactly

    459d8bd60c5aab79, 4a6b18fc73ef4082,
    209e370a8eed8fc1, 51d952a7eaff5c6e.

We use their accepted statements and the explicitly identified estimates
in their accepted proofs. No new external theorem is imported.
In particular no unverified W16/W17 conclusion is used as a premise.

From 459d, at theta_h=h pi/2, h=+1,-1, with r_+=R,r_-=1,

    d.Y_+(theta_h)=O(E^3), d.Y_-(theta_h)=O(E^2),
    e.Y_j(theta_h)=h r_j+O(E),
    rho_(K,j)(theta_h)=r_j+O(E).                          (2)

All needed finite support/radius jets differ from the reference jets
by O(E). All constants in these estimates are uniform on the sequence.
Also for every fixed smooth nonzero compactly supported 0<=chi<=1,
459d gives an actual weighted glancing Gram bound

    integral chi(u) exp(2tN a.[Y_j(theta_h+h u/N)-Y_j(theta_h)])
                  W_j W_j^T ds_Y >=g_chi N^(-3) I_2,    (3)

uniformly for 0<=t<=T_hi, all unit a, both j and both h at large K.
The reflected cutoff for the lower chart is another fixed admissible
cutoff. Taking the minimum of the finite collection of positive constants
gives (3). The signed normal factor is not present in this input.

For clarity record the exact source information from 4a, proof
Sections 2.1--2.4 and 3. Write V_j=exp(-iK d.Y_j)w_j. This demodulation
is notation only; the physical fields and incident coefficients do not
change. With ell_g the distance in boundary arclength to the nearer
incident tangency, its complete-source algebraic envelope is

    |V_j-2i min(d.n,0)|
       <=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)].              (4)

Consequently |w_j|<=C, and at angular distance v from an incident
tangency, |w_j|<=C(v+N^(-1)). On a compact illuminated region separated
from tangency by a fixed positive distance,

    w_j=exp(iK d.Y_j)[2i(d.n)+O(K^(-1))].               (5)

The constants are uniform over the actual similarities. The all-order
source expansion behind these estimates is, for any prescribed finite
remainder order M and finite derivative orders,

    V_j=sum_(l,m) K^(-1/3-2l/3-m)
          b_(l,m,K,j)(theta) Psi^(l)(N Zeta_(K,j)(theta))+R_M,
    |partial_ell^nu R_M|<=C_(M,nu) K^(-M+nu/3).         (6)

The sum is sufficiently long but finite, ell is rescaled arclength, and
nu is a nonnegative integer derivative order. The coefficients are smooth
with the stated uniform finite derivatives. Zeta is real, positive in
illumination, negative in shadow, and has a simple zero at tangency.
The complete physical current, including both paths, occurs on the left.

Here, with b_r=(r/2)^(1/3), a_0=4pi exp(-i pi/3),

    A(zeta)=Ai(exp(2pi i/3)zeta),
    Psi(y)=exp(-iy^3/3) integral_C exp(-i zeta y)/A(zeta) dzeta,
    F(y)=Psi(y)/a_0, A_r(u)=(-2i/b_r)F(-b_r u).

For any fixed 0<theta_c<pi/6, the outgoing contour C runs from infinity
to zero on arg(zeta)=pi-theta_c, then to infinity on the positive real
ray. This is the precise normalization of 4a. In the chart
theta=theta_h+h u/N, u>0 is shadow and

    N V_j -> A_(r_j)(u)                                 (7)

on every fixed compact u interval, with the finite derivative bounds
needed for integration by parts. Its shadow modulus has the accepted
simple-pole asymptotic

    |A_r(u)|^2=c_r exp(-2beta b_r u)(1+O(exp(-c u))),
    c_r=1/[b_r^2 Ai'(-a_1)^2]>0, u->+infinity.           (8)

On illumination |A_r(u)|<=C(1+|u|). For any fixed D, after choosing a
sufficiently high finite order in (6), the actual complete current has
the corresponding relative modulus bound on u_0<=u<=D log K, for a
large fixed u_0. To specify the quantitative content used here,

    N Zeta=-b_(r_j)u+O(E|u|+u^2/N),
    b_(0,0,K,j)=-2i/(a_0 b_(r_j))+O(E+|u|/N).           (9)

The higher retained terms have extra negative powers of K times fixed
logarithmic polynomials. Choose, for example, the remainder order above
1/3+beta b_(r_j)D+2, enlarged for the finitely many coefficient losses.
The additive remainder is then smaller than the first-pole scale.
On compact intervals use additive convergence, not division by a
possibly zero current. These are the finite logarithmic-strip estimates
proved in 4a, Section 2.4, not a global shadow lower asymptotic.

On the actual shadow define ell_j to be the shorter boundary arclength
to illumination. Define Gamma_j to be lambda times the smaller of the
two integrals of rho_(K,j)^(-2/3)ds_Y along the two complete shadow
paths from the incident tangencies, and set Gamma_j=0 on illumination.
The actual-current clause (A) of 209, with A_0=1, gives some fixed
finite P and C such that

    integral exp(2N Gamma_j)|w_j|^2 ds_Y<=C K^P.         (10)

Take the reference list B_+,B_-, scales [1/2,2] and zero translation.
If kappa_j denotes the curvature of the reference boundary B_j, one
may set Gamma_*=(lambda/2)2^(1/3) max_j integral_(boundary B_j)
kappa_j^(2/3)ds and P=5/3+2Gamma_*. The additional factor
(log K)^(-2) in 209 is not needed. All sufficiently
large members lie in this family. If u_j(y)=U_j(Ly), then
K^(-1)partial_nu u_j=q_j/k=w_j, so 209's source, actual curvature
actions, arclength and unit incident coefficient agree exactly with (10).
Only (A) is used, not its arbitrary-forcing inverse estimate.

Finally 51d supplies the uniform complete-wall bound

    integral |w_j|^2 ds_Y<=M_0.                         (11)

Attribution: the finite positive strip at the outer pole in Section 7
rebuilds the mechanism in max's W16 / GM 7c30b91bb269917c. The fixed
sector split and use of actual endpoint heights are inspired by max's
W17 / GM ff7cc0e47ccb8949. Their conclusions are not predecessors.
The assigned advisory screen supplies the choice T_g only; all threshold
inequalities used here are proved next. Its unproved fixed-shadow-cap
lower bound (L) is neither assumed nor needed.

## 3. Thresholds, fixed geometry, and endpoint notation

Since 96delta<=96epsilon/40000<2epsilon/3<epsilon, we have

    1<m_delta<r_b<R,
    0<t_p<T_g<T_hi<T_delta<lambda.                     (12)

The inequalities follow from strict decrease of r^(-2/3) and the
definition of T_hi as a strict midpoint. Set

    a_*=t_p/2, J=[a_*,T_hi].

We work on this entire fixed interval before choosing t_lo.
Direct differentiation of p gives

    rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)].

Thus rho_(K,-)<=m_delta exactly, since the inner wall is only rotated.
For EACH complete shadow path of length l_path,

    lambda integral_path rho_(K,-)^(-2/3)ds_Y
                          >=T_delta l_path.

Taking the minimum over the two paths proves

    Gamma_->=T_delta ell_-.                             (13)

This is a whole-wall inequality and uses no equality between the inner
local pole and its true full-action threshold.

After discarding a finite prefix, fix uniform bounds

    0<rho_*<=rho_(K,j)<=rho^*<infinity

and the required finite derivative bounds. Denote actual support heights
by H_(K,j)(a)=max_theta a.Y_j(theta). Since h>=1 and |p|<=16/3,
the O(E) support perturbations give, at a uniform threshold,

    H_(K,+)(a)>=1,
    H_(K,-)(a)<=1+(16/3)delta+C E,
    H_(K,+)(a)-H_(K,-)(a)>=g, g=epsilon/2.             (14)

Indeed epsilon-(16/3)delta exceeds epsilon/2 by a fixed positive
margin for the stated delta range.

For any wall and any unit a, integrate its projection from the point
with normal a to a point whose shorter signed normal-angle displacement
is v in [-pi,pi]. Since the projection derivative is -rho sin v,

    rho_*(1-a.n)<=H_K(a)-a.Y<=rho^*(1-a.n).             (15)

In particular the entire set a.n<=0 is below H_K(a)-rho_*.

Choose once

    0<kappa<=min(1/16,sqrt(epsilon)/16).

For any unit a put c=a.d, s=|a.e|. If a.e is nonzero let h_f be
its sign; otherwise set h_f=+1. The forward sector is c>=kappa,
the transverse sector |c|<=kappa, and the backward sector c<=-kappa.
These closed sectors cover S^1. Define the ACTUAL endpoint heights

    b_(j,h)=a.Y_j(theta_h), b_(j,f)=b_(j,h_f),
    M_j=max(b_(j,+),b_(j,-)), q=N s,
    d_N=N^(-4)(1+q)=N^(-3)(s+N^(-1)).                 (16)

Only positive real weights will be factored out; no current phase is
renormalized. Write z=tN(a.e), so |z|=tq.

## 4. The entire inner absolute matrix in the forward sector

We prove, uniformly for c>=kappa and t in J,

    integral exp(2tN a.Y_-)|a.n| W_-W_-^T ds_Y
             <=C_I exp(2tN M_-) d_N I_2.               (17)

The left side is positive semidefinite, so it suffices to bound its
complete trace. The constant C_I is independent of a,t,K and of any
later Z, U or t_lo.

First consider illumination. At either tangency let v>=0 increase
into illumination. Its projection derivative satisfies

    partial_v(a.Y_-)=rho_(K,-)(-c cos v +/- s sin v).

For 0<=v<=v_0=kappa/4, this is at most -rho_* kappa/2.
Indeed c>=kappa, sin v<=kappa/4 and cos v>=1-v^2/2.
Therefore, relative to that endpoint, the weight is at most
exp(-tN rho_* kappa v). The normal factor is bounded by s+v,
the actual current by C(v+N^(-1)) from (4), and ds_Y<=rho^*dv.
Putting u=Nv bounds either endpoint integral, divided by
exp(2tN M_-), by

    C N^(-4)(1+q) integral_0^infinity
                       (1+u)^3 exp(-a_*rho_*kappa u)du. (18)

The remaining illuminated arc lies below M_--d_kappa, where
d_kappa=rho_*kappa v_0/2>0. To see this, its two endpoints have
already dropped by d_kappa; the only possible stationary projection
point inside illumination is the minimum with n=-a. The maximum
with n=a lies in shadow because c>0. Thus the maximum on this
remaining closed arc is at one of its endpoints. By (11) its trace
is at most M_0 exp(2tN M_-)exp(-2a_*d_kappa N), which is bounded
by a constant times exp(2tN M_-)d_N at large K.

On shadow, follow the shorter arclength path from either tangency.
The projection of a unit vector changes by at most the path length,
so, without deciding which action path is shorter,

    a.Y_-<=M_-+ell_-.

Together with (13) this gives the exact inequality

    Gamma_- -t(a.Y_--M_-)>=(T_delta-T_hi)ell_-.          (19)

Set Delta=T_delta-T_hi>0. Choose a fixed D so large that

    2Delta D>P+4/3+2.

On the ENTIRE shadow region ell_->D log K/N, (10),(19) and
|a.n|<=1 give, after division by exp(2tN M_-)d_N,

    tail <=C K^(P+4/3-2Delta D)<=C K^(-2).             (20)

This bound contains the actual two-path sum and all interference.

The remaining shadow consists of two logarithmic charts
0<=u<=D' log K, for a fixed D' such as D/rho_*+1. Choose the
finite source order in (6) only after fixing D'. In either chart,
uniformly over all a in the forward sector and t in J,

    tN a.[Y_-(theta_h+h u/N)-Y_-(theta_h)]
                   =t c u+O(Eu+u^2/N),
    |a.n|<=s+u/N, ds_Y<=C du/N.                       (21)

The geometric error tends uniformly to zero on the whole logarithmic
strip. From (7)--(9), N|w_-| is uniformly bounded for 0<=u<=u_0
and at most C exp(-lambda u) for u_0<=u<=D'log K.
Here beta b_1=lambda and T_hi<lambda. Consequently the strip trace
is bounded by a constant times

    exp(2tN M_-) N^(-4)(1+q)
       [1+integral_(u_0)^infinity
                    (1+u)exp(-2(lambda-T_hi)u)du].     (22)

The integral is finite. There is no division by the current on its
compact initial part. This uses only an upper bound on the actual
complete source, after all finite higher terms and remainder have
been included. Equations (18),(20),(22) prove (17).

## 5. A complete negative-outer estimate without a supercritical profile

Define

    B_+(a)=max_(a.n<=0) a.Y_+,
    D_+(t,a)=integral_(a.n<0)
               exp(2tN a.Y_+)|a.n|W_+W_+^T ds_Y.

For ALL a and t in J, we claim

    D_+(t,a)<=C_bad exp(2tN B_+(a))
                          N^(-4)(1+q)^2 I_2.          (23)

To prove it, parametrize the negative-normal half-wall from one of its
endpoints to the other by v in [0,pi]. Then a.n=-sin v, and the
projection decreases to its sole minimum and then increases: its
derivative is -rho cos v. Thus B_+ is the larger of the two endpoint
projections. On 0<=v<=pi/4 its projection is at most
B_+-rho_*sin v<=B_+-(2rho_*/pi)v; the same estimate holds from
the other endpoint. On the middle interval it is at most
B_+-rho_*/sqrt(2). These statements include the complete shadow
portion of the negative set.

At either endpoint n is perpendicular to a, hence |d.n|=s. At
angular distance v from it, |d.n|<=s+v. The global estimate (4)
therefore gives |w_+|<=C(s+v+N^(-1)), whether that endpoint
neighborhood is illuminated or shadowed. The trace at either end,
after removing exp(2tN B_+), is bounded by

    C integral_0^(pi/4) exp(-c_0 N v)
                            v(s+v+N^(-1))^2 dv
          <=C N^(-4)(1+q)^2,                          (24)

where c_0>0 depends only on a_*,rho_*. The complete middle trace
is bounded by M_0 exp(-sqrt(2)a_*rho_*N) using (11); it is absorbed
in the same bound. Positive semidefiniteness proves (23).

Now estimate its height. At either zero-normal endpoint,
a.Y_+=H'_(K,+)(theta)(a.T), with |a.T|=1. The reference derivative
satisfies, at those angles where cos^2(theta)=s^2,

    |epsilon h'(theta)|
      =epsilon s^3 |c| [89/6-(243/20)s^2]
      <=(89/6)epsilon s^3 |c|.

The bracket is positive on [0,1]. The actual derivative differs
from this reference derivative by O(E) uniformly, by 459d. Hence

    B_+(a)<=(89/6)epsilon s^3|c|+C E.                 (25)

Equations (23)--(25) are the new whole-negative-wall mechanism.
In particular no scalar Airy integral on an infinite supercritical
shadow interval is used, and no negative shadow segment is omitted.
The polynomial (1+q)^2 is retained rather than suppressed.

## 6. All growing forward angles, with one fixed threshold Z

Take a fixed smooth nonzero 0<=chi<=1 supported in [1,2]. In the
favored outer shadow chart theta=theta_(h_f)+h_f u/N,

    a.n=c sin(u/N)+s cos(u/N)
             >=(kappa/2)(s+N^(-1))                   (26)

for all sufficiently large K, uniformly for c>=kappa. Apply (3)
only after this sign is fixed. The retained positive patch satisfies

    G_f(t,a)>=g_F exp(2tN b_(+,f))d_N I_2,
    g_F=(kappa/2)g_chi>0.                             (27)

All other positive outer contributions may be discarded.

The actual endpoint estimates (2) imply, uniformly for c>=kappa,

    b_(+,f)-M_- >=(epsilon-C E)s-C E^2,               (28)
    b_(+,f)>=R s-C sE-C E^3.                         (29)

For (28), first compare the favored endpoints, whose signed vertical
separation is epsilon+O(E). The unfavorable inner endpoint can exceed
the favored one by at most C E^2: its vertical contribution to their
difference is -s(2+O(E)), and its longitudinal contribution is O(E^2).
This accounts for BOTH inner endpoints even when the favored height
is not literally the larger one.

Since (89/6)epsilon<1/50 and R>1, (25),(29) give

    b_(+,f)-B_+(a)>=(R-(89/6)epsilon)s-C sE-C E.

For s>=1/(T_hi N), use NE->0 and NE^2->0, then enlarge a single
K threshold to obtain simultaneously

    b_(+,f)-M_->=(epsilon/2)s,
    b_(+,f)-B_+(a)>=s/2.                              (30)

No constant here depends on a later value of z. Also (29) implies
exp(2tN b_(+,f))>=1/2 at a uniform threshold.

Pointwise a.n<=|a.n| on the entire inner wall. Therefore (17),(23),
(27),(30) yield, for c>=kappa and |z|>=1,

    DeltaPi/[exp(2tN b_(+,f))d_N]
       >=[g_F-C_I exp(-epsilon |z|)
              -C_bad(1+|z|/a_*)exp(-|z|)]I_2,          (31)

where DeltaPi=Pi_+-Pi_-. This compares the positive patch with the
ENTIRE inner absolute matrix and the ENTIRE outer negative matrix.

Choose a fixed finite Z>=1, large enough that for every x>=Z,

    C_I exp(-epsilon x)+C_bad(1+x/a_*)exp(-x)<=g_F/2.

Such a Z exists by exponential decay; it is chosen before K, U or
t_lo. Equation (31) proves

    DeltaPi(tN,a)>=(g_F/4)N^(-4)I_2
       for t in J, c>=kappa, |z|>=Z.                 (32)

This covers Z<=|z|<=A log K and |z|>=A log K in one estimate,
for any A, without choosing A or taking an outer shadow asymptotic.
It is uniform up to fixed nonzero forward angles. The only logarithmic
source expansion used in this proof was the strictly subcritical inner
one in Section 4, where it controls a complete upper bound.

## 7. Bounded z: rebuild the finite-patch outer-pole crossing

Fix the Z just chosen. For |z|<=Z and t in J set

    a(t,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

For all large K these directions are defined and satisfy c>=kappa.
Equations (2),(16) give 2tN M_-<=2Z+1 and q<=Z/a_* at a
uniform threshold. Equations (25) and NE->0 give 2tN B_+<=1.
Thus (17),(23) imply the complete bounds

    N^4 integral exp(2tN a.Y_-)|a.n|W_-W_-^T ds_Y
                         <=C_-(Z)I_2,
    N^4 D_+(t,a)<=C_neg(Z)I_2,                        (33)

where one may take

    C_-(Z)=C_I exp(2Z+1)(1+Z/a_*),
    C_neg(Z)=C_bad exp(1)(1+Z/a_*)^2,
    C_Z=C_-(Z)+C_neg(Z).

These constants are fixed on ALL of J before the positive strip or
t_lo is chosen. The bounds do not require the outer full profile
to converge at or above its pole.

Choose u_p>0 so that, by (8) and t_p R=beta b_R,

    exp(2t_p R u)|A_R(u)|^2>=c_R/2 for u>=u_p.

Fix u_0>max(u_p,2Z/a_*+2). For a finite U>u_0+2 take a smooth
0<=chi_U<=1 supported in [u_0,U+1] and equal to one on [u_0+1,U].
Use it in BOTH outer shadow charts. They are disjoint at large K.
For fixed U, on both supports

    N(a.n)->u+z/t at the top, u-z/t at the bottom,
    tN a.Y_+ ->tR u+Rz at the top, tR u-Rz at the bottom,
    ds_Y=(R+o(1))du/N.                               (34)

All limits are uniform on J x [-Z,Z]. The geometry errors follow
from (2): NE^3->0 and the actual finite jets. In particular both
signed factors are strictly positive on the retained strips.

Let G_(K,U) denote N^4 times their cutoff pressure matrices added
together. The actual source limit (7) gives its trace limit. To
verify BOTH real phases, use the exact complex-square identity

    chi(B)=B_11-B_22+2iB_12,
    chi(W_+W_+^T)=w_+^2=exp(2iK d.Y_+)V_+^2.

On each chart the derivative in u of 2K d.Y_+ has magnitude
2N^2 rho_(K,+)cos(u/N)>=c N^2. After N^4 scaling the smooth
cutoff amplitude and its first derivative are uniformly bounded
on these fixed strips, by (6),(7),(34). Integration by parts gives
chi(G_(K,U))=O(N^(-2)) uniformly. It is done on each strip
separately; no cancellation or relative phase reset is assumed.
Consequently

    G_(K,U)(t,z)->g_U(t,z)I_2,                        (35)
    g_U(t,z)=R integral chi_U(u)exp(2tR u)
          [u cosh(2Rz)+(z/t)sinh(2Rz)]|A_R(u)|^2 du.

The factor R is half the trace after summing the two patches. For
example their full trace bracket before halving is
(u+z/t)exp(2Rz)+(u-z/t)exp(-2Rz). A real symmetric matrix has
smallest eigenvalue (tr B-|chi(B)|)/2, which proves the matrix
convergence rather than only a trace assertion.

For every real z, cosh(2Rz)>=1 and z sinh(2Rz)>=0. Thus

    g_U(t,z)>=g_U(t,0),
    g_U(t_p,0)>=(R c_R/4)[U^2-(u_0+1)^2].            (36)

The latter is a FINITE integral, not an evaluation of the complete
divergent profile at t_p. Choose finite U sufficiently large that
the last expression is at least 2(C_Z+2). Then choose

    h_Z=min(t_p/4,log(2)/(2R(U+1))),
    t_lo=t_p-h_Z.                                    (37)

It follows that a_*<t_lo<t_p and the loss
exp(-2R h_Z u) is at most a factor two over the entire cutoff.
The function g_U(t,0) is increasing in t since u>0 there. Hence

    g_U(t,z)>=C_Z+2,
       t_lo<=t<=T_hi, |z|<=Z.                       (38)

Choose K large enough that the matrix error in (35) is at most one.
The rest of the positive outer wall is positive semidefinite. Subtract
the FULL negative outer part and use the FULL inner absolute upper
bound (33). This gives

    N^4 DeltaPi(tN,a(t,z))
       >=G_(K,U)-N^4D_+
           -N^4 integral exp(2tN a.Y_-)|a.n|W_-W_-^T ds_Y
       >=I_2.                                       (39)

This proves the bounded-z crossing at the newly specified T_hi.
Every cutoff and its source order was fixed before the final threshold.

## 8. Transverse directions

Suppose |c|<=kappa. Then s>=sqrt(1-kappa^2). Equations (2),(14)
give a strict complete-inner height gap from the favored outer tangency:

    b_(+,f)-H_(K,-)(a)
       >=R sqrt(1-kappa^2)-1-(16/3)delta-C E
       >=epsilon/2                                  (40)

at a uniform threshold. For its numerical margin, use
sqrt(1-kappa^2)>=1-kappa^2, R kappa^2<=2epsilon/256,
and (16/3)delta<=epsilon/7500. The remaining O(E) term is eventually
smaller than the fixed surplus over epsilon/2.

Also b_(+,f)>=1/2 and, by (25),

    b_(+,f)-B_+(a)>=1/2                              (41)

after increasing the threshold: B_+<=(89/6)epsilon kappa+C E.
Here the asymptotic favored height is at least R sqrt(1-kappa^2)>1,
so the stated half-unit margin has ample fixed room.

Use the same fixed shadow cutoff chi supported in [1,2]. On it,
a.n=s cos(u/N)+c sin(u/N)>=1/2 at large K, also when c<0.
The unsigned Gram (3) gives a positive pressure contribution at least

    (g_chi/2)exp(2tN b_(+,f))N^(-3) I_2.

Bound the entire inner absolute matrix and entire negative outer
matrix using (11) and the full height gaps (40),(41). With
g_T=min(epsilon/2,1/2)>0,

    exp(-2tN b_(+,f))DeltaPi
       >=[(g_chi/2)N^(-3)-2M_0 exp(-2a_*g_T N)]I_2.

At a single uniform threshold the bracket is at least
(g_chi/4)N^(-3). Since b_(+,f)>=1/2, this proves

    DeltaPi(tN,a)>=(g_chi/4)N^(-4)I_2,
       |c|<=kappa, t in J.                            (42)

## 9. Backward directions with the original two real phases

Suppose c<=-kappa. We give a fixed illuminated patch construction
whose phase is uniformly nonstationary, including when a=-d.
Choose once small beta_0>0 satisfying

    beta_0<kappa/8,
    rho^*(1-cos(2beta_0))<r_0,
    r_0=min(g/8,rho_*/8,1/8)>0.

At normals R_(+beta_0)a and R_(-beta_0)a, the tangent components
d.T differ by a quantity of magnitude 2|d.a|sin(beta_0).
Therefore at least one of them has |d.T|>=kappa sin(beta_0).
Choose that sign; the choice affects only which of two predetermined
offset charts is retained. Take a fixed angular width

    0<w_0<min(beta_0/4,kappa sin(beta_0)/4).

On the resulting patch, since d.T is Lipschitz with constant one,

    |d.T|>=kappa sin(beta_0)/2,
    d.n<=-kappa/2, a.n>=1/2,
    a.Y_+>=H_(K,+)(a)-r_0.                            (43)

The second follows from beta_0+w_0<kappa/2, and the last from (15)
and beta_0+w_0<2beta_0. Choose a fixed smooth nonzero cutoff in
this width, translated to the selected center, with values in [0,1].
Its integral in ds_Y is bounded below by a fixed positive constant,
and its derivatives are uniformly bounded for every a and both choices.

Let B_a be its unweighted actual matrix integral chi_a W_+W_+^T ds_Y.
By the complete-current GO formula (5),

    tr B_a>=m_B>0                                   (44)

uniformly at large K: the leading modulus is 2|d.n|>=kappa
and the integrated error is O(K^(-1)). Its complex square equals
the integral of exp(2iK d.Y_+)[-4(d.n)^2+O(K^(-1))]chi_a.
In theta coordinates the leading phase derivative has magnitude
2K rho_(K,+)|d.T|>=K rho_*kappa sin(beta_0). The leading amplitude
and its first derivative are uniformly bounded, with compact support.
Integration by parts bounds the leading complex square by C/K.
The actual-current error also contributes C/K without differentiating
that error. Thus |chi(B_a)|<=m_B/2 at a uniform threshold, and

    B_a>=b_B I_2, b_B=m_B/4>0.                        (45)

The original physical exp(iK d.Y_+) is retained throughout. At a=-d
the support point itself has stationary phase, but the selected offset
patch in (43) has nonzero d.T; no assertion about a false uniform
first derivative at the support point is made.

The positive pressure of this patch is at least
(b_B/2)exp(2tN(H_(K,+)(a)-r_0))I_2. The entire inner wall lies
below H_(K,+)-g by (14), and the entire negative outer wall below
H_(K,+)-rho_* by (15). Using (11),

    exp(-2tN(H_(K,+)-r_0))DeltaPi
       >=[b_B/2-M_0 exp(-2tN(g-r_0))
                    -M_0 exp(-2tN(rho_*-r_0))]I_2.

Both gaps are fixed positive numbers. For every t in J and all
sufficiently large selected K the bracket is at least b_B/4.
Since H_(K,+)>=1 and r_0<=1/8, its removed exponential is at least
one. Hence

    DeltaPi(tN,a)>=(b_B/4)N^(-4)I_2,
       c<=-kappa, t in J.                             (46)

## 10. Uniform assembly and exact scope

All choices are now made in a noncircular order:

1. Fix the geometry, original k,d and entire balanced 459d sequence.
2. Fix the thresholds (12), J, the compact family for 209, the uniform
   curvature/support constants, kappa and the ordinary local cutoffs.
3. Prove the complete inner bound using a fixed D from (20), then a
   finite source expansion order. This fixes C_I independently of Z.
   The complete negative bound fixes C_bad independently of Z as well.
4. The favored local Gram fixes g_F. Choose Z from (31), then the
   bounded-z constants C_Z. Choose u_0,U,chi_U, then t_lo by (37).
5. The transverse and backward constants depend only on the preceding
   fixed data. Take K_0 to be the maximum of the finitely many uniform
   thresholds used in these estimates. No pointwise direction threshold
   is converted to a uniform one by an unsupported compactness argument.

For c>=kappa, (32) covers |z|>=Z and (39) covers |z|<=Z,
with the same closed boundary included in both. Equation (42) covers
the transverse sector, and (46) the backward sector. These cover every
unit direction, including all possible dependence of a on K and t.
With

    c_*=min(1,g_F/4,g_chi/4,b_B/4)>0,

we obtain DeltaPi>=c_*N^(-4)I_2 on [t_lo,T_hi] x S^1.
The exact conversion ds_x=L ds_Y and q_j=k w_j multiplies this
by k^2 L, giving (1).

The new comparison is across the outer pole and strictly past T_g,
while remaining strictly below the sufficient FULL inner threshold
T_delta. The actual inner and negative-outer upper bounds control
complete sources, not selected rays or unsigned differences. The
positive lower bounds retain both original real phases, by 459d or
the explicit complex-square estimates above. No two separately
divergent pressure lower bounds are subtracted. No infinite scalar
profile is evaluated outside its convergence interval.

This is one complete author proof attempt. Native verification has
not been requested or obtained for (1), and no internal new estimate
is promoted to a fact. It does not depend on the status of the separate
max2 all-angle subcritical gate. It makes no claim about the advisory
action-tail lower bound (L), global fixed shadow caps, t tending to
zero, unbounded t, all weights for one finite member, equality of full
far fields, or the fixed smooth-connected-obstacle uniqueness target.

The relevant historical discipline from R009/R017 and the reviewed
C093--C095 mechanisms is preserved: choose the actual source and roots
first, keep the two real phases and the complete adverse source, then
pay strict margins with one eventual threshold. No three-dimensional
formula, construction, or unverified historical assertion is a premise,
and no human-closed physical equal-data construction is reopened.

There is no mathematical computation, fresh external literature claim,
new actor, or fact_submit in this argument.

## intuition
Whole W19 critical-interval theorem, independently adopted unchanged in GM8bea95d14fdffea8 from author GM1dc84eca1fbc2b12. The complete mathematical statement and proof are the exact Section 1 and Sections 2–10 of the frozen author manuscript; no mathematical changes are made. Historical author-stage procedural status sentences retained verbatim at the end of the proof are provenance, not current authorization or verdict. Current TASK.md expressly authorizes this sole whole-theorem native submission. The proof retains the fixed SAME459d sequence, all directions, and the full prescribed [t_lo,T_hi] interval. The entire inner absolute upper bound and entire negative outer bound are subtracted from signed positive patches; all original incident phases are retained. The exact-action source input is used only as an upper bound. Direct external_refs is empty because every source estimate is consumed through the four declared accepted facts. This is auxiliary W progress, not the original uniqueness theorem.
