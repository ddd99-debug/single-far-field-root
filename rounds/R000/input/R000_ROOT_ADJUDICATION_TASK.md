# R000 Account-A Root Adjudication Task

```text
TASK_ID = R000_ROOT_ADJUDICATION
PROJECT = 3D_SMOOTH_SOUND_SOFT_SINGLE_FAR_FIELD
ROLE = HISTORY_AWARE_ROOT_CUSTODIAN
     + NONAUTHOR_AUDIT_ADJUDICATOR
     + CLAIM_LEDGER_AND_DEPENDENCY_REFEREE

NEW_MATHEMATICS = FORBIDDEN
EXTERNAL_WEB = FORBIDDEN
CANONICAL_CONTROL_WRITE = FORBIDDEN
RAW_EVIDENCE_RECONSTRUCTION = FORBIDDEN
```

## 1. Exact mission

Adjudicate the conflict between:

1. the history-root takeover proposal contained in
   `inbox/R000_TAKEOVER_RAW.md` and its extracted candidate files;
2. the fresh account-B hostile audit in
   `rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md`;
3. the actually supplied evidence bytes.

Do not advance the conjecture. Do not create a new proof. Do not silently
repair a missing theorem by model knowledge, chat memory, a file name, or a
later project summary.

The terminal target is controlled only by:

```text
control/PROJECT_CHARTER.md
```

## 2. Authority order

Use the following strict order:

```text
A0. control/PROJECT_CHARTER.md
A1. actual supplied proof/source/certificate bytes and verified manifests
A2. exact deductions already written in those supplied bytes
A3. fresh account-B audit as an independent referee report
A4. extracted candidate state files as untrusted proposals
A5. raw history-root response as provenance and intent, not proof authority
A6. account-A project/chat memory only as a locator for missing objects
```

No lower item may override a higher item.

The account-B report is not automatically correct. The history-root proposal
is not automatically correct. Decide every conflict explicitly.

## 3. Mandatory packet audit

Before mathematical adjudication:

1. verify `CHECKSUMS.sha256`;
2. verify `PACKET_METADATA.json`;
3. verify the raw takeover response against its preserved `.sha256`;
4. verify the account-B audit against its preserved `.sha256`;
5. verify the imported evidence packet against its `SHA256SUMS.txt`;
6. compare the raw takeover response with the extracted candidate section
   boundaries and state whether the extraction is faithful after documented
   Markdown/HTML de-escaping;
7. record every missing or non-materialized object without reconstructing it.

If any load-bearing byte check fails, return `INPUT_INVALID`.

## 4. Questions that must be adjudicated

### Q1 — Terminal charter

Compare the extracted candidate `PROJECT_CHARTER.md` with
`control/PROJECT_CHARTER.md`.

The control charter remains authoritative. Decide which candidate additions
are harmless commentary, which change quantifier order or scope, and which
must be deleted.

### Q2 — Latest supplied round versus canonical round

Distinguish:

```text
LATEST_SUPPLIED_EVIDENCE_ROUND
CANONICAL_ROUND
```

A highest-numbered file is not automatically canonical. Conversely, lack of a
separate promotion ledger does not make every theorem inside a supplied master
false. State the strongest legally supportable status.

### Q3 — Evidence standard

Apply the literal evidence policy in `control/PROJECT_CHARTER.md`.

For every use of a standard theorem such as Rellich uniqueness, UCP, boundary
Cauchy uniqueness, exterior Dirichlet well-posedness, Runge approximation,
pseudodifferential/Fredholm calculus, the optical theorem, or spectral
regularity, decide exactly one:

```text
SELF_CONTAINED_DERIVATION_PRESENT
PRIMARY_AUTHORITY_SUFFICIENTLY_INSTANTIATED
STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING
UNSUPPORTED
FALSE_OR_MISAPPLIED
```

Do not conflate “mathematically standard” with “already hash-bound under this
project's evidence policy.”

### Q4 — Claim ledger

Audit all 72 semantic claims and the stray fence row.

For each claim, either accept account B's classification or print:

```text
CLAIM_ID =
B_CLASSIFICATION =
ROOT_CLASSIFICATION =
EXACT_REASON =
EXACT_SCOPE =
DEPENDENCIES =
EVIDENCE =
```

Do not use a bulk statement such as “mostly accepted.”

### Q5 — Dependency graph

Separate:

1. the project-wide terminal chain;
2. general discrepancy-domain branches;
3. strict-nested branches;
4. the symmetry-neutral PRE-N2 atomic-membership branch;
5. outer-sphere auxiliary/counterexample-search checkpoints.

Decide whether `OPEN-18.2` is project-global, terminal, or route-local. Detect
every circular use of collision-N2 before coefficient-one membership.

### Q6 — Missing evidence

At minimum adjudicate:

```text
PAIR019_FINAL_MASTER.md
PAIR019 replay payloads
ROUND025_STATE.json
OS-017/018/019 raw code and certificates
ROUND027 standalone agent/audit artifacts
the half-wavelength manuscript proof scope
R27-013 modal benchmark derivation
R27-014 continuity theorem
```

Missing means missing. A later summary cannot substitute for original bytes.

### Q7 — First open object

Print separately:

```text
FIRST_EVIDENCE_BREAK =
FIRST_PROJECT_WIDE_UNPROVED_MATHEMATICAL_ARROW =
FIRST_ACTIVE_ROUTE_LOCAL_OPEN_ARROW =
```

These may differ. Do not collapse them into one label.

## 5. Required outputs

Return one ZIP containing exactly these user-facing files:

```text
R000_ROOT_ADJUDICATION.md

R000_REPAIRED_CANDIDATE/
  PROJECT_CHARTER.md
  CANONICAL_STATE.md
  CLAIM_LEDGER.csv
  workflow.json
  DEPENDENCY_GRAPH.mmd
  EXTRACTION_REPORT.md

R000_EVIDENCE_REPAIR_QUEUE.md
R000_ROOT_STATE_DELTA.json
```

### 5.1 `R000_ROOT_ADJUDICATION.md`

Must contain:

```text
PACKET_INTEGRITY =
RAW_EXTRACTION_FIDELITY =
ACCOUNT_B_AUDIT_STATUS =
ROOT_FINAL_VERDICT =
TERMINAL_STATUS =
LATEST_SUPPLIED_EVIDENCE_ROUND =
CANONICAL_ROUND =
FIRST_EVIDENCE_BREAK =
FIRST_PROJECT_WIDE_UNPROVED_MATHEMATICAL_ARROW =
FIRST_ACTIVE_ROUTE_LOCAL_OPEN_ARROW =
NEXT_ALLOWED_ACTION =
```

Allowed `ROOT_FINAL_VERDICT` values:

```text
ACCEPT_B_AUDIT_AS_REPAIR_BASE
ACCEPT_B_AUDIT_WITH_ROOT_CORRECTIONS
REJECT_B_AUDIT_WITH_EXACT_REASONS
INPUT_INVALID
```

Every correction to the B report must name the exact claim, line, hypothesis,
dependency, or evidence object.

### 5.2 Repaired candidate files

These remain candidate-only. They must not claim to be canonical.

Requirements:

- `PROJECT_CHARTER.md` must be byte-identical to
  `control/PROJECT_CHARTER.md`.
- `CLAIM_LEDGER.csv` must contain one header plus exactly 72 semantic rows.
- No Markdown fence row may remain in the CSV.
- `workflow.json` must parse as strict JSON.
- `DEPENDENCY_GRAPH.mmd` must distinguish implications from branch
  assumptions.
- `EXTRACTION_REPORT.md` must truthfully record that the raw bytes are present
  in this packet and whether extraction fidelity was verified.
- Do not output or revive `workflow.json.pre_escape_fix`.

### 5.3 `R000_EVIDENCE_REPAIR_QUEUE.md`

Group missing evidence into:

```text
P0 — needed to establish the basic common-exterior chain
P1 — needed to establish the strict-nested PRE-N2 compiler
P2 — auxiliary numerical/outer-sphere portability
P3 — publication/novelty/formalization
```

For every item print:

```text
OBJECT =
CLAIMS_BLOCKED =
WHY_REQUIRED =
EXACT_ACCEPTABLE_PAYLOAD =
WHERE_TO_SEARCH =
DO_NOT_SUBSTITUTE =
```

`WHERE_TO_SEARCH` may name account-A history, Library, local Rethlas/Dongbin
directories, or primary literature, but may not assert that an unseen file
exists.

### 5.4 `R000_ROOT_STATE_DELTA.json`

Use valid JSON with at least:

```json
{
  "task_id": "R000_ROOT_ADJUDICATION",
  "root_final_verdict": "",
  "terminal_status": "",
  "latest_supplied_evidence_round": "",
  "canonical_round": null,
  "first_evidence_break": {},
  "first_project_wide_unproved_mathematical_arrow": {},
  "first_active_route_local_open_arrow": {},
  "claims_by_root_status": {},
  "missing_evidence": [],
  "next_allowed_action": "",
  "canonical_write_authorized": false,
  "new_mathematics_advanced": false
}
```

## 6. Prohibitions

- Do not prove or refute the terminal conjecture in this task.
- Do not browse the web.
- Do not use an unseen primary source.
- Do not import a theorem from chat memory.
- Do not call a numerical residual an exact root.
- Do not turn `ROUND027` into canonical merely because it is the highest
  supplied number.
- Do not demote a correct theorem to false merely because its authority packet
  is incomplete; classify the mathematical statement and the evidence status
  separately.
- Do not promote candidate files into `control/`.
- Do not create `ROUND028`.

## 7. Final rule

The output ZIP is a root-adjudicated repair proposal. It still requires a
second fresh nonauthor audit before any canonical promotion.

Begin immediately. Do not request additional authority.
