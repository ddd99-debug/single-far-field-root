# A fixed W5 reference family cannot give an all-weight positive pair

Status: complete author candidate, **unverified and not submitted**. The
current TASK grants no native verification turn. This is a limitation of
the particular fixed reference family used in the proof of fact
0535d8ff0f63926f. It neither contradicts that fact nor proves S_W for
general nested pairs. It was obtained by testing the previously proposed
uniform transfer, not by seeking another C_W counterexample.

## Statement

Write e_1=(1,0), e_2=(0,1), and, for real theta, set

    n(theta)=(-cos(theta),sin(theta)),
    t(theta)=(sin(theta),cos(theta)),
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p_0(theta)=-(1/3)sin(2theta)+(7/30)sin(4theta),
    epsilon=1/1000.

Fix any 0<delta<epsilon/100. Define the two support functions

    H_+=1+epsilon h,       H_-=1+delta p_0,

and their curves X_j=H_j n+H_j' t, j in {-,+}. Let B_j be the bounded
strictly convex body enclosed by X_j. These are centrally symmetric
analytic bodies with positive curvature; closure(B_-) is contained in
B_+.

Put g=8delta/5, eta=g/(2epsilon), and

    a_*=(e_1+eta e_2)/sqrt(1+eta^2).

There exists a finite number sigma_0>0, depending on delta, with the
following property. Fix any sigma_*>sigma_0 and any physical k>0.
Let s_L>0, phi_L, psi_L be real parameters, and let v_L be real, with

    s_L -> 1,  phi_L -> 0,  psi_L -> 0,  v_L/L -> 0

as L tends to infinity. Here R_phi is counterclockwise rotation by phi.
For every L define

    D_L=L R_(psi_L) B_-,
    Omega_L=L s_L R_(phi_L) B_+ + v_L e_1.

For j in {D_L,Omega_L}, solve the actual sound-soft exterior problem
independently for the same coefficient-one incident wave exp(ik e_1.x):

    (Delta+k^2)U_j=0 in R^2\closure(j),
    U_j=0 on the complete boundary,
    U_j-exp(ik e_1.x) satisfies the outgoing Sommerfeld condition.

Let nu_j point from the material to the fluid, q_j=partial_nu_j U_j,
Q_j=(Re q_j,Im q_j)^T, and

    P_j(tau,a)=integral_boundary(j)
                 exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

For all sufficiently large L the pair is strictly nested and

    P_Omega_L(sigma_*/L,a_*)-P_D_L(sigma_*/L,a_*) < 0,             (1)

where <0 means negative definite as a real two by two matrix. No
assumption on the zero-weight rows is needed for this conclusion.

In particular, it applies to every choice of the convergent balancing
parameters and bounded phase translation in the construction of
0535d8ff0f63926f once its inner perturbation delta has been fixed. Those
families have exact zero rows, so (1) supplies an S_W separator for that
family. It does not supply a separator for every admissible pair.

An arbitrary original direction d is covered by rotating the complete
construction so that e_1 becomes d and e_2 becomes its positive
perpendicular. This changes neither k nor the incident coefficient.

## Proof

### 1. Geometry and the displacement of illumination endpoints

For a support function H with rho=H+H''>0 one has

    X'=rho t.

For each theta_0,

    d/dtheta [n(theta_0).(X(theta)-X(theta_0))]
        =-rho(theta)sin(theta-theta_0).

The expression decreases strictly on the first following half-circle
and then increases strictly back to zero. Thus each tangent is a strict
supporting line, and the curve is an embedded strictly convex curve
with outward normal n. Pi-periodicity of H makes it centrally symmetric.

Here

    h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,  C=cos(theta),
    p_0+p_0''=sin(2theta)-(7/2)sin(4theta).

The first polynomial has absolute value at most 931/4. The second
function has absolute value at most 9/2. Therefore both radii of
curvature are positive. Also h>=1 and |p_0|<=17/30, whence

    H_+-H_- >= epsilon-(17/30)delta > 0.

The support gap proves strict containment. It also persists under the
parameter limits in the statement, including v_L/L -> 0.

For incidence e_1, the illuminated normal angles are
I=(-pi/2,pi/2). At its upper endpoint,

    n(pi/2)=e_2, t(pi/2)=e_1,
    h(pi/2)=1, h'(pi/2)=0,
    p_0(pi/2)=0, p_0'(pi/2)=8/5.

