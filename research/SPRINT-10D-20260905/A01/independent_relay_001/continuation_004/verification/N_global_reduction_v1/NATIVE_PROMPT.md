Run_id: 20260908T153713Z_caf382f86e51. Statement: # A global reduction and a no-rounding obstruction for the original pair problem

Retain the exact original physical setting: fixed k>0 and d∈S², incident field exp(ikx·d) with coefficient one, bounded one-sided C∞ obstacles in R³, connected individual exteriors, homogeneous Dirichlet condition on the whole boundary, outgoing scattered field, and equality of the entire complex far-field function. Write Γj=∂Dj and E for the unbounded component of G1∩G2.

Prove these statements.

A. If a distinct equal-data pair has no exposed transverse boundary intersection, then D*=R³\closure(E) is an admissible C∞ obstacle containing both D1 and D2, has the same physical far field, and gives a distinct nested admissible equal-data pair with at least one of them. No assumption about hidden intersections or connectedness of G1∩G2 is made.

B. Let H be any admissible smooth obstacle containing D1∪D2 with this same physical far field. If a connected component Γ of ∂D1 has a transverse intersection with ∂D2 anywhere, then Γ is contained in H and has positive distance from ∂H. The same conclusion holds with the indices reversed. In particular, one cannot obtain such an H by rounding an exposed crossing while retaining any point of that crossed original boundary component on ∂H.

C. In a distinct nested admissible equal-data pair D⊊H, at least one connected component Σ of ∂H lies wholly in G_D at positive distance from ∂D and the physical total field U_D vanishes at every point of Σ. Every other component of ∂H either has this same disjointness property or is an entire common boundary component. The bounded side of Σ may contain material of D; no claim that its filled interior lies in G_D is made.

D. Local Helmholtz equations, nonconstant complex phase, a closed crossing curve, and the rational-angle conclusion cannot by themselves contradict a crossing. For every k>0 there is an explicit entire complex Helmholtz solution whose zero set contains a plane and a circular cylinder intersecting orthogonally in a closed regular critical curve, with vanishing order exactly two along it and phase winding one on nearby parallel circles. This auxiliary field is not a coefficient-one plane wave plus an outgoing scattered field outside any bounded obstacle. Supply an exact reproducible series certificate for the constants used.

These are a reduction and an obstruction to a proposed construction, not a proof or counterexample for the original full uniqueness problem.
. Proof:
# Complete prerequisite proof, followed by the new reduction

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


# New global reduction proof

# Dependencies and scope

The full proof of the exposed-boundary geometry theorem is incorporated into the verifier input before this extension. Its conclusions used here are: physical equal-data exposed tangency forces identical germs and normals; an exposed common patch propagates to a whole connected boundary component; and exposed transverse intersections form finitely many closed curves with the stated constant rational angles. All original incident, regularity, radiation and connected-exterior hypotheses remain in force. These are newly proved prerequisites, not an assumption that the target conjecture is true.

Besides the explicit prerequisites, use the following elementary smooth-domain topology. The boundary of an open component E is closed; if E is a component of the complement of a finite union of closed smooth obstacles, ∂E is contained in the union of their boundaries. At a point away from those boundaries one small ball lies either entirely in the common exterior or entirely in an obstacle, and so cannot meet both E and its complement. A bounded smooth regular open set is determined by its boundary together with its inner side: along any path transversal to the finitely many compact boundary components, membership changes at each crossing. Equivalently, its indicator is constant on every connected component of the complement of its boundary, with those constants fixed by the local inner-side data and the zero indicator near infinity.

# lemma lem:filled_union_reduction

## statement
Part A of the separate normalized statement holds.

## proof
Let E be the unbounded component of G1∩G2. It contains the complement of a large closed ball, so D*=R³\closure(E) is bounded and open. Every Dj is contained in D*: each point of Dj has a ball disjoint from Gj and hence from closure(E).

We show that at every q∈∂E the local E side is a smooth half-neighborhood. Since ∂E⊂Γ1∪Γ2, first consider q on just one boundary, say Γ1. It cannot lie inside D2, since it is approached from E. Thus, after shrinking, q has a neighborhood disjoint from closure(D2). The local G1 half-neighborhood is connected and meets E, so equals E within this neighborhood. If q lies on both boundaries, the absence of exposed transverse crossings says their tangent planes agree. The physical tangency theorem gives identical boundary germs and identical exterior sides. Again the local common exterior half-neighborhood is connected, meets E, and belongs entirely to E. Hence ∂E is a compact smooth embedded hypersurface and E occupies exactly one side locally at every point.

