# Independent audit of the complete paired-block dependency

Run: `20260908T201443Z_caa4a6c42e23`.
RH_MODE: `AUDIT_RH`.
Allowed history: the current submitted proof and its accompanying files only.
Model policy: inherited `gpt-6-astra` / `ultra`; no model-backed helper was called.
Scope: `proof.md`, Sections 1–8, and the NEW `certify_outer_m13.py`.

The sections were read and reconstructed in their submitted order. No mathematical critical error or gap was found within this scope. External-source verification and the complete first-order construction are assigned separately to the parent verifier. This audit does not determine the actual central sequence's decay.

## 1. Statement and assumptions

The paired theorem assumes the specified consecutive simple positive zeros a,b of j1 and entire angular load functions A_R,B_R,M_R. The unknown outgoing field is smooth through its inner trace r=a, and the shape coefficients h_R must be real and smooth on the whole sphere. These hypotheses are used: entireness supplies supergeometric pair forcing, smoothness supplies rapid central coefficients, and consecutiveness supplies the central denominator exclusion. No hypothesis is silently substituted by a finite projection.

## 2. Angular identity and coefficient classes

Differentiating the Legendre equation gives `(1-t^2)P_l''' = 4tP_l''-(l-1)(l+2)P_l'`. Differentiating `tP_l'=lP_l+P_(l-1)'` gives `tP_l''=(l-1)P_l'+P_(l-1)''`. Substitution and the parity expansion of `P_(l-1)'` give the top coefficient `-(l-1)(l-2)` and every lower coefficient `4(2j+1)`. Thus E in (6), including its rows j=1,2, is the correct map for the orders minus one and three; it is not the earlier order-zero/two map B.

The weighted orthogonality is `integral_(−1)^1 (1-t^2)P_l'P_j'=0` for j≠l and squared norm `2l(l+1)/(2l+1)`. A polynomial of degree l−2 has zero l coefficient in this basis. Entire Taylor approximation and arbitrary Cauchy radius therefore imply decay faster than every geometric sequence. Conversely the finite polynomial formula for Legendre polynomials and each fixed derivative gives convergence on every complex compact set for such coefficients.

## 3. Conjugation and residual reduction

After division by Psi on the punctured sphere, the minus-two Fourier amplitude is `sum X_l P_l'+A_R`, and the plus-two amplitude is `(1-t^2)(sum Y_l P_l'''+B_R)`. Reality equates the first with the conjugate of the second. At a this gives `X=E bar(Y)-f_a`; at b it gives `diag(tau)X-E diag(bar(tau))bar(Y)=-f_b`. Eliminating X and conjugating produces exactly (8), including its right-hand sign.

Subtracting the residuals gives the coefficients

`L_(j−2)-L_j = (e_j+d_j delta_j+d_(j−2)delta_(j−2))S_j -d_(j−2)delta_(j−2)S_(j−2) -(1+d_j)delta_j S_(j+2) -(R_(j−2)-R_j)`.

This verifies (9)–(10) with the new `d_j=(j−1)(j−2)/(4(2j+1))`. At j=3 and j=4, the lower d coefficient is zero, so no S1/S2 value is needed. Once residuals vanish at infinity, these same difference identities recover original rows 1 and 2; those rows have not been removed from the problem.

## 4. Analytic bounds, finite certificate and interfaces

The positive Hankel-square formula has last coefficient `D_l^2`. Its normalized successive-term bound gives the exponential upper estimate after taking a square root. The displayed j_l integral gives the stated `z^l/E_l` estimate for real positive z. With xi=a/b the transfer estimate is

`|tau_j|/|tau_(j−2)| <= xi^2 exp(b^2/(j+1)+a^2/(j−1)) < 3/4`.

The lower transfer bound is `|tau_(j−2)| > (4/5)xi^(j−1)`, and consequently `|e_j| > xi^(j−1)/5`. Expanding the imaginary part of h_b/h_a gives the two terms in the submitted delta bound. Dividing gives `|delta_j/e_j| < 40 xi^2 H_j^* < 15 H_j^*` and `|delta_(j−2)/e_j| < 40 H_(j−2)^*`. The row sum of H−I is bounded by `(1+2d_j)|delta_j/e_j|+2d_(j−2)|delta_(j−2)/e_j|`, hence by (15).

The supplied NEW source was independently transcribed into this directory and run without modification using the explicitly permitted installed Python interpreter. The replay exited zero and produced PASS at 768-bit precision. Both exact rational bisections, all scales e_j for j=3,…,130, and both new 64 by 64 block inverses were checked. The first inverse-row enclosures start at approximately 4.76012137354 and 3.08185213030 respectively. The code encloses complete root boxes throughout its recurrence and matrix inversion. It does not substitute midpoint or floating-point inverses.

