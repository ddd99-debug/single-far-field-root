# Independent first-order and factorial-forcing audit

Run: `20260908T223900Z_982211459ab4`.
Role: independent bounded mathematical auditor; `RH_MODE=AUDIT_RH`.
Visibility: user-supplied root packet and current isolated verification workspace only.
Scope: the complete canonical first-order construction, its supplied finite Arb code, its infinite-tail bridge, and Section 2 of the curved-incident proof. External citation checks and the later radial/physical chains remain with the root auditor. No previous PASS, replay verdict, or collaborator verdict was used as a premise.

## Statement and hypotheses checked

For the first two positive zeros a,b of j_1 and Psi=theta_x+i theta_y, the supplied canonical construction produces real analytic real f_a,f_b and a common outgoing V_p with W_p=p+V_p and W_p(R)=-kappa_R Psi f_R. Its exact coefficients satisfy |X_l|+|Y_l|<=C A^l/l!. Consequently the actual quadratic loads Q_R=f_R partial_r W_p(R) have only azimuthal orders -1,1,3 and orthonormal spherical coefficients bounded by C B^l/l!.

## Sequential findings

1. **First-order Section 1: base and roots.** The incident density (omega_x+i omega_y)/(4 pi i) is normalized correctly: differentiating the spherical plane-wave integral gives integral omega_j exp(i x.omega) dOmega=4 pi i j_1(r)theta_j. The quotient j_1(r)/r extends at zero. The exact root boxes are isolated by endpoint signs and derivative sign for sin r-r cos r. The assertion that these are the first two positive roots also follows from monotonicity on the tangent branches, as detailed in the supplied range-audit source. Simplicity gives nonzero real kappa_R.

2. **Section 2: first coefficient.** Differentiating the full Dirichlet trace gives W(R)=-kappa_R Psi f_R. The incident derivative of the interpolating path is p-U_0; hence W=W_p-U_0, with outgoing part V_p. Since U_0 vanishes at both spheres, the boundary traces for W and W_p agree. The specific Kirsch citation is left to the root reference audit; the supplied full physical proof separately establishes the needed differentiation framework.

3. **Section 3: angular ansatz and commutator.** Q_l=(1-t^2)P_l'' with exp(2i phi) is a smooth order-two harmonic. The Legendre identities yield the displayed triangular B coefficients. At a, p(a)+X=conjugate(BY). At b, conjugating the second phase equation and eliminating X gives exactly [B diag(tau)-diag(conjugate(tau))B]Y=d(b)-diag(conjugate(tau))d(a). No sign or conjugation reversal was found.

4. **Section 4: tridiagonal reduction.** With S_j=sum_{l>=j,l=j mod 2}Y_l, direct subtraction of residuals gives

   L_{j-2}-L_j=(e_j+d_j^*delta_j+d_{j-2}^*delta_{j-2})S_j-d_{j-2}^*delta_{j-2}S_{j-2}-(1+d_j^*)delta_j S_{j+2}-(R_{j-2}-R_j).

   This is exactly e_j(HS)_j-(R_{j-2}-R_j). The missing S_0,S_1 terms have zero coefficients. Proving residual decay later recovers rows zero and one; neither is discarded.

5. **Section 5: all-tail bounds.** The positive Hankel-square formula gives the stated lower and upper Hankel bounds by the positive-term ratio estimate. The regular Bessel bound follows from its displayed integral and beta normalization. For j>=128, the ratio bound is at most (3/5)^2 exp(64/129+25/127)<3/4. Combining this with exp(-25/127)>4/5 yields |e_j|>q^(j-1)/5. The stated delta estimate gives |delta_j/e_j|<40q^2 H_j^*<15H_j^* and |delta_{j-2}/e_j|<40H_{j-2}^*. Taking the absolute row sum of H-I produces 15(1+j/2)H_j^*+20(j-2)H_{j-2}^*<=30jH_{j-2}^*. The exact ratio H_{l+1}^*/H_l^*=64/((2l+1)(2l+3)) makes this tail decrease at the claimed indices.

6. **Section 6: finite certificate and actual infinite inverse.** The supplied Python source was transcribed without mathematical modifications and run with the specified installed interpreter. Assertions were active (optimization flag zero). Both 64 by 64 ball inverses existed and all 128 inverse-row-sum enclosures were strictly below 1000. All root, nonzero-scale, exponential-constant, and rational-tail assertions passed. The finite-to-tail entries omitted from rows 128 and 129 are bounded by 15(1+j/4)H_j^*, below 30*130*H_128^*. Tail rows j>=130 are bounded by that same threshold. Thus H-H_0 is a bounded operator on ell-infinity with norm below 10^-200; the block-diagonal inverse has norm below 1000. The Neumann-series argument genuinely proves full infinite invertibility and the bound below 2000. It does not infer infinite invertibility from finite numerical stability.

