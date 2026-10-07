# B1-SHELL/v1 — definite finite whole-material device

Author geometry and feedback system; no independent acceptance. This replaces the abandoned theta-graph proposal. It is the SAME shell device for B2 followthrough. No limiting thickness or assigned physical load is used.

## Original data and exact dimensions

Use y=k O^T x, Oe3=d, so the fixed coefficient-one incident wave is p(y)=exp(i z). Every dimension below is normalized; the actual material is k^-1 O D_j. Let rho=sqrt(y1^2+y2^2), s=|z|, delta=1/2. Define the usual smooth step

    q(t)=0 (t<=0), q(t)=exp(-1/t) (t>0),
    theta(t)=q(t)/(q(t)+q(1-t)).

Define two meridional radii b(s),c(s), for 0<=s<11/2:

* 0<=s<=1: b=3, c=5 (central fluid chamber and entire surrounding material).
* 1<=s<=2: b=3-2 theta(s-1), c=5-2 theta(s-1).
* 2<=s<=3: b=1, c=3 (two finite straight fluid-tunnel portions).
* 3<=s<=4: b=1-(3/4)theta(s-3), c=3-(7/4)theta(s-3).
* 4<=s<=23/5: b=1/4, c=5/4 (narrow finite lips).
* 23/5<=s<=19/4: put t=theta((s-23/5)/(3/20)), h=(1-t)/2+t sqrt(1/4-(s-5)^2), b=3/4-h, c=3/4+h.
* 19/4<=s<11/2: h=sqrt(1/4-(s-5)^2), b=3/4-h, c=3/4+h.

The last parts round each annular mouth by an exact circular meridian cap; there is no solid cap closing the fluid bore. Define

    D_j={ |z|<11/2, b(|z|)+(j-1)delta < rho < c(|z|)+(j-1)delta }, j=1,2.

All central and peripheral material is this one solid; there is no separated central component. Each fluid chamber connects to the outside through its two complete finite tunnels, including both transitions and both lips. The material has a finite positive smooth collar width; vanishing of the radial cross-section width at a rounded tip is a coordinate projection effect, not a zero-thickness attachment. Take fixed Sigma=partial B_10 in normalized coordinates, or its physical radius 10/k.

## Topology, smoothness and distinctness: direct proof

The meridian region b(|z|)<rho<c(|z|) is a smooth closed-disk interior, contained in rho>=1/4. The flat step gives exact smooth joins; near each tip the boundary is a genuine circle, so the apparent square root in the graph is a smooth closed curve in (rho,z). Rotating this disk about the z-axis gives D_j diffeomorphic to int(D^2)xS^1. Thus each whole material is connected and its entire boundary is a connected torus. Every point of its fluid lying below the inner radius can reach the axis radially and then infinity; every point above the outer radius can escape radially. Above/below the tips these routes join. Hence each complete exterior is connected.

At z=0, rho=13/4 is in D1 and in G2, whereas rho=21/4 is in D2 and in G1. These exact witnesses prove nonnesting and D1!=D2.

There are no common open wall patches. For s<=19/4 the width c-b exceeds delta; outer1 and inner2 therefore cannot meet there, and equal-side profiles differ by delta. In the exact cap region the only intersections satisfy 2h=delta, hence

    rho=1, z= +/-(5+sqrt(3)/4).

These are two circles. Their material-outward meridian normals are (1/2,+/-sqrt(3)/2) and (-1/2,+/-sqrt(3)/2), whose dot product is 1/2. The crossing angle is exactly pi/3, constant on each circle. The common fluid is connected: below these caps the two radial material intervals overlap, leaving only bore and outside; above the crossing the small intermediate radial gap contains rho=1 and opens straight to the tip and infinity. Thus no hidden common-fluid component is omitted for THIS pair. In particular C033's rational-angle condition is paid, while its exposed-shared-patch premise is absent. C096's nesting/shared-wall hypotheses are absent.

The narrowed lips are necessary bookkeeping: the cylinder rho=1, although lying inside D2's straight tunnel, encounters D2 material at its lip (3/4<1<7/4). It is NOT contained in G2 all the way to infinity. The naive infinite-cylinder analytic-continuation shortcut therefore does not apply to this version.

## Actual source and complete finite-port feedback

For each j let U_j=p+s_j be the actual whole exterior Dirichlet solution; only s_j is outgoing. Rotations about z preserve D_j,p. Exterior uniqueness therefore proves exact axisymmetry of U_j. This is a proved selection rule; all azimuthal modes are retained in the operator, with nonzero m zero for this actual source. It does not truncate radial or spherical-degree tails.

For tau=+,- parametrize the straight fluid tunnel by 0<ell<1, rho<a_j, where a_j=1+(j-1)/2, z=tau(2+ell). Let f_j,tau be the trace at ell=0 and g_j,tau at ell=1. Both lie in the true disk edge trace space H_00^(1/2), with norm containing integral |v|^2/dist(v,edge). Let phi_j,n,m be the complete disk Dirichlet basis, lambda_j,n,m its positive eigenvalues, and K_j=(-Delta_disk-1)^(1/2). Every lambda>1: the disk of radius a_j<=3/2 is contained in its circumscribed square, whose first Dirichlet eigenvalue is pi^2/(2a_j^2)>=2pi^2/9>1. This is a comparison bound, not a mode omission.

The exact solution in each straight portion is

    u(ell)=sinh((1-ell)K)/sinh(K) f + sinh(ell K)/sinh(K) g.

Put A=K coth K, B=K csch K, on both ports as a direct sum. The outward tube conormals are Af-Bg and Ag-Bf. No resonance is hidden in this below-cutoff tube. Let C_j denote the COMPLETE chamber Cauchy relation at the two ell=0 disks, including its entire Dirichlet eigenspace if resonant. It includes the central chamber and transitions 1<|z|<2. Let Lambda_Ej^+ be the complete outgoing exterior conormal operator at the two ell=1 disks. Its exterior includes all outer walls, both narrow lips, all mouth rounding and the entire radiation region. Let b_j be the conormal of its actual p-plus-outgoing solution with zero trace on those artificial disks and every real exterior wall. Thus b_j is fixed by the original p and j's geometry, not a control.

With normals outward from each subdomain, the exact simultaneous physical system is

    (f_j, -A_j f_j+B_j g_j) in C_j,
    (Lambda_Ej^+ + A_j)g_j - B_j f_j + b_j = 0.       (SHELL-1)

Every chamber resonance vector remains inside C_j. The two outside geometries differ, so both Lambda_E1 and Lambda_E2 and BOTH b_j must be computed from their own domains. Equality of f_j or g_j is not assumed. Reconstruction gives the actual whole U_j and the sole terminal residual R=Tr_Sigma(U1-U2).

SHELL-1 alone is a standard exact interface, not the claimed new gain. The nonautomatic test of its actual solutions appears in 004: equal complete original-p responses would force one actual field to vanish on TWO concentric cylindrical walls over a finite length, which is incompatible with their complete axisymmetric transverse spectra. No approximate equal illumination or freely chosen phase is used.

## Dependencies and limit of this record

Topology was proved directly for this explicit solid torus. PDE existence/uniqueness and energy trace gluing are the exact fixed-geometry mechanisms proved in C096 P1-P4 (read); no uniform inverse or old degree is imported. The C033 full proof was read to check actual hypotheses; its rational-angle statement is only a necessary screen. Source-specific exclusion in 004 is a separate author argument requiring fresh reconstruction. C095's separated torus realization is NOT applied.
