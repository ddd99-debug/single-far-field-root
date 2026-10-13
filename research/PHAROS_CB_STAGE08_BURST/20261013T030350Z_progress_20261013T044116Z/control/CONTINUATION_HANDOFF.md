# CURRENT EXECUTION RULE — supersedes the historical startup block below

Same Stage08 activation and T0. Human canceled the30minute deadline: T_stop=null. Continue substantive research until current subscription exhaustion/native hardlimit/user stop. No27minute submission cutoff or time-based shutdown remains. Historical startup JSON below is audit history only; current stage.json and USER_QUOTA_CONTINUATION_OVERRIDE.md govern. Outer automation PAUSED; max24 actors including ops/verifier, one inflight fact_submit.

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

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:18:29.126621+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:18:23.643735+00:00",
    "payload_commit": "6f2f596eaa0f93e652cf5968f27ffde38902cf8f",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T031806Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 81
  },
  "receipt": {
    "at_utc": "2026-10-13T03:18:29.126254+00:00",
    "payload_commit": "495bda960f4f9eeb35f44a5ad3a10bcfc2c5edfe",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T031823Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}


# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:30:28.152379+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:30:22.759295+00:00",
    "payload_commit": "737b1e1aaf3e4978b3938f00c85bcd67ec269cec",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T032954Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 141
  },
  "receipt": {
    "at_utc": "2026-10-13T03:30:28.151958+00:00",
    "payload_commit": "5bb1096c33859598160caae2a1cd9038bbf732bf",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T033022Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## Quota-only preservation and live role continuation

The original main directly resumed12 ended helper sessions after checking their old PIDs exited, as recorded in stage/control/continue_native_roles.py and ACTORS_CURRENT.json at03:39:59UTC. This remains the same Stage08 activation. Root ops added continuous_archive.py (nonmodel, PID55036 at03:38:17) to freeze changed existing mathematical objects every600seconds, publish authenticated payload and receipt commits, and exit on STOP_REQUESTED/STOPPED/WATCHDOG_DONE. It never calls a model, launches a role, changes a Goal/account, or invents mathematical acceptance. Its log and failure marker must be inspected on continuation. Original external automation remains PAUSED.

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:49:07.252563+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:49:01.926999+00:00",
    "payload_commit": "7642cef264228956a888f9912a0da15b56617741",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T034817Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 248
  },
  "receipt": {
    "at_utc": "2026-10-13T03:49:07.252152+00:00",
    "payload_commit": "bb4f2e7ee117d9da437200ef43eecaf79b65c6d1",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T034901Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## Reviewed stop-path adoption,03:49:52UTC

Nonmodel lifecycle watcher79261 and quota watcher79262 replaced only old controller PIDs41349/41350 after exact process/birth checks. No research process was signalled and no Goal/model was created or resumed. stage_control.py SHA25616ce6597b464c982d9fc560506974e31c305549c8a0fb21224c2538333488dab;13 isolated mocked stop tests passed. No wall-clock research deadline. On real quota/hard-limit/user stop, local proven project actors are stopped before potentially blocking API calls; native Goal pause/readback remains actual, failure stays UNKNOWN. Watch sees both quota and stop markers and has serialized120-second metadata recovery after a trigger only. Quota poll60seconds,5seconds when visible remaining<=5; threshold0. Continuous archive55036 delivered first automatic payload7642cef264228956a888f9912a0da15b56617741, receiptbb4f2e7ee117d9da437200ef43eecaf79b65c6d1. Original outer automationPAUSED; account switching manual.

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:51:39.421014+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:51:33.836547+00:00",
    "payload_commit": "d24871ba7534ae03fcc0ad7201c673d5977cf8eb",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T035122Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 36
  },
  "receipt": {
    "at_utc": "2026-10-13T03:51:39.420485+00:00",
    "payload_commit": "084a2d3db1bc61738e475abe3d5f78a46dee483d",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T035133Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T03:58:42.578764+00:00",
  "payload": {
    "at_utc": "2026-10-13T03:58:37.424658+00:00",
    "payload_commit": "8da9c388a6eed0a3094c8a94b41f9014acf78d1b",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T035822Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 59
  },
  "receipt": {
    "at_utc": "2026-10-13T03:58:42.578199+00:00",
    "payload_commit": "d2b196c3e9f2060a5c132b978c13caab7899d0de",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T035837Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T04:08:49.422076+00:00",
  "payload": {
    "at_utc": "2026-10-13T04:08:44.089676+00:00",
    "payload_commit": "595e4bad88bcc5c1afa5cc8a8f568ebc0a23e8f6",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T040822Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 95
  },
  "receipt": {
    "at_utc": "2026-10-13T04:08:49.420642+00:00",
    "payload_commit": "233c633613ccc527a185a781f352f5dfdd88585f",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T040844Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## User concurrency restoration,2026-10-13T04:10UTC
# Human concurrency restoration instruction, same Stage08
The latest direct user instruction is:
“为什么现在只剩7个模型进程？请核查已结束的子任务，围绕尚未解决的具体证明步骤补充分工，尽量恢复16个有效并发，能力允许时提高到24个，继续推进直到当前订阅额度耗尽。”

This strengthens ongoing scheduling, not a new phase. Original T0 unchanged; no wall-clock stop. User explicitly canceled the30minute deadline. Stop at current subscription exhaustion/native hardlimit/userstop, no paidfallback/reset.
Main remains sole mathematical dispatcher. First restore useful distinct author work toward16 effective actors, then scale toward24 if mathematically productive and infrastructure healthy. Count main, all authors, reviewers/verifier, waiting authors, root ops and its short audit helpers. Currently root reserves3 model actors during this audit and will report their release.

Operational issue to repair: terminal helper outputs must be inspected and followed with a concrete next proof task promptly, rather than leaving most capacity idle while main synthesizes. A completed bounded helper is not completion of the ongoing quota-authorized stage. Use exact source predicates/real process status before reusing the same sub_home; no duplicate live roles or restart of the main/Goal.
A small main-owned approved task backlog with source paths, explicit next formula, dependencies and automatic process-completion detection is allowed as part of this same-stage orchestration. It may dispatch only main-approved concrete tasks, respecting actual capacity and STOP_REQUESTED/quota; no generic repeat prompts or new phases. Alternatively reconcile/refill explicitly during each main tool cycle. Keep a reserve for the one actual native submission/verifier and root ops.
Do not fill slots with repeated old identities, generic reading, unverifiable theorem claims or operations unrelated to the CB proof. Pending max2/34 owns the sole review slot; existing accepted facts are inherited, not resubmitted.


## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T04:18:42.799577+00:00",
  "payload": {
    "at_utc": "2026-10-13T04:18:37.773354+00:00",
    "payload_commit": "eea79f2c461e0307af3cc8b46f1c8b5331917313",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T041824Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 43
  },
  "receipt": {
    "at_utc": "2026-10-13T04:18:42.799154+00:00",
    "payload_commit": "0e26ed62ca2bb84c2ae9756e3e0f85e5158b347b",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T041837Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}


# Operational Goal replacement incident and correction
Recorded 2026-10-13T04:22:23.591688+00:00.

While delivering concurrency steering, root misused the terminal slash command. The literal /goal resume was combined with a subsequent steering message and the native UI replacement confirmation executed. This was an operator error, not a user-authorized new stage.

Confirmed original objective:
在 Pharos 项目 cb-uniqueness-20261010t153933z 内持续研究 PROBLEM.md 固定的一般 CB 单位平面波唯一性目标，协调文献、探索助手与验证工人，直至目标获验证、操作者明确暂停或本轮明确期限到达；遵守 UNIQUENESS_ONLY 和任务包边界，不自动开启下一阶段。

Before: threadId=01a1267c-131b-7d33-9e53-147512812cca, createdAt=1791647053, tokensUsed=11455657, timeUsedSeconds=81065, tokenBudget=None.

Native thread/goal/set restored the exact original objective and active status; thread/goal/get verified it. No database was edited. The actual project main process and thread were never replaced or restarted. The original Stage08 T0=2026-10-13T03:03:50.871359Z and quota-based stop are unchanged; no stage budget reset is authorized by this incident.

LIMITATION: native Goal cumulative usage/createdAt had reset during replacement. The exposed native setter cannot restore those fields. After restoration: createdAt=1791865207, tokensUsed=5116, timeUsedSeconds=22. Therefore do not claim continuous native Goal accounting or report the reset counters as whole-stage usage. Original Goal UUID is not exposed by thread/goal/get; identity continuity beyond original thread is UNKNOWN pending an exact native observation. Preserve pre-error receipts and separate account-level quota evidence.

Receipts: REBALANCE_GOAL_RECHECK.json, REBALANCE_GOAL_UI_ERROR_CHECK.json, REBALANCE_GOAL_OBJECTIVE_REPAIR.json. This record is operational only and creates no mathematical fact.

Exact identity follow-up at 2026-10-13T04:22:49.023901+00:00: read-only native goal-store lookup for the original thread confirms goal UUID is now ddcd5d7a-b27f-4124-8db4-a3fe1c405f47, not original 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. Native goal/set schema has no UUID/usage restoration fields. UUID and historical native counters are NOT restored; database mutation is forbidden and was not used. Original thread, process, mathematical activation and quota stop remain continuous. Shutdown continues to address the original thread via native goal API and must verify the actual current Goal.

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T04:28:57.644515+00:00",
  "payload": {
    "at_utc": "2026-10-13T04:28:20.865932+00:00",
    "payload_commit": "4d1c9335be3f6b372b7c5ad7cf704ecf86af9ae1",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T042740Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 123
  },
  "receipt": {
    "at_utc": "2026-10-13T04:28:57.643499+00:00",
    "payload_commit": "d3fbb9c68d1f5531898569e568db7b58632e818e",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T042851Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}

## Latest exact payload and independently read-back receipt
{
  "at_utc": "2026-10-13T04:30:43.539725+00:00",
  "payload": {
    "at_utc": "2026-10-13T04:30:21.922742+00:00",
    "payload_commit": "9c1ff2b1a53f0a7519f603dd74466e4adc5aa2e3",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T042827Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 10
  },
  "receipt": {
    "at_utc": "2026-10-13T04:30:43.539250+00:00",
    "payload_commit": "b5800eacc393247a94cae128e3cbfc8630049c7f",
    "archive_relative_path": "research/PHAROS_CB_STAGE08_BURST/20261013T030350Z_progress_20261013T043038Z",
    "method": "Fresh authenticated GitHub Contents API per exact commit/path; original bytes, Git blob/path binding and SHA256 compared.",
    "all_paths_readback": true,
    "files_count": 4
  }
}
