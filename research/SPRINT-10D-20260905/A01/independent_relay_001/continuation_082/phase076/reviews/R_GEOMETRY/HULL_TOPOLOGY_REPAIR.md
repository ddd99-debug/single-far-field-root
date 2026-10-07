# Sharpened independent filled-hull topology

This strengthens the conditional conversion in FIRST_ROUND_ARGUMENT.md. The earlier statement is valid but carries an unnecessary explicit exterior-equality hypothesis. No current C082 author proof has been read to obtain this sharpening.

## Exact statement

Let D be an original admissible obstacle, U its physical total field, and V a bounded global component of {U!=0} in G_D. Set

    A=D union V,
    K=closure(A)=closure(D) union closure(V),
    O=R3 minus K,
    H=the unbounded component of O,
    D_star=R3 minus closure(H).

Then D_star is bounded open and regular open, contains D union V, and has connected exterior EXACTLY H. Its boundary is contained in boundary(D) union boundary(V), and the restriction of U to H has zero continuous boundary trace and the unchanged coefficient-one-plane plus outgoing decomposition.

Thus the geometric hypothesis still needed for an original-admissible second obstacle is a compact smooth one-sided boundary. Connected exterior and the equality G_Dstar=H need not be added separately.

## Proof of regularity identities

For any open A, the set O=R3 minus closure(A) is regular open, meaning int(closure(O))=O. Indeed A subset int(closure(A)) subset closure(A), so closure(int(closure(A)))=closure(A). Taking complements and interior/closure identities proves int(closure(O))=O directly.

Every connected component H of a regular-open set O is regular open. First int(closure(H)) subset int(closure(O))=O. For x in int(closure(H)), choose a connected open ball B about x contained in O. It intersects H because x belongs to closure(H). Hence B is contained in the same component H, and x belongs to H. The opposite inclusion H subset int(closure(H)) holds because H is open.

Therefore

    G_Dstar=R3 minus closure(R3 minus closure(H))
           =int(closure(H))=H.

Likewise D_star is regular open because it is the complement of the closure of an open set. Outside a sufficiently large ball, K is absent and all points lie in H; hence D_star is bounded. A is open and disjoint from H, so every point of A has a ball disjoint from H and lies outside closure(H); thus A subset D_star. In particular D_star differs from D because V is nonempty and lies in G_D.

## Boundary and physical trace

As H is regular open,

    boundary(D_star)=boundary(H).

A point on boundary(H) lies on boundary(K): a point outside K has an open connected ball in O, which, if it meets H, is wholly in H; a point in interior(K) cannot be approached from H. Since K is the finite union of closure(D) and closure(V), boundary(K) subset boundary(D) union boundary(V).

The zero extension of U over D is continuous on all of R3 locally (original smooth wall). It is zero on boundary(D), and is also zero on boundary(V): otherwise continuity and a small connected nonzero ball would put a purported boundary point inside the same global nonzero component. Since H subset G_D, restriction preserves Helmholtz, the actual incident coefficient, and outgoing scattering. Thus its whole trace on boundary(D_star) is zero.

If boundary(D_star) is a C-infinity embedded hypersurface, regular openness ensures the obstacle occupies precisely one local side: a local graph has two connected complementary sides; any side must belong either to D_star or its exterior. Both sides in D_star would put the graph into int(closure(D_star))=D_star, impossible for a boundary point; both in its exterior would similarly contradict regular openness of H. Thus the one-sided condition follows as well. Under this smoothness hypothesis, exterior Dirichlet uniqueness makes U|H the actual field for D_star with exactly unchanged far field.

## Scope and first open arrow

No regularity of boundary(V), finite perimeter, finite topology, or connectedness of D was used. All swallowed pockets are retained by the unbounded-component construction. This removes an avoidable topological side condition; it does not establish smoothness of the outer hull. The first open arrow is precisely the missing physical implication from actual V to a smooth whole filled-hull boundary (or another complete admissible zero wall). The sine-cube diagnostic shows that this implication is false for general entire Helmholtz fields even with two phases and winding.

This is self-authored and requires separate review. It does not inherit a service verdict.
