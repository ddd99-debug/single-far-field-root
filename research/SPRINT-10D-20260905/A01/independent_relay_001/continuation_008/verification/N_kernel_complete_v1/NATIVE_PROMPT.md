Run_id: 20260908T215809Z_7b06b681cccf. Statement: # Complete relative-kernel classification for the exact obstacle pairs

Fix k>0. Set N=128, theta_a=(a+1/2)pi/N for 0≤a<N, phi_b=(b+1/2)pi/N for 0≤b<2N, omega_ab=(sin(theta_a)cos(phi_b),sin(theta_a)sin(phi_b),cos(theta_a)), and w_ab=pi sin(theta_a)/(4N²). Let mu=Σ_(a,b)w_ab delta_(omega_ab) and V(y)=∫exp(iy·omega)dmu(omega). Thus mu has exactly32768 positive antipodally symmetric atoms and V is real on real space.

For c∈{0,1/100}, put

    lambda_c=mu+(ic/(4pi))dS,
    v_c(x)=V(kx)+ic sin(k|x|)/(k|x|),
    s_c(x)=−c exp(ik|x|)/(k|x|),
    W_c(y)=V(y)−c cos(|y|)/|y|  (y≠0).

The sinc term is extended analytically at zero. Let rho_(j,c)(eta) be the unique root of W_c(r eta) in (jpi−1/4,jpi+1/4), j=1,2; define

    D_(j,c)={0}∪{x≠0:k|x|<rho_(j,c)(x/|x|)}.

These exact roots exist and are real analytic. The two obstacles are bounded, have one-sided real-analytic complete boundaries and connected exteriors, and closure(D_(1,c))⊂D_(2,c). For incidence v_c their actual scattered fields are exactly s_c and their common complex far field is −c/k.

Let E_k be the complex vector space of all globally defined C∞ solutions h of (Delta+k²)h=0 on R³, with no Herglotz, boundedness or growth assumption. For each h, let F_(j,c)[h] be the outgoing sound-soft scattered far field of D_(j,c), with incident h and zero total field on its whole boundary. Then the exact equivalence is

    F_(1,c)[h]=F_(2,c)[h]  if and only if  h∈C v_c.               (K)

For every finite complex Borel measure sigma on S², write H_sigma(x)=∫exp(ikx·omega)dsigma(omega). The corresponding measure version is

    F_(1,c)[H_sigma]=F_(2,c)[H_sigma]  iff  sigma∈C lambda_c.     (M)

Consequently, for either c, every coefficient-one single plane exp(ikx·d), d∈S², distinguishes these exact two obstacles at this same k. Their relative far-field map is injective on all L¹(S²) incident densities, hence on L² and smooth densities. For c=0 its kernel on measures contains the explicit nonzero purely atomic mu. For c=1/100 its kernel contains the explicit mixed measure lambda_c with nonzero common scattering, but contains no nonzero purely singular measure and no nonzero absolutely continuous measure. In particular every nonzero finite sum of incident planes distinguishes the c=1/100 pair.

This theorem classifies the exact ambiguity of these constructed actual obstacles. It disproves unrestricted incoming-density regularization even with nonzero common far field, and proves explicitly why these constructions do not furnish an original single-plane pair. It does not prove uniqueness for arbitrary original obstacles or exclude their complex sign-changing zero regions. The original full goal remains unresolved.
. Proof:
# Complete exact obstacle construction and full relative-kernel theorem

RH_MODE = RETHLAS_ONLY. Requested model for every role: gpt-6-astra / ultra.
This is a separately scoped, complete auxiliary theorem. The original full
fixed coefficient-one single-plane target remains unchanged and unresolved.
The first part below embeds the complete construction, including all carrying
proofs. Its references to a parent verifier describe preparation provenance,
not a mathematical premise or acceptance claim. The final theorem is the full
relative-kernel classification on all globally smooth Helmholtz incidences.
Both c=0 and c=1/100 are covered. The latter incidence includes the explicitly
stated smooth imaginary spherical average in addition to the finite plane sum.
No previous verification verdict, floating-point residual, or finite angular
truncation is used as proof.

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



# Classical solvability convention used in the kernel argument

