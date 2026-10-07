Run_id: 20260908T131601Z_c0fd589f1c5b. Statement: # Finite physical extension span implies finite ambiguity

Fix the original real k>0 and d in S^2 and the coefficient-one incident plane wave p_d(x)=exp(ik x·d) in R^3. An admissible obstacle D is a bounded open set with C-infinity one-sided boundary and connected exterior G_D=R^3\closure(D); D and its boundary need not be connected. The empty obstacle is allowed if it is included in this convention. Let U_D=p_d+u_D^s be its physical sound-soft Helmholtz total field, with outgoing Sommerfeld scattered part and full complex far field in a common normalization. Define the continuous zero extension W_D by W_D=U_D in G_D and W_D=0 on closure(D).

Let F be a nonempty family of distinct admissible obstacles with exactly the same full complex far field at these fixed k,d. Suppose
    n=dim_C span{W_D:D in F}<infinity.
The span is a space of actual complex-valued functions on R^3, or equivalently of their continuous H^1_loc representatives; no global H^1 condition on W_D is imposed. Then n>=1 and
    |F| <= 3^(n-1).

No common-exterior connectivity between pairs, finite number of cells in a boundary arrangement, uniform geometry, analytic boundary, graph representation, nesting, or nonvanishing boundary normal derivative everywhere is assumed.

More precisely, choose n members whose extensions form a basis and use coefficients a=(a_1,...,a_n). Every physical member has sum a_i=1. On the resulting (n-1)-dimensional complex affine hyperplane, the two pointwise trace-product constraints described in the proof, imposed on every regular patch of the finite basis-boundary union, have a common zero set covered by at most 3^(n-1) complex affine subspaces. Each such affine subspace contains the coefficient vector of at most one genuine physical member of F.

This is a complete conditional counting theorem. It does not establish finite-dimensional span for an arbitrary equal-data family and does not exclude two or more isolated members when the bound exceeds one. It supplies no distinct physical equal-data pair. Neither original alternative A nor original alternative B is claimed.

. Proof:
# Physical trace constraints and finite ambiguity

RH_MODE=RETHLAS_ONLY. This is a complete standalone scoped candidate under continuation_002.md. The controller's proposed trace seed is developed and checked here rather than assumed. All prior result files remain frozen. The original complete target is retained separately in ORIGINAL_STATEMENT.md; GLOBAL_COVERAGE.md records the distinction from this theorem.

## Definitions, hypotheses and dependency boundary

Use the exact k,d,p_d,D,G_D,U_D,W_D,F of the standalone statement. "C-infinity one-sided boundary" means that at every boundary point there is a smooth local graph with D on precisely one side. Such bounded domains are regular open: D=int(closure(D)). Their compact boundaries are embedded smooth hypersurfaces. No assumption of connectedness of D or its boundary is made.

The following standard analytic inputs are used with these exact scopes:

1. A distributional solution of (Delta+k^2)v=0 on an open subset of R^3 is smooth and real analytic there. On a connected open set, zero on a nonempty open subset implies zero throughout. For the analyticity assertion, multiply v(x) by exp(kt) in one additional real variable: the resulting distribution is harmonic; interior harmonic regularity and analyticity yield the assertion. It applies to complex functions by applying it to real and imaginary parts.
2. The physical smooth-obstacle Dirichlet solution with the smooth incident wave has smooth one-sided traces of every derivative on each compact smooth boundary patch. In particular, zero extension across its zero Dirichlet trace is continuous and belongs to H^1_loc, with first weak gradient equal to the exterior gradient on the exterior and zero inside the obstacle. The latter statement also follows directly by integration by parts in smooth graph charts; the potential first-derivative interface term is the field trace and is zero. W_D is not asserted globally H^1, since the incident wave does not decay.
3. An outgoing Helmholtz solution outside a ball has the uniform far-field expansion u^s(r theta)=exp(ikr)A(theta)/r+O(r^-2). If its full far field is zero, it is zero outside that ball (Rellich), hence zero throughout any connected open continuation domain. One direct proof of Rellich expands the solution on spheres in the complete spherical-harmonic basis. The outgoing condition removes the incoming Hankel coefficient in each mode; the vanishing far-field coefficient removes its outgoing coefficient. Equality for two physical fields therefore holds outside a ball containing their obstacles and in the unbounded component of their common exterior.
4. A continuous function smooth on both sides of a smooth hypersurface, with matching value and same-oriented normal derivative traces, has no surface term in its distributional Helmholtz operator. This follows by adding the two Green formulas; tangential derivatives agree when the common trace agrees. We use only the special case of a function with zero Dirichlet and normal derivative data extended by zero across a patch.

