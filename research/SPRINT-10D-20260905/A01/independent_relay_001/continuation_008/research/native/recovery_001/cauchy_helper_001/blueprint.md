# Exact nonzero-scattering countertest to relative-kernel regularity

RH_MODE = RETHLAS_ONLY. This is a complete auxiliary-incidence statement prepared for the parent-owned fresh verifier. No helper verifier has been called. The original fixed coefficient-one single-plane uniqueness problem remains open in this packet. This recovery candidate preserves the earlier zero-scattering version and embeds all six of its carrying lemmas below before proving the nonzero variant.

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


# definition def:nonzero-common-scattering

Continue to use the exact N=128, mu and V of definition def:angular-grid. Put c = 1/100, and define

    lambda = mu + (i c/(4pi)) dS,
    v_c(x) = V(kx) + i c j(k|x|),
    s_c(x) = -c exp(i k|x|)/(k|x|),                 x != 0,
    W_c(y) = V(y) - c cos(|y|)/|y|,                y != 0.

The spherical average identity proved in lemma lem:uniform-radial-approximation gives

    v_c(x) = integral_S2 exp(i k x dot omega) dlambda(omega).

The function j(k|x|) extends real analytically across zero by its power series

    sum_{m=0}^infinity (-1)^m k^(2m)(x dot x)^m/(2m+1)!.

Thus v_c is an entire real-analytic Helmholtz solution on R^3. The field s_c is an outgoing radial Helmholtz solution away from zero. On R^3 \ {0} the exact cancellation of imaginary radial terms gives

    v_c(x) + s_c(x)
       = V(kx) + i c sin(k|x|)/(k|x|)
             - c[cos(k|x|) + i sin(k|x|)]/(k|x|)
       = W_c(kx).

In particular the total field is real valued wherever it is defined. Its singularity at zero will lie inside both obstacles, not in either physical exterior.

# lemma lem:nonzero-root-control

## statement

For n=1,2 and every eta in S^2 there is a unique root rho_{n,c}(eta) of

    W_c(r eta)=0

in I_n=[n pi-1/4,n pi+1/4], strictly inside that interval. The functions rho_{n,c} are real analytic on S^2 and, throughout each shell,

    |W_c(r eta)-j(r)| < 3/220 < 1/50,
    |partial_r W_c(r eta)-j'(r)| < 181/12100 < 1/50,
    (-1)^n partial_r W_c(r eta) > 1/8-1/50 > 0.

The signs at the two endpoints agree with those of j and are opposite.

## proof

On either I_n the already proved elementary radius bounds give 11/4 < r < 7. Lemma lem:uniform-radial-approximation and |cos r|<=1 therefore give

    |W_c(r eta)-j(r)|
       <= |V(r eta)-j(r)| + c/r
       < 1/100 + (1/100)(4/11)
       = 3/220 < 1/50.

Since

    partial_r[-c cos r/r] = c(sin r/r + cos r/r^2),

the derivative error satisfies

    |partial_r W_c(r eta)-j'(r)|
       < 1/100 + (1/100)(4/11 + 16/121)
       = 181/12100 < 1/50.

Lemma lem:two-uniform-zero-shells proved the radial sinc itself has endpoint absolute values greater than 1/32 and signed derivative greater than 1/8 on I_n. Since 1/50 < 1/32, the first estimate preserves its opposite endpoint signs. The second preserves the derivative sign with the stated uniform positive margin. The intermediate value theorem and strict monotonicity prove existence and uniqueness of the root. The entire shell is away from zero, where W_c is real analytic. Its radial derivative is nonzero. The real-analytic implicit function theorem, with uniqueness on overlaps exactly as in lemma lem:two-uniform-zero-shells, gives the globally real-analytic rho_{n,c}.

Every inequality here is strict and uniform in eta. No root is selected by numerical approximation.

# lemma lem:nonzero-admissibility-and-physical-field

## statement

