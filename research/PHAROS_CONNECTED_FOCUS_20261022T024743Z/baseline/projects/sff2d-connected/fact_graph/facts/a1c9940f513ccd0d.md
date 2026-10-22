---
fact_id: a1c9940f513ccd0d
problem_id: sff2d-connected
author: max3
predecessors: [459d8bd60c5aab79, 209e370a8eed8fc1, f5e1683a4b201c5b, 2c70d48633464a58, 4a6b18fc73ef4082, e0460bad3d8c889a, c5ae9d82b36c6128, 842659e279146cc0, 243aa2f84cb97272]
glossary_introduces: {}
external_refs: []
---

## statement
Fix the original physical k>0 and d in S^1, and let e be the counterclockwise
quarter-turn of d. Fix

    epsilon=1/1000, 0<delta<=epsilon/40000,
    R=1+epsilon, r_b=1+2epsilon/3.

For the laboratory normal angle theta modulo 2pi put

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

A prime here means theta differentiation. Let B_j be the bounded
interiors of these analytic strictly convex curves.

Choose ONCE an entire exact balanced sequence furnished by fact_id
459d8bd60c5aab79. For every sufficiently large integer m its
selected K=K_m>0 tends to infinity. With one fixed C_*>0,
s_K>0 and real phi_K,psi_K, write

    L=K/k, N=K^(1/3), E_K=log(2+K)/K,
    A_+=L s_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_* E_K,
    |K_m-pi m/(161epsilon/60)|<=C_* log(2+pi m/(161epsilon/60)).

R_beta denotes counterclockwise rotation by beta. The physical obstacles
satisfy closure(A_-) contained in A_+. Their rescaled support functions
and walls in the SAME laboratory normal angle are

    H_(K,+)(theta)=s_K H_+(theta+phi_K),
    H_(K,-)(theta)=H_-(theta+psi_K),
    Y_(K,j)=H_(K,j)n+H_(K,j)'T,
    rho_(K,j)=H_(K,j)+H_(K,j)'',
    ds_Y=rho_(K,j)dtheta, kappa_(K,j)=1/rho_(K,j).

These formulas agree exactly with the rotated parameterizations in
459d, since R_beta n(theta+beta)=n(theta), and similarly for T.
Every prescribed finite support-function jet differs from its reference
jet by O(E_K), by fact_id 459d8bd60c5aab79. All normals are
material-to-fluid normals.

Let U_j(x)=exp(ik d.x)+s_j(x) be the actual sound-soft total field,
satisfying (Delta+k^2)U_j=0 in the complete exterior of A_j,
with zero complete boundary trace and outgoing
two-dimensional Sommerfeld scattered field s_j. Define

    q_j=partial_(nu_j) U_j,
    w_(K,j)(theta)=q_j(LY_(K,j)(theta))/k,
    W_(K,j)=(Re w_(K,j),Im w_(K,j))^T,
    Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds_x,
    DeltaP=P_+-P_-,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    DeltaPi=Pi_+-Pi_-.

Here tau,sigma>=0, a in S^1, and all matrix comparisons are comparisons
of real symmetric quadratic forms. I_2 denotes the 2 by 2 identity.
The original phases of both physical fields are retained. The selected
sequence has P_+(0,a)=P_-(0,a) exactly. Section 10 checks its exact
four-observable identities; sections 2--7 do not need that balance.

Let Ai be the standard real Airy function, Ai''(x)=x Ai(x), with its
decaying positive-real-axis normalization. Let a_1>0 be its first zero
modulus, Ai(-a_1)=0, and set

    D_A=Ai'(-a_1),
    omega=exp(i pi/3),
    lambda=sqrt(3) a_1/2^(4/3),
    mu=a_1/2^(4/3),
    T_g=lambda r_b^(-2/3).

For theta in the closed shadow interval [pi/2,3pi/2] define BOTH paths

    S_(K,j,1)(theta)=integral_(pi/2)^theta rho_(K,j)(v)^(1/3)dv,
    S_(K,j,2)(theta)=integral_theta^(3pi/2) rho_(K,j)(v)^(1/3)dv,
    Gamma_(K,j)=lambda min(S_(K,j,1),S_(K,j,2)).

On the complementary illuminated interval put Gamma_(K,j)=0. At either
tangency the definitions agree. These are precisely the actual
integrals of kappa^(2/3) ds_Y on the two shadow paths. Reference
quantities S_(j,g), Gamma_j omit K and use rho_j.

For t>0 define

    Phi_(K,j)(t,a,theta)=t a.Y_(K,j)(theta)-Gamma_(K,j)(theta),
    B_K(t,a)=max{
       max_theta Phi_(K,-)(t,a,theta),
       max_(a.n(theta)<=0) Phi_(K,+)(t,a,theta)}.             (1)

Thus B_K includes the ENTIRE inner wall and the ENTIRE closed negative
outer-normal half-circle. It is not the maximum on a selected cap.

### The theorem, with all quantifiers

There are constants K_*>1, K_all>=K_*, and c>0, depending only
on the fixed k,d,epsilon,delta, reference bodies and selected sequence
bounds, with the following conclusions. Put

    c_g=epsilon^(3/2)/400.

(A) For EVERY selected K>=K_*, EVERY a in S^1 and EVERY t>=T_g,

    DeltaP(tN/L,a)
       >=c k^2 L K^(-2/3)
                   exp{2N[B_K(t,a)+c_g t]} I_2 >0.         (4)

There is no upper bound on t. The complete B_K is exactly (1).
K_* is chosen once before a and t. The proof constructs a finite
menu of closed outer normal-angle intervals, independent of K,a,t;
for every (a,t) one menu index works for all selected K>=K_*.
Both real phase components in (4) are the original physical ones.

(B) For EVERY selected K>=K_all the SAME physical pair satisfies

    P_+(0,a)=P_-(0,a)                      for EVERY a in S^1,
    DeltaP(tau,a) is positive definite     for EVERY tau>0
                                               and EVERY a in S^1.   (4b)

Equivalently, b^T DeltaP(tau,a)b>0 for every nonzero real column
vector b in R^2, simultaneously for all those tau,a. One K_all
works for the complete positive half-line of weights and all
directions. No geometry, root, delta or incident phase is selected
again after the initial sequence.

(C) Define S_W(k,d) to be the following auxiliary separation assertion.
For EVERY pair D,Omega of nonempty bounded connected open subsets of
R^2 with one-sided embedded C-infinity complete connected boundaries
and connected complete exteriors, with closure(D) contained in Omega,
solve the two complete exterior sound-soft scattering problems for
the same original plane exp(ik d.x), each with incident coefficient
one. Define q,Q and P for these fields by the same formulas above,
with the material-to-exterior normals and positive arclength.
If P_Omega(0,a)=P_D(0,a) for every a in S^1, the assertion asks for

    some tau>0, some a in S^1, and some b in R^2\{0}
    such that b^T[P_Omega(tau,a)-P_D(tau,a)]b<=0.            (S_W)

Then S_W(k,d) is false, for every fixed k>0 and d in S^1.
Each selected K>=K_all gives a counterexample, with D=A_- and
Omega=A_+. The obstacles are strictly nested, analytic and strictly
convex, and their fields are the independently solved original fields.
This is a falsification of (S_W), not a construction with equal
complete far fields and not a resolution of the original uniqueness
problem.

## proof
# Complete large-weight and all-positive-weight pressure theorem

Unconditional successor prepared by max3, 2026-10-21 UTC.
Provenance: the entire independently adopted conditional manuscript
GM a597e21c2844bb7c, SHA256
69af024d3655ed587bef15cd4cd03658fcade0fa55ef1e723cb4761b713785b1.
That frozen source remains an unverified conditional proof attempt.
This is a NEW full source, with C1--C2 discharged by accepted
fact_id f5e1683a4b201c5b and the finite-overlap consequence proved
inside the same theorem. Status: AUTHOR PROOF, UNVERIFIED until its
own native fact_submit accepts this whole unit.

All nontrivial geometry, finite-menu, original-phase Gram and complete
signed-comparison steps of the adopted proof are retained. The new
source ledger checks every clause of C1--C2 against the accepted
global theorem, including its finite coefficient bounds. No source
hypothesis remains conditional. Sections 2--7 establish the quantitative
large-weight conclusion; section 9 proves the all-weight conclusion
using four already accepted ranges. Section 10 verifies exact
zero-weight balance and states the precise auxiliary falsification.

