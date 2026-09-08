Run_id: 20260908T170607Z_df49c79058e2. Statement: # Global structure of one original fixed-plane-wave far-field fiber

Fix k>0 and d in S^2. Let F be the family of all bounded one-sided C-infinity open obstacles in R^3 with connected individual exteriors and the same full complex far field as a fixed admissible obstacle D_0, for the SAME coefficient-one incident plane wave p(x)=exp(ik x dot d). Each member has the exact physical zero Dirichlet condition on its entire boundary and outgoing scattered field. Neither obstacles nor their boundaries are assumed connected.

There are R>0 and L>R such that every member's closure is in B_R. Put
M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2}, N=2^M and h=M+1.

(A) For every D in F, at most N unbounded common exteriors E(D,H) occur for H in F; at most N members contain D; every inclusion chain in F has at most h members. Finitely many members of F generate, by taking their filled union, a bounded regular-open set K containing all of F. Its exterior is connected, and the common physical field on that exterior vanishes continuously on all of partial K. K is not asserted smooth or admissible.

(B) For every integer m>=0, F_m={D in F: partial D has at most m connected components} is finite. More precisely, b_m=1 and b_j=h[1+(N-1)b_{j+1}] for j=m-1,...,0 give |F_m|<=b_0. Thus any infinite unrestricted F must have unbounded boundary-component counts. Finiteness or uniqueness of the unrestricted F is not asserted.

(C) For every D_1,D_2 in F, let E be their unbounded common exterior and P_all the union of the bounded components of their common exterior. If P_all is nonempty, its closure is at positive distance from closure E. Each bounded component has an open boundary patch on partial D_1 inside G_{D_2} and another on partial D_2 inside G_{D_1}. The difference U_1-U_2 has traces -U_2 and U_1 on these respective patches; no vanishing of these traces is asserted.

(D) The corresponding implication of equality inside pockets is false if the zero Dirichlet condition is removed, even retaining all the stated smooth connected-exterior geometry, the same fixed k,d and coefficient-one incident plane wave, Helmholtz equations, outgoing radiation, exact equality of full far fields, analytic continuation through the complete individual boundaries, and an exposed orthogonal closed crossing circle. For every fixed k,d there is an exact such auxiliary pair with exactly one bounded common-exterior pocket, whose fields agree on E but differ everywhere in that pocket, and whose individual boundary values have modulus at least 3/4. Hence this auxiliary pair is explicitly not an original physical counterexample.

None of (A)-(D) resolves the original alternative of full uniqueness or an exact distinct admissible physical pair.
. Proof:
# Complete continuation005 global-structure candidate

RH_MODE=RETHLAS_ONLY. Model policy: gpt-6-astra / ultra. This is a complete proof of the exact scoped statement appearing last and separately in statement.md. It is not an incomplete proof submitted as if it solved the original problem.

All mathematical dependencies developed in this workspace are supplied in full below, before the final theorem. The four embedded blocks are verbatim source texts, with origin paths and SHA-256 identified. Their historical workflow sentences, filenames, local labels and checkpoint annotations describe their source artifacts, not an additional mathematical hypothesis or a verdict for this fresh request. In particular all referenced local CP/FE proofs are actually embedded, so the verifier need not infer their contents from reports, hashes or summaries.

The one non-elementary continuation dependency, Garofalo--Lin SUCP, is stated in full with source, hypotheses and complete local applicability check in the first block. The primary source was read in continuation004 and remains at results/relay001/main/continuation_004/sources/garofalo_lin_1986.{pdf,txt}; resolve the first block's historical ../sources reference to that path. It is the standard explicitly scoped external theorem, not a hidden axiom asserting obstacle uniqueness. The KSS2023 paper in the second block is diagnostic only. All new spherical-layer and finite-cube computations are displayed explicitly, with no floating-point premise.

All occurrences of G_A mean R^3 minus closure(A). In historical ASCII paths or equations a doubled backslash denotes the same set difference, not a different operation. F is the physical far-field fiber except in the pocket block's local notation F=C minus E, where it denotes only the union of pockets; the final statement uses P_all to disambiguate.

For part (D), use the explicit universal choice epsilon=1/1600 from the supplied source-distance estimate; the alternative positive distance-defined choice in that block is equally exact but not needed here.


# Embedded proof block: Complete prerequisite CP: exposed geometry

Origin: results/relay001/main/continuation_004/exposed_geometry_v1/blueprint.md

SHA-256: 8b82845441264173da92972b6d5f22e2ffad090b8cba0a67593cc42dbf8a88f0

# Scope, hypotheses, and dependencies

This complete proof addresses only the separate statement in statement.md. All physical hypotheses there are retained. Normals point out of the obstacle into its connected exterior. No conclusion about a distinct pair with disjoint boundaries is claimed.

The standard exterior uniqueness/Rellich theorem is used in precisely this form: two radiating Helmholtz solutions outside a common ball with identical full complex far-field coefficients coincide outside that ball. Interior unique continuation then propagates this equality through any connected common exterior component meeting that ball. Local elliptic boundary regularity for the Laplacian states that a Helmholtz solution with smooth homogeneous Dirichlet data at a C-infinity boundary is C-infinity up to each compact boundary patch. These standard local facts do not assert analytic continuation through a smooth boundary.

One non-elementary quantitative-continuation dependency is used below:

**Garofalo–Lin SUCP.** In a connected open subset Ω of R^n, n≥3, let A be real symmetric, Lipschitz continuous and uniformly elliptic: λ|ξ|²≤ξ·A(x)ξ≤λ⁻¹|ξ|² for some λ>0. If a real v∈H¹_loc(Ω) weakly solves div(A∇v)=0 and ∫B_r(x0) v²=O(r^N) for every positive integer N at an interior point x0, then v≡0 in Ω. Source: paper_id=GarofaloLin1986, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana Univ. Math. J. 35 (1986), 245–268, theorem_id=Theorem 1.2(i), DOI 10.1512/iumj.1986.35.35015; arXiv id: none. The assumptions are (1.1)–(1.3). Its proof in §3 derives SUCP by iterating the doubling estimate of Theorem 1.3; §2 proves the almost-monotonicity underlying doubling. The actual primary PDF and text are preserved in ../sources/garofalo_lin_1986.{pdf,txt}.

The paper 1909.10174 concerns nodal PLANES inside a full solution domain. Its Theorems 2.7/4.3 and their proof motivated the angle test, but they are not imported here: our fields exist on one side of curved smooth obstacle boundaries. The necessary tangent-polynomial statement is proved below.

# lemma lem:boundary_finite_order

## statement
A nonzero complex Helmholtz solution u in a connected domain with a C-infinity boundary patch, smooth up to that patch and zero there, has a nonzero finite Taylor jet at every point of the patch. Its first nonzero homogeneous Taylor polynomial in ambient Euclidean coordinates is harmonic. For a physical total field of a fixed admissible bounded obstacle, its boundary vanishing orders are bounded above by a finite integer M.

## proof
Suppose all derivatives of u at a boundary point x0 vanish. At least one real component w of u is nonzero locally, by interior unique continuation. Define v(x,s)=e^{ks}w(x). Then Δ_(x,s)v=0 in four dimensions, and v=0 on the cylindrical boundary patch Γ×R. At (x0,0) it has infinite-order vanishing, in the pointwise and hence L² senses.

Use smooth boundary normal coordinates for this cylinder. They have the form (y,t)↦γ(y)+tν(y), with t the inward coordinate of the solution domain. Their metric has zero mixed normal/tangential entries, since ν·∂_aγ=ν·∂_aν=0. On a small half-box t>0, the pulled-back equation is div(A∇v)=0 with A=√det(g) g⁻¹ smooth, symmetric, uniformly elliptic and block diagonal between the normal and tangential coordinates. Extend every nonzero block of A evenly in t, and v oddly. The reflected A is Lipschitz and uniformly elliptic. The odd extension of v belongs to H¹, and is a weak solution across t=0: for a smooth full-box test function use on the positive half-box the difference of its positive and reflected negative restrictions, which vanishes on t=0; the block-diagonal structure gives exactly the reflected weak identity. No boundary delta term is introduced. The smooth coordinate change preserves infinite-order vanishing. Garofalo–Lin Theorem 1.2(i), instantiated in dimension four, makes this reflected function zero, a contradiction. Apply the argument to the real nonzero component; vanishing of all complex jets would imply the required real vanishing.

Thus u has a first nonzero homogeneous polynomial P_m, with m≥1. Taking the degree m−2 term in (Δ+k²)u=0 gives ΔP_m=0 (for m=1 this holds automatically). Taylor identities follow by taking derivatives to the boundary from the solution side. A smooth extension across the patch may be used for Taylor's theorem; its boundary jets are fixed uniquely by the one-sided function, and no PDE is claimed for the extension.

A physical U cannot vanish on an exterior open subset, since unique continuation would make U=0 throughout its connected exterior, contradicting U=e^{ikx·d}+O(|x|⁻¹) at infinity. Its boundary is compact. At each boundary point choose a nonzero derivative of finite order; that derivative remains nonzero on a relative neighborhood by smoothness. A finite cover of the boundary by such neighborhoods gives an upper bound M for all vanishing orders. This M depends on the fixed physical obstacle and field, not on a comparison obstacle. ∎

