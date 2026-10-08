# C007 — explicit finite-N antipodal geometry budget, including poles and reach

AUTHOR_RESEARCH / STANDARD_GEOMETRY_CALIBRATION. This is an optional concrete check for A's SAME radial-graph class, not a new candidate family or a new scattering theorem. Original p and complete forward solutions remain unchanged.

## A paid coefficient radius

Use the coefficient sphere from C005, sum_(l=0)^Q c_l^2=1, and let lambda_l=l(l+1),

 K_l=lambda_l(lambda_l+2)/8,
 B_Q={sum_(l=0)^Q (1+K_l)^2}^(1/2),
 epsilon_Q=R/(8B_Q),
 h_c(mu)=epsilon_Q sum_(l=0)^Q c_l P_l(mu).

These are exact finite expressions. For every c,

 ||h_c||_infty, ||grad_S2 h_c||_infty,
 ||Hess_S2 h_c||_(op,infty) <= R/8.                       (1)

To check ALL points including the poles, use the intrinsic Hessian. Off the poles its two eigenvalues on P_l(mu) are

 (1-mu^2)P_l''(mu)-mu P_l'(mu),  -mu P_l'(mu).

They extend smoothly to the poles. Repeated Legendre derivative identities give

 ||P_l'||_infty<=lambda_l/2,
 ||P_l''||_infty<=(l-1)l(l+1)(l+2)/8=lambda_l(lambda_l-2)/8

for l>=1, with the second derivative zero for l=0,1. Thus the Hessian bound is K_l, the gradient bound is at most lambda_l/2<=K_l for l>=1, and |P_l|<=1. Cauchy-Schwarz proves (1) from the definition of B_Q. This avoids using a singular polar-coordinate chart as a global regularity norm.

## Topology, embedding, support and curvature

Both radii f=R+/-h lie in [7R/8,9R/8]. The complete radial surfaces are smooth embedded spheres and their solid radial interiors are balls topologically. Each whole boundary and each own exterior is connected, with no hidden cavity omitted. Their support is inside B_(9R/8) and they contain B_(7R/8).

For the outward orientation, the metric and second fundamental form of a radial graph are

 g=f^2 sigma+df tensor df,
 II=[f^2 sigma+2df tensor df-f Hess f]/sqrt(f^2+|grad f|^2).

Using (1), the numerator is positive definite: it is at least
 (7R/8)(6R/8)sigma. Hence every principal curvature is positive. The numerator is at most (23R^2/16)sigma; the denominator is at least 7R/8; and g is at least (49R^2/64)sigma. Therefore

 0<kappa_i<=736/(343R)<3/R.                               (2)

No computation or sample of the poles is needed. Smooth local strict convexity plus the Gauss map shows the entire body is strictly convex: the Gauss map is a local diffeomorphism from S2 to S2, hence a global covering/diffeomorphism; every linear height has exactly its outward maximum and inward minimum. The unique maximum is a supporting plane at each normal.

## An explicit reach bound

Equation(2) gives principal radii at least R/3. Here is the global step, so local curvature is not silently equated with reach. Write s(n) for the body's smooth support function in Gauss coordinates. The eigenvalues of Hess_S2 s+s sigma are those principal radii. Hence s0=s-R/3 has nonnegative curvature matrix. Its degree-one homogeneous extension to R3 is convex (its tangential Hessian is nonnegative; positivity of s0 handles the line through the origin), and is the support function of a compact convex K0. Thus the body is K0+B_(R/3).

Any interior point at distance less than R/3 from the boundary lies outside K0. Its nearest point in K0 is unique by convexity. Writing its distance to K0 as t, 0<t<R/3, the boundary distance is R/3-t and the closest boundary point lies on the continuation of that unique normal segment. Equality in the triangle inequality makes it unique. Points in K0 have boundary distance at least R/3. Exterior nearest points are unique by convexity. Therefore the reach of the ENTIRE boundary is at least R/3. This pays possible global inward bottlenecks, not only local focal radius.

## Exact non-diagonal witness and increasing-Q cost

C005 equation(1), r_min>=7R/8 and L<=R/8 give denominator <=1+pi/14<5/4. With ||h||_infty>=epsilon_Q/sqrt(2Q+1),

 d_H(closure D_h,closure D_-h)
       >=R/[5B_Q sqrt(2Q+1)]>0.                          (3)

For each FIXED Q this is a lawful compact finite-dimensional family with explicit reach/support/topology and a positive difference witness. Smoothness of every member and fixed-Q compactness hold because all coefficients lie on one finite-dimensional sphere.

The witness is NOT fixed as Q increases. Also every height obeys

 ||h||_infty<=R sqrt(Q+1)/(8B_Q)=O(R Q^-4).

Thus this particular safe choice makes all its Borsuk-Ulam zeroes approach the diagonal. It does not give a common C-infinity bound over Q merely from (1); higher derivatives still need payment. A superpolynomially shrinking radius would pay them but would only strengthen diagonal collapse. This is an exact cost of this explicit family, not a general prohibition on independently protected finite-output zeroes.

With Q>=2(N+1), standard Borsuk-Ulam can be applied to the actual full forward map projected through N once its continuity is established. The result remains finite-data equality; no complete far-field equality or new near-root follows. These geometry estimates do not prove forward continuity or the source phase-margin bound required by M002; C006 records those separate obligations.
