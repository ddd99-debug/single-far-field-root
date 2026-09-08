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
