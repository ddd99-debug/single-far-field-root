# M / R003 / almost-everywhere orientation of actual off-diagonal corner arrivals / v2

Author revision v2, RH_MODE=RETHLAS_ONLY. The original v1 remains frozen. This version retains one fixed C2 real extension and C2 graph/h, which suffice for the orientation, countability, Lipschitz epigraph and actual-sheet conclusions. It does not use the reviewer-authored C-infinity extension supplement. This extends M_MIXED_COLLAR_004 at corner arrivals. It preserves arbitrary tangencies, infinite source intersections and the actual finite arriving sheet. It is not a general N2 exclusion.

## Statement

Use the particular angular arrival measure mu and the fixed holomorphic derivative F from M_MIXED_COLLAR_004. Parameterize the original source Gamma counterclockwise by arclength gamma, tangent tau=gamma', and outward-to-fluid normal nu=-i tau.

At mu-almost every source-corner arrival
  (z,w)=(gamma(t),conjugate(gamma(u))),
one has F_z F_w!=0 and the precise orientation condition
  - F_z tau(t) / [F_w conjugate(tau(u))] is a negative real number.    (O.1)
Equivalently F_z tau(t)/(F_w conjugate(tau(u))) is positive real.

Thus the local source-parameter correspondence is orientation reversing: if its derivative is denoted lambda=du/dt, then lambda<0. The two exterior sides are compatible. Transverse source-face intersections and the incompatible tangent orientation carry zero angular-arrival mass.

At such a good corner, a local C2 real implicit graph w=phi(z,conjugate(z)) describes the component in the actual product. Its actual parameter domain can be taken as
  t_normal > max(0,h(s)),
for a C2 real h with h(s0)=h'(s0)=0, after tubular coordinates z=gamma(s)+t_normal nu(s). This is a connected Lipschitz epigraph, even when h has infinitely many zeros or infinite-order tangencies. On the actual domain phi is holomorphic, and both original source phases and the common action retain their fixed arriving sheet throughout its connected local branch.

This asserts neither a smooth collar across BOTH source walls nor analytic continuation through either wall. It does not exclude positive mass on off-diagonal corners.

## Dependencies and exact measure input

M_MIXED_COLLAR_004 supplies the fixed global F, its finite smooth source traces, F|S=0 and F_z,F_w nonzero at almost every angular arrival. Its derivative-genericity argument applies to corners as well as mixed points. The angular measure is realized by connected radial paths on the universal cover.

A's harmonic-measure domination for this same angular measure, explicitly proved in M_GENERIC_SOURCE_ARRIVALS_003, implies that each individual z-source point has zero arrival mass. The latter file gives a direct logarithmic point-capacity proof, so no smooth Poisson-density theorem is imported. Countable source sets are therefore null. This nonatomicity, and not arclength absolute continuity, suffices below.

Only local C-infinity implicit functions, connectedness of an interval and countability in a second-countable space are additionally used. All source data remain the actual fixed-source data.

## 1. Local real graph without crossing the source for the PDE

Fix a good finite corner, so F_z,F_w are nonzero there. The actual F is smooth on the one-sided product closure and holomorphic in its interior. In tubular coordinates for both boundaries, finite-order normal reflection extensions as displayed in M_MIXED_COLLAR_004, applied successively in the two normal coordinates, give a C^r real extension for any fixed finite r. Its boundary jets are exactly those of the actual function.

Choose r=2 once and use that fixed real extension throughout the chart. At the corner, its real w-Jacobian is multiplication by F_w, because F_conjugate(w)=0 is a one-sided limit of the interior Cauchy-Riemann identity. It is invertible. The real C2 implicit-function theorem gives one fixed C2 graph w=phi(z,conjugate(z)). No higher regularity of this chosen extension outside the actual product is inferred. Its differential at the corner is complex linear:
  Dphi(delta z)=-(F_z/F_w) delta z.                    (O.2)
The antiholomorphic differential is zero at that point because F_conjugate(z)=F_conjugate(w)=0 there.

The extension is only a device for a real graph. Wherever z is in G and phi(z) is in G*, F is the original holomorphic function; on that open set phi is holomorphic. Actual points of C near the corner lie on this unique graph. No extended value outside G x G* is treated as a physical or holomorphic field.

## 2. Transverse corner pairs form a null set

Consider the smooth map of the two real source parameters
  K(t,u)=F(gamma(t),conjugate(gamma(u))).
At a zero, its two real differential columns are
  F_z tau(t),  F_w conjugate(tau(u)).
If their real Jacobian is invertible, that zero pair is isolated by the real inverse-function theorem. All such isolated zero pairs form a countable subset of the compact parameter torus: each has a basis neighborhood containing no other zero, and a countable basis distinguishes them. Their z-projections are countable, so their angular-arrival mass is zero.

