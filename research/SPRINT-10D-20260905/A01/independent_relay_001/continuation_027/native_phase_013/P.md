# Complete proof of the physical current test

## Hypotheses, dependency boundary and use

This proof uses the exact coefficient-one plane and actual outgoing Dirichlet solutions. No theorem from phases001--012 and no historical verifier verdict is a premise. The construction below solves the full exterior problem by an operator inverse; all spherical modes remain in that inverse. Numerical sphere probes are not used. The conclusion concerns a proposed physical current mechanism, not the original uniqueness alternative.

The elementary analytic tools used are completeness of spherical harmonics, the trace theorem on a smooth annulus, Poincare's inequality with a nonempty Dirichlet boundary, the Hilbert-space coercive-form inverse, the convergent Neumann-series inverse, local elliptic regularity for a smooth uniformly elliptic operator with homogeneous smooth Dirichlet data, integration by parts, and the path-lifting criterion for the circle. The needed operator construction, parameter derivatives, cutoff argument and physical transformations are supplied below. Local elliptic regularity is used only on compact sets and in a collar of the inner boundary, away from the artificial outer boundary; it is not an all-radius analytic-continuation assumption.

Primary diagnostic reading: Bostelmann, Cadamuro and Lechner, Quantum backflow and scattering, arXiv:1703.04597v2, paper_id BCL2017, Theorem 2 and its proof. Their setting is a one-dimensional Schroedinger operator with real potential V satisfying integral (1+|x|)|V(x)| dx<infinity, and superpositions of incoming positive-momentum states. Their two conclusions are unboundedness above of the smeared incoming-current operator for positive test functions, and existence, at every point, of normalized positive-momentum incoming states with point current tending to minus infinity. The proof uses high-momentum sequences and bounds on scattering eigenfunctions. Those are not a monochromatic plane at one fixed k in a three-dimensional sound-soft exterior. Their theorem is NOT invoked here. It diagnoses why incoming direction alone is not a positivity proof; the fixed-plane physical test is proved independently below. The complete paper was downloaded and its definitions, Theorem 2 and carrying argument were read in lit.pdf/lit.txt. No missing dependency of that paper is used as a black box.

## 1. The full small-frequency, moving-boundary problem

Rotate coordinates so d=e_z,e=e_x and write v(theta)=theta_x theta_z and rho_t=1+t v. Work initially with dimensionless y, r=|y|, mu=theta_z. For all sufficiently small real |t|, rho_t is positive and its radial graph is embedded, real analytic and strictly convex: the first and second fundamental forms vary continuously in C^2 from those of the unit sphere, whose principal curvatures are strictly positive. Its inside is a bounded one-sided open set, and its exterior is connected by radial paths. All subsequent parameter neighborhoods can be decreased while retaining these properties.

Here is an all-mode analytic construction of the exact exterior solution of (Delta+epsilon^2)U=0, U=0 on r=rho_t, incident p_epsilon=exp(i epsilon z). Choose R=2 and a smooth radial change of variables on 1<=r<=R which is r+t chi(r)v(theta) near r=1 and equals r near R; chi(1)=1, chi=0 near R. Its Jacobian stays positive for small real t, and its coefficient matrices depend analytically on complex t in each fixed smooth norm. It maps the whole inner sphere to the actual wall and fixes the outer sphere. The pulled-back weak forms therefore vary analytically and by O(|t|+|epsilon|^2) as maps H^1 to its dual. Impose the exact outgoing Dirichlet-to-Neumann map on r=R on U-p_epsilon.

For degree l this map has eigenvalue

 beta_l(epsilon)=epsilon h_l'(epsilon R)/h_l(epsilon R),

where h_l=j_l+i y_l is the outgoing spherical Hankel function. At epsilon=0 its removable value is -(l+1)/R. To check uniformity in ALL l, the elementary finite Hankel formula, obtainable by induction from h_0=-i exp(iz)/z and h_1=-exp(iz)(z+i)/z^2, gives

 h_l(z)=-i (2l-1)!! z^(-l-1) exp(iz) P_l(z),
 P_l(z)=sum_(p=0)^l r_(l,p)(-iz)^p/p!,
 r_(l,p)=product_(j=0)^(p-1) 2(l-j)/(2l-j),

