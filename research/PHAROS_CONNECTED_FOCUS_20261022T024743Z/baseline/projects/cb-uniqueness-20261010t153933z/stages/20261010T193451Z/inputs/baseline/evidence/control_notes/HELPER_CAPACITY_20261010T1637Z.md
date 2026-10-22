# Capacity and pending X verifier slot

Actual allocation after 16:37Z: main; max2 under its original queue-only TASK; Pharos sub4 standard-source audit (launcher pid 26606); Pharos sub5 N monotonicity literature audit (launcher pid 28766). Four model tasks. max is stopped after its completed first round; its submission turn was released. No verifier is in flight and no author has an effective submission turn.

sub4 log: subagents/sub4/logs/20261011T003330.log. sub5 ownership: subagents/sub5, launcher control_notes/monotonicity_launcher_20261010T1637Z.log; its exact actor log is recorded by the runtime under subagents/sub5/logs. Both are advice-only helpers and neither replaces either required fresh final mathematical reviewer.

The draft tasks/max2_verify_20261010T1632Z.md now requires both a successful pharos assign after the current completed report and control_notes/X_VERIFIER_SLOT_RELEASED.md. Main must verify that at least one helper has actually completed before creating that release file. Do not launch max again while the resulting main + max2 + helper + verifier allocation would already fill four slots. No native helper may resume.

The refused assign was a documented runtime guard, not a mathematical rejection or backend outage. Do not bypass it by editing the worker TASK or status file. max2 has a graceful stop requested so the next completed-report boundary can be used safely.