Define

    D_{n,c} = {0} union
              {x != 0 : k|x| < rho_{n,c}(x/|x|)}, n=1,2.

These are bounded open obstacles with one-sided real-analytic boundaries, connected exteriors, and closure(D_{1,c}) contained in D_{2,c}. For both obstacles the physical scattered field for the same entire incidence v_c is exactly s_c, and its nonzero far field is -c/k in the stated convention.

## proof

The root intervals in lemma lem:nonzero-root-control give uniform positive lower radii and finite upper radii. Openness at zero follows from the positive lower radius; elsewhere it follows from the strict continuous radial inequality. Boundedness follows from the upper radius.

For completeness, their complete boundaries are

    Gamma_{n,c} =
        {k^(-1)rho_{n,c}(eta)eta : eta in S^2}.

The graph map is real analytic and injective. Its tangent differential is

    xi -> k^(-1)[(d rho_{n,c})_eta(xi)eta + rho_{n,c}(eta)xi],

which is injective because eta is orthogonal to tangent xi and rho_{n,c}>0. Its inverse on the image is x -> x/|x|. Thus Gamma_{n,c} is an embedded real-analytic sphere. The local defining function

    f_{n,c}(x) = k|x| - rho_{n,c}(x/|x|)

is real analytic near the sphere, its outward radial derivative is k, and the domain occupies exactly its negative side. This proves the full one-sided boundary property. There are no other boundary components, by the radial description.

An exterior point can be joined by its outward ray to a sufficiently large common sphere. The sphere is connected and wholly exterior; hence each exterior is path connected. The strict uniform gap

    rho_{1,c}(eta) < pi+1/4 < 2pi-1/4 < rho_{2,c}(eta)

proves closure(D_{1,c}) is contained in D_{2,c}. The domains are consequently distinct, and both contain zero with a positive-radius neighborhood.

The exact root equations give W_c(kx)=0 for every point on either complete boundary. By definition def:nonzero-common-scattering the physical total field v_c+s_c is exactly W_c(kx). The scattered field s_c solves (Delta+k^2)s_c=0 in each exterior since its only singularity is at the excluded origin. This can be checked directly from the radial identity

    (d^2/dr^2 + 2r^(-1)d/dr + k^2)[exp(ikr)/r]=0, r>0.

Moreover,

    partial_r s_c - i k s_c = c exp(ikr)/(k r^2),

so it satisfies the outgoing Sommerfeld condition, including its uniform version. Thus the field satisfies all the physical scattering equations. The exterior uniqueness proof in lemma lem:physical-zero-scattering applies without change to the difference of any two solutions; it identifies s_c with the physical scattered field for each obstacle.

The equality

    s_c(r eta) = (exp(ikr)/r)(-c/k)

holds exactly for every exterior radius r, with no remainder. Hence its full complex far field is the nonzero constant -c/k. Any other fixed common nonzero normalization preserves exact equality and nonvanishing.

# lemma lem:nonzero-incidence-still-singular

## statement

The angular measure lambda has the same 32768 strictly positive atoms as mu, plus the smooth density i c/(4pi). The field v_c cannot agree on any nonempty open subset of R^3 with any L^2-density Herglotz wave.

## proof

Surface area gives every singleton measure zero, so the atom of lambda at omega_ab has exactly the weight c_ab>0. Its singular part with respect to dS is therefore precisely mu. The added term is absolutely continuous and smooth, so it neither removes nor changes any of these atoms.

If v_c agreed on an open set with the Herglotz wave of some g in L^2(S^2), then subtracting the Herglotz wave with constant density i c/(4pi) would represent V(kx) there with L^2 density g-i c/(4pi). This contradicts lemma lem:atomic-incidence-is-not-regular-herglotz. That lemma proved injectivity by analytic continuation, polynomial moments, Stone-Weierstrass and uniqueness of finite measures; no boundary matching or scattering assumption is hidden in this argument.

# theorem thm:nonzero-actual-obstacle-relative-kernel

## statement

