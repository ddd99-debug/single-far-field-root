# Independent local geometry audit

Run: `20260909T023501Z_49cee83d92c0`.

RH_MODE = AUDIT_RH. History visibility: supplied statement and proof, required sequential-verification skill, and fresh reasoning. Assigned boundary: Lemmas 2–5 and 7 and the tangential conclusion of the theorem. Lemma 1 is an explicit conditional dependency; this note does not independently certify its external frequency premise. No prior verdict is a premise.

## Hypotheses and scope

The fixed incident wave and equal far fields supply equality of the physical fields on the unbounded component G_infinity of G_1 intersect G_2. Each field is smooth up to its own smooth boundary and has finite nonzero boundary order by Lemma 1. The geometry audit assumes these explicit analytic inputs only. It does not assume connected boundary, connected obstacle, analyticity of the boundary, or connectedness of the whole common exterior.

## Lemma 2: equality of boundary jets

1. Visibility means there is a sequence x_j in G_infinity converging to the boundary point a.
2. Since G_infinity is open and U_1 equals U_2 there, every fixed Euclidean derivative agrees at every x_j.
3. Each derivative has a continuous limit to a from its own original exterior, so the limits agree. The same sequence works for each fixed derivative; no uniformity over derivative order is needed.
4. A smooth extension has the same derivatives at a as these one-sided limits, so no choice of extension affects the jet.
5. The finite order supplied by Lemma 1 is therefore common. The PDE makes the first homogeneous nonzero term harmonic; the two zero boundary parametrizations force its restrictions to both tangent planes to vanish.

Finding: no error or gap, conditional on Lemma 1 and the stated regularity and equality inputs.

## Lemma 3: cancellation in formal power series

1. Pulling both smooth extensions back by the same coordinate diffeomorphism preserves equality of their infinite jets.
2. V_1(y,0)=0 gives the exact smooth division V_1=t a, with the integral formula supplied in the proof.
3. V_2(y,h(y))=0, equality of the ambient jets, and h(0)=0 imply the formal identity h(y) a(y,h(y))=0. This uses the jet homomorphism under smooth composition, not convergence of the Taylor series.
4. If the series of h is nonzero, the integral-domain property of C[[y_1,y_2]] gives the zero series for a(y,h(y)).
5. The coordinate differential at 0 is orthogonal, so the leading polynomial is the orthogonal pullback of the physical harmonic polynomial P_N. It is divisible by t.
6. The leading homogeneous term of a is P_N/t, of total degree N-1. Since h has order at least two, every term of P_N/t containing t acquires strictly higher y-degree after substitution. Terms of a of higher total degree cannot create degree N-1 or lower.
7. The degree N-1 term after substitution is therefore partial_t P_N(y,0), nonzero by Lemma 1. This contradicts step 4.

Finding: no error or gap. The argument remains valid for N=1 and for complex coefficients.

## Lemma 4: an open accumulating zero graph

1. On the given open E, h>0 and V_1(y,h(y))=0 allow division by h to obtain a(y,h(y))=0.
2. For each multi-index beta, the derivative of this composition is zero on E. The multivariable chain rule has one term partial_y^beta a(y,h(y)); every other term contains at least one positive-order derivative of h.
3. Along any sequence of E approaching 0, all derivatives of h tend to zero by flatness, and the derivatives of a remain bounded by smoothness. Hence partial_y^beta a(0,0)=0. For beta=0 this follows directly by continuity.
4. Consequently the normal Cauchy datum q(y)=partial_t V_1(y,0) has every tangential derivative zero at 0. The value datum V_1(y,0) is identically zero on the boundary patch.
5. In boundary normal coordinates the equation takes the form partial_t^2 V_1 + b(y,t) partial_t V_1 + L_t V_1 + k^2 V_1=0, where L_t acts tangentially and all coefficients are smooth.
6. Induct on normal order, with all tangential derivatives included at each induction stage. Apply partial_y^beta partial_t^r to this equation at (0,0). The unique term with normal order r+2 has a nonzero coefficient; all other terms involve lower normal derivatives and their tangential derivatives. Starting with normal orders 0 and 1, every mixed derivative is zero.
7. A smooth coordinate diffeomorphism preserves flatness of a function, so this is infinite-order vanishing of U_1 in physical coordinates, contradicting Lemma 1.

Finding: no error or gap. E need not contain a cone, have a density bound, or be connected. Its openness permits differentiation at its points, and 0 in its closure permits passage to the boundary point. The proof does not replace this openness by the existence of a sparse zero sequence.

