# C009 — exposed-root choice without a generic-position assumption

AUTHOR_RESEARCH / CHECKPOINT. This closes the root-selection qualification
in C008 for a SYMMETRIC two-obstacle finite-step statement. It does not assert
that a prescribed buried member has an exposed root.

## Geometric lemma

For any two nonempty bounded one-sided smooth materials D_1,D_2, at least
one member has a relatively open smooth boundary patch with an outward
half-neighborhood entirely in the unbounded common fluid E_infinity.

Proof. Choose any unit vector v and a point x attaining the maximum M of
v.x on the compact union of the two closures. If only one closure contains
x, compactness separates the other from a neighborhood of x. The attaining
smooth wall has outward normal v and its fluid side above the local graph
connects vertically to v.x>M, hence to infinity. It supplies the patch.

If both closures contain x, both smooth outward normals are v: their
materials lie below the common supporting plane. In one sufficiently small
cylinder they are graphs t=f_1(y),t=f_2(y) with material sides below them.
The common local fluid t>max(f_1,f_2) is connected, and every such point
can rise vertically above M without re-entering either local graph. Choose
the cylinder to extend to a height>M while its vertical lines stay in the
graph neighborhoods below that height; globally above M there is no material.
Thus this local common-fluid region belongs to E_infinity.

If f_1>f_2 anywhere on the small horizontal disk, that strict inequality
holds on an open subdisk and the first wall there has an outward fluid
half-neighborhood in E_infinity. If f_2>f_1, use the second wall. If neither
strict set is nonempty, the graphs coincide and their common outward
half-neighborhood supplies the patch. No perturbation, analytic boundary,
generic intersection or hypothetical equality of data was used. QED.

## Which obstacle is changed

Select this member as D and the other as B, THEN define F=F_D-F_B and its
actual response Z. Interchanging labels does not change ||F||^2. The actual
sign calculation applies to either choice. The root arc is a path entirely
in the open connected E_infinity, apart from its short terminal attachment
inside D. The remote ball, its complete small neighborhood and every fluid
cutoff neighborhood can be chosen outside both solids. It may detour through
the nonvanishing far box in C007. Consequently every physical evaluation
needed by the construction is in genuine common fluid.

The precise combined theorem is therefore: for ANY nonzero-residual CB
pair, at least ONE member admits the complete same-topology connected
finite decrease. It is not 'the prescribed labelled D_1 always has an
exposed root'. This symmetric theorem is the current integrated claim.

## Actual root and retained topology

At the chosen root flatten the old wall smoothly to a half-space, choosing
the arc initially normal to it. A circular positive delta tube overlaps
the old material through an attachment disk. Round its plane/cylinder corner
outward using a smooth monotone quarter-profile, constant on the old wall
outside a disk of radius O(delta) and cylindrical outside a root box of size
O(delta). A fixed smooth profile rescaled by delta supplies each positive
geometry. Undo the boundary chart. The ball attachment is identical in its
normal chart. The rounding remains in an O(delta) neighborhood of the old
wall/tube union and creates no extra cavity or handle.

The fluid cutoff for this root is supported in that actual collar. Since
the old DETACHED field is smooth and zero on the old wall, |u_0|<=C t there;
the O(delta^-1) cutoff derivative therefore produces a bounded function on
a shrinking collar. Its H1 norm is O(sqrt(delta)) or smaller, precisely the
bound used in C006. No source or normal derivative from the unchanged wall
is imposed on the new curved root.

Attaching one ball to one existing connected material by this single
1-handle is boundary connected sum with a 3-ball. Cutting the handle at its
middle disk and retracting the ball/remaining half-handle back along the
collar gives the standard diffeomorphism type of the original material.
Thus no pre-existing handles/knots are assumed absent, and an initially
simply connected material remains so. Boundary connectivity, smooth
one-sidedness and connected exterior are retained as in C006.

The witness is chosen with positive distance from the fixed arc and all
new compact pieces. If it lies in active material it is automatically
retained; if it lies only in the other material, the entire common-fluid
construction avoids it. Thus no diagonal shortcut occurs.

## Consequence and limit of this repair

This removes the open exposed-root selection question from C008 for the
symmetric finite-step theorem. It does NOT remove C004's layer-containment
gap, C006's cumulative cost gap or C007's possibility of stalling. The first
terminal arrow remains nonsummable actual gain with controlled global
geometry. No independent review, fresh service verdict or formalization
is supplied by this author addendum.
