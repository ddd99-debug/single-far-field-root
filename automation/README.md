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
and repository without printing any credential, creates or verifies all sixteen
canonical autopilot labels, creates mode-0700/0600 private state/config
directories, detects the installed Codex capability syntax, and generates the
role-relevant private configuration in that one command. It never needs `sudo`.
It validates each generated profile once and records only a nonsecret
version/help/invocation fingerprint. Device A configures only its Sol audit/root
profile; Device B configures separate GPT-5.6 Sol/xhigh mathematical-author and
mathematical-planner profiles (the planner is read-only), GPT-5.6 Terra/xhigh
infrastructure, and GPT-5.6 Luna/high mechanical profiles. `xhigh` is the
highest supported Codex configuration effort and maps this project's
Ultra/highest local reasoning requirement; it is not an API downgrade. Each
profile performs one bounded real dry run in a disposable git worktree and must
return fixed schema-validated JSON before it is fingerprint-cached. The staging
command above does **not** enable the timer. It performs authenticated label
initialization before its profile dry runs, then rereads the repository labels
and fails closed if any required name is absent.

The bootstrap requires Codex CLI `0.144.0` or later before any profile dry run,
then selects GPT-5.6 Sol/xhigh, Terra/xhigh, and Luna/high only when the
installed CLI explicitly advertises the needed structured-output syntax. An old
or malformed CLI fails closed with this one exact remediation command:
`codex --upgrade`. It never requests an API key, uses `sudo`, or silently falls
back to an older model. A supported version still fails closed for unavailable
models, rejected efforts or sandboxes, invalid structured output, real sign-in
failures, quota, and service errors. A fingerprint cache prevents repeated
model/profile probes during empty polling; it is revalidated only when the
local CLI/help/configuration changes.

Every structured invocation, including the disposable profile dry run, ends in
one explicit `-` sentinel: `codex exec ... -`. The runner supplies the prompt
only through standard input (`subprocess.run(input=prompt, text=True)`), so
large issue bodies and multiline text never enter argv, an environment variable,
or a persistent file. A profile array containing a positional prompt, `-`, or
`--` is rejected before execution to prevent duplicate or ambiguous prompt
sources.

The installer and one-shot shell wrappers resolve the repository from their
own paths, change into that repository, and invoke package modules with
`python -m automation.<module>`. They therefore work from an unrelated caller
directory without setting `PYTHONPATH` or relying on shell startup files.

## Daily operation

Run one deterministic bounded poll:

```bash
bash automation/run_once.sh
```

The user service timer is optional. Only after a successful staged install, use
the explicit enabling form (it reruns the dry-run and dispatcher probe before
activation):

```bash
./automation/install_device_b.sh --repo "$(pwd)" --enable
systemctl --user disable --now sff-autopilot@B.timer
```

The installers first test whether `systemctl --user` works. If it does not, they
leave the `run_once.sh` command available and print it as the single fallback;
they fail closed for unattended operation and do not install cron. Generated
systemd units persist absolute repository, script, Python, `gh`, and Codex
paths under a minimal PATH. See local state with `bash automation/status.sh`.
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
Generated validation profiles are fixed argv arrays rooted at the staged
installer's resolved absolute Python executable. They run with `shell=False`;
unittest uses its `discover -s tests -p test_autopilot_*.py` arguments rather
than shell glob expansion. A failed validation produces only a bounded,
credential- and email-redacted diagnostic.

Author work opens a draft PR, runs configured local tests, waits for the exact
task-class GitHub checks before and after readiness (math: policy only;
infrastructure: policy plus `test`), requests `ddd99-debug` review, then marks the PR ready
and creates a fixed-head A-audit issue. An approved audit publishes an immutable
owner merge-gate artifact bound to the repository, PR, exact HEAD, controlling
review and named-check results. `autopilot:merge-ready` and
`human:merge-required` are advisory UI hints, not authority. Verify a gate with
`python3 -m automation.verify_merge_gate --config <device-a-config> --pr <n>`;
the verifier never merges. Before B replaces an existing PR HEAD, it publishes
a denial-only immutable revocation bound to the old gate and replacement HEAD,
then proves the old gate no longer verifies. A rejected audit creates one exact-head B-repair
issue. One global automatic-chain identity follows descendants across PR
numbers; depths one through three are bounded and depth four forces a
human/root checkpoint. Two repair cycles likewise force a checkpoint.

GitHub Issue queues, marker readback, PR labels, named checks and merged PR
history use bounded paginated REST collection. The repository-level merged-PR
cursor prevents a long offline interval from truncating older eligible work.
Child creation and local counters are not one cross-service transaction:
typed ambiguous outcomes retain a two-phase marker reservation for cold-start
reconciliation before any counter is finalized.

## Smoke test after merge

Do not run this from the implementation PR. After merge, a maintainer may use:

```bash
bash automation/run_once.sh --smoke-test-issue
```

The helper creates a queued Device B infrastructure issue limited to
`automation/smoke-output/**`. It first requires the staged installer's exact
canonical source-issue labels; a missing label stops at
`LABEL_BOOTSTRAP_INCOMPLETE` and it never creates labels itself. It uses a
versioned SHA-256-bound complete metadata contract at the freshly fetched
`origin/main` head. The v3 target branch is
`infra/autopilot-smoke-output-<first-12-base-hex>`, derived only after the
entire base SHA validates; a copied marker prefix, static v2 branch, or any
changed path/branch/base is rejected. Its normal B-to-A flow must stop at
the exact-head merge-gate verifier with advisory `human:merge-required`. It
must not be merged and it must not touch research,
control, evidence, rounds, or inbox paths.

## Verification

```bash
python3 -m py_compile automation/*.py scripts/validate_pr_policy.py
python3 -m unittest -v tests/test_autopilot_*.py
python3 -m unittest -v tests/test_validate_pr_policy.py
git diff --check
```
