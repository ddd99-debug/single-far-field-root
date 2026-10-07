Run_id: 20260908T184137Z_83408304e5e8. Statement: # Physical ambiguity forces trapped phase circulation and incident-current reversal

Fix k>0 and d in S^2. For every bounded one-sided C-infinity open obstacle D in R^3 with connected exterior G_D=R^3\closure(D), let U_D=exp(ik x dot d)+u_D^s be its coefficient-one sound-soft total field: (Delta+k^2)U_D=0 in G_D, U_D=0 on the whole boundary, and u_D^s outgoing. Write T_D={x in G_D:U_D(x) != 0}, rho=|U_D|, and j_D=Im(conjugate(U_D) grad U_D).

1. For every bounded connected component Omega of T_D, there is a piecewise C-infinity closed curve gamma in Omega such that

       (1/(2 pi)) integral_gamma Im(dU_D/U_D) is a nonzero integer.

   In particular the phase has no globally single-valued continuous real lift on Omega; Omega is not simply connected. No boundedness assumption on a putative lift, and no regularity assumption on partial Omega, is needed.

2. The zero extension j_Omega=1_Omega j_D is compactly supported and divergence-free in the sense of distributions on R^3. For every real smooth phi on R^3,

       integral_Omega j_D dot grad phi = 0.

   In particular integral_Omega j_D=0. The scalar j_D dot d takes strictly positive and strictly negative values on nonempty open subsets of Omega. The signed incident-direction flux through every plane x dot d=t is zero, with the current extended by zero outside Omega. For all but at most countably many t in the open interval {x dot d:x in Omega}, that plane has both strictly positive and strictly negative current values within Omega.

3. Suppose D and H are two obstacles in this original class with the same full complex far field for this fixed k,d, and E is the unbounded component of G_D intersect G_H. If H is not contained in D, at least one bounded component Omega of T_D is wholly excluded from E, meets H\closure(D), and satisfies conclusions 1 and 2. Consequently every distinct same-data pair has such a circulation and reversal obstruction in at least one orientation. These conclusions permit crossing boundaries and bounded common-exterior pockets.

4. If D is strictly contained in H and their full complex far fields agree, every nonempty connected component A of H\closure(D) contains a bounded component Omega of T_D with the above nonzero phase period and current reversal. In this nested case the loop lies wholly in A. If a same-data family contains a member D whose bounded nonzero components all have zero phase periods (in particular, if all such components are simply connected), then D contains every member of the family; at most one member of the family can have that property. This does not assert that this member is the only obstacle in the family.

This is an unconditional necessary condition on ambiguity in the complete original physical class, not the original uniqueness theorem or a distinct physical same-data pair. It makes no assertion that the required circulation or incident-current reversal is impossible for physical scattering.
. Proof:
# Scope, dependencies, and conventions

We prove the complete scoped statement in statement.md for the original class of physical fields. We do not assert original uniqueness. All lemmas needed for the new implication are proved below. We use the smooth exterior Dirichlet scattering solution specified by the problem: it is smooth up to the exterior side of a compact C-infinity boundary, is analytic in its exterior, and its outgoing scattered part and first derivatives are O(1/|x|) at infinity. The usual uniform far-field expansion is u^s(r omega)=exp(ikr)F(omega)/r+O(r^-2). Interior analyticity follows directly by lifting a Helmholtz solution U(x) to the harmonic function exp(ks)U(x) in four real variables. We give the equal-far-field continuation argument below, and never continue equality through a bounded common-exterior pocket.

The local reference data/relay001/main.refs/continuation006/complex_envelopes_full_proof.md, sections 1--3 and 6, suggested the compact modulus cutoff and component-separation mechanism. Those mechanisms are proved here rather than imported as a verifier verdict. No external research theorem, finite-source assertion, spectral bound, or assertion about analytic obstacle boundaries is used as a carrying premise. Basic single-variable integration, compactly supported integration by parts, the inverse-function theorem for a nonzero complex value (equivalently a local smooth argument), and the elementary identity principle for real analytic functions are used in their usual meanings.

# lemma lem:physical-preliminaries

## statement

For a fixed obstacle D, v=Re U_D and w=Im U_D are real-linearly independent on every nonempty open subset of G_D. T_D has exactly one unbounded connected component. Every bounded component Omega has compact closure, U_D is continuously zero on its whole boundary (using its exterior trace), and integral_Omega |grad U_D|^2 is finite. The current j=Im(conjugate(U_D) grad U_D) is real analytic in G_D and divergence-free there; j(x) dot d tends to k as |x| tends to infinity.

## proof

