# Exact atomic-incidence countertest to relative-kernel regularity

RH_MODE = RETHLAS_ONLY. This is a complete auxiliary-incidence statement prepared for the parent-owned fresh verifier. No helper verifier has been called. The original fixed coefficient-one single-plane uniqueness problem remains open in this packet.

The construction retains the actual Helmholtz equation, two one-sided real-analytic sound-soft obstacles, connected individual exteriors, complete zero Dirichlet boundaries, the same exact incident field for both, and the outgoing condition. It changes the incident field to a specified finite atomic superposition solely to test an overbroad incoming-regularity bridge. It is not a finite partial-wave scattering approximation.

# definition def:angular-grid

Set N = 128 and h = pi/N. For integers 0 <= a < N and 0 <= b < 2N define

    theta_a = (a + 1/2) h,
    phi_b = (b + 1/2) h,
    omega_ab = (sin(theta_a) cos(phi_b),
                sin(theta_a) sin(phi_b),
                cos(theta_a)),
    c_ab = pi sin(theta_a)/(4 N^2).

Define the finite positive measure and its dimensionless entire field by

    mu = sum_{a,b} c_ab delta_{omega_ab},
    V(y) = integral exp(i y dot omega) dmu(omega).

Every c_ab is strictly positive. The nodes are distinct: theta_a lie strictly between 0 and pi and are distinct; for each fixed theta_a, the azimuths are distinct modulo 2pi. Thus the support has exactly 2N^2 = 32768 points.

The antipodal involution is

    (a,b) -> (N - 1 - a, b + N modulo 2N).

It preserves c_ab and changes omega_ab to -omega_ab. Therefore V is real valued on real y and

    V(y) = pi/(4N^2) sum_{a,b} sin(theta_a) cos(y dot omega_ab).

It is a finite sum of entire real-analytic Helmholtz solutions, so

    (Delta_y + 1)V = 0

on all of R^3. For any prescribed k > 0, v(x) = V(kx) satisfies (Delta_x + k^2)v = 0 on all of R^3.

# lemma lem:tensor-midpoint

## statement

Let F be C^2 on [0,pi] x [0,2pi]. Let Q_N(F) be its product midpoint quadrature with mesh h = pi/N in both variables:

    Q_N(F) = h^2 sum_{a=0}^{N-1} sum_{b=0}^{2N-1} F(theta_a,phi_b).

If |F_{theta theta}| <= M_theta and |F_{phi phi}| <= M_phi throughout the rectangle, then

    |(1/(4pi)) integral_0^pi integral_0^{2pi} F dphi dtheta
       - Q_N(F)/(4pi)|
      <= pi^3 (M_theta + M_phi)/(48 N^2).

## proof

For a C^2 function f on an interval of length h with midpoint m, Taylor's formula with integral remainder gives

    |integral f(t) dt - h f(m)| <= sup|f''| h^3/24.

Indeed, the linear term has integral zero and the integral of (t-m)^2/2 is h^3/24. Summing cells gives length times h^2 sup|f''|/24.

Write the tensor error as the theta integration error applied to the exact phi integral, plus the theta midpoint rule applied to the phi integration error. The first absolute error is at most

    (pi h^2/24)(2pi M_theta);

the second is at most

    pi (2pi h^2 M_phi/24),

because the positive theta quadrature weights sum to pi. Dividing their sum by 4pi and substituting h = pi/N proves the estimate.

# lemma lem:uniform-radial-approximation

## statement

Write j(r) = sin(r)/r for r > 0, with j(0) = 1. For every unit vector eta and 0 <= r <= 7,

    |V(r eta) - j(r)| < 1/100,
    |partial_r V(r eta) - j'(r)| < 1/100.

More precisely, the upper bounds 127/24576 and 53/8192, respectively, apply with a strict inequality.

## proof

Let

    omega(theta,phi) =
      (sin(theta)cos(phi), sin(theta)sin(phi), cos(theta)).

The spherical average identity follows directly by rotating eta to the north pole and integrating t = cos(theta):

    (1/(4pi)) integral_S2 cos(r eta dot omega) dS(omega)
       = (1/2) integral_{-1}^1 cos(rt) dt
       = j(r).

Differentiation in r under this compact smooth integral also gives its derivative j'(r).

Put A(theta,phi) = eta dot omega(theta,phi). The quantities |A|, |A_theta|, |A_phi|, |A_{theta theta}|, and |A_{phi phi}| are each at most one. The last assertion follows from omega_{theta theta} = -omega and
omega_{phi phi} = (-sin(theta)cos(phi), -sin(theta)sin(phi), 0).

