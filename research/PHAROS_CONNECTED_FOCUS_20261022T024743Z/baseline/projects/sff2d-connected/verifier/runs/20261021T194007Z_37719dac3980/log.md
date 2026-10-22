started_at_utc: 2026-10-21T19:40:07.602253+00:00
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
session id: 01a15ffa-67fd-7cf2-88de-41d91b010e03
--------
user
Run_id: 20261021T194007Z_37719dac3980. Statement: ## 1. Statement and fixed physical sequence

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

. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json.
codex
I’ll use the three required verification skills, check the cited facts and their hypotheses, then write the verdict to the requested JSON file.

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
/bin/bash -lc 'cat ../fact_graph/facts/51d952a7eaff5c6e.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat ../fact_graph/facts/459d8bd60c5aab79.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)

### B. The exact external current input and its scope

Only two fixed planar bodies are used. For a fixed smooth strictly
convex body B with everywhere positive curvature, let (q_B(κ,α,x))
be the actual outgoing Dirichlet total-field normal derivative for
the coefficient-one plane wave (e^{i\kappa\alpha\cdot x}), and put

    V_B(κ,α,x)=κ^(-1) exp(-iκα·x) q_B(κ,α,x).

The source result used is Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), in its incidence-direction-explicit form; the
published source is *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*,
Numer. Math. 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
Theorem 2.1 and Corollary 2.1. Its global planar extension and illuminated
normalization are read in Domínguez--Graham--Smyshlyaev, *A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering*, Numer. Math. 106 (2007), 471--510, DOI
10.1007/s00211-007-0071-4, Theorem 5.1, Corollary 5.3, and the full proof
on pp.493--498, in particular (5.13)--(5.15).

The complete portion used, in the preceding normalization, is the following
conservative form of the planar expansion. For nonnegative integers P,Q,m,
and κ>=1,

    V_B = Σ_(p=0)^P Σ_(q=0)^Q
        κ^(-1/3-2p/3-q) b_pq(α,x) Ψ^(p)(κ^(1/3)Z(α,x))
        + R_PQ,
    |∂_s^m R_PQ| <= C_PQm (1+κ)^[-μ_PQ+m/3],
    μ_PQ=min{2(P+1)/3,Q+1}.                              (11)

Here s is arclength on the fixed B. Constants are uniform in α and x;
the coefficients are smooth on this compact parameter set. This is the
normalized remainder in DGS07 Corollary 5.3 (5.7)--(5.8). ER06 Theorem
2.1 retains α explicitly in b_pq, Z and the current remainder, with
constants independent of α. Its stronger printed remainder is not needed
here. ER09 Theorem 2.1, Corollary 2.1 and Remark 2.1 give a published
symbol formulation consistent with the weaker bound (11).

The planar global extension in DGS07 is a matching construction, not
an extra shape theorem. On the illuminated overlap it imposes (5.15),
beginning with d_0=a_0 b_00 Z and d_0=2iα·ν, and then uses smooth
cutoffs. On a fixed body the overlaps can be chosen in normal angle
relative to α. They stay a fixed distance from glancing, so Z stays
bounded away from zero there; compactness of α in S^1 bounds the
smooth coefficients and the divisions in that matching construction.
In deep shadow any smooth continuation of the coefficients is allowed,
since the exact current and the Airy terms have arbitrary algebraic
decay on compact shadow subsets. These are the incidence-uniform
fixed-body estimates stated by ER06, read with the published planar
extension and the positive-curvature assumption of ER09.

The function Z has simple
zeros at the two glancing points, is positive on α·ν<0 and negative
on α·ν>0. The entire function Ψ has a differentiable asymptotic
expansion (a_0 z+a_1z^{-2}+a_2z^{-5}+\cdots) at positive infinity,
with (a_0\ne0), and decays faster than any power with its derivatives
at negative infinity. The exact leading illuminated coefficient is
2iα·ν. Thus (a_0b_{00}Z=2i\alpha\cdot\nu) on the illuminated
side. On fixed compact illuminated subsets the expansion is a classical
inverse-κ expansion with all fixed arclength derivatives, starting with
2iα·ν. On fixed compact shadow subsets it is smaller than every
power of κ, again with all fixed arclength derivatives.

The preprint discusses a simple integral equation away from its interior
resonances. That is not a physical hypothesis here: ER09 pp.277--278
defines the actual exterior field and provides the combined-field
equation (2.6); the asymptotic source comes from the exterior Dirichlet
construction. The outward normal, incident coefficient and dimension
therefore agree with those in the statement for every positive κ.

No assertion of uniformity over changing shapes is imported. Rotations
and scales are reduced exactly to α and κ on B_+ or B_-.
No exponentially relative shadow remainder, source-distance limit or
shape derivative of a remainder is used.

### C. Integrated force error is smaller than the uniform current error

Let (V_0=2i\min(\alpha\cdot\nu,0)), and let (r(x)) be arclength
distance to the nearer glancing point on the fixed body. The simple
zeros of Z and its smooth dependence on α imply, in fixed glancing
charts, (|Z|\asymp r) uniformly in α. Off these charts both distances
are bounded below. The positive-end expansion of Ψ and its negative
decay give, for real z,

    |Ψ(z)-a_0 max(z,0)| <= C(1+|z|)^(-2).

Take P=1,Q=0 in the already normalized formula (11). It reads

    V_B=κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
         +κ^(-1)b_10 Ψ'(κ^(1/3)Z)+R_10,
    |∂_s^m R_10|<=C_m κ^(-1+m/3).

The p=1 term is O(κ^(-1)) because Ψ' is bounded on the real axis;
the retained remainder is also O(κ^(-1)). No O(κ^(-4/3)) remainder
is needed. Subtracting the leading illuminated term a_0b_00 Z and
using the displayed bound on Ψ gives

    |V_B-V_0| <= C[κ^(-1)
          + κ^(-1/3)(1+κ^(1/3)r)^(-2)].                 (12)

This also follows from DGS07 by retaining its p=1 term; it does not
mistake that paper's coarser P=Q=0 remainder for an O(κ^(-1)) bound.

On either side of glancing (|V_0|\le Cr). With (R=V_B-V_0),

    ||V_B|^2-|V_0|^2| <= 2|V_0||R|+|R|^2.

The κ^(-1) contribution integrates to O(κ^(-1)). The only logarithmic
term is bounded by a constant times

    κ^(-1/3) ∫_0^c r(1+κ^(1/3)r)^(-2) dr
      =κ^(-1) ∫_0^(cκ^(1/3)) u(1+u)^(-2) du
      <= C log(2+κ)/κ.

The square term integrates to O(κ^(-1)), since

    κ^(-2/3) ∫_0^c(1+κ^(1/3)r)^(-4)dr <= Cκ^(-1).

It follows that

    ∫_(∂B) ||V_B|^2-4 min(α·ν,0)^2| ds
       <= C log(2+κ)/κ.                                (13)

In particular multiplication by either bounded component of ν preserves
this error. These are trace-pressure errors; they contain no discarded
real-phase oscillatory term, because tr(QQ^T)=|q|^2 exactly.

### D. Complex backscatter, including its phase and remainder

The same expansion gives

    ||V_B||_∞+||∂_s V_B||_∞ <= C,
    ||∂_s^2 V_B||_∞ <= Cκ^(1/3).                      (14)

For example twice differentiating κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
gives terms bounded by C, C, and Cκ^(1/3), using
|Ψ(z)|<=C(1+|z|), |Ψ'(z)|<=C and |Ψ''(z)|<=C.
The p=1 term and R_10 have smaller second-derivative bounds. The
zero and first derivatives are bounded by C. Smooth bounded changes
between arclength and normal angle preserve these estimates.

Let F_B(v;α,κ) denote the far field at observation direction v for the
actual total field on B at frequency κ and incident direction α.
The outgoing kernel is Φ_κ(y,x)=(i/4)H_0^(1)(κ|y-x|).
Its large-|y| expansion is

    Φ_κ(rv,x)=c_κ r^(-1/2) exp(iκr) exp(-iκv·x)+O(r^(-3/2)).

Green's formula for the exterior total field, with zero boundary trace
and the material-to-fluid normal, gives the scattered field
minus the single-layer potential of q_B. Thus the exact
two-dimensional far-field representation, in the convention
(F=\lim_{r\to\infty}\sqrt r e^{-i\kappa r}s(r\theta)), is

    F_B(-α;α,κ)
      =-c_κ κ ∫_(∂B) exp(2iκα·x)V_B ds,
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

## intuition
The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

exec
/bin/bash -lc 'cat ../fact_graph/facts/4a6b18fc73ef4082.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 4a6b18fc73ef4082
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0cd40f0fda527b7d]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta define the reference support functions and curves

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded open interiors of X_j, with j=+ denoting the outer
reference body and j=- the inner one. A prime denotes theta differentiation.
Choose once any exact balanced sequence from fact_id459d8bd60c5aab79.
For every sufficiently large integer m it consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is counterclockwise spatial rotation, and C_* is a fixed
constant. The sequence is fixed before all weights, cones, compact intervals
and truncations below. It has closure(A_-) contained in A_+ and the exact
identities P_+(0,a)=P_-(0,a) for every unit a, with P defined below.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j=exp(ik d.x)+s_j solve (Delta+k^2)U_j=0 in the complete exterior
of A_j, with zero trace on the complete boundary and s_j satisfying
the outgoing two-dimensional Sommerfeld condition. These are the independently
solved fields for the same coefficient-one plane wave. Let nu_j point from
A_j into its exterior, so nu_j(LY_j(theta))=n(theta).
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L), tau,sigma>=0, |a|=1.

No incident phases are changed. For fixed finite Z>=0 and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the standard Airy function, normalized by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity,
and satisfying Ai''(z)=z Ai(z). Put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3), r>0,
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
to zero on arg(zeta)=pi-theta_c, then from zero to infinity on the positive
real ray. The integral converges absolutely and has the outgoing Fourier
distribution as its real-line boundary value. This is the DGS07(5.3) contour.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

All matrix inequalities below are inequalities of real quadratic forms and
I_2 is the real two by two identity. The following conclusions hold.

**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination {d.n<=0}, zero there and the shorter of the two shadow
distances to tangency on {d.n>0}. The following tightness condition is sufficient:

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
       N^4 integral_(shadow, ell_j>R/N)
         exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y =0.    (T)

Here ds_Y=rho_(K,j)dtheta is rescaled arclength, and the condition is
required for both j. Under (T), uniformly on I x [-Z,Z],

    N^4 Pi_j(tN,a_(tN,z)) -> H_(r_j)(t,z) I_2,
    N^4 tr Pi_j -> 2H_(r_j), N^4 chi(Pi_j) ->0,                (2)
    chi(B)=B_11-B_22+2iB_12.

Conversely, uniform convergence of the complete traces to 2H_(r_j)
implies (T). Thus (T) is an exact missing source interface, not merely a
convenient sufficient assumption. The equivalence uses the actual algebraic
current expansion on the illuminated part and compact glancing charts.

