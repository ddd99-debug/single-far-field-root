Run_id: 20260908T185030Z_c29bcf918378. Statement: # Complete scoped physical current bridge tests

Use the original physical class: fixed k>0 and real unit d; bounded one-sided C-infinity open D in R^3 with connected exterior; actual U=exp(ik x dot d)+u^s with outgoing u^s, Helmholtz equation and zero Dirichlet data on the entire boundary. The following three assertions hold.

(A) Exact phase trial form. Let Omega be any bounded connected component of {x in G_D:U(x)!=0}. Set rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2 and E=integral_Omega A. Then 0<E<infinity. The set of integers (2pi)^-1 integral_gamma beta over piecewise smooth closed loops in Omega is a nonzero subgroup m Z, m>=1. There is a smooth q0:Omega->S1 with q0^m=q and Im(dq0/q0)=beta/m. Put A0=rho^2|beta/m|^2 and E0=E/m^2. For every smooth real 2pi-periodic function g,

    integral_Omega A0 g(q0)=E0/(2pi) integral_0^(2pi) g(t) dt.

Here g(q0) means g(t) where q0=exp(it), which is well-defined by periodicity. For every smooth real 2pi-periodic f, rho f(q0) belongs to H_0^1(Omega), and

    Q[rho f(q0)] := integral_Omega (|grad[rho f(q0)]|^2-k^2 rho^2 f(q0)^2)
                 = E0/(2pi) integral_0^(2pi) (f'(t)^2-m^2 f(t)^2) dt.

The map f->rho f(q0) is injective. On its real trial space the polarized form Q has negative index exactly 2m-1, radical dimension exactly two, and maximal dimension of a subspace on which Q is nonpositive equal to 2m+1. Thus infinitely many smooth phase powers do not yield infinitely many nonpositive trial directions. For the unrooted phase q, the corresponding form is E/(2pi) integral(f'^2-f^2), with indices 1,2,3.

(B) Exact physical counterexample to universal incident-current positivity. Define b(t)=0 for t<=0 and b(t)=exp(-1/t) for t>0, eta(s)=b(4-s)/(b(4-s)+b(s-1)), r=sqrt(x1^2+x2^2), B(r)=sqrt(16-r^2), and

    D_cup={r<4, -B(r)<z<B(r)-6 eta(r^2)}.

This is a bounded one-sided C-infinity open obstacle with connected exterior. For every k>0 the actual coefficient-one incident plane exp(ikz) and outgoing sound-soft solution has both strictly positive and strictly negative j dot e3, j=Im(conjugate(U)grad U), in the fluid part of every slab {r<2, alpha<z<beta}, 0<alpha<beta<1. For prescribed d, rotating this cup by any R in SO(3) with R e3=d gives the same exact two-sign assertion in the rotated slabs for exp(ik x dot d). The cup is independent of k. Consequently the original physical hypotheses do not imply j dot d>=0 throughout the exterior.

These are complete scoped assertions concerning the actual original physical field. Part (A) is a conditional structural theorem on any bounded nonzero component, not an assertion that such a component exists. Part (B) is an actual physical single obstacle, not two obstacles with equal far fields; its mouth subdomains are not asserted to be bounded components of {U!=0}. Neither part resolves original full uniqueness or supplies an exact distinct same-data physical pair.


(C) Backflow can occur with no total-field zeros or phase periods. For every fixed nonempty bounded one-sided smooth obstacle D with connected exterior, there is kappa_*(D)>0 such that for every 0<kappa<kappa_*(D) and every real unit d the actual total field exp(i kappa x dot d)+u^s is nowhere zero in the entire exterior and has a smooth globally single-valued real phase. This auxiliary small-frequency assertion has constants depending on the fixed geometry, uniformly in direction. In particular for every originally prescribed k>0 and d, some sufficiently small rotated scaled copy D_(a,d)=a R_d D_cup, R_d e3=d, has an actual coefficient-one field at exactly this prescribed k,d with all three properties: no exterior zeros; a smooth global phase and hence zero phase period on every closed exterior loop; and both strictly positive and strictly negative j dot d in every corresponding scaled rotated mouth slab. Its nonzero set is its connected unbounded exterior, so it has no bounded nonzero component. Backflow therefore implies neither a field zero nor a trapped component nor a nonzero phase period.

Part (C) returns to the originally fixed k,d by exact spatial scaling with a=kappa/k. It is an exact physical countertest of an intermediate converse, not an equal-data obstacle pair or an unrestricted inverse-uniqueness assertion. No finite-mode or numerical approximation is a premise.
. Proof:
# Expanded complete physical current bridge packet

This version adds the completed zero-free physical backflow theorem to the preceding fully assembled packet. The preceding version was prepared but not submitted, not rejected. Every carrying mathematical dependency is present below, not imported through a verification label.

# Full proof packet: phase trial form and actual physical cup backflow

The following source blocks are included in full, not imported through a previous verdict. Any candidate or author-side status text inside a source block describes its preparation history. This is the complete new proof submitted for fresh verification against the attached statement. The original uniqueness or exact-pair goal is not asserted.


# Included complete dependency: Complete physical and cutoff dependencies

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


# Included complete dependency: New exact phase trial form derivation

# Developed test: phase powers and the missing infinite-dimensional contradiction

Status: complete analytic derivation in preparation for fresh verification, not a prior certified premise. RH_MODE=RETHLAS_ONLY. This supplements the new trapped-current route and is not the original solution.

Let Omega be a bounded nonzero component of an actual physical field U. Put rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2, and E=integral_Omega A. The modulus cutoff in circulation_v1 proves rho and rho f(q) are in H_0^1(Omega) for every smooth real function f on the circle: |rho f|<=C rho and |grad(rho f)|<=C|grad U|. All identities below use the same compact cutoffs and their vanishing error estimate, and not a presumed regular nodal boundary.

First, div j=0 and j=rho^2 beta. Test it with a smooth periodic function f(q) times chi(rho/epsilon). In each local argument theta, grad f(q)=f'(theta) beta, so passing to the limit gives

    integral_Omega A f'(q)=0.

Every smooth zero-mean function on the circle has a smooth periodic primitive. Consequently the pushforward of the finite measure A dx under q is exactly E/(2pi) times arc length: for every smooth periodic g,

    integral_Omega A g(q) = E/(2pi) integral_0^(2pi) g(theta) dtheta.    (P1)

The energy E is strictly positive: E=0 would imply beta=0 and constant phase in connected Omega, which the physical plane and unique continuation exclude. Thus the whole circle is in the image of q, also following from the nonzero-period loop.

The real part of the Helmholtz equation for rho exp(i theta), computed locally, gives

    -Delta rho = (k^2-|beta|^2) rho.

Multiply by rho f(q)^2 chi(rho/epsilon), integrate by parts and let epsilon tend to zero. The cutoff error is bounded by C integral_{epsilon<rho<2epsilon}|grad U|^2. All non-error terms are integrable, since rho^2|beta|^2<=|grad U|^2 and |grad rho|<=|grad U|. This yields

    integral [ f(q)^2 |grad rho|^2
             +2rho f(q)f'(q) grad rho dot beta
             +( |beta|^2-k^2)rho^2 f(q)^2 ] = 0.

Expanding the exact Dirichlet quadratic form Q[z]=integral(|grad z|^2-k^2|z|^2) at z=rho f(q) then gives

    Q[rho f(q)] = integral A (f'(q)^2-f(q)^2)
                = E/(2pi) integral_0^(2pi) (f'^2-f^2).                (P2)

This is the complete form on the phase-function trial space, not only its diagonal on individual powers. Polarization supplies all mixed terms.

More generally the subgroup of integers obtained from (2pi)^-1 integral beta over closed loops is m Z for a unique m>=1. It is nonzero by circulation_v1. Define q0 by exponentiating (1/m) times the path integral of beta from a base point; choose the base phase so q0^m=q. Changing paths changes this exponent by 2pi times an integer, so q0 is a well-defined smooth circle-valued function. Put beta0=beta/m, A0=rho^2|beta0|^2, E0=E/m^2. The same proof, using j=m rho^2 beta0, gives

    Q[rho f(q0)] = E0/(2pi) integral_0^(2pi) (f'^2-m^2 f^2).         (P3)

The map f->rho f(q0) is injective. Indeed (P1) applied to q0 shows its phase-energy pushforward is positive uniform measure, so f(q0)=0 everywhere forces integral f^2=0.

Writing a real smooth periodic f as its constant Fourier mode plus cosine/sine modes, (P3) has negative coefficients precisely at degrees 0<=n<m, zero coefficients at degree n=m, and positive coefficients at n>m. Therefore this infinite-dimensional phase-function trial space has a negative subspace of dimension 2m-1, a radical of dimension two, and maximal nonpositive subspace dimension 2m+1. For the original phase q without rooting, the respective numbers are 1,2,3.

The tempting implication that infinitely many phase powers supply infinitely many nonpositive Helmholtz-energy directions is FALSE. Higher powers have exact positive energy (n^2-m^2)E0 times their circle norm. This new form calculation blocks that proposed proof route; it does not rule out other amplitude-dependent trial directions or solve the original target.

The only imported dependency for a complete verifier packet is the entire circulation_v1 proof (modulus cutoff, positive E, and nonzero period). No eigenvalue bound is needed for (P1)--(P3). If later combined with a fixed cube min--max argument, the nonpositive dimension supplied by a component is 2m+1, not infinity. Such a spectral refinement alone is not offered as the continuation's original-goal result.


# Included complete dependency: Exact actual physical cup countertest

# Exact physical backflow in an explicit smooth cup

RH_MODE = RETHLAS_ONLY. Author-side complete candidate; no native verifier has been run by this helper. All constructions use the prescribed coefficient-one plane and the actual outgoing sound-soft solution. The original same-data uniqueness problem is not resolved.

## Dependencies and scope

The standard properties of the physical smooth exterior Dirichlet solution used below are stated explicitly: for a bounded one-sided smooth obstacle with connected exterior, the outgoing solution exists uniquely; its total field is smooth up to the exterior boundary, real analytic in the exterior, and its outgoing part and first spatial derivatives are O(|x|^{-1}) uniformly at infinity. These are the same physical solution properties used in the supplied complete complex-envelope proof, Sections 1–2. Real analyticity also follows locally by applying harmonic analyticity to U(x) exp(kt) in four real variables. The outgoing derivative estimate follows by differentiating the smooth far-field expansion, or by the exterior spherical expansion. No theorem from the native or web search is imported.

Other tools are integration by parts, mollification of continuous distributionally divergence-free vector fields, the identity theorem for real analytic functions on a connected open set, and elementary smooth cutoff construction. The proof below provides the actual geometry and every required flux implication. The numerical sphere scouts are not premises.

# lemma lem:zero_extended_physical_current

## statement

Let k>0 and let D be any admissible smooth sound-soft obstacle. Write U for its actual coefficient-one plane-wave total field and

    j = Im(conjugate(U) grad U) in G_D.

Extend j by zero to the obstacle and its boundary; call the resulting vector field J. Then J is continuous on R^3 and div J=0 in the sense of distributions. If d is the incident direction, j dot d is real analytic on connected G_D and

    j(x) dot d = k + O(|x|^{-1})

at infinity.

## proof

Write U=v+iw with real v,w. Then j=v grad w-w grad v and

    div j = v Delta w-w Delta v = -k^2 v w+k^2 w v = 0.

Smoothness up to the boundary and U=0 there give j=0 on the entire boundary, so its zero extension is continuous. For any compactly supported smooth test function, integration by parts in the exterior gives no boundary term because j=0 on the material boundary. Therefore div J=0. This argument permits arbitrarily many boundary components as long as D has the stated smooth compact boundary.

The interior analyticity of v,w and their derivatives makes j dot d real analytic. Since p=exp(ik x dot d), grad p=ik d p, and u^s and grad u^s are O(|x|^{-1}), expansion of Im(conjugate(p+u^s) grad(p+u^s)) gives j=kd+O(|x|^{-1}). QED.

# lemma lem:explicit_admissible_cup

## statement

In coordinates x=(x_1,x_2,z), put r=(x_1^2+x_2^2)^(1/2). Define

    b(t)=0 for t<=0, and b(t)=exp(-1/t) for t>0,
    eta(s)=b(4-s)/(b(4-s)+b(s-1)),
    B(r)=sqrt(16-r^2),
    h(r)=B(r)-6 eta(r^2),                    0<=r<4,
    D={r<4, -B(r)<z<h(r)}.

Then D is bounded, open, has a one-sided C-infinity boundary, and has connected exterior. The cylinder

    C={r<2, -3<z<1}

has its closed side and closed bottom compactly contained in D. The open cylinder

    V={r<1, 0<z<1}

is contained in G_D.

## proof

The denominator defining eta is positive for every real s: its two summands could both vanish only if s>=4 and s<=1. Thus eta is smooth, equals one for s<=1 and zero for s>=4, and takes values in [0,1]. Its use as eta(r^2) is smooth at the axis.

For r<=2, B(r)>=sqrt(12), and hence

    h(r)-(-B(r)) = 2B(r)-6 eta(r^2)
                    >=2 sqrt(12)-6>0.

For r>=2 the cutoff is zero, so the obstacle is exactly the ball of radius four there. Its upper boundary on r<2 is the smooth graph z=h(r); it stays strictly above the lower spherical boundary. At r=2 the graph joins the original spherical boundary with all derivatives, because eta is smooth and identically zero on r>=2. Near r=4 the boundary is the unchanged sphere, so the graph coordinate singularity of B at r=4 creates no boundary singularity. The lower boundary, upper graph, and unchanged spherical part therefore form an embedded one-sided smooth boundary. Boundedness and openness are immediate.

Every exterior point inside the radius-four sphere lies above the upper graph: the lower spherical boundary remains unchanged. Increasing z on the vertical ray at this point's fixed r stays above h(r) until the ray exits the sphere. Every exterior point can therefore be joined to the connected region outside the ball. This proves connectedness of G_D without imposing any extra target hypothesis.

For r=2 and -3<=z<=1 one has

    -sqrt(12)<-3<=z<=1<sqrt(12)=h(2),

so the closed side of C lies strictly inside D. On its bottom z=-3, 0<=r<=2, the bounds

    -B(r)<=-sqrt(12)<-3,
    h(r)>=sqrt(12)-6>-3

show that the entire closed bottom also lies in D. These sets are compact, so each has a neighborhood inside D.

Finally, when r<1, eta(r^2)=1 and h(r)=B(r)-6<=-2. Hence every point with r<1 and 0<z<1 lies strictly above h(r) and in G_D. QED.

# lemma lem:zero_aperture_flux

## statement

For the physical total field outside the cup above with incident direction e_3, and for every t in (-3,1),

    integral_{r<2, z=t} J_z dx_1 dx_2 = 0.

In particular this holds for every t in (0,1), although the field is nonzero in an open central part of the cavity.

## proof

Apply div J=0 to the bounded cylinder C_t={r<2,-3<z<t}. Its side and bottom lie in D by the preceding estimates, so J is zero there. Only its top disk can contribute to the flux.

For completeness, the possible intersection of the top disk with the material boundary needs no transversality assumption. Mollify J on R^3. Every mollified field is smooth and divergence free, so its flux over the piecewise smooth boundary of C_t is zero. Continuity of J gives uniform convergence of its mollifications on the compact boundary, and passing to the limit gives the flux identity. The side and bottom terms vanish. QED.

# theorem thm:physical_cup_backflow_at_every_frequency

## statement

For every prescribed k>0 and every prescribed real unit vector d, there exists an explicitly specified bounded open obstacle D_d with one-sided C-infinity boundary and connected exterior such that its actual coefficient-one incident plane-wave sound-soft total field

    U_{D_d}(x)=exp(ik x dot d)+u^s_{D_d}(x),

with u^s outgoing, has points x_+ and x_- in its fluid cavity at which

    Im(conjugate(U_{D_d}) grad U_{D_d})(x_+) dot d > 0,
    Im(conjugate(U_{D_d}) grad U_{D_d})(x_-) dot d < 0.

Indeed, after aligning d=e_3, both signs occur in G_D intersect {r<2, alpha<z<beta} for every 0<alpha<beta<1. The obstacle D_d is a rotation of the explicit cup in the preceding lemma and is independent of k.

## proof

First set d=e_3 and use the explicit cup D. Fix any 0<alpha<beta<1. Suppose j_z>=0 throughout the fluid part of the mouth slab {r<2,alpha<z<beta}. On material points J_z=0 by definition. Therefore J_z is nonnegative on every whole disk {r<2,z=t}, alpha<t<beta.

The aperture-flux lemma gives zero integral on every such disk. A continuous nonnegative function with zero integral on a disk vanishes on the disk: a strictly positive value would imply a positive integral on a neighborhood of that value. Consequently J_z=0 throughout the whole slab. In particular j_z=0 on the nonempty open fluid cylinder {r<1,alpha<z<beta}.

The real analytic identity theorem on connected G_D now gives j_z=0 everywhere in G_D. The far-field identity j_z=k+O(|x|^{-1}) contradicts k>0. Thus a point with j_z<0 exists in the fluid mouth slab. Applying the same argument to an assumed nonpositive j_z shows that a point with j_z>0 exists there as well. This proves the exact two-sign assertion without identifying the points numerically.

For arbitrary prescribed d, choose an orthogonal rotation R in SO(3) with R e_3=d, and set D_d=R D. Put U_d(x)=U(R^{-1}x). The Laplacian and Sommerfeld radiation condition are invariant under R; the incident part becomes exp(ik (R^{-1}x) dot e_3)=exp(ik x dot d), with coefficient still exactly one. The boundary trace is zero on the entire rotated boundary. Exterior uniqueness identifies U_d with the actual physical field for D_d. Its current obeys j_d(x)=R j(R^{-1}x), so j_d(Ry) dot d=j(y) dot e_3. The two sign assertions and all admissibility conditions transfer exactly. QED.

## First false implication and limitation

The implication

    actual coefficient-one plane + full smooth sound-soft boundary + outgoing
        => Im(conjugate(U) grad U) dot d >= 0 throughout the exterior

is false, by the explicit family above. The construction proves an exact counterexample to this intermediate sign claim for every k,d. It does not construct two obstacles with equal far fields, and it does not claim that the cup has a bounded connected component of {U!=0}. Backflow itself is insufficient to produce such a component.

The first remaining arrow for the original phase-topology route is:

    actual physical field and full zero boundaries
        => exclusion of an ambiguity-producing bounded nonzero component
           with nonzero integer phase period.

Current conservation does not supply this implication through an incident-direction sign assumption, because the latter is already false for genuine admissible physical scatterers.

## Reproducibility

All defining functions and inequalities appear above. The proof requires no floating-point computation, root-finding, approximation, additional incidence, external paid API, runtime installation, or finite-mode truncation. Existing scout scripts and raw outputs are preserved only as failed searches preceding the exact geometric argument. A parent-controlled fresh native verifier can use this complete file together with its exact theorem statement; this helper has generated no verifier result.


# lemma lem:phase_form_index_details

## statement
The negative, radical, and maximal nonpositive dimensions in part (A) are exactly the stated values.

## proof
The phase trial map is injective because the positive uniform pushforward identity applied to f squared makes rho f(q0)=0 imply integral f squared=0. Polarize the derived quadratic identity. The constant circular mode has coefficient -m squared; the cosine and sine modes of degree n have coefficient n squared minus m squared. Fourier orthogonality therefore gives a negative subspace of dimension 1+2(m-1)=2m-1, a two-dimensional radical at n=m, and a nonpositive subspace of dimension 2m+1. No larger negative subspace is possible: its projection to degrees less than m would have a nonzero kernel, on which the form is nonnegative. No larger nonpositive subspace is possible: its projection to degrees at most m would have a nonzero kernel, on which the form is strictly positive. The radical consists exactly of degree m, since testing against each individual Fourier mode makes all other coefficients vanish. The smooth periodic Fourier series and its derivative converge in L2, so these form identities and projection arguments apply to all smooth periodic functions, not only trigonometric polynomials. For the unrooted q the identical calculation uses m=1 and energy E. QED.

# theorem thm:complete_current_bridge_tests

## statement
# Complete scoped physical current bridge tests

Use the original physical class: fixed k>0 and real unit d; bounded one-sided C-infinity open D in R^3 with connected exterior; actual U=exp(ik x dot d)+u^s with outgoing u^s, Helmholtz equation and zero Dirichlet data on the entire boundary. The following two assertions hold.

(A) Exact phase trial form. Let Omega be any bounded connected component of {x in G_D:U(x)!=0}. Set rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2 and E=integral_Omega A. Then 0<E<infinity. The set of integers (2pi)^-1 integral_gamma beta over piecewise smooth closed loops in Omega is a nonzero subgroup m Z, m>=1. There is a smooth q0:Omega->S1 with q0^m=q and Im(dq0/q0)=beta/m. Put A0=rho^2|beta/m|^2 and E0=E/m^2. For every smooth real 2pi-periodic function g,

    integral_Omega A0 g(q0)=E0/(2pi) integral_0^(2pi) g(t) dt.

Here g(q0) means g(t) where q0=exp(it), which is well-defined by periodicity. For every smooth real 2pi-periodic f, rho f(q0) belongs to H_0^1(Omega), and

    Q[rho f(q0)] := integral_Omega (|grad[rho f(q0)]|^2-k^2 rho^2 f(q0)^2)
                 = E0/(2pi) integral_0^(2pi) (f'(t)^2-m^2 f(t)^2) dt.

The map f->rho f(q0) is injective. On its real trial space the polarized form Q has negative index exactly 2m-1, radical dimension exactly two, and maximal dimension of a subspace on which Q is nonpositive equal to 2m+1. Thus infinitely many smooth phase powers do not yield infinitely many nonpositive trial directions. For the unrooted phase q, the corresponding form is E/(2pi) integral(f'^2-f^2), with indices 1,2,3.

(B) Exact physical counterexample to universal incident-current positivity. Define b(t)=0 for t<=0 and b(t)=exp(-1/t) for t>0, eta(s)=b(4-s)/(b(4-s)+b(s-1)), r=sqrt(x1^2+x2^2), B(r)=sqrt(16-r^2), and

    D_cup={r<4, -B(r)<z<B(r)-6 eta(r^2)}.

This is a bounded one-sided C-infinity open obstacle with connected exterior. For every k>0 the actual coefficient-one incident plane exp(ikz) and outgoing sound-soft solution has both strictly positive and strictly negative j dot e3, j=Im(conjugate(U)grad U), in the fluid part of every slab {r<2, alpha<z<beta}, 0<alpha<beta<1. For prescribed d, rotating this cup by any R in SO(3) with R e3=d gives the same exact two-sign assertion in the rotated slabs for exp(ik x dot d). The cup is independent of k. Consequently the original physical hypotheses do not imply j dot d>=0 throughout the exterior.

These are complete scoped assertions concerning the actual original physical field. Part (A) is a conditional structural theorem on any bounded nonzero component, not an assertion that such a component exists. Part (B) is an actual physical single obstacle, not two obstacles with equal far fields; its mouth subdomains are not asserted to be bounded components of {U!=0}. Neither part resolves original full uniqueness or supplies an exact distinct same-data physical pair.


## proof
For (A), the complete physical and cutoff dependency block proves finite positive phase energy and a nonzero integer phase period, without regularity of the nodal boundary or boundedness of a real phase lift. The complete phase trial form block constructs the primitive root from the period subgroup, proves uniform phase-energy pushforward by compact current tests, and computes the full quadratic form using the amplitude equation and justified cutoff limits. The preceding index lemma completes every dimension assertion. For (B), the complete cup block gives the defining functions, checks every geometric and exterior-connectivity condition, proves the zero-extension current and exact aperture flux, and applies analytic continuation to force both signs for every positive frequency with the coefficient-one prescribed plane. It also proves exact rotation covariance. These blocks therefore prove (A) and (B) in full. No floating-point scout or previous native verdict is a premise. The original goal remains unresolved. QED.

# First remaining original-goal arrow

The physical plane-wave and whole-boundary constraints must still exclude, or exactly realize as a same-data pair, the bounded complex nonzero component with nonzero phase period forced by a distinct pair. Universal current positivity is false; infinitely many phase trials do not produce infinite nonpositive energy dimension. Neither failure decides the original arrow.


# Included complete proof: low-frequency nonvanishing and exact fixed-frequency scaled cup

# Small physical obstacles: backflow without any total-field zero or phase period

RH_MODE=RETHLAS_ONLY. Complete author-side candidate, not a verifier verdict. All old candidates and sources remain preserved. The only frequency variation below is an auxiliary proof parameter; the last theorem returns exactly to the originally prescribed k,d and coefficient-one plane by explicit scaling and rotation.

## Dependency boundary

We use the following standard foundational tools with their ordinary exact meanings: the three-dimensional Sobolev inequality ||u||_6<=C||grad u||_2 for compactly supported smooth u; the trace/right-inverse theorem for H^1 on a smooth surface; Lax–Milgram for bounded coercive forms on a Hilbert space; the Schur kernel test; density of smooth functions in surface Sobolev spaces; the distributional identity -Delta(1/(4 pi |x|))=delta_0; Weyl's lemma and the harmonic mean-value property; and the strong minimum principle for nonnegative superharmonic functions. The surface trace theorem is specified and reduced to its flat Fourier calculation below. We also use the actual smooth exterior sound-soft scattering solution and its uniqueness as specified by the original problem. No low-frequency inverse, radiation-bound theorem, single-layer invertibility theorem, or layer-jump formula is imported without proof.

The searched Colton MSRI survey was inspected after parent authorization. Its cited single-layer inverses do not prove the exact low-frequency operator norm needed here, so that survey is not a carrying premise. The static inverse and the uniform frequency perturbation are proved directly below. No other searched paper theorem is imported.

Fix a nonempty bounded smooth obstacle D in R^3 with connected exterior G, write Gamma=partial D, and fix 0<alpha only if needed for interpreting classical smoothness; all operator estimates below use Sobolev spaces and do not need a Holder-space inverse. The parameter in this proof is the real wavenumber kappa>=0. All constants may depend on D, but not on the unit direction d or on sufficiently small kappa.

# lemma lem:static_energy_inverse

## statement

The Newton single-layer trace

    V_0:H^{-1/2}(Gamma)->H^{1/2}(Gamma),
    V_0 sigma = trace_Gamma S_0 sigma,
    S_0 sigma(x)=<sigma(y), 1/(4 pi |x-y|)>,       x notin Gamma,

is a bounded isomorphism. Its inverse norm is finite. The potential is understood by distributional duality off Gamma and by its homogeneous H^1 representative for the trace.

## proof

Let Hdot^1(R^3) be the completion of C_c^infinity in the norm ||grad u||_2. The Sobolev inequality identifies it with a subspace of L^6. If N is a fixed bounded neighborhood of Gamma, Holder's inequality gives ||u||_{L^2(N)}<=C_N||u||_6, so local H^1 norms are bounded by the homogeneous norm.

The trace map gamma:Hdot^1(R^3)->H^{1/2}(Gamma) is bounded and has a bounded right inverse E with compactly supported range. Here is the precise standard trace input. On a compact smooth surface, restriction from H^1 of a fixed tubular neighborhood is bounded onto H^{1/2}; a bounded extension of any H^{1/2} surface value can be chosen in that neighborhood and cut off in a larger bounded neighborhood. For the flat version, Fourier transform in the tangential variables and Cauchy–Schwarz in the normal Fourier variable bound the trace by the H^1 norm. A right inverse is given by the multiplier exp(-|t|sqrt(1+|xi|^2)) times the boundary Fourier transform, whose H^1 norm is bounded by the H^{1/2} norm by direct integration in t. Smooth flattening charts, a finite partition of unity and cutoffs give the stated compact-surface version. The preceding local H^1 estimate then gives bounded gamma on Hdot^1; the compactly supported extension lies in Hdot^1 with its claimed norm.

For sigma in X=H^{-1/2}(Gamma), Lax–Milgram on Hdot^1 gives a unique W_sigma such that

    integral grad W_sigma dot conjugate(grad v)
       = <sigma, conjugate(gamma v)>             for every v in Hdot^1.

Thus ||grad W_sigma||_2<=C||sigma||_X. Conversely, apply this identity with v=E f and take the supremum over ||f||_{H^{1/2}}<=1 to obtain

    ||sigma||_X<=C_E ||grad W_sigma||_2.                         (L1)

Set V sigma=gamma W_sigma. The identity with v=W_sigma and polarization show that V is bounded, self-adjoint and coercive in the dual pairing:

    <sigma, conjugate(V sigma)>=||grad W_sigma||_2^2
                                 >=C_E^{-2}||sigma||_X^2.        (L2)

Lax–Milgram on X, whose dual is H^{1/2}(Gamma), proves that V:X->H^{1/2}(Gamma) is onto and has a bounded inverse; coercivity gives injectivity.

It remains to identify V with the claimed layer, rather than silently replacing the operator. For smooth sigma, the Newton potential S_0 sigma is bounded near Gamma, because the kernel |x-y|^{-1} is uniformly integrable over a compact smooth two-dimensional surface, and is O(|x|^{-1}) at infinity. Thus S_0 sigma belongs to L^6(R^3). Distributional differentiation of the fundamental solution gives -Delta S_0 sigma=sigma delta_Gamma. The defining variational identity gives the identical distributional equation for W_sigma. Their difference is an entire distributionally harmonic L^6 function. Weyl's lemma makes it smooth, and the mean-value inequality gives, for every x and arbitrarily large R,

    |W_sigma(x)-S_0 sigma(x)|
       <= |B_R|^{-1/6} ||W_sigma-S_0 sigma||_6 ->0.

Hence the two potentials agree. For general sigma in X, approximate by smooth densities. The variational solutions converge in Hdot^1 and locally in L^6. Off Gamma, the Newton kernel and each fixed derivative are smooth functions of y, so the duality potentials converge smoothly on compact sets separated from Gamma. This identifies W_sigma=S_0 sigma off Gamma and proves the asserted trace interpretation. No jump formula is used. QED.

# lemma lem:uniform_low_frequency_perturbation

## statement

For small real kappa>=0, define

    Phi_kappa(x,y)=exp(i kappa |x-y|)/(4 pi |x-y|),
    V_kappa sigma=trace_Gamma S_kappa sigma,
    S_kappa sigma(x)=<sigma(y),Phi_kappa(x,y)>.

Then

    ||V_kappa-V_0||_{H^{-1/2}->H^{1/2}}<=C kappa.                 (L3)

The trace is well defined through H^1_loc potentials on either side of Gamma. Consequently V_kappa is invertible for 0<=kappa<kappa_1, for some kappa_1>0, and ||V_kappa^{-1}||<=2||V_0^{-1}|| on this interval after decreasing kappa_1.

## proof

For 0<=kappa<=1 and x,y on a fixed bounded neighborhood of Gamma, put r=|x-y| and

    K_kappa(x,y)=Phi_kappa(x,y)-Phi_0(x,y)
               =i kappa/(4 pi)+R_kappa(x,y).

The exact Taylor remainder and radial differentiation give

    |R_kappa|<=C kappa^2 r,
    |D R_kappa|<=C kappa^2,
    |D^2 R_kappa|<=C kappa^2/r,                 x!=y.            (L4)

One way to verify all three is to write

    R_kappa=-(kappa^2 r)/(4 pi) integral_0^1 (1-s) exp(i s kappa r) ds.

Its radial first and second derivatives have bounds C kappa^2 and C kappa^2 respectively on a fixed bounded r interval; the Cartesian second derivative additionally has the usual radial-first-derivative/r term. Tangential derivatives along Gamma obey the same estimates, with bounded curvature terms multiplying lower derivatives.

On a compact smooth surface,

    sup_{x in Gamma} integral_Gamma |x-y|^{-1} dS_y < infinity,

and the same estimate holds with x,y interchanged. Local graph charts reduce the near-diagonal integral to integral_0^a r^{-1} r dr; the remaining compact separated portion is harmless. Thus the kernel and its first tangential derivatives and mixed x,y derivatives through order two in (L4) satisfy the Schur bounds needed for L^2 operators, with total bound C kappa (the constant i kappa term only affects order zero).

To record the negative-order domain carefully, every sigma in H^{-1}(Gamma) can be written

    sigma=f_0+div_Gamma F,
    ||f_0||_2+||F||_2<=C||sigma||_{H^{-1}}.                     (L5)

Indeed solve (I-Delta_Gamma)v=sigma weakly in H^1(Gamma), put f_0=v and F=-grad_Gamma v, and use Lax–Milgram on this compact surface. Integration by parts in y writes the K_kappa potential as its kernel acting on f_0 minus its y gradient acting on F. The Schur estimates for these kernels and their first x derivatives give

    ||K_kappa sigma||_{H^1(Gamma)}<=C kappa||sigma||_{H^{-1}(Gamma)}.

The continuous embeddings H^{-1/2} into H^{-1} and H^1 into H^{1/2} give (L3).

We also justify the trace of the off-surface potential. For (L5), the order-zero potential kernels are bounded on each bounded spatial set. Their spatial gradients involve at worst C kappa^2/|x-y|. This is a bounded operator from L^2(Gamma) to L^2 of a fixed bounded volume by the two-space Schur test: both sup_x integral_Gamma |x-y|^{-1} dS_y and sup_y integral_volume |x-y|^{-1} dx are finite. Therefore K_kappa:H^{-1}(Gamma)->H^1_loc(R^3) is bounded. Approximate sigma by smooth densities. For those densities the trace of the remainder potential is its surface integral by direct continuity. Passing to the H^1_loc potential limit and the H^1(Gamma) surface-operator limit identifies their traces in H^{1/2}. Adding S_0 from the preceding lemma proves the claimed definition of V_kappa.

Finally factor V_kappa=V_0(I+V_0^{-1}(V_kappa-V_0)). Choose kappa_1<=1 so that C||V_0^{-1}||kappa_1<1/2. The convergent Neumann series gives invertibility and the stated uniform inverse bound. QED.

# lemma lem:uniform_physical_far_bound

## statement

For every d in S^2 and 0<kappa<kappa_1, the physical scattered field satisfies

    |u_kappa^s(x)|<=C_far/|x|               for |x|>=2R_D+1,    (L6)

where D is contained in B_{R_D}, and C_far is independent of kappa and d on this interval.

## proof

The boundary traces of p_kappa,d=exp(i kappa x dot d) are uniformly bounded in H^{1/2}(Gamma), as follows already from their uniformly bounded H^1(Gamma) norm for kappa<=1. Set

    sigma_kappa,d=-V_kappa^{-1}(p_kappa,d|Gamma).

The preceding inverse estimate gives ||sigma_kappa,d||_{H^{-1/2}}<=M uniformly. The potential S_kappa sigma has the required negative incident trace, solves Helmholtz off Gamma, and is outgoing. To check the last assertion even for these distributional densities, expand the outgoing kernel at infinity with its y derivatives on compact Gamma: its leading term is exp(i kappa |x|)/(4 pi |x|) exp(-i kappa xhat dot y), with differentiated remainder O(|x|^{-2}). Pairing with the fixed-order boundary distribution proves the far-field expansion and Sommerfeld condition. The smooth Dirichlet datum and elliptic boundary regularity give the ordinary smooth exterior solution. Physical exterior uniqueness identifies it with u_kappa^s.

For |x|>=2R_D+1 and y in Gamma, |x-y|>=|x|/2. The kernel and its first y tangential derivatives are bounded by C/|x| uniformly for 0<=kappa<=1, since

    |Phi_kappa|=1/(4 pi |x-y|),
    |grad_y Phi_kappa|<=(kappa/|x-y|+|x-y|^{-2})/(4 pi).

Thus ||Phi_kappa(x,.)||_{H^{1/2}(Gamma)}<=C/|x|, using its H^1 norm as an upper bound. Sobolev duality with the uniformly bounded density gives (L6). QED.

# lemma lem:global_nonvanishing_and_phase

## statement

There is kappa_*(D)>0 such that for all 0<kappa<kappa_*(D) and every d in S^2, the actual total field U_kappa,d is nowhere zero in G and has a smooth globally single-valued real phase. No simple-connectivity assumption on G is needed.

## proof

Choose a fixed R>2R_D+1 with C_far/R<1/4 and set L=R+1. Decrease the frequency bound so that kappa<kappa_1 and kappa L<1/4. On |x|>=R, the far bound yields |u_kappa^s|<1/4, so |U_kappa,d|>3/4 there.

On the sphere |x|=L,

    Re U_kappa,d>=cos(kappa x dot d)-|u_kappa^s|
                  >=1-(1/4)^2/2-1/4=23/32>0.                  (L7)

Let Omega=B_L\closure(D) and v=Re U_kappa,d. It solves (Delta+kappa^2)v=0 in Omega, has zero trace on Gamma and strictly positive trace on partial B_L. Its negative part v_-=max(-v,0) belongs to H_0^1(Omega). Testing the weak equation by v_- gives

    integral_Omega |grad v_-|^2=kappa^2 integral_Omega v_-^2.   (L8)

Extend v_- by zero to the enclosing cube (-L,L)^3. The elementary one-dimensional estimate |f(t)|^2<=2L integral_{-L}^L |f'(s)|^2, integrated once more in t and then in the other two coordinates, gives

    integral_Omega v_-^2<=4L^2 integral_Omega |grad v_-|^2.

Because 4kappa^2 L^2<1, (L8) forces v_-=0. Hence v>=0. Now Delta v=-kappa^2 v<=0. If v vanished at an interior point, the strong minimum principle would make it zero in an open set. Real analytic continuation in connected G would make v identically zero there, contradicting (L7). Therefore v>0 throughout Omega. This proves nonvanishing in B_L\closure(D); the far modulus bound covers the rest of G. The argument required no small-frequency C^1 convergence or Hopf-derivative limit.

For the global phase, on G intersect B_L define theta_in=Arg U with the principal argument on the right half-plane. On |x|>R define

    w(x)=exp(-i kappa x dot d)u_kappa^s(x),
    theta_out=kappa x dot d+Arg(1+w(x)).

Since |w|<1/4, 1+w stays in the right half-plane, and these formulas are smooth and exponentiate to U/|U|. On the overlap R<|x|<L,

    |theta_out|<1/4+arctan(1/3)<7/12<pi/2.

Both theta_out and theta_in lie in (-pi/2,pi/2) there and have the same exponential, so they agree exactly. They therefore patch to a smooth real phase on all of G. QED.

# theorem thm:fixed_plane_backflow_without_zeros_or_phase_periods

## statement

For every originally prescribed k>0 and d in S^2, some sufficiently small rotated scaled copy D_{a,d} of the explicit cup in CUP_BACKFLOW_COMPLETE_PROOF.md is an admissible bounded one-sided smooth obstacle with connected exterior whose actual coefficient-one total field for exp(ik x dot d):

1. is nowhere zero in its entire exterior;
2. has a global smooth real phase, and hence zero phase period on every closed exterior loop;
3. has strictly positive and strictly negative incident-direction current inside every correspondingly scaled open mouth slab.

Thus exact physical backflow does not imply either a total-field zero, a bounded complex nonzero component, or a nonzero phase period.

## proof

Let D be the cup with r<4, -sqrt(16-r^2)<z<sqrt(16-r^2)-6eta(r^2), with the explicit smooth eta from the cup proof. That proof gives admissibility and the exact all-frequency backflow by zero aperture flux. For clarity, the carrying local geometry is that the cylinder r<2,-3<z<t has side and bottom inside material, while r<1,0<z<1 lies in the fluid. Its zero-extended physical current is continuous and distributionally divergence free, because U=0 on the whole material boundary. Consequently the current's z-component has zero integral on each aperture disk. A single sign on an open mouth slab would force current zero on an open fluid set, and analyticity on connected G would contradict j_z->kappa at infinity. Both signs therefore occur in every such slab for every kappa>0.

Choose any 0<kappa<kappa_*(D) from the preceding lemma and put a=kappa/k. Choose R_d in SO(3) with R_d e_3=d. Define

    D_{a,d}=a R_d D,
    U_{a,d}(x)=U_{kappa,e_3}(R_d^{-1}x/a).

The incident term becomes exp(i kappa (R_d^{-1}x/a) dot e_3)=exp(ik x dot d), with coefficient exactly one. Scaling of the Laplacian gives (Delta_x+k^2)U_{a,d}=0. The complete Dirichlet trace is zero on the scaled rotated boundary. The outgoing asymptotic exp(i kappa r_y)/r_y becomes a exp(ik r_x)/r_x; equivalently the Sommerfeld residual transforms by a^{-1}. Thus the scattered part remains outgoing at the required k. Exterior uniqueness identifies this formula with the actual prescribed physical solution.

Nonvanishing and the global phase transfer by composition. The current transforms as

    j_{a,d}(x)=a^{-1}R_d j_{kappa,e_3}(R_d^{-1}x/a),

so its dot product with d has precisely the signs of a^{-1}j_{kappa,e_3} dot e_3. The cup's exact backflow therefore persists. Since the entire exterior is connected, unbounded, and nonzero, its complex nonzero set has exactly that one component and no bounded component. The global phase makes every closed-loop phase period zero. QED.

## Scope and reproducibility

The cup geometry and all-frequency backflow proof are supplied completely in CUP_BACKFLOW_COMPLETE_PROOF.md; an end-to-end verifier packet must include that complete file as well as this one. The general low-frequency lemmas above prove their own layer inversion, perturbation and global bound. They are not claimed on the basis of a cited survey statement. The frequency threshold is existential but mathematically specified by finite fixed operator/geometry constants and strict inequalities; no floating or sampled assertion enters.

The first remaining original-goal arrow is unchanged: exclusion of ambiguity-producing bounded complex nonzero components with nonzero phase period for arbitrary unscaled admissible physical scatterers. This theorem proves that backflow alone is insufficient to enforce that topology. It does not claim unrestricted inverse uniqueness or produce distinct equal-far-field obstacles.


# theorem thm:complete_physical_current_bridge_tests_ABC

## statement
# Complete scoped physical current bridge tests

Use the original physical class: fixed k>0 and real unit d; bounded one-sided C-infinity open D in R^3 with connected exterior; actual U=exp(ik x dot d)+u^s with outgoing u^s, Helmholtz equation and zero Dirichlet data on the entire boundary. The following three assertions hold.

(A) Exact phase trial form. Let Omega be any bounded connected component of {x in G_D:U(x)!=0}. Set rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2 and E=integral_Omega A. Then 0<E<infinity. The set of integers (2pi)^-1 integral_gamma beta over piecewise smooth closed loops in Omega is a nonzero subgroup m Z, m>=1. There is a smooth q0:Omega->S1 with q0^m=q and Im(dq0/q0)=beta/m. Put A0=rho^2|beta/m|^2 and E0=E/m^2. For every smooth real 2pi-periodic function g,

    integral_Omega A0 g(q0)=E0/(2pi) integral_0^(2pi) g(t) dt.

Here g(q0) means g(t) where q0=exp(it), which is well-defined by periodicity. For every smooth real 2pi-periodic f, rho f(q0) belongs to H_0^1(Omega), and

    Q[rho f(q0)] := integral_Omega (|grad[rho f(q0)]|^2-k^2 rho^2 f(q0)^2)
                 = E0/(2pi) integral_0^(2pi) (f'(t)^2-m^2 f(t)^2) dt.

The map f->rho f(q0) is injective. On its real trial space the polarized form Q has negative index exactly 2m-1, radical dimension exactly two, and maximal dimension of a subspace on which Q is nonpositive equal to 2m+1. Thus infinitely many smooth phase powers do not yield infinitely many nonpositive trial directions. For the unrooted phase q, the corresponding form is E/(2pi) integral(f'^2-f^2), with indices 1,2,3.

(B) Exact physical counterexample to universal incident-current positivity. Define b(t)=0 for t<=0 and b(t)=exp(-1/t) for t>0, eta(s)=b(4-s)/(b(4-s)+b(s-1)), r=sqrt(x1^2+x2^2), B(r)=sqrt(16-r^2), and

    D_cup={r<4, -B(r)<z<B(r)-6 eta(r^2)}.

This is a bounded one-sided C-infinity open obstacle with connected exterior. For every k>0 the actual coefficient-one incident plane exp(ikz) and outgoing sound-soft solution has both strictly positive and strictly negative j dot e3, j=Im(conjugate(U)grad U), in the fluid part of every slab {r<2, alpha<z<beta}, 0<alpha<beta<1. For prescribed d, rotating this cup by any R in SO(3) with R e3=d gives the same exact two-sign assertion in the rotated slabs for exp(ik x dot d). The cup is independent of k. Consequently the original physical hypotheses do not imply j dot d>=0 throughout the exterior.

These are complete scoped assertions concerning the actual original physical field. Part (A) is a conditional structural theorem on any bounded nonzero component, not an assertion that such a component exists. Part (B) is an actual physical single obstacle, not two obstacles with equal far fields; its mouth subdomains are not asserted to be bounded components of {U!=0}. Neither part resolves original full uniqueness or supplies an exact distinct same-data physical pair.


(C) Backflow can occur with no total-field zeros or phase periods. For every fixed nonempty bounded one-sided smooth obstacle D with connected exterior, there is kappa_*(D)>0 such that for every 0<kappa<kappa_*(D) and every real unit d the actual total field exp(i kappa x dot d)+u^s is nowhere zero in the entire exterior and has a smooth globally single-valued real phase. This auxiliary small-frequency assertion has constants depending on the fixed geometry, uniformly in direction. In particular for every originally prescribed k>0 and d, some sufficiently small rotated scaled copy D_(a,d)=a R_d D_cup, R_d e3=d, has an actual coefficient-one field at exactly this prescribed k,d with all three properties: no exterior zeros; a smooth global phase and hence zero phase period on every closed exterior loop; and both strictly positive and strictly negative j dot d in every corresponding scaled rotated mouth slab. Its nonzero set is its connected unbounded exterior, so it has no bounded nonzero component. Backflow therefore implies neither a field zero nor a trapped component nor a nonzero phase period.

Part (C) returns to the originally fixed k,d by exact spatial scaling with a=kappa/k. It is an exact physical countertest of an intermediate converse, not an equal-data obstacle pair or an unrestricted inverse-uniqueness assertion. No finite-mode or numerical approximation is a premise.


## proof
The preceding complete packet proves (A) and (B) with all physical, cutoff, phase-root, energy-form, geometry and current dependencies included. The included low-frequency proof derives its static Newton-layer inverse from the homogeneous energy problem and identifies the actual potential; it proves the uniform small-frequency perturbation and trace consistency, the uniform outgoing far bound, inner positivity by a negative-part argument, and the exact global phase patch. Its final scaling and rotation argument combines these lemmas with the complete included cup proof to prove (C) at the originally prescribed k,d. Thus every asserted part is proved. No numerical scout, uninspected paper theorem, previous PASS or extra geometric hypothesis is a carrying premise. The original full inverse-uniqueness or exact distinct-pair goal remains unresolved. QED.


Use AGENTS.md to verify the above proof for the statement.