If b v+c w is zero on a nonempty open set, analytic continuation in connected G_D makes it zero everywhere. On x=r d, the physical asymptotics give v=cos(kr)+O(1/r) and w=sin(kr)+O(1/r). Taking successively r=2 pi n/k and r=(2 pi n+pi/2)/k gives b=c=0. In particular U_D has no open zero set.

For sufficiently large R, closure(D) is inside B_R and |U_D|>1/2 outside B_R, since the incident wave has modulus one and u_D^s=O(1/r). The outside of the ball is connected. Every unbounded component of T_D meets it, and all its points belong to a single component. Thus this component is the only unbounded one, and every bounded component lies inside B_R.

A boundary point of Omega inside G_D cannot have nonzero U_D: a small connected ball on which U_D stays nonzero and which meets Omega would lie in its component. A boundary point not in G_D is on partial D, rather than in the open set D; its exterior trace is zero. Thus U_D extends continuously with value zero to the whole boundary of Omega. Smooth up-to-boundary regularity and compactness of partial D imply that U_D and its exterior gradient are bounded on closure(B_R) intersect closure(G_D). This follows from finitely many smooth boundary charts and interior neighborhoods of the remaining compact set. In particular grad U_D is square-integrable on Omega. Extending U_D by zero into D gives a continuous function on this compact ball. These are statements for this fixed D; no uniform derivative bound over different obstacles is assumed.

Writing j=v grad w-w grad v gives div j=v Delta w-w Delta v=0. It is real analytic as a polynomial in analytic functions and derivatives. Finally U_D=p+O(1/r), grad U_D=ik d p+O(1/r), p=exp(ik x dot d). Hence j=k d+O(1/r), uniformly in direction. In particular j dot d tends to the strictly positive number k. QED.

# lemma lem:modulus-cutoff

## statement

On a bounded component Omega as above, put rho=|U_D|. Choose chi in C-infinity([0,infinity)) with 0<=chi<=1, chi=0 on [0,1], chi=1 on [2,infinity), and |chi'|<=C. Then chi(rho/epsilon) has compact support in Omega, |grad rho|<=|grad U_D| there, and

    integral_{Omega intersect {epsilon<rho<2epsilon}} |grad U_D|^2 -> 0

as epsilon decreases to zero. If a is any bounded smooth real function on Omega, a chi(rho/epsilon) is a smooth compactly supported test function.

## proof

On Omega, rho is positive and smooth, and grad rho=(v grad v+w grad w)/rho, so Cauchy--Schwarz gives the gradient bound. The support of the cutoff lies in the compact set closure(Omega) intersect {rho>=epsilon}. The preceding lemma and the zero boundary values put this compact set entirely inside Omega. Smoothness of a on that compact set suffices; its derivatives need not remain bounded toward the nodal boundary. Finally the indicators of {epsilon<rho<2epsilon} tend to zero at every point of Omega and are bounded by one, whereas |grad U_D|^2 is integrable. Dominated convergence proves the assertion. QED.

# lemma lem:lift-rigidity-without-bounded-lift

## statement

On such a bounded component Omega, if there is a continuous real theta with U_D=rho exp(i theta), then theta is constant. Therefore no such lift exists for a physical field in this problem.

## proof

A continuous lift is smooth: near any point choose a smooth local argument of the nonzero function U_D; the difference from theta is a continuous integer multiple of 2 pi and is locally constant. Differentiation gives

    beta := Im(dU_D/U_D) = d theta,
    j = rho^2 grad theta,
    |j| <= rho |grad U_D|.

Let f(t)=arctan(t). It is bounded in absolute value by pi/2, and f'(t)=1/(1+t^2)>0. The test function f(theta) chi(rho/epsilon) is smooth and compactly supported by the previous lemma, even if theta is unbounded near the boundary. Testing div j=0 yields

    integral_Omega chi(rho/epsilon) rho^2 |grad theta|^2/(1+theta^2)
      = - integral_Omega f(theta) j dot grad[chi(rho/epsilon)].          (1)

The absolute value of the right side is at most

    pi C integral_{epsilon<rho<2epsilon} |grad U_D|^2,

because on its support rho/epsilon<=2, |j|<=rho|grad U_D|, and |grad rho|<=|grad U_D|. This tends to zero. The left integrand is nonnegative and tends pointwise to rho^2|grad theta|^2/(1+theta^2). Fatou's lemma applied along any sequence epsilon->0 now shows that the integral of this limiting nonnegative function is zero. We did not assume this integral finite in advance. Its integrand is continuous and rho>0 in Omega, so grad theta=0 throughout Omega. Connectivity makes theta constant. Then Im(exp(-i theta)U_D)=0 on the nonempty open set Omega, contrary to the real independence lemma. QED.

