# Complete proof of the M83 candidate

The notation and scope are exactly those of STATEMENT.md. All integrals over
an open set below are Lebesgue integrals. H_0^1(N) means the H^1(N)-closure of
smooth functions with compact support in N; this definition imposes no
regularity on boundary(N).

## 1. A bounded global positive nodal component

Suppose, for contradiction, that a nonempty bounded open Omega has W = 0
at every point of its boundary. A nonzero globally real-analytic field
cannot vanish on a nonempty open subset of the connected space R³: the
real-analytic identity principle follows by continuing its Taylor series
through overlapping balls along paths. Thus some x0 in Omega has W(x0) != 0.
Choose a constant phase theta with

    u = Re(exp(-i theta) W),      u(x0) = |W(x0)| > 0.

The field u is real, globally real-analytic, satisfies

    (Delta + k²)u = 0,      partial_Y³ u = 0,

and is zero on boundary(Omega). Let N be the connected component of the
global open set {u > 0} containing x0.

We have N subset Omega. Indeed, every connected open subset of R³ is path
connected (the points reachable by polygonal paths form a relatively open
and relatively closed subset). A path in N from x0 to a point outside Omega
would meet boundary(Omega), where u = 0, whereas every point of the path has
u > 0. Hence N is nonempty, connected, bounded, and open.

Also u = 0 on boundary(N). Continuity gives u >= 0 there. If a boundary
point had positive u, a small ball about it would be contained in {u > 0}
and intersect N, and would therefore belong to the same component N. This
would put the boundary point in N, a contradiction. In particular, u and
all its derivatives are bounded on the compact set closure(N), and its
boundary value is understood pointwise, without a trace theorem.

## 2. Bounded positive vertical intervals force a positive derivative

In physical orthonormal coordinates x = s + Y e, the identity partial_Y³ u
= 0 gives

    u(s,Y) = A(s) Y² + B(s) Y + C(s),

with real-analytic real coefficients. Fix any (s,Y0) in N. Let I be the
connected component containing Y0 of the open subset

    {Y in R : u(s,Y) > 0}.

Every point of I is joined to Y0 by a vertical interval of positive values,
so {s} x I lies in N. Because N is bounded, I = (alpha,beta) has two finite
distinct endpoints. By continuity and maximality, u(s,alpha) = u(s,beta) =
0. A polynomial of degree at most one cannot have two distinct roots and
be positive between them. A quadratic with positive leading coefficient
is negative between its two distinct roots. It follows that A(s) < 0.

This holds at every point in the projection of N. Therefore the globally
defined real-analytic function

    v := -partial_Y² u = -2A(s)

is strictly positive on N. It satisfies

    (Delta + k²)v = 0,      partial_Y v = 0,

by differentiation of the Helmholtz equation and the polynomial form.
In particular partial_Y² v = 0. Continuity also gives v >= 0 on closure(N).

## 3. A boundary-free H_0^1 argument

The function u restricted to N lies in H^1(N), since N is bounded and u
and its first derivatives are bounded there. For delta > 0 put

    u_delta = (u - delta)_+ on N.

Its support is contained in the compact set

    K_delta = {x in closure(N) : u(x) >= delta},

which is contained in N because u = 0 on boundary(N). The elementary
positive-part chain rule gives

    gradient(u_delta) = 1_{u > delta} gradient(u) almost everywhere on N.

For completeness, this chain rule is obtained by approximating the
Lipschitz scalar function t -> (t-delta)_+ by smooth functions with uniformly
bounded derivatives, applying the ordinary chain rule locally, and passing
to the weak derivative limit; equivalently it is the one-variable
Lipschitz chain rule on coordinate lines. A compactly supported H^1 function
inside N belongs to H_0^1(N): extend it by zero, convolve with smooth kernels
of radii smaller than its distance to the complement of N, and use
translation continuity in L² for the function and its weak derivatives.
Consequently u_delta belongs to H_0^1(N).

