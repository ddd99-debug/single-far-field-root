# Autopilot architecture

The autopilot is a local, GitHub-mediated state machine. GitHub is the durable
handoff surface; neither device copies prompts, credentials, model transcripts,
or results into the other device.

```text
merged audited mathematical PR
  -> B planner issue -> A root-gate issue -> one B author issue
  -> draft/checked/ready PR -> A audit issue
  -> REQUEST_CHANGES -> one fixed-head B repair issue -> new A audit
  -> APPROVE -> immutable exact-head owner merge gate + advisory UI labels
  -> human verifier (never auto-merged)
```

`dispatcher.py` verifies the actual `gh api user` login, repository identity,
issue assignee, required labels, task metadata, base reachability, branch class,
and (where applicable) the exact PR head. Every process takes a per-role local
lock and records a JSON ledger keyed by repository, issue, task, role, and head.
Every action-label envelope is polled in queued, claimed, running, and terminal
states. Recovery admits only the five reachable active GitHub/ledger pairs:
`queued/queued`, `claimed/queued`, `claimed/claimed`, `running/claimed`, and
`running/running`; all other active pairs fail closed. External effects precede
the durable terminal ledger state, which precedes the terminal GitHub label.
The two possible crash boundaries at that tail are reconciled explicitly.
Schema-validated model output is durably checkpointed from inside the runner
before the model call returns, bound to the action, prompt digest, profile,
schema, and exact pre-model worktree HEAD. A cold restart reuses that decision
and never invokes the model again after this durable point.

Stable hidden markers make comments and spawned handoffs idempotent across
crashes, but marker presence alone is never success. The dispatcher enumerates
all open and closed repository Issues through the paginated REST collection,
rejects duplicate markers, rereads the unique object, and verifies its complete
canonical title, body, immutable creator, sole assignee, labels, open state,
and legal lifecycle state. Repair and planner-chain counters use individual
crash-safe local ledger writes around canonical GitHub object readback. A
two-phase reservation journal retains the full bounded marker through counter
commit and post-commit authority readback. There is no transaction spanning
separate GitHub REST calls and local ledger writes; ambiguous outcomes remain
recoverable and are reconciled by a fresh dispatcher before a slot can be
finalized or reused. The sole non-owner *source-task* exception is the post-merge smoke issue:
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
planner source or the exact Device-B post-merge trigger and exactly three
distinct bounded proposals at that trigger's merge SHA. Every ordinary externally
supplied non-owner task, and every lookalike B-authored audit/root-gate Issue,
fails closed.

## Authority transition matrix

`ARCHITECTURE_TRANSITION_COUNT = 18`. “Creator” below is derived from the
authenticated `GitHubCLI` instance that executes a create call. It is never
derived from `--assignee`. A dash means that the row mutates an existing object
and therefore has no new immutable creator.

