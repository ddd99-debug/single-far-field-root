Run_id: 20260908T201443Z_caa4a6c42e23. Statement: # M39: actual second-order far-field agreement criterion


Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.


Full M36 formal range and its entire carrying proof accompany this submission. They are mathematical dependencies, not prior verdicts. Original Goal UNRESOLVED.

Explicitly, the paths in (iii) are based at the spheres r=a,b and have radial expansions R+epsilon f_R+epsilon^2 g_R+o(epsilon^2) in each fixed C^m norm. The g_R in (iii) are independently existential, not fixed by another condition.
. Proof:
# From the complete formal range to actual second-order far-field agreement

Complete author candidate. This supplies the physical meaning of the
complete paired-block criterion; it does not assert that its remaining
coefficient condition holds. The original fixed-plane Goal is unresolved.

## 1. Precise theorem

Normalize k=1, d=e_z. Use the first two positive j_1 zeros a<b,
U_0=j_1(r)Psi with Psi=theta_x+i theta_y, and the canonical complete
first-order plane-direction field W_p and real velocities f_a,f_b from
the full supplied first-order construction. Thus

    W_p=exp(iz)+V, V outgoing,
    W_p(Rtheta)=-kappa_R Psi f_R, kappa_R=j_1'(R).

For Q_R=f_R partial_r W_p, define the actual central coefficients
q_R,l, tau_l and C_l exactly as in the complete paired-block theorem:
write the m=1 part as Psi M_R(t), expand M_R=sum m_R,l P_l', set
q_R,l=Im m_R,l, tau_l=h_l(b)/h_l(a), and

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.           (1)

The following are equivalent:

(i) The actual sequence C_l is rapidly decreasing in every polynomially
weighted sequence norm.

(ii) There exist real C-infinity functions g_a,g_b such that the genuine
obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R(theta)
                                      +epsilon^2 g_R(theta)}, R=a,b, (2)

with the same genuine incident field

    v_epsilon=(1-epsilon)U_0+epsilon exp(iz),             (3)

have scattered far-field difference O(epsilon^3) in C^m(S^2) for every
fixed m as real epsilon tends to zero. For sufficiently small real
epsilon both are admissible smooth balls deformed by radial graphs,
and D_a(epsilon) is strictly contained in D_b(epsilon).

(iii) There exist real C^2 paths of C-infinity radial graphs with first
coefficients f_a,f_b and some real smooth second coefficients g_a,g_b
whose scattered far-field difference is
o(epsilon^2) in the smooth far-field topology under (3). Here C^2 is
understood in each fixed spatial C^m norm, so that the complete shape
derivatives and boundary traces exist.

The implications do not assert (i), (ii), or (iii) unconditionally.
They assert equivalence for the explicitly specified first derivative.
The incident plane has coefficient epsilon here. There is no equality
of exact data at nonzero epsilon, and no extension to epsilon=1.

## 2. Exact transparent boundary and its invertibility

We give the full shape-dependence argument needed below, so that a
formal exterior field is not improperly extended through a moving
boundary. Fix one base radius R in {a,b}, and an outer sphere of
radius S>b+1. Let Omega={R<r<S} and

    X={u in H^1(Omega): trace u on r=R is zero}.

Use the exact outgoing Dirichlet-to-Neumann operator T on r=S. In
orthonormal spherical harmonics its multipliers are

    lambda_l=h_l'(S)/h_l(S).

All denominators are nonzero. The exact positive spherical identity
|h_l(S)|^2=sum_(m=0)^l A_(l,m) S^(-2m-2), with A_(l,m)>0 and
A_(l,0)=1, is supplied and proved/checked in the complete dependency.
Its logarithmic derivative gives directly

    -(l+1)/S <= Re lambda_l <= -1/S,
    Im lambda_l=1/[S^2|h_l(S)|^2], 0<Im lambda_l<=1.      (4)

The imaginary part follows from j_l y_l'-j_l' y_l=1/S^2. Consequently
|lambda_l|<=C(1+l), T is bounded H^(1/2)->H^(-1/2), its real quadratic
form is nonpositive, and its imaginary quadratic form is strictly
positive on every nonzero boundary trace. These statements follow by
summing the harmonic coefficients, with their usual Sobolev weights.

The exact bounded-domain form for total field u is

    A_0(u,w)=int_Omega (grad u dot grad bar(w)-u bar(w))
                             -<T trace u,trace w>.       (5)

It defines a bounded map X->X*. Adding2 int_Omega u bar(w) makes its
real quadratic form at least ||u||_(H^1)^2, by (4). The complex
Lax--Milgram theorem gives an isomorphism for that augmented form.
The subtracted mass map is compact X->X* by the compact embedding
H^1(Omega)->L^2(Omega). Hence A_0 is Fredholm of index zero.

For completeness its kernel is zero. The imaginary part of A_0(u,u)=0
and (4) force every outer trace harmonic coefficient to vanish. The
variational equation then gives both zero Dirichlet and zero Neumann
data on the outer sphere. Harmonic radial ODE uniqueness in a collar,
followed by interior analyticity/unique continuation for Delta+1 on the
connected annulus, gives u=0. Thus A_0 is a bounded isomorphism X->X*.

Given any entire Helmholtz incident v, its right side in (5) is

    F_v(w)=<partial_r v-T v,trace w> on r=S.             (6)

Indeed extending u-v outside S by the outgoing spherical Poisson
solution of its boundary trace matches the normal derivatives because
of (5),(6). This produces exactly the physical exterior solution with
Dirichlet zero at r=R. Conversely the physical solution restricts to
(5). The bounded-domain problem therefore retains the exact radiation
condition and does not replace it by an approximate absorbing boundary.

The same equivalence holds for the smooth radial perturbations below.
The outer sphere and T do not change with epsilon.

## 3. Differentiability for actual moving obstacles

Let f,g be any real C-infinity functions on S^2. Choose a smooth radial
cutoff chi that is one in a collar of R and zero in a collar of S.
Define on the closed annulus

    F_epsilon(rtheta)=[r+chi(r)(epsilon f(theta)
                                      +epsilon^2g(theta))]theta. (7)

For sufficiently small real epsilon its radial derivative is positive,
and its radius stays positive. It is therefore a smooth diffeomorphism
from the fixed annulus to the one with inner radial graph (2), equal to
the identity near S. Write J_epsilon=det DF_epsilon and

    C_epsilon=J_epsilon(DF_epsilon)^(-1)(DF_epsilon)^(-T).

For real epsilon these are real coefficients, uniformly positive
elliptic for C_epsilon and positive for J_epsilon. Each coefficient is
C-infinity in epsilon in every fixed spatial C^m norm. The pullback
u_epsilon=U_epsilon compose F_epsilon belongs to the fixed space X and
satisfies

    A_epsilon(u,w)=int_Omega
       [C_epsilon grad u dot grad bar(w)-J_epsilon u bar(w)]
                                  -<T trace u,trace w>=F_(v_epsilon)(w).

The map epsilon->A_epsilon in bounded operators X->X* is C-infinity;
this follows directly from (7), the matrix inverse, determinant and
the uniform C^0 coefficient bounds in the form. By the bounded inverse
at zero, its inverse for small epsilon is given by the convergent
operator Neumann series

    A_epsilon^(-1)
      =[I+A_0^(-1)(A_epsilon-A_0)]^(-1) A_0^(-1).

It is C-infinity in operator norm. For (3) the right side (6) is
linear in epsilon. Thus the actual pulled-back solution u_epsilon is
C-infinity in epsilon with values in H^1. In particular it has a
third-order Taylor remainder bounded by O(epsilon^3) in H^1 after
its terms of degree0,1,2 are subtracted.

We also record why the required traces and Eulerian derivatives are
smooth, rather than assuming an inward continuation of an outgoing
formal series. The recursively differentiated equations at zero have
smooth volume coefficients and data; near S the transformation is
the identity, so each coefficient glues to its outgoing continuation
plus the appropriate entire incident derivative. Dirichlet regularity
at the smooth inner sphere and interior elliptic regularity across
the fixed outer sphere then give smoothness of each coefficient up
to the inner boundary. This uses the usual local elliptic estimate
for a uniformly elliptic smooth divergence-form operator with zero
Dirichlet boundary on a smooth patch:

    ||u||_(H^(m+2)(K)) <= C_m[||L u||_(H^m(K'))+||u||_(H^1(K'))],

for nested boundary patches with the zero trace condition; the interior
version applies at S after gluing. Coefficients are uniformly elliptic
with bounded derivatives for small epsilon, so the constants can be
chosen uniformly. Applying this estimate to the remainder equation,
whose forcing after inserting the three smooth Taylor coefficients is
O(epsilon^3) in every fixed spatial Sobolev norm, upgrades the local
Taylor remainder to that order in each fixed H^m, and hence in each
fixed C^m on the closed inner collar. This argument also applies to
two derivatives and an o(epsilon^2) remainder for the C^2 paths in (iii).

Define Eulerian coefficients U_1,U_2 on the fixed closed base exterior
from these material coefficients by the chain rule. Near the inner
boundary (7) has the straight radial form, so on r=R the material
coefficients are respectively

    U_0,
    U_1+f partial_r U_0,
    U_2+f partial_r U_1+g partial_r U_0
                                   +(f^2/2)partial_r^2 U_0.     (8)

Their traces vanish because the material Dirichlet trace is zero for
every epsilon. On every compact subset of the open base exterior they
are the actual Eulerian derivatives; differentiating the physical PDE
there gives (Delta+1)U_j=0. They extend smoothly to r=R by the material
formula. Their incident coefficients are those of v_epsilon: U_1 has
incident exp(iz)-U_0 and U_2 is purely outgoing. This last assertion also
follows immediately from the exact fixed T near S, so no inward extension
of a merely smooth outgoing U_2 is used.

## 4. Smooth far-field Taylor expansion

On the outer sphere, F_epsilon is the identity. The scattered Cauchy
trace is therefore trace(u_epsilon-v_epsilon) and T applied to that
trace. The exact exterior Green formula expresses its far field as

    (1/(4pi)) int_(r=S)
       [w(y) partial_(n_y) exp(-i hat(x) dot y)
                         -(T w)(y) exp(-i hat(x) dot y)] dS_y, (9)

where w=trace(u_epsilon-v_epsilon), and the second term is interpreted
as Sobolev duality when appropriate. The orientation is outward from
the ball. This is a bounded linear map from H^(1/2) to C^m(S^2) for
every fixed m: all derivatives in hat(x) of its kernel are smooth on
the compact product of spheres, and T is bounded as in (4).
Consequently the H^1 material Taylor expansion induces a far-field
Taylor expansion with O(epsilon^3) remainder in every fixed C^m.
Its coefficients are the far fields of the outgoing parts of U_1,U_2.

The exterior uniqueness used below may also be read directly from
the outgoing harmonic expansion: a zero full far field forces every
outgoing harmonic coefficient to vanish, hence the whole field outside
S is zero, and analyticity propagates equality throughout a connected
common exterior. The full complex data, rather than moduli, are used.

## 5. Proof of the equivalence

Assume (i). The complete paired-block theorem, with its supplied full
proof and new finite/infinite certificate, constructs a common smooth
outgoing Z and real h_a,h_b solving

    Z_R+f_R partial_r W_p+kappa_R Psi h_R=0,

because its scalar l=1 compatibility is automatically satisfied for
the exact canonical W_p. For incidence (3), take

    g_R=h_R+f_R+f_R^2/R.                                (10)

These are real smooth functions. At either base sphere,
partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Equations (8),(10) therefore give
exactly the required traces for U_1=W_p-U_0 and U_2=Z.

