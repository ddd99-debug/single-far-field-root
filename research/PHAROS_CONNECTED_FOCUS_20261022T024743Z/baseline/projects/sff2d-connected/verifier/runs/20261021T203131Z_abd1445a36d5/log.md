started_at_utc: 2026-10-21T20:31:31.609542+00:00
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
session id: 01a16029-76d7-7b00-b209-321dce296892
--------
user
Run_id: 20261021T203131Z_abd1445a36d5. Statement: Fix the original physical k>0 and d in S^1, and let e be the counterclockwise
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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json.
codex
I’ll use the three required verification skills to check the proof in order and inspect its cited facts, then write the verification JSON to the specified path.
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
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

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
/bin/bash -lc "rg --files ../fact_graph/facts | rg '/(459d8bd60c5aab79|209e370a8eed8fc1|f5e1683a4b201c5b|2c70d48633464a58|4a6b18fc73ef4082|e0460bad3d8c889a|c5ae9d82b36c6128|842659e279146cc0|243aa2f84cb97272)\\.md"'$'"'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../fact_graph/facts/243aa2f84cb97272.md
../fact_graph/facts/e0460bad3d8c889a.md
../fact_graph/facts/209e370a8eed8fc1.md
../fact_graph/facts/c5ae9d82b36c6128.md
../fact_graph/facts/459d8bd60c5aab79.md
../fact_graph/facts/f5e1683a4b201c5b.md
../fact_graph/facts/842659e279146cc0.md
../fact_graph/facts/4a6b18fc73ef4082.md
../fact_graph/facts/2c70d48633464a58.md

exec
/bin/bash -lc "sed -n '1,260p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc "sed -n '1,300p' ../fact_graph/facts/209e370a8eed8fc1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc "rg -n '"'^#{1,4} |''^'"\\*\\*|"'^Statement|''^Proof|''^##'"' ../fact_graph/facts/f5e1683a4b201c5b.md ../fact_graph/facts/4a6b18fc73ef4082.md ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
../fact_graph/facts/2c70d48633464a58.md:10:## statement
../fact_graph/facts/2c70d48633464a58.md:259:## proof
../fact_graph/facts/2c70d48633464a58.md:260:## 1. Exact premises and external statements used
../fact_graph/facts/2c70d48633464a58.md:359:## 2. Geometry, scaling, exact operator, and phase conventions
../fact_graph/facts/2c70d48633464a58.md:450:## 3. A directly plane-excited frozen Poisson field
../fact_graph/facts/2c70d48633464a58.md:516:### Normal decay and regularity of the scattered field
../fact_graph/facts/2c70d48633464a58.md:560:### Exact complex normalization
../fact_graph/facts/2c70d48633464a58.md:598:## 4. Full-half-line first-mode extraction, not boundary matching
../fact_graph/facts/2c70d48633464a58.md:673:## 5. Finite forced Poisson corrections: explicit definition and estimates
../fact_graph/facts/2c70d48633464a58.md:845:## 6. Higher launch coefficients from this same field
../fact_graph/facts/2c70d48633464a58.md:965:## 7. Exact-metric construction on the logarithmic patch
../fact_graph/facts/2c70d48633464a58.md:1031:### Use of the exact action
../fact_graph/facts/2c70d48633464a58.md:1065:### Exact bulk residual and the lift
../fact_graph/facts/2c70d48633464a58.md:1121:## 8. Full overlap mismatch and its exact commutator consumer
../fact_graph/facts/2c70d48633464a58.md:1186:## 9. Actual-source selection by a localized fixed-collar comparison
../fact_graph/facts/2c70d48633464a58.md:1193:### 9.1. Actual outgoing layer and its polynomial norm
../fact_graph/facts/2c70d48633464a58.md:1353:### 9.2. A larger logarithmic buffer identifies the actual field
../fact_graph/facts/2c70d48633464a58.md:1457:### 9.3. Wall derivatives and all finite coefficients
../fact_graph/facts/2c70d48633464a58.md:1556:### 9.4. The old free launch fails the new buffer bound
../fact_graph/facts/2c70d48633464a58.md:1583:### 9.5. Source and remainder ledger for this alternative
../fact_graph/facts/2c70d48633464a58.md:1608:## 10. Both tangencies, source covariance, and scope
../fact_graph/facts/2c70d48633464a58.md:1632:## intuition
../fact_graph/facts/4a6b18fc73ef4082.md:10:## statement
../fact_graph/facts/4a6b18fc73ef4082.md:88:**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
../fact_graph/facts/4a6b18fc73ef4082.md:124:**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
../fact_graph/facts/4a6b18fc73ef4082.md:143:**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,
../fact_graph/facts/4a6b18fc73ef4082.md:184:**D. Formal curvature action and a conditional consumer.** Put
../fact_graph/facts/4a6b18fc73ef4082.md:213:## proof
../fact_graph/facts/4a6b18fc73ef4082.md:214:## 2. Actual source input and identification of its Airy coefficient
../fact_graph/facts/4a6b18fc73ef4082.md:223:### 2.1. Exact published source input and its normalization
../fact_graph/facts/4a6b18fc73ef4082.md:282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
../fact_graph/facts/4a6b18fc73ef4082.md:386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
../fact_graph/facts/4a6b18fc73ef4082.md:462:### 2.4. Fixed logarithmic strips and the global algebraic bound
../fact_graph/facts/4a6b18fc73ef4082.md:508:## 3. Both glancing points, trace, and the original complex square
../fact_graph/facts/4a6b18fc73ef4082.md:558:## 4. Complete tails and the precise conditional transfer
../fact_graph/facts/4a6b18fc73ef4082.md:635:## 5. A complete actual-current barrier at the first pole
../fact_graph/facts/4a6b18fc73ef4082.md:705:## 6. Fourier norm and the Airy covariance identity
../fact_graph/facts/4a6b18fc73ef4082.md:778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
../fact_graph/facts/4a6b18fc73ef4082.md:847:## 8. The exact first formal action threshold of these reference bodies
../fact_graph/facts/4a6b18fc73ef4082.md:923:## 9. Source scope and the sharp-action conditional consumer
../fact_graph/facts/4a6b18fc73ef4082.md:965:## intuition
../fact_graph/facts/f5e1683a4b201c5b.md:10:## statement
../fact_graph/facts/f5e1683a4b201c5b.md:288:## proof
../fact_graph/facts/f5e1683a4b201c5b.md:289:# Global original-plane bulk assembly on the exact-action collar
../fact_graph/facts/f5e1683a4b201c5b.md:311:## 1. Setting, accepted input, and the complete conclusion
../fact_graph/facts/f5e1683a4b201c5b.md:417:## 2. LP: complete matching to accepted fact 2c70d48633464a58
../fact_graph/facts/f5e1683a4b201c5b.md:568:## 3. Why the illuminated overlap is widened
../fact_graph/facts/f5e1683a4b201c5b.md:591:### 3.1 An asymmetric glancing patch and exact bottom lift
../fact_graph/facts/f5e1683a4b201c5b.md:623:### 3.2 Fixed-order Taylor bounds on the wider illuminated side
../fact_graph/facts/f5e1683a4b201c5b.md:674:## 4. Reflected GO constructed directly in an analytic illuminated collar
../fact_graph/facts/f5e1683a4b201c5b.md:703:### 4.1 The shrinking analytic domain and its attenuation
../fact_graph/facts/f5e1683a4b201c5b.md:742:### 4.2 Finite transport equations, including boundary data
../fact_graph/facts/f5e1683a4b201c5b.md:835:## 5. Paying the illuminated seam by comparison of computed fields
../fact_graph/facts/f5e1683a4b201c5b.md:843:### 5.1 The localized estimate from native209
../fact_graph/facts/f5e1683a4b201c5b.md:887:### 5.2 A buffer that dominates every fixed polynomial loss
../fact_graph/facts/f5e1683a4b201c5b.md:935:## 6. Finite variable-curvature shadow transport over a fixed arc
../fact_graph/facts/f5e1683a4b201c5b.md:959:### 6.1 The exact operator that generates the hierarchy
../fact_graph/facts/f5e1683a4b201c5b.md:984:### 6.2 Ground/complement recursion with fixed launch values
../fact_graph/facts/f5e1683a4b201c5b.md:1042:### 6.3 Matching the actual finite local launch construction
../fact_graph/facts/f5e1683a4b201c5b.md:1096:### 6.4 Exact weighted residual and the full normal complement
../fact_graph/facts/f5e1683a4b201c5b.md:1144:## 7. Both paths, terminal action gaps, and a genuinely periodic field
../fact_graph/facts/f5e1683a4b201c5b.md:1181:### 7.1 Tangential partition and the scattered, rather than total, field
../fact_graph/facts/f5e1683a4b201c5b.md:1213:### 7.2 Complete laps and returning waves
../fact_graph/facts/f5e1683a4b201c5b.md:1227:## 8. Exhaustive residual and endpoint ledger
../fact_graph/facts/f5e1683a4b201c5b.md:1260:### 8.1 The outer normal cutoff of the approximation
../fact_graph/facts/f5e1683a4b201c5b.md:1286:### 8.2 The source cutoff is retained until its accepted bound is used
../fact_graph/facts/f5e1683a4b201c5b.md:1327:## 9. The complete wall approximation and fixed-order choices
../fact_graph/facts/f5e1683a4b201c5b.md:1387:## 10. Stress tests, status, and the first unverified arrow
../fact_graph/facts/f5e1683a4b201c5b.md:1428:## 11. Native and external dependency ledger
../fact_graph/facts/f5e1683a4b201c5b.md:1492:## 12. Adoption status and preserved scope
../fact_graph/facts/f5e1683a4b201c5b.md:1509:## intuition

