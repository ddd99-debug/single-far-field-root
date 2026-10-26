# Stop interface readback — 2026-10-26

Read the current project-specific stage_control.py supplied by ops, at /home/ddd/src/Pharos/runtime/ops/w7-launch-20261026T103552Z/stage_control.py. Its pause_goals() reads only this project's active Goal identifiers and uses the native app-server thread/goal/get and thread/goal/set with status paused, then checks the readback and unchanged objective/thread/creation/budget. It makes no model request and does not write the Goal database directly.

The current functions update_goal surface does not expose pause. At actual stage exit, use the existing native pause procedure (via the supplied administrative implementation), record its return in PAUSE_READY, then write the exact-project STOP_REQUEST. The guard repeats the native check if needed, stops only this stage's owned research/services and invokes the already authorized archival owner only after a successful stop.

This file records code inspection, not an executed pause or observed shutdown. W7 remains active. No old project state has been read or changed.
