# Module 0a: exact old original-pair reduction statement

## Part II (author R3)

# Original-pair filled-component recombination and one-active-component reduction

This is a complete proposed scoped theorem, with author proof in PROOF_v2.md. It is not a solution of the original uniqueness problem. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; no independent verifier has been called by this author.

Fix the original k>0, d in S^2 and coefficient-one incident p(x)=exp(ik x dot d). For j=1,2 let D_j be bounded open one-sided C-infinity obstacles with connected exteriors G_j=R^3\closure(D_j), and let U_j=p+u_j^s be their actual sound-soft fields, zero on their complete boundaries Gamma_j, with outgoing scattered parts. Assume equality of their full complex far fields. No connectedness, nesting, transversality, finite intersection decomposition, regularity of artificial boundaries, or spectral restriction is imposed. Let E be the unbounded component of G_1 intersect G_2, and put K=R^3\E, the compact filled union.

1. K has finitely many compact connected components K_1,...,K_N. Distinct components have positive distance. Each complete original material component and its closure belongs to exactly one K_alpha. Every bounded original common-fluid component H has closure contained in one K_alpha. The complement of each K_alpha is connected. There are mutually closure-disjoint bounded smooth artificial open enclosures B_alpha with K_alpha compactly contained in B_alpha and complete boundary(B_alpha) contained in E. The B_alpha need not be ball-shaped or have connected boundary.

2. Put D_{j,alpha}=D_j intersect K_alpha; this is a union of complete components of D_j. For any choices sigma_alpha in {1,2}, define

   D_sigma=union_alpha D_{sigma_alpha,alpha}.

   Then D_sigma is an admissible actual obstacle for the same coefficient-one p and has exactly the original full complex far field. Its entire field is obtained on the open cover of its exterior by using the common U_1=U_2 on E and the actual U_{sigma_alpha} on B_alpha intersect G_{sigma_alpha}. These definitions agree on all overlaps with all derivatives. Its complete material wall and material normal trace are inherited from the selected original field in each enclosure. If exactly m filled components have D_{1,alpha} unequal to D_{2,alpha}, these choices produce exactly 2^m distinct obstacles. If either original obstacle is nonempty, EVERY constructed D_sigma is nonempty. Thus the conclusion respects a convention requiring nonempty obstacles; if the empty obstacle is permitted, the both-empty original pair is the trivial exceptional case.

3. For any differing component alpha, compare D_1 with

   D^(alpha)=D_{2,alpha} union C_alpha,
   C_alpha=union_{beta unequal alpha} D_{1,beta}.

   This is a distinct same-data pair. All of C_alpha remains as an unchanged physical obstacle in both members. The filled union of this new pair is exactly K_alpha union closure(C_alpha). Its connected components are K_alpha and the individual closures of the unchanged original components making up C_alpha. Thus this new pair has exactly one filled component on which its two material configurations differ. Consequently, ruling out all such one-differing-filled-component pairs with arbitrary unchanged physical background is equivalent to original full-class uniqueness. This conclusion does not authorize deletion of the background or replace its illumination by the free plane.

4. Every original bounded common-fluid component H is retained WHOLE by every D_sigma: H intersect G_{D_sigma}=H. Its selected field is exactly the original U_{sigma_alpha} when closure(H) lies in K_alpha, retaining both the actual value and the same-oriented derivative. In particular this automatic recombination never splits an original disagreement component, and boundary(D_sigma) intersect H is empty. Even when m>=2 supplies nonendpoint candidates, it supplies no new face in H and does not force the split premise or foreign attachment of C083-E.

5. Let W_j be the original fields extended by zero into their original solids, W_sigma the analogous constructed physical extension, L=Delta+k^2, and q_j=partial_{nu_j}U_j with nu_j pointing from material into fluid. For each alpha there is a compactly supported Lipschitz field w_alpha equal to W_2-W_1 on K_alpha and zero elsewhere, and

   L w_alpha = q_2 dS_(Gamma_2 intersect K_alpha)
                 -q_1 dS_(Gamma_1 intersect K_alpha),
   W_sigma=W_1+sum_(alpha with sigma_alpha=2) w_alpha.

   Both source sets are unions of COMPLETE original boundary components, and every unchanged material source is retained. If the two material configurations differ in K_alpha, both w_alpha and L w_alpha are nonzero. Nevertheless each source difference has zero pairing with every entire Helmholtz test. This last moment identity is a consequence of the actual compact difference and is not used to erase the source. No values are assigned to an original physical field inside its own obstacle.

