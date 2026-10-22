# MAIN30 — transverse complex zeros carry no first-variation flux

Main personal synthesis, 2026-10-11, SAME finite stage. AUTHOR / UNVERIFIED.
Not a submitted fact or a global classification. Native fact_search and
gm_search were made before this derivation: ccec/e1a5 and max14 07789a
carry the actual source and earlier cutoff mechanism, not this conclusion.
This follows the complete N14 phase-variation proof, MAIN29's distinct
two-sided real-node defect, and operator1322's parity audit.

## Conditional actual chart and complete source

Retain actual U and v_h=-integral_Gamma- h(y)q(y)P(X,y)dS_y, with smooth
real h and a compact chart strictly inside the actual shell. Suppose the
REAL differential of (Re U,Im U) has rank two along its zero curve in
this chart. Equivalently, after shrinking, there are smooth coordinates
(s,u,v) with U=u+i v, Jacobian and inverse Jacobian bounded above, and
positive volume Jacobian bounded away from zero. This is a LOCAL extra
condition, not a claim that every actual zero has this form. No arbitrary
source trace is substituted. Compact kernel separation gives uniform
C^1 bounds for v_h by C||h||_L2; higher derivatives are available as needed.

Let r=(u^2+v^2)^(1/2), S=|U|^2, J=Im(bar U grad U),
W=Im(bar U grad v_h-v_h grad bar U), A=Re(v_h/U), B=Im(v_h/U).
For a smooth real periodic f, put

 V_f=f(arg U)W+f'(arg U)B J,
 ell_f=f'' B |J|^2/S+f'[2A |J|^2/S+2J.grad B].

Direct differentiation off U=0 gives div V_f=ell_f, as in max14;
this algebra is independent of Ah=0. Both original walls lie outside
the present compact chart and remain in the separate global identity.

## Full vector and density estimates

Write M=||h||_L2. The actual kernel bounds and smooth chart imply
|J|<=Cr, |W|<=CM, |A|+|B|<=CM/r, and
|grad B|<=CM(r^-1+r^-2). Thus

 |V_f|<=C_f M,     |ell_f|<=C_f M(1+r^-1).

For the second estimate insert the quotient derivative before taking
absolute values; |J||grad B|<=CM(1+r^-1). In particular ell is locally
integrable: transverse area is r dr dtheta, and all metric coefficients
and the volume Jacobian are bounded. This is a uniform estimate on the
ACTUAL source ball and retains both terms in W.

## Cutoff flux vanishes without a source moment

Choose the same smooth chi, zero on[0,1], one on[4,infinity), and a
compactly supported spatial test psi in the chart. The derivative of
chi(S/epsilon^2) is supported where epsilon<=r<=2epsilon and is bounded
by C/epsilon, because |grad S|<=Cr. The volume of that annulus in the
fixed chart is <=C epsilon^2. Hence

 |integral psi V_f.grad chi(S/epsilon^2)|<=C_f,psi M epsilon ->0.

The bounds on V_f and ell_f allow dominated convergence in the other
terms of the EXACT finite-cutoff divergence identity. Therefore

 integral psi ell_f=-integral V_f.grad psi.

There is no measure supported on this regular complex-zero curve in
the distributional divergence of V_f. Locally the punctured transverse
disc is connected; a component-wise test can include the entire small
punctured tube. No two opposite phase-side traces as at a real nodal
hypersurface were silently identified.

For clarity, the bound used here is stronger than merely noting that
the zero set has volume zero. The derivative cutoff costs epsilon^-1,
and the proven transverse annular volume supplies epsilon^2. The
original J cutoff proof alone does not give this variation estimate.

## Architectural consequence and exact limits

In a cover consisting only of the actual regular wall charts proved in
max14 and the transverse interior charts above, these pieces of the
global nodal-flux limit are paid. The remaining strata are NOT covered
by assumption: real nodal hypersurfaces have the explicit source jump
of MAIN29/operator1322; rank-deficient interior zeros and higher or
degenerate wall strata still require their own estimates.

No global analytic stratification theorem, tubular-volume bound for
singular zeros, or disappearance of a full-qP moment has been imported.
Even if all defects were controlled, the result would be the integrated
identity div V_f=ell_f, not preservation under an equal-data deformation.
The regular rank-two case supplies no extra annihilator on Hcal_0:
its vanishing holds for EVERY actual source smooth on this interior
chart, before imposing Ah=0. It neither proves nor refutes general N.
N/X/CB/SC remain OPEN. No second submission is requested.
