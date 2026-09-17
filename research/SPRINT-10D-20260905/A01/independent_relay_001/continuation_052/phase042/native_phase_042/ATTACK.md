# Downstream actual-wall repair tests

AUTHOR_ONLY, outside req1 unless a formula is explicitly included in its complete S/P. These tests do not claim original uniqueness or a physical counterpair.

## 1. Why the full half-space boundary theorem is not an internal-wall theorem

For s with compact sources below z=0, its Fourier modes on z>0 satisfy partial_z s_hat=i gamma s_hat. The complete plane p remains separate; for d_3<0 its vertical derivative has the opposite branch. A zero trace on boundary K is not a zero trace on z=0. No application of half-space uniqueness can omit the unknown plane trace s(x',0).

Localizing a hypothetical physical zero chamber also does not remove that datum. If U is smooth on closure(K), solves Helmholtz there and is zero on its whole boundary, put W=1_K U, extended by zero. With nu_K outward and h_K=partial_nu_K U,

 (Delta+k^2)W=-h_K delta_boundary(K).

This has the opposite sign from the exterior zero extension in P section1. For EVERY real transverse xi, set gamma=sqrt(k^2-|xi|^2) on the upward/decaying branch. The ENTIRE test exp(-i xi dot x'-i gamma z) solves Helmholtz, even in the evanescent region. Green's identity gives integral_boundary(K) h_K exp(-i xi dot x'-i gamma z)=0. Thus even the COMPLETE propagating-plus-evanescent amplitudes of this compact source vanish; h_K need not vanish. The layer recreates W inside K and zero outside. This is the familiar nonradiating Dirichlet source identity with its full complex tests, not a new source-erasure result. It identifies precisely why including evanescent modes does not fix this localization step.

## 2. Enforcing the actual old wall is a separate equation

Req1(C) keeps that equation on a fixed source wall and shows its FULL trace norm must diverge for the selected Runge approximants. Therefore one cannot call the below-plane source densities normal derivatives of the fixed physical obstacle. Nor can one force the old wall afterward by subtracting its actual outgoing Dirichlet response and retain the target approximation: with b_n=U_n|boundary D, subtracting E_D b_n gives EXACTLY U_D for every n, throughout the exterior. It does not leave a small residual correction near K. U_D cannot equal the entire radial v on K, by the incoming-coefficient contradiction in the proof. This is an executed exact repair calculation, not a hypothetical numerical conditioning explanation.

## 3. Varying actual source walls and the next missing estimate

Allowing D_n to vary is not covered by req1(C). Here is the precise possible escape. Suppose all closure(D_n) lie in a fixed lower ball B, closure(K_+) is outside closure(B), and the ACTUAL physical fields U_(D_n) converge to v on K. If their scattered Dirichlet traces on the whole sphere boundary B were bounded in H1/2, the outgoing Dirichlet solution map for the exterior of this FIXED ball would be compact into L2(K), by the same lift/inverse/compactness argument in P. A weak subsequence of these traces would have a genuine outgoing limit s outside B. It would satisfy p+s=v on K and hence throughout connected exterior(B), impossible at infinity. Thus such a physical sequence, IF it exists, requires unbounded scattered H1/2 trace on that fixed enclosing sphere.

This is a necessary escape under an assumed actual sequence, NOT a construction of that sequence or a uniform bound prohibiting it. The original class gives no uniform boundary charts, channel widths, normal-density bounds or exterior inverse constants over D_n. The fixed-D inverse in F cannot simply be made uniform. Internal cavity amplification from earlier phases does not establish divergence or boundedness on this exterior sphere; they are different norms and domains.

The additional primary bound test in LIT item4 does not fill this gap. Its frequency asymptotics fix the obstacle first (and either require nontrapping or average in frequency). Scaling the unknown D_n to make the frequency large also changes the obstacle in that theorem and does not manufacture uniform constants or remove the frequency average. No interchange of these quantifiers is made.

Attempted repair: try to get this exterior trace bound from passivity. The exact outgoing sphere expansion has Im T_l=1/(k R_B^2 |h_l(kR_B)|^2)>0 for every mode. But at fixed R_B these weights decay factorially with l. The imaginary energy/optical identity therefore does not by itself bound the H1/2 norm of the COMPLETE trace. Replacing this weighted radiation norm by an unweighted analytic or Sobolev norm is the first unsupported line of that repair. No arbitrary high-mode load is asserted to be a physically realized plane response. A new theorem using the actual zero-wall source and coefficient-one plane would be required.

## 4. Exact status

The qualitative conjecture in NEXT_ACTION has neither been proved nor refuted. The quantitative substitute based on source location and the outgoing branch alone fails in the larger active-source class, and its attempted conversion to a fixed physical wall fails exactly by section2. The variable-wall/passivity repair stops at a genuine missing estimate on actual fields, not at an established physical blowup or nonexistence result. Even a successful bound excluding the particular entire radial limiting profile would not by itself exclude an exact nonround added zero wall. No claim here settles the original transverse or general nested alternatives.
