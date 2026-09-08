# Supplemental independent audit of older output/countermodel proofs

RH_MODE = AUDIT_RH. Same inherited model and allowed-history boundary as RESULT.md.

The following three supplied texts were read in their section order after the parent requested this additional bounded audit: `Complete output channels and a sign-free endpoint contrast` (prompt lines 3492 onward), `Exact output transfer, two carrier corrections, and a radiation test` (3986 onward), and `SPECIAL_CARRIER_PRODUCT_IDENTITY.md` (4530 onward). No substantive error or gap was found. No new code replay was needed; the parent had already replayed the supplied exact coefficient checker successfully.

## Complete output channels and a sign-free endpoint contrast

Sections 1–2: the real output multipliers commute with the involutions and parity; their geometric bounds preserve A_s. Cauchy coefficient estimates followed by weighted orthogonal projection prove E_s-to-A_s, with the degree shift absorbed into a geometric constant. The reverse implication follows from geometric bounds on the finite polynomial coefficients. Ordinary E3 products are E3, while E1 times E3 products are correctly retained. The replacement (T-V)q is A4 times A1 only after projection, hence E5.

Section 3: expanding K(P-(1-t²)L#)-K#(P#-(1-t²)L) gives exactly the four load terms, including both signs involving L. The X^0–X^3 decomposition is exact. X^3 and its output are E3, so the remainder and the stated E2 equivalence follow. H^0 and X^0 satisfy #=reflection; their imaginary entire parts are odd. Consequently the even reduction has exactly four mixed products. This does not discard physical G terms or split V across input factors.

Section 4: all six completed products are E1; their Borel transforms therefore converge outside some common circle. The exact pure carrier kernel and compact convergence permit the displayed contour action. The contour never crosses an unknown singularity, and nothing asserts a product factorization.

Section 5: the slit-plane proof works with sigma<s<1/2, because Re(z^s)>=cos(pi s)|z|^s throughout the cut plane. The outer cut-annulus boundary decays, the slit is bounded, and the inner circle tends to the entire value at zero. Letting the damping parameter tend to zero proves boundedness on one ray forces constancy at this strict growth order. Thus a nonzero A=F-G# has a sequence with no linear exponential decay on iT. Along that sequence the forward endpoint exceeds both its backward conjugate and E2 remainders, proving the limsup b. The converse when A=0 is exact cancellation. The even contrast [A(t)-A#(-t)]/2 follows by expanding both values in Ev; the coefficient test is correct. The weaker remainder discussion gives the corresponding smaller growth on the stated two rays, without an E2 conclusion.

Section 6: polynomial completion sets the prescribed first J real coefficients exactly and makes the completed defect Pi P. Its large-carrier assertion uses Re_# on spectral coefficients, not pointwise real parts: odd Gegenbauer indices retain the common -i evaluation phase, even indices are relative spectral errors, and the odd positive Taylor sum is asymptotic to one half the whole sum since C(-s) is exponentially smaller than C(s). Full angular errors are bounded by C(s exp(1/(4T²)))-C(s); C'<=K C gives the required relative O(1/T) bound. All relative o(1) coefficient errors are controlled by the same complete positive sum. T-V contributes only E5. Under B_1=tau_1 A_1 the sequence p_l/Im(tau_l)-i q_a,l is rapidly decreasing (the first term has finite support), so the stated isolated central outgoing solution exists. The construction deliberately imposes q_b=Tq_a-P instead of the physical load law and is not an obstacle pair.

Section 7 retains these scope restrictions. Its historical open endpoint discussion does not contradict or prove the current new contrast theorem.

## Exact output transfer, two carrier corrections, and a radiation test

Section 1 fixes the output basis C_n=P_(n+1)' and finite conventions. Claims A–D do not extend a growing-ray theorem to a decaying ray.

Section 2: Rodrigues integration and the beta moment give beta_(n,r)=L_n^(-1)(n+2r)!/[n!4^r r!(n+5/2)_r]. Inserting exponential Taylor coefficients gives the complete 0F1 kernel with the correct 2^n(3/2)_n denominator. Compact w,t convergence follows from the exponential 0F1 bound and factorial denominator. Borel coefficient extraction and projection under the fixed contour are justified.

Section 3: for the negative half-integer parameter -n-1/2, retaining floor(n/2) denominator factors at least n/2 and bounding every later half-integer below by 1/2 gives the claimed n^(-floor(n/2)) exp(R²/2) whole-tail bound. The first two terms therefore give 1+R²/(4n)+(R⁴/32-R²/8)/n². Division and the positive-parameter 0F1 expansion yield exactly A=(D-z²)/4 and B=(D-z²)²/32+(5z²-D)/8.

Section 4: the finite Gegenbauer lower-power ratios give 1<=E_n(T)<=exp(n/(4T²)) for all n. The two displayed lower terms and remaining exponential-series majorant are correct. Exact normalized radial coefficients are globally bounded; exponential Poisson moment bounds therefore control the entire complement of [mu/2,2mu], including initial modes. In the central interval the angular expansion and inverse Poisson moments give c1=A/(z xi)+z xi/4 and c2=(A+B)/(z²xi²)-3/8+z²xi²/32+A/4. Algebra reduces these to the stated compact formulas. In particular c1=0 and c2=(1-xi²)/(2xi²)>0 at z=b.

Section 5: iterating (n+1)c_(n+1)<=Kc_n gives the precise shifted coefficient ratio needed to bound every nonleading alternating projection term by exp(K²/[4(n+5/2)])-1. This is O(1/n), independent of complex relative errors. The derivative bound C'<=K C controls the complete positive angular sum. Polynomially many exceptional indices are negligible by the explicitly required superpolynomial growth of C. Thus the completed phase-controlled transfer theorem follows with no unproved sign for arbitrary spectral data.

Section 6: the finite Legendre formula gives the displayed positive Taylor coefficients. The exact same-r ratio at n+1 divided by n is b³(2n+5+2r)/[(n+1)(2l-1)(2l+1)(2l+3)], and the stated upper bound follows. The complex error eta_n is a positive weighted average of epsilon_(n+2+2r), hence O(1/n). Convolution with the positive plane coefficients yields (n+1)c_(n+1)<=(z+b³/4)c_n. For each fixed M, the weight at m<=M is O(n^M), while the positive m=M+1 term is of order n^(M+1); hence d_n/c_n tends to one. The full ideal radiation growth follows from factorial bounds and same-phase angular terms; complex tail errors cannot cancel the positive comparison. This proves the stated completed mixed-carrier result, not an actual-N lower bound.

Section 7: Re(tau_l)-nu_l is strictly positive in the large tail by its exact real quotient identity. Two allowed cutoffs differing at one such degree produce a nonzero multiple of P_l' when applied to exp(iat); its input coefficient is nonzero eventually. A nonzero polynomial cannot be o(exp(-a xi T)), so both choices cannot satisfy a universal reflected-decay law. This leaves the actual fixed finite convention intact.

Section 8: multiplication of the independently verified actual Y_l asymptotic and rho_l asymptotic gives gamma=aC and the stated R_rad model. The older text's remaining actual-load boundary is respected.

## SPECIAL_CARRIER_PRODUCT_IDENTITY.md

Differentiating the complete plane Legendre series gives the displayed P_l' expansion. The coefficient identity using M_l=b j_l(b)y_l(b)/(a j_l(a)y_l(a)) is an exact scalar identity for the eventually nonzero tail. Low resonant j_1(a)=0 is not divided out. Multiplying the regular and irregular Bessel series cancels the first 1/l terms; the R² contribution is 2R²/[(2l-1)(2l+3)]=R²/(2l²)+O(l^-3), and the three R⁴ terms cancel at order l^-2. The complete previously proved series tails control higher terms. Therefore M_l=1+(b²-a²)/(2l²)+O(l^-3). The same complete Poisson estimates show the l^-2 multiplier contributes 1/(a²T²)+O(T^-3), giving exactly the special c2 coefficient. This is an identity for a pure carrier test, not for N.

No new external theorem application was introduced in this supplementary audit. The beta, Rodrigues and elementary complex-analysis steps are derived in the supplied texts; primary spherical normalization checking remains with the parent verifier.