## Lemma 5: same outward orientation

1. Shrink the graph cylinder so that its base is a ball and sup |h| lies strictly below its top. Same orientation makes the two local exteriors t>0 and t>h(y).
2. The region C={t>max(0,h(y))} within that cylinder is path connected. A fixed level above all h and 0 joins the vertical paths from any two points, and the base ball joins their horizontal endpoints.
3. Visibility supplies a point of G_infinity in C. Because C is a connected subset of G_1 intersect G_2, C is wholly contained in G_infinity.
4. For h(y)>0, the upper graph lies in the original exterior of D_1. Approaching it vertically through C transfers the zero Dirichlet datum from U_2 to U_1.
5. If positive h values approach 0, the open set {h>0} satisfies Lemma 4 and gives a contradiction.
6. If negative h values approach 0, use D_2 normal coordinates. Original D_1 boundary points over those negative values lie in the original exterior of D_2; their signed normal coordinate for D_2 is positive. Thus the swapped graph has positive values approaching 0.
7. Flatness survives this swap: the two original graph parametrizations differ by a flat function; applying the smooth inverse normal-coordinate map preserves this flat difference. Its normal component is zero on D_2, hence flat on D_1. Reparametrization by the tangential coordinates is a local smooth diffeomorphism and preserves flatness. The swapped version of step 5 is therefore legitimate.
8. If h is not identically zero in any neighborhood, either positive or negative values occur arbitrarily close to 0. Both alternatives have been excluded, so the surfaces coincide locally.

Finding: no error or gap. The proof's coordinate-invariance sentence compresses steps 6–7 but asserts a valid elementary fact; it does not add a new geometric assumption.

## Lemma 5: opposite outward orientation

1. Opposite orientation makes the local common exterior exactly the gap 0<t<h(y), necessarily over h(y)>0.
2. Visibility supplies points of G_infinity in this gap tending to 0.
3. The projection E of its accessible portion onto the base is open because the projected set is open in the coordinate cylinder. E accumulates at 0 and h is positive there.
4. For each y in E, one point of the vertical interval belongs to G_infinity. The whole interval is connected and lies in G_1 intersect G_2, so every point of the interval lies in G_infinity. This statement does not connect different gap pockets.
5. Approach the upper graph along this interval. Since it lies strictly in G_1, continuity gives V_1(y,h(y))=0. Lemma 4 applies on E.
6. If the two graphs coincide in a neighborhood, that neighborhood contains no common exterior on either side; this contradicts visibility directly.

Finding: no error or gap. No trapped component is identified with G_infinity.

## Lemma 7: propagation to complete components

1. S is relatively closed in M: both other boundary sets are closed, and equality of the continuous normals is preserved under limits on their common boundary.
2. S is nonempty by the supplied visible tangency and Lemma 5.
3. Every point of S is a visible tangency with equal orientation. Lemma 5 gives local coincidence there.
4. In a small common patch, the shared exterior is connected and meets G_infinity by visibility of the central point. It is therefore contained in G_infinity. Every nearby boundary point is a limit of this exterior, hence visible, and its coincident normal retains the same orientation. This makes S relatively open in M.
5. Connectedness of M gives S=M. No connectedness of the entire obstacle boundary is needed.
6. A connected component of a smooth boundary is open in that boundary because coordinate neighborhoods may be chosen connected. Local coincidence thus makes M open in boundary(D_2).
7. Since D_1 is bounded, boundary(D_1) is compact, and its connected component M is closed and compact. M is therefore closed in boundary(D_2).
8. The connected, nonempty, clopen subset M is exactly one connected component of boundary(D_2). Equal orientation and visibility already hold at every point from S=M.

Finding: no error or gap. Compactness at step 7 is justified by boundedness; step 6 is standard local connectedness of a smooth manifold.

## Theorem's tangential conclusion and remaining dependency

Lemma 5 proves the local same-orientation coincidence at each visible tangency. Lemma 7 supplies precisely the requested whole-component equality, orientation, and visibility. The assigned implication is valid on its explicit analytic dependencies.

First unproved arrow in this conditional sub-audit: the independent verification of Lemma 1 and its exact primary frequency premise, assigned to the root/reference audit. No false line or additional missing argument was found in the assigned local geometry steps.

Reproducibility: follow the numbered deductions against Lemmas 2–5 and 7 of the supplied proof. No numerical calculation, source installation, external retrieval, or model consensus is used as a mathematical premise.
