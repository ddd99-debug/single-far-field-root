# First recorded exact issue — B_SECTION

Finding label: EXPOSITION_ONLY

Frozen proof: `input/SUBMITTED_PROOF_REQ1.md`, SHA256 `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`.

Location: J, lines 1361–1369, especially line 1364.

The sentence that the difference of the r-th rotation-derivative expressions has `H^(1/2) -> H^(-1/2)` operator norm `O(epsilon)` is false if it means the full expression acting on the original datum f. Derivatives of the rotated datum on the right of (J1) cannot be omitted. This is already visible in the mandatory admissible uniform-scaling calibration `Phi(w)=b(1+epsilon)w` at fixed Q, with real sufficiently small epsilon.

Put B=b(1+epsilon). Its conormal DtN in reference dOmega measure has eigenvalues `lambda_l(B)=B^2 k H_l'(kB)/H_l(kB)`. Consequently `lambda_l(B)-lambda_l(b)=-b epsilon(l+1)+O(epsilon/(l+1))`, uniformly at large l on a fixed positive radius interval. At z=0 the full derivative difference on a zonal harmonic is `(lambda_l(B)-lambda_l(b)) L_y^r Y_l0`. For r>=1 its `H^(-1/2)` norm divided by the `H^(1/2)` norm of `Y_l0` grows at order `|epsilon| l^r`, since `||L_y^r Y_l0||_2` has order `l^r` for fixed r. Thus the literal unqualified norm is unbounded.

Impact check: this is not yet a failure of (J2). The complete displayed Leibniz formula (J1), estimating each operator derivative in `H^(1/2)->H^(-1/2)` and retaining each `partial_z^j f_z`, gives the required bound from `A_tau^(1/4+r)` into `A_tau^(-3/4+r)`. The following rotation-moment comparison in the frozen proof supplies precisely those r input derivatives. I am therefore recording this as an exposition issue, not as a counterexample to the asserted physical section or to the higher-weight result. No replacement argument has been used to pass an otherwise missing carrying implication.

Exposure: shared original history is visible; this is not strict blind review. Only the assigned frozen four input files, the role's INPUT_BINDING, and continuation_094/BOUNDARY.json have been read. ERRATA contained prior service-verdict metadata; it was observed and is ignored as mathematical evidence. No other report or finding has been read.
