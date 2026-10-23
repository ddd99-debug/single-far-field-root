**Reading and download ledger — sub69 / humanparallel12 — 23 October 2026 UTC.**

Scope: one bounded advice-only primary-literature audit. No proof submission, fact verification, mathematical computation, new actors, Goal/model/account changes, private worker records, protected/frozen archives, other projects, or outward messages. Public literature retrieval and document/hash operations only. New papers are under this project's `literature/papers/`; report and ledger are in this helper's home. No truth-store, global-memory, route-board or survey edits were made.

**Assignment/context read.** Project `PROBLEM.md`; current opening of `OPERATOR.md` and `expert_guidance/GUIDANCE.md`; activation `PARALLEL12_COMMON.md`, `TASK_closureadjoint_actual_target.md`, `RUNGE_PRICE_ADVICE.md`, `REAL_SHAPE_CONTROL_LITERATURE_ADVICE.md`; pinned `PHAROS_LONG_TERM_TASK.md` in full, especially §4.2. `literature/SURVEY.md` was read in sections for existing work. Supplementary selected reading: pinned `MATHEMATICAL_DIAGNOSTICS.md` §§1,5; current activation `INTERFACE.md` opening; existing literature notes `N_complex_frequency_passivity_20261021.md`, `N_fixed_plane_shape_transversality_sources_20261021.md`, and selected portions of `N_directional_adjoint_budget_sources_20261021.md`. No independent `fact_get`/verification was performed; IDs appearing in these inputs are not certified by this report. The prior-work skill was read and applied only to this narrow audit, subject to the explicit bounded assignment.