This local one-sided structure proves ∂D*=∂E and R³\closure(D*)=E. For completeness, closure(D*) cannot include a point of E because E is open. Every point outside E either lies on ∂E, where both sides occur and it is in closure(D*), or lies outside closure(E), where it is in D*. Thus the exterior is exactly E and is connected. Smoothness and one-sidedness of D* have already been checked, including any components. So D* is admissible in the original class.

The common total field U=U1=U2 on E solves Helmholtz there, is the original exp(ikx·d) plus an outgoing field, and vanishes on all of ∂D*. Indeed each boundary point has one of the local representations just established, and the corresponding physical Uj has zero trace there. It is smooth up to each such patch. Exterior Dirichlet uniqueness therefore identifies this field with the physical field of D*. Its full far field is the common original one, with no change of normalization or incident amplitude. If D1≠D2, D* cannot equal both. At least one strict inclusion Dj⊊D* gives the asserted nested pair. Hidden common-exterior components have been filled and never used for field equality. ∎

# lemma lem:whole_component_swallowing

## statement
Part B of the separate normalized statement holds.

## proof
Suppose H contains D1∪D2 and has the same physical far field. Let Γ be a connected boundary component of D1 that meets ∂D2 transversely at some r. Suppose for contradiction that q∈Γ∩∂H.

Containment D1⊂H implies that their smooth boundaries at q are tangent with the same exterior normal: two locally transverse boundary graphs, or opposite inner sides, would leave open points of D1 outside H. Also GH⊂G1, and GH is connected; therefore the unbounded common exterior for the pair (D1,H) is exactly GH. Thus q is exposed for this new physical equal-data pair. Tangency rigidity and component propagation imply that Γ is an entire connected boundary component of H with the same inner side as D1.

But D2 crosses Γ transversely at r. In every sufficiently small neighborhood of r, the open set D2 has points on both sides of Γ. One of these sides is the exterior side of H, contradicting D2⊂H. Consequently Γ∩∂H is empty. Since Γ⊂closure(D1)⊂closure(H), every point of Γ must in fact be in H. Compactness then gives dist(Γ,∂H)>0. This argument does not require that r be exposed for the original pair (D1,D2); exposure was used only for the contained pair (D1,H). ∎

# lemma lem:extra_component_in_nested_pair

## statement
Part C of the separate normalized statement holds.

## proof
Let D⊊H be an actual nested pair with equal data. Their unbounded common exterior is GH. If a connected component Σ of ∂H meets ∂D, containment makes the contact tangent with matching exterior normals; it is exposed in GH. The physical contact and propagation theorem makes Σ an entire common component with matching inner side.

If Σ does not meet ∂D, then no point of Σ can lie in D, because D is open and contained in H whereas Σ=∂H. Thus Σ⊂G_D. Compactness and disjointness give dist(Σ,∂D)>0. Equality of physical fields on GH and continuity of U_D through a neighborhood of Σ give U_D=0 at every point of Σ.

At least one component of ∂H must be of this latter type. Otherwise every component of ∂H is an entire common component of ∂D. Consider an arbitrary additional component Γ of ∂D. If it exists, it is disjoint from ∂H and cannot lie in GH, since D⊂H. It therefore lies in H. The exterior G_D is connected and contains points immediately on the exterior side of Γ, which are inside H. A path in G_D from such a point to infinity must cross ∂H, but ∂H⊂∂D is disjoint from G_D. This is impossible. Hence no additional ∂D component exists, and the boundaries of D and H are identical with identical inner sides. The elementary boundary-membership fact stated above gives D=H, a contradiction. We conclude that a complete extra zero component Σ exists. Its bounded side can contain entire components of D, so the claim does not identify that filled side with an open domain wholly contained in G_D. ∎

# lemma lem:exact_closed_crossing_model

## statement
Part D of the separate normalized statement holds.

## proof
Define by its everywhere convergent power series

J1(t)=Σ_(n=0)^∞ (-1)^n (t/2)^(2n+1)/(n!(n+1)!).

Termwise differentiation proves t²J1''+tJ1'+(t²−1)J1=0. This is a definition and direct calculation, not an imported Bessel theorem. The alternating tail estimate after term n=14 gives the following exact rational bounds, also checked by ../bessel_loop_test.py with rational arithmetic:

37486011797530389379129261413/110558977590509176881152000000
 ≤ J1(3) ≤
117143786867282466813411009/345496804970341177753600000,

−26925778420198562/407698691540765625
 ≤ J1(4) ≤
−1795051894679902/27179912769384375.

