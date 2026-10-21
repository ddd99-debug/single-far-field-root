# Coordinator carrying audit 008 — author-side only

Observed 2026-10-21, C157 same activation. No independent verdict is assigned here.

Read in full: PHYSICAL_PREPARATION.md; SURFACE_CERTIFICATE_PROOF.md; WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md; FREQUENCY_CERTIFICATE_PROOF_001.md; audit_frequency_surface_001.py; audit_frequency_point_003.py; run_frequency_surface_001.py; combine_full_box_001.py; FREQUENCY_POINT_CERTIFICATE_002.json.

Checks reconstructed:
1. Error w=u_h-U_K is homogeneous and outgoing in the entire actual exterior because every artificial approximation source is strictly inside K. Both Dg and Sq terms remain in its representation. Multiplier Q has the correct exterior orientation; its nonnegative exterior integral gives integral Q<=0, hence r_*X^2<=2BX+R T^2.
2. Scaling uses kappa=rho k and x0=r_*e2; p(x0)=1. An actual positive point trace excludes equality of complete far fields through physical uniqueness and Rellich, without asserting the same lower bound for far-field norms.
3. Six-face physical metric and area remain those of the quartic, not a spherical or polygonal surrogate. The Gauss-Chebyshev norm estimate applies frequency by frequency to the scalar spatial interpolant, and the separate derivative interpolants; it does not differentiate a piecewise interpolation remainder.
4. The circle Chebyshev contour lower bound is valid: |z/h|<=(|w|+|w|^-1)/2 implies |w|>=tau/h+sqrt((tau/h)^2-1). The one-complex-variable slice estimates suffice for tensor telescoping.
5. The degree-five frequency family is an exact outgoing field. Its Q8 polynomial is only an evaluation device; the value and derivative exponential tails must remain in the final budget.
6. The whole parameter rectangle includes kappa=rho*k for the original box. Coefficients and source locations are fixed exact dyadics. The point proof uses its own changed-family data, not the old centre certificate.
7. audit_frequency_point_003 repairs the absolute operation count previously queried. Audits001/002 and certificate001 remain preserved as superseded author computations.

Still required: all192 full-frequency stripes with exact code/input binding, actual positive margin from the full combiner, frozen complete proof and independent native review. This audit does not certify uncomputed stripes or promote any author formula to acceptance.