For the actual family (2),(3), the true first derivative has the same
incident part and the same inner boundary trace as W_p-U_0. Outgoing
Dirichlet uniqueness identifies them. Its true second coefficient is
purely outgoing and has the same boundary trace as Z by (8). The same
uniqueness identifies it with Z in that obstacle's base exterior.
Thus the first outgoing coefficients for the two families are the
same V, and the second are the same Z. Their zero-order scattered
fields vanish, since U_0 is zero on both base spheres. Formula (9)
proves the O(epsilon^3) far-field difference in (ii).

For small enough real epsilon the graphs in (2) are positive, smooth,
and remain strictly ordered because b-a>0 and the fixed f_R,g_R and
their first derivatives are bounded. The domains are genuine deformed
balls with connected exteriors and full Dirichlet boundary conditions.
Their coefficient-one plane endpoint has not been reached by this
small-parameter construction. This proves (i)->(ii).

Clearly (ii)->(iii). Conversely assume (iii). Section3 gives smooth
outgoing second coefficients Z_a,Z_b. Zero second far-field difference
and exterior uniqueness imply Z_a=Z_b outside the outer base ball.
Hence Z=Z_a is a common field satisfying the Taylor boundary equation
at both a and b with the prescribed first velocities. The interpolation
term -U_0 is absorbed by the real h shift, exactly as in (10).
The central necessity in the complete paired-block theorem now gives
rapid decrease of every C_l in (1). This proves (iii)->(i).

## 6. Dependency and original-goal boundary

The complete supplied paired-block theorem proves formal sufficiency,
necessity, polar regularity and the new infinite inverse. Its complete
first-order dependency proves existence of the actual canonical W_p,
including all angular tails and the specified incident normalization.
Neither theorem is replaced by its verifier status. The present proof
adds exact moving-domain differentiability and far-field realization,
using bounded forms, the explicit transparent boundary and local smooth
elliptic regularity. No additional numerical computation is a premise.

This equivalence still leaves the actual rapid decrease of C_l open.
Even if it held, it would provide agreement to second order near an
auxiliary Herglotz base, not exact agreement at any nonzero epsilon.
The original fixed k,d, coefficient-one plane, unrestricted smooth
obstacle uniqueness problem is neither proved nor refuted here.


# Complete accompanying file: COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md

```text
# Fixed-sphere gluing and strong Taylor remainders

Independent proof supplement for `PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md`,
SHA-256 `f969875eef8d5cf245fc0098dffe93f307ec8688d60e47b22ae03c6edcb50a69`.
Written by the independent reviewer on 2026-09-08 UTC. This supplies details
of the fixed-domain argument in Sections 2–4; it does not assume the actual
central sequence is rapidly decreasing. All fields are complex-valued and
all domain perturbations are real. The wavenumber is one.

## 1. A bounded outgoing extension for rough traces

Fix S>0 and eta>0. Use spherical harmonics orthonormal on the unit sphere;
the fixed scaling between that convention and the sphere of radius S is
absorbed in constants. Put h_l=j_l+i y_l, D_l=(2l-1)!!, D_0=1. The positive
identity used in the complete paired-block dependency gives, for r>0,

    D_l r^(-l-1) <= |h_l(r)|
       <= D_l r^(-l-1) exp(r^2/(l+1)).                  (A1)

This includes l=0. The same identity and the real Wronskian give

    -(l+1)/r <= Re(h_l'/h_l) <= -1/r,
    0 < Im(h_l'/h_l) = 1/(r^2 |h_l(r)|^2) <= 1.        (A2)

For phi=sum phi_lm Y_lm in H^(1/2)(r=S), define finite partial sums of

    P_S phi(r,theta)=sum phi_lm h_l(r)/h_l(S) Y_lm(theta).

For S<=r<=S+eta, (A1) gives

    |h_l(r)/h_l(S)| <= exp((S+eta)^2) (S/r)^(l+1).

Combining this with (A2) gives a constant C depending on S,eta, but not l,

    |partial_r(h_l(r)/h_l(S))|
       <= C(l+1)(S/r)^(l+1).                           (A3)

The elementary integral

    integral_S^(S+eta) (S/r)^(2l+2) dr <= S/(2l+1)

and harmonic orthogonality now control all three parts of the H^1 norm.
The radial volume factor r^2 is bounded above and below on this collar;
the integrated angular-gradient square of Y_lm is l(l+1). Thus

    ||P_S phi||_(H^1(S<r<S+eta))^2
        <= C sum_(l,m) (l+1)|phi_lm|^2
        <= C' ||phi||_(H^(1/2)(r=S))^2.                (A4)

First this holds for finite sums; applying it to differences proves H^1
convergence for the complete series. Continuity of the trace map gives
trace P_S phi=phi. The limit solves (Delta+1)P_S phi=0 weakly, and its weak
normal derivative on r=S is T phi, by finite-sum integration by parts and
the bound T:H^(1/2)->H^(-1/2). The same construction on every finite
exterior collar is the outgoing spherical Poisson solution. The usual
outgoing Green representation, or its finite-sum limit, identifies its
radiation condition and far field. No initial smoothness of phi is used.

## 2. Why the weak solution is smooth across the artificial sphere

Let u be the H^1 solution on R<r<S of the manuscript's bounded-domain
variational problem with an entire incident field v. Tests supported in
the interior give (Delta+1)u=0 there. Tests with arbitrary outer trace and
zero inner trace give the weak normal identity

    partial_r u = T gamma u + partial_r v - T gamma v
                 on r=S.                             (A5)

Such tests exist by the trace lifting theorem on the annulus, or directly
by a collar lifting. Define outside S

    u_ext = v + P_S(gamma u - gamma v).

Its Dirichlet trace equals gamma u, and (A5) says its derivative in the
same increasing-r direction equals the interior derivative. By (A4),
the two H^1 pieces glue to an H^1 function through the sphere. In the weak
equation their interface terms cancel, so the glued function satisfies
(Delta+1)u=0 distributionally in an open neighborhood of r=S. Interior
elliptic regularity then makes it smooth there. This proves regularity
across the interface without invoking an elliptic boundary theorem for
a nonlocal DtN boundary condition.

Exactly the same argument applies when there is a smooth volume forcing
supported away from S: near S the homogeneous equation and (A5) remain
unchanged. It applies to the deformed-domain pullbacks because their
diffeomorphisms and coefficients equal the identity and those of the
Laplacian in a fixed collar of S.

## 3. Material Taylor coefficients and their regularity

Fix real smooth f,g and the actual radial graph R+epsilon f+epsilon^2 g.
Let F_epsilon be the real diffeomorphism with cutoff used in the main
proof. On the fixed annulus define the complex Hilbert space

    X={u in H^1: gamma_inner u=0}.

The dual in the sesquilinear form is understood as the anti-dual. The
main proof establishes the bounded inverse A_0^(-1):X*->X using (A2),
coercivity after adding twice the mass form, compactness of the mass
map, and uniqueness. The matrices C_epsilon and scalars J_epsilon are
smooth functions of epsilon in every fixed spatial C^m norm. Hence
A_epsilon is smooth in the operator norm X->X*, and, on one sufficiently
small interval where ||A_0^(-1)(A_epsilon-A_0)||<1, so is its inverse.

Write Taylor coefficients, rather than unscaled derivatives, as

    A_epsilon=A_0+epsilon A_1+epsilon^2 A_2+...,
    F_inc(epsilon)=F_0+epsilon F_1,
    u_epsilon=u_0+epsilon u_1+epsilon^2 u_2+O(epsilon^3) in X.

The incident right side is linear. The coefficient equations are exactly

    A_0 u_0=F_0,
    A_0 u_1=F_1-A_1 u_0,
    A_0 u_2=-A_1 u_1-A_2 u_0.                         (A6)

All u_j have zero inner trace. For j>=1 the coefficient operators A_j
are local divergence and mass operators with smooth coefficients
vanishing on a fixed neighborhood of S; they have no outer boundary
term. The base solution u_0 is smooth, by Dirichlet regularity at R and
the gluing argument of Section 2. Assume previous coefficients are smooth.
The volume forcing for the next equation in (A6) is then smooth. Smooth
Dirichlet boundary regularity applies at R. In an outer collar it glues
by Section 2 to its outgoing part plus its incident coefficient, which is
v_0, v_1, or zero according as j=0,1,2. Interior regularity applies at S.
This inductively proves u_0,u_1,u_2 are smooth on the closed annulus.
It also proves their smoothness on a fixed extended collar through S.

This is not an extension of a formal outgoing field inward across the
moving boundary. It constructs derivatives of the actual pulled-back
solution on a fixed domain. The inner boundary always remains the fixed
Dirichlet sphere in (A6).

## 4. The actual remainder in every fixed spatial norm

Set p_epsilon=u_0+epsilon u_1+epsilon^2 u_2 and
e_epsilon=u_epsilon-p_epsilon. Operator Taylor expansion gives
||e_epsilon||_H^1=O(epsilon^3). Let

    L_epsilon u = -div(C_epsilon grad u)-J_epsilon u.

Both u_epsilon and all its exact coefficient equations are homogeneous
in the interior before coefficient expansion. Consequently

    L_epsilon e_epsilon = -L_epsilon p_epsilon,
    gamma_inner e_epsilon=0.                          (A7)

The right side is O(epsilon^3) in H^m of the closed fixed annulus for
every fixed m: the terms of degrees zero, one and two vanish by (A6);
the C_epsilon,J_epsilon Taylor remainders have that order in every fixed
C^(m+2) norm; and p_epsilon has smooth fixed coefficients. The right
side vanishes near S. At S the incident remainder is zero because its
path is linear. Thus e_epsilon has precisely the homogeneous outgoing
condition partial_r e_epsilon=T gamma e_epsilon there.

For nested smooth boundary patches K contained in K' at R, the local
Dirichlet estimate is

    ||e_epsilon||_(H^(m+2)(K))
       <= C_m (||L_epsilon e_epsilon||_(H^m(K'))
                                  +||e_epsilon||_(H^1(K'))).  (A8)

Uniform ellipticity and uniform bounds on the finite number of spatial
coefficient derivatives required for fixed m give a constant C_m
independent of sufficiently small epsilon. Interior patches obey the
corresponding estimate. Near S, first extend the remainder by P_S;
(A4) keeps the extension O(epsilon^3) in H^1, and its equation is
homogeneous across S by Section 2. Interior estimates then give the
same high-order bound there. A finite patch cover and, when necessary,
nested patches for the regularity bootstrap yield

    ||e_epsilon||_(H^m(closed annulus))=O(epsilon^3)

for every fixed m, and hence the same conclusion in every fixed C^m
norm by Sobolev embedding with sufficiently many derivatives. Constants
may depend on m; uniformity in m is neither asserted nor required.

For a real C^2 path in every spatial C^m norm with expansion

    R_epsilon=R+epsilon f+epsilon^2 g+o(epsilon^2),

the cutoff map and the operator coefficients have the corresponding
C^2 Taylor expansions. Their inverse gives o(epsilon^2) in H^1 after
subtracting the degree-two polynomial. The right side of (A7) is then
o(epsilon^2) in each H^m; the same estimates give that remainder in
each fixed C^m. No third parameter derivative is required for this
version. On a small common parameter interval the C^1 spatial norm
ensures the maps remain diffeomorphisms; constants in the estimates
can subsequently depend on the chosen spatial order.

## 5. Eulerian fields, the interpolation term, and far fields

For fixed compact subsets of the open base exterior, the actual field
is defined there for every sufficiently small epsilon. Inverting the
smooth coordinate map and using the preceding strong expansion defines
its Eulerian coefficients U_0,U_1,U_2. They solve (Delta+1)U_j=0 there.
The material-to-Eulerian identities extend them smoothly to r=R. Since
the cutoff equals one near R, the exact degree-two boundary identity is

    U_2 + f partial_r U_1 + g partial_r U_0
                          +(f^2/2)partial_r^2 U_0=0.  (A9)

There are no angular derivatives of f in this formula: the specified
map is a straight radial graph map, not the time flow of a vector field.
The factor 1/2 is required because U_2 denotes the epsilon^2 coefficient.

For the manuscript's linear interpolation, U_1=W_p-U_0, while U_2 is
purely outgoing: near S the coordinate map is the identity and the
incident epsilon^2 coefficient vanishes. At a zero R of j_1,

    partial_r U_0=kappa_R Psi,
    partial_r^2 U_0=-2 kappa_R Psi/R.

Thus (A9) becomes

    U_2+f partial_r W_p+kappa_R Psi(g-f-f^2/R)=0.

The formal real coefficient is h=g-f-f^2/R, or equivalently
g=h+f+f^2/R. Every term in this change is real and smooth. The complete
formal paired-block theorem therefore applies without altering either
the incidence or the full boundary condition at the poles.

Finally gamma(u_epsilon-v_epsilon) on S has the H^(1/2) Taylor expansion.
The far-field map is the bounded linear map

    w -> (1/(4pi)) integral_(|y|=S)
          [w(y) partial_(nu_y) exp(-i hat(x).y)
                        -(T w)(y) exp(-i hat(x).y)] dS_y.

The normal points out of the ball. All hat(x) derivatives of the kernels
are smooth on a compact product; T is bounded H^(1/2)->H^(-1/2).
Sobolev duality proves boundedness into every C^m(S^2). Thus the weak
H^1 Taylor remainder already gives the required far-field O(epsilon^3),
or o(epsilon^2) for C^2 paths. Strong regularity is needed separately to
justify (A9), not to upgrade the far-field topology.

These steps justify the physical realization and necessity in the
three-way equivalence. They do not prove that its coefficient condition
holds, a nonlinear equal-data family exists, or the coefficient-one
plane endpoint can be reached.

```