The first interval is positive and the second negative. The tail bound follows because the ratio of successive absolute terms is t²/[4(n+1)(n+2)]<1 for n≥14 and decreases with n, so the sum lies between the partial sums through n=14 and n=15. The intermediate value theorem supplies t0∈(3,4) with J1(t0)=0. Choose any such zero once and for all. It is simple: if its derivative also vanished, uniqueness for the regular linear ODE at t0>0 would force J1≡0 on (0,∞), contrary to its nonzero linear coefficient at zero.

Put a=b=k/√2, ρ=√(x²+y²), and R=t0/b. Define

V(x,y,z)=sin(az) J1(bρ)(x+iy)/ρ,

where the quotient is extended by its power series at ρ=0. Indeed J1(bρ)(x+iy)/ρ is (x+iy) times an entire power series in x²+y², so V is real analytic on all of R³. In cylindrical coordinates away from the axis, the angular factor is e^(iφ); the displayed ODE gives (Δ_xy+b²)[J1(bρ)e^(iφ)]=0, and the z factor gives ∂_z²sin(az)=−a²sin(az). Since a²+b²=k², (Δ+k²)V=0 everywhere by continuity across the axis.

V vanishes on the plane z=0 and on the full cylinder ρ=R. These surfaces meet orthogonally along the circle C={z=0,ρ=R}. In normal coordinates s=ρ−R and t=z near any point of C,

V=ab J1'(t0)e^(iφ0) st + O((|s|+|t|+|φ−φ0|)^3)

in a smooth local coordinate chart. The quadratic coefficient is nonzero, so every point on C has vanishing order exactly two, and both V and its gradient vanish there. On a parallel nearby circle with fixed small nonzero s,t, the real multiplier sin(at)J1(t0+bs) is nonzero, and V is that multiplier times e^(iφ). Thus the complex phase winds once around such a circle. This is a closed critical intersection curve, not a regular vortex zero: the rank of the zero map on C is zero.

Finally V vanishes identically on the whole z axis. A coefficient-one plane wave plus an outgoing scattered field outside a bounded obstacle has the asymptotic exp(ikx·d)+O(|x|⁻¹), whose magnitude cannot vanish on an unbounded ray. Therefore V is not of the original physical incident-plus-outgoing type, for any direction d. The cylinder and plane are also unbounded; no admissible obstacle pair is asserted. The model is an exact countertest to eliminating the surviving crossing geometry from local Helmholtz and phase arguments alone. ∎

# theorem thm:global_reduction

## statement
In the original fixed-plane-wave physical setting, a distinct equal-data pair with no exposed transverse crossing yields an admissible nested equal-data pair by filling the bounded pockets of its union. Any smooth equal-data common upper obstacle must strictly contain every original connected boundary component crossed transversely by the other obstacle. Every distinct nested pair supplies a complete extra smooth zero-boundary component lying at positive distance in the smaller obstacle's physical exterior, though its bounded side can enclose obstacle material. An explicit entire nonphysical complex Helmholtz field realizes an orthogonal closed critical crossing circle and nonconstant phase, showing that the local PDE and crossing geometry alone do not contradict the remaining crossing alternative.

## proof
These are respectively lem:filled_union_reduction, lem:whole_component_swallowing, lem:extra_component_in_nested_pair and lem:exact_closed_crossing_model. Each lemma proves its own full geometric, physical or auxiliary hypotheses. No auxiliary field is substituted for a physical scattering solution. ∎

# Attempted full-goal continuation and first open line

The new reduction separates two concrete possibilities for an original counterexample. If there are no exposed transverse curves, an actual admissible nested pair exists and therefore a full additional smooth zero component exists in the smaller physical exterior. If there are exposed crossings, they are finitely many closed curves at constant angles from a finite rational set; a smooth equal-data common upper obstacle, if one exists, must replace each crossed component wholesale. Filling the union does not supply that smooth obstacle in this case, because it retains transverse corners. Component propagation proves that retaining old surface patches while locally rounding them cannot repair the construction.

The first open implication is: the complete coefficient-one plane-wave boundary and radiation equations exclude both the additional closed-zero-component possibility and the rational crossing replacement possibility (or enable an exact original pair). Neither the geometric classification nor the explicit auxiliary model establishes that implication. No original-goal success is claimed.

# Reproducibility

Check the incorporated prerequisite proof, the local description of ∂E, all containment/contact arguments, and the exact rational series signs. The source and raw stdout for the one exact series computation are preserved in the parent lane. The proof does not depend on floating-point root finding, an interval numerical scattering approximation, or a changed incident field.


Use AGENTS.md to verify the above proof for the statement.