exec
/bin/bash -lc "sed -n '1,258p' ../fact_graph/facts/2c70d48633464a58.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "sed -n '1,281p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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


 succeeded in 0ms:
---
fact_id: 2c70d48633464a58
problem_id: sff2d-connected
author: max
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual exterior Dirichlet unit-plane boundary-current expansion; real-wall derivative remainder after normalization by K with exponent -1-min(2P/3,Q)+a/3; physical normal/source conventions and no interior nonresonance restriction. No complex-normal remainder is imported.", "grounding": "Targeted search_arxiv_theorems query returned unrelated statements, not an arXiv identifier. Exact saved formal paper read pp.277-282; primary MPI record confirms formal publication.", "local_pdf": "literature/papers/ecevit-reitich-2009.pdf", "paper_id": "ER09", "pdf_sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "source_url": "https://doi.org/10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1; Corollary 2.1; Remark 2.1; equations (2.5)-(2.7)"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual normalized current, exact outgoing Airy contour/Psi, differentiated boundary-symbol meaning and local finite-truncation proof. Alternative normalized remainder exponent -min(2(L+1)/3,M+1)+a/3. No field or normal-remainder theorem is inferred.", "grounding": "No matching arXiv theorem from targeted Matlas query. Exact saved formal source, section5 through local Corollary5.3 proof, read. University of Bath research portal publication record consulted; old author URL redirects to homepage and is not counted as paper retrieval.", "local_pdf": "literature/papers/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "DGS07", "pdf_sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "source_url": "https://doi.org/10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1; Remark 5.2; Corollary 5.3; equations (5.1)-(5.12)"}, {"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Only incidence-explicit smooth coefficient dependence and uniform-in-alpha constants on each fixed reference body. Use the weaker formal ER09 remainder; the preprint's stronger printed rate and simple-integral-equation nonresonance assumption are not imported.", "grounding": "Exact saved preprint actual phase/current setup and Theorem2.1 read; primary MPI metadata opened. No arXiv identifier asserted.", "local_pdf": "literature/papers/ecevit-reitich-2006.pdf", "paper_id": "ER06", "pdf_sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "source_url": "https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137", "theorem_id": "Theorem 2.1, equations (2.12)-(2.13), MPI-MiS Preprint 137/2006"}, {"key": "DLMF-Airy", "authors": ["NIST"], "title": "Digital Library of Mathematical Functions, Chapter 9: Airy and Related Functions", "year": 2026, "cited_for": "Airy ODE, initial values, oscillatory integral fixing Fourier normalization, sectorial and negative-real asymptotics, and negative-real zeros. Compact resolvent, spectral gap, weighted resolvent/semigroup and normal-moment arguments are internal.", "grounding": "Primary NIST pages and formula passages read; standard reference has no arXiv identifier.", "paper_id": "DLMF-Airy", "source_url": "https://dlmf.nist.gov/9", "theorem_id": "9.2.1, 9.2.3-4, 9.5.1, 9.7.5-6, 9.7.9-10, 9.9(i)", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.5", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"], "version": "Current DLMF pages accessed during this round, version 1.2.8 (2026-09-15)"}, {"key": "DLMF-Hankel", "authors": ["NIST"], "title": "Digital Library of Mathematical Functions, Chapter 10: Bessel Functions", "year": 2026, "cited_for": "Outgoing H_0^(1) large-argument expansion and fixed derivatives on the actual positive-imaginary square-root contour; convergent local series yielding analytic-logarithmic kernel for physical trace. The full trace argument is reproduced from native0cd.", "grounding": "Primary NIST formula passages read; no arXiv identifier asserted.", "paper_id": "DLMF-Hankel", "source_url": "https://dlmf.nist.gov/10.17", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17(ii)", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"], "version": "Current DLMF pages accessed during this round, version 1.2.8 (2026-09-15)"}]
---