# lemma lem:polynomial_planes

## statement
Let P≠0 be a homogeneous harmonic polynomial of degree m in R³, with complex coefficients. It cannot be divisible by the square of a real nonzero linear form. If it vanishes on two distinct planes through the origin, their acute angle is πp/q in lowest terms with 2≤q≤m.

## proof
Take the linear form as t after rotation. If t² divides P, then both its value and normal derivative on t=0 vanish. Writing P=∑t^aP_a(y), the harmonic recurrence (a+2)(a+1)P_(a+2)=−Δ_yP_a and P_0=P_1=0 force every coefficient to vanish.

If a harmonic polynomial vanishes on t=0, it is odd under reflection in that plane: the same recurrence shows all its even normal coefficients vanish. Therefore vanishing on two planes makes P invariant under the rotation by twice their dihedral angle about their intersection line. In cylindrical coordinates around that line, P has a finite angular expansion with integer frequencies |j|≤m. Oddness in the first plane removes the zero frequency, so some nonzero angular frequency j occurs. Rotation invariance forces exp(2ijα)=1. Hence α/π is rational; writing it as p/q in lowest terms gives q dividing |j|, and thus q≤m. For the acute unoriented angle 0<α≤π/2 one has q≥2. The same reasoning applies to complex polynomials, or separately to a nonzero real component. ∎

# lemma lem:flat_composition

## statement
Let h1,h2 be smooth real functions near 0∈R², both with value and gradient zero at 0. Let F be smooth near (0,0), with F(y,h1(y))=0 identically. Suppose F has a first nonzero homogeneous Taylor term P_m and that P_m is harmonic. It is impossible for 0 to be in the closure of an open set A on which h2>h1 and F(y,h2(y))=0.

## proof
Hadamard division gives F(y,t)=(t−h1(y))a(y,t), with a smooth; explicitly integrate ∂_tF along the vertical segment from h1(y) to t. Since the divisor has leading term t, the first homogeneous term of a is a nonzero Q_(m−1) with P_m=tQ_(m−1).

Set b(y)=a(y,h2(y)). On the open set A, division by h2−h1 gives b=0. Consequently every derivative of b is zero on A, and continuity along any sequence of points of A tending to 0 makes its whole Taylor jet at 0 zero. This argument needs no thickness, tangent cone, finite order, or analyticity of A or of h2−h1. As h2(y)=O(|y|²), the degree m−1 term of b is Q_(m−1)(y,0). It must vanish. Thus Q_(m−1) is divisible by t, so t² divides P_m, contradicting lem:polynomial_planes. ∎

# lemma lem:physical_tangency

## statement
In the physical equal-data setting, if q∈Γ1∩Γ2∩∂E and the tangent planes agree, then the exterior normals agree and D1,D2 have identical germs at q.

## proof
Rellich and connected-component continuation give U1=U2 on E. Set q=0 and the common tangent plane t=0. On a sufficiently small common graph box take G1={t>h1(y)}. Choose the box so both h_j are far from its top and bottom; h_j(0)=0 and ∇h_j(0)=0.

First suppose the exterior sides agree, so G2={t>h2(y)}. The part H={t>max(h1,h2)} of a smaller box is connected: every point can be moved vertically into one common high horizontal slice, where the points can be joined. Because 0∈∂E, this local common exterior meets E and hence all of H belongs to E. If {h2>h1} accumulates at 0, U1 is smooth and Helmholtz in a neighborhood of the corresponding points (y,h2(y)), and continuity from H and U2=0 on Γ2 imply U1(y,h2(y))=0. Extend U1 smoothly across Γ1 solely for division and Taylor evaluation. It is zero on Γ1, and its finite nonzero leading polynomial is harmonic by lem:boundary_finite_order. Lemma lem:flat_composition gives a contradiction. If instead {h1>h2} accumulates at 0, interchange the indices and get the same contradiction. Unless h1=h2 near 0, at least one of those two strict inequalities must accumulate at 0. Thus their germs agree, including the inner sides.

Now suppose the exterior sides oppose, so G2={t<h2(y)}. The local common exterior is a union of vertical intervals h1(y)<t<h2(y). Let A be the set of base points y for which such an interval belongs to E. This A is open: if one interior point of an interval is in the open component E, nearby base intervals meet E, and each interval is connected within G1∩G2. Since 0∈∂E, there are common-exterior points tending to 0; hence 0∈closure(A). For y∈A, h2>h1 and the upper endpoint lies in G1 and on Γ2. Its U1 value is zero by U1=U2 in that interval and the Dirichlet condition for U2. Lemma lem:flat_composition again contradicts the finite harmonic jet of U1. The opposing-side case is impossible. ∎

# lemma lem:component_propagation

## statement
The exposed same-germ coincidence set is a union of entire connected boundary components of each obstacle.

## proof
Let C consist of points of Γ1∩Γ2∩∂E where the obstacles have identical germs. It is relatively open in Γ1: near such a point the common exterior is a connected smooth half-neighborhood meeting E, and therefore belongs to E; the coincident boundary patch is all exposed. It is relatively closed in Γ1: if q_n∈C tends to q∈Γ1, compactness/closedness of Γ2 and ∂E give q∈Γ2∩∂E. The normals at q_n agree, so their continuous limits agree at q. Lemma lem:physical_tangency yields equal germs at q, placing q in C. An open and closed subset of Γ1 is a union of connected components. Interchanging indices proves the same for Γ2. A connected component of one boundary thus identified is also a connected component of the other: it is connected and, within the other component it meets, both relatively open and closed. ∎

# lemma lem:transverse_angles

## statement
At any exposed transverse intersection point the two fields have the same finite leading harmonic polynomial, and the conclusions in part 3 of the target scoped statement hold.

## proof
At q∈Γ1∩Γ2∩∂E, take any sequence x_n∈E tending to q. All ambient derivatives of U1 and U2 are equal at x_n because the functions coincide on the open set E. Smoothness up to their own boundaries implies that all boundary jets coincide at q. Lemma lem:boundary_finite_order supplies a common first nonzero homogeneous harmonic polynomial P_m and gives m≤M(D1,k,d).

Each boundary is a smooth zero surface for its own field. Restricting its Taylor expansion to a parametrization y↦q+Ly+O(|y|²) shows P_m(Ly)=0, where range(L) is that tangent plane. The two planes are distinct, so lem:polynomial_planes gives α=πp/qden with qden≤m≤M. To avoid notational confusion, qden is the denominator, not the boundary point. There are only finitely many reduced fractions p/qden in (0,1/2] with qden≤M. The acute angle between tangent planes is continuous along the exposed transverse set. Its image on any connected subset is connected and lies in that finite set, hence is a singleton. ∎

# lemma lem:closed_crossing_curves

## statement
For a fixed pair, the exposed transverse intersection locus T is a finite disjoint union of smooth embedded closed curves.

## proof
At a transverse point the two smooth surfaces intersect in a smooth curve. The simultaneous exterior side in a sufficiently small neighborhood is a connected wedge: use the two smooth signed defining functions, whose differentials are independent, as the first two coordinates. If this wedge meets E, the whole wedge belongs to E. Consequently exposure persists along the local intersection curve, and T is a smooth one-dimensional manifold without boundary. It is closed: if q_n∈T tends to q, then q∈Γ1∩Γ2∩∂E. If the tangents at q agree, lem:physical_tangency gives identical germs near q, contradicting transverse intersections q_n nearby. Otherwise q is itself in T. Thus T is a compact smooth one-dimensional manifold. A compact manifold has finitely many connected components, by taking a finite subcover of connected coordinate neighborhoods; every connected compact one-dimensional manifold without boundary is a circle. The embeddedness follows from its construction as a transverse surface intersection. The angle is constant on each component by lem:transverse_angles. ∎

# theorem thm:exposed_geometry

## statement
Fix k>0 and d in S². Let D1,D2 be bounded one-sided C-infinity open obstacles in R³, with connected individual exteriors Gj=R³\closure(Dj). Their components and boundary components need not be connected. Let Uj=exp(ikx·d)+uj^s be their physical sound-soft total fields, with outgoing scattered fields. Suppose their full complex far fields at this same k,d are equal. Let E be the unbounded component of G1∩G2, and Γj=∂Dj. A common boundary point is exposed if it belongs to Γ1∩Γ2∩∂E.

Then (1) every exposed contact with coincident tangent planes has equal exterior normals and identical obstacle germs; (2) every exposed open patch of same-side coincidence extends to an entire common connected boundary component exposed throughout; (3) for each fixed D1 all exposed transverse angles of all equal-data D2 belong to the finite set {πp/q: gcd(p,q)=1, 0<p/q≤1/2, 2≤q≤M(D1,k,d)}, their denominators do not exceed the common boundary vanishing order, and the angle is constant on each connected exposed transverse set; (4) if both boundaries are connected and there is an exposed tangential contact, then D1=D2; and (5) the exposed transverse locus is a finite union of smooth embedded closed curves, with no endpoints or accumulation at a tangential or hidden common-boundary point.

