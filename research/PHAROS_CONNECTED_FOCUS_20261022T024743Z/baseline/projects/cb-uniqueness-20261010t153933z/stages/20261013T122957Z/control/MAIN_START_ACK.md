# Actual Stage10 receipt

{
  "at_utc": "2026-10-13T12:48:07.122145+00:00",
  "stage": "20261013T122957Z",
  "thread": "01a1267c-131b-7d33-9e53-147512812cca",
  "goal": "ddcd5d7a-b27f-4124-8db4-a3fe1c405f47",
  "goal_active_readback": true,
  "goal_mutated": false,
  "T0": "2026-10-13T12:29:57.8941994+00:00",
  "T_stop": "2026-10-13T15:29:57.8941994+00:00",
  "new_helper_homes": [
    "sub38"
  ],
  "project_model_actors": [
    {
      "pid": 1597,
      "cwd": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z",
      "argv": "/home/ddd/src/Pharos/runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex resume --enable remote_compaction_v2 --dangerously-bypass-approvals-and-sandbox -c model_reasoning_effort=\"ultra\" --model gpt-6-astra 01a1267c-131b-7d33-9e53-147512812cca Stage10 NEW user-authorized second-obstruction task only. First read LIVE_STAGE.json and stages/20261013T122957Z/control/STAGE10_"
    },
    {
      "pid": 5922,
      "cwd": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub38",
      "argv": "/home/ddd/.npm-global/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex exec --model gpt-6-astra --config model_reasoning_effort=\"max\" -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub38 --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox - "
    },
    {
      "pid": 5923,
      "cwd": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max2",
      "argv": "/home/ddd/.npm-global/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex exec --model gpt-6-astra --config model_reasoning_effort=\"max\" -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/max2 --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox You are worker 'max2' on project 'cb-uniqueness-20261010t153933z'. This is a continuation round: resume "
    }
  ],
  "root_ops_reserved": 1,
  "max_actors": 4,
  "author": "max2/39",
  "author_prestart_hash_verified": true,
  "fact_submit_authorized": 0,
  "baseline_facts": 31,
  "old_stage_archive": "COMPLETE payload1c630ab64058577009abaea4940905e09069036b receiptf70f964c495c9c8d98da825f89053c916db34371",
  "required_read_complete": [
    "LIVE_STAGE",
    "STAGE10_MAIN_INSTRUCTIONS",
    "TASK",
    "MATHEMATICAL_NOTE",
    "SOURCES",
    "USER_START_AUTHORIZATION",
    "check_seventh_wall.py (inspected not run)",
    "accepted5c full statement and proof2,6,7,8",
    "Stage09 DEPENDENCIES and REVIEW",
    "max2 final natural081106",
    "Stage09 accepted checkpoint081003"
  ],
  "read_limit": "Global historical ROUTES/guidance long-output truncated; current stage formal rules govern; no blanket history read claimed."
}