The full infinite estimate needs more than this finite computation. The recurrence `H_(l+1)^*/H_l^* = 64/((2l+1)(2l+3))` makes `j H_(j−2)^*` strictly decreasing for j≥130. Thus every omitted row j≥131 is bounded by `30*130*H_128^*`. The two finite-to-tail entries are in rows 129 and 130 and are bounded by `15(1+j/4)H_j^*`. For each of these rows, the prefactor is less than 3900 and `H_j^*<H_128^*`, so these interfaces satisfy the same tail bound. There are no other omitted entries because the normalized operator is tridiagonal within parity. The exact rational certificate checks `30*130*H_128^*<10^−200`. Combining this with the verified finite inverse norm bound proves the stated Neumann-series inverse on l-infinity and the full `||H^−1||<2000` estimate.

## 5. Reconstruction, radiation and poles

Division by e_j costs only a geometric factor. Thus entire F_R give supergeometric q. From S=H^−1q and each tail equation, `|S_j| <= |q_j|+30jH_(j−2)^*||S||_infinity`, which proves supergeometric decay rather than merely boundedness. Y, EY and X have the same decay. Tail sums telescope to S because S tends to zero. The original residuals tend to zero, so all original paired equations follow from their consecutive differences.

Hankel quotients and fixed radial derivatives are controlled on compact sets r≥a; spherical harmonic polynomial formulas supply smooth Cartesian angular convergence. Identification with the exterior Poisson solution for the smooth inner trace supplies the outgoing condition without interchanging a nonuniform infinite-radius limit.

The paired boundary expression is exactly `bar(Psi)|Psi|^2 V_R# + Psi^3 V_R = 2Psi Re(Psi^2 V_R)`. Therefore `h_R,pair=-2Re(Psi^2 V_R)/kappa_R` is real analytic at both poles. The homogeneous paired uniqueness argument also applies to any smooth solution in those sectors: its normalized harmonic coefficients are rapidly decreasing, its tail sums belong to l-infinity, and the invertible H forces them to vanish.

## 6. Central block and arbitrary additional sectors

The two imaginary equations in (17) follow coefficientwise. For `c_l=x_l−i q_a,l` and `tau_l=u_l+i v_l`, the second equation is `v_l x_l−u_l q_a,l=−q_b,l`, giving exactly C_l in (3).

For l=1, tau is nonzero real. For every l≥2, a putative vanishing imaginary transfer supplies a nonzero real Dirichlet radial eigenfunction on (a,b). The positive ground state `phi=−r j1(r)` yields nonnegativity of the l=1 form on H_0^1 by the compact-support identity and density. Adding `[l(l+1)−2]/r^2` makes that form strictly positive on every nonzero function, contradicting the putative eigenfunction. Thus all central denominators are nonzero, with no numerical near-zero test used.

Smooth harmonic coefficients and the derivative-normalized T_l coefficients differ only by polynomial normalization factors. Their rapid-decay classes are therefore identical. Rapid central coefficients define smooth outgoing data at a, remain rapid after multiplication by tau at b, and give a derivativewise convergent `sum c_l P_l'` up to t=±1. This justifies a smooth real central h_R on the complete sphere without imposing entireness on C_l. In a general solution, the m=1 Fourier component of Psi h is Psi times the real m=0 component of h; arbitrary other sectors cannot alter (17) or its rapid-decay necessity.

## 7. Actual loads, flux and interpolation

Multiplying the supplied first-order forms produces precisely the A_R,B_R,M_R in (19), using `Psi^2 bar(Psi)=Psi(1-t^2)`. The radial derivative retains entire P_R,L_R because the full first-order radial harmonic coefficients and their fixed radial derivatives have the established supergeometric decay.

The conserved shell current is `Im integral bar(W_p) partial_r W_p`. Substitution of `W_p=−kappa_R Psi f_R`, with f_R real, yields the displayed weighted flux identity with its correct sign and radii. Orthogonality selects only `P_1'=1` in M_R. The exact zero identities `kappa_R=j0(R)` and `y1(R)kappa_R=−1/R^2` give `tau_1=a^2 kappa_a/(b^2 kappa_b)`, hence the required scalar compatibility.

For additive incidence the formal coefficient is `h=g−f^2/R`. Replacing W_p by W_p−U0 subtracts `kappa_R Psi f_R` from Q. Keeping the same outgoing Z therefore adds f_R to the corresponding real formal h coefficient, or gives the main theorem's `g=h+f+f^2/R` when expressed using the original Q. This term lies in angular orders zero and two but is absorbed exactly into Psi times a real smooth function. It is not discarded, and it does not change the central m=1 coefficients.

## 8. Evidence and reproducibility boundary

The paired operator is a different operator from the first-order order-zero/two operator. Only the fresh paired replay above certifies its finite blocks. No old verifier status is a premise. The analytic proof extends that finite certificate to the full infinite operator and the polar equations. No assertion about the actual central sequence, nonzero-parameter equality, a nonlinear same-data family, the pure-plane endpoint, or the original uniqueness problem follows from this audit.

Replay command from the verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T201443Z_caa4a6c42e23/paired_audit/certify_outer_m13.py' --output 'results/20260908T201443Z_caa4a6c42e23/paired_audit/outer_m13_certificate_replay.json'
```

The raw log is `replay.log`. The full fresh inverse enclosures are in `outer_m13_certificate_replay.json`.
