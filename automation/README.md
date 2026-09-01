# SFF dual-device local-Codex autopilot

This is a GitHub-driven local dispatcher for Device B author/planner/repair and
Device A audit/root-gate/Rethlas-hook work. It is infrastructure only: it
cannot authorize canonical state or merge a PR.

## One-time installation

On Device B, from a clean clone, run:

```bash
bash automation/install_device_b.sh --repo "$(pwd)"
```

On Device A, run the corresponding one command:

```bash
bash automation/install_device_a.sh --repo "$(pwd)"
```

The installer checks `git`, `gh`, and `codex`, verifies the actual GitHub login
without printing any credential, creates mode-0700/0600 private state/config
directories, and copies a no-secret configuration template. It never needs
`sudo`. If Codex sign-in is absent, complete its normal interactive sign-in.

The installer runs `codex --help` and `codex exec --help` as harmless probes.
Set each documented `profile_args.<role>` and `profile_probes.<role>` array only
to the exact noninteractive, profile-selecting syntax supported by that device;
the dispatcher fails closed until every profile is independently configured and
probed, and never guesses a model or weaker fallback. Each command must read
the prompt from stdin and emit exactly one result JSON object matching the
requested schema.

## Daily operation

Run one deterministic bounded poll:

```bash
bash automation/run_once.sh
```

The user service timer is optional. Enable or stop it with:

```bash
systemctl --user enable --now sff-autopilot@B.timer
systemctl --user disable --now sff-autopilot@B.timer
```

The installers first test whether `systemctl --user` works. If it does not, they
leave the `run_once.sh` command available and print it as the single fallback;
they do not install cron. See local state with `bash automation/status.sh`.
To pause immediately, disable the timer and do not invoke `run_once.sh`.

`bash automation/uninstall.sh` stops the timer and removes only the private
autopilot config/state directories after confirmation; it never removes a
research clone or GitHub data.

## Task and PR rules

A runnable issue needs the strict metadata defined in
[`schemas/task.schema.json`](schemas/task.schema.json), an exact base SHA,
correct assignee/labels/device/account, an allowlist, and configured validation
names. The dispatcher creates or verifies the required labels on each cycle.
It checks all local and GitHub identities before a mutation.

Author work opens a draft PR, runs configured local tests, waits for required
GitHub Actions checks, requests `ddd99-debug` review, then marks the PR ready
and creates a fixed-head A-audit issue. An approved audit applies
`autopilot:merge-ready` and `human:merge-required`; it never merges. A rejected
audit creates one exact-head B-repair issue. Three automatic mathematical chain
steps or two repair cycles force a human/root checkpoint.

## Smoke test after merge

Do not run this from the implementation PR. After merge, a maintainer may use:

```bash
bash automation/run_once.sh --smoke-test-issue
```

The helper creates a queued Device B infrastructure issue limited to
`automation/smoke-output/**`. Its normal B-to-A flow must stop at
`human:merge-required`. It must not be merged and it must not touch research,
control, evidence, rounds, or inbox paths.

## Verification

```bash
python3 -m py_compile automation/*.py
python3 -m unittest -v tests/test_autopilot_*.py
python3 -m py_compile scripts/validate_pr_policy.py
python3 -m unittest -v tests/test_validate_pr_policy.py
```