| ID | Production transition and call site | Authenticated client | New object / immutable creator | Assignee, reviewer, or target | Required authority bindings and terminal rule |
| --- | --- | --- | --- | --- | --- |
| T01 | label bootstrap, `provision_all_labels` | A or B | Label / GitHub exposes no author used by this protocol | repository | Exact required label names must exist after readback; labels never grant creator authority. |
| T02 | exact smoke source, `smoke_test.main -> create_issue` | B (`yuezidd-eng`) | Issue / B | B only | Exact v3 marker and digest, freshly fetched `origin/main`, deterministic branch, exact allowlist, B-author + queued + canonical-forbidden. |
| T03 | claim, `_claim -> edit_issue_labels` | action device | — | source Issue | One exact action label, one active state, canonical-forbidden, sole authenticated assignee, and ledger `queued -> claimed -> running`. |
| T04 | claim/status/checkpoint, `_comment_once -> comment_issue` | action device | Comment / action device | source Issue | Status comments are idempotency data only. The sole authority-bearing comment is T16 and requires owner authorship. |
| T05 | author or bounded repair commit and push, `_author` | B | Git commit and remote branch / B git identity is not GitHub Issue authority | exact `author/*` or `infra/*` branch | Exact base (or audited repair HEAD), durable model binding, descendant-only safe delta, allowlist, validations, pushed-ref readback, and post-commit cold restart. Before replacing a PR HEAD, B publishes a canonical COMMENT revocation bound to the old gate and replacement commit, then proves the old gate invalid. |
| T06 | PR publication, `_author -> create_pull` | B | Pull request / B | base `main` | Same repository, exact target branch and pushed HEAD, B expected author, initially draft; never merge. |
| T07 | owner review request, `_author -> request_review` | B | — | reviewer A | Bounded REST POST and readback for `ddd99-debug`; assignee/reviewer is not PR creator. |
| T08 | checks and ready transition, `_author -> ready_pull` | B | — | exact PR | Required named checks run on the exact pushed HEAD before and after ready; HEAD, branch, repository and author are reread. |
| T09 | first audit handoff, `_create_audit_issue -> create_issue` | B | Issue / B | A only | Canonical title/body/marker, source Issue number and immutable author, source-contract digest, PR number and exact HEAD, branch, chain and cycle 0. |
| T10 | formal audit, `_audit -> review_pull` | A (`ddd99-debug`) | Pull-request review / A | exact PR `commit_id` | Live audit Issue and source contract are reread after the model; PR/checks are reread before and after the REST review; the detached worktree remains exactly at `PR_HEAD` before/after the model and before every publication. |
| T11 | approved human stop, `_audit -> review_pull/label_pull` | A | Commit-bound COMMENT review / A | exact PR and audit Issue | Publishes one canonical merge-gate payload binding repository, PR, exact HEAD, controlling owner review ID/commit/body digest, required check names/results and gate version. Merge-ready labels are advisory only. Device A publishes a gate-specific denial before converging a blocked audit. Every mutation is bracketed by full authority rereads; no production merge call exists. |
| T12 | repair handoff, `_create_repair_issue -> create_issue` | A | Issue / A | B only | Exact source audit Issue, latest A `REQUEST_CHANGES` review ID/body digest/`commit_id`, canonical findings digest and encoded payload, full repair-body reconstruction, audit/root contract, source Issue, PR number/HEAD/branch, and reconciled cycle 1 or 2; no third repair. |
| T13 | repaired-head re-audit, `_author -> _create_audit_issue` | B | Issue / B | A only | Same root/source contract and chain; new exact PR HEAD and incremented bounded cycle; canonical title/body/labels. |
| T14 | post-merge planner trigger, `_post_merge_planner_trigger -> create_issue` | B | Issue / B | B only | Canonical v2 title/body/marker binds merged PR number, exact PR HEAD, merge SHA, mathematical root task, latest controlling A approval, global chain ID/depth and a durable repository merge cursor. The immutable merge must remain reachable from fetched `main`. |
| T15 | planner handoff, `_planner -> create_issue` | B | Issue / B | A only | Live T14 or owner planner source is reread after the model; exactly three distinct B proposals retain the same base, B author, safe branch, no PR binding, canonical-forbidden and Rethlas false; the read-only planner remains exactly at `BASE_COMMIT` through publication. |
| T16 | mathematical root authorization, `_root_gate -> comment_issue` | A | Comment / A | root-gate Issue | SHA-256 payload binds the complete selected author Issue body, task metadata, base, branch, research root, paths and validations. Only one exact A-authored matching comment grants mathematical authority, and the root-gate worktree stays at `BASE_COMMIT`. |
| T17 | authorized author task, `_root_gate -> create_issue` | A | Issue / A | B only | Selected text must be one exact T15 proposal; task marker binds root-gate Issue and task. Mathematical tasks also carry the T16 reference and payload. |
| T18 | terminal/block/Rethlas boundary, action handlers and `_block` | action device | Optional status comment / action device | current Issue and local ledger | Only declared state-machine transitions are stored; malformed ledger fields fail closed. Rethlas always checkpoints, timers stay disabled, and no automatic merge occurs. |

