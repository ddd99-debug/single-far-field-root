# Independent review of B2 and C2 exact hull/noncritical-boundary arguments

Terminal verdict: CHECKPOINT.

The selected scoped statements are supported by the reviewed proofs; no unsupported implication was identified within their explicit hypotheses. The original full-class problem remains unresolved. This is a nonauthor audit finding, not service or formal verification.

## Exact reviewed bytes and independence

Reviewed snapshots:

- B2_PROOF.md: SHA256 273e03ef5326092833a8e8ae6cb2b46f81722d4a6c8fc22d256c96a3cbccb72b.
- C2_PROOF.md: SHA256 64c7c648c40438e69df5488544241e53930992cbfa160ebb1271f116f4b6894d.

They are preserved under review_snapshot_0455/. Their code was separately copied and executed there. The reviewer had independently derived the elementary filled-hull topology and a sine-cube diagnostic before reading these drafts. That prior work is disclosed, and this review does NOT constitute independent acceptance of the reviewer's own sine diagnostic. B2/C2 agreeing with each other is not used as evidence of correctness.

## Hypotheses and exact conclusion

The antecedent is an ACTUAL original coefficient-one-plane total field U in the connected exterior of an original smooth obstacle D, and a bounded GLOBAL connected component V of its complex nonzero set. A selected small cavity or local nonzero component does not meet this antecedent. Neither proof asserts that such an actual V has been constructed.

The unconditional scoped conclusion is an exact rough enlargement whose connected exterior carries the restriction of the already actual field. Original-admissible smooth conversion is CONDITIONAL on smoothness of the complete new boundary; the sufficient noncriticality hypotheses are stated at every point of that complete boundary. They are not substituted for the original arbitrary smooth obstacle class.

## Reconstruction of topology and boundary trace

Let F=closure(D union V). The component of R3 minus F containing the entire far exterior is unique and open. Calling it H, its complement K contains both F and every bounded remaining complement component. Each remaining component is open inside K, while F is the closure of the open subset D union V of K. Hence K=closure(int K). This establishes the exact connected exterior of the regular-open filled obstacle, without assuming any artificial-boundary regularity.

The boundary of H lies in boundary(F), because a point in the open complement has a connected ball that cannot meet two different complement components, and an interior point of F cannot be approached from H. The finite-union boundary inclusion places boundary(F) in boundary(D) union boundary(V). A global nonzero component has U=0 at every boundary point lying inside G_D: otherwise a connected nonzero ball would put that point in the same component. The physical zero extension is zero on the old wall. Thus the complete new boundary has zero continuous trace, including retained old walls.

For a mixed pair of points on opposite sides of the new boundary, a first boundary point on their segment bounds the difference in the zero extension by the existing Lipschitz constant of the physical own-wall extension. This proves the claimed local Lipschitz property. C2's distance-cutoff proof of local H01 membership uses bounded gradients and |U|<=C distance to the whole boundary. The compact boundary layer has volume tending to zero; no collar-volume rate or Lipschitz boundary is assumed.

The field is restricted to a subset of its genuine physical exterior. It keeps the same incident coefficient, outgoing scattered field, and every far-field value. There is no independent Cauchy matching or evaluation through a solid. Smooth exterior uniqueness becomes available precisely when the new boundary meets the original smooth admissibility requirement.

## Reconstruction of the noncritical-frontier criterion

At a free frontier point with complex gradient nonzero, choose a real phase component f with nonzero gradient. Its implicit-function chart has two connected half-boxes where U is nonzero. At least one belongs to V. Both cannot belong to V because the unbounded complement approaches the point. The other belongs to the unbounded complement: its nonzero values and disjointness from V exclude closure(V), and connectedness identifies the correct complement component.

If U were nonzero at even one point of the middle sheet, a nonzero ball would join the two half-boxes, contradicting their belonging to different global components. Thus the whole middle sheet is a genuine common zero sheet, and is exactly the smooth one-sided local new boundary. This reasoning specifically uses separation by the GLOBAL component; it does not incorrectly turn every rank-two complex zero into a wall.

At an old-wall point with nonzero normal derivative, tubular coordinates give U(y,t)=t A(y,t) with A nonzero in a sufficiently small chart. The exterior half-box is zero-free. Since it meets the unbounded complement, it cannot meet V or closure(V), and is entirely in that complement. Thus the frontier agrees locally with the original smooth wall. Compactness of the whole frontier supplies the required complete collection of boundary charts.

The contrapositive is exact: failure of admissible smoothness for this canonical hull implies at least one critical point on its exposed frontier. A critical point by itself neither implies failure of smoothness nor realizes a bounded V.

## B2 comparison-origin extension

For a hypothetical original same-data pair, the filled union is built from the UNBOUNDED common exterior. Rellich equality is used only there. At a common-wall point with one nonzero physical normal derivative, its zero-free exterior collar excludes an exposed portion of the other wall in that collar. The connected collar then lies in the common unbounded exterior, so the hull boundary is that single old wall locally. A genuine switch of exposed walls consequently forces both physical normal derivatives to vanish. The proof does not confuse vanishing at a point or seam with zero Cauchy data on an open patch.

The two-ball crease example is purely geometric and expressly lacks the same-data hypothesis. It is used only to reject automatic smoothness of a union of smooth obstacles.

## Auxiliary exact models and computations

The B2 trigonometric witness is a coordinate permutation of the reviewer's independent sine construction. Its exact mode calculations were rerun successfully, but this report must not be counted as independent acceptance of the reviewer's own diagnostic. It is explicitly outside the physical fixed-plane class because of an unbounded nodal plane and outgoing decay.

C2's Bessel construction was checked independently. Its series is entire; the factorial recurrence gives the Bessel ODE for all coefficients, not merely the finitely tested coefficients. The copied script reproduces exact negative bounds for B(4):

    -70033949670936458554/1060424296697531390625
       <= B(4) <=
    -457738233143375546/6930877756193015625 < 0.

The alternating tail is decreasing beyond the truncation by the exact ratio 4/((m+1)(m+2)); the first positive zero therefore lies in (1,4). ODE uniqueness makes every positive zero simple, and analyticity makes the zero radii locally finite. The selected open cylinder minus its axis is a bounded global component with winding one. Its full zero set is the locally finite union of horizontal planes, circular cylinders and the axis. At sheet intersections the limiting tangent planes differ; a C1 surface cannot switch sheets. A connected compact boundaryless surface would consequently be an open-and-closed subset of one noncompact plane or cylinder, which is impossible. This is an auxiliary exact geometric obstruction and fails physical matching by its unbounded zero plane.

No floating-point scattering approximation or actual counterpair is certified by these computations.

## Source and scope boundaries

The exact historical physical regularity, outgoing decay/Rellich and direct uniqueness arguments in phase_075/tasks/B4/CARRYING_FOUNDATIONS.md were read; its hash is a628f01cab6fefeddb9d38bc2a651ab164d36bc1b0f923dc4f3ab0a423a2b04fa. B4/PROOF.md hash is 02ec90eaff48476561aaffd66c6f04d53fd749f7970d771a8af9fa6fa2514389. No inherited verifier verdict is a premise. The literal short path phase075 in B2 should be understood or corrected to the existing phase_075 directory for reproducibility.

First open arrow: use the ACTUAL coefficient-one-plane/outgoing condition to control the critical separator sufficiently to exclude an actual bounded global component or obtain a complete admissible smooth second zero wall. The present scoped proofs do neither unconditionally.
