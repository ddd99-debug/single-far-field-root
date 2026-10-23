ADVICE_ONLY — sub85 — 2026-10-23 UTC. Documentary reading/hash ledger, not a verification verdict.

Assessment: [BUDGET3_WHOLE_ADVICE.md](BUDGET3_WHOLE_ADVICE.md). Complete input hashes: [BUDGET3_WHOLE_READ_HASHES.sha256](BUDGET3_WHOLE_READ_HASHES.sha256). Final deliverable hashes: [BUDGET3_WHOLE_OUTPUT_HASHES.sha256](BUDGET3_WHOLE_OUTPUT_HASHES.sha256).

All manifest paths are relative to `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`. In the tables, `R3` means `workers/closurebudget/results/round3_outgoing_runge_20261023`; `R2` means `workers/closurebudget/results/round2_homogeneous_phase_20261023`; `A` means `activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022`; `PIN` means `materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858`.

**Entire reviewed R3 object.** Every file below was read in full, except that the repeated WHOLE blocks were covered by full constituent reading plus exact byte comparison. The complete proof was read consecutively in ranges 1–225, 226–460, 461–680 and 681–858; no earlier helper's reading was inherited.

| File | Scope / purpose |
|---|---|
| `R3/S.md` | All 256 lines; every quantifier, price, scalar, physical and endpoint qualification. |
| `R3/P.md` | All 858 lines; P.1–P.9, including the new outgoing proof and complete physical comparison. |
| `R3/RESULT.md` | All 64 lines. |
| `R3/SOURCE_LEDGER.md` | All 86 lines; author reading limits retained. |
| `R3/PARAMETER_COST_LEDGER.json` | All 117 lines. |
| `R3/SELF_AUDIT.md` | All 53 lines. |
| `R3/WORKING_NOTES.md` | All 15 lines. |
| `R3/DEPENDENCY_GRAPH.mmd` | All 19 lines. |
| `R3/STATE_DELTA.json` | All 34 lines. |
| `R3/GM_READBACK.json` | All 11 lines; local author binding, not a fresh live GM query. |
| `R3/REPORT_BINDING.json` | All 19 lines. |
| `R3/SHA256SUMS` | All 26 entries, and `sha256sum -c` passed all 26. |
| `R3/WHOLE.md` | All mathematical content via the exact constituent map below; wrapper/header and separators inspected. |
| `R3/NATURAL_REPORT.md` | Complete content through its byte-identical timestamped report. |
| `worker_report/closurebudget/20261023T125849Z.md` | All 145 lines, read directly; exact `cmp` with packet copy passed. |

The exact WHOLE block comparisons, all successful, were: S at lines 8–263; P at 269–1126; RESULT at 1132–1195; SELF_AUDIT at 1201–1253; SOURCE_LEDGER at 1259–1344; PARAMETER_COST_LEDGER at 1350–1466; DEPENDENCY_GRAPH at 1472–1490. Thus the review is bound to the whole author object, not just a statement or a report summary.

Key confirmed SHA-256 values:

| Object | SHA-256 |
|---|---|
| `R3/WHOLE.md` | `fb2d2575f14b52c16aa8912316eb01d46fe7b068d269dbf60dea0fa5206d2dc8` |
| `R3/S.md` | `17d2245fbe2af9ca8dbf59acab69513a9ed033c3641fcd472e004bf9db2180b5` |
| `R3/P.md` | `daf4ffbb814f4d2b0b5849151eacd22c2715b1cd5172e6b581cb54222085d910` |
| Complete natural report | `c5ea605aa643fb67309f299aa8e04998039887f43059fe36021b7c4441bdb582` |

**All R3 source attachments and exact reading scope.** Full-file hashes are included even for partially read dependencies; a hash never denotes a full reading. Frozen historical AUTHOR headings in accepted-input copies were preserved. Their input status is the status declared in current project guidance and the pinned input record, not a new acceptance by this helper.

| Attachment in `R3/sources/` | Fresh reading / use |
|---|---|
| `TASK.md` | Complete; bounded R3 question and exclusions. |
| `PARALLEL24_COMMON.md` | Complete copied version. Its old release wording is superseded by the current A copy. |
| `ac6.native.S.md` | Complete; frozen first output, source and outer prefix. |
| `N37.native.S.md` | Complete; actual annular class and physical scope. |
| `inverse.native.S.md` | Complete; full inverse/regularity scope. |
| `R35.native.S.md` | Complete; static input distinguished from retuned nonlinear theorem. |
| `R35.native.P.md` | Lines 1–155: complete P1 and opening chart construction in P2. Only static same-root measure/local-factor technique used. No whole R35 re-review claimed. |
| `3079f11ab880c409.native.json` | Complete statement read; `jq -r .statement` byte-matches `R2/sources/A36.native.S.md`. Only annihilator/nonvanishing and stated weak scope used. |
| `51343c4890a489e9.native.json` | Statement read completely through byte-identical `R2/sources/R33.native.S.md`; exact comparison passed. Conditional reference budget, not a trajectory. |
| `affc6ad13adab66d.native.json` | Statement read completely through byte-identical `R2/sources/affc.native.S.md`; exact comparison passed. |
| `adjointR4.author.WHOLE.md` | Headings and lines 526–729, complete proof §§4–7. Method comparison only; not a predecessor or a whole adjoint-R4 review. |
| `RUNGE_PRICE_ADVICE.md` | Complete in ranges 1–115 and 116–185. Advice and source pointers, not proof. |
| `INNER_PHASE_INVERSE_BUDGET_ADVICE.md` | Complete in ranges 1–115 and 116–203. Advice only; the static inputs were independently checked at the native proof scopes below. |

