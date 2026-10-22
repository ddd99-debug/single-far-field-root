4. Whole-ray cancellation, then the actual finite restriction.

The estimates in part 3 imply ||q_j||_L1(0,infinity)<=C D^(-3/2)B_3.
They also put the local current in L^p for each 1<p<3/2. Apply this
operator to b_A at B and b_B at A, with the precise orientations and
multipliers in the statement. Their B_m norms are uniformly bounded
by (P4), so all four currents have these estimates. The source rays
are at local angle pi, strictly inside their receiving fluid sectors.
At B the panel is the upper global angular face; choosing the local
angle into the fluid reverses global orientation. At A it preserves
orientation. The inward normals and both Q_j formulas are unchanged
by this orthogonal change of coordinates.

Let V_B be the Dirichlet Green field in the exposed B wedge with source
density p(A)exp(iD)f_D(w) on B+w t, and let V_B=0 in the other sector.
There is an exact identity

 V_B-E_A=-S_(B-[0,infinity)t)q_B,0
                     -S_(B+[0,infinity)e_plus)q_B,+.     (P7)

Here is a limit justification that keeps the whole source. Take a smooth
cutoff chi equal to one on [0,1] and zero on [2,infinity), and first
replace f_D(w) by chi(w/L)f_D(w), L>=D. This is a compact source in
the wedge, locally an H^(-1) line source. Green's formula for its
Friedrichs solution, extended by zero, gives its free source plus the
positive boundary-current source. Subtract the corresponding free
potential: the compact line sources cancel, leaving just those boundary
currents. Applying the outgoing free fundamental solution yields (P7)
for the compact source with its complete, still infinite, boundary
currents. To justify the formula at infinity one may first use frequency
1+i epsilon. The global energy solution and exponential kernel then
give the identity without a term at infinity; outgoing continuation
gives the real-frequency identity. Equivalently the outgoing Green
flux at a large circle tends to zero. The fixed-compact-source estimates
of part 3 hold uniformly under this limiting continuation, since the
combined oscillatory speeds remain bounded below and the imaginary
part adds decay.

The cutoff can now be removed without assuming a truncated physical
screen. For b_tail(v)=(1-chi((v-D)/L))b(v), the proof in part 3 uses
only the bounds

 |b_tail^(j)(D+w)|<=C_j B_(N+3)(D+L)^(-3/2)(D+w)^(-j),

for w in its support, and zero below it. They hold because L>=D and
cutoff derivatives occur only on L<=w<=2L. Repeating the very same
estimates therefore makes its transferred currents O((D+L)^(-3/2))
in J_N and in the vertex bound. The compact-source currents converge
in L^1 and in the local trace-dual topology to the full currents.
The free source integrals converge locally, including their integrable
logarithms; their remote tails have size controlled by an integral
of w^(-2). The wedge Green integrals converge locally by the same
separated outgoing kernel estimate or its exact angular representation.
Thus (P7) passes to the full f_D. The cutoff is only a proof of the
limit; no part of the final source or receiving rays is discarded.

The zero extension is locally H^1 because its face trace is zero and
the source is locally an H^(-1) line source. A vertex point mass is
impossible: the distributional equation of an H^1 function is H^(-1),
the displayed line and current terms are H^(-1), and no nonzero
point-supported distribution in dimension two belongs to H^(-1).
In particular a logarithmic point pole has infinite gradient energy.
This verifies the no-point-source assertion in (P7). The identical
argument at A gives its complete two-ray formula with E_B.

Part 2 proved that the opposite actual leg lies in each wedge's zero
sector. Therefore V_A=V_B=0 on ALL three actual edges, with common
node limits, not merely on their respective two faces. From (P7) and
its A counterpart the sum of the two infinite negative layers has
trace -e_cl on the entire T. Restricting the B currents to lengths
D,M_plus and the A currents to D,M_minus produces exactly F_R.
A finite negative layer equals the full negative layer plus the positive
discarded tail. These discarded integrals are precisely the four new
tails defining e_cl^(1). Hence

 e_cl+Tr_T F_R=e_cl^(1).                                (P8)

Every restricted current defines V_R' by the local L^p observation in
part 3, so F_R is an outgoing homogeneous Helmholtz solution on the
actual screen complement. Uniqueness from part 1 and (P8) yield
D_T[-e_cl]=F_R+D_T[-e_cl^(1)]. Adding D_T[-H] and using (P1) proves
the general bilinear inverse identity for every H in V_R. Taking
H=h_minus+h_plus+e_far and using (P6) gives the asserted identity
for M_R=s_T[p]-v_*. It has exactly the same entire finite-screen inverse
on its right. It does not replace that inverse by one more reflection.