The fixed smooth connected-obstacle uniqueness problem remains open.
No equality of complete far fields is assumed or asserted. Both
independent scattering problems use the original fixed k,d and the
same coefficient-one incident plane.

## 1. Definitions, accepted inputs, and the complete theorem

Fix the original physical k>0 and d in S^1, and let e be the counterclockwise
quarter-turn of d. Fix

    epsilon=1/1000, 0<delta<=epsilon/40000,
    R=1+epsilon, r_b=1+2epsilon/3.

For the laboratory normal angle theta modulo 2pi put

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

A prime here means theta differentiation. Let B_j be the bounded
interiors of these analytic strictly convex curves.

Choose ONCE an entire exact balanced sequence furnished by fact_id
459d8bd60c5aab79. For every sufficiently large integer m its
selected K=K_m>0 tends to infinity. With one fixed C_*>0,
s_K>0 and real phi_K,psi_K, write

    L=K/k, N=K^(1/3), E_K=log(2+K)/K,
    A_+=L s_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_* E_K,
    |K_m-pi m/(161epsilon/60)|<=C_* log(2+pi m/(161epsilon/60)).

R_beta denotes counterclockwise rotation by beta. The physical obstacles
satisfy closure(A_-) contained in A_+. Their rescaled support functions
and walls in the SAME laboratory normal angle are

    H_(K,+)(theta)=s_K H_+(theta+phi_K),
    H_(K,-)(theta)=H_-(theta+psi_K),
    Y_(K,j)=H_(K,j)n+H_(K,j)'T,
    rho_(K,j)=H_(K,j)+H_(K,j)'',
    ds_Y=rho_(K,j)dtheta, kappa_(K,j)=1/rho_(K,j).

These formulas agree exactly with the rotated parameterizations in
459d, since R_beta n(theta+beta)=n(theta), and similarly for T.
Every prescribed finite support-function jet differs from its reference
jet by O(E_K), by fact_id 459d8bd60c5aab79. All normals are
material-to-fluid normals.

Let U_j(x)=exp(ik d.x)+s_j(x) be the actual sound-soft total field,
satisfying (Delta+k^2)U_j=0 in the complete exterior of A_j,
with zero complete boundary trace and outgoing
two-dimensional Sommerfeld scattered field s_j. Define

    q_j=partial_(nu_j) U_j,
    w_(K,j)(theta)=q_j(LY_(K,j)(theta))/k,
    W_(K,j)=(Re w_(K,j),Im w_(K,j))^T,
    Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds_x,
    DeltaP=P_+-P_-,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    DeltaPi=Pi_+-Pi_-.

Here tau,sigma>=0, a in S^1, and all matrix comparisons are comparisons
of real symmetric quadratic forms. I_2 denotes the 2 by 2 identity.
The original phases of both physical fields are retained. The selected
sequence has P_+(0,a)=P_-(0,a) exactly. Section 10 checks its exact
four-observable identities; sections 2--7 do not need that balance.

Let Ai be the standard real Airy function, Ai''(x)=x Ai(x), with its
decaying positive-real-axis normalization. Let a_1>0 be its first zero
modulus, Ai(-a_1)=0, and set

    D_A=Ai'(-a_1),
    omega=exp(i pi/3),
    lambda=sqrt(3) a_1/2^(4/3),
    mu=a_1/2^(4/3),
    T_g=lambda r_b^(-2/3).

For theta in the closed shadow interval [pi/2,3pi/2] define BOTH paths

    S_(K,j,1)(theta)=integral_(pi/2)^theta rho_(K,j)(v)^(1/3)dv,
    S_(K,j,2)(theta)=integral_theta^(3pi/2) rho_(K,j)(v)^(1/3)dv,
    Gamma_(K,j)=lambda min(S_(K,j,1),S_(K,j,2)).

On the complementary illuminated interval put Gamma_(K,j)=0. At either
tangency the definitions agree. These are precisely the actual
integrals of kappa^(2/3) ds_Y on the two shadow paths. Reference
quantities S_(j,g), Gamma_j omit K and use rho_j.

For t>0 define

    Phi_(K,j)(t,a,theta)=t a.Y_(K,j)(theta)-Gamma_(K,j)(theta),
    B_K(t,a)=max{
       max_theta Phi_(K,-)(t,a,theta),
       max_(a.n(theta)<=0) Phi_(K,+)(t,a,theta)}.             (1)

Thus B_K includes the ENTIRE inner wall and the ENTIRE closed negative
outer-normal half-circle. It is not the maximum on a selected cap.

For all large selected K the two rescaled bodies belong to the fixed
compact-similarity family with reference list B_+,B_-, scales [1/2,2],
all rotations, and zero translations. Use fact_id 209e370a8eed8fc1 on
this family with A_0=1. Fix its common action bound

    Gamma_*=(lambda/2)2^(1/3)
                   max_(j=+,-) integral_(boundary B_j) kappa_j^(2/3)ds,
    P=5/3+2Gamma_*, M=Gamma_*+1.                            (2)

In particular its accepted conclusion (A) is

    integral_(boundary Y_(K,j)) exp(2N Gamma_(K,j))|w_(K,j)|^2 ds_Y
                       <=C K^P/(log K)^2.                 (3)

The following source contract is REALIZED by accepted fact_id
f5e1683a4b201c5b on the outer rescaled body, at the fixed accuracy
M=Gamma_*+1 and A_0=1. Choose one positive c_b admissible for
that theorem and the width-uniform estimate of 209; the proof of f5,
section 1, explicitly supplies such a common choice. All finite orders
are fixed before K, a and t; its construction can and will have J>=1.
We retain the entire contract to make every source input of the lower
bound explicit. Section 8 gives its clause-by-clause native discharge.
It is an available conclusion, not an extra hypothesis of this theorem.

### C1. Complete periodic comparison with the original source

On the rescaled outer wall use positive arclength s modulo its perimeter
and normal coordinate r in (0,b_K), where b_K=c_b log K/N and c_b is
the common admissible constant just chosen. In this clause write X(s)=Y_(K,+)(s),
nu(s) for the outer normal, and kappa(s) for curvature. Put

    A(s,r)=1+omega kappa(s)r,
    calP_K=-omega^(-2)A^(-1)partial_r(A partial_r)
             -A^(-1)partial_s(A^(-1)partial_s)-K^2,
    p_c(s,r)=exp(iK d.[X(s)+omega r nu(s)]).

Let s_c be the continuation of the COMPLETE actual outgoing scattered
field U_+(L .)-exp(iK d. .) on the same contour. Explicitly, for r>0
it is the complete outgoing layer

    s_c(s,r)=-integral_(boundary Y_(K,+)) (i/4)
       H_0^(1)(K sqrt([X(s)+omega r nu(s)-X(v)].
                             [X(s)+omega r nu(s)-X(v)]))
                                  q_res(v)dv,
    q_res(v)=partial_(nu_Y)[U_+(L .)](X(v))=K w_(K,+)(v).

Here H_0^(1) is the Hankel function of order zero and first kind,
the dot product is complex bilinear, the square root has positive
imaginary part, and the wall value is its one-sided trace. This is
the exact continuation and trace convention in native 2c70 and 209.
The source contract
supplies one smooth periodic approximation S_app, constructed only from
this geometry and the coefficient-one plane, with S_app(s,0)=-p_c(s,0).
Use the SAME source cutoffs zeta_b and eta_K for the actual and
approximate fields; both equal one with zero normal derivative at r=0
and vanish near r=b_K. They are smooth and periodic in s where
applicable. No other cutoff property is hidden in this contract:
its full residual bound is required below. In accepted f5(G2), eta_K is exactly its theta_K, not the
inverse-deficit parameter of 209. Define

    U_c=zeta_b s_c+eta_K p_c,
    V_app=zeta_b S_app+eta_K p_c,
    e_K=U_c-V_app,
    w_app=omega^(-1)K^(-1)partial_r V_app(s,0).

The contract requires e_K to belong to the periodic H^2 domain with
zero Dirichlet traces at r=0 and r=b_K, the actual trace identity
omega^(-1)K^(-1)partial_r U_c(s,0)=w_(K,+)(s), and

    R_K=calP_K e_K
       =[calP_K,zeta_b](s_c-S_app)-zeta_b calP_K S_app,
    ||exp(N Gamma_(K,+))R_K||_(L2(ds dr))<=C K^(-M).         (C1)

