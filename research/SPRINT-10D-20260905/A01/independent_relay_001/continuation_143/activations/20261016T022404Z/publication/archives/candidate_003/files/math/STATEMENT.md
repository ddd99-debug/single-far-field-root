# C143 — exact return of the actual quartic field

Verdict: CHECKPOINT for the overall research. The exact frozen packet 001
below has received a native independent correct response, confined to
T_return_Q1; see ACCEPTANCE_PACKET_001.json. Packet 002 separately states
T_central_Q1 and T_visible_source_contact; its actual native correct response
is bound in ACCEPTANCE_PACKET_002.json. Its exact visibility restrictions
remain in force. New transport work is AUTHOR_RESEARCH. T_Q1 and general CB
remain UNRESOLVED. No Lean claim is made.

## Unchanged target

P(y)=sum_i(y_i^2+y_i^4)-1, epsilon=1. The physical reference is
K={c+a O y:P(y)<0}, with arbitrary a>0, c in R^3 and real orthogonal O.
The original incident field is exactly exp(ik d.x), with arbitrary fixed
real k>0 and real unit d. T_Q1 asks whether equality of the complete complex
far field with ANY task-admissible smooth CB competitor D forces D=K.
No new hypothesis on D or on k is added to that target.

## Independently reviewed intermediate theorem T_return_Q1

Normalize y=O^T(x-c)/a, kappa=ka, delta=O^T d,
u(y)=exp(-ik d.c)U_K(c+a O y), p(y)=exp(i kappa delta.y). Let
Gamma={P=0} in real space, nu point out of the material, and
gamma=partial_nu u be the ACTUAL total Neumann trace. Write
S_+/- gamma(y)=<gamma,exp(+/-i kappa |y-v|)/(4pi |y-v|)>_Gamma
at real exterior points, with the stated bilinear source pairing.

Let L be the closed complex evaluation path based at 4e1 consisting of
4exp(i theta)e1, 0<=theta<=pi, followed by the real semicircle
4(-cos theta e1+sin theta e2), 0<=theta<=pi. Continue the complete physical
field germ along L with the real source cycle and its actual density fixed.

1. This continuation exists in a finite chain of full complex
   three-dimensional balls of radius 1/8. It takes the actual germ to
   u^L=p+S_-gamma, distinct from u. The proof gives a transverse holomorphic
   norm bound from the fixed real positive problem and the explicit loop
   geometry, with no continued-density norm as an input.
   These are compatible germs indexed along the loop. The final and initial
   balls project to the same geometric ball with different sheet labels;
   no single-valued function on their self-overlapping union is asserted.

2. The field

       E=2p-(S_+-S_-)gamma

   is entire on C^3, solves Helmholtz, and satisfies u^L=E-u on the whole
   real exterior. For the convention
   s(r theta)=exp(i kappa r)F(theta)/r+O(r^-2), it has the exact formula

       E(y)=2p(y)+(i kappa/(2pi)) integral_S2
                                  F(theta)exp(i kappa theta.y) dtheta.

   The full reflected germ is defined before restriction to any curve.
   The corresponding return is (u^sharp)^L=E^sharp-u^sharp.

3. E has no identically zero trace on any nonempty open patch of the actual
   real quartic Gamma, for EVERY kappa>0 and EVERY real unit delta. Hence
   the returned branch does not preserve any open patch of the original
   zero wall. This conclusion includes interior resonant frequencies.

4. If an arbitrary original CB competitor D has the same complete complex
   far field, the same entire E governs its returned germ, continued through
   its own connected exterior. The returned trace on its COMPLETE actual
   wall is exactly E|partial D, in normalized coordinates. Thus preservation
   of that full zero wall by this loop would require E|partial D=0 and
   consequently kappa^2 to be an interior Dirichlet eigenvalue of D.
   This conditional spectral observation is ancillary. Return preservation
   is a conclusion that would need proof in any uniqueness route, not an
   automatic necessary condition on equal-data pairs and not an assumed
   property of the competitors in T_Q1.

In original coordinates the same observable field is

    E_phys(x)=2exp(ik d.x)+(ik/(2pi)) integral_S2
                               F_phys(omega)exp(ik omega.x) domega.

## Scope and first open arrow

This computes a particular nontrivial return of the ACTUAL field and its
actual wall defect. It does not classify all source-cycle monodromy, locate
a physical singularity, or continue A0 along the quartic escape curve. The
escape curve is used only for the ENTIRE field E, whose continuation is
proved directly. No fixed real-cycle incidence is removed by local surgery.

First open arrow: this exact return law and actual-source information ->
exclusion of a distinct complete real zero wall on the ORIGINAL physical
branch. Equal far fields do not imply that such a wall is return-preserved.

The full coordinate PDE and transverse recurrence are preserved separately
as preparation. Their analytic-collar supplement has an unarchived external
source after a download refusal and is not a carrying premise of this
intermediate theorem. Correctness, novelty, state increment and terminal CB
contribution must be assessed separately.
