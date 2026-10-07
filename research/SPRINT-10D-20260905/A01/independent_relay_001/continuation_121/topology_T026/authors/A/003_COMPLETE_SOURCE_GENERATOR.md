# A003 — a nonseparable complete source generator with complex zeros retained

AUTHOR_RESEARCH, not a matched state or an accepted theorem. This replaces the rejected A001 branch. No further phase-lift rejection is proposed. The construction below produces EXACT original-plane/outgoing fields before selecting their walls; it does not assume an inverse or a physical boundary load.

## Geometry and representation domain

Use normalized k=1,d=e3, p(x)=exp(iz), without a translation or changed incident coefficient. Choose 0<rho<a_min and REAL smooth positive unknown a,b on the whole S2 with

    a_min=min a,  inf(b-a)>0,
    A={r omega:0<=r<a(omega)}, B={r omega:0<=r<b(omega)}.

The source support K is a compact subset of {|y|<=rho}, hence inside A with clearance at least a_min-rho>0. Choose two real smooth densities h1,h2 supported in K. They, their complete tails, and a,b are joint construction unknowns. They are not q_B[p] or a physical imposed load. No source lies in the actual exterior of either proposed material. This deliberately restricted inward representation is not claimed for every sound-soft field.

Define R_y=|x-y|, Z_y=z-y3, t_y=R_y-Z_y>=0, and the real entire function

    Si_0(t)=sum_(n>=0) (-1)^n t^(2n+1)/[(2n+1)(2n+1)!].

Its derivative is sin(t)/t with its continuous value at zero. On R_y>0,

    partial_z t_y=-t_y/R_y,
    |grad t_y|^2=2t_y/R_y,
    Delta t_y=2/R_y.

Consequently, including t_y=0 by its power series,

    partial_z Si_0(t_y)=-sin(t_y)/R_y,
    Delta Si_0(t_y)=2 cos(t_y)/R_y.              (A003.1)

Set

    Psi=z+(1/(4pi)) integral_K h1(y)Si_0(t_y)dy,
    Chi=  (1/(4pi)) integral_K h2(y)Si_0(t_y)dy,
    D=partial_z+(i/2)Delta,
    U=exp(iz)[D Psi+i D Chi].                  (A003.2)

Both potentials are real and smooth on the whole R3\K. There is no logarithmic string on a forward ray: Si_0 is entire at t=0 and t_y is smooth off y. All differentiations under the integral are valid on each compact set with positive source clearance.

## Exact source, phase, and outgoing identification

Using (A003.1) gives the exact identity

    U(x)=p(x)+integral_K sigma(y)Phi(x-y)dy,
    sigma(y)=exp(iy3)[i h1(y)-h2(y)],
    Phi(x)=exp(i|x|)/(4pi|x|).                  (A003.3)

Indeed exp(iz) exp(i t_y)=exp(iy3)exp(iR_y), and
D[(1/(4pi))Si_0(t_y)]=i exp(i t_y)/(4pi R_y).
Thus (Delta+1)U=0 off K and ONLY s=U-p is outgoing. Compact support gives its complete farfield directly:

    f(omega)=(1/(4pi)) integral_K
       [i h1(y)-h2(y)] exp(-i(omega-e3).y)dy.   (A003.4)

The usual expansion follows uniformly with angular derivatives by expanding |r omega-y| at fixed compact y. No incoming wave, smoothed replacement plane, extra Herglotz density, or numerical source fit is introduced. Arbitrary complex sigma on K is encoded by the two REAL densities; restricting h2=0 is an additional generator restriction and must be named.

The generator retains complex zeros and vortex loops. Neither D Psi+iD Chi nor its quotient by H=(r-a)(b-r) is required nonzero or to have a global phase lift. If both wall traces are zero, smooth division by their respective defining functions gives U=H Z in the shell, with smooth COMPLEX Z up to each boundary and with zeros allowed. The two defining functions do not vanish simultaneously because the wall gap is positive. This is compatible with the lead's weighted equation; no eigenproblem solution is inferred just from division.

## Actual complete two-wall equations

Write T(x)=integral_K [i h1-h2] exp(i t_y)/(4pi R_y)dy. The exact equations are, for EVERY omega,

    1+T(a(omega)omega)=0,
    1+T(b(omega)omega)=0.                      (A003.5)

Equivalently, on BOTH complete real walls,

    partial_z Psi-(1/2)Delta Chi=0,
    partial_z Chi+(1/2)Delta Psi=0.            (A003.6)

These are complex field-level equations for jointly unknown geometry and all source coefficients. They are not finite moment interpolation. Since (A003.3) solves the PDE on the WHOLE exterior of A, including a collar through B, a solution of (A003.5) automatically supplies the same actual full value and normal on B from both sides. Its outer normal is the derivative of (A003.3), not an independently tunable q.

More precisely exterior sound-soft uniqueness would identify this U with U_A[p] on A's own connected exterior and with U_B[p] on B's own connected exterior. Its shell restriction v would then be in the complete E_1(Omega), q=partial_nuB U would be q_B[p], and both Cauchy components would match. No physical evaluation inside either solid is needed for that implication. Values of the explicitly defined source potential elsewhere are auxiliary mathematical values.

## Scalar fourth-order equation: calculation, not a solution

Put L_plus=Delta+2i partial_z and L_minus=Delta-2i partial_z. Since D=(i/2)L_minus,

    L_plus D=(i/2)(Delta^2+4 partial_z^2).

Both real potentials solve (Delta^2+4 partial_z^2)w=0 off K. This follows from (A003.3) for each independent real density or directly from (A003.1). The replacement of a complex second-order equation by these real potentials alone closes nothing; the actual outgoing source in (A003.3) is what distinguishes this from an arbitrary two-phase shell eigenfield.

## First unpaid condition

There is presently NO h1,h2,a,b satisfying (A003.5) with two distinct smooth closed walls and a positive gap, and no complete correction estimate toward one. No residual was evaluated or declared small. The first unpaid condition is the simultaneous entire-wall identity (A003.5), for this one actual source family. Solving a few source moments or fixing a resonant shell does not meet it.

The next record derives exact ALL-order source restrictions and tails for this concrete family. They are intended for B's test of the same generated fields, not as a claimed P1/P2 result.

## Dependencies and reproduction

The kernel identities follow from direct differentiation and the displayed convergent series. Fixed-obstacle exterior uniqueness is used only in the conditional identification after (A003.5); its exact standard all-mode derivation was read in T025/review_packet005/PROOF_A.md section1. That does not import the prolate theorem or its source class. No computation, verification service, current peer verdict, or external paper theorem is a premise.
