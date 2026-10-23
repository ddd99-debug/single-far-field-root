**DEEP REFLECTION METHOD — ADVICE_ONLY**

sub65 · 2026-10-23 · execution_backend: PHAROS. Bounded literature/method review following R44 and GM 7fbdcbddf5c3b795. No new theorem or continuation certificate is asserted.

**Assessment.** There is a realistic theorem-level route to the requested analytic domain. The useful new reduction is to **logarithmic meridian coordinates**, where the circle becomes a line and the reflected characteristic paths can be placed in convex complex charts. This makes the global kernel question appreciably more concrete than R44's pole-avoidance observation. Recommend one bounded worker question below. A globally single-valued reflected fundamental solution on the entire annular product is an unnecessarily strong target; a compatible lifted kernel construction producing one whole-circle physical branch is sufficient.

**The checked primary input.** Savina, arXiv:1009.1262v1, Theorem 3.1, assumes the canonical planar operator with real-analytic coefficients, a nonsingular algebraic reflecting curve, and a solution near that curve with zero Dirichlet data. Its Schwarz branches must be locally invertible. For the present zero-first-order operator, its specialization is
\[
v(P)=-v(Q)+\frac1{2i}\int_E^Q
\{(vV_X-Vv_X)\,dY-(vV_Y-Vv_Y)\,dX\},\quad Q=R(P).
\]
Here \(E\) is on the circle and \(V=V_1-V_2\). The kernels solve the adjoint Cauchy–Goursat problems, with Riemann-function trace on the complexified circle and characteristic data 1. Lemma 4.1 proves convergence near that curve. Section 4.5, equations (4.37)–(4.38), supplies the Volterra mechanism for continuation beyond the initial series; its concluding continuation statement permits multiple values. Section 4.3 explicitly explains the reflected fundamental solution's logarithmic branching. These are distinct assertions. [Primary PDF, pp.8–20](https://arxiv.org/pdf/1009.1262v1).

**Exact applicability.** Work with the original unit-plane solution, whose rotational symmetry follows from the original exterior problem. In dimensionless variables,
\[
u_{\rho\rho}+\rho^{-1}u_\rho+u_{YY}+u=0,\qquad
v=\sqrt{\rho}\,u,\quad X=\rho-32.
\]
Thus the applicable operator is precisely
\[
\Delta_{X,Y}v+\left(1+\frac1{4(32+X)^2}\right)v=0.
\]
Neither the gauging nor the subsequent conformal change makes its potential constant. The radius-8 circle is algebraic and noncharacteristic. The complex coefficient and Schwarz map are
\[
C(\zeta,\eta)=\frac14+\frac1{4(64+\zeta+\eta)^2},
\qquad S(\zeta)=64/\zeta.
\]
For source \(P=(\zeta_0,\eta_0)\), the reflected characteristic data above are \(V_1=1\) on \(\eta=64/\zeta_0\) and \(V_2=1\) on \(\zeta=64/\eta_0\); both have trace \(\mathcal R_P\) on \(\zeta\eta=64\). This is the exact kernel problem to transport, including its dependence on \(P\). Complex-valued \(v\) can be handled by linearity.

The existing accepted collar, be009316fe50f7a8, pays the initial germ and local matching. It does not pay the required numerical depth. A shell eigenvalue crossing is neither a continuation theorem nor a demonstrated singularity of this germ.

**How the global analytic obligation could be paid.** For the available local complexified germ, set
\[
L=\log(7/4),\quad
\zeta=8e^\alpha,\quad\eta=8e^\beta,\quad
F(\alpha,\beta)=v(\zeta,\eta).
\]
This notation assumes no global extension of \(F\). The proposed annulus lifts to the physical slice
\[
\alpha=t+i\theta,\quad\beta=t-i\theta,\quad |t|<L.
\]
The equation becomes
\[
F_{\alpha\beta}+\widehat C(\alpha,\beta)F=0,\qquad
\widehat C=64e^{\alpha+\beta}
\left[\frac14+\frac1{4(64+8e^\alpha+8e^\beta)^2}\right].
\]
On the product of strips \(|\Re\alpha|,|\Re\beta|<L\), the linear factor satisfies \(|64+8e^\alpha+8e^\beta|>36\). Thus the coefficient is holomorphic on that entire product; the solution is not yet known there. The lifted circle is \(\beta=-\alpha\), with inverse Schwarz map \(-\beta\); its derivative never degenerates. The physical reflection is \(t\mapsto-t\), and the real exterior strip \(0<t<L\) is already available.