At every remaining good corner, the two nonzero columns are real-linearly dependent. Thus the number
  lambda=-F_z tau(t)/(F_w conjugate(tau(u)))
is real and nonzero. This is exactly the derivative du/dt that would match the two source tangents in (O.2). The next step determines its sign for almost every actual arrival.

## 3. The incompatible sign permits only countably many path-accessible contacts

Suppose lambda>0 at a good corner. Let s be source arclength near its z-point and t_normal the outward tubular coordinate. Let delta_*(w) be signed distance to the conjugate source, positive in G*. Define
  a(s,t_normal)=delta_*(phi(gamma(s)+t_normal nu(s))).

At the corner, (O.2) gives
  Dphi(nu(t))=-i lambda conjugate(tau(u))
             =-lambda conjugate(nu(u)).
Therefore a_t=-lambda<0. After shrinking, a_t remains strictly negative. The real implicit-function theorem writes a=0 as t_normal=h(s), and a>0 as t_normal<h(s). Consequently the actual product-side parameter domain is exactly
  0<t_normal<h(s)                                     (O.3)
inside a sufficiently small rectangular chart, with h(s0)=0. This description is valid also when h has infinitely many zeros.

The open subset {s:h(s)>0} of an interval is a countable disjoint union of open intervals. The connected components of (O.3) are the corresponding open strips. An actual angular radial tail converging to this corner eventually stays in the chart. Its continuous z-projection is contained in one connected component of (O.3). If its limiting z-point has t_normal=0 and h(s)=0, the limiting s is an endpoint of that component's positive interval. There are only countably many such endpoints.

This argument excludes a possible false step: an accumulation point of many different strips need not itself be path-accessible. A single late connected radial tail cannot change strips while staying in the chart. Finite graph extension gives a unique z-projection there, so hidden switching between distinct sheets cannot avoid this fact.

Every lambda>0 corner has a neighborhood with this description. Choose a countable subcover of these neighborhoods. The union of their path-accessible contact z-points is countable. By the nonatomic source-face marginal, it is mu-null. Thus lambda>0 carries no angular-arrival mass. Together with section 2 and derivative genericity, almost every corner has lambda<0, proving (O.1).

## 4. The compatible side and the retained local branch

For lambda<0, the same calculation gives a_t=-lambda>0. Thus a>0 is t_normal>h(s), while z in G is t_normal>0. Their intersection is
  t_normal>max(0,h(s)).                               (O.4)
At a tangent contact, a_s=0, so h'(s0)=0. The maximum of the two C2 functions 0,h is locally Lipschitz. After shrinking to a rectangle with a common small upper bound, the epigraph (O.4) is connected. No finiteness assumption is imposed on the zeros of h.

On this actual epigraph the graph is holomorphic and F=0. The arriving tail gives a nonempty open branch of the actual C there. The two actual phase functions on the fixed local sheet vanish on that branch; their compositions with the graph are holomorphic on the connected epigraph and hence vanish everywhere by the identity theorem. The graph is therefore the same C branch with its unique local normalization lift. The finite arriving R fixes L0+2pi i n, which remains unchanged throughout the chart. The same argument as in M_MIXED_COLLAR_004 retains Psi=0 and all full N2b boundary terms where their traces are taken.

At a good tangent corner of the contact set h=0, the source parameters have the negative tangent correspondence lambda. Transverse contacts can remain in a local chart; they were removed only in angular measure. If that set is a smooth arc, this is its ordinary derivative. If it is an arbitrary closed contact set, it is the differential of the local projected C2 parameter map at each contact; no arc is invented through a Cantor set.

## 5. What remains open

This proposition derives an orientation constraint and a local Lipschitz branch domain at typical corner arrivals. It does not prove that the contact set is a complete closed source loop, that the source parameter map covers the entire wall, or that an orientation-reversing pairing has a physical diagonal fixed point. Those conclusions would need additional global continuation and endpoint control.

In particular the usual fixed-point statement for a global orientation-reversing circle homeomorphism does not apply to a collection of partial source arcs or arbitrary contact sets. The logarithmic lift cannot be used to close such arcs into a loop without proof. No off-diagonal pairing is turned into a squared norm.

First open arrow: the complete actual unit-plane source relations on the coupled, generically regular mixed/corner arrivals exclude the actual N2 component. Status: new author proposition pending independent review.

Reproduce the fixed-F genericity, real two-parameter Jacobian, tubular normal sign -lambda, countability of positive intervals and connected radial-tail trapping. Then check the compatible epigraph and the exact sheet continuation. No numerical or physical counterexample claim is made.

