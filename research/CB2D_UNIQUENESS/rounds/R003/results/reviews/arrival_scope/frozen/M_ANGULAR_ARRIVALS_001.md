# M / R003 / angular realization of the actual source-boundary arrival measure

RH_MODE=RETHLAS_ONLY. Author draft 001. This is a theorem about the SAME actual normalized M004 component. It is not a complete N2 exclusion. The exhaustion approach and bounded logarithm coordinate were independently supplied by A; the angular genericity argument below is M's complementary derivation.

## Statement and hypotheses

Assume the original hypothetical strict nested equal-data pair and retain the exact actual source, original preselected k,d and coefficient-one p. Let G=C\cl(D_-), a0 in D_-, Omega=G x G*, and let nu:S->C subset Omega be M004's connected proper normalization of the actual component. Its global logarithm R satisfies exp R=(z-a0)(w-conjugate(a0)), and both actual phases vanish on that lift. Choose an actual physical outer-wall point s0 on this component. Choose rho>0 with the closed disk of radius rho about a0 contained in D_-.

There is a holomorphic universal cover pi:Delta->S with pi(0)=s0. For normalized Lebesgue almost every xi in the unit circle, as zeta tends NON-TANGENTIALLY to xi, the triple
  (z(pi(zeta)),w(pi(zeta)),R(pi(zeta)))
has a finite limit (b,c,r), with b in cl(G), c in cl(G*), and at least one coordinate on its source wall. The limiting logarithmic sheet is finite and determined by the actual lift:
  exp r=(b-a0)(c-conjugate(a0)).
The actual two-phase zero equations pass to this same finite sheet.

For every fixed entire function Q on C^2 such that Q o nu is not identically zero, the set of these arrivals with Q(b,c)=0 has Lebesgue measure zero. A countable collection of such Q can be excluded simultaneously. In particular H and H# are both nonzero at almost every arrival.

The arrival probability measure is invariant under (b,c,r)->(conjugate(c),conjugate(b),conjugate(r)) when the cover is normalized compatibly with the real involution at s0. Consequently each characteristic source face has mass (1+mass(corners))/2, at least one half. This does not say corners or physical diagonal points have positive mass.

## Dependencies and source status

M004, I/GLOBAL_PRODUCT_SOURCE_GROWTH_002, L/FIRST_REPORT, L/ISOLATED_END_ADDENDUM, N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001 and M008 were fully read in this workspace. M008 remains author-side; it is not used to prove the measure construction itself. The entire H,H# and the continuous one-sided V,V# traces are the actual source objects, not arbitrary replacement fields.

The disk-cover existence uses hyperbolic uniformization. Xiaojun Huang, Lectures Notes on Complex Variables II, sections 3.2 and 3.3, especially Theorem 3.3.4, was retrieved from the author's Rutgers-hosted notes and read in full with its Green-function/Perron proof. The local file and exact reading ranges are recorded in the source ledger. The notes contain several typographical sign/name errors; this draft uses the corrected argument below, not those literal formulas. The claim in 3.2.7(1) about bounded harmonic functions on an arbitrary hyperbolic-type surface is not imported. Here a bounded nonconstant holomorphic function is already explicitly present.

Krantz arXiv:1608.08685, Proposition 5.3 and Remark 5.4, gives the no-growth angular uniqueness theorem; its full proof and surrounding Theorem 5.1 were read. Its abbreviated Lipschitz-domain transfer is not used as an unexplained step: a direct Poisson-barrier proof is given below. No several-variable uniqueness theorem from that paper is imported.

## 1. Bounded coordinates and the cover

Set on S
  f=rho/(z-a0),  g=rho/(w-conjugate(a0)),
  h=1/(1+R-2 log rho).
These functions are holomorphic and nowhere zero. Since |z-a0|,|w-conjugate(a0)|>rho,
  |f|<1, |g|<1,
  Re(1+R-2 log rho)=1+log(|z-a0||w-conjugate(a0)|/rho^2)>1,
so |h|<1. The actual outer-wall germ makes f and g nonconstant.

The topological universal cover of S inherits a complex structure by lifted charts. Its pulled-back f is bounded and nonconstant. It is therefore of hyperbolic type, and hyperbolic uniformization identifies it with Delta. This uses neither finite topology of S nor properness/finite degree of a coordinate projection.

