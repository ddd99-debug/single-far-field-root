# R005 — final raw-log availability correction

2026-10-20 UTC. This supersedes the raw-log availability statement in
READ_LEDGER_005.md and the raw-log count in READ_LEDGER_CORRECTION_005.md.
Both earlier files and their bindings remain unchanged.

There are **four** original raw logs in the supplied C003 packet:

* dual_functional_run_003.log
* interval_run_003.log
* real_system_run_003.log
* two_field_run_003.log

All four are present and match the original frozen manifest. Their
exact lengths and hashes are recorded in FREEZE_ADDENDUM_005.json,
whose machine-checked count is correctly 4. The preceding prose
addendum's word “five” was a counting typo.

The initial `rg --files` listing omitted these logs; it did not establish
absence. Their original raw contents were not separately read as proof.
Their existence and hashes were checked. The full author RUN_LOG_003.md
and R005's own executed reproduction are distinct evidence.

No mathematical claim, source, certificate, reproduction or cost bound
changes. Every initially frozen 005 byte, the first addendum, and all
001–004 bytes are preserved. This is a reading-ledger correction only.
