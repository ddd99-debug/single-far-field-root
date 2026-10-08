# C2-003 — bounded-support actual target obstruction and two-material test

AUTHOR_RESEARCH / CHECKPOINT. This extends the directed D005 cap test by combining it with exact actual optical compatibility. It is not a nonlinear exclusion theorem.

## Reconstructed cap and exact all-target consequence

For a fixed actual D, choose R0 so the full product differs from exp(ik(d-theta).x) by at most1/4 whenever |x|>=R0. On R0<=|x|<=R and chordal cap |theta-d|<=a_R=min(1,1/(2kR)), Re g_x<=-2pi. Thus any normalized nonnegative smooth cap test psi_R gives

 2pi sum a_j <= -Re int psi_R v <= ||psi_R||_2 ||v||_2,
 v=sum a_j g_xj, a_j>=0.

For bounded R, a sequence of such packets bounded in L2 therefore has bounded total coefficient mass and bounded angular derivatives of every fixed order. Subsequences converge uniformly. Every packet has Lambda_D(v)=0 by C2-002, so any L2 limit still satisfies Lambda_D=0.

Every NONZERO actual same-plane difference Delta=F_B-F_D has Lambda_D(Delta)=c||Delta||_2^2>0. Therefore Delta is OUTSIDE the L2-CLOSED bounded-support remote positive cone, without any assumption on Re int psi_R Delta. This strengthens the cap-sign-only conditional target test. It does NOT exclude unrestricted centers or nonlinear finite additions.

A quantitative error floor follows from the cap mass bound plus a spherical cap estimate for the forward evaluation anomaly. It is supplied in PROOF.md; it degenerates with R and uses actual fixed-D derivative constants. Thus it does not contradict unrestricted L2 density.

## One meaningful alternate use: changing both actual materials

Set A=F_D1, B=F_D2, F=A-B!=0. Let v1,v2 be positive derivative packets for their OWN actual backgrounds, so the residual derivative is w=v1-v2. The separate optical tangent functionals give the exact algebra

 Lambda_D1(w)=2c Re int bar(F)v2.

To have w=-F, a necessary scalar condition is

 Re int bar(F)v2=||F||_2^2/2.

D002's same-source sign argument (or the completed L2 polar result) applied to the actual background D2 and the actual smooth F supplies a genuine remote center x with Re int bar(F)g2_x>0. Therefore the single positive coefficient

 a=||F||_2^2/[2 Re int bar(F)g2_x]

makes v2=a g2_x satisfy this scalar condition EXACTLY. The required target v1_target=v2-F then obeys Lambda_D1(v1_target)=0. This pays one real optical compatibility coordinate using an ACTUAL second-material bulb, not a free complex load.

First new unpaid arrow: realize v1_target, in a norm retaining the required complete physical matching and with useful finite positive coefficients/locations, by first-material controls while both actual nonlinear responses remain controlled. No bounded-support cone theorem or full two-material inverse is asserted. The positive coefficient may be huge. M owns interaction, finite radii, connected-root and strong geometry costs. The one-material mass bound does not transfer to w, because the two signed cap contributions may cancel.
