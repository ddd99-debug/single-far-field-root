# Independent all-azimuthal kernel attack: preliminary deductions

AUTHOR research, not a verifier report. Read completely: the root scalar-kernel/QTAIL-invariance argument in tool 0aa3f2, and the current complete generic proof (23238 bytes) in tool d7ccb3. No old verdict is used. This note precedes receipt of any successful new finite computational condition.

The scalar m=1 classification and quadratic-source computation reconstruct correctly: the only scalar homogeneous freedom is i eta h1 chi, eta real. Its exact quadratic source change is -2 eta^2 y1(r) rho at both walls, supported only in l=1. All high scalar coefficients and the literal QTAIL are unchanged. The signs in the l=1 compatibility and real outgoing coefficient also agree.

For every fixed m>=0 the existing angular identity and tridiagonal reduction hold with the same formulas. In particular kappa_j^(m)<=j/4 for j>=m, uniformly in m. The exact difference

    kappa_j^(m)-kappa_j^(m+1)
      =(j-m-1)(j+m+2)/[2(2j+1)(m+1)(m+2)]

is nonnegative for 0<=m<=j-1. Consequently, if an exact four-term coefficient row bound is below one for a baseline m_*, it dominates every m>=m_* on the relevant indices n>=m+2. At the first row x_m=0 and kappa_m=0; no lost lower equation is needed for this injectivity reduction.

The initial proposed baseline m_*=4 condition has FAILED in root's actual finite calculation: root reported tool d67393 exit0 and row n=6 approximately 1.4533819255394105>1. This is failure of a sufficient diagonal-majorant hypothesis, not failure of m4 invertibility. This note preserves that failed route. The raw diagnostic will be copied after direct read; the reported decimal is not an exact inequality premise.

The fallback analytic theorem is already clear: finitely many exact head inverses plus the common tiny tail imply injectivity; alternatively a later baseline m_* may give a uniform direct Neumann argument for all m>=m_* while only lower m need head LU. No successful numerical certificate is assumed at this stage.

Smooth fixed-azimuthal spherical coefficients are rapid in the unnormalized R_l^(m) basis because its squared norms differ from normalized spherical harmonic norms by a fixed-m polynomial factor. Fourier pairs are (m+2,-m), derived globally from G=-A_r chi H with H real, without dividing by chi at the poles. Killing each fixed pair needs no estimate uniform in m. The scalar sector is then the only remainder by completeness.

For branch scope, it suffices to state a common-domain outgoing Helmholtz family with C2 parameter dependence in C-infinity on compact annuli and C2 real smooth radial wall graphs through both seed spheres, with the specified affine incidence. Its first and second parameter derivatives are outgoing: each incoming separated coefficient vanishes identically in the parameter, and smooth traces yield the whole Sommerfeld condition by dominated summation. This closure must be proved, rather than merely differentiating a pointwise radiation limit. Nothing here addresses other incidence paths, unrelated seeds or global physical uniqueness.