An explicit sufficient replacement for (T) is the following hypothesis,
with constants gamma>0, 0<C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Fact_id0cd40f0fda527b7d supplies (W_gamma),
with mu=7/3 and some gamma>0, for both actual rescaled bodies in this same
sequence: take the finite reference list B_+,B_- and the compact scale range
[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
The conditional equivalence with (T) remains valid on every larger compact
interval below t_c(r_+). Both paths and their interference belong to the
complete current in these assertions.

**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
every finite Z and the same459d sequence,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(t_c(r_j)N,a_(t_c(r_j)N,z))]
                    >=c_Z (log K)^2                          (3)

for all sufficiently large K, with c_Z>0. For each fixed t>t_c(r_j)
and each fixed A_*>0, for sufficiently large K,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(tN,a_(tN,z))]>=K^(A_*).    (4)

The threshold depends on A_*,t,Z. These are lower bounds for the complete
actual matrices, after bounding their entire negative signed portions.
They follow from actual logarithmic glancing strips, not a fixed-margin
creeping approximation. Consequently (2) cannot have a finite limit at or
above t_c(r_j). Also (W_gamma) is impossible with gamma>t_c(r_j), for
any fixed polynomial exponent mu. This gives a necessary ceiling on any
future improved actual-current estimate of that form.

**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The all-r, all-z radius-monotonicity question is exactly
C(p,w)>0. It is NOT concluded here from J>0 or J''>0.

More precisely, put q(p)=pJ'(p)/J(p). For every real w, C(p,w)>0 if
-12<=q(p)<=0, or q(p)>=1/2, or if q(p)>=0 and p>32^(-1/3).
No assertion that these conditions cover every p in (0,beta) is made.

For every finite Z>=0 there are t_s(Z)>0 and c_s(Z)>0, independent of
epsilon when 1<=r<=2, such that

    partial_r[t^4 H_r(t,z)]>=c_s(Z),
    0<t<=t_s(Z), |z|<=Z, 1<=r<=2.                            (8)

In particular H_(1+epsilon)-H_1>=c_s(Z)epsilon t^(-4) there.
This follows by differentiating the exact profile and is separate from
an absolute two-body GO error bound. Quantitatively,

    t^4 H_r(t,z)=2F_r(z)+O_Z(t^3 log(2+1/t)),
    partial_r[t^4 H_r(t,z)]=2partial_r F_r(z)
                                   +O_Z(t^3 log(2+1/t)),       (9)
    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

The estimates are uniform on 1<=r<=2. Near t_c(r_+) from below the
canonical difference H_(r_+)-H_1 is also uniformly positive for bounded z,
and tends to +infinity. This is a statement about the canonical profile;
it transfers to actual matrices only on intervals where (T) is established.

Neither positivity throughout 0<t<t_c(r_+), nor (T) throughout that
interval, is established. An earlier nonlocal shadow-action onset is not
excluded. The original fixed-plane-wave uniqueness problem remains open.

**D. Formal curvature action and a conditional consumer.** Put
lambda=beta/2^(1/3), R=1+epsilon. On either oriented shadow path of either
reference body, parametrize the normal angle from its starting tangency
toward the other tangency by v in [0,pi]. Let rho(v) be its curvature radius,
and define X_d(v)=integral_0^v rho(u)cos(u)du and
S(v)=integral_0^v rho(u)^(1/3)du. Then

    inf {lambda S(v)/X_d(v): both bodies, both paths,
                                 0<v<pi, X_d(v)>0}=t_c(R).

The infimum is approached at an outer tangency. For every fixed positive v
with X_d(v)>0, lambda S(v)>t_c(R)X_d(v). For the actual rescaled radii,
the corresponding ratio uses X_d(v)=d.[Y(v)-Y(0)] and its infimum is
t_c(R)+O(E), with no sequence reselection.

For each actual body and each shadow point let Gamma_(K,j) be lambda times
the smaller of the two integrals integral rho_(K,j)^(-2/3)ds_Y along the
shadow paths from the two actual tangencies to that point. Put Gamma_(K,j)=0
on illumination. Suppose, additionally, that for every fixed eta in (0,1)
there are C_eta and finite mu_eta, independent of K, such that

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                                      <=C_eta K^(mu_eta), j=+,-.   (W_action)

Then (T), and hence (2), hold on every compact I contained in (0,t_c(R)).
This paragraph is conditional on (W_action). The preceding action geometry
is not an asymptotic or an upper estimate for the actual currents, and
(W_action) is not asserted as an unconditional conclusion.

## proof
## 2. Actual source input and identification of its Airy coefficient

The predecessors are fact_id459d8bd60c5aab79, for the single selected
physical sequence and its quantitative glancing jets, and
fact_id0cd40f0fda527b7d, for the complete weighted source norm on its precise
finite-reference compact-similarity class. All further calculations below
are internal steps of this theorem. In particular we do not use an
unverified canonical-profile statement as a predecessor.

### 2.1. Exact published source input and its normalization

For a fixed smooth strictly convex planar body with positive curvature,
let u=exp(iK alpha.x)+s be its actual outgoing Dirichlet total field,
q=partial_nu u with the material-to-exterior normal, and
V=K^(-1)exp(-iK alpha.x)q. The exterior field exists for every K>0.
The source input, in this normalization, has the following content.

On fixed physical neighborhoods of the two tangencies,

    V=sum_(l,m) K^(-1/3-2l/3-m) b_lm(alpha,x)
                         Psi^(l)(N Zeta(alpha,x))+R, N=K^(1/3),
    |partial_s^a R|<=C_(M,a) K^(-M+a/3).                    (10)

For every prescribed M and finitely many a, a sufficiently long FINITE
sum has this bound. The coefficients and real Zeta are smooth in position
and incidence; Zeta is positive in illumination, negative in shadow, and
has simple zeros at tangency. There is a global extension with these
fixed-order bounds. On a compact illuminated subset the actual V has a
classical inverse-K expansion sum K^(-m)d_m with all fixed derivatives,
beginning with d_0=2i alpha.nu. On a compact shadow subset V and all its
fixed derivatives are O(K^(-M)) for every prescribed M. All constants
needed here are uniform over incidence on the two fixed reference bodies.
Similarities are reduced exactly to incidence and frequency on those
bodies; no general moving-shape theorem is used.

Sources, with definitions checked in their own conventions:

- Ecevit--Reitich, MPI-MiS137/2006 (ER06), Theorem2.1(2.12)-(2.13),
  with its incidence-explicit coefficients and actual-current definition
  (2.6)-(2.9). Its printed normalized remainder exponent is
  -1-min(2P/3,Q+1/3)+a/3.
- Their published article, Numer.Math.114(2009),271--354,
  DOI10.1007/s00211-009-0249-z (ER09), Theorem2.1, Corollary2.1,
  Remark2.1, pp277--282. Its actual-current setup(2.5) uses the same
  normal and unit-plane source. The normalized printed remainder exponent
  is -1-min(2P/3,Q)+a/3. We may use this weaker rate, since arbitrarily
  high fixed order is enough. The combined-field discussion(2.6) prevents
  any interior-resonance restriction on the physical current.
- Dominguez--Graham--Smyshlyaev, Numer.Math.106(2007),471--510,
  DOI10.1007/s00211-007-0071-4 (DGS07), Theorem5.1, Remark5.2,
  Corollary5.3, and the complete matching proof through(5.15), pp493--498.
  This is explicitly the planar actual normal current, with the factor K
  removed in(5.1). It specifies exactly the contour and Psi in the
  statement. Corollary5.3 gives the alternative normalized exponent
  -min(2(P+1)/3,Q+1)+a/3. None of these exponents is conflated.

DGS(5.4)-(5.5) gives differentiable asymptotic expansions

    Psi(y)=a_0 y+a_F y^(-2)+O(y^(-5)), y->+infinity,
    Psi(y)=c_0 exp(-iy^3/3-i alpha_1 y)
                       (1+O(exp(eta y))), y->-infinity,       (11)

where a_F denotes the second illuminated expansion coefficient (not the
Airy zero modulus a_1), eta>0 and c_0 is nonzero, with each fixed derivative interpreted
termwise. The second formula concerns Psi, not an actual-current error.
The coefficient and coordinate of the actual leading term are identified
next. A frozen parabolic model alone would not make that identification.

### 2.2. The next illuminated coefficient from the ACTUAL planar equation

We prove on the open illuminated boundary that

    d_1(x)=kappa(x)/(alpha.nu(x))^2,                         (12a)

where kappa>0 is curvature. Only then will we let x approach a tangency.
This order of limits does not require a GO remainder uniform to tangency.

Let Phi_K(x)=i H_0^(1)(K|x|)/4 and let D_K be the boundary integral
operator with kernel partial_(nu(x))Phi_K(x-y), using positive arclength.
Green representation and its exterior normal jump give the exact identity

    q+2D_K q=2 partial_nu exp(iK alpha.x).

It also follows from ER09(2.4) with G=-2Phi_K. The actual solution satisfies
this identity at every K, even where the simple integral equation is not
invertible. Define the incident-demodulated operator

    mathcalD_K a(x)=exp(-iK alpha.x)
                   D_K[exp(iK alpha.y)a(y)](x).

We claim, at each fixed illuminated x, with c=-alpha.nu(x)>0,

    mathcalD_K V(x)
       =-i kappa(x)d_0(x)/(4K c^3)+O_x(K^(-2)).              (12b)

Here is the local oscillatory calculation including the remote part.
Use oriented arclength t centered at x, a unit tangent T, and
Y(t)=x+tT-kappa t^2 nu/2+O(t^3). On a small fixed neighborhood set
h=sgn(t)|Y(t)-x|. Then h=t+O(t^3) is a smooth diffeomorphism,

    nu.(x-Y(t))/|x-Y(t)|=|h|g(h), g(0)=kappa/2,
    phi(h)=alpha.[Y(t(h))-x], phi'(0)=alpha.T=:a,

and |phi'|<1 with a fixed margin after shrinking this neighborhood.
The local integral, with a smooth cutoff, is exactly

    -i/4 integral K|h|H_1^(1)(K|h|) exp(iK phi(h)) B_K(h)dh,

where B_K contains g, dt/dh, the cutoff and V(Y(t(h))). Its derivatives
are uniformly bounded on this fixed illuminated chart, and
B_K(0)=(kappa/2)d_0(x)+O(K^(-1)) by the actual classical expansion.

The outgoing Fourier identity is, as an Abel boundary value,

    integral_R H_0^(1)(K|h|) exp(i xi h)dh
         =2(K^2-xi^2)^(-1/2), |xi|<K.

It follows directly by taking the tangential Fourier transform of the
two-dimensional outgoing fundamental solution: the transformed normal
ODE has outgoing solution i exp(i sqrt(K^2-xi^2)|n|)/(2sqrt(K^2-xi^2)),
whose normal derivative jump is -1. Differentiate at fixed xi to get

    integral_R K|h|H_1^(1)(K|h|) exp(iK xi_0 h)dh
         =2/[K(1-xi_0^2)^(3/2)], |xi_0|<1.                 (12c)

