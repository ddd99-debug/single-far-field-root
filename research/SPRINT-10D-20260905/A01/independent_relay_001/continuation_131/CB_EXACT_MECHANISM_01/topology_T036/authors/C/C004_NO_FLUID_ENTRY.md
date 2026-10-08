# C004 — complete first-crossing consequence for the C003 aperture

AUTHOR scoped candidate. Old finite-order/angle mechanism; exact current two-copy coverage is the new application. No global CB uniqueness or pair. No independent verification requested or inherited.

## Statement

Take the exact D,S,k,d,p and actual U,U_S in C003. Let D_2 be any lawful bounded smooth CB material. Suppose its connected own exterior G_2 has a finite partition into open fluid cells, whose complement in G_2 has empty interior (in particular a finite legitimate piecewise smooth or Lipschitz seam partition). On each cell,

    V=c_alpha U+d_alpha U_S,

with constant complex coefficients; each nonzero summand is evaluated only in its actual domain. No coefficient row normalization is assumed in bounded cells. Suppose the cell fields glue to V in H1_loc(G_2), weakly satisfying (Delta+k^2)V=0 everywhere in G_2, including every seam/edge, and V=U outside a ball. Then

    G_2 subset G_D,     D subset closure(D_2),     V=U on all G_2.

Thus this two-copy transplant cannot expose any part of the old material as fluid. If also V has zero trace on the whole new wall, it is simply the unchanged U restricted to a smaller exterior with a complete second zero wall. That remaining possibility is not excluded here. In particular the theorem does not assert D_2=D or CB uniqueness.

## Dependencies and exact analytic steps

1. The explicit aperture geometry, complete hidden/unbounded component description, and normal-angle computation of C003. The only old nontrivial PDE input in that computation is C033's full finite-boundary-order lemma and its two-plane leading-harmonic-polynomial consequence, read in the full C076 and C077 proof appendices. The local consequence is valid on a bounded common component because its proof uses actual common jets, not far-field continuation.
2. Weak Helmholtz solutions are analytic locally: exp(kt)V(x) is weakly harmonic in one additional variable; the harmonic interior regularity/mean-value proof yields smoothness and analyticity. On a connected domain a zero open set then propagates by overlapping balls.
3. No finite-mode truncation, symmetry of an actual field, nonresonance or free normal density enters.

## Proof

First V is analytic on connected G_2 and cannot vanish on any nonempty open subset: otherwise it vanishes on all G_2, contradicting its equality with U=p+O(1/r) near infinity.

There is no point of G_2 in D intersect S D. Otherwise an open ball there meets a cell interior in an open set. Neither summand is available on that set, so both coefficients must be zero, making V zero on an open set. This is impossible. Openness also shows G_2 misses closure(D intersect S D).

For this exact geometry,

    closure(D intersect S D)=closure(D) intersect closure(S D).    (4.1)

To check the only nonautomatic cases, if a point belongs to one material interior and the other smooth boundary, the latter has an interior half-neighborhood remaining in the first material. If it belongs to both boundaries, C003 computes that the two gradients are independent on each of their only two intersection circles. The smooth map (F0,F1,t) is a local coordinate chart, and its quadrant F0<0,F1<0 supplies intersection-material points approaching the contact. These prove (4.1); no arbitrary closed-set intersection identity is presumed.

Consequently every point of partial D lying in G_2 lies in the OPEN G_(S D). The complementary-wall/trace-only loophole in C002 is unavailable; an intersection-circle point would have nearby true material of both copies.

Assume now that G_2 contains a point in D. Join it to a far point by a path in connected open G_2. Follow the path from the far end to its first meeting q with closure(D). Then q belongs to partial D intersect G_2, and the preceding part of the path is in G_D. A small boundary ball B at q can be chosen inside G_2 intersect G_(S D), with connected original-fluid half B_e and material half B_i. On the component of G_2 intersect G_D reached from infinity, V-U is analytic and zero near infinity; hence V=U there. The connected B_e meets that component along the approaching path, so V=U on B_e.

The nonempty B_i meets a cell in a nonempty open set. On that set U is unavailable; hence V=gamma U_S for a constant gamma. Gamma cannot be zero, by nontriviality of V. Both V and gamma U_S are genuine analytic Helmholtz solutions on all of B. Their equality on this interior open set therefore gives V=gamma U_S throughout B. On B_e it follows that U=gamma U_S.

B_e lies in a component of G_D intersect G_(S D). C003 proves constant linear independence on BOTH such components, using their actual tied inner/outer wall curves. Equality on B_e propagates only in that component, and contradicts that component's explicit angle calculation. This argument does not connect the hidden component to infinity.

Thus G_2 contains no original material point. It contains no original boundary point either, since an open neighborhood of such a point contains original material. Therefore G_2 subset G_D. Its connectedness now permits continuation of V-U=0 from infinity throughout G_2, proving V=U. Taking complements gives closure(D) subset closure(D_2), and in particular the asserted material inclusion. (For regular-open smooth materials this also gives D subset D_2; the weaker displayed inclusion suffices.)

No cell adjacency graph, global coefficient constancy, incomplete surface-density cutoff or guessed seam-edge regularity was used. Full weak seam/edge closure was an explicit necessary antecedent. QED within the scoped author argument.

## Remaining arrow and terminal limitation

For this explicit aperture the recombination route is reduced to a complete second zero wall of the SAME actual U enclosing D. No such wall is constructed or excluded. For general J036 the first still-unpaid mechanism is a geometry with an actual proportional hidden-component germ that survives all its boundary edges and completes to a different lawful wall. C004 does not address such other geometries.

Correctness status: complete author proof, subject to independent reconstruction. Firstness: OLD METHOD / scoped application, worldwide and corpus novelty UNKNOWN. Physical state increment: exact obstruction for this finite CB two-copy test; no new matched state. Acceptance: NOT_SUBMITTED. CB/SC terminal status: UNRESOLVED.
