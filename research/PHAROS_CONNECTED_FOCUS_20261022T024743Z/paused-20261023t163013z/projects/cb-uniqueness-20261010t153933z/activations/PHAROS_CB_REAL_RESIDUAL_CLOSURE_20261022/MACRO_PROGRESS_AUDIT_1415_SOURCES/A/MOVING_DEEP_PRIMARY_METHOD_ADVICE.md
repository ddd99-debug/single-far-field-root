**ADVICE_ONLY — sub65 — 2026-10-23 — execution_backend: PHAROS**

**Finite angular support alone does not give a common parameter radius. A useful replacement for the coarse reflected bound is a mode-scaled analytic Cauchy estimate.** It gives exponential growth in |m| conditional on an explicit meridional analyticity budget. The remaining nonlinear obligation is a geometric-in-Taylor-order bound for the actual Cauchy data in that budget. I found no checked primary theorem that supplies this obligation automatically for ac6.

Native b0d83d237e1e7fff now supplies the actual fixed torus field on all G_C_(237/(50k)). Its historical AUTHOR header does not override its accepted status. Native ac6edaca56e3ddfa fixes a nonzero real, half-turn-odd trigonometric polynomial f, chosen from the actual response, and the complete normal graph B_a. Its finite Fourier order is fixed but not numerically specified. Neither acceptance supplies the moving deep family. R46's conditional HW input is consequently available at its exact domain; K0 is a separate question.

**The actual Taylor hierarchy.** Write u_n=(∂_a^n U_(B_a))|_0/n! in Eulerian coordinates. With the original normal held fixed along each normal line, its boundary recursion is
\[
g_n:=u_n|_\Sigma
=-\sum_{\ell=1}^n\frac{f^\ell}{\ell!}
                 \partial_\nu^\ell u_{n-\ell}|_\Sigma,\qquad
u_n=E_B^+g_n\quad(n\ge1).
\]
In particular g_1=−fq_0 and ∂_νu_n=Λ_Bg_n: these are nonzero Dirichlet data and the actual outgoing derivative. This all-order recursion still requires justification from the actual parameter family; the first derivative is accepted in 9c6765dbbdd8695f.

Let M be the largest azimuthal frequency of this fixed f. Rotation invariance of the reference operator gives the useful inductive support bound |m|≤nM. It does **not** give finite meridional Fourier support: q_0 has no established finite θ cutoff, and the variable meridional coefficients do not preserve such a cutoff. Nor does it bound amplitudes.