On N we have |u_delta-u| <= delta, and

    gradient(u_delta)-gradient(u)
      = -1_{0 < u <= delta} gradient(u) almost everywhere.

Dominated convergence, finite volume of N, and boundedness of gradient(u)
show that u_delta -> u in H^1(N) as delta decreases to zero. Hence

    u restricted to N belongs to H_0^1(N).

The classical equation for u, integrated against a smooth compactly
supported test function, gives its weak equation. Both sides are continuous
in the H^1 norm of the test function, so the equation extends to all of
H_0^1(N). Testing with u yields

    integral_N |gradient(u)|² = k² integral_N u².                 (3.1)

Neither integration over boundary(N) nor regularity of that boundary has
been used.

## 4. Legitimacy of the regularized quotient test

Fix epsilon > 0. On N, v > 0, and the functions v and gradient(v) are
bounded. Thus

    b_epsilon := 1/(v+epsilon)

and its first derivatives are bounded on N. Define

    phi_epsilon = u²/(v+epsilon),
    phi_delta,epsilon = u_delta²/(v+epsilon).

For fixed epsilon, phi_delta,epsilon is an H^1 function with compact
support in N, hence belongs to H_0^1(N) by the interior mollification just
described. Moreover u_delta² -> u² in H^1(N). The L² convergence follows
from boundedness of u and u_delta and their L² convergence. For the
gradients, use

    gradient(u_delta²) = 2 u_delta gradient(u_delta)

and split the difference from 2u gradient(u) into
2(u_delta-u)gradient(u_delta) + 2u(gradient(u_delta)-gradient(u)).
The first term tends to zero in L² because |u_delta-u| <= delta and the
gradients are uniformly L² bounded; the second tends to zero because u is
bounded. Multiplication by b_epsilon is bounded in H^1(N), by its bounded
value and gradient. Therefore phi_delta,epsilon -> phi_epsilon in H^1(N),
and

    phi_epsilon belongs to H_0^1(N).                            (4.1)

In the interior its weak and ordinary derivatives coincide, giving

    gradient(phi_epsilon)
      = 2u gradient(u)/(v+epsilon)
        - u² gradient(v)/(v+epsilon)².                          (4.2)

This argument does not assume a boundary trace, a positive lower bound on
v independent of epsilon, or a smooth nodal boundary.

## 5. The exact Picone-type identity and its limit

The smooth Helmholtz solution v has, on N, the weak identity

    integral_N gradient(v) dot gradient(phi)
       = k² integral_N v phi,        phi in H_0^1(N).

Its extension from compactly supported smooth tests is legitimate because
v and gradient(v) are bounded on the bounded set N. Use phi = phi_epsilon
from (4.1), insert (4.2), and subtract from (3.1). Expanding the square
gives the exact equality

    integral_N |gradient(u) - u gradient(v)/(v+epsilon)|²
       = k² integral_N epsilon u²/(v+epsilon).                  (5.1)

For each point of N, epsilon/(v+epsilon) tends to zero and lies between
zero and one. The right side tends to zero by dominated convergence,
with integrable dominating function k²u². The nonnegative integrand on the
left converges pointwise to

    |gradient(u) - (u/v) gradient(v)|².

Fatou's lemma applied, for example, along epsilon = 1/n proves that the
integral of this limiting function is zero. The function is continuous in
the interior of N, since v > 0 there. It therefore vanishes at every point
of N. Equivalently,

    gradient(u/v) = 0 on N.

Connectedness gives u = c v throughout N, for a constant c > 0.

## 6. Contradiction and conclusion of T1

The equality u = c v is an equality of smooth functions on the open set N,
so it can be differentiated twice in the Y direction locally in N. Since
v is independent of Y, it gives partial_Y² u = 0 on N. But the definition
of v gives partial_Y² u = -v < 0 there. This contradiction proves T1.

The argument used no first-eigenvalue assertion, simplicity theorem, Hopf
lemma, integration by parts at a singular boundary, or Sard-level boundary
approximation. Its only boundary approximation was the compactly supported
truncation of u inside N.

