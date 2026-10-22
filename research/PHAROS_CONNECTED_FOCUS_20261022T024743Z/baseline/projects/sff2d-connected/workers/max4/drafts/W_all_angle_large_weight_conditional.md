# One conditional all-angle large-weight pressure theorem on the SAME459d sequence

Author: max4. Bounded handoff, 2026-10-21 UTC.
Status: COMPLETE CONDITIONAL AUTHOR PROOF; NOT VERIFIED; NO FACT SUBMISSION.

This manuscript proves one implication, including its geometry and actual
two-real-phase consumer. Its source hypothesis is the explicit global
approximation contract C1--C2 below. Neither a geometrical action nor a
formal creeping field is identified with the actual current without C1.
The global source construction is not proved or adopted here.

The fixed smooth connected-obstacle uniqueness problem remains open.
No equal-complete-far-field pair is asserted. No new incident field,
physical frequency, phase normalization, geometry root, or source density
is introduced.

## 1. Definitions, accepted inputs, and the precise conditional statement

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
459d8bd60c5aab79. For its selected K=K_m tending to infinity write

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
jet by O(E_K), by that fact. All normals are material-to-fluid normals.

Let U_j(x)=exp(ik d.x)+s_j(x) be the actual sound-soft total field in the
complete exterior of A_j, with zero complete boundary trace and outgoing
two-dimensional Sommerfeld scattered field s_j. Define

    q_j=partial_(nu_j) U_j,
    w_(K,j)(theta)=q_j(LY_(K,j)(theta))/k,
    W_(K,j)=(Re w_(K,j),Im w_(K,j))^T,
    Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds_x,
    DeltaP=P_+-P_-,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L).

Here tau,sigma>=0, a in S^1, and all matrix comparisons are comparisons
of real symmetric quadratic forms. I_2 denotes the 2 by 2 identity.
The original phases of both physical fields are retained. The selected
sequence has P_+(0,a)=P_-(0,a) exactly, although the argument below does
not use that equality.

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

The source hypothesis needed for a LOWER bound concerns only the outer
body. Here is its full content at the one fixed accuracy M in (2).

### C1. Complete periodic comparison with the original source

On the rescaled outer wall use positive arclength s modulo its perimeter
and normal coordinate r in (0,b_K), where b_K=c_b log K/N and c_b is
the admissible constant in 209. In this clause write X(s)=Y_(K,+)(s),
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
its full residual bound is required below. In the mapped global
manuscript (6), eta_K is exactly its theta_K, not its inverse-deficit
parameter. Define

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

    c(u)=(2kappa(u))^(1/3), c_g=c(0),
    H_u=-partial_y^2+2kappa(u)y, E(u)=a_1 c(u)^2,
    psi_u(y)=sqrt(c(u))Ai(c(u)y-a_1)/D_A,
    Gamma_g(u)=lambda integral_0^u kappa(v)^(2/3)dv,
    C_g(u)=exp{iK[d.X_g(0)+u]
                 +i omega a_1 2^(-1/3)N integral_0^u kappa(v)^(2/3)dv}.

The g subscript on c_g denotes the launch, not the geometrical margin
introduced later. Let A_sh=Gamma_1+Gamma_2, a positive constant on the
shadow arc. Choose one fixed smooth beta with 0<=beta<=1, beta=1 on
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
    a_(g,0)(0,y)=Ai(c_g y-a_1)/D_A^2.                     (C2c)

Normal decay and zero boundary values allow projection of these
equations onto the ground state of H_u. These are the leading
equations of the exact global construction, not freely chosen
coefficients. The input phase exp(iK d.X_g(0)) remains in C_g at each
launch. C1--C2 may equivalently be furnished uniformly for all bodies
in the family; the present implication needs them only on its selected
outer-body sequence.

### Conditional theorem

Assume C1--C2. There are a finite K_*, a positive c, and

    c_g=epsilon^(3/2)/400,

depending only on the fixed data, the selected sequence bounds, and
the constants in C1--C2, such that EVERY selected K>=K_*, EVERY
a in S^1 and EVERY t>=T_g satisfy

    DeltaP(tN/L,a)
       >=c k^2 L K^(-2/3)
                   exp{2N[B_K(t,a)+c_g t]} I_2 >0.         (4)

There is no upper bound on t. K_* is chosen once before a and t.
The proof below constructs a finite menu of closed outer normal-angle
intervals, independent of K,a,t; for every (a,t) one menu index works
for all selected K>=K_*. Both real phase components in (4) are the
original physical ones.

## 2. Whole reference geometry: comparison with the circle envelope

