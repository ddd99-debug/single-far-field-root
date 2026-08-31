# R000 Takeover Extraction Report — Root Repaired

```text
RAW_SOURCE_PRESENT = YES
RAW_SHA256 = 7818c3b3ef301ecc52401d8a0f801c5ead1468ef7fe8e1b5332ce88d22887bc7
RAW_EXTRACTION_FIDELITY = VERIFIED_AFTER_DOCUMENTED_DEESCAPING_AND_FENCE_REPAIR
LINE_ENDING_NORMALIZATION = CRLF_TO_LF
HTML_DEESCAPE = &#x20; TO U+0020
CURRENT_WORKFLOW_JSON = STRICT_JSON_REPRODUCED_FROM_RAW_AFTER_FINAL_BRACKET_DEESCAPE
LEDGER_SEMANTIC_ROWS = 72
LEDGER_STRAY_FENCE_ROWS_REMOVED = 1
PROMOTION_STATUS = CANDIDATE_ONLY
```

## Deterministic replay

| Artifact | Raw marker/content/fence | Pre-repair SHA-256 | Fidelity result |
|---|---|---|---|
| `PROJECT_CHARTER.md` | marker 9; content 15--939; close 941 | `3baf2c1fa25b28e9cf69f4fd2abb1f7887a6dd99312e513039f0dbe1a12d95e3` | exact after Markdown de-escape; root output deliberately replaced by control bytes |
| `CANONICAL_STATE.md` | marker 945; content 951--2507; close 2511 | `cf6d82d8a67258bf4a99c2998e345079bed3f5b619d506f3b3d72392d035bb4d` | exact after Markdown de-escape; root output is adjudicated replacement |
| `CLAIM_LEDGER.csv` | marker 2515; content 2521--2665; legal close 2667 | `1a3973f72e14428174181005c21ff681639f387ce6d2524ac25b72b12c5193d9` | 72 semantic rows exact; four-backtick closing fence was wrongly retained as row 73 and is deleted |
| `workflow.json.pre_escape_fix` | marker 2671; content 2677--3225; close 3227 | `6ee4fe8128ad4076aae4ea4f18b6de559ab089be002bc37ef95b4baca21d2b72` | exact historical extraction; invalid JSON; not emitted |
| current `workflow.json` | same raw section plus final bracket de-escape | `25e9d156dd8a3d868ef5418f1251a5be5ed486ec05aaa9fa59a1921503d04dcd` | exact and strict-JSON valid; root output is adjudicated replacement |
| `DEPENDENCY_GRAPH.mmd` | marker 3231; content 3237--3395; close 3397 | `3922f4171e316aa25753a76c4d7e7a0bd2696829bf3e38fd35b112da71830c9b` | exact after Mermaid de-escape; root output is adjudicated replacement |
| `HUMAN_CONTROL_PANEL.md` | marker 3401; content 3407--4025; close 4029 | `3ea0654f8486275d71151dedac55237f323f936e88345d365bd8d67513292177` | present and exact; not a required repaired output |
| `TAKEOVER_AUDIT.md` | marker 4033; content 4039--5279; outer close 5281 | `a57d6baca7bd7c1933c0ef231c278cbbb13fd8670bb1bf97e9310916a45fadfd` | present and exact; not a required repaired output |

The raw origin path printed by the old report is unverified provenance. Static packet bytes verify the current control hash, not the historical process statement that `control/` was never modified. The old ten-column ledger “expected schema” has no authority and is not treated as a blocker.

## Root repairs

- `PROJECT_CHARTER.md` is copied byte-for-byte from `control/PROJECT_CHARTER.md`.
- The ledger contains one header and exactly 72 semantic rows; no Markdown fence row remains.
- `workflow.json` is newly adjudicated strict JSON.
- `workflow.json.pre_escape_fix` is not emitted or revived.
- Every repaired file remains candidate-only.
