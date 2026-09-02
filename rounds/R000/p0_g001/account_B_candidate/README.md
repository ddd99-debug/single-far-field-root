# G-001 Rellich/UCP evidence-repair candidate

```text
TASK_ID = R000-P0-G001-MANUAL-001
CLAIM_ID = G-001
DEVICE = B
ACCOUNT = yuezidd-eng
MODEL = gpt-5.6-sol
REASONING_LEVEL = HIGHEST
ROLE = G-001 evidence-repair mathematician
BASE_COMMIT = 310a519529d6d043064a9d5e5b5c181f9607f25b
BRANCH = author/r000-p0-g001-rellich-ucp-v1
CANDIDATE_VERDICT = SUPPORTED_BY_COMPLETE_DERIVATION
FIRST_UNPROVED_LINE = NONE
CANDIDATE_ONLY = TRUE
CANONICAL_PROMOTION_AUTHORIZED = FALSE
NEW_MATHEMATICS_ADVANCED = FALSE
```

## Outcome

This candidate closes exactly the supplied-byte evidence break G-001.  For
the authority-fixed `k>0` and `d\in\mathbb S^2`, equality of the complete
complex FF1 far fields for the same coefficient-one incident plane wave
implies equality of the scattered fields in the common unbounded exterior
component.  Adding the identical incident field gives equality of the total
fields there.

The load-bearing route is completely derived in this directory:

1. domain, component, PDE, radiation, and complex-linearity typing;
2. an exterior-of-a-ball spherical-harmonic Rellich argument whose radial
   modes are exact general-`n` finite sums, with coefficientwise proofs of
   the ODE, Wronskian, recurrence, unique decomposition, and asymptotics;
3. local analyticity of distributional constant-coefficient Helmholtz
   solutions from a cutoff/fundamental-solution identity;
4. connected-open-set analytic continuation.

The fixed-HEAD owner audit of the first candidate accepted G001-A/B/C/E/F,
FF1, topology, spherical-harmonic completeness, distributional analyticity,
and connected UCP, and isolated the first missing derivation at the old
radial-basis line.  Section 3 of `G001_RELLICH_COMPONENT.md` now replaces
that named-function package by the exact finite sums and general-`n` proofs.
The already-accepted components are otherwise unchanged.

No external source is load-bearing.  The supplied ROUND009 and ROUND025
files are used only to identify the pre-existing gap and the frozen FF1
normalization; their citation summaries are not treated as theorem evidence.

## Statement audit and route choice

Three admissible plans were tested before selecting the proof route.

| Plan | Rellich | UCP | Disposition |
|---|---|---|---|
| A | packet-contained named theorem | packet-contained named theorem | Rejected: the packet itself says the exact primary-source bytes and UCP closure are absent. |
| B | complete spherical-harmonic/general-`n` finite-sum radial derivation | complete local-analyticity plus connected-continuation derivation | Selected and completed. |
| C | newly retrieved primary-source bytes | newly retrieved primary-source bytes | Not needed; it would add provenance and copyright/access risk without strengthening the complete derivations. |

The exact statement, variables, definitions, and exclusions are frozen in
`G001_EXACT_STATEMENT.md`.  The proof plans do not alter the target and do
not proceed to G-002 or any downstream mathematics.

## Byte and scope gates

| Gate | Result |
|---|---|
| Fresh clone and exact HEAD before edits | PASS: `310a519529d6d043064a9d5e5b5c181f9607f25b` |
| Outer sidecar SHA-256 | PASS: `c5aa27e26f72a4c432ac23af3ad8b6d0a96d52e5f42fdbbbd842b82ad57a6f6c` |
| ZIP safety | PASS: 12 entries; no absolute/traversal path, duplicate, symlink, or encrypted member; all CRCs pass |
| Fresh extraction outside worktree | PASS |
| First file read | `README_FIRST.md` |
| Internal `CHECKSUMS.sha256` | PASS: 11/11 non-manifest members |
| Metadata schema | PASS: `r000-p0-g001-authority-repair-input-v1` |
| Metadata path/hash/size table | PASS: 10/10 payload entries |
| Complete archive member set | PASS: 12/12 = 10 payload + metadata + checksum manifest |
| Scope gates | PASS: candidate-only; no canonical write, ROUND028, new project mathematics, automation/timer, Rethlas, or merge |