These are standard PDE and trace facts at the stated local level, not imported paper-specific theorems. The Cauchy consequence needed below is proved explicitly. The new affine algebra, topology, and trace counting are proved below. The inspected controller M3 report is scoped evidence for prior work, not a black-box premise: the support inclusion used here is re-established.

Native arXiv searches were made for split affine polynomial systems, finite-span inverse obstacles, regular smooth boundary patches, and Cauchy continuation; unrelated retrieved paper theorems are not imported. The full Stefanov–Uhlmann 2004 author manuscript was read for prior-art comparison, not used to prove this candidate. Its local small-volume theorem does not provide the finite-span hypothesis here. SOURCE_AUDIT.md records this boundary.

# lemma lem:local-cauchy

## statement
Let a smooth hypersurface patch divide a ball into two sides. Suppose v solves Helmholtz on one side, is smooth up to the patch, and has both zero value and zero normal derivative on the patch. After shrinking away from the edge of the patch, v vanishes on a nonempty one-sided open neighborhood. In particular, a physical U_D cannot have identically zero exterior normal derivative on a nonempty open patch of its boundary.

## proof
In a smaller ball meeting only the chosen patch, extend v by zero on the other side. The zero value and normal derivative make the interface terms in Green's formula vanish, so the extension solves (Delta+k^2)v=0 distributionally in this smaller ball. It is analytic by input 1. It vanishes on the other open half-ball and hence on the entire ball. This proves the first assertion without requiring that the hypersurface itself be analytic.

If v=U_D near a nonempty boundary patch and its normal derivative vanishes there, its Dirichlet trace is already zero. The preceding argument gives a nonempty exterior open subset on which U_D=0. Connectedness of G_D and input 1 make U_D zero throughout G_D. But U_D=p_d+O(|x|^-1) at infinity and |p_d|=1. That is impossible. Consequently the smooth normal derivative is not identically zero on any open boundary patch and is nonzero on some smaller open patch. The same argument applies to a Helmholtz field analytic through a hypersurface when both its Cauchy traces vanish there. ∎

# lemma lem:separating-boundary

## statement
If D and E are distinct admissible obstacles, there is a nonempty relatively open patch of either boundary(D) contained strictly in G_E, or of boundary(E) contained strictly in G_D.

## proof
Suppose both intersections boundary(D) intersect G_E and boundary(E) intersect G_D are empty. The connected open set G_E then avoids boundary(D). The complement of boundary(D) is the disjoint union D union G_D. Since G_E contains points near infinity and D is bounded, G_E meets G_D; connectedness forces G_E subset G_D. Interchanging D,E gives G_D subset G_E. Their closures as obstacles are the complements of these equal exteriors, so closure(D)=closure(E). Regular openness implies D=E, a contradiction.

Thus at least one of the stated intersections is nonempty. An intersection with the open set G_E or G_D is relatively open in its smooth boundary and contains a patch. If one obstacle is empty, the boundary of the other lies in its exterior R^3 and gives the assertion directly. Neither the obstacle nor its boundary was assumed connected. ∎

# lemma lem:finite-span-support

## statement
Choose finitely many physical zero extensions W_1,...,W_n which span every W_D in F. Put S=union_(i=1)^n boundary(D_i). Then boundary(D) subset S for every D in F.

## proof
If x belongs to boundary(D) but not S, choose a small connected ball about x avoiding S. Each W_i is either zero on the whole ball (if the ball lies inside D_i) or an analytic Helmholtz field there (if it lies in G_i). A linear combination W_D is therefore an analytic Helmholtz field on that ball. Its zero obstacle-side values form a nonempty open set. Analyticity makes W_D zero throughout the ball, including an exterior open set of D. Connectedness of G_D and the nonzero plane-wave asymptotic give the same contradiction as in local-cauchy. This proves the inclusion. ∎

# lemma lem:regular-patch-extraction

## statement
Let Sigma_1,...,Sigma_n be finitely many closed embedded smooth hypersurfaces. Let M be a smooth hypersurface and let P be a nonempty open patch of M contained in their union. P has a nonempty smaller patch with an ambient neighborhood B such that every Sigma_i either coincides in B with M or is absent from B. The same conclusion holds after restricting P to any given nonempty open subpatch.

