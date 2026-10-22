# W19 complete independent adoption — max2

Recorded 2026-10-21 19:28:33 UTC.
One complete UNVERIFIED proof attempt. No native gate is authorized.
The entire standalone statement and proof follow verbatim; the independent
audit and exact dependency/reference ledger follow that frozen body.
All source definitions, quantifiers, signed matrices and original phases
are retained. Independent adoption is not a verifier verdict.

<!-- BEGIN EXACT FROZEN AUTHOR MANUSCRIPT -->
# Full-angle comparison across the outer Airy pole

Worker max, continuation W19. Complete author proof candidate, UNVERIFIED.
TASK.md authorizes a proof attempt and report, and expressly forbids a gate.
No fact_submit is called. Internal estimates below belong to this one proof;
they are not independently accepted results.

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
<!-- END EXACT FROZEN AUTHOR MANUSCRIPT -->

# Independent adoption audit — worker max2

Status: COMPLETE INDEPENDENT ADOPTION AS ONE UNVERIFIED PROOF ATTEMPT.
No native verification is authorized or performed in this round. This
assessment does not create a fact, and none of the new internal estimates
is available as a verified predecessor. The complete frozen theorem and
proof are adopted without a mathematical edit.

## A. What has been adopted

The full statement in the embedded manuscript is retained. In particular,
epsilon=1/1000 and the already chosen 0<delta<=epsilon/40000 are fixed,
as are the original k,d, coefficient-one incident plane, and ONE entire
459d root sequence. Let N=K^(1/3), L=K/k, R=1+epsilon,
m_delta=1+96delta, r_b=1+2epsilon/3, and lambda be the stated Airy
constant. The same definitions
t_p=lambda R^(-2/3), T_g=lambda r_b^(-2/3),
T_delta=lambda m_delta^(-2/3), and T_hi=(T_g+T_delta)/2 are used.

The adopted assertion has ONE t_lo, c_*>0 and K_0 such that

    0<t_lo<t_p<T_g<T_hi<T_delta<lambda,
    P_+(tN/L,a)-P_-(tN/L,a)>=c_* k^2 L N^(-4) I_2

simultaneously for all selected K>=K_0, all t in [t_lo,T_hi],
and all unit directions a, including arbitrary a=a(K,t).
The lower endpoint is genuinely below the outer pole; the upper endpoint
is the prescribed midpoint, not a reduced interval. Neither a fixed-Z
restriction nor a sequence selected separately for different parameters
has been substituted.

The fixed PROBLEM remains the general smooth connected planar
single-plane-wave uniqueness problem. This auxiliary comparison concerns
independently solved actual fields. It does not assume or prove equality
of their complete far fields.

## B. Independent reconstruction of the carrying argument

### B1. Physical normalization and exact geometry

For u_j(y)=U_j(Ly), the rescaled wave number is K=kL and

    K^(-1)partial_nu u_j=(L/K)q_j=q_j/k=w_j.

Consequently the accepted current norms and the physical matrices use
the same actual source. Positive physical arclength is L ds_Y, and
Q(q_j)=k W_j, so the conversion of every pressure estimate is exactly
k^2 L. The material-to-exterior normal is n(theta), including in the
lower, oppositely oriented glancing coordinate.

The small-delta range is strictly inside 459d's allowed range.
The actual similarities eventually belong to the two-reference family,
with scale in [1/2,2], arbitrary rotations, and zero translation.
No uniformity over a changing general shape class is needed.

I checked the threshold order directly: 96delta<=96epsilon/40000
<2epsilon/3<epsilon implies 1<m_delta<r_b<R. Strict decrease of
x^(-2/3) gives the required chain. Thus both margins
Delta=T_delta-T_hi and lambda-T_hi are fixed strictly positive numbers.

Differentiating the actual inner support yields exactly

    rho_(K,-)(theta)
      =1+delta[5sin(2theta+2psi_K)
                 -28sin(4theta+4psi_K)-63sin(6theta+6psi_K)]
      <=1+96delta.

There is no inner scale factor. On each of the two shadow paths,
lambda integral rho^(-2/3)ds_Y is at least T_delta times that
path's length. Taking the minimum after applying this to BOTH paths
gives Gamma_->=T_delta ell_-. No equality between the path minimizing
action and the path minimizing length is assumed.

