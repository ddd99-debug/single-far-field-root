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

## Device and quota routing

- Device A is the only Rethlas device and is the GitHub owner/root adjudicator for canonical decisions and final merges.
- Route ordinary discovery, derivation, counterexample search, literature audit, hostile review, and non-local code to Device B first; consume Device A quota only when its unique Rethlas or root role is needed.
- A lack of evidence from a standard mathematical tool is not evidence that a mathematical statement is false.
- Missing evidence and a false claim are distinct audit findings and must be reported separately.

## Branch and path policy

- Branch names use exactly one of `author/*`, `audit/*`, `blind/*`, `rethlas/*`, `root/*`, or `infra/*`.
- Ordinary collaboration uses the root repository, issues, pull requests, and CI. A strict blind task uses a separate sanitized blind repository: branch isolation is not source isolation.
- Only the root adjudicator may modify `control/**`; non-root branches must not modify canonical control state.
- ZIP transfer is limited to strict blind packages and final immutable archives, never ordinary round-to-round collaboration.
- A route-local result must not be promoted to a terminal or global result without root adjudication and the required evidence.

## Code Review Rules

- Authors and final auditors must be separate; the auditor independently reconstructs dependencies and identifies the first unsupported line.
- Reviews must distinguish byte changes, hypotheses, dependencies, scope, and proof/computation evidence.
- No review may promote a claim merely because a model summary, a small residual, a graph, or consensus appears favorable.
- Final merge remains a Device A / root-adjudicator action after required checks and independent review pass.