The theorem does not construct the first original pair, eliminate the single active component, force any third zero wall, or prove full uniqueness. The first open physical arrow after the reduction is exclusion or construction of one differing filled component in the presence of the unchanged actual background.


The filled-K definitions, elementary topology, open-gluing method and compact source-moment identities are carried tools, not separately claimed advances. The additional scope is arbitrary-contact physical recombination and the exact one-active-filled-component reduction with all physical background retained.




---

# Module 0a continued: exact complete old reduction proof

## Proof module II

# Proof of filled-component recombination for the original physical pair

## Dependency boundary and objects

The theorem in STATEMENT_v2.md is the complete selected statement. All fields below belong to the hypothetical original same-data pair or to obstacles explicitly constructed from it. No candidate wall or field is assumed realized without its construction. The original full-class problem remains unresolved.

The exact local input read is data/c018_original/C018_NATIVE_LEAD_001.md. The full current USER_ATTACHMENT and the exact staged C033_P.md were read. C033's no-transverse-contact reduction is not assumed in this proof. Its physical open-gluing and signed-source techniques are antecedents. Version 2 uses the original connected exteriors and first exits from the artificial enclosures to prove all newly constructed exterior connectivity; it does not require an additional Jordan-separation or solid-collar theorem. C033's exposed-contact restrictions, rational angles and finite-order argument are not needed. The complete staged B4_CARRYING_FOUNDATIONS.md supplies local smooth Dirichlet regularity, Lipschitz zero extensions and the constant-coefficient Rellich/continuation statements; the portions used are restated below. No historical accepted verdict is a premise.

The ordinary smooth tools used are: a compact set contained in an open set admits a compactly supported smooth cutoff equal to one on a neighborhood of the compact set; a smooth real-valued function on R^3 has a regular value in every nonempty interval of values after removing its measure-zero set of critical values; the inverse function theorem makes a compact regular level a smooth compact surface. The latter is the standard scalar Sard theorem, with domain dimension three, target dimension one and C-infinity regularity. These tools only produce artificial enclosures; their boundaries are not physical walls or asserted zero surfaces.

## Lemma 1. Finite complete original material components

For an admissible D, there are finitely many connected material components, their closures are mutually disjoint, and the boundary of each is a union of complete connected components of boundary(D). Each material component has its inherited one-sided C-infinity boundary. The proof below does not require connectedness of an individual material boundary or of an individual component's exterior.

Proof. A compact smooth boundary manifold has finitely many connected components: manifold components are open, so compactness supplies a finite subcover of the cover by its components. At each original boundary point a sufficiently small one-sided chart has a connected interior half-chart. This half-chart belongs to exactly one component of D. The assignment is locally constant along boundary(D), hence constant on each complete connected boundary component.

Every nonempty bounded open component C of D has a boundary point. Its boundary lies in boundary(D): a small ball contained in D at any putative boundary point inside D would be connected, meet C and hence belong to C, a contradiction. At a point of boundary(C), the original interior half-chart meets C and belongs to C. Consequently at least one complete connected original boundary component is assigned to C. Distinct C cannot receive the same boundary component, so there are finitely many material components. The same chart argument shows that the entire boundary of C is exactly a union of assigned original boundary components and inherits their smooth one-sided charts.

If two distinct material closures met, the common point could not lie in D by the preceding ball argument and would lie on boundary(D). Its connected interior half-chart would meet both components and make them identical. Thus all distinct closures are disjoint. They are compact and finite in number, so their mutual distances are positive. Connectedness of every material closure follows from connectedness of the material component itself. The empty obstacle has no components and satisfies these finite-family assertions vacuously. QED.

## Lemma 2. Finite compact filled components without intersection regularity

Let F=closure(D_1) union closure(D_2), and E be the unbounded component of R^3\F. Put K=R^3\E. Then K is compact and has finitely many connected components. Each bounded component H of R^3\F has closure contained in a single component of K and has nonempty boundary contained in F. Each component of K contains the closure of at least one complete original material component.

Proof. Outside a ball containing F, the common fluid is connected and belongs to E. Thus K is bounded; it is closed because E is open. There are finitely many original material closures by Lemma 1. Their finite union F therefore has finitely many connected components, even if opposite original walls have infinitely many intersections.

