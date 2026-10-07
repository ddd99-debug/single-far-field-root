# Comparison-hull filling preserves exposed original components

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Complete author-side scoped argument, not service verification or original completion.

## 1. Exact hypotheses and definitions

Fix the original k>0 and d in S2. D1,D2 are two actual admissible bounded open one-sided C-infinity obstacles, each with connected exterior Gj, and Uj=exp(ik x dot d)+sj are their physical sound-soft fields with outgoing sj. Assume equal full complex far fields. Let E be the unbounded connected component of G1 intersect G2. Do not identify U1,U2 on any bounded component of this intersection.

Fix j=2. Put Omega=G2 minus closure(E). A `selected component` is any bounded GLOBAL component V of {U2!=0} contained in Omega, as provided by the complete phase075 B4 proof. No boundary regularity of V is imposed. Call a complete connected component Sigma of boundary(D2) **exposed** if Sigma intersects boundary(E).

For a finite nonempty collection V1,...,Vm of selected components, set

    K = closure(D2) union closure(V1) union ... union closure(Vm),
    O = the unbounded connected component of R3 minus K,
    Dplus = R3 minus closure(O).

This definition fills all bounded residual fluid pockets as well as the selected components. It does not silently discard them. It also regularizes any cracks; do not assume O=G_Dplus before proving regularity. The question is whether Dplus can have the original one-sided C-infinity boundary.

## 2. Complete dependency boundary

**B4, exact scope.** `phase_075/tasks/B4/PROOF.md` together with `CARRYING_FOUNDATIONS.md` supplies: equality U1=U2 on E; smoothness up to each original wall; a Lipschitz own-wall zero extension W2; zero trace on the whole boundary of Omega and of every selected V; global-component status; and U2|V in H01(V). The arbitrary-pair defect/H01 mechanism is classical in origin; no novelty claim for it is made here. None of its phase/current conclusions is needed below.

**Exposed-contact foundation, exact scope.** `phase_033/P.md`, the complete carrying exposed-contact proof, Lemmas A-C and its finite-boundary-order lemma, proves the following: for any two original admissible same-data obstacles, an intersection of their walls incident to their unbounded common exterior with equal outward normals is locally the same wall with the same obstacle side. Such a common exposed patch extends to a complete connected boundary component of both obstacles. This statement needs actual same fixed-plane fields; it is not a theorem for two arbitrary smooth surfaces. The proof includes the boundary finite-order argument, the divided-difference no-tangent-sheet lemma on an arbitrary accumulating open set, and the clopen propagation argument. We reuse those exact arguments, not any historical verdict. The initial attempt to rederive weaker tangent rigidity was duplicate and is not counted as new.

**Separation, exact scope.** Section 2 of the new topology portion of the same phase033 proof establishes that for an admissible obstacle each complete connected boundary component bounds one complete connected obstacle component, and distinct component closures are separated. Its proof uses smooth surface separation and the connected exterior. This is used only for the optional solid-component restatement.

No external searched theorem is imported. Searches returned corner theorems with different incidence/geometry hypotheses; none closes this argument or the original problem.

## 3. Visible-component preservation for any legal enlargement

**Lemma.** Let A be an admissible smooth obstacle with the same original far field, and suppose

    D2 subset A,                 E subset G_A.

Then every exposed complete connected boundary component Sigma of D2 is a complete connected boundary component of A, with the same orientation and bounded solid. In particular no point of Sigma is inside A.

**Proof.** Choose q in Sigma intersect boundary(E). Since q is in closure(D2) subset closure(A), while q is approached by E subset G_A, q belongs to boundary(A). The nested inclusion D2 subset A and smooth one-sided boundaries force their outward normals at q to be equal. Indeed inclusion of their tangent interior halfspaces forces the corresponding inward halfspaces to agree; opposite or transverse normals contradict the inclusion on an open first-order cone.

