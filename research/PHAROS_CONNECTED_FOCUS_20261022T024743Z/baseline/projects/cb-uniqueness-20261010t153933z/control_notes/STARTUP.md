# Startup record

UTC start observed by main: 2026-10-10 15:43:52. Stage T0 remains 15:39:33.
Execution backend: PHAROS. No accepted project facts or global findings existed on initial successful searches.

The native persistent Goal was created for this project, thread 01a1267c-131b-7d33-9e53-147512812cca. It remains active. The exposed update_goal API supports only complete/blocked, not paused. At the finite stage boundary main must save FINAL_READY.json and request actual goal pause/actor shutdown through the prepared ops workflow; never fabricate a successful paused tool call or mark the unresolved goal complete.

Scheduling is anchored at T0: next control beat 2026-10-10T16:09:33Z, next macro audit 2026-10-10T19:39:33Z. Startup control/audit is immediate. Author cutoff 2026-10-11T00:39:33Z, no new long rounds after 2026-10-10T23:39:33Z, hard cutoff 2026-10-11T03:39:33Z. Interruptions do not shift deadlines.

Monitor started with pharos monitor up; verify service observed on port 8191. Workers max and max2 are created, not yet assigned. Initial literature phase precedes route probes.

MCP project selectors by name failed because this session is project-pinned without PHAROS_AGENTS_ROOT. Native gm_search/fact_search with no project argument succeeded and returned empty stores. Fresh pharos mcp-call without PHAROS_PROJECT_DIR failed; use explicit command environment if fallback becomes necessary. No service code/config change was needed.

Active opening helpers: Pharos sub1 (N literature; launcher pid 4461), sub2 (X literature; launcher pid 4479), and Codex auxiliary /root/material_audit (bounded source audit, not a Pharos fact actor). Auxiliary provenance is retained explicitly. Together with main this uses four model tasks, so no authors or verifier are launched concurrently with this full helper allocation. No mathematical computation authorized or needed at startup.

Submission turns will be explicit in worker TASKs: only one author may submit while the other queues. Helper use requires the verifier slot to be free and submissions withheld. No fictitious permit API.
