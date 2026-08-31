# Dual-account research collaboration workflow

## Roles and devices

- **Device A / GitHub owner (`ddd99-debug`)** is the only Rethlas device, the root adjudicator, and the final merger. Device A decides any canonical promotion and resolves the final merge.
- **Device B** is the default worker for discovery, independent derivation, counterexample search, literature audit, hostile review, and non-local code. Device B must not treat a route-local result as a terminal or global result.
- Authors and final auditors must be different people or independently operating roles. The final auditor reconstructs dependencies rather than accepting the author’s summary.

## Quota routing

Use a B-first quota policy: assign ordinary discovery, audit, derivation, and automation work to Device B before consuming Device A capacity. Reserve Device A for Rethlas and root adjudication that only it can perform.

## Branches and isolation

Use one of these branch classes: `author/*`, `audit/*`, `blind/*`, `rethlas/*`, `root/*`, or `infra/*`.

Ordinary collaboration takes place through the same root repository. Strictly blind discovery must use a separate sanitized blind repository; branch isolation is not source isolation and must never be represented as such.

Only the root adjudicator may write `control/**`. All other workers must record non-canonical outputs in their allowed task paths and leave promotion to root adjudication.

## Transfers and review

Use issues, branches, pull requests, CI, and review for normal collaboration. ZIP files are reserved for strictly blind packages or final immutable archives; they are not a manual transport mechanism for ordinary rounds. Every pull request names a distinct auditor and states the evidence and scope limits needed for that audit.
