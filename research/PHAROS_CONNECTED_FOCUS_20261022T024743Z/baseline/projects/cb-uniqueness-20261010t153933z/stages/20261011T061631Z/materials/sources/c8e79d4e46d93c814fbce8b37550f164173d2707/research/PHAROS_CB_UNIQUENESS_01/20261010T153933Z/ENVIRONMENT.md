# Stage environment

execution_backend: PHAROS
Pharos installation: aa0b72e4a7211311a3156ef7d993cd3be9f57445
Reference version matches installation. Main/pinned-verifier Codex CLI observed 0.153.4; project-owned sub6's actual startup header reports Codex 0.155.0 (recorded in control_notes/sub6_ownership_readback_20261010T1717Z.txt). These are per-actor observations, not one uniform executable claim; no upgrade was performed by main. Python 3.12.3; Node 22.14.0; Ubuntu-24.04 WSL2.
Project: cb-uniqueness-20261010t153933z; tag cb1010; verify port 8191; roles max:2.
Configured model gpt-6-astra; main ultra; workers/verifier max. Names are configuration observations.

T0: 2026-10-10T15:39:33+00:00
Author cutoff: 2026-10-11T00:39:33+00:00
Hard deadline: 2026-10-11T03:39:33+00:00
Long-round cutoff: 2026-10-10T23:39:33+00:00
No tighter current-session budget was supplied. Default finite 12-hour maximum applies; early finish allowed by TASK §7. Last 3 hours reserved for final review, archive, remote readback and shutdown. Recovery does not reset these times.

Main tool observation at startup: create_goal/get_goal available and used. update_goal schema exposes complete/blocked only, not paused; final goal pause requires ops using the real session control. Main will not report a fabricated pause. Native project-pinned MCP calls succeed when the optional project selector is omitted.

Maximum 2 authors, 4 simultaneous Pharos model tasks, 1 in-flight fact_submit. Main arranges actual submission turns; no native global gate is claimed. Each worker round is limited to 3600 seconds for checkpointability; repeated rounds remain subject to the author cutoff and native DEADLINE timestamp. An external project-scoped watchdog enforces author and hard stop boundaries.

Monitor interpretation at 17:27Z: the newly nonzero api_errors count matched the unanchored signature `quota` inside the proof word `quotation`, not an observed request failure. Current project author/verifier logs contained no other API signature. Evidence: control_notes/API_METRIC_FALSE_POSITIVE_20261010T1727Z.md. Counters and shared deployment code are unchanged; do not classify this false positive as a backend outage.

Upstream main/worker/verifier contracts apply subject to the task-specific direction and finite budget. No reinstallation, upgrade, account change, global configuration change, RH_MODE fabrication or cross-project restoration is authorized.

Git archive branch: author/pharos-cb-uniqueness-20261010T153933Z
Only writable Git result path: research/PHAROS_CB_UNIQUENESS_01/20261010T153933Z/
Root archive worktree (ops only): /home/ddd/math-research/pharos-cb-20261010t153933z
# Runtime exception: 2026-10-10 source-audit helper

Reader MCP usage correction, 16:53Z: sub4's own failed fact_get calls supplied an unnecessary project-name selector despite project pinning. A real fresh reader-role pharos mcp-call without that selector succeeded; response and diagnosis are under control_notes/reader_fact_get_probe_20261010T1653Z.json and HELPER_MCP_SELECTOR_20261010T1653Z.md. Future helpers/reviewers omit optional project selectors. This was a calling-convention issue; no backend or fact-store outage was established and no earlier failed call is reclassified as successful.

Complete exception register: control_notes/NATIVE_HELPER_EXCEPTIONS.json. It includes the earlier startup /root/material_audit as well as /root/standard_source_audit. Ops identified the former's actual start at 15:44:23Z and the real 16:33:05Z list response showing material_audit completed and standard_source_audit interrupted. The startup output literature/notes/startup_material_audit.md remains advice/source work only. Neither helper counts toward either required fresh final review; neither will be recreated through built-in tools. Ops will include sanitized control-event evidence in the archive.