5. All new tails, the common lift, and the central correction.

We prove a tail estimate in a form that applies to both the old leg
tails and the four new ones. Suppose a continuation density is
exp(is)c(s), s>=S>=1, with
|c^(j)(s)|<=C_j A0 s^(-3/2-j). Write w=s-S and its position as
Q+w z, where z is its outgoing unit ray direction. The phase is
w+|Q+w z-x|. Its w derivative is nondecreasing. For the four NEW
tails, lower bounds on the three actual target edges in the order
panel,lower,upper are

 (Q,z)=(A,-t):                  (2,1-a,1),
 (Q,z)=(B,t):                   (2,1,1-b0),
 (Q,z)=(E_plus,e_plus):         (1,1,2),
 (Q,z)=(E_minus,e_minus):       (1,2,1),                  (P9)

where a=(eta+h)/sqrt(2)<1 and b0=(eta-h)/sqrt(2)<1.
The four OLD leg tails use the last two rows and

 (Q,z)=(A,-e_minus):            (1-a,2,1-a),
 (Q,z)=(B,-e_plus):             (1-b0,1-b0,2).            (P10)

These inequalities include every nonadjacent pair. To verify them, at
w=0 use 1+z.(Q-x)/|Q-x| and the scalar products
t.e_minus=-a, t.e_plus=b0, e_minus.e_plus=0. For example at Q=A,
z=-e_minus, x=B+s e_plus, the numerator z.(Q-x)=-aD
and |Q-x|=|Dt+s e_plus|>=D, proving the bound 1-a.
At Q=A,z=-t,x=A+s e_minus it is -as and the bound is again 1-a.
On the panel opposite its continuation it is exactly 2; for cross
legs with an endpoint beyond the finite leg all remaining signed
components are nonnegative, giving 1. The upper-node cases use b0.
Convexity of distance along w extends every initial bound to all w>=0.
At a touching endpoint the row is interpreted by its edge limit.
The common positive lower bound is uniform in I_theta.

Let v measure distance along a target edge from a neighboring endpoint
or the nearest vertex to Q. For nonadjacent pairs, the Euclidean
distance |Q-x| is bounded below by a fixed positive multiple of
that distance plus the initial separation. These comparisons follow
from the fixed nonzero angles and the positive scalar-product formulas
just used. For |Q-x|>=1, write
Phi(rho)=exp(i rho)H(rho), |H^(j)(rho)|<=C_j rho^(-1/2-j).
One integration by parts in the full phase gives

 |tail(x)|+|partial_edge tail(x)|
                 <=C A0 S^(-3/2)(1+v)^(-1/2).           (P11)

For completeness the boundary amplitude is bounded by
A0 S^(-3/2)|Q-x|^(-1/2). In the integrated derivative, c' is bounded
by A0(S+w)^(-5/2), H' gains (|Q-x|+w)^(-1), and differentiating the
inverse phase speed gains the same factor because the distance Hessian
is bounded by C/(|Q-x|+w). Each integral is bounded by the boundary
order. A target tangential derivative first introduces a bounded
phase factor and an H' term; their w derivatives have these same
bounds. This proves (P11) with the tangential derivative included.
The distance comparisons hold because no source ray points into an
actual target edge; (P9)--(P10) give a positive angular margin.

When 0<v<1 at a touching start, split w at 1. On the local interval
rho is comparable to w+v. The logarithmic bound
|Phi(rho)|<=C(1+|log rho|) and |Phi'(rho)|<=C/rho give

 |tail(x)|<=C A0 S^(-3/2),
 |partial_edge tail(x)|<=C A0 S^(-3/2)(1+|log v|).        (P12)

The part w>=1 has the preceding phase estimate. The square of
1+|log v| is integrable at zero. Integrating (P11) over the actual
edge lengths, all at most CR, contributes at most log(2+R).
Consequently each tail has H^1(T) norm at most
C A0 S^(-3/2)sqrt(log(2+R)). The potential is continuous at a node:
the same integrable logarithmic kernel gives its value from each
incident edge. Thus this is the common H^1 space, not a direct sum
with independent node values.

For the new tails A0=C D^(-3/2) and S=D,M_plus,D,M_minus, by part 3.
Since M_e is comparable to R, summing their bounds gives exactly

 ||e_cl^(1)||_H1(T)<=C D^(-3/2)(D^(-3/2)+R^(-3/2))sqrt(log(2+R)).