For every real k > 0 there exist two distinct bounded open obstacles D_1 and D_2 in R^3 with one-sided real-analytic boundaries, with closure(D_1) contained in D_2, and with connected exteriors, and a finite complex angular measure lambda on S^2 whose singular part consists of exactly 32768 strictly positive atoms, such that the following holds. The same entire incident field v(x) = integral_{S^2} exp(i k x dot omega) dlambda(omega) generates for both obstacles the exact outgoing sound-soft scattered field s(x) = -(1/100) exp(i k |x|)/(k |x|). Both entire obstacle boundaries have zero total field. In the convention s(r eta) = exp(i k r) F(eta)/r + O(r^(-2)), their full complex far fields agree exactly and are the nonzero constant F = -1/(100 k). The incident field cannot agree on any nonempty open set with a Herglotz wave having an L^2(S^2) density. All nodes, weights, radial root intervals and constants are given deterministically below. This is an actual-obstacle counterexample to the assertion that equal nonzero far fields force regular incident angular densities; its prescribed atomic-plus-smooth incidence is not the coefficient-one single plane wave of the original target.

## hypotheses and dependencies

The sole original parameter hypothesis is k>0. Fix N=128 and c=1/100 as above. The definitions, six initial carrying lemmas and the three nonzero-variant lemmas are contained in full in this packet. The proof imports no research-paper theorem, previous proof-verifier label, approximate scattering computation or extra hypothesis on the original target.

## proof

Take lambda and v_c from definition def:nonzero-common-scattering and D_1=D_{1,c}, D_2=D_{2,c} from lemma lem:nonzero-admissibility-and-physical-field. Definition def:angular-grid gives exactly 32768 distinct positive nodes; lemma lem:nonzero-incidence-still-singular describes their unchanged singular part and excludes every local L^2 Herglotz representation. Lemma lem:nonzero-root-control proves the exact analytic roots using explicit uniform inequalities. Lemma lem:nonzero-admissibility-and-physical-field proves complete one-sided analytic boundaries, strict nesting, connected exteriors, the exact scattered field for the same incidence, full zero Dirichlet conditions, and the nonzero common far field.

Thus lambda belongs to the kernel of the relative far-field map F_{D_1}-F_{D_2}, even though each individual far field is nonzero and lambda is not an L^2 density. This refutes the strengthened regularity bridge that would attempt to exclude only zero common scattering.

## scope limitations and first unsupported arrow

The incidence is the specified 32768-atom real symmetric finite superposition plus an imaginary constant-density Herglotz wave. It is not a coefficient-one single plane wave. All the added atomic channels and the smooth term are used exactly; none is claimed removable. Rotations and nonzero scalar multiplication preserve the multiple distinct atomic support points, so they cannot return this incidence to one delta mass.

The original fixed-k, fixed-d, coefficient-one single-plane uniqueness or exact-pair objective is not resolved. The first unsupported arrow remains:

    Full same-data Dirichlet matching for the coefficient-one single plane
    => exclusion of an isolated distinct admissible obstacle pair.

This complete auxiliary theorem kills a proposed broad angular regularity justification of that arrow, including the version requiring nonzero common far field. It supplies no exact original pair.

## reproducibility

All nodes, weights, constants, root intervals, incident and scattered fields are explicit above. Root functions are defined as the unique exact roots in their stated intervals. No numerical root finding is needed. The frozen v1 exact rational check source and actual log remain unchanged in ../../cauchy_helper/. A byte copy of each is included in this new owned directory as check_constants_v1_source.py and check_constants_v1_actual.json; those copies are provenance only and were not rerun. New check_constants_nonzero.py checks only the additional rational inequalities for c=1/100. Its actual raw output is check_constants_nonzero_raw.json. Neither arithmetic script computes a scattering solution or claims numerical exact far-field matching.

No helper verifier was called. The complete new candidate is prepared for the parent-owned fresh native verification. No original-target verified blueprint is asserted.