## statement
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


exec
/bin/bash -lc "sed -n '1,417p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f5e1683a4b201c5b
problem_id: sff2d-connected
author: max
predecessors: [2c70d48633464a58, 209e370a8eed8fc1]
glossary_introduces: {}
external_refs: []
---

## statement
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

## proof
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

codex
The exact balanced-sequence fact and the weighted upper-bound fact match the stated geometry and normalization. I’m checking the source approximation next, especially its original-phase convention and uniform error bound on the shadow arcs.
exec
/bin/bash -lc "sed -n '10,281p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '935,1042p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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

exec
/bin/bash -lc "sed -n '350,417p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:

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

codex
The geometric comparison checks out: it covers the entire inner wall and the entire negative-normal outer half-circle. Dividing the perturbation estimate by \(t\) also supports the claimed uniform threshold for unbounded weights. Next I’m checking the two-phase lower bounds and the five-range overlap.
exec
/bin/bash -lc "sed -n '1,240p' ../fact_graph/facts/e0460bad3d8c889a.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: e0460bad3d8c889a
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0535d8ff0f63926f]
glossary_introduces: {}
external_refs: []
---

## statement
Fix k>0 and a unit vector d in R^2, and let e be its counterclockwise
quarter-turn. Set epsilon=1/1000. For real theta write

    C=cos(theta), Y=sin(theta),
    n(theta)=-C d+Y e, t(theta)=Y d+C e,
    h(theta)=1+(89/24)C^4-(81/40)C^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},
    I=[-pi/2,pi/2].

Here a prime denotes theta differentiation. Fix
0<delta<min(1/192,3epsilon/32), and let B_j be the bounded interiors of
these support curves. Choose once any sequence provided by
fact_id 459d8bd60c5aab79, at these fixed k,d,epsilon,delta. In its notation,
K=K_m>0 for integers m>=m_0, L=K/k, E_K=log(2+K)/K, and
C_*>0,m_0 are fixed constants. The root sequence satisfies
|K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)),
so K_m tends to infinity. The actual obstacles are

    A_+=Ls_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    |s_K-1|+|phi_K|+|psi_K| <= C_* E_K.

The rotation R_omega is counterclockwise. The selected sequence, including
all its roots and its value of delta, is fixed before every S below.
It has strict nesting and exact zero-weight matrix balance by that fact.

Let U_j=exp(ik d.x)+s_j be the independently solved sound-soft total
field in the complete exterior G_j=R^2\closure(A_j), satisfying
(Delta+k^2)U_j=0 there, with zero trace on the whole boundary and
s_j satisfying the outgoing two-dimensional Sommerfeld condition. The normal nu_j points from the obstacle
into its exterior. Define

    q_j=partial_(nu_j) U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
                   exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L),
    D_K(sigma,a)=Pi_+(sigma,a)-Pi_-(sigma,a),
    J_j(sigma,a)=integral_I
                   exp(2sigma a.X_j)(a.n) C^2 rho_j dtheta,
    DeltaJ=J_+-J_-.

Here a is a unit vector, sigma,tau>=0, ds is positive arclength,
and matrix inequalities are inequalities of real quadratic forms.
The real identity matrix is I_2; ||.|| denotes its operator norm.
Define the continuous scalar function

    M_delta(sigma,a)=2 DeltaJ(sigma,a)/sigma, sigma>0,
    M_delta(0,a)=2 partial_sigma DeltaJ(0,a).

The following conclusions form one compact-weight diagnosis of this
fixed parameterized family.

1. For every finite S>0,

    sup_(0<=sigma<=S, |a|=1)
       ||D_K(sigma,a)/sigma-M_delta(sigma,a)I_2|| -> 0.       (A)

   At sigma=0 the quotient D_K(sigma,a)/sigma means
   partial_sigma D_K(0,a), its continuous extension. In particular,
   there exist c_S>0 and a threshold such that every sufficiently large
   selected K satisfies
   P_+(sigma/L,a)-P_-(sigma/L,a)>=c_S k^2 L sigma I_2
   simultaneously for 0<sigma<=S and every unit a, if and only if

    min_([0,S] x S^1) M_delta > 0.                          (B)

