# Exact classification of static selections on two true physical domains

Author research; no verifier run by R1. RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. This is a conditional classification of candidates built from a hypothetical original same-data pair. It is not a classification or exclusion of all original pairs.

## Objects and hypotheses

Fix the original k>0, d in S^2 and p(x)=exp(ik x dot d), with coefficient one. Let D_1,D_2 be original admissible bounded open obstacles with one-sided C-infinity boundary and connected exteriors G_j=R^3 minus closure(D_j). Let U_j=p+u_j^s be their actual sound-soft fields. Assume their full complex far fields agree. Write E for the unbounded component of G_1 intersect G_2. Thus U_1=U_2 on E. No equality is assumed on a bounded component H of G_1 intersect G_2.

Let A be a separately specified bounded open set with one-sided C-infinity boundary and connected exterior G=R^3 minus closure(A). Require the true-domain cover

    G subset G_1 union G_2.                                      (COVER)

Equivalently closure(D_1) intersect closure(D_2) is contained in closure(A). This condition is a scope hypothesis for the static selection operation, not a property of every arbitrary new obstacle. No field is assigned inside an original obstacle unless the other actual field is defined there.

Put O_j=G intersect G_j. For j in {1,2}, write ell=3-j. A connected component C of O_j is called **forced** if either

1. C is unbounded; or
2. C meets the actual open original material D_ell.

Let V_j be the union of forced components of O_j. A large ball contains all three obstacles. Its exterior belongs to O_1 intersect O_2, and each O_j therefore has exactly one unbounded component.

For every component H of the original common fluid G_1 intersect G_2, call H an agreement component if U_1=U_2 identically on H. Let Q be the union of all agreement components. In particular E subset Q. The complementary common-fluid components will be called disagreement components; on each of them U_1-U_2 is not identically zero. This definition does not assert pointwise inequality everywhere on such a component.

A **static true-field selection** is a C^2 function F on G satisfying (Delta+k^2)F=0 and, for almost every x in G, equal to one of the available U_j(x), with availability requiring x in G_j. This class contains every finite spatial piecewise selection that becomes a genuine smooth source-free candidate. The sufficiency construction below gives a canonical selection on two possibly disconnected sets. It does not assert that the boundaries of those selection sets admit a finite smooth cell decomposition.

## Basic analytic dependency

Every C^2 Helmholtz solution on a Euclidean domain is real analytic in its interior. One direct proof lifts f(x) to exp(kt)f(x), harmonic in the extra real variable t. The Poisson formula on a ball has an analytic kernel at every interior point; differentiating its convergent local expansion proves interior analyticity of the harmonic lift, hence of f. Apply this separately to real and imaginary parts. The identity theorem along a chain of overlapping balls then says that two Helmholtz solutions agreeing on a nonempty open subset of a connected domain agree throughout that domain.

The physical smooth fields extend smoothly to their original one-sided boundaries; on any fixed bounded portion of closure(G_j), each derivative is bounded. These are the usual local regularity properties of the smooth sound-soft direct problem, and are the only boundary regularity properties used below. E equality is the usual same-far-field consequence: the outgoing difference has zero spherical-harmonic outgoing coefficients outside a ball, hence is zero there, and the preceding identity continuation propagates it through E. No equality in another common-fluid component follows.

## Lemma 1: private wall points force an open material patch

### Statement

For a component C of O_j, the following are equivalent:

    C meets R^3 minus G_ell;       C meets D_ell.

Consequently, a component that does not meet D_ell is contained in G_ell, and is contained in exactly one component of O_ell.

### Proof

Only the first implication needs proof. A point x in C outside G_ell belongs to closure(D_ell). If x belongs to D_ell there is nothing to prove. Otherwise x belongs to partial D_ell. Since C is open, it contains a ball about x. The one-sided smooth boundary of D_ell has material points, indeed a nonempty open material half-neighborhood, inside every sufficiently small such ball. Therefore C intersects D_ell in a nonempty open set. The containment conclusion follows by negation and connectedness. Components of the open Euclidean set O_j are open and path connected. This argument is why a point lying on the other original wall may not be dismissed as a negligible exception. QED.

## Lemma 2: forced components cover the candidate exterior

### Statement

    V_1 union V_2 = G.                                         (FC)

Every non-forced component C of O_j is bounded, is contained in exactly one component C' of O_ell, and C' is forced. It has no other opposite-label neighbor in the component-overlap graph.

### Proof

Let x in G. If only one true domain contains x, Lemma 1 makes its component forced. Otherwise let C_j be the component of O_j containing x. Suppose neither C_1 nor C_2 is forced. By Lemma 1, C_1 is contained in G_2 and hence in C_2, while C_2 is contained in C_1. Thus C_1=C_2=:C.

This nonempty set is open in G. It is also closed in G: it is a connected component, hence relatively closed, in each O_j; and G=O_1 union O_2. Equivalently its complement is the union of the two relatively open sets O_j minus C. Connectedness gives C=G. This is impossible because C was a bounded non-forced component whereas G contains the exterior of a large ball. Thus x belongs to at least one V_j.