**A precise primary method.** Grenier–Nguyen, arXiv:1912.00896v1, Lemma 1.1 and Theorem 2.1, use the Fourier norm
\[
\|h\|_\sigma=\sum_{\ell\in\mathbb Z}e^{\sigma|\ell|}|\widehat h_\ell|.
\]
The lemma controls products and differentiations. The theorem assumes a generator bound (2.2) for its first-order evolution and initial data of finite generator norm at a positive radius; the proof spends that radius along characteristics. It does not assert arbitrary-depth continuation. [Primary paper, §§1–2](https://arxiv.org/pdf/1912.00896v1).

Here is my application-level estimate to verify, not a quoted torus theorem. In b0's dimensionless coordinates, the m-mode after gauging satisfies
\[
v_{XX}+v_{YY}+
 \left(1+\frac{1/4-m^2}{(32+X)^2}\right)v=0.
\]
For its logarithmic pullback F_m,
\[
F_{tt}+F_{\theta\theta}+Q_mF=0,\quad
Q_m=64e^{2t}
 \left[1+\frac{1/4-m^2}{(32+8e^t\cos\theta)^2}\right].
\]
The scalar potential is retained. Set s=−t, μ=1+|m|, and
\[
\mathcal N_m(s,\sigma)=
 \|F_t\|_\sigma+\|F_\theta\|_\sigma+\mu\|F\|_\sigma.
\]
On a fixed coefficient strip with \(\|Q_m\|_\sigma\le C\mu^2\), rewriting this as a first-order system and using the generator product inequalities gives the candidate estimate
\[
D_s^+\mathcal N_m\le\partial_\sigma\mathcal N_m+C\mu\mathcal N_m,
\qquad
\mathcal N_m(s,\sigma_0-s)
 \le e^{C\mu s}\mathcal N_m(0,\sigma_0).                 \tag{A}
\]
Thus scaling before estimation replaces m² growth by |m| growth. Galerkin/analytic-scale existence, passage to limits, and matching to the actual exterior germ must accompany its use.

For b=19/(4k), the depth is T_b=log(32/19). To cover a complete neighborhood of that housing, choose T>T_b and require **σ_0>T**, with positive remaining margins. The coefficient strip itself is available whenever a slightly larger strip satisfies 8 cosh(σ)<32. The unpaid issue is the data, not a coefficient pole. b0's qualitative complex neighborhood does not assert this width for the moving Cauchy data. Merely chaining shallow collars cannot restore spent width.

The ordinary kernel in b0 has a two-factorial majorant: replacing its coarse exponential by
\(\sum_r A_m^r/(r!)^2\le e^{2\sqrt{A_m}}\), with \(A_m=O(1+m^2)\), already has the right growth. Its reflected one-factorial estimate does not inherit this improvement. Estimate (A) is an alternative, with an explicit additional data requirement.

**The exact summability target.** Let D_(n,m) be the actual initial norm in (A), including both gauged traces and the θ derivative. A sufficient nonlinear estimate is
\[
\sum_{|m|\le nM}D_{n,m}\le C B^n
\quad\text{on one fixed strip }\sigma_0>T.              \tag{B}
\]
Then one application of (A) costs at most \(e^{C(1+nM)T}\); the summed coefficients have geometric growth, giving a positive radius below \(B^{-1}e^{-CMT}\) and the actual exterior inverse's parameter radius. Fixed polynomial mode factors do not change that root radius. Use a base norm on a slightly larger fixed deep open set: elliptic interior estimates then control spatial derivatives, and a strict parameter shrink gives bounds \(C_\ell j!(R-r)^{-j}\) for \(\partial_a^j W_a\) in C^\ell on one housing neighborhood, uniformly for |a|≤r<R.

More generally, for continuation costs E_m and actual data bounds D_(n,m), the sufficient root-test condition is
\[
\limsup_{n\to\infty}
 \left(\sum_{|m|\le nM}E_mD_{n,m}\right)^{1/n}<\infty.   \tag{C}
\]
The exact necessary-and-sufficient criterion for the Taylor method is finite root growth of the **continued coefficients themselves** in a fixed Banach norm; (C) is a sufficient envelope. An \(e^{Cm^2}\) envelope with merely geometric data does not establish it. Failure of that envelope says nothing about singularities of the actual fields. Also, paying \(e^{CnM}\) anew at each recursive stage can accumulate \(e^{O(n^2)}\); an all-order majorant must avoid that loss.

**Nonzero data and actual inverse.** Carleton's 1972 Lemma 2.2 and p.60 Dirichlet remark allow nonzero boundary data, but require those data and coefficients holomorphic on the full doubled product. The original domain must satisfy the simply connected Jordan/adjacency conventions; reflection is injective, analytic, nondegenerate, and exchanges disjoint sides; the original solution is regular and C¹ through the arc. This is a possible per-mode alternative. It supplies no stated uniform m or shape-order estimate. One cannot use the homogeneous Savina formula on g_n without accounting for the added data or forcing. [Primary dissertation, pp.51–60](https://ntrs.nasa.gov/api/citations/19730023750/downloads/19730023750.pdf).

For the parameter family, ac6's complete fixed-domain weak operator, unchanged plane load and full spherical outgoing DtN provide the correct starting point. Complexify its matrix coefficients algebraically and prove
\(\|A_0^{-1}(A(a)-A_0)\|<q<1\)
on a disk. Its Neumann inverse then identifies the real restriction with the actual U_(B_a). This gives exterior parameter control; it does **not** itself give (B), especially the analytic-strip norm of Λ_Bg_n. No analytic boundedness of that inverse in the required stronger spaces has been verified here.

Nicholls–Reitich's published 2003 Theorem 3 supplies a useful model of the required joint majorant: for their flattened periodic Laplace strip, analytic profile and nonzero analytic Dirichlet data satisfying (42) imply geometric parameter growth and factorial spatial bounds (43), with independent positive widths. Its specified setting is f_0=0, a bottom Neumann condition and periodicity. The proof uses differentiated elliptic estimates and coupled inductions. It is not a deep toroidal outgoing theorem. [Primary paper, pp.125–133](https://homepages.math.uic.edu/~nicholls/papers/Final/dnopade.nm.pdf).

**Recommended bounded target:** establish (B) for the actual ac6 hierarchy, or directly a joint geometric/factorial majorant on a fixed deep neighborhood. N56's AUTHOR complex-parameter argument pays only its chosen shallow collar. After a successful deep estimate, verify C_b⊂⊂B_a, match on a common exterior open set and glue around both angular periods; recover all G_C_b using the already actual exterior. This neither transports W_0 as a physical field nor proves K0 accessibility, source prices, or nonlinear closure.

---

**Complete read/native/source binding ledger — outside the synthesis word limit**

Reader throughout this invocation: **sub65**. No primary-reading credit is transferred to main. The user's report that main received the prior complete R46 report/ledger is preserved; it is not a claim of a new main primary read. This assignment did not repeat that whole audit or reopen its conditional-scope disposition.

Path conventions:

- P = /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z
- H = P/subagents/sub65
- A = P/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022
- L = P/literature/papers
- R = H/MOVING_DEEP_READBACK

All line numbers concern the saved/current text files. Retrieval, hashing, a search match, and reading another reader's ledger are distinguished from substantive reading. Truncated displays are credited only where bounded rereads restored the stated range.

| Direction/context source | Actual fresh read |
|---|---|
| User's current two-part assignment | Complete. ADVICE_ONLY bounded return, no actor/gate/Goal changes, fixed physics/masterX/full walls, new moving-deep question; no K0 duplication. |
| P/PROBLEM.md | Complete 74 lines. No edit or reinterpretation of the fixed target. |
| P/OPERATOR.md | Controlling opening 1–70 separately read. Earlier whole-file display truncated historical material; no complete-file claim. |
| P/expert_guidance/GUIDANCE.md | Opening 1–60, 376–395, and targeted citation/current-task matches. No complete historical-file claim. |
| A/TASK_closuredeep_moving_outer_domain.md | Entire task. Current accepted b0/ac6 scope and division from R47 observed. |
| A/PARALLEL12_COMMON.md | Entire common contract. Older fact roster read as dated context, not as overriding new acceptances. |
| P/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md | Complete 1–251, using 1–90, 91–240 and final 15 lines. |
| /home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md | Entire. Applied only narrow search, primary reading, version and applicability discipline; no allocation/store workflow. |
| H/GLOBAL_REFLECTION_PRIMARY_AUDIT.md | Entire 81 lines in a separate untruncated display. Advice/history; underlying past reads not inherited as fresh reads. |
| H/DEEP_REFLECTION_METHOD_ADVICE.md | Substantive 1–90 reread in bounded displays. Earlier full ledger visible as historical context; no fresh Savina whole-paper read. |
| H/CARLETON_SCALAR_DEPENDENCY_ADVICE.md | Entire 36-line note across displays; its corrected citation scope retained. Primary rereads separately listed below. |
| A/N56_P1_PARAMETER_APPLICATION_ADVICE.md | Entire 79-line advice, including its ledger. This is sub67's advice about AUTHOR N56, not a newly read N56 proof or CDN source. |
| A/N56_CORRELATED_SOURCE_FINAL_WHOLE_ADVICE.md | Relevant application opening 1–24 separately restored; 25–90 also displayed. No complete 146-line read or fresh N56 native retrieval claimed. |
| A/DEEP_MAIN_NATIVE_BINDING.json; A/R30_MAIN_NATIVE_BINDING.json | Entire documentary bindings. No worker source/payload/private-memory path named inside them was followed. |
| Filesystem indexes and rg matches | Locators only. No other project, worker-local memory, or worker private result tree was read. |

**Native reads and scope.** Fresh pinned-default fact_get(with_proof=true) succeeded for b0d83d237e1e7fff, ac6edaca56e3ddfa and 9c6765dbbdd8695f. Parsed complete native returns are preserved in R; Markdown S/P copies add exactly one terminal LF. Acceptance comes from the fact graph, not the historical headers embedded in its payload. This is not a new verification.

| Native object | Actual substantive reading; binding |
|---|---|
| b0d83d237e1e7fff | Entire S. P §§1–3, lines 1–222, and §§6–7, 293–396: original reduction, ordinary/reflected estimates, exterior-only formula and complex margin. Rest fetched, not claimed freshly read. Native S/P character lengths 6125/24539; predecessors exactly be009316fe50f7a8, edce6d1507222d53. |
| ac6edaca56e3ddfa | S lines 1–145: physical setup, actual polynomial selection, normal graph, full inverse and response scope. P 302–448: actual profile construction and complete fixed-domain inverse. Remaining S/P fetched, not a fresh whole read. |
| 9c6765dbbdd8695f | Entire S displayed; P 169–337: complete outgoing inverse, arbitrary trace lifting, actual derivative and scalar normal convention. Other proof hits were locators; remaining proof fetched only. |
| GM 7e83ffd78bbf6e35 | Fresh entire entry. Main's documentary acceptance/binding receipt, author main_agent, kind conclusion, fact_id null. Reports b0 gate run 20261023T100423Z_d460c2454b59, correct/0 critical/0 gaps. Its main-reading scope explicitly excludes a new entire-P read; that limit is preserved. |
| GM method search | Query “deep continuation analytic reflection Savina Fourier”, four results. R44 d1c2c6b5a40b0949, R1 07808d3d706fe2aa, R2 387fe9b723831e96 were search context, not new facts or fresh entire evidence reads. Verification-entry hit 226e572ae98f60e2 was a locator; its terminal evidence was not independently fetched. |
| Access errors | Four explicit-project calls with project name and four with absolute project path returned “Error executing tool”. Pinned-default calls then succeeded. No absent-fact inference, service repair, private configuration read, or state change. |

Independent raw-string SHA-256 checks:

- b0 native S: 1e1556e523a3503d4907258150341f5ffd048977c429256313187da05a2e74a5
- b0 native P: 08484d19d7a8c5d5bc45beb575605729223db25821bfb3ce12c0b542e194e2a1
- ac6 native S: 06ff63764bc2462712ab1e96b7eaee9044199902ba23bebb8b100a21ae5c13d6
- ac6 native P: 28833ee95e6c47bc682feb4ab2f646a9d8a8a7c641148310f462ba534d3a99a2

The added-LF b0 S/P hashes equal the submitted hashes recorded in DEEP_MAIN_NATIVE_BINDING.json:

- d460c2454b59036d1ff5367d9d0dea6cb1c491593de07d6976db0e4f334cb69a
- d093746f149784a0c3e966e578723ad422e94bdaeebe92d788c951750f314e8c

The added-LF ac6 S/P hashes equal R30_MAIN_NATIVE_BINDING.json:

- 438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576
- f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661

The complete saved native JSON checksums, 9c S/P checksums, source checksums and current-direction bindings are in [the companion manifest](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub65/MOVING_DEEP_READBACK/CHECKSUMS.sha256). A second fresh native retrieval left both b0/ac6 S, P and ordered predecessors exactly unchanged; [the comparison receipt](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub65/MOVING_DEEP_READBACK/FRESH_RETURN_COMPARISON.json) grants no additional proof-reading credit.

**Primary sources: exact read and source binding.** New downloads and their single text extraction are in L. Existing Carleton/Savina/Melenk files were not overwritten or re-extracted.

| Primary source and version | Exact fresh reading; applicability boundary |
|---|---|
| Grenier–Nguyen, Generator functions and their applications, arXiv:1912.00896v1, submitted 2 December 2019 | L/Grenier_Nguyen_1912.00896v1.pdf and .txt. Text 1–285: complete §§1–2, Lemmas 1.1–1.2, Theorem 2.1, (2.2), full generator proof, plus §3 and §4 opening incidentally. Main use is Lemma 1.1 and first-order radius accounting, not an already proved parameter-dependent torus theorem. The source's Theorem 2.1 refers to (2.4), its approximate equation; context is (2.1). No silent correction is presented as a new theorem. |
| Grenier–Nguyen version/access check | [arXiv record](https://arxiv.org/abs/1912.00896) lists only v1. Penn State publication metadata identifies Proc. AMS Series B 8 (2021), 245–251, DOI 10.1090/bproc/91. The DOI full-text route was inaccessible, and the author blog direct open returned 502. Published text not read or silently equated to v1. |
| Nicholls–Reitich, Analytic continuation of Dirichlet-Neumann operators, published Numer. Math. 94 (2003), 107–146, DOI 10.1007/s002110200399 | L/Nicholls_Reitich_2003_DNO_Continuation.pdf/.txt, retrieved from author's institutional link. Read 1–110, 170–262, 505–775, 925–1022, 1214–1264, 1470–1557. Includes original strip/BCs, transform, Theorems 1–3, (42)–(43), Remark 1, Lemma 3 statement and proof, Theorem 3 proof. Supporting technical Lemmas 4–7 were not fully audited; no whole-paper claim. Precise quoted theorem setting is f_0=0, not a torus/exterior Helmholtz problem. |
| Nicholls–Reitich, Shape deformations in rough-surface scattering: cancellations, conditioning, and convergence, JOSA A 21 (2004), 590–605, DOI 10.1364/JOSAA.21.000590 | L/Nicholls_Reitich_2004_Shape_Cancellations.pdf/.txt, institutional author copy. Read §4 opening, text 875–949 without truncation: finite-Fourier profile, cancellation warning and geometric-growth target. Displays of 950–1199 were partly truncated, so no complete §4 proof/estimate (4.7) audit is claimed. Downloaded as a method/cancellation lead, not a toroidal theorem. |
| Carleton, June 1972 UCSB dissertation, NASA-CR-135667, NTRS 19730023750 | Existing L/NASA_19730023750_Reflection.pdf/.txt. Fresh text 401–430, 510–568, 1709–1825: adjacency/Jordan convention, fundamental product domain and stated Vekua dependency, reflection/disjointness. Text 2620–2760 and 3100–3172: complete Lemma 2.2 statement, proof opening/end and p.60 Dirichlet remark. Existing page images sub65_Carleton_p52.png and sub65_Carleton_p60.png freshly viewed to restore bars and formulas. No new whole-proof/Vekua-book read; full prior reading remains attributed to this helper's earlier reports. |
| Savina 1009.1262v1; Melenk 97-07; Vekua book | Existing report descriptions only this invocation. b0's accepted use and internal construction are relied on at their native scope. No fresh primary reading credit assigned. |
| Nirenberg 1972, DOI 10.4310/jdg/1214430643 | Exact-title search and official Project Euclid full/PDF opens returned a one-iframe page, not the article. No theorem or proof imported. |
| Other search hits | Asano/Nishida/Safonov, Bruno–Reitich survey, Millar's Rayleigh record, Melenk–Schwab singular perturbation estimates and various Goursat results were locators/search-only. None supports an asserted theorem here. No secondhand source replaces an exact primary statement. |

Primary PDF/text SHA-256 pairs:

- Grenier–Nguyen v1: a5eecbc0d1437cc8cd32678b7b7088053187f0f25bb62a9df806eda4481a15d3 / bf473ef61d1d2d724e173cd805041b154ccb234c8a4af71bec8e2ee626534a2e
- Nicholls–Reitich 2003: 6f1e9de30ef40ca163e72c3eb3d3b40a33258a15ca33b5132c04d84af1941d7b / d99bb1ce4436787f79889cee8cb69fa052cf166820eaf81802013af27bb561ac
- Nicholls–Reitich 2004: 61e1897b0a7fb0fa192ee02c6c071dbcbd48f21dd8a125d8dc1594a6e061708b / 3c0191ebe8ee117e0fcafed8778b653ffb3c509cd8c16c11e4ab597b8ea55376
- Carleton existing: 9303600a23ec836f8f190d03293a11fdcae47b5d53b6946d4054ab3457c041e1 / d47097253fb879232d94f81cfa53616b9b319680d572bd61de0dd3ab84e9e523

Search coverage: one Matlas query for analytic Cauchy problems, Banach scales, parameter dependence and exponential spectral growth returned unrelated maximal-regularity/fractional-diffusion hits and a wavenumber-regularity locator; no Matlas theorem used. Public web searches targeted abstract Cauchy–Kowalevski, Riemann/Goursat spectral growth, analytic shape Taylor series, Nicholls–Reitich cancellation/continuation, and Rayleigh continuation scope. Exact new-source titles and corrigenda were checked narrowly; no relevant correction appeared, which is not a guarantee of absence. Only public mathematical queries were sent. An erroneous arXiv link click opened the math.AP new listing; it was not read as evidence.

**Writes/preservation.** This report, new literature PDFs/texts and a literature source note, and this helper's MOVING_DEEP_READBACK records/manifest are the only intended outputs. No mathematical computation was run; downloads, extraction and hashing were documentary operations. No fact submission or truth-store write, GM write, actor/service launch, worker-private access, Goal/model/account operation, other-project access, frozen-source modification, outward message or publication occurred. One bounded ADVICE_ONLY return; the actual common deep W_a remains unproved by this audit.