2. If the already fixed delta satisfies

    0<delta<=epsilon/40000,

   then (B) holds for every finite S. One may take

    c_S=(21 pi epsilon/25600) exp(-4S)                       (C)

   in the actual estimate

    P_+(sigma/L,a)-P_-(sigma/L,a)
          >=c_S k^2 L sigma I_2,
    0<sigma<=S, |a|=1,

   for all sufficiently large selected K. The choice of delta and of
   the sequence does not depend on S. The bound on delta is sufficient;
   it is not claimed to be sharp.

3. At the allowed fixed value delta=9/100000, put

    sigma_0=sqrt(226), a_0=(15d-e)/sqrt(226).

   The complete signed model satisfies the strict enclosure

    -574/10^9 < sigma_0 DeltaJ(sigma_0,a_0) < -572/10^9.      (D)

   Consequently, for every already chosen 459d sequence at this delta,
   and all sufficiently large selected K,

    P_+(sigma_0/L,a_0)-P_-(sigma_0/L,a_0)
               <=-(1/20000000) k^2 L I_2.                  (E)

   Thus the requested compact-weight assertion fails for S=16 for
   this allowed member of the same family, despite all four exact real
   zero-weight rows. This refutes an assertion covering every delta
   permitted by 459d; it does not refute the small-delta conclusion 2.

No sign classification is asserted for all the delta values between the
explicit sufficient range in 2 and the witness in 3. No assertion about
a single actual member at all positive weights, or the original
single-plane-wave uniqueness problem, follows from this result.

## proof
The direct predecessors are fact_id 459d8bd60c5aab79 and fact_id
0535d8ff0f63926f, including the fixed-body source estimates established
inside their accepted proofs. Fact_id 459d8bd60c5aab79 supplies the exact
sequence, its zero rows, its similarity bounds, and the uniform
demodulated-current estimates in its Sections B--C. Section 4 of
fact_id 0535d8ff0f63926f establishes compact-weight C1 transfer for fixed
reference bodies and compact similarities; its S-dependent choice of
bodies is not imported. The complete transfer is supplied again below
for the present fixed sequence. All new model, tensor and certificate
calculations are internal to this proof; no unverified finding is used
as a predecessor and no new external result is imported.

### 1. The complete actual current gives uniform C1 convergence

In laboratory normal angle put

    Y_(K,+)(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_(K,-)(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)=s_K rho_+(theta+phi_K),
    rho_(K,-)=rho_-(theta+psi_K).

Then Y_(K,j)'=rho_(K,j)t and the physical normal at LY_(K,j) is n.
The finite-jet convergence in native 459d gives Y_(K,j)->X_j and
rho_(K,j)->rho_j, uniformly with every fixed number of derivatives.

Define the actual demodulated envelope by

    q_j(LY_(K,j)(theta))/k
       =exp(iK d.Y_(K,j)(theta)) V_(K,j)(theta).             (1)

This is an identity in the original coefficient-one physical phase;
neither field is independently rephased. The fixed-body result in the
accepted proof of native 459d, Sections B--C, and exact similarity
covariance give

    V_(K,j)=V_0+O(K^(-1/3)),
    V_0(theta)=2i min(d.n(theta),0)=-2i C 1_I(theta),
    ||V_(K,j)||_infinity <=C,                               (2)

uniformly on the complete boundary for both bodies. On the fixed
reference bodies the relevant frequencies are K and s_K K and the
incident directions are the corresponding inverse rotations of d;
these lie in the compact parameter sets of the native estimates.
Thus (2) does not assume arbitrary shape-uniform high-frequency theory.
In particular it retains both glancing regions and the entire shadow.

For a real symmetric matrix B put

    chi(B)=B_11-B_22+2i B_12.

For Q(w)=(Re w,Im w)^T one has
tr(Q(w)Q(w)^T)=|w|^2 and chi(Q(w)Q(w)^T)=w^2. Therefore the exact trace
and anisotropy of Pi_j are

    tr Pi_j = integral exp(2sigma a.Y_(K,j))(a.n)
                         |V_(K,j)|^2 rho_(K,j) dtheta,
    chi(Pi_j) = integral exp(2sigma a.Y_(K,j))(a.n)
         exp(2iK d.Y_(K,j)) V_(K,j)^2 rho_(K,j) dtheta.     (3)

Both integrals are over the complete normal-angle circle. A sigma
derivative multiplies each integrand by 2a.Y_(K,j). On [0,S] x S^1
this factor, all weights, and their first theta derivatives are
uniformly bounded. Equation (2) gives O_S(K^(-1/3)) errors, also after
one sigma derivative, when |V_(K,j)|^2 is replaced by 4C^2 1_I and
V_(K,j)^2 by -4C^2 1_I. The estimate is absolute over the complete
wall and uses the signed a.n without changing its sign or removing it.

The resulting trace is 4J_(K,j), where J_(K,j) uses Y_(K,j),rho_(K,j)
instead of X_j,rho_j. It tends to 4J_j in C1 with respect to sigma,
uniformly in a, by the stated geometric convergence.

The remaining anisotropy is an oscillatory integral over I. Its phase
is 2K d.Y_(K,j), whose theta derivative is

    2K rho_(K,j) sin(theta).

The radii have fixed positive lower bounds. Remove a smooth interval
of width O(eta) around theta=0. The removed integral is O_S(eta),
including one sigma derivative. On its complement the phase derivative
has magnitude at least c_eta K. Integration by parts bounds the
remaining integral by C_(eta,S)/K. The amplitude and its first theta
derivative are uniformly bounded for fixed eta; the factor C^2 makes
the endpoint terms at +/-pi/2 vanish. Thus first K->infinity and then
eta->0 give uniform convergence to zero. The same proof applies to
the sigma derivative because its additional factor has bounded first
theta derivative. There is no shadow stationary-point term: the
replacement error on the shadow was already included in (2)--(3),
and the replaced leading amplitude is zero there.

The trace and chi determine a real symmetric matrix through

    B=(1/2) [[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]].

We have proved, uniformly on [0,S] x S^1,

    Pi_j ->2J_j I_2,
    partial_sigma Pi_j ->2 partial_sigma J_j I_2.          (4)

This proves actual two-phase control, not merely trace convergence.

For completeness the model zero row vanishes exactly. Differentiation
of the supports gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2theta)-28sin(4theta)-63sin(6theta).