These identities may first be taken with Im K>0 and then with the
outgoing boundary value; hence conditional Fourier integrals are not
treated as absolutely convergent integrals.

For explicit error control in applying(12c), Fourier-invert its kernel
and use the double oscillatory integral with phase phi(h)+h xi_0.
Its critical point is h=0, xi_0=-a; its Hessian has determinant -1 and
signature zero. On a compact xi_0 neighborhood of -a the multiplier is
K^(-1) times a smooth function. The two-variable stationary-phase
formula therefore has leading term
2B_K(0)/[K(1-a^2)^(3/2)] and error O(K^(-2)).
Outside that neighborhood integration in h or xi_0 is nonstationary.
The multiplier's only distributional singularities are at xi_0=+/-1,
which are separated from -phi'(h); there repeated integration in h
gives O(K^(-M)) for any prescribed M. The cutoff away from h=0 is
handled the same way. Thus the use of the full-line multiplier has
the asserted local error, not an uncontrolled sharp truncation error.
Since 1-a^2=c^2, this proves the local term in(12b).

For completeness consider y away from x on the full wall. After extracting
the outgoing Hankel phase, its phase is |x-y|+alpha.(y-x). At a critical
point in boundary arclength,

    [alpha-(x-y)/|x-y|].T(y)=0.

The chord direction v=(x-y)/|x-y| has v.nu(y)<0 by strict convexity.
If y were illuminated, alpha.nu(y)<0 too, so two unit vectors with
equal tangent component and negative normal component must coincide:
v=alpha. But at the illuminated receiving point x the backward ray
x-l alpha, l>0, lies strictly on the exterior side of its support line,
so it cannot contain another boundary point. At tangency the same
critical equation would force v tangent, which is also impossible for
a strict chord. Therefore every remote critical point belongs to a
compact subset of shadow. The actual current and all its derivatives
there are O(K^(-M)) for any M. On the remainder of the remote wall the
phase is nonstationary; repeated integration by parts, the Hankel
symbol expansion and the derivative bounds from(10) give O(K^(-M))
after taking sufficiently many fixed derivatives. This proves(12b)
for the whole actual source, including every propagation path.

Finally V+2mathcalD_K V=2i alpha.nu and
V=d_0+K^(-1)d_1+O(K^(-2)). Since d_0=-2ic, comparison gives

    d_1=i kappa d_0/(2c^3)=kappa/c^2,

which is(12a). No claim about a formal parabolic solution was used.

### 2.3. Exact Airy saddle constants and matching of the curvature scale

The standard Airy expansion, in the closed sectors used here, is

    Ai(z)=(2sqrt(pi))^(-1)z^(-1/4)exp(-2z^(3/2)/3)
                   [1-(5/48)z^(-3/2)+O(z^(-3))].

This is DLMF9.7.1,9.7.2,9.7.5 with its differentiated asymptotics and
complex-sector remainder. At z=exp(-i pi/3)x, x>0, it gives

    1/A(-x)=2sqrt(pi)exp(-i pi/12)x^(1/4)
       exp(-2i x^(3/2)/3)[1+(5i/48)x^(-3/2)+O(x^(-3))].

For y>0 large the reciprocal-Airy Fourier integral has its single
illuminated saddle at x=y^2 on the negative-zeta part. Put x=y^2 v.
Its phase is y^3 phi(v), phi(v)=v-(2/3)v^(3/2), and its leading
amplitude is v^(1/4). At v=1,

    phi''=-1/2, phi'''=1/4, phi''''=-3/8,
    a=1, a'=1/4, a''=-3/16, a(v)=v^(1/4).

The first stationary-phase correction relative to the leading term is
i/y^3 times

    a''/(2phi'')-a'phi'''/(2phi''^2)
      -a phi''''/(8phi''^2)+5a phi'''^2/(24phi''^3)
       =3/16-1/8+3/16-5/48=7/48.

The reciprocal-Airy amplitude contributes another 5i/(48y^3).
The Gaussian factor is exp(-i pi/4)sqrt(4pi/y^3), and the scaling
prefactor is 2sqrt(pi)exp(-i pi/12)y^(5/2). Multiplying and then
including exp(-iy^3/3) from the definition of Psi yields

    Psi(y)=4pi exp(-i pi/3)[y+(i/4)y^(-2)+O(y^(-5))].       (13)

The saddle is localized on the outgoing contour with a smooth cutoff;
outside it the analytic phase is nonstationary. Repeated contour
integration by parts, with the Airy symbol bounds, gives the required
remainder, consistently with the differentiable expansion(11). Thus
a_0=4pi exp(-i pi/3) and a_F/a_0=i/4, with the contour orientation
in the statement. No unsigned coefficient has replaced its complex value.

Let v be signed normal angle at either tangency, increasing from illumination
to shadow, so alpha.nu=sin(v), and let r be its curvature radius. The
abstract source coordinate has Zeta(v)=-b v+O(v^2), b>0. Write
B=b_00(0). On each fixed illuminated point the actual GO coefficients
and(10)-(11) give exactly the DGS(5.15) matching equations

    d_0=a_0 b_00 Zeta,
    d_1=a_0(b_01 Zeta+b_10)+a_F b_00 Zeta^(-2).

The smoothness of b_01,b_10,b_00 at glancing matters. Differentiating
the first equation at zero from the illuminated side gives

    B=-2i/(a_0 b).

Multiply the second by v^2 and let v tend to zero through illumination.
By(12a) its left side tends to 1/r. The bounded first two terms on
the right vanish, and the last term tends to

    a_F B/b^2=-2i(a_F/a_0)/b^3=1/(2b^3).

Therefore b^3=r/2 and B=-2i/(a_0 b_r). This identifies the ACTUAL
principal coefficient and coordinate, not merely a possible model:

    Zeta=-b_r v+O(v^2), b_00=-2i/(a_0 b_r)+O(v),
    N V(v=u/N)->A_r(u)=(-2i/b_r)F(-b_r u).                (15)

All original incident multipliers exp(iK alpha.x) have been retained.
For a check on the normal and Wronskian constants, set
W_0=Ai A'-Ai' A. The Airy ODE makes W_0 constant, and
Ai(0)Ai'(0)=-sqrt(3)/(6pi) gives
W_0=exp(-i pi/6)/(2pi)=-2i/a_0. Thus the frozen outgoing normal
problem would give (W_0/b_r)Psi(-b_r u), the same coefficient. This
check is not the premise of the actual-source identification.

### 2.4. Fixed logarithmic strips and the global algebraic bound

On each actual wall459d gives radius and all needed source-parameter jet
changes O(E), with frequency and incidence obtained by exact similarity
on the fixed reference bodies. For |u|<=DlogK, D fixed,

    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).

For u>=u_0 large the first-pole term(11) is nonzero and has modulus
comparable to exp(-beta b_r u). Its logarithmic derivative and every
fixed higher derivative divided by itself grow at most polynomially
in u. Hence changes of the argument give relative errors
O((E+N^(-1))(logK)^C), and each retained (l,m)!=(0,0) term has an
extra K^(-2l/3-m) times a fixed polynomial in logK. For the additive
remainder in(10), choose M>1/3+beta b_r D+1, enlarging it for the
finitely many other fixed losses if necessary. Then N R divided by
the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
are made before K grows; the physical sequence never changes.

Consequently the actual envelope relative to the full canonical A_r
is 1+o(1) on that strip, with the same bound for the squared modulus
and complex square. Replacing A_r by the first pole introduces the
additional O(exp(-eta b_r u_0)) error. This is uniformly small for
large fixed u_0, but is not falsely declared o_K(1). On compact u
sets convergence is additive, so no division by a possibly zero current
is made. These conclusions follow from the complete-current expansion;
a second propagation path is included in its actual remainder.

We also need a low-order global consequence of the same input, already
derived in the proof of fact_id459d8bd60c5aab79. For clarity its derivation
is repeated as an internal estimate. Retain l=0,1 and m=0 in DGS's
normalized global expansion. The l=1 term and remainder are O(K^(-1)).
The differentiated illuminated/shadow asymptotics give
|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(alpha.nu,0), |V|<=C,                       (16)

where ell_g is arclength distance to the nearer tangency on either side.
The constants are uniform for the similarities and incidences at issue.
This algebraic estimate does not supply an exponentially weighted
full-shadow estimate. The latter is supplied, at a possibly small rate,
by the separate accepted predecessor0cd40f0fda527b7d.

## 3. Both glancing points, trace, and the original complex square

At the upper point use theta=pi/2+u/N; at the lower use
theta=-pi/2-u/N. In both coordinates u>0 is shadow. Fact459d gives,
uniformly on each fixed u interval and |z|<=Z,

    N d.Y_j=r_j u+o(1), e.Y_j=+r_j+o(1) at the top,
    N d.Y_j=r_j u+o(1), e.Y_j=-r_j+o(1) at the bottom,
    N(a.n)=u+z/t+o(1) at the top,
    N(a.n)=u-z/t+o(1) at the bottom,
    ds_Y=(r_j+o(1))du/N.                                 (17)

In particular N times the glancing longitudinal displacement is O(NE^2)
and tends to zero. This is where the same459d balancing is essential.
An arbitrary O(E) longitudinal displacement would not suffice for every
other scale considered in the project.

The trace integrand of N^4 Pi therefore tends at the two ends to

    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.
                                                                  (18)

All normal factors retain their signs. In the real matrix encoding the
complex square is

    chi(Pi_j)=integral exp(2tN a.Y_j)(a.n)
                         exp(2iK d.Y_j)V_j^2 ds_Y.        (19)

On a compact u interval the phase derivative in (19) is
2K rho_(K,j)cos(u/N)/N, up to the orientation already fixed, and has
absolute value >=cN^2. The scaled amplitude and its first u derivative
are bounded by (10). Integration by parts with a smooth cutoff therefore
gives O(N^(-2)). A nonsmooth interval follows by smooth approximation,
since the trace absolute value bounds the complex-square absolute value.
No glancing phase was rotated away. The upper and lower oscillations are
handled separately; no cancellation between them is assumed.

Substitution y=-b_r u in (18) gives

    integral exp(2tr u)|A_r(u)|^2 du=(4/b_r^3)J(p)=8J(p)/r,
    integral u exp(2tr u)|A_r(u)|^2 du=(2/b_r^4)J'(p).

Thus (18) integrates to 2H_r(t,z). Vanishing of (19) and the exact
identity

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]]

give the scalar matrix in (2), once the complete tails have been paid.

## 4. Complete tails and the precise conditional transfer

Fix I=[t_0,T] as in A. On the illuminated side put v=-u/N>=0.
Near either endpoint,

    exp(2tN a.Y)<=C_Z exp(-c t_0 N v),
    |a.n|<=C_Z(v+N^(-1)), |V|<=C(v+N^(-1)+K^(-1)).

