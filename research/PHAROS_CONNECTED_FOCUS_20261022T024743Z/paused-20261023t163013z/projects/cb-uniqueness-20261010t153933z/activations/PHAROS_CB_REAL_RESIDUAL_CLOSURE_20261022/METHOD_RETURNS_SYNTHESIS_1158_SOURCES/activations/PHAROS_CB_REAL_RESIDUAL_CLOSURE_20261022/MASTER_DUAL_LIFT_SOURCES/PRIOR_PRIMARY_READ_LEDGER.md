ADVICE_ONLY source/read ledger — sub76 — review completed 2026-10-23T11:13:45Z

This accompanies activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/REAL_CONTROL_RUNGE_PRIMARY_ADVICE.md. All paths below are relative to this project unless absolute. The separate SOURCE_HASHES.sha256 records exact bytes. Reading a literature theorem is not verification of a project fact.

**Primary sources retrieved and read**

| Source | Exact primary source and local payload | Reading completed; explicit limits |
|---|---|---|
| K. Beauchard and C. Laurent, “Local exact controllability of the 2D-Schrödinger-Poisson system,” J. École polytechnique — Mathématiques 4 (2017), 287–336, DOI 10.5802/jep.44 | Published PDF: https://www.numdam.org/item/10.5802/jep.44.pdf ; record: https://www.numdam.org/articles/10.5802/jep.44/ ; papers/Beauchard_Laurent_2017_JEP44.pdf and .txt under literature/ | Extracted-text lines 80–217: setup, domains and observability definitions; 317–365: Theorem 3 and context; 1780–2037: Propositions 15–16 and proof machinery; 2138–2285: complete §6, Propositions 17–19 and the proof of Theorem 3. Overlapping rereads include 95–151, 305–355, 1860–2037, 1900–1995 and 2138–2290. Remainder of the 50-page paper, including its nonlinear control program, not fully read. Earlier cited tools and HUM literature not independently audited. |
| O. Ivanyshyn, R. Kress and P. Serranho, “Huygens’ principle and iterative methods in inverse obstacle scattering,” Advances in Computational Mathematics 33 (2010), 413–429, DOI 10.1007/s10444-009-9135-6 | Published PDF: https://link.springer.com/content/pdf/10.1007/s10444-009-9135-6.pdf ; record: https://link.springer.com/article/10.1007/s10444-009-9135-6 ; literature/papers/Ivanyshyn_Kress_Serranho_2010_Huygens.pdf and .txt | Complete extracted text lines 1–664, pp.413–425 through Remark 4.1: formulation, topology/parametrization, both integral equations, all §§2–3 theorems and proofs, regularization discussion. Numerical examples/figures and references on pp.426–429 not fully read. Referenced monograph uniqueness/density results not separately audited. Theorem 3.1’s proof was reread at lines 345–425. |
| V. Thilliez, “Estimates for Weierstrass division in ultradifferentiable classes,” J. Mathematical Analysis and Applications 440(2) (2016), DOI 10.1016/j.jmaa.2016.03.069 | Author PDF: https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/vincent_thilliez/publ/weier.pdf ; version record: https://arxiv.org/abs/1511.08484 ; literature/papers/Thilliez_2016_Weierstrass_author.pdf and .txt | Entire 16-page author PDF, all 847 extracted-text lines, read: hypotheses, examples, Theorem 4.2.2, complete proof mechanism, Remark 4.2.4 and references. ArXiv record identifies v2 dated 2016-03-23, following v1 dated 2015-11-26. No claim of byte identity between the downloaded author PDF and arXiv v2. External Whitney/ultradifferentiable extension theorems used by the article were not separately reread. |
| V. Thilliez, “A sharp division estimate for ultradifferentiable germs,” Pacific Journal of Mathematics 205(1) (2002), 237–256, DOI 10.2140/pjm.2002.205.237 | Author-hosted published PDF: https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/vincent_thilliez/publ/PJM2002.pdf ; literature/papers/Thilliez_2002_Sharp_division.pdf and .txt | Lines 1–770, pp.237–252 through §3.8, fully read: definitions, examples, Theorem 2.1, technical Proposition 2.6 and the entire proof of Theorem 2.1. §4 sharpness, closed-ideal and higher-dimensional results on the remaining pages not reviewed; no reliance on them. Theorem 2.1’s cited external tools were not independently reproved. |
| M. A. Mostow and S. Shnider, “Joint continuity of division of smooth functions. I: Uniform Łojasiewicz estimates,” Transactions AMS 292(2) (1985), 573–583, DOI 10.1090/S0002-9947-1985-0808738-5 | Author-uploaded source: https://www.researchgate.net/publication/238873800_Joint_continuity_of_division_of_smooth_functions_I_Uniform_Lojasiewicz_estimates ; local overlapping web readbacks: literature/notes/sub76_real_controls/Mostow_Shnider_1985_readback_1.txt, _2.txt, _3.txt | Complete article OCR, source lines 47–862, pp.573–583, read. Corollary 1 and its direct proof, p.577, read closely. OCR formulas can be corrupted; no publisher-PDF visual comparison available. Publisher and author-upload PDF downloads failed with HTTP 403/cache failure. Source page attributes upload to author Steven Shnider. General theorem’s imported Hörmander/Trèves/Part-II machinery not separately read; the report uses the direct Corollary 1 argument. |

The four downloaded PDFs were extracted with pdftotext -layout. The Mostow–Shnider files are verbatim web-tool readbacks, not reconstructed PDFs or silently corrected OCR. They overlap and include surrounding page metadata; later “citing publications” text in readback 3 is not the 1985 article and was not treated as primary evidence.