## proof
Parts 1–3 are exactly lem:physical_tangency, lem:component_propagation and lem:transverse_angles. For part 4, part 1 gives a common exposed patch, and part 2 plus connectedness gives Γ1=Γ2. A compact smooth connected embedded boundary separates R³ into a bounded inner region and an unbounded outer region; equivalently, the membership indicator of a regular open set is constant on each component of the complement of its boundary and changes sides locally across the boundary. Since the obstacles are bounded, have this same connected boundary, and their local inner sides agree, the bounded side is the same obstacle. Thus D1=D2. Part 5 is lem:closed_crossing_curves. ∎

# Scope limitations and first open implication

There is no remaining unproved line in the scoped argument other than the explicitly stated standard dependencies, whose hypotheses have been checked. Fresh verification has not yet been run on this version. The first open implication toward the original goal is that the full physical constraints exclude a distinct pair after the above classification: no exposed tangencies except whole shared components, and all exposed crossings at fixed allowed rational angles. A pair with disjoint or strictly nested boundaries is not covered by a crossing or tangency hypothesis.

# Reproducibility

Read the separate statement, this entire proof, and the stored primary source around Theorem 1.2(i), Theorems 1.3/2.1/2.2 and their proofs in §§2–3. Check the geometric arguments using actual one-sided fields; the smooth extensions are never asserted to solve the PDE. The exact native verifier request and raw response will be stored alongside this version. No floating-point calculation or formalization is a premise.


# Embedded proof block: Complete prerequisite FE: finite envelopes

Origin: results/relay001/main/continuation_005/finite_envelopes_v1/blueprint.md

SHA-256: 36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588

# A global finite-envelope reduction for the original physical class

RH_MODE=RETHLAS_ONLY. Problem_id=relay001/main. Continuation=005.
This is a complete candidate proof of the scoped theorem stated last, not a proof of the original uniqueness/counterexample alternative. All geometric and physical hypotheses used below are explicit. In particular, no equality on bounded components of a common exterior is assumed.

## Definitions and dependency boundary

An admissible obstacle A is a bounded open subset of R^3 with compact one-sided C-infinity boundary and connected exterior G_A=R^3\overline A. One-sided means that each boundary point has a smooth chart in which A is precisely one of the two open sides of a smooth graph. Such a set is regular open: A=int(overline A). Its exterior is also regular open. Components of A and of its boundary need not be connected to each other.

The physical field for the fixed k>0,d in S^2 is U_A=p+u_A^s, p(x)=exp(ik x dot d), with zero Dirichlet condition on all of partial A and outgoing u_A^s. It is smooth up to each boundary chart, real analytic in G_A, and its scattered part has the far-field expansion

u_A^s(r omega)=exp(ikr) F_A(omega)/r+O(r^(-2)), uniformly in omega.

Only these standard elementary properties of the smooth exterior Dirichlet problem, and its existence, are used as physical background. Below we recall the elementary separation-of-variables proof of the far-field uniqueness implication; we prove the real-nodal-domain and spectral estimates needed for the new argument. No finite dimensionality of the span of the physical fields, finite angular expansion, eigenvalue simplicity, geometric compactness, or symmetry is assumed.

The relevant primary source read in full during this continuation is Kow--Salo--Shahgholian, *On positivity sets for Helmholtz solutions*, paper_id=KSS2023, arXiv:2301.04965v2. Its Theorem 1.2 concerns a bounded Lipschitz domain with connected complement and volume at most that of the ball of radius j_{(n-2)/2,1}/k; for every compact E in that domain it constructs an entire Herglotz solution positive on E. Herglotz there means an integral of exp(ik x dot omega) against a smooth sphere density, not this problem's fixed single plane wave. Its proof uses a first-eigenvalue comparison and then Runge approximation, both read. That result is diagnostic only and is NOT imported into the proof. Here the physical field is kept fixed, and an explicit cube sine expansion supplies the finite dimension estimate directly. Thus no paper theorem or approximation changes the incident wave or supplies an unverified premise. The present proof does not depend on the continuation004 geometry theorem.

# Lemma 1: exterior matching and a common containing ball

## Statement

Let F be the family of admissible obstacles with the same full far field as a fixed D_0. For D,H in F, the fields U_D and U_H agree on E(D,H), the unbounded component of G_D intersect G_H. There is R>0 such that overline H is contained in B_R for every H in F. All their total fields agree outside B_R.

## Proof

The difference of the scattered fields is outgoing and solves Helmholtz outside a ball containing the two obstacles. It has zero far field. To recall why this forces it to vanish there, project the field on each spherical harmonic Y_lm on spheres of radius r. The coefficient satisfies

a_lm''+(2/r)a_lm'+(k^2-l(l+1)/r^2)a_lm=0.

The outgoing condition removes the incoming radial solution, so a_lm=c_lm h_l^(1)(kr). Its leading outgoing coefficient is c_lm(-i)^(l+1)/k, since h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^(-2)). Projecting the zero far field gives c_lm=0 for every l,m. Completeness of spherical harmonics gives a zero field on every sufficiently large sphere and hence outside the ball. Real analyticity and connectedness propagate equality through E(D,H). This proves precisely unbounded-component equality and no more.

For D_0 choose a>0 so that overline D_0 is contained in B_a and |u_{D_0}^s(x)|<1/2 for |x|>=a. Increase a if necessary. Thus |U_{D_0}|>1/2 there. For any H in F, suppose rho=max{|x|:x in overline H} is at least a. This maximum exists, and any maximizer q is a boundary point of H. For every t>1, tq is outside overline H and outside overline D_0; the outward ray joins infinity in the common exterior. Hence tq belongs to E(D_0,H), where the fields agree. As t decreases to 1, the smooth exterior trace of U_H is zero at q, whereas U_{D_0} is continuous and nonzero at q. This is a contradiction. Therefore overline H is contained in B_a for every H. Set R>a, leaving a uniform strict margin. The region outside B_R is connected and belongs to every E(D,H), so all total fields agree there. Empty obstacles, if allowed by the interpretation of the input, cause no difficulty: they are already contained in B_a and have connected exterior. QED.

# Lemma 2: a fixed-cube bound for localized nodal domains

## Statement

Let D be any admissible obstacle with overline D contained in B_R, and let v be a nonzero real solution of (Delta+k^2)v=0 in G_D, smooth up to its boundary with v=0 there. Fix L>R and Q=(-L,L)^3. Let O be any connected component of {x in G_D:v(x) != 0} which is contained in B_R. Define w_O=v on O and zero elsewhere in Q. Then w_O is a nonzero element of H_0^1(Q),

integral_Q |grad w_O|^2 = k^2 integral_Q |w_O|^2,

and different O give functions with disjoint supports up to their common zero sets, orthogonal both in L^2 and in the gradient inner product. There are at most M such components O, where

M=#{n in N_+^3: pi^2 |n|^2/(4L^2)<=k^2}.

No regularity of partial O is required.

## Proof

The function v has one strict sign on O. Reverse the sign for this paragraph if necessary. Extend v by zero into D locally near overline{B_R}. The extension V is continuous and locally Lipschitz: on the exterior side it is smooth up to the compact smooth boundary, its trace is zero, and in a boundary chart its value is a smooth defining function times a smooth function on the exterior side. Zero extension of the defining function's positive part is Lipschitz. A finite collection of charts and a compact interior cover give a uniform local Lipschitz bound on any slightly larger compact set. Also, V is zero on partial O. Indeed, a point of partial O in G_D has v=0, since a nonzero value would have a ball in the same component; points on partial D have zero trace. The closure of O is compact in Q because O is contained in B_R.

For epsilon>0 put w_epsilon=(v-epsilon)_+ on O and zero elsewhere. Its support is a compact subset of O: any limit point on partial O would have value zero, whereas values on this support have v>=epsilon. It is a Lipschitz function. One direct justification across partial O is that near any fixed boundary point continuity gives v<epsilon, so w_epsilon is locally identically zero; inside O it is a Lipschitz composition. It can therefore be approximated in H^1 by smooth compactly supported functions in O, by convolution on a neighborhood of its compact support. Thus w_epsilon belongs to H_0^1(O), and its zero extension belongs to H_0^1(Q). Its weak gradient is 1_{O intersect {v>epsilon}} grad v. Dominated convergence on the bounded set O, using bounded grad v, shows that these gradients converge in L^2 to 1_O grad v and w_epsilon converges in L^2 to w_O. Consequently w_O belongs to H_0^1(Q), with grad w_O=1_O grad v. The same construction also gives w_O in H_0^1(O).

Testing the Helmholtz weak equation in O against w_epsilon is legitimate by the compactly supported approximation just described. It gives

integral_{O intersect {v>epsilon}} |grad v|^2 = k^2 integral_O v(v-epsilon)_+.

Dominated convergence gives the asserted energy identity. The negative-sign case gives the same identity after replacing v by -v. Distinct open nodal domains are disjoint, and the gradient formulas give both kinds of orthogonality.

For completeness the dimension bound is elementary. The functions

phi_n(x)=L^(-3/2) product_{j=1}^3 sin(n_j pi(x_j+L)/(2L)), n in N_+^3,

form an orthonormal basis of L^2(Q). For f in H_0^1(Q), writing c_n=(f,phi_n), the sine-series identities are

||f||_2^2=sum_n |c_n|^2,
||grad f||_2^2=sum_n lambda_n |c_n|^2,
lambda_n=pi^2|n|^2/(4L^2).