The inequalities h>=1 and |p|<=16/3 give the support gap epsilon/2
after the uniform O(E) perturbations are paid. For h>=1, write
h-1=C^4[89/24-(81/40)C^2]; the bracket is positive for |C|<=1.
The inner bound follows by summing the three coefficient moduli.
From the support point with normal a, integration of -rho sin v
over either shorter normal-angle path gives

    rho_*(1-a.n)<=H_K(a)-a.Y<=rho^*(1-a.n).

This controls the entire negative-normal wall, not only a local cap.
The reference number T_g is used only in the displayed threshold
definitions. No unaccepted global action geometry is a premise.

### B2. The entire inner matrix, with no surviving K loss

Fix J=[a_*,T_hi], a_*=t_p/2, and the stated kappa>0.
For c=a.d>=kappa set s=|a.e|, q=Ns,
d_N=N^(-4)(1+q), and M_- equal to the larger of the two ACTUAL
incident-tangency projections. The positive semidefinite absolute
inner matrix is bounded by its trace.

Near either illuminated tangency, the projection derivative into
illumination is rho(-c cos v +/- s sin v). On v<=kappa/4 it is
at most -rho_*kappa/2. The current bound is C(v+N^(-1));
the signed-factor modulus is at most s+v. With u=Nv the integral is

    <=C exp(2tN M_-) N^(-4)
       integral_0^infinity (q+u)(1+u)^2 exp(-a_*rho_*kappa u)du
    <=C exp(2tN M_-) d_N.

The remaining illuminated arc has no interior projection maximum:
the unique maximum n=a is in shadow, while n=-a is a minimum.
Its two truncated endpoints already lie a fixed distance below M_-.
The complete-wall norm therefore pays this whole remainder
exponentially, uniformly even when c=kappa.

For every shadow point follow the shorter arclength path. Since |a|=1,

    a.Y_-<=M_-+ell_-,
    Gamma_- -t(a.Y_--M_-)>=(T_delta-T_hi)ell_-.

This argument keeps the actual endpoint normalization and never
replaces it by a reference endpoint plus a growing angular loss.
On ell_->D log K/N, accepted209(A) gives, after division by the
desired exp(2tN M_-)d_N,

    <=C K^(P+4/3-2Delta D).

The fixed choice 2Delta D>P+4/3+2 makes this at most C K^(-2).
The entire actual current, including both propagation paths and their
interference, occurs in this estimate. The logarithmic improvement
in 209 is not needed.

On the complementary two charts u<=D'log K, D' is fixed first.
Only then is a sufficiently high finite expansion order chosen.
Accepted4a Section 2.4 supplies additive bounds on a compact initial
part and a relative bound on the nonzero first-pole part. Its radius
is r_-=1, so beta b_1=lambda. Consequently N|w_-|<=C on the initial
part and <=C exp(-lambda u) on the rest, including all higher terms
and the additive remainder.

For all forward directions the projection exponent relative to the
actual endpoint is t c u+O(Eu+u^2/N). The error tends uniformly to zero
on the fixed logarithmic width. The remaining trace is bounded by

    C exp(2tN M_-) d_N
        [1+integral_(u_0)^infinity
                   (1+u)exp(-2(lambda-T_hi)u)du].

The integral is finite. Thus equation (17) has a constant C_I independent
of a,t,K and of every later Z,U,t_lo. All wall pieces have been covered.
The polynomial cost in 209 has already been absorbed here; it is not
hidden in C_I.

### B3. The whole negative outer wall

For any direction, parameterize the complete half-wall a.n<0 by
v in (0,pi), starting where its tangent is -a. Then

    a.n=-sin v,     partial_v(a.Y_+)=-rho_(K,+)cos v.

Its only interior critical point is a minimum. Therefore B_+ is
the larger of its two endpoint projections. On each end quarter,
the drop is at least rho_*sin v>=(2rho_*/pi)v in the inward distance.
Every point in the middle half is below B_+-rho_*/sqrt(2).

At an endpoint, |d.n|=s. At distance v, |d.n|<=s+v.
The GLOBAL algebraic actual-source estimate, on illumination and shadow
alike, gives |w_+|<=C(s+v+N^(-1)). Since sin v<=v, the normalized
endpoint trace is bounded by

    C integral_0^(pi/4) exp(-c_0Nv)v(s+v+N^(-1))^2dv
    <=C N^(-4) integral_0^infinity
                       exp(-c_0u)u(q+u+1)^2du.

The last integral equals

    (q+1)^2/c_0^2+4(q+1)/c_0^3+6/c_0^4.