## 7. Entire spherical distributions and injectivity

Let g be any distribution on the compact smooth sphere. By continuity of
a distribution and a finite coordinate cover, it has finite order: for
some m and C its action is bounded by C times a finite sum of suprema of
coordinate derivatives of orders at most m of its smooth argument.
This estimate allows termwise complex differentiation of

    W_g(x) = <g, exp(i k x dot omega)>

on every compact subset of C³. For example, the exponential power series
and its omega derivatives converge uniformly on such compact subsets.
Thus W_g is holomorphic on all of C³. Differentiation gives

    (Delta+k²) W_g = <g, k²(1-|omega|²) exp(i k x dot omega)> = 0,
    partial_e³ W_g = (ik)³ W_{(omega dot e)³g}.                  (7.1)

Here multiplication of a distribution by a smooth function a is defined
by <a g,psi> = <g,a psi>. No integration-by-parts sign enters (7.1).

We give an injectivity argument to specify this foundation completely.
Push g forward to a compactly supported distribution T on R³ by

    <T,phi> = <g, phi restricted to S²>.

Evaluation of a compactly supported distribution on a noncompact smooth
function is defined by inserting a compact cutoff equal to one near its
support. If W_g is identically zero for real x, then

    Fourier(T)(xi) := <T, exp(-i xi dot omega)>
                    = W_g(-xi/k) = 0 for all real xi.

Let rho_t(x) = (4 pi t)^(-3/2) exp(-|x|²/(4t)), t > 0. Its elementary
Gaussian Fourier representation is

    rho_t(x) = (2 pi)^(-3) integral_R³
                  exp(-t|xi|²) exp(i xi dot x) dxi.

The finite-order estimate for T allows application of T inside this
integral, since each derivative contributes at most a polynomial factor
in xi against the Gaussian. Hence

    (T*rho_t)(x) = (2 pi)^(-3) integral_R³
       exp(-t|xi|²) exp(i xi dot x) Fourier(T)(xi) dxi = 0.

For every compactly supported smooth phi,

    integral_R³ (T*rho_t)(x) phi(x) dx = <T, rho_t*phi>.

As t decreases to zero, rho_t*phi and all its derivatives converge
uniformly on a neighborhood of support(T) to phi and its derivatives.
This follows directly by differentiating phi under convolution and using
uniform continuity plus the Gaussian mass tending to one near zero.
The finite-order estimate then gives <T,phi> = 0. Thus T = 0.

Every smooth function psi on S² has a compactly supported smooth extension
to R³: multiply psi(x/|x|), on an annulus about radius one, by a radial
smooth cutoff equal to one near radius one and zero outside that annulus.
Consequently T = 0 implies g = 0. This proves injectivity.

Since k > 0, the scalar (ik)³ in (7.1) is nonzero. Formula (7.1) and
injectivity give both directions of the equivalence in T2. A nonzero g
therefore gives a nonzero W_g, and T1 applies whenever (omega dot e)³g=0.

## 8. Why set support is not the multiplication hypothesis

In a local smooth chart near the equatorial circle, use t = omega dot e
as its transverse coordinate and theta as a tangential coordinate. Choose
a nonzero smooth coefficient a(theta) supported in this chart and define
the distribution locally by

    <h,psi> = - integral a(theta) partial_t³ psi(theta,0) dtheta.

Extend by zero using the chosen compact tangential support and a chart
cutoff equal to one near that support. This is a distribution supported on
the equatorial circle. However

    <t³h,psi> = -6 integral a(theta) psi(theta,0) dtheta,

which is nonzero for a suitable psi. Thus equatorial set support alone
does not imply the hypothesis in T2. Conversely, t³g=0 forces equatorial
set support, since on any open subset where t != 0 multiplication by
1/t³ is smooth; this implication does not remove the stronger
multiplication requirement. No restriction on tangential distributional
order was used in any step of the proof.
