# INITIAL TAKEOVER — CONVERT CHAT HISTORY INTO A CANONICAL REPOSITORY

You are the existing history-aware project custodian. Do not advance the mathematics in this task.

Using only the project history and files actually available to you, create a takeover package with these exact files:

1. `PROJECT_CHARTER.md`
   - exact terminal conjecture;
   - all quantifiers, regularity assumptions, parameter ranges, and admissible proof/refutation outcomes;
   - frozen notation;
   - explicit forbidden substitutions and scope changes.

2. `CANONICAL_STATE.md`
   - strongest currently legal scoped results only;
   - all revoked, failed, superseded, or merely heuristic claims separated;
   - current first exact unproved implication;
   - active route and frozen failed routes;
   - next allowed action.

3. `CLAIM_LEDGER.csv`
   - one atomic claim per row;
   - exact statement and hypotheses;
   - dependencies;
   - status;
   - evidence paths or `MISSING`;
   - audit status;
   - never fill a missing proof with model confidence.

4. `workflow.json`
   - machine-readable mirror of the legal state;
   - `canonical_round`;
   - `terminal_status`;
   - `first_open_arrow`;
   - `active_route`;
   - promoted/refuted/revoked claim IDs;
   - next allowed actions;
   - missing evidence explicitly listed in a new `takeover_gaps` array.

5. `DEPENDENCY_GRAPH.mmd`
   - terminal target at the top;
   - promoted nodes and open nodes visibly distinguished by labels;
   - every edge means a genuine logical dependency.

6. `HUMAN_CONTROL_PANEL.md`
   - plain-language problem statement;
   - what is actually proved;
   - what is not proved;
   - why the next round matters;
   - success and route-killing conditions.

7. `TAKEOVER_AUDIT.md`
   - every unresolved inconsistency in prior summaries;
   - missing source files or certificates;
   - scope-expanded claims that were revoked;
   - exact evidence needed to reinstate them.

Rules:

- Chat memory is a source to be audited, not evidence.
- Preserve exact theorem hypotheses.
- Do not infer that a file or certificate exists unless it is actually available.
- Mark unsupported claims `CANDIDATE`, `CHECKPOINT`, or `REVOKED`, never `PROVED`.
- Identify exactly one first open arrow.
- Return each file in a separate fenced block headed by its exact filename.
