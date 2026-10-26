# Normalized transfer at the frozen channel scale

2026-10-24 · W5 helper sub2 · **Mechanism/literature advice only.**

The historical argument offers a plausible route to a useful **finite difference at the same \(h\)**: retain its common exponential weight, curved-tube Wronskian, complete entrance/exit cells and linked physical loading, and estimate the difference of their *normalized defects*. It does not already supply that estimate. The principal missing pieces are quantitative stability of the degenerating mouth cells, a forced version of the complete receiver estimate, and sufficiently inexpensive variation of the same six-control root. Fixed-\(h\) differentiability is already available; it does not pay any of these prices.

No statement is proved, submitted or reviewed here. All proposed estimates below are specifications for mathematical work, not established consequences. Main and max retain the judgment about whether to pursue them. The frozen \(n,h,k,d,B\), unit plane wave, root branch, mouths, complete complement and observation norms are unchanged.

## 1. Exact historical source and the useful parts of its argument

AFFC §6 refers to **be009316fe50f7a8, §§6–7**, not a generic thin-channel theorem. The W4 package contains its binding metadata but did not contain the bound source itself. I retrieved just that source from the specified historical commit; its SHA256 agrees exactly with the inherited binding:

    289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67

The local reading copy is [be009316fe50f7a8.bound.md](../../literature/sources/be009316fe50f7a8.bound.md). This retrieval is source provenance, not renewed certification of historical foundations. AFFC's inherited status and historical native-registration BLOCKED are unchanged.

Use \(\mu_{\rm ch}\) for the disk decay constant, to distinguish it from W5's angle threshold \(\mu_{\rm ang}=\eta/8\). The historical dimensionless radii and normalization are

\[
r_p=\ell_p h(1+h\beta_p),\qquad
t_h=h^3e^{-\mu_{\rm ch}/h}.
\]

The affected argument contains four specific mechanisms.

| Source location | What its argument provides | What an increment argument still needs |
|---|---|---|
| be009 (6.1)–(6.4) | One receiver containing **all** outer stubs, rounded mouths and the full exterior up to the exact outgoing DtN sphere. A sesquilinear coercivity estimate on homogeneous receiver solutions, and a common weight \(B_h=\mu_{\rm ch}/h-C_*\), produce relative trace \(L^1\) bounds \(O(t_h)\). | A stable estimate for the **inhomogeneous** receiver/coupled-channel problem created by parameter differences, with its actual cut data and moment terms. The displayed homogeneous estimate cannot simply be applied to that new forcing. |
| be009 (6.5)–(6.8) | The exact curved-tube operator is conjugated by the metric factor. A transverse corrector using the whole inverse on \(\psi_1^\perp\) cancels the \(r^{-1}\) term. A Wronskian extracts the one-way first coefficient while retaining the entire actual field in the residual pairing. The error in \(A_{\rm out}e^{\kappa_r\ell}-A_{\rm inlet}\) is \(O(h^2)\). | A bound on the **difference of this error**, after dividing by the inlet scale \(r\). Differentiating its \(O(h^2)\) conclusion is unavailable. |
| be009 (6.9), (7.1)–(7.3) | The complete high-mode incoming tail is bounded using the transverse gap. Entrance/exit cells use the coercive full operator \(D_0+\Lambda_H\), including reflected modes. Blowups and uniqueness identify aperture masses. | A quantitative cell comparison, including moving rounded fringes, reflected fields and the common exterior. Subsequence uniqueness yields C0 convergence, not a modulus for parameter differences. |
| be009 (7.4); AFFC (6.2)–(6.5), (8.4)–(8.5) | On the complex control ball \(|u|\le ch^2\), \(\|D_u\operatorname{Tr}w\|_{L^1}\le Ct_h/h^2\). The same root has \(|u_h|\le C_Ah^3\). Complete moment/complement/root calculus exists at fixed \(h\). | Control of actual root **increments**, and of the mixed radius/control dependence if the radius estimate is initially proved only at \(u=0\). A root's small amplitude is not a bound on its path derivative. |

The important stronger feature is already in be009: the curved propagation error is obtained *relative to the transmitted exponential*. An unweighted polynomial error divided afterward by \(t_h\) would lose this feature.

