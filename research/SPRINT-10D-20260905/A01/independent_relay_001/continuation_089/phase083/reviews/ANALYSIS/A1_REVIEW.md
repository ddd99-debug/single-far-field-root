# Independent analysis review of the first actual step

NONAUTHOR; RH_MODE=RETHLAS_ONLY. This review concerns A1/PROOF.md and the selected exact first update from A2/CURRENT_00.json to UPDATE_00.json. New escape-step work is outside this review. Original full-class inverse obstacle problem: unresolved.

## Result and exact scope

No unsupported implication was found in the selected-step certificate. The packet supports an actual real two-wall derivative, its actual common component, strict first-order descent, strict finite full-response descent, and an enclosure of that one finite nonlinear remainder. It does not supply a uniform quadratic remainder constant on a neighborhood or a convergent continuation.

The exact outward physical enclosures at normalized k=1 include ||J|| in (21.3229648311,21.3400702961), ||C|| in (10.1301808963,10.1387336289), Re<R,J> in (-460.478715,-457.221141), and ||R_new-R-J|| in (1.9987196415,2.0158750211). These are deliberately wider display bounds; the integer endpoints in PHYSICAL_ENCLOSURES.json carry the result. Norms divide by the original k and the inner product by k^2. They are far from zero-data equality.

## Physical and analytic reconstruction

The fixed-domain pullback keeps the exact prescribed incident plane and outer outgoing boundary operator. Its Neumann-series differentiation is local for each fixed smooth direction; it is not treated as a quantitative uniform inverse. Twice differentiating a straight radial path retains the tangential velocity terms. The boundary source -2h Lambda(-hq)+(Hh^2+2tau.grad h-II(tau,tau))q has the correct sign and reduces to the fixed-normal formula when tau=0.

The complete exterior Morawetz estimate gives ||partial_nu e||_2<=8||grad_Gamma b||_2+7||b||_2 on the protected radial box. Reciprocity is used with the full sound-soft solution for exp(-iy.theta) on the same obstacle. Its normal derivative is bounded by 16 sqrt(area), giving point error <=16sqrt(area)||b||_2 and full L2 error <=16sqrt(4pi area)||b||_2. These bounds account for the complete physical outgoing correction, with no unknown-mode tail assumption.

The optional angular H2 estimate was checked separately: the incident rotation derivatives and their spatial gradients have bounds 10,11,110,131, yielding reciprocal normal bounds 169sqrt(area) and 1949sqrt(area). The identity 16^2+6*169^2+9*1949^2<5862^2 gives the stated spectral H2 control. Point errors are obtained directly, not from an L2-to-point embedding.

For e=U-V with trace -b, radial differentiation retains the nonzero tangential trace derivative: ||partial_r e||_2<=9G+7q0. Consequently the actual selected derivative-source error is bounded by sqrt(area)d0+||eta||_infinity(9G+7q0). This closes the exact early hostile concern that fitting the load from a trial normal derivative does not by itself certify the physical shape derivative.

Every eta is the exact decimal endpoint difference. Its maximum coefficient magnitude is 1/2; Bernstein first and second difference bounds give |eta_mu|<=2 and great-circle second derivative <=16. Physical normal velocity is eta(omega.nu)/k. Thus this is a legal smooth real direction with finite quantified cost. The correct common response C is obtained from the same two physical derivatives and is not prescribed independently.

## Exact computation and independent execution

The derivative certificate covers all 512 rational meridian cells, both poles and both complete walls, with order-20 Taylor jets, outward 256-bit dyadic arithmetic and Cauchy radius 1/64. Its majorant includes the radial derivative of every finite Hankel term. The trial singularities stay at the solid centers. All-angle integrals include the full translation exponentials and exact polynomial moments with explicit exponential remainders.

Independent copies of directional_norm_certificate.py and physical_enclosures.py were executed. Their outputs are byte-identical to DIRECTIONAL_NORMS.json (SHA256 9be036953cfae3ad317b48f614622a5162ddf33aefaadb099e81d1e5fec28e03) and PHYSICAL_ENCLOSURES.json (ab0b44f5fc85278bf68a6e14e5ac7b9c9142dd270fc9c50d594775a9cb9a9191). The complete derivative-wall computation was also rerun. Every mathematical interval and input hash agrees exactly; only elapsed time and relocated input path names differ. The source defects are bounded by 7.900042381344266e-12 and 4.732721930394791e-10. Raw logs and exact copies are retained in independent_derivative and independent_a1.

The same independent context executed optical_consistency.py. Its output is byte-identical, SHA256 7f849f35a9cbeda72f60637274519af6108a0abb226f2f9977de264459a9b008. The optical derivative functional is in (-1.464389,-1.441312), using the separately justified forward-point C error and the complete M,C inner-product error. This is a consistency check of the reused identity, not a new controllability premise.

## First unsupported extension

The first open arrow is uniform affordable realization of further residual-decreasing real controls, with a useful remainder in a specified stronger control norm and sufficient regularity/geometry control for continuation. Replacing the one measured remainder by a uniform K would be unsupported. The separate high-frequency theorem explains why K||h||_infinity^2 on the entire smooth control space is unavailable, but does not settle stronger norms or this finite family.

No reviewer-authored proof repair is included. This is an independent scoped mathematical/computational review, not a verifier-service return or root claim promotion.