These identities follow first for compactly supported smooth f by odd extension in each coordinate and Fourier-series Parseval, and then for all H_0^1(Q) by its defining H^1 density. In particular, any nonzero f orthogonal to all the finitely many phi_n with lambda_n<=k^2 has energy strictly greater than k^2||f||_2^2. If there were M+1 different O, their nonzero w_O would be independent, and their span would have energy exactly k^2 times squared L^2 norm for EVERY linear combination, by the two orthogonalities. Dimension counting gives a nonzero combination orthogonal to those M low modes, a contradiction. This also excludes an infinite collection, since it would contain M+1 members. QED.

# Lemma 3: nodal-domain encoding of the entire common exterior

## Statement

Fix D in F and put v=Re U_D. List all connected components O_1,...,O_N of {v!=0} in G_D that are contained in B_R. Then N<=M. For every H in F, let E=E(D,H). Every nodal domain of v is either wholly contained in E or disjoint from E. Every one disjoint from E is among O_1,...,O_N. If I(H) is the set of these excluded indices, E is uniquely determined by I(H). Explicitly, let A_I be the union of ALL nodal domains of v other than the O_j with j in I. Then

E = int_{G_D}( closure_{G_D} A_{I(H)} ).

The statement includes all bounded common-exterior pockets; none are identified with E by continuation.

## Proof

The real function v is not identically zero. For example, along an unbounded sequence x=r d with kr an integer multiple of 2pi, Re U_D(x)=1+O(1/r). It is real analytic on connected G_D, so its zero set has empty interior: zero on an open ball would, by its convergent analytic expansions and connected continuation, force v=0 everywhere. Lemma 2 gives N<=M.

Consider q in partial E intersect G_D. Since E is a component of the open set G_D intersect G_H, any boundary point lying in G_D must lie on partial H. To check this without assuming anything about pockets, a point in G_H would have a sufficiently small connected ball contained in G_D intersect G_H; if the ball meets E it lies in the same component, making q interior to E. A point in H could not be a limit of E. Thus q is on partial H. Since U_D=U_H on E, continuity of U_D through q in G_D and the zero exterior trace of U_H give U_D(q)=0. Hence v=0 on partial E intersect G_D.

If a nodal domain O met both E and its complement, a path inside O between the two points would meet partial E intersect G_D. Such a path exists because an open connected subset of Euclidean space is path connected. This contradicts v!=0 on O. Thus O is wholly in E or disjoint from E. The whole region {|x|>=R} lies in E, so a disjoint O is contained in B_R and occurs in the finite list.

It remains important to justify that zero sets or hidden pockets cannot permit several different E with the same nodal selection. We show that E is regular open RELATIVE to G_D. Suppose q belongs to the relative boundary of E. The preceding argument puts q on partial H. Take a ball about q with closure in G_D and small enough for a one-sided boundary chart of H. The portion of G_H in that chart is a connected half-neighborhood. It meets E and hence lies in E. The portion of H is nonempty open in every neighborhood of q and is disjoint from the closure of E. Thus q cannot belong to int_{G_D}(closure_{G_D} E). Points of G_D outside closure E cannot belong to that interior either. As E itself is open, this proves

E=int_{G_D}(closure_{G_D} E).

In the regular-open step it suffices to choose a graph box instead of a Euclidean ball if desired; the exterior half of such a box is connected. All claims are local in G_D, so intersection points on partial D are not being passed through.

By the nodal-domain dichotomy, A_{I(H)}=E intersect {v!=0}. The zero set of v has empty interior, so this set is dense in E. Therefore its relative closure equals the relative closure of E. The reconstruction formula follows from relative regular-openness. This proves injectivity of H's common-exterior geometry into a subset of the finite power set, without proving injectivity of H itself. QED.

# Lemma 4: filled finite unions and the finite generating property

## Statement

For any finite list of members A_0,...,A_s of F, let O be the unbounded component of the intersection of their exteriors, and let K=R^3\overline O. Then O is regular open, K is bounded regular open, G_K=O, and every A_j is contained in K. The fields U_{A_j} agree on O, and their common restriction vanishes continuously on partial O=partial K. There is a finite such list, with A_0=D_0 and s<=2^M, for which K contains every member of F.

## Proof

Write C=union_j overline A_j. Then the common exterior is R^3\C and contains the outside of B_R. It has exactly one unbounded component O. Any boundary point q of O must belong to C; otherwise a small connected ball in R^3\C meeting O would put q inside O. It cannot belong to the interior of any A_j because that interior is disjoint from O. Therefore q belongs to partial A_j for at least one j. Every neighborhood of q contains an open piece of A_j, disjoint from closure O. This proves that no boundary point of O is in int(overline O), hence O is regular open.

For any regular open set O, its regular complement K=R^3\overline O is regular open and satisfies R^3\overline K=int(overline O)=O. This follows directly by taking complements in closure/int identities. It also gives partial K=partial O. In this case K is bounded because O contains the outside of B_R. Every open A_j is disjoint from O, and consequently is contained in int(R^3\O)=K.

The set O is contained in E(A_i,A_j) for each pair, since it is connected, unbounded, and contained in both exteriors. Thus all physical fields agree on O by Lemma 1. At q in partial O choose A_j with q in partial A_j. On O the common field is U_{A_j}, which approaches zero as x tends to q within O. This also establishes continuity at every boundary point for the zero boundary extension: for a sequence of points approaching q it is enough to use this one fixed field U_{A_j}, smooth up to q on its exterior. All the fields retain their coefficient-one p and outgoing scattered term upon restriction to O. No boundary smoothness or solvability theorem for K is invoked.

For the final assertion apply Lemma 3 with the reference D_0. There are at most 2^M different E(D_0,H). Choose one representative D_j in F for each value attained, and include D_0 as A_0. Form O=E_* and K as above using this finite list. For any H in F, one representative has E(D_0,H)=E(D_0,D_j). Since E_* is connected, unbounded, and contained in G_{D_0} intersect G_{D_j}, it is contained in E(D_0,D_j), and so is disjoint from H. As H is open this implies H subset int(R^3\E_*)=K. This is a finite generating outer envelope for the entire original family, regardless of crossings or bounded pockets. QED.

# Theorem: finite common exteriors and a finite generating outer envelope

## Statement

Fix k>0 and d in S^2. An admissible obstacle is a bounded open subset D of R^3 with compact one-sided C-infinity boundary and connected exterior G_D=R^3\overline D; neither D nor its boundary must be connected. Its total field is U_D(x)=exp(ik x dot d)+u_D^s(x), solves (Delta+k^2)U_D=0 in G_D, vanishes on the entire boundary, and has outgoing scattered field. Use the same far-field normalization for all obstacles. Fix one such D_0 and let F be the family of all admissible obstacles with the same full complex far field as D_0 for this fixed coefficient-one incident plane wave.

There exist R>0 and L>R, depending on D_0 and its physical field, such that every H in F has closure contained in B_R. Put

M = #{(n_1,n_2,n_3) in {1,2,...}^3 : pi^2(n_1^2+n_2^2+n_3^2)/(4L^2) <= k^2}.

Then the following conclusions hold without any further restrictions on the obstacles.

(A) For every fixed D in F, there are at most 2^M different unbounded connected components E(D,H) of G_D intersect G_H as H runs through F. Equivalently, there are at most 2^M different filled unions R^3\overline{E(D,H)}. This includes crossing pairs and pairs having bounded common-exterior components.

(B) For every fixed D in F, at most 2^M members H of F contain D. Every subfamily of F totally ordered by inclusion has at most M+1 members.

(C) There are finitely many D_0,D_1,...,D_s in F, with s<=2^M, whose filled union K contains every member of F. More precisely, if E_* is the unbounded component of the intersection of their exteriors and K=R^3\overline E_*, then H subset K for every H in F. The set K is bounded and regular open, its exterior is E_*, and the common physical field on E_* has the same coefficient-one incident wave and outgoing far field and vanishes continuously on the entire boundary of K. No assertion that K has smooth or Lipschitz boundary is made, so K is not asserted to be an original admissible obstacle.

These statements do not assert finiteness or uniqueness of the unrestricted family F and do not construct a distinct physical same-data pair.

## Proof

Choose the common R from Lemma 1 and any fixed L>R. The same cube and same M work for every reference D in F. Lemma 3 proves (A). The filled-union formulation is equivalent because E is regular open globally by the finite-union argument in Lemma 4, so E is recovered as the exterior of its filled union.

If D subset H, then G_H subset G_D and G_H is connected. Thus E(D,H)=G_H. The exterior of a one-sided smooth open obstacle determines it exactly by H=R^3\overline{G_H}. Therefore the bound in (A) gives the first assertion in (B).

For the chain bound, take any finite strictly increasing chain H_0 subsetneq H_1 subsetneq ... subsetneq H_t in F. Use H_0 as the reference in Lemma 3 and keep the same cube. There are N<=M localized real nodal domains. As the H_j increase, their exteriors strictly decrease, and their excluded index sets I(H_j) increase. Strictness of the exteriors follows from regular openness: distinct nested one-sided smooth obstacles have distinct exteriors. By the reconstruction formula strictness of the exterior inclusion forces strictness of the finite index-set inclusion. Hence there can be at most N strict steps, giving t+1<=N+1<=M+1. This bounds any totally ordered subfamily, finite or infinite, because any M+2 distinct members of a total order could be sorted into such a finite chain. No smallest member of an infinite subfamily is assumed.

