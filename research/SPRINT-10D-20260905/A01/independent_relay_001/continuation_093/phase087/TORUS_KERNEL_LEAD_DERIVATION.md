# Lead exact torus-kernel reduction (unverified author preparation)

Timestamp 2026-10-01T13:00:10.437Z. This is not a physical realization theorem.

Fix beta in (0,pi), s=sin beta>0, c=cos beta. A remote torus is the rotation about the original d-axis of a fixed smooth meridian cross-section centered at (R s,-R c). For cross-section arclength parameters t0,t, write their offsets (u0,v0),(u,v), and put delta²=(u0-u)²+(v0-v)², a²=(R s+u0)(R s+u). The exact axisymmetric single-layer kernel, including the surface Jacobian, is

 K_R(t0,t)=(R s+u)/(2pi a) integral_0^(2a)
 exp(ik sqrt(delta²+z²))/sqrt(delta²+z²)
 *[1-z²/(4a²)]^(-1/2) dz.

Derivation: squared three-dimensional distance is delta²+4a² sin²(phi/2); surface measure is (R s+u) dt dphi. Split the angular integral into its two equal halves and substitute z=2a sin(phi/2). No prescribed wall density has been substituted.

The formal limiting integral equals the complete outgoing two-dimensional kernel i H0^(1)(k delta)/4. To establish the needed theorem one must control the singular diagonal and the opposite-arc endpoint in operator norm. The prefactor ratio is sqrt((R s+u)/(R s+u0)); its difference from one is O((u-u0)/R), so its logarithmic diagonal correction has an extra vanishing factor. The far endpoint z=2a has a stationary contribution of size R^(-1/2), with bounded derivatives in the fixed meridian variables. These observations suggest an H^s-to-H^(s+1) single-layer norm estimate and an H^s-to-H^s double-layer estimate; they do not prove them yet. The normal derivative must include radial geometry and all Jacobian terms.

Use a genuine combined-field representation rather than assuming single-layer invertibility. Interior resonances of the large 3D torus need not disappear as R grows. If the full axisymmetric combined operator converges to the invertible complete 2D exterior cross-section operator in norm, a uniform inverse follows. Multiple tori require actual off-diagonal operator estimates, and chosen radii must keep their surfaces separated by order R.

For local observation x in a FIXED complex compact, the separated kernel is analytic once R is sufficiently large, with leading exp(ikR) exp(-ik yhat.x)/(4pi R). Thus fixed Sobolev control of the physical torus density can already bound the entire local field in the analytic target norms: no analytic-density claim is needed for this step. Rotational averaging gives J0(k s rho_x) exp(ik c z_x). A local axisymmetric source has incident trace O(R^-1) on the torus; with the hypothesized uniform inverse, its returned local response is O(R^-1). This is the proposed separation of original-plane illumination from local outgoing feedback.

First unproved arrow: complete operator-norm convergence (both S and D) with exact physical normals and uniform inverse, followed by finite-multi-torus synthesis and compatibility with the exact old nonlinear inverse. No PASS, no counterpair, no inherited acceptance.
