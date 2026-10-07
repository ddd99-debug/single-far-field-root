# Exact scope of the frozen J line1364 issue

Classification under audit: EXPOSITION_ONLY, subject to final cross-review. Frozen bytes remain unchanged. This note reconstructs the adjacent displayed argument; it is not a revised candidate.

Let DeltaLambda_z=Lambda_(X_z)-Lambda_b, f_z=f composed with R_z. The literal assertion that partial_z^r[DeltaLambda_z f_z] is bounded H^(1/2)->H^(-1/2) on the undifferentiated f is false for r>0. For Phi=b(1+epsilon)w, the conormal multiplier changes by -b epsilon(l+1)+O(epsilon/(l+1)), and r rotation derivatives introduce ||L_y^r Y_l0|| comparable to l^r. The normalized operator norm thus grows as |epsilon|l^r. The calibration is an admissible arbitrarily small uniform scaling.

What the frozen J1 actually writes is the Leibniz sum

partial_z^r[DeltaLambda_z f_z] = sum_(j=0)^r binom(r,j) (partial_z^(r-j)DeltaLambda_z) partial_z^j f_z.

Each OPERATOR derivative has H^(1/2)->H^(-1/2) bound C_r epsilon from the explicitly differentiated variational inverse and r+3 geometric derivatives. Hence the whole sum is bounded by C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_(H^(1/2)). The zeroth term together with the exact rotated harmonic moment equivalence makes this sum bounded by C epsilon ||f||_(A_tau^(1/4+r)). Conversely the corresponding output zeroth/r-th rotation norms control ||DeltaLambda f||_(A_tau^(-3/4+r)). This is exactly J2, with the higher input norm already displayed and used downstream.

No new inverse, extra geometry, extra width, physical hypothesis, or derivative beyond the frozen twelve-derivative choice is introduced by spelling out this estimate. Literal line1364 is not used as a smoothing estimate from an undifferentiated datum anywhere downstream. Both independent B_SECTION and E_TERMINAL first reports found this issue and the same scope independently.

If a downstream line were to require the false undifferentiated-input estimate, the classification would change to a carrying gap. The complete N/R/J/II reconstruction has not identified such a use. C_TORUS/D_DEGREE first reports are still pending and must be considered separately.