Finally Lemma 4 proves all of (C). QED.

## Scope limitations and first open implication

This is a global implication for all competitors in the unchanged original class. It improves an unrestricted countability description to a finite list of exposed filled unions relative to any chosen competitor, and gives one finite generated outer envelope and a uniform inclusion-chain bound. It does not identify different smooth obstacles that realize the same envelope. In particular, E(D,H)=G_D for all same-data H contained in D, so this datum cannot distinguish such H. In crossing cases hidden geometry can also remain behind the fixed exposed boundary. The first open implication for the original goal is: rule out, or exactly realize with the prescribed physical field, distinct admissible fillings behind the finitely many possible exposed envelopes. Finiteness of the envelope list does not imply it has only one member, nor that one member has only one admissible filling.

## Reproducibility

The proof is symbolic and contains no numerical premise. Check Lemma 2 by the displayed compact truncations and the explicit cube sine basis; check the reconstruction formula in Lemma 3 using relative, not ambient, closure and interior. Recompute M for any supplied k,L by counting positive integer triples with the displayed eigenvalue bound; an M value is not needed for the abstract theorem. The complete statement and this complete proof are preserved as the exact fresh native verification input alongside the raw service response. Any verified copy is scoped to this directory and is not the original global blueprint_verified.md.


# Embedded proof block: New finite boundary-component strata

Origin: results/relay001/main/continuation_005/crossing_helper/FINITE_COMPONENT_STRATA_DERIVATION.md

SHA-256: 6c2312214d4c02407f61722ea5877c3d71f16d82402b5dad5a4c16462cc2273e

# Finiteness at bounded boundary-component count

RH_MODE = RETHLAS_ONLY. Model: gpt-6-astra / ultra.
Role: bounded helper deriving and independently checking the root's new
combinatorial consequence. No verifier was called and no parent file was edited.

# Hypotheses and exact dependency boundary

Fix the original k>0 and d∈S² and coefficient-one incident wave exp(ikx·d).
Fix an admissible reference obstacle D0, and let F be the family of all
admissible obstacles with its full complex physical far field at this same
k,d. Every member is bounded, one-sided C-infinity, sound-soft on its entire
boundary, with connected exterior and outgoing scattered field. Neither the
obstacle nor its boundary is assumed connected.

For D,H∈F, write G_D=R³\\closure(D), and E(D,H) for the unbounded component
of G_D∩G_H. The following two complete local proof artifacts are dependencies:

**Dependency FE.** The reviewed complete candidate
results/relay001/main/continuation_005/finite_envelopes_v1/blueprint.md,
SHA-256 36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588,
proves that there are finite integers

    N=2^M,  h=M+1,

uniform over the reference choice D∈F, such that:

- at most N distinct sets E(D,H) occur as H varies over F;
- every strictly ordered inclusion chain in F has at most h members.

Here M is the finite cube eigenvalue count stated in that artifact. Only those
two consequences, not its finite generating envelope, are needed below.
The companion statement hash is
957a2d0c7a61a029bf7c0cf8542e92ae5403085e2524f64ed67495192559b624.

**Dependency CP.** The complete staged proof at
data/relay001/main.refs/continuation005/global_reduction_full_proof.md,
lem:component_propagation together with lem:physical_tangency, proves:
if two members of F share an exposed open same-side boundary germ, then the
connected boundary component through that germ is an entire common connected
boundary component of both. Exposure means closure incidence with their
unbounded common exterior. The source contains the finite-order/SUCP proof
and exact imported theorem assumptions; no further CP hypothesis is added here.

Dependency FE was independently reconstructed in FINITE_ENVELOPES_REVIEW.md.
That bounded review is not a native proof-verifier response. This derivation
must be combined with the complete dependencies for any fresh service
verification. No external paper theorem from a new search is used.

For m≥0 let F_m be the members of F having at most m connected components
of their entire boundary.

# lemma lem:boundary_determines_connected_exterior_obstacle

## statement

Two bounded one-sided regular-open obstacles with connected exteriors and the
same complete boundary are equal.

## proof

Let Σ be their common boundary. A connected exterior G is contained in the
complement R³\\Σ and contains the outside of a sufficiently large ball.
Therefore it lies in the unbounded connected component X of R³\\Σ.

Conversely, G is relatively open and relatively closed in X: openness is
immediate; every boundary point of G is in Σ and hence outside X, proving
relative closedness. The nonempty subset G of connected X therefore equals X.
Thus both exteriors agree. For a bounded one-sided smooth obstacle A,
regular openness and the absence of a boundary slit give
A=R³\\closure(G_A). Hence the obstacles agree. ∎

## observation

If a subfamily of F_m has m prescribed distinct entire common boundary
components, its members all have exactly the same full boundary, namely the
union of those m components. It therefore has at most one member. For m=0,
the only possible bounded open set with no boundary is the empty set, if
the original convention allows it; there is still at most one member.

# lemma lem:one_envelope_adds_a_new_common_component

## statement

Let A⊂F_m be a nonempty subfamily for which j distinct connected boundary
components Γ1,...,Γj are common to every member, where 0≤j<m.
Choose D∈A and let B⊂A be a nonempty cell on which E(D,H) has one fixed
value E≠G_D.

Then there is a connected boundary component Γ_{j+1}, distinct from all the
previous Γ_i, that is an entire common component of every member of B.

## proof

The set G_D is connected and E is a nonempty proper open subset of it.
Thus the relative boundary ∂_{G_D}E is nonempty: otherwise E would be a
nonempty proper relatively open-and-closed subset of G_D. Choose q in that
relative boundary. In particular q∈G_D.

For each H∈B, we have q∈∂H. Indeed, if q∈G_H, a small connected ball in
G_D∩G_H meeting E would put q inside E. If q∈H, its open neighborhood in H
would prevent q from being a limit of E. These are the only alternatives
to q∈∂H.

Take a one-sided boundary coordinate box for H at q, contained in G_D.
Its G_H half-neighborhood is connected and meets E; hence it belongs wholly
to E. Since E⊂G_H, within that box E is exactly that exterior half.
Consequently ∂H has the same germ as ∂E there, with its exterior side fixed
by E. Different H may require different boxes; intersecting two sufficiently
small boxes still gives equality of their boundary germs at q.

Fix H*∈B. For any H∈B, the common set E is connected, unbounded, and contained
in G_H∩G_H*. It therefore lies in E(H,H*). Since points of E approach q,
and q lies on both obstacle boundaries, q is exposed for this pair. Their
germs and exterior sides agree at q, so Dependency CP makes the entire
component Γ_{j+1} of ∂H* through q a common component of ∂H. This holds for
every H∈B.

Finally all previous Γ_i lie in ∂D, whereas q∈G_D. Since q belongs to
Γ_{j+1}, the new component cannot equal any Γ_i. ∎

## critical scope check

The point q is selected in the reference exterior G_D, not on ∂D and not on a
hidden pocket boundary. Exposure for H,H* is proved using E⊂E(H,H*).
The argument does not assume equality in bounded components of any common
exterior. Whole-component propagation is essential: equality of local germs
alone would not justify counting complete components.

# lemma lem:the_trivial_cell_is_a_strict_containment_cell

## statement

If E(D,H)=G_D, then H⊂D. If H≠D, the inclusion is strict.

## proof

The equality implies G_D⊂G_H. Taking complements gives
closure(H)⊂closure(D). Because H is open and D is regular open,

    H⊂int(closure(D))=D.

When H≠D, this is strict. ∎

# lemma lem:finite_stratum_induction

## statement

Let N and h be the uniform constants in Dependency FE. For a fixed m define

    b_m=1,
    b_j=h [1+(N−1)b_{j+1}],   j=m−1,...,0.

Every subfamily A⊂F_m sharing j prescribed distinct entire boundary
components has at most b_j members. In particular |F_m|≤b_0<∞.

## proof

Proceed by descending induction on j. The case j=m follows from
lem:boundary_determines_connected_exterior_obstacle and its observation.

Assume the assertion for j+1, and let A share j components. If A is empty
there is nothing to prove. Choose a reference D_0∈A, delete it, and partition
A\\{D_0} by the finitely many values E(D_0,H).

The value G_D0 occurs in the full reference family because
E(D_0,D_0)=G_D0. Therefore at most N−1 of the partition cells have
E(D_0,H)≠G_D0. By lem:one_envelope_adds_a_new_common_component each such
cell shares j+1 entire components, and the induction hypothesis bounds its
size by b_{j+1}. These cells together, plus the deleted reference, account
for at most

    1+(N−1)b_{j+1}

members.

The only unaccounted cell consists of H with E(D_0,H)=G_D0.
By lem:the_trivial_cell_is_a_strict_containment_cell and deletion of D_0,
all of its members are strict subsets of D_0. If this cell is empty the
count is complete. Otherwise choose a new reference D_1 from it, delete that
reference, and repeat the same partition/counting procedure within the
remaining cell. All previously common Γ_i are still common, and the uniform
constants N,h remain applicable.

Each continuation in this unique residual cell yields another reference
strictly contained in its predecessor:

    D_0 ⊋ D_1 ⊋ ... .

