# Quantitative stronger-control remainder attempt and its first missing estimate

This is a researched failed closure, not a claimed uniform remainder. It concerns the same selected degree-8 radial segment and the actual complete unit-plane solutions at every point of that segment. The successful endpoint/source certificates remain separate.

Write all quantities at normalized k=1. The Bernstein-box reach lower bound 3/20 gives curvature operator norm at most kappa=20/3. The exact radial control has |eta|≤2 and |grad_S eta|≤8. For a=omega·nu and h=eta a,

    |grad_Gamma a|≤1/r+kappa≤5/29+20/3,
    |grad_Gamma eta|≤(5/29)|grad_S eta|,
    |h|≤2,
    |grad_Gamma h|≤8·5/29+2(5/29+20/3)=1310/87=:D.

These follow by differentiating omega=(y−c)/r and using the induced radial metric; they are uniform along the coefficient segment. In original coordinates |h|≤2/k and its spatial gradient bound is the same dimensionless D. The exact tangential radial-coordinate velocity tau=eta omega−h nu has magnitude≤2. Thus this selected control does have a concrete stronger regularity cost; it is not a high-frequency amplitude-only control.

For every complete current total field on the segment, the original plane and the explicit DtN bound give

    Q0:=||q||₂≤16sqrt(512pi).

The actual second Euler boundary source from PROOF.md(2.1) satisfies

    ||z|Gamma||₂
      ≤2||h||_infty[8||grad_Gamma(hq)||₂+7||hq||₂]
        +[2kappa||h||_infty²+2||tau||_infty D
           +kappa||tau||_infty²]Q0
      ≤(36D+136)Q0+64||grad_Gamma q||₂.                 (U1)

The first line keeps the full exterior DtN and actual q. In particular it does not replace q by the trial normal derivative. If an explicit finite uniform bound Q1 on ||grad_Gamma q||₂ for each side along the WHOLE segment were available, then integrating the true second derivative and using the proved response map would yield

    ||R(t)−R(0)−tJ||₂
      ≤t²·16sqrt(4pi·512pi)[(36D+136)16sqrt(512pi)+64Q1]

for 0≤t≤1 when Q1 bounds each side. The factor1/2 from Taylor's integral cancels the two-side sum. This displayed implication is conditional; no value is asserted for Q1 and no uniform numerical K is claimed. Even its known Q0 contribution is very crude, so merely proving finiteness would not make this a useful step bound.

The first unsupported implication is an explicit, sufficiently sharp uniform estimate for the tangential derivative of the ACTUAL physical Neumann traces, or a sharper reciprocal replacement that avoids it. The continuous primal trace certificates give ||partial_nu(U−V)||₂ via8G+7q0; they do not give ||grad_Gamma partial_nu(U−V)||₂. Differentiating that estimate without a higher boundary regularity argument is invalid. Smooth dependence and compactness of a finite coefficient box imply qualitative bounds but do not supply the required numerical value. No inverse theorem is used to hide this gap.

A concrete next repair is a complete H¹ estimate for the DtN image of the certified primal residual, with explicit geometry constants, or an exact continued-path trial construction which bounds the true differentiated fields uniformly. It must also address the large constants in (U1). The separate high-frequency theorem rules out replacing this task by a universal amplitude-only K. The successful selected finite remainder does not supply Q1 and cannot close this arrow by itself.