with r_(l,0)=1 and P_0=1. For l>=1 and 1<=p<=l, 0<r_(l,p)<=1, and r_(l,1)=1. Thus for |z|<1/4,

 |P_l(z)-1|<=exp(|z|)-1<1/2,  |P_l'(z)|<=exp(|z|),

uniformly in l. Consequently

 beta_l=-(l+1)/R+i epsilon+epsilon P_l'(epsilon R)/P_l(epsilon R)

is analytic near zero, its difference from beta_l(0) is uniformly O(|epsilon|), and beta_l'(0)=i for l=0 and 0 for l>=1. The diagonal map T_epsilon-T_0 is therefore analytic and O(|epsilon|) even from H^(1/2)(S_R) to itself, hence also into H^(-1/2). Analyticity in the operator norm follows by the uniform complex-disk bound and Cauchy's estimates. No finite spectrum is substituted here.

Let H be H^1 on the reference annulus with zero inner trace. At (epsilon,t)=(0,0) the form is

 a_0(u,w)=integral grad u dot grad(conj(w))-integral_(S_R) (T_0 u)conj(w).

The surface term is nonnegative, since -T_0 has eigenvalues (l+1)/R. Poincare's inequality with zero inner trace makes a_0 coercive in H^1. The associated operator H->H* has a bounded inverse: identify H with its Hilbert dual by its norm, apply the positive lower bound to the self-adjoint positive operator, whose range is closed and has zero orthogonal complement. For small complex epsilon,t the perturbed operator is a_0 plus a small bounded operator, so its inverse is the convergent full Neumann series. The boundary right-hand side is partial_r p_epsilon-T_epsilon p_epsilon on S_R and is analytic in epsilon. This constructs U analytically in (epsilon,t) in H^1.

The pullback coefficients are smooth and uniformly elliptic. Local interior estimates and homogeneous Dirichlet boundary estimates in the inner collar give the usual H^(m+2) bound by the H^1 norm and H^m forcing on slightly larger compact collars. They may be obtained by tangential difference quotients, the equation for the second normal derivative, and induction; the leading normal coefficient stays uniformly nonzero. Applying these estimates to parameter derivatives, or to the holomorphic H^1 family with uniform estimates followed by Cauchy, gives analyticity in every fixed inner-collar C^m norm. Only finitely many such norms are needed below. This supplies actual convergent remainders for the derivatives of the field and its normal trace.

Extending U-p_epsilon across S_R by the outgoing harmonic expansion with those complete trace coefficients gives a Helmholtz solution on the whole exterior; the exact DtN condition matches both traces. For each positive real epsilon it is outgoing. The denominators above do not vanish in the parameter neighborhood. Uniqueness is the standard direct argument: the imaginary Green identity for a zero-Dirichlet outgoing difference gives zero far-field norm; its spherical outgoing expansion is then zero outside a sphere, and analytic continuation in the connected exterior makes the difference zero everywhere. Thus this is the ACTUAL coefficient-one-plane sound-soft solution, including all multipoles.

For use below, its full outgoing representation is

 s(y)=-integral_(Sigma_t) exp(i epsilon |y-z|)/(4*pi*|y-z|) f_(epsilon,t)(z) dS_z,  (1)

f=partial_n U, normal into the exterior. Derive (1) by Green's identity between a finite enclosing sphere and Sigma_t, cancel the incident entire field by its interior Green identity, and take the outgoing spherical limit on the outer sphere. Equivalently the difference from this layer has zero outgoing exterior Cauchy data. This representation retains the actual normal derivative, not an arbitrary surface load. The uniform collar estimates give a uniform bound on integral |f| dS for small real epsilon,t.

## 2. The exact first frequency coefficient and shape coefficient

Let h_t be the real exterior harmonic capacitary field, h_t=0 on Sigma_t and h_t=1-c_t/r+O(r^-2) at infinity. It is precisely U_(0,t) from Section 1; c_t is real. Let w_t be the real exterior harmonic field zero on Sigma_t with w_t=z+O(r^-1) at infinity. Existence of w_t follows by solving the decaying exterior Laplace Dirichlet problem with boundary data -z and adding z. The same coercive construction at epsilon=0 proves existence and uniqueness; all fields and their inner normal traces depend analytically on t.

