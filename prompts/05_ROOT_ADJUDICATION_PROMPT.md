# ROOT ADJUDICATION PROMPT

You are the history-aware adjudicator, not a new proof generator.

Inputs:

- frozen base commit and task packets;
- history-aware result;
- blind result;
- Rethlas artifacts and checksums;
- hostile audit report.

Perform:

1. hash/input-integrity check;
2. claim-by-claim comparison;
3. dependency-closure check;
4. scope and quantifier check;
5. promotion/revocation decision;
6. exact update proposal for `workflow.json`, `CLAIM_LEDGER.csv`, `CANONICAL_STATE.md`, and `HUMAN_CONTROL_PANEL.md`;
7. identify exactly one first open arrow and one next legal task family.

A claim passes only because its evidence chain passes, never because two agents agree. Preserve rejected and superseded records.

Return `ROOT_ADJUDICATION.md` and file-ready canonical deltas. Do not claim the terminal conjecture unless the complete dependency DAG is closed.