All bottom lifts, normal cutoffs, tangential seams, both launches,
termination cutoffs and periodic returns belong to this full identity
and bound. The common incident forcing cancels on subtraction; it is
not discarded in either field. Constants and all finite construction
orders are independent of selected K, a and t. No derivative estimate
for the actual error is assumed.

### C2. The finite constructed wall transport and its normalization

Let g=1,2 be the two actual tangencies. On each directed shadow path
let u_g>=0 denote its positive arclength from its own tangency, and let
X_g(u_g) be that path, with X_g'(0)=d. Put

    c(u)=(2kappa(u))^(1/3), c(g)=c(0),
    H_u=-partial_y^2+2kappa(u)y, E(u)=a_1 c(u)^2,
    psi_u(y)=sqrt(c(u))Ai(c(u)y-a_1)/D_A,
    Gamma_g(u)=lambda integral_0^u kappa(v)^(2/3)dv,
    C_g(u)=exp{iK[d.X_g(0)+u]
                 +i omega a_1 2^(-1/3)N integral_0^u kappa(v)^(2/3)dv}.

The notation c(g) denotes the curvature scale at the launch; it is
distinct from the geometrical margin c_g introduced later. Let
A_sh=Gamma_1+Gamma_2, a positive constant on the shadow arc.
Choose one fixed smooth beta with 0<=beta<=1, beta=1 on
[0,3/4], and beta=0 on [7/8,infinity), and put
beta_g(s)=beta(Gamma_g(s)/A_sh).

For one fixed finite integer J>=1, the same approximation in C1 has,
on every shadow set separated by a fixed positive laboratory normal
angle from the tangencies, for all sufficiently large K,

    w_app(s)=N^(-1) sum_(g=1)^2 beta_g(s) C_g(s)
                    sum_(j=0)^J N^(-j) omega^(-1)
                                  partial_y a_(g,j)(u_g(s),0).        (C2a)

The threshold is uniform on each such separated set and over the
compact-similarity family. This is an exact finite formula for the
constructed trace, not a formula for the unknown actual field.

The profiles are smooth, have zero Dirichlet trace, and, for some
fixed C_J,P_J,c_J>0, satisfy

    |partial_u^v partial_y^w a_(g,j)(u,y)|
       <=C_J(1+y)^(P_J)exp(-c_J y^(3/2)),
       0<=v<=1, 0<=w<=2, 0<=j<=J, y>=0.

These bounds are uniform on each whole directed shadow path and
over the family. In particular the first two profiles belong to
the Dirichlet domain of H_u, and are C^1 into L2(0,infinity).
Their wall derivatives and one tangential derivative obey

    |partial_y a_(g,j)(u,0)|
       +|partial_u partial_y a_(g,j)(u,0)|<=C_J              (C2b)

uniformly on the full directed shadow path and the family. The first
two coefficient equations and the fixed launch are

    -omega(H_u-E(u))a_(g,0)=0,
    -omega(H_u-E(u))a_(g,1)=2i partial_u a_(g,0),
    a_(g,0)(0,y)=Ai(c(g)y-a_1)/D_A^2.                     (C2c)

Normal decay and zero boundary values allow projection of these
equations onto the ground state of H_u. These are the leading
equations of the exact global construction, not freely chosen
coefficients. The input phase exp(iK d.X_g(0)) remains in C_g at each
launch. Accepted f5 furnishes C1--C2 uniformly on the complete
compact-similarity family. Their use below is on the selected outer
body. Its small parameter called epsilon is N^(-1); it is distinct
from the fixed geometrical epsilon=1/1000 of this theorem.

### The theorem, with all quantifiers

There are constants K_*>1, K_all>=K_*, and c>0, depending only
on the fixed k,d,epsilon,delta, reference bodies and selected sequence
bounds, with the following conclusions. Put

    c_g=epsilon^(3/2)/400.

(A) For EVERY selected K>=K_*, EVERY a in S^1 and EVERY t>=T_g,

    DeltaP(tN/L,a)
       >=c k^2 L K^(-2/3)
                   exp{2N[B_K(t,a)+c_g t]} I_2 >0.         (4)

There is no upper bound on t. The complete B_K is exactly (1).
K_* is chosen once before a and t. The proof constructs a finite
menu of closed outer normal-angle intervals, independent of K,a,t;
for every (a,t) one menu index works for all selected K>=K_*.
Both real phase components in (4) are the original physical ones.

(B) For EVERY selected K>=K_all the SAME physical pair satisfies

    P_+(0,a)=P_-(0,a)                      for EVERY a in S^1,
    DeltaP(tau,a) is positive definite     for EVERY tau>0
                                               and EVERY a in S^1.   (4b)

Equivalently, b^T DeltaP(tau,a)b>0 for every nonzero real column
vector b in R^2, simultaneously for all those tau,a. One K_all
works for the complete positive half-line of weights and all
directions. No geometry, root, delta or incident phase is selected
again after the initial sequence.

(C) Define S_W(k,d) to be the following auxiliary separation assertion.
For EVERY pair D,Omega of nonempty bounded connected open subsets of
R^2 with one-sided embedded C-infinity complete connected boundaries
and connected complete exteriors, with closure(D) contained in Omega,
solve the two complete exterior sound-soft scattering problems for
the same original plane exp(ik d.x), each with incident coefficient
one. Define q,Q and P for these fields by the same formulas above,
with the material-to-exterior normals and positive arclength.
If P_Omega(0,a)=P_D(0,a) for every a in S^1, the assertion asks for

    some tau>0, some a in S^1, and some b in R^2\{0}
    such that b^T[P_Omega(tau,a)-P_D(tau,a)]b<=0.            (S_W)

Then S_W(k,d) is false, for every fixed k>0 and d in S^1.
Each selected K>=K_all gives a counterexample, with D=A_- and
Omega=A_+. The obstacles are strictly nested, analytic and strictly
convex, and their fields are the independently solved original fields.
This is a falsification of (S_W), not a construction with equal
complete far fields and not a resolution of the original uniqueness
problem.

## 2. Whole reference geometry: comparison with the circle envelope

All results in sections 2--7 are internal steps of this one whole
proof; the advisory geometry and phase documents are not predecessors.

For a radius r>0 let F_r(t,a) be the maximum over the complete circle
of t a.x minus its two-path curvature action, with zero action on
illumination. First take a=cos(alpha)d+sin(alpha)e,
0<=alpha<=pi/2. On the upper half-shadow, put theta=pi/2+u,
0<=u<=pi/2. The circle projection and shorter action are
r sin(u+alpha) and lambda r^(1/3)u. Illumination has maximal projection
r sin(alpha), and reflection of the lower half-shadow to the upper
half keeps the action and increases projection. Consequently

    F_r=max_(0<=u<=pi/2)
                 {tr sin(u+alpha)-lambda r^(1/3)u}.         (5)

The derivative in u is tr cos(u+alpha)-lambda r^(1/3), which decreases
on this interval. If tr^(2/3)cos(alpha)<=lambda, u=0 maximizes (5).
Otherwise, with v_r=arccos(lambda/(tr^(2/3))), its unique maximum is
u_r=v_r-alpha>0. The formula includes all circle walls and both paths.
For a.d<=0 the circle support point is illuminated, so F_r=tr.

On the same upper half-shadow the reference outer support function is

    H_+(u)=R+epsilon f(u),
    f(u)=(89/24)sin(u)^4-(81/40)sin(u)^6,
    f'(u)=sin(u)^3 cos(u)[89/6-(243/20)sin(u)^2].            (6)

