# R000 — Fresh Nonauthor Takeover Audit Task

```text
TASK_ID = R000_TAKEOVER_HOSTILE_AUDIT
PROJECT = 3D Smooth Sound-Soft Obstacle Single-Far-Field Uniqueness
ROLE = FRESH NONAUTHOR MATHEMATICAL REFEREE + BYTE/SCOPE/DEPENDENCY AUDITOR
ADVANCE_MATHEMATICS = FORBIDDEN
GENERATE_NEXT_ROUND_PROMPT = FORBIDDEN
EXTERNAL_WEB = FORBIDDEN
```

## 1. Authority order

Use the following authority order, with no substitutions:

1. `control/PROJECT_CHARTER.md` is the terminal-target authority.
2. Actual evidence bytes and their SHA-256 manifests are evidence authority.
3. `inbox/R000_takeover_candidate/*` files are an **untrusted candidate state** to audit.
4. Embedded author summaries, internal self-audits, status labels, and chat claims are not independent proof authority.

The candidate `PROJECT_CHARTER.md` must be compared with the authoritative
`control/PROJECT_CHARTER.md`; the latter wins on every conflict.

## 2. Mandatory audit

Do not improve or continue the mathematics before completing an independent reconstruction.
Audit, in this order:

1. packet integrity and all supplied hashes;
2. exact terminal target, quantifiers, regularity, connectedness, incidence, and data;
3. whether `ROUND027` is the latest supplied canonical round for this project;
4. every row of the candidate `CLAIM_LEDGER.csv`;
5. every dependency edge used by a promoted/proved claim;
6. exact theorem hypotheses and scope preservation;
7. local-to-global, conditional-to-unconditional, numerical-to-exact, and heuristic-to-theorem upgrades;
8. consistency among candidate `CANONICAL_STATE.md`, `workflow.json`, `CLAIM_LEDGER.csv`, and `DEPENDENCY_GRAPH.mmd`;
9. missing evidence, especially the explicitly absent `PAIR019_FINAL_MASTER.md` and the consequences of that absence;
10. whether the proposed first open arrow is exactly the first currently unsupported implication.

For each of the 73 claim rows return one status from:

```text
PROMOTABLE_AS_STATED
PROMOTABLE_AFTER_SCOPE_NARROWING
HISTORICAL_ONLY
CHECKPOINT_ONLY
UNSUPPORTED_BY_SUPPLIED_BYTES
REVOKED_OR_FALSE
INPUT_MISSING
DUPLICATE_OR_SCHEMA_ONLY
```

For every non-promotable row identify the first failed hypothesis, dependency,
or evidentiary requirement. Do not replace a row-by-row audit with a narrative summary.

## 3. Mandatory hostile reconstruction of the load-bearing chain

Independently reconstruct the minimum chain from equal far fields to the current
atomic-membership gate. At minimum audit:

- exterior-field equality from Rellich;
- strict-nested reduction and every topology/regularity hypothesis;
- the ROUND013 minimal-multiplicity statement and its exact scope;
- ROUND025 and ROUND026 feature/range/Gramian claims;
- ROUND027 cross-wall Poisson descent, Schur operator typing and Fredholm index,
  kernel-trace isomorphism, physical coefficient-one residual identity,
  PRE-N2 atomic Gramian, explicit separator scopes, spherical margin, and
  physical-density coset firewall;
- whether any result is circular because collision-N2 was assumed before the
  coefficient-one membership gate.

A claim embedded in a master is not automatically certified. Recompute the
argument far enough to locate a precise first false or unsupported line.

## 4. Required output

Return exactly one file:

```text
R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md
```

It must contain:

1. `PACKET_INTEGRITY` and hash results;
2. `AUTHORITATIVE_TERMINAL_TARGET`;
3. `CANONICAL_ROUND_DECISION`;
4. a 73-row `CLAIM_LEDGER_AUDIT` table;
5. `DEPENDENCY_EDGE_AUDIT`;
6. `MISSING_EVIDENCE_CONSEQUENCES`;
7. `STRONGEST_LEGAL_CANONICAL_STATE`;
8. `REVOKED_FAILED_SUPERSEDED_HEURISTIC` kept separate;
9. `FIRST_EXACT_UNPROVED_ARROW` as one exact implication/equation;
10. `ACTIVE_ROUTE`, `FROZEN_FAILED_ROUTES`, and `NEXT_ALLOWED_ACTION`;
11. exact edits required in each candidate state file;
12. a final verdict exactly one of:

```text
PASS_FOR_SCOPED_PROMOTION
REPAIRABLE_WITH_EXACT_GAP
REJECT
INPUT_INVALID
```

`PASS_FOR_SCOPED_PROMOTION` is allowed only if the complete promoted dependency
chain is supported by the supplied bytes. Missing artifacts must never be
silently reconstructed or treated as present.
