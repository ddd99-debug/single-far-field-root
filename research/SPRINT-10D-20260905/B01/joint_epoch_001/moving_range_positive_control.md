# What the moving-width obstruction leaves viable

These are author calculations extending the interpretation of J14. They are not a separately verified nonlinear existence theorem.

## Actual diagonal range, with membership proved coefficientwise

For the exact spherical family put eta_delta=log(B_delta/A_delta) and choose fixed sigma,s. The physical input fiber is X=H^s_sigma; the physical output fiber is Y_delta=H^s_(sigma+eta_delta). Its identification with X is

    (J_delta y)_l=exp(eta_delta l)y_l.

This is an isometric map from Y_delta to X, not a bounded change between fixed physical equal-width spaces. The normalized actual transfer is

    (J_delta P_delta f)_l
       =rho_delta [z_l(B_delta)/z_l(A_delta)] f_l.             (M1)

The uniform compact-complex Hankel calculation in J14 proves that these multipliers and their inverses are bounded uniformly for real delta in a sufficiently small interval. In fact a common small complex delta disk avoids all their zeros and poles: for large l use uniform z_l->1 on compact sets, and for the finite initial l shrink the disk using nonvanishing at the positive radii. The quotient in (M1) is then a uniformly bounded holomorphic operator-valued function, as is its inverse. Cauchy's formula gives bounds for its parameter derivatives.

This is a genuine positive linear control. In the radial family, one can move the output fiber once with the geometry and obtain a bounded analytic family of diagonal isomorphisms. The unboundedness of the identification between different fixed physical fibers is exactly why it does not contradict J14.

## Normalized actual coupled derivative on this radial slice

The same argument applies to

    Lhat_delta=J_delta L_delta : H^s_sigma -> H^s_sigma.

In the finite-band formula (10) of J14, a transfer index differs from its output index by at most six. Multiplying by exp(eta_delta l) therefore cancels the entire degree-dependent radial factor, leaving only fixed-offset exponentials, bounded Hankel quotients, and the continuously varying polynomial coefficients Q_a,Q_b. For terms containing Re or Im of p_l, use their real-analytic complexification (the combination of the h_l and conjugate-coefficient radial functions). The same compact-disk bounds apply. Consequently the normalized family is real analytic in the bounded-operator norm on this radial slice.

This does not assert an inverse. If a particular augmented version at delta=0 were known to have a bounded inverse in these very fibers and with control columns belonging analytically to them, the Neumann series would preserve that inverse on a small radial interval. C8 cannot be substituted without identifying its weighted realization and all these control columns. More importantly, correction of a general nonlinear phase residual moves the surfaces nonradially, which is not covered by this calculation.

## A transfer composition identity that avoids repeated payment

For positive concentric radii r1<r2<r3, the exact diagonal transfers satisfy

    P_(r2,r3) P_(r1,r2)=P_(r1,r3),
    log(r3/r2)+log(r2/r1)=log(r3/r1).

Each equality follows directly from the Hankel quotients. It establishes an explicit range-compatible composition for these actual outgoing fields. The physical Dirichlet trace operators on three strictly nested smooth surfaces satisfy the analogous composition identity wherever the intermediate exterior Dirichlet solution is the restriction of the first: uniqueness of the outgoing Dirichlet problem gives that equality. It alone gives no quantitative analytic inverse estimate on nonspherical surfaces.

Thus one should not infer nonlinear nonexistence from a scheme that incorrectly spends the whole fixed propagation gap at every iteration. The viable research question is whether the actual nonspherical residual and nonlinear remainder stay in a moving range whose changes cost only a summable amount. Membership, multiplication by current phase coefficients, and the normal displacement of singularities remain to be controlled independently.

## Tested finite-resolution condition

J14 gives the actual radial frozen-transfer defect bound

    ||(P_delta-P_0) P_0^(-1)Pi_N||
       <= C|delta|(N+1)exp(C|delta|(N+1)).

This is an operator bound on the retained output subspace in any common diagonal norm. The forward composition has no high-mode leakage in this diagonal example. To keep that defect small, the geometric change must be small relative to 1/(N+1). For a genuine nonspherical Newton iteration the corresponding projected derivative is not diagonal; its commutator and omitted modes must be estimated, rather than assigned the diagonal identity by analogy.

A tentative choice N_n proportional to log(1/||r_n||) could make the product of a rapidly decaying geometric correction and N_n small. This is only a proposed balance. It supplies neither actual residual tail bounds, inverse-range membership, nor the summable analytic-domain losses. In particular it is not a convergence proof and does not connect the auxiliary branch to pure incidence.