Here f>=0, f'>=0, and f'(0)=0: the two brackets are bounded below
by 101/60 and 161/60 respectively after extracting sin(u)^4 and
sin(u)^3 cos(u). In particular integral_0^u f<=u f(u).
The outer curvature radius is R+epsilon(f+f''). By 459d it is
positive. Concavity of x^(1/3) on x>0 therefore gives

    integral_0^u rho_+^(1/3)dv
       <=R^(1/3)u+epsilon/(3R^(2/3))
                              [integral_0^u f(v)dv+f'(u)]. (7)

This keeps the contribution of f'', including its changing sign.
The outer reference body is invariant under reflection across the
d-axis. Its shadow radius is symmetric about u=pi/2; since it is
positive, the upper path is the shorter path on 0<=u<=pi/2.
Thus (7) bounds the actual minimum action at these test points.

At the active circle maximum u_R=v_R-alpha>0, the support
representation gives the projection
(R+epsilon f)sin(v_R)+epsilon f'cos(v_R). Using
lambda R^(-2/3)=t cos(v_R), (7) gives

    Phi_+(t,a,u_R)-F_R(t,a)
      >=epsilon t [ f(u_R)sin(v_R)+(2/3)f'(u_R)cos(v_R)
                      -(1/3)cos(v_R)integral_0^(u_R)f ].   (8)

The bracket is nonnegative: u_R<=v_R, and
u_R cos(v_R)<=v_R cos(v_R)<=sin(v_R), so even its first and
third terms have nonnegative sum. At the tangent maximum u=0,
f=f'=0, and the outer test value is exactly F_R.
Reflection gives the lower forward half of directions. For a.d<=0,
the outer support point is illuminated and has value
t H_+(n=a)>=tR=F_R. We have produced an outer test point of value
at least F_R for every direction, using the correct minimum action.

## 3. A strict margin over both complete bad walls

Suppose t>=T_g and put r_*=max{1,(lambda/t)^(3/2)}<=r_b.
For forward directions and r>=r_*, v_r is defined. At an active
shadow maximum, differentiating the envelope with respect to r gives

    partial_r F_r=t[sin(v_r)-(1/3)(v_r-alpha)cos(v_r)]
                         >=(2/3)t sin(v_r).                (9)

At a tangent maximum alpha>=v_r and partial_r F_r=t sin(alpha)
>=t sin(v_r). On [1,r_*] the maximum is tangent and the derivative
is nonnegative. The explicit maximum is continuous and piecewise
C^1 in r, so these derivative bounds integrate across switches.
For r_*<=r<=R we have lambda/t<=r_*^(2/3), including
r_*=1 when t>=lambda. Consequently

    sin(v_r)>=sqrt(1-(r_*/r)^(4/3)),
    1-(r_*/r)^(4/3)
        =integral_(r_*)^r (4/3)r_*^(4/3)s^(-7/3)ds
        >=(4/3)R^(-7/3)(r-r_*).

Integration of (9) yields

    F_R-F_1>=c_0 t(R-r_*)^(3/2)
             >=c_0 t(epsilon/3)^(3/2),
    c_0=8R^(-7/6)/(9sqrt(3))>1/2.                         (10)

For the last strict inequality use R^(7/6)<R^2<101/100 and
sqrt(3)<7/4, giving c_0>3200/6363>1/2. For backward
directions the stronger difference F_R-F_1=epsilon t holds.

The inner trigonometric polynomial has the elementary bounds

    ||p||_infinity<=16/3, ||p'||_infinity<=108/5,
    p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta),
    ||p+p''||_infinity<=96,
    |X_--n|<27delta.                                      (11)

The current delta range gives rho_->=99/100. On this interval the
derivative of the cube root is at most
(1/3)(99/100)^(-2/3)<100/297<11/32. Hence
|rho_-^(1/3)-1|<=33delta.

For a shadow angle theta=pi/2+u let l_1=u and l_2=pi-u.
For BOTH paths i=1,2 separately,

    (1-33delta)l_i<=S_(-,i)<= (1+33delta)l_i.

Taking their minima, rather than choosing a favorable inner path,
gives

    |Gamma_--Gamma_(circle,1)|
       <=33lambda delta min(u,pi-u)
       <=33pi lambda delta/2<52lambda delta.               (12)

On illumination both actions vanish. Consequently, on the ENTIRE
inner boundary and for EVERY direction,

    max Phi_- <=F_1+(27+52lambda/t)delta t
                <F_1+80delta t,                          (13)

because lambda/t<=r_b^(2/3)<R.

Put m_0=epsilon^(3/2)/100. The test point constructed above exceeds
the whole inner envelope by more than m_0 t. Indeed

    80delta<=epsilon/500<epsilon^(3/2)/12,
    c_0(epsilon/3)^(3/2)>epsilon^(3/2)/(6sqrt(3)).

Here sqrt(epsilon)>1/40 proves the middle strict inequality.
Using sqrt(3)<7/4, the difference exceeds
epsilon^(3/2)(2/21-1/12)=epsilon^(3/2)/84>m_0.
The backward margin epsilon t is stronger than (10).

It remains to compare the entire negative outer-normal set. For fixed
a the derivative of a.X_+(theta) is rho_+ a.T. Within the closed
half-circle a.n<=0 its only interior stationary point is n=-a,
the minimum of the projection. Thus its maximum occurs at the two
endpoints n perpendicular to a. Write s_a=|a.e| and c_a=a.d.
At either endpoint |cos(theta)|=s_a, |sin(theta)|=|c_a|,
and the projection equals H_+' a.T. Formula (6), or direct
differentiation of h, gives

    max_(a.n<=0) a.X_+
       <=epsilon s_a^3 |c_a|[89/6-(243/20)s_a^2]
       <=(89/6)epsilon s_a<=s_a.

Since Gamma_+>=0, the complete negative outer envelope is at most
t s_a<=F_1. This includes zero-normal endpoints and all their
illumination or shadow portions. Combining this with (10)--(13),
the same outer test point exceeds BOTH complete bad envelopes by
at least m_0 t.

Its normal is also uniformly positive. For a forward active maximum,
a.n=sin(v_R); for a tangent maximum a.n=sin(alpha)>=sin(v_R).
Since lambda/t<=r_b^(2/3), in either case

    a.n>=mu_0:=sqrt(1-(r_b/R)^(4/3))>0.                   (14)

For backward directions the chosen support point has a.n=1.

## 4. One finite menu, actual two-path stability, and unbounded t

Introduce q_c=lambda/t and q_max=r_b^(2/3). On the compact
parameter space calQ=S^1 x [0,q_max] define

    phi_j(a,q_c,theta)=a.X_j(theta)-q_c S_j(theta),
    b(a,q_c)=max{max_theta phi_-,
                  max_(a.n(theta)<=0) phi_+},

where S_j=Gamma_j/lambda. At q_c>0 these are Phi_j/t
and the corresponding bad envelope divided by t. At q_c=0 the
functions are defined directly, without an infinite exponent.
The outer support point then has a.n=1 and advantage at least
epsilon-80delta>m_0, by the positional comparisons above.
Thus the test-point margin m_0 and normal margin mu_0 hold at
EVERY parameter of calQ, including q_c=0.

Fix positive reference radius bounds rho_lo<=rho_+<=rho_hi and put
L_geom=rho_hi+q_max rho_hi^(1/3). The functions phi_+ are
L_geom-Lipschitz in theta globally: each action path has derivative
of modulus rho_+^(1/3), their minimum is Lipschitz, and the action
matches zero at either tangency. Also a.n is 1-Lipschitz.
The forbidden reference angles are

    F={pi/2,pi,3pi/2}.

They are the two tangencies and the unique shadow action tie.
Choose ONCE

    0<h<min{pi/64,mu_0/20,m_0/(20L_geom)}.                 (15)

At any parameter choose the test point theta_0 just proved. If its
distance from F is less than 4h, move it on the same side of the
nearest forbidden point to distance 4h; at a forbidden point either
side is permitted. Otherwise keep it. The move is at most 4h,
and the 4h neighborhoods of distinct forbidden angles are disjoint.
Let I be the closed interval of angular radius h around the new
center, interpreted as an arc of the normal-angle circle; a chart
crossing angle zero is unwrapped before arclength integration.
Every point of I is within 5h of theta_0 and at least 3h from F.
At this parameter,

    inf_I phi_+-b>3m_0/4, inf_I a.n>3mu_0/4.              (16)

Each I lies completely in open illumination or open shadow.
For a shadow I the difference D=S_(+,1)-S_(+,2) has
D'=2rho_+^(1/3), D(pi)=0. Therefore throughout I

    |D|>=6h rho_lo^(1/3),                                (17)

and the shorter-path label is constant. This is an unscaled
curvature-action gap. It remains meaningful at q_c=0, even though
q_c D vanishes there.

The function b is continuous: its inner maximum is over a fixed
compact set; for its negative outer maximum one can parameterize
the moving normal half-circle by a fixed closed interval, with
its center depending continuously on a. Continuity holds locally
in a angle charts and hence globally. The infima in (16) are
also continuous in (a,q_c) for fixed I. Each chosen interval
therefore serves an open relative parameter neighborhood on which

    inf_I phi_+-b>=m_0/2, inf_I a.n>=mu_0/2.              (18)

