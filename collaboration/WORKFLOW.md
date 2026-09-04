# Dual-account research collaboration workflow

## Roles and devices

- **Device B / `yuezidd-eng`** is the B-first default for discovery, proof and counterexample search, literature audit, author-side verification, and first Archon/Lean formalization. Target roughly 70--80 percent of high-cost usage on B.
- **Device A / GitHub owner `ddd99-debug`** performs independent blind control, fixed-head nonauthor audit, independent formalization review, root adjudication, and final merge.
- Both devices have the current RH workflow: Rethlas -> independent verifier -> Archon Horizon -> Lean build/axiom audit -> Chinese report/PDF.
- Authors and final auditors must be separate even when they use the same RH software. Missing evidence is not a false claim, and a route-local result is not terminal or global.

## Chatbox root-coordinator continuity

`collaboration/CHATBOX_HANDOFF.md` is the stable entry point for a replacement root-coordinator chat. It records the current active Issue/PR/HEAD, device and RH policy, user preferences, exact next action, and pointers to the authoritative mathematical files.

A new chat must read that file first, then verify all volatile data live through the connected GitHub account. The handoff is operational memory, not mathematical authority; `control/PROJECT_CHARTER.md`, exact task Issues, audited artifacts, and root adjudications remain controlling in their respective scopes.

The root coordinator updates the handoff after every root-level merge or closure, active-task change, route-selection event, device/RH policy change, and before chat replacement.

## RH modes

Every RH task declares one mode:

```text
RH_MODE = RETHLAS_ONLY | FULL_RH | AUDIT_RH
```

- `RETHLAS_ONLY`: blind or early route discovery; do not start Horizon.
- `FULL_RH`: selected-route research, independent verifier, key-theorem formalization, Lean build/axiom check, and report generation.
- `AUDIT_RH`: read-only fixed-head adversarial review in an independent workspace.

Every discovery task also declares:

```text
HISTORY_VISIBILITY = V0_TERMINAL_ONLY | V1_RESULT_ONLY | V2_FULL_HISTORY
```

Strict blind discovery uses a separate sanitized blind repository or history-free export. Branch isolation inside this root repository is not source isolation. Historical results are revealed only after blind outputs are frozen and hash-bound.

## Manual GitHub loop

```text
root coordinator creates an exact Issue
-> assigned device reads the Issue and runs RH/Codex
-> author pushes one branch and opens one PR
-> author posts a completion record and does not merge
-> root coordinator fixes the exact PR HEAD and creates a nonauthor audit Issue
-> the other device audits in a fresh independent context/workspace
-> root coordinator returns PASS, REQUEST_CHANGES, or CHECKPOINT
-> only the independently audited exact HEAD may be merged
```

Ordinary collaboration uses GitHub Issues, branches, PRs, CI, and review, not repeated manual ZIP transfer. The user normally needs to send only `Read and execute GitHub Issue #N` to the designated local workflow, then report completion to the root chat.

Automation dispatchers, systemd timers, automatic repair/planner chains, and automatic merge remain disabled.

## Enforced branch policy

The PR validator receives the actual GitHub PR author, repository owner, base repository, and head repository from Actions. It derives the branch class from the actual head branch and requires the top-level PR metadata to match it. `BASE_COMMIT` is exactly the Git merge base of the declared base and head.

Only an owner-authored (`ddd99-debug`) `root/*` PR on Device A with `ACCOUNT=ddd99-debug` and `CANONICAL_CONTROL_WRITE=ALLOWED` may change `control/**`. A `rethlas/*` PR remains a privileged owner/Device-A class under the current validator. B-side RH author work therefore uses `author/*`; local RH availability does not grant root or canonical-control authority.

Binary/ZIP or large payloads are rejected on ordinary `author/*`, `audit/*`, `rethlas/*`, and `infra/*` paths. Immutable blind packets are limited to `blind-packets/` on `blind/*`; final immutable archives are limited to `archives/final/` on owner-authored Device-A `root/*`. Every permitted payload needs a matching `.sha256` companion plus `MANIFEST.md` or `REPRODUCE.md` in the same directory. New formal or computational certificates require exact checksums, source, raw output, environment information, and reproduction instructions.

## Evidence and formalization discipline

- A model completion record, author-side verifier, PDF, PR label, or passing CI policy check is not itself a theorem proof.
- Lean output must record the theorem signature, build result, and axiom dependency; `sorry`, `admit`, or a semantics-changing opaque theorem is forbidden for promotion.
- PDF is a reading artifact. The evidence order is source Markdown/TeX and exact Git commit, executable/formal source and logs, SHA-256 bindings, then PDF.
- `REQUEST_CHANGES` stays on the same PR and branch unless the input task itself is invalid.
- `CHECKPOINT` names exactly one first unproved implication and preserves all unresolved complementary scopes.
