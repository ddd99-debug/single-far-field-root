# The present protected radial chart cannot contain an exact counterpair

R015 coordinator author derivation, 2026-10-20 UTC. This is a direct
application of the standard Dirichlet spectral smallness obstruction, not
a claim of a new general uniqueness theorem. It is supplied to change the
construction decision, not to make another local necessary condition the
round's principal target. Independent review is pending. The original main
independently reported the same thin-annulus mechanism in its public
MAIN_002 progress before receiving this note; its proof is still in progress.

Normalize by the original k,d so p=exp(ix1), k=1, with no amplitude change.
Let two distinct radial Jordan materials have smooth positive radii rho1,
rho2, both in [a,b], where

    a=49/20=2.45, b=91/20=4.55, b-a=21/10=2.1.

Assume for contradiction that their actual original far fields agree.
Their common fluid is the connected unbounded radial exterior
E={r>max(rho1(theta),rho2(theta))}. Rellich and unique continuation identify
their actual total fields on E, with the same original unit plane wave.

After exchanging labels, the nonempty open lobe set

    A={ (r,theta): rho1(theta)<r<rho2(theta) }

exists. The actual field u=U_D1 solves (Delta+1)u=0 there and has zero value
on both bounding radial walls. On the inner wall this is its original
Dirichlet condition. On the outer wall it follows from equality on E,
continuity, and the original zero trace of U_D2. Limits at every contact
point also vanish. Nothing continues either field through its material.

Here is the weak-space step without assuming transverse intersections.
The actual U_D1 and its first derivatives are bounded up to its smooth wall
on this compact region, and are smooth at the other lobe boundary points
that lie in G_D1. Thus u and grad u are bounded on A, u is continuous with
zero boundary value, and |u(x)|<=C dist(x,boundary A). The last inequality
is obtained along the segment from x to a closest boundary point; its open
part is in A. Smooth distance cutoffs supported away from boundary A
approximate u in H1: the gradient cutoff term is bounded on a boundary
layer whose area tends to zero. Interior mollification then shows
u belongs to H1_0(A). This also works if there are many lobe components or
tangencies. No corner/contact boundary term is discarded.

Testing the PDE by u yields the complete complex energy equality

    integral_A |grad u|^2 = integral_A |u|^2.                 (1)

The field is not identically zero on A: otherwise unique continuation in
the connected original exterior G_D1 contradicts U_D1=p+outgoing with
|p|=1 and a scattered field tending to zero at infinity.

Extend u by zero into the full annulus a<r<b. The extension belongs to
H1_0 of that annulus by the defining compact-approximation property.
For each angular slice, ordinary one-dimensional Dirichlet Poincare gives

    integral_a^b |partial_r u|^2 dr
       >= pi^2/(b-a)^2 integral_a^b |u|^2 dr.

After multiplying by the radial bounds a<=r<=b and integrating all angles,

    integral |grad u|^2 dx
       >= (a/b) pi^2/(b-a)^2 integral |u|^2 dx
        = (100 pi^2/819) integral |u|^2 dx
        > (100/91) integral |u|^2 dx.                       (2)

The last strict bound uses only pi>3. Since 100/91>1, (1) and (2) contradict
nonzero u. Restoring physical units multiplies this spectral lower bound
by the original k^2, so the same contradiction holds at that fixed k.

## Application and exact scope

C_001's entire coefficient budget satisfies these radial bounds, as do
any new radial states which retain the SAME complete support/core bounds
2.45<=rho<=4.55. A reflected partner has the same bounds. The fixed nonzero
sin(3 theta) coefficient ensures the two materials are distinct. Therefore
this entire protected chart has no exact original counterpair, regardless
of its finite-mode residual, Newton solvability or a finite descent step.
Its endpoint displacement estimate can still be correct; there is no
conflict between finite descent and impossibility of reaching zero there.

This does not exclude radial materials outside this annular band, arbitrary
original geometries, general X0/X2/N2, or the original conjecture. It does
not imply an explicit uniform far-field residual lower bound without a
separate compactness/continuity argument. It is not a reason to declare a
larger chart promising merely because inequality (2) ceases to exclude it.
Any further construction must have a different actual nonlinear reason
and must pay its own full response, tails and geometry.

Decision: stop treating further descent confined to this radial band as a
terminal construction route. Preserve all completed and interrupted
calculation evidence. Targeted review of the existing finite-displacement
bound remains useful as a scoped D result; P stays on independent general
proof research. The original R015 clock and Goal are unchanged.
