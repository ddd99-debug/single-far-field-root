# Preserved P005 replay launch failures

At 2026-10-20T17:38:32Z both isolated replay wrappers failed at
Node's child-process launch:

`Error: spawnSync C:\Program Files\nodejs\node.exe EPERM`.

The wrappers exited with code 1. Their child-process exit status was
null, and neither certificate program started or produced output.
The exact copied sources and all input data remain present and
byte-identical in `replay_005/C_003` and `replay_005/C_004`.
The returns and empty stdout/stderr logs are preserved separately.

This is an observed OS process-launch failure, not an automatic
approval-review decision with a supplied rationale. No mathematical
failure of either certificate follows. No success is inferred.

Because the user explicitly prohibited bypass, P requested clarification
before invoking the unchanged scripts through the ordinary direct exec
tool. No escalation, dependency installation, configuration change,
permission change or alternate service was attempted. The mathematical
and code reconstruction continues independently of that pending question.

Any later authorized execution must have a new separately named log and
return. It must not overwrite these failures or relabel the wrappers
as successful.
