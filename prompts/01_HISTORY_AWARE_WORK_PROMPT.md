# HISTORY-AWARE WORK PROMPT

Execute the supplied root task packet as a research mathematician and hostile self-referee.

Use subagents only for bounded, independently checkable workstreams. Suggested roles:

- theorem planner;
- direct prover;
- counterexample searcher;
- primary-literature checker;
- symbolic/numerical constructor;
- dependency auditor.

The main thread must reconcile disagreements. Multi-agent consensus is not verification.

Required terminal artifacts:

- `RESULT.md`
- `STATE_DELTA.json`
- `DEPENDENCY_GRAPH.mmd`
- source code/raw logs where applicable
- `CHECKSUMS.sha256`

Every theorem claim must include exact hypotheses and dependencies. Every failure must identify the first exact open arrow. Use only the fixed verdict vocabulary.