In the full-entire-relative-kernel proof, use the outgoing fundamental solution
Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and outward normal from D.
For S phi=integral_Gamma Phi_k phi and D phi=integral_Gamma partial_nu_y Phi_k phi,
the smooth-surface traces are

    gamma_+ D phi - gamma_- D phi = phi,
    gamma_+ S phi = gamma_- S phi,
    partial_nu^+ S phi - partial_nu^- S phi = -phi,
    partial_nu^+ D phi = partial_nu^- D phi.

Here + is the exterior side. These jump identities follow by isolating the
Laplace singularity 1/(4pi|x-y|); the difference of fundamental solutions is
less singular and has no jump. On a compact smooth surface the boundary
operators K and V are compact on a fixed Holder space C^(0,alpha), 0<alpha<1,
by their weakly singular, regularizing kernels. Hence
(1/2+K)-i eta V is Fredholm of index zero for real eta>0.
If its trace is zero, exterior uniqueness makes the combined potential zero
outside. The displayed jumps give phi=-gamma_-v and partial_nu^-v=i eta v.
Interior Green's identity yields eta integral_Gamma |v|^2=0. Both interior
Cauchy traces are zero; extending v by zero across the boundary gives a
distributional Helmholtz solution with no surface term, and elliptic regularity
and unique continuation make it zero. Thus phi=0. Fredholm invertibility gives
existence for every smooth datum. The smoothing equation and boundary elliptic
regularity bootstrap the resulting solution to smooth boundary values.
This is the standard classical exterior Dirichlet construction specialized to
the bounded analytic obstacles in this packet; it does not assume an absence
of interior Dirichlet eigenvalues or a bound on the entire incident field at
infinity. The relevant uniqueness and Rellich arguments are supplied in full
in the construction and the entire-outgoing lemma. No research-paper theorem
or previously accepted packet is imported as a black-box mathematical premise.

# Notation for the two exact pairs

The complete construction above supplies both cases: c=0 uses the first two root functions rho_n and zero scattered field; c=1/100 uses rho_(n,c) and the nonzero monopole. In this section write rho_(n,0)=rho_n and W_0=V. No previously returned proof-verifier label is a premise. Every construction bound, root argument, source normalization and admissibility fact used below has its full proof embedded before this section.

# lemma lem:strict-positive-shell

## statement

For c∈{0,1/100}, the region Omega_c=D_(2,c)\closure(D_(1,c)) is a connected smooth bounded shell. The function

    psi_c(x)=−W_c(kx)

is strictly positive throughout Omega_c, is smooth on its closure, solves (Delta+k²)psi_c=0, vanishes on its entire boundary, and has nonzero gradient at every boundary point.

## proof

The radial functions are positive analytic functions on S² with a uniform positive separation. The map

    (eta,t) -> k^(-1)[(1−t)rho_(1,c)(eta)+t rho_(2,c)(eta)]eta,
    eta∈S², 0<t<1,

is a smooth diffeomorphism onto Omega_c; the inverse takes the direction and the unique affine radial parameter. Thus the shell is connected. Its two boundary components are disjoint embedded analytic spheres, with positive separation, so it is a smooth bounded domain.

For each eta, the interval between the two roots is divided into its intersection with I1=[pi−1/4,pi+1/4], the middle interval [pi+1/4,2pi−1/4], and its intersection with I2=[2pi−1/4,2pi+1/4]. On I1, W_c is strictly decreasing and is zero at the first root, so it is negative after that root. On I2 it is strictly increasing and zero at the second root, so it is negative before that root. Both monotonicity assertions, including their uniform nonzero derivative margins, are proved in the full construction for c=0 and c=1/100.

On the middle interval, r<7 and sin(r)≤−sin(1/4). The exact elementary sine bound sin(1/4)>95/384 gives

    j(r)=sin(r)/r < −95/2688.

The construction's uniform estimate |V(r eta)−j(r)|<1/100 holds for all r≤7. Since r>11/4 and 0≤c≤1/100,

    |W_c(r eta)−j(r)| < 1/100+4/1100=3/220.

The strict rational inequality 3/220<95/2688 therefore makes W_c negative on the whole middle interval as well. This proves psi_c>0 throughout the shell, not merely close to its two boundaries.