Every component H of the open set R^3\F is open. To check that boundary(H) subset F, take a putative boundary point outside F. A sufficiently small ball around it is disjoint from F and connected. Because it meets H, it lies in that same open component and puts the alleged boundary point in H, a contradiction. A bounded nonempty H has nonempty boundary. Its closure is connected and is contained in K when H is not E. Thus closure(H) meets F and lies in one component of K.

Every point of K either lies in F or in one of these bounded H. In the first case its K-component contains an F-component and hence an original material closure. In the second case closure(H) connects it to an F-point and hence to such a closure. Distinct components of K cannot contain the same connected original closure. There are finitely many such closures, so there are finitely many K-components, at most their number. Components of a compact set are closed and hence compact. Distinct members of this now FINITE family have positive distance. This argument does not assume finitely many H, finite perimeter of K, local connectedness of K, or finite decomposition of the wall intersections. QED.

Write these components as K_alpha. Every original material closure lies in one K_alpha by connectedness. Define F_alpha=F intersect K_alpha and D_{j,alpha}=D_j intersect K_alpha. F_alpha is the finite union of the complete original closures assigned to that component, and D_{j,alpha} is the corresponding union of complete open components. In particular D_{j,alpha} is open; its notation as intersection with a closed set does not create a partial material component.

## Lemma 3. Each filled component is itself filled; smooth enclosures exist

For each alpha, R^3\K_alpha is connected, and K_alpha is precisely the complement of the unbounded component of R^3\F_alpha. There are bounded smooth open enclosures B_alpha, with K_alpha compactly contained in B_alpha, whose closures are mutually disjoint and whose complete boundaries lie in E.

Proof. Suppose R^3\K_alpha had a bounded component V. Its boundary is contained in K_alpha by the same open-component argument as above. The connected unbounded set E lies in the unbounded component of R^3\K_alpha, so V is disjoint from E and therefore contained in K. The connected closure(V) is contained in K, meets K_alpha along its nonempty boundary, and contains a point outside K_alpha. This contradicts maximal connectedness of K_alpha. Thus the complement is connected.

If x belongs to K_alpha\F_alpha, it lies in a bounded original common-fluid component H. Its closure lies in K_alpha and its boundary is contained in F_alpha. It is a component of R^3\F_alpha as well: it is connected and open there, and closed relative to that complement because its boundary is in F_alpha. Consequently x cannot join infinity in R^3\F_alpha. On the other hand every point outside K_alpha can join infinity in the connected open set R^3\K_alpha, which avoids F_alpha. Hence the filled hull of F_alpha is exactly K_alpha.

Choose pairwise closure-disjoint bounded open neighborhoods N_alpha of the finitely many positively separated compacts K_alpha. Choose chi_alpha in C_c^infinity(N_alpha), with 0<=chi_alpha<=1, equal to one on a neighborhood of K_alpha. For a regular value t_alpha in (0,1), the open superlevel set {chi_alpha>t_alpha} is bounded with smooth compact boundary, contains K_alpha in its interior, and has closure in N_alpha. The connected K_alpha lies in a single component of this superlevel set; use that component for B_alpha. Its boundary is a union of components of the compact regular level, so is smooth and compact. Its closure is disjoint from all other B_beta closures. No point of boundary(B_alpha) belongs to K_alpha, since chi_alpha=1 near K_alpha, or to any other K_beta, since B_alpha is inside N_alpha. Hence the WHOLE artificial boundary lies in E. A neighborhood of that boundary also lies in E by compactness. Possible holes in B_alpha do not affect any subsequent argument. QED.

## Lemma 4. Full physical recombination on an open cover

The fields of the original pair agree on E. For every selection sigma, the material D_sigma in the statement is admissible, and its physical field is obtained by the stated open gluing.

Proof. The difference of the original scattered fields is outgoing outside a sphere and has zero full far field. In its outgoing spherical harmonic expansion every coefficient is a nonzero fixed normalization factor times the corresponding far-field coefficient. Thus every coefficient vanishes and the difference is zero outside that sphere. Constant-coefficient Helmholtz solutions are real analytic in their true domains, so continuation on the connected E gives U_1=U_2 there. This says nothing about a bounded H. These are precisely the Rellich/continuation facts in the staged B4 carrying foundations F2-F3; no equality on H is assumed.