For the two Thilliez papers, “strongly regular” includes logarithmic convexity, moderate growth and strong nonquasianalyticity (with the paper's normalizations). The 2016 result additionally requires its analytic Weierstrass divisor/root-arc separation setup; the report does not claim a theorem for arbitrary smooth complex multipliers. No comparison of abstract Gevrey membership with the project’s paid norm was assumed.

**Retrieval failures and version limits**

- Ivanyshyn–Kress–Serranho initial repository route, https://iconline.ipleiria.pt/server/api/core/bitstreams/a68ab344-4dbd-494d-8488-49e1281b4887/content , failed at TLS. The Springer PDF then downloaded successfully.
- Mostow–Shnider publisher PDF, https://www.ams.org/journals/tran/1985-292-02/S0002-9947-1985-0808738-5/S0002-9947-1985-0808738-5.pdf , and the alternate AMS /tran/ route were blocked. The ResearchGate direct PDF route was also unavailable. The complete author-uploaded OCR was accessible and read.
- Searches for corrections did not produce a correction used here. This is not certification that none exists.
- 2026 arXiv 2608.04357, “Controllable subspaces and real-part observability for Schrödinger equations on T^d,” appeared as an abstract-level lead. Its paper/proofs were not downloaded or read; no theorem from it enters the report.
- The original Rüland–Salo paper literature/papers/Classical_Runge_L12.pdf was not reread in this assignment. The existing RUNGE_PRICE_ADVICE.md was read in full to avoid repeating its result.

**Project sources and native readbacks**

| Source | Read scope and use |
|---|---|
| PROBLEM.md | Full. Fixed \(k,d\), coefficient-one incident plane, complete complex far field, legal connected-material/boundary/exterior CB target. Never edited. |
| OPERATOR.md | Current pinned direction and activation, lines 1–115; older historical archive not fully reread. No actor/Goal/resource changes made. |
| expert_guidance/GUIDANCE.md | Current operative section, lines 1–44, reread with surrounding context through line 65; historical do-not-cite/external-disclosure scope at lines 378–402. The superseded historical archive was not fully reread. Current text explicitly identifies the subsequent archive as historical. |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL24_COMMON.md | Full, including first-H/outer-continuation scope, author-only packets, unique released gate and bounded-helper restrictions. Reread in final review. |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md | Full. Frozen real operator, full X/Yplus, all-angle FF4 and paid phase-control restrictions. |
| materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md | Full; reread first 85 lines after an initial combined-output truncation. Actual fixed-positive-h problem and actual \(q_B\), rather than observation-wall \(Q\). |
| Same pinned directory, SOURCE_INDEX.md | Relevant exact scope: lines 1–48 and 137–149; not claiming a full read of the rest. |
| Same pinned directory, READING_LEDGER.json | Full 67 lines. |
| activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/RUNGE_PRICE_ADVICE.md | Full. Prior theorem scope and existing obstruction framing. |
| Native fact_get 3079f11ab880c409 | Complete returned statement read, including A36’s enlarged control space, observation-wall role, optical functional and limitations. Proof not requested/read in this assignment. Saved exact structured response in native_fact_3079f11ab880c409_statement.json. The returned statement retains its old author header; this review neither modifies it nor performs a new acceptance check. |
| Native fact_get ac6edaca56e3ddfa | Complete returned statement read, with targeted rereads of actual \(q_b\), marked \(q_D\) charts, five eligibility tests and first-return scope. Proof not requested/read. Saved native_fact_ac6edaca56e3ddfa_statement.json. |
| Native fact_get b0d83d237e1e7fff | Retrieved, but the full returned body was not reviewed without output truncation. Scope used only from the fully read common handoff; not used as an additional theorem in the synthesis. Proof unread. Full structured response saved for an honest payload record. |
| Native gm_search | Query “real q_B conormal transverse zeros optical adjoint Runge division.” Six summaries inspected as exploratory memory, never accepted predecessors. |
| Native gm_get 148d36414e8418e4 | Full payload returned but only metadata/opening portion displayed; not fully read and not used as theorem evidence. Its author-only status/scope comes from PARALLEL24_COMMON. |
| /home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md | Fully read and applied only as the narrow primary-literature workflow authorized for this helper. No broad survey replacement, worker dispatch or route-board mutation. |

All native snapshots are in literature/notes/sub76_real_controls/. Native retrievals used the already project-bound tools without changing project, current Goal, model or account. No worker-private memory was accessed.

**Search coverage**

Primary-source searches varied the following terms: real-valued boundary control and complex elliptic/Schrödinger solutions; Helmholtz real shape derivative and dense range; coupled boundary/field equations for inverse obstacle scattering; smooth division with finite derivative loss; transverse complex multiplier zeros; tame estimates and ultradifferentiable/Weierstrass division. Author/title/DOI and correction searches followed promising results.

Two semantic theorem-search probes were:

1. “An elliptic boundary value problem with real scalar boundary controls and complex-valued solutions satisfies an observability inequality for the real part of the boundary trace.”
2. “Division by a complex smooth function with transverse zeros has a finite loss of derivatives on its image.”

Both returned off-target results, which were not used. Ordinary web searches supplied the primary sources listed above. No private project text was uploaded as a search payload. Search coverage is bounded, not an exhaustive negative literature theorem.

**Files and integrity**

SOURCE_HASHES.sha256 includes the four PDFs and four extracted text files, three author-source readbacks, three native statement snapshots, this ledger, and the exact project/skill sources listed above. OUTPUT_HASHES.sha256 additionally binds the final report and both source-ledger files. Hashes establish file identity, not theorem validity. No mathematical computation was performed.
