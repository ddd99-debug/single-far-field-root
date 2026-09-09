Run_id: 20260909T052151Z_41d1373cfb82. Statement: # The extension property fails even for strictly convex analytic perturbations of a ball

Independent exact countertest to a proposed geometric generalization. This is not a physical plane-wave scattering example, not an original same-far-field pair, and not a claim of literature priority.

For every fixed k>0, put R=pi/k and choose the fixed real point z=4R e_3. There exist epsilon_0>0 and a real-analytic map

    (epsilon,theta) -> r_epsilon(theta),
    (-epsilon_0,epsilon_0) x S^2 -> (0,infinity),

such that r_0=R and, for every real epsilon in this interval, the solid radial domain

    Omega_epsilon={0} union {x!=0: |x|<r_epsilon(x/|x|)}

is bounded, strictly convex, has a whole one-sided real-analytic boundary and connected exterior. Its closure avoids z. For every fixed nonnegative integer m there is a finite C_m such that

    ||r_epsilon-R||_(C^m(S^2)) <= C_m |epsilon|

on this same interval, after a single fixed reduction of epsilon_0. No constant uniform over m and no boundedness in an unspecified all-orders norm are asserted.

The explicitly prescribed real function

    u_epsilon(x)=sin(k|x|)/(k|x|)
                   +epsilon cos(k|x-z|)/|x-z|

(with the removable first term at x=0) is analytic on a neighborhood of closure(Omega_epsilon), nonzero, lies in H_0^1(Omega_epsilon), solves (Delta+k^2)u_epsilon=0, and vanishes on the WHOLE boundary. For every 0<|epsilon|<epsilon_0, there is no E in C-infinity(R^3) satisfying (Delta+k^2)E=0 on R^3 and E=u_epsilon in Omega_epsilon.

Thus the global regular extension theorem for ellipsoidal Dirichlet eigenfunctions cannot be extended simply by replacing an ellipsoid with a strictly convex real-analytic topological ball, even arbitrarily close to a sphere in every fixed C^m norm. This conclusion does not exclude a different, explicitly stated PDE/geometric class with additional structure. It does not disprove any conclusion about the original coefficient-one plane-wave total field.

Prior comparison was deliberately limited to the complete C006 CLOSED_ZERO_SURFACE_CATALOG proof and the present complete ellipsoid proof. Neither contains this explicit perturbation construction. The catalog concerns physical fields and does not imply this auxiliary countertest. No broader literature novelty conclusion is drawn from that bounded comparison.
. Proof:
# Complete proof of the exterior-pole perturbation countertest

The frequency k>0 is fixed throughout. Write R=pi/k, z=4R e_3,

    f(r)=sin(kr)/(kr),
    v(x)=cos(k|x-z|)/|x-z|,
    u_epsilon(x)=f(|x|)+epsilon v(x).

All parameters in this proof are real. This is a real Helmholtz eigenfunction construction; no outgoing or prescribed plane-wave interpretation is imposed.

## 1. Uniform complete zero graph

The apparent singularity of f(|x|) at zero is removable by the convergent series

    f(|x|)=sum_(n>=0) (-1)^n k^(2n)(x_1^2+x_2^2+x_3^2)^n/(2n+1)!.

The function v is real analytic on R^3 minus {z}. Direct radial differentiation gives (Delta+k^2)v=0 there, and the same equation holds globally for f(|x|). In particular both are analytic on a neighborhood of the closed ball of radius 3R/2.

Since f(R)=0 and f'(R)=-1/R, choose eta with 0<eta<R/4 such that

    f'(r)<=-1/(2R) for R-eta<=r<=R+eta.

Then f(R-eta)>0 and f(R+eta)<0. The real-analytic function

    B(epsilon,r,theta)=f(r)+epsilon v(r theta)

has bounded v and radial v derivative on this compact annulus times S^2, which is disjoint from z. Choose epsilon_1>0 so that, for every |epsilon|<=epsilon_1, B has the same strict endpoint signs as f and

    partial_r B(epsilon,r,theta)<=-1/(4R)