D_sigma is a finite union of selected COMPLETE original smooth solids. Within each K_alpha they all come from one original obstacle, so their closures are disjoint by Lemma 1. Across different K_alpha their closures are positively separated by Lemma 2. Thus D_sigma is bounded, open and one-sided C-infinity, allowing a temporarily empty material choice. Its exterior connectivity is proved directly below, using only the ORIGINAL connected exteriors.

Put G_sigma=R^3\closure(D_sigma). Its following sets form an open cover:

    E, and B_alpha intersect G_{sigma_alpha} for alpha=1,...,N.

Indeed E avoids both original solids and is contained in G_sigma. A point of B_alpha intersect G_{sigma_alpha} avoids all selected material in K_alpha and, by disjoint enclosures, all selected material in other components. Conversely a point of G_sigma outside E belongs to a unique K_alpha. Since it avoids the selected original closures there, it belongs to G_{sigma_alpha} and hence to the indicated cover member. This argument also covers points on an unselected original wall: the selected original field is used only when that point lies in its true open exterior.

The same geometry proves G_sigma connected without regularity of K_alpha. If x belongs to G_sigma outside E, then x belongs to K_alpha compactly contained in B_alpha for one alpha and to the connected original exterior G_{sigma_alpha}. Choose a continuous path in that original exterior from x to a point outside closure(B_alpha). Let t_0 be its first exit time from B_alpha. For t<t_0 the path is in B_alpha intersect G_{sigma_alpha}, hence in G_sigma; at t_0 it lies on boundary(B_alpha), which is contained in E. Concatenate this initial segment with a path inside connected E to a common far point. Points already in E need only the latter path. Thus every exterior point reaches E, proving G_sigma path connected. This includes every retained hidden pocket and every possible hole of an artificial enclosure; none is omitted.

On E define F_sigma to be their common field. On B_alpha intersect G_{sigma_alpha} define it to be the actual U_{sigma_alpha}. Enclosures are mutually disjoint, and every other overlap lies in E, where the fields coincide on an OPEN SET. Thus all derivatives, in particular value and the SAME-ORIENTED normal derivative across any artificial interface, agree. The fields glue to one smooth homogeneous Helmholtz solution on ALL of G_sigma. This is open gluing, not gluing zero traces alone.

Every selected complete material boundary lies inside its corresponding B_alpha. In a complete exterior collar the glued field is the corresponding original U_j. Its entire Dirichlet trace is therefore zero, and its physical normal derivative is the original q_j. At infinity F_sigma equals the original U_1=p+u_1^s. Thus F_sigma-p is outgoing and has the same entire complex far-field function, with unchanged coefficient-one p, k and d.

This explicit solution is the actual direct scattering field. For completeness, the difference between two such solutions would be outgoing with zero full Dirichlet trace. The imaginary part of the Green identity on the exterior truncated by a sphere has zero inner-wall contribution and, in the radiation limit, outer contribution k times the squared L2 norm of the far field. It is zero, so the far field is zero; Rellich and continuation in connected G_sigma give zero difference. No interior-eigenvalue condition was used.

We now remove the temporarily allowed empty choice whenever either original obstacle is nonempty. If a constructed D_sigma were empty, its constructed total would be an entire Helmholtz field p+s with s entire and outgoing. The same imaginary Green identity on a ball, with no inner boundary, forces s to have zero far field, and Rellich/continuation gives s=0. Thus F_sigma=p and its common far field is zero. Each original scattered field then has zero far field and vanishes throughout connected G_j, so U_j=p there. But p(x)=exp(ik x dot d) is nowhere zero on real space and cannot have zero trace on the boundary of any nonempty bounded original obstacle. This contradicts the assumed nonempty original member. Hence every hybrid is nonempty in that case. If both original obstacles are empty and the convention permits that object, the construction consists of the single empty obstacle and is trivial. The theorem therefore respects a convention that admissible obstacles must be nonempty.

Let m be the number of components with D_{1,alpha} unequal to D_{2,alpha}. Two choice strings differing on one of these components yield different material there, since the K_alpha are disjoint. Equal local configurations contribute no choice. Hence exactly 2^m distinct D_sigma are obtained. QED.

## Lemma 5. Reduction to one differing filled component with background retained

For any active alpha, the original D_1 and D^(alpha)=D_{2,alpha} union C_alpha form the pair stated in assertion 3, and their filled union is exactly K_alpha union closure(C_alpha).