A finite subcover of calQ gives a fixed menu I_1,...,I_m.
Each has angular width 2h and a fixed illumination/shadow type;
each shadow interval has a fixed shorter-path label. For every
(a,t), select an index from this cover using (a,lambda/t).
This index is independent of K. No continuous global choice of
the index is needed.

Now use the finite-jet estimate of 459d. The actual radii stay
bounded above and below by positive constants. Each of the two
path integrals starts at the same laboratory angle pi/2 or
3pi/2, because the actual normals are exactly n(theta).
Smoothness of the cube root on that radius range gives

    ||Y_(K,j)-X_j||_infinity
        +max_g ||S_(K,j,g)-S_(j,g)||_infinity<=C E_K.

The inequality |min(x_1,x_2)-min(y_1,y_2)|
<=max_i|x_i-y_i| gives the same GLOBAL C^0 bound for the
minimum action. It follows that

    sup_(a,t>=T_g,theta,j)
         |Phi_(K,j)(t,a,theta)-Phi_j(t,a,theta)|/t
                                                     <=C E_K.       (19)

The bad normal sets a.n<=0 are exactly the same for both
parameterizations, so their complete maximum has the same bound.
Choose a single sequence threshold K_0 such that 2CE_K<=m_0/4.
Then the index selected using (18) obeys, for ALL selected K>=K_0,

    a.n>=mu_g:=mu_0/2 on I_l,
    A_(l,K)(t,a):=inf_(theta in I_l)Phi_(K,+)(t,a,theta)
           >=B_K(t,a)+c_g t,
    c_g=m_0/4=epsilon^(3/2)/400.                           (20)

The same reference comparison also holds. Actual arc lengths are
at least h rho_lo after increasing K_0.

Finally, the actual D_K=S_(K,+,1)-S_(K,+,2) has strictly
positive derivative 2rho_(K,+)^(1/3), and D_K-D=O(E_K).
Its unique zero is pi+O(E_K). Increase the same K_0 so that on
every shadow menu interval its shorter-path label agrees with
the reference one, its distance from the actual tie is at least
2h, and

    Gamma_long-Gamma_short>=Delta_g
              :=3lambda h rho_lo^(1/3)>0.                 (21)

The actual tangency separation is at least 3h. Fixed finite jets
of a chosen SINGLE path are uniformly controlled on these arcs;
no global differentiability of the minimum across its tie is used.

Equation (19) is deliberately divided by t before taking bounds.
The proof never requires tE_K or tNE_K to tend to zero. It therefore
covers arbitrarily large t, including weights beyond K^(2/3).
It also never approximates an optical phase by replacing Y_K with X.

## 5. Exact source-contract consumption on a shadow menu arc

Fix one shadow menu interval, with its actual rescaled arc denoted J_K.
All constants in this section are uniform for this finite menu and all
large selected K. A single global approximation at the order M in (2)
is used for every menu interval.

First apply the accepted complete periodic estimate 209(R) to the
ACTUAL difference e_K in C1, using precisely its actual minimum action:

    ||exp(N Gamma)(w_(K,+)-w_app)||_L2(complete outer wall)
       <= C K^(Gamma_*-2/3-M)/log K
       = C K^(-5/3)/log K.                                (22)

Restriction of this weighted wall norm to J_K costs no power of K.
This is the step that identifies the constructed approximation with
the original actual current. It does not follow from the existence
of a formal first mode or an unweighted small bulk error.

We next derive the leading wall coefficient from C2, rather than
postulating the diagnostic formula in the advisory phase note.
Let phi_u(y)=Ai(c(u)y-a_1). Its norm is

    integral_0^infinity phi_u(y)^2dy=D_A^2/c(u).             (23)

For completeness, the identity follows by differentiating
x Ai(x)^2-Ai'(x)^2, whose derivative is Ai(x)^2, and integrating
from -a_1 to infinity. The decaying Airy solution and its derivative
have zero contribution at infinity; at -a_1 the contribution is
-D_A^2. Also D_A is nonzero: a solution of the Airy equation with
both its value and derivative zero at a point is identically zero,
contrary to the defining normalization. Thus psi_u in C2 has real
coefficients, norm one, and

    <psi_u,partial_u psi_u>_L2=0.                         (24)

The zero-Dirichlet decaying kernel of H_u-E(u) is the one-dimensional
space spanned by psi_u. This is the same Airy ground eigenspace
specified in native fact_id 2c70d48633464a58; alternatively its
dimension is one by the Wronskian for the scalar Airy ODE.
Use the complex L2 inner product linear in its second argument.
The first equation in C2c therefore writes
a_(g,0)(u,y)=b_g(u)psi_u(y).
Pair the second equation with psi_u. Self-adjointness of H_u,
normal decay, and zero Dirichlet traces make its left side zero.
Using (24), the right side is 2i b_g'(u). Hence b_g is constant.
Matching the specified original launch at u=0 gives

    b_g=1/(D_A sqrt(c(g))),
    a_(g,0)(u,y)=sqrt(c(u)/c(g)) Ai(c(u)y-a_1)/D_A^2,
    B_(0,g)(u):=omega^(-1)partial_y a_(g,0)(u,0)
             =omega^(-1)c(u)^(3/2)/(D_A sqrt(c(g))).         (25)

The physical wall derivative has the factor K^(-1)N^2=N^(-1),
since y=N^2r; the same omega^(-1) applies to both path orientations.
Thus (25) is the leading coefficient of the actual normalized wall
approximation in C2a, not just of its bulk profile.

The leading equations in C2c have the correct exact-operator order.
Indeed, with h_K=N^(-1), z=-i omega/2, and
carrier exp{iK[d.X_g(0)+u]-zN integral_0^u E(v)dv}, remove
that carrier from calP_K and multiply by h_K^4.
The radial part contributes -omega^(-2)partial_y^2 at order zero;
the metric term K^2(A^(-2)-1) contributes -2omega kappa y;
the carrier detuning contributes 2izE=omega E.
Since -omega^(-2)=omega, their sum is -omega(H_u-E).
The only order-h_K term is -2i h_K partial_u.
All other metric, detuning-square, curvature-derivative and
second-tangential-derivative terms begin at order h_K^2.
This proves the first two equations used in (25) in exactly the
normalization of accepted f5, (C3)--(C5) and proof (45)--(48).

The local launch in (25) agrees with the accepted W_0 of 2c70;
it is not inferred just from nonzero current somewhere at tangency.
Formula (25) is also exactly accepted f5(C6), derived in its proof (53).
In particular it resolves the distinction between its constant
normalized-mode coefficient b_0 and its varying wall coefficient.
By the uniform positive curvature bounds and one curvature derivative,

    0<b_*<=|B_(0,g)|<=b^*, ||B_(0,g)||_C^1<=C.             (26)

These constants hold over the actual similarity family. Changes of
the original phase from the actual geometry remain in the carrier.

Write the carrier in real attenuation/phase form:

    C_g=e^(-N Gamma_g)e^(i vartheta_g),
    vartheta_g=K[d.X_g(0)+u_g]+mu N S_g.                   (27)

In any chosen global arclength orientation on J_K,
u_g'=varsigma_g is +1 or -1, constant for each branch. Therefore

    vartheta_g'=varsigma_g[K+mu N kappa^(2/3)],
    |vartheta_g'|>=K, |vartheta_g''|<=C N.                 (28)

The tangency factors in (27) are the original ones. Reversing the
path changes varsigma_g; it does not conjugate its field.

Let g_0 denote the shorter branch on J_K. By definition
Gamma_(g_0)/A_sh<=1/2, so beta_(g_0)=1 in C2a.
Using the finite higher-profile bounds C2b,

    ||exp(N Gamma)w_app
           -N^(-1)B_(0,g_0)e^(i vartheta_(g_0))||_L2(J_K)
              <=C N^(-2)+C N^(-1)e^(-Delta_g N).          (29)

Here the first term contains all j>=1 terms on the short branch;
the second contains the ENTIRE retained long branch, including its
terminal cutoff and all finite higher coefficients. A branch stopped
by beta contributes zero to its part of this bound; its construction
and its stopping residual are already among C1's obligations.
The original long-path phase is retained in C2a before this absolute
estimate. No oscillatory cancellation of that branch is used.