After multiplication by N^4 the illuminated integrals outside
|u|<=R have a common bound tending to zero as R->infinity. For example
a constant times integral_R^infinity (1+v)^3 exp(-c t_0 v)dv
works after the scaled change of variable. The compact illuminated
remainder is O(N^4 exp(-cN)). These estimates bound trace and chi.
The small shadow portion where a.n<0 is contained in |u|<=C_Z/t_0.
It is controlled by the same local expansion.

Condition(T) now controls the rest of both shadow arcs absolutely.
First take K->infinity on fixed scaled intervals by Section3, then
R->infinity. The Fock tail is integrable uniformly for t<=T<t_c(r_+)
by (11). This proves (2).

For necessity, take R>C_Z/t_0, with the constant enlarged to account
for the bounded radii. On the shadow portion ell>R/N one has a.n>0
for all sufficiently large K. Its absolute trace tail is its signed
trace tail. Subtract the compact glancing contributions and the
illuminated contributions from the asserted complete trace limit.
The first converge by Section3 and the illuminated tails vanish as just
proved. The remaining limiting nonnegative trace tail is exactly the
tail of the integrable function (18). It tends uniformly to zero as
R->infinity. This proves(T), including uniformity.

To prove that(W_gamma) suffices, choose T<gamma and
T<t_c(r_+). On shadow, the arclength inequality from its nearer
tangency and459d's glancing positions give

    exp(2tN a.Y)<=C_Z exp(2TN ell).                        (20)

For ell>DlogK/N the complete actual tail is bounded, after multiplication
by N^4 and using |a.n|<=1, by

    C_Z K^(mu+4/3-2(gamma-T)D).                           (21)

Choose D once so that the exponent is <-2. On the remaining logarithmic
strip use a sufficiently long finite expansion(10). To spell out the
squared-error transfer, use the positive measure
dmu_K=N^4 exp(2tN a.Y)|a.n|ds_Y on that strip. Its total mass is at
most C N^2(logK)^2 K^(2TD). Thus an additive O(K^(-M)) source error
has squared L2(dmu_K) norm bounded by
C K^(2/3-2M+2TD)(logK)^2. Choose M after D to make this o(1).
The retained leading amplitude has uniformly bounded L2(dmu_K) norm
by the strict subcritical margin. The cross term is bounded by twice
the product of these two L2 norms and tends to zero. The inequality
|V^2-W^2|<=|V-W|(|V|+|W|) controls the complex square as well.
The leading term has the limiting profile(15). Each higher term has an
extra negative power of K times a fixed polynomial in logK. The geometric
errors are bounded by a constant times

    (logK)^B [N^(-1)+E+NE^2],                             (22)

after multiplication by N^4 and integration; B is fixed by the chosen
truncation. On shadow, the strict inequality T<t_c(r_+) leaves an
integrable exponential margin. On illumination the strict t_0>0 does
the same. A source remainder of arbitrarily high algebraic order can
therefore be selected to dominate every fixed weight loss on this
logarithmic strip. Phase integration by parts costs at most another
fixed polynomial in logK divided by N^2. Equations(21)--(22) tend to
zero. This gives a quantitative error modulus on every compact I.

For the unconditional conclusion apply fact_id0cd40f0fda527b7d to the
finite reference list B_+,B_- and compact scales [1/2,2], with rotations
in SO(2) and zero translation. For sufficiently large K the actual
rescaled bodies Y_-,Y_+ belong to this class, and its normalized current
is exactly w_j=q_j/k by physical scaling. The predecessor therefore
gives(W_gamma) with one gamma>0 and mu=7/3 for both full currents.
This proves the actual profile limit precisely on the stated compact
intervals below min(gamma,t_c(r_+)). It supplies no sharp action rate.

## 5. A complete actual-current barrier at the first pole

Let j be fixed and put r=r_j, b=b_r, tc=t_c(r). On the entire negative
signed set {a.n<0}, (16) and the illuminated estimates of Section4 give

    ||N^4 integral_(a.n<0) exp(2tN a.Y)(a.n)
                         Q(w)Q(w)^T ds_Y||<=C_(t,Z).     (23)

Indeed the negative signed set is contained in illumination together
with a shadow strip of width O_Z(N^(-1)); the latter is handled by(15).
The bound is
uniform for bounded z and for t in any compact subset of (0,infinity).
Every other part of the full boundary matrix is positive semidefinite.

The simple first Airy pole and (11) give, as u->+infinity,

    |A_r(u)|^2=(1/(b^2 Ai'(-a_1)^2))
                     exp(-2beta b u)(1+O(exp(-eta b u))). (24)

On any strip u_0<=u<=DlogK with D fixed, Section2 transfers this as a
relative asymptotic for the ACTUAL squared current N^2|V|^2. The entire
finite expansion and its algebraic remainder are retained in making this
comparison. Geometric errors in the exponent and in the pole argument are
O((logK)^C/N+E(logK)^C+NE^2)=o(1). In particular the O(E) radius
change of the actual wall does not shift the logarithmic threshold.

At t=tc use a smooth cutoff in u which is one on
[2u_0,(D/2)logK], zero below u_0 and above DlogK, and lies in [0,1].
For large u_0 all signed normal factors on it are positive uniformly in
|z|<=Z. The spatial exponential and the decay in(24) cancel. Its scaled
trace is bounded below by c_Z integral_(2u_0)^((D/2)logK)u du,
and hence by c'_Z(logK)^2.

For its complex square, keep the entire canonical Psi in the amplitude
and the original 2K d.Y as the phase. The phase has first derivative
>=cN^2. Equation(11) bounds the weighted canonical amplitude and its
derivative by fixed polynomials in logK, including the cubic oscillation.
Integration by parts
shows chi=o((logK)^2). Relative source errors give the same bound without
differentiating any unproved remainder. Matrix reconstruction makes the
cutoff matrix >=c''_Z(logK)^2 I_2. Adding all positive portions and
subtracting(23) proves(3).

For t>tc use a fixed smooth nonzero nonnegative cutoff translated to
the interval [DlogK-1,DlogK]. The scaled trace on this interval is at
least

    c_Z logK exp(2r(t-tc)DlogK)
             =c_Z logK K^(2r(t-tc)D).                    (25)

The ratios of its weighted amplitude and derivative to this lower bound
have at most polynomial logarithmic growth. The original phase derivative
is again >=cN^2, so chi/trace=o(1). Relative source errors also tend to
zero. Given A_*, choose D so that 2r(t-tc)D>A_*+1, then choose the
finite expansion order M for this D. Subtraction of(23) gives(4).
The choice of a higher M for a fixed D does not change the physical
source, sequence or problem.

Finally, if(W_gamma) held with gamma>tc and exponent mu, the same
unit-width logarithmic strip would contribute at least

    c N^(-3) exp(2r(gamma-tc)DlogK)
      =c K^(-1+2r(gamma-tc)D)                            (26)

to its nonnegative left side. Choose D with
-1+2r(gamma-tc)D>mu. This contradicts(W_gamma). Thus its maximal
possible exponential rate is at most tc, even with arbitrary polynomial
loss. This is a local necessary ceiling; it is not a theorem attaining
that rate or excluding an earlier nonlocal action obstruction.

## 6. Fourier norm and the Airy covariance identity

Since all zeros of A are alpha_n=a_n exp(i pi/3), the horizontal line
Im zeta=p meets none for 0<p<beta. On this line A(zeta)^(-1) is
square integrable. At the negative end its modulus is a polynomial times
exp(-p sqrt(|x|)); at the positive end it decreases like
exp(-2x^(3/2)/3). These follow from the outgoing Airy asymptotics and
hold with derivatives on compact p subintervals.

Contour deformation in DGS(5.3), followed by Fourier Parseval, gives

    exp(-pu) exp(iu^3/3)Psi(u)
       =integral_R exp(-ixu)/A(x+ip) dx,
    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.

Since |a_0|=4pi this is(5). The cubic has modulus one on the real
u-axis. For an explicit endpoint check, on the negative vertical connector
zeta=-R+is, 0<=s<=p, the reciprocal Airy modulus is at most
C R^(1/4)exp(-s sqrt(R)+O(R^(-1/2))). For each fixed real u the
additional Fourier factor is exp(su), so integration over this connector
is O_u(R^(-1/4)), which tends to zero. The positive connector is
exponentially small in R^(3/2). This proves the contour equality as an
outgoing improper/distributional integral. On the shifted line 1/A is
in L2, while exp(-pu)Psi(u) is in L2 by(11) and 0<p<beta; Fourier
Parseval applies to these two L2 functions. All needed differentiated
integrals are dominated on compact p subintervals by the same endpoint
decay times fixed polynomials.

For the differential identity write m(x,p)=A'(x+ip)/A(x+ip)=a+ib,
H(x,p)=|A(x+ip)|^(-2), and use brackets for expectation under the
probability density H/integral H. All following integrations by parts
have zero boundary terms by the preceding decay. Analyticity gives

    H_x=-2aH, H_p=2bH,
    J'/J=2<b>, J''/J=4<|m|^2>, <a>=0.                    (27)

For the second formula, if g=1/A, then
partial_p^2 integral|g|^2=4 integral|g'|^2; integrate the x derivative
twice and use holomorphicity. The Riccati equation m'=x+ip-m^2 gives
b_x=p-2ab. Integrating b_x H by parts also gives 2 integral abH.
Therefore

    <ab>=p/4.

Cauchy--Schwarz and the arithmetic-geometric mean yield

    <a^2>+<(b-<b>)^2> >=2|<a(b-<b>)>|=p/2.

Together with(27) this proves (logJ)''>=2p. It also proves J''>0.
No statistical or positivity assumption on a Fourier inverse was used.

Let q=pJ'/J and s=p^2J''/J. The identity implies

    s>=q^2+2p^3.                                        (28)

The derivative identity(7) follows by writing
H_r=(4/b_r)[cosh(2w)J'(p)+(2w/p)sinh(2w)J(p)] and using
r partial_r b_r=b_r/3, r partial_r p=2p/3, r partial_r w=w.
The coefficients of J'',J',J are respectively
2p^2, (10w tanh(2w)-1)p, and 12w^2 after the common positive
factor in(7) is extracted.

Two sufficient sign criteria follow without numerics:
if -12<=q<=0 then C(p,w)>0 for every w; and if q>=1/2 the same holds.
For the first, use w tanh(2w)<=|w| and q<0, complete the square in |w|,
and obtain C/J>=2s-q-25q^2/12>=4p^3-q-q^2/12>0.
At q=0, C/J=2s+12w^2>0 since J''>0.
For the second use C/J>=2s-q>=2q^2-q, with strictness from(28).
If q>=0 and p>(1/32)^(1/3), (28) also gives
C/J>=2q^2-q+4p^3>=-1/8+4p^3>0.
These criteria do not establish that the remaining parameter regions
are empty for the actual Airy norm. That is an exact remaining sign gap.

## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof

From(11), f(u)=u^2+O(u^(-1)) as u->+infinity, and its negative tail
is exponentially decreasing. Splitting at u=1 and differentiating the
absolutely convergent Laplace integral gives as p->0+,

    J(p)=1/(4p^3)+O(log(2+1/p)),
    J'(p)=-3/(4p^4)+O(p^(-1)),
    J''(p)=3/p^5+O(p^(-2)).                              (29)

For example the first error is bounded by C integral_1^infinity
exp(-2pu)du/u plus a bounded compact/shadow part; the differentiated
errors follow by inserting u and u^2. Equations(1),(7),(29) give(9).
Direct differentiation of the function F_r in the statement gives

    partial_r F_r(z)=r^(-4)[(9/4+r^2z^2)cosh(2rz)
                                      -(5/2)rz sinh(2rz)]
                     >=11/(16r^4).

To check this inequality, put v=|rz| and use |tanh(2rz)|<=1. The
bracket divided by cosh(2rz) is at least
v^2-(5/2)v+9/4=(v-5/4)^2+11/16. Since cosh(2rz)>=1, the displayed
lower bound follows.

On 1<=r<=2 this has a fixed positive lower bound. Choose t_s(Z) so
the error in the differentiated relation(9) is smaller than half that
bound. This proves(8), with a threshold chosen by a radius-derivative
comparison independent of epsilon. It also quantitatively recovers the
small-t GO limit. Its actual-current transfer uses only the parameter
intervals where the complete tail interface has been established.

The residue of 1/A at alpha_1 is 1/A'(alpha_1), whose modulus is
1/|Ai'(-a_1)|. Thus, with c_1=1/(4 Ai'(-a_1)^2)>0,

    f(u)=c_1 exp(2beta u)(1+O(exp(eta u))), u->-infinity,
    J(p)=c_1/[2(beta-p)]+O(1),
    J'(p)=c_1/[2(beta-p)^2]+O(1),
    J''(p)=c_1/(beta-p)^3+O(1).                           (30)

The O(1) terms and their displayed derivatives are bounded up to beta
from below, because the next outgoing pole leaves a strict exponential
gap and the illuminated part still has a fixed positive Laplace weight.
In particular J diverges at beta, and its defining integral diverges
for p>=beta. Equations(1),(30) show

    H_r(t,z)=2c_1 cosh(2rz)/[b_r(beta-p)^2]
                      +4c_1 z sinh(2rz)/[t(beta-p)]+O_Z(1).

As t->t_c(r_+) from below, p_(r_+)->beta while
p_1->beta/(1+epsilon)^(2/3)<beta. The inner profile is bounded on
that limit, and the outer leading term is uniformly positive. This
proves the stated canonical sign near the outer first-pole threshold.

The whole middle interval remains a separate sign question. Convexity
of J, a first-pole singularity, and positivity of f do not suffice by
themselves. For example set p_0=beta/2 and take a positive Laplace measure
with a very large atom at u=20/p_0, in addition to any fixed background
with u^2 illuminated growth and exp(2beta u) negative tail. At p=p_0 its normalized moments
approach q=-40,s=1600 as the atom mass grows. At w=16,

    C/J -> 6312-6400 tanh(32)<0.

The inequality follows from tanh(32)>1-2exp(-64)>6312/6400.
A smooth bump in place of the atom gives the same strict sign by
continuity. This is only a counterexample to a generic positive-Laplace
inference. It is not the Fock function, an actual source, or a physical
counterexample. Specific Airy information beyond unsigned positivity is
needed for the unproved middle sign.

## 8. The exact first formal action threshold of these reference bodies

This section is a geometric calculation for the specified first-mode
action. It does not assert a sharp actual-current formula. Set
lambda=beta/2^(1/3). For a shadow path starting at either tangency and
parametrized by its positive shadow angle v in [0,pi], let rho(v) be the
reference radius and define

    X_d(v)=integral_0^v rho(u)cos(u)du,
    S(v)=integral_0^v rho(u)^(1/3)du,
    A_t(v)=t X_d(v)-lambda S(v).                         (31)

For these reference bodies X_d is exactly d.X, since its tangency
value is zero. S=int rho^(-2/3)ds is the first-mode action along that
oriented path. At v=pi the other tangency has X_d=0. Both paths to
every shadow point are covered by v in [0,pi].

For the outer body write R=1+epsilon. On 0<=v<=pi/2 its radius is

    rho_+(v)=R+epsilon sin(v)^2
        [89/2-(931/8)sin(v)^2+(567/8)sin(v)^4]
             <=R+(89/2)epsilon sin(v)^2.

The inequality holds because the sum of the last two terms in the
bracket is nonpositive for sin(v)^2 in [0,1]. Since
(89/2)epsilon/R<3/4 and (1-x)^(-3/4)>=1+3x/4 for 0<=x<1,

    rho_+(v)^(2/3)cos(v)<=R^(2/3),                       (32)

strictly for 0<v<pi/2. For v>=pi/2 the inequality
rho^(1/3)>=R^(-2/3)rho cos(v) holds simply because its right side is
nonpositive. Integrating proves lambda S(v)>=t_c(R)X_d(v),
strictly at every v>0 with X_d(v)>0.

For the inner body, on either path rho_-(0)=1. From
rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)] one has
|partial_v rho_-|<=500delta. Hence for 0<=v<=pi/2,
rho_-(v)<=1+500delta v. The inequalities log(1+x)<=x for x>=0
and log cos(v)<=-v^2/2 give

    log[rho_-(v)^(2/3)cos(v)]
       <=(1000delta/3)v-v^2/2<=500000delta^2/9
       <=500000epsilon^2/1024 < (2/3)log(1+epsilon).       (33)

