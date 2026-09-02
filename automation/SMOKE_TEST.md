# Post-merge smoke test

Run this only after the autopilot implementation has merged and both devices
have installed it. Do not run it from the implementation PR.

1. On Device B, run the one-command verified installer first. It verifies the
   GitHub identity and repository and provisions or rereads the complete
   canonical label vocabulary without enabling a timer. Then run:

   ```bash
   bash automation/run_once.sh --smoke-test-issue
   ```

   The wrapper resolves its own repository root and uses the package entrypoint,
   so this command may be launched from any directory without `PYTHONPATH`.

2. Confirm GitHub created one `agent:B-author` / `autopilot:queued` issue whose
   metadata allowlist is only `automation/smoke-output/**`, its base equals the
   freshly fetched `origin/main`, its v3 branch is
   `infra/autopilot-smoke-output-<first-12-base-hex>`, and its versioned marker
   contains the exact SHA-256 contract digest. A retained static-v2 worktree is
   not a valid target and must not be reused or cleaned.
3. Run the Device B dispatcher once. It should claim the issue, create a draft
   infrastructure PR, run its named tests, await Actions, request Device A,
   mark the PR ready only when checks pass, and create one fixed-head audit
   issue.
4. Run the Device A dispatcher once. The audit must submit a formal review.
   An approval must publish the immutable exact-head owner merge-gate artifact;
   `autopilot:merge-ready` and `human:merge-required` are advisory labels only.
   Verify the artifact with
   `python3 -m automation.verify_merge_gate --config <device-a-config> --pr <n>`.
   Neither dispatcher nor verifier may merge. A request for changes must create
   exactly one fixed-head Device B repair issue.
5. Inspect `git diff main...<smoke-branch>`: only
   `automation/smoke-output/**` may be present. Close the smoke PR manually
   after verifying the handoff. No mathematical, control, evidence, rounds, or
   inbox byte may change.

The local job ledger and canonical GitHub markers make rerunning these steps
idempotent after cold-start reconciliation; they do not form a transaction
across REST calls. If the smoke helper finds that one of its required source-issue
labels is absent, it stops at `LABEL_BOOTSTRAP_INCOMPLETE` rather than creating
or widening labels. If any identity, head, label, profile, or path check fails,
stop at the reported checkpoint rather than bypassing it.