There can be at most h reference members in this chain. If after h references
the residual cell were nonempty, selecting any member would give h+1 distinct
strictly ordered members, contradicting Dependency FE. Hence the residual
process terminates in at most h stages.

Each stage accounts for at most 1+(N−1)b_{j+1} members. Its counted cells are
removed before proceeding, so none is counted twice and no original member
is omitted when the final residual cell is empty. Thus

    |A|≤h [1+(N−1)b_{j+1}]=b_j.

This proves the induction and the finiteness claim, without any assumption
that A was finite at the start. ∎

# Qualitative reconstruction of the root's infinite-subfamily argument

The same proof can be phrased by contradiction. Starting from an infinite
subfamily sharing j components, at least one reference-envelope cell is
infinite. A nontrivial envelope adds a new entire common component. An infinite
trivial-envelope cell, after deleting the reference, supplies only strict
subsets and thus another smaller reference. Bounded chain height prevents
indefinitely choosing the latter option. Therefore an infinite subfamily
with j common components produces an infinite one with j+1.

After m increases, an infinite subfamily would share all m possible boundary
components, contradicting uniqueness from its entire boundary. The quantitative
proof above keeps the same logic and avoids relying only on infinite pigeonhole.

# Counterexample tests and first unsupported line

The potentially fragile steps were tested as follows.

1. Could the common germ in a nontrivial cell be a previously counted
   component? No: the chosen point is in G_D, while every previously counted
   component is in ∂D.

2. Could q fail to be exposed for the two members to which CP is applied?
   No: the fixed connected unbounded E lies in their common unbounded
   exterior and approaches q.

3. Could infinitely many trivial-envelope choices evade the chain bound
   by changing reference fields? No: the geometric references themselves
   form a strict descending inclusion chain in the original family; h is
   uniform over all such chains.

4. Could all members share the full boundary but choose different obstacle
   sides? No: boundedness and connected exterior fix the unbounded component
   of the boundary complement, and regular openness fixes the obstacle.

No counterexample or unsupported line was found in this derived implication.
Its mathematical premises are the explicitly listed FE and CP dependencies.
This is not a claim that a bounded helper review supplies final certification.

The first open arrow for the original inverse problem remains: exclude or
construct two distinct members of F. Even F_1 may contain more than one member
under the present estimates. The component-stratum theorem also supplies no
uniform bound on boundary-component counts across the unrestricted F.

# Reproducibility

Combine the complete FE proof with the complete staged CP proof, and then
check the four lemmas above in order. The recurrence uses only finite integer
arithmetic; no numerical evaluation of M is needed. For example, when m=1,

    |F_1|≤hN=(M+1)2^M.

A fresh native theorem search returned definable/o-minimal decomposition and
uniform Poincare results, none applicable to this physical same-data argument.
No theorem from those results is imported. No calculation program, service
verification, Git action or parent-file mutation was performed.

# theorem thm:finite_boundary_component_strata

## statement

In the unchanged original fixed-k, fixed-d, coefficient-one plane-wave
sound-soft inverse-obstacle setting, let F be the family of all admissible
smooth bounded obstacles with the same full complex far field as one fixed
admissible obstacle. For every finite integer m≥0, the subfamily F_m of
members with at most m connected boundary components is finite.

More precisely, let N=2^M and h=M+1 be the uniform reference-envelope and
inclusion-chain constants of Dependency FE. Define b_m=1 and
b_j=h[1+(N−1)b_{j+1}] for j=m−1,...,0. Then |F_m|≤b_0.

Consequently any infinite unrestricted family F must have unbounded
boundary-component counts. This does not assert finiteness of F, uniqueness
of its member, or construction of a distinct physical same-data pair.

## proof

Dependencies FE and CP apply to all members with the original hypotheses.
Lemmas lem:one_envelope_adds_a_new_common_component and
lem:the_trivial_cell_is_a_strict_containment_cell establish the two possible
reference-envelope cell types. Lemma lem:finite_stratum_induction then gives
the cardinal bound with j=0, for which the prescribed shared-component list
is empty. If the full family had bounded component counts, it would be contained
in one finite F_m; hence an infinite full family must have unbounded counts. ∎

Terminal verdict: CHECKPOINT



# Embedded proof block: New global pocket separation and exact countertest

Origin: results/relay001/main/continuation_005/crossing_helper/GLOBAL_POCKET_TEST.md

SHA-256: e91b806cd581f34cc42f83d80b5683900c499dfbb1e34d79e9ed7ba875945824

# Global common-exterior pockets: separation and an exact continuation countertest

RH_MODE = RETHLAS_ONLY. History-aware bounded helper, gpt-6-astra / ultra.
Source visibility: the root packet, AGENTS.md, data/relay001/original.md,
data/relay001/continuation_005.md, the staged complete
data/relay001/main.refs/continuation005/global_reduction_full_proof.md,
the explicitly allowed continuation004 flat-sector test, and authorized native
memory. No additional agent, verifier, Git action, installation or runtime
change was used.

This is a scoped mathematical result and an auxiliary countertest. It is not
a solution of the original fixed-incidence inverse obstacle problem.

# Hypotheses and dependency boundary

For the physical assertions, retain every original hypothesis. Fix the original
k>0 and d in S². Let D1,D2 be bounded one-sided C-infinity open obstacles with
connected individual exteriors Gj=R³\\closure(Dj). Let
Uj=exp(ik x·d)+uj^s be their physical sound-soft fields, with outgoing scattered
fields and equal full complex far fields. Write Γj=∂Dj,
C=G1∩G2, E for the unbounded connected component of C, and F=C\\E.
The components of F are called pockets.

The full staged prerequisite proof is the source for these two facts:

1. Rellich plus interior unique continuation gives U1=U2 on E.
2. If q∈Γ1∩Γ2∩∂E and the tangent planes agree, then the exterior normals
   agree and the obstacle germs coincide near q.

The second statement is exactly lem:physical_tangency of the staged proof,
not a general geometric fact. Its non-elementary SUCP dependency and complete
proof are recorded in that staged file. This helper does not independently
reverify that dependency. The rational-angle/closed-curve theorem is used only
to identify the allowed context, not to prove the new separation lemma.

Elementary facts used below are that a connected open subset of Euclidean
space is path connected, compact smooth hypersurfaces have local one-sided
coordinates, and a regular level set of a smooth function is a smooth
hypersurface. Their hypotheses are checked where used.

The auxiliary construction deliberately omits homogeneous Dirichlet data.
It retains all stated geometric assumptions, the fixed k,d, the coefficient-one
incident plane wave, Helmholtz equations, outgoing radiation and equal full
far fields. Its boundary values are explicitly bounded away from zero.

# lemma lem:uniform_pocket_separation

## statement

Under the physical hypotheses above, there is δ>0 such that

    dist(closure(F), closure(E)) >= δ

if F is nonempty. In particular, every bounded common-exterior pocket and its
boundary are separated from E by a uniform positive distance. No exposed
crossing or exposed tangency lies in the closure of a pocket.

## proof

First, ∂E⊂Γ1∪Γ2. Indeed a point outside those two boundaries has a small ball
which is either in C or disjoint from C. In the former case connectedness of
the ball puts it in one component of C, so it cannot contain a boundary point
of E.

Fix q∈∂E. We claim that q has an open neighborhood Wq such that

    Wq∩C ⊂ E.

If q lies on only Γ1, then q cannot lie in D2 because it is approached from E.
As q∉Γ2, it lies in G2. In a sufficiently small one-sided coordinate box,
the entire common exterior is the G1 half-box. It is connected and meets E,
hence lies in E. The argument for only Γ2 is identical.

If q lies on both boundaries and their normals are independent, use two
signed defining functions and a third coordinate as a local coordinate
system. In a sufficiently small coordinate box, C is the simultaneous
positive quadrant times an interval. This wedge is connected, meets E, and
therefore lies in E.

If the tangent planes agree, the exposed physical tangency theorem makes
the two obstacle germs and exterior sides identical. The common exterior is
again one connected half-box and lies in E.

This proves the claim in all cases. The boundary ∂E is compact: it is closed
and contained in the boundaries of bounded obstacles. A finite union W of
the neighborhoods Wq covers ∂E and satisfies W∩F=∅. Since ∂E is compact and
W is open, there is δ>0 such that its δ-neighborhood is contained in W
(decrease δ if necessary). Thus dist(F,∂E)≥δ.

Every point of F is outside E. For such a point x,
dist(x,E)=dist(x,∂E): the inequality in one direction follows by approximating
a boundary point from E; in the other direction a segment from x to any
point of E first meets ∂E. Therefore dist(F,E)≥δ. Taking closures preserves
this inequality. ∎

## scope limitation

The proof uses physical tangency rigidity only at ∂E. It does not classify
hidden tangencies on pocket boundaries, assert that there are finitely many
pockets, or establish equality of the fields in any pocket.

# lemma lem:two_boundary_colors

## statement

For any pair of bounded smooth obstacles with connected individual exteriors
(no equal-data or PDE hypothesis is needed), each bounded component P of
G1∩G2 has a nonempty relatively open boundary patch in Γ1∩G2 and another
nonempty relatively open boundary patch in Γ2∩G1.

For an actual physical pair, W=U1−U2 satisfies on these respective patches

    W=−U2 on Γ1∩G2,
    W= U1 on Γ2∩G1.

