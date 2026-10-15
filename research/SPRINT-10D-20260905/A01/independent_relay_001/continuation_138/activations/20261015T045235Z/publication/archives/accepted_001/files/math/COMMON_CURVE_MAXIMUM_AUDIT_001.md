# Direct audit of the proposed common-curve maximum argument

Status: AUTHOR_RESEARCH. This strengthens the proof details in COMMON_CURVE_RIGIDITY_CANDIDATE_001.md; neither file is independently accepted. Frozen packet 001 is unchanged.

## A strict-subharmonic proof of the disk comparison

Let C be a closed pure one-dimensional analytic set in C_mu x C*_t, locally bounded in t over bounded mu disks. Let Omega be a base disk with compact closure. Suppose F is holomorphic near C over Omega, continuous on its closure after t=0 is added, tends to zero on that added set, and has boundary modulus at most b on C over the base circle. Then |F|<=b on C over Omega.

Here is a proof that avoids assuming a proper projection or following a component to a regular boundary. The added closure is compact. If |F| exceeded b at an interior point, choose a positive number b' strictly between b and that value. On the added t=0 set F=0. Thus, for sufficiently small epsilon>0,

    log|F|+epsilon(|mu|^2+|t|^2)

has a maximum at a point of C over the base interior with t!=0: at the base boundary its value is strictly smaller than its value at the chosen point, and near t=0 the logarithm tends to minus infinity. All coordinates are bounded on this compact set, so epsilon can indeed be chosen without a hidden geometric constant. The function displayed is strictly plurisubharmonic where F!=0. Its restriction to a nonconstant local holomorphic curve branch through the maximum point is subharmonic and cannot have a local maximum. The pullback's Laplacian contains the nonnegative term epsilon times the squared norm of the branch derivative, which is not identically zero; hence the pullback cannot be constant. Contradiction.

This comparison never requires the added set at t=0 to be analytic or to have finitely many incident branches. Only the local analytic curve at the nonzero interior maximum is used.

## Elementary justification of the local branch used at a singular point

A positive-dimensional complex analytic set in a neighborhood of a point in C^2 contains a nonconstant holomorphic disk through that point. For the present zero set this can be reconstructed by one-variable tools. Translate the point to zero and choose a linear coordinate u so that one nonzero local defining function f has f(0,v) not identically zero. In a small v disk, f(0,v) has only its zero at v=0. For small u, Rouche's theorem keeps a fixed finite number N of roots. Their power sums are the holomorphic contour integrals

    (1/(2pi i)) integral_(|v|=r) v^j f_v(u,v)/f(u,v) dv.

Newton's identities therefore produce a monic polynomial in v with holomorphic u coefficients having exactly those roots. Remove repeated factors over the field of meromorphic u germs. Its leading coefficient/discriminant exceptional set in a sufficiently small u disk consists only of possibly u=0. The distinct roots form a finite covering of the punctured disk. A finite power u=w^m removes the monodromy of a chosen branch, and its bounded v(w) extends across w=0 by the removable-singularity theorem.

A sequence of points of the given analytic curve approaching zero with u!=0 lies on one of these finitely many branches after passage to a subsequence. Each remaining local defining function vanishes on that sequence and hence identically on the corresponding disk by the identity theorem. The disk lies in the original analytic set. Its u=w^m coordinate makes it nonconstant. This proves the branch fact needed in the preceding maximum argument without a compact normalization or a meromorphic-end assumption.

The standard closed one-dimensional part of a two-variable analytic zero set is locally the finite union of these branches; isolated zero points are separate. Its connected components are closed analytic curve sets. One can select the connected component containing the wall's zero germ. The later maximum argument needs connectedness and purity, not global irreducibility or a finite-sheeted projection.

## Fiber-envelope audit

For such a C with a global t bound, let r(mu) be the supremum of fiber radii, including 0 for an empty fiber, and u=log r. Positive suprema are attained because a fiber is closed away from zero and bounded. Local boundedness gives upper semicontinuity of r: any sequence realizing a positive limsup has a nonzero convergent subsequence in C. At an empty fiber this also shows r tends to zero, so u is upper semicontinuous with value minus infinity.

If a harmonic function h majorizes u on the boundary of a disk, choose its harmonic conjugate and a holomorphic H with Re H=h. The function t exp(-H(mu)) tends to zero at center ends and has boundary modulus at most 1. The disk comparison just proved gives u<=h inside. This is precisely the harmonic-comparison characterization of subharmonicity. Since the curve is nonempty, u is not identically minus infinity.

A bounded-above subharmonic function on the entire plane is constant. One elementary justification is the Jensen/Riesz mean formula: any positive mass of its distributional Laplacian in a disk forces the means on large circles to increase at least by that mass times log R, contradicting the upper bound. The Laplacian is therefore zero, and the resulting entire harmonic function bounded above is constant by harmonic Liouville. Thus u is a finite constant.

At any attained fiber maximum, t attains its global modulus maximum on C. The local holomorphic-disk maximum principle makes t constant on every branch through that point. The set where t equals that value is then both closed and open in the connected curve: at any of its points all local branches also attain the same global maximum and are constant. Therefore t is constant throughout C.

## Remaining status

Combined with the tanh strip comparison and the explicit all-mode two-phase inequalities in COMMON_CURVE_RIGIDITY_CANDIDATE_001.md, this appears to handle rather than assume away center accumulation. The crucial distinction is that t itself, and both comparison functions, vanish at those excluded ends. No claim is based on extending the field through t=0.

The proposed all-A target proof still requires an independent audit of this complete analytic argument and of its application to the exact physical wall. A full separately numbered packet is being assembled; this research note does not record a successful verification.