Differentiate (1) at epsilon=0 on any fixed exterior compact set. The derivative of its kernel has constant value i/(4*pi). Also c_t=(1/(4*pi)) integral_(Sigma_t) partial_n h_t dS, by the far-field coefficient of (1) at zero. It follows that partial_epsilon U|_0 is harmonic, zero on the wall, and has behavior iz-i c_t+O(r^-1) at infinity. There is no interchange with the far-field limit: differentiating (1) first yields a decaying Laplace layer plus the displayed constant. Uniqueness for decaying harmonic exterior functions gives

 U_(epsilon,t)=h_t+i epsilon(w_t-c_t h_t)+O(epsilon^2)  (2)

in every fixed collar C^m norm. Put F_t=partial_n h_t and G_t=partial_n w_t. Near t=0, F_t is uniformly positive since F_0=1. The dimensionless boundary normal trace is

 f_(epsilon,t)=F_t+i epsilon(G_t-c_t F_t)+O(epsilon^2).

In particular its tangential phase gradient is

 g_(epsilon,t)=epsilon grad_(Sigma_t)(G_t/F_t)+O(epsilon^2),  (3)

since c_t is independent of the boundary point. This is a statement about the actual trace of Section 1.

We compute the derivative of G_t/F_t exactly. All functions in the next calculation are pulled back to the radial angular label theta. At t=0,

 h_0=1-r^-1,  w_0=(r-r^-2)mu,  F_0=1, G_0=3mu.

The Eulerian shape derivatives are decaying exterior harmonic functions with boundary values -v and -3v mu. Since v=theta_x theta_z has degree two, the first is -r^-3 v. For the second use the exact harmonic decomposition on the sphere

 v mu=theta_x theta_z^2=H_3(theta)+(1/5)theta_x,
 H_3(y)=x z^2-(1/5)x(x^2+y^2+z^2).

H_3 is homogeneous harmonic of degree three: Delta(x z^2)=2x and Delta(x r^2)=10x. Therefore

 partial_t w_t|_0=-3r^-4 H_3(theta)-(3/5)r^-2 theta_x.

For a zero Dirichlet field, differentiating its normal derivative on the moving radial wall adds v times its second radial derivative; the first normal tilt has zero contribution because the tangential gradient of the base zero trace is zero. Since h_0''(1)=-2 and w_0''(1)=-6mu, we get

 F'_0=-2v+3v=v,
 G'_0=-6mu v+12H_3+(6/5)theta_x=6mu v-(6/5)theta_x.

Consequently

 G_t/F_t=3mu+3t[mu v-(2/5)theta_x]+O(t^2).  (4)

This exact finite harmonic calculation computes a derivative of the full inverse; it does not truncate the solution at nonzero t or epsilon.

## 3. The actual support point and the coefficient -6/5

Let q_t be the maximum of z on Sigma_t. Strict convexity gives its uniqueness, and its normal is e_z. In the angular chart theta=(X,Y,sqrt(1-X^2-Y^2)), the height is rho_t theta_z=1-(X^2+Y^2)/2+tX+terms of higher total order. The critical point theorem gives

 theta(q_t)=e_z+t e_x+O(t^2).

Differentiate (4) in the tangent direction which equals e_x in physical coordinates at q_t. The change of chart metric is identity plus O(t); because the base derivative vanishes at t=0, this does not change its first t coefficient. The derivative of 3mu at the displaced critical point is -3t+O(t^2). The derivative of the bracket at the north pole is 1-2/5=3/5. Hence

 [grad_(Sigma_t)(G_t/F_t)](q_t) dot e_x=-(6/5)t+O(t^2).  (5)

The exact function g_(epsilon,t)(q_t) dot e_x is real analytic in the two real parameters. It vanishes for epsilon=0 for all small real t, since f_(0,t)=F_t is real positive. It vanishes for t=0 for all sufficiently small real epsilon, since the ball and its plane-wave solution are axisymmetric and the support point is the north pole. Equations (3)--(5) thus imply, by division of its convergent two-variable power series by epsilon t,

 g_(epsilon,t)(q_t) dot e_x=epsilon t[-6/5+O(|epsilon|+|t|)].  (6)

