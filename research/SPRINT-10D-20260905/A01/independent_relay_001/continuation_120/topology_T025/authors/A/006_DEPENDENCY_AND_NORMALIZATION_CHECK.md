# A006 — dependency reconstruction and checks on the global prolate attempt

AUTHOR_RESEARCH self-check, not independent verification. A001–A005 remain unchanged. No proof-verification tool was called.

## Exact exterior mapping used in A004

For a fixed bounded C-infinity obstacle D with connected exterior and k>0, the outgoing Dirichlet solution operator satisfies

    P_D:H^(1/2)(partial D)->H^1(G_D intersect B_R),
    Lambda_D:H^(1/2)(partial D)->H^(-1/2)(partial D),

boundedly, for every fixed enclosing sphere B_R. Only the scattered solution is outgoing. All boundary data and angular modes are retained. No assumption on the interior Dirichlet spectrum is required.

Reconstruction sufficient for its use here: lift the boundary datum by a bounded H1 trace extension in a fixed collar. On the exterior annulus impose the exact outgoing spherical DtN on the outer sphere. Its all-degree multipliers are k h_l^(1)'(kR)/h_l^(1)(kR); their difference from the Laplace multipliers -(l+1)/R is a compact H^(1/2)->H^(-1/2) operator. The shifted volume form is coercive; compact perturbation gives index zero. A homogeneous kernel field extends outgoing past the sphere. Imaginary Green identity forces zero far field, and the spherical expansion followed by connected unique continuation gives zero. Thus the variational inverse is bounded. The lifted forcing has norm bounded by the boundary H^(1/2) norm, so the H1 solution is bounded. Its weak conormal, defined by Green identity with a bounded trace lifting, is bounded in H^(-1/2). This proves the mapping needed in A004.

The all-sphere/Fredholm argument was read in the exact C097 proof section7 (lines208–269) in addition to sections1–5. These are established PDE mechanisms, not a claim of new operator theory. Section6 and the final theorem restatement were not needed/read as premises. No numerical constant or uniformity over degenerating geometries is claimed.

On the fixed prolate surface xi=a, partial_nu=m(eta)partial_xi with m a fixed smooth strictly positive factor. For boundary value S_n, uniqueness plus separation gives radial quotient H_n(xi)/H_n(a). The conormal is m(eta)[H_n'(a)/H_n(a)]S_n. Multiplication by m and m^-1 is bounded on H^(-1/2). Angular ellipticity for A_f gives ||S_n||H^(1/2)<=C(1+n)^(1/2), and dual pairing against S_n gives ||S_n||H^(-1/2)>=c(1+n)^(-1/2). Hence the linear bound on the radial quotient is justified, with no hidden lower bound for H_n(a).

## Source normalization and absence of endpoint sources

For K=exp(i|x-y|)/|x-y|, (Delta+1)K=-4pi delta_y. Therefore (4.1) has only -4pi h(t)dt on the real focal segment as its distributional source. It has no point sources inserted at the endpoints and no surface sources in fluid. Near an interior source point, integration of 1/sqrt(rho^2+(z-t)^2) gives -2h(z)log rho plus a bounded term. In prolate coordinates this is -h(f eta)log(xi-1) plus bounded terms at fixed interior eta.

For a direct all-angular projection justification, integrate the projected equation over 1<xi<1+epsilon with a smooth angular test S_n. The angular and Helmholtz volume terms tend to zero because the logarithmic singularity is locally integrable. The tube flux has factor 2pi f(xi^2-1). Its distributional source equals -4pi f int h(f eta)S_n(eta)deta. Thus the limit of the projected radial flux is -2d_n. The outgoing radial H_n has limiting flux 2B_n, so its coefficient is -d_n/B_n. No endpoint delta survives: the original integral has only the stated absolutely continuous line measure; small balls around the two endpoints have source mass tending to zero.

One may establish this for smooth h first. A004 proves its density is smooth by complete summability, and trace continuity passes finite smooth angular-density sums to the full density. The old source-free physical field is evaluated only in its own exterior; the explicit interior-source extension is used only after it has been constructed and identified.

## Infinite-order and support checks

1. The incident I_n satisfies I_n=I_n(1)P_n because it is regular at xi=1. This does not require I_n(a)!=0; some low d_n may vanish. It only requires the entire projected plane and ordinary regular-singular uniqueness.
2. Choosing large X in the decay proof changes the finite threshold N_X and constant C_M, not the geometry, original source, or summation limit. The conclusion is rapid exponential coefficient decay for the ONE fixed f,a. It is not a uniform estimate over all parameters.
3. B_n may depend strongly on n. Only its ratio with H_n(a) is used, and A004 bounds that ratio. No arbitrary normalization cancels an actual source factor.
4. Local holomorphic bounds for S_n scale the first-order ODE by 1+n, so their growth is exp(Cn), rather than the insufficient crude exp(Cn^2). This is why the proved arbitrary-exponential d_n decay pays analyticity of h.
5. Real analyticity only on the OPEN segment is enough to force full essential support. No endpoint value, sign or zero-free h assumption is needed.
6. Fourier injectivity is used for compact L1 densities, not arbitrary distributions of infinite order. Extending h by zero is legitimate in that space. Different focal intervals are detected through the entire transform, not through a finite angular cutoff.

## Steering and scope controls

All visible lead steering was incorporated: time reversal has its correlated Herglotz correction; the stronger OLD C081 phase obstruction supersedes the weak critical-normal alternative; finite interpolation and the exact optical identity are compatible and insufficient; common full-wall analytic domains and source costs were tested using C004. A003 is a diagnostic, not the proposed main output or a frozen carrying proof.

The global attempt A004–A005 changes the construction selection: one exact prolate generator is realizable, but no distinct axial prolate partner can share it, including changed centers/focal lengths. Extending that last statement to a general nonspheroidal second wall is the FIRST UNPROVED step and is not taken. No conclusion about all positive radial walls, all SC, or all CB follows.

Current mathematical conclusion is scoped AUTHOR_RESEARCH with potential dependency scrutiny needed, not an accepted theorem. B/C/lead have not been represented as reviewers of this new proof. Known denied memory/search/fresh tools remain untouched; backend and global queue remain UNKNOWN.
