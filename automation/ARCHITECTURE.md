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
job. The sole non-owner *source-task* exception is the post-merge smoke issue:
its complete v3 metadata is SHA-256-bound to freshly fetched `origin/main`. Its
branch is deterministically base-qualified as
`infra/autopilot-smoke-output-<first-12-base-hex>`, so a copied marker,
static-v2 branch, stale base, or widened path is not authority.

GitHub keeps an Issue creator immutable and separate from its assignee. Thus a
Device B `issue create --assignee ddd99-debug` call creates a B-authored,
A-assigned Issue. The dispatcher admits such a non-owner A-audit or A-root-gate
only when its full canonical dispatcher-generated handoff body, unique marker,
assignee, active state labels, and live upstream contract all verify. Audit
handoffs additionally bind the exact source Issue, immutable root contract,
PR number and HEAD, and chain ID; root-gates bind an owner-issued bounded
planner source and exactly three bounded proposals. Every ordinary externally
supplied non-owner task, and every lookalike B-authored audit/root-gate Issue,
fails closed.

Task bodies are parsed as a strict single-line metadata grammar. They are never
shell-evaluated. Validation names select fixed command arrays from private local
configuration; issue text cannot supply commands. Generated validation arrays
use the installer's absolute Python path and explicit unittest discovery with
`shell=False`; failure diagnostics are bounded and redacted. Author worktrees begin at the
declared base (or fixed audited head for repair), inspect both tracked and
untracked changes, and reject anything outside the issue allowlist. Core
research-control paths (`control/`, `rounds/`, `evidence/`, and `inbox/`) are
always forbidden. A mathematical B author/repair can use only its newly created
and exact `research/<task>/` subtree, preserved by its hash-bound contract.
Every audit and repair carries that same immutable root author contract, stable
chain ID, and repair cycle; after two requests for changes, the third becomes a
human checkpoint rather than a new task identity.
Audit worktrees are detached, made read-only, and rejected if the auditing
runner changes them. The dispatcher fetches/prunes and rebinds `origin` before
each base/head or full-delta decision, and checks the fetched pushed ref.

Codex receives the issue body only as delimited untrusted data over stdin. Each
structured command ends with exactly one explicit `-` sentinel (`codex exec
... -`) to force that transport on every supported CLI version; the runner
passes the prompt through `subprocess.run(input=prompt, text=True)`. Large task
bodies therefore remain out of argv, environment variables, and persistent
files. Profile arrays may not provide a positional prompt, `-`, or `--`, which
prevents duplicate or ambiguous prompt sources. The runner accepts one
schema-validated JSON result and persists fixed event summaries plus that
result; it deliberately does not save raw model output or hidden reasoning. It
uses the existing ChatGPT/Codex sign-in opaquely. GitHub mutations use the
separately existing `gh` authentication opaquely. No API key is requested,
created, read, printed, exported, or committed.

The one-command device bootstrap requires semantic Codex CLI version `0.144.0`
or later before it creates any profile or runs a dry run. It maps project
Ultra/highest local reasoning to Codex `xhigh`, the highest supported Codex
configuration effort, for GPT-5.6 Sol and Terra; Luna remains `high`. An old or
malformed version fails closed with the single remediation `codex --upgrade`.
After the version gate it detects the local CLI's advertised selection syntax,
creates only role-relevant private profiles, validates them once, and performs
a real schema-validated dry run before caching nonsecret capability metadata.
Unavailable models, effort/sandbox rejections, malformed structured output,
real sign-in failures, quota, and service errors remain hard checkpoints.
Empty queue polling never invokes Codex. A post-merge planner trigger additionally requires an exact-head
`ddd99-debug` latest controlling `APPROVED` review carrying the linked
canonical A-audit marker; a later same-head `CHANGES_REQUESTED` review wins and
labels alone are never authority. A mathematical root authorization is an
owner-authored issue comment whose SHA-256 payload binds the complete issued
author task, its metadata, base, branch, research root, allowlist, and
validations; a copied marker or edited task body is not authority.

Device B rejects canonical and Rethlas requests. The v1 Device A Rethlas hook
is a hard checkpoint: it never runs a Rethlas command, especially not in a
writable clone. No path invokes merge.