For precision, the Green-function route to the used uniformization statement is this. A bounded nonconstant holomorphic function gives a nonconstant bounded-above subharmonic function. On a simply connected surface, the Perron construction of positive Green functions with a unit logarithmic pole is bounded by comparison with an exterior harmonic barrier obtained from that subharmonic function. Local harmonic replacement and the Harnack principle give the Green function. Its least-positive-majorant property is proved by the maximum principle on an exhaustion. For a Green function G_p, exp(-G_p-i G_p^*) is a globally single-valued disk-valued holomorphic function Psi_p with its sole simple zero at p, because its conjugate increment around p is 2pi. For q different from p, let B_q be the disk automorphism sending Psi_p(q) to zero, and let n be the order of B_q(Psi_p) at q. Minimality gives
  G_q <= -(1/n) log|B_q(Psi_p)|,
hence |Psi_q| >= |B_q(Psi_p)|^(1/n) >= |B_q(Psi_p)|.
At x=p and with p,q interchanged this implies |Psi_q(p)|=|Psi_p(q)|. The holomorphic quotient B_q(Psi_p)/Psi_q is bounded by one, attains modulus one at p, and is constant. Therefore Psi_p takes the value Psi_p(q) only at q. It is injective. Its image is a simply connected proper plane domain; the planar Riemann mapping theorem yields Delta. This records the exact part of the classical proof used, rather than classifying ends of S.

## 2. Fatou limits for the three bounded functions

We record a direct bounded-function form. If F is holomorphic on Delta and |F|<=1, its Taylor coefficients satisfy sum |a_n|^2<=1 by Parseval on circles and monotone convergence. Let F_b in L^2(partial Delta) have the Fourier coefficients a_n for n>=0 and zero for n<0. The Poisson integral of F_b is F.

At a Lebesgue point xi of F_b, this Poisson integral converges to F_b(xi) in every fixed Stolz cone. One may verify the angular assertion directly: for z in such a cone with delta=1-|z|, the Poisson kernel is bounded by C_A delta/(delta^2+t^2) in angular distance t from xi. Split the integral of |F_b-F_b(xi)| into |t|<delta and the dyadic arcs 2^j delta<=|t|<2^(j+1)delta. On arcs shorter than a fixed epsilon, the Lebesgue-point property bounds the integral by o(arc length), while the kernel weights sum geometrically; the remaining arcs contribute O(delta) times a fixed integrable function. Let delta tend to zero and then epsilon tend to zero. Thus non-tangential limits exist almost everywhere.

Apply this separately to f o pi, g o pi, h o pi. Their limits are nonzero almost everywhere: this follows already from the angular uniqueness lemma in section 3, applied to each nowhere-zero nonconstant or nonzero constant function. Therefore the inverse coordinate formulas give finite angular limits b,c,r almost everywhere. The source exterior constraints give b in cl(G), c in cl(G*).

## 3. Angular uniqueness without a growth assumption

Lemma. If a holomorphic F on Delta has non-tangential limit zero on a subset E of the unit circle of positive length, then F is identically zero.

Proof. Fix cones of a small positive aperture. For theta in E let M_j(theta) be the supremum of |F| on the cone at theta with |z|>1-1/j. These measurable functions decrease to zero. Egorov and inner regularity give a compact E0 subset E of positive length on which convergence is uniform. Consequently F tends uniformly to zero on the union of these cones as |z| tends to one. For sufficiently large r0, |F|<=1 on that union with |z|>r0.

Take r1>r0, r1>1/2, and let U be the union of |z|<r1 and the truncated cones based at E0, chosen so their lower pieces meet the disk. Then U is connected, F is bounded by some M>=1 on U, and F tends to zero at every point of E0 along U. No smoothness or conformal boundary theorem for U is needed.

Let v be the disk Poisson integral of the indicator of E0. At any boundary point z of U which is inside Delta, the angular interval centered at arg z of length proportional to 1-|z| does not meet E0: otherwise z would be in one of the cones. The disk Poisson measure of that interval has a uniform positive lower bound c>0, depending only on the cone aperture and r1. Therefore v(z)<=1-c on this part of the boundary. At the remaining boundary points, which belong to E0, F tends uniformly to zero.

For each positive integer N, the subharmonic function
  log(|F|/M)+N(v-(1-c))
has boundary limsup at most zero everywhere on U, and is bounded above by N. The bounded-domain maximum principle therefore makes it nonpositive throughout U. At a radial point p sufficiently close to a Lebesgue density point of E0, v(p)>1-c. Letting N tend to infinity forces F(p)=0. The same reasoning holds in an open neighborhood of p; the identity theorem proves F=0. This proves the lemma. The essential distinction is angular convergence; radial convergence alone is insufficient.

