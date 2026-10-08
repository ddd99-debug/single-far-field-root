# B004 — complete ordinary-output interface and coefficient-error ledger

AUTHOR_RESEARCH. Same actual two responses, project4pi convention. This is an integration contract, not a Theta sign. Exact bound computation v3 has now PASSED the squared-sum checks eta1<10^-11 and eta2<3/100 for omitted spheroidal n>=12. A can retain its actual finite n0..11 head.

## Output coordinates and BOTH interfaces

Let e_l=sqrt((2l+1)/2)P_l and F_j=sum a_jl e_l. Put beta_0=0, beta_l=l/sqrt((2l-1)(2l+1)), d_l=1-beta_l^2-beta_(l+1)^2 and b_l=beta_(l+1)beta_(l+2). Multiplication W=1-mu^2 has diagonal d_l and entries-b_l at distance2. It is a positive contraction on L2(-1,1).

At the fixed output cutoff N=24,

 Theta_24=pi Re[sum_(l=0)^24 d_l a_1l conj(a_2l)
  -sum_(l=0)^22 b_l{a_1l conj(a_2,l+2)+a_1,l+2 conj(a_2l)}],

 C_24=-pi Re sum_(l=23,24) b_l{a_1l conj(a_2,l+2)+a_1,l+2 conj(a_2l)}.

Both rows23->25 AND24->26 are retained. All ordinary coefficients0,...,26 must be enclosed. The only omitted matrix block is tail-to-tail, so

 |Theta-(Theta_24+C_24)|<=pi epsilon_1,24 epsilon_2,24 <pi/64000000.

B003 establishes epsilon_j,24<1/8000 for each complete actual response. The band identity follows by applying mu e_l=beta_(l+1)e_(l+1)+beta_l e_(l-1) twice, and the residual estimate is Cauchy-Schwarz with ||Q_24 W Q_24||<=1. No diagonal-only or spheroidal-band assumption occurs.

## Rational computation without square-root rounding

If A stores F_j=sum c_jl P_l, then a_jl=sqrt(2/(2l+1))c_jl. The SAME finite scalar can be evaluated with rational weights:

 diagonal weight D_l=2d_l/(2l+1),
 offdiagonal weight B_l=2(l+1)(l+2)/[(2l+1)(2l+3)(2l+5)].

Substitute c for a and D,B for d,b in the preceding two expressions. This is only a rescaling of ordinary Legendre OUTPUT coordinates. It does not replace the actual spheroidal material or modes.

## Finite actual coefficients and their error sources

With an actual angular eigenfunction u_n=sum u_nl P_l, N_n=sum2u_nl^2/(2l+1), the finite n0..11 contribution is

 c_jl^head=-8pi sum_(n=0)^11 I_(u_n)(a_j)u_nl/[N_n H_n(a_j)].

Each summand needs actual eigenvalue/eigenvector enclosure, normalization N_n, full incident-series tail, full outgoing-series tail and an excluded-zero denominator. The source is the original plane, not a freely chosen vector. The geometric radial-series majorant is lead M002; any actual finite arithmetic must substitute its certified lambda interval and coefficient errors in that bound.

For a quotient t=Iu/(NH), let hats denote chosen centers with errors rI,ru,rN,rH, N>=nu>0 and |H|>=h>0. Then a safe full quotient error is

 |t-that| <=[(|uhat|+ru)rI+|Ihat|ru]/(nu h)
   +|Ihat uhat|[rN/(nu |Nhat| h)+rH/(|Nhat| h |Hhat|)].

This follows by telescoping numerator, N and H; it assumes nonzero displayed center denominators, which must be checked. Direct rectangular interval division with the same excluded-zero bounds is equally valid. It is not permissible to count only eigenvalue error while omitting eigenvector or tail error.

For H=2i V/s, V=sum i^l u_l h_l, if |s-shat|<=rs<|shat| and |V-Vhat|<=rV, then

 rH<=2[rV/(|shat|-rs)+|Vhat|rs/((|shat|-rs)|shat|)],
 |H|>=2 max(0,|Vhat|-rV)/(|shat|+rs).

The V and s radii must include both coefficient uncertainty and their full infinite tails. No radial value from a finite angular vector is treated as the actual one without this budget.

## Vector ledger paying omitted n only once

Let b_j in C^27 be the computed ordinary ORTHONORMAL head coefficients0..26, with certified finite-head vector error delta_j. From B003, omitted actual spheroidal modes have norm eta1<10^-11 and eta2<3/100. Orthogonal output projection cannot increase norm, so total vector errors are D_j=delta_j+eta_j.

Let T be the real27x27 matrix implementing Theta_24+C_24 (diagonal through24 and offdiagonals through row24). It equals the compression of W minus its last-two-coordinate block. Since both W and that block are positive contractions, -I<=T<=I, hence ||T||<=1. Therefore

 |Theta-pi Re<b_2,T b_1>| <= pi[D_1||b_2||+D_2||b_1||+D_1 D_2+1/64000000].

This pays the low-mode coefficient errors, omitted n>=12, BOTH output interfaces and the full ordinary-output tail. It often beats assigning eta_j separately to all27 coefficient disks. If A directly encloses the finite scalar with intervals, add the analogous omitted-mode expression using enclosed exact-head norms and eta_j, then add pi/64000000. Do not pay an error twice or omit it because a different basis was used.

## Remaining first open arrow

The actual n0..11 radial quotients and their propagated finite coefficient intervals must make the COMPLETE scalar enclosure exclude0. This document supplies finite explicit tail/interface costs but no low-mode phases, sign, review acceptance or CB/SC conclusion.