Both fields are Helmholtz solutions away from the origin, which lies strictly inside D_(1,c). Thus psi_c is smooth in a neighborhood of the closed shell and solves the claimed equation. Its complete boundary trace is zero by the exact root definitions. At either boundary its radial derivative is nonzero by the uniform root-slope bounds. A nonzero component of its gradient implies the gradient is nonzero. Since the trace is constant zero, this gradient is normal to the boundary. Hence psi_c is a simple defining function on both sides of the shell boundary. QED.

# lemma lem:positive-state-Cauchy-rigidity

## statement

Let Omega be a connected bounded C∞ domain and psi a real C∞ function on its closure satisfying psi>0 in Omega, psi=0 and grad(psi)≠0 on its entire boundary, and (Delta+k²)psi=0. Every complex C∞ function u on closure(Omega) satisfying the same homogeneous equation and zero boundary trace is a constant complex multiple of psi.

## proof

Inside Omega put w=u/psi. Near every boundary point the nonzero gradient permits smooth coordinates (y,t) with t=psi, with Omega on the t>0 side. Since u(y,0)=0, the elementary identity

    u(y,t)=t∫_0^1 partial_t u(y,st)ds

shows that u/psi extends smoothly up to that boundary. These local extensions agree with the quotient in the interior and hence with one another. Compactness of the boundary gives w∈C∞(closure(Omega)). This division uses a simple zero of psi; it does not divide by an uncontrolled vanishing eigenfunction.

Direct differentiation and the two Helmholtz equations give

    div(psi² grad w)=div(psi grad u−u grad psi)
                   =psi Delta u−u Delta psi=0.

Multiply by conjugate(w), integrate, and use the divergence theorem. The boundary term psi² conjugate(w)partial_nu w is zero, since psi=0 and w and its first derivatives are bounded on the smooth compact boundary. Hence

    ∫_Omega psi² |grad w|²=0.

The integrand is nonnegative and continuous, and psi>0 in the interior. Therefore grad w=0 throughout Omega. Connectedness implies w is a constant complex number. This proves the statement without importing a spectral multiplicity theorem. QED.

# lemma lem:global-entire-outgoing-rigidity

## statement

A globally defined smooth Helmholtz solution f on R³ that is outgoing outside a ball is identically zero.

## proof

Green's identity on a ball B_R for real k shows

    Im ∫_(S_R) conjugate(f)partial_r f=0,

since the interior integral ∫_(B_R)(|grad f|²−k²|f|²) is real. The outgoing expansion, obtained for example from the exterior sphere representation, turns the limit of this flux into k∫_(S²)|F_f|². It follows that the outgoing far field vanishes. Outside a sphere each spherical-harmonic radial coefficient is a multiple of the outgoing h_l^(1)(kr), with nonzero leading far-field coefficient. Thus every coefficient vanishes and f=0 outside the sphere. Analytic continuation of the Helmholtz equation gives zero on all of R³. No condition on the original entire field's growth is assumed; outgoing behavior is a conclusion of the application below. QED.

# lemma lem:full-entire-relative-kernel

## statement

For the exact constructed pair, (K) holds on all of E_k.

## proof

For any h∈E_k, its boundary restriction is smooth on either compact obstacle. The usual sound-soft exterior problem for smooth Dirichlet data has a unique outgoing scattered solution, regardless of the growth of h away from that boundary. The physical total fields are U_j=h+s_j. The precise classical solvability fact used here is: for a bounded smooth obstacle with connected exterior, real k>0, and smooth boundary datum f, there is a unique smooth exterior outgoing Helmholtz solution with trace f. It does not exclude interior eigenvalues; a combined double/single layer D−i eta S, eta>0, has boundary operator(1/2+K)−i eta V, Fredholm of index zero. A zero exterior trace gives zero exterior field by the Green-flux uniqueness proof already embedded; its interior trace/normal jumps imply the Robin condition partial_nu v=i eta v. The imaginary interior energy then makes both interior traces zero, hence v=0 by zero extension and unique continuation. The boundary operator is injective and thus invertible. Smooth elliptic regularity gives the stated smoothness. These are the classical smooth-surface trace/Fredholm foundations, instantiated on the analytic spheres constructed here.

