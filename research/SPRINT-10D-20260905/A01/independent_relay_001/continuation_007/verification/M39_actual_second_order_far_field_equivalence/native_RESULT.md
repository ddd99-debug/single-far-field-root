# M39 independent verification result

Terminal verdict: **PROVED**, scoped only to the submitted conditional equivalence.
Native verification verdict: **correct**. Critical errors: 0. Gaps: 0.

Run: `20260908T201443Z_caa4a6c42e23`.
RH_MODE: `AUDIT_RH`.
History visibility: the current submitted theorem, full accompanying proofs,
code/certificates and primary sources. Prior verdicts were not evidence.
Model policy: configured/inherited `gpt-6-astra` with `ultra` reasoning for
the verifier and both independent mathematical helpers.

## Statement and hypotheses

For k=1, d=e_z, consecutive first positive j1 zeros a<b, the full specified
canonical W_p and real smooth f_a,f_b, and the actual central sequence C_l,
the following are equivalent: rapid decrease of C_l in every polynomially
weighted norm; existence of real smooth quadratic radial graph paths with
scattered far-field difference O(epsilon^3) in every fixed C^m under
(1-epsilon)U0+epsilon exp(iz); and existence of based real C2 paths in each
spatial C^m with independently existential real smooth second coefficients
and o(epsilon^2) far-field difference.

## Proof and computation evidence

The main proof and collar supplement were checked in textual order.
The outgoing spherical DtN signs and Sobolev bounds imply coercivity after
a mass shift and Fredholm index zero. Positivity of the imaginary trace
form and exterior uniqueness give invertibility without an interior
Dirichlet nonresonance assumption. Fixed real radial diffeomorphisms and
operator inversion give actual material Taylor expansions. The complete
H1 Poisson collar estimate, matching weak traces and normal derivatives,
and uniform local elliptic estimates justify strong spatial remainders.
The radial chain rule gives exactly g=h+f+f^2/R. The fixed-sphere Green
map gives every fixed C^m far-field remainder. Outgoing uniqueness proves
both directions without inward continuation of a formal smooth Z.

The paired and first-order dependencies were independently reconstructed.
Their different triangular maps, conjugations, tridiagonal coefficients,
lowest original rows, all omitted tail rows and interface entries, modal
decay and Cartesian polar reconstruction pass. The central denominator
argument uses the positive l=1 Dirichlet ground state. Its smooth rapid
coefficient criterion remains necessary with arbitrary extra sectors.
The actual Q factorization and automatic l=1 shell-flux compatibility pass.

Both supplied programs were independently transcribed and replayed using
the permitted installed interpreter at 768-bit Arb/Acb precision:

- NEW paired operator: blocks 3,5,...,129 and 4,6,...,130; PASS, exit 0.
- First-order operator: blocks 2,4,...,128 and 3,5,...,129; PASS, exit 0.

The analytic argument, checked separately from the finite computation,
covers every remaining row and both interfaces. The tail bound is
30*130*H_128<10^-200 and the finite inverse norm bound is 1000.
No floating residual or previous verifier status substitutes for this bridge.

## Dependencies and sources

The positive Hankel identity, Wronskian, initial functions and recurrences
match [DLMF 10.49](https://dlmf.nist.gov/10.49#iv),
[DLMF 10.50](https://dlmf.nist.gov/10.50#E1) and
[DLMF 10.51](https://dlmf.nist.gov/10.51).
[Kirsch's primary paper](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf),
Theorem 2.1 and printed pp.83–87, supports the stated first-derivative
method and H1 material convergence; those formulas were also visually
checked in the downloaded primary PDF. The higher-order remainder here
is independently proved in the supplied argument.

The methodological descriptions of
[Escapil-Inchauspe and Jerez-Hanckes](https://arxiv.org/pdf/2011.10344)
and [Bao et al., Theorem 3.3](https://arxiv.org/html/2501.03719v2#S3.SS1)
match their bounded uses. They do not replace this proof's remainder
argument. ArXiv theorem search preceded primary-source fallback; unrelated
retrievals were rejected rather than treated as contrary evidence.

## Scope, first open arrow, and reproduction

No unsupported or false line remains inside the stated equivalence.
The first open arrow beyond this accepted scope is:
**the specified actual central coefficients C_l -> rapid decrease**.
The original fixed-plane uniqueness problem remains unresolved.
No unconditional existence of these equivalent paths, exact nonzero-epsilon
equality, nonlinear equal-data family, or epsilon=1 continuation is established.

Read `SEQUENTIAL_CHECKS.md`, `REFERENCE_CHECKS.json`,
`paired_audit/AUDIT_NOTES.md` and `first_order_audit/NOTES.md` for detailed checks.
The authoritative native output for this run is `verification.json`.
Fresh complete certificate JSON and raw logs sit beside the corresponding
source in each audit directory. Run either source with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' '<audit-directory>/certify_outer_m13.py' --output '<new-local-output>.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' '<audit-directory>/certify_complex_dipole.py' --output '<new-local-output>.json'
```

Use the matching audit directory for each source and keep replay destinations
inside this isolated verification workspace. `CHECKSUMS.sha256` covers the
result packet. No installs, runtime replacement, B/other-workspace changes,
frozen-source edits, branch changes, publication, control promotion, or Goal
mutation occurred.
