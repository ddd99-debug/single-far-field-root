# Complete independent verification result

Terminal verdict: `PROVED` — restricted to the supplied scoped theorems.

Run_id: 20260910T104903Z_e0e64698a77c. RH_MODE = AUDIT_RH. Allowed history: the supplied complete packet, its current-run prompt copy, public primary sources, and fresh verifier work only. No previous PASS was a premise. The requested model configuration is gpt-6-astra / ultra; the effective backend remains unverified.

The sequential proof audit, contextual source checks, code audit and independent certificate reproduction found no mathematical critical errors or gaps. The machine output is [verification.json](verification.json). The original fixed-incidence inverse obstacle problem remains OPEN.

## Statements and exact hypotheses

1. For k=1 and coefficient-one exp(iz), two radius-3 sound-soft balls centered at 0 and (6+g)e_z have a genuine physical boundary critical circle for some g and mu in the exact closed half-width-1/100000 rectangle about 2710564338967/10^12 and 7894904058377/10^13. The positive gap and interior latitude make the geometry admissible and the circle nondegenerate. Rotation and positive scaling transfer this scoped assertion to each already fixed original k>0 and d without altering incidence amplitude.
2. A smooth one-sided Helmholtz Dirichlet wall with a smooth critical curve, nonzero transverse normal-trace derivative c, and Im(Delta_Sigma q/c) nonzero has no other nearby exterior zeros. The spherical specialization and the necessary C² zero-graph coefficient are valid under their stated hypotheses. The exact annular example has q=mu+i mu² and satisfies the obstruction.
3. For each fixed nonnegative source degree, the coaxial outgoing-to-regular expansion, target trace and radial derivative coefficients, common-axis parity and finite Gaussian-rational Laurent representation hold on the stated strict separation domain. The compact derivative exchanges do not assert an infinite source-degree interchange.

## Dependency reconstruction and analytic audit

The [Part 1 analytic audit](local_theorems/PART_1_ANALYTIC_SUPPLEMENT.md) checks each stage independently: coefficient-one incidence; orthonormal H basis; both source directions; exact Gaunt normalization; full-source auxiliary Hilbert-Schmidt control; separate infinite input/output tails; the maximum block norm; finite-to-infinite inverse perturbation; the full solution residual; the self-DN Wronskian sign; and the pointwise high normal-derivative tail.

Two boundary issues received explicit reconstruction. First, geometric high-output decay makes beta's boundary trace smooth and gives the reconstructed source fields their required traces. The finite Hankel polynomial provides summable uniform bounds for the radiation remainder, so the full reconstructed scattered field is outgoing. Exterior Dirichlet uniqueness identifies it with the physical solution. Second, the uniform tail estimates remain valid for every larger cutoff; K(R) is therefore an operator-norm uniform limit of finite continuous matrices. Resolvent continuity gives beta(R) continuity, and the high DN tail gives joint continuity of the physical q. These are precisely the continuity assumptions needed by Brouwer.

The [Parts 2–3 sequential audit](local_theorems/SEQUENTIAL_PARTS_2_3.md) checks the tubular PDE differentiation, all coefficients of U/t, the real parameter implicit function theorem capturing every possible zero, uniformity along the curve, the spherical phase specialization, and the exact auxiliary example. It separately verifies distributional normalization of the monopole, the complete center-solid-harmonic calculation, compact holomorphic bounds, each requested derivative exchange, projection normalization and parity. Fresh exact flat-wall countertests confirm that the nonzero phase hypothesis is essential.