# lemma lem:period-detection

## statement

For the nonzero smooth function U_D on Omega, beta=Im(dU_D/U_D) is a closed smooth real one-form. Its integral around a piecewise smooth closed curve is an integer multiple of 2 pi. If all those integrals were zero, U_D/rho would have a global smooth real phase lift. Consequently some period is nonzero, and Omega is not simply connected.

## proof

Locally U_D/rho=exp(i a) for a smooth real argument a, so beta=da and d beta=0. Along any piecewise smooth path, local arguments can be continued by adding multiples of 2 pi on successive overlapping subintervals. For a closed path the final and initial arguments have the same exponential, so differ by 2 pi n, n an integer. This difference is the integral of beta.

If all closed-path periods vanish, fix x0 and an argument a0 at x0. For each x define theta(x)=a0+integral beta along any piecewise smooth path from x0 to x. Such paths exist because a connected open subset of Euclidean space is polygonally connected. The zero-period premise makes the definition independent of path. Locally theta differs by a constant from a local argument, so it is smooth and U_D/rho=exp(i theta). The preceding lemma excludes this. Thus a nonzero integer period exists.

For completeness, integrals of a closed one-form are invariant under a homotopy of closed paths: subdivide the compact homotopy square into sufficiently small pieces lying in coordinate neighborhoods on which beta=da, where integrals around the piece boundaries cancel. Smooth/polygonal approximation inside the open domain gives the same assertion for a continuous contraction. A simply connected Omega would contract every loop to a point and therefore make all periods zero. It is consequently not simply connected. QED.

# lemma lem:current-extension-and-reversal

## statement

The zero-extended current j_Omega is continuous, compactly supported, and distributionally divergence-free on R^3. It is orthogonal to gradients of all smooth real functions. Its integral is zero, but j dot d has both signs on open subsets of Omega. The incident-direction slice-flux assertions in conclusion 2 also hold.

## proof

At any boundary point of Omega, |j|<=rho|grad U_D| tends to zero by the bounded gradient and continuous zero field. Thus extension by zero is continuous and compactly supported. For a smooth real phi on R^3, use phi chi(rho/epsilon) as a compactly supported test on Omega. The bound for phi and grad phi is needed only on the compact closure of Omega. We obtain

    integral_Omega chi(rho/epsilon) j dot grad phi
      = - integral_Omega phi j dot grad[chi(rho/epsilon)].             (2)

The right side tends to zero by the same estimate as in (1), with pi/2 replaced by sup|phi|. The left side converges by dominated convergence to integral_Omega j dot grad phi. This proves the assertion for every phi, and in particular for compactly supported phi proves distributional divergence zero on R^3. Taking phi=x_l for l=1,2,3 gives integral_Omega j=0.

Let h=j dot d. If h vanished identically on Omega, analyticity in connected G_D would give h=0 throughout G_D, contradicting h->k at infinity. If h were nonnegative everywhere in Omega, continuity, nontriviality and openness would give integral_Omega h>0, contradicting the zero integral. The same reasoning excludes nonpositivity. Thus h is strictly positive on one nonempty open subset and strictly negative on another.

Choose orthogonal coordinates x=y+t d, y in d-perp. Define

    q(t)=integral_{d-perp} j_Omega(y+t d) dot d dy.

Continuity and compact support of j_Omega imply that q is continuous and compactly supported, by dominated convergence on a fixed compact disk in the y-plane. Applying (2) with phi(x)=eta(x dot d), for eta in C_c-infinity(R), and Fubini gives integral q(t) eta'(t)dt=0. Thus q is constant as a distribution, hence as a continuous function. A constant compactly supported function is zero. This proves q(t)=0 for every real t.

The projection I={x dot d:x in Omega} is a nonempty open interval: it is open by openness of Omega and an interval by connectivity. Let Z be the set of t in I for which h is identically zero on the entire open slice Omega intersect {x dot d=t}. We show Z is at most countable. Cover Omega by countably many open boxes B_n=V_n times I_n whose closures need not be used and whose axes include d, with each box contained in Omega. For every n, h cannot vanish identically on B_n, by analyticity and its limit at infinity. Choose y_n in V_n for which the analytic one-variable function t->h(y_n+t d) is not identically zero on I_n. Its zero set is discrete, hence countable. Z intersect I_n is a subset of this zero set. The intervals I_n cover I, so Z is a countable union of countable sets.