These are not known homogeneous Dirichlet conditions.

## proof

Take x∈P and a point z outside a ball containing both obstacles. A continuous
path γ in G1 joins x to z because G1 is connected and open. Let τ be its
first exit time from the open set P. Then q=γ(τ) lies in ∂P∩G1. It is
approached by points of G2 and is not in C, so q∈Γ2. A small boundary chart
at q is disjoint from closure(D1). Its G2 side is connected and meets P,
so it lies wholly in P. The associated Γ2 patch is in ∂P∩G1.

Interchanging the indices supplies the other patch. On the first obstacle's
patch U1=0 while U2 is an interior analytic field; on the second, U2=0
while U1 is interior analytic. Taking the one-sided limits of W proves the
displayed traces. Nothing here sets the other field to zero. ∎

# lemma lem:explicit_cap_shell_geometry

## statement

For the same fixed k,d, put

    R=π/k,  a=R/10,  b=11R²/50,
    r=|x|,  t=(x·d)/r  for r>0,
    D+={r>0 : (r−R)² < a²+b t},
    D−={r>0 : (r−R)² < a²−b t}.

Then D+,D− are distinct bounded connected one-sided C-infinity obstacles
with connected individual exteriors. Their common exterior has exactly two
components,

    P={0} ∪ {r>0 : r<R−sqrt(a²+b|t|)},
    E={r>R+sqrt(a²+b|t|)}.

Moreover dist(closure(P),closure(E))=2a. Their boundaries intersect exactly
along the two equatorial circles

    C_out={t=0, r=R+a},   C_in={t=0, r=R−a}.

Only C_out is exposed to E. Its acute crossing angle is exactly π/2 at every
point. There are no common tangencies.

## proof

The constants obey

    a²+b=23R²/100 < R²,   b>a²,   a²/b=1/22.

Every point of either closure has
R−sqrt(a²+b)≤r≤R+sqrt(a²+b), so the closures are compact and stay away
from the origin.

Let f±=(r−R)²−a²∓b t on r>0. Its radial and tangential gradient components
are perpendicular, and

    ∇f±=2(r−R)e_r ∓ (b/r)(d−t e_r).

For its gradient to vanish on its zero level, one would need r=R and t=±1.
But f± at those points is −a²∓b t, never zero because b≠a².
Thus each zero level is regular. This gives C-infinity boundaries and a
one-sided defining function.

For D+, the angular base is the connected spherical cap t>−1/22.
Each radial interval is connected and contains r=R. Moving radially to that
sphere and then within the cap proves connectedness of D+. Reflection gives
connectedness of D−.

For connectedness of G+, any point with r≥R can move radially outward
without decreasing f+, and any point with r≤R can move radially inward
without decreasing f+. The latter points reach the central ball disjoint
from the obstacle. They can then pass to infinity on the negative d-axis,
where t=−1 and f+=(r−R)²−a²+b>0 at all radii. The former points reach a
large outer sphere, on which they can move freely. Hence every point of G+
connects to infinity. The positive d-axis proves the same assertion for G−.

The simultaneous inequalities f+>0 and f−>0 are exactly

    (r−R)² > a²+b|t|.

Since the square root is less than R, these give precisely the displayed
P and E. The inner set is star shaped about the origin. In the outer set,
radial outward paths reach a large sphere, proving connectedness.
Both are nonempty and exhaust the common exterior.

Every x∈closure(P) has |x|≤R−a, and every y∈closure(E) has |y|≥R+a.
Consequently |x−y|≥2a. Equality is realized by the inner and outer equatorial
points on the same ray.

Subtracting f+=f−=0 gives t=0; then r=R±a. At either circle the two gradients
are independent. At C_out they are

    2a e_r − [b/(R+a)]d,
    2a e_r + [b/(R+a)]d.

The identity b/(R+a)=R/5=2a makes their dot product zero. At C_in, the
coefficient 2(r−R)=−2a is nonzero and the opposite d components are nonzero,
so the intersection there is also transverse. The formula for E shows that
C_out⊂∂E and C_in⊂∂P, with C_in disjoint from closure(E).
No other intersection exists. ∎

## additional global topology

The closed intersection of the two obstacles is topologically a closed
solid torus. To see this directly, use u=r−R, t and azimuth φ around d.
There are no points on the axis in the intersection, because |t|≤1/22.
In these coordinates the intersection is exactly

    {u²+b|t|≤a²} × S¹.

The first factor is a compact convex planar set with nonempty interior,
homeomorphic to a closed disk. The coordinate map is one-to-one for
−a≤u≤a and |t|≤1/22. Thus the solid-torus assertion requires no informal
picture of overlapping shells. This topology identifies where different
continuation paths can pass around the common excluded core.

# lemma lem:exact_global_helmholtz_continuation_test

## statement

On the two individual exteriors of lem:explicit_cap_shell_geometry there
exist fields V+,V− satisfying all of the following:

1. (Δ+k²)V±=0, with smoothness up to the complete individual boundaries;
2. V±=exp(ikx·d)+v±^s with outgoing scattered fields;
3. their full complex far fields are exactly equal, and V+=V− on E;
4. V+−V− is nonzero everywhere on P;
5. |V±|≥3/4 on ∂D±.

Thus conditions 1–4 exhibit an exact global failure of continuation from E
into P when homogeneous Dirichlet data are omitted. Condition 5 explicitly
proves that these are not physical sound-soft solutions or an original
counterexample.

## proof

Let S={|y|=R} and use the outgoing fundamental kernel

    Φk(x,y)=exp(ik|x−y|)/(4π|x−y|).

Direct radial differentiation gives (Δx+k²)Φk=0 when x≠y.
For a compactly supported integrable surface density, differentiating the
integral away from its support therefore gives a Helmholtz field there.
The expansion, uniform in y on S,

    Φk(rω,y)= [exp(ikr)/(4πr)] exp(−ikω·y) + O(r⁻²)

and its radial derivative give the outgoing Sommerfeld condition and the
far-field coefficient directly.

Set η=1/44. Define H(s)=0 for s≤0 and H(s)=exp(−1/s) for s>0, and

    χ(t)=H(t+η)/(H(t+η)+H(η−t)).

The denominator is positive. This is a C-infinity function with
0≤χ≤1, χ=0 for t≤−η, and χ=1 for t≥η.
Set λ=−1/R and define on S

    f+(y)=λ χ((y·d)/R),
    f−(y)=λ [1−χ((y·d)/R)].

The support of f+ has t≥−1/44>−1/22 and lies compactly in D+.
The support of f− lies compactly in D−. Define

    A+(x)=∫S Φk(x,y) f+(y) dS_y,
    A−(x)=−∫S Φk(x,y) f−(y) dS_y.

These fields are real analytic in their respective exterior neighborhoods,
including neighborhoods of their entire obstacle boundaries. The preceding
kernel calculation proves their Helmholtz equations and radiation condition.

Their difference is the single layer with constant density λ.
We compute it exactly, so no layer-potential representation theorem or
unstated sign convention is needed. For r=|x|>0, integration in the polar
angle about x yields

    ∫S Φk(x,y) dS_y
       = [R/(2r)] ∫_{|r−R|}^{r+R} exp(iks) ds
       = [R/(2ikr)] [exp(ik(r+R))−exp(ik|r−R|)].

Because kR=π, multiplication by λ=−1/R gives

    A+(x)−A−(x) =
        sin(kr)/(kr),  0<r<R,
        0,            r>R.

At r=0 the inside value is 1 by its power-series limit; the integral has
that same value. This also checks the normalization and the sign explicitly.

Choose

    δ*=min(dist(∂D+,supp(f+)), dist(∂D−,supp(f−)))>0,
    ε=δ*/(4R),

and finally put

    V±(x)=exp(ikx·d)+ε A±(x).

The incident wave is exactly the original coefficient-one exp(ikx·d).
All sources are hidden inside the relevant individual obstacle, so the
fields solve homogeneous Helmholtz in the full connected exteriors.

For x∈∂D±, the kernel bound and |f±|≤1/R give

    |A±(x)| ≤ [1/(4πδ*)] (1/R) area(S) = R/δ*.

It follows that |εA±|≤1/4 and therefore |V±|≥3/4 throughout their own
boundaries. This proves the explicit Dirichlet failure.

There is also a universal exact choice ε=1/1600, if a constant independent
of the distance definition is preferred. Write
g±(x)=(r−R)²−a²∓bt for the obstacle defining functions. At every point y
of the corresponding source support on S, g±(y)≤−R²/200. At a boundary
point x, g±(x)=0. If |x−y|≥R/2, then |x−y|≥R/400 immediately. Otherwise
the segment from x to y stays in R/2<r<3R/2, where

    |∇g±|≤2|r−R|+b/r < R+11R/25 < 2R.

The mean-value estimate therefore gives |x−y|≥R/400. Thus δ*≥R/400,
and |A±|≤400 on their own boundaries. Replacing ε by 1/1600 in the displayed
definition of V± gives exactly the same |V±|≥3/4 conclusion and all following
identities. Either stated choice of ε is an exact construction.

On E, r≥R+a>R, so V+=V−. Their far fields are consequently identical.
It can also be checked without unique continuation: the difference of
far-field coefficients is

    [ελ/(4π)] ∫S exp(−ikω·y) dS_y
       = ελ R² sin(kR)/(kR) = 0

