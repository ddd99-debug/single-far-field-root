# Actual derivation and counterattack record

Date: 2026-09-09. Scope: independently test the supplied one-incidence Euclidean Killing equivalence. No new native verifier, Lean, environment change, Git operation, extra agent, or public write was performed. This directory is the entire write scope.

## Initial candidate and the first two genuine hazards

The proposed field was W=(X dot grad-ik b dot d)U. The condition omega cross d=0 cancels the incident plane exactly. The algebraic Helmholtz commutator vanishes for a real affine Killing field. These observations alone were insufficient: the rotation coefficient grows like |x|, and an undifferentiated far-field O(r^-2) remainder does not justify applying that derivative.

The resolution was an exact large-radius representation from the physical boundary layer. Compactness of the integration surface makes the normalized kernel smooth in z=1/r through z=0. Polar differentiation then gives the full coefficient A_X, including the z and z^2 terms, and a uniform O(r^-2) Sommerfeld residual. This both proves genuine outgoing behavior and fixes the far-field formula without a formal remainder argument.

The second hazard was to replace q=partial_nu U by an assumed nowhere-zero function. That assumption is not needed or asserted. If q vanished on an open patch, zero extension of the total field across that patch would solve Helmholtz distributionally, so analytic interior continuation would force the physical field to vanish globally. Thus q!=0 is dense, and continuity forces X dot nu to vanish everywhere. This works for a C-infinity boundary and for each disconnected boundary component because the exterior is connected.

## Exact phase and flow checks

I derived the complete affine flow before asserting any invariance. The identities a_t'=R_t b=Aa_t+b and a_t dot d=t b dot d are necessary to normalize the transformed total field back to the same coefficient-one plane wave. The active-obstacle covariance has angular pullback R_{-t}; its derivative is minus the proposed data operator. Direct calculation of a laterally translated ball confirmed both this sign and the transverse b correction.

Tangency alone was checked globally: the vector field restricted to the compact boundary is complete; ambient ODE uniqueness identifies those curves with the affine flow. The inverse flow gives boundary equality. A point of D cannot leave D without crossing that preserved boundary, so the entire open obstacle is invariant for all real times. No assumption of a connected boundary or a small-time-only flow is involved.

## Counterattacks actually resolved

| Attack | Outcome and certificate |
| --- | --- |
| Rotational growth destroys radiation | Fails: exact polar operator and smooth coefficient A_X give the Sommerfeld estimate |
| Nodes of q conceal a moving boundary | Fails inside the stated class: q!=0 is open dense and X dot nu is continuous |
| Disconnected obstacle or boundary invalidates continuation | Fails when exterior remains connected; continuation is on that exterior, not through the obstacle |
| Dropping connected exterior is harmless | False: the explicit off-axis cavity inside a centered ball retains centered-ball far field but moves under axial rotation; its cavity normal derivative vanishes identically |
| Tangency permits a later crossing of boundary | Fails: complete compact-boundary flow and the inverse flow rule out any crossing |
| Any nonzero b is an excluded translation | False: b perpendicular to omega is the rotation-center correction, demonstrated by the translated-ball example |
| A nonzero axial screw pitch can preserve bounded D | Fails: the exact axial orbit coordinate grows linearly for all time |
| Different incident-direction rotations use the same W | False: unless omega cross d=0 an unremoved linear-times-plane incident contribution remains |
| Modulus data suffice | False: ordinary translations leave modulus unchanged while moving a nonempty bounded obstacle |
| One isolated finite symmetry gives the infinitesimal condition | Unsupported and not used; full continuous flow invariance is the proved equivalence |
| No continuous stabilizer implies inverse uniqueness | Unsupported and explicitly rejected; noncongruent or nonrigid ambiguity remains outside this theorem |

The off-axis cavity and translated-ball tests are exact objects, not numerical experiments. The cavity is deliberately outside the admissible class and identifies an indispensable hypothesis. No counterexample satisfying every theorem hypothesis was found.

## Literature use and non-overlap

Primary theorem/definition/proof reading was used to check quantifiers and translation conventions, as recorded in SOURCES.md. The related all-incidence group theorem was not promoted into a single-incidence theorem. Source searching stopped once these comparisons were established; no broad claim of priority or a resolution of the original inverse problem was attempted.

The root is independently developing a data-defined center and finite Euclidean-orbit classification. This package does not define that center, prove that classification, or depend on it. Its one-dimensional infinitesimal stabilizer conclusion follows only from the present equivalence and the impossibility of a nonzero translational infinitesimal stabilizer.

## Completion and limitations

STATEMENT.md and PROOF.md were read back in full after writing. The tested candidate survives with the originally proposed sign and all of its stated hypotheses. It is a complete author-side proof of this auxiliary theorem, pending independent verification by the root. No native acceptance, machine checking, novelty, exact distinct obstacle pair, or original Goal completion is claimed.
