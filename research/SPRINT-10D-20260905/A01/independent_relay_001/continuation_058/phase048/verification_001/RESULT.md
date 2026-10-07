# Independent verification result

Terminal verdict: PROVED

RH_MODE: AUDIT_RH

Scope: the submitted statement (A)-(C), “Correct pole accounting and the actual fixed-plane spectral repair test,” and its supporting markdown proof. The verifier JSON verdict is `correct`.

## Statement and hypotheses

The runner's `prompt.md` preserves the submitted statement and proof; this run's memory metadata also records the statement. The argument fixes k>0, d in S^2 and the coefficient-one incident plane. It uses the actual outgoing sound-soft solution and Dirichlet Green function for a nonempty bounded one-sided smooth obstacle with connected exterior. The outer smooth domain strictly contains the obstacle, has connected exterior, and forms a connected shell. All boundary conditions refer to whole boundary components.

## Dependencies and proof evidence

The audit followed the supplied proof in textual order. The 22 statement-check records reconstruct outgoing uniqueness and reciprocity, the one-pole boundary identity, the signed zero-extension distribution, exact degree-zero and degree-one projections, the smooth layer-kernel bijection, finite dimensionality, automatic compatibility, the ground-state simplicity argument, and the separately scoped auxiliary incidence example.

The positive norm bounds are exact consequences of spherical projections and Cauchy-Schwarz. There is no numerical certificate or executable mathematical computation. An independent helper reconstructed Sections 3-4 and the auxiliary example; root checked these deductions independently. Agreement was not used as evidence in place of proof.

Reference checking used arXiv theorem search first. Its returned results did not match the cited passage. Primary web inspection then checked the contextual definitions and equations in [v1](https://arxiv.org/pdf/1610.03237v1) and [v5](https://arxiv.org/pdf/1610.03237v5). The [current primary record](https://arxiv.org/abs/1610.03237) confirms withdrawal provenance; withdrawal was not used to infer mathematical falsity.

## Findings and scope limitations

Critical errors: 0. Gaps: 0.

First unproved or false line in the submitted scoped proof: none identified.

No original same-data pair is constructed. The auxiliary example has a different incident field. No full-class uniqueness result, formal proof, inaccessible-solid equality, or general phase-rigidity theorem is certified.

Exactly one first open arrow for the original problem: eliminate or realize the selected nonzero actual shell field with a complete second zero boundary for the prescribed coefficient-one plane.

## Reproduction and artifacts

1. Read `prompt.md` for the submitted statement and proof, and `audit_memory/meta.json` for allowed visibility.
2. Follow `audit_memory/statement_checks.jsonl` in timestamp order alongside the supplied proof. The early pending reference marker is resolved by the final statement-check record.
3. Inspect `audit_memory/reference_checks.jsonl` and the version-specific primary URLs above. The v5 pole comparison concerns sufficiently distant ray sources.
4. Inspect the independent-review event and aggregation record in `audit_memory/events.jsonl` and `audit_memory/verification_reports.jsonl`.
5. Validate `verification.json` against the required three-field contract. It was validated with `validate_verification_output` and persisted with `write_verification_output`.
6. Check each file listed in `CHECKSUMS.sha256`. The manifest excludes itself and the runner's live, locked `log.md`; all other current run files are covered. The live log is preserved untouched.

No runtime, package, branch, frozen source, canonical control state, publication, or Goal status was modified. All new output is confined to this verification workspace. The configured model pair was gpt-6-astra / ultra, including the helper.