# Complete accompanying file: proof.md

```text
# The full paired second-order block and the remaining scalar range condition

Complete author candidate. Original fixed-plane obstacle uniqueness remains
unresolved. This theorem concerns exact outgoing Taylor equations at the
specified auxiliary complex dipole base, not an exact nonlinear family.

## 1. Statement and conventions

Let a,b be the first two positive zeros of j_1, with
4493/1000<a<4494/1000 and 7725/1000<b<7726/1000. Put

    h_l=j_l+i y_l, tau_l=h_l(b)/h_l(a), kappa_R=j_1'(R),
    t=theta_z, s=sqrt(1-t^2), Psi=theta_x+i theta_y=s e^(i phi).

For an entire function F write F#(t)=overline(F(overline(t))). All
conjugations on the real interval are restrictions of this operation.
The outgoing convention is exp(ir)/r. Fix any entire functions A_R,B_R,
M_R, R=a,b, and the smooth complete spherical loads

    Q_R(theta)=bar(Psi) A_R(t)+Psi M_R(t)+Psi^3 B_R(t).       (1)

We seek a C-infinity outgoing Helmholtz field Z on r>=a and real smooth
h_a,h_b on the complete sphere satisfying

    Z(R theta)+Q_R(theta)+kappa_R Psi(theta)h_R(theta)=0.     (2)

Write M_R=sum_(l>=1) m_R,l P_l'(t) and q_R,l=Im m_R,l. Define

    C_l=[Re(tau_l)q_a,l-q_b,l]/Im(tau_l), l>=2.              (3)

The denominators in (3) are nonzero, as proved below. A sequence is
rapidly decreasing if sup_l (1+l)^N |c_l|<infinity for every integer N>=0.

**Theorem.** Equation (2) has a solution if and only if

    q_b,1=tau_1 q_a,1, and (C_l)_(l>=2) is rapidly decreasing. (4)

All solutions need not be classified to assert this equivalence. The
paired sectors m=-1 and m=3 always have a unique outgoing solution within
those sectors, with entire angular traces, for every pair of entire
A_R,B_R. Thus (4) is the complete formal second-order range condition,
not just a condition on the central angular sector. The proof includes
the full infinite paired operator, the two lowest rows and both poles.

For the specified plane-generated first-order field of continuation006,
the loads f_R partial_r W_p have form (1). Its complete construction is
provided as an explicit dependency when applying this theorem. The real
scalar condition in (4) is automatic by its exact shell flux identity.
No assertion that the actual sequence (3) decays is made. In particular
this theorem establishes neither an exact nonzero-parameter family nor
continuation to coefficient-one plane incidence.

## 2. Angular coefficients and a complete triangular identity

Set T_l=sP_l' for l>=1 and H_l=s^3P_l''' for l>=3. These are the real
amplitudes of unnormalized spherical harmonics with azimuthal orders one
and three, respectively. Differentiating the Legendre equation and using
the derivative and three-term recurrences gives, for every l>=3,

    H_l=-(l-1)(l-2)T_l
            +4 sum_(1<=j<l, j=l mod2)(2j+1)T_j.           (5)

Here is the polynomial calculation. The differentiated equation is
(1-t^2)P_l'''=4tP_l''-(l-1)(l+2)P_l'. Differentiating
tP_l'=lP_l+P_(l-1)' gives tP_l''=(l-1)P_l'+P_(l-1)''.
Finally P_(l-1)'=sum_(0<=j<=l-2, j=l mod2)(2j+1)P_j,
and differentiation eliminates j=0. Substitution and multiplication
by s prove (5). No finite-degree extrapolation is used.

Let E be the resulting coefficient map, from indices l>=3 to j>=1:

    (EY)_j=-(j-1)(j-2)Y_j+4(2j+1) sum_(l>j,l=j mod2)Y_l,   (6)

where Y_1=Y_2=0. All sums below are absolutely convergent.

Every entire function F has a unique P_l' expansion with coefficients
decreasing faster than every geometric sequence. To see this directly,
orthogonality with weight 1-t^2 gives squared norm 2l(l+1)/(2l+1).
For any fixed R>2, Cauchy's estimate bounds the error of its degree l-2
Taylor polynomial on [-1,1] by a constant times R^(-l+1). That polynomial
is orthogonal to P_l'; the coefficient of the error is bounded by its
supremum times a polynomial in l, using |P_l'|<=l(l+1)/2. Since R is
arbitrary, the asserted coefficient decrease follows. Uniqueness follows
from this orthogonality and polynomial density. Conversely such a
coefficient sequence converges with all derivatives on every complex
compact set, by the explicit finite polynomial formula for P_l.

## 3. Exact reduction of the paired problem

Discard the m=1 term temporarily. On the sphere write

    F_R(t)=A_R(t)-(1-t^2)B_R#(t)=sum_(j>=1) f_R,j P_j'(t).

The paired outgoing ansatz is

    Z_pair=e^(-i phi) sum_(l>=1) X_l h_l(r)/h_l(a) T_l(t)
                +e^(3i phi) sum_(l>=3) Y_l h_l(r)/h_l(a) H_l(t).  (7)

Reality of (Z_pair+bar(Psi)A_R+Psi^3B_R)/Psi on the punctured sphere is
equivalent to equality of its two amplitudes after conjugation. At a
this says X=E bar(Y)-f_a. At b it says

    diag(tau)X-E diag(bar(tau))bar(Y)=-f_b.

Taking the conjugate after eliminating X gives the exact equation

    [E diag(tau)-diag(bar(tau))E]Y
                    =bar(f_b)-diag(bar(tau))bar(f_a)=D.     (8)

Set, for j>=1,

    delta_j=tau_j-bar(tau_j),
    d_j=(j-1)(j-2)/(4(2j+1)) for j>=3, and d_1=d_2=0,
    R_j=D_j/[4(2j+1)].

For j>=3 define e_j=tau_j-bar(tau_(j-2)),
q_j=(R_(j-2)-R_j)/e_j, and S_j=sum_(l>=j,l=j mod2)Y_l.
Then Y_j=S_j-S_(j+2). The normalized operator is

    (HS)_j=[1+d_j delta_j/e_j+d_(j-2)delta_(j-2)/e_j]S_j
       -[d_(j-2)delta_(j-2)/e_j]S_(j-2)
       -[(1+d_j)delta_j/e_j]S_(j+2), j>=3.                (9)

The nonexistent S_1,S_2 coefficients are zero. The residual of row j
of (8), divided by 4(2j+1), is

    L_j=sum_(l>j,l=j mod2)(tau_l-bar(tau_j))Y_l
                              -d_j delta_j Y_j-R_j.

Direct substitution proves

    L_(j-2)-L_j=e_j(HS)_j-(R_(j-2)-R_j), j>=3.           (10)

Consequently HS=q and L_j->0 recover every original row, including
j=1 and j=2. We now prove every denominator is nonzero and H is invertible
on l-infinity; these are facts about this new operator, not an import
of the previous m=0/2 finite matrix check.

## 4. All-order estimates and a new finite certificate

Write xi=a/b, D_l=(2l-1)!! and E_l=(2l+1)!!. The exact spherical identity

    |h_l(z)|^2=sum_(m=0)^l
      (2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!] z^(-2m-2)         (11)

implies for real z>0

    D_l z^(-l-1)<=|h_l(z)|
            <=D_l z^(-l-1) exp(z^2/(l+1)).               (12)

Indeed divide by the last positive term in (11). With p=l-m, the ratio
to the preceding normalized term is
2(l-p+1)z^2/[p(2l-2p+1)(2l-p+1)]<=2z^2/[p(l+1)].
The resulting exponential sum proves (12). Formula (11) is DLMF
10.49.17–18, and can also be obtained by multiplying the finite outgoing
polynomial in DLMF10.49.6 by its conjugate; both conventions use h=j+iy.
Primary source: https://dlmf.nist.gov/10.49#iv .

Also |j_l(z)|<=z^l/E_l. For a direct proof use
j_l(z)=z^l/(2^(l+1)l!) integral_(-1)^1 exp(izv)(1-v^2)^l dv;
its series verifies the spherical Bessel equation and leading term,
and taking absolute values and the beta integral gives the bound.

Let H_l^*=8^(2l+1)/(D_l E_l). Since 4<a<5, 7<b<8 and xi<3/5,
for j>=128 the preceding estimates give

    |tau_j|/|tau_(j-2)|
       <=(3/5)^2 exp(64/(j+1)+25/(j-1))<3/4,
    |e_j|>xi^(j-1)/5,                                   (13)
    |delta_j/e_j|<15 H_j^*,
    |delta_(j-2)/e_j|<40 H_(j-2)^*.                       (14)

For details, the lower bound for |tau_(j-2)| is
xi^(j-1)exp(-25/(j-1))>4xi^(j-1)/5. Further, for l>=126,

    |delta_l|<=2[|j_l(b)|/|h_l(a)|
                      +|j_l(a)||h_l(b)|/|h_l(a)|^2]
       <=2xi^(l+1)H_l^*[1+xi^(2l+1)exp(64/(l+1))]
       <=8xi^(l+1)H_l^*.

Combining this with (13) and xi<3/5 yields (14). All elementary
exponential constants at the smallest indices are strictly checked
by the certificate; the displayed bounds improve with larger indices.

Since 0<=d_j<=j/4, each row j>=128 of H-I has sum of absolute values
at most

    15(1+j/2)H_j^*+20(j-2)H_(j-2)^* <=30j H_(j-2)^*.     (15)

Here H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)], so jH_(j-2)^*
decreases for j>=130.

The NEW program certify_outer_m13.py uses 768-bit Arb/Acb ball arithmetic.
It brackets both roots by exact rational endpoint signs, checks the
nonzero derivative on each initial interval, refines by320 bisections,
and evaluates exact spherical Hankel recurrences on those entire boxes.
It checks e_j!=0 for all j=3,...,130. It builds the two NEW64 by64
principal matrices of (9) on3,5,...,129 and4,6,...,130. Each verified
inverse has every absolute row sum<1000. Every row enclosure is saved
in outer_m13_certificate.json. This actual run passed. The certificate
is a carrying finite computation for precisely (9), not evidence
for a different operator. Its source/provenance is separately recorded.

Let H_0 be these two principal blocks and the identity on the remaining
indices. By (15) all omitted tail rows, now j>=131, have norm less than

    30*130*H_128^* <10^(-200).                            (16)

The only additional entries are finite-to-tail upper entries in rows129
and130. Their bounds15(1+j/4)H_j^* are also below (16). The certificate
checks (16) with exact rational arithmetic. Therefore

    ||H-H_0||_(infinity->infinity)<10^(-200),
    ||H_0^(-1)||<1000,
    ||H_0^(-1)(H-H_0)||<10^(-197)<1/2.

The convergent Neumann series proves that the full H is invertible with
||H^(-1)||<2000. The estimates also prove the previously unverified
nonzero e_j for all j>130.

## 5. Reconstruction and the poles

The entire functions F_R give supergeometrically decreasing f_R,j.
The transfer tau_j is geometrically bounded, and (13) divides by only
a geometric quantity. Thus q is bounded and supergeometrically decreasing.
For S=H^(-1)q, the tail rows and (15) yield

    |S_j|<=|q_j|+30jH_(j-2)^*||S||_infinity.

This proves supergeometric decrease of S and Y=S_j-S_(j+2). Their
parity sums telescope absolutely. The map E in (6), its conjugation and
f_a preserve this decrease, so X=Ebar(Y)-f_a does as well. The original
residuals L_j tend to zero, and (10) now proves every row of (8).

Series (7) converges with every derivative on compact subsets of r>=a.
Radial Hankel quotients and fixed radial derivatives have at most
geometric times polynomial growth in l on each such compact set,
by (12) and h_l'=h_(l-1)-(l+1)h_l/r. Smoothness in Cartesian angular
coordinates follows from the spherical harmonic polynomials, rather
than singular polar coordinates. Identify this series with the unique
outgoing exterior solution of its smooth inner-sphere trace, mode by
mode. This proves the Sommerfeld condition without interchanging an
infinite series with a nonuniform infinity limit.

Let V_R(t)=sum_(l>=3) [h_l(R)/h_l(a)]Y_l P_l'''(t)+B_R(t), an entire
function. Equation (8) says that the complete m=-1 amplitude of Z+Q
is s^3 V_R# and its m=3 amplitude is s^3 V_R. In Cartesian variables,

    Z_pair+bar(Psi)A_R+Psi^3B_R
         =bar(Psi)|Psi|^2 V_R#+Psi^3 V_R
         =2Psi Re(Psi^2 V_R).

Thus h_R,pair=-2Re(Psi^2 V_R)/kappa_R is real analytic on the entire
sphere, including both poles. This verifies all of (2) for the pair.
Uniqueness within those two outgoing sectors follows by applying the
invertible homogeneous system to the coefficients of a smooth zero-load
solution. Their rapid decrease makes S bounded, so Y=0, and then X=0.

## 6. The central block, with all its denominators checked

The central outgoing series has coefficients c_l at r=a:

    Z_1=e^(i phi) sum_(l>=1)c_l h_l(r)/h_l(a)T_l(t).

Reality of (Z_1+Psi M_R)/Psi gives exactly

    Im c_l=-q_a,l,   Im(tau_l c_l)=-q_b,l.                (17)

The numbers h_l(a),h_l(b) are nonzero by (11). Since j_1(a)=j_1(b)=0,
tau_1=y_1(b)/y_1(a) is nonzero real. For l>=2, Im tau_l cannot vanish.
If it did, the real radial function
j_l(r)y_l(a)-y_l(r)j_l(a) would vanish at both a,b and would be nonzero
by the spherical Wronskian j_l y_l'-j_l' y_l=1/r^2. With psi=r times
this function, it would solve -psi''+l(l+1)psi/r^2=psi with Dirichlet
endpoints. On the other hand phi=-rj_1(r)>0 for a<r<b, because a,b
are consecutive roots, and integration by parts gives

    integral (|v'|^2+(2/r^2-1)|v|^2)
                      =integral phi^2 |(v/phi)'|^2>=0

for compactly supported v, hence a nonnegative left side for every
H_0^1 function by density. Adding [l(l+1)-2]integral|v|^2/r^2 is
strictly positive for nonzero v. This contradicts the purported
eigenfunction. The Wronskian follows from the Bessel equation and the
initial small-r terms, or DLMF10.50.1 with the same h convention.

Solving (17) for l>=2 gives c_l=C_l-iq_a,l with C_l from (3).
At l=1, solvability is exactly the scalar equation in (4), and Re c_1
is arbitrary. Smooth spherical traces have rapidly decreasing harmonic
coefficients after these polynomial normalizations. Conversely rapidly
decreasing c_l yield smooth outgoing data and solution on r>=a. Because
the q_a,l are supergeometrically decreasing, this is equivalent to
rapid decrease of C_l. The quotient of the central trace by Psi is
the rapidly convergent series sum c_l P_l' plus M_R, with every real
t derivative convergent up to t=+-1; it defines a smooth zonal function
on the whole sphere. Condition (17) makes it real there. Therefore
h_R,1=-(Z_1+Psi M_R)/(kappa_R Psi), interpreted by this smooth series,
is well defined at the poles.

For necessity in a general solution of (2), take Fourier coefficients
in phi. The m=1 component of Psi times a real smooth h is Psi times
the real m=0 component of h, so (17) and the rapid coefficient condition
are forced even if other sectors are present. For sufficiency add the
central solution just constructed to the paired solution of Sections3–5.
There is no remaining forcing in other sectors. This proves the theorem.

## 7. Application to the actual specified first-order field

For the full plane-generated first-order field W_p and real velocity
of continuation006, write its exact boundary quantities as

    f_R=-(Psi K_R+bar(Psi)K_R#)/kappa_R,
    partial_r W_p=P_R(t)+Psi^2 L_R(t),                    (18)

where K_R,L_R,P_R are entire by its complete coefficient and convergence
proof. Multiplication, without any truncated angular projection, gives

    f_R partial_r W_p=bar(Psi)A_R+Psi M_R+Psi^3B_R,
    A_R=-K_R# P_R/kappa_R,
    B_R=-K_R L_R/kappa_R,
    M_R=-[K_RP_R+(1-t^2)K_R#L_R]/kappa_R.                (19)

Thus this is an instance of (1), with no assumed analyticity beyond
the already explicitly constructed first-order field. On each sphere
W_p=-kappa_R Psi f_R. Its conserved current in the annulus gives

    Im integral bar(Psi)[b^2 kappa_b Q_b-a^2 kappa_a Q_a]dOmega=0.

Only the l=1 part of M_R contributes. Moreover kappa_R=j_0(R) and,
at a zero of j_1, y_1(R)kappa_R=-1/R^2 (substitute sin R=R cos R
in the elementary formulas). Hence
tau_1=a^2 kappa_a/(b^2 kappa_b), proving exactly the scalar equation
in (4). This does not address rapid decrease of (3).

For a radial Taylor graph R+epsilon f_R+epsilon^2 g_R and field
U_0+epsilon W_p+epsilon^2 Z, the boundary Taylor equation is (2)
with h_R=g_R-f_R^2/R, because j_1''(R)=-2kappa_R/R.
For the desired interpolating incidence (1-epsilon)U_0+epsilon exp(iz),
replace W_p by W_p-U_0; its Q changes by -kappa_R Psi f_R. This is
absorbed by replacing h_R by h_R+f_R, without changing Z or (3).
The m=0/2 terms produced by this replacement are therefore accounted for,
not discarded by the three-sector notation of (1).

The theorem is about complete smooth outgoing formal Taylor equations.
It is a necessary condition for any sufficiently differentiable exact
equal-data continuation through the specified first derivative. No
convergence of a Taylor series, existence of a nonlinear same-data family,
or actual rapid decrease/nondecrease of the central C_l is asserted.

## 8. Evidence boundary

The finite root/inverse result is the new actual Arb certificate. Sections
2–6 supply its analytic infinite tail, reconstruction and complete scope.
The application uses the complete frozen first-order proof, code and
certificate, supplied in the verifier input; an old correct verdict is
not a premise. No Lean formalization, original uniqueness proof, or exact
distinct physical same-data obstacle pair is claimed by this candidate.


# Complete accompanying file: certify_outer_m13.py

```python
"""Rigorous NEW m=-1/3 paired-block certificate, with a separate all-tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"outer_m13_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq((j-1)*(j-2),4*(2*j+1)) if j>=3 else fmpq(0) for j in range(132)]
blocks=[]
for start,last in ((3,129),(4,130)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"NEW paired m=-1/3 finite inverse: indices3..129 and4..130, d_j=(j-1)(j-2)/(4(2j+1)); requires complete written all-tail and pole proof.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: outer_m13_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[4.76012137354204753544523541941629296717811669491053499269366899568061035865977344545734404031583 +/- 2.35e-96]",
        "[2.275614965119648047346215241207197875314824288050212613153982528997928941302826686885908110948029 +/- 8.15e-97]",
        "[1.531172813662909603360118171527083351781108664388226012357686208394628530786995261410801959680861 +/- 7.74e-97]",
        "[1.334083497218135657044176323541123898892356220868561013060080657628419907247005376866655065686631 +/- 6.28e-97]",
        "[1.176679018237768966002285412363982940416393964808159973811924910248755041115054664503306382622433 +/- 9.51e-97]",
        "[1.011365327436712138736681080233868609714144741806508129653184839777331619068774156175491820395107 +/- 6.61e-97]",
        "[1.000190190694399492467658259058200438482196410245359730223344637941922366224502702229357738343675 +/- 6.84e-97]",
        "[1.00000161757507040610477021341830516636022170471413204341035421521542758686874459733908221504783 +/- 1.95e-96]",
        "[1.00000000734946544238123590881029216777803680750619969484043464176945163704787268306801942882731 +/- 4.37e-96]",
        "[1.00000000001951686135336364647755454034085811957297296035065964358892480690583809956586860492652 +/- 5.89e-96]",
        "[1.00000000000003249533950737311686757338337305252798377156428631791897083240572122516609733998705 +/- 5.54e-96]",
        "[1.00000000000000003576542050302773727523887663639985415301210940214203706571610795831833593015973 +/- 6.18e-96]",
        "[1.00000000000000000002712415399536063793324273609192550865628732626471324697217743553328547612918 +/- 3.64e-96]",
        "[1.00000000000000000000001465784640393882529764332620180596287191785362160396267430407009802202096 +/- 5.94e-96]",
        "[1.00000000000000000000000000580313674691771207497633314050157368248561692163654026638507458529168 +/- 6.01e-96]",
        "[1.00000000000000000000000000000172304362432093855359643831088946842576802896108049456045351006595 +/- 7.62e-96]",
        "[1.00000000000000000000000000000000039143845808845904536780463264141753687393157906234166213030099 +/- 7.93e-96]",
        "[1.0000000000000000000000000000000000000692297791175287953102304182512421966097315545908127077064 +/- 5.31e-95]",
        "[1.0000000000000000000000000000000000000000096777208273335778188725198923671864623997811327871604 +/- 5.17e-95]",
        "[1.0000000000000000000000000000000000000000000010837312424931974579575237371304412734623661824566 +/- 4.37e-95]",
        "[1.0000000000000000000000000000000000000000000000000983819930494785712256092104407902720818465555 +/- 5.54e-95]",
        "[1.0000000000000000000000000000000000000000000000000000073180244382369124164853558482541658107168 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000004503370846890599006218965673905667197 +/- 4.13e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000231279273112780897586203264588425 +/- 2.68e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000009991757278223347571545850167 +/- 2.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000365771348746178342677920 +/- 2.35e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000011421908988562434446 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000306126026304200 +/- 2.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000007082139389 +/- 6.37e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000142175 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003 +/- 6.54e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.06e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.25e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.44e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.54e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.83e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.32e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.42e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.81e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.91e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.01e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.11e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.72e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.43e-95]"
      ]
    },
    {
      "first_index": 4,
      "last_index": 130,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.08185213030006383392497090601536412964299252215001893099095822157384916355882184936072108599611 +/- 4.70e-96]",
        "[1.813168936293967685852074714248913448791397653646935779947115374503210477759241549284311924931491 +/- 9.02e-97]",
        "[1.379410193741815760787095839315961518002172566649374977307437783853009443624209345579859419250992 +/- 8.10e-97]",
        "[1.294683222968759365660353687533871321372704312202905299685992175853202264124955361857544429589801 +/- 7.82e-97]",
        "[1.058022029802877241438197829737957036723699026945593809496800621535628197937912386974775625360520 +/- 5.39e-97]",
        "[1.00160840200163795732906916658421230788504212470227220409105932717501245863991279971177525261538 +/- 3.11e-96]",
        "[1.00001907227296873451166448606262580272156736102361850004951755594027458307811295866307352546924 +/- 4.99e-96]",
        "[1.00000011722321080500524482193671962408806720324449713758262494098607692460588645267451111694890 +/- 1.73e-96]",
        "[1.00000000040305585249804858878140832871495538379440071035496836045435187359012875995175265952204 +/- 1.86e-96]",
        "[1.00000000000084116870321025685937409430022658790690604067494086883149540433185438340434650036824 +/- 2.28e-96]",
        "[1.00000000000000113211950959281628675284591856222600170425071777625789859890349578519876746910778 +/- 6.41e-96]",
        "[1.00000000000000000102955583265398272542734669959002631453496005290679070272050708767722126560120 +/- 7.10e-96]",
        "[1.00000000000000000000065660842313208868724004342535419114250476993303870002773296138161307562618 +/- 8.56e-96]",
        "[1.00000000000000000000000030274906430836431177932243152798899700445742144245962600531666845928979 +/- 6.85e-96]",
        "[1.0000000000000000000000000001035203508145425105199264394862863263405459691538657121983662991094 +/- 4.93e-95]",
        "[1.00000000000000000000000000000002682367574418471548439011083855548686444219055078823721982991992 +/- 6.77e-96]",
        "[1.0000000000000000000000000000000000053658537949412954498527971453512782132308027391058044110721 +/- 1.07e-95]",
        "[1.0000000000000000000000000000000000000008422125298713488274505796623738353999713906759545605651 +/- 1.05e-95]",
        "[1.00000000000000000000000000000000000000000010520866874778427226809743603417941526644586536531718 +/- 9.42e-96]",
        "[1.0000000000000000000000000000000000000000000000105928156714598728787032731225260292237091671067 +/- 1.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000008693566623575991720584653360551739409467900 +/- 2.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000587505894585661595917028018389617185784 +/- 1.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000032993793593051715264074366355474378 +/- 3.17e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000001552645475383368691534529139933 +/- 1.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000061692323798601831884512102 +/- 4.83e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000002084164911658835391653 +/- 3.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000060249935217980862 +/- 3.67e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001499244211358 +/- 3.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000032289214 +/- 2.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000605 +/- 1.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.11e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.39e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.49e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.68e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.78e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.88e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 2.97e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.07e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.17e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.27e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.37e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.56e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 3.96e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.06e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.16e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.26e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.46e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.56e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.67e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.77e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.87e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.97e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.07e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.17e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "NEW paired m=-1/3 finite inverse: indices3..129 and4..130, d_j=(j-1)(j-2)/(4(2j+1)); requires complete written all-tail and pole proof.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md

```text
# A genuinely complex spherical base admits the full plane-wave first-order direction

Complete author candidate, including a finite Arb certificate and an analytic
infinite-tail proof. No native verifier was called by this author.
This is a statement about first derivatives, not an exact nonlinear equal-data
family and not a counterexample to single-plane inverse-obstacle uniqueness.

## 1. Exact statement

First set k=1 and d=e_z. Let a and b be the unique roots of
sin r−r cos r in, respectively,

    4493/1000 < a < 4494/1000,
    7725/1000 < b < 7726/1000.                 (1.1)

The root isolation and uniqueness are included in the certificate below.
They are positive simple zeros of j_1. Write

    Ψ(θ)=θ_x+iθ_y,  U_0(x)=j_1(r)Ψ(θ).

This is the entire Herglotz incident field with density
(ω_x+iω_y)/(4πi) on S². Its scattered field for either ball B_a or B_b
is exactly zero, since U_0 vanishes on both complete spheres.
Set κ_R=j_1'(R), R=a,b; these are nonzero real numbers.

**Theorem C.** There exist real analytic, real-valued normal velocities
f_a,f_b on S² such that, for the actual obstacles

    D_ε={rθ:0≤r<a+εf_a(θ)},
    H_ε={rθ:0≤r<b+εf_b(θ)}

and the common incident field

    v_ε=(1−ε)U_0+ε exp(ix_z),                 (1.2)

the two physical scattered far fields have equal derivatives at ε=0.
In particular their difference is o(ε) in the usual smooth far-field
topology. For sufficiently small real ε the obstacles are smooth,
bounded, strictly nested and have connected exteriors.

The velocities are valid at both polar zeros of Ψ, with no division
singularity; in fact f_a=f_b=0 at those poles. All angular degrees in the
incident plane and outgoing correction are included.

For any prescribed k>0 and d∈S², rotation and x↦kx give the same theorem
with radii a/k,b/k and physical velocities f_a/k,f_b/k. The coefficient
of the plane at the target endpoint ε=1 is one. **No continuation to
ε=1, and no exact far-field equality for ε≠0, is proved.**

## 2. The exact first-order physical boundary problem

For real normal speed f_R, the Eulerian derivative of the physical total
field obeys the complete Dirichlet equation

    W(Rθ)=−κ_R f_R(θ)Ψ(θ).                   (2.1)

For the incident path (1.2) it must have the form

    W=exp(ix_z)+V−U_0,

where V is outgoing and homogeneous Helmholtz outside B_a. If a common
V satisfies (2.1) on both spheres, uniqueness of the exterior Dirichlet
problem identifies V with both physical scattered-field derivatives.
Their full far-field derivatives therefore agree.

This characterization is the sound-soft domain derivative: differentiating
U_ε((R+εf_R)θ)=0 gives (2.1). The physical differentiability and outgoing
property follow from the fixed-domain variational proof of Kirsch,
Theorem 2.1, with the linear incident perturbation added. Smooth
Herglotz incident data are obtained by integration of the same formula.
The paper treats real C² deformations in dimension three; the analytic
velocities constructed here satisfy that requirement.
[Primary full text, pp. 83–87](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).

Since U_0=0 on both spheres, we first construct

    W_p=exp(ix_z)+V

with the boundary values in (2.1). Then W=W_p−U_0 has exactly those same
boundary values and the correct incident derivative for (1.2).

## 3. A complete smooth azimuthal ansatz

Put t=θ_z=cos θ and let φ be azimuth away from the poles. Define

    Q_l(t)=(1−t²)P_l''(t), l≥2.

Then Q_l(t)e^(2iφ) is the smooth spherical harmonic of degree l and
azimuthal order two, in an unnormalized convention. We seek

    V(r,θ)=Σ_(l≥0) X_l [h_l(r)/h_l(a)] P_l(t)
           +e^(2iφ) Σ_(l≥2) Y_l [h_l(r)/h_l(a)] Q_l(t),       (3.1)

where h_l=j_l+i y_l is outgoing. Convergence with every derivative will
be proved, not assumed. No other azimuthal sectors are required.

For a function W_p=W_0(t)+e^(2iφ)W_2(t), the identity

    W_0(t)=conjugate(W_2(t))                 (3.2)

at a sphere is sufficient for the real-phase boundary condition. We
will also establish the required polar vanishing, rather than infer
smoothness from (3.2) alone.

Let B be the infinite triangular coefficient matrix in the identity

    Q_l=−l(l−1)P_l
          +2Σ_(0≤j<l, j≡l mod 2)(2j+1)P_j.                (3.3)

Thus

    (BY)_j=−j(j−1)Y_j
              +2(2j+1)Σ_(l>j, l≡j mod 2)Y_l,             (3.4)

with Y_0=Y_1=0. Identity (3.3) follows from the Legendre differential
equation and the telescoping derivative identity
P_l'=Σ_(j<l, l−j odd)(2j+1)P_j. The latter follows by telescoping
P'_(j+1)−P'_(j−1)=(2j+1)P_j; inserting
tP_j=((j+1)P_(j+1)+jP_(j−1))/(2j+1) proves (3.3), including its
top coefficient. Hence this angular multiplication identity is valid
at all degrees, not merely at the tested truncations.

Use

    p_l(R)=(2l+1)i^l j_l(R),
    d_l(R)=conjugate(p_l(R))=(2l+1)(−i)^l j_l(R),
    τ_l=h_l(b)/h_l(a).

The incident plane has coefficients p_l(R). At r=a, (3.2) is achieved
exactly by

    X_l=conjugate((BY)_l)−p_l(a).            (3.5)

The same condition at r=b is then equivalent to the infinite system

    [B diag(τ)−diag(conjugate(τ)) B]Y
          =d(b)−diag(conjugate(τ))d(a).     (3.6)

These are complex equations for Y; the real shape velocities will be
recovered from the resulting full boundary traces.

## 4. Exact reduction to a tridiagonal infinite operator

Set

    δ_j=τ_j−conjugate(τ_j),
    d_j^*=j(j−1)/(2(2j+1)),
    R_j=[d_j(b)−conjugate(τ_j)d_j(a)]/[2(2j+1)].

The symbol d_j^* is a real scalar and is distinct from the incident
coefficient d_j(R).

Introduce tail sums and their inverse relation

    S_j=Σ_(l≥j, l≡j mod 2)Y_l,  j≥2,
    Y_j=S_j−S_(j+2).                         (4.1)

For j≥2 put

    e_j=τ_j−conjugate(τ_(j−2)),
    q_j=(R_(j−2)−R_j)/e_j.                  (4.2)

Every e_j is nonzero, by the finite certificate for j≤129 and the
analytic estimate below for j≥128.

Define H on the sequences indexed by j≥2, with two parity blocks, by

    (HS)_j =
      [1+d_j^*δ_j/e_j+d_(j−2)^*δ_(j−2)/e_j]S_j
      −[d_(j−2)^*δ_(j−2)/e_j]S_(j−2)
      −[(1+d_j^*)δ_j/e_j]S_(j+2).           (4.3)

The term with S_0 or S_1 is absent because d_0^*=d_1^*=0. We solve

    HS=q.                                   (4.4)

Here is an algebraic verification of the reduction. Divide row j of
(3.6) by 2(2j+1), and denote its residual by

    L_j=Σ_(l>j, l≡j mod 2)(τ_l−conjugate(τ_j))Y_l
             −d_j^*δ_jY_j−R_j.

Substituting (4.1) directly gives

    L_(j−2)−L_j=e_j(HS)_j−(R_(j−2)−R_j).   (4.5)

Thus (4.4), together with L_j→0, implies every row of (3.6), including
rows zero and one. The decay proving this limit is supplied below.
No low-degree boundary equations are discarded.

## 5. Uniform all-order Hankel estimates

For real z>0 let D_l=(2l−1)!! and E_l=(2l+1)!!. We use

    D_l z^(−l−1) ≤ |h_l(z)|
          ≤ D_l z^(−l−1) exp(z²/(l+1)).     (5.1)

For completeness, the exact positive-coefficient identity is

    |h_l(z)|²=Σ_(m=0)^l
      [(2m)!(l+m)!/(2^(2m)(m!)²(l−m)!)] z^(−2m−2).         (5.2)

It is the elementary spherical-function identity in NIST DLMF
10.49.17–18. The m=l summand is D_l²z^(−2l−2).
After dividing by that leading summand and writing p=l−m, successive
positive terms have ratio

    2(l−p+1)z² /
      [p(2l−2p+1)(2l−p+1)] ≤ 2z²/[p(l+1)].

Their sum lies between 1 and exp(2z²/(l+1)), proving (5.1).
[Exact primary identity](https://dlmf.nist.gov/10.49.E18).

We also use

    |j_l(z)|≤z^l/E_l  for real z>0.          (5.3)

Indeed the integral

    j_l(z)=z^l/(2^(l+1)l!) ∫_(-1)^1 exp(izs)(1−s²)^l ds

is obtained by expanding the exponential and evaluating the elementary
beta integrals. The absolute value of the exponential is one, and the
integral of the weight gives (5.3). This argument also establishes that
the bound holds at every order.

Put q=a/b, so 0<q<3/5, and

    H_l^*=8^(2l+1)/(D_l E_l).                (5.4)

This H_l^* is a scalar bound, not the operator H. Since 4<a<5 and
7<b<8, (5.1) gives, for j≥128,

    |τ_j|/|τ_(j−2)|
      ≤q² exp(64/(j+1)+25/(j−1)) <3/4.

The last inequality follows at j=128 and improves thereafter; the
certificate verifies its strict numerical constant with Arb. Also
exp(−25/127)>4/5. It follows that

    |e_j|≥|τ_(j−2)|−|τ_j| > q^(j−1)/5.      (5.5)

For l≥126, using h=j+iy and real j,y,

    |δ_l|=2|Im(h_l(b)/h_l(a))|
      ≤2[ |j_l(b)|/|h_l(a)|
                + |j_l(a)||h_l(b)|/|h_l(a)|² ]
      ≤2q^(l+1)H_l^* [1+q^(2l+1)exp(64/(l+1))]
      ≤8q^(l+1)H_l^*.                       (5.6)

The last constant is deliberately loose; exp(64/127)<2.
Combining (5.5)–(5.6), for j≥128,

    |δ_j/e_j| <15H_j^*,
    |δ_(j−2)/e_j| <40H_(j−2)^*.             (5.7)

Since 0≤d_j^*≤j/4, the sum of the absolute values in row j of H−I
is at most

    15(1+j/2)H_j^*+20(j−2)H_(j−2)^*
      ≤30j H_(j−2)^*.                       (5.8)

Finally

    H_(l+1)^*/H_l^*=64/[(2l+1)(2l+3)].       (5.9)

Thus jH_(j−2)^* decreases for j≥130. These are bounds for the entire
infinite tail, with no truncated-spectrum inference.

## 6. Finite certified blocks and the infinite inverse

Let F consist of the even indices 2,4,...,128 and odd indices
3,5,...,129. Let H_F be the two corresponding 64 by 64 principal
blocks of (4.3). Define H_0 to act as H_F on F and as the identity
on all remaining indices.

The accompanying program certify_complex_dipole.py uses 768-bit
Arb/Acb ball arithmetic. It does the following finite checks:

1. It brackets the unique a,b in (1.1), proving opposite endpoint signs
   and a fixed nonzero derivative sign for sin r−r cos r. It refines
   each bracket by 320 exact rational bisections. The resulting root
   intervals have width below 10^−99.
2. On those entire intervals it computes h_l by its exact two-term
   initial formulas and the three-term recurrence. It verifies e_j≠0
   for j=2,...,129.
3. It constructs both matrices H_F and obtains verified ball enclosures
   for their inverses. Every row sum of absolute inverse entries is
   strictly below 1000. Thus ||H_0^−1||_(∞→∞)<1000.
4. It verifies the elementary exponential constants used above and the
   exact rational inequality

       30·130·H_128^* < 10^−200.             (6.1)

The actual run completed with status PASS. Its root intervals, all
128 inverse row-sum enclosures and the stated bounds are saved in
complex_dipole_certificate.json. This certified finite computation,
together with Sections 5–7, is a premise of this computer-assisted
proof. The exploratory NumPy calculations are not premises.

By (5.8), all tail rows j≥130 of H−H_0 have row sum at most the
left side of (6.1). The only additional entries are the omitted
finite-to-tail upper entries in rows 128 and 129. By (5.7) their
magnitudes are at most 15(1+j/4)H_j^*, also below (6.1).
Therefore

    ||H−H_0||_(∞→∞)<10^−200,
    ||H_0^−1(H−H_0)||<10^−197<1/2.          (6.2)

The ordinary convergent Neumann series on ℓ∞ proves that the full
infinite H is invertible, with ||H^−1||<2000.
The certificate proves a finite inverse; (6.2) is the explicit bridge
from it to the infinite problem.

## 7. The solution and all angular derivatives converge

The forcing q in (4.2) is bounded and decreases faster than every
geometric sequence. To see this, cancel the factor 2j+1 to write

    R_j=(−i)^j[j_j(b)−conjugate(τ_j)j_j(a)]/2.

Bounds (5.1), (5.3), q=a/b>1/2 and (5.5) show for large j, with an
absolute constant C independent of j,

    |q_j| ≤ C 16^j/(2j−3)!!.                (7.1)

The finitely many remaining q_j are finite because e_j≠0.
The ratio of successive factorial factors proves the stated
supergeometric decrease.

Let S=H^−1q∈ℓ∞. From each tail row of HS=q,

    |S_j|≤|q_j|+30jH_(j−2)^* ||S||∞.        (7.2)

Both terms on the right decrease faster than every geometric sequence.
Thus S, and consequently Y_j=S_j−S_(j+2), have that same property.
Their parity sums telescope absolutely to S_j. Formula (3.4) also
defines supergeometrically decreasing BY, because multiplying by a
polynomial in j and summing a rapidly decreasing tail preserve this
property. The incident coefficients p_l(a) have the same decay by
(5.3); hence X from (3.5) does too.

The Legendre polynomials and each fixed derivative grow at most
geometrically with l on every compact subset of the complex t-plane,
as follows directly from their finite coefficient formula. Thus

    K_a(t)=Σ_(l≥2)Y_l P_l''(t),
    K_b(t)=Σ_(l≥2)τ_lY_l P_l''(t)            (7.3)

are entire functions of t. Here |τ_l| is at most geometrically
decreasing for large l by (5.1), so the second series has the same
property.

For r in any compact subset of [a,∞), the ratios h_l(r)/h_l(a) and
each fixed radial derivative are bounded by a geometric factor
times a fixed power of l. Formula (5.1) gives the ratio bound;
the derivative identity h_l'=h_(l−1)−(l+1)h_l/r and induction give
the derivatives. Hence (3.1) converges with all spatial derivatives
up to r=a and solves Helmholtz term by term.

It is outgoing: equivalently, take its smooth inner-sphere Dirichlet
data and the unique outgoing spherical Poisson solution. Its modal
coefficients are exactly X_l/h_l(a) and Y_l/h_l(a), which proves
equality with (3.1), outgoing radiation and a smooth full far field.
No attempt is made to pass an infinite sum through a nonuniform
large-radius asymptotic without this exterior uniqueness argument.

Finally each original residual L_j tends to zero by the established
decay, while (4.5) makes it constant along each parity. Thus L_j=0
for every j≥0, and all of (3.6) holds.

## 8. Real analytic velocities, including the poles

At the sphere R_i, put T_l=1 for i=a and T_l=τ_l for i=b. The
m=2 angular part is

    W_2(t)=(1−t²)K_i(t),  K_i=Σ T_lY_lP_l''.

The exact infinite system gives W_0=conjugate(W_2). Therefore the
whole trace, now written without singular azimuthal coordinates, is

    W_p(R_iθ)
      =(θ_x²+θ_y²)conjugate(K_i(θ_z))
            +(θ_x+iθ_y)² K_i(θ_z)
      =2Ψ(θ) Re(Ψ(θ)K_i(θ_z)).              (8.1)

Define on the entire sphere

    f_i(θ)=−2 Re(Ψ(θ)K_i(θ_z))/κ_i.          (8.2)

These functions are real-valued and real analytic. At either pole,
θ_x=θ_y=0, so f_i=0. Equation (8.1), not only a phase equation
away from the poles, proves exactly

    W_p(R_iθ)=−κ_iΨ(θ)f_i(θ)

at every boundary point, with every required smooth extension.
The m=0 trace vanishes to order at least two at the poles because it
contains θ_x²+θ_y². Thus no pole compatibility has been suppressed
by dividing by the vanishing base normal derivative.

## 9. Return to the physical shape derivative

The real analytic f_a,f_b define legitimate real radial shape paths
for sufficiently small |ε|. Their suprema are finite, so positivity
and the fixed gap b−a guarantee smooth strictly nested star-shaped
obstacles and connected exteriors.

For the interpolation (1.2), take

    W=exp(ix_z)+V−j_1(r)Ψ.

The last term vanishes on both base spheres. By (8.1)–(8.2), W
satisfies the complete shape boundary condition (2.1) for both.
Its incident part is exactly the derivative of (1.2), and V is a
single genuine outgoing Helmholtz field. The derivative
characterization in Section 2 and exterior uniqueness prove Theorem C.

For use in higher-order calculations, the exact normalization is:

    X_l=conjugate((BY)_l)−(2l+1)i^l j_l(a),
    V as in (3.1),
    W=exp(ix_z)+V−U_0,
    f_i as in (8.2).

For the additive path U_0+εexp(ix_z), the first derivative is instead
W_p. Its radial derivative differs by κ_iΨ from that of W at each
sphere. These two incidence paths must not be silently identified
in a second-order expansion.

## 10. What the construction does and does not establish

The complete complex phase Ψ enables a real smooth boundary response
that is absent at constant-phase real-angular bases. The radial
full-spectrum no-go result does not extend to all Herglotz bases.

This construction is an **exact first-order solvability result** for
the prescribed plane-minus-base incidence derivative. It includes a
certified infinite angular solution and the full polar boundary
conditions. It is stronger than feasibility of finitely many modes
or of phase constraints alone.

It does not construct any nonzero-ε pair with exactly equal full
far fields. At second and later orders the common field must satisfy
new constraints, and a differentiable or convergent nonlinear
continuation to the single-plane endpoint has not been proved.
The unrestricted original inverse-obstacle Goal remains unresolved.

## 11. Reproduction and source boundary

The finite certificate uses the already installed interpreter
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
with python-flint Arb/Acb. Run certify_complex_dipole.py and compare
its full JSON output artifact and recorded checksums. No NumPy
value, approximate root or floating residual is imported into the
certificate or analytic tail argument.

The positive Hankel-square identity was checked directly in NIST
DLMF 10.49.17–18. The recurrence and initial spherical functions
agree with DLMF 10.49 and 10.51. Kirsch's Theorem 2.1 and its
fixed-domain proof were read from the primary paper linked in
Section 2. Only these stated tools are borrowed; the infinite
coupled system, tail inverse and polar reconstruction are derived
above.

The exploratory program complex_dipole_probe.py and its original
floating output remain separate historical research evidence.
Their truncated residuals and stable coefficients are not an
existence proof. No package was installed and no native verification
or publication was performed by this author.

```


# Complete accompanying file: certify_complex_dipole.py

```python
"""Rigorous finite-block certificate used with the written analytic tail proof.