The integrals of C^3,C^5,C^7,C^9 over I are respectively
4/3,16/15,32/35,256/315. They give integral_I C^3 f_h=0;
integral_I Y C^2 f_h=0 by parity. The longitudinal integral for f_p
vanishes by parity; its transverse integral is

    5(8/15)-28(16/105)-63(-8/315)=0.

Consequently DeltaJ(0,a)=0 for every a. The actual identity
D_K(0,a)=0 is the exact four-row balance in native 459d. Subtract
these two zero rows and use the fundamental theorem of calculus:

    D_K(sigma,a)/sigma - M_delta(sigma,a) I_2
      = integral_0^1 [partial_sigma D_K(u sigma,a)

exec
/bin/bash -lc "sed -n '1,215p' ../fact_graph/facts/c5ae9d82b36c6128.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: c5ae9d82b36c6128
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, e0460bad3d8c889a, 0cd40f0fda527b7d, 4a6b18fc73ef4082, 16c7be934476f547, 51d952a7eaff5c6e, 842659e279146cc0]
glossary_introduces: {}
external_refs: []
---

## statement
## 10. Main candidate theorem, with full quantifiers

Fix \(k>0\), \(d\in S^1\), its counterclockwise quarter-turn \(e\),
\(\epsilon=1/1000\), and any \(0<\delta\le\epsilon/40000\).
For \(\theta\in\mathbb R\) let

\[
\begin{gathered}
 n(\theta)=-\cos\theta\,d+\sin\theta\,e,
 \quad T(\theta)=\sin\theta\,d+\cos\theta\,e,\\
 h(\theta)=1+(89/24)\cos^4\theta-(81/40)\cos^6\theta,\\
 p(\theta)=-(5/3)\sin2\theta+(28/15)\sin4\theta+(9/5)\sin6\theta,\\
 H_+=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j=+,-.
\end{gathered}
\]

Primes denote \(\theta\) derivatives. Let \(B_j\) be the bounded
interiors of these analytic strictly convex curves. Choose ONCE any
entire exact balanced sequence supplied by fact_id 459d8bd60c5aab79
for these data. For every sufficiently large integer \(m\), write
\(K=K_m>0\), \(L=K/k\), \(N=K^{1/3}\), and
\(E_K=\log(2+K)/K\). The fixed sequence has a constant \(C_*>0\)
and real parameters \(s_K>0,\phi_K,\psi_K\) satisfying

\[
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),
 \qquad |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K.
\]

For counterclockwise rotation \(R_\omega\), set

\[
 A_+=Ls_KR_{\phi_K}B_+,\quad A_-=LR_{\psi_K}B_-,\quad
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\quad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\]

Let \(U_j=e^{ikd\cdot x}+s_j\) be the independently solved total
sound-soft field in the complete exterior of \(A_j\), satisfying
\((\Delta+k^2)U_j=0\), zero trace on the entire boundary, and the
outgoing two-dimensional Sommerfeld condition for \(s_j\). Both
incident coefficients are exactly one. Let \(\nu_j\) point from
material into exterior and let \(q_j=\partial_{\nu_j}U_j\).
For \(Q(v)=(\Re v,\Im v)^T\), \(\tau\ge0\), and \(a\in S^1\), define

\[
 P_j(\tau,a)=\int_{\partial A_j}e^{2\tau a\cdot x}(a\cdot\nu_j)
                        Q(q_j)Q(q_j)^Tds,
 \qquad \Pi_j(\sigma,a)=P_j(\sigma/L,a)/(k^2L),
 \qquad D_K=\Pi_+-\Pi_-.
\]

Here \(ds\) is exact positive physical arclength and \(I_2\) is the
real two-by-two identity. The fixed sequence has strict nesting and
\(P_+(0,a)=P_-(0,a)\) for every \(a\).

**Candidate conclusion.** There exist fixed constants
\(S_*\ge1\), \(t_*>0\), \(K_*>0\), and \(c_*>0\), depending only
on the preceding fixed data and sequence, such that

\[
 \boxed{\quad D_K(\sigma,a)\succeq c_*\sigma^{-4}I_2
 \quad\text{for every selected }K_m\ge K_*,
 \quad S_*\le\sigma\le t_*K_m^{1/3},\quad a\in S^1.\quad}       \tag{69}
\]

Equivalently,
\(P_+(\sigma/L,a)-P_-(\sigma/L,a)
 \succeq c_*k^2L\sigma^{-4}I_2\) in that full range.
The matrix inequality means inequality of quadratic forms for every
real phase vector, simultaneously. Directions and phase vectors may
depend on \(K\). No part of the geometry, sequence, original incidence,
or phase is chosen again after the constants are selected.

## proof
# Same-sequence complete all-angle low-Airy bridge

Original author: max2. Independent whole-proof adopter: max3.
Project: sff2d-connected. 2026-10-21 UTC.
Source: GM f8682eb1a636b997, complete 1227-line manuscript embedded in
worker_report/max2/20261021T191552Z.md; source SHA256
`d8ea992585d151e15ddd0dd74c51c81cdd11e0f07b2d335781de12c8d74acfed`.

