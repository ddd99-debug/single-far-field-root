# Actual post-submission follow-through: self-consistency, critical phase, and control

AUTHOR_RESEARCH; outside req1 unless later expressly submitted. No new stationary geometry is asserted. This record continues the P question while the complete I-III candidate is in independent review.

## 1. The contour test does not allow free radiation with zero B cost

Use the actual notation of II. For h on C, bilinear reciprocity gives integral_B conjugate(z) Lambda_BC h=integral_C h q. For a real contour amplitude a and h approaching exp(i theta0) a ds/kappa, stationarity/phase-lock give

    integral_B conjugate(z) [exp(i theta0)K_Gamma a]
       =i beta(theta0) M(a),
    M(a)=integral_Gamma a R/kappa ds.

Since z is in QY, this implies the exact self-consistent lower bound

    ||Q K_Gamma a||^2 >= beta(theta0)^2 M(a)^2/||z||^2.

The corresponding outgoing field's backward far value is exp(2i theta0)M(a)/(4pi), by its exact representation against the original plane. Therefore an attempted amplitude with vanishing Q B-response and a nonzero backward value cannot be prescribed independently when beta!=0. A zero backward value is only one scalar restriction and does not erase the whole far field. No full range or observability theorem is obtained from this identity.

The contour Hessian inequality is automatically nonnegative for beta<=0 and beta'>=0. For beta>0 it compares the largest eigenvalue of a compact operator, whose kernels and beta are already fixed by the actual geometry/residual. Choosing beta to violate it, or choosing an arbitrary dual/finite-dimensional N to improve the balance, would leave the physical system. The exact global compatibility of these constraints is not settled by their algebra.

## 2. New critical-phase-point calculation

Let x0 have g!=0 and dtheta=0, and write q=i b conjugate(g) smoothly nearby. Suppose, for contradiction testing, that the complete Hessian is nonnegative for every supported real control near x0. The already established principal-symbol necessary condition gives db(e)dtheta(e)>=0 at every nearby point and every fixed coordinate direction e, including points with dtheta=0 by continuity.

On x=te through x0, the first nonzero coefficient gives

    db_x0(e) Hess(theta)_x0(e,e)=0 for EVERY e,

since the sign must hold for both signs of t. If db_x0!=0, the quadratic polynomial Hess(theta)(e,e) vanishes on the open set where db(e)!=0, and hence identically. Thus either db_x0=0 or Hess(theta)_x0=0.

Choose a nonnegative two-dimensional bump chi of integral one in a surface chart centered at x0 and the REAL finite control

    rho_delta(x)=delta^-2 chi(x/delta)/R(x).

Its Dirichlet datum rho_delta g converges to exp(i theta0) delta_x0. In either jet alternative above, on the shrinking support

    |(b(y)-b(x)) sin(theta(y)-theta(x))|
          <=const delta^2 |x-y|^2.

The real-kernel part of the Hessian is therefore O(delta): its remaining |x-y|^-1 singularity averages to O(delta^-1), multiplied by delta^2. The lower terms are smaller. The smooth B/radiation terms survive exactly, suggesting the necessary point inequality

    ||Q K_BC(.,x0)||_L2(B)^2
        -2 k b(x0) ||F_C(.,x0)||_L2(S2)^2 >=0.              (CP)

If (CP) is negative, either the nearby principal-symbol condition already gives descent, or this actual finite point-concentrating control gives a negative COMPLETE Hessian and then physical descent. This is a new test at critical phase points that the earlier E formula explicitly left unconstrained. The packets are smooth for every positive delta; no point source is called a physical deformation.

The same retained self-consistency gives |q(x0)|^2<=||z||^2||Q K_BC(.,x0)||^2, with q=i b conjugate(g). It supplies a LOWER B-cost bound, not the upper bound needed to force (CP) negative. No sign of b at all actual phase extrema has been established.

## 3. Nonlinear repair of the tested small component

The complete scaled boundary equation in III is uniform for the entire small smooth reference-graph ball, not finitely many modes. Its leading objective coefficient is -epsilon Cap(K_h) phi(c). Differentiating with respect to size and center while holding the ACTUAL smooth h fixed gives

    partial_epsilon J=-Cap(K_h) phi+O(epsilon/R),
    partial_R J/(epsilon alpha)=-Cap(K_h) partial_R phi/alpha+O(epsilon/R).

Cap(K_h) is positive and uniformly bounded away from zero in that small reference ball. The same rotating pair therefore prevents simultaneous vanishing, uniformly for all those smooth real h. Thus a full nonlinear near-sphere correction inside this uniformly controlled shrinking-component family cannot create the required stationary seed either. This is a restricted physical obstruction; it does not exclude finite-scale, distant-from-spherical, or geometrically degenerating reference shapes.

## 4. What actual safe steps would require

For a fixed negative direction H(rho)=-h<0, a smooth ambient extension V supported away from A,B gives an admissible graph when |t| ||DV||<1/2. On a smaller interval a combined-field inverse bound follows from ||A0^-1(A_t-A0)||<1/2. With finite |J'''|<=M, the actual decrease is at least h t^2/4 for |t|<=3h/(2M). These estimates retain the full response; they are neither prescribed uniform constants nor an inverse theorem.

For contour packets ||rho_delta||_C^m grows like delta^-m-1; for point packets it grows like delta^-m-2. Unit-cost normalization multiplies the negative Hessian by the reciprocal square of that cost. The actual admissible/Taylor step can shrink further. The old high-frequency proof and these new concentration limits therefore do not by themselves supply an effective infinite correction.

An exact compactness route would require, for example, ambient maps fixing A,B and infinity in a fixed compact set, uniform bounds for their derivatives and inverses at every required order, positive separation/reach, and actual J_n->0. C-infinity precompactness would then give a smooth nondegenerate limit and fixed-boundary inverse continuity would pass the COMPLETE trace to zero. These are geometric/field obligations, not established consequences of descent. The small-component test keeps bounded support/separation but explicitly violates reach and inverse control, and its actual residual stays positive.

Taking a minimum in a compact constrained shape family also does not construct an unconstrained stationary point: its boundary constraints may be active and may forbid some real normal directions. No such interior minimum, global phase-lock realization, uniformly controlled descent sequence or exact second wall has been produced.