The common exterior of D2 and A is exactly G_A because A contains D2, and is connected and unbounded. Thus q is an exposed contact for the actual same-data pair (D2,A). The carrying equal-normal contact lemma gives a common exposed patch, and the complete-component propagation lemma gives all of Sigma as a boundary component of A. The orientations agree. Smooth surface separation identifies their bounded solids. This does not use U1=U2 in any bounded common pocket. QED.

## 4. The filling operation is automatically physical if it is smooth

**Lemma.** For K,O,Dplus in Section 1, D2 and every selected V lie in Dplus; E lies in O. If Dplus has a one-sided C-infinity boundary, then its exterior is int(closure(O)), is connected, and the restriction of U2 is its physical field for the original unit plane and the same far field. Consequently every exposed Sigma is preserved as in Section 3.

**Proof.** K is compact. Every open subset of K is disjoint from closure(O), so D2 and each V lie in Dplus. Every selected V is outside closure(E), so K is disjoint from E. Connected unbounded E is therefore contained in O. In particular Dplus is bounded.

Since O is a component of the open set R3 minus K, boundary(O) is contained in K. More precisely, boundary(O) is contained in boundary(D2) union the boundaries of all selected V: no interior point of one of the finitely many closed pieces can lie on boundary(O), and away from their union there is a connected ball in R3 minus K. The continuous extension W2 vanishes on all these boundary pieces.

From the definition, G_Dplus=int(closure(O)). This is connected: a separation into two nonempty open relative pieces would separate its dense connected subset O, and neither piece can miss that dense subset. Equality O=G_Dplus is not required; regularization can restore an interior nodal slit to the exterior. U2 is defined and analytic throughout G_Dplus because D2 subset Dplus, so these restored zero points introduce no source or new field branch.

At boundary(Dplus), which is contained in boundary(O), W2=0. Since U2 is smooth in G2 and continuous to the original wall, its restriction has zero whole trace on boundary(Dplus). It solves Helmholtz in G_Dplus, its scattered part is outgoing, and at infinity it is the original U2. Standard exterior uniqueness from B4 CARRYING_FOUNDATIONS F3 identifies it as the actual field of Dplus. The incident coefficient is still exactly one. Apply Section 3. QED.

The earlier draft's unneeded equality G_Dplus=O was removed. Its complete text remains in PROOF_v0_FALSE_SLIT_EQUALITY_PRESERVED.md; the current proof uses connected int(closure(O)) throughout.

## 5. A complete obstruction to filling a wall-attached component

**Theorem.** Suppose one selected V contains a connected exterior collar

    C={s+t nu2(s): s in P, 0<t<epsilon}

of a nonempty relatively open patch P of an exposed complete boundary component Sigma of D2. Shrink P and epsilon so this is a tubular chart. For every finite selection containing V, the Dplus of Section 1 cannot have a one-sided C-infinity boundary.

**Proof.** On a smaller patch and collar, the interior side belongs to D2 and the exterior side belongs to V. Together with their common wall this is an open subset of K. Hence P is contained in int(K), and therefore in Dplus. If Dplus were smooth, Section 4 would make it an admissible actual same-data enlargement with E subset G_Dplus; Section 3 would put the entire Sigma in boundary(Dplus), contradicting P subset Dplus. QED.

The collar condition is explicit. Mere contact of closure(V) with Sigma is not substituted for it. All other selected or automatically filled pockets are retained; adding more of them cannot repair this contradiction while E remains in the exterior.

## 6. Every exposed transverse seam forces such an unfillable component

**Theorem.** If the original same-data pair has an exposed transverse contact q, then for each index j there exists a B4 bounded global nonzero component in Omega_j=Gj minus closure(E) that satisfies Section 5 relative to Dj. Thus the canonical finite-component filling operation fails for at least one actual comparison-origin component on each side. This does not say that every comparison-origin component is unfillable.

**Proof for j=2.** At q use smooth local coordinates a,b,t with exterior(D1)={a>0}, exterior(D2)={b>0}, and q=(0,0,0). Transversality gives these coordinates by the inverse function theorem. The common exterior quadrant {a>0,b>0} is locally connected and meets E, hence belongs to E. The complete boundary component Sigma of D2 through q is therefore exposed.

