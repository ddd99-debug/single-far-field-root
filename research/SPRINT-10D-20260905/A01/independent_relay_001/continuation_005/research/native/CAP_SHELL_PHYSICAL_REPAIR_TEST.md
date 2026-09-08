# Exact obstruction to amplitude repair of the cap-shell candidate

RH_MODE=RETHLAS_ONLY. This is a subsequent exact route diagnostic by the root, outside the already frozen global_structure_v2 verification input. No separate native verification is claimed for this file.

## Statement and hypotheses

Use the exact geometry, sphere S_R, density partition chi, and potentials A_+,A_- of crossing_helper/GLOBAL_POCKET_TEST.md. In particular R=pi/k, a=R/10, b=11R^2/50, lambda=-1/R, and

    A_+(x)= integral_{S_R} Phi_k(x,y) lambda chi((y dot d)/R) dS_y,
    A_-(x)=-integral_{S_R} Phi_k(x,y) lambda[1-chi((y dot d)/R)] dS_y.

For every complex amplitude c, the proposed total fields p+c A_+ and p+c A_- both equal exactly 1 on the whole exposed crossing circle

    C_out={x dot d=0, |x|=R+a}.

Consequently NO choice of c can impose the original zero Dirichlet condition on these prescribed obstacles. The small-amplitude bound in the complete countertest is not the only reason that example is nonphysical.

## Dependencies

The full density definition and exact constant-sphere integral are supplied in GLOBAL_POCKET_TEST.md. The only properties needed here are chi(t)+chi(-t)=1, the reflection invariance of the sphere/kernel, and that the constant-density single layer vanishes identically for |x|>R when kR=pi. The latter is explicitly calculated there, not a numerical or imported source assertion.

## Proof

Let J be reflection in the plane perpendicular to d, J y=y-2(y dot d)d. The explicit partition satisfies chi(-t)=1-chi(t), by swapping the numerator terms in its definition. For x in that plane, Jx=x, and |x-Jy|=|x-y|. A change of variables y=Jz in the sphere integral therefore gives

    A_+(x)= integral_{S_R} Phi_k(x,z) lambda[1-chi((z dot d)/R)] dS_z.

Adding this identity to the original integral yields

    2 A_+(x)= integral_{S_R} Phi_k(x,z) lambda dS_z.

For |x|>R the right-hand side is zero, by the exact spherical integral with kR=pi. Hence A_+(x)=0 on the exterior portion of that plane. The same reflected integral gives A_-(x)=-A_+(x)=0 there. Equivalently their exact difference is already zero throughout |x|>R.

At every point of C_out, |x|=R+a>R and x dot d=0. Thus A_+=A_-=0 while p(x)=exp(ik x dot d)=1. The asserted boundary values follow for every complex c. C_out belongs to both prescribed obstacle boundaries, so neither entire homogeneous Dirichlet condition can hold. QED.

## First failed implication and scope

The attempted repair step was to retain the exact equal-far-field geometry and source splitting and choose an amplitude, perhaps using a scalar radiation or energy identity, to make the fields physical. Its first impossible line is the required boundary equation 1+c*0=0 on C_out. This is a proof of failure of this PARTICULAR amplitude-repair route, not a proof that all geometries or density splittings fail, and not a refutation of original uniqueness.

For any future physical repair, at least the geometry or the reflection-balanced density splitting must change. The original coefficient-one plane wave cannot be replaced by a standing wave that vanishes on the circle.

## Reproducibility

Verify chi(-t)=1-chi(t) directly from the two positive H terms. Perform the reflection change of variables in the integral, then substitute the exact vanishing exterior constant-layer formula. No scattering solver, floating-point residual or amplitude fitting is involved.