For any twice differentiable b on [-1,1], set F = b(A)sin(theta). Direct differentiation gives

    |F_{theta theta}| <= ||b''||_infinity
                            + 3||b'||_infinity + ||b||_infinity,
    |F_{phi phi}| <= ||b''||_infinity + ||b'||_infinity.

For b(t) = cos(rt) with r <= R, these bounds have sum

    2R^2 + 4R + 1.

For the differentiated integrand use b(t) = -t sin(rt). Its derivatives satisfy

    ||b||_infinity <= 1,
    ||b'||_infinity <= 1 + R,
    ||b''||_infinity <= 2R + R^2.

The corresponding sum is

    2R^2 + 8R + 5.

The quadrature in definition def:angular-grid is exactly Q_N(F)/(4pi). Thus lemma lem:tensor-midpoint yields value error at most

    pi^3 (2R^2 + 4R + 1)/(48N^2)

and radial derivative error at most

    pi^3 (2R^2 + 8R + 5)/(48N^2).

At R = 7 these numerator polynomials are 127 and 159. Since pi < 22/7 and (22/7)^3 < 32, the two errors are strictly below

    32 * 127/(48 * 128^2) = 127/24576 < 1/100,
    32 * 159/(48 * 128^2) = 53/8192 < 1/100.

All these inequalities are rational after the elementary bound pi < 22/7. No sampling of angles or floating-point residual is used.

# lemma lem:two-uniform-zero-shells

## statement

For n = 1,2, let I_n = [n pi - 1/4, n pi + 1/4]. For every eta in S^2, r -> V(r eta) has exactly one zero rho_n(eta) in I_n, strictly inside its endpoints. The functions rho_1 and rho_2 are real analytic on S^2, and

    pi - 1/4 < rho_1(eta) < pi + 1/4,
    2pi - 1/4 < rho_2(eta) < 2pi + 1/4.

At every r in I_n,

    (-1)^n partial_r V(r eta) > 1/8 - 1/100 > 0.

## proof

Every r in either I_n obeys 11/4 < r < 7, using 3 < pi < 22/7. Write r = n pi + s with |s| <= 1/4. Since

    (-1)^n j'(r) = (r cos(s) - sin(s))/r^2,

and cos(s) >= 31/32, |sin(s)| <= 1/4, it follows that

    (-1)^n j'(r)
       >= (31/32 - 1/(4r))/r
       > (31/32 - 1/11)/7
       = 309/2464
       > 1/8.

At either endpoint of I_n,

    |j(r)| = sin(1/4)/r
       > (1/4 - (1/4)^3/6)/7
       = 95/2688
       > 1/32.

The signs of j at the two endpoints are opposite: the sign at the lower endpoint is (-1)^{n+1}, and the sign at the upper endpoint is (-1)^n. Lemma lem:uniform-radial-approximation preserves these signs, since 1/100 < 1/32, and gives the stated signed derivative bound throughout I_n. The intermediate value theorem therefore gives one root, and strict monotonicity gives uniqueness.

In any real-analytic coordinate chart on S^2, the function (r,eta) -> V(r eta) is real analytic and its r derivative does not vanish at the root. The real-analytic implicit function theorem gives a real-analytic local root function. The uniqueness of the root in I_n makes all these local functions agree on overlaps. Hence they glue to the globally defined real-analytic rho_n.

The real-analytic implicit function theorem used here has its usual elementary local statement: if a real-analytic function F(r,z) has F(r_0,z_0)=0 and partial_r F(r_0,z_0) != 0, its nearby zero set is the graph of a unique real-analytic r = rho(z). No scattering regularity or angular-density theorem is imported in this step.

# lemma lem:exact-admissible-obstacles

## statement

For k > 0 and n = 1,2, set

    D_n = {0} union
          {x != 0 : k|x| < rho_n(x/|x|)}.

Then D_n is a bounded open set with one-sided real-analytic boundary

    Gamma_n = { k^(-1) rho_n(eta) eta : eta in S^2 }.

Its exterior R^3 \ closure(D_n) is connected. Moreover,

    closure(D_1) is contained in D_2,

and v(x) = V(kx) is exactly zero on all of Gamma_1 and Gamma_2.

## proof

The strict positive lower bound rho_n > n pi - 1/4 implies that D_n contains a neighborhood of zero, so its definition is open at zero. Openness at every other point follows from continuity. The upper bound on rho_n makes it bounded.