on the entire closed annulus, uniformly in theta. The intermediate value theorem and strict monotonicity give exactly one zero r_epsilon(theta) in (R-eta,R+eta) for every theta.

The analytic implicit-function theorem applies at every one of these zeros, since the radial derivative is nonzero. Uniqueness of the zero patches the local solutions to one jointly real-analytic map on a neighborhood of [-epsilon_1,epsilon_1] x S^2 after first making the inequalities strict on a slightly larger parameter interval. Equivalently start with strict bounds for |epsilon|<2epsilon_1 and restrict to the closed smaller interval. The construction includes both poles of every angular chart; it is a statement on the analytic sphere, not a division by an angular harmonic.

For each fixed m, the map epsilon -> r_epsilon is smooth with values in C^m(S^2). Its epsilon derivative is bounded in that norm on a smaller compact parameter interval, by a finite sphere atlas and joint smoothness. The fundamental theorem of calculus, together with r_0=R, therefore gives

    ||r_epsilon-R||_(C^m) <= C_m |epsilon|.

Choose one such closed smaller interval once; all m have their own finite constants on it. No successive shrinking depending on m is needed. These bounds give the stated convergence in every fixed C^m norm, without claiming a common bound over all m.

## 2. Whole analytic boundary and strict convexity

The map theta -> r_epsilon(theta)theta is an analytic embedding: positive radii make it injective, and its derivative on a nonzero tangent vector xi is r_epsilon xi+(d r_epsilon)xi theta, which is nonzero by its nonzero tangential component. Its image is the entire boundary of the open radial domain Omega_epsilon. The latter contains B_(R-eta), lies in B_(R+eta), and its closed boundary avoids z=4R e_3. Locally the real-analytic function B(epsilon,|x|,x/|x|) has nonzero radial derivative, so the boundary is a regular analytic hypersurface with the domain on one side. At x=0 the domain is open because it contains B_(R-eta).

Here is a direct global convexity argument that does not infer convexity only from a local drawing of a radial graph. For x!=0 set

    p_epsilon(x)=|x|^2/r_epsilon(x/|x|)^2,
    p_epsilon(0)=0.

This function is positive and homogeneous of degree two. At epsilon=0 its Hessian is 2R^(-2) I. The C^2 convergence of r_epsilon to R and elementary differentiation on the compact unit sphere imply uniform convergence of Hess p_epsilon to 2R^(-2)I on |x|=1. By degree-zero homogeneity of the Hessian, after reducing epsilon_0>0 once, one has

    xi^T Hess p_epsilon(x) xi >= R^(-2)|xi|^2
          for all x!=0, all xi, and |epsilon|<epsilon_0.

There is no differentiability assumption at the origin hidden in the following use. Degree-two homogeneity and the bounded spherical derivatives give p_epsilon(x)=O(|x|^2) and grad p_epsilon(x)=O(|x|). Thus p_epsilon is C^1 at zero with gradient zero. On any line not meeting zero, the displayed Hessian bound implies the usual strong convexity inequality by two integrations. On a line meeting zero, apply the same inequality on the two open segments; continuity of the first derivative at zero permits the integrations across that single point. Therefore p_epsilon is strongly convex on R^3 and {p_epsilon<1}=Omega_epsilon is convex. Its Hessian restricted to the tangent plane of the regular level p_epsilon=1 is positive definite, so the whole boundary is strictly convex as well.

Every exterior point can be joined along its outward radial ray to a fixed larger sphere, and then to every other such point. The exterior is connected. The radial map of the closed unit ball gives a homeomorphism onto closure(Omega_epsilon), so the domain is a topological ball. All constants used for convexity involve only the fixed k and z and a fixed C^2 neighborhood; they are unrelated to the individual m in the convergence statement.

## 3. A true Dirichlet eigenfunction on the moving domain