7. **Section 7: forcing, coefficients, convergence, residual restoration.** From R_j=(-i)^j[j_j(b)-conjugate(tau_j)j_j(a)]/2 and the e_j lower bound, |q_j|<=C16^j/(2j-3)!! follows because b/q=b^2/a<16. The solution S=H^-1q is bounded; the exact row equation implies |S_j|<=|q_j|+30jH_{j-2}^*||S||_infinity. Both terms decrease supergeometrically. Thus Y=S-S_shift, BY, and X have the asserted decay, and all angular/radial series converge smoothly on every compact radial interval up to a. Matching the smooth inner trace with the outgoing spherical Poisson solution identifies the sum as outgoing. Finally the original residuals tend to zero, so their parity constants from the subtraction identity vanish, restoring every row of the original commutator.

8. **Section 8: poles and real analyticity.** The whole trace is (theta_x^2+theta_y^2)K_R^#(theta_z)+Psi^2K_R(theta_z)=2Psi Re(Psi K_R(theta_z)). Therefore f_R=-2 Re(Psi K_R)/kappa_R is globally real analytic and real, vanishes at both poles, and satisfies the exact whole-sphere trace equation. This uses the explicit factorization and does not divide by Psi at a zero.

9. **Sections 9-11: physical interpretation and scope.** Given physical shape differentiation, outgoing uniqueness identifies the common first scattered derivative. Small real radial graphs remain positive and nested by boundedness of the fixed velocities and the positive radius gap. The source makes no nonlinear equal-data or endpoint-control deduction. The canonical normalization and distinction between additive and interpolating paths are maintained.

10. **Curved proof Section 2, A1 improvement.** The stronger factorial estimate follows from the exact same infinite row equation. Since (2j-3)!!>=(j-1)!, q_j is bounded by Cj16^j/j!, hence by C A^j/j!. Also D_{j-2}E_{j-2}>=(j-2)!(j-1)!, so 30jH_{j-2}^* is A1 after enlarging a geometric constant. Consequently S and Y are A1. For fixed A, the elementary bound sum_{l>=j+1}A^l/l!<=e^A A^(j+1)/(j+1)! proves the triangular B tail preserves A1; fixed polynomial prefactors are absorbed into a larger geometric constant. The incident coefficients also satisfy A1 since (2l+1)|j_l(a)|<=a^l/D_l and D_l>=l!. Hence X is A1. This deduction concerns the actual infinite solution, not a finite truncation.

11. **Curved proof Section 2, full products.** Writing f_R=-(Psi K_R+bar(Psi)K_R^#)/kappa_R and partial_r W_p=A_R+Psi^2L_R gives exactly the three displayed components: bar(Psi)K_R^#A_R, Psi[K_RA_R+(1-t^2)K_R^#L_R], and Psi^3K_RL_R, each with factor -1/kappa_R. No additional azimuthal order occurs. The finite Legendre coefficient formula, geometric radial multipliers and their fixed derivatives, and A1 coefficient estimates imply K_R,A_R,L_R are entire of finite exponential type. Products and fixed polynomial factors preserve this class.

12. **Curved proof Section 2, orthonormal angular bound.** For exp(im phi)s^|m|F_m(t), finite exponential type gives Taylor coefficients <=C A^n/n! after changing A. Multiplying the Taylor polynomial through degree l-|m|-1 by Psi^m (or bar(Psi)^|m|) gives a polynomial restriction of total degree below l. It is orthogonal to every degree-l spherical harmonic. The remaining uniform Taylor tail is <=C B^l/l!, since the fixed factorial shift contributes only a fixed power of l. Cauchy-Schwarz against the unit-L2 harmonic controls the projection by sqrt(4pi) times that tail. This establishes the claimed complete forcing estimate, including the polar factors and every allowed mode.

## Errors, gaps, first unsupported implication

No mathematical error or gap was detected in this assigned dependency chain. There is no first unsupported implication within the checked chain. The external-primary-reference checks and remaining radial/physical arguments are not declared complete by this bounded report.

## Reproducibility and artifacts

Run, from the isolated verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './results/20260908T223900Z_982211459ab4/first_order_audit/certify_complex_dipole.py' --output './results/20260908T223900Z_982211459ab4/first_order_audit/new_replay_certificate.json'
```

The fresh result is `fresh_certificate.json`; raw output is `certificate_replay.log`. `replay_environment.log` records the actual executable, active assertions, block dimensions, enclosure counts, and exact first-row enclosures. No package installation, runtime replacement, original-source mutation, Goal operation, branch operation, or canonical-state change occurred.