At 17:00:25Z main saved two fresh, real targeted list readbacks (both complete returned responses) in control_notes/NATIVE_HELPER_STATUS_READBACK_20261010T1700Z.json. material_audit returned completed; standard_source_audit returned interrupted. Neither targeted tree returned descendants or any running actor. These were the user-requested diagnostics only, with no spawn, resume or query of unrelated conversations. Pharos sub4 and sub5 have now completed their replacement/source literature tasks; their reports remain advice and count as zero fresh final reviews.

Built-in /root/standard_source_audit was started, then interrupted on the operator's enforcement instruction. Actual start, interruption and targeted agent/descendant status readbacks are preserved in control_notes/NATIVE_HELPER_EXCEPTION_20261010T1635Z.json. The final readback is interrupted with no descendants; it cannot count as either fresh final reviewer. No source note from it was present at inspection. A replacement was launched as project-owned Pharos sub4, launcher pid 26606, and completed. Task: tasks/helper_standard_sources_20261010T1633Z.md. Launcher log: control_notes/source_audit_launcher_20261010T1633Z.log. Actor log: subagents/sub4/logs/20261011T003330.log. This was an operational exception, not a mathematical reassignment or proof result.

Fresh final reconstructions launched 18:02Z exclusively through pharos sub: sub8 (session 01a126fb-20fe-7530-9a40-751d21e8aa77) and sub9 (session 01a126fb-3886-72a2-83da-16ae5eba3941). Actual headers report Codex 0.155.0, configured gpt-6-astra/max. Full actor/home/log/PID ownership is control_notes/FINAL_REVIEW_ACTORS.json; wrapper and native binary rows are one model actor each. Both author loops are stopped with completed reports and released submission turns. Both final reviewers completed by 18:16Z and their process readback shows neither launcher remains. Each report binds the exact frozen packet; the administrative acceptance-state exposure is disclosed, so no completely status-blinded review is claimed.

After both independent reports completed, main launched bounded comparison helper sub10 through pharos sub, launcher pid 71208, session 01a12708-6f78-7ab2-9310-33cf71fc9a99, log subagents/sub10/logs/20261011T021705.log. Task tasks/final_review_comparison_20261010T1816Z.md reads both full reports and returns advice only; it counts as zero final reviews. Ownership/header readbacks are in control_notes/FINAL_REVIEW_COMPARISON_*. No author or verifier is in flight. Full project shutdown, real Goal pause and ops archive/remote readback remain pending.

The fresh first-class pharos report actor ran in reporter/, launcher 73959, session 01a1270e-460a-7310-bdff-65469b8d6d08, log reporter/logs/20261011T022328.log, observed CLI 0.155.0 and configured gpt-6-astra/max. It produced human_report/md/cb-uniqueness-20261010t153933z_2610110234.md and the corresponding 19-page PDF. A bounded report-fidelity helper ran exclusively through pharos sub as sub11, launcher 78038, session 01a12719-e6ff-7862-a77c-f843381f9b9b, log subagents/sub11/logs/20261011T023610.log. It counts as zero final reviews and identified only the known need to explain raw runtime metrics. Both actors completed and exited; report hashes passed readback after completion. No source theorem or carrying proof was changed.

At the 18:39:33Z control the actual project-filtered model-process readback contains only main. Both authors, sub8/sub9, sub10, reporter and sub11 are stopped/completed. Main's wrapper/native rows count as one actor. The project monitor and its own verifier service are non-model services still present; full shutdown is not claimed. The actual Goal remains active and awaits ops' real pause/control procedure. No new research epoch is authorized.

Human-report runtime clarification: usage.py counts each sampled alive-to-false transition as a worker death without classifying cause. Thus the reported seven transitions are not automatically seven crashes. The API count two is the documented quotation false positive. reviews/RUNTIME_METRIC_READING_NOTE.md accompanies the unmodified human report; original counters, report bytes and deployment code remain intact.

## Ops endpoint readback

At 2026-10-10T18:45:50Z the installed bundled Codex0.153.4 app-server accepted thread/goal/set with status paused for the exact existing project thread. Native get and separate read-only SQLite both confirmed paused. This control API is distinct from the main model tool schema; the earlier model-tool limitation is preserved in its original snapshot. No direct database update, model change or account change occurred. All project-local actors/services were stopped and repeatedly absent; own watchdog exited. See ops/native-goal-pause.json, ops/native-goal-post-stop.json and ops/runtime-final-readback.json. Provider-side cancellation is not independently observable.