for every ω∈S², in the stated common normalization.

On P, r≤R−a<R, and sin(kr)/(kr)>0, with value 1 at zero.
Thus V+−V−=ε sin(kr)/(kr) is nonzero everywhere in P. ∎

# What the countertest says about actual continuation paths

The two functions agree as analytic germs on E. A path from E through G+
to the origin continues that germ to V+(0), while a path through G−
continues it to V−(0). Their difference is the exact nonzero number ε.

These are genuine global paths in the connected individual exteriors,
not local wedges truncated by an artificial disk. They can be chosen through
the negative and positive d-axis openings, respectively, and joined along
a large sphere in E. The common excluded core is the solid torus described
above. This explicitly shows why a path argument in G1∪G2 cannot automatically
glue two functions merely because they agree in one component of G1∩G2.

The earlier flat-sector construction tested PDE extension through one
smooth nonanalytic crossing edge. This new construction is independent of
that issue: the sources are a positive distance from the obstacle boundaries,
so these auxiliary fields already possess analytic extensions through those
boundaries. The obstruction here is global incompatibility of two continuation
paths into a different component, even with those local extensions available.

# Failed proof attempts and first unsupported implication

The attempted physical proof route was:

    individual exterior connectedness
    + U1=U2 on E
    + exposed tangency rigidity and rational closed crossings
       => U1=U2 in every bounded common-exterior pocket.

The separation lemma establishes that the exposed boundary cannot provide
a direct contact point with a pocket. Connectedness supplies a path for
each field separately, but it does not supply a common continuation domain
on which their values have already been glued. The exact source-layer
countertest proves that replacing the missing step by generic Helmholtz
analyticity, outgoing radiation, the same coefficient-one plane wave, and
the stated geometric crossing classification is false.

For actual sound-soft fields, the corresponding full implication is still
unproved here, not refuted: the omitted zero boundary condition may impose
additional compatibility. The exact unknown is whether that condition forces
the two path continuations to agree. On pocket boundary patches the actual
difference has traces −U2 or U1, so a purported homogeneous Dirichlet
eigenfunction argument for U1−U2 already fails at its trace premise.

# Reproducibility

All constructions and calculations are displayed symbolically. Check the
regular-level gradient, radial connectivity paths, exact boundary intersection
and orthogonality identities, elementary spherical integral, support distances,
and boundary lower bound in that order. There are no numerical scattering
residuals, floating-point roots, computational certificates or source-code
premises. No verifier was called by this helper; the root coordinates any
fresh independent verification.

Two actual native theorem searches were performed and appended to native
memory. One returned partial-boundary inverse Schrodinger and Robin problems;
the other returned standard Helmholtz layer definitions/representations and
a Green identity. None was imported as a paper theorem: the needed spherical
layer identity and radiation asymptotic were calculated explicitly above.
No paper was downloaded or relied upon.

# theorem thm:global_pocket_diagnostic

## statement

For every actual physical equal-data pair in the original fixed-plane-wave
smooth-obstacle class, all bounded common-exterior pockets are uniformly
positively separated from the unbounded common exterior. Every such pocket
has boundary patches belonging to each obstacle while lying inside the other
obstacle's exterior, and the difference field has unspecified opposite-field
Dirichlet traces there.

Nevertheless, connected individual exteriors, the same coefficient-one
incident plane wave, outgoing radiation, equality of full far fields,
analyticity through the complete individual boundaries, and only an exposed
orthogonal closed crossing circle do not, by themselves, force equality in
the bounded common-exterior pocket. The explicit pair D+,D− and fields V+,V−
above satisfy all those conditions and have different fields throughout
their pocket. Their nonzero full Dirichlet traces exclude them from the
original physical class.

## proof

The first assertion is lem:uniform_pocket_separation. The second is
lem:two_boundary_colors. The complete exact geometric construction is
lem:explicit_cap_shell_geometry, and the field construction, all incident
and radiation checks, equality of far fields, failure in P, and explicitly
nonphysical Dirichlet traces are lem:exact_global_helmholtz_continuation_test.
The positive source-to-boundary distance in that lemma also proves the
stated analytic extensions. No physical counterexample follows. ∎

Terminal verdict: CHECKPOINT


# Final theorem: global structure of the original fiber

## statement

# Global structure of one original fixed-plane-wave far-field fiber

Fix k>0 and d in S^2. Let F be the family of all bounded one-sided C-infinity open obstacles in R^3 with connected individual exteriors and the same full complex far field as a fixed admissible obstacle D_0, for the SAME coefficient-one incident plane wave p(x)=exp(ik x dot d). Each member has the exact physical zero Dirichlet condition on its entire boundary and outgoing scattered field. Neither obstacles nor their boundaries are assumed connected.

There are R>0 and L>R such that every member's closure is in B_R. Put
M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2}, N=2^M and h=M+1.

(A) For every D in F, at most N unbounded common exteriors E(D,H) occur for H in F; at most N members contain D; every inclusion chain in F has at most h members. Finitely many members of F generate, by taking their filled union, a bounded regular-open set K containing all of F. Its exterior is connected, and the common physical field on that exterior vanishes continuously on all of partial K. K is not asserted smooth or admissible.

(B) For every integer m>=0, F_m={D in F: partial D has at most m connected components} is finite. More precisely, b_m=1 and b_j=h[1+(N-1)b_{j+1}] for j=m-1,...,0 give |F_m|<=b_0. Thus any infinite unrestricted F must have unbounded boundary-component counts. Finiteness or uniqueness of the unrestricted F is not asserted.

(C) For every D_1,D_2 in F, let E be their unbounded common exterior and P_all the union of the bounded components of their common exterior. If P_all is nonempty, its closure is at positive distance from closure E. Each bounded component has an open boundary patch on partial D_1 inside G_{D_2} and another on partial D_2 inside G_{D_1}. The difference U_1-U_2 has traces -U_2 and U_1 on these respective patches; no vanishing of these traces is asserted.

(D) The corresponding implication of equality inside pockets is false if the zero Dirichlet condition is removed, even retaining all the stated smooth connected-exterior geometry, the same fixed k,d and coefficient-one incident plane wave, Helmholtz equations, outgoing radiation, exact equality of full far fields, analytic continuation through the complete individual boundaries, and an exposed orthogonal closed crossing circle. For every fixed k,d there is an exact such auxiliary pair with exactly one bounded common-exterior pocket, whose fields agree on E but differ everywhere in that pocket, and whose individual boundary values have modulus at least 3/4. Hence this auxiliary pair is explicitly not an original physical counterexample.

None of (A)-(D) resolves the original alternative of full uniqueness or an exact distinct admissible physical pair.

## proof

The complete FE proof establishes a common radius R for all members from the fixed coefficient-one incident wave and outgoing decay, and then uses one fixed cube of side 2L. Its nodal-domain restrictions and sine basis give the uniform M; its relative regular-open reconstruction, inclusion-chain argument and finite representative hull give all of (A).

The complete CP proof establishes whole-component propagation for an exposed same-side coincidence under precisely the original physical assumptions. The finite-strata block supplies the geometric boundary-determination lemma, the nontrivial-envelope component gain, and the trivial-envelope containment lemma. Its descending induction on the number j of already shared whole components, with at most h successive reference choices in any residual containment chain, proves the displayed recurrence and (B). No eigenvalue simplicity, finite angular content, or connected-boundary assumption is imposed on the original family.

For (C), the pocket block combines the CP tangency conclusion with the local connected half-neighborhood or transverse wedge at every exposed point. Compactness gives a uniform collar excluding every pocket. Its path-exit argument using each individual connected exterior supplies the two boundary colors and the exact generally nonzero traces of the difference. These arguments do not continue equality into a pocket.

For (D), the supplied cap-shell formulas give two smooth bounded connected obstacles, connected individual exteriors, exactly one inner pocket and one outer component, and an exposed orthogonal equatorial crossing circle. The full spherical single-layer integral and the smooth density splitting are calculated there. With epsilon=1/1600, the displayed source-support margin and gradient bound imply distance at least R/400 from each source support to its own obstacle boundary. Thus both own-boundary perturbations have modulus at most 1/4. The incident coefficient remains one, the source-free exterior fields solve Helmholtz, their scattered parts are outgoing and have exactly equal far fields, while their difference in the pocket is epsilon sin(kr)/(kr), positive and nonzero because 0<=r<R. Their own boundary values have modulus at least 3/4 and explicitly violate the physical Dirichlet condition. This proves the precise auxiliary failure claim and all its limitations.

All four parts are therefore established with their stated scope. No claim of original uniqueness or a physical counterexample is drawn. QED.

## First open arrow and reproducibility

The original first open arrow is to exclude, or exactly realize with the prescribed physical field, two distinct admissible smooth fillings behind the finitely many possible exposed envelopes. The finite-cardinality bound for every fixed boundary-component count does not make that cardinality one. The auxiliary outgoing pair fails the full Dirichlet condition and cannot fill this arrow.

Rebuild this exact packet only in a new version directory if anything changes. The assembly source records all embedded bytes and input hashes; exact statement/proof request and full raw/structured native service response are retained separately. A correct native report is author-side scoped evidence, not final nonauthor certification of the original theorem.


Use AGENTS.md to verify the above proof for the statement.