## proof
Work on a small coordinate patch of M. Each A_i=P intersect Sigma_i is relatively closed. Its relative frontier is closed with empty interior: for a closed set A, an open subset contained in A is contained in int(A), so A minus int(A) contains no nonempty open set. A finite union of closed sets with empty interior cannot cover a nonempty open patch. This follows by choosing a smaller nonempty open set avoiding them one by one, or by the finite Baire argument.

Choose a point x outside all these frontiers. For each i, either x is in the relative interior of A_i, or x is outside A_i. Shrink a patch about x so it is respectively contained in or disjoint from each Sigma_i. At least one contains it because the original patch is covered by their union.

For a containing Sigma_i, the inclusion of one smooth two-dimensional patch in another embedded smooth two-dimensional surface implies local equality: their tangent spaces agree, and in a common graph chart their inclusion on an open projected set makes the graph functions equal. After shrinking a neighborhood about x, no additional sheet of either embedded hypersurface meets that neighborhood. For an absent Sigma_i, closedness supplies a neighborhood of x disjoint from it. Intersect finitely many such neighborhoods and shrink to a smooth graph ball B. All the asserted coincidences or absences hold throughout B.

This argument does not claim that all intersection sets are regular or have measure zero, nor that the complement of the finite union has finitely many components. A fat-Cantor contact set is harmless: its frontier is discarded while a nonempty open subpatch survives. ∎

## Regular patches of the fixed basis union

Call a graph neighborhood B a regular patch neighborhood for S if S intersect B is one smooth sheet, each basis boundary meeting B coincides with that sheet, and all other basis boundaries are absent. Choose a unit normal nu to the sheet and label its two sides plus and minus. All normal derivatives below use this same nu on both sides. They are not two different outward normals.

For every coefficient vector a in C^n, W_a=sum a_i W_i is smooth up to the sheet separately from each side, is continuous across it, and has traces
    w(a)=W_a|S,  p_+(a)=partial_nu W_a|plus,
    p_-(a)=partial_nu W_a|minus,  J(a)=p_+(a)-p_-(a).
At each fixed point of the patch these are complex linear forms in a. This is true because each basis extension is either smooth through the neighborhood, zero throughout it, or a smooth exterior solution extended by zero across the sheet. Arbitrary orientation choices do not affect the vanishing assertions.

# lemma lem:physical-trace-products

## statement
At every point of every regular patch of S, the coefficients of any genuine member W_D in the span satisfy
    J(a) w(a)=0,     J(a) p_+(a) p_-(a)=0.

## proof
Support inclusion puts boundary(D) in S. At the chosen point, if the point is outside boundary(D), W_D is either zero on a neighborhood or a smooth Helmholtz field on a neighborhood, so J=0. If the point belongs to boundary(D), local smoothness and equal dimension force boundary(D) to coincide with the regular sheet near the point. One-sidedness of D makes W_D zero on one side, with zero common trace. Thus w=0 and one of p_+,p_- is zero. Both displayed products vanish. This is a necessary condition for genuine physical fields; no sufficiency claim for arbitrary coefficients is made. ∎

# lemma lem:split-affine-constraints

## statement
Let H be a complex affine space of dimension m>=0, let r>=1, and let {P_alpha} be an arbitrary family, possibly infinite, of functions on H, each a product of at most r affine linear forms (constant forms allowed). The common zero set Z of all P_alpha is a union of at most r^m complex affine subspaces. Each subspace in this union satisfies every constraint identically. The empty set is allowed as a union of zero subspaces.

## proof
Induct on m, with the proof applied to any affine subspace that arises. If every P_alpha vanishes identically on H, then Z=H, giving one piece. This includes an empty constraint family.

Otherwise choose one P_beta which does not vanish identically on H. None of its factors can be identically zero on H. A constant nonzero factor contributes no zero set. Every nonconstant factor has a zero set which is a proper affine hyperplane. Hence the zero set of P_beta on H is a union of at most r proper affine hyperplanes; it may be empty if all factors are nonzero constants. For m=0 this latter case gives Z empty, finishing the base case.

For m>0, intersect the full constraint family with each of these at most r hyperplanes and apply the induction hypothesis there. A restriction remains a product of at most r affine forms, including possible zero or constant factors. Each branch produces at most r^(m-1) pieces; the total is at most r^m. Every resulting piece is in the common zero set of the full family. Conversely every common zero lies on one of the selected hyperplanes and hence on one of the pieces.

There is no infinite algorithm hidden here. On each branch a nontrivial split lowers affine dimension by one; the depth is at most m and branching at most r. If no constraint can be selected because all are identities on a branch, that entire affine subspace is a terminal piece. Thus the same induction handles infinitely many constraints without enumerating them or invoking an unproved finite-generation assertion. Duplicate or overlapping pieces only lower the cardinality needed for the cover. ∎