In particular the tangent vector g(q_t) is nonzero whenever epsilon,t are sufficiently small and positive. This factorization is why no uncontrolled O(epsilon^2) term is compared against arbitrarily small t.

## 4. Backward current follows on the genuine exterior

Write n for signed distance into the exterior of Sigma_t and f=partial_n U at n=0. The collar expansion of the actual field is

 U=n f+(n^2/2)b+O(n^3).

At n=0 the Helmholtz equation gives b=-H f, where H=div n is the real mean-curvature sum; the tangential Laplacian of the zero boundary trace vanishes. Expanding Im(conj(U) grad U) therefore gives

 J_tangent=n^2 Im(conj(f) grad_(Sigma_t)f)+O(n^3),
 J_normal=O(n^3).  (7)

In the normal calculation the possible n^2 coefficient is (1/2)Im(conj(f)b)=0. Thus the whole current, not merely its tangential part by assumption, satisfies (7).

Let z restricted to Sigma_t be its height function. At its strict convex maximum q_t its surface Hessian is negative definite. Since g(q_t)!=0, take a surface curve gamma(s) with gamma(0)=q_t and gamma'(0)=g(q_t). Differentiating g dot grad_(Sigma_t)z at s=0 gives Hess_(Sigma_t)z(g(q_t),g(q_t))<0; its value at s=0 is zero. For some sufficiently small s>0 it is strictly negative at gamma(s). Since Im(conj(f)grad f)=|f|^2 g and f remains nonzero, equation (7) yields J dot e_z<0 at gamma(s)+n n(gamma(s)) for sufficiently small n>0. Strict inequality persists on an open exterior neighborhood. No finite coefficient residual is used to impose the whole boundary: U already solves that boundary exactly by Section 1.

## 5. The same examples are zero-free on their WHOLE exteriors

For each small real t the harmonic h_t is positive in its connected exterior. Indeed it tends to 1 at infinity; the maximum principle on large truncated domains gives h_t>=0, and an interior zero would, by the ball mean-value property, force h_t to vanish identically. Near the wall its positive normal trace follows also directly by uniform closeness to F_0=1. Compactness in t gives uniform positive lower bounds away from a fixed small boundary collar on any fixed exterior compact annulus. Uniform C^1 convergence in (2) makes the complex U nonzero in that annulus for small positive epsilon. In the collar, write U=n[f+O(n)] with |f| bounded uniformly below, and use uniform second derivatives to get nonvanishing for every n>0 in a sufficiently small common collar.

This covers all points within a fixed large sphere. To cover the unbounded region, (1) and the uniform bound M on integral |f|/(4*pi) give for real epsilon and r>rho_max

 |s(y)|<=M/(r-rho_max).

Choose a fixed R_* large enough that the right side is less than 1/2 for r>=R_*. The plane has modulus exactly one, so U cannot vanish there. The previously proved compact/collar convergence covers everything up to R_*. Shrinking the common rectangle in epsilon,t proves zero-freeness on the entire exterior, with both parameters independently small. This argument handles all radii at a single nonzero parameter and uses the physical source density; it is not the growing-radius/vanishing-parameter quantifier exchange from earlier routes.

The radial exterior of these strictly convex bodies is diffeomorphic to S^2 times (0,infinity), hence simply connected. A smooth nonzero complex function on a simply connected domain has a single-valued real phase: locally Im(dU/U) is d arg U, and its integrals around loops vanish by a contraction, so path integration supplies the lift. Thus the same examples have a global phase despite their negative longitudinal current. Zero-freeness directly excludes an additional whole zero wall contained in their open exteriors; it does not exclude a different smaller obstacle inside them.

## 6. Bounded whole-zero chambers: exact current and phase-period identities

Now work at the original arbitrary k,d and with ANY original physical U. Suppose Omega has the stated smooth bounded whole-zero-boundary properties. Throughout its closure the current is smooth, and

 div J=Im(grad(conj(U)) dot grad U+conj(U) Delta U)=0,

