# M001 — complete relative stress and the missing source-preserving variation
AUTHOR_RESEARCH; preparatory identity plus explicit route test. Same J-U001. No foreign acceptance imported.

## Actual full-field calculation
For a complex Helmholtz field U in its own true fluid set
T(U)=Re(grad U tensor conjugate(grad U)) - (|grad U|²-k²|U|²)I/2.
Direct differentiation gives div T=Re((Delta U+k²U) conjugate(grad U))=0. On a sound-soft smooth wall with material-outward normal nu, grad U=q nu, hence T nu=|q|²nu/2.

Extend this stress by zero into its OWN material, purely mathematically. Since the fluid's boundary normal is -nu, the distributional divergence is +|q|²nu delta_Gamma/2. Thus the actual relative stress Trel=1_G1 T(U1)-1_G2 T(U2) has compact support and, for every smooth real vector test X (cut off to equal the desired X on that compact support),
 integral Trel:DX = -1/2[integral_Gamma1 (X.nu1)|q1|² - integral_Gamma2 (X.nu2)|q2|²].    (M1)
All hidden common-fluid contributions remain in Trel. It is not simply T(V), since on hidden common fluid T(U1)-T(U2) includes cross terms.

## Strict nesting checks all signs
For cl(D1) subset D2, Trel=T(U1) in Omega, zero outside. Its outer derivative q2 is in nu2 orientation, inner in nu1. U1 has zero complete shell trace, so integral_Omega|grad U1|²=k² integral|U1|². Taking X=x gives
 integral_Gamma2 (x.nu2)|q2|² - integral_Gamma1 (x.nu1)|q1|²
 =2k² integral_Omega|U1|².                                              (M2)
If the pair were distinct, U1 is not identically zero in the shell by interior UCP from the own connected exterior and fixed plane at infinity. Thus RHS>0. This is actual-source information, but the underlying Rellich identity is STANDARD/REUSE, not a new incompatibility.

Taking constant X gives equality of the complete radiation-force vectors. Taking skew-linear X gives equality of moments/torques. These statements coexist with (M2); they do not force equality of the dilation moments. It would be false to substitute equal farfields at ONE k for equal derivatives with respect to changing k or separately scaling a material.

## Concrete attempted next implication and its failure
Try to obtain the left side of (M2) from the common farfield at fixed k by scaling both source-response systems. Translating both actual materials by h gives the exact phase factor exp(ik(d-theta).h) on farfield; differentiating this genuine identity yields translation, not dilation, information. Scaling D to rD sends the response to frequency rk at correspondingly scaled coordinates. It therefore introduces the unprovided derivative in k. Equality of two functions at a single k does not identify those derivatives.

This is the first unpaid arrow for THIS multiplier attack: an independent fixed-original-p condition must control the difference of complete dilation pressures, rather than infer it from force/torque or an unavailable frequency derivative. The positive shell energy has not produced a contradiction.

A further source-preserving multiplier test is meaningful only if its full source/commutator terms are retained; non-Killing X with a favorable DX cannot be declared to preserve the Helmholtz operator. Formula(M1) by itself is not uniqueness and no review is requested for it.

## Next executable deduction
Investigate whether a correlated field-dependent multiplier on the compact discrepancy support pays the full commutator/source terms with a sign unavailable to dilation, or proves why a specified such choice returns(M1). Do not return to distant growing cutoff profiles. This is complementary to A1's spectral/q-r shell and F1's scattering-column attack. N/X/CB/SC remain OPEN; no new state/range or terminal contribution.

