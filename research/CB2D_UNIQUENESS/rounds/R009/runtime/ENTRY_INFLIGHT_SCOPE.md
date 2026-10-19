# Entry in-flight observation scope

Before the R009 watchdog and role launch, the outer coordinator queried
Win32_Process for Python/codex/node commands containing the CB2D checkout path.
The returned list contained only the two interpreter processes for this round's
prepare_r009.py (PIDs 48708 and 35744, created at 12:44:05 +08:00).
The earlier entry query returned no matching process. Those observations are
visible tool returns in this conversation; no nonexistent raw entry JSON is
claimed. They do not inventory processes whose command line lacks this path.

The original native main was also read through the supported app-server
thread/read interface and returned the same ID with status notLoaded before
dispatch. The original Goal returned paused before status-only activation.
Exact interface requests/returns are in control_probe_read/ and
activation_goal_rpc/. No other project's identity or task was resumed.

LIVE_PROCESS_INVENTORY_001.json is a separate, later, actual post-dispatch
observation and must not be relabeled as the startup snapshot.