For t in I\Z, h is nonzero somewhere on the open slice. Since its integral on that slice is zero, continuity makes it take both signs on nonempty relatively open subsets of the slice. Indeed any one-sign, nontrivial continuous integrable function on an open planar set has strictly nonzero integral of that sign. The integral outside Omega on the plane is zero by the definition of j_Omega. This proves the remaining assertion. QED.

# lemma lem:exterior-matching-and-component-exclusion

## statement

If D,H have equal full complex far fields, their fields agree on E, the unbounded common-exterior component. Every component of T_D either lies wholly in E or is wholly excluded from E; the unbounded component lies in E. If H is not contained in D, an excluded bounded component meets H\closure(D).

## proof

Outside a ball containing both obstacles, the outgoing difference has zero far field. Its coefficient a_lm(r) in any spherical harmonic satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

The outgoing condition selects a_lm=c_lm h_l^(1)(kr). Its coefficient of exp(ikr)/r is c_lm(-i)^(l+1)/k, so zero far field makes every c_lm zero. Completeness of spherical harmonics gives zero difference outside the ball. Interior analytic continuation extends this equality exactly along the connected open set E.

If q is in partial E intersect G_D, it lies on partial H. In fact a point in G_H has a connected small ball in both exteriors, and if this ball meets E it belongs to E; whereas a point in the open set H cannot be a limit of E. Matching from E and the smooth exterior zero trace of U_H now give U_D(q)=0. A path inside any nonzero component of U_D therefore cannot cross partial E. Such a component is wholly inside E or wholly outside it. The unique unbounded component meets the common far exterior and so is inside E. All excluded components are bounded.

One-sided smoothness makes D regular open, D=int closure(D). If the open set H were contained in closure(D), it would be contained in int closure(D)=D. Thus H not contained in D implies H\closure(D) is a nonempty open subset of G_D. U_D has no open zero set, so choose x in this set with U_D(x)!=0. Its component Omega in T_D cannot meet E because it contains x in H, which is disjoint from E. It is the required bounded excluded component. We have used no equality of fields in any bounded common-exterior component. QED.

# lemma lem:nested-increments-and-maximality

## statement

For a strict nested same-data pair D subsetneq H, each nonempty component A of H\closure(D) contains a bounded component of T_D. If every bounded component of T_D has zero phase periods, then every same-data H is contained in D. Two members with that property must coincide.

## proof

For D subset H, G_H is contained in G_D and is connected, so E=G_H. At a boundary point q of A which lies in G_D, membership in partial H follows: otherwise a sufficiently small connected ball in H intersect G_D that meets A would lie in its component. The common field equality on G_H and the trace of U_H show U_D(q)=0 there. Any other boundary point of A is on partial D and also has zero trace. Thus U_D is zero on the whole boundary of A.

Choose x in A with U_D(x)!=0, possible because A is nonempty and open. A path in its nonzero component Omega cannot leave A without meeting its boundary where U_D=0. Hence Omega is contained in A and is bounded. The period and reversal conclusions apply to it and its closed curve lies in A. No regularity or connectedness of the full shell boundary is assumed.

If every bounded component of T_D had zero periods, the period-detection lemma says there are no bounded components at all. A same-data H not contained in D would produce one by the previous lemma, a contradiction. So every H is contained in D. If two family members D,H have the property, it gives both inclusions and hence equality. It does not forbid a strictly smaller H lacking the property. QED.

# theorem thm:physical-ambiguity-circulation

## statement

The complete statement of statement.md, conclusions 1--4, holds for the original fixed coefficient-one plane-wave class.

## proof

The lift and period lemmas give conclusion 1 and the current lemma gives conclusion 2. If H is not contained in D, component exclusion supplies an Omega meeting H\closure(D), excluded from E, to which those lemmas apply. If D and H are distinct, at least one inclusion fails, so this applies in at least one orientation. The nested-increments lemma proves conclusion 4 including the precise maximality, rather than uniqueness, conclusion. This proves all asserted scoped conclusions.

The first unproved implication toward the original goal is whether the full plane-wave Dirichlet scattering condition excludes the trapped circulating bounded component required here. Neither nonzero phase periods nor current reversal have been proved physically impossible. This is a necessary obstruction for every distinct pair, including arbitrary crossings and hidden pockets, not a proof of the original injectivity assertion. QED.

# Reproducibility and verification boundary

This is an exact analytic proof with no numerical or finite-mode premise. A fresh verifier must receive this entire proof and the full statement.md, not an earlier verdict. The original main statement has not been replaced by this scoped theorem; no original blueprint_verified.md is authorized by its verification. The bounded monotone phase test, distributional extension, per-slice sign claim, arbitrary-pair exclusion, and one-sided maximality distinction are the new proof obligations.


Use AGENTS.md to verify the above proof for the statement.