This supplies a useful **domain design**, not a solved integral equation. For an angular interval, choose a convex rectangle \(D\) in the \(\alpha\)-strip and its negative \(-D\) in the \(\beta\)-strip. Include all source and radial integration points with a positive margin. In the lifted version of (4.38), the endpoints are \(-\beta_0,\alpha\) and \(-\alpha,\beta\); their straight segments stay in these rectangles. The moving lower endpoint is linear. Consequently the task is a Volterra estimate on bounded convex charts, with holomorphic coefficients and compatible data, rather than uncontrolled continuation of the original Taylor series. Iteration must establish locally uniform convergence, holomorphic source dependence, and derivative bounds on smaller charts. A factorial majorant or finitely chained Volterra construction is the appropriate mechanism; smallness of the potential is not supplied or needed as an assumed hypothesis.

The ordinary Riemann kernel has only characteristic data and should be treated first. The reflected kernels additionally contain the complexified boundary data and the moving characteristic endpoints. Proving the former alone does not prove the latter. Likewise, a closed Green form gives homotopy invariance on a valid chart, not unrestricted path independence around a hole.

The new literature lead supports this domain choice. **Yu (1971)**, *Reflection Principle for Solutions of Higher Order Elliptic Equations with Analytic Coefficients*, SIAM J. Appl. Math. 20, 358–363, states in its publisher abstract a whole-mirror continuation principle: \(D\) is simply connected with an interval \(\sigma\) of the real axis on its boundary; the coefficients \(A_k^{pq}(z,\xi)\) are holomorphic on the full product of \(D\cup\sigma\cup\bar D\), and the Dirichlet data extend holomorphically there. Its \(n=1\) operator includes a zeroth-order potential. The logarithmic-coordinate upper rectangles and their doubles have exactly the relevant geometry. **Only the primary abstract was accessible; no theorem number, extra full-text hypotheses, or proof has been checked. It is a retrieval lead, not a black-box premise.** [Publisher record](https://epubs.siam.org/doi/10.1137/0120038).

Melenk's original research report 97-07, §3.1, separately exhibits the ordinary Riemann-kernel/Volterra framework and records the Vekua product-domain hypotheses. It helps identify the analytic inputs, but its representation and approximation results do not themselves reflect the actual solution into the missing region. The Vekua book cited by Savina was not directly accessed. [Institutional source](https://www.sam.math.ethz.ch/sam_reports/counter/ct.php?file=%2Fsam_reports%2Freports_final%2Freports1997%2F1997-07_fp.pdf).

**Topology and the actual germ.** Pole-freeness of \(|\zeta|,|\eta|<14\) alone is insufficient: that bidisk includes the Schwarz pole at zero, while deleting zero leaves nontrivial loops. It does not specify an integration domain, a lift, or the periods of a continued kernel. These are real analytic/topological obligations. They are not evidence that the actual \(U_B\) has an interior singularity.

On the logarithmic cover, the physically relevant deck transformation is
\[
(\alpha,\beta)\mapsto(\alpha+2\pi i,\beta-2\pi i).
\]
The coefficient and original exterior field are invariant under it. Kernel construction on overlapping angular charts must therefore be tested for compatibility with the same exterior germ. Connected overlaps reaching the paid collar, followed by analytic uniqueness, provide a concrete route to whole-circle gluing and periodicity. Independent windings of auxiliary kernel variables need not be identified. Nor should one demand that the logarithms in the reflected fundamental solution disappear. The relevant conclusion is single-valuedness of the resulting field.

Matching the actual source is correspondingly precise. The reflection operator must act on \(\sqrt{\rho}U_B\) and its actual exterior derivatives, and agree with the accepted collar near \(s=8\). Such identification fixes the physical Cauchy data
\[
W|_{\Gamma_B}=0,\qquad
\partial_\nu W=q_B=\partial_\nu p-\Lambda_B(p|_{\Gamma_B}).
\]
There is no freedom to choose a convenient analytic density. Native edce6d1507222d53 gives \(U_B=p-S_Bq_B\) outside and \(S_Bq_B=p\) inside; the latter real-surface evaluation is the zero extension, not this branch.

**One proof-ready next question.** Can a worker establish the lifted Savina Cauchy–Goursat/Volterra construction on common charts covering \(|t|\le\log(400/237)<L\), one complete angular period and all radial reflected paths, with positive chart margins, holomorphic parameter neighborhoods, finite fixed-order derivative bounds and compatibility under the displayed deck transformation, so that applying the full reflection operator to the original exterior \(v\) gives its unique periodic continuation down through
\[
s_*=\frac{237}{50}=\frac{19}{4}-\frac1{100}\,?
\]
The consumer must explicitly obtain a single \(W\) on \(G_{C_{237/(50k)}}\), equal to \(U_B\) on \(G_B\), with common finite \(C^j\) bounds near every whole housing \(19/(4k)\le b\le b_{\rm initial}\). The target and reflected radial segments lie strictly inside the proposed annulus, so compact margins are available. The question can be answered through the kernel construction or a fully checked global reflection theorem; an abstract-only citation cannot discharge it. No new actor is dispatched here.

**What a positive answer would mean.** It would pay R44's actual deep analytic-domain input. Dividing by the fixed positive square root of \(\rho\), rotating, and gluing to the known exterior must be included in that consumer. Finite bounds on a fixed compact corridor are qualitatively plausible; they are not a priced physical correction.

The continued shell is material for \(B\), not automatically common physical fluid. Actual deep traces \(g_b\), full source Gram margins, original passive load, real rows, entries, all routes, finite positive-scale geometry, and the useful whole-wall operational class still require their own physical construction. Clearing the old witness and crossing a resonance do not supply these. Accepted428's conditional transfer cannot manufacture them. This question is separate from R45's normalized real phase inverse.

Recommend pursuing this one analytic question. If it returns only local convergence or a coefficient bound, park further depth claims until an explicit common-domain Volterra estimate or a checked whole-mirror theorem is supplied. A failed estimate alone does not refute continuation.

---

**Exact-read ledger — excluded from the 2000-word advice limit**

Ranges below record this review's actual reads, not inherited reading claims. Large initial displays that truncated were replaced by bounded reads where needed. No worker-private file was opened: R44's packet was read through its published GM evidence.

| Source | Exact scope read and status |
|---|---|
| [PROBLEM.md](../../PROBLEM.md) | Complete 74 lines. Original mathematical target unchanged. |
| [OPERATOR.md](../../OPERATOR.md) | Controlling opening 1–32. Initial combined display truncated; no whole-file read claimed. |
| [GUIDANCE.md](../../expert_guidance/GUIDANCE.md) | 1–42 and 370–386; targeted do-not-cite matches also inspected. |
| [Pinned long-term task](../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md) | 53–134, restored by bounded reread; §§3–4.2. |
| [INTERFACE.md](../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md), [MIGRATION_INTERFACE.md](../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/MIGRATION_INTERFACE.md) | INTERFACE 1–18; MIGRATION complete 1–19 including correction. Requirements, not facts. |
| [COUPLED_SECTION_CURRENT_INTERFACE_ADVICE.md](COUPLED_SECTION_CURRENT_INTERFACE_ADVICE.md) | Complete 82 lines in bounded reads 1–48 and 49–82. GM 7fbdcbddf5c3b795: fresh complete receipt. |
| [R44 natural report](../../worker_report/stage11r2b/20261023T081118Z.md) | Complete 170 lines. |
| R44 GM d1c2c6b5a40b0949 | Fresh retrieval: AUTHOR_UNVERIFIED, fact_id null. Embedded S.md, P.md, CONTINUATION_CLASS_SCREEN.md and SOURCE_READ_LEDGER.md each extracted and read completely without truncation. Includes all actual-source/continuation/source-applicability sections. RESULT/SELF_AUDIT appeared in the initial large return; no independent complete-read claim for them. The worker-private packet path in its metadata was not followed. |
| Native be009316fe50f7a8 | Fresh fact_get with proof; statement opening 1–40 and proof 1–125 explicitly read, including complete §1 and qualitative collar construction. Historical AUTHOR wording inside the accepted payload was not mistaken for current native status. Remaining content fetched, not claimed read. |
| Native edce6d1507222d53 | Fresh fact_get with proof; statement 1–90 and source proof §2, lines 238–366, explicitly read in bounded outputs. Earlier broad output included §§0–2; only the separately displayed §2 is credited here as an exact proof read. Remaining proof fetched, not claimed fully read. |
| [Savina 1009.1262v1 text](../../literature/papers/1009.1262v1.txt), [PDF](../../literature/papers/1009.1262v1.pdf) | Entire extracted text, 1264 lines / 25 printed pages, read in ranges 1–220, 221–478, 479–785, 786–1060, 1061–1184, 1185–1264. Thus Theorem 3.1, all of §4 including construction, local convergence, branching, contour deformation and §4.5 global discussion, plus §5/references were read. Reused existing exact shared files; no duplicate extraction. Browser PDF screenshots failed and are not credited as visual reads. |
| [Savina existing note](../../literature/notes/1009.1262v1.md) | Complete; earlier advice only. Its local characterization was supplemented by the fresh full primary reading above. |
| Savina arXiv record | Fresh [submission history](https://arxiv.org/abs/1009.1262): only v1, submitted 7 September 2010. PDF title-page typesetting says 27 October 2021; this is not treated as a different arXiv version. Journal DOI 10.1090/S0002-9947-2012-05462-6 identified; journal revision not independently read. Narrow corrigendum search returned no relevant correction, not a guarantee of absence. |
| [Melenk 97-07 text](../../literature/papers/Melenk_1997_07_Bergman_Vekua.txt), [PDF](../../literature/papers/Melenk_1997_07_Bergman_Vekua.pdf) | Title/abstract 1–65; 1170–1325, printed pp.21–24, covering §3.1, Theorems 3.3/3.7, Definition 3.4 and §3.2 opening. Other theorem keyword matches were locators only. Not a whole-paper read or independent reading of Vekua's book. |
| Yu 1971, DOI 10.1137/0120038 | Complete primary publisher abstract and bibliographic/reference record, via web. PDF request redirected to the access page; curl returned 403, alternate epdf cache miss. No full theorem/proof reading or successful PDF download claimed. |
| Yu 1972 / Lewy 1959 | Bibliographic search leads only. Official public PDF attempts failed with 403/inaccessibility; neither is used as a theorem. Other search-only hits, including Müller and Gilbert, were not imported. No full-text absence claim. |
| [prior-work skill](/home/ddd/src/Pharos/agents/skills/main/math/prior-work/SKILL.md) | Complete. Applied only its narrow primary-reading/version/applicability discipline; current no-actor/no-store-mutation request controls workflow. |
| [strategy-retention skill](/home/ddd/src/Pharos/agents/skills/main/math/determining-when-to-abandon-a-proof-strategy/SKILL.md) | Complete; distinction between lack of proof and refutation only. No route-board or allocation action. |

Search record: Matlas query “Savina non-local reflection analytic elliptic equation reflection kernel Goursat Volterra global analytic continuation” returned unrelated results. Public searches then targeted Savina's exact paper/corrections, analytic Cauchy–Goursat/Volterra domains, and Yu's whole-mirror reflection title. Only primary materials listed above support the advice; secondary hits served as locators. Explicit-project GM calls errored; using the already pinned project's default recovered the exact entries. No store or service repair occurred.

Fresh documentary SHA-256 bindings:

- Savina PDF: 0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5.
- Savina text: 5bd94ecdf523e7b071a68fba161ea76c47f75ae710fee75293fdde3e75d551d3.
- Melenk PDF: fa8a1d2894d3809c588896ed0264c939ab2da20b2197a3770c1938cdad6cf4c4.
- Melenk text: d57200d154bd8356ada178a9b45b3cc98ffef1be1d225d961f4e73144241ed43.

Only this home report was written. All attempted download destinations were under the project's literature/papers; those failed downloads left no files. No mathematical computation, proof packet, gate, actor, private-worker access, protected/frozen mutation, other-project access, Goal/model/account operation, truth-store mutation, or outward publication/message. One bounded ADVICE_ONLY return; end.