**Status: complete independently adopted proof attempt, UNVERIFIED.**
max3 read the whole source report and manuscript and independently checked
every new estimate against the cited accepted inputs. No substantive defect
was found. The separate audit records the checks and exact changes. This is
an adoption judgment, not a verifier verdict or a new fact. The assignment
authorizes the full shared-memory/report handoff, but no `fact_submit`.
Every new estimate below stays inside this single candidate. Only the
explicitly cited native facts are accepted inputs.

## 1. Fixed objects and normalization

Fix the original physical frequency \(k>0\), incidence \(d\in S^1\), and
its counterclockwise quarter-turn \(e\). Fix

\[
 \epsilon=1/1000,\qquad 0<\delta\le\epsilon/40000.
\]

For real normal angle \(\theta\), set

\[
\begin{split}
 C&=\cos\theta,\quad n=-\cos\theta\,d+\sin\theta\,e,
 \quad T=\sin\theta\,d+\cos\theta\,e,\\
 h&=1+\frac{89}{24}C^4-\frac{81}{40}C^6,\\
 p&=-\frac53\sin2\theta+\frac{28}{15}\sin4\theta
       +\frac95\sin6\theta,\\
 H_+&=1+\epsilon h,\quad H_-=1+\delta p,\quad
 X_j=H_jn+H_j'T,\quad \rho_j=H_j+H_j'',\quad j\in\{+,-\}.
\end{split}                                                    \tag{1}
\]

Primes denote \(\theta\) derivatives. The interiors \(B_j\) of these
curves are analytic strictly convex bodies. Choose ONCE any entire exact
balanced sequence from **fact_id 459d8bd60c5aab79**. Write its parameters as

\[
\begin{gathered}
 K=K_m,\quad L=K/k,\quad N=K^{1/3},\quad E_K=\log(2+K)/K,\\
 |K_m-\pi m/(161\epsilon/60)|\le C_*\log(2+\pi m/(161\epsilon/60)),\\
 |s_K-1|+|\phi_K|+|\psi_K|\le C_*E_K,\\
 A_+=Ls_KR_{\phi_K}B_+,\qquad A_-=LR_{\psi_K}B_-,\\
 Y_+(\theta)=s_KR_{\phi_K}X_+(\theta+\phi_K),\qquad
 Y_-(\theta)=R_{\psi_K}X_-(\theta+\psi_K).
\end{gathered}                                                   \tag{2}
\]

Here \(R_\omega\) is counterclockwise spatial rotation, \(C_*\) is
fixed, and the sequence is indexed by every sufficiently large integer
\(m\). In laboratory normal angle,

\[
 \rho_{K,+}=s_K\rho_+(\theta+\phi_K),\qquad
 \rho_{K,-}=\rho_-(\theta+\psi_K),\qquad
 Y_j'=\rho_{K,j}T,\quad ds_Y=\rho_{K,j}\,d\theta>0.
\]

Let \(U_j\) be the independently solved total sound-soft field on the
complete exterior of \(A_j\), with incident wave exactly
\(e^{ikd\cdot x}\), zero boundary value on the complete wall, and outgoing
scattered field in the two-dimensional Sommerfeld sense. The normal
\(\nu_j\) points from material to exterior, so
\(\nu_j(LY_j(\theta))=n(\theta)\). Define

\[
\begin{split}
 q_j&=\partial_{\nu_j}U_j,\quad
 w_j(\theta)=q_j(LY_j(\theta))/k,\quad
 W_j=(\Re w_j,\Im w_j)^T,\\
 V_j&=e^{-iKd\cdot Y_j}w_j,\\
 P_j(\tau,a)&=\int_{\partial A_j}e^{2\tau a\cdot x}
       (a\cdot\nu_j)Q(q_j)Q(q_j)^T\,ds,\qquad
 Q(v)=(\Re v,\Im v)^T,\\
 \Pi_j(\sigma,a)&=P_j(\sigma/L,a)/(k^2L)
   =\int e^{2\sigma a\cdot Y_j}(a\cdot n)W_jW_j^T\,ds_Y,\\
 D_K(\sigma,a)&=\Pi_+(\sigma,a)-\Pi_-(\sigma,a).
\end{split}                                                     \tag{3}
\]

All walls, signs, and arclengths in (3) are complete physical ones.
Demodulation is only an identity; the factors \(e^{iKd\cdot Y_j}\)
are retained wherever a complex square occurs. The accepted sequence has
strict nesting and \(P_+(0,a)=P_-(0,a)\) for every \(a\).

Put \(I=[-\pi/2,\pi/2]\), the illuminated arc. For \(\sigma>0\) and
\(a\in S^1\), define the reference signed scalars

\[
 J_j(\sigma,a)=\int_I e^{2\sigma a\cdot X_j}
                   (a\cdot n)C^2\rho_j\,d\theta,
 \qquad \Delta J=J_+-J_- .                              \tag{4}
\]

The analogous scalars with \(X_j,\rho_j\) replaced by
\(Y_j,\rho_{K,j}\) are denoted \(J_j^{\rm act}\).
For a real symmetric two-by-two matrix \(B\), set

\[
 \chi(B)=B_{11}-B_{22}+2iB_{12},\qquad
 \lambda_{\min}(B)=\frac{\operatorname{tr}B-|\chi(B)|}{2}.
                                                               \tag{5}
\]

The two encodings of \(Q(w)Q(w)^T\) are \(|w|^2\) and \(w^2\).

## 2. Accepted inputs, with their consumer scopes

No new external theorem is invoked. The following consequences are read
from the indicated native statements and proofs, including their physical
normalization and incidence-uniform scope.

**Geometry, fact_id 459d8bd60c5aab79.** All fixed finite support/radius jets
of (2) are \(O(E_K)\) perturbations of (1). At
\(\theta_\nu=\nu\pi/2\), \(\nu\in\{+1,-1\}\), put
\(r_+=1+\epsilon\), \(r_-=1\). Then

\[
 X_j(\theta_\nu)=\nu r_je,\quad
 Y_j(\theta_\nu)=\nu r_je+O(E_K),\quad
 d\cdot Y_j(\theta_\nu)=O(E_K^2).                       \tag{6}
\]