The important weaker feature is also explicit: the mouth-cell limits are identified by compactness, energy-space density and uniqueness. In particular, the proof deliberately avoids a uniform smooth-corner estimate as the relative rounding width \(h^2/r_p\) vanishes.

## 2. Normalize the known large variation before asking for small error

The \(h^2\beta\) radius variation is small geometrically but changes the tunneling factor at order one:

\[
\kappa_p=\sqrt{\mu_{\rm ch}^2/r_p^2-1},\qquad
\kappa_p\ell_p=\mu_{\rm ch}/h-\mu_{\rm ch}\beta_p+O(h).
\]

Thus the known leading row varies like \(e^{\mu_{\rm ch}\beta_p}\). The desired small quantity is its **error of variation**, not the derivative of the whole normalized transmitted field.

For a proposed difference construction, keep the exact nonzero scalar factor

\[
\mathfrak a_p(h,\beta_p)
   =r_p^3e^{-\kappa_p\ell_p}/t_h
\]

until the geometric and PDE differences have been combined. Its radius dependence is explicit. Subtracting the limiting exponential too early can hide the cancellation in the parameter-forced equation. This is a choice of analytic normalization, not a change of physical source or \(h\).

Do not divide by a particular inlet coefficient or \(Y_j(\xi_p)\): these can vanish. The historical result is absolute after normalization by \(t_h\), including zero entries. A useful extension must retain that matrix/column interpretation.

A direct target would be a small finite-difference bound for

\[
\widehat{\mathsf H}_h(\beta,u)-\mathsf H(\beta),
\quad
\widehat{\mathsf H}_h=t_h^{-1}\operatorname{Obs}(w_h^{\rm phys}),
\]

on the actual rooted path. One need not prove normalized C1 convergence on the whole independent box. Estimates uniform for the required pairs, or a proved bound integrated only along that path, would suffice.

## 3. The new PDE estimate: a relative defect problem

A concrete output, avoiding any claim of C1 convergence, would be the following **unproved target**. For the actual physical aperture measures
\(\mu_{h,j}(\beta,u)=t_h^{-1}\operatorname{Tr}_{\Gamma_C}w_j^{\rm phys}\,dS\), set
\[
a_{pj}(\beta)=\gamma\ell_p^3e^{\mu_{\rm ch}\beta_p}Y_j(\xi_p).
\]
At two allowed parameter points, seek
\[
\boxed{\quad
\max_j\left\|\Delta\mu_{h,j}
       -\sum_p\Delta a_{pj}\,\delta_{y_p}\right\|_{(C^1(\Gamma_C))^*}
\le \omega_\beta(h)|\Delta\beta|
       +C_{\rm root}h^{-2}|\Delta u| .
\quad}
\tag{N}
\]
The norm tests against functions whose value and first spatial derivative on the fixed physical \(\Gamma_C\) have norm at most one. It includes changes of mouths and physical area without asserting a TV derivative. The estimate must hold at the same frozen \(h\), uniformly for the required pairs and small controls; \(\omega_\beta(h)\) is a price to establish, not one supplied by compactness.

AFFC's separated kernel bounds would convert the right side of (N) to the column-increment price \(B_E\), with factor \(\sqrt3(K_0^++K_1^+)\). The unnormalized background trace needs the analogous finite-difference bound, converted by the same kernels to \(B_q\). These are explicit PDE output estimates; the remaining discussion explains what the historical proof would need in order to obtain them. A bound only for the actual loaded combination can replace (N) if it directly pays (L) below.

The natural construction is a parameter-dependent matched field comprising the entrance cell, the corrected curved propagation, the complete high tail, and the exit cell coupled to the common receiver. Its moments must match the exact lift moments. Let \(e_\theta\) be its error in the complete moment-zero problem, with \(\theta=(\beta,u)\), and let \(r_\theta\) denote its weak residual. Under compatible fixed-space identifications, the error-difference problem has the form

