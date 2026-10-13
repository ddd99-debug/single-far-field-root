# G1 — actual-source complex caps and their full support remainder

AUTHOR CANDIDATE / UNVERIFIED. No native submission. Started 2026-10-13
03:16:51UTC; immutable stop 03:33:50.871359UTC. This is one principal body.

## First concrete formula (saved before 03:19UTC)

Keep the original fixed k,d,p, all complete smooth walls and actual
q_j=partial_{nu_j}U_j. Put w_j=1_{G_j}U_j and h=w_1-w_2, so h is compact,
locally H1, and (Delta+k^2)h=q_1 delta_{Gamma_1}-q_2 delta_{Gamma_2}.
This identity is rederived below; no free density or hidden-fluid deletion.
Choose real unit omega,eta with omega.eta=0, a_tau=sqrt(tau^2+k^2),
zeta_tau=a_tau eta-i tau omega, and H=max_{Gamma_1 union Gamma_2}omega.x.
For chi in C-infinity(R), 0<=chi<=1, chi=1 on (-infinity,1/2], chi=0 on [1,infinity),
and delta>0, the EXACT normalized cap is

 C(tau,delta)=sum_{j=1,2}(-1)^(j+1) integral_{Gamma_j}
  chi((H-omega.x)/delta) q_j(x) exp[tau(omega.x-H)+i a_tau eta.x] dS
 =integral h(x) exp[tau(omega.x-H)+i a_tau eta.x]
   [delta^(-2)chi''((H-omega.x)/delta)
                  -2tau delta^(-1)chi'((H-omega.x)/delta)] dx.       (1)

In particular, with A_delta={delta/2 <= H-omega.x <= delta},

 |C(tau,delta)| <= exp(-tau delta/2)
  (delta^(-2)||chi''||_infinity+2tau delta^(-1)||chi'||_infinity)
  ||h||_{L1(A_delta)}.                                             (2)

The RHS retains the actual signed h on every difference region and every
hidden common-fluid component. It is not zero merely because same far
fields hold. Equation (1) follows from distributional product rule and
zeta_tau.zeta_tau=k^2, with no Laplace asymptotic or isolated support point.

First unpaid arrow: produce a lower bound for the complex cap which is
incompatible with (2). Smooth-wall tangential oscillation is of the SAME
large order tau as the normal exponential parameter, so replacing it by a
constant positive density would be invalid. I next derive the actual
smooth-support cancellation, including degenerate exposed sets.

## 2. Scope and reconstruction of the complete source

Accepted fact 4cd51a75ed22d09d, statement part 6 and proof Section 7,
already supplies h in compactly supported H1 and Lh=mu_1-mu_2. Accepted
edce6d1507222d53, one-obstacle statement part 1 and proof Section 0,
supplies smooth q_j on every complete original smooth wall and the
material-outward source sign. Exact carrying passages were read locally
after the pinned MCP calls failed; these are old accepted inputs, not new
submissions. The following check fixes all signs used here.

For compactly supported smooth phi, Green on G_j gives
 <Lw_j,phi>=integral_{G_j}U_j Lphi=integral_{Gamma_j}q_j phi,
because the fluid integration normal is -nu_j and U_j=0. The zero trace
removes the first-derivative surface delta and gives local H1. Equal far
fields imply equality on the unbounded common component E by the exact
Rellich/continuation argument in edce proof Section 0. Thus h vanishes
outside a ball. In particular it vanishes on the whole half-space
omega.x>H: that connected half-space is disjoint from both materials and
belongs to E. Pairing against chi_delta times the characteristic entire
wave, with an additional compact cutoff equal to one near supp(h) and
both walls, proves (1). No contribution of that outer cutoff survives.

On G_1 intersect D_2, h=U_1; on G_2 intersect D_1, h=-U_2; on each
bounded common-fluid component, h=U_1-U_2; on common material and E it is
zero. Consequently (1) is an exact actual-source remainder, retaining
all hidden components, arbitrary wall intersections and all resonances.
The whole-space support of h and its derivatives is below H. No boundary
regularity of a filled difference domain was used.

## 3. Smooth exposed sets have zero algebraic leading term

Here is a uniform support estimate that treats the large tangential
oscillation, not a formal real Laplace approximation. It uses only the
already available smoothness of the ACTUAL q_j.

For any fixed pair of complete compact smooth walls there is delta_0>0
such that, for EVERY real unit omega and EVERY x in Gamma_1 union Gamma_2
with H(omega)-omega.x<=2delta_0, the original material normal satisfies
|nu_j(x)-omega|<1/2. Indeed at a global maximum of omega.x on the closed
material the normal is +omega. If the uniform assertion failed, compactness
of S2 times the union of the walls would give a limiting support point
with a different normal. This contradicts the first-derivative condition
at a smooth supporting point and its material side. The argument allows
an arbitrary compact exposed set, flat pieces and every curvature
 degeneracy. It neither asserts convexity nor requires it.

For eta perpendicular to omega set eta_T=eta-(eta.nu_j)nu_j and, on this
cap neighborhood, X_j=eta_T/|eta_T|^2. Then X_j(eta.x)=1 and eta_T is
uniformly bounded away from zero. Put rho_tau=sqrt(1+k^2/tau^2),
psi_tau=omega.x-H+i rho_tau eta.x and
 B_j=X_j(omega.x)+i rho_tau.
For tau>=1, Im B_j=rho_tau>=1. Thus B_j never vanishes, and its inverse
and every fixed number of tangential derivatives are uniformly bounded
on these cap neighborhoods (also uniformly in omega,eta). Define the
explicit transpose recurrence

 f_{j,0}=chi((H-omega.x)/delta) q_j,
 f_{j,n+1}=-div_{Gamma_j}(f_{j,n} X_j/B_j).                    (3)

For 0<delta<=delta_0 every f_{j,n} has support in the same cap. A harmless
smooth extension of X_j/B_j outside a slightly larger cap permits
integration over the whole closed wall; no artificial cap boundary term
is lost. Since X_j exp(tau psi_tau)=tau B_j exp(tau psi_tau), integration
by parts on the CLOSED wall gives, for every integer N>=0, the EXACT
finite remainder

 C_j(tau,delta):=integral_{Gamma_j}f_{j,0} exp(tau psi_tau)
       =tau^(-N) integral_{Gamma_j}f_{j,N} exp(tau psi_tau).      (4)

There is a geometry-dependent constant C_N, uniform over unit omega,eta
with eta perpendicular to omega and tau>=1, such that

 |C_j(tau,delta)|<=C_N tau^(-N)(1+delta^(-1))^N
                         ||q_j||_{C^N(Gamma_j)}.               (5)

This follows by expanding (3) N times and bounding the finite surface
area; each derivative of chi_delta costs at most C/delta and all
coefficient derivatives are bounded. In particular, for every FIXED
delta in (0,delta_0], C_j(tau,delta)=O_N(tau^-N) for all N. The full
normalized wall transform obeys the same estimate: its complement has
H-omega.x>=delta/2 and absolute value at most
exp(-tau delta/2)||q_j||_{L1}. This gives the rigorous all-orders
large-imaginary-parameter support asymptotic

 exp(-tau H) integral_{Gamma_j}q_j exp(tau omega.x+i a_tau eta.x)
                         ~ 0  in powers of tau^-1.              (6)

When a wall does not reach the joint support H, its assertion is stronger
than needed and remains valid. No nonzero polynomial leading coefficient
exists in (6), even when q_j is nonzero at a support point. This conclusion
is NOT that the integral vanishes, is exponentially small at a prescribed
rate, or that the two obstacles agree. An O(tau^-infinity) remainder has
no implied exponential rate under C-infinity regularity.

The geometry explains why: at a support point nu=omega, the required
real part a_tau eta of a characteristic zeta is tangent to the wall and
has size asymptotic to tau. The same scale that concentrates the
exponential also drives this nonstationary tangential cancellation.
Replacing exp(i a_tau eta.x) by its value at a support point is invalid.
Formula (4), not a curvature-dependent Gaussian coefficient, is the
appropriate complete finite remainder in the unrestricted smooth class.

## 4. Exact sharp-cap support remainder, including flat exposed atoms

A sharp cap has a more informative complete remainder than (2). It can
be derived without imposing regularity on its wall-plane intersection.
Write x=y+s omega, y in omega-perp, lambda=a_tau, and put

 b_tau(s)=integral_{omega-perp} h(y+s omega) exp(i lambda eta.y) dy,
 m_tau(A)=sum_j (-1)^(j+1) integral_{Gamma_j intersect {omega.x in A}}
                              q_j(x) exp(i lambda eta.x) dS.       (7)

Thus m_tau is a compact complex measure on the real line, defined by
pushforward; horizontal wall patches can contribute atoms and are NOT
dropped. Tangential integration of Lh=mu gives the distributional ODE

                  b_tau''-tau^2 b_tau=m_tau.                     (8)

Indeed the tangential Fourier multiplier is -lambda^2 and
k^2-lambda^2=-tau^2. Both b_tau and its derivative vanish for s>H.
The actual zero extensions are locally Lipschitz, so b_tau is compactly
supported and Lipschitz. Equation (8) makes its derivative a BV function:
b_tau'' is the finite measure tau^2 b_tau ds+m_tau. In particular its
one-sided traces b_tau'(c+) and b_tau'(c-) exist. Multiplying (8) by
exp(tau s) gives the exact distributional derivative

 exp(tau s)m_tau = D_s[exp(tau s)(b_tau'-tau b_tau)].

Consequently, for EVERY real c<H,

 M_tau(c):=sum_j (-1)^(j+1) integral_{Gamma_j intersect {omega.x>c}}
                  q_j exp[tau(omega.x-H)+i lambda eta.x]dS
       =exp[-tau(H-c)] [tau b_tau(c)-b_tau'(c+)].                 (9)

Using {omega.x>=c} replaces c+ by c-. The jump formula
b_tau'(c+)-b_tau'(c-)=m_tau({c}) accounts exactly for any flat wall mass
on the cut. This is why selecting regular levels and silently forgetting
other levels would be unnecessary. The support set at H itself, including
flat patches, is already retained in the half-line integral and BV ODE.

At any common regular value c of the height functions on both original
walls, the right side can be written directly as

 exp[-tau(H-c)] integral_{omega-perp}
      [tau h(y+c omega)-partial_omega h(y+c omega)]
                                  exp(i lambda eta.y)dy.          (10)

The derivative uses the genuine piecewise own-exterior fields; there is
no first-derivative delta because their zero extensions are continuous.
In particular, writing A(c)=integral|h(y+c omega)|dy and
B(c)=integral|partial_omega h(y+c omega)|dy, the FULL tail bound is

            |M_tau(c)|<=exp[-tau(H-c)] [tau A(c)+B(c)].           (11)

All these quantities are finite at regular c. At arbitrary c, (9) is
still exact; one may instead bound b_tau'(c+) by a uniform cross-sectional
area times the global Lipschitz constant of the compact h. This supplies
an exponential bound without requiring a regular slice or deleting atoms.

Equations (9)--(11) locate the first nontrivial large-parameter remainder
at the artificial lower cut, rather than at an isolated exposed point.
They are an exact evanescent Cauchy combination of the ACTUAL relative
field. They remain valid on nonconvex CB walls, with handles, critical
q zeros, degenerate exposure and hidden common fluid. No numerical
computation, free source, or extra physical data enters this calculation.

## 5. A genuine original-source consumer: positive-area separated exposure

The preceding all-orders cancellation is not itself a uniqueness result.
Here is a rigorously scoped geometric exclusion using the original unit
plane, which also treats a degenerate exposed set with NO interior.

**Candidate proposition.** Under the original equal-far-field assumptions,
put H_j(omega)=max_{closure(D_j)}omega.x. If H_2(omega)>H_1(omega), then

 K_2(omega)={x in Gamma_2:omega.x=H_2(omega)}

has two-dimensional planar Lebesgue measure zero in the supporting plane
P={omega.x=H_2(omega)}. The symmetric assertion holds with 1,2 exchanged.
In particular a strict support gap with an open flat exposed wall patch,
or with any positive-area exposed set even with empty interior, is
incompatible with the original data. This is a restriction on unequal
support functions, not a claim that all smooth exposed sets have area.

**Proof.** The whole plane P lies in G_1, a positive distance from D_1.
For x in K_2 and t>0, the ray point x+t omega lies in the half-space
above BOTH obstacles. It belongs to E, so U_1(x+t omega)=U_2(x+t omega).
Taking t down to zero, continuity and the complete zero trace of U_2 give
U_1(x)=0. This uses no continuation through material: P is wholly in
the actual complete own exterior of obstacle 1.

The trace f(y)=U_1(y+H_2 omega), y in omega-perp, is real analytic on the
ENTIRE connected plane. It cannot be identically zero. Indeed the actual
outgoing FF4 expansion gives s_1(x)=O(|x|^-1) uniformly in direction,
whereas |p(x)|=1. Along any sequence in P tending to infinity,
|U_1(x)|>=1-C/|x|>0 eventually. Thus the original source coefficient is
used, and no freely chosen solution or additional incidence is substituted.

For completeness, a nonzero real analytic scalar function on a connected
plane has zero set of two-dimensional measure zero. Here is a short proof
that avoids assuming the exposed set is a manifold. At a zero x, some
finite derivative is nonzero: otherwise analyticity makes the function
zero in a neighborhood and then everywhere by analytic continuation. Let
m>=1 be the least nonzero derivative order, choose alpha of length m
with D^alpha f(x)!=0 and an i with alpha_i>0, and put beta=alpha-e_i.
Then D^beta f(x)=0 while partial_i D^beta f(x)!=0. The zero x therefore
lies on the regular zero hypersurface of D^beta f. Every zero is in the
union of these regular zero sets over the countable collection of beta,i.
Each such set is locally a smooth graph by the ordinary implicit-function
theorem and has planar measure zero; a countable cover suffices. This
proves the assertion. For complex f, take a real or imaginary part that
is not identically zero; its zero set contains the zeros of f.

Since f=0 on K_2, positive planar measure would force f identically zero,
contrary to the original source at infinity. Therefore K_2 has measure
zero. At any support point the tangent plane is P, so planar area and
surface area agree on this subset; the equivalent surface-measure-zero
formulation is legitimate. This last equivalence is not needed for the
contradiction. QED, as an unverified candidate proof.

**Exact scope.** This excludes a genuine additional geometric branch,
including a non-open positive-area exposed degeneracy. It does not cover
isolated support points, exposed curves or zero-area complicated sets.
It supplies no support-gap contradiction for a strictly convex smooth
wall. If H_1=H_2, the plane may touch both obstacles, so the whole-plane
analytic entrance used above is unavailable and this proposition is not
applied. No general N/X/CB/SC conclusion follows.

## 6. Near-support geometry and why it does not erase the remaining gap

There is a precise local simplification behind (9) that is lawful under
the full smooth geometry. Choose the uniform delta_0 of Section 3 and
consider the upper slab omega.x>H-delta_0. Every original wall portion
there has nu_j.omega>0. From a fluid point in that slab a vertical upward
ray cannot ENTER either material: the first transverse entrance would
require nu_j.omega<0, whereas all intersections in the slab are transverse
and have positive dot product. Tangential intersections are excluded by
the same strict inequality. Thus every common-fluid point in this upper
slab lies in E. No hidden common fluid occurs in the top slab; this is
proved here, not assumed globally. Hidden fluid below it remains in (9).

If H_2>H_1 and 0<delta<min(delta_0,H_2-H_1), then in the slab
omega.x>H_2-delta,

 h=1_{D_2}U_1,
 U_1|_{Gamma_2}=0,
 q_2=partial_{nu_2}U_1 on that original upper wall.              (12)

The last identity is inherited from equality on its whole exterior side;
U_1 is analytic on both sides because this slab is disjoint from D_1.
Consequently the source is the true zero extension of an analytic
Helmholtz solution across its nodal wall, not an arbitrary smooth q.
Formula (9) in this separated cap becomes the exact slice of
1_{D_2}U_1. It can therefore have the exponential cancellation required
by (11) even though q_2 does not vanish on open wall patches. The mere
existence of this continuation does not provide the missing lower bound.

On any open upper-wall patch, q_2 cannot vanish identically: U_1 would
then have zero full Cauchy data, and extension/elliptic continuation would
force U_1=0 in G_1, contradicting p at infinity. This familiar local
nonvanishing is not a sign or a bound for its oscillatory integral. The
first remaining hard question is whether the original one-plane source
imposes an exponential-indicator or coupled-wall restriction at zero-area
exposed sets. Equations (9),(12) state exactly which actual Cauchy quantity
must be constrained; Section 5 pays only the positive-area branch.

## 7. Strengthening the consumer: dimension and infinite flatness

The explicit zero-set proof in Section 5 gives more than area zero.
Its countable regular-zero-set cover consists locally of smooth curves.
Consequently, whenever H_2(omega)>H_1(omega),

                dim_H K_2(omega)<=1.                            (13)

In fact K_2 is contained in a countable union of smooth curve charts.
Each chart is covered by countably many compact subcharts with bounded
slope, hence is Lipschitz-parametrized and has Hausdorff dimension at most
one. This proves (13) without importing a real-analytic stratification
theorem. No finiteness of the curve cover or finite total length is claimed.
Thus a separated exposed set of Hausdorff dimension greater than one is
also excluded, even if its planar area is zero.

There is a second actual-source restriction at a SINGLE exposed point.
Near x_0 in K_2, smoothness and nu_2(x_0)=omega write the original wall as
s=H_2-g(y), with g>=0, g(0)=0 and grad g(0)=0. In a sufficiently small
patch, all points just above this graph belong to E (Section 6), so
U_1(y+(H_2-g(y))omega)=0. Since the whole patch is a positive distance
from D_1, the actual U_1 and its s derivative are smooth on BOTH sides.
For f(y)=U_1(y+H_2 omega) there is the exact formula

 f(y)=g(y) integral_0^1 partial_omega U_1
                          (y+(H_2-t g(y))omega) dt.              (14)

In particular |f(y)|<=C g(y), with the actual analytic plane trace f from
Section 5. If g vanished to infinite order at zero, (14) would make f
vanish to infinite order there. Its analyticity on the connected whole
plane would force f identically zero, contradicting the original
coefficient-one plane at infinity. Therefore

 every exposed point strictly beyond the other obstacle has FINITE
 order of contact of its original smooth wall with the support plane. (15)

This statement does not divide by q_2, so critical q_2(x_0)=0 is retained.
It applies to an isolated infinitely flat support point as well as to a
flat patch. More quantitatively, if r(x_0) is the finite order of the
nonzero analytic trace f at x_0, some derivative of g of order at most
r(x_0) is nonzero, by differentiating (14). These finite orders can be
bounded uniformly on K_2: otherwise points with orders tending to
infinity have a subsequence converging in compact K_2, and every fixed
derivative of f vanishes at the limit, again impossible. Thus there is
some finite field-dependent integer R such that at each exposed point
some wall height derivative of order at most R is nonzero. No uniform R
across all obstacle pairs is claimed, and no convexity is inferred.

These two restrictions are genuine, rigorously scoped original-source
consumers of the exposed-support analysis. They do NOT exclude ordinary
finite-type isolated extrema or analytic exposed curves. They also do
not upgrade (6) to a nonzero polynomial leading term: the mandatory
tangential carrier still gives the exact transpose cancellation (4),
regardless of the finite order of contact. The general support-gap
exclusion, and a fortiori general CB uniqueness, remains unpaid.

## 8. Final scope of the continuation question

A convenient geometric corollary of (15) is directional and may be used
without guessing a support-asymptotic coefficient: if an original D_2 has
an infinitely flat exposed point in direction omega, then every original
same-data D_1 must satisfy H_1(omega)>=H_2(omega). Likewise, if the exposed
set of D_2 in that direction has Hausdorff dimension >1, its support value
cannot strictly dominate that of a same-data obstacle. Applying the
symmetric conclusion is legitimate only when the corresponding geometric
condition is actually true for the other ORIGINAL obstacle. It is not
legitimate to replace it by a nearby obstacle, perturb the incident field,
or insert an auxiliary flat wall.

This is the concrete remaining logical divide. The upper-cap source has
all the strong cancellations in (4) and (9); its actual whole-plane
consumer rules out non-finite-type and large exposed-set degeneracies.
For the generic finite-type/zero-dimensional case, both facts coexist
without contradiction. A next proof must constrain the full complex
Cauchy combination tau b_tau-b_tau', or bring in an independent relation
from the second complete wall, rather than reuse a nonexistent positive
Laplace coefficient. No such relation has been paid in this draft.
