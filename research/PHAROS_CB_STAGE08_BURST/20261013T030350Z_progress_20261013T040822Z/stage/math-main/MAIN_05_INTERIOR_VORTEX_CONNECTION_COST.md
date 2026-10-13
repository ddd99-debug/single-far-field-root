# Rank-two interior zeros and the specific regularized phase connection

Main derivation, 2026-10-13T04:02UTC. UNVERIFIED. This continues MAIN04
for C1's concrete X_epsilon=X_base+c Im(conjugate(U)grad U)/
[k(|U|^2+epsilon^2)], with FIXED smooth scalar a and fixed smooth
X_base,c. It does not address every scalar repair or every connection.

Suppose a compact positive-length segment of an ACTUAL rank-two zero
curve of U lies strictly in G\closure(Omega), away from the original
wall, and c>=c0>0 on a tube around it. Rank two means the differential
of (Re U,Im U) has rank two there. This is a conditional hypothesis,
not something inferred for every physical obstacle from source jet rank.

Claim at this scope: there are C1,C2>0, independent of small epsilon,
such that the COMPLETE separate negative budget of this connection has

                         N_epsilon >= C1 log(1/epsilon)-C2.    (M5.1)

## 1. Nonzero transverse principal matrix

At a point on the curve choose transverse orthonormal coordinates and
a constant complex phase so the leading field is a x+i sigma b y,
a,b>0 and sigma=+/-1. This is the real singular-value decomposition;
it is used pointwise, not assumed to be one global frame. A smooth tube
frame exists on a short curve segment, and all ensuing positive bounds
are uniform by compactness and the positive lower singular value.

For r=sqrt(x^2+y^2) and polar angle phi write the leading phase as
sigma h(phi). Then

 h'(phi)=ab/(a^2 cos^2(phi)+b^2 sin^2(phi))>0.

The unregularized vector is grad(sigma h)/k off the zero curve. In the
radial/angular orthonormal frame, its transverse Hessian is

 Hess h=r^-2 [[0,-h'],[-h',h'']].

Consequently the transverse block of the complete principal strain
2sym DH-(div H)Id is

  sigma/(kr^2) [[-h'',-2h'],[-2h',h'']].                 (M5.2)

It has eigenvalues +/-sqrt(h''^2+4h'^2)/(kr^2). The longitudinal block
is -sigma h''/(kr^2); no longitudinal gradient contributes to the leading
field energy. The covariance of the real and imaginary transverse
gradients is positive definite with least eigenvalue min(a^2,b^2).
Thus contraction of the transverse spectral negative part with that
actual covariance is bounded below by

        2 min(a^2,b^2) min_phi h'/(kr^2)>0.              (M5.3)

Changing the vortex orientation sigma does not remove its negative
eigenvalue. The full real three-dimensional matrix is used here.

## 2. Uniform regularization and geometric errors

On an annulus K epsilon<r<delta, the regularized vector differs from
the unregularized actual phase gradient by the scalar factor
|U|^2/(|U|^2+epsilon^2). Since |U| is comparable to r on the tube,
its strain error is O(epsilon^2/r^4). Curvature of the curve/frame,
the higher actual Taylor terms of U, derivatives of c, and the fixed
base/scalar coefficients contribute only O(1/r) or O(1) to the strain.
The actual transverse gradient covariance differs from its value on
the curve by O(r); longitudinal gradients are O(r).

Spectral negative parts are Lipschitz in Frobenius norm, by the
elementary eigenbasis-pair calculation also used in MAIN04. Choose K
large enough and then delta small enough that these errors absorb at
most half the uniform positive coefficient in (M5.3), after multiplying
by c>=c0. The actual gradient negative density is then >=C/r^2
throughout that annulus, uniformly along a fixed shorter curve segment.
The tube Jacobian is uniformly comparable to r dr dphi ds. Its integral
is >=C1 log(delta/(K epsilon)), proving (M5.1).

No scalar cancellation is invoked: the scalar negative budget and all
other pieces of N_epsilon are nonnegative and may be retained as lower
bounds. The fixed scalar a cannot change the r^-2 principal strain.
If a were allowed to depend singularly on epsilon, its full Laplacian
potential would have to be recomputed; that is outside this claim.

## 3. Scope and use

For an isotropic straight local model U=a(x+i y), constant c, the
leading gradient fee per unit curve length is (4pi c a^2/k)log(1/epsilon).
The argument above needs only a positive lower constant, not this exact
coefficient. No local model is asserted to be an original scattering pair.

E2's candidate simple-divisor calculation can, under its extra gamma-zero
and transversality hypotheses, produce a rank-two vortex entering fluid.
To combine it here one must verify that a positive-length segment lies
in the ACTUAL budget region and where c stays positive; a vortex hidden
in excluded Omega or in c=0 pays nothing to (M5.1). Neither condition
is inferred from a formal divisor or a boundary trace alone.

This is an explicit cost of the current C1 phase connection. It rules
out a finite-budget epsilon->0 limit only when these precise additional
conditions hold. It is not a source-exclusion theorem, a classification
of all critical sets, or a reason to abandon the fixed-interaction route.
The same original N/X/CB/SC targets remain OPEN.