The radial graph map eta -> k^(-1)rho_n(eta)eta is injective. Its inverse on the image is x -> x/|x|, so the image is an embedded sphere. For a tangent vector xi at eta, its differential is

    k^(-1)[(d rho_n)_eta(xi) eta + rho_n(eta) xi].

The orthogonality of eta and xi and the strict positivity of rho_n show that this differential is injective. The map is real analytic, hence Gamma_n is an embedded real-analytic hypersurface.

There is also a direct one-sided defining function near the graph:

    f_n(x) = k|x| - rho_n(x/|x|).

It is real analytic away from zero, and its radial derivative is k, so its gradient is nonzero on Gamma_n. The set D_n is precisely f_n < 0 near Gamma_n. The positive lower bound for rho_n keeps this argument away from zero and establishes the required one-sided boundary property. The radial description shows that Gamma_n is the whole boundary and that closure(D_n) is given by the corresponding non-strict radial inequality.

Every point in the exterior can be joined by its outward radial ray to a common sphere of sufficiently large radius. That sphere lies outside D_n and is path connected. Thus the exterior is path connected.

The uniform gap

    pi + 1/4 < 2pi - 1/4

shows closure(D_1) is contained in D_2. In particular the sets are distinct. Finally each boundary point obeys kx = rho_n(eta)eta, and the exact root equation in lemma lem:two-uniform-zero-shells gives v(x)=0. This is an exact boundary equation, not an approximate zero.

# lemma lem:physical-zero-scattering

## statement

For each obstacle D_n in lemma lem:exact-admissible-obstacles, use the exact same entire incident field v. Its physical outgoing sound-soft scattered field is identically zero. Therefore both full complex far-field patterns are exactly the zero function.

## proof

Set u_n^s = 0 and U_n = v on the connected exterior of D_n. By definition def:angular-grid,

    (Delta + k^2)u_n^s = 0,

and by lemma lem:exact-admissible-obstacles, U_n vanishes on the full boundary. The zero scattered field satisfies the outgoing Sommerfeld condition exactly. Thus it is an admissible scattering solution.

For completeness, the uniqueness fact identifying this as the physical solution is: if D is bounded with smooth boundary and connected exterior, k > 0, and w solves the homogeneous Helmholtz equation in the exterior, has zero Dirichlet trace on the whole boundary, and is outgoing, then w = 0. The standard proof is Green's identity on the smooth exterior truncated by a sphere enclosing D. Its imaginary part says the outgoing flux has zero imaginary part. The outgoing expansion w = exp(ikr)w_infinity(eta)/r + O(r^(-2)) then gives k integral |w_infinity|^2 = 0. One can see the final Rellich step directly by expanding the outgoing field outside the enclosing sphere into spherical harmonics: each radial coefficient is a multiple of the outgoing spherical Hankel function h_l^(1)(kr), whose far-field coefficient is nonzero. Vanishing of w_infinity sets every multiple to zero. Thus w vanishes outside that sphere, and unique continuation for the constant-coefficient Helmholtz equation makes it vanish in the connected exterior. Smooth boundary regularity justifies the Green identity. This also proves uniqueness for the finite incident superposition because the difference of two scattering solutions has precisely these homogeneous conditions.

These classical foundations concern outgoing solutions at fixed positive real frequency; no condition excluding interior Dirichlet eigenvalues is required. In this construction the zero scattered field itself is exact, so no numerical far-field approximation enters.

# lemma lem:atomic-incidence-is-not-regular-herglotz

## statement

There does not exist g in L^2(S^2,dS) such that

    V(kx) = integral_S2 exp(i k x dot omega) g(omega) dS(omega)

on any nonempty open subset of R^3.

## proof

Assume such a g exists. Since S^2 has finite area, g is in L^1, and

    lambda = mu - g dS

is a finite complex Borel measure on S^2. Its angular Fourier integral

    W(x) = integral_S2 exp(i k x dot omega) dlambda(omega)

is real analytic on all of R^3: termwise differentiation and the locally uniformly convergent exponential series are justified by compact support and finite total variation. Since W vanishes on a nonempty open set, the real-analytic identity theorem makes it vanish everywhere on the connected R^3.

Differentiating at zero gives

    integral_S2 omega^alpha dlambda(omega) = 0

for every multi-index alpha, because k > 0. Restrictions to S^2 of coordinate polynomials form a unital real algebra separating points, hence are uniformly dense in the real continuous functions on S^2 by the Stone-Weierstrass theorem. Applying this to real and imaginary parts, lambda integrates every complex continuous function to zero. Uniqueness of finite Borel measures from their integrals against continuous functions gives lambda = 0.