\[
B_{W,\theta_1}(e_{\theta_1}-e_{\theta_0})
 =-(r_{\theta_1}-r_{\theta_0})
  -(B_{W,\theta_1}-B_{W,\theta_0})e_{\theta_0}.
\tag{P}
\]

This is the proposed object to estimate; moment-coordinate, geometry, area and forcing differences belong in (P). The source proof's bounded complementary inverse is useful here, but its **unweighted** norm alone does not control the exponentially normalized observation of this defect.

The missing estimate is a bound of the following type, with a genuinely specified data norm:

\[
\|t_h^{-1}\operatorname{Obs}B_{W,\theta}^{-1}f\|_Y
 \le C_{\rm rel}(h,K)\|f\|_{\mathcal D_{h,\theta}}.
\tag{T}
\]

Here \(\mathcal D_{h,\theta}\) must be built from scaled weak volume residuals and value/conormal mismatches at the cuts: unit weight on the cavity side, the historical exponential tube weight, and \(e^{B_h}\) on the receiver side, with the necessary powers of \(h\). It cannot be defined by the unknown output on the left. Only the defect class actually arising in (P) needs this estimate; arbitrary unweighted forcing is not being promised favorable transmission.

There are four concrete obligations.

1. **Forced receiver and weighted stability.** Split a parameter-forced receiver solution into its homogeneous cut-data part and a forced part, or establish a coupled weighted inf-sup estimate directly. Retain the common exterior DtN, every mouth and every transverse mode. The constant must track the receiver bound, complement inverse, cut-lift norms and the positive deficit in (6.3). If error terms are absorbed, their proved coefficient must be strictly below the corresponding coercivity/inf-sup margin at the frozen \(h\).

2. **Quantitative cell defect differences.** Replace the qualitative entrance/exit identification by an estimate for the difference of the scaled cell residuals and matching errors. The rounded fringe is a specific difficulty: its vanishing area and bounded \(L^4\) trace prove small C0 mass, but do not bound a difference quotient. Radius motion is \(O(h^2)\), the same order as the physical rounding width. Uniform high-order smooth-boundary constants cannot be assumed. Energy estimates adapted to the limiting cell edge, or explicit cutoff residual estimates in the cell energy space, must price this part.

3. **Relative propagation differences.** Apply the Wronskian method to (P) and to the variation of its comparison field. The right-hand side must retain the change in \(\kappa_p\), metric, transverse corrector and moving cuts together. A possible target is an \(O(h)\) Lipschitz bound for the propagation defect after division by \(r_p\); that rate is a **target**, not a consequence asserted here. The actual high-tail error and its variation must remain below the desired price. No fixed loss \(e^{\varepsilon/h}\) is harmless after normalization.

4. **Physical trace and background.** Carry the cell estimate to the actual trace with physical \(dS\), then through the separated Poisson kernel in annular \(H^2\) and full angular \(H^2\). A fixed-chart weak measure norm tested against these smooth kernels can be enough; a TV derivative of measures with moving support need not be required. The complete complementary background \(v_h^{\rm phys}-V_{\rm bg}\) needs its own increment bound. Its existing C0 \(O(h^3)\) estimate cannot be differentiated either.

The fixed-\(h\) price resulting from this program would have to bound \(C_{\rm rel}\) times the data-norm size of **both terms in (P)**. Showing that \(C_{\rm rel}<\infty\), or that their product tends to zero for a newly chosen sequence \(h\to0\), is not yet the frozen-instance comparison.

### The root term cannot be left inside smooth dependence

Along the actual root, the existing exact implicit equation gives the derivative interface

\[
\dot u_h=(D_u\operatorname{Re}Z)^{-1}
 \big[t_h^2\dot A-D_\beta\operatorname{Re}Z\,\dot\beta\big].
\tag{R}
\]

The inherited inverse bound is \(J_L=2\|L^{-1}\|\). The available control-to-trace estimate charges normalized root motion at scale

\[
C_u h^{-2}\int|\dot u_h|\,d\tau.
\tag{R-price}
\]

For an observation-norm price, \(C_u\) includes the fixed Poisson-kernel and three-column conversion factors.

Thus a sufficient quantitative input to investigate is a bound on \(D_\beta\operatorname{Re}Z\) strong enough that

