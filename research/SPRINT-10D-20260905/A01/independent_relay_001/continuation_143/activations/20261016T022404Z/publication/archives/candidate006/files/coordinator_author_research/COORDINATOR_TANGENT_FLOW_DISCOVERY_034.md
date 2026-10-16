# Same-quartic polynomial tangent-flow exploration

AUTHOR/COORDINATOR RESEARCH ONLY. No source continuation, inverse, global ellipticity, or competitor exclusion is asserted. This is a concrete optional discovery input after the current actual-plane/DtN test; not a new geometric family.

Use the existing real orthogonal X coordinates and set
x=X1, eta=X2+i X3, zeta=X2-i X3.
The FULL quartic and Helmholtz operator are
P=x^2+eta*zeta+x^4+(-eta^4+6eta^2*zeta^2-zeta^4)/8-1,
L=partial_x^2+4partial_eta partial_zeta+kappa^2.
The escape curve has eta=0, x=z, zeta=2b(z).

Define the EXACT polynomial vector field
V=2(P_x partial_zeta-P_zeta partial_x)
 =(zeta^3-3eta^2*zeta-2eta)partial_x+(4x+8x^3)partial_zeta.
Then VP=0, Veta=0 and divV=0. In the real X coordinates V=W2+i W3, where
Wj=P_1 partial_Xj-P_j partial_X1 are real polynomial fields tangent to every real P level.
The complex flow therefore preserves the actual quartic algebraically; its local Jacobian determinant is1 while the flow exists.

On the escape curve dx/ds=8b^3, db/ds=2z+4z^3, so
s(z)=integral_rho^z dt/(8b(t)^3).
This reaches z=infinity at FINITE positive flow time: near rho, b^3 is comparable to (z-rho)^(3/4); at infinity it is comparable to z^3. Thus neither completeness nor a uniform target chart follows from detJ=1.

The full commutator is NONZERO:
[L,V]=48x partial_zeta-24eta partial_x
 +(48x^2-24eta*zeta)partial_x partial_zeta
 +12(zeta^2-eta^2)partial_x partial_eta.
On eta=0 the transverse term12zeta^2 partial_x partial_eta REMAINS. V is not a commuting symmetry, does not preserve an arbitrary shell eigenkernel, and does not yield a closed scalar ODE for the actual normal quotient.

One possible actual-field test, only in a strictly separated nested comparison subclass, would use real deformations supported in the true D exterior, equal to real tangent flows near K and the identity near D. A fixed smooth reference cutoff times (the polynomial flow minus identity) gives parameter-analytic real maps locally without evaluating a cutoff at complex points. For real parameters these are coordinate changes of the SAME actual D solution, preserve K, and retain the full original plane. A complex-parameter continuation would require the full pulled-back elliptic operator, radiation condition, and actual inverse/control to be established; detJ=1 and the local analytic-family theorem alone are insufficient. The desired large range is NOT established here, and arbitrary intersecting D is not covered by such a support choice.

A useful next test, if this route is selected, is to compute whether the ACTUAL complete pullback principal form loses ellipticity along the specified complex flow before its escape time, or whether another explicit coercivity/control estimate can be paid. This is not a claim that a nonzero principal symbol or Fredholm index supplies an inverse. No standard local flow formula counts as a new physical result.

This note does not prescribe continuing the route if the actual-plane test has a stronger input. Do not spend a phase merely re-deriving these identities or naming an unknown inverse bound.

