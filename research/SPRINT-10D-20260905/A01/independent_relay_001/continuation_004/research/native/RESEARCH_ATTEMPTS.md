# Continuation 004: full physical boundary research

The original problem, k,d, incident amplitude, complete Dirichlet boundary, outgoing condition and full complex data are unchanged. This round did not repeat the initial phase/eigenspace deduction or the continuation003 scalar source/operator countertests. It used the actual pointwise traces of two physical fields and their smooth boundary jets.

## 1. Exposed contact and the rational-angle route

Attempted implication: a distinct physical equal-data pair cannot have compatible complete smooth zero boundaries.

The initial direct screen compared the fields on the unbounded common exterior. This equality gives equality of every boundary derivative at an exposed common point. Boundary finite order was justified using a harmonic lift into R4, normal-coordinate reflection and the exact Lipschitz divergence-form SUCP theorem of Garofalo–Lin. A nonzero first homogeneous Taylor term is harmonic. Its zero tangent planes force a rational angle by two odd reflections, with denominator at most the vanishing order. Compactness of the fixed reference boundary bounds that denominator uniformly over comparison obstacles.

The fragile tangency step was tested independently. The resulting smooth-division argument works even for infinitely flat departures supported in arbitrarily narrow cusps: divide one field by its boundary defining graph; the quotient composed with the departing second graph vanishes on an open set approaching the contact, so every derivative of that composition vanishes at the contact. The first harmonic term would then contain a squared tangent factor, which is impossible. No analytic-boundary assumption or nonvanishing normal derivative was inserted.

Consequences: exposed tangencies give identical obstacle germs, exposed common patches propagate to entire connected boundary components, and exposed transverse intersections are finitely many closed curves at fixed allowed rational angles. This is a new constraint on actual original physical pairs. The complete candidate and fresh native report are in `exposed_geometry_v1/`.

First failed global extension: compact closed constant-angle curves do not contradict smooth geometry. Two unit balls at center distance sqrt(2) meet on an exposed orthogonal circle. This example tests geometry only; their far fields are not asserted equal.

## 2. Filled union and exact smoothing test

Attempted implication: turn any distinct pair into an admissible smooth nested pair and then attack a complete extra zero surface.

Let E be the unbounded common exterior and fill all other components, D*=R3\closure(E). If there are no exposed transverse crossings, the contact result makes every point of ∂E a smooth one-sided boundary point. Then D* is an original-class obstacle containing both original obstacles, and the common field satisfies the full physical boundary condition on ∂D*. A distinct pair therefore yields a distinct nested pair. This handles hidden chambers without assuming field equality there.

At exposed crossings, the same construction is physically exact but has Lipschitz corners. The assertion that D* is C∞ is false. A new physical obstruction shows why this cannot be fixed by attached rounding: any smooth equal-data obstacle containing both originals must strictly enclose every connected boundary component crossed by the other obstacle. Any contact with such a component would propagate to the entire component and conflict with the other obstacle's transverse crossing. The full pointwise condition, rather than the size of a far-field perturbation, rules out the proposed repair.

A strict nested pair must supply an entire new connected zero-boundary component at positive distance in the smaller obstacle's physical exterior. Its filled bounded side may enclose obstacle material. Thus the task is not automatically reduced to a zero domain compactly contained in a free ball, which is the setting of some staged exclusions.

The complete reduction, including the entire prerequisite proof, is the fresh verifier input in `global_reduction_v1/`.

## 3. Intersection and continuation alternatives

Intersection proposes gluing U1 on G1 to U2 on G2. Rellich supplies agreement on E only. Agreement on any bounded component of G1∩G2 is a separate missing step, not a false statement proved by this round. Even if that agreement is supplied, a transverse intersection retains a corner and can have additional regular-open issues at hidden contacts.

Recombining known transverse zero sheets does not produce a smooth rounding: a C1 surface cannot switch between distinct tangent planes. An exact entire auxiliary field already has a closed sphere/plane crossing with no further local zero sheet, so single-valued analytic continuation is insufficient. The independent formula and proof are in `contact_helper/CROSSING_ESCAPE_ATTEMPT.md`.

The parent also constructed the entire field sin(kz/sqrt(2)) J1(kρ/sqrt(2)) exp(iφ), whose plane/cylinder zero sheets meet in a closed orthogonal order-two critical circle and whose phase winds once on nearby parallel circles. Its parameter is certified by exact rational series signs in `bessel_loop_test.py` and `bessel_loop_test.json`; the actual execution result is saved in `bessel_execution_raw.json`. It is not a physical total field: it vanishes on an unbounded axis, contrary to a coefficient-one plane wave plus an O(1/r) outgoing field. Neither auxiliary construction is offered as an original counterexample.

A final independent local test examines whether rational crossings of two smooth one-sided fields force analytic continuation across their common boundary. Its complete candidate is preserved separately in the helper output. It is not a dependency of either principal native-verified result.

## First open arrow for the original goal

The complete fixed-plane-wave boundary and radiation equations, together with the new exact geometric reduction, imply absence of a distinct admissible equal-data pair—or permit an exact realization of one of the surviving geometries.

The surviving alternatives are a complete separated zero-boundary component (possibly enclosing obstacle material), and replacement through finitely many closed rational-angle crossing curves. Proving local contact rigidity, producing a nonsmooth filled union, or exhibiting an auxiliary field does not discharge this one original-goal arrow.