Suppose F_(1,c)[h]=F_(2,c)[h]. The scattered difference is outgoing with zero far field, so Rellich and connectedness show U_1=U_2 on G_(2,c). Strict nesting makes this whole exterior a subset of G_(1,c). Taking exterior limits on Gamma_(2,c) yields U_1=0 there, since U_1 is smooth across that surface and U_2 has zero trace. The own trace of U_1 is zero on Gamma_(1,c). Thus u=U_1|_(Omega_c) is smooth on the closed shell and vanishes on both complete boundary components.

Apply the two preceding shell lemmas: U_1=B psi_c on Omega_c for a complex constant B. Put A=−B; then U_1=A W_c(kx) on that nonempty open set. Both sides solve Helmholtz on the connected G_(1,c), since the only possible singularity of W_c is inside the smaller obstacle. Analytic continuation therefore gives U_1=A W_c(kx) on all of G_(1,c).

The exact construction gives W_c(kx)=v_c+s_c. Consequently

    h−A v_c=A s_c−s_1   on G_(1,c).

The left side is globally defined and solves Helmholtz on R³. The right side is outgoing outside a ball, as a difference of outgoing scattered fields. Lemma lem:global-entire-outgoing-rigidity forces h=A v_c globally. Conversely, if h=A v_c, linearity and uniqueness identify its two scattered fields with A s_c, so their far fields agree. This proves both implications in(K). QED.

# lemma lem:measure-kernel-and-single-plane-separation

## statement

The measure equivalence(M), injectivity claims and every-single-plane distinction in the complete statement all hold.

## proof

The Fourier extension of a finite measure on the compact unit sphere is a globally smooth Helmholtz solution. Its injectivity is proved in full in the embedded construction: if H_sigma=0, derivatives at0 give every polynomial moment of sigma equal to0; Stone-Weierstrass and uniqueness of finite measures make sigma=0. The same proof applies to any finite complex measure, not only the difference involving mu used there.

If H_sigma=A v_c=A H_(lambda_c), injectivity gives sigma=A lambda_c. Combining this fact with(K) proves(M).

If sigma=g dS with g∈L¹, every atom of sigma is zero. Since mu has strictly positive atoms, sigma=A lambda_c forces A=0 and then sigma=0. This proves injectivity on all absolutely continuous finite measures, in particular L¹, L² and smooth incident densities.

For c=0, lambda_0=mu is a nonzero purely atomic measure and belongs to the kernel, with zero common far field. It is not a multiple of any single delta mass because it has32768 distinct positive atoms. Thus delta_d is outside the kernel for every d.

For c=1/100, lambda_c has the nonzero absolutely continuous part (ic/(4pi))dS as well as mu. A purely singular finite measure sigma cannot equal A lambda_c unless A=0: uniqueness of the decomposition into absolutely continuous and singular parts forces A ic/(4pi)=0. Hence the kernel contains no nonzero purely singular measure. Each delta_d, and each nonzero finite sum of deltas after combining repeated nodes, is purely singular. They are all excluded. The common far field for lambda_c is exactly−c/k by the full construction, so it is nonzero in this case.

The arbitrary originally prescribed d is included in the universal direction quantifier. No rotation, extra measurement or different incident amplitude is used to establish the distinction for that single plane. QED.

# theorem thm:complete-exact-relative-kernel

## statement

# Complete relative-kernel classification for the exact obstacle pairs

Fix k>0. Set N=128, theta_a=(a+1/2)pi/N for 0≤a<N, phi_b=(b+1/2)pi/N for 0≤b<2N, omega_ab=(sin(theta_a)cos(phi_b),sin(theta_a)sin(phi_b),cos(theta_a)), and w_ab=pi sin(theta_a)/(4N²). Let mu=Σ_(a,b)w_ab delta_(omega_ab) and V(y)=∫exp(iy·omega)dmu(omega). Thus mu has exactly32768 positive antipodally symmetric atoms and V is real on real space.

For c∈{0,1/100}, put

    lambda_c=mu+(ic/(4pi))dS,
    v_c(x)=V(kx)+ic sin(k|x|)/(k|x|),
    s_c(x)=−c exp(ik|x|)/(k|x|),
    W_c(y)=V(y)−c cos(|y|)/|y|  (y≠0).

