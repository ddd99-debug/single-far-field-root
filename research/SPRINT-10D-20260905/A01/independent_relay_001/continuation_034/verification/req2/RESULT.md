# Verification result

Terminal verdict: PROVED

This verdict applies only to the supplied **local auxiliary-incidence two-zero-wall continuation**. The required native verification verdict is `correct`. It is not a root adjudication of the original fixed-plane problem.

Run: `20260913T015958Z_09d17816be2d`  
RH_MODE: `AUDIT_RH`  
History visibility: supplied complete statement and proof C, N, R, J; this isolated verification run.  
Mathematical roles: required inherited `gpt-6-astra / ultra`.

## Theorem and hypotheses

At any exact compatible auxiliary l=0,3 base specified in C, the submitted proof constructs a continuous local real family of two distinct, nested, separated analytic obstacles with the same nonzero outgoing field and zero total-field trace on both whole boundaries. The globally entire axisymmetric incidence is
`(1-t)q0 + t p + c1(t)Q1 + c2(t)Q2`, with real `c_j(t)=O(t^2)`.
The complete first velocities and Eulerian field W are retained on a fixed positive limiting annulus and in each fixed real differentiability norm.

The hypotheses used include the exact compatible u, chi, v=1/10, the actual finite regular controls, full untruncated W, the entire Laurent trial field, positive separation, and small geometry in the specified local analytic neighborhood. No analyticity assumption on arbitrary obstacles in the original class is added.

## Independent dependency reconstruction

1. **C: physical base and first-order range.** The radial common-zero algebra, signs of the two normals, real projection A, and exactly redundant row zero were checked. The preconditioned finite core is joined to the separately proved infinite tail, so no finite section is used as an infinite inverse. Compatibility follows from the full residual bounds and sign change. Entire wall velocities follow from superfactorial decay and the coprime phase-polynomial identity, while the outgoing field is reconstructed with a global radiation majorant.

2. **Actual source and finite correction.** The combined operator is inverted for the actual inner exterior problem before using complex rotational covariance. Bilinear complex distance is distinguished from Hermitian norm. The fixed-margin source estimate and axis regularity establish an actual analytic outer residual with vanishing zeroth and first parameter coefficients. The two explicit controls have exact scalar forcings P1 and P2. The finite correction cancels their compatibility coordinates without assuming a second zero wall.

3. **N: exact angular-width outgoing propagation.** The variational inner conormal sign, reference surface Jacobian, regular conformal gauge, both pole limits, radial Wronskian, Green derivative jump, and negative outer-load lift were recomputed. The quarter-order angular weights are retained. The weighted Neumann equation includes the true exterior DtN and gives the correctly normalized propagation isomorphism. Matching Cauchy traces identifies its field with the actual outgoing exterior solution.

4. **R: actual real projected inverse.** The phase combination b_R is near the nonzero constant alpha, so the real projection does not divide by individual complex normal zeros. The finite-band Schur argument supplies the required Hilbert-space inverse, and the Q-dependent row normalization compensates the varying exponential output weight. The two entire controls complete the nonconstant rows. The linearized residual has precisely one real scalar remainder zeta c. The actual shell flux has a nonzero scalar coefficient at the base and controls that remainder after a genuine physical update.

5. **J: uniform analytic iteration.** Differentiated rotational covariance yields the higher weighted Sobolev estimates needed for actual normal multipliers. The maintained twelve-derivative neighborhood controls the endpoint widths; fixed disks at the axes prevent a hidden shrinking-margin constant. Formula J3 realizes both normal corrections in one conformal chart with a real modulus increment. The text explicitly moves the twelve-derivative increment bound to H-3delta, avoiding an unsupported thirteenth map derivative. The outer tangential derivative is retained and is quadratic in the current actual residual.

6. **J: analytic remainder and limit.** Complex-Q conjugation cancels the forward high-degree exponential in fixed spaces, and the width budget leaves the required common geometry domain. The bounded holomorphic actual residual map yields the quadratic analytic remainder. The flux then removes the retained scalar to the same order. The normalization in J8-J9 gives superexponential residual decay; the correction sums and all step smallness conditions close the induction. The positive limiting annulus, actual exterior continuity and vanishing outer residual give both whole zero walls. O(t^2) corrections preserve the prescribed first derivatives and the nonzero outgoing coefficient.

The two independent subsidiary reviews are recorded as additional checks, not as proof by consensus. The root verification reconstructed the critical dependency chain independently.

## Computation and reproducibility

Both supplied directed computations were rerun with the already installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

- [Appendix A source](audit_c_n_replay/cert.py), [actual output](audit_c_n_replay/stdout.log), [certificate](audit_c_n_replay/CERT.json): exit 0; stderr empty.
- [Extra-resonance wrapper](audit_c_n_replay/resonances/check_standalone.py), [actual output](audit_c_n_replay/resonances/stdout.log), [certificate](audit_c_n_replay/resonances/CERT.json): exit 0; stderr empty.

The determinant enclosures at u=0, .08 and .09 reproduce the submitted values near 111320.8304, 53366.0774 and -41182.8424. The uniform core bound is approximately 0.2881397072 and the analytic tail bound approximately 0.03596497181; the rigorous values are the recorded outward interval endpoints, not these rounded summaries.

The standalone resonance wrapper replaces only the unavailable historical path extraction with this run's materialized Appendix A. It does not change radial arithmetic. Its radial-prefix SHA256 is exactly `fe61c0d535216a212951c785c21d103d49afa614dc0edb1179338ce1aa0b40f3`, matching the supplied prefix. The historical whole-file hash is not claimed independently validated.

To reproduce without replacing evidence, copy these source files into a fresh subdirectory within this isolated workspace and execute the indicated interpreter on `cert.py` and then `resonances/check_standalone.py`. The programs use the standard library only. The analytic infinite-tail proof remains essential.

## External references

Each referenced statement was queried through arXiv theorem search first. The returned candidates did not match the exact cited references; the primary sources were then located and inspected through built-in web search. The seven checks and original search results are preserved in [reference checks](evidence/reference_checks.jsonl).

- [DLMF 10.50.1](https://dlmf.nist.gov/10.50) matches the spherical Wronskian convention.
- [Potthast, Theorem 7](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf) matches the first-order Dirichlet shape derivative.
- [Dolz–Henriquez](https://arxiv.org/pdf/2305.19853) supplies the stated parametric boundary-operator antecedent, with its affine parameter and boundary-regularity assumptions.
- [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf) matches the exact-DtN exterior equivalence.
- [Escapil-Inchauspe–Jerez-Hanckes](https://arxiv.org/pdf/2011.10344) is used only for ordinary Sobolev shape-calculus background.
- [Berti–Maspero–Ventura](https://arxiv.org/pdf/2201.04675) is correctly distinguished as periodic infinite-depth harmonic theory.
- [Berti, Theorem 1.2.1 and Remark 1.2.2](https://indico.ictp.it/event/a05229/session/81/contribution/58/material/0/0.pdf) matches the described analytic iteration architecture; J proves its own physical estimates and induction.

## Findings and scope limits

Critical errors: 0.  
Unresolved proof gaps in the submitted scoped theorem: 0.  
First unsupported implication within that scoped theorem: none identified.

The first downstream open arrow is **extension of this local auxiliary family to an admissible whole-wall endpoint at t=1 with c1(1)=c2(1)=0**. No such extension, original full-class uniqueness result, or final original-problem nonauthor audit is established here.

This run changed no canonical control state, original target, frozen sources, Git branches, other workspaces, runtime, package or Goal status. The accompanying state delta is a scoped audit record, not a canonical claim promotion.

