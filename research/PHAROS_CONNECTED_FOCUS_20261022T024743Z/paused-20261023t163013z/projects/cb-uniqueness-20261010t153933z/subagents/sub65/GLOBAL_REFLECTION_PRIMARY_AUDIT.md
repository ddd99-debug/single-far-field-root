**GLOBAL REFLECTION PRIMARY AUDIT — ADVICE_ONLY**

sub65 · 2026-10-23 · execution_backend: PHAROS. Continuation of DEEP_REFLECTION_METHOD_ADVICE, distilled by main as 1a5288a045f75c9b. This is source applicability and counterpressure, not a proof packet or an accepted fact.

**Finding.** Yu 1971 remains full-text inaccessible in this session. However, an independently retrieved primary source contains a directly relevant whole-mirror theorem: **Oleg Carleton, 1972, Lemma 2.2, printed pp.51–60**, in his UCSB dissertation, NASA-CR-135667. At the level of literature applicability, its scalar result fits the logarithmic rectangles. It supplies a concrete alternative citation and a check on the proposed continuation domain. It does not automatically prove the requested four-variable Savina kernel construction, uniform parameter estimates, or whole-circle gluing.

**Yu access outcome.** The [SIAM article](https://epubs.siam.org/doi/10.1137/0120038), *Reflection Principle for Solutions of Higher Order Elliptic Equations with Analytic Coefficients*, 20(3), 358–363 (May 1971), is still only an abstract/reference record. Its PDF URL redirected to the abstract through web access; direct PDF and ePDF requests returned HTTP 403. Crossref identifies only the publisher PDF; OpenAlex presently lists no repository full text. Those metadata are access leads, not mathematical evidence. The [institutional thesis catalogue](https://ci.nii.ac.jp/ncid/BA86749133) identifies a 1971 authorized facsimile of Yu’s Maryland 1969 PhD dissertation, vi + 37 leaves, held at Nagoya; no scan was obtained. Maryland’s public search yielded an empty response. No authentication, purchase, account change, or contact was attempted. No theorem number, omitted hypothesis, or proof is attributed to Yu. Failure to obtain it says nothing about whether the result exists.

**The retrieved whole-mirror result.** [Carleton’s primary dissertation](https://ntrs.nasa.gov/api/citations/19730023750/downloads/19730023750.pdf) treats a scalar equation
\[
V_{z\zeta}+A V_z+B V_\zeta+CV=F.
\]
Lemma 2.2 assumes a simply connected domain adjacent to an open analytic arc; a single-valued, one-to-one analytic reflection function with nonzero derivative; disjoint original/reflected sides; coefficient holomorphy on the full doubled complex product; a regular solution, \(C^1\) through the arc; and analytic linear boundary data with both first-derivative coefficients nonzero. It extends the original solution throughout the reflected domain and complexifies it on the doubled product. The p.60 remark includes Dirichlet data. Definitions 0.1/1.1/2.2 and the standing rectifiable-Jordan-domain convention matter. The proof uses Theorem 1.2’s Riemann representation and one-variable Volterra resolvents, equations (2.25)–(2.26). The underlying global Riemann-function assertion is credited to Vekua; Carleton does not reprove that entire dependency. His higher-order distinct-characteristics assumptions belong to the later system theorem, not this scalar lemma.

**Applicability map — my assessment, for worker verification.** Keep the prior advice’s notation
\[
L=\log(7/4),\quad
\widehat C(\alpha,\beta)=64e^{\alpha+\beta}
\left[\frac14+\frac1{4(64+8e^\alpha+8e^\beta)^2}\right].
\]
Rotate the logarithmic coordinates by \(z=-i\alpha\), \(\zeta=i\beta\). On the physical slice, \(z=\theta-it\), \(\zeta=\bar z\). The complexified boundary \(\beta=-\alpha\) becomes \(z=\zeta\); its physical slice is the real axis. The equation has \(A=B=F=0\) and \(C(z,\zeta)=\widehat C(iz,-i\zeta)\).

For a bounded angular interval \(I\), take \(\Omega=I+i(-L,0)\), its real-axis segment \(K\), and the double \(E=I+i(-L,L)\). These rectangles satisfy the geometric requirements; Carleton’s analytic reflection function is \(G(z)=z\). On \(E\times E\), the denominator has modulus greater than 36. Thus the full coefficient product required by the theorem is available, not merely its physical diagonal. The potential remains variable.

The actual exterior field supplies the solution on \(\Omega\). Its paid boundary germ supplies the regularity at \(K\), and its zero Dirichlet trace supplies the boundary condition. There is also a direct way to use the lemma’s main first-order case: differentiating the zero trace tangentially gives \(V_z+V_\zeta=0\), so choose \(A_0=B_0=1\), \(C_0=F_0=0\). This is an applicability observation, not a replacement construction.

Apply the source separately to the real and imaginary parts. This avoids silently using p.59’s conjugation shortcut for a complex-valued solution: its cited Theorem 1.1 explicitly assumes a real-valued solution. Outgoingness is not a hypothesis of the reflection theorem. Identification comes from using the actual exterior field and preserving it on the original open domain, not from choosing a fresh analytic density or imposing an interior radiation condition.

**What remains unpaid for closuredeep.** The literature result supports continuation of the fixed field on each doubled rectangle. The worker’s actual task additionally needs:

1. A common integration domain for ordinary Riemann data and both reflected Cauchy–Goursat kernels, including complex neighborhoods of every source parameter. Pointwise existence for each source does not imply a common neighborhood or uniform derivative bounds.
2. A convergent lifted Volterra construction, boundary/characteristic corner compatibility, and identification with Savina’s local kernels. Carleton’s theorem does not identify its auxiliary functions with \(V_1,V_2\).
3. Overlap uniqueness against the same exterior germ and compatibility under \((\alpha,\beta)\mapsto(\alpha+2\pi i,\beta-2\pi i)\). Convex charts do not themselves prove the physical field descends to the circle.
4. A finite cover with positive margins around the required depth \(\log(400/237)<L\), derivative control there, and the gauge/rotation/gluing step producing the original three-dimensional field. The fixed compact corridor may have finite bounds without furnishing any priced physical correction.

These are more precise obligations than “the coefficients have no poles.” They also explain why local Savina convergence and the multivalued continuation discussion in §4.5 do not, alone, deliver the consumer’s single global branch.

**Moving-endpoint counterpressure.** In the zero-first-order specialization, the lifted form of Savina (4.38) has the structural term
\[
\int_{-\alpha}^{\beta}d\tau\int_{-\beta_0}^{\alpha}\mu(s,\tau)\,ds.
\]
The lower endpoint must remain \(-\alpha\) during differentiation and iteration. For this displayed term, differentiating first in \(\beta\), then \(\alpha\), gives \(\mu(\alpha,\beta)\); a spurious extra term in the mixed principal derivative is not a genuine obstruction. Other first derivatives do contain moving-boundary terms and must be estimated.

The real danger is claiming the ordinary rectangular Goursat \((n!)^{-2}\) estimate without checking the iteration geometry: the second-coordinate lower limit moves with the first coordinate. Ask the worker to exhibit its actual nested-order majorant and invariant chart. One controlled ordering may suffice; this audit does not establish the estimate. Likewise, substituting the old density unchanged through the logarithmic map can miss Jacobian factors. The transformed integral equation must be derived in the new variables.

Logarithms in the reflected fundamental solution can be multivalued even when the resulting field is single-valued. Closedness of a Green form gives only the path invariance justified by the chosen domain and homotopy. The relevant descent is the physical simultaneous deck transformation; independent auxiliary windings need not be equated. I found no source-based counterexample to the proposed lifted construction.

**Other primary-source boundary.** [Persson 1969, §4, pp.95–97](https://www.numdam.org/item/ASNSP_1969_3_23_1_87_0.pdf), proves a global Goursat result for entire coefficients/data, constant coefficients in terms of maximal order, and a strict weighted derivative-order condition. Its proof uses derivative majorants and induction. Our coefficient is holomorphic on a strip product, with poles elsewhere; it is not entire. Therefore this theorem is not an immediate black box for the moving-endpoint problem. Yu 1972 and Lewy 1959 remained inaccessible through the official routes tried. Their existence and Carleton’s attribution are useful leads, not substitutes for reading their proofs.

**Action for the worker.** Read Carleton Lemma 2.2 plus the specified definitions and representation dependencies before spending effort on another abstract-only citation. It offers a concrete whole-mirror applicability check and potentially an alternative external theorem to submit through the normal verifier. Continue the assigned parametric Savina construction with explicit iteration ordering, source margins, actual-germ matching, and physical deck compatibility. This audit establishes neither that construction nor the project target.

---

**Exact read/access ledger — outside the 1800-word main-text limit**

All paths below are within this same project. Downloads, metadata, extraction, and document-page renderings were confined to `../../literature/papers/`. No worker-private files or other projects were read. Primary text is paraphrased above; no full source reproduction is included in this report.

| Source/version | Actual reading and outcome |
|---|---|
| [PROBLEM.md](../../PROBLEM.md), [OPERATOR.md](../../OPERATOR.md) | Problem complete 74 lines; operator controlling opening 1–40 separately reread. Initial combined output truncated later historical operator material; no complete operator-file read claimed. |
| [DEEP_REFLECTION_METHOD_ADVICE.md](DEEP_REFLECTION_METHOD_ADVICE.md) | Complete 121 lines, including its earlier read ledger. Its native fact references are inherited context, not fresh fact-graph checks in this assignment. |
| [GUIDANCE.md](../../expert_guidance/GUIDANCE.md) | Targeted do-not-cite matches, and lines 370–386. |
| [prior-work skill](/home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md) | Complete. Only narrow primary retrieval/version/applicability discipline applied; no delegated actors or store updates. |
| [Carleton PDF](../../literature/papers/NASA_19730023750_Reflection.pdf), [text](../../literature/papers/NASA_19730023750_Reflection.txt) | Exact June 1972 dissertation, NASA-CR-135667 / NTRS 19730023750. Text 1–1880: front matter, introduction, complete Chapter I pp.5–29 (Definitions 1.1/1.2, Lemma 1.1, Theorems 1.1/1.2, corollary and proofs), Chapter II geometric definitions pp.30–34. Text 2620–3172: preceding lemma tail, complete Lemma 2.2 and proof pp.51–60, Dirichlet remark. References 3800–3821. All page images pp.51–60 additionally read, restoring formulas and bars lost in OCR, including the complete Volterra proof. Higher-order system theorem not read or invoked. Vekua book not directly obtained. |
| [Persson PDF](../../literature/papers/Persson_1969_Linear_Goursat.pdf), [text](../../literature/papers/Persson_1969_Linear_Goursat.txt) | Published 1969, Ann. Scuola Norm. Sup. Pisa (3)23(1), 87–98; Numdam ASNSP_1969_3_23_1_87_0. Browser extraction inspected introduction and theorem context; equations were incomplete in OCR. Exact page images pp.95–97 read for the complete theorem and its proof. Supporting technical lemmas not fully audited; theorem screened out on the entire-function hypothesis. |
| [Savina existing exact v1](../../literature/papers/1009.1262v1.txt) | No repeated full survey. This turn read 220–330, 370–435, 873–930, 995–1057; incidental 1070–1184 also displayed/read. Focus: operator/Riemann normalization, Theorem 3.1 opening, (4.37)–(4.38), local cylindrical existence versus multivalued continuation. Prior full-paper read remains documented separately. |
| [Melenk existing 97-07](../../literature/papers/Melenk_1997_07_Bergman_Vekua.txt) | Only 1170–1220 freshly reread, §3.1 opening. No new theorem imported. |
| Yu 1971 SIAM | Full publisher abstract/reference record read, not the article. Browser `/doi/pdf/10.1137/0120038` redirects to `/doi/abs/10.1137/0120038?journalCode=smjmap`. Direct PDF/ePDF: curl error 22, HTTP 403; PDF headers specifically say `cf-mitigated: challenge`. Browser `/doi/full/10.1137/0120038`: inaccessible. Exact headers retained as `sub65_Yu1971_SIAM_pdf.headers`, `sub65_Yu1971_SIAM_epdf.headers`; no successful PDF. |
| Yu 1971 metadata/institutional search | Crossref JSON and OpenAlex JSON retained as `sub65_Yu1971_Crossref.json`, `sub65_Yu1971_OpenAlex.json`; relevant fields read. Semantic Scholar API returned HTTP 429, no metadata file. CiNii NCID BA86749133 catalogue text read via search; direct open cache miss. UMD `https://drum.lib.umd.edu/search?query=Reflection%20principle%20Yu`: browser inaccessible; curl returned success with an empty file, retained as `sub65_UMD_Yu_search.html`. No dissertation text obtained. Utah bibliography entry `Yu:1971:RPS`, lines 15576–15601, read; gives citation/JSTOR provenance but no article URL. Bibliography retained. |
| Yu 1972 official retrieval | DOI 10.1090/S0002-9947-1972-0293110-0. AMS `/journals/tran/1972-164-00/…/S0002-9947-1972-0293110-0.pdf` and `/tran/1972-164-00/…` both HTTP 403. Headers and OpenAlex metadata retained. Metadata identifies JSTOR 1995992; its public landing page returned only a tag-manager shell. No theorem/proof read. |
| Lewy 1959 official retrieval | DOI 10.1090/S0002-9904-1959-10270-6. AMS `/journals/bull/1959-65-02/…` (www and bare host): HTTP 403; browser short `/bull/…` inaccessible. OpenAlex identified legitimate Euclid id 1183523033. Euclid modern `.pdf`, `.full`, old `/download/pdf_1/euclid.bams/1183523033`, and www download route returned Incapsula HTML/access failures, not PDF. Responses/headers retained under `sub65_Lewy1959_*`; the false `.pdf` was renamed `sub65_Lewy1959_Euclid_access_failure.html`. A noninstitutional OCR mirror surfaced in search but was not used to certify Lewy’s theorem. |
| Search-only scope | Exact Yu title/DOI/author variants; Maryland thesis; institutional/JSTOR routes; variable-coefficient whole-mirror reflection; analytic Goursat domains; Lewy and Carleton. Müller 2002, Sloss 1968, and Yu 1973/1974 records were locators only. An initially guessed JSTOR 2099859 resolved to an unrelated title and was discarded. Narrow correction searches for Yu, Carleton, Persson found no relevant correction; no absence claim. |

Documentary SHA-256 bindings:

- Carleton PDF: `9303600a23ec836f8f190d03293a11fdcae47b5d53b6946d4054ab3457c041e1`.
- Carleton extracted text: `d47097253fb879232d94f81cfa53616b9b319680d572bd61de0dd3ab84e9e523`.
- Persson PDF: `92d4999e127104a3aaf291e02dccbdfe1bb40d953e844aa3993cebce6dfcd486`.
- Persson extracted text: `b28f68ac3b93fb64302b434e3de1a2d5b067a033d1e4916f6bc8351f51259299`.

Only this home report and the listed literature/access artifacts were written. PDF extraction/rendering was documentary reading, not mathematical computation. No new actors, gate, computation, private-worker access, frozen/protected mutation, other-project access, Goal/model/account action, outward message, or publication. Bounded ADVICE_ONLY return.
