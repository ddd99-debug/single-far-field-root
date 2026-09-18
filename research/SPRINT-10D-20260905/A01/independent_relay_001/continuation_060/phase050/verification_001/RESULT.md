# Independent verification result

Run: `20260918T042742Z_6fdd3625f961`

Terminal verdict: **AUDIT_FAILED**

Verification JSON verdict: `wrong`.

RH_MODE: `AUDIT_RH`. Allowed history: the current user task packet, its full coefficient/code/certificate appendices, the supplied agent contract and the three required verification skills. Both mathematical helpers were explicitly configured as `gpt-6-astra` with reasoning effort `ultra`. This was an independent scoped audit, with no author workspace or historical mathematical verdict used.

## Statement, hypotheses and scope

The submitted statement concerns exactly the pa2 and pb3 finite trial fields defined by the complete rational decimal coefficient arrays in `candidate_inputs.json`. The graph functions use the exact real logistic, the incident plane has coefficient one, and all 25 outgoing terms are retained. The target assertions are the analytic obstacle/field properties, the four strict component enclosures at the two specified outer-wall points, and the signed distributional formula for exterior zero extension.

No optimizer behavior, clipping implementation, sound-soft trace property, historical inverse theorem, actual Dirichlet solution, infinite correction or original uniqueness conclusion is assumed. Those claims remain outside this result.

## First false line

Lemma 1 says:

> The positive gap makes the closures separated in the radial direction and the solids distinct.

The solids in this very proof are nested. On every ray their closures have radial intervals `[0,R_a(omega)]` and `[0,R_b(omega)]`, and `R_b>R_a`. Thus `closure(D_a)` is contained in `D_b`; the two solid closures overlap, including at the origin. Their radial boundary points are separated, but the closures of the solids are not.

This is an incorrect auxiliary assertion, not a counterexample to (A), (B) or (C). Its intended boundary-separation meaning is apparent, but the strict full-markdown rule requires recording the false sentence instead of silently replacing its object.

Repair: replace that sentence with “The boundary radii are separated by more than 4/5, so the solids are distinct; in fact, closure(D_a) is contained in D_b.” No coefficient, geometry or field change is needed. No other critical error or gap was found.

## Proof and computation checks

The proof was checked in textual order. The complete deductions are recorded in `statement_checks.jsonl`, with separate reference and failed-check records. The geometry bounds, origin neighborhood, analytic regular-level-set boundary and connected exterior arguments are valid. Direct differentiation verifies the Hankel derivative identities and radial ODE. Rodrigues' formula supplies the angular ODE, and smoothness extends the Helmholtz identity through the polar axes. The finite outgoing sum satisfies the Sommerfeld condition with the complete incident plane retained.

The arithmetic audit checked signed floor/ceiling, reciprocal, interval products, complex division, all Taylor remainder degrees, the exponential geometric tail, every logistic branch, exact Legendre evaluation, Hankel conventions and the correspondence of the code to the field. No error was found. The normalizing-denominator dependency from Lemma 2 is discharged by the later program checks, not assumed from a printed success flag.

The submitted program was transcribed without changing its arithmetic and executed under the expressly allowed installed Python interpreter with assertions enabled. All 12 integer endpoints and the entire certificate object match the supplied output. Exact rational comparisons independently verify the displayed rounding and all four strict component inequalities. The execution records every positive denominator interval for degrees 0 through 24, repeated for the two records.

| Trial | Real trace enclosure | Imaginary trace enclosure |
|---|---|---|
| pa2 | [0.012272686039, 0.012272686040] | [-1.695385182027, -1.695385182026] |
| pb3 | [-1.023076110280, -1.023076110279] | [1.571659915063, 1.571659915064] |

Green's identity has the stated signs because the exterior domain's normal at the obstacle is `-n`. For a compact boundary patch, a tubular test with zero trace and prescribed normal derivative isolates the divergence term. Taking the normal derivative to be a nonnegative cutoff times the conjugate trace proves that term is nonzero. Thus the retained-source and specified-trial rejection arguments pass.

There are no external-paper citations to look up. The required reference-check stage records this fact; its arXiv-first lookup condition is not triggered. No missing literature evidence was misclassified as a false theorem.

## Dependencies and reproducibility

Dependencies are the exact supplied inputs, elementary differentiation/Taylor/Green identities, the reviewed interval implementation and its actual reproduced output. See `DEPENDENCY_GRAPH.mmd`. There is no formal proof-assistant artifact or imported axiom audit in this candidate.

From this run directory, using PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B exact_trace.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B audit_reproduction.py
```

`reproduction.log` preserves the original stdout. `expected_certificate.json` preserves the supplied expected object. `reproduction_audit.json` records exact comparison checks, runtime identity, all normalizer intervals and logistic branches. `CHECKSUMS.sha256` covers the run artifacts. JSON whitespace in the input and expected-output transcriptions is compacted; every coefficient string and value is retained.

## Completion boundary

The requested verification has been completed and the strict JSON written. The submitted text is preserved; this audit does not silently repair or promote it. The only correction needed for acceptance of this scoped proof is the first false line identified above. The original unrestricted mathematical problem remains unresolved. No control state, Git branch, other workspace, Goal status or publishing action was changed.
