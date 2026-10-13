# Stage08 stop-path candidate delivery

Prepared for root review only. The live stage_control.py has not been changed, no watcher restarted, and no research/Goal/process was paused, signalled or killed.

## Scope of the candidate

- A real authorized stop first writes STOP_REQUESTED and performs local /proc ownership + start_ticks revalidation, SIGSTOP then SIGKILL of exact project actors/launchers/services before any native Goal/API/status request.
- No process-group blanket kill. Exact prepared OPS scripts are excluded; the native_goal_control/quota app-server and immediate API children are excluded by verified parent script identity, so periodic stop sweeps do not kill an in-progress native pause.
- Local-only stop sweeps do not depend on synchronous CLI/service status commands. Telemetry errors are nonfatal. Original tmux process naturally exits when its exact main process is killed; shared tmux server is never killed.
- watch recognizes both STOP_REQUESTED.json and QUOTA_GUARD_STOP_REQUEST.json. Before either marker it only waits: no research wall-clock cutoff.
- After a trigger watch performs immediate local quiesce independently. Native metadata takeover waits120 seconds, beyond two normal55-second API call allowances, and an independent stop-metadata flock prevents parallel native receipt/STOPPED writers. Takeover retries no more often than every30 seconds.
- STOPPED.at is created on actual empty-process confirmation and retained on later sweeps. Goal status comes only from a fresh native readback; compliant_stop_confirmed requires both empty local processes and actual paused Goal. UNKNOWN/nonpaused is preserved, never fabricated.
- Unfinished verification artifacts are listed as pending/interrupted, with prior-failure uncertainty explicit. Existing terminal native receipts remain authoritative; no fact or verdict is synthesized.
- Final nonmodel archival uses the existing prepared path, after local stop. It may preserve a Goal pause failure as UNKNOWN and must not be described as fully compliant until paused is actually confirmed.

## Validation performed

Python syntax compilation and13 isolated unittest/mock tests passed. Tests cover reused PID rejection, unproven ownership rejection, exact OPS exclusion, freeze-before-kill without external calls, status-timeout handling, finish retry ordering, dormant watch, early quota marker, emergency gate,120-second post-trigger recovery, metadata flock exclusion, stable first stop time and absence of research wall-clock deadlines.

The tests import the candidate read-only, mock every signal/launcher/API path, and use temporary directories for test receipts. No real os.kill, subprocess.Popen, native Goal mutation or network request was executed by the tests.

## Adoption

1. Root reviews the candidate and checks the live source hash still matches the base below.
2. If approved, replace only the live stage_control.py with the reviewed candidate.
3. Restart existing nonmodel stage_control watch PID41349 so it loads the new watch code. Do not launch another main or Goal.
4. Existing quota watcher PID41350 calls stage_control.py fresh when a quota stop triggers; it does not require restart for this candidate alone. If root elects to restart it, preserve existing initial balance and sequence (current quota_watch.py already does so). No new T0 or countdown.
5. continuous_archive.py needs no change or restart. It already exits when STOP_REQUESTED appears.
6. No actual stop drill was run because research is authorized and ongoing.

## File hashes

- stage_control.py: SHA-256 5468dbc3be631170c268d2b152a16b72845a079fc369c94a40eb5df3c3c47676
- stage_control_candidate.py: SHA-256 16ce6597b464c982d9fc560506974e31c305549c8a0fb21224c2538333488dab
- test_stage_control_candidate.py: SHA-256 35c8e86e8e99c78fe0a13b0f74fb7b2aa69cdb8b7933da9984d08e2d243169e4

Prepared at 2026-10-13T03:48:22.972343+00:00.