It follows that the two upper illumination tangencies are

    X_+(pi/2)=(0,1+epsilon),
    X_-(pi/2)=(g,1),               g=8delta/5.                    (2)

The lower tangencies are their negatives. At both upper tangencies the
radii are

    rho_+(pi/2)=1+epsilon,  rho_-(pi/2)=1.                         (3)

These are exactly the centered bodies from the radius construction in
0535: integrating X'=rho t with central symmetry fixes the integration
constant uniquely. The nonzero quantity g in (2) was not controlled by
the zero-force and front-curvature conditions used there.

### 2. Signed Laplace asymptotics at an illumination endpoint

For any one such body define its scalar geometric pressure

    J_H(sigma,a)=integral_I exp(2sigma a.X(theta))
                   (a.n(theta))cos(theta)^2 rho(theta)dtheta.

Suppose a=(a_1,a_2) has a_1>0, a_2>0 and

    a.X(pi/2)>a.X(-pi/2).

The phase derivative is

    partial_theta(a.X)=rho(a_1 sin(theta)+a_2 cos(theta)).

It has exactly one zero in I. At that zero its derivative is rho>0,
so the critical point is a strict minimum. The unique global maximum
on the closed illuminated arc is consequently its upper endpoint.

Put u=pi/2-theta and rho_t=rho(pi/2). Taylor expansion gives

    a.X(pi/2-u)=a.X(pi/2)-a_1 rho_t u+O(u^2),
    (a.n(pi/2-u))cos(pi/2-u)^2 rho(pi/2-u)
        =a_2 rho_t u^2+O(u^3).                                  (4)

Choose a fixed small endpoint neighborhood. Its phase deficit is at
least c u for some c>0. Outside the neighborhood it is at least a fixed
positive constant. In the endpoint neighborhood change variable u=z/sigma.
After multiplying the integral by sigma^3 exp(-2sigma a.X(pi/2)),
the integrand tends to a_2 rho_t z^2 exp(-2a_1 rho_t z).
It is bounded by C z^2 exp(-c z), with an additional term bounded by
C z^3 exp(-c z)/sigma; these are integrable. The outside contribution
tends to zero exponentially. Dominated convergence and
integral_0^infinity z^2 exp(-lambda z)dz=2/lambda^3 give

    J_H(sigma,a)
      = [a_2/(4a_1^3 rho_t^2)] sigma^(-3)
            exp(2sigma a.X(pi/2)) (1+o(1)).                       (5)

This calculation retains the signed factor a.nu. Replacing the
pressure by an unsigned source norm would lose this sign information.

For the direction a_* in the statement, both bodies have their unique
illuminated maximum at the upper endpoint, because their upper
projections are positive and the lower points are their negatives.
Using (2) and eta=g/(2epsilon),

    a_*.X_-(pi/2)-a_*.X_+(pi/2)
        =(g-epsilon eta)/sqrt(1+eta^2)
        =g/[2sqrt(1+eta^2)] > 0.                                (6)

Equations (3)-(6) show

    J_+(sigma,a_*)-J_-(sigma,a_*)
       =-[a_*,2/(4a_*,1^3)] sigma^(-3)
              exp(2sigma a_*.X_-(pi/2))(1+o(1)) < 0              (7)

for every sufficiently large sigma. Fix one such finite sigma_*.
All parameters in (7), including sigma_*, are now fixed before the
physical high-frequency limit L -> infinity.

### 3. The exact external physical input and its scope

For a fixed smooth positive-curvature strictly convex planar body B,
let u_B(K,alpha) be its actual coefficient-one plane-wave total field
at wavenumber K and direction alpha. Define its demodulated current

    V_B(K,alpha,x)=K^(-1)exp(-iK alpha.x)partial_nu u_B(K,alpha,x).

The physical-source input is

    V_B(K,alpha,x)=2i min(alpha.nu(x),0)+O(K^(-1/3))               (8)

uniformly in alpha in S^1 and x on the complete boundary, with V_B
uniformly bounded. It concerns the actual normal derivative, not an
arbitrary assigned density or a Neumann-kernel element.

