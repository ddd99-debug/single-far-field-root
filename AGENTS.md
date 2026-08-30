# Repository Agent Contract

## Authority

1. `control/workflow.json` is the machine-readable project state.
2. `control/CLAIM_LEDGER.csv` records claim status and supporting evidence.
3. `control/CANONICAL_STATE.md` is the human-readable state derived from the two files above.
4. Chat transcripts and model summaries are non-authoritative.
5. No claim may be promoted without a path to a proof, exact computation, validated numerical certificate, formal proof, or an explicitly scoped expert audit.

## Frozen target discipline

- Preserve the exact hypotheses and quantifiers in `control/PROJECT_CHARTER.md`.
- Do not replace the target object by a more convenient surrogate.
- Do not widen a theorem's hypotheses or narrow the conjecture silently.
- State every imported theorem with its exact assumptions and source.

## Required proof discipline

Every mathematical result must separate:

- theorem statement;
- hypotheses;
- dependencies;
- proof or computation;
- scope limitations;
- first unproved or false line;
- reproducibility instructions.

A small residual, a graph, floating-point agreement, or multi-agent consensus is not an exact theorem.

## Fixed verdict vocabulary

Use exactly one terminal verdict:

- `PROVED`
- `REFUTED`
- `CERTIFIED_NUMERIC`
- `CHECKPOINT`
- `INPUT_INVALID`
- `AUDIT_FAILED`

## Round outputs

A completed lane must provide:

- `RESULT.md`
- `STATE_DELTA.json`
- `DEPENDENCY_GRAPH.mmd`
- `CHECKSUMS.sha256` when files or executable artifacts are produced
- raw logs and source code for computational claims

## Role separation

- History-aware workers may use only the root task packet and explicitly allowed state.
- Blind workers may use only the blind packet.
- Auditors must reconstruct dependencies independently and identify the first unsupported implication.
- Only the root adjudicator may edit `control/workflow.json`, `control/CLAIM_LEDGER.csv`, and canonical state files.

## Formalization

- Formal proofs may not contain `sorry`, `admit`, or an opaque replacement theorem that changes the original semantics.
- Record `#print axioms` or the corresponding proof-assistant dependency audit when applicable.

## Completion condition

A task is complete only when its declared `done_when` conditions are met. Otherwise return `CHECKPOINT` and name exactly one first open arrow.