The last strict inequality uses epsilon=1/1000 and
log(1+epsilon)>=epsilon/(1+epsilon):
500000epsilon^2/1024=0.00048828125 is smaller than
2epsilon/[3(1+epsilon)]. No approximation to a root is needed.
Thus (32), with a strict margin, also holds for the inner radius, and
the integration argument applies to both inner shadow paths.

Consequently the first zero of a NONTRIVIAL formal action maximum,
among both reference bodies and both paths, is exactly t_c(R): all
A_t(v)<0 for v>0 and t<=t_c(R), while for t>t_c(R) the outer action
is positive at sufficiently small v>0 because

    X_d(v)=Rv+O(v^3), S(v)=R^(1/3)v+O(v^3).

The infimum lambda S/X_d is attained as a tangency limit, not at a
fixed shadow point. The notation at t=t_c(R) means zero limiting
action at tangency; every fixed positive-v action remains negative.

The exact459d perturbations do not create a limiting earlier threshold.
Their radii and a fixed number of derivatives differ by O(E). On either
shadow path the changes in X_d-X_d(0) and S are O(Ev). On [0,pi/2]
the derivative integral defining X_d is uniformly comparable to v;
on later parts where X_d is small the ratio S/X_d is large. Thus the
infimum ratio changes by O(E), with its limit t_c(R). The tangency
displacements themselves are O(E^2), and their weighted contribution
N O(E^2) tends to zero. This addresses the SAME sequence, without
reselecting a weight-dependent balance root.

This proves the formal action geometry supporting the first-pole
threshold. It does not prove that the actual complete current has that
action or its error estimate. In particular it cannot discharge(T).

## 9. Source scope and the sharp-action conditional consumer

There are three distinct thresholds. The actual hypothesis(W_gamma)
supplies a complete-source limit for T<gamma. The canonical local profile
has first pole t_c(r_+). Section5 proves an actual failure of finite
N^4 scaling at and beyond that local threshold, without(W_gamma).
Section8 excludes an earlier maximum for the SPECIFIED formal first-mode
actions of these reference bodies, with an O(E) threshold change under
the exact perturbations. Additional actual-source control is required to
transfer that geometric calculation; convergence of a local bilateral
integral alone does not supply such control.

The missing source assertion can be specified without asking for a lower
two-path formula. On each actual shadow let Gamma_K be lambda times the
smaller of the two curvature actions int rho_(K,j)^(-2/3)ds from its
actual tangencies, and put Gamma_K=0 in illumination. A sufficient sharp
upper interface is: for every fixed eta in (0,1), there are C_eta and
a finite mu_eta with

    integral exp(2(1-eta)N Gamma_K)|w_j|^2 ds_Y
                       <=C_eta K^(mu_eta).                (W_action)

For T<t_c(R), choose eta with 1-eta>T/t_c(R). Section8 and the
O(E) perturbation bounds give
(1-eta)Gamma_K-T d.Y_j>=c_T ell_j-O(E^2), with c_T>0.
Indeed Gamma_K>=c ell_j, and d.Y_j is at most
Gamma_K/(t_c(R)-O(E))+O(E^2). The logarithmic matching argument of
Section4 then applies, proving(T) on every compact subcritical interval.
No lower two-path formula or differentiated exponential error is needed.
No such sharp normalized upper theorem is an accepted input here. The actual
weighted tightness threshold therefore remains unknown between the
available positive gamma from fact_id0cd40f0fda527b7d and the proved
first-pole ceiling.

The proof uses no numerical samples. It uses no three-dimensional
creeping-current formula, no finite-source-to-plane AppendixA.2 limit,
and no all-middle sign assertion. Its native predecessors are exactly
459d8bd60c5aab79 and0cd40f0fda527b7d. The complete first-pole barrier
is an individual-body result and supplies no comparison of two divergent
matrices above their thresholds. All statements keep the original
coefficient-one fields and the sequence selected before every weight.

## intuition
Identify the actual leading Fock coefficient by matching the first singular illuminated correction, derived directly from the planar double-layer equation, to the reciprocal-Airy saddle. Combine this with the accepted complete weighted norm for subcritical tightness, and separately extract relative first-pole behavior on fixed logarithmic glancing strips to obtain full signed matrix barriers. All-middle sign and sharp-action source control remain open.

exec
/bin/bash -lc 'cat ../fact_graph/facts/209e370a8eed8fc1.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc "sed -n '1,250p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 4a6b18fc73ef4082
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0cd40f0fda527b7d]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta define the reference support functions and curves

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded open interiors of X_j, with j=+ denoting the outer
reference body and j=- the inner one. A prime denotes theta differentiation.
Choose once any exact balanced sequence from fact_id459d8bd60c5aab79.
For every sufficiently large integer m it consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is counterclockwise spatial rotation, and C_* is a fixed
constant. The sequence is fixed before all weights, cones, compact intervals
and truncations below. It has closure(A_-) contained in A_+ and the exact
identities P_+(0,a)=P_-(0,a) for every unit a, with P defined below.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j=exp(ik d.x)+s_j solve (Delta+k^2)U_j=0 in the complete exterior
of A_j, with zero trace on the complete boundary and s_j satisfying
the outgoing two-dimensional Sommerfeld condition. These are the independently
solved fields for the same coefficient-one plane wave. Let nu_j point from
A_j into its exterior, so nu_j(LY_j(theta))=n(theta).
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L), tau,sigma>=0, |a|=1.

No incident phases are changed. For fixed finite Z>=0 and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the standard Airy function, normalized by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity,
and satisfying Ai''(z)=z Ai(z). Put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3), r>0,
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
to zero on arg(zeta)=pi-theta_c, then from zero to infinity on the positive
real ray. The integral converges absolutely and has the outgoing Fourier
distribution as its real-line boundary value. This is the DGS07(5.3) contour.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