\[
C_u h^{-2}J_L
\left(\int\|D_\beta\operatorname{Re}Z\||\dot\beta|\,d\tau
      +t_h^2\int|\dot A|\,d\tau\right)
\]

fits the final error allowance. No favorable order for the first integral is established by this report. The \(t_h^2\dot A\) contribution and the radius contribution should remain distinct.

If the new radius estimate is only at \(u=0\), extending it to the root also requires a mixed radius/control bound. Alternatively, prove the radius-difference estimate uniformly on the existing complex \(u\) ball, then use its legitimate Cauchy estimate **in \(u\)**. This does not assume a holomorphic radius family or differentiate a C0 radius limit.

## 4. Exact loaded reconstruction and a concrete price to compare

The following bookkeeping interface tells the author which PDE estimates would actually be consumed. It is proposed for use with the exact inherited identities, not as a new proved estimate.

Write all lift columns in the unchanged observation norm, and use ordinary far field in the Gram/load identities:

\[
\widehat F_h=t_h^{-1}F_h,\quad
\widehat G_h=\widehat F_h^*\widehat F_h,\quad
\widehat b_h=4\pi\widehat F_h(-d),\quad
M_h=A-ik\widehat G_h,\quad c_h=t_h\alpha_h.
\]

For the limiting columns \(\mathsf H\), use \(G=F^*F\), \(b=4\pi F(-d)\), \(c=(A-ikG)^{-1}b\). Define

\[
E_H=\widehat{\mathsf H}_h-\mathsf H,\qquad
\zeta_h=(\widehat b_h-b)+ik(\widehat G_h-G)c,\qquad
q_h=\operatorname{Obs}(v_h^{\rm phys}-V_{\rm bg}).
\]

The complete physical/model discrepancy is organized as

\[
d_h=q_h+E_Hc+\widehat{\mathsf H}_hM_h^{-1}\zeta_h.
\tag{L}
\]

This keeps the actual third coefficient, all Gram cross terms and the loading fixed by the same far-field columns. Estimating \(\zeta_h\) as a loaded combination can be better than separately pricing an arbitrary load and arbitrary Gram perturbation.

For two actual path parameters let \(\Delta\) mean their difference. Put

\[
J=\frac{2}{kg_K},\quad
H_*=\sup\|\widehat{\mathsf H}_h\|_Y,\quad
e_H=\sup\|E_H\|_Y,\quad z_*=\sup|\zeta_h|,\quad
C_c=\sup|c|.
\]

The existing Gram reserve gives the displayed \(J\) for the actual normalized matrix. Let \(B_q,B_E,B_\zeta,B_c,B_{\widehat H},B_M\) be paid upper bounds on the corresponding increments in (L). A useful conservative price to try is

\[
\boxed{\;
D_{\rm phys}=
B_q+C_cB_E+e_HB_c
 +Jz_*B_{\widehat H}
 +H_*J^2z_*B_M
 +H_*JB_\zeta .
\;}
\tag{C}
\]

This is a specification of a finite-difference price from (L); it introduces no favorable estimate for any \(B\). In particular, \(B_E,B_q\) and a useful \(B_\zeta\) are the new physical obligations. The explicit model controls \(B_c\); \(B_{\widehat H}\) can be organized using the model-column increment plus \(B_E\), and \(B_M\) using the actual \(A\) increment and the linked full Gram. The far-field evaluation and \(4\pi\) conversions must be paid in the unchanged norms.

If (P)–(T) yield \(B_E\le\omega_E(h)L_{\rm par}\), \(B_q\le\omega_q(h)L_{\rm par}\), and \(B_\zeta\le\omega_\zeta(h)L_{\rm par}\) on the relevant path, (C) becomes a concrete normalized increment price. \(L_{\rm par}\) must be the actual variation with its root charge, not a newly rescaled residual. One can instead use the actual endpoint bounds without introducing a Lipschitz constant at all.

The favorable feature is that reconstruction uses \(J=O((kg_K)^{-1})\), with design dependence retained, rather than the crude full weak-inverse factor \(t_h^{-2}\). That factor is avoided only because the exact lift/complement/load decomposition remains in place. The PDE estimates establishing the normalized inputs are still essential.

