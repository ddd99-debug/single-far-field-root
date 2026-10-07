Run_id: 20260908T152510Z_35e6d2995f16. Statement: # Exposed boundary geometry of a physical equal-data pair

Fix k>0 and d in S². Let D1,D2 be bounded one-sided C-infinity open obstacles in R³, with connected individual exteriors Gj=R³\closure(Dj). Their components and boundary components need not be connected. Let Uj=exp(ikx·d)+uj^s be their physical sound-soft total fields, with outgoing scattered fields. Suppose their full complex far fields at this same k,d are equal. Let E be the unbounded component of G1∩G2, and Γj=∂Dj. A common boundary point is exposed if it belongs to Γ1∩Γ2∩∂E.

Prove all of the following necessary conditions, without assuming analyticity or a geometric or spectral restriction on the obstacles.

1. At every exposed point where the tangent planes coincide, the outward normals agree and the obstacles agree in a neighborhood of that point.
2. If an exposed nonempty relatively open boundary patch is common to both obstacles with the same inner side, then the entire connected boundary component containing that patch is identical for both obstacles and is exposed throughout.
3. For each reference obstacle D1 there is a finite integer M=M(D1,k,d), independent of D2, such that every exposed transverse intersection of an equal-data D2 with D1 has acute unoriented angle α=πp/q, where p,q are positive coprime integers, 0<p/q≤1/2, and 2≤q≤M. On every connected set of exposed transverse points this angle is constant. At each such point the two total fields have the same finite vanishing order m, and q≤m.
4. In particular, if both obstacles have connected boundary and possess one exposed tangential contact, then D1=D2.

5. For any one such pair, the exposed transverse intersection locus is a finite disjoint union of smooth embedded closed curves; each curve has a constant angle from the finite set in part 3. It has no endpoints or accumulation at a tangential contact or a hidden point of the common boundary.

This is a scoped necessary-condition theorem. It does not assert that every distinct pair has an exposed tangency, nor exclude disjoint or strictly nested boundaries, or transverse intersections at an allowed constant rational angle. It is not a solution of the original unrestricted uniqueness/counterexample alternative.
. Proof:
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


Use AGENTS.md to verify the above proof for the statement.