since the first term is real and Delta U=-k^2 U. On the whole boundary J=0, without dividing by a normal derivative. Integration of div((x dot d)J) therefore gives

 integral_Omega J dot d=0.  (8)

The real-analytic function J dot d cannot be identically zero on the nonempty open Omega: otherwise analytic continuation in the connected physical exterior would make it identically zero there, whereas the plane plus outgoing asymptotics give J dot d=k+O(1/r) at infinity. The derivative far-field expansion follows from the full outgoing spherical expansion outside a sphere, or Green representation. Hence (8) and continuity force BOTH positive and negative values in Omega.

Here is the phase argument, including critical interior zeros and the whole boundary. Take any connected component V of Omega minus Z. Suppose, toward contradiction, it has a single-valued smooth real phase phi, U=|U|exp(i phi) on V. Then

 J=|U|^2 grad phi,  |U|^2|grad phi|^2<=|grad U|^2.  (9)

Let chi_delta be a smooth boundary cutoff equal to zero where dist(x,partial Omega)<delta, equal to one where that distance>2delta, and with gradient bounded by C/delta. Let eta_epsilon(|U|) vanish for |U|<=epsilon and equal one for |U|>=2epsilon, with derivative bounded by C/epsilon. Use chi_delta eta_epsilon atan(phi) on V and zero on the other components as a test function for div J=0. For fixed epsilon,delta this is legitimate: the cutoffs remove the boundary and the zero set, phase derivatives are bounded on the remaining compact sets by |grad U|/epsilon, and the component indicator has no transition where |U|>=epsilon. Smooth approximation gives the same identity if needed. We obtain

 integral_V chi_delta eta_epsilon |U|^2 |grad phi|^2/(1+phi^2)
 =-integral_V atan(phi) J dot grad(chi_delta eta_epsilon).  (10)

The absolute value of the boundary-cutoff term is O(delta), uniformly in epsilon. Indeed U=0 on the entire smooth boundary and U is C^1 up to it, so |U|<=C dist, |grad U|<=C, |J|<=C dist. The collar volume is O(delta), atan is bounded, and |grad chi_delta|<=C/delta. The zero-set cutoff term is bounded by

 C integral_(0<|U|<2epsilon) |grad U|^2.  (11)

This follows from |J|<=|U||grad U| and |grad|U||<=|grad U|. It tends to zero: the sets 0<|U|<2epsilon decrease to the empty set and |grad U|^2 is integrable on the bounded smooth Omega. No regularity, codimension, nonzero normal derivative or analyticity of the zero set is assumed in this cutoff. Let delta tend to zero and then epsilon to zero in (10). By (9) and dominated convergence the left side becomes the nonnegative full integral on V, and the right side becomes zero. Thus grad phi=0 everywhere on V.

U has constant complex phase on the nonempty open V. The real Helmholtz solution Im(exp(-i alpha)U), where alpha is that phase, is zero there and so is zero throughout the connected physical exterior by real-analytic continuation. This is impossible for the original incident plane. To see it without a flux normalization, choose a unit e perpendicular to d and set x=c d+R e. The outgoing s is O(1/R), while Im(exp(-i alpha)exp(ikc)) would have to tend to zero for EVERY real c. No fixed alpha can make all these values zero.

Therefore no such phase lift exists on V. The one-form alpha_U=Im(dU/U) is locally d arg U. Its integral around a closed loop is 2*pi times an integer, the winding of the nonzero complex value U along that loop. If every such integral were zero, path integration from a base point in the connected open V would define a single-valued smooth real phase, which was just contradicted. There is consequently a loop with a nonzero integer period, as stated. This proof permits arbitrary critical zeros and arbitrary topology of V. It never deletes the original normal-derivative surface sources or compares fields in a disconnected common-exterior pocket.

## 7. Scaling, scope and the actual remaining implication

Return from y to x=(epsilon/k)y and rotate the two coordinate axes to the prescribed d,e. The incident exp(i epsilon y_z) becomes exactly exp(ik x dot d), with coefficient one. The scaled obstacle is precisely the D_(epsilon,t) in the statement. The scaled outgoing field solves the Helmholtz equation at the original k, is outgoing, and has zero total trace on its whole boundary. The physical current is (k/epsilon) times the dimensionless current, so its longitudinal sign is unchanged. Smoothness, convexity, distinct points and zero-freeness are preserved. No varying-k target has been substituted; epsilon changes the obstacle size at fixed k.