If C is non-forced, Lemma 1 places it inside one opposite component C'. If C' were also non-forced, the same argument would give C=C'=G, again impossible. The asserted unique neighbor follows from containment. QED.

## Lemma 3: analytic forcing eliminates label freedom

### Statement

Every static true-field selection F satisfies

    F=U_j on V_j, j=1,2.                                     (FORCE)

In particular such a field, if it exists, is unique. Its existence as a C^2 source-free selection is equivalent to

    V_1 intersect V_2 subset Q.                              (MATCH)

Equivalently, whenever opposite forced components overlap in a nonempty open part of an original common-fluid component H, the actual fields agree on all of that original H, including any part later filled by A.

### Proof

If C is forced by meeting D_ell, the open nonempty set C intersect D_ell admits only U_j. Almost-everywhere selection therefore gives F=U_j there; continuity makes the equality pointwise. Interior identity continuation gives equality on all of C.

On the unbounded component of O_j, both true fields agree outside a sufficiently large ball. Any selection equals that common field there almost everywhere, hence pointwise. Identity continuation gives equality on the entire unbounded component. This proves FORCE.

If F exists, FORCE gives U_1=U_2 on V_1 intersect V_2. Any nonempty intersection with an original component H is open in H; identity continuation makes H an agreement component. Thus MATCH is necessary.

Conversely assume MATCH. Define F=U_j on V_j. Lemma 2 gives an open cover, and MATCH makes the definitions agree on its overlap. Around each x in G, one V_j contains a neighborhood of x, so F is locally the actual smooth Helmholtz solution U_j. It is consequently a globally C-infinity, source-free selection. Since V_1 union V_2=G, FORCE also proves uniqueness. This is open-cover gluing, with no unexamined artificial seam and no partition-of-unity coefficient. QED.

## Lemma 4: exact shape of the positive-material escape

### Statement

Assume MATCH. Let H be an original disagreement component and let K be a connected component of G intersect H. Then exactly one j satisfies K subset V_j. Writing ell=3-j, one has:

1. K is a bounded non-forced connected component of O_ell=G intersect G_ell.
2. K is contained in one forced component of O_j.
3. partial K intersect G is nonempty and is contained in partial D_ell intersect G_j. It contains a relatively open smooth old-wall patch through which the retained fluid continues into the original material D_ell using U_j.
4. closure(K) intersect partial D_j is contained in closure(A).

Thus a positive-volume separator evades the mismatch exactly by cutting every rejected-branch route from K to infinity or to original material D_j. It may leave a globally connected exterior because paths can leave K through the other original wall and continue using the selected actual field. No assertion is made that such a separator has the required zero trace.

### Proof

By MATCH the open sets K intersect V_1 and K intersect V_2 are disjoint. By Lemma 2 they cover connected K. Exactly one is all of K, say K subset V_j.

For x in K let C_ell be its O_ell component. This component is not forced, since otherwise x would also belong to V_ell. Lemma 1 places C_ell in G_j. It is connected, intersects H, and is contained in the original common fluid, so it lies in H. Consequently C_ell subset K. Conversely K is connected and contained in O_ell, so K subset C_ell. They are equal. Lemma 2 supplies boundedness and the single forced opposite component.

If y in partial K intersect G belonged to G_ell, relative closedness of the component K in O_ell would place y in K, a contradiction. Thus y lies on partial D_ell. COVER gives y in G_j. If partial K intersect G were empty, K would be a nonempty relatively clopen subset of connected G, contrary to boundedness. Choose such a y. A small ball about y lies in G intersect G_j. One-sided smoothness of partial D_ell makes its exterior half-ball connected; because it meets K, that half-ball belongs to K. Its wall is the stated open mouth patch, and its opposite side lies in D_ell.

Finally suppose y in closure(K) intersect partial D_j lay in G. COVER would put y in G_ell, hence in O_ell. Relative closedness of K in O_ell would then put y in K subset G_j, contradicting y in partial D_j. Hence y lies in closure(A). QED.

## Lemma 5: complete boundary trace and complete physical source

### Statement

Assume MATCH and let F be the field of Lemma 3. Set

    S_j = partial A intersect closure(V_j).

Then S_1 union S_2=partial A, S_j subset closure(G_j), and F extends smoothly to partial A. Its full Dirichlet trace is zero if and only if

    U_j=0 on every point of S_j, j=1,2.                       (WALL)

When WALL holds, define the whole-space zero extension W_A=1_G F and use the outward material normal nu_A. Then, as distributions on R^3,

    (Delta+k^2)W_A = (partial_nu_A F) delta_(partial A).      (SOURCE-A)

For the original zero extensions W_j=1_(G_j) U_j,

    (Delta+k^2)(W_A-W_j)
      = (partial_nu_A F) delta_(partial A)
        - (partial_nu_j U_j) delta_(partial D_j).            (SOURCE-DIFF)