All results in sections 2--7 are internal steps of this one conditional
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
For r_*<=r<=R,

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
center. Every point of I is within 5h of theta_0 and at least
3h from F. At this parameter,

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
The first equation in C2c therefore writes
a_(g,0)(u,y)=b_g(u)psi_u(y).
Pair the second equation with psi_u. Self-adjointness of H_u,
normal decay, and zero Dirichlet traces make its left side zero.
Using (24), the right side is 2i b_g'(u). Hence b_g is constant.
Matching the specified original launch at u=0 gives

    b_g=1/(D_A sqrt(c_g)),
    a_(g,0)(u,y)=sqrt(c(u)/c_g) Ai(c(u)y-a_1)/D_A^2,
    B_(0,g)(u):=omega^(-1)partial_y a_(g,0)(u,0)
             =omega^(-1)c(u)^(3/2)/(D_A sqrt(c_g)).         (25)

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
normalization of the global manuscript (45)--(48).

The local launch in (25) agrees with the accepted W_0 of 2c70;
it is not inferred just from nonzero current somewhere at tangency.
Formula (25) is also exactly the derivative of global formula (53).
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
at most C(K^(-1)+N K^(-2))<=C/K. Thus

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
set; it is not an illicit uniformization of estimates indexed by
an unbounded weight or direction-dependent source.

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
c=mu_g c_J/2. This completes the conditional implication.

## 8. Exact source mapping and the first unaccepted arrow

The candidate being mapped is max3's 1087-line
workers/max3/drafts/W_global_actual_source_residual.md,
SHA256 5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5,
global-memory proof_attempt 1db73bb94cb56a87. Its status is AUTHOR,
CONDITIONAL, and UNVERIFIED. The table below records exact mathematical
obligations, not an acceptance of that manuscript.

| Clause used here | Exact source location and scope |
| --- | --- |
| The original complete actual field and exact periodic domain in C1 | Global section 1, (1)--(4), and section 8.2, (63). Its incident cutoff theta_K is our eta_K; its zeta_b is unchanged. Both cutoffs are identical for U_c and V_M. |
| Construction independent of unknown current and exact bottom trace | Global (5), (18), (59); S_M is our S_app. Its bottom lifts have zero wall derivative. The source is the coefficient-one original plane. |
| Complete weighted residual C1 at ONE fixed M=Gamma_*+1 | Global (5)--(7), (63). Its proof must control all bulk, end, seam and normal-complement terms. The exact actual-source cutoff term uses the complete outgoing layer, not a free density. This full source implication is the first unaccepted arrow. |
| Passage from residual to actual current | Accepted 209(R), applied here in (22). Global (8) has exactly the same exponent and norm. No derivative or relative error is extracted from it. |
| Both original carriers and path orientations | Global (44), (65); their factor -zN integral E equals the i omega a_1 2^(-1/3)N integral kappa^(2/3) in C2. Each original launch exp(iK d.X(g)) is retained. |
| Leading equations C2c | Global (43), (45)--(48), with T_0=-omega(H-E), T_1=-2i partial_u. The direct expansion following (25) checks their needed orders. |
| Leading source normalization | Global (52)--(53); equivalently the local W_0 in native 2c70. Differentiation and normalized-mode projection give (25), exactly its section 9 leading derivative. |
| Higher coefficient uniformity C2b | Global section 6.2, lines 645--664, explicitly asserts uniform bounds for every required fixed u,y derivative of every fixed finite profile. In particular partial_y a_j and partial_u partial_y a_j at y=0 have the needed uniform bounds. There is no need for any actual-error derivative. |
| Complete wall formula C2a | Global (64)--(65), after its glancing patches shrink away from a fixed angularly separated shadow arc. Its normal cutoff is one at the wall. Its tangential shadow partition equals one there. Its beta cutoffs in (57) remain in our formula. |
| Short cutoff equals one and long cutoff is harmless | Global (57), with beta=1 up to action fraction 3/4. Every shorter branch has fraction at most 1/2. The long branch is retained with its actual phase and then bounded by (21), (29). Terminal commutators remain obligations of C1. |
| Return effects and periodic seams | Global section 7.2 and the periodic comparison (63), not an extra assumed scalar return factor. If C1 is true, 209 controls all actual returns through the exact difference. |

Thus the manuscript's stated output, INCLUDING its finite-profile
bounds and exact leading transport, has sufficient coefficient and
norm scope for this consumer. Merely citing its equation (8), without
(43)--(53),(57),(64)--(65), would not suffice. The present comparison
does not need a new pointwise error theorem, an actual-error derivative,
or a separately proved multiple-lap expansion after C1 has been paid.