exec
/bin/bash -lc "sed -n '1,190p' ../fact_graph/facts/842659e279146cc0.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 842659e279146cc0
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 4a6b18fc73ef4082, afc7bf50e4a69c17, 16c7be934476f547, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: []
---

## statement
## 1. Statement, physical normalization, and quantifiers

Fix k>0 and d in the unit circle of the plane, and let e be the
counterclockwise quarter-turn of d. Fix epsilon=1/1000 and
0<delta<=epsilon/40000. Define, for real theta,

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

A prime denotes theta differentiation. Let B_j be the bounded interiors
of these analytic strictly convex support curves. Choose ONCE any entire
balanced sequence furnished by fact_id 459d8bd60c5aab79 for these data.
For every sufficiently large integer m this gives K=K_m>0, L=K/k,
E=log(2+K)/K, real s_K>0, phi_K, psi_K, with one fixed C_*>0 such that

    |K_m-pi m/(161epsilon/60)|
        <=C_* log(2+pi m/(161epsilon/60)),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E.

For counterclockwise spatial rotation R_omega put

    A_+=L s_K R_(phi_K) B_+, A_-=L R_(psi_K) B_-,
    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    rho_(K,+)(theta)=s_K rho_+(theta+phi_K),
    rho_(K,-)(theta)=rho_-(theta+psi_K).

Thus the physical wall is L Y_j, Y_j'=rho_(K,j)T, the positive rescaled
arclength is ds_Y=rho_(K,j)dtheta, and closure(A_-) is contained in A_+.
This whole selection precedes every interval, angular cutoff, source
expansion order, tolerance and threshold used below.

For j=+,- let U_j be the independently solved total sound-soft field for
the SAME original coefficient-one plane exp(ikd.x):

    (Delta+k^2)U_j=0 in R^2\closure(A_j),
    U_j=0 on the complete boundary,
    U_j-exp(ikd.x) is outgoing in the two-dimensional Sommerfeld sense.

Let nu_j point from material into fluid; nu_j(LY_j(theta))=n(theta).
For a complex number v set Q(v)=(Re v,Im v)^T, and define

    q_j=partial_(nu_j)U_j,
    P_j(tau,a)=integral_(boundary A_j)
        exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
        tau>=0, a in S^1.

Here ds is exact positive physical arclength. The selected sequence has
P_+(0,a)=P_-(0,a) for every a, but equality of complete far fields is
neither an assumption nor a conclusion.

Let Ai be the standard Airy function, solving Ai''(x)=x Ai(x), with
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity.
Let a_1>0 be its smallest positive zero modulus, Ai(-a_1)=0, and put

    beta=sqrt(3)a_1/2, lambda=beta/2^(1/3),
    r_+=1+epsilon, r_-=1,
    b_r=(r/2)^(1/3), t_c(r)=lambda r^(-2/3).

The candidate conclusion is: for EVERY fixed compact interval
I=[t_0,T] with 0<t_0<=T<t_c(r_+), there are c_I,K_I>0 such that for
every selected K_m>=K_I, every t in I, and EVERY a in S^1,

    P_+(t K^(1/3)/L,a)-P_-(t K^(1/3)/L,a)
        >=c_I k^2 L K^(-4/3) I_2.                         (1)

I_2 is the real two by two identity, and inequalities are inequalities
of real quadratic forms. Constants may depend on the fixed geometry,
sequence bound C_*, k, and I, but not on m,t,a. A singleton I may be
enlarged to a compact interval with distinct endpoints inside the same
open subcritical interval; hence the proof may assume t_0<T.

For the proof write N=K^(1/3),

    w_j(theta)=q_j(LY_j(theta))/k,
    W_j=Q(w_j), V_j(theta)=exp(-iK d.Y_j(theta))w_j(theta),
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L)
       =integral exp(2sigma a.Y_j)(a.n)W_jW_j^T ds_Y,
    DeltaPi=Pi_+-Pi_-.

The demodulated V_j is an algebraic representation of the original
current. It does not change either physical incident phase.

## proof
## 2. Accepted inputs and their exact scopes

The five direct graph predecessors proposed for this candidate are
459d8bd60c5aab79, 4a6b18fc73ef4082, afc7bf50e4a69c17,
16c7be934476f547, and 51d952a7eaff5c6e. All new arguments occur below.

From 459d, at theta_h=h pi/2, h=+1,-1,

    d.Y_+(theta_h)=O(E^3), d.Y_-(theta_h)=O(E^2),
    e.Y_j(theta_h)=h r_j+O(E),
    rho_(K,j)(theta_h)=r_j+O(E),                         (2)
    h e.[Y_+(theta_h)-Y_-(theta_h)]>=epsilon/2.

All fixed finite support/radius jets have uniform O(E) perturbations.
Also, for every fixed nonzero smooth compactly supported 0<=chi<=1 and
fixed T, its ACTUAL weighted glancing Gram satisfies

    integral chi(N(theta-theta_h))
       exp(2tN a.[Y_j(theta)-Y_j(theta_h)])W_jW_j^T ds_Y
       >=g_(chi,T) N^(-3) I_2,                           (3)

uniformly for t in [0,T], all a, and both j,h at large selected K. This
matrix contains no signed factor a.n; that factor will be paid in §8.

Use the following canonical notation from 4a and afc:

    A(zeta)=Ai(exp(2pi i/3)zeta), alpha_1=a_1 exp(i pi/3),
    a_0=4pi exp(-i pi/3),
    Psi(y)=exp(-iy^3/3) integral_(mathcal C) exp(-i zeta y)/A(zeta) dzeta,
    F(y)=Psi(y)/a_0,
    J(p)=integral_R exp(-2py)|F(y)|^2 dy, 0<p<beta,
    A_r(u)=(-2i/b_r)F(-b_r u), p_r(v)=v r/b_r.