# lemma lem:normalization

## statement
If W_1,...,W_n is a basis chosen from F, each coefficient vector of a physical member W_D lies on
    H={a in C^n: sum a_i=1}.
The dimension of H is n-1 and n>=1.

## proof
Choose a ball containing the finitely many basis obstacles and the single obstacle D being considered. Equal far fields, the same incident wave, and Rellich imply that W_D and every W_i equal one common physical field U outside this ball. The representation W_D=sum a_i W_i gives U=(sum a_i)U there. The uniform asymptotic U=p_d+O(1/|x|) is nonzero sufficiently far away, so sum a_i=1. No uniform enclosing ball over the whole possibly infinite family is needed.

At least one W_D is nonzero by its incident asymptotic; hence n>=1. The one nonzero complex linear coefficient condition gives affine dimension n-1. A chosen basis makes the coefficient representation unique. ∎

# lemma lem:one-physical-member-per-affine-piece

## statement
Let L be a complex affine subspace of H on which all the trace-product constraints of physical-trace-products vanish identically at every point of every regular basis patch. Then L contains coefficient vectors of at most one distinct physical obstacle.

## proof
Suppose L contains coefficients of W_D and W_E for two distinct obstacles in F. By separating-boundary, after interchanging D and E there is a nonempty boundary patch of D strictly inside G_E. On a smaller patch A=partial_nu U_D is everywhere nonzero, by local-cauchy and continuity. Here nu is the outward normal of D. Support inclusion and regular-patch-extraction give a still smaller regular basis patch entirely inside G_E and with A nonzero.

On this patch choose the plus side to be G_D and the minus side to be D. The traces of W_D are
    w_D=0,   p_(D,+)=A,   p_(D,-)=0.
Because the whole neighborhood lies in G_E, W_E=U_E is analytic through it. Denote its common trace by w_E and its same-oriented normal derivative from either side by B.

Every point of the complex affine line
    W_t=(1-t)W_D+t W_E,  t in C,
has coefficients in L, whether or not W_t is itself a physical member. By the defining property of L it satisfies both product identities. Its traces at every point of our patch are
    w_t=t w_E,
    J_t=(1-t)A,
    p_(t,+)=(1-t)A+tB,
    p_(t,-)=tB.
Thus
    t(1-t)A w_E=0,
    t(1-t)AB[(1-t)A+tB]=0
as polynomial identities in t. Since A is nonzero, the first identity gives w_E=0. The coefficient of t in the second is A^2 B, so B=0.

Both Cauchy traces of U_E therefore vanish on this nonempty smooth patch lying strictly in its exterior. Lemma local-cauchy makes U_E zero on an open subset, and connectedness of G_E propagates the zero throughout the exterior. This contradicts its coefficient-one plane-wave asymptotic. Therefore such D,E cannot both lie in L.

This argument does not mistake an arbitrary algebraic coefficient path for physical obstacles. Only the endpoints are physical; the polynomial identities hold on the whole affine piece by construction, and that stronger algebraic fact forces the contradiction. ∎

# Exact hostile tests and boundary of the argument

## Quadratic-only failure and the cubic repair

For this explicitly auxiliary test, change incidence to F(x)=j_0(k|x|)=sin(k|x|)/(k|x|), entire at the origin. Let a=pi/k and b=2pi/k. The physical scattered field for either sound-soft ball B_a or B_b is zero, since F vanishes on both spheres. Their zero extensions are W_a=F for r>a and zero for r<=a, and W_b=F for r>b and zero for r<=b.

For every t in C, W_t=(1-t)W_a+tW_b vanishes on both source spheres. Hence W_t(Delta+k^2)W_t=0 as a measure identity for every t, exactly the old quadratic-only failure. At the outer sphere r=b take the normal in the increasing-r direction. Let C=F'(b)=1/b, which is nonzero. Then
    w_t=0,  p_+=C,  p_-=(1-t)C,  J=tC.
The new cubic expression is
    J p_+ p_-=t(1-t)C^3.
It vanishes only at t=0 or t=1. Thus the new condition excludes every spurious intermediate member of that affine line, precisely where the interior derivative jump remained. This is a verification of the repair mechanism in an auxiliary example, not a plane-wave counterexample.

## The affine bound and degenerate constraints

