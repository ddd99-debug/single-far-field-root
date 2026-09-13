# Verification result

Run: 20260913T063719Z_86d7419fb2b2

Terminal verdict: PROVED

Scope: the supplied local theorem “Actual connected coefficient-free whole-wall continua,” including the supplied construction of its actual nonlinear family. This is an independent scoped proof audit. It neither promotes canonical project state nor settles the original fixed-plane problem.

RH_MODE = AUDIT_RH. Allowed history was the user-supplied statement and complete proof, the applicable AGENTS.md contract, and the three required verification skills. The two independent mathematical helpers used gpt-6-astra with ultra reasoning. Historical verdicts were not premises.

## Statement and hypotheses

Fix the original k>0 and d in S2, with p(x)=exp(ik d dot x). Use the explicit l0/l3 base, u in [2/25,9/100], v=1/10, phase modulo 2pi, and the exact real control coefficients produced by the complete supplied nonlinear iteration. There is a common local epsilon such that the exact zero set of H=c/t, continuously extended at zero by C(u)(cos chi,sin chi), contains a compact connected subset spanning every closed subinterval of [0,epsilon]. Its physical image consists of the asserted actual pairs, with compatible auxiliary bases at zero. The displayed z normalization and its inverse preserve the walls and scattering identities.

## Dependency reconstruction

The audit contains 36 statement-check records and eight reference-check records, with zero critical errors and zero gaps. The proof was read in its written order; SEQUENTIAL_CHECKS.json records the direct deduction checks. The independent segment reconstructions are in audit_c_source/CHECKED.md and audit_nrj/NOTES.md.

1. C reconstructs the exact two-sphere base, the full real Legendre equation, and the infinite shifted inverse. The finite preconditioner/residual certificate only supplies inequalities after the all-degree radial and operator-tail bounds have been proved.
2. The source bridge identifies the actual outgoing field through its exterior inverse and complex-rotation covariance, including regularity at both axes. Explicit degree-1/2 entire controls have exactly the stated scalar responses.
3. N retains the exact increasing angular weight, actual conormal measure, low Helmholtz modes, and whole outgoing reconstruction. R completes the base inverse in the required Hilbert spaces and perturbs the actual real projected operator.
4. J realizes both normal velocities by a common conformal increment and a real modulus change, retains the outer tangential residual, obtains an analytic Taylor remainder on fixed complex-parameter spaces, uses actual shell flux, and closes its uniform-neighborhood induction on a positive limiting annulus.
5. K extends these estimates uniformly over the compact base cylinder. It constructs the actual coefficient map, proves its uniform first coefficient, and uses the opposite boundary windings to remove both controls exactly.
6. A proves its finite-dimensional compact-continuum lemma. Generic piecewise-affine zero arcs have a crossing component because the cap signed count is nonzero. Hausdorff limits preserve connectedness, cap intersections, and membership in the exact zero set. The physical-record map is continuous.
7. The scalar formulas z=t exp(-i chi)/(1-t) and t=|z|/(1+|z|) give the asserted normalized entire incidence, real d, expansion, and continuous extension at zero.

## Exact computation and reproducibility

Both certificate programs ran successfully with the already installed interpreter, exit 0. Source, full output and raw logs are retained in audit_c_source/. No runtime or package was installed or replaced.

The directed replay reproduced:

- uniform core contraction bound 0.288139707174203857... and preconditioner norm 5.622419962421829136...;
- exact determinant enclosures at u=0, .08, .09 inside (111320,111322), (53365,53367), and (-41184,-41181), respectively;
- full bounded-sequence error estimates below 3e-63 at all three tested parameters;
- the five extra radial nonresonance enclosures and b^2<49.

These are rigorous outward interval computations tied to the supplied analytic infinite tail. They are not floating-point evidence for a nonlinear zero wall. The nonlinear construction and continuum argument are analytic.

To replay from audit_c_source/ in this isolated workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' .\cert.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' .\extra_radial.py
```

The complete run memory is copied into VERIFICATION_MEMORY_SNAPSHOT.json. REFERENCE_RETRIEVAL_RAW.json and audit_nrj/reference_web_raw.json retain retrieval evidence. The final JSON uses the required three-field contract.

## References and their scope

Every reference group was queried using the required arXiv theorem tool first. Its unrelated returned statements were rejected as matches. Primary-source web fallback located the cited results.

The spherical convention agrees with [DLMF 10.50.1](https://dlmf.nist.gov/10.50). The first-order boundary derivative agrees with [Potthast, Theorem 7](https://www.researchgate.net/publication/230989887_Frchet_differentiability_of_boundary_integral_operators_in_inverse_acoustic_scattering). The supplied proof independently derives both facts in its setting.

The parameter-holomorphy background has affine boundary parameters and the stated regularity assumptions; it does not supply spatial entireness or the new coupled inverse. [Dölz and Henríquez](https://arxiv.org/pdf/2305.19853)

The real exterior/DtN variational equivalence is correctly identified as background, while the small complex-embedding and angular-weight estimates are proved in the submission. [Chandler-Wilde, Theorem 1.14](https://www.sam.math.ethz.ch/zss/zss2006/News/zss_07_sncw.pdf)

The remaining four reference contexts and their exact locators are in audit_nrj/REFERENCE_CHECKS.md. Their shape-calculus, periodic harmonic, analytic-scale iteration and continuation results are accurately separated from any unproved global physical hypotheses. Readable primary text discharged these checks despite some unsuccessful alternate retrievals.

## Scope limitations and first open arrow

No unproved or false implication was found within the supplied local theorem. There is no formalization or proof-assistant axiom certificate, and no such claim is made.

The single downstream original-problem arrow remains: construct actual coefficient-free distinct whole-wall pairs approaching t=1 with the uniform meridian holomorphic width, first/second derivative bounds and positive physical difference-quotient lower bound required by the stated endpoint criterion.

The present proof does not assert such continuation, a global component, a graph selection, full-class uniqueness, or a final original-problem nonauthor audit.

