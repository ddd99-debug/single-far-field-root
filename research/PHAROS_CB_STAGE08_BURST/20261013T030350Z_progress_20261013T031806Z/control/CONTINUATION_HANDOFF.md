# Stage08 single active burst

{
  "project": "cb-uniqueness-20261010t153933z",
  "project_dir": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z",
  "tag": "cb1010",
  "verify_port": 8191,
  "native_thread_id": "01a1267c-131b-7d33-9e53-147512812cca",
  "native_goal_id": "3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf",
  "execution_backend": "PHAROS",
  "models": {
    "main": "gpt-6-astra/ultra",
    "workers": "gpt-6-astra/max",
    "verifier": "gpt-6-astra/max"
  },
  "max_simultaneous_pharos_model_tasks": 24,
  "max_inflight_fact_submit": 1,
  "automation_id": "pharos",
  "stage_id": "20261013T030350Z",
  "stage_number": 8,
  "status": "RUNNING",
  "ops_dir": "/home/ddd/src/Pharos/runtime/ops/20261013T030350Z",
  "stage_dir": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261013T030350Z",
  "t0_utc": "2026-10-13T03:03:50.871359+00:00",
  "hard_deadline_utc": "2026-10-13T03:33:50.871359+00:00",
  "duration_seconds": 1800,
  "t0_beijing": "2026-10-13T11:03:50.871359+08:00",
  "t_stop_beijing": "2026-10-13T11:33:50.871359+08:00",
  "task_commit": "2864f82122bc9f4853f68cc9066f08d510754a29",
  "task_path": "prompts/PHAROS_CB_STAGE08_BURST_20261013/TASK.md",
  "formal_task_only": true,
  "no_auto_next_stage": true,
  "user_authorized_new_stage": true,
  "branch": "root/pharos-cb-stage08-20261013T030350Z",
  "worktree": "/home/ddd/math-research/pharos-cb-stage08-20261013t030350z",
  "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z",
  "base_research_commit": "e32391baff1e77ddfc75891b77064a14ee15bbbc",
  "mathematical_baseline_commit": "3c3eb34d8eac190e2b4cf119a7a26d3b14f79fda",
  "shutdown_reserve_seconds": 40,
  "content_decision_minutes": 12,
  "mature_freeze_minutes": 22,
  "no_new_long_round_after_minutes": 27,
  "content_decision_utc": "2026-10-13T03:15:50.871359+00:00",
  "mature_freeze_utc": "2026-10-13T03:25:50.871359+00:00",
  "no_new_long_round_after_utc": "2026-10-13T03:30:50.871359+00:00",
  "shutdown_reserve_start_utc": "2026-10-13T03:33:10.871359+00:00",
  "t0_basis": "Registered before formal-task reading or model preparation. Monotonic anchor reconstructed from immediate OS UTC/monotonic pair, not a new T0.",
  "stage": "stage08",
  "T0": "2026-10-13T03:03:50.871359+00:00",
  "T_stop": "2026-10-13T03:33:50.871359+00:00",
  "main_thread": "01a1267c-131b-7d33-9e53-147512812cca",
  "goal_id": "3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf",
  "ops": "/home/ddd/src/Pharos/runtime/ops/20261013T030350Z",
  "max_seconds": 1800,
  "outer_automation": "PAUSED",
  "quota_weekly_remaining_percent_at_start": 80,
  "paid_credits_authorized": false,
  "monotonic_deadline": 1824.3312264879667,
  "main_tmux_launch_utc": "2026-10-13T03:08:09.354188+00:00"
}
SoleTASK hash6cdc2df44472531f6bc80416ab3dcb79a292c525ad6a347721e0d208bfb3235c. Originalmainresumed03:08:09Z. Never reset1800seconds. OldautomationPAUSED. Nonmodelwatchdog andquota_watch armed. Noauto nextstage.

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:13:44.899934+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:13:08.280851+00:00",
    "payload_commit": "a4fc31e286646cf3bfa0a0179d87317d9ef6e96d",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T031238Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 46
  },
  "receipt": {
    "at_utc": "2026-10-13T03:13:44.899246+00:00",
    "payload_commit": "d478fcf86894aefe36f293a91183bd15f09f00ce",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T031339Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}