For H=C^m, the m equations z_j(z_j-1)(z_j-2)=0 have exactly 3^m common zeros. Thus the bound in split-affine-constraints is sharp at the pure algebraic level. An identically zero factor makes its product an identity and must not be split; a product of nonzero constants has empty zero set; repeated factors or repeated constraints create no additional branches. These cases are all included in the induction.

## Smooth intersections, local Sobolev scope and empty obstacle

Regular extraction uses a surviving open patch, not a global smooth stratification or a finite-cell assertion. Smooth surfaces may meet along fat-Cantor sets or surround infinitely many lenses; none is excluded by the proof. No global square-integrability of the plane-wave extension is assumed. Normal derivatives are taken from the same oriented direction on both sides. Empty obstacle membership is included by the separating-boundary argument; if it alone spans the family, n=1 and the bound is one.

## First unproved line toward the original target

No unsupported implication remains in the stated finite-span proof below. The first unresolved extension toward an unrestricted counting theorem is:
    original physical equal-data hypotheses => finite-dimensional span of {W_D}.
This hypothesis is not proved here. Even finite counting would not exclude isolated alternatives when the bound exceeds one. No claim of global uniqueness, a physical counterexample, optimal physical bound, or literature novelty is made.

## Reproducibility and fresh verification boundary

The proof is symbolic and uses no numerical computation. Check the dimension induction, separating patch, and pointwise polynomial coefficients directly. The independent geometry/Cauchy reconstruction is saved separately. Submit the entire standalone statement and this entire proof together to the native verifier; preserve the exact input JSON and actual response. A correct scoped response is not a final nonauthor certification or a verification of the original problem.

# theorem thm:finite-physical-span-finite-ambiguity

## statement
# Finite physical extension span implies finite ambiguity

Fix the original real k>0 and d in S^2 and the coefficient-one incident plane wave p_d(x)=exp(ik x·d) in R^3. An admissible obstacle D is a bounded open set with C-infinity one-sided boundary and connected exterior G_D=R^3\closure(D); D and its boundary need not be connected. The empty obstacle is allowed if it is included in this convention. Let U_D=p_d+u_D^s be its physical sound-soft Helmholtz total field, with outgoing Sommerfeld scattered part and full complex far field in a common normalization. Define the continuous zero extension W_D by W_D=U_D in G_D and W_D=0 on closure(D).

Let F be a nonempty family of distinct admissible obstacles with exactly the same full complex far field at these fixed k,d. Suppose
    n=dim_C span{W_D:D in F}<infinity.
The span is a space of actual complex-valued functions on R^3, or equivalently of their continuous H^1_loc representatives; no global H^1 condition on W_D is imposed. Then n>=1 and
    |F| <= 3^(n-1).

No common-exterior connectivity between pairs, finite number of cells in a boundary arrangement, uniform geometry, analytic boundary, graph representation, nesting, or nonvanishing boundary normal derivative everywhere is assumed.

More precisely, choose n members whose extensions form a basis and use coefficients a=(a_1,...,a_n). Every physical member has sum a_i=1. On the resulting (n-1)-dimensional complex affine hyperplane, the two pointwise trace-product constraints described in the proof, imposed on every regular patch of the finite basis-boundary union, have a common zero set covered by at most 3^(n-1) complex affine subspaces. Each such affine subspace contains the coefficient vector of at most one genuine physical member of F.

This is a complete conditional counting theorem. It does not establish finite-dimensional span for an arbitrary equal-data family and does not exclude two or more isolated members when the bound exceeds one. It supplies no distinct physical equal-data pair. Neither original alternative A nor original alternative B is claimed.

## proof
Choose a basis W_1,...,W_n from F. Lemma finite-span-support puts every candidate boundary inside their finite boundary union S. Lemma normalization places all genuine coefficient vectors on the complex affine hyperplane H of dimension n-1.

For every point of every regular patch of S, impose the two products in physical-trace-products. They are products of at most three complex affine forms on H. The full common zero set contains every genuine coefficient vector. Lemma split-affine-constraints covers this common zero set by at most 3^(n-1) affine subspaces, each satisfying every pointwise constraint identically. Lemma one-physical-member-per-affine-piece puts at most one genuine member in each such subspace. Consequently |F|<=3^(n-1).

The basis representation is unique. Distinct obstacles have distinct physical zero extensions: a nonempty open difference of two distinct regular-open domains has one extension zero and the other a nonzero physical field on an open set. Unique continuation excludes equality there. Thus counting coefficient vectors counts obstacles exactly. All additional hypotheses and all limits of the conclusion are as stated. ∎



Use AGENTS.md to verify the above proof for the statement.