## 4. Properness forces a true source-boundary arrival

Fix an angle where all three finite limits exist. Suppose the limiting base P=(b,c) were in Omega. Since C is closed analytic there, P is in C. The proper finite normalization nu has a finite fiber over P, and sufficiently small neighborhoods of P have preimages contained in disjoint branch neighborhoods of that fiber. This follows from properness: otherwise a sequence outside those branch neighborhoods with images approaching P would have a convergent subsequence over P, contradiction.

The connected radial tail pi(r xi) must eventually lie in one of those neighborhoods, and shrinking the base neighborhoods shows it tends to one point s in S. A coordinate disk around s is evenly covered by pi. The lifted radial tail lies in one component of its preimage, where the inverse branch is holomorphic and continuous. It would consequently tend to an interior point of Delta rather than xi on its boundary. Contradiction. At least one of b,c is therefore on the corresponding source wall.

Notice what is NOT assumed: pi is not proper; neither coordinate projection is proper; no end is classified as a puncture; there is no global sheet bound. Only normalization properness over compact subsets of Omega and the local path lifting property of a covering are used.

## 5. Actual sheet and full source equations

The finite r limit is the limit of the canonical R, not a deck integer chosen at the endpoint. Continuity gives exp r=(b-a0)(c-conjugate(a0)). Choose any local logarithm L0 of that nonzero product near (b,c). Along a connected sufficiently late radial tail,
  R-L0=2pi i n
for one fixed integer n. The finite limit ensures this is a finite actual arrival sheet. The one-sided source regularity proved in M008 and the explicit integrable logarithms in N2b give V,V# continuous on every finite product boundary chart. Hence
  V(b,c)=H(b,c)r/(4pi),
  V#(b,c)=H#(b,c)r/(4pi).
Equivalently, the two full mixed-source equalities or the two branch-qualified corner arc integrals in N2b vanish on precisely this sheet. No mixed integral or moving endpoint is dropped.

For any fixed entire Q with Q o nu not identically zero, Q o nu o pi is holomorphic on Delta. At a finite angular arrival its angular limit is Q(b,c). If Q(b,c)=0 on a positive-length set, section 3 would make the pullback identically zero, contradiction. This proves generic avoidance. H and H# meet the hypothesis because both are nonzero on the chosen physical starting arc.

## 6. Real involution, probability and scope

The actual component is preserved by rho(z,w)=(conjugate(w),conjugate(z)): it carries the same physical wall germ, and irreducible continuation fixes the component. The normalization lifts this to an antiholomorphic involution tau fixing the real wall lift. The identity theorem gives R(tau s)=conjugate(R(s)). Lift tau to the universal cover fixing 0; the lift is an antiholomorphic disk automorphism fixing 0 and is an involution. After a rotation it is complex conjugation. Its boundary action preserves normalized Lebesgue measure.

Push normalized Lebesgue measure through the almost-everywhere limiting triple. This defines a probability mu on finite actual lifted arrivals, invariant under the displayed swap/conjugation. Let E_z be the face b in Gamma and E_w the face c in Gamma*. Their union has full measure, and their masses are equal. Hence
  mu(E_z)=mu(E_w)=(1+mu(E_z intersection E_w))/2 >= 1/2.

All bounded holomorphic polynomials in the compact coordinates f,g,h obey
  integral P(f_b,g_b,h_b) dmu = P(f(s0),g(s0),h(s0)).
This follows by the mean-value identity on circles and dominated convergence. A's separately derived exhaustion method yields the same type of relation without uniformization and additionally proves domination of each source-face marginal by original exterior harmonic measure.

The theorem is a global restriction on boundary arrivals of the actual S. It does NOT show these source correlations are incompatible, does not give positive arc pairings, does not assert every end is typical, and does not justify an integral of an unbounded source kernel by these bounded polynomial moments.

## First unpaid step and reproduction

The next unpaid implication is whether these coupled finite, sheet-controlled, generically nonvanishing actual arrival relations force incompatibility with the original unit-plane-wave density. No such incompatibility has been proved here.

Reproduce by checking f,g,h, the exact disk-cover hypothesis, the bounded Poisson proof, the direct angular-uniqueness barrier, normalization properness only over an interior compact set, and the actual one-sided source traces. All full classical theorem assumptions and the exact provenance limits are recorded above. Status: author derivation pending independent checking.