**Additional carrying proofs.** These public native copies were read at the exact scopes needed; no worker-private notes or memory were opened.

| File | Fresh scope |
|---|---|
| `R2/sources/H.native.P.md` | Lines 709–834: complete §§8.1–8.2 and next section heading; actual source moduli, positive scale and selection order. |
| `R2/sources/affc.native.P.md` | Lines 83–230 (§2 quadrature/feedback), 435–575 (§6 same-root transfer), 576–688 (§7 exposed charts), 815–869 (complete inverse and finite-order wall/regraph ledger). |
| `R2/sources/N37.native.P.md` | Lines 95–341 (§§2–5 tensor inversion, finite decomposition, forward map, full compensation); 635–758 (§§6d–6e complete finite-phase estimates); 858–982 (§§8–9 arbitrary amplitude, physical costs/scope and appendix opening). No fresh full DtN-calculus reproof claimed. |
| `R2/sources/mechanism.native.P.md` | Lines 169–259 (I.0 complete weak inverse/regularity), 339–414 (I.2 Green/Poisson/FF4 kernels), 872–1005 (II.1 full pullback and fixed load), 1236–1345 (II.4–II.5 scalar conormal and charts). |
| `R2/P.md` | Lines 667–790, through EOF: complete §§10–11, exact P30/P31 and damping qualifications. Read as an author interface, not accepted proof. |
| `R2/sources/A36.native.S.md` | Same complete statement as the R3 JSON; used in the exact comparison. |
| `R2/sources/R33.native.S.md` | Complete, directly read; reference versus current inverse constants and exact path-cost convention. |
| `R2/sources/affc.native.S.md` | Complete, directly read; full physical source and all scope restrictions. |

**Current instructions and primary literature.**

| Source | Scope |
|---|---|
| User's bounded assignment and supplied AGENTS instructions | Read in the conversation; latest bounded no-Goal/no-actor/no-gate instruction controls this helper. |
| `PROBLEM.md` | Complete. |
| `OPERATOR.md` | Current headers, lines 1–100. No full historical-archive reading credit. |
| `expert_guidance/GUIDANCE.md` | Current direction and named-source scope, lines 1–60, freshly reread. Initial longer concatenation was truncated; no full historical reading claimed. |
| `A/PARALLEL24_COMMON.md` | Complete current version, reread after the 13:21 sole-gate update; it does not grant this helper any gate permission. The earlier 12:58 version was also read. The hash records the 13:21 version. |
| `A/INTERFACE.md` | Complete 44-line file; master observation and physical-domain restrictions. |
| `PIN/PHAROS_LONG_TERM_TASK.md` | Complete 251-line file. |
| `PIN/SOURCE_INDEX.md` | Lines 1–44, current object/accepted-input table; other inventory only incidental to an initially truncated output. No archive links followed. |
| `PIN/READING_LEDGER.json` | Complete; documentary historical reading limits only. |
| `literature/papers/Classical_Runge_L12.txt` | Lines 1–435: introduction, hypotheses, Theorems 2–3, Proposition 3.3, Lemma 4.1, both §4 proofs, beginning of §5. Carrying scope is pp. 1–8. |
| `literature/papers/Classical_Runge_L12.pdf` | Full-file hash checked; exact author URL opened with web tool for primary-source confirmation. No new extraction or broad literature search. |

Primary PDF SHA-256: `d0137b0638ecec9e109d7e830d30d844814c456aac25acbb7bf9dd8b6399c758`; saved text: `53fb136bd3f055301a9d7a3591c7c78b4f44970cb7dc4e221031d0af3ec66123`. The live primary URL is `https://users.jyu.fi/~salomi/pub/Classical_Runge_L12.pdf`; no new arXiv-version claim is made.

Some initial batched listings/reads exceeded output limits. Required mathematical text was subsequently reread in bounded ranges or through exact byte-matched copies. Incidental filename listings, hashes, and headings do not count as reading the underlying proofs. The R3 core is complete; the dependency scopes above are deliberately narrower.

The only new artifacts are this advice, this ledger, and their documentary manifests. No native `fact_submit`/gate/acceptance, fact-graph or global-memory mutation, Goal call, actor, credential/private-memory read, mathematical computation, publication, or automatic successor occurred. File comparison, line counts, JSON statement extraction and SHA-256 checks were documentary operations only. Budget R4, adjR6 and sub71's independent source-compression investigations were not duplicated.