## 5. The final comparison is with the current \(e_{\rm in}\)

Set \(\tau_0=3/5\), \(\delta=\tau-\tau_0\),

\[
\mathcal U_0(\tau)=\operatorname{Obs}V_{\rm bg}
 +\mathsf H(\tau)c(\tau),\qquad
\mathcal E_0(\tau)=\delta Sl-
 [\mathcal U_0(\tau)-\mathcal U_0(\tau_0)].
\]

The exact error increment to be controlled has the organization

\[
E(\tau)=\varepsilon_\tau-\varepsilon_{\tau_0}
       =\mathcal E_0(\tau)-[d_h(\tau)-d_h(\tau_0)].
\tag{I}
\]

The complete fixed outer displacement \(Q\) cancels in this increment. It remains in \(R_{\rm in}\); its cancellation does not remove the norm/direction competition of the current endpoint.

With \(a_\tau=R_{\rm in}-\delta Sl\), the decisive comparisons remain

\[
2(a_\tau,E)_{X,\mathbb R}+\|E\|_X^2
\le e_{\rm in}^2/4-\|a_\tau\|_X^2,
\tag{H}
\]

\[
(a_\tau+E,V)_{X,\mathbb R}
\ge \mu_{\rm ang}\|V\|_X\|a_\tau+E\|_X
\tag{D}
\]

when that particular angle consumer is retained. Positivity of the final residual is a separate obligation.

A transparent, possibly wasteful sufficient comparison uses

\[
D_{\rm tot}=\|\mathcal E_0(\tau)\|_X+D_{\rm phys}:
\]

\[
\|a_\tau\|_X+D_{\rm tot}\le e_{\rm in}/2,\qquad
(a_\tau,V)_{X,\mathbb R}-D_{\rm tot}\|V\|_X
\ge\mu_{\rm ang}\|V\|_X(\|a_\tau\|_X+D_{\rm tot}).
\tag{F}
\]

A separate lower bound, for example \(D_{\rm tot}<\|a_\tau\|_X\) where applicable, would ensure nonzero residual. If the first norm margin in (F) is negative, this norm certificate is unavailable; that is not an obstruction to a signed estimate or to the physical source family.

For a weaker signed method, test the normalized defect equation against the **complete** adjoints representing the two functionals \((a_\tau,\cdot)_{X,\mathbb R}\) and \((V,\cdot)_{X,\mathbb R}\). Retain the residual and adjoint product before taking absolute values. This could price the two pairings in (H)/(D) without uniform C1 control of every column. It still needs a bound for \(\|E\|_X^2\), and the relevant adjoint traces through the same narrow geometry require a paid relative estimate. Using the adjoint alone supplies neither a sign nor a small constant.

Neither the historical source nor the one new paper below supplies (C) or (H)/(D) for this frozen instance. Even a new theorem \(\omega_E(h)\to0\) would leave the comparison with the already selected \(h\), \(S\), actual \(e_{\rm in}\), path variation and direction margin unpaid unless its hypotheses/constants follow from the retained choices.

## 6. One narrowly relevant external method

