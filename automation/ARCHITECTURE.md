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
untracked changes, and reject anything outside the issue allowlist. Core
research-control paths (`control/`, `rounds/`, `evidence/`, and `inbox/`) are
always forbidden. A mathematical B author/repair can use only its newly created
and exact `research/<task>/` subtree, preserved by its hash-bound contract.
Audit worktrees are detached, made read-only, and rejected if the auditing
runner changes them. The dispatcher fetches/prunes and rebinds `origin` before
each base/head or full-delta decision, and checks the fetched pushed ref.

Codex receives the issue body only as delimited untrusted data over stdin. The
runner accepts one schema-validated JSON result and persists fixed event
summaries plus that result; it deliberately does not save raw model output or
hidden reasoning. It uses the existing ChatGPT/Codex sign-in opaquely. GitHub
mutations use the separately existing `gh` authentication opaquely. No API key
is requested, created, read, printed, exported, or committed.

Device B rejects canonical and Rethlas requests. The v1 Device A Rethlas hook
is a hard checkpoint: it never runs a Rethlas command, especially not in a
writable clone. No path invokes merge.
