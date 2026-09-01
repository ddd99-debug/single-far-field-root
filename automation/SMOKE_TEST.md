# Post-merge smoke test

Run this only after the autopilot implementation has merged and both devices
have installed it. Do not run it from the implementation PR.

1. On Device B, confirm the private configuration has a verified exact
   `codex_noninteractive_args` value and run:

   ```bash
   bash automation/run_once.sh --smoke-test-issue
   ```

2. Confirm GitHub created one `agent:B-author` / `autopilot:queued` issue whose
   metadata allowlist is only `automation/smoke-output/**`.
3. Run the Device B dispatcher once. It should claim the issue, create a draft
   infrastructure PR, run its named tests, await Actions, request Device A,
   mark the PR ready only when checks pass, and create one fixed-head audit
   issue.
4. Run the Device A dispatcher once. The audit must submit a formal review.
   An approval labels the PR `autopilot:merge-ready` and
   `human:merge-required`; it must not merge. A request for changes must create
   exactly one fixed-head Device B repair issue.
5. Inspect `git diff main...<smoke-branch>`: only
   `automation/smoke-output/**` may be present. Close the smoke PR manually
   after verifying the handoff. No mathematical, control, evidence, rounds, or
   inbox byte may change.

The local job ledger and GitHub comment markers make rerunning these steps
idempotent. If any identity, head, label, profile, or path check fails, stop at
the reported checkpoint rather than bypassing it.
