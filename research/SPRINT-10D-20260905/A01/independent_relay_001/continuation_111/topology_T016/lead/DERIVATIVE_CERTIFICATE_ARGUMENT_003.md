# Actual complete-core derivative: candidate proof and exact error budget

Lead AUTHOR_RESEARCH, C111 T016. This is a candidate carrying derivation, not independently accepted. Exact executable: derivative002/determinant_derivative_001.js. Actual output: derivative002/DETERMINANT_DERIVATIVE_001.json. It imports the byte-copied trial_core_002.js in reproduction001 and the frozen C095_CERT.json. No parameter grid, floating mathematics, extended cutoff search, physical finite-section substitution, or new scattering calculation was used.

## Complete object

Use C110 B003's actual fixed-Dstar real operator T on ell-infinity, L=P12 A and the two true phase sources V_j. The unknowns h_j=T^-1 V_j retain every coefficient. C_rj=L_r h_j-R_rj. All formulas, norms and original physical source are unchanged. T is quadratic and V affine in u. The existing complete proof gives ||T^-1||<8, ||T^-1 T'||<407 on I. Its factor407 follows from the full preconditioned quadratic operator bound qstar=.289, |K'|<=289 and (1-qstar)^-1, not a finite block derivative.

## Exact finite adjoint trial, with full residual

For each actual low row L_r, define Qsolve as follows. Solve the12 exact column equations for a row supported in indices0..11 using the true12-by12 transpose block. Then, for each column c=12,...,31 in increasing order, set

    psi_c=[target_c-sum_(n<c)psi_n T_nc]/T_cc.

This leaves out only the lower-index outputs of the later rows n>=12. Define the actual correction defect B(psi)_c=-sum_(12<=n<=31,n>c)psi_n T_nc for c<32. Because T_nc=0 when c<n-3, this finite sum retains every backward entry. If Qsolve(target)=psi, then target-psi T restricted to columns0..31 is exactly B(psi). Apply this exact solve to target L_r, then to its first defect, then to its second defect, and sum these three rows. The final inner residual is B of the last correction. Compute the outer residual directly on columns32..40. Every later column is zero since each retained row n<=31 ends at n+9<=40 and L_r ends at degree8. Thus no dual tail is deleted.

The actual trial is the analytic rational row defined by these operations. Its coefficients are enclosed, rather than identified with interval midpoints. All matrix pivots and T_cc are bounded away from zero on the WHOLE I by the returned interval denominators. Therefore its derivative is well defined. The full dual residual e_r=L_r-psi_r T and derivative e'_r have finite support0..40, with norms given by their exact l1 coefficient sums.

## Differentiate the actual trial, not an unknown remainder

The executable uses separate value and derivative components, each represented by a degree8 polynomial in x=200(u-.085) plus a rigorous interval remainder. The variable u has value .085+.005x and actual u derivative1. Products and quotients use the exact chain rules. In particular (a/b)'=(a'-(a/b)b')/b. The derivative remainder is propagated independently; no bound on an undifferentiated remainder is differentiated.

For each Taylor-model product all degrees9..16 are added to the absolute remainder, as are both polynomial-times-remainder and remainder-product contributions. For division, a formal degree8 quotient q is formed and the COMPLETE residual (a-bq)/b on [-1,1] bounds its remainder. Every division requires the enclosing denominator range to exclude zero. Exact-integer fixed-denominator rounding at110 decimal places encloses each scalar operation. These rules prove enclosure by induction through the finite program. The radials are computed from exact finite Hankel polynomials, with sin/cos at a enclosed by80 terms and a1/80! remainder. No radial sampling or new infinite cutoff is involved.

## Full source and inverse error

The source head rows0..31 and their exact derivatives are enclosed directly. All rows n>=32 use the proved old G_n and3G_n bounds, whose maximum is G35. Fixed-Dstar normalization contributes the explicit factor1+.055*10^-18. Let Vmax_j and Vprime_max_j denote the returned bounds. Then

    H_j=8 Vmax_j,
    Hprime_j=8 Vprime_max_j+407 H_j

bound the true infinite h_j and h'_j. Indeed h'_j=T^-1 V'_j-T^-1 T' h_j. These are deliberately coarse full norms; the new advantage is the very small source-specific adjoint defects, not an omitted source tail.

Define the signed approximate core a_rj=psi_r V_j-R_rj. EXACTLY,

    C_rj=a_rj+e_r h_j,
    C'_rj=a'_rj+e'_r h_j+e_r h'_j.

Hence E_rj=||e_r||_1 H_j and Eprime_rj=||e'_r||_1 H_j+||e_r||_1 Hprime_j are valid full errors. The actual output gives E_1j<.023, E_2j<.204, Eprime_1j<10 and Eprime_2j<90. Both original plane-phase columns are included; they are not two free incident waves.

Form the approximate determinant with its parameter correlations intact in the Taylor model. For each of the four differentiated products, bound the error in C'_i C_j by E'_i |a_j|+|a'_i| E_j+E'_i E_j, and similarly with the derivative on j. The returned whole-interval bounds are

    -14584660 < (det a)' < -4947609,
    |(det C)'-(det a)'| <71088,
    -14655747 < (det C)' < -4876522.

The coarser strict consequence F'<-4800000 on I is sufficient. Every actual |C_rj|<1000 and |C'_rj|<60000 also follows from the returned enclosures. These rounded statements widen the exact JSON endpoints. Complete output and all code remain carrying evidence; a printed pass flag is not the proof.

## Root and real parameter consequence, conditional on final validation of this certificate

The exact old endpoint determinant signs and this strict derivative imply ONE simple u_* in(.08,.09). C(u_*) cannot be zero, since a zero2-by2 matrix has zero determinant derivative; hence its rank is one. Its two unit real kernels give two phases modulo2pi. At either compatible seed, differentiating det[Ce,CJe]=det C at fixed phase gives

    det[C' e,C J e]=F'(u_*)!=0.

The actual normalized section Jacobian is this matrix. Its inverse infinity norm is <1/20: each entry in the first column is <120000, each in the second <2000, so the adjugate maximum row sum is <240000; divide by |F'|>4800000. This is a NEW finite core bound on the actual source, not the full physical shape inverse and not a changed-geometry constant.

The full C105 analytic section can now be used at its actual premises to obtain true analytic positive-t zero-control branches and a local transverse core correction. Those conclusions require their own full field/source/geometry argument, being developed in the current B record. A simple seed root alone neither extends OLD SECTION nor supplies arbitrary full PDE residual correction or an original-plane endpoint. This candidate and its code must be independently reconstructed before any acceptance is asserted.
