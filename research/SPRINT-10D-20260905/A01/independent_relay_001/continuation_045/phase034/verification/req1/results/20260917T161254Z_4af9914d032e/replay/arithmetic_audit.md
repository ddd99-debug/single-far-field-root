# Independent arithmetic audit

Run: `20260917T161254Z_4af9914d032e`.

RH_MODE: `AUDIT_RH`. Allowed history: the statement, proof and appended source/output supplied in the current task, and the current verification skill. No prior author evidence is used. This is a bounded arithmetic subreview, not the final theorem verdict.

## Hypotheses and dependencies

The target fixes exact decimal C=7.898134241737266, M=0.858404163805996 and delta=1e-13. The arithmetic must establish a real zero of the complete normal trace inside the real square of radius delta and certify nonvanishing of alpha_mu and Im(alpha_mumu/alpha_mu)>3.87. The complete-matrix interpretation and all-mode bound K q^(m+l) are mathematical dependencies reviewed separately by the root auditor. Here the matrix-to-infinite-inverse step, residual bounds, Cauchy arithmetic, and primitive balls were independently checked.

## Sequential checks

1. The weighted finite block is the actual block of I +/- Mtilde. The discarded operator includes core-to-tail, tail-to-core and tail-to-tail entries. Its column sums are bounded by K rho^N/(1-rho), so the stated factor 2 is conservative. The Neumann preconditioner B direct-sum I has norm at most beta and residual q0+beta Delta_N. The finite residual also proves B is nonsingular, so the argument gives a two-sided inverse, not merely a left inverse.

2. The forcing majorant uses the correct D_N=1*3*...*(2N-1). Its successive ratio is 3.3/(2m+1), below one half for m>=80. The core vector's omitted-row residual is K rho^N/(1-rho) sum b^l ||X_l||_1 plus the forcing tail. Multiplication by 2 beta bounds the error in the infinite weighted solution, including all outgoing coefficients.

3. The coefficient evaluation uses the correct weighted-to-unweighted conversion by tau^l. The two parity errors are summed. The functional norm 44 gives L1 evaluation error at most 88 epsilon, first derivative 88 epsilon/eta, and second derivative 176 epsilon/eta^2 by scalar holomorphic Cauchy estimates. The reported full alpha majorant is twice the Euclidean bound obtained from functional norm 44; that margin safely absorbs the finite-difference geometric remainder in the stated 2 MF h^2/eta^3 formula.

4. The real Jacobian matrix uses exact Fractions of stored decimal centers. Its inverse infinity norm is converted upward to Decimal. The degree comparison constant, linear, and nonlinear terms are upward bounds. The code's factor 2 in the linear term bounds the sum of the two column errors. The final root balls use the stated conservative first/second derivative variation bounds. Division excludes zero because its actual asserted inverse perturbation ratio is below .01.

5. Every candidate inverse and coefficient center is treated as an exact stored decimal. Accuracy of Gauss-Jordan elimination or iterative refinement is not taken on faith: the separate residuals enclose the effect of actual exact decimal candidates. Matrix summation padding (N+2) U (work+1), with U=1e-70, dominates the O(N*1e-99) arithmetic center error.

6. For 100-digit Decimal normal arithmetic, elementary center operations have relative error at most 1e-99 or an absolute sum-of-magnitudes version for cancellation. Ball addition and multiplication padding U times the operand scales is larger by approximately 29 decimal orders. Ball reciprocal uses an approximate center inverse whose error is O(1e-99) times its norm. The inflation v=(1+U)||stored inverse||_1 bounds the exact center reciprocal norm. For ||delta||_1<=r and vr<.01, the reciprocal perturbation is at most v^2 r/(1-vr)<1.011 v^2 r, below the code's 4 v^2 r. The remaining U(v+TINY) covers reciprocal-center rounding. All positive radius accumulation is upward rounded. Decimal exponents in this actual replay are far from overflow/underflow.

7. The exponential series evaluates only its exact center. Its next-term ratio is below .1, so twice the next term bounds the tail. The wrapper adds 4r, sufficient for the complex perturbation bound when |Im(center)|+r<.1. These conditions are asserted. The spherical j tail begins with j=101 and uses denominator 202(2l+203), exactly the correct recurrence denominator; its remaining ratio is below .001. The h and Legendre derivative recurrences match their displayed formulas. Factorials are integers, with Decimal rounding only when the exact integer ratio is converted and explicitly padded.

8. Positive scalar majorants use upward-rounded arithmetic, with exact positive denominators (1-rho, eta powers, and integer factorial products); COL=4/11 is rounded upward before nonnegative powers. The final subtraction Im(ratio center)-radius is rounded upward and therefore is not literally a directed lower endpoint at its last decimal. This does not invalidate the claimed strict inequality: the proof expressly allows the tiny final rounding error, and exact Fraction subtraction independently establishes a lower endpoint exceeding 3.87 by over .0085. The code's assertion `lower>1` is weaker than the stated claim, but the supplied interval plus exact comparison proves the stronger claim; an assertion is not itself the mathematical evidence.

## Replay evidence

The supplied programs were reconstructed without mathematical changes in this fresh directory and executed with the installed interpreter only:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe cert3.py 80`

Exit status: 0. The full stdout is retained by the original program as `cert3_80.log`; its complete output is `cert3_80.json`, and its coefficient candidates are `coef3_80.json`. The mathematical fields match the user-supplied output on inspection. Elapsed seconds differ, as expected.

Replayed q0 values are 0.28810493427930735... and 0.25545073465916891..., with beta 2.5902959683938906... and 2.2636557576136435.... The degree comparison total is 1.9416673395526849735...e-14 < 1e-13. The ratio center/radius give an exact imaginary lower endpoint 3.8785013935559144747... > 3.87.

`exact_output_checks.py` performs additional exact-Fraction comparisons of the replayed output, including the root radius, nonzero derivative, negative determinant and strict ratio threshold. It does not replace the enclosure proofs.

## Findings and scope

No critical error or missing step was identified in this assigned arithmetic scope. There is no first unsupported arithmetic implication. The all-mode mathematical estimate, zonal translation formula, whole-boundary reconstruction, radiation condition and analytic zero-set argument remain separately assigned mathematical dependencies; arithmetic replay alone would not prove them. No code or frozen source outside this new replay directory was modified.
