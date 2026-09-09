# Independent sequential audit of retained Lemmas 2–5

Run: `20260909T033352Z_6c9289add177`.

`RH_MODE = AUDIT_RH`. Allowed history: the supplied proof and verifier instructions, with no prior verifier verdict used. Mathematical model policy: configured `gpt-6-astra` / `ultra` only. This is a bounded independent audit of the four specified proof items; the root verifier checks Lemma 1, its external source, and the other submitted items independently.

## Hypotheses and dependency boundary

The obstacles are bounded, smooth and one-sided, with connected individual exteriors. Their physical total fields solve the Helmholtz equation, vanish on their complete original boundaries, are smooth up to those boundaries, and are nonzero. For these four items, equality of the fields on the unbounded common-exterior component is an explicit prerequisite. The second explicit prerequisite is Lemma 1: finite nonzero boundary order and the nonzero tangential polynomial obtained by taking the normal derivative of the leading harmonic polynomial. Neither prerequisite is independently certified by this sub-audit.

The point under consideration belongs to both obstacle boundaries and to the boundary of the unbounded common-exterior component. This visibility condition is retained throughout and is never imposed on a hidden component by inference.

## Lemma 2 — Equality of every boundary jet

1. Visibility supplies a sequence of points in the open unbounded common-exterior component tending to the contact.
2. Equality of smooth functions on that open component implies equality of every fixed Euclidean derivative there.
3. Smoothness up to each original boundary makes the derivative limits at the contact well-defined, so the two complete jets agree. No smoothness of the boundary of the common component is needed.
4. A smooth local extension changes none of these one-sided derivative limits. Taylor coefficients are consequently well-defined independently of the chosen extensions.
5. Conditional on Lemma 1 and physical nontriviality on each connected exterior, the common jet has a finite first nonzero degree.
6. Parametrizing either smooth boundary, inserting its first-order tangent parametrization into the leading Taylor term, and using zero Dirichlet trace gives vanishing on the corresponding tangent plane.

Finding: no critical error and no gap, with the stated prerequisite retained.

## Lemma 3 — Finite-order tangential separation

1. Tangency permits the second boundary to be represented as a smooth normal-coordinate graph `t=h(y)`, with `h(0)=0` and `Dh(0)=0`, whether its exterior has the same or opposite orientation.
2. Smooth extension and the exact first-boundary identity give the exact division `V_1=t a`. The displayed integral formula defines a smooth `a` on a sufficiently small full coordinate neighborhood.
3. Equality of full jets survives composition with the coordinate map. Composing with the graph commutes with the formal Taylor map because the graph passes through the origin. The exact identity for `V_2` therefore yields the formal identity `h(y) a(y,h(y))=0`.
4. If the formal Taylor series of `h` is nonzero, the integral-domain property of the complex formal power-series ring permits its cancellation.
5. Because all lower field terms vanish and the coordinate differential at the contact is orthogonal, the first field polynomial remains homogeneous harmonic in the new coordinates. Its divisibility by `t` follows from the tangent-plane zero.
6. Substituting a graph of order at least two into `P_N/t` leaves, in degree `N-1`, exactly its value at `t=0`, namely the nonzero polynomial `partial_t P_N(y,0)`. Higher terms and terms involving positive powers of `t` cannot cancel this degree.
7. This contradicts the cancelled formal identity. Thus the entire formal Taylor series of `h` is zero. Convergence of that series is neither assumed nor needed.

Finding: no critical error and no gap, conditional on Lemmas 1–2.

## Lemma 4 — Flat accessible second zero graph

1. On the open set `E`, `h>0` and `V_1(y,h(y))=0`. Exact division gives `a(y,h(y))=0` there.
2. Every tangential multi-derivative of this identity is legitimate because `E` is open. Its chain-rule term without a derivative of `h` is `partial_y^beta a(y,h(y))`; every other term contains at least one derivative of `h`.
3. Along points of `E` tending to zero, all derivatives of `h` tend to zero, while all derivatives of `a` remain bounded and continuous. Consequently every tangential derivative of `a(y,0)` at zero is zero. The argument also includes order zero by direct continuity. No cone, measure, or thickness condition on `E` is required.
4. The Dirichlet trace already has all tangential derivatives zero. In boundary normal coordinates, the Laplacian has a nonzero normal second-derivative coefficient and no principal mixed tangent-normal terms. Differentiating the equation successively in the normal variable, and in all tangential variables as necessary, determines each subsequent normal jet from lower normal jets and their tangential derivatives.
5. Starting from the zero value jets and first-normal jets, induction gives every mixed jet zero. An invertible smooth coordinate change then gives every physical Euclidean jet zero.
6. This contradicts the finite-order prerequisite. The equality needed on the second graph is used only where `h>0`, inside the first field's actual exterior.

Finding: no critical error and no gap, conditional on Lemma 1.

## Lemma 5 — Visible tangencies

1. Lemma 3 gives flat separation. Shrinking the cylinder keeps both graphs away from its top and bottom, fixes the local orientation, and gives a connected base.
2. With equal outward normals the common exterior is `t>max(0,h(y))`. A level above both graphs connects every point by vertical and horizontal paths. A visible sequence places some points of this connected region in the unbounded component, so the entire region belongs to that component.
3. If `h(y)>0`, approaching its upper boundary from that region, then using equality of the fields and the second zero trace, yields `V_1(y,h(y))=0`. Thus positive values arbitrarily close to the contact satisfy Lemma 4 with `E={h>0}` locally.
4. If negative values accumulate instead, points of the first boundary above the second graph lie in the second exterior. After exchanging obstacles, they therefore have positive signed normal coordinate relative to the second boundary. The new first boundary is a graph whose positive values accumulate at the contact. Its flatness follows either from the smooth invariance of identical hypersurface jets or, more directly, by reapplying Lemma 3 to the exchanged pair. The same accessible-region argument and Lemma 4 apply. This checks explicitly the sign and flatness facts needed in the exchange step.
5. If a smooth graph is nonzero in every neighborhood, positive or negative nonzero values accumulate at the contact. Excluding both alternatives establishes local coincidence in the equal-orientation case.
6. With opposite outward normals, the common exterior in the cylinder is exactly `0<t<h(y)`. Visibility supplies points of this gap in the unbounded component tending to the contact.
7. Projection of that open subset to the base is open; the projected visible sequence shows that its projection `E` accumulates at zero. Every point of `E` has `h(y)>0`.
8. At each such `y`, the whole vertical interval is contained in the cylinder and in the common exterior. It is connected and contains a point of the unbounded component, so every point of the interval belongs to that same component. This step does not assert anything about other gap fibres or hidden components.
9. Taking the upper limit along this interval yields the required zero of `V_1` on the second graph. Lemma 4 supplies the contradiction. If the graphs coincide locally in this orientation, the local common exterior is empty, itself inconsistent with visibility.

Finding: no critical error and no gap, conditional on Lemmas 1–4 and equality on the unbounded component.

## Result and reproducibility

All four assigned items pass the conditional local audit. There is no first unsupported implication internal to Lemmas 2–5. The first prerequisite not independently discharged by this sub-audit is the finite-order boundary result in Lemma 1; the root verifier has a separate source-check task for it. This statement does not claim that prerequisite is missing or false in the submitted proof.

Reproduce by reading Lemmas 2, 3, 4 and 5 in that order, checking the jet limits, formal-series composition and cancellation, chain-rule limits on the accessible open projection, and the connected vertical-fibre argument. This is an analytic audit with no numerical or formal computation claim. No files outside the permitted result directory were modified.
