# Independent audit of Sections 5–7 and 10

RH_MODE: AUDIT_RH

History visibility: supplied proof and delegated audit packet only; no prior mathematical results or verdicts used. This helper audit is restricted to the sphere construction and its exact arithmetic certificate. Root must integrate it with the sequential audit of the remaining proof.

## Finding

No critical error or gap was found in Sections 5–7 and 10, interpreted within the proof's homogeneous Dirichlet scattering formulation and using the outgoing foundations established in Section 2. The reproduced certificate exits with code 0 and matches the supplied output exactly as JSON.

## Sequential checks

1. **Section 5: plane and scattered-field expansions.** Rodrigues' formula and Legendre orthogonality give the coefficient-one plane expansion with coefficients `i^l(2l+1)j_l`. The displayed Bessel power series has the correct denominator (for example, at `l=0` it reduces to `sin(x)/x`). Multiplying the scattering coefficient by the leading Hankel coefficient gives `-i^l(-i)^(l+1)=i`, so the far-field normalization is precisely `F_a=(i/kappa) sum (2l+1) r_l P_l`. The trace cancels the entire incident plane at `r=a`. For each fixed radius, the displayed factorial bounds, together with the Section 2 Hankel bounds, provide convergence after arbitrarily many fixed radial/angular differentiations, including the smooth boundary trace. The exterior field is the outgoing field determined by these complete harmonic coefficients, not a finite-mode replacement.

2. **Section 5: S-matrix and scalar sign.** Since `j=(h+conjugate(h))/2`, one has `S=1-2r=-conjugate(h)/h` and `|S|=1`. Orthogonality gives the complex scalar before taking its real part as

   `4 pi i/kappa sum (2l+1)(r_a-r_b)(1-2 conjugate(r_b))`

   `= 2 pi i/kappa sum (2l+1)(1-S_a conjugate(S_b))`.

   Its real part is **positive** `2 pi/kappa` times the imaginary-part series stated in the proof. This independently verifies the potentially sensitive sign.

3. **Section 5: amplitude polynomial.** For `q=1-L/x^2`, `u''=-q u` implies `v'''+4qv'+2q'v=0`; here `2q'=4L/x^3`, matching the display. The coefficient of `x^(-2m-3)` gives

   `8(m+1)c_(m+1)=4(2m+1)[L-m(m+1)]c_m`.

   Thus the displayed recurrence is exact. It annihilates odd powers, gives nonnegative even coefficients through `m=l`, and terminates thereafter. The top coefficient equals `((2l-1)!!)^2`. Therefore the claimed lower bound on `|h_l(x)|` holds for all positive real `x`.

4. **Section 5: infinite tail.** Absolute values in the `j_l` series and `2l+3+2j >= 2l+3` give the exponential bound. For `x<=18,l>=80`, `x^2/[2(2l+3)] <= 324/326 < 1`, so the factor is less than `e<3`. The unit-modulus inequality bounds each weighted summand by `12*18^(2l+1)/((2l-1)!!)^2`. Its successive ratio is `324/(2l+1)^2`; the first ratio after `l=80` is `324/161^2`. Consequently the entire tail from `l=80` has the stated rational majorant, uniformly on the required frequency interval. The strict comparison with `10^(-75)` is reproduced in exact integer/Fraction arithmetic. The same uniform majorant proves continuity of the infinite series.

5. **Section 6: finite head and trigonometry.** The displayed `Ptilde` recurrence has the correct initial values and follows from the Hankel recurrence. Conjugation gives the factor `exp(2i*kappa)` because the two radii differ by 1. Each quotient is rational complex at the two tested rational frequencies and has modulus 1. The 80-term sine/cosine remainders begin at powers 161 and 160, respectively. Their alternating terms are decreasing from those indices for arguments 5 and 6, so the two next-term remainder estimates are valid even though the initial terms increase. Fraction remains exact in every division in the supplied code because its operands contain Fraction values. Adding the strictly larger tail majorant makes the final bounds strict. The reproduced exact enclosures are `29.424643 < Z(5/2) < 29.424644` and `-6.849021 < Z(3) < -6.849020`.

6. **Section 6: physical scalar zero and inequality of complete fields.** Continuity and opposite strict endpoint signs imply an exact scalar zero in `(5/2,3)`. Complete far-field equality would imply equality of the `l=0` and `l=1` coefficients. The formulas `S_0(x)=exp(-2ix)` and `S_1(x)=-exp(-2ix)(x-i)/(x+i)` follow directly from `h_0` and `h_1`. After cancelling equal exponential factors, cross multiplication gives `2i(x-y)=0`, hence equal radii, a contradiction. These are necessary consequences of equality of full fields; the argument does not infer full equality from finitely many coefficients.

7. **Section 7: restoring fixed k and d.** With `s=kappa_*/k>0` and `O e_z=d`, the composition `U_old(O^T x/s)` solves the Helmholtz equation at the original `k` with exactly the incident plane `exp(ik x dot d)`. The far field acquires the real factor `s`, not its reciprocal. Thus the cross term scales by `k s^2=s kappa_*`, and `R_new=s R_old`. The complete fields remain different after composition and multiplication by a nonzero scalar. Scaling and orthogonal motion preserve strict nesting, analytic strict convexity, smooth one-sided boundaries, and connected exteriors.

8. **Section 10: executable certificate.** The Python block was transcribed verbatim and executed with `C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`. No package/runtime installation or modification occurred. It exited 0, emitted the claimed JSON, and produced an empty stderr log. Only standard-library Fraction, factorial, pathlib, and json are imported. The arithmetic establishes the endpoint signs only in combination with the independently checked infinite-tail argument.

## Scope and first open arrow

There is no false or unsupported line identified inside this bounded subaudit. The first open arrow for the complete verification is integration with the independent checks of Sections 1–4 and 8–9; this report does not adjudicate those sections or original fixed-frequency uniqueness.

## Reproduction

From this directory, run:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe cert.py`

Evidence: `cert.py`, `cert.json`, `stdout.log`, `stderr.log`, `exit_code.txt`.

Terminal verdict: CHECKPOINT
