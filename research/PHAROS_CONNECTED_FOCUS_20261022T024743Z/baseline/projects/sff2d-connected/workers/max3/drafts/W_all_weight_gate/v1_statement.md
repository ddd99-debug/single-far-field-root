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
