# N verification turn release — 2026-10-10T17:19Z

Main has read max's latest completed report worker_report/max/20261010T170812Z.md and max2's completed report worker_report/max2/20261010T171649Z.md. The latter explicitly releases its sole submission turn after both calls completed. At 17:19:10Z pharos status showed both workers stopped. A project-scoped OS probe showed sub6 only, with no worker or verifier Codex task remaining; main remains active. Wrapper and binary rows belong to the same sub6 task, not two model tasks.

Main now reserves the sole turn for max's complete finite-codimension candidate, effective upon successful assignment of tasks/max_verify_finite_codimension_20261010T1719Z.md. main + sub6 + max + at most one verifier = four model tasks. max2 may not submit. No helper or second verifier may be launched while these slots are occupied.

This is an actual scheduling record, not a permit API. It does not accept the N candidate or change general CB/SC status. Calls remain sequential and max must explicitly release the turn on round completion.