All original walls, all new material faces, and their actual normal sources are present in this identity. A physical wall does not require vanishing normal derivative.

### Proof

Every point of partial A is approached from G. Passing to a subsequence of a sequence and using the two-set cover proves S_1 union S_2=partial A. The other containment follows from V_j subset G_j.

On each fixed bounded neighborhood of partial A, all derivatives of both U_j on their true domains are bounded up to their original walls. The locally defined derivatives of F are derivatives of one of these U_j, so have the same uniform bounds. A smooth exterior half-neighborhood at each point of partial A has a bounded-length local path connection. Applying the next-derivative bound along such paths shows that every derivative of F has a unique continuous one-sided limit. This proves smooth extension up to the smooth wall. At a point in S_j its trace equals the corresponding limit of U_j. Therefore the trace vanishes exactly under WALL, including every meeting point of differently supplied wall portions.

For a compactly supported smooth test function phi, Green's identity in G gives

    <(Delta+k^2)W_A,phi>
      = integral_G F(Delta+k^2)phi
      = integral_(partial A) (partial_nu_A F) phi,

because the outward fluid normal is -nu_A and F=0 on partial A. This proves SOURCE-A. The same calculation gives the original sources and subtraction proves SOURCE-DIFF. Compact test support removes an infinity boundary term. Smoothness and the global field prevent additional artificial interface or edge distributions. QED.

### What SOURCE-DIFF permits and forbids

On a retained open physical face with F=U_j and coincident one-sided material orientation, the normal density is the actual q_j=partial_nu_j U_j. It is not set to zero. On a new face inside the common fluid it is the actual normal derivative of the selected branch, and WALL requires only its value trace to vanish.

If an old wall patch is now inside G, COVER guarantees that the other actual field is defined on a full neighborhood of it. If U_j is still used on an adjacent open exterior collar, matching with the field across the old wall forces an actual analytic continuation: the value is zero there and the normal derivatives agree. In a decomposition that zero-extends the old exterior piece, its old surface source is canceled by the opposite contribution of this genuine interior continuation. If U_j is not used on that collar, the other field replaces a full neighborhood. Neither case is deletion of a nonzero source while holding the full old field fixed. SOURCE-DIFF records the entire change globally.

## Main theorem: necessary and sufficient classification, with exact scope

### Statement

Under the Objects and hypotheses above, a physical sound-soft field for A can be obtained as a static true-field selection from the two actual U_j if and only if MATCH and WALL both hold. If they hold, the selected field is unique, equals U_j on V_j, has exactly the original coefficient-one incident field p and the same full complex far field as D_1,D_2, and obeys SOURCE-A and SOURCE-DIFF. Every retained disagreement component obeys the containment-leaf classification of Lemma 4.

The criterion applies to every finite spatial selection within the stated true-domain cover. Its sufficiency produces a genuine physical field without needing a chosen smooth artificial partition. It makes no finite-component assertion about intersections of arbitrary smooth boundaries. It neither constructs A nor asserts that an arbitrary hypothetical original pair admits a new nonendpoint A satisfying COVER, MATCH and WALL.

### Proof

Any physical selected field is a smooth homogeneous field, so Lemma 3 gives MATCH, uniqueness and FORCE. Its zero material trace gives WALL by Lemma 5.

Conversely MATCH supplies the globally smooth homogeneous selected F. WALL makes its full trace on the entire smooth one-sided boundary of A zero. Outside a sufficiently large ball both V_j contain the exterior and F=U_1=U_2. Hence F-p equals the actual outgoing u_1^s there; it is homogeneous throughout G and satisfies the same Sommerfeld radiation condition. Thus F is the physical sound-soft solution for A, by the uniqueness of the exterior direct problem. Its far field and its incident coefficient are exactly those of U_1. Lemmas 4 and 5 give the remaining conclusions. QED.

## Dependencies, first unsupported arrow, and reproducibility

The new proof is Lemmas 1-4 plus their global classification use. It is not the old local seam jump formula, a constant-mixture argument, or a Boolean one-field weighting. Standard local analyticity/identity continuation, smooth direct-problem regularity, same-data equality on E, and direct exterior uniqueness are the explicit foundational dependencies. No theorem returned by the searches is used as a new external black box; none was close enough to replace the direct proof.

The first unsupported physical arrow is:

    hypothetical original pair
      -> a nonendpoint admissible A satisfying COVER, MATCH and WALL,
         or an intrinsic contradiction excluding every such original pair.

In particular the established classification is not a reduction of the original conjecture to exclusion of this candidate class. The original endpoints A=D_1 and A=D_2 satisfy the criterion; merely recovering either endpoint is no new pair.

Reproduce by reading the proof in order. HOSTILE_TEST.md supplies an exact positive-volume local Helmholtz escape and names its missing physical hypotheses. exact_checks.py gives an exhaustive finite-cover sanity check and exact symbolic coefficient/wall checks; these are diagnostics supporting, not replacing, the proof.