All matrix inequalities below are inequalities of real quadratic forms and
I_2 is the real two by two identity. The following conclusions hold.

**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination {d.n<=0}, zero there and the shorter of the two shadow
distances to tangency on {d.n>0}. The following tightness condition is sufficient:

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
       N^4 integral_(shadow, ell_j>R/N)
         exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y =0.    (T)

Here ds_Y=rho_(K,j)dtheta is rescaled arclength, and the condition is
required for both j. Under (T), uniformly on I x [-Z,Z],

    N^4 Pi_j(tN,a_(tN,z)) -> H_(r_j)(t,z) I_2,
    N^4 tr Pi_j -> 2H_(r_j), N^4 chi(Pi_j) ->0,                (2)
    chi(B)=B_11-B_22+2iB_12.

Conversely, uniform convergence of the complete traces to 2H_(r_j)
implies (T). Thus (T) is an exact missing source interface, not merely a
convenient sufficient assumption. The equivalence uses the actual algebraic
current expansion on the illuminated part and compact glancing charts.

An explicit sufficient replacement for (T) is the following hypothesis,
with constants gamma>0, 0<C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Fact_id0cd40f0fda527b7d supplies (W_gamma),
with mu=7/3 and some gamma>0, for both actual rescaled bodies in this same
sequence: take the finite reference list B_+,B_- and the compact scale range
[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
The conditional equivalence with (T) remains valid on every larger compact
interval below t_c(r_+). Both paths and their interference belong to the
complete current in these assertions.

**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
every finite Z and the same459d sequence,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(t_c(r_j)N,a_(t_c(r_j)N,z))]
                    >=c_Z (log K)^2                          (3)

for all sufficiently large K, with c_Z>0. For each fixed t>t_c(r_j)
and each fixed A_*>0, for sufficiently large K,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(tN,a_(tN,z))]>=K^(A_*).    (4)

The threshold depends on A_*,t,Z. These are lower bounds for the complete
actual matrices, after bounding their entire negative signed portions.
They follow from actual logarithmic glancing strips, not a fixed-margin
creeping approximation. Consequently (2) cannot have a finite limit at or
above t_c(r_j). Also (W_gamma) is impossible with gamma>t_c(r_j), for
any fixed polynomial exponent mu. This gives a necessary ceiling on any
future improved actual-current estimate of that form.

**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The all-r, all-z radius-monotonicity question is exactly
C(p,w)>0. It is NOT concluded here from J>0 or J''>0.

More precisely, put q(p)=pJ'(p)/J(p). For every real w, C(p,w)>0 if
-12<=q(p)<=0, or q(p)>=1/2, or if q(p)>=0 and p>32^(-1/3).
No assertion that these conditions cover every p in (0,beta) is made.

For every finite Z>=0 there are t_s(Z)>0 and c_s(Z)>0, independent of
epsilon when 1<=r<=2, such that

    partial_r[t^4 H_r(t,z)]>=c_s(Z),
    0<t<=t_s(Z), |z|<=Z, 1<=r<=2.                            (8)

In particular H_(1+epsilon)-H_1>=c_s(Z)epsilon t^(-4) there.
This follows by differentiating the exact profile and is separate from
an absolute two-body GO error bound. Quantitatively,

    t^4 H_r(t,z)=2F_r(z)+O_Z(t^3 log(2+1/t)),
    partial_r[t^4 H_r(t,z)]=2partial_r F_r(z)
                                   +O_Z(t^3 log(2+1/t)),       (9)
    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

The estimates are uniform on 1<=r<=2. Near t_c(r_+) from below the
canonical difference H_(r_+)-H_1 is also uniformly positive for bounded z,
and tends to +infinity. This is a statement about the canonical profile;
it transfers to actual matrices only on intervals where (T) is established.

Neither positivity throughout 0<t<t_c(r_+), nor (T) throughout that
interval, is established. An earlier nonlocal shadow-action onset is not
excluded. The original fixed-plane-wave uniqueness problem remains open.

**D. Formal curvature action and a conditional consumer.** Put
lambda=beta/2^(1/3), R=1+epsilon. On either oriented shadow path of either
reference body, parametrize the normal angle from its starting tangency
toward the other tangency by v in [0,pi]. Let rho(v) be its curvature radius,
and define X_d(v)=integral_0^v rho(u)cos(u)du and
S(v)=integral_0^v rho(u)^(1/3)du. Then

    inf {lambda S(v)/X_d(v): both bodies, both paths,
                                 0<v<pi, X_d(v)>0}=t_c(R).

The infimum is approached at an outer tangency. For every fixed positive v
with X_d(v)>0, lambda S(v)>t_c(R)X_d(v). For the actual rescaled radii,
the corresponding ratio uses X_d(v)=d.[Y(v)-Y(0)] and its infimum is
t_c(R)+O(E), with no sequence reselection.

For each actual body and each shadow point let Gamma_(K,j) be lambda times
the smaller of the two integrals integral rho_(K,j)^(-2/3)ds_Y along the
shadow paths from the two actual tangencies to that point. Put Gamma_(K,j)=0
on illumination. Suppose, additionally, that for every fixed eta in (0,1)
there are C_eta and finite mu_eta, independent of K, such that

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                                      <=C_eta K^(mu_eta), j=+,-.   (W_action)

Then (T), and hence (2), hold on every compact I contained in (0,t_c(R)).
This paragraph is conditional on (W_action). The preceding action geometry
is not an asymptotic or an upper estimate for the actual currents, and
(W_action) is not asserted as an unconditional conclusion.

## proof
## 2. Actual source input and identification of its Airy coefficient

The predecessors are fact_id459d8bd60c5aab79, for the single selected
physical sequence and its quantitative glancing jets, and
fact_id0cd40f0fda527b7d, for the complete weighted source norm on its precise
finite-reference compact-similarity class. All further calculations below
are internal steps of this theorem. In particular we do not use an
unverified canonical-profile statement as a predecessor.

### 2.1. Exact published source input and its normalization

For a fixed smooth strictly convex planar body with positive curvature,
let u=exp(iK alpha.x)+s be its actual outgoing Dirichlet total field,
q=partial_nu u with the material-to-exterior normal, and
V=K^(-1)exp(-iK alpha.x)q. The exterior field exists for every K>0.
The source input, in this normalization, has the following content.

On fixed physical neighborhoods of the two tangencies,

    V=sum_(l,m) K^(-1/3-2l/3-m) b_lm(alpha,x)
                         Psi^(l)(N Zeta(alpha,x))+R, N=K^(1/3),
    |partial_s^a R|<=C_(M,a) K^(-M+a/3).                    (10)

For every prescribed M and finitely many a, a sufficiently long FINITE
sum has this bound. The coefficients and real Zeta are smooth in position
and incidence; Zeta is positive in illumination, negative in shadow, and
has simple zeros at tangency. There is a global extension with these
fixed-order bounds. On a compact illuminated subset the actual V has a
classical inverse-K expansion sum K^(-m)d_m with all fixed derivatives,
beginning with d_0=2i alpha.nu. On a compact shadow subset V and all its
fixed derivatives are O(K^(-M)) for every prescribed M. All constants
needed here are uniform over incidence on the two fixed reference bodies.
Similarities are reduced exactly to incidence and frequency on those
bodies; no general moving-shape theorem is used.

Sources, with definitions checked in their own conventions:


exec
/bin/bash -lc "sed -n '1,215p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc "sed -n '1,135p' ../fact_graph/facts/51d952a7eaff5c6e.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

codex
The four cited facts match the physical sequence and current normalization used here. I’m now checking the bounds on the full adverse boundary contributions and the coverage of directions that vary with \(K\).

exec
/bin/bash -lc "sed -n '250,560p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

- Ecevit--Reitich, MPI-MiS137/2006 (ER06), Theorem2.1(2.12)-(2.13),
  with its incidence-explicit coefficients and actual-current definition
  (2.6)-(2.9). Its printed normalized remainder exponent is
  -1-min(2P/3,Q+1/3)+a/3.
- Their published article, Numer.Math.114(2009),271--354,
  DOI10.1007/s00211-009-0249-z (ER09), Theorem2.1, Corollary2.1,
  Remark2.1, pp277--282. Its actual-current setup(2.5) uses the same
  normal and unit-plane source. The normalized printed remainder exponent
  is -1-min(2P/3,Q)+a/3. We may use this weaker rate, since arbitrarily
  high fixed order is enough. The combined-field discussion(2.6) prevents
  any interior-resonance restriction on the physical current.
- Dominguez--Graham--Smyshlyaev, Numer.Math.106(2007),471--510,
  DOI10.1007/s00211-007-0071-4 (DGS07), Theorem5.1, Remark5.2,
  Corollary5.3, and the complete matching proof through(5.15), pp493--498.
  This is explicitly the planar actual normal current, with the factor K
  removed in(5.1). It specifies exactly the contour and Psi in the
  statement. Corollary5.3 gives the alternative normalized exponent
  -min(2(P+1)/3,Q+1)+a/3. None of these exponents is conflated.

DGS(5.4)-(5.5) gives differentiable asymptotic expansions

    Psi(y)=a_0 y+a_F y^(-2)+O(y^(-5)), y->+infinity,
    Psi(y)=c_0 exp(-iy^3/3-i alpha_1 y)
                       (1+O(exp(eta y))), y->-infinity,       (11)

where a_F denotes the second illuminated expansion coefficient (not the
Airy zero modulus a_1), eta>0 and c_0 is nonzero, with each fixed derivative interpreted
termwise. The second formula concerns Psi, not an actual-current error.
The coefficient and coordinate of the actual leading term are identified
next. A frozen parabolic model alone would not make that identification.

### 2.2. The next illuminated coefficient from the ACTUAL planar equation

We prove on the open illuminated boundary that

    d_1(x)=kappa(x)/(alpha.nu(x))^2,                         (12a)

where kappa>0 is curvature. Only then will we let x approach a tangency.
This order of limits does not require a GO remainder uniform to tangency.

Let Phi_K(x)=i H_0^(1)(K|x|)/4 and let D_K be the boundary integral
operator with kernel partial_(nu(x))Phi_K(x-y), using positive arclength.
Green representation and its exterior normal jump give the exact identity

    q+2D_K q=2 partial_nu exp(iK alpha.x).

It also follows from ER09(2.4) with G=-2Phi_K. The actual solution satisfies
this identity at every K, even where the simple integral equation is not
invertible. Define the incident-demodulated operator

    mathcalD_K a(x)=exp(-iK alpha.x)
                   D_K[exp(iK alpha.y)a(y)](x).

We claim, at each fixed illuminated x, with c=-alpha.nu(x)>0,

    mathcalD_K V(x)
       =-i kappa(x)d_0(x)/(4K c^3)+O_x(K^(-2)).              (12b)