For the old leg tails A0=C and S=M_e, giving the claimed bound for
e_far. The same argument for the two old panel tails gives
||e_cl||_H1(T)<=C D^(-3/2)sqrt(log(2+R)); it also verifies the trace
regularity used before (P8).

Here is the uniform common lift. Extend the graph f past its endpoints
with the terminal slopes. Reflect each trace across an endpoint for
unit arclength and multiply by a fixed smooth cutoff there. The endpoint
trace inequality on a unit interval bounds this extension in H^1
uniformly. Reparametrize by x2; the arclength Jacobian is between 1
and sqrt(2). The shear (x1,x2)->(x1-f(x2),x2) and its inverse have
uniform Lipschitz constants. For the extended flat trace g, the Fourier
multiplier exp(-|x1|sqrt(1+xi^2)) supplies an H^1(R^2) lift with
squared norm C integral sqrt(1+xi^2)|g_hat(xi)|^2 dxi. This is bounded
by C||g||_H1(R)^2. Undoing the shear proves
||f||_V_R<=C||f||_H1(T). This construction treats the common node
values as part of the single trace and adds no boundary controls.

The total L^1 size of the four finite currents in F_R is O(D^(-3/2)).
Each of their finite source points is at distance comparable to R
from any fixed central ball. The separated Hankel kernel and every
preselected finite number of physical target derivatives are O(R^(-1/2)).
Therefore

 ||F_R||_C^N(B_b)<=C_(b,N)R^(-1/2)D^(-3/2)=O(R^(-5/4)). (P13)

This uses only the actual finite sources. Some infinite supporting
lines may approach the central region; no R-distance bound was imposed
on their full continuations.

6. Primary coefficient, translations and all modes.

Each primary defect has bounded L^1 norm by part 2, so their finite
central potentials, with any fixed target derivatives, are O(R^(-1/2)).
For the panel line current use y=P+tau n+s t, |s|<=ell. Uniformly
on a fixed target ball and with every prescribed finite target derivative,

 y1+|y-x|=R+2eta tau-u.x+eta^2 s^2/(2r)+O(R^(-1/2)).

This follows by Taylor expanding the distance around r u; the linear
s terms cancel since u.t=h and e1.t=-h, and u.n=e1.n=eta.
The quadratic transverse term has coefficient eta^2. In
-S j0=2i eta integral Phi(x,y)p(y)ds insert
H_0^(1)(rho)=sqrt(2/(pi rho))exp(i[rho-pi/4])(1+O(rho^(-1))).
The change v=eta s/sqrt(r) has endpoints -1/4,1/4 and yields
precisely -m exp(i[R+2eta tau])exp(-iu.x). The remainders integrate
to O(R^(-1/2)). On either leg the phase derivative is
e1.e_e+(y-x).e_e/|y-x|. At its initial point the lower value is
(1+cos(theta)-sin(theta))/sqrt(2)+O(R^(-1/2))>c>0;
the upper value is positive as well. It increases along the leg.
One integration by parts bounds each whole finite leg integral and
its fixed target derivatives by O(R^(-1/2)). Thus

 ||v_*-g_R||_C^N(B_b)=O(R^(-1/2)).                       (P14)

The coefficient m is unchanged by (P13); the different two-arm
coefficient (1+m)/2 has no role in this geometry.

Translation by tau n preserves all lengths and kernels. The incoming
unit plane multiplies by exp(i eta tau). Uniqueness of the actual
Dirichlet problem, and directly the canonical source formulas, give
for every constructed or actual error field f in use here

 f_tau(x)=exp(i eta tau)f_0(x-tau n),
 partial_tau f_tau=exp(i eta tau)(i eta-n.grad)f_0(x-tau n). (P15)

This applies to F_R, v_*, g_R, M_R and the full equality defining
s_T[p]-g_R. The material pullback of each trace or density is merely
multiplied by exp(i eta tau), so its derivative is i eta times itself.
After pullback the entire finite inverse is fixed. No arbitrary shape
derivative or omitted inverse variation is needed for this rigid motion.

To pass to all signed modes, let f solve Helmholtz in a fixed real ball
B_b and put q=|j|. The defining Bessel power series gives

 psi_j(r,theta)=r^q exp(ij theta)(1+epsilon_q(r)),
 |epsilon_q(r)|<=exp(b^2/[4(q+1)])-1<=1/2

for all sufficiently large q. Angular orthogonality and integration on
b/2<r<b then give

 |c_j|<=C_b sqrt(q+1)b^(-q-1)||f||_L2(B_b).              (P16)