[Source checks](sources/SOURCE_CHECKS.md) compare actual definitions and hypotheses. The [Dufva–Sarvas–Sten scalar theorem](https://www.jpier.org/ac_api/download.php?id=07121203) uses regular j_l waves under its term 'incoming'; its translation vector here is -R e_z. The [DLMF Gaunt formulas](https://dlmf.nist.gov/34.3) and [radial identities](https://dlmf.nist.gov/10.49) match the supplied coefficients. Bessel series, recurrences, Wronskians and addition formulas were also checked on their primary pages. The arXiv-first searches did not yield the named identities; unrelated returned statements were not substituted for them.

## Arithmetic and actual reproduction

The [function-by-function arithmetic audit](reproduction/RESULT.md) contains the full enclosure reasoning. It verifies signed floor/ceiling, reciprocal and square-root bounds, complex rectangles, Taylor remainder, Bessel positivity, Legendre intersections, factorial indices, raw point-matrix products, inverse residual scaling, Neumann solution errors, derivative solves, rational infinite sums, all strict assertions and the Brouwer error amplification. Finite rational counterchecks supplement these all-input arguments.

The prescribed Python initially could not import NumPy because its virtual environment excluded base site-packages. An already installed compatible NumPy 2.3.5 was made visible only to the executing process; the exact prescribed interpreter and candidate code were retained. No runtime or package was installed, downloaded, upgraded or replaced. The failed launch, recovery, exact module path, commands, versions and timings are preserved in [execution provenance](reproduction/execution_provenance.json).

The source code matches the supplied code after removing terminal blank lines only. The unchanged certificate and unchanged exported-assertion checker both exited zero. [Independent exact checks](reproduction/independent_arithmetic_checks.json) establish that every value and raw endpoint in both regenerated JSON files equals the supplied JSON. This is semantic equality; byte equality is not asserted because of newline formatting.

The following decimal numbers summarize the exact rational inequalities; their displays are not premises:

| Quantity | Reproduced bound or enclosure |
|---|---:|
| Auxiliary transfer HS norm squared | < 7.844 < 9 |
| Finite inverse norm | < 12.861 < 16 |
| Finite solution norm | < 1.130 < 2 |
| Infinite output tail | < 2.704e-13 |
| Infinite input tail | < 1.308e-19 |
| Full coefficient error | < 8.652e-12 |
| Low-mode normal error | < 2.778e-8 |
| High-mode normal error | < 8.782e-10 |
| Total physical normal error | < 2.866e-8 < 1e-7 |
| Finite Newton row norm | < 0.078405 < 1 |
| First Brouwer deviation | < 1.410e-6 < 1e-5 |
| Second Brouwer deviation | < 8.603e-7 < 1e-5 |

Raw artifacts are [certificate output](reproduction/certificate_output.txt), [core endpoints](reproduction/certificate_core_exact.json), [tail endpoints](reproduction/certificate_tail_exact.json) and [assertion-checker output](reproduction/check_exported_assertions_output.txt).

All required scoped implications are closed: the exact finite arithmetic and analytic tails give the uniform physical function error; the continuous Brouwer map remains strictly inside the exact rectangle; its fixed point and nonsingular C0 give a zero of the genuine physical q. Axisymmetry produces the whole latitude, and the zero Dirichlet trace supplies zero tangential derivatives.

## Findings and limitations

Critical errors: none. Mathematical gaps: none. First unproved or false line within the claimed scoped proof: none found.

The physical root's exact phase sign is not certified. The displayed floating phase ratios, diagnostic.py implementations and branch-scan history were not independently executed in this verification and are not premises. The general phase obstruction is not conclusively applied to the certified physical circle by this packet. No formal proof or Lean axiom audit is claimed.

Exactly one first open arrow toward the original endpoint is recorded: **the scoped local critical-circle information implies a complete second admissible physical zero boundary yielding a distinct obstacle with exactly the same far field.** That implication is unproved and is not asserted by the submitted scoped theorem. The packet also does not supply a global uniqueness proof for the full original class.

No canonical control file, branch, frozen author file, Device-B workspace, publication state, or Goal status was modified. STATE_DELTA.json is a local report, not a canonical claim promotion.

## Reproducibility

Use a new directory containing the three supplied Python files and the prescribed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`

This installation required process-local PYTHONPATH pointing to the already installed compatible package directory:

`C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/Lib/site-packages`

Run `python -u certify.py`, then `python -u check_exported_assertions.py` with that exact executable. The [verifier launcher](reproduction/run_reproduction.py) records outputs and provenance. Do not run in the frozen author directory because the script writes its JSON beside itself. CHECKSUMS.sha256 records the verifier-owned artifacts; mutable native log.md is excluded.

