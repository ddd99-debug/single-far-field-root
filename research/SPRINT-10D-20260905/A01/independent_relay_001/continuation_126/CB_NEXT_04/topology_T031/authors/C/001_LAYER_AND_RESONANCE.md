# 001. Complete layer identification — PREPARATION / REUSE

## Statement and hypotheses

Let D be one lawful bounded smooth one-sided material, Gamma its whole boundary, G its connected own exterior, nu directed from D into G, L=Delta+k^2, and Phi=exp(ik|x-y|)/(4pi|x-y|), so L Phi=-delta. Let q initially belong to H^{-1/2}(Gamma); S q is a mathematical single-layer field, with continuous H^{1/2} trace. All normal derivatives below are weak H^{-1/2} traces, and become smooth for the final physical solution. The fixed p=exp(ik d.x) has coefficient one.

Then S q=p throughout D if and only if q is the complete actual normal of the physical sound-soft solution U=p-S q on G. The layer is outgoing, so only U-p is outgoing. This equivalence uses full interior equality and is valid at every real interior Dirichlet resonance.

## Proof and jump signs

The fundamental solution gives L(S q)=-q delta_Gamma. For a continuous piecewise homogeneous field, the distributional surface coefficient is partial_nu^+H-partial_nu^-H. Therefore

    partial_nu^+S q - partial_nu^-S q = -q.

If S q=p in D, continuity gives U=0 on the WHOLE wall, and

    partial_nu^+U = partial_nu p - (partial_nu p-q) = q.

Conversely, extend an actual U by zero in its OWN material, giving mathematical W. Integration by parts on the exterior (whose inner outward normal is -nu) gives L W=q delta_Gamma. Thus L(W-p+S q)=0 globally. The expression is globally H^1_loc and outgoing outside a ball. Its regular spherical Bessel coefficients and outgoing Hankel coefficients have a nonzero Wronskian in EVERY mode, forcing the global field to vanish. Consequently W=p-S q and S q=p in D. This does not evaluate the physical U in a solid.

## Exactly what a boundary-only equation misses

Let V_Gamma q=gamma S q. Suppose only V_Gamma q=p|Gamma. Define w=S q-p in D. Then w lies in the complete interior Dirichlet eigenspace

    K_D={w in H^1_0(D): Lw=0}.

The physical exterior field p-S q is still the unique sound-soft field, but its actual normal is

    q_actual=q-partial_nu w.                         (001.1)

For phi in K_D, extension phi^0 by zero outside D satisfies L phi^0=-(partial_nu phi)delta_Gamma. All-space outgoing uniqueness gives

    S(partial_nu phi)=phi^0.                        (001.2)

Hence ker(V_Gamma)={partial_nu phi:phi in K_D}. Indeed one inclusion follows from (001.2); for the other, S r has zero exterior trace and is outgoing, hence vanishes throughout G by exterior Dirichlet uniqueness. Its interior restriction phi is in K_D, and the jump -r gives r=partial_nu phi. Full interior equality kills the ENTIRE kernel, not merely one chosen eigenfunction or a finite truncation of angular modes.

Equation (001.1) exactly identifies the density defect. Changing q by an interior-eigenfunction normal does not create physical source freedom: it changes S q inside D while preserving its exterior. It is removed when S q=p is imposed throughout D.

## Two obstacles, outer data and hidden fluid

Apply the preceding argument separately to D1,D2. Equality H1=H2 outside an enclosing sphere is exactly equality of the full scattered fields -H1,-H2 there. Interior unique continuation propagates this equality only through the unbounded component E of G1 intersection G2. On every bounded common-fluid component J the two actual fields remain distinct unknown Cauchy datasets unless equality is independently proved. The mathematical layer S_j may be evaluated anywhere; physical U_j is used only in its own G_j.

If Lambda_out is the COMPLETE outgoing exterior Dirichlet-to-Neumann map on an enclosing sphere, then

    (partial_r-Lambda_out)U_j=(partial_r-Lambda_out)p.

Replacing the right side by zero would make the total field outgoing and change the problem. No finite angular truncation, removed resonance or assumed nonvanishing normal is used.

## Dependencies and scope

Dependencies: distributional integration by parts; continuous single-layer trace; local elliptic regularity; uniqueness of the outgoing exterior Dirichlet problem; global outgoing uniqueness from the all-mode Wronskian argument. No C033/C084/C088/C097 carrying theorem is invoked here. This is the task's standard preparation, not a new theorem solving J031.

First unproved arrow: whether a correlated change of whole geometry and its uniquely identified physical source can realize an off-diagonal pair with equal exterior fields. The eliminated kernel is not a construction parameter.

Reproduction: verify the two distributional signs, then (001.1) and (001.2); retain the complete space K_D and all exterior modes. No floating computation or external service was used.