This is bounded by a fixed constant times (1+q)^2.
The full middle trace is exponentially small by the complete-wall norm.
Hence (23) bounds the entire negative matrix with exactly
exp(2tN B_+)N^(-4)(1+q)^2. This argument does not appeal to an infinite
outer Airy profile above its convergence threshold.

At a.n=0, cos^2(theta)=s^2 and |sin(theta)|=|c|.
The support contribution H(a.n) vanishes there. Direct differentiation
gives

    |epsilon h'|
      =epsilon s^3|c|[89/6-(243/20)s^2]
      <=(89/6)epsilon s^3|c|.

The bracket's minimum on [0,1] is positive. The actual support derivative
differs uniformly by O(E), giving (25). These computations justify both
the negative-wall power of N and its required height bound.

### B4. Favored signed patch, both actual endpoints, and all growing z

For a.e with sign h_f, use the fixed outer shadow strip 1<=u<=2.
There a.n=c sin(u/N)+s cos(u/N)>=(kappa/2)(s+N^(-1)).
The factor is positive BEFORE applying the unsigned accepted459d Gram.
Multiplying that N^(-3) bound yields precisely
g_F exp(2tN b_(+,f))d_N I_2.

I checked the endpoint comparison with the maximum of BOTH inner heights.
The favored outer-minus-inner vertical separation is epsilon+O(E),
and its longitudinal error is O(E^2). The unfavored inner height minus
the favored one is at most

    -s(2+O(E))+C E^2.

Therefore reversal is allowed, but costs only C E^2. This gives

    b_(+,f)-M_->=(epsilon-CE)s-CE^2,
    b_(+,f)>=Rs-CsE-CE^3.

When |z|=tNs>=1, s>=1/(T_hi N). Thus E^2/s<=T_hi N E^2
and E/s<=T_hi N E both vanish uniformly. Since
R-(89/6)epsilon>1/2, one threshold gives both height gaps (30).
Also exp(2tN b_(+,f))>=1/2 uniformly, even if s=0.

The valid matrix subtraction is retained positive outer pressure,
minus the ENTIRE negative outer matrix, minus the ENTIRE absolute
inner matrix. After division by exp(2tN b_(+,f))d_N the adverse terms are

    C_I exp(-epsilon|z|)
      +C_bad(1+|z|/a_*)exp(-|z|).

The extra (1+q) from the negative wall has been retained, with
q=|z|/t<=|z|/a_*. No K power remains. The same fixed Z can therefore
handle every |z|>=Z, including log log K or any slower divergent
sequence. It also handles fixed nonzero forward angles. A separate
logarithmic-angular transition estimate is not being assumed.

### B5. Bounded z, the original complex square, and the finite pole strip

Once that Z is fixed, (17) and (23) yield C_Z on the ENTIRE interval J.
Here 2tN M_-<=2Z+1, q<=Z/a_*, and 2tN B_+<=1 uniformly
for |z|<=Z. The last estimate follows from s<=Z/(a_*N):
the support term multiplied by N is O_Z(N^(-2)), and NE tends to zero.
No adverse constant depends on U or the later choice of t_lo.

