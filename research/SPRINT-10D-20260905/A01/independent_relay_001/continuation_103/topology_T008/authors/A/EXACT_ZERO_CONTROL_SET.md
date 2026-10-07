# Actual starting zero-control set

AUTHOR_RESEARCH. Scope: the OLD C095 neighborhood only, with all BASELINE_DOMAIN.md premises. No simple root, differentiable selected lambda, or globally monotone t is assumed.

## Exact object

Set q_t(lambda)=(1-t)q0(lambda)+t p. Let S_sec(q,lambda) be precisely the continuous selected iteration started at the round walls, and c_sec(t,lambda) its actual two real control sums. For each sufficiently small real nonzero t define

    L_t={lambda in (.08,.09) x S1: c_sec(t,lambda)=0}.

The full old computation gives

    c_sec(t,lambda)/t=C(u)(cos chi,sin chi)^T+O(t)

uniformly on the cylinder. The boundary loops have winding +1,-1. If L_t were empty, normalizing c_sec on the cylinder would give a homotopy between these loops, impossible because the winding integer is constant under homotopy. Thus L_t is nonempty. No individual lambda has been fixed by this proof.

For lambda in L_t, denote the actual selected materials by A_raw,B_raw and the actual total field by U_raw=q_t+w_raw. Define

    z=|A_raw|^-1 integral_(A_raw) x3 dx,
    A=A_raw-z e3, B=B_raw-z e3,
    U(y)=exp(-iz)U_raw(y+z e3),
    w(y)=exp(-iz)w_raw(y+z e3).

Then center(A)=0 exactly and

    U=(1-t)q_z+t p+w,
    q_z(y)=exp(-iz)q0(y+z e3),
    U=0 on boundary A and boundary B.

The coefficient of the plane remains exactly t because exp(-iz)p(y+z e3)=p(y). The incident contains no Q_j or R remainder. Translation preserves outgoingness, strict nesting, separation and connected exteriors. The same w restricted outside B is its physical scattered solution. All evaluations at B occur in the exterior of A. The inner barycenter is not replaced by a degree-one graph coefficient away from the sphere.

The complete old sums imply ||Phi_raw-bw||+|Q-Qbar|=O(t) and hence z=O(t), uniformly over this selected zero set. On an appropriately fixed smaller annulus subtracting z gives the centered common meridian map. Source translation retains its entire angular tail.

## Exact relation to the physical target

For any such state set E=Tr_B P_A and M f=f|B-E(f|A), with P_A the whole outgoing exterior Dirichlet solver. Then

    M[(1-t)q_z+t p]=0,
    center(A)=0,
    c1=c2=0.

At t<1 this is an auxiliary illumination. The original fixed physical data are restored by x=Oy/k, Oe3=d. Only at t=1 and after a legitimate limit would the source be the original unit plane.

## What the zero set supplies, and what it does not

For each sufficiently small t its parameter zero fiber is a compact nonempty subset of the interior cylinder (boundary exclusion follows from the uniform winding margin). The union with t=0 is closed in a small compact parameter cylinder. The selected geometry is continuous on it. These set statements are enough to name actual starting states without an unproved branch.

The same argument does not provide a C1 lambda(t), a simple root, a path through every zero, or a classification of singular t projections. The original section's continuity does not justify finite-dimensional analytic curve selection. A C2 upgrade, even if later established, would not itself imply semianalyticity. See COMPLEX_PARAMETER_AUDIT.md.

## First unproved arrow and reproducibility

For a regularity upgrade the open arrow is quantitative control of the COMPLETE complexified selected update sufficient for derivative convergence. For the original physical task the open arrow remains a protected zero-control full-tail/core continuation on an attained new state set. Neither is inferred from the existence of these old fibers.

Reproduce the winding argument from C095 an:loop-proof and the actual centering directly from the displayed formulas. C102 source-specific local estimates were read in full and used only at this same set. Historical verification summaries were not premises.
