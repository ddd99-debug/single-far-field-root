# CB2D-R006-REVIEW-RECOVERY-01 control review

Recorded 2026-10-18, after the R006 window. This is not a reconstructed historical report.

## Evidence and classification

The fixed archive is `f2dca3b52dd6849c7c80390443edceaec896e717`. The 15 control files in `BASELINE_CONTROL_MANIFEST.json` were read as complete bytes and compared to `git show` at that commit. `OUTER_PUBLIC_GOAL_CALLS.json` indexes only public calls/returns and lifecycle events in the original coordinator rollout, from 2026-10-17 04:00 UTC through 2026-10-18 11:00 UTC. No protected payload was decrypted; no hidden reasoning was used.

1. R006 T0 was 2026-10-17 04:07:39 UTC, with a six-hour deadline at 10:07:39 UTC. The actual native main remained `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`, problem `cb2d/CB2D-R001-20261016`.
2. The old isolated wrapper recorded successful `taskkill /T /F` returns for its own native main and verifier trees at 10:07:39.552060 UTC. This is evidence for local termination about 0.55 seconds after the nominal deadline. It is not a provider-side cancellation receipt. The archive labels that latter fact UNKNOWN.
3. Full inspection of the old wrapper shows a wall-clock local-process stop loop. It contains no Goal pause request and no independent Goal control client. Its `finally` block only stops those owned processes and writes a local stop receipt.
4. The last recorded outer public tool call before the deadline is at 04:32:58.926 UTC. The next recorded one is at 2026-10-18 10:21:05.268 UTC. At that reentry `get_goal` returned the same Goal still active. In the covered public trace there is no deadline-time Goal pause dispatch and no failed Goal pause return. This is **NO_PAUSE_REQUEST_OBSERVED_IN_COVERED_TRACE**, not **INTERFACE_FAILURE**. The cause of the coordinator activity/log gap is **UNKNOWN**; absence of a log entry does not establish an unrecorded request or its cause.
5. The later actual pause and readback set the same Goal paused at 2026-10-18 10:21:18 UTC, 87,219 seconds (24 h 13 m 39 s) after the old deadline. This did not recover the missed timely pause.
6. The first final path-based process check counted two archive-time Python processes; a later separate check found none. Both receipts remain, rather than erasing the first check. Neither provides a provider cancellation receipt.

## Recovery control gate

The installed CLI is 0.153.2. Its generated public schema contains `thread/goal/get` and `thread/goal/set`; the [official app-server protocol](https://learn.chatgpt.com/docs/app-server) documents the same persisted Goal API and status-only updates without replacing the objective. The recovery uses a task-owned stdio client, with no daemon restart, shared configuration edit, direct database access, thread resume, or model invocation during the control test.

`runtime/stop_probe/` records a five-second independent deadline test: the gate was closed and read back, the owned non-model canary tree was stopped with an actual return, and the bound Goal was set to paused and read back through JSON-RPC. Objective, creation time, usage, and identity were preserved. The outer app's `get_goal` then returned the same updated pause timestamp. The test did not activate the Goal, and does not claim to test an active-to-paused transition or provider-side cancellation.

`runtime/WATCHDOG_ARMED.json` confirms a separate process has armed the actual recovery deadline, 2026-10-18 14:52:59.159091 UTC (22:52:59 Beijing). It closes the dispatch gate, stops only registered recovery process trees, and sends/readbacks the same status-only pause without requiring a mathematical main final reply. Early delivery uses the identical close path. The original Goal stays paused throughout this separately authorized finite review.

Gate judgment: **PASS for this finite paused-Goal recovery, with local termination scope**. Provider-side cancellation is UNKNOWN absent a native receipt. All math dispatches remain subject to the registered launcher and the fixed deadline. If the watchdog is absent or errors, the gate closes and no model is launched.

No historical R006 synthesis or first reviewer report has been created. Its seven proof drafts retain their archived acceptance status until a separately dated recovery review actually examines them.