The independent actor test service exposes separate A and B clients and does
not accept an author argument. It assigns every created Issue, PR, review and
comment creator from the client that performed the call, then checks all
recorded immutable creators. This prevents a test fixture from making the same
assignee/creator assumption as the implementation.

## Audited production call sites

- `create_issue`: exact smoke (B→B), audit and re-audit (B→A), repair
  (A→B), post-merge planner (B→B), root gate (B→A), and authorized author
  task (A→B). The dispatcher contains six call sites; the smoke helper
  contains one. Their real creator is the authenticated client in this list.
- `create_pull`, `request_review`, and `ready_pull`: only `_author` on Device
  B. PR author B, requested reviewer A, exact branch/HEAD/base and check set are
  independently verified.
- `review_pull`: Device A publishes formal audit decisions and gate grants;
  Device B may publish only the denial-only push revocation bound to an
  already-valid gate and exact replacement commit. Every review payload
  includes `commit_id`. `label_pull` is only Device A's advisory gate-label
  mutation. PR head, latest controlling owner decision, named checks, gate
  artifacts and labels are reread around gate mutations. Device A also uses a
  denial-only revocation before converting an approved audit to blocked. A
  revocation can revoke authority but never grant it.
- `edit_issue_labels`: the two claim moves plus block, author, audit, planner,
  root-gate and malformed-task terminal moves. Labels are required to be the
  exact action/canonical/state envelope before execution, while the local
  ledger independently enforces legal state transitions and replay bounds.
- `_canonical_contract`: called only by first audit serialization, generated
  audit verification, repair-source audit verification, and merged-root
  verification. It first classifies the live source as owner-authored or the
  one exact B-created smoke source.
- `_decode_contract`: called only by root-contract reads and immediate
  serialization readback. It checks bytes, SHA-256, metadata/body equality,
  source Issue number, live immutable source author and live source body.
- `_verify_author_provenance`: called only from the common production identity
  gate. B-author accepts owner or exact smoke; B-repair remains owner-only;
  B-planner accepts owner or exact canonical T14; A-audit/root-gate accept
  owner or their exact B-created handoff; A-Rethlas remains owner-only and then
  stops.
- `_create_audit_issue`, `_create_repair_issue`,
  `_post_merge_planner_trigger`, `_planner`, `_root_gate`, and `_audit` are
  reachable only from the action paths shown above. Long-running model paths
  reread and reverify their live Issue before their authority-bearing external
  effect.

An AST inventory test fixes these call-site sets and counts. A newly added
production create or authority-helper call therefore fails the suite until it
is added to this matrix and receives its own actor and provenance analysis.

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
Automatic post-merge descendants carry a separate SHA-256 chain identity and
monotone depth across PR numbers. Depths one through three may publish; depth
four produces one owner checkpoint. Unrelated owner roots derive independent
chain identities. Open Issue queues, marker Issues, PR labels, checks, and
merged PR history use bounded paginated REST enumeration. The merged-PR scan
advances one durable repository cursor only after each source is explicitly
handled, so terminal history cannot hide active Issue 101 or an older eligible
merge.
Audit worktrees are detached, made read-only, and rejected if the auditing
runner changes them or switches their clean HEAD. The same exact-HEAD rule
applies to planner and root-gate worktrees before and after the model and before
each authority-bearing effect. The dispatcher fetches/prunes and rebinds
`origin` before each base/head or full-delta decision, requires every recovered
author head to descend from its authorized start, and checks the fetched pushed
ref.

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
labels alone are never authority. The owner can verify the immutable gate with
`python3 -m automation.verify_merge_gate --config <device-a-config> --pr <n>`;
the verifier performs no merge. A mathematical root authorization is an
owner-authored issue comment whose SHA-256 payload binds the complete issued
author task, its metadata, base, branch, research root, allowlist, and
validations; a copied marker or edited task body is not authority.

Device B rejects canonical and Rethlas requests. The v1 Device A Rethlas hook
is a hard checkpoint: it never runs a Rethlas command, especially not in a
writable clone. No path invokes merge.
