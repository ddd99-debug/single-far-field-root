# C087 A1 provenance and exact density-sign addendum v1

Created after the lead's 2026-09-27 message identifying phase051. The reviewed STATEMENT.md and PROOF.md bytes remain unchanged.

Frozen statement SHA256: e94a2e8b12f46ef348aac75080708145451c60234b4c2eeb03d0bb75c88d7f18
Frozen proof SHA256: c0e94e877ddea9c3f96791eacb53b6004deb0d4694693e303abedcaafe45f422

## Actual exposure and precise credit

At approximately 10:41 UTC, after completing and freezing the independent A1 packet, I read phase_051/S.md and phase_051/P.md in full on the lead's specific instruction. I had not read them before deriving the present packet. This is disclosed provenance, not a claim of worldwide novelty or of pristine blindness.

1. Phase051 S(A), P section 3 already supplies the classical complete-wall plane-wave pressure identity. A1 Lemma 2 is an independently written proof of that carried classical foundation, not a new inverse theorem.

2. Phase051 Appendix G section 2, equations (3)–(4), already supplies the full L²(S²)->H¹(S²) scaled Green-kernel inversion and the first-order layer-density expansion, with the complete old-wall response retained. A1 Lemma 4 independently reconstructed this mechanism. The all-mode inversion method is carried work, not newly credited here.

3. Phase051 S(B)–(C) and P sections 4–6 prove increase/decrease of the TOTAL momentum-transfer functional after adding a remote ball, and failure of strict-inclusion monotonicity. A1 does not claim this total-pressure conclusion as new.

4. The distinct present scoped conclusion is the pressure on the added COMPLETE MATERIAL COMPONENT:
   P_ball(a)=4pi a grad|U_background(z)|²+O(a²),
   and its downstream-placement use to prove an actual component with positive d-pressure despite strictly negative total d-pressure. That falsifies universal componentwise localization, rather than total inclusion monotonicity.

This exact scope is consistent with both proofs. No old verdict is a premise.

## Exact sign conversion from the carried layer density

Phase051 Appendix G uses G_D=Phi_k+H_D and writes the added actual scattered correction as

w_a(x)=integral_partial B_a(z) G_D(x,y)rho_a(y)dS_y,
mu_a(omega)=a rho_a(z+a omega).

Its complete solved sphere equation gives

mu_a=-u+a[-3g·omega+4pi c_D(z)u]+O_L²(a²),
u=U_D(z), g=grad U_D(z),
c_D(z)=ik/(4pi)+H_D(z,z).

A1 writes G_R=Phi_k-H_R, so H_D=-H_R and c_D=c_z. The relation to physical q_a is rho_a=-q_a, not rho_a=q_a.

To justify that sign without dropping any wall: define the layer expression V=U_D+w_a on all of G_D, including the new ball interior. It solves Helmholtz in that ball and has zero boundary trace by the exact sphere equation. For sufficiently small a it is zero inside. One elementary proof is to extend V by zero to the cube of side 2a surrounding the ball, apply the one-dimensional estimate integral|V|²<=4a² integral|partial_1 V|², and combine with the Dirichlet energy identity integral|grad V|²=k² integral|V|². If 4k²a²<1, V=0.

Thus V is the zero extension of the physical augmented total field through the new ball. Since (Delta+k²)G_D=-delta, its distributional source on that sphere is -rho_a dS. The physical zero extension has source +q_a dS with material-to-fluid normal. Therefore q_a=-rho_a exactly. This also follows directly from A1 equation (17), which starts with the actual physical q.

It follows that a q_a=-mu_a=u+a[3g·omega-4pi c_Du]+O_L²(a²). The exact sphere identities integral omega=0 and integral omega_i omega_j=(4pi/3)delta_ij give

integral_partial B_a(z)|q_a|²nu
 = integral_S²|a q_a|²omega
 =8pi a Re(conjugate(u)g)+O(a²)
 =4pi a grad|U_D(z)|²+O(a²).

The O(a²) pressure error follows from the O_L²(a²) scaled-density error by Cauchy–Schwarz. Hence the component conclusion can use the fully proved old Green/kernel foundations directly, once this physical density sign and pressure integration are included. There is no need to promote a finite-mode layer approximation to the actual field.

## Audit status

AUTHOR_RESEARCH. No independent verification verdict has been received by A1. The original target remains UNRESOLVED. This addendum repairs attribution and exposes an alternative exact dependency route; it does not change the frozen scoped statement.