There is a status update relative to TASK.md: direct fact_get during
this round returned accepted fact_id 2c70d48633464a58. Its D1/D2
definitions and conclusion (i), especially D4, pay the constructed
local hierarchy, whole-real polynomial bounds, finite derivatives,
first-mode normalization, and full-normal higher-mode gap required
by LP(12)--(15) in the global candidate. Its whole statement was
read, including its explicit local-only scope. The local fact's ID_J
and actual-layer clause (iii) are not premises of the global candidate.
They also do not imply C1 or a fixed-shadow expansion.

The dependency boundary is therefore:

    accepted native local construction 2c70
      -> [UNACCEPTED global finite-order assembly, source residual,
          and transported trace C1--C2]
      -> this complete conditional pressure implication.

Native 209 is the accepted inverse and bad-wall bound on both sides
of that middle arrow. No GM finding, helper audit, or author formula
is treated as a new verified fact. This proof itself has not been
submitted or accepted.

## 9. Predecessor, evidence, and scope ledger

Accepted mathematical inputs actually used:

1. fact_id 459d8bd60c5aab79: the ONCE selected exact roots, strict
   nesting, fixed original k,d/unit-plane problems, compact-similarity
   realization, and every fixed finite support-function jet at O(E_K).
   Its shrinking glancing Gram is not used as a fixed-arc Gram.
2. fact_id 209e370a8eed8fc1: the complete exact-action weighted
   current upper (A), common Gamma_*, and the arbitrary-forcing
   periodic trace estimate (R). No lower bound is attributed to it.
3. fact_id 4a6b18fc73ef4082, accepted proof section 2.1: the
   actual fixed-illumination normalized GO expansion (36), uniform
   by incidence and exact similarity covariance. The fixed-shadow
   algebraic remainder from that input is not exponentiated.
4. fact_id 2c70d48633464a58: the local Airy normalization and
   ground-state setting used to identify C2's launch, and the status
   mapping of the global candidate's constructed LP. Its local
   estimates do not replace C1--C2.

Fact_id 51d952a7eaff5c6e was read for scope. Its complete current
norm and coarse exp(-CK) cap estimate are not substituted for the
Airy-action-scale lower bound here. Facts for compact, low-Airy,
subcritical or critical ranges are not used in this proof.

The following advice was read completely and its needed reasoning
was expanded inside this manuscript:

- literature/notes/effective_action_geometry_screen.md, 301 lines,
  SHA256 db3557a299655ab1bbb0154a55dfe0a40cd20ebdffef559c899fff9961d659e3.
- literature/notes/effective_action_complete_geometry_audit.md,
  427 lines, SHA256
  2fcd0b082ffa566d2001dc2b8d2d4cdfdaf61d91e94e69a9873a12459b0fc517.
- literature/notes/finite_shadow_phase_feasibility.md, 320 lines,
  SHA256 da5fd637d293134a774ccba9a107e2b778fb2296fe8b0e6298b04220b4ec5ca7.

Global-source manuscript read scope was sections 1--2, the opening
of section 3 through line 265, sections 6--7, and sections 8.2--11:
lines 1--265, 574--837, 897--1087. Its whole construction audit
belongs to sub4. This worker did not redo its illuminated seam,
analytic collar or complete residual proof. The source contract
does not conceal those missing verifications.

Fixed PROBLEM.md and expert_guidance/GUIDANCE.md were read. History
entry points read were materials/history-preservation-20261021/
README.zh-CN.md and USER_CONTEXT.md, and literature/notes/
planar_positive_history_coverage.md, C093_C095_MECHANISM_REUSE.md,
and c093_c095_positive_interfaces.md. These are provenance and
mechanism guidance; no three-dimensional result is used as a
two-dimensional premise. The positive reuse is concrete: the same
finite configuration serves all parameters, strict margins are
fixed before error absorption, actual original source phases are
retained, and the entire feedback/periodic comparison is paid before
any local lower bound is assigned to the physical field. No
continuous choice of geometric roots or of menu indices is needed.
R009's actual-source/fixed-root discipline and R017's complete-wall
and two-real-phase discipline remain in force.

No new external mathematical theorem is used. The Airy norm,
nonstationary shadow integral, illuminated stationary-point estimate,
and matrix stability were supplied explicitly above; published
source asymptotics are used only at their recorded accepted scope
inside native 4a.

No numerical or symbolic computation was needed. No helper, successor
task, new actor, fact_submit, goal/model/account operation, physical
equal-data construction, outward publication or source-file edit
was performed. The bounded handoff ends with this conditional
manuscript, global-memory evidence and the required round report.
