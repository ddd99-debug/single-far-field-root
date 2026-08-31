# Dual-account research collaboration workflow

## Roles and devices

- **Device A / GitHub owner (`ddd99-debug`)** is the only Rethlas device, root adjudicator, and final merger.
- **Device B** is the B-first default for discovery, independent derivation, counterexample search, literature audit, hostile review, and non-local code.
- Authors and final auditors must be separate; missing evidence is not a false claim, and a route-local result is not terminal or global.

## Enforced branch policy

The PR validator receives the actual GitHub PR author, repository owner, base repository, and head repository from Actions. It derives the branch class from the actual head branch and requires the top-level PR metadata to match it. `BASE_COMMIT` is exactly the Git merge base of the declared base and head.

Only an owner-authored (`ddd99-debug`) `root/*` PR on Device A with `ACCOUNT=ddd99-debug` and `CANONICAL_CONTROL_WRITE=ALLOWED` may change `control/**`. A `rethlas/*` PR is valid only for that owner on Device A with `RETHLAS_REQUIRED=TRUE`; no Device B branch name grants either privilege.

Ordinary collaboration uses GitHub issues, branches, PRs, CI, and review—not manual ZIP transfer. Binary/ZIP or large payloads are rejected on `author/*`, `audit/*`, `rethlas/*`, and `infra/*`. Immutable blind packets are limited to `blind-packets/` on `blind/*`; final immutable archives are limited to `archives/final/` on owner-authored Device A `root/*`. Every permitted payload needs a matching `.sha256` companion whose syntactically valid SHA-256 entry recomputes to the head bytes and names that exact relative path or filename, plus `MANIFEST.md` or `REPRODUCE.md` in the same directory. New Rethlas certificates follow the same exact checksum-binding rule through `CHECKSUMS.sha256`.

Strict blind discovery uses a separate sanitized blind repository: branch isolation is not source isolation. ZIP is only for the explicitly permitted immutable cases above, never ordinary round-to-round transfer.