The open patch {b=0,a<0} is part of boundary(D2) lying strictly inside D1. On some point s of that patch the physical normal derivative h2=partial_nu2 U2 is nonzero. Otherwise both U2 and its normal derivative vanish on that whole open patch. Extending U2 by zero across it has no value or normal distributional jump, hence is a weak homogeneous Helmholtz solution on a full ball. Interior elliptic regularity/analyticity and its open zero half-ball force it to vanish on the ball and then on connected G2, contradicting the unit-plane asymptotic. This local Cauchy uniqueness uses only a true original-wall patch.

Shrink to a connected patch P about such s on which |h2|>=c>0, whose closure lies strictly in D1. The tubular expansion

    U2(s+t nu2(s)) = t h2(s) + O(t^2)

is uniform on a smaller compact patch. Thus a sufficiently short connected exterior collar C lies in D1 intersect G2, has U2 nonzero, and lies in Omega2. It lies in one connected component V of Omega2 intersect {U2!=0}; B4 says V is bounded and GLOBAL. Section 5 applies. Interchanging indices gives the other component. QED.

This is a comparison-origin restriction unavailable for an abstract eigenfunction domain: the selected component is attached to an original complete wall that also remains visible from infinity through E. It is a consequence of the actual pair hypothesis, not a construction of such a pair.

## 7. Exact hostile geometry with a hidden common-fluid pocket

This subsection is GEOMETRY ONLY. It does not claim equal far fields or a prescribed physical zero set.

Let r^2=x^2+y^2+z^2 and b=4 sqrt(5), and define

    Dminus={(r^2-4)^2-b z-1<0},
    Dplus_geom={(r^2-4)^2+b z-1<0}.

Both are bounded nonempty smooth one-sided open obstacles. For smoothness a critical boundary point would have x=y=0, since the transverse derivatives are 4(r^2-4)(x,y), and r^2=4 would leave the z derivative equal to plus/minus b. Put s=z^2. Simultaneous vanishing of the axial defining polynomial and derivative would give q(s)=3s^2-8s-15=0 and r(s)=s^3-8s^2+16s-5=0. The exact identity 9r=(3s-16)q+61s-285 would force s=285/61, but q(285/61)=48780/3721>0. These rational identities are executed by geometry_test.py. Thus the boundary is a compact regular algebraic surface. The first SymPy-based script could not run because that package is absent; its full source and actual failure are preserved, and no package was installed.

Each exterior is connected. Along any fixed direction with z=t mu, t>=0, the radial defining polynomial is f_mu(t)=(t^2-4)^2-b mu t-1. Its derivative has second derivative f_mu''(t)=12t^2-16, which changes sign exactly once on t>0. Therefore f_mu' first decreases then increases. As f_mu(0)=15>0, the negative sublevel on each ray is either empty or a single interval. Every point with f_mu>0 can consequently join either the origin or infinity along its ray. For Dminus the whole negative z-axis stays outside: if t>=1/b, (t^2-4)^2+bt-1>0 (the equality case in the linear term leaves a nonzero square); if 0<=t<=1/b, the square is at least (4-1/80)^2>1. That axis connects the origin to infinity. All exterior points therefore connect to infinity. Reflection gives the other exterior. The argument uses strict positive sets, which are exactly the complements of closures because zero is a regular value.

Nevertheless their common exterior has a bounded pocket containing the origin. The origin lies outside both closures, while every point of the sphere r=2 belongs to their union because the smaller defining value is -1-b|z|<0. The sphere separates the origin from infinity in the common exterior.

Their boundary intersections are exactly two circles: z=0, rho^2=5 and z=0, rho^2=3. The outer circle is exposed, because points z=0,rho>sqrt(5) connect to infinity along the equatorial ray. The inner circle is buried, because z=0,rho<sqrt(3) connects to the origin. Their outward-normal angle cosines are exactly

    outer: (16*5-b^2)/(16*5+b^2)=0,
    inner: (16*3-b^2)/(16*3+b^2)=-1/4.