The accepted pole coefficient is
c_R=1/[b_R^2 Ai'(-a_1)^2]>0, with t_p R=beta b_R.
Choose u_0 as stated so that both signed normal factors are positive
on the retained strips. For any fixed finite U, both strips satisfy

    N(a.n)->u +/- z/t,
    tN a.Y_+ ->tR u +/- Rz,
    ds_Y ->R du/N.

The plus and minus signs refer to the upper and lower tangency; both
arclength measures are positive. They are disjoint at sufficiently
large K, because U is fixed. All actual endpoint errors are included:
N E^3 tends to zero longitudinally and the transverse errors are O(E).

For each strip separately, the scaled complex-square amplitude is

    chi_U exp(2tN a.Y_+) [N(a.n)] [NV_+]^2 rho_(K,+).

Its amplitude and first u derivative are bounded on fixed supports.
The ORIGINAL phase is 2K d.Y_+, whose first u derivative has modulus
at least cN^2 and whose second derivative is O(N).
Integration by parts therefore gives O(N^(-2)) uniformly.
No derivative in K or in the selected roots is used. No phase relation
between the two strips or between the two obstacles is imposed.

Halving the sum of their trace limits gives exactly

    R integral chi_U exp(2tRu)
        [u cosh(2Rz)+(z/t)sinh(2Rz)]|A_R(u)|^2du.

This checks the factor R and the signed z/t term. The eigenvalue formula
(tr B-|chi(B)|)/2 proves the full matrix limit, not merely a trace limit.

Since cosh(2Rz)>=1 and z sinh(2Rz)>=0, the minimum is bounded below
by the z=0 integral. At t_p it is at least
(Rc_R/4)[U^2-(u_0+1)^2], which tends to infinity through FINITE
cutoffs. Choose U to dominate 2(C_Z+2), then set
h_Z=min(t_p/4,log(2)/(2R(U+1))) and t_lo=t_p-h_Z.
The attenuation on the whole cutoff is at most a factor two.
This proves the required lower bound uniformly from t_lo to T_hi.
The final finite matrix error costs at most one, leaving (39) after
both entire adverse matrices are subtracted.

The order is C_Z, then U, then t_lo, then K. Large finite constants,
including a potentially very large U, introduce no circular limit.
No infinite profile is evaluated at or above the pole.

### B6. Transverse directions and the backward endpoint a=-d

When |c|<=kappa, s>=sqrt(1-kappa^2).
Because R kappa^2<=2epsilon/256 and
(16/3)delta<=epsilon/7500, the favored actual outer tangency
exceeds the ENTIRE inner support by at least epsilon/2 for large K.
It exceeds the whole negative-outer height by at least 1/2.
The same fixed glancing cutoff has a.n>=1/2, even for c<0 in this
sector. Its accepted two-phase Gram has scale N^(-3). Both adverse
matrices are exponentially smaller by the complete-wall norm.
This proves (42) uniformly across c=0 and at both closed boundaries.

For c<=-kappa, the two fixed-offset normals R_(+beta_0)a and
R_(-beta_0)a have tangent projections differing by magnitude
2|c|sin(beta_0). At least one has |d.T|>=kappa sin(beta_0).
The fixed width w_0 retains this derivative with a fixed positive
margin, along with d.n<=-kappa/2, a.n>=1/2 and height loss <=r_0.
The better-offset selection can jump with a; no a derivative is
ever taken, and both translated cutoffs have the same spatial bounds.

On this unweighted patch, the actual GO modulus gives a positive
trace bound. Its original complex square has leading amplitude
-4(d.n)^2 times exp(2iK d.Y_+). The phase derivative is bounded
away from zero by a fixed multiple of K. The leading integral is
O(K^(-1)) by integration by parts; the actual GO error is integrated
in modulus as O(K^(-1)), without differentiating that error.
Thus the patch has a uniformly positive two-real-phase Gram.
Only afterwards is its pressure weight bounded below pointwise.

The complete inner support and the complete negative outer support
are separated from the retained patch by the fixed gaps g-r_0>0
and rho_*-r_0>0. The full norms pay both adverse matrices uniformly.
At a=-d the support point itself is stationary, but the chosen offset
is not. Consequently (46) genuinely includes that direction.

### B7. One uniform threshold and every angular overlap

The geometry, sequence and J are fixed first. The inner margin fixes
D,D' and the finite source order, and hence C_I. The negative-wall
calculation fixes C_bad. The fixed signed glancing patch fixes g_F.
These constants fix Z, which fixes C_Z,u_0,U,chi_U and then t_lo.
The transverse and backward constants are fixed independently of K.

Each estimate is already uniform on its closed parameter set before
the thresholds are combined. Taking their finite maximum discards
only a prefix of the SAME sequence. The forward decomposition
|z|<=Z and |z|>=Z overlaps at equality. The transverse sector overlaps
the forward and backward sectors at c=+/-kappa. Bounded forward z
is represented exactly by the positive square root in a(t,z).
Thus the whole unit circle and every direction sequence are covered.

Taking c_*=min(1,g_F/4,g_chi/4,b_B/4) and restoring k^2 L proves
precisely the complete asserted lower bound, conditional only on
acceptance of this one full candidate. No additional new lemma is
promoted separately.

## C. Exact predecessor and external-reference ledger

Direct proposed predecessors are EXACTLY:

| fact_id | Accepted content actually consumed | Scope check |
| --- | --- | --- |
| 459d8bd60c5aab79 | The fixed balanced roots and strict nesting; exact laboratory supports; O(E^3)/O(E^2) longitudinal endpoint heights; finite jets; actual local unsigned two-real-phase Gram. | Full statement and proof Sections F/G read. The Gram is used only on fixed cutoffs, for a fixed finite t interval, after the signed normal has been proved positive. |
| 4a6b18fc73ef4082 | Its accepted proof Sections 2.1–2.4 and 3: complete-current finite-order expansion, global envelope, illuminated GO, exact normalized compact Airy current and its derivatives, fixed logarithmic strip transfer. Sections 5 and 7 provide the first-pole coefficient. | Full statement and proof lines 1–344, 422–491 and 565–633 read. No conditional full-profile transfer is extrapolated to the pole or to growing angles. |
| 209e370a8eed8fc1 | Actual-current clause (A), with A_0=1, scales [1/2,2], both reference bodies, rotations and zero translation: integral exp(2N Gamma)|w|^2<=C K^P, P=5/3+2Gamma_*. | Full accepted statement read. Only this upper bound is used; its arbitrary-forcing inverse is not used and no lower bound is inferred. The fetched proof was not independently re-audited wholesale. |
| 51d952a7eaff5c6e | Uniform complete-wall L2 current upper bound; compatible actual illuminated GO and similarity normalization. | Full statement and proof lines 1–142 and 335–360 read. Its exponential cap lower bound and eventual physical tail are not used in this proof. |

These are accepted facts, not GM claims. Their immediate native edges are:
459d -> f6548348a72fbee7;
4a -> 459d and 0cd40f0fda527b7d;
209 -> 0cd40f0fda527b7d and 51d;
51d -> no graph predecessor.
This records their existing provenance without adding direct dependencies.

Direct newly imported external results: NONE.
The structured direct external_refs list is [].
All source inputs above are consumed through their accepted fact IDs,
including the explicitly identified internal estimates of those accepted
proofs. No new primary paper or arXiv theorem is being cited independently.

For exact provenance, the companion JSON ledger and the verbatim JSON
included in this adoption contain all native external_refs metadata of
these four facts. The ER06/ER09 actual-current statements and DGS07
normalization/expansion are inherited through 459d/4a/51d; DLMF Airy
and Hankel data are inherited at their accepted scope. Lin–Zhu local
regularity is part of 51d's upstream proof, and Toth–Zelditch is explicitly
scope comparison only there. Neither is newly applied here.
Native metadata describing an earlier author's/adopter's paper reading
is preserved as provenance; it does not claim that this round reread
those primary papers. No invented arXiv identifier or new Matlas claim
has been added.

Accepted842659e279146cc0 was read only to confirm a possible future
overlap; it is NOT a direct predecessor. The W16/W17 GM mechanisms are
attribution, rebuilt internally here. The author audit and the complete
independent advisory audit are advice, not correctness premises.
The geometry screen is not a premise and no global-source construction
is imported.

## D. Independent reading, version binding, and history

The complete 744-line author manuscript was read in contiguous pieces.
The full 208-line author audit and all 525 lines of
literature/notes/full_angle_critical_complete_audit.md were read.
The advisory audit's conclusion was checked against the proof itself,
rather than adopted as a verdict.

The author's 1089-line report is fully accounted for. Its unique
preamble/recommendation lines 1–134 and separator were read. Its lines
135–878 equal the completely read manuscript byte for byte; lines
882–1089 equal the completely read author audit byte for byte.
GM1dc84eca1fbc2b12 was fetched through gm_get. Its evidence is exactly
the same 30742-character manuscript, including terminal newline; its
status is unverified and fact_id is null.

Bindings of the untouched sources:

| Object | SHA256 |
| --- | --- |
| Current TASK.md | d359c5e528712665934ecf53a78683ca6cc82c9e8ab42263b6b8f5261cd237ee |
| Author manuscript | 826cad1a4f59bc5501d37bd6f2de779f339281257356035585ab3d9f2020af2a |
| Author audit | 99b31e21b64dd3a8d82d2834795e3fa49f695ff738737d4569edef572eaba807 |
| Author report 20261021T190130Z.md | 6729d89b3d06eb098b0250d716c981c1eb25a676441d137076e9056cd07ba765 |
| Independent advisory audit | a441c7b22a9f9c5fc5f0510ec0b77ab2efb7c1dfa634c374470b90a4d5927770 |

The fixed PROBLEM, current expert_guidance/GUIDANCE.md, assigned TASK,
own recent local notes/events, targeted GM searches including verifier
outcomes, and fact_search were consulted before the audit.
The history-preservation README and USER_CONTEXT were read, and the
planar_positive_history_coverage index was used at the R009/R017 and
full-source scopes. The complete C093_C095_MECHANISM_REUSE card was read
at literature/notes/C093_C095_MECHANISM_REUSE.md. Two initially guessed
locations for that card did not exist; no directory or private-memory
scan was used to resolve them.

The high-confidence historical mechanisms are retained at their proper
scope. R009/R017 require the original complete source, fixed roots,
two real phases and full adverse terms. C093–C095 supply the positive
methodological lesson of one actual configuration with the complete
response and joint strict margins before choosing an eventual threshold.
Here the 459d sequence is fixed first and each entire signed response
is paid. No three-dimensional torus/kernel formula is imported; no old
corpus is reproved or downgraded; no physical equal-data construction
is reopened.

## E. Exact change ledger against the frozen author

- Mathematical statement changes: NONE.
- Mathematical proof changes: NONE.
- Added or removed theorem clauses, weight intervals, directions,
  signed terms, source contributions, endpoint heights or phases: NONE.
- Added, removed or replaced direct predecessors: NONE.
- New direct external references: NONE.
- Root, geometry or incident-source reselection: NONE.
- Frozen author/source/report edits: NONE.

The full embedded 744-line body is byte-for-byte the frozen manuscript.
Its introductory and closing author-level status language is retained
as part of that historical body. The independent adoption status, audit,
scope/reading ledger and inherited-reference JSON are newly added
outside the frozen body. They do not alter it. The source's internal
equation numbers (1)–(46) remain unchanged.

No necessary same-unit repair was found. In particular the CE^2 endpoint
reversal term, (1+q)^2 negative-wall factor, whole two-path inner tail,
original complex-square estimates and all sector overlaps are retained.

## F. Recommendation and first unaccepted step

Route worth continuing: YES.

The bounded assignment is complete as an independently adopted whole
proof attempt. The first unaccepted mathematical statement is the full
W19 theorem itself. Main may allocate its next authorized whole-candidate
native gate, retaining the complete statement, proof, four direct
predecessors and source scopes. This round does not reserve, invoke or
implicitly authorize that gate.

Once the whole result has been accepted, choose a fixed T_mid strictly
between t_lo and t_p. The accepted compact-subcritical842 statement
would then give a finite overlap [t_lo,T_mid] on the same selected roots.
Combining finitely many thresholds would be legitimate. This is only
the conditional downstream use, not a new adopted premise or an
all-weight theorem for one finite member.

The larger-weight actual-source lower comparison remains a separate
obligation. Exact-action209 is an upper/error input and does not supply
that missing lower bound. The low-Airy bridge, the local-source gate,
global-source constructions and the main uniqueness routes retain their
separate status. The fixed original uniqueness theorem remains open.

No fact_submit, mathematical computation, new actor, Goal/model/account
change, external message or source-file modification occurred.
Stop for main after the required timestamped complete report and
explicit no-gate handoff; no autonomous successor is taken.

## Exact inherited-reference metadata

The following JSON is the complete companion dependency ledger. Its
inherited provenance notes are quoted metadata, not claims of fresh
primary-paper reading in this round.

```json
{
  "status": "independent adoption, unverified; no fact_submit authorized or performed",
  "source_gm": "1dc84eca1fbc2b12",
  "source_manuscript_sha256": "826cad1a4f59bc5501d37bd6f2de779f339281257356035585ab3d9f2020af2a",
  "direct_predecessors": [
    "459d8bd60c5aab79",
    "4a6b18fc73ef4082",
    "209e370a8eed8fc1",
    "51d952a7eaff5c6e"
  ],
  "direct_external_refs": [],
  "inherited_native_metadata": [
    {
      "fact_id": "459d8bd60c5aab79",
      "predecessors": [
        "f6548348a72fbee7"
      ],
      "external_refs": [
        {
          "key": "ER06-ER09-direction-uniform-current",
          "authors": [
            "Fatih Ecevit",
            "Fernando Reitich"
          ],
          "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case",
          "year": 2009,
          "doi": "10.1007/s00211-009-0249-z",
          "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.",
          "preprint": "MPI-MiS 137/2006",
          "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"
        },
        {
          "key": "DGS07-Airy-current-global-extension",
          "authors": [
            "Victor Dominguez",
            "Ivan G. Graham",
            "Valery P. Smyshlyaev"
          ],
          "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering",
          "year": 2007,
          "doi": "10.1007/s00211-007-0071-4",
          "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.",
          "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"
        }
      ]
    },
    {
      "fact_id": "4a6b18fc73ef4082",
      "predecessors": [
        "459d8bd60c5aab79",
        "0cd40f0fda527b7d"
      ],
      "external_refs": [
        {
          "key": "ER06",
          "authors": [
            "Fatih Ecevit",
            "Fernando Reitich"
          ],
          "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case",
          "year": 2006,
          "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.",
          "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.",
          "paper_id": "MPI-MiS Preprint 137/2006",
          "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)",
          "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"
        },
        {
          "key": "ER09",
          "authors": [
            "Fatih Ecevit",
            "Fernando Reitich"
          ],
          "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case",
          "year": 2009,
          "doi": "10.1007/s00211-009-0249-z",
          "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.",
          "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.",
          "paper_id": "DOI:10.1007/s00211-009-0249-z",
          "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)",
          "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"
        },
        {
          "key": "DGS07",
          "authors": [
            "Victor Dominguez",
            "Ivan G. Graham",
            "Valery P. Smyshlyaev"
          ],
          "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering",
          "year": 2007,
          "doi": "10.1007/s00211-007-0071-4",
          "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.",
          "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.",
          "paper_id": "DOI:10.1007/s00211-007-0071-4",
          "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004",
          "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)",
          "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"
        },
        {
          "key": "DLMF9",
          "authors": [
            "NIST Digital Library of Mathematical Functions"
          ],
          "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros",
          "year": 2026,
          "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.",
          "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.",
          "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC",
          "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)",
          "url": "https://dlmf.nist.gov/9.7",
          "urls": [
            "https://dlmf.nist.gov/9.2",
            "https://dlmf.nist.gov/9.7",
            "https://dlmf.nist.gov/9.9"
          ]
        },
        {
          "key": "DLMF10",
          "authors": [
            "NIST Digital Library of Mathematical Functions"
          ],
          "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument",
          "year": 2026,
          "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.",
          "grounding": "Exact current NIST primary derivative and asymptotic formulas read.",
          "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC",
          "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions",
          "url": "https://dlmf.nist.gov/10.17",
          "urls": [
            "https://dlmf.nist.gov/10.6",
            "https://dlmf.nist.gov/10.17"
          ]
        }
      ]
    },
    {
      "fact_id": "209e370a8eed8fc1",
      "predecessors": [
        "0cd40f0fda527b7d",
        "51d952a7eaff5c6e"
      ],
      "external_refs": [
        {
          "key": "DLMF-Airy",
          "authors": [
            "NIST Digital Library of Mathematical Functions"
          ],
          "title": "Airy and Related Functions",
          "year": 2026,
          "cited_for": "Ai''(x)=x Ai(x); the largest real zero is negative and Ai has no zero to its right; the positive-real-axis asymptotic fixes its sign. The complete imported statements and the internal ground-state proof of the Dirichlet Airy inequality are in manuscript section 1.3.",
          "grounding": "Baseline max3 provenance is preserved in GMde9202e8570e7519. Independent adopter max directly read DLMF 9.2.1, 9.9(i), 9.7.1 and 9.7.5 on 2026-10-21 UTC. DLMF's first Airy zero is negative; the theorem's a_1 is its positive magnitude. DLMF is not an arXiv paper; no arXiv identifier is inferred.",
          "paper_id": "DLMF Chapter 9",
          "theorem_id": "9.2.1; 9.9(i); 9.7.5",
          "urls": [
            "https://dlmf.nist.gov/9.2#E1",
            "https://dlmf.nist.gov/9.9#i",
            "https://dlmf.nist.gov/9.7#E5"
          ]
        },
        {
          "key": "DLMF-Hankel",
          "authors": [
            "NIST Digital Library of Mathematical Functions"
          ],
          "title": "Bessel Functions: Asymptotic Expansions for Large Argument",
          "year": 2026,
          "cited_for": "Fixed-order outgoing H_0^(1) and its first derivative have leading terms (2/(pi z))^(1/2)exp(i(z-pi/4)) and i times that expression, with relative O(|z|^-1) remainder uniformly on 0<=arg z<=pi/3. The full formulas, branch, sector and application to every actual source point appear in manuscript section 5.",
          "grounding": "Baseline max3 recorded a targeted search_arxiv_theorems hit arXiv2207.04685 Lemma3.2, which is not imported. Independent adopter max directly read DLMF 10.17.2, 10.17.5, 10.17.7, 10.17.11 and 10.17.13--15 on 2026-10-21 UTC, including the correction effective with DLMF1.0.10 to the variation in the exponential in 10.17.14. The added Cauchy argument derives the first derivative bound from the same fixed-sector remainder; no new paper or spectral theorem is used.",
          "paper_id": "DLMF Chapter 10",
          "theorem_id": "10.17.2; 10.17.5; 10.17.7; 10.17.11; 10.17.13-15",
          "urls": [
            "https://dlmf.nist.gov/10.17#E5",
            "https://dlmf.nist.gov/10.17#E11",
            "https://dlmf.nist.gov/10.17#iv"
          ]
        }
      ]
    },
    {
      "fact_id": "51d952a7eaff5c6e",
      "predecessors": [],
      "external_refs": [
        {
          "key": "ER06",
          "authors": [
            "Fatih Ecevit",
            "Fernando Reitich"
          ],
          "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case",
          "year": 2006,
          "cited_for": "Theorem 2.1, (2.12)-(2.13), with incident direction alpha explicit: smooth joint coefficients on S^1 times the complete fixed wall and the uniform remainder. The P=Q=0 case yields the global O(K) current bound and the uniform illuminated expansion after identifying its leading coefficient in DGS07/ER09. The exact preprint was read together with the published revision. Matlas search did not return this non-arXiv result; source and bibliographic record were checked directly.",
          "paper_id": "MPI-MiS preprint 137/2006",
          "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"
        },
        {
          "key": "ER09",
          "authors": [
            "Fatih Ecevit",
            "Fernando Reitich"
          ],
          "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case",
          "year": 2009,
          "doi": "10.1007/s00211-009-0249-z",
          "cited_for": "Theorem 2.1, Corollary 2.1 and Theorem 3.3 (3.43) with m=0: the actual normal-current expansion and illuminated leading coefficient 2i alpha dot nu after division by K. Read definitions (2.5)-(2.7), the physical-source and integral-equation scope at pp.277-282, and the m=0 statement. No multiple-reflection estimate or nonresonance assumption is used. Direction uniformity is retained in the explicit ER06 formulation."
        },
        {
          "key": "DGS07",
          "authors": [
            "Victor Dominguez",
            "Ivan G. Graham",
            "Valery P. Smyshlyaev"
          ],
          "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering",
          "year": 2007,
          "doi": "10.1007/s00211-007-0071-4",
          "cited_for": "Section 5, Theorem 5.4 n=0 and (5.13)-(5.15) with proof: uniform boundedness of the normalized actual source and its leading illuminated coefficient. The complete global extension and source normalization were read. No relative creeping-wave estimate is imported."
        },
        {
          "key": "LZ20-local",
          "authors": [
            "Fanghua Lin",
            "Jiuyi Zhu"
          ],
          "title": "Upper bounds of nodal sets for eigenfunctions of eigenvalue problems",
          "arxiv": "2005.04079v3",
          "year": 2020,
          "cited_for": "Proof of Proposition 1, local parameter-free analytic boundary extension step (2.3)-(2.7), especially (2.6), pp.5-6, and Remark 1 p.7 including Laplace Dirichlet problems. Only the local analytic regularity estimate is used. The proof gives the explicit cylindrical Fermi-coordinate three-dimensional second-order operator, its analytic coefficient bounds, uniform ellipticity, Dirichlet complementing condition, and artificial-boundary separation. The global eigenfunction theorem is not applied to an exterior solution. Matlas exact-statement search returned Proposition 1; primary arXiv page confirmed v3 is latest."
        },
        {
          "key": "TZ07-scope-only",
          "authors": [
            "John A. Toth",
            "Steve Zelditch"
          ],
          "title": "Counting Nodal Lines Which Touch the Boundary of an Analytic Domain",
          "arxiv": "0710.0101v4",
          "year": 2007,
          "cited_for": "Scope comparison only, not a mathematical premise: Section 6 Lemma 14 and Section 7 concern complexified Cauchy data of bounded-domain eigenfunctions. Their Volterra proof and boundary normalizations were read; no eigenfunction bound is imported into exterior scattering. The primary arXiv page confirmed v4 is latest."
        }
      ]
    }
  ],
  "not_predecessors": [
    "842659e279146cc0",
    "GM1dc84eca1fbc2b12",
    "GM7c30b91bb269917c",
    "GMff7cc0e47ccb8949",
    "W19_author_audit.md",
    "full_angle_critical_complete_audit.md",
    "effective_action_geometry_screen.md"
  ],
  "scope_note": "Inherited metadata is copied from accepted facts for provenance, not newly imported external premises. Earlier reading/grounding statements in it refer to their original rounds."
}
```