Proof. Lemma 4 gives D^(alpha), its physical field and data. It is distinct from D_1 by the active assumption. The material in every other original K_beta is exactly D_{1,beta} in BOTH new members; all those components are retained with their actual physical boundary conditions.

Let C=C_alpha and F'=closure(D_1) union closure(D^(alpha))=F_alpha union closure(C). The set closure(C) is a finite union of original smooth-solid closures, mutually separated and separated from K_alpha. The complement T'=R^3\(K_alpha union closure(C)) is connected by a first-exit argument in an ORIGINAL exterior. It contains E. If x belongs to T' outside E, it lies in some K_beta with beta unequal to alpha. Since all of D_{1,beta} is retained in C and all other original D_1 components lie in other K-components, x belongs to G_1. Follow a path in connected G_1 until its first exit from B_beta. Before that exit it avoids C because the only C material in B_beta is D_{1,beta}; it also avoids K_alpha because the enclosures are disjoint. The exit lies on boundary(B_beta) subset E. Concatenating a path in E shows that every point of T' joins the common far region in T'. Thus T' is connected, lies in R^3\F', and is contained in its unbounded component E'. No collar or boundary regularity of K_alpha is used.

No point of F' belongs to E'. Every point of K_alpha\F_alpha lies in a bounded component H of R^3\F_alpha whose whole boundary lies in F_alpha, as proved in Lemma 3. Such an H is disjoint from closure(C); it remains a bounded component of R^3\F' and cannot reach E'. Therefore

    E'=R^3\(K_alpha union closure(C)).

The right-hand complement is connected by the preceding argument, so no other component is hidden in this assertion. The compact filled union is exactly K_alpha union closure(C). Its connected components are K_alpha and the separated individual C closures. Only on K_alpha do the two new material configurations differ. This retains any unchanged/shared original component inside K_alpha too; those are not removed by naming K_alpha active.

If a distinct original pair exists, at least one alpha is active and this construction supplies a distinct pair in the asserted one-active-filled-component class. Conversely that class is a subclass of the original class. Hence uniqueness for it, with arbitrary actual background C and its sources kept, is equivalent to full uniqueness. The proof never constructs a first pair without the hypothetical pair premise. QED.

## Lemma 6. Every old hidden pocket is retained whole

Let H be any bounded component of G_1 intersect G_2. It lies wholly in one K_alpha and is contained in both original exteriors. Since every selected material point belongs to D_1 union D_2, H misses every selected closure as well: more explicitly, H is open and avoids closure(D_1) union closure(D_2), which contains closure(D_sigma). Hence H subset G_sigma and H intersect G_sigma=H. On all of H the open-cover construction chooses U_{sigma_alpha}. Its actual value and derivative are retained, whether or not it agrees with the other original field there. Also boundary(D_sigma) is a union of original boundaries, so boundary(D_sigma) intersect H is empty.

Thus the construction has COVER and is an actual pure selection, but no disagreement pocket is cut into two retained components. This remains true for every nonendpoint hybrid when m>=2. The construction does not supply a maximal new face inside H or C083-E's actual split premise. This is a theorem about the automatic operation just proved, not a claim that no other complete zero-wall candidate could ever exist. QED.

## Lemma 7. Complete localized source differences

The original zero extensions W_j are locally Lipschitz and satisfy

    L W_j=q_j dS_Gamma_j,
    q_j=partial_{nu_j} U_j,

where the normal points from material into fluid. These exact facts are carried by B4 foundations F1 and the full signed-source argument in C033. Here is the sign check: when the exterior equation is integrated against a compact test, the exterior-domain outward normal at its inner wall is -nu_j. Since the value trace is zero, Green's identity leaves +q_j times the test. There is no value-jump/double-layer term for an ORIGINAL physical zero extension. Smooth exterior regularity gives bounded local first derivatives, and zero trace makes the first weak derivatives equal the exterior derivatives extended by zero; this proves the local Lipschitz assertion. No homogeneous extension through material is claimed.

Choose smooth eta_alpha compactly supported in B_alpha, equal to one on a neighborhood of K_alpha. Set

    w_alpha=eta_alpha (W_2-W_1).