**Martinez–Nédélec, “Optimal lower bound of the resonance widths for a Helmholtz tube-shaped resonator,” J. Spectr. Theory 2 (2012), 203–223, DOI [10.4171/JST/27](https://ems.press/journals/jst/articles/11124); [arXiv:1106.0990v1](https://arxiv.org/abs/1106.0990v1).**

The useful mechanism is §§4–7: match complete value and conormal expansions at the aperture, retaining incoming/reflected modes, then absorb the evanescent tail through a strict coefficient margin in (7.12). This suggests keeping receiver interactions coupled when estimating (P), with an explicit absorption margin.

Theorems 2.1/9.1 concern resonance-width lower bounds for straight tube-shaped receivers, with a simple cavity eigenvalue, threshold exclusions and a nonnodal entrance. Section 9 treats square sections; its numerical constant is not imported. This is not the circular, curved, multi-mouth exterior here, nor the fixed unit-plane loaded problem. It provides no normalized radius-increment remainder. Its lower bounds cannot be substituted for (T) or (F).

Only this paper was newly read. No additional generic analyticity survey was repeated.

## 7. Reading and provenance ledger

All paths are within the current W5 project. The historical source was retrieved as the explicitly requested bound document; no live old project directory, old worker memory, or other project store was accessed.

| Item | Direct coverage in this investigation |
|---|---|
| Current instructions | The new bounded assignment; fixed PROBLEM.md and current OPERATOR.md header; INPUT_INDEX.md; expert_guidance/GUIDANCE.md. Long initial combined outputs truncated, so no fresh full-read credit is claimed for historical operator entries. Earlier full problem reading is recorded in the preceding helper ledger. |
| Prior local advice | results/main/LITERATURE_INTERFACE_REPORT.md, SOURCE_INTERFACE_REPORT.md; the prior literature reading ledger. Global finding 6fb5bd1d17ae6cda was retrieved through the pinned interface. These remain advice, not facts. |
| AFFC | Lines 1–28, 28–102 for definitions, 338–409 for separated observation kernels, **763–903 (§6)**, 1080–1163 for the affected fixed-\(h\) derivative/full-inverse interface. Other headings/keywords served navigation only. SHA256 564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4. |
| be009 binding | W1 DEPENDENCIES.json, lines 150–185, and the be009 entry of W3 ADDITIONAL_CORE_INDEX.json. These bind 62,369 bytes and the source SHA256 above at commit 4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f. Other entries in long navigation output were not treated as newly read mathematical sources. |
| be009 primary source | **Lines 708–1013, complete §§6–7**; 411–445 for geometry/cell normalization; 590–707 for the affected root and linked loading/background interfaces. No full-source review or renewed foundation verification. |
| New paper, final published version | literature/papers/Martinez-Nedelec-2012-JST27.pdf and adjacent extracted text. Text 105–180, 230–735, 888–1065. PDF has 21 pages. Remaining proof completion/appendices not read in full. |
| New paper, arXiv version | Metadata/history checked: v1, 2011-06-06, sole version displayed. Opening geometry/theorem and modal sections inspected in browser; downloaded/extracted once as 1106.0990v1.pdf/.txt. The published PDF, not a presumed byte-equivalent preprint, is the principal reading above. |

The exact be009 retrieval was through the GitHub API at

    research/PHAROS_CONNECTED_FOCUS_20261022T024743Z/update-20261022t105343z/projects/cb-uniqueness-20261010t153933z/fact_graph/facts/be009316fe50f7a8.md

on the bound commit. Git blob 11ed285bf8c9b69a3da28d6be11f2a7a47a72a69; local SHA256 matched. Anonymous raw retrieval attempts failed; the authenticated read succeeded. No historical native registration was attempted.

New-paper PDF hashes:

    Martinez-Nedelec-2012-JST27.pdf
    2ab386ef1a871d995c7be4b93f4f0a061d38f8719745eb2f5e151178f0e872a1
    1106.0990v1.pdf
    5c30916ee5c754ffd2ca4476a4c95606046caca9ba43b383434a140bcc6a375b

The published PDF came from the [EMS file](https://ems.press/content/serial-article-files/33472?nt=1). Exact-title/DOI correction searches returned no correction in the inspected primary results; this is not a claim of an exhaustive correction audit. No do-not-cite restriction for this paper appears in the current guidance.

Search scope: one theorem-service query for compact-parameter relative thin-tube transmission returned largely unrelated results; narrow web queries concerned Dirichlet thin-neck tunneling, aperture matching and radius variation. Resonance-width, Neumann/acoustic and formal-expansion hits were screened as leads, not imported as missing estimates. No general impossibility search was made. Only one new paper was developed.

Document retrieval, text extraction and hashing were the only processing. No mathematical computation, actor spawn, worker assignment, review, proof submission, truth-store mutation or publication occurred.

**Handoff:** the nontrivial next question is whether the actual normalized cell/receiver defect differences and root charge can be bounded cheaply enough for (C), then (H)/(D), at the existing \(h\). The source identifies where to obtain such an estimate; its compactness argument does not already contain the required quantitative comparison.