Here is the local oscillatory calculation including the remote part.
Use oriented arclength t centered at x, a unit tangent T, and
Y(t)=x+tT-kappa t^2 nu/2+O(t^3). On a small fixed neighborhood set
h=sgn(t)|Y(t)-x|. Then h=t+O(t^3) is a smooth diffeomorphism,

    nu.(x-Y(t))/|x-Y(t)|=|h|g(h), g(0)=kappa/2,
    phi(h)=alpha.[Y(t(h))-x], phi'(0)=alpha.T=:a,

and |phi'|<1 with a fixed margin after shrinking this neighborhood.
The local integral, with a smooth cutoff, is exactly

    -i/4 integral K|h|H_1^(1)(K|h|) exp(iK phi(h)) B_K(h)dh,

where B_K contains g, dt/dh, the cutoff and V(Y(t(h))). Its derivatives
are uniformly bounded on this fixed illuminated chart, and
B_K(0)=(kappa/2)d_0(x)+O(K^(-1)) by the actual classical expansion.

The outgoing Fourier identity is, as an Abel boundary value,

    integral_R H_0^(1)(K|h|) exp(i xi h)dh
         =2(K^2-xi^2)^(-1/2), |xi|<K.

It follows directly by taking the tangential Fourier transform of the
two-dimensional outgoing fundamental solution: the transformed normal
ODE has outgoing solution i exp(i sqrt(K^2-xi^2)|n|)/(2sqrt(K^2-xi^2)),
whose normal derivative jump is -1. Differentiate at fixed xi to get

    integral_R K|h|H_1^(1)(K|h|) exp(iK xi_0 h)dh
         =2/[K(1-xi_0^2)^(3/2)], |xi_0|<1.                 (12c)

These identities may first be taken with Im K>0 and then with the
outgoing boundary value; hence conditional Fourier integrals are not
treated as absolutely convergent integrals.

For explicit error control in applying(12c), Fourier-invert its kernel
and use the double oscillatory integral with phase phi(h)+h xi_0.
Its critical point is h=0, xi_0=-a; its Hessian has determinant -1 and
signature zero. On a compact xi_0 neighborhood of -a the multiplier is
K^(-1) times a smooth function. The two-variable stationary-phase
formula therefore has leading term
2B_K(0)/[K(1-a^2)^(3/2)] and error O(K^(-2)).
Outside that neighborhood integration in h or xi_0 is nonstationary.
The multiplier's only distributional singularities are at xi_0=+/-1,
which are separated from -phi'(h); there repeated integration in h
gives O(K^(-M)) for any prescribed M. The cutoff away from h=0 is
handled the same way. Thus the use of the full-line multiplier has
the asserted local error, not an uncontrolled sharp truncation error.
Since 1-a^2=c^2, this proves the local term in(12b).

For completeness consider y away from x on the full wall. After extracting
the outgoing Hankel phase, its phase is |x-y|+alpha.(y-x). At a critical
point in boundary arclength,

    [alpha-(x-y)/|x-y|].T(y)=0.

The chord direction v=(x-y)/|x-y| has v.nu(y)<0 by strict convexity.
If y were illuminated, alpha.nu(y)<0 too, so two unit vectors with
equal tangent component and negative normal component must coincide:
v=alpha. But at the illuminated receiving point x the backward ray
x-l alpha, l>0, lies strictly on the exterior side of its support line,
so it cannot contain another boundary point. At tangency the same
critical equation would force v tangent, which is also impossible for
a strict chord. Therefore every remote critical point belongs to a
compact subset of shadow. The actual current and all its derivatives
there are O(K^(-M)) for any M. On the remainder of the remote wall the
phase is nonstationary; repeated integration by parts, the Hankel
symbol expansion and the derivative bounds from(10) give O(K^(-M))
after taking sufficiently many fixed derivatives. This proves(12b)
for the whole actual source, including every propagation path.

Finally V+2mathcalD_K V=2i alpha.nu and
V=d_0+K^(-1)d_1+O(K^(-2)). Since d_0=-2ic, comparison gives

    d_1=i kappa d_0/(2c^3)=kappa/c^2,

which is(12a). No claim about a formal parabolic solution was used.

### 2.3. Exact Airy saddle constants and matching of the curvature scale

The standard Airy expansion, in the closed sectors used here, is

    Ai(z)=(2sqrt(pi))^(-1)z^(-1/4)exp(-2z^(3/2)/3)
                   [1-(5/48)z^(-3/2)+O(z^(-3))].

This is DLMF9.7.1,9.7.2,9.7.5 with its differentiated asymptotics and
complex-sector remainder. At z=exp(-i pi/3)x, x>0, it gives

    1/A(-x)=2sqrt(pi)exp(-i pi/12)x^(1/4)
       exp(-2i x^(3/2)/3)[1+(5i/48)x^(-3/2)+O(x^(-3))].

For y>0 large the reciprocal-Airy Fourier integral has its single
illuminated saddle at x=y^2 on the negative-zeta part. Put x=y^2 v.
Its phase is y^3 phi(v), phi(v)=v-(2/3)v^(3/2), and its leading
amplitude is v^(1/4). At v=1,

    phi''=-1/2, phi'''=1/4, phi''''=-3/8,
    a=1, a'=1/4, a''=-3/16, a(v)=v^(1/4).

The first stationary-phase correction relative to the leading term is
i/y^3 times

    a''/(2phi'')-a'phi'''/(2phi''^2)
      -a phi''''/(8phi''^2)+5a phi'''^2/(24phi''^3)
       =3/16-1/8+3/16-5/48=7/48.

The reciprocal-Airy amplitude contributes another 5i/(48y^3).
The Gaussian factor is exp(-i pi/4)sqrt(4pi/y^3), and the scaling
prefactor is 2sqrt(pi)exp(-i pi/12)y^(5/2). Multiplying and then
including exp(-iy^3/3) from the definition of Psi yields

    Psi(y)=4pi exp(-i pi/3)[y+(i/4)y^(-2)+O(y^(-5))].       (13)

The saddle is localized on the outgoing contour with a smooth cutoff;
outside it the analytic phase is nonstationary. Repeated contour
integration by parts, with the Airy symbol bounds, gives the required
remainder, consistently with the differentiable expansion(11). Thus
a_0=4pi exp(-i pi/3) and a_F/a_0=i/4, with the contour orientation
in the statement. No unsigned coefficient has replaced its complex value.

Let v be signed normal angle at either tangency, increasing from illumination
to shadow, so alpha.nu=sin(v), and let r be its curvature radius. The
abstract source coordinate has Zeta(v)=-b v+O(v^2), b>0. Write
B=b_00(0). On each fixed illuminated point the actual GO coefficients
and(10)-(11) give exactly the DGS(5.15) matching equations

    d_0=a_0 b_00 Zeta,
    d_1=a_0(b_01 Zeta+b_10)+a_F b_00 Zeta^(-2).

The smoothness of b_01,b_10,b_00 at glancing matters. Differentiating
the first equation at zero from the illuminated side gives

    B=-2i/(a_0 b).

Multiply the second by v^2 and let v tend to zero through illumination.
By(12a) its left side tends to 1/r. The bounded first two terms on
the right vanish, and the last term tends to

    a_F B/b^2=-2i(a_F/a_0)/b^3=1/(2b^3).

Therefore b^3=r/2 and B=-2i/(a_0 b_r). This identifies the ACTUAL
principal coefficient and coordinate, not merely a possible model:

    Zeta=-b_r v+O(v^2), b_00=-2i/(a_0 b_r)+O(v),
    N V(v=u/N)->A_r(u)=(-2i/b_r)F(-b_r u).                (15)

All original incident multipliers exp(iK alpha.x) have been retained.
For a check on the normal and Wronskian constants, set
W_0=Ai A'-Ai' A. The Airy ODE makes W_0 constant, and
Ai(0)Ai'(0)=-sqrt(3)/(6pi) gives
W_0=exp(-i pi/6)/(2pi)=-2i/a_0. Thus the frozen outgoing normal
problem would give (W_0/b_r)Psi(-b_r u), the same coefficient. This
check is not the premise of the actual-source identification.

### 2.4. Fixed logarithmic strips and the global algebraic bound

On each actual wall459d gives radius and all needed source-parameter jet
changes O(E), with frequency and incidence obtained by exact similarity
on the fixed reference bodies. For |u|<=DlogK, D fixed,

    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).

For u>=u_0 large the first-pole term(11) is nonzero and has modulus
comparable to exp(-beta b_r u). Its logarithmic derivative and every
fixed higher derivative divided by itself grow at most polynomially
in u. Hence changes of the argument give relative errors
O((E+N^(-1))(logK)^C), and each retained (l,m)!=(0,0) term has an
extra K^(-2l/3-m) times a fixed polynomial in logK. For the additive
remainder in(10), choose M>1/3+beta b_r D+1, enlarging it for the
finitely many other fixed losses if necessary. Then N R divided by
the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
are made before K grows; the physical sequence never changes.

Consequently the actual envelope relative to the full canonical A_r
is 1+o(1) on that strip, with the same bound for the squared modulus
and complex square. Replacing A_r by the first pole introduces the
additional O(exp(-eta b_r u_0)) error. This is uniformly small for
large fixed u_0, but is not falsely declared o_K(1). On compact u
sets convergence is additive, so no division by a possibly zero current
is made. These conclusions follow from the complete-current expansion;
a second propagation path is included in its actual remainder.

We also need a low-order global consequence of the same input, already
derived in the proof of fact_id459d8bd60c5aab79. For clarity its derivation
is repeated as an internal estimate. Retain l=0,1 and m=0 in DGS's
normalized global expansion. The l=1 term and remainder are O(K^(-1)).
The differentiated illuminated/shadow asymptotics give
|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(alpha.nu,0), |V|<=C,                       (16)

where ell_g is arclength distance to the nearer tangency on either side.
The constants are uniform for the similarities and incidences at issue.
This algebraic estimate does not supply an exponentially weighted
full-shadow estimate. The latter is supplied, at a possibly small rate,
by the separate accepted predecessor0cd40f0fda527b7d.

## 3. Both glancing points, trace, and the original complex square

At the upper point use theta=pi/2+u/N; at the lower use
theta=-pi/2-u/N. In both coordinates u>0 is shadow. Fact459d gives,
uniformly on each fixed u interval and |z|<=Z,

    N d.Y_j=r_j u+o(1), e.Y_j=+r_j+o(1) at the top,
    N d.Y_j=r_j u+o(1), e.Y_j=-r_j+o(1) at the bottom,
    N(a.n)=u+z/t+o(1) at the top,
    N(a.n)=u-z/t+o(1) at the bottom,
    ds_Y=(r_j+o(1))du/N.                                 (17)

In particular N times the glancing longitudinal displacement is O(NE^2)
and tends to zero. This is where the same459d balancing is essential.
An arbitrary O(E) longitudinal displacement would not suffice for every
other scale considered in the project.

The trace integrand of N^4 Pi therefore tends at the two ends to

    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.
                                                                  (18)

All normal factors retain their signs. In the real matrix encoding the
complex square is

    chi(Pi_j)=integral exp(2tN a.Y_j)(a.n)
                         exp(2iK d.Y_j)V_j^2 ds_Y.        (19)