Source identifiers: Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1, equation (2.12); published as *Analysis of multiple
scattering iterations for high-frequency scattering problems. I:
The two-dimensional case*, Numer. Math. 114 (2009), 271--354,
DOI 10.1007/s00211-009-0249-z, Theorem 2.1 and Corollary 2.1.
The complete planar extension is Dominguez--Graham--Smyshlyaev,
*A hybrid numerical-asymptotic boundary integral method for
high-frequency acoustic scattering*, Numer. Math. 106 (2007),
471--510, DOI 10.1007/s00211-007-0071-4, Section 5, Theorem 5.1,
Corollary 5.3 and (5.13)--(5.15). These exact sections were re-read.

For clarity, the imported expansion writes the demodulated current as
an asymptotic sum of K^(2/3-2p/3-q) b_pq(alpha,x)
Psi^(p)(K^(1/3)Z(alpha,x)), with smooth coefficients, Z positive on
illumination, negative on shadow and simply zero at tangency. The
parameter-explicit ER06 statement is uniform in alpha. Its P=Q=0
remainder is O(1) before division by K.
The function Psi(t)-c_0 max(t,0) is bounded. Matching the illuminated
leading coefficient, which DGS (5.13)--(5.15) identifies as
2i alpha.nu, gives c_0 b_00 Z=2i alpha.nu on illumination. Dividing
the leading term by K yields (8), with an error bounded by C K^(-1/3).

The published ER09 forward problem is the actual exterior Dirichlet
problem and includes a combined-field equation. Its source expansion
does not impose an interior nonresonance condition; the nonresonant
simple integral equation used for exposition in the early preprint
is not being imposed here. The arbitrary deep-shadow continuation
allowed in DGS is enough for (8), since only a fixed-weight absolute
error is used. No relative creeping-wave estimate is imported.

### 4. Fixed-weight transfer to the actual phase matrix

Let a and sigma be fixed. Exact scaling and rotation give, on LsRB,

    q(LsRx)=k exp(i kLs (R^(-1)e_1).x)
                    V_B(kLs,R^(-1)e_1,x).

Arclength is multiplied by Ls. By (8) the quadratic real-phase
matrix of the normalized source differs by o(1), uniformly in x,
from that of 2i min(alpha.nu,0)exp(iK alpha.x).
The latter matrix is the sum of

    2 min(alpha.nu,0)^2 I_2

and a matrix with entries equal to real or imaginary parts of
2 min(alpha.nu,0)^2 exp(2iK alpha.x), up to fixed signs.

The oscillatory integral of that matrix tends to zero uniformly in
rotations and scales in a compact neighborhood of identity. To check
this, remove small normal-angle neighborhoods of the two stationary
points of alpha.x. The integrand is bounded, so their contribution is
bounded by their length uniformly in the parameters. On the remaining
arcs |partial_s(alpha.x)| is bounded below. The amplitude
min(alpha.nu,0)^2 and its first derivative are continuous at tangency
and vanish there. One integration by parts on the remaining arcs
therefore gives O(K^(-1)) for fixed removed width, with uniformly
bounded coefficients. Take K to infinity and then the width to zero.

The exponential weight exp(2sigma a.x) and its needed derivatives
are bounded because sigma was fixed first. Consequently

    P_(LsRB)(sigma/L,a)/(k^2 L) -> 2 J_(sRB)(sigma,a) I_2.        (9)

Translation by v_L e_1 conjugates the real phase matrix by the
orthogonal phase rotation exp(ikv_L) and multiplies it by
exp(2sigma a_1 v_L/L). The latter tends to one. A scalar limiting
matrix is invariant under the former, irrespective of whether v_L
or its phase converges. Thus (9) remains valid under v_L/L -> 0.

Taking the stated parameter limits and applying (9) at the fixed
(sigma_*,a_*) gives

    [P_Omega_L(sigma_*/L,a_*)-P_D_L(sigma_*/L,a_*)]/(k^2 L)
       -> 2[J_+(sigma_*,a_*)-J_-(sigma_*,a_*)] I_2.

The limiting scalar is strictly negative by (7). Operator-norm
convergence therefore proves (1) for all sufficiently large L.

### 5. Location of the bad model weight as the old perturbation shrinks

This additional calculation is purely for the geometric pressure. It
does not interchange the actual high-frequency and shape limits in
Section 4.

