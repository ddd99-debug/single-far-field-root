# Verification result

Terminal verdict: AUDIT_FAILED
Verification JSON verdict: wrong
Run: 20260909T075013Z_e3123c8a6ebb
RH_MODE: AUDIT_RH
Allowed history: the complete current user packet, current verification contract/skills, and this run's own evidence. Prior M74 reports are not premises.

## Theorem and hypotheses audited

The submitted finite claim establishes necessary imaginary-translation energy identities and exact-a decay for nonzero finite-order spherical distributions, and constructs two actual three-atom Helmholtz fields whose restricted ball energies satisfy those identities but have a later strict maximum. The second ball has at least three Dirichlet eigenfunctions at the original fixed k^2. Neither tested field has a complete bounded zero boundary.

The general hypotheses fix k>0, a nonzero complex-linear distribution on S^2, a positive support threshold a, a real translation vector v and a nonempty bounded smooth domain. The support condition forces v!=0, but the statement does not explicitly require |v|=1. Whole zero trace is conditional in the general necessary-condition argument and explicitly absent from the examples.

## Findings

All eight sections were checked in textual order, with 82 deduction checks in statement_checks.json. All 23 supplied exact rational/polynomial assertions were reproduced successfully. No error was found in the exact-a moving cutoff, Green/current/commutator identities, strict positivity, existence of a later conditional maximum, either root bracket, the Gram construction, energy coefficients, unique positive-time maximum, negative logarithmic second derivative, all-t boundary discrepancy, phase-translation exclusions, Cauchy-data uniqueness, or multiple-eigenvalue construction.

The submitted text nevertheless has two local normalization errors: Section 1 claims a<=1 from hypotheses that only imply a<=|v|; Section 7 identifies the outward unit normal with v rather than v/|v|. These are two manifestations of the same omitted convention. The frozen generality can be preserved by correcting the two formulas, with no change to any substantive energy or boundary conclusion.

The strict rule accepts only a proof with no errors and no gaps, so the submitted text receives wrong. This is not a refutation of the scalar countertest.

## First false line

The single first false arrow is:

    supp(g) subset {omega dot v>=a}, g!=0  =>  a<=1

For example, g=delta_e1, v=2e1, a=3/2 satisfies the support premise and violates the conclusion. Replace the right side by a<=|v|, or remove the unused sentence. The later outward-normal occurrence is repaired by n=v/|v| and v dot n=|v|>0.

## Dependencies and evidence

- INPUT_PACKET.md preserves the complete original input, including the entire eight-section proof, statement, source code, provenance and pasted raw log.
- STATEMENT.md records the supplied statement separately.
- statement_checks.json records the full sequential reasoning.
- FOUNDATIONS.md independently derives the exact finite-order, Fourier injectivity, analytic uniqueness, local Helmholtz regularity, zero-extension and Cauchy-data facts. It includes a second direct smooth-coordinate jet proof for the entire-field boundary argument.
- reference_checks.json and both raw search JSON files preserve theorem-search-first and subsequent web retrieval. Nonmatching candidates were rejected; search failure was not treated as a false theorem.
- check_exact_energy.py, supplied_check_exact_energy.log.txt and rerun_check_exact_energy.stdout.txt preserve the supplied executable and both raw outputs.
- rerun_metadata.json truthfully retains a failed exact text-equality check caused solely by one extra trailing blank line in the supplied log. All arithmetic assertions passed.
- memory_snapshot contains all final audit channels, including failed checks.
- verification.json is the required schema-validated report; output_validation.json records validation.
- DEPENDENCY_GRAPH.mmd gives the scope and dependency boundary.

## Reproducibility

From this result directory, execute the existing authorized interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' './check_exact_energy.py'

This uses only the standard library and reproduces all 23 rational checks. The analytic verification is reproducible by following the 82 recorded steps and FOUNDATIONS.md; no numerical root or residual is used. The finalizer records package consistency and writes the explicit noncyclic SHA-256 manifest. Its live exclusions are documented in MANIFEST_POLICY.md.

## Scope and execution limits

The original strict-hemisphere whole-boundary question at arbitrary multiplicity and the physical fixed-plane inverse problem remain unresolved. Their resolution was not part of the claimed finite theorem, so this is not a missing-proof finding. No coefficient-one single-plane incidence was inferred, and test-ball resonance was not equated with test-field zero trace.

Local configuration requests gpt-6-astra with ultra reasoning. Actual backend identity is not independently attested. No additional model role or native verifier, Device B, Goal, Git operation, installation, runtime replacement, purchase, publishing, merge, control-state edit or Lean claim was made. Historical author-side hashes and execution assertions were preserved as provenance and were not independently certified.

The audit's done_when conditions are full sequential and foundational review, complete issue persistence, successful final JSON writing, preserved raw computational evidence, and completed round artifacts. The audit itself is completed even though the submitted proof requires the two local corrections.