**A. Bui-Thanh–Ghattas.** *Analysis of the Hessian for inverse scattering problems: I. Inverse shape scattering of acoustic waves*, *Inverse Problems* 28 (2012), 055001, 32 printed pages; published 4 April 2012; DOI [10.1088/0266-5611/28/5/055001](https://doi.org/10.1088/0266-5611/28/5/055001).

- Download: [author-hosted published PDF](https://users.oden.utexas.edu/~tanbui/PublishedPapers/CompactI.pdf), saved as `literature/papers/BuiThanh_Ghattas_2012_Hessian_I_published.pdf`; includes a download cover before the article.
- Read: §§2–3 setup; §4 through equations (9)–(13); Proposition 1 and Theorems 2–3 with proofs, pp.10–11; separated-observation smoothing argument/Lemma 4 and Theorem 4, pp.12–13; three-dimensional appendix setup/formulas, pp.30–31. Did not audit the entire Hessian decomposition, eigenanalysis or numerical sections.
- Regularity scope: Theorems 2–3 assume \(\alpha\in(0,1]\), \(\Gamma_s\in C^{m+1,\alpha}\) for integer \(m\ge1\), and \(C^2\) for \(m=0\). Theorem 4 treats a bilinear form on \(C^{m+1,\alpha}(\Gamma_s)\times C^{m+1,\alpha}(\Gamma_s)\), under the paper's observation setup. The observation weight has compact support in the exterior; continuous-surface and point observations are treated. No assertion about the master mixed observation norm is imported.
- Supplementary download: [ICES report 11-20, June 2011](https://www.oden.utexas.edu/media/reports/2011/1120.pdf), saved as `BuiThanh_Ghattas_2011_shape_hessian_report.pdf`. Cover/search screening only; the published paper, not this report, carries the advice. No proof equivalence between versions is asserted.

**B. Wapenaar–Douma.** *A unified optical theorem for scalar and vectorial wave fields*, *Journal of the Acoustical Society of America* 131(5) (May 2012), 3611–3626; accepted 21 March 2012; DOI [10.1121/1.3701880](https://doi.org/10.1121/1.3701880).

- Download: [author-hosted published PDF](https://www.keeswapenaar.nl/4_Journals/J.Acoust.Soc.Am/Jasa_12.pdf), saved as `literature/papers/Wapenaar_Douma_2012_published.pdf`.
- Read: introduction; §§II–V, including equations (8)–(11), (19)–(20), the four-term decomposition (22)–(34), and derivation (35)–(50); scalar specialization (51)–(59); selected acoustic Appendix A.1 definitions. Remaining vectorial specializations and Appendix C were not audited. Two-column text extraction occasionally garbles symbols; the report deliberately does not transplant normalization constants.

**C. Busch–Liimatainen–Uhlmann.** *Density of Products of Solutions and the Linearized Calderón Problem in an Analytic Background*, [arXiv:2610.19288v1](https://arxiv.org/abs/2610.19288v1), submission 13 October 2026 23:06:25 UTC; only v1 listed when checked. PDF title date is 15 October; HTML title date is 13 October. The version identifier and hash disambiguate the object.

- Download: [v1 PDF](https://arxiv.org/pdf/2610.19288v1), saved as `literature/papers/2610.19288v1.pdf`; checked [v1 HTML](https://arxiv.org/html/2610.19288v1) for Theorem 1.1's conjugation and hypotheses.
- Read: introductory setup/Theorems 1.1–1.3; Proposition 2.1 and proof; Corollary 2.5 and proof; Corollary 3.8 and its short proof; §3.3's proofs of Theorems 1.1/1.4; Theorem C.5 and Remark C.6 statements. Did not audit the complete intermediate analytic-FIO argument, §4, or Appendix C proofs. This is a mechanism/hypothesis audit of a preprint, not independent certification of its main theorem.

**SHA-256 manifest.** Paths below are relative to the project root; text files are `pdftotext -layout` derivatives, not separate versions.

```text
663bc035841a78bbd0e0a0a2923213d3a88a08ca2904b4a78ee01c38049c1aff  literature/papers/BuiThanh_Ghattas_2012_Hessian_I_published.pdf
19263c5c6f650897decc97aa9560e0d67346c99bd757cf68d12d5aa6a07573d1  literature/papers/BuiThanh_Ghattas_2012_Hessian_I_published.txt
b133abc49398d4b47d8adb1d5d778d9d51b5eae3549b4272d7b01cbfab9a9027  literature/papers/BuiThanh_Ghattas_2011_shape_hessian_report.pdf
7bbc3b19126c0573b2bb9aa619aec96108f2000955744a68c933cc0eda41c2fa  literature/papers/Wapenaar_Douma_2012_published.pdf
802f1f3c6a6379485f15624545c0e4c5e80cc919768b4954227e6b5d21acc6c8  literature/papers/Wapenaar_Douma_2012_published.txt
79091614a197db6d8171c805d49a188776c1a2fe482e070962b42e5d4a7ea447  literature/papers/2610.19288v1.pdf
5b0c6e901968da52df470ee2ab325101ca21da1421054c12596af482bba1aa83  literature/papers/2610.19288v1.txt
```

**Search ledger.** Web/arXiv discovery used varied terminology rather than a single title search. Representative exact query strings from the audit:

```text
sound soft obstacle shape derivative real adjoint far field stationarity single incident plane wave
arxiv shape optimization acoustic scattering stationary points normal derivatives real part adjoint
"sound-soft" "stationary" "adjoint" shape
"sound soft" "stationary points" inverse scattering
"scattering amplitude" "unitarity" "shape derivative"
sound soft "optimization" "optimality conditions" scattering
"shape derivative" "Cauchy" "products" acoustic scattering real
"sound-soft" "orthogonal" "shape derivative" real
"inverse scattering" "no spurious" stationary
"far field" "real linear" range shape
"real" "scattering amplitude" "surjectivity" fixed energy
"acoustic" "generalized optical theorem" obstacles
"The reciprocity theorem for the scattered field is the progenitor" pdf
"Shape Hessian Analysis for Inverse Acoustic Scattering" arxiv
arxiv "normal derivatives" "shape" "scattering" "products"
arxiv "scattering" "shape" "annihilator"
arxiv "products" "normal derivatives" "dense"
arxiv "fixed solution" "linearized Calderon"
"boundary" "products of solutions" "fixed frequency" "completeness"
arxiv completeness products harmonic functions partial data linearized Calderon problem Dos Santos Ferreira Kenig Sjostrand Uhlmann
```

Exact-title/correction searches were also made for the three carrying papers; no relevant correction surfaced in those limited searches. This is not a comprehensive correction registry check. Two `search_arxiv_theorems` requests targeted (i) fixed-single-incidence real adjoint normal products and (ii) sound-soft stationarity; no usable target theorem was identified. Responses included irrelevant results and truncated display, so neither search is represented as an exhaustive theorem inventory.

**Other screening and access limits.** Feijóo–Oberai–Pinsky, *An application of shape optimization to inverse acoustic scattering*, *Inverse Problems* 20 (2004), 199–228, DOI 10.1088/0266-5611/20/1/012: primary indexed excerpts of adjoint formulas were inspected; two ETH PDF paths returned 404 and no paper PDF was saved. Kress–Päivärinta, *On the Far Field in Obstacle Scattering*, DOI 10.1137/S0036139997332257: publisher abstract/search screening only, no accessible full text obtained here; no theorem borrowed. Dos Santos Ferreira–Kenig–Sjöstrand–Uhlmann, arXiv:0905.0530v1: abstract/theorem-introduction screening only, superseded for this audit by C. Douma–Vasconcelos–Snieder (2011), DOI 10.1121/1.3569728: abstract/excerpt screening only, superseded by B. Electromagnetic dielectric and Robin-halfspace hits were screened out for operator/data mismatch, not treated as evidence against the target.

Existing Harbrecht–Hohage, Chesnel and Ruland–Salo discussions were read as prior advice and not repackaged as new method cards. Existing complex-frequency/passivity advice was used to avoid reopening that mismatched route. The deliverable's no-transfer finding is bounded by the accessible sources and scopes recorded here.
