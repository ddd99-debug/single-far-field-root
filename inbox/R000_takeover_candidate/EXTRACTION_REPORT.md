# R000 Takeover Extraction Report

## Safety

- Raw source: `/home/ddd/math-research/single-far-field/inbox/R000_TAKEOVER_RAW.md`
- Raw SHA-256: `7818c3b3ef301ecc52401d8a0f801c5ead1468ef7fe8e1b5332ce88d22887bc7`
- `control/` was not modified.
- Extracted files are candidates only; none is canonically promoted.

## Artifacts

| Artifact | Source lines | Outer fence | SHA-256 | Validation |
|---|---:|---:|---|---|
| `PROJECT_CHARTER.md` | 9–944 | ````` | `3baf2c1fa25b28e9cf69f4fd2abb1f7887a6dd99312e513039f0dbe1a12d95e3` | first nonblank line is '# Project Charter'; Markdown heading detected |
| `CANONICAL_STATE.md` | 945–2514 | `````` | `cf6d82d8a67258bf4a99c2998e345079bed3f5b619d506f3b3d72392d035bb4d` | first nonblank line is '# Canonical State'; Markdown heading detected |
| `CLAIM_LEDGER.csv` | 2515–2670 | ````` | `1a3973f72e14428174181005c21ff681639f387ce6d2524ac25b72b12c5193d9` | valid CSV syntax, but local ledger schema does not match; got ['claim_id', 'kind', 'exact_statement', 'hypotheses', 'dependencies', 'status', 'evidence_path', 'audit_status'], expected ['claim_id', 'round_id', 'statement', 'hypotheses', 'status', 'dependency_ids', 'evidence_paths', 'audit_status', 'commit_hash', 'notes']; 73 data row(s) |
| `workflow.json` | 2671–3230 | ````` | `6ee4fe8128ad4076aae4ea4f18b6de559ab089be002bc37ef95b4baca21d2b72` | invalid JSON: Expecting value: line 9 column 31 (char 161) |
| `DEPENDENCY_GRAPH.mmd` | 3231–3400 | ````` | `3922f4171e316aa25753a76c4d7e7a0bd2696829bf3e38fd35b112da71830c9b` | first nonblank line is 'flowchart TD'; Mermaid graph header detected |
| `HUMAN_CONTROL_PANEL.md` | 3401–4032 | `````` | `3ea0654f8486275d71151dedac55237f323f936e88345d365bd8d67513292177` | first nonblank line is '# Human Control Panel'; Markdown heading detected |
| `TAKEOVER_AUDIT.md` | 4033–5284 | ````` | `a57d6baca7bd7c1933c0ef231c278cbbb13fd8670bb1bf97e9310916a45fadfd` | first nonblank line is '# Takeover Audit'; Markdown heading detected |

## Structural warnings

- `CLAIM_LEDGER.csv`: Opening fence '```' found, but no closing fence was found; the whole remaining section was retained.

## Blocking validation failures

- `workflow.json`: invalid JSON: Expecting value: line 9 column 31 (char 161)

## Promotion status

`CANDIDATE_ONLY`

Do not copy these files into `control/` until schema repair and independent audit are complete.
