# Independent canonical seed dependency audit

RH_MODE = AUDIT_RH. Visibility: submitted statement/proof, accompanying sources, and supplied certificate source only; historical verdicts are not premises. Mathematical model: inherited gpt-6-astra / ultra.

Outcome for this bounded audit: no genuine mathematical error or gap found in the canonical seed construction and collar deduction. Root retains the final statement verdict and external-reference checks.

1. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§1–2**

The two rational brackets isolate simple j1 roots, and the supplied packet's tangent-branch argument identifies them as the first two positive roots. The density (omega_x+i omega_y)/(4 pi i) gives j1(r)Psi by differentiating the spherical plane-wave integral. The correct interpolation derivative is W1=p+V-U0; U0 vanishes at both radii, so W1 and Wp=p+V have identical boundary traces.

2. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §3, equations (3.3)–(3.6)**

The Legendre derivative recurrence gives Q_l=-l(l-1)P_l+2 sum_{j<l, same parity}(2j+1)P_j. Thus X=conj(BY)-p(a) enforces W0=conj(W2) at a, and conjugating the outer trace gives exactly [B diag(tau)-diag(conj(tau))B]Y=d(b)-diag(conj(tau))d(a), including rows 0 and 1.

3. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §4, equations (4.1)–(4.5)**

Direct subtraction of L_(j-2)-L_j gives coefficient e_j+d_j delta_j+d_(j-2)delta_(j-2) on S_j, -d_(j-2)delta_(j-2) on S_(j-2), and -(1+d_j)delta_j on S_(j+2), minus R_(j-2)-R_j. This is the stated tridiagonal equation; missing S_0,S_1 terms have zero multipliers.

4. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §5, equations (5.1)–(5.9)**

The positive Hankel-square coefficients yield the lower leading-term and upper exponential bounds by the exact backward ratio. The real beta integral gives |j_l(r)|<=r^l/(2l+1)!!. With q=a/b in (1/2,3/5), the transfer ratio bound gives |e_j|>q^(j-1)/5 for j>=128. The stated delta bound implies |delta_j/e_j|<40 q^2 H_j^*<15 H_j^* and |delta_(j-2)/e_j|<40 H_(j-2)^*. Summing the three row coefficients gives the stated <=30 j H_(j-2)^* bound. The H^* ratio makes the tail row bound monotone.

5. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §6 and supplied certify_complex_dipole.py**

Fresh execution of the transcribed supplied source with installed python-flint at 768 bits exited 0. Root sign/derivative isolation, every scale e_j for j=2..129, both 64 by 64 certified inverse blocks, all 128 inverse row sums below 1000, and the exact rational tail inequalities completed. The root balls and representative rows agree with the submitted JSON. All-tail rows j>=130 and the two finite-to-tail entries in rows 128,129 are bounded by 30*130*H_128^*<10^-200. Hence the operator-norm Neumann argument proves the entire H invertible on ell-infinity with norm <2000; finite inversion alone is not used as this conclusion.

6. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §7, equations (7.1)–(7.3)**

The forcing estimate follows by dividing the regular Bessel estimates by the lower e_j bound; b/q=b^2/a<16 and the denominator for R_(j-2) is (2j-3)!!. The exact solved row gives |S_j|<=|q_j|+30 j H_(j-2)^*||S||_infinity. Both are in fact bounded by C A^j/j!: (2j-3)!!>=(j-1)! and H_(j-2)^*<=C 64^j/((j-2)!)^2, with polynomial factors absorbed by increasing A. Y_j=S_j-S_(j+2), BY_j=-j(j-1)Y_j+2(2j+1)S_(j+2), and X_j=conj(BY_j)-p_j(a) preserve this A1 bound. Absolute telescoping gives the declared S tails, and L_j tends to zero; parity-constant residuals therefore vanish in every original row including 0,1.

7. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§7–8; main spectral proof §1 collar paragraph**

At azimuthal orders 0,2 conversion from P_l,Q_l to normalized harmonics costs only polynomial factors. Dividing A1 X_l,Y_l by |h_l(a)|>=D_l a^(-l-1), D_l>=l!, yields normalized outgoing coefficients <=C A1^l/(l!)^2. On any 0<r0<=r<=r1, |h_l(r)|<=D_l r^(-l-1)exp(r^2/(l+1)) and D_l/l!<=2^l reduce the series to a geometric factor divided by l!. Every fixed radial/angular derivative changes this only by fixed shifts and polynomial factors. All derivatives converge uniformly on each compact annulus; V and W1 extend as actual Helmholtz fields to all r>0, supplying the required fixed inward collar. The outgoing property follows separately by equality with the unique outgoing spherical Dirichlet extension of the inner trace.

8. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §8, equations (8.1)–(8.2)**

The whole-sphere trace is (theta_x^2+theta_y^2)K_R# + Psi^2 K_R = 2 Psi Re(Psi K_R). Hence f_R=-2 Re(Psi K_R)/kappa_R is real and real analytic on the entire sphere, and vanishes at both poles. The trace identity holds at those poles without division by Psi. The A1 coefficient bound and fixed Legendre derivative estimates give entire K_R; outer transfer tau_l changes constants only geometrically.

9. **COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§9–11 and main spectral proof §1**

The canonical seed used in the spectral theorem has the precise normalization W1=Wp-U0, the exact whole-boundary equation, and actual collar regularity. The physical first-order interpretation additionally uses the external domain-derivative theorem and supplied topology addendum; root is checking those references. The present seed audit does not treat any earlier PASS as a premise and does not assert an exact physical exterior realization at nonzero epsilon.

## Reproduction

The original fresh replay in this audit used only the existing interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T002735Z_cc09b51f4648/seed_audit/certify_complex_dipole.py' --output 'results/20260909T002735Z_cc09b51f4648/seed_audit/independent_certificate.json'
```

It exited 0 and wrote the complete new certificate. Preserve that file when replaying; choose a fresh --output destination and log name. No installation, runtime change, Git/control/Goal mutation, or new mathematical worker was used by this helper. After resumption the source, certificate, and raw log were only read; none was overwritten.

The code was transcribed from the source supplied in the user packet; it is retained verbatim in the audit workspace for reproducibility, without claiming byte identity to an absent original source file. The finite certificate asserts only the root boxes, finite inverses, and explicit constant checks. The infinite-operator argument and all-degree collar deduction are the analytic checks above.

Artifacts:

- certify_complex_dipole.py: SHA-256 43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00
- independent_certificate.json: SHA-256 ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436
- certificate_replay.log: SHA-256 69866a48715f2e4089bdd714beda3b9308a40c95589b847aa473b4d602a3cdbb

Critical errors: none. Gaps: none within this bounded seed audit. Missing tooling/evidence: none for the replay or seed/collar checks. External-reference checks and the nonlinear spectral proof are outside this helper's assigned boundary. The original physical inverse-obstacle problem is not adjudicated here.