Since W_2-W_1 is identically zero on E, w_alpha equals that difference on K_alpha and is zero elsewhere, independently of eta_alpha. It is compactly supported and Lipschitz. The derivatives of eta_alpha are supported outside K, entirely in E where the difference and every derivative vanish. Thus the distributional product rule has no cross terms, and

    Lw_alpha=eta_alpha(LW_2-LW_1)
      =q_2 dS_(Gamma_2 intersect K_alpha)
        -q_1 dS_(Gamma_1 intersect K_alpha).

Each surface set is a union of COMPLETE original boundary components, because their full solid closures were assigned to K_alpha. Genuine common-wall sources are combined with their actual signs and are not individually erased. The identity W_sigma=W_1+sum_(sigma_alpha=2)w_alpha follows on E and on every K_alpha from the already-constructed actual field, hence globally by continuity. Applying L retains all unchanged sources.

For clarity, inside K_alpha the compact difference has the following true-domain values:

| Open region | W_2-W_1 |
|---|---|
| D_1 intersect D_2 | 0 |
| D_1 intersect G_2 | U_2 |
| D_2 intersect G_1 | -U_1 |
| a common-fluid component H | U_2-U_1 |

Joint-wall points are covered by continuity of the original zero extensions. Both the value and same-oriented normal derivative of U_2-U_1 on any cap inside H remain in w_alpha. No integration over an incomplete boundary of H, no deletion of a cap and no evaluation of U_j inside D_j occurs. The enclosing artificial boundaries lie entirely in E, where BOTH the difference and its normal derivative vanish. The outer-sphere nonhomogeneous incidence is retained by F_sigma=U_1 near infinity; equivalently (partial_r-Lambda_out)F_sigma=(partial_r-Lambda_out)p on such a sphere, with Lambda_out the exterior outgoing Dirichlet-to-Neumann operator there. Only the difference cancels that incident term.

If local material configurations differ, their regular-open one-sided geometry gives a nonempty open set of either D_{2,alpha}\closure(D_{1,alpha}) or the reverse difference. To justify this point, a difference point on the other boundary has an original exterior half-chart, and the first open material contains a smaller ball about it; their intersection contains an open strict difference. On that strict difference w_alpha is plus or minus an actual U_j. Such a field cannot vanish on any open subset of its connected exterior: continuation would make it identically zero, whereas U_j=p+O(1/|x|) is nonzero along a sufficiently distant sequence. Thus w_alpha is nonzero. If Lw_alpha were zero, interior elliptic regularity and analyticity would make this compactly supported weak solution an entire analytic Helmholtz field; its exterior zero open set would force it to vanish everywhere. Hence Lw_alpha is also nonzero.

Finally, for every entire Helmholtz test v choose a smooth cutoff equal to one near support(w_alpha). Distributional integration by parts moves L to v on that neighborhood and gives <Lw_alpha,v>=0. This exact identity is automatic for a compact field. The significant prior step is that w_alpha was proved to be the difference of two actual physical obstacles after one-component replacement; no inference from vanishing moments to vanishing source is made. QED.

## Main scoped theorem

The complete theorem is exactly STATEMENT_v2.md. Lemmas 1-3 prove its geometry, Lemma 4 its physical construction, Lemma 5 its full-class one-active-component reduction, Lemma 6 its limitation concerning original hidden pockets, and Lemma 7 all source and Cauchy assertions. These prove the selected statement without a pre-assumed candidate WALL, without excluding transverse contacts and without finite decomposition of smooth-wall intersections. Neither the filled-K definition, its elementary component topology, the open-gluing method nor compact source-moment identities is credited as a new mechanism. The claimed additional scope is the arbitrary-contact physical recombination and exact reduction to one active filled component with all unchanged material and sources retained, together with the proof that this automatic operation cannot force an old hidden pocket to split.

## First open physical arrow and reproducibility

The first open arrow is: exclude or construct an equal-data pair differing on one connected filled component while retaining the arbitrary unchanged physical background. Neither nested shell ambiguity nor the transverse-contact case inside that component has been excluded. This theorem removes extraneous independent clusters from a hypothetical ambiguity by choosing their FIRST material configuration in both members; it does not delete their scattering or turn the active component into a free-space isolated problem.

Reproduce by reading the exact original input and the staged carrying foundations, then checking Lemmas 1-7. This is a symbolic proof with no numerical claims or hidden runtime. The author's independent-verifier invocation is prohibited by assignment; no verifier acceptance is claimed. Rejected routes and hostile tests are preserved separately in ATTEMPTS_AND_TESTS.md.




---