On a compact u interval the phase derivative in (19) is
2K rho_(K,j)cos(u/N)/N, up to the orientation already fixed, and has
absolute value >=cN^2. The scaled amplitude and its first u derivative
are bounded by (10). Integration by parts with a smooth cutoff therefore
gives O(N^(-2)). A nonsmooth interval follows by smooth approximation,
since the trace absolute value bounds the complex-square absolute value.
No glancing phase was rotated away. The upper and lower oscillations are
handled separately; no cancellation between them is assumed.

Substitution y=-b_r u in (18) gives

    integral exp(2tr u)|A_r(u)|^2 du=(4/b_r^3)J(p)=8J(p)/r,
    integral u exp(2tr u)|A_r(u)|^2 du=(2/b_r^4)J'(p).

Thus (18) integrates to 2H_r(t,z). Vanishing of (19) and the exact
identity

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]]

give the scalar matrix in (2), once the complete tails have been paid.

## 4. Complete tails and the precise conditional transfer

Fix I=[t_0,T] as in A. On the illuminated side put v=-u/N>=0.

exec
/bin/bash -lc "rg -n '"'^##|''^###|logarith|envelope|pole|A_r|c_r|Zeta|a_0'"' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
10:## statement
67:    a_0=4pi exp(-i pi/3),
69:    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
124:**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
137:They follow from actual logarithmic glancing strips, not a fixed-margin
213:## proof
214:## 2. Actual source input and identification of its Airy coefficient
223:### 2.1. Exact published source input and its normalization
234:                         Psi^(l)(N Zeta(alpha,x))+R, N=K^(1/3),
238:sum has this bound. The coefficients and real Zeta are smooth in position
239:and incidence; Zeta is positive in illumination, negative in shadow, and
272:    Psi(y)=a_0 y+a_F y^(-2)+O(y^(-5)), y->+infinity,
282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
425:a_0=4pi exp(-i pi/3) and a_F/a_0=i/4, with the contour orientation
430:abstract source coordinate has Zeta(v)=-b v+O(v^2), b>0. Write
434:    d_0=a_0 b_00 Zeta,
435:    d_1=a_0(b_01 Zeta+b_10)+a_F b_00 Zeta^(-2).
440:    B=-2i/(a_0 b).
446:    a_F B/b^2=-2i(a_F/a_0)/b^3=1/(2b^3).
448:Therefore b^3=r/2 and B=-2i/(a_0 b_r). This identifies the ACTUAL
451:    Zeta=-b_r v+O(v^2), b_00=-2i/(a_0 b_r)+O(v),
452:    N V(v=u/N)->A_r(u)=(-2i/b_r)F(-b_r u).                (15)
458:W_0=exp(-i pi/6)/(2pi)=-2i/a_0. Thus the frozen outgoing normal
462:### 2.4. Fixed logarithmic strips and the global algebraic bound
468:    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
469:    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).
471:For u>=u_0 large the first-pole term(11) is nonzero and has modulus
472:comparable to exp(-beta b_r u). Its logarithmic derivative and every
479:the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
482:Consequently the actual envelope relative to the full canonical A_r
484:and complex square. Replacing A_r by the first pole introduces the
496:|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
497:zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves
508:## 3. Both glancing points, trace, and the original complex square
527:    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.
547:    integral exp(2tr u)|A_r(u)|^2 du=(4/b_r^3)J(p)=8J(p)/r,
548:    integral u exp(2tr u)|A_r(u)|^2 du=(2/b_r^4)J'(p).
558:## 4. Complete tails and the precise conditional transfer
600:Choose D once so that the exponent is <-2. On the remaining logarithmic
622:logarithmic strip. Phase integration by parts costs at most another
635:## 5. A complete actual-current barrier at the first pole
649:The simple first Airy pole and (11) give, as u->+infinity,
651:    |A_r(u)|^2=(1/(b^2 Ai'(-a_1)^2))
657:comparison. Geometric errors in the exponent and in the pole argument are
659:change of the actual wall does not shift the logarithmic threshold.
686:have at most polynomial logarithmic growth. The original phase derivative
694:unit-width logarithmic strip would contribute at least
705:## 6. Fourier norm and the Airy covariance identity
718:    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.
720:Since |a_0|=4pi this is(5). The cubic has modulus one on the real
778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
818:from below, because the next outgoing pole leaves a strict exponential
829:proves the stated canonical sign near the outer first-pole threshold.
832:of J, a first-pole singularity, and positivity of f do not suffice by
847:## 8. The exact first formal action threshold of these reference bodies
919:This proves the formal action geometry supporting the first-pole
923:## 9. Source scope and the sharp-action conditional consumer
927:has first pole t_c(r_+). Section5 proves an actual failure of finite
949:Gamma_K/(t_c(R)-O(E))+O(E^2). The logarithmic matching argument of
955:first-pole ceiling.
960:459d8bd60c5aab79 and0cd40f0fda527b7d. The complete first-pole barrier
965:## intuition
966:Identify the actual leading Fock coefficient by matching the first singular illuminated correction, derived directly from the planar double-layer equation, to the reciprocal-Airy saddle. Combine this with the accepted complete weighted norm for subcritical tightness, and separately extract relative first-pole behavior on fixed logarithmic glancing strips to obtain full signed matrix barriers. All-middle sign and sharp-action source control remain open.

exec
/bin/bash -lc "sed -n '380,560p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is

exec
/bin/bash -lc "sed -n '635,705p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## 5. A complete actual-current barrier at the first pole

Let j be fixed and put r=r_j, b=b_r, tc=t_c(r). On the entire negative
signed set {a.n<0}, (16) and the illuminated estimates of Section4 give

    ||N^4 integral_(a.n<0) exp(2tN a.Y)(a.n)
                         Q(w)Q(w)^T ds_Y||<=C_(t,Z).     (23)

Indeed the negative signed set is contained in illumination together
with a shadow strip of width O_Z(N^(-1)); the latter is handled by(15).
The bound is
uniform for bounded z and for t in any compact subset of (0,infinity).
Every other part of the full boundary matrix is positive semidefinite.

The simple first Airy pole and (11) give, as u->+infinity,

    |A_r(u)|^2=(1/(b^2 Ai'(-a_1)^2))
                     exp(-2beta b u)(1+O(exp(-eta b u))). (24)

On any strip u_0<=u<=DlogK with D fixed, Section2 transfers this as a
relative asymptotic for the ACTUAL squared current N^2|V|^2. The entire
finite expansion and its algebraic remainder are retained in making this
comparison. Geometric errors in the exponent and in the pole argument are
O((logK)^C/N+E(logK)^C+NE^2)=o(1). In particular the O(E) radius
change of the actual wall does not shift the logarithmic threshold.

At t=tc use a smooth cutoff in u which is one on
[2u_0,(D/2)logK], zero below u_0 and above DlogK, and lies in [0,1].
For large u_0 all signed normal factors on it are positive uniformly in
|z|<=Z. The spatial exponential and the decay in(24) cancel. Its scaled
trace is bounded below by c_Z integral_(2u_0)^((D/2)logK)u du,
and hence by c'_Z(logK)^2.

For its complex square, keep the entire canonical Psi in the amplitude
and the original 2K d.Y as the phase. The phase has first derivative
>=cN^2. Equation(11) bounds the weighted canonical amplitude and its
derivative by fixed polynomials in logK, including the cubic oscillation.
Integration by parts
shows chi=o((logK)^2). Relative source errors give the same bound without
differentiating any unproved remainder. Matrix reconstruction makes the
cutoff matrix >=c''_Z(logK)^2 I_2. Adding all positive portions and
subtracting(23) proves(3).

For t>tc use a fixed smooth nonzero nonnegative cutoff translated to
the interval [DlogK-1,DlogK]. The scaled trace on this interval is at
least

    c_Z logK exp(2r(t-tc)DlogK)
             =c_Z logK K^(2r(t-tc)D).                    (25)

The ratios of its weighted amplitude and derivative to this lower bound
have at most polynomial logarithmic growth. The original phase derivative
is again >=cN^2, so chi/trace=o(1). Relative source errors also tend to
zero. Given A_*, choose D so that 2r(t-tc)D>A_*+1, then choose the
finite expansion order M for this D. Subtraction of(23) gives(4).
The choice of a higher M for a fixed D does not change the physical
source, sequence or problem.

Finally, if(W_gamma) held with gamma>tc and exponent mu, the same
unit-width logarithmic strip would contribute at least

    c N^(-3) exp(2r(gamma-tc)DlogK)
      =c K^(-1+2r(gamma-tc)D)                            (26)

to its nonnegative left side. Choose D with
-1+2r(gamma-tc)D>mu. This contradicts(W_gamma). Thus its maximal
possible exponential rate is at most tc, even with arbitrary polynomial
loss. This is a local necessary ceiling; it is not a theorem attaining
that rate or excluding an earlier nonlocal action obstruction.

## 6. Fourier norm and the Airy covariance identity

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
/bin/bash -lc "sed -n '560,650p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

## intuition
The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

codex
The estimates cover the full inner wall and outer negative contribution, and the sector split includes all unit directions. The finite-strip argument also controls both real phase eigenvalues. I found no errors or gaps and am preparing the JSON verdict.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..01b8f3c6653d4efb02ac26eaf1be06f02c0f94d6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..01b8f3c6653d4efb02ac26eaf1be06f02c0f94d6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..01b8f3c6653d4efb02ac26eaf1be06f02c0f94d6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..01b8f3c6653d4efb02ac26eaf1be06f02c0f94d6
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T194007Z_37719dac3980/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
63,842
{
  "verification_report": {
    "summary": "The proof is correct. The statement and Sections 2–10 were checked sequentially against the recorded statements and relevant proof estimates of facts 459d8bd60c5aab79, 4a6b18fc73ef4082, 209e370a8eed8fc1, and 51d952a7eaff5c6e. Their geometry, similarity-family hypotheses, coefficient-one incident fields, current normalization, curvature actions, and real-phase matrix conventions match the present application. The cited portions of 4a justify the global algebraic envelope, illuminated expansion, compact glancing limits, logarithmic-strip estimates, and first-pole modulus used here. The strict threshold ordering and support-height estimates are valid. Section 4 bounds the entire inner absolute matrix by combining illuminated endpoint estimates, subcritical logarithmic shadow strips, and the complete-current action bound from 209. Section 5 covers the entire negative outer half-wall and retains the required polynomial factor. Section 6 uniformly controls growing forward angles through the actual endpoint-height gaps. Section 7 uses only finite positive strips; its trace growth and separate nonstationary complex-square estimates establish the smallest-eigenvalue bound for both original real phases, uniformly on the stated compact parameter set. The transverse height comparison and backward illuminated offset patches cover the remaining directions, including a=-d. All constants and cutoffs can be chosen in the stated order, followed by one uniform threshold on the original sequence. The sector assembly and exact factor k^2 L give inequality (1). Zero-weight balance is a legitimate additional property of the selected sequence and need not enter the positive-weight comparison. No prohibited conditional narrowing, unsupported historical premise, or new external-paper theorem is used. No critical errors or gaps were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