But a singleton node {omega_ab} has mu-measure c_ab > 0 and g dS-measure zero. This contradicts lambda = 0. Therefore no such g exists.

The elementary functional-analytic facts used here are: the Stone-Weierstrass density theorem for a unital real subalgebra of C(K,R) separating points of a compact Hausdorff space K, and uniqueness of finite regular Borel measures from integration against C(K). They are applied to K = S^2 and coordinate polynomials; no completeness claim about a scattering map is assumed.

# theorem thm:actual-obstacle-atomic-relative-kernel

## statement

For every real k > 0 there exist two distinct bounded open obstacles D_1 and D_2 in R^3 with real-analytic boundaries, with closure(D_1) contained in D_2, and with connected exteriors, and a nonzero positive finite atomic measure mu on S^2 supported at exactly 32768 distinct directions, such that the entire incident field v(x) = integral_{S^2} exp(i k x dot omega) dmu(omega) is real valued and vanishes on both complete obstacle boundaries. For this same incident field the physical outgoing sound-soft scattered fields for D_1 and D_2 are both identically zero, so their full complex far fields agree exactly. The field v cannot agree on any nonempty open set with a Herglotz wave having an L^2(S^2) density. Thus even for distinct nested real-analytic sound-soft obstacles the kernel of the relative far-field map, when defined on finite angular measures, need not consist of regular Herglotz densities. The constructed incidence is a finite superposition of many plane waves, not the coefficient-one single plane wave in the original target.

## hypotheses and dependencies

Only k > 0 is assumed. The measure, field and two domains are the deterministic objects in definition def:angular-grid and lemma lem:exact-admissible-obstacles. Dependencies are the six preceding lemmas, all proved in this packet. Elementary implicit-function, identity, approximation and outgoing uniqueness facts are stated at their uses. No research-paper result, previous proof-verifier verdict, or finite-dimensional-kernel assertion is a premise.

## proof

Use exactly the measure mu and field v(x)=V(kx) in definition def:angular-grid and the domains D_1,D_2 in lemma lem:exact-admissible-obstacles. That definition proves positivity, atomicity, the exact support count, real-valuedness and the entire Helmholtz equation. The midpoint and zero-shell lemmas establish the exact radial root functions. Lemma lem:exact-admissible-obstacles proves all geometric and boundary hypotheses, including strict nesting and connected exteriors. Lemma lem:physical-zero-scattering proves exact equality of the physical full far fields. Lemma lem:atomic-incidence-is-not-regular-herglotz rules out every L^2 angular representation even locally.

For clarity, the relative far-field map on finite measures is defined by linear superposition of the usual plane-wave scattering solutions:

    (F_{D_1} - F_{D_2})lambda
        = far field for incident integral exp(ik x dot omega) dlambda(omega)
          at D_1
          minus the corresponding far field at D_2.

For the finite measure mu this superposition is a finite sum and has no functional-analytic extension ambiguity. The exact zero scattering just proved gives

    F_{D_1}mu = F_{D_2}mu = 0.

Thus mu is in the relative kernel, and it is not an L^2 density. This disproves the universal regularity bridge for actual distinct nested analytic obstacles.

## scope limitations and first unsupported arrow

The entire incident field here is a real finite superposition of 32768 plane waves. Its positive atomic measure is antipodally symmetric. It is not the coefficient-one exp(ik x dot d) for any d, and neither scaling nor a rotation changes a measure with 32768 distinct positive atoms into one delta mass. Consequently the theorem does not construct a pair for the original single-plane target and does not prove its uniqueness.

The first unsupported arrow for the original objective is:

    Full same-data Dirichlet matching for a coefficient-one single plane
    => exclusion of an isolated distinct admissible obstacle pair.

The present theorem demonstrates that an intermediate assertion of incoming-density regularity for all actual-obstacle relative kernels cannot justify that arrow. Any replacement must use a property specific to the prescribed single incidence or otherwise distinguish it from this exact auxiliary pair.

## reproducibility

The definitions specify every angular node, weight, root interval and obstacle without numerical selection. The exact rational checks of all coarse inequalities are in check_constants.py, with the actual output preserved as check_constants_raw.json. Execute with the already installed authorized Python. That script checks only rational inequalities in the analytic proof; it neither approximates the nodal surfaces nor numerically certifies scattering. Exact equality of boundary values and far fields follows from the root definitions and the identically zero scattered fields, respectively.

No original-target verified blueprint is asserted. This complete scoped candidate is awaiting the parent-owned fresh native proof verification.

