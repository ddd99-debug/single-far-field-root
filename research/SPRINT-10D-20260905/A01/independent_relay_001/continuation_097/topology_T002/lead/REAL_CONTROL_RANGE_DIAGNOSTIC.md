# Why ordinary two-wall Newton inversion is not supplied

This is a supporting functional-space diagnostic for the actual strictly nested problem. It is not the stage's main contribution and does not assert that an exact pair cannot exist.

Fix a smooth pair cl(D1) compactly contained in D2, with positive separation, the original coefficient-one plane, and connected own exteriors. Let F=U1|Γ2, q1=∂ν1U1, and q12=∂ν2U1|Γ2. The last quantity is a derivative of U1 on a genuine fluid surface. It equals the actual outer obstacle density only if F=0. Let P1 be the outgoing Dirichlet solution operator on the entire own exterior of D1. For real smooth normal displacements h1,h2, the derivative in fixed normal charts is

    L(h1,h2)=(P1[−h1 q1])|Γ2+h2 q12.

The formula follows by differentiating the zero trace on Γ1 to obtain the first outgoing boundary data, then differentiating evaluation on Γ2. The fixed incident p contributes no new free variation. On a fixed enclosing sphere a smooth coordinate pullback of the exterior variational problem has a boundedly invertible operator at the given shape; differentiating that operator gives the stated Eulerian derivative. This is the standard supplied domain-derivative formula, not an existence theorem.

For any fixed integer s≥4 the displayed linear map has a continuous extension

    L:H^s(Γ1;R)×H^s(Γ2;R)→H^s(Γ2;C).

This extension is not surjective. Indeed K:h1↦(P1[−h1q1])|Γ2 is smoothing across the positive separation: fixed-domain exterior energy bounds followed by interior elliptic regularity in a material-free collar of Γ2 give ||K h1||_{H^(s+m)(Γ2)}≤C_m||h1||_{H^s(Γ1)} for every m. These constants are fixed-geometry constants. They do not require an interior Dirichlet inverse or a uniform family estimate.

If q12 is identically zero, L=K is compact into H^s by the compact Sobolev embedding on the compact Γ2, and cannot map onto an infinite-dimensional Banach space. If q12 is not identically zero, choose a smooth coordinate disk B compactly inside a larger disk where |q12| is bounded away from zero. Define

    Jz=Im(conjugate(q12) z)|B.

This is a bounded real-linear surjection H^s(Γ2;C)→H^s(B;R): extend a given real function on B boundedly to the larger disk, multiply by a cutoff equal to1 on B, and take z=iψ/conjugate(q12) there, zero outside its support. No division occurs near a zero of q12. But

    J L(h1,h2)=Im(conjugate(q12) K h1)|B

because h2 is real. This composition is compact from the input space into H^s(B), by smoothing of K and the compact embedding on B. If L were onto, J L would be onto the infinite-dimensional H^s(B), impossible for a compact bounded operator. The impossibility follows directly from the open mapping theorem: a surjective bounded map would cover a target ball by a bounded input ball, whereas a compact map's bounded-ball image has compact closure and cannot contain an infinite-dimensional ball.

Thus the two real walls cannot supply a bounded right inverse onto the whole complex same-Sobolev residual space in this formulation. The outer wall supplies one pointwise real phase; the remaining phase must be reached through the smoothing inner-to-outer map. A complex chosen wall load would evade this conclusion by changing the allowed controls. No such load is permitted.

This does not disprove nonlinear solvability at a special compatible right-hand side, a method with loss of derivatives, a weighted analytic response space with its own estimates, or an exact construction unrelated to a submersion. It does not show that every finite-dimensional real control family fails. It identifies the precise unsupported step in an ordinary Banach-space Newton/implicit-function argument for arbitrary complex F. For the concrete author-A family the separate nonzero physical residual margin is the relevant actual exclusion; this range diagnostic is not a substitute for that test.

Provenance: USER_TASK §4.2 and the exact C096 ESCAPE_ROUTE_SCREENING give the standard derivative with its fixed-shape limitation. The compactness and real phase projection above are lead calculations. Native theorem retrieval returned phaseless/two-incidence variants, which were not imported. This diagnostic remains author-level unless explicitly included in a later exact submitted statement; no previous acceptance binds it.