Each remaining finite order has strictly positive radial L^2 integral
and satisfies its own fixed coefficient bound. Summing (P16) shows
||f||_X_a<=C_(a,b)||f||_L2(B_b) for every a<b, with both signs and
all modes included. In independent complex coordinates the same power
series has leading factor (z1+i z2)^q or (z1-i z2)^q and radial factor
z1^2+z2^2. Consequently

 |psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^q for |z|<=K.

Taking b>sqrt(2)K makes the full series absolutely and uniformly
convergent on that complex ball, so it is the required holomorphic
extension and has the analogous norm bound. For one real derivative,
multiply (Delta+1)f=0 by chi^2 conjugate(f), integrate and absorb the
cross term by Cauchy--Schwarz. This gives
||grad f||_L2(B_b)<=C||f||_L2(B_(b+1)). Apply (P16) to its derivatives.
Choose a fixed larger b>max(a,sqrt(2)K)+T0+2 in (P13)--(P15).
This proves both claimed C^1(X_a) and C^1(Z_K) bounds for F_R and
v_*-g_R, without a finite-order Fourier truncation.

Under y=kO^T x, Delta_x+k^2=k^2(Delta_y+1), and arclength in y
is k times physical arclength. Thus the physical density is k times
the normalized density; the layer potential itself has no extra
factor. The input becomes exactly exp(ikd.x). Spatial derivatives
introduce fixed factors of k and rotation entries. A physical shift
sigma On is tau=k sigma, yielding the physical derivative in the
statement. Physical modes (2/k)^q q!J_q(k|x|)exp(ij arg x) correspond
to normalized modes with weights ka and unit-modulus rotation factors.
Fixed physical complex balls become fixed normalized complex balls.
All quantitative conclusions therefore retain their stated R powers.

7. Scope checks at the first unpaid consumers.

The theorem estimates the new residual trace, not its whole inverse
response. If one later proves a supported-common-trace-to-central
bound O(R) for THIS three-edge family, the already proved lift would
make the response to e_far+e_cl^(1) O(R^(-1/2)sqrt(log(2+R))).
No such hypothesis is used in this proof. In particular a bound for
a different fixed-shape two-arm family is not a predecessor here.

The actual tip trace is a distinct consumer. Its nonvanishing unweighted
mass can be seen directly, without extending a cylindrical approximation
across a transition. On the upper leg x=B+s e_plus, in the lower-tip
coordinates of the statement,

 X=M_minus+aD, Y=-(s+b0D),
 rho=sqrt(X^2+Y^2), gamma=arctan((s+b0D)/(M_minus+aD)),
 omega=2pi-gamma.

For s=Rv, L_plus/4<=v<=L_plus/2, both Fresnel arguments are negative
and bounded away from zero by c sqrt(R). In this sector U_Lminus=0.
The two exact Fresnel tails give uniformly

 h_minus(B+s e_plus)=p(E_minus)exp(i rho)rho^(-1/2)D_H(gamma)
                         +O(R^(-3/2)),
 D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)].

The bracket is positive for 0<gamma<pi/2. Hence its squared L^2 mass
on that actual O(R) window tends to

 integral_(L_plus/4)^(L_plus/2)
 |D_H(arctan(v/L_minus))|^2/sqrt(L_minus^2+v^2)dv>0.

The own-tip h_plus is zero there. This calculation does not preclude
smallness of an oscillatory full inverse pairing, but prevents replacing
that issue by a claim of vanishing full unweighted tip trace. The tip
field has other geometric sectors; part 3 was not applied to a fictitious
global outgoing-symbol replacement of that field.

The outgoing phase restriction is essential even in the exact slit
kernel. Replacing exp(iw)b(D+w) by exp(-iw)(D+w)^(-3/2) in the slit
part removes its w oscillation and gives

 exp(is)/(2pi sqrt(s)) integral_0^infinity
               sqrt(w)(D+w)^(-3/2)/(s+w)dw.

On D<=s<=2D, restricting the positive integral to D<=w<=2D gives
modulus at least cD^(-3/2), hence L^1 mass at least cD^(-1/2).
This is incompatible with a phase-independent D^(-3/2) estimate.
It is not a counterexample to the actual outgoing transfer proved here.
Finally the Nth transfer bound loses three derivatives of its source
symbol. It supplies one finite correction, with every new tail retained;
it supplies no Neumann contraction on one arbitrary trace space.

The complete unit is therefore the finite correction and the exact
remaining whole inverse identity in the statement. The full inverse,
the actual two-tip paired response, and the later physical smooth-obstacle
construction remain unpaid.
