# Source notes for the high-tail necessary-class calculation

NIST DLMF, paper_id=NIST-DLMF, arXiv id not applicable.

The pages actually opened for this extension were https://dlmf.nist.gov/10.19, https://dlmf.nist.gov/10.53, and https://dlmf.nist.gov/10.47. The first page's proof note explicitly reduces the fixed-argument large-order asymptotic to the defining Bessel series, connection formulas, and gamma reflection/Stirling formulas. We use fixed positive real arguments a,b and positive half-integer orders l+1/2, so no transition-region or complex-order uniformity is assumed.

The necessary estimates can also be justified directly, avoiding an imported asymptotic error claim. DLMF 10.53.1 gives j_l(R)=R^l/(2l+1)!! times a series whose absolute n-th tail term is at most [R²/(2(2l+3))]^n/n!. This yields the relative estimate 1+O_R(1/l).

For y_l, use the exact series obtained from Y_(l+1/2)=(-1)^(l+1)J_(-l-1/2) and j_l(R)=sqrt(pi/(2R))J_(l+1/2)(R). Relative to -(2l-1)!!/R^(l+1), the absolute n-th coefficient is

(R²/4)^n/[n! product_(q=0)^(n-1)|1/2-l+q|].

For 1<=n<=floor(l/2), every denominator factor is at least l/2, giving an exponential majorant with parameter R²/(2l). For n>floor(l/2), the first floor(l/2) factors are at least l/2 and every later half-integer absolute factor is at least 1/2. Their sum is bounded by l^(-floor(l/2)) exp(R²/2), up to a constant independent of l. Thus the full relative remainder is O_R(1/l). This proves the two asymptotics used in HIGH_TAIL_ANALYSIS.md directly from convergent series at fixed R.

For the Legendre polynomial growth bound, the elementary generating function (1-2zt+t²)^(-1/2)=sum P_l(z)t^l implies, by Cauchy's estimate on |t|=1/[4(1+|z|)], a bound |P_l(z)|<=C[4(1+|z|)]^l. Differentiating the generating function in z gives |P_l'(z)|<=C[4(1+|z|)]^l after a harmless adjustment of C. Equivalently one may bound the explicit Rodrigues polynomial coefficients. No Paley-Wiener or nonlinear support theorem is imported.

The actual new native theorem search returned Sneddon-Bessel summation, Meixner-Pollaczek expansion, and oscillatory integral asymptotics. None supplies the missing nonlinear lower bound, and none is used. The returned statements are preserved in HIGH_TAIL_SEARCH_OUTPUTS.json together with the actual primary-page outputs. No useful research paper was imported for this calculation.