Thus the exposed circle is orthogonal and survives the necessary rational-angle screen. The hidden circle has a different angle and cannot be treated as exposed by deleting the pocket. The union hull has a genuine transverse crease at its exposed outer circle; the smoothness of the individual obstacles does not smooth that hull. This example attacks pure geometry shortcuts only. It is not a counterexample to original uniqueness, nor to a claim with the unverified same-data premise.

## 7a. Whole source bookkeeping for a hypothetical legal fill

Suppose for this paragraph that a selected fill A=Dplus is smooth. Extend U2 by zero into D2 to obtain W2, and extend its restriction to G_A by zero into A to obtain W_A. Both extensions are locally H1, by original-wall regularity for their actual smooth boundaries. Their difference

    f=W2-W_A

is compactly supported, since the two fields are identical on E and at infinity. It includes U2 on EVERY newly filled region of G2, including any bounded residual common-fluid pocket swallowed by the O-construction. It is not in general just the sum of the selected 1_V U2.

Let L=Delta+k^2, let h2 be the original outward normal derivative, and hA the actual outward normal derivative on the complete wall of A. Distributional integration by parts, using zero values on the entire walls, gives

    Lf=h2 delta_boundaryD2 - hA delta_boundaryA.

Every unchanged complete wall piece cancels with its own identical oriented trace; other old walls remain in the first term. No Sigma-only formula is used. For every entire Helmholtz test v, <Lf,v>=0 follows by moving L onto v with a compact cutoff containing support(f). This is the automatic full signed moment identity, not a new incompatibility. If the candidate fill is rough, only the compact distribution Lf is appropriate after establishing the corresponding zero extension; no smooth layer representation is inferred. The obstruction proved above occurs earlier: such a fill cannot be smooth when it swallows the specified exposed-wall collar.

## 8. Failed paths, limitations, first open arrow

1. Direct tangent-contact proof was duplicate of phase033 and was dropped.
2. Filling V by only D2 union V misses regularization and bounded residual pockets. The canonical K/O construction retains them.
3. The unneeded assertion O=G_Dplus can fail for nodal slits; connected int(closure(O)) suffices and was used explicitly.
4. Exposed wall contact alone does not supply an exterior nonzero collar. Section 6 supplies such a collar by finding h2!=0 on a whole hidden wall patch. No statement is made at a merely critical contact.
5. Hidden common-fluid pockets do not inherit U1=U2, proportionality, or the exposed angle theorem. The exact algebraic geometry retains two distinct pocket branches.
6. An unfillable selected component is not a contradiction to the original pair: D1 need not be a nested enlargement of D2. Nor have all possible selected components been shown unfillable.

Exactly one first open arrow for the original target remains: exclude, or construct, a complete actual same-plane pair whose component geometry survives this exposed-wall preservation constraint (including the nested case and transverse cases without a legal canonical fill). The new theorem obstructs the proposed filling bridge; it does not close full-class uniqueness or produce a counterpair.

## 9. Reproduction and terminal effect

Run geometry_test.py with the installed interpreter named in the workspace contract. Its JSON and stdout give exact symbolic arithmetic, not a numerical PDE solve. Read the exact carrying B4 proof/foundations and phase033 contact proof; their SHA256 bindings are supplied. No current draft, verifier service, external model, package installation or branch operation was used.

## Final selected scoped statement

For two original actual same-fixed-plane same-full-far-field admissible obstacles, every admissible same-data enlargement of D2 whose exterior contains the unbounded common exterior E preserves each entire connected original boundary component meeting boundary(E). Therefore the canonical filled hull of any finite collection of B4 global nonzero components in G2 minus closure(E) cannot be smooth if one selected component contains an exterior collar of any patch of such an exposed original component. Every exposed transverse contact of the original pair forces at least one such unfillable bounded global nonzero component for each of the two directed comparisons. All hidden common-fluid pockets and old-wall sources are retained. No original alternative A/B is established.
