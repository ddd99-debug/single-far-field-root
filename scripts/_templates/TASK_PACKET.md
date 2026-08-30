# Root Task Packet

TASK_ID = `{{ROUND_ID}}`
ROLE = `HISTORY_AWARE_RESEARCHER`
BASE_COMMIT = `UNSET`

## Exact target

One theorem-sized target only.

## Why this is the first legal target

Reference the canonical dependency graph.

## Allowed inputs

- List exact relative paths.

## Forbidden inputs/actions

- No unstated project history.
- No scope expansion.
- No promotion of claims.

## Required routes

- Direct proof attempt.
- Direct refutation/counterexample attempt.
- Literature subsumption check when relevant.
- Exact/computational route when relevant.

## Required deliverables

- `RESULT.md`
- `STATE_DELTA.json`
- `DEPENDENCY_GRAPH.mmd`
- executable artifacts and raw logs, when applicable

## Done when

State an objectively checkable completion condition.

## Stop conditions

Return `CHECKPOINT` if the first open arrow remains unresolved.