Put c=4/(5epsilon)=800, gamma=8/5, and r=1+epsilon. For delta>0 set

    a_delta=(1,c delta)/sqrt(1+c^2 delta^2),
    sigma_delta=lambda/delta,

where lambda>0 is fixed. As delta tends to zero, the exact model
integrals obey

    delta^(-4)J_+(sigma_delta,a_delta) -> F(r,cr;lambda),
    delta^(-4)J_-(sigma_delta,a_delta) -> F(1,c+gamma;lambda),     (10)

where all arguments of the explicit real function F are defined by

    F(rho,z;lambda)
       =-3 cosh(2lambda z)/(4lambda^4 rho^3)
             +c sinh(2lambda z)/(2lambda^3 rho^2).               (11)

To verify (10), choose fixed small neighborhoods of the two
illumination endpoints. Away from those neighborhoods, the e_1
coordinate of both limiting bodies is bounded above by a strictly
negative number. The weights there are therefore O(exp(-b/delta))
for some b>0, even after division by delta^4.

Near the upper endpoint put u=pi/2-theta=delta v. The tangency
projections are delta z+O(delta^3), with z=cr for the outer body
and z=c+gamma for the inner body. The radii at the tangencies are
rho=r and rho=1, respectively. Uniform Taylor expansion gives

    2sigma_delta a_delta.X
        =2lambda z-2lambda rho v+o(1),
    (a_delta.n)C^2 rho(theta)dtheta
        =delta^4 rho(c-v)v^2 dv+o(delta^4)

for v in any bounded interval. At the lower endpoint the analogous
expressions are -2lambda z-2lambda rho v and
delta^4 rho(-c-v)v^2 dv. In both neighborhoods the phase deficit is
bounded below by a fixed positive constant times u, uniformly for
small delta. Dividing by delta^4, the two integrands are thus
dominated by C(1+v)v^2 exp(-b_lambda v). This justifies convergence
on the growing interval 0<=v<=u_0/delta by dominated convergence.

The two limiting endpoint integrals are

    exp(2lambda z)[c/(4lambda^3 rho^2)-3/(8lambda^4 rho^3)],
    exp(-2lambda z)[-c/(4lambda^3 rho^2)-3/(8lambda^4 rho^3)],

which sum to (11). Notice that both endpoints and the term -u in
a.nu are essential in this joint limit. The one-endpoint leading
formula (5) alone is not uniform as a_2 tends to zero.

For lambda=1 the inner limit is strictly larger than the outer.
Here is an elementary quantitative comparison. Write

    A=2(c+gamma), B=2cr, A-B=8/5, beta=3/(2c).

Then

    F(1,c+gamma;1)
      =(c/4)exp(A)[1-beta-(1+beta)exp(-2A)].

Since beta<1/8 and exp(-2A)<1/8, the bracket exceeds 1/2.
Meanwhile F(r,cr;1)<(c/4)exp(B), because r>1 and the subtracted
terms in its exponential expansion are positive. The inequality
exp(8/5)>1+8/5>2 therefore gives

    F(1,c+gamma;1)>(c/8)exp(A)>(c/4)exp(B)>F(r,cr;1).

Thus, for all sufficiently small delta>0, the old fixed model already
has a negative pressure difference at the explicit moving test

    sigma_delta=1/delta,  a_delta=(1,c delta)/sqrt(1+c^2 delta^2). (12)

For each fixed delta the actual fixed-weight transfer in Section 4
can be applied afterwards. For a simultaneous choice delta=delta(L),
no such transfer has been proved here. It would require estimates
uniform in the changing shape and relative to the delta^4 model
scale in (10), with the weight and spatial direction in (12).

## Consequence for the outstanding W route

Fact 0535 permits delta and the large-L threshold to depend on a
preassigned compact bound S. This proof fixes that delta first and
then finds a larger finite sigma_*. There is no conflict of quantifiers.

The implication is stronger than saying that available error bounds
are not uniform: the proposed all-weight positivity is actually false
for every fixed reference family in that particular construction.
No improvement of the shadow error alone can repair it. The tangency
positions must first be changed, or the reference perturbation must
depend on L in a way requiring new shape-uniform estimates.

This conclusion is independent of W6 and W7, which remain unverified.
It does not use a physical full-far-field match or delete outer traces.
All actual scattering fields, phases and complete boundaries are retained.
