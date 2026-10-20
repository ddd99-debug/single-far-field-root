# R013 C_001 reading and evidence ledger

Role: third research/challenge role. RH_MODE=RETHLAS_ONLY. All local access stayed inside this isolated workspace. No A/B draft was supplied or read. This ledger records this role's own reading; it does not inherit another role's proof-reading status.

`FULL_READ` means the text was displayed and read. `PROOF_FULL_READ` applies only to the identified complete proof portions. Neither status means independently verified. `HASH_ONLY` does not mean mathematical reading. `HISTORY_SUMMARY` means the document itself was read, while the underlying proofs were not thereby read. `NOT_READ` is absence of reading, not a judgment of falsehood.

## Fixed contract and bindings

| Local path | Read status | Use and verification |
|---|---|---|
| `AGENTS.md` | FULL_READ | Local workflow; current R013 override applied. |
| `data/cb2d/CB2D-R001-20261016.md` | FULL_READ | Authoritative original problem, geometry, incident coefficient and source normalization. SHA256 matched PROJECT_BINDING. |
| `input/USER_REQUEST.md` | FULL_READ | Same project and problem; no extra input or scope substitution. |
| `input/TASK.md` | FULL_READ | C role and first-stage scope. SHA256 and byte count matched MANIFEST. |
| `input/ASSESSMENT_AND_SOURCES.md` | FULL_READ / HISTORY_SUMMARY for older proofs | Frozen failure boundaries and source leads. SHA256 and byte count matched MANIFEST. |
| `input/MANIFEST.json` | FULL_READ | Fixed task-byte records; PREPARED label is a supplied historical preparation state, not a live completion claim. |
| `input/PROJECT_BINDING.json` | FULL_READ | Recorded same activation/problem/main linkage; not a live Goal/Git query. |
| `input/RUN_CLOCK.json` | FULL_READ | T0 07:40:14Z, hard end 13:40:14Z on 2026-10-20; not reset. |
| `input/FAILURE_AND_PERSISTENCE_LIMITS.md` | FULL_READ | Memory/search denials and absent old payloads preserved. |

Task commit `0189b8a05b4befee0815f15774adde3c7fa23826`, mathematical baseline `6712d3bcddee230a72b7e1b225fa08d716cb8745`, and original problem id are recorded from the fixed packet. No live Git/Goal check was attempted because this role's prompt prohibits those operations.

The first aggregate read output was truncated across a combined input block. `USER_REQUEST.md` and `TASK.md` were subsequently read separately in full. The complete assessment text was visible. The initial broad inventory also returned a missing-directory message for the not-yet-created `results/R013_C`; the directory was then created by the authorized file writes. Neither event is treated as a successful proof/persistence operation.

## Primary source actually used

| Local path / portion | Read status | Exact scope |
|---|---|---|
| `input/external/ACQUISITION_001.json` | FULL_READ | Coordinator's primary arXiv acquisition and pdftotext metadata. |
| `input/external/Hovsepyan_Vogelius_2507_13986.pdf` | HASH_ONLY | Bytes and SHA256 recomputed; PDF was not separately visually read. Proof reading used the supplied extraction. |
| `input/external/Hovsepyan_Vogelius_2507_13986.txt`, lines 1–413 | FULL_READ | Front matter/introduction, all §2, full §3.1 theorem hypotheses/statements and qualifications. An initially truncated tail was reread at lines 241–413. |
| Same text, lines 778–839 | FULL_READ | §3.5 corner geometry, Corollary 3.12 and Theorem 3.13; last line begins the subsequent remark. |
| Same text, lines 1128–1261 | PROOF_FULL_READ | Entire §5.1 proof of Theorem 3.1, including all of Lemma 5.1. |
| Same text, lines 1262–1362 | PROOF_FULL_READ | Entire §5.2 proof of Theorem 3.4. |
| Same text, lines 1365–1483 | PROOF_FULL_READ | Entire §6 proof of Theorem 3.13, including open-segment endpoint terms and cancellation. |
| Same text, lines 1484–1490 | Incidental opening lines only | Page break and beginning of Appendix §7; not a reading of its argument. |
| Same text, other portions | INDEX_ONLY / NOT_READ as proofs | A theorem/proof-keyword search located portions; §§3.2–3.4, §3.6, §4, Appendix §7 and bibliography were not read as complete arguments. |
| Journal DOI `10.1007/s00205-026-02215-2` version | NOT_READ | No journal byte identity or proof reconstruction asserted. |
| The paper's external reference [19] on steepest descent | NOT_READ | No independent verification of that source's theorem or of all possible contour-topology hypotheses. The negative transfer calculations here are direct. |

Actual contiguous text displayed extends through 1490, but the mathematical proof scope used ends at 1483. The precise bearing source identifiers are arXiv:2507.13986v1, equations (2.2)–(2.10), Theorems 3.1/3.4/3.13, Lemma 5.1, and §§5–6. No abstract-only source conclusion is used as an original-obstacle theorem.

Verified hashes:

```text
75c38bcca55240b00f7431bf6c2beb3eb3b14e51c24c612a06a663d602ab6eb6  input/external/Hovsepyan_Vogelius_2507_13986.pdf
350506f89bf70c02dd28bf23bb07b28c86c40d5aa8a20969cca01993cb4873ee  input/external/Hovsepyan_Vogelius_2507_13986.txt
```

## Historical references and nondependencies

Let `refs` abbreviate `data/cb2d/CB2D-R001-20261016.refs/`.

| Path under refs | Read status | Use |
|---|---|---|
| `R012/REPORT.md` | FULL_READ / HISTORY_SUMMARY | Exact frozen round status and no-general-branch-promotion boundary. Reread separately after an aggregate output omitted its opening. |
| `R012/PROOF_INVENTORY.md` | FULL_READ / HISTORY_SUMMARY | Identifies available old proof paths and audit limitations; not proof reconstruction. |
| `R012/CONTROL_AND_DELIVERY.md` | FULL_READ / historical operational record | No live control status inferred and no operation performed. |
| `R001/math/ROOT_FULL_SOURCE_RADIATION_001.md` | FULL_READ | Normalization and complete-source context. Its Gram/flow rigidity results are not imported into C_001. The source identities used here are derived directly in §4. |
| `R001/math/ROOT_ERRATA_001.md` | FULL_READ | Preserves the stated correction boundaries; no changed old result. |
| `R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md` | INDEX_ONLY, proof NOT_READ | Not used. No BO conclusion imported. |
| `R001/math/C/EXPOSED_GEOMETRY_DRAFT.md` | INDEX_ONLY, proof NOT_READ | Not used. No finite-intersection/finite-arc theorem imported. |
| `R001/math/C/ACTIVE_FILLED_CELLS.md` | INDEX_ONLY, proof NOT_READ | Not used. Conditional whole-cell Green formula is not asserted to construct cells for every original pair. |
| Other R001 files | INDEX_ONLY or NOT_READ | Header inventory only; no proof reliance. |
| R012 frozen MAIN001/A001/B002/C002/MAIN003 and C004 report bodies; local two-phase diagnostic | NOT_READ as bodies | Available inventory observed. No historical mechanism is re-audited or invoked as a premise in this stage. If a later draft invokes one, its exact bearing proof must then be read. |
| R005 C, R007/R008/R010/R011 underlying proofs | NOT_READ | Only fixed-packet scope boundaries retained. No independent verification, expansion or reversal of their status. |
| Frozen R013 A/B drafts | NOT_AVAILABLE / NOT_READ | No method exchange or acceptance judgment occurred. |

The present negative same-operator test is independently derived from Green's identity and the supplied preprint. The present abstract operator constructions are independent of all old proofs. This is why the old P1/complete correction/control/source-jump proof bodies are not load-bearing here.

## Skills and persistence

The two local skills actually read were:

- `.agents/skills/obtain-immediate-conclusions/SKILL.md` — full text.
- `.agents/skills/construct-counterexamples/SKILL.md` — full text.

Their reasoning procedures were used. Their generic memory/search tool steps are overridden by the explicit current no-retry/persistence contract. No memory initialization, append, search, branch-store change or external API success is claimed. No global/home-directory skill or file was read. No external web request was needed: the coordinator supplied the full bearing primary-source text.

All intermediate substantial derivations are preserved in `THEOREM_INSTANTIATION_AND_CHALLENGE_001.md`; operational updates are in `runtime/PROGRESS.md`. Fixed input hashes and byte counts for all fully read inputs and the PDF are recorded in `runtime/C_001_INPUT_HASH_READBACK.json`. That receipt certifies bytes only, with reading status supplied by this ledger.

## Key fixed-byte comparisons

```text
6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876  data/cb2d/CB2D-R001-20261016.md
de8c40edd750a33eb7361961737185aef1eeb8ace8263de4d14dac018e90e668  input/TASK.md
ecc92f2f75f8dad7a328decd0ef8d3950d997397e96a2c20144abad7740a0c7c  input/ASSESSMENT_AND_SOURCES.md
```

Problem hash matches PROJECT_BINDING; TASK is 10,755 bytes and ASSESSMENT_AND_SOURCES is 7,908 bytes, both matching MANIFEST. The verification code/log in `runtime/VERIFY_C_001_ARTIFACTS.ps1` and `runtime/C_001_ARTIFACT_VERIFICATION.json` checks these bindings and the delivered artifact hashes. It is an artifact-integrity check, not a mathematical verifier.

The initial artifact check returned `Hard-end mismatch` because the script stringified already-parsed UTC/local `DateTime` values through `DateTimeOffset.Parse`, dropping their timezone kind. A diagnostic readback showed 13:40:14Z and 21:40:14+08:00, the same instant. The script was corrected to cast directly to `DateTimeOffset`; the original failure and diagnosis remain in `runtime/C_001_ARTIFACT_VERIFICATION_FAILED_001.json`. No input, T0, or hard-end value was changed, and the failed first attempt is not reported as successful.