Combining (22) and (29), put

    z_K=exp(N Gamma)w_(K,+),
    z_0=N^(-1)B_(0,g_0)e^(i vartheta_(g_0)),
    r_K=z_K-z_0.

Then

    ||r_K||_L2(J_K)
       <=C[N^(-2)+N^(-1)e^(-Delta_gN)+K^(-5/3)/log K]
       =O(N^(-2))=o(N^(-1)).                              (30)

No derivative of r_K, no pointwise relative actual error, and no
division by a possibly cancelling actual two-wave sum is involved.

For any complex function z on J_K define

    T(z)=integral_(J_K)|z|^2ds,
    chi(z)=integral_(J_K)z^2ds,
    G(z)=integral_(J_K)(Re z,Im z)^T(Re z,Im z)ds.

Direct multiplication gives

    G(z)=(1/2)[[T+Re chi, Im chi],[Im chi,T-Re chi]],
    lambda_min G(z)=(T-|chi|)/2.                          (31)

The arc length is bounded below and above uniformly. By (26),

    T(z_0)=N^(-2)integral_(J_K)|B_(0,g_0)|^2ds
                                     >=c_T N^(-2).       (32)

The chi term is smaller. For B=B_(0,g_0), vartheta=vartheta_(g_0),
one integration by parts, including both endpoints, gives

    integral_(J_K) B^2 e^(2i vartheta)ds
      =[B^2 e^(2i vartheta)/(2i vartheta')]_(endpoints)
       -integral_(J_K)e^(2i vartheta)
            [2BB'/(2i vartheta')
                 -B^2 vartheta''/(2i(vartheta')^2)]ds.

Bounds (26)--(28) and the bounded length show that its modulus is
at most C(K^(-1)+N K^(-2))<=C/K, since
N K^(-2)<=K^(-1) for K>=1. Thus

    |chi(z_0)|<=C N^(-2)K^(-1)=C K^(-5/3).                (33)

This estimate is unaffected by any of the retained constant physical
launch phases.

The actual error is handled in the SAME weighted L2 space. For each
of T and chi, the difference from its z_0 value has modulus at most

    2||z_0||_2||r_K||_2+||r_K||_2^2=O(N^(-3)).            (34)

It follows from (31)--(34), after one threshold increase, that

    integral_(J_K) exp(2N Gamma_(K,+))
               W_(K,+)W_(K,+)^T ds_Y
                       >=c_S K^(-2/3) I_2.               (35)

This proves an actual two-real-phase bound. Complex nonvanishing alone
would not have proved it.

There is a specific reason not to invoke nonstationary phase on a
two-branch chi cross term: on the common shadow arc, u_1+u_2 is its
total length and S_1+S_2 its total curvature integral. Therefore
vartheta_1+vartheta_2 is constant along the arc. The term 2z_1z_2
can have constant phase. Estimate (29) controls it in absolute value
using the fixed action gap (21), and (34) controls both trace and chi
at once. No cross term is silently removed.

## 6. Actual two-phase bounds on the illuminated menu arcs

On a fixed illuminated menu arc, the angular tangency separation gives
d.nu<=-c_I<0 uniformly. Its action is exactly zero. The actual
original-plane GO input recorded in accepted fact_id 4a6b18fc73ef4082,
proof section 2.1, gives on such compact illuminated sets

    w_(K,+)=2i(d.nu)e^(iK d.X)+O(K^(-1)),                  (36)

uniformly over incidence on the fixed references and hence over
their compact similarities. This is the actual normalized current,
not a constructed beam. That accepted input is stronger than the
L2 error needed here.

Put b_I=2i d.nu, f=d.X and z_I=b_I e^(iKf).
Its trace satisfies T(z_I)>=c>0. We must retain a possible
stationary point of f: a rear support point can have f'=0.
Along arclength X''=-kappa nu, so

    f''=-kappa d.nu>=c_f>0.                              (37)

The amplitude b_I and its first derivative are uniformly bounded.
Here is an elementary uniform oscillatory estimate, so no new
external stationary-phase theorem is being used. Set eta=K^(-1/2).
Since f' is strictly increasing with derivative at least c_f, the
part where |f'|<=eta has length at most 2eta/c_f, and its integral
of b_I^2 e^(2iKf) has modulus O(eta). Its complement has at most
two intervals. Integrate by parts there using
e^(2iKf)=(2iKf')^(-1)partial_s e^(2iKf).
The endpoint terms are O(1/(K eta)); the derivative of the amplitude
costs at most C/(K eta), and

    integral |f''/(f')^2| ds<=C/eta

on those intervals by the substitution v=f'(s).
Consequently

    |chi(z_I)|<=C K^(-1/2).                              (38)

The actual O(K^(-1)) error in (36) has L2 norm O(K^(-1))
on an arc of bounded length. The two inequalities in (34), now
with ||z_I||_2=O(1), change T and chi by O(K^(-1)).
Equations (31), (37)--(38) therefore give an actual Gram bound
at least c_I' I_2 on each illuminated menu arc. In particular,
for K>=1 it is at least c_I' K^(-2/3) I_2.

There are only finitely many menu arcs, and the source approximation
contains no pressure parameter a or t. Taking a maximum of their
thresholds and a minimum of their positive constants in (35)--(38)
produces one c_J>0 and one K_J such that EVERY menu arc satisfies

    G_(l,K):=integral_(Y_(K,+)(I_l))
          exp(2N Gamma_(K,+))W_(K,+)W_(K,+)^T ds_Y
                            >=c_J K^(-2/3) I_2            (39)

for all selected K>=K_J. This uniformization is over a fixed finite
set of source estimates.
No pressure weight occurs in the oscillatory integrals (33) or (38).
The possibly very concentrated pressure exponential is only bounded
below later by its infimum on a positive matrix integral. Hence its
concentration as t tends to infinity does not require a new oscillatory
estimate or any derivative bound depending on t.

## 7. Whole signed-pressure comparison and one final threshold

Fix any a in S^1 and t>=T_g. Choose the menu index l using (18),
so (20) holds simultaneously for every selected K>=K_0.
For any real unit phase vector v in R^2, discard only nonnegative
outer contributions outside this good arc. On its complement bound
the entire negative outer contribution below by minus its unsigned
|w_+|^2 integral. Bound the subtracted inner integral below by minus
the unsigned integral on the ENTIRE inner wall. The inequalities
|a.nu|<=1 and (v.W)^2<=|w|^2 justify both operations, regardless
of the signs of the inner normal factors.

On the good arc,

    exp(2tN a.Y)=exp(2N Phi_(K,+))exp(2N Gamma_(K,+)),
    a.n>=mu_g.

On both complete bad sets, Phi<=B_K. Equations (3), (20), and (39)
therefore give the matrix inequality

    DeltaPi(tN,a)
       >=[mu_g c_J K^(-2/3) exp(2N A_(l,K))
                     -C K^P exp(2N B_K)] I_2.             (40)

We have only weakened the logarithmic factor in (3). The upper
bound in (40) retains all inner and negative outer arcs. It is not
obtained by subtracting lower bounds for the two separate walls.

The ratio of the bad bound to the good bound is at most

    C' K^(P+2/3) exp{-2N[A_(l,K)-B_K]}
       <=C' K^(P+2/3) exp(-2c_g t N)
       <=C' K^(P+2/3) exp(-2c_g T_g N).                   (41)

Since N=K^(1/3) and log K=o(N), this last expression tends to zero
as a function of the single real variable K. Choose one finite
threshold after which it is at most 1/2; combine it with K_0,
K_J and the fixed source-construction threshold. This gives K_*,
independent of a and t, valid for every later member of the already
selected root sequence.

Then (40) is at least
(mu_g c_J/2)K^(-2/3)exp(2N A_(l,K)) I_2. Use (20) and
DeltaP(tN/L,a)=k^2 L DeltaPi(tN,a) to obtain (4) with
c=mu_g c_J/2. C1--C2 have been supplied by accepted f5, so this
proves the unconditional conclusion (A).

## 8. Complete native discharge of C1--C2 and dependency ledger

The source used here is accepted fact_id f5e1683a4b201c5b, whose
entire statement and required proof sections have been freshly fetched.
It is the complete G1--G4 theorem. Its unverified author ancestors
are provenance only and are not mathematical premises of this proof.
The consumer labels C1,C2 in section 1 are distinguished below from
the local coefficient labels (C1)--(C10) inside f5.

The rescaled scattering problem is exactly in that fact's scope:
B is s_K R_(phi_K)B_+ (or R_(psi_K)B_- for the upper estimate),
alpha=d, frequency K=kL, scales lie in [1/2,2] after a fixed
threshold, rotations are arbitrary, translations are zero, and each
reference boundary is analytic with positive curvature by 459d.
If U_res(Y)=U_j(LY), then

    partial_(nu_Y)U_res=L q_j, K^(-1)partial_(nu_Y)U_res=q_j/k.

Thus f5's w is precisely w_(K,j), including its complex phase.
The family and all construction constants are fixed before pressure
parameters. f5's small parameter epsilon=N^(-1) is denoted h here
when it could be confused with the fixed geometry epsilon=1/1000.

| Clause required here | Accepted native clause and exact identification |
| --- | --- |
| Complete operator, contour, actual outgoing layer, branch and positive bulk measure in C1 | f5's definitions of P_K, p_c, s_c, C_K and D_K; use normal coordinate r instead of its t. The source is the integral over the complete actual wall with density q_res=K w. |
| S_app depends only on the original plane and geometry and has exact bottom trace -p_c | Set S_app=S_M of f5(C8)--(C11), (G1). The finite local boundary lift is included; its wall normal derivative vanishes. |
| Identical cutoffs and exact physical derivative | Set eta_K=theta_K and keep zeta_b of f5. Its (G2) and proof section 8.2 give U_c,V_M in D_K and partial_r U_c|_0=omega partial_nu U_res. Both cutoffs are one with zero derivative at the wall and vanish near the other normal end. |
| Complete residual C1 | f5(G1),(G2), on the entire periodic C_K, give exactly R_K=[calP_K,zeta_b](s_c-S_M)-zeta_b calP_K S_M and its O(K^(-M)) norm with exp(N Gamma). Both normal ends, the higher normal complement, tangential seams, both launches and terminal cutoffs occur in that estimate. |
| Periodic source returns | f5(G2), proof sections 7.2 and 8.2, compares to the complete actual outgoing layer on the same periodic domain. No lap is assumed absent and no independent scalar return condition is introduced. |
| Actual error used in (22) | f5(G2), or its exact residual with native209(R), gives K^(-M-2/3+Gamma_*)/log K at A_0=1. With M=Gamma_*+1 this is K^(-5/3)/log K. The norm is over the complete wall, with no actual-error derivative or relative-error conclusion. |
| Exact finite wall formula C2a | f5(G3),(G4). On any shadow menu interval, the angular distance from tangencies is fixed and positive. The glancing supports have width O(log K/N), so eventually h_S=1 and h_I=h_(g_1)=h_(g_2)=0 throughout that interval. The normal cutoff is one near y=0. |
| Both branches and their terminal factors | f5(C10),(C11) use beta_g=beta(Gamma_g/A_sh), with the fixed profile equal to one below 3/4 and zero above 7/8. We choose that profile between zero and one. Both beta_g equal one at a tie. The short branch has beta_g=1 everywhere it is shortest; the complete long branch is retained before (29). |
| Original optical and Airy phases | f5(G4) has exp(iK[d.X_g(0)+u_g]) and +i omega a_1 2^(-1/3)N integral kappa^(2/3). This is exactly the C_g of C2, since -zE=i omega a_1 2^(-1/3)kappa^(2/3), z=-i omega/2. Neither tangency receives a free phase. |
| First two equations C2c | f5(C3) gives T_0=-omega(H_u-E), T_1=-2i partial_u. Its (C4),(C5) give T_0 a_0=0 and T_0 a_1=2i partial_u a_0. |
| Launch and all higher coefficients | f5(C1),(C2) define the original entire-real tempered local scattered hierarchy and the extracted polynomial W_(g,j); (C4),(C5) fix the transported ground constants from W_(g,j)(0), rather than from an unknown physical current. |
| Exact leading coefficient | f5(C6) is precisely a_0=sqrt(c(u)/c(g))Ai(c(u)y-a_1)/D_A^2, with derivative c(u)^(3/2)/(D_A sqrt(c(g))). Multiplication by omega^(-1) and K^(-1)N^2 gives (25) and the prefactor N^(-1). |
| All finite profile bounds C2b | f5 proof section 6.2 proves bounds for every required fixed u,y derivative by a polynomial in y times exp(-c_J y^(3/2)), uniformly on each complete directed shadow path and the family. Take the finite list 0<=v<=1,0<=w<=2,0<=j<=J. It includes the wall derivative and its u derivative and gives zero-Dirichlet domain membership and normal moments. |

For additional clarity, the higher-coefficient recursion invoked in the
last rows is not an assumption of a freely fitted amplitude. With
psi_u the normalized real ground function in C2 and Pi_u its
orthogonal projection, write a_j=b_j psi_u+q_j^perp and q_0^perp=0.
Let T_r be the h^r coefficient of the exact carrier-removed operator
f5(C3). For n=1,...,J+1 one first integrates

    b_(n-1)'=-<psi_u,partial_u q_(n-1)^perp>
          +(1/(2i))sum_(r=2)^n <psi_u,T_r a_(n-r)>,
    b_(n-1)(0)=<psi_0,W_(g,n-1)(0,.)>.

For n<=J one then sets

    F_n=2i partial_u a_(n-1)-sum_(r=2)^n T_r a_(n-r),
    q_n^perp=-omega^(-1)(H_u-E)^(-1)(1-Pi_u)F_n.

The inverse is on the Dirichlet orthogonal complement; its spectral
gap is uniform. At n=J+1 only b_J is integrated and no q_(J+1)
is retained. W_(g,j)(0,.) is the value at zero of the polynomial
defined in f5(C2), not a trace chosen from the unknown actual field.
The finite-profile proof in accepted f5 section 6.2 differentiates
the inverse through H_u-E+Pi_u with its common domain and uses
normal exponential bounds with all required polynomial moments.
This supplies precisely the finite derivative list in C2b.
For n=1 the empty sum and q_0^perp=0 give b_0'=0, as used
independently in section 5. No estimate on infinitely many orders
is required.

This verifies the full contract, including the original actual source
and both branches, not merely f5's numerical wall-error exponent.
Construction orders may be enlarged finitely to include J>=1
and the displayed derivative list; the acyclic order of f5 fixes them
before K. No choice involves a or t.

The direct native dependencies of this whole theorem are:

| Fact id | Direct use |
| --- | --- |
| 459d8bd60c5aab79 | Original exact roots, strict nesting, zero rows, actual fields, and every required finite support jet. |
| 209e370a8eed8fc1 | Complete weighted current upper bound (3) and arbitrary-forcing periodic trace bound (22), with the actual minimum action. |
| f5e1683a4b201c5b | Entire source contract C1--C2, by the mapping just proved. |
| 2c70d48633464a58 | The original local Airy ground-state setting and launch normalization used in (23)--(25); its local conclusion is not substituted for f5. |
| 4a6b18fc73ef4082 | Its accepted proof section 2.1 supplies the actual fixed-illumination current expansion (36), uniform in incidence and compact similarities. |
| e0460bad3d8c889a | Compact-weight estimate including the zero quotient, invoked once at S=2S_L in section 9. |
| c5ae9d82b36c6128 | The whole all-angle low-Airy interval S_L<=sigma<=t_L N in section 9. |
| 842659e279146cc0 | The whole all-angle estimate on the single fixed subcritical compact [t_a,t_b] in section 9. |
| 243aa2f84cb97272 | The whole fixed critical interval [t_lo,T_hi], crossing t_p and T_g, in section 9. |

There are no directly invoked external results and external_refs=[].
The published GO input is used through accepted 4a, whose proof
contains its external source ledger. The Airy integral normalization,
two leading transport orders, both oscillatory estimates and the real
Gram identity are also written out here. Advisory manuscripts,
author statuses and independent audits are not predecessors.

## 9. Finite-overlap proof for the entire positive weight half-line

This section proves conclusion (B) inside this SAME theorem.
All five ranges use the SAME fixed epsilon, delta, coefficient-one
fields, original phases, and once-selected 459d sequence. Put
t_p=lambda(1+epsilon)^(-2/3).

The current accepted ranges were freshly fetched:

1. fact_id e0460bad3d8c889a, part 2(C): for each fixed finite S>0,
   every sufficiently large selected K obeys
   DeltaP(sigma/L,a)>=c_S k^2 L sigma I_2 for all 0<sigma<=S
   and all a. Here c_S=(21 pi epsilon/25600)exp(-4S)>0.
2. fact_id 842659e279146cc0: for every single fixed compact
   I contained in (0,t_p), one K_I and c_I>0 give
   DeltaP(tN/L,a)>=c_I k^2 L N^(-4)I_2 for every t in I and all a.
3. fact_id 243aa2f84cb97272: there are fixed t_lo,c_C,K_C with
   0<t_lo<t_p<T_g<T_hi<T_delta<lambda, where
   T_delta=lambda(1+96delta)^(-2/3) and
   T_hi=(T_g+T_delta)/2, giving the same N^(-4) lower bound
   for every t in [t_lo,T_hi] and every a.

4. fact_id c5ae9d82b36c6128: the complete low-Airy theorem, accepted
   from GM44e05845d2469d87. Its complete native
   statement was freshly fetched and matched to the same fixed data,
   roots, actual fields and phase conventions. Its conclusion is that
   fixed S_L>=1,t_L>0,K_L,c_L>0 give
   DeltaP(sigma/L,a)>=c_L k^2 L sigma^(-4)I_2 simultaneously for
   every selected K>=K_L, every a, and S_L<=sigma<=t_L N.
   One may decrease t_L if desired. This is the whole all-angle
   theorem, not native a857's narrower cone with a positive exponent loss.

5. Conclusion (A), proved in sections 2--8 of THIS theorem, gives the
   quantitative estimate (4) for every t>=T_g and every a, at every
   selected K>=K_*. C1--C2 have been discharged by accepted f5.
   This is an internal proof step, not reliance on an unverified
   separately submitted large-weight fact.

After fixing these constants, define

    t_a=min(t_L/2,t_lo/2)>0,
    t_b=(t_lo+t_p)/2.

Then 0<t_a<t_b<t_p, t_a<t_L, and t_lo<t_b. Use e046 ONCE with
S=2S_L, and use 842 ONCE on the fixed interval I=[t_a,t_b].
Take a single K_all exceeding those two thresholds, the low-Airy,
critical and large-weight thresholds, and a fixed threshold ensuring
t_a N>=2S_L for every selected K>=K_all.

For any such one K, the five ALL-ANGLE ranges are

| Range of sigma | Exact input |
| --- | --- |
| (0,2S_L] | Accepted e046 at its one fixed S=2S_L |
| [S_L,t_L N] | Accepted complete low-Airy fact c5ae9d82b36c6128 |
| [t_a N,t_b N] | Accepted 842 on its one fixed compact interval |
| [t_lo N,T_hi N] | Accepted 243 |
| [T_g N,infinity) | Conclusion (A), with C1--C2 supplied by accepted f5 |

Their overlaps are actual positive-length intervals:
[S_L,2S_L] for the first two;
[t_a N,min(t_L,t_b)N] for the next two;
[t_lo N,t_b N] between 842 and 243;
and [T_g N,T_hi N] between 243 and the large-weight range.
The second overlap has positive length because t_a<t_L and t_a<t_b.
The threshold t_a N>=2S_L ensures the lower endpoints used there
are inside the low-Airy range. The unions therefore cover all sigma>0.

For each such selected K and every sigma>0 at least one displayed
estimate is a strictly positive multiple of I_2. Since L=K/k>0,
sigma=tau L maps tau>0 onto sigma>0. Thus the fixed pair has
DeltaP(tau,a)>0 for all tau>0 and every a. Exact zero-weight balance
holds at these same roots by 459d and is checked in section 10.
This proves conclusion (B).

K_all is a finite maximum of thresholds fixed before tau and a.
There is no exchange of 'for every S there exists K_S' with a
uniform assertion: e046 is used once, at its single value 2S_L,
and 842 is used once, on its single compact interval [t_a,t_b].
The low-Airy, critical and large-weight results each already have
one threshold for their whole stated interval and all directions.
No root, scale, relative rotation or delta changes in the assembly.

## 10. Exact zero rows and the scope of the S_W falsification

The chosen delta range is contained in the open range of
459d8bd60c5aab79: epsilon/40000<3epsilon/32 and
epsilon/40000<1/192. That accepted theorem therefore supplies this
same entire root sequence for every allowed fixed delta. Its
statement (2) is exactly P_+(0,a)=P_-(0,a) for every a.
No limit, approximate balance or change of the sequence occurs.

The normalization can also be checked in its accepted proof,
section E. Define for either actual physical body

    F_j(v)=lim_(r->infinity) sqrt(r)exp(-ikr)s_j(rv),
    c_k=exp(i pi/4)/sqrt(8 pi k),
    M_j=integral_(S^1)(d-v)|F_j(v)|^2 dv.

The measure dv is positive angular arclength. For any real symmetric
two by two matrix B define chi(B)=B_11-B_22+2i B_12. The exact
identities recorded there, for these original physical fields, are

    tr P_j(0,a)=-2k^2 a.M_j,
    chi(P_j(0,a))=-2ik(a.d)F_j(-d)/c_k.                    (42)

The joint roots of 459d solve both force components and the exact
complex backscatter modulus and phase at the SAME physical
parameters. Thus M_+=M_- and F_+(-d)=F_-(-d). In (42) both
tr DeltaP(0,a) and chi(DeltaP(0,a)) vanish for every a.
A real symmetric B is reconstructed from these invariants by

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

Consequently the entire zero-weight matrix vanishes, including
off-diagonal entries and the original two phase axes. This is also
an independent normalization check of the exact statement (2) of
459d, not a new root construction. Only the two real components
of M and the complex value F(-d) are matched; no equation is
asserted for F at other observation angles.

For every selected K>=K_all, take D=A_- and Omega=A_+.
By 459d these have complete analytic Jordan boundaries, are strictly
convex and strictly nested, and have connected complete exteriors.
They satisfy every admissibility condition in (S_W) and its exact
zero-weight premise. By (B), for every tau>0, a in S^1, and
nonzero b in R^2,

    b^T[P_Omega(tau,a)-P_D(tau,a)]b>0.

This is the logical negation of the existential conclusion demanded
by (S_W) for this pair. Such a member exists since K_m tends to
infinity, and the conclusion actually holds for every member beyond
the same K_all. Therefore S_W(k,d) is false, proving (C).
The same proof works for every original fixed k>0 and d in S^1.

The result concerns the auxiliary complete pressure family of two
independently solved fields. It gives no equality of complete far
fields, no vanishing outer trace for the inner field, and no implication
resolving the arbitrary smooth connected-obstacle uniqueness target.

## 11. Provenance and scope of this new whole unit

The frozen conditional source is GM a597e21c2844bb7c, whose
full 1044-line manuscript has SHA256
69af024d3655ed587bef15cd4cd03658fcade0fa55ef1e723cb4761b713785b1.
Its full independent audit and its earlier exact diff remain unchanged.
No status of that source is retroactively changed by this successor.

The present proof retains all nontrivial steps of its sections 2--7,
with native source citations replacing provisional global references.
The theorem's large-weight estimate, c_g, complete B_K, geometry,
both actual phase axes and all quantifiers are unchanged. The new
material is the complete native C1--C2 discharge in section 8 and
the finite all-weight consumer and exact S_W scope in sections 9--10.
An exact diff and a separate gate audit record every change.

R009/R017's fixed-root, complete-wall and original-source discipline
continues to be implemented explicitly. The positive mechanisms of
C093--C095 motivate choosing one finite physical configuration before
all tests and retaining complete source feedback with a strict margin.
Those historical mechanisms are guidance at their reviewed scope,
not new planar predecessor facts. No historical corpus is re-proved.

This manuscript and its payload are frozen before their whole native
submission. The native verifier determines acceptance; an author
proof attempt or this provenance ledger does not certify itself.

## intuition
A fixed finite menu of outer arcs has an effective-action margin over the entire inner and closed negative outer walls, uniformly after compactifying lambda/t down to zero. The accepted complete original-source construction pays the actual two-phase Gram on each arc. Its unbounded large-weight range joins four accepted ranges by a finite maximum of thresholds on the same exact balanced sequence, falsifying the auxiliary S_W separation assertion.