Arb/Acb ball arithmetic only. Does not assert a nonlinear equal-data family.
The earlier numpy probe remains separate and is not a premise.
"""
from pathlib import Path
from math import prod
import json
import argparse
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 768
out = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=out/"complex_dipole_certificate.json",
                    help="Fresh JSON destination; use a new path when replaying a frozen packet.")
args = parser.parse_args()

def g(q):
    x = arb(q)
    return x.sin() - x*x.cos()

def sign(x):
    if x > 0:
        return 1
    if x < 0:
        return -1
    raise ArithmeticError("Unresolved sign")

def interval(left,right):
    return arb(arb((left+right)/2),arb((right-left)/2))

def isolate(left,right,expected_derivative_sign):
    left,right=fmpq(left),fmpq(right)
    original=[str(left),str(right)]
    box=interval(left,right)
    assert sign(box*box.sin()) == expected_derivative_sign
    sl,sr=sign(g(left)),sign(g(right))
    assert sl*sr == -1
    for _ in range(320):
        mid=(left+right)/2
        sm=sign(g(mid))
        if sm==sl:
            left=mid
        else:
            right=mid
    assert sign(g(left))*sign(g(right)) == -1
    return interval(left,right), {
        "initial_rational_bracket":original,
        "left":str(left),"right":str(right),
        "derivative_sign_on_initial_interval":expected_derivative_sign,
        "signs_at_final_endpoints":[sign(g(left)),sign(g(right))],
    }

a,abracket=isolate("4493/1000","4494/1000",-1)
b,bbracket=isolate("7725/1000","7726/1000",1)
assert 4 < a and a < 5 and 7 < b and b < 8
assert a/b < arb(3)/5

def hankels(z,n):
    s,c=z.sin(),z.cos()
    h=[acb(s/z,-c/z),acb(s/z**2-c/z,-c/z**2-s/z)]
    for l in range(1,n):
        h.append((2*l+1)*h[-1]/z-h[-2])
    return h

ha,hb=hankels(a,131),hankels(b,131)
tau=[hb[j]/ha[j] for j in range(132)]
delta=[v-v.conjugate() for v in tau]
d=[fmpq(j*(j-1),2*(2*j+1)) for j in range(132)]
blocks=[]
for start,last in ((2,128),(3,129)):
    indices=list(range(start,last+1,2))
    size=len(indices)
    mat=acb_mat(size,size)
    for row,j in enumerate(indices):
        scale=tau[j]-tau[j-2].conjugate()
        assert not scale.contains(0)
        mat[row,row]=(scale+arb(d[j])*delta[j]+arb(d[j-2])*delta[j-2])/scale
        if row:
            mat[row,row-1]=-arb(d[j-2])*delta[j-2]/scale
        if row+1<size:
            mat[row,row+1]=-(1+arb(d[j]))*delta[j]/scale
    inv=mat.inv()
    row_bounds=[]
    for row in range(size):
        bound=sum((abs(inv[row,col]) for col in range(size)),arb(0))
        assert bound < 1000
        row_bounds.append(str(bound))
    # A simple finite certificate suffices; no tiny floating determinant is used.
    blocks.append({
        "first_index":start,"last_index":last,"dimension":size,
        "inverse_exists_for_entire_root_boxes":True,
        "inverse_infinity_norm_strict_upper_bound":1000,
        "inverse_row_sum_enclosures":row_bounds,
    })

# Written estimates apply to every j>=128, not merely tested values:
# |tau_j|/|tau_(j-2)| <= (3/5)^2 exp(64/129+25/127) < 3/4,
# and exp(-25/127)>4/5. Hence |e_j| >= q^(j-1)/5.
assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

def H(j):
    odd1=prod(range(1,2*j,2))
    odd2=odd1*(2*j+1)
    return fmpq(8**(2*j+1),odd1*odd2)

# All tail rows and both finite-to-tail entries are bounded by this number.
tail_bound=30*130*H(128)
assert tail_bound < fmpq(1,10**200)
assert 1000*tail_bound < fmpq(1,2)
# H_(j+1)/H_j = 64/((2j+1)(2j+3)); j H_(j-2) decreases thereafter.
assert fmpq(64,255*257) < fmpq(1,1000)

result={
    "status":"PASS",
    "arithmetic":"python-flint Arb/Acb directed ball arithmetic",
    "precision_bits":ctx.prec,
    "root_a":abracket,"root_b":bbracket,
    "a_ball":str(a),"b_ball":str(b),
    "blocks":blocks,
    "analytic_tail_row_bound":"30*130*H_128 < 10^-200",
    "block_diagonal_inverse_norm_upper_bound":1000,
    "neumann_product_bound":"1000*10^-200 < 1/2",
    "scope":"Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
    "nonlinear_equal_data_family":"NOT_ESTABLISHED",
}
args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in result.items() if k not in ("blocks","root_a","root_b")},indent=2))

```


# Complete accompanying file: complex_dipole_certificate.json

```text
{
  "status": "PASS",
  "arithmetic": "python-flint Arb/Acb directed ball arithmetic",
  "precision_bits": 768,
  "root_a": {
    "initial_rational_bracket": [
      "4493/1000",
      "2247/500"
    ],
    "left": "9597864349178165361558206902802229576982524922792388154257663505608499994921334270248707133918121517/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "right": "4798932174589082680779103451401114788491262461396194077128831752804249997460667135124353566959060759/1067993517960455041197510853084776057301352261178326384973520803911109862890320275011481043468288000",
    "derivative_sign_on_initial_interval": -1,
    "signs_at_final_endpoints": [
      1,
      -1
    ]
  },
  "root_b": {
    "initial_rational_bracket": [
      "309/40",
      "3863/500"
    ],
    "left": "1650103777292313891102388014664129035198479880827083477893152501664470439144015243468027380660569467/213598703592091008239502170616955211460270452235665276994704160782221972578064055002296208693657600",
    "right": "16501037772923138911023880146641290351984798808270834778931525016644704391440152434680273806605694671/2135987035920910082395021706169552114602704522356652769947041607822219725780640550022962086936576000",
    "derivative_sign_on_initial_interval": 1,
    "signs_at_final_endpoints": [
      -1,
      1
    ]
  },
  "a_ball": "[4.493409457909064175307880927280322082215583872290040802895823961926950314597104098729057809455879691 +/- 5.53e-100]",
  "b_ball": "[7.725251836937707164195068933062986626378159304610791186649328216729645001682688816184504845740695787 +/- 3.24e-100]",
  "blocks": [
    {
      "first_index": 2,
      "last_index": 128,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[7.8679979281726199453711549009360463201290453849766100823102583754912649285590209474994607733509 +/- 7.47e-95]",
        "[2.9244109908460450389833985301297168789636482654401841284557790487153869886207712172622606689948 +/- 4.81e-95]",
        "[2.02645315004018846098736167226383724342344503301624412159940423256465350440744490604511306464527 +/- 8.99e-96]",
        "[1.67641957021934224212728929886835836041051658459325847912137836793333232886461414949947384094831 +/- 5.08e-96]",
        "[1.65174758668075417582211697274530459565513427077976169878383713032521043648238803527256619109163 +/- 6.86e-96]",
        "[1.18090211548282118543271367973302932190301440786093283107670307009407284623378474244069526337751 +/- 3.89e-96]",
        "[1.00429373177575749180306527345308961070069374110609567098448264680728848965989546347235602273155 +/- 1.24e-96]",
        "[1.00004458885270395912900688609063177530817389050328193083997978852809505944593201212743925461764 +/- 2.73e-96]",
        "[1.00000026785418873402889060401031946842476993417546549008749054987488465430317095224199084970043 +/- 3.69e-96]",
        "[1.00000000090670952603462120172237609081968650170667854111843127536331294515173677777735521453543 +/- 6.80e-96]",
        "[1.00000000000186906602865790212506476896798063110910746545851228671747220696417080999645297458126 +/- 8.38e-96]",
        "[1.00000000000000249050214896098620572159918193377946746631428648161288974555190790157584749309517 +/- 7.69e-96]",
        "[1.00000000000000000224621105577968406354669274312598935226703809819183670873218063245514358417495 +/- 8.11e-96]",
        "[1.0000000000000000000014226127111227997320348570826829307250523077704031221176728760947742379387 +/- 5.10e-95]",
        "[1.0000000000000000000000006520627144239740447879739695457171480145371017730249425355939343391995 +/- 4.62e-95]",
        "[1.0000000000000000000000000002218264063461281342449293910151418243556522169128396551032894838139 +/- 4.50e-95]",
        "[1.0000000000000000000000000000000572232999225559456478627985579128043020396330286621245132201659 +/- 1.89e-95]",
        "[1.0000000000000000000000000000000000114023600054529109719638619723449283384211834063380126199024 +/- 1.41e-95]",
        "[1.0000000000000000000000000000000000000017834996052327885113900803200674947914589205812621222596 +/- 6.38e-95]",
        "[1.0000000000000000000000000000000000000000002221063107496294939890611161691212304229003006817125 +/- 1.77e-95]",
        "[1.0000000000000000000000000000000000000000000000223005965112877421004664409305402180201460079196 +/- 3.29e-95]",
        "[1.0000000000000000000000000000000000000000000000000018256446374549715275484658354490322595780998 +/- 3.94e-95]",
        "[1.0000000000000000000000000000000000000000000000000000001230962410977706499651963288157951368989 +/- 5.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000068986919060023390374192083120182862 +/- 3.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000003240299663367052248098242882477 +/- 2.59e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000128525547456180301284580553 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000004335059497420438507132 +/- 3.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000125134396847903743 +/- 6.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000003109541811574 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000066884769 +/- 3.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001252 +/- 6.58e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.15e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.19e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.38e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.57e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.76e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.95e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.34e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.53e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.92e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.12e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.31e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.51e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.71e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.70e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.90e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.30e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.50e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.71e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.91e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.02e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.76e-95]"
      ]
    },
    {
      "first_index": 3,
      "last_index": 129,
      "dimension": 64,
      "inverse_exists_for_entire_root_boxes": true,
      "inverse_infinity_norm_strict_upper_bound": 1000,
      "inverse_row_sum_enclosures": [
        "[3.9958706755890231540356342640874647984121150483603866534214529613288546012645478960735624774095 +/- 2.74e-95]",
        "[2.40466020754363882704834613012573841284501057078416504675566370501176038994866009940905521029537 +/- 5.83e-96]",
        "[1.83654568272244449096480252253452206920735913513686656724629972676945465643300342852843519397367 +/- 2.89e-96]",
        "[1.65688108980569522523919026741259126359803351582658878592796259759784479357512467687658280163342 +/- 5.86e-96]",
        "[1.49881269008950223926415578067648109933735658635351142830176719286739735068091101137325426030803 +/- 6.53e-96]",
        "[1.03510700905169104755305404187091931843129924671909271422449332927335956789352530189455589485790 +/- 2.43e-96]",
        "[1.00045947679197694783258851755386633648141650850710282275882333732284919588608033659089311180047 +/- 2.07e-96]",
        "[1.00000373206664321581140059495042898784433274765958101202049483540617967699746357467455423763623 +/- 5.18e-96]",
        "[1.00000001665469923512608698545219824971799358784957032144029755173006978748199294402348782322559 +/- 3.76e-96]",
        "[1.00000000004361989683208763809536487467018164156786804174643673343729276098183920749653853842469 +/- 7.85e-96]",
        "[1.00000000000007182590409362596297017704348474074063893775379712534048701325531218735030457926020 +/- 8.81e-96]",
        "[1.00000000000000007833928192123619960492381711319419918247671788111391800595621559866006902281699 +/- 5.77e-96]",
        "[1.00000000000000000005896358190275649657650236050579927452662048914943384655539799234565263621068 +/- 6.95e-96]",
        "[1.0000000000000000000000316602351823172331790534291331678831000367743033424652488090717869660168 +/- 4.05e-95]",
        "[1.0000000000000000000000000124658025977355632340727806898258180252671817861609185952312153367947 +/- 4.74e-95]",
        "[1.0000000000000000000000000000036837074531943027048127938098407861478453951615058346877783005854 +/- 2.82e-95]",
        "[1.0000000000000000000000000000000008333783583901599467428875218789601462454499800639735087711274 +/- 1.59e-95]",
        "[1.0000000000000000000000000000000000001468501649784754048723305100012167836743799885386339044763 +/- 3.11e-95]",
        "[1.0000000000000000000000000000000000000000204613742181591286827511765464121230829928797180791321 +/- 2.05e-95]",
        "[1.0000000000000000000000000000000000000000000022846146936605024784871691218535338087369330037042 +/- 2.50e-95]",
        "[1.0000000000000000000000000000000000000000000000002068538897427440384166161072960609374919755046 +/- 3.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000153499699800033385949978837097722837802102 +/- 2.99e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000009425644049587869526230537474540036508 +/- 4.36e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000483116051003580755652667030512532 +/- 7.08e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000020833854061944804077056657719 +/- 6.48e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000761400901538000708752135 +/- 2.74e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000023739636469482083179 +/- 3.22e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000635355514837481 +/- 5.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000014679335957 +/- 4.14e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000294326 +/- 7.73e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005 +/- 4.89e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.10e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.28e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.47e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.66e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 4.86e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.05e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.24e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.43e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.63e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 5.82e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.02e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.21e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.41e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 6.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 7.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.60e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.80e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.00e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.20e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.40e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.61e-95]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 9.81e-95]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.01e-94]",
        "[1.000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 1.03e-94]",
        "[1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 +/- 8.85e-95]"
      ]
    }
  ],
  "analytic_tail_row_bound": "30*130*H_128 < 10^-200",
  "block_diagonal_inverse_norm_upper_bound": 1000,
  "neumann_product_bound": "1000*10^-200 < 1/2",
  "scope": "Finite inverse and root enclosures, to be combined with the complete all-tail argument.",
  "nonlinear_equal_data_family": "NOT_ESTABLISHED"
}

```


# Complete accompanying file: FAR_FIELD_TOPOLOGY_ADDENDUM.md

```text
# Smooth far-field topology from the physical shape derivative

Separate clarification appended before the first fresh submission.
The two frozen author manuscripts and their hashes remain unchanged.
This supplies the explicit topology bridge used by Theorem C's o(ε)
conclusion. It is not a repair following a native rejection.

Let Γ be either smooth base sphere and let its real C² deformation be
extended to an ambient C² vector field A that vanishes outside a fixed
ball. Choose a fixed sphere Σ enclosing that support and both all
sufficiently small perturbed obstacles. Choose the truncation sphere
in the fixed-domain variational proof still farther out, so a whole
collar of Σ is fixed by the deformation.

For the fixed base incident field, Kirsch's proof gives convergence
of the pulled-back total-field difference quotient in H¹ on the
fixed truncated exterior region. On the collar of Σ the pullback
is the identity, so the ordinary total-field quotient converges
in H¹ there to the Eulerian derivative. The extension is zero there,
so the material and Eulerian derivatives coincide there as well.
For the linear incident path v_ε=v_0+εw in this packet, linearity
adds the fixed-domain scattering response to w. The same
fixed-domain invertibility argument gives continuity of that response
under the shape perturbation. Thus the scattered-field remainder

    E_ε = (u_ε^s−u_0^s)/ε − V

converges to zero in H¹ on this fixed collar, where V is the
outgoing scattered-field derivative. These statements also follow
directly by letting the right-hand side of Kirsch's fixed-domain
variational equation vary linearly with the incident field. No
normal derivative of a moving-boundary remainder is inferred
from H¹ convergence on a moving boundary.

Trace continuity on the fixed smooth sphere gives

    φ_ε := E_ε|_Σ → 0 in H^(1/2)(Σ).

For every nonzero small ε, E_ε is a genuine outgoing Helmholtz
solution exterior to Σ. The outgoing exterior Dirichlet-to-Neumann
operator T_Σ at the fixed positive wavenumber is bounded

    T_Σ : H^(1/2)(Σ) → H^(−1/2)(Σ).

Consequently its Neumann trace is T_Σφ_ε and also tends to zero.
There is no interior-eigenvalue exception: this is the unique
outgoing exterior Dirichlet problem. On a sphere its boundedness
can alternatively be read from the exact Hankel multipliers.

In the normalization E(x)=e^(ik|x|)E∞(x/|x|)/|x|+O(|x|^−2),
the fixed-sphere Green formula reads

    E_ε∞(xhat) = (1/(4π)) ∫_Σ
       [φ_ε(y) ∂_(ν_y)e^(−ik xhat·y)
               − (T_Σφ_ε)(y)e^(−ik xhat·y)] dS_y.       (1)

The second term is interpreted by Sobolev duality. The first can
likewise be interpreted by duality or ordinary integration.
For every nonnegative integer m, all observation-direction
derivatives of the two kernels through order m are smooth in y,
with their relevant Sobolev norms bounded uniformly for
xhat∈S². Differentiating (1), using finitely many sphere charts,
and applying the dual norm bounds therefore gives

    ||E_ε∞||_(C^m(S²))
       ≤ C_(m,Σ,k) (||φ_ε||_(H^(1/2))
                         +||T_Σφ_ε||_(H^(−1/2)))
       ≤ C'_(m,Σ,k)||φ_ε||_(H^(1/2)) → 0.              (2)

Thus the physical far-field difference quotient converges to
V∞ in every C^m norm. The constants may depend on m; uniformity
over all m at once is neither asserted nor needed for the usual
C∞ topology.

Apply this argument separately to the two real shape paths in
Theorem C. Their outgoing derivatives are the same field V.
Their base scattered fields are both zero. Subtracting the two
relations (2) proves

    ||u_(D_ε)∞ − u_(H_ε)∞||_(C^m(S²)) = o(|ε|)
        for every fixed m≥0.

This is exactly the stated smooth-topology first-order equality.
It gives no equality at nonzero ε and no nonlinear continuation.

The primary proof used here is Kirsch (1993), Theorem 2.1,
printed pp. 83–87: fixed-domain H¹ convergence appears at the
end of p. 86 and start of p. 87, with the material/Eulerian
identification and far-field representation at pp. 85–87.
[Direct primary PDF](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf).
The C^m estimate (2) is the explicit deduction from that proof
and the smooth fixed-sphere far-field kernel, rather than a
verbatim claim about the topology in Kirsch's theorem statement.

```


# Fresh complete verification boundary

Independently verify the entire new iff theorem, the complete proof and all carrying dependencies. Check the exact E map for m=-1/3, conjugation signs, new d_j=(j-1)(j-2)/(4(2j+1)), recurrence and both lowest original rows, new Arb matrices on3..129 and4..130, ALL omitted tail and interface bounds, whole-sphere polar reconstruction, all central denominators and rapid-decay necessity/sufficiency even with arbitrary additional sectors, actual first-order Q factorization, automatic l=1 compatibility, and exact m=0/2 absorption for interpolating incidence. Replay the NEW certificate independently. Appended full first-order proof/code/certificate and topology supplement are supplied as complete dependencies, not previous verdicts; old code is a distinct earlier operator and cannot certify the new matrix. This is complete smooth outgoing FORMAL second-order Taylor solvability only. No actual C_l decay/nondecay, nonlinear family, nonzero-epsilon equality, pure-plane endpoint or original uniqueness/pair is claimed. Do not silently add analyticity to the central C_l or use an unproved inward extension of Z. Record every real error/gap. No installs/upgrades/reset/purchase/paid fallback/B/Goal mutations.

```


# Complete accompanying file: PRIMARY_SOURCE_GROUNDING.md

```text
# Primary-source grounding for the actual two-jet argument

Read on 2026-09-08 UTC. The author candidate was written before this
focused comparison. These sources are method and regularity grounding;
none asserts the actual C_l range condition or the original conjecture.

1. A. Kirsch, *The domain derivative and two applications in inverse
scattering theory*, Inverse Problems 9 (1993), 81–96, Theorem 2.1 and
its proof, printed pp.83–87. The primary text was inspected at
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf .
It uses an exact spherical exterior Dirichlet-to-Neumann map, a bounded
variational problem, a change to a fixed reference domain, and the
material-to-Eulerian conversion. This is the provenance of the standard
method, not a new method claimed here. Its stated theorem is a first
derivative theorem. The present candidate explicitly proves the needed
second-order expansion and remainder, including incidence variation;
it does not infer these from a first derivative alone.

2. P. Escapil-Inchauspé and C. Jerez-Hanckes, *Shape differentiability
of Helmholtz scattering problems via explicit shape calculus*,
https://arxiv.org/pdf/2011.10344 , Theorems 3–4, PDF pp.6–7,
and the regularity discussion in Sections 5–6. The primary PDF was
inspected. It distinguishes material solution and trace regularity
from Eulerian derivatives and their extension conventions. This
supports treating those steps separately. The candidate uses its own
fixed-domain inverse and local smooth elliptic estimates, rather than
assuming that a smooth outgoing series continues inward across a
moving boundary. No unexamined high-order theorem is imported.

3. G. Bao, H. Ma, J. Lai and J. Li, *Shape Taylor Expansion for Wave
Scattering Problems*, primary arXiv version
https://arxiv.org/html/2501.03719v2 , Section 3.1, Theorem 3.3 and its
proof. The 2026 publication metadata was independently read at
https://epubs.siam.org/doi/10.1137/25M1723645 (SIAM J. Appl. Math.86(2),
482–505; online 3 March 2026). The paper derives recursive higher-order
boundary equations, confirming that higher-order shape calculus is
established methodology. The candidate does not rely on those
recurrences as a substitute for proving an actual remainder estimate
for its specified radial path and linearly varying incident field.

Searches also returned electromagnetic, penetrable, time-dependent and
rough-surface models. These were not used as carrying acoustic
sound-soft theorems. No installation or environment change occurred.

```


# Fresh complete verification boundary

Verify the COMPLETE iff theorem about actual moving-obstacle scattering and every carrying dependency, not a formal Taylor substitution or the earlier verdict. Read the whole proof and the full independent fixed-sphere collar/strong-remainder supplement. Check exact outgoing spherical DtN multipliers and signs, anti-dual sesquilinear Fredholm invertibility without forbidden interior eigenvalue assumptions, real radial diffeomorphisms, coefficient regularity in each spatial norm, the operator inverse and H1 Taylor remainder, outgoing H1 Poisson gluing and its full angular tail, recursive smoothness and uniform strong local estimates, Eulerian/material chain rule with epsilon^2 coefficients, all incidence terms and g=h+f+f^2/R, far-field remainder in every Cm, and both necessity and sufficiency. Condition(iii) is explicitly based at r=a,b as stated in the canonical statement. Appended complete M36 proof includes its entire first-order carrying proof/code/certificates and new paired-block certificate; check all mathematical dependencies, not prior correct statuses. No assumption of inward extension of a smooth outgoing Z is allowed. Standard smooth elliptic local estimates are explicitly stated and used, not a citation claiming a first-order theorem is automatically second-order. Primary-source grounding is separately bounded. The theorem DOES NOT assert actual C_l rapid decay, actual existence of the equivalent paths, exact nonzero-epsilon same-data obstacles, continuation to the coefficient-one plane endpoint, or original unrestricted uniqueness/pair. Scope all acceptance accordingly. No installs/upgrades/reset/purchase/paid fallback/B/Goal mutations.


Use AGENTS.md to verify the above proof for the statement.