The sidecar lists the ZIP by basename.  Accordingly, the companion check was
run from `rounds/R000/p0_g001/input_packet/`; an independent SHA-256
calculation from the repository root returned the same required digest.  No
frozen input byte was altered.

## Frozen packet member ledger

Every extracted member was independently SHA-256 hashed after the internal
manifest passed.

| Packet member | Bytes | SHA-256 |
|---|---:|---|
| `audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md` | 58495 | `a011b417f36d40a6c3bced8752098445733b67650f6b18db1b27706b741bdeb1` |
| `CHECKSUMS.sha256` | 1136 | `c5198eb8a06ff478a70b0905ff718fda8fceafd2c6b34b8ad1d08db9671d3581` |
| `control/PROJECT_CHARTER.md` | 5865 | `8620a7199ec5c8395bc38dc66311d8e4ff237ea02d2daf73dfe5b91bca9d2f16` |
| `evidence/ROUND009_MULTIAGENT_CAMPAIGN_MASTER_CN.md` | 134970 | `b1881d62099e64ef49bd9a2db7eb17ef48e2117a2d5142f40b389539da679e93` |
| `evidence/ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_MASTER.md` | 60919 | `b758e0b7cc38da5b65f048f0be3640aa81c1063411356bf69245e9ff48c91776` |
| `PACKET_METADATA.json` | 2454 | `404cb94213aa3856ecc6865ef59aaea3f6fb00269ec098721f33888a4a377ec3` |
| `README_FIRST.md` | 511 | `36b4c1f54294bd27a928c34b745ebc71dcd4719e517c789e759239a4bf1d411e` |
| `root/R000_EVIDENCE_REPAIR_QUEUE.md` | 13208 | `b7dcfa3800b5b2ba1d306be623501692cd6b3d4fb12013ee5193dfeb77845ef3` |
| `root/R000_REPAIRED_CANDIDATE_CLAIM_LEDGER.csv` | 46099 | `4c03983921dfa7df564ade38f6173a0ec08cef7200c50e0c5e3854e4c9daf991` |
| `root/R000_ROOT_ADJUDICATION.md` | 45600 | `75ac97a2d4caac961eaf880df374a632703f0cac3b6db405dabf5ab26806ea8d` |
| `root/R000_ROOT_STATE_DELTA.json` | 2532 | `27678e21c7fce13bc9eb4818b02f83fa6ae5ef58ec4bee0be1b0a17c6cced9aa` |
| `task/R000_P0_G001_AUTHORITY_REPAIR_TASK.md` | 8313 | `ebbd85bdea9edb96d3efde30dea843011cd3570611d3975174290c413927e563` |

## Candidate artifact map

| Artifact | Role |
|---|---|
| `G001_EXACT_STATEMENT.md` | target, notation, FF1 convention, A--F chain, domain/PDE proof |
| `G001_RELLICH_COMPONENT.md` | complete exterior Rellich derivation, including the exact general-`n` finite-sum radial basis |
| `G001_UCP_COMPONENT.md` | complete analyticity and interior-UCP derivation |
| `G001_INSTANTIATION_MAP.md` | theorem/lemma evidence records and hypothesis mapping |
| `G001_HOSTILE_SELF_AUDIT.md` | required adversarial attacks and verifier result |
| `SOURCE_PROVENANCE.csv` | byte provenance and load-bearing classification |
| `RESULT.json` | machine-readable candidate verdict |
| `SHA256SUMS.txt` | exact coverage of every other candidate file |

## Reproduction

Run from the repository root, except for the basename-relative packet
sidecar check:

```bash
(cd rounds/R000/p0_g001/input_packet && \
  sha256sum -c R000_P0_G001_AUTHORITY_REPAIR_PACKET.zip.sha256)
sha256sum -c rounds/R000/p0_g001/account_B_candidate/SHA256SUMS.txt
python3 -m json.tool rounds/R000/p0_g001/account_B_candidate/RESULT.json >/dev/null
python3 -m py_compile scripts/validate_pr_policy.py
python3 -m unittest -v tests/test_validate_pr_policy.py
git diff --check
```

An independent Device-A fixed-HEAD re-audit remains mandatory before any
canonical promotion.