The contour mathcal C travels from infinity to zero on arg(zeta)=pi-theta_c
and from zero to infinity on the positive real ray, for any fixed
0<theta_c<pi/6. Its outgoing normalization is exactly that in 4a.

The actual-source input proved and used in 4a, proof §§2.1--2.4, has
the following finite-order content on the actual similarities. In a
fixed neighborhood of either tangency,

    V_j=sum_(l,m) K^(-1/3-2l/3-m)
          b_(l,m,K,j)(theta) Psi^(l)(N Zeta_(K,j)(theta))+R_M,
    |partial_ell^nu R_M|<=C_(M,nu) K^(-M+nu/3).         (4)

Here ell is rescaled arclength and nu is a nonnegative integer
derivative order. For any fixed M and finitely many such orders there is a
sufficiently long FINITE sum. The coefficients are smooth with the
uniform finite derivatives used here, and the real Zeta has a simple
zero at tangency, positive on illumination and negative on shadow.
The constants are uniform for the two reference bodies, all incidences,
and compact scales, by exact similarity reduction. In the orientation

    theta=theta_h+h u/N, u>0 on shadow,

the exact physical coefficient identified in 4a gives, on |u|<=DlogK,
for each fixed D,

    N Zeta=-b_(r_j)u+O(E|u|+u^2/N),
    b_(0,0,K,j)=-2i/(a_0 b_(r_j))+O(E+|u|/N).          (5)

The same input supplies the global algebraic estimate

    |V_j-2i min(d.n,0)|
       <=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],             (6)

where ell_g is boundary arclength distance to the nearer tangency.
In particular |w_j|=|V_j| is bounded uniformly.

The accepted differentiable Airy asymptotics in 4a imply, for each
fixed derivative order l, a polynomial bound times the envelope

    G_r(u)=1+|u| for u<=0, G_r(u)=exp(-beta b_r u) for u>=0:
    |A_r^(l)(u)|<=C_l(1+|u|)^(B_l)G_r(u).              (7)

This estimate is additive near possible zeros; division by A_r there
will never be used. For 0<v<t_c(r), the two exact integral identities are

    integral_R exp(2vru)|A_r(u)|^2du=8J(p_r(v))/r,
    integral_R u exp(2vru)|A_r(u)|^2du=2J'(p_r(v))/b_r^4.
                                                               (8)

For a real symmetric matrix B write

    chi(B)=B_11-B_22+2iB_12,
    lambda_min(B)=(tr B-|chi(B)|)/2.                      (9)

From 51d, uniformly on this family,

    integral |w_j|^2 ds_Y<=M_0.                         (10)

Its proof §1, also contained in (6) on fixed illuminated subsets, gives

exec
/bin/bash -lc "sed -n '1,200p' ../fact_graph/facts/243aa2f84cb97272.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "rg -n '"'^### E|tr P|chi|M_A|M_j|backscatter|F_.*-d|2ik|2k'"\\"'^2'"' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
252:The planar global extension in DGS07 is a matching construction, not
258:smooth coefficients and the divisions in that matching construction.
341:### D. Complex backscatter, including its phase and remainder
403:### E. All four actual residuals are solved in one map, with a rate
411:    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.
416:    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).
451:with exact scaling, writes the nonzero physical backscatter values as
465:When G_(K,3)=0, equality of the complex backscatter values is exactly
500:Thus the two exact force components, the exact backscatter modulus,
501:and the exact backscatter phase all match for these same physical
509:    tr P_A(0,a)=-2k^2 a·M_A,
510:    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
511:    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
512:    chi(B)=B_11-B_22+2iB_12.
514:They show that the two trace conditions and the complex backscatter
605:trace |w|^2 and chi=w^2. After changing variables in (7), its trace
611:For chi there is the additional phase
623:parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
632:minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
636:The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

exec
/bin/bash -lc "sed -n '1042,1095p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '1144,1386p' ../fact_graph/facts/f5e1683a4b201c5b.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


exec
/bin/bash -lc "sed -n '403,521p' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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


codex
The shadow-arc argument gives a lower bound for both original real phase components. The five weight ranges also overlap as claimed, and each cited range applies to the same fixed sequence. I’m finishing the exact zero-weight and source checks before writing the report.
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

codex
The checks are complete. I’m writing the verification JSON, including the verdict and the basis for it, to the requested run directory.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..91c0332be21b41472ec7c064df011f99f48d1e1d
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..91c0332be21b41472ec7c064df011f99f48d1e1d
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..91c0332be21b41472ec7c064df011f99f48d1e1d
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..91c0332be21b41472ec7c064df011f99f48d1e1d
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T203131Z_abd1445a36d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
117,099
{
  "verification_report": {
    "summary": "Verified the statement and proof sequentially through sections 1-11, including the statements of all nine directly cited facts and the supporting proof passages used here. Their geometry, parameter ranges, selected sequence, physical normalization, normals and original incident phases match the present applications. Sections 2-4 establish a strict margin over the entire inner wall and negative-normal outer half-circle, and produce a finite interval menu with a threshold uniform for unbounded t. The unconditional conclusions and finite profile bounds of f5e1683a4b201c5b supply C1-C2. Sections 5-6 correctly turn the weighted current error, leading Airy coefficient, shorter-path action gap and oscillatory estimates into lower bounds for both original real phase components. Section 7 retains all adverse signed contributions and absorbs their polynomial bound using the uniform exponential margin, proving (A). The four other cited weight estimates apply to the same fixed sequence; section 9's positive-length overlaps cover every positive weight with one finite K_all, proving (B). Section 10 correctly invokes the exact four-observable balance and verifies the admissibility and logical negation required for (C). The conditional transfer clauses of 4a6b18fc73ef4082 are not invoked. No unsupported conditional premise, prohibited source use, undefined project notation, critical error or reasoning gap was found. No new external-paper result is directly invoked beyond the inspected fact-graph inputs.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