The constructed single obstacle refutes the sufficient forward-current claim; it is not an original counterpair. The full phase-period argument is a surviving necessary condition for a bounded whole-zero chamber of an actual field. To turn that condition into general pair uniqueness one would still need a new physical argument excluding the required periods/chambers for every actual pair and addressing any nonsmooth or inaccessible overlap geometry. The plane/radiation condition makes all sufficiently distant loops trivial, since U=exp(ik x dot d)[1+O(1/r)], but it supplies no contraction of interior loops through zeros or obstacle topology. We do not infer that missing contraction. No original alternative is accepted here.

Reproducibility: Sections 2--3 use exact polynomial identities and the rational coefficient -6/5. check.py/check.json independently evaluate the homogeneous harmonic identity and that coefficient with fractions. probe.py/probe.json preserve the earlier exploratory full-sphere grid, unused in this proof. The full statement/proof strings are saved by write_bytes in m.py and req1.json; no earlier file is overwritten.

# Selected theorem

## statement
# Physical current test and the surviving phase-period obstruction

Fix the original k>0 and d in S^2, and choose any unit e perpendicular to d. For epsilon>0 and real t define the actual obstacle

 D_(epsilon,t)={0} union {x!=0: k|x|/epsilon < 1+t (theta dot e)(theta dot d)}, theta=x/|x|.

There exist epsilon_0,t_0>0 such that for every 0<epsilon<epsilon_0 and 0<t<t_0 these are bounded open one-sided real-analytic strictly convex obstacles with connected exteriors. Let U_(epsilon,t)=exp(ik x dot d)+s_(epsilon,t) be their unique sound-soft outgoing solutions, with incident coefficient exactly one. Then:

1. U has no zeros in its open exterior, yet its actual current J=Im(conj(U) grad_x U) satisfies J dot d<0 on a nonempty exterior open set. In particular forward current positivity is false even for arbitrarily small analytic perturbations of small balls in the ORIGINAL incident class. This construction is a single-obstacle countertest, not an isoscattering pair.

2. In dimensionless coordinates y=kx/epsilon, let q_t be the unique highest boundary point in direction d, and f_(epsilon,t)=partial_n U on the dimensionless boundary, with exterior unit normal. The tangential phase gradient g=Im(conj(f) grad_boundary f)/|f|^2 obeys

 g(q_t) dot e=epsilon t[-6/5+O(epsilon)+O(t)]

jointly near (0,0). This is a Taylor coefficient of the ACTUAL full exterior solution, with a convergent parameter construction and uniform local remainder, not a finite-multipole replacement for that solution.

3. Let D be ANY original admissible obstacle and U=exp(ik x dot d)+s its physical field. Suppose Omega is a bounded connected C-infinity open set contained in G_D, with compact closure in closure(G_D), U smooth on closure(Omega), and U=0 on its WHOLE boundary. Its boundary may include portions of boundary(D). Put Z={x in Omega:U(x)=0}. For every connected component V of Omega minus Z, there exists a closed piecewise smooth loop gamma in V with

 (1/(2*pi)) integral_gamma Im(dU/U) in Z minus {0}.

Also integral_Omega J dot d=0, and J dot d takes BOTH positive and negative values in Omega. Thus a whole bounded zero chamber necessarily carries a nontrivial phase period in each of its nonzero components. If U has a single-valued real phase on such a component, the chamber is impossible. This conclusion does not assume that every period comes from a regular vortex curve; obstacle topology and critical zero sets are not discarded.

In particular the obstacles of parts 1--2 have a global single-valued exterior phase, so backward current alone does not create a second exterior zero wall or a phase period. None of these statements proves full-class uniqueness, supplies a distinct original same-data pair, or excludes smaller obstacles hidden inside a given D. No reduction of every nonnested pair to the smooth Omega in part 3 is asserted.

## proof
Sections 1--7 above prove the complete selected statement.
