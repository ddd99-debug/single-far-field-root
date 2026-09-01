# Autopilot architecture

The autopilot is a local, GitHub-mediated state machine. GitHub is the durable
handoff surface; neither device copies prompts, credentials, model transcripts,
or results into the other device.

```text
merged audited mathematical PR
  -> B planner issue -> A root-gate issue -> one B author issue
  -> draft/checked/ready PR -> A audit issue
  -> REQUEST_CHANGES -> one fixed-head B repair issue -> new A audit
  -> APPROVE -> human:merge-required (never auto-merged)
```

`dispatcher.py` verifies the actual `gh api user` login, repository identity,
issue assignee, required labels, task metadata, base reachability, branch class,
and (where applicable) the exact PR head. Every process takes a per-role local
lock and records a JSON ledger keyed by repository, issue, task, role, and head.
Stable hidden comment markers make comments and spawned audit/repair issues
idempotent across crashes. A stale GitHub label cannot rerun a ledger-terminal
job.

Task bodies are parsed as a strict single-line metadata grammar. They are never
shell-evaluated. Validation names select fixed command arrays from private local
configuration; issue text cannot supply commands. Author worktrees begin at the
declared base (or fixed audited head for repair), inspect both tracked and
untracked changes, and reject anything outside the issue allowlist or in a
protected research/control path. Audit worktrees are detached and rejected if
the auditing runner changes them.

Codex receives the issue body only as delimited untrusted data over stdin. The
runner accepts one schema-validated JSON result and persists fixed event
summaries plus that result; it deliberately does not save raw model output or
hidden reasoning. It uses the existing ChatGPT/Codex sign-in opaquely. GitHub
mutations use the separately existing `gh` authentication opaquely. No API key
is requested, created, read, printed, exported, or committed.

Device B rejects canonical and Rethlas requests. Device A's Rethlas hook needs
all of: actual owner login, Device A assignment/label/metadata, a `rethlas/*`
task, `RETHLAS_REQUIRED = TRUE`, `rethlas_enabled = true`, and a local explicit
command. It otherwise reports a checkpoint. No path invokes merge.