The sinc term is extended analytically at zero. Let rho_(j,c)(eta) be the unique root of W_c(r eta) in (jpi−1/4,jpi+1/4), j=1,2; define

    D_(j,c)={0}∪{x≠0:k|x|<rho_(j,c)(x/|x|)}.

These exact roots exist and are real analytic. The two obstacles are bounded, have one-sided real-analytic complete boundaries and connected exteriors, and closure(D_(1,c))⊂D_(2,c). For incidence v_c their actual scattered fields are exactly s_c and their common complex far field is −c/k.

Let E_k be the complex vector space of all globally defined C∞ solutions h of (Delta+k²)h=0 on R³, with no Herglotz, boundedness or growth assumption. For each h, let F_(j,c)[h] be the outgoing sound-soft scattered far field of D_(j,c), with incident h and zero total field on its whole boundary. Then the exact equivalence is

    F_(1,c)[h]=F_(2,c)[h]  if and only if  h∈C v_c.               (K)

For every finite complex Borel measure sigma on S², write H_sigma(x)=∫exp(ikx·omega)dsigma(omega). The corresponding measure version is

    F_(1,c)[H_sigma]=F_(2,c)[H_sigma]  iff  sigma∈C lambda_c.     (M)

Consequently, for either c, every coefficient-one single plane exp(ikx·d), d∈S², distinguishes these exact two obstacles at this same k. Their relative far-field map is injective on all L¹(S²) incident densities, hence on L² and smooth densities. For c=0 its kernel on measures contains the explicit nonzero purely atomic mu. For c=1/100 its kernel contains the explicit mixed measure lambda_c with nonzero common scattering, but contains no nonzero purely singular measure and no nonzero absolutely continuous measure. In particular every nonzero finite sum of incident planes distinguishes the c=1/100 pair.

This theorem classifies the exact ambiguity of these constructed actual obstacles. It disproves unrestricted incoming-density regularization even with nonzero common far field, and proves explicitly why these constructions do not furnish an original single-plane pair. It does not prove uniqueness for arbitrary original obstacles or exclude their complex sign-changing zero regions. The original full goal remains unresolved.

## hypotheses and dependencies

The parameter is the already fixed k>0. The exact definitions and all nine
construction lemmas, elementary quadrature estimates, geometry, physical
normalization, shell sign proof, quotient energy proof, entire-outgoing
rigidity, and measure-injectivity proof are supplied above in full. The
classical smooth exterior Dirichlet foundations are stated and justified
with the actual trace convention. No prior verifier label is a dependency.

## proof

For c=0, the angular-grid and two-uniform-zero-shells lemmas construct the
explicit V and its two analytic obstacles and identify s=0. For c=1/100,
the nonzero-root-control and nonzero-admissibility-and-physical-field lemmas
construct the exact two obstacles and identify the common s_c and F=-c/k.
The strict-positive-shell lemma supplies a connected shell with a positive
simple-zero Dirichlet Helmholtz solution in both cases. The quotient energy
lemma applies to every matching total field on that shell. The
full-entire-relative-kernel lemma then proves (K) on the complete E_k,
using the entire-outgoing rigidity to recover the global incidence.
Finally the measure-kernel-and-single-plane-separation lemma proves (M)
and every stated injectivity, measure-class and coefficient-one-plane
consequence. Thus every assertion in the statement follows for both c.

## scope limitations and first unproved arrow

The auxiliary incidents have the explicitly specified many-atom measure;
they do not meet the original single-plane incidence hypothesis. These
particular obstacle pairs are proved to be distinguished by every single
plane. No unsupported line occurs within the scoped theorem. The single
first open arrow for the unchanged original problem is: exclude, or exactly
realize, an isolated distinct admissible obstacle pair with identical full
far field for the prescribed coefficient-one single plane wave.

## reproducibility

Read the complete carrying construction and kernel proof in this file.
Every root is specified uniquely by its exact interval and equation. All
inequalities have displayed analytic and rational proofs. No arithmetic
certificate was rerun for this assembly. The source-file hashes are in
ASSEMBLY_AUDIT.json; verification_request.json contains the complete exact
normalized statement and proof sent to the native verifier. The helper's
separate positive_shell_audit_001 is an author-side independent derivation,
not the required fresh native verification or a final nonauthor audit.


Use AGENTS.md to verify the above proof for the statement.