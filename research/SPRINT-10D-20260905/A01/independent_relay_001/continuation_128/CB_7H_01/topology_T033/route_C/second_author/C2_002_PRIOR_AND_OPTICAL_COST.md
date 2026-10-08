# C2-002 — prior correction and a source-correlated stronger-norm obstruction

AUTHOR_RESEARCH. Directed reuse is explicit; terminal verdict CHECKPOINT.

## Exact prior correction

The full positive cone proof located by the C107 index is continuation_069/phase063/P_CORE.md, blob8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9, section2. Its output is the real closed local solution space in L2(shell) plus whole-wall L2 trace. The adjoint is outgoing from bounded sources, allowing a one-frequency ray argument. The directed continuation_071/phase065/P_CORE.md blob34ce50e... instead carries finite positive-ball moment control and physical cost tests. Both are old mechanisms. The present L2 far-field adjoint has both incoming and outgoing terms, so its annular extension is a functional-space addition, not a new source-controllability paradigm.

The optical identity and actual residual difference identity are also old: fully read blobs40f4c6611b04894875605629f75bbd6a31ade4f2 (original-plane momentum proof, sections1-4 used) and a67f1c58f873ebf7316c2e1d47a4a6526abe4176 (phase082/RADIAL_OPTICAL_COMPATIBILITY, sections1-3 used at epsilon=1). No acceptance label is used as a premise. No public theorem is imported.

## Actual response calculation

Write A=F_D for the complete actual far field, c=k/(16pi^2), and define on continuous angular functions

 Lambda_D(v)=Im v(d)-2c Re int bar(A)v.

Exact original-plane flux gives Im A(d)=c||A||_2^2. D003's full smooth small-ball expansion A_epsilon=A+epsilon g_x+O_C1(epsilon^2), inserted in this exact identity, gives Lambda_D(g_x)=0 for every actual remote bulb. Thus every finite real combination, in particular every positive combination, lies in ker Lambda_D.

For another actual same-plane obstacle B, put Delta=F_B-A. Subtracting their exact flux identities gives

 Lambda_D(Delta)=c||Delta||_2^2.

If Delta!=0, it is therefore NOT in the exact real linear span or exact positive cone of the g_x. Nor can finite packets approach Delta in any norm controlling both forward evaluation and L2. This is a source-correlated obstruction, not a free matrix or freely prescribed output. It does not contradict possible L2 density because evaluation at d is not L2 continuous. It does not exclude a nonlinear physical correction: its own exact identity has quadratic right side c||actual increment||_2^2.

## Quantitative cost test to finish

For packet v=sum a_j g_xj with a_j>=0 and ||Delta-v||_2<=eta, the error e=Delta-v obeys
 Im e(d)>=c||Delta||_2^2-2c||A||_2 eta.
Hence for eta small enough, |e(d)| is bounded below by a fixed positive delta0. A spherical cap and the actual Lipschitz constant L=||grad_S2 e||_infinity give eta>=const*delta0^2/L once eta is small. For this fixed D, the full plane-plus-scattering kernel obeys ||grad_S2 g_x||_infinity<=C_D,R,k(1+|x|), |x|>R. Therefore any such improving packet must obey

 sum a_j(1+|x_j|) >= [const*delta0^2/eta-||grad Delta||_infinity]/C_D,R,k.

This is a necessary derivative-coefficient/location budget; it is NOT an upper bound, a many-body estimate, a bound on every nonlinear geometry, or a proof that physical radii cannot be jointly rescaled. It is a direct test of the missing bounded-cost inference from positive cone closure. Detailed constants/proof follow in PROOF.md.