By Section 1, u_epsilon is identically zero on the entire constructed boundary. It is analytic on a fixed neighborhood of every closure(Omega_epsilon), since the domains lie in B_(R+eta) and z lies outside B_(3R/2). It is consequently smooth up to that boundary and has zero trace. On a bounded smooth domain a smooth zero-trace function lies in H_0^1; one can verify this directly by normal cutoffs and the factorization u=t a in a boundary defining coordinate. It solves the homogeneous Helmholtz equation there by the explicit radial equations above.

After reducing epsilon_0 further if necessary, u_epsilon(0)=1+epsilon v(0) has absolute value at least 1/2. Hence it is a nonzero weak Dirichlet eigenfunction at the same fixed eigenvalue k^2, not only a boundary residual or a finite-order approximation. This reduction is fixed and leaves every preceding claim valid.

## 4. Failure of global regular continuation for every nonzero epsilon

Fix 0<|epsilon|<epsilon_0 and suppose E in C-infinity(R^3) solves (Delta+k^2)E=0 globally and equals u_epsilon in Omega_epsilon. Both E and the explicitly defined u_epsilon solve Helmholtz on the connected punctured space R^3 minus {z}. Their difference is analytic there. For completeness constant-coefficient analyticity follows because exp(kt) times any Helmholtz solution is harmonic in (x,t) in four real dimensions; restriction of a harmonic analytic function to t=0 is analytic. Vanishing on the nonempty open Omega_epsilon therefore implies equality on all of R^3 minus {z} by analytic unique continuation.

Let r_z=|x-z|. Near z,

    cos(k r_z)/r_z = 1/r_z + O(r_z),

whereas f(|x|) is analytic and bounded. Thus

    u_epsilon(x)=epsilon/r_z+O(1)

has a genuine nonzero real pole at z. It cannot equal a globally smooth E on the punctured neighborhood of z. This contradiction proves failure of global regular extension for every nonzero parameter in the stated interval.

## 5. Logical scope and bounded prior comparison

The example gives strictly convex analytic domains as close to the sphere as desired in every fixed smooth norm, while the fixed remote singularity remains nonremovable for every nonzero parameter. It disproves replacing the special ellipsoidal structure by arbitrary analytic strict convexity in the eigenfunction-extension theorem. It does not refute local analytic boundary continuation, which holds here and is explicitly present on a fixed real neighborhood of the domains.

It supplies no original scattering counterexample: u_epsilon is a real standing-wave construction and has a real singular source at z, which lies in the exterior of Omega_epsilon. No coefficient-one plane plus globally source-free outgoing exterior field has been constructed. In particular it cannot be used to cancel the missing physical condition in a different auxiliary example.

The entire C006 CLOSED_ZERO_SURFACE_CATALOG proof and the complete C012 ellipsoid proof were read for the assigned bounded prior comparison. The former has no such external-pole perturbation; the latter only notes abstractly that a local analytic germ can become singular later. This independently written explicit test adds concrete evidence for that warning. No exhaustive literature search or novelty claim is made. The proof uses only the explicit radial Helmholtz equation, the ordinary analytic implicit-function theorem, elementary convexity, and constant-coefficient analyticity/unique continuation; no native verdict, numerical certificate, or infinite separated expansion is a premise.


# Fresh complete verification boundary

Independently verify the ENTIRE supplied theorem and proof, including uniform real-analytic IFT on all angular charts and a fixed parameter interval, each fixed C^m convergence, complete one-sided boundary, strict global convexity including the origin, exact weak eigenfunction status at the same k, and the true fixed exterior pole precluding every global regular continuation at every nonzero epsilon. This is a complete exact countertest to broadening an ellipsoidal extension theorem to arbitrary strictly convex analytic domains. It is NOT an original physical plane-wave scattering counterexample, has no outgoing source-free physical exterior, and does not solve the original Goal. No previous author review or native verdict is a premise.


Use AGENTS.md to verify the above proof for the statement.