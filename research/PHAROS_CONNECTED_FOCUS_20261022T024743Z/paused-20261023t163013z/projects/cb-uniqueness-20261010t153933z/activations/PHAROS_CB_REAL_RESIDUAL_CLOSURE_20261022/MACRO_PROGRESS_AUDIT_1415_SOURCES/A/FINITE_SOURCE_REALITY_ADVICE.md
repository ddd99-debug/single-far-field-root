**ADVICE_ONLY — sub71 — 2026-10-23 UTC.** One bounded counterpressure report for closureprice R3. This is not a fact, a whole review of R3, or an accepted predecessor. All new deductions below remain advice.

**Retaining exact finite data removes the asymptotic bookkeeping term \(Q_{\rm src}\), but does not make the resulting source real after division by the actual \(q_B\).** Indeed, at the frozen first-H output, exact representation of the entire nonzero residual by a real \(q_B\)-weighted boundary measure is incompatible with the physical optical identity. This does not exclude a useful relative approximation: the missing estimate concerns the signed phase/divisibility defect, not merely quadrature accuracy.

**1. Start with the complete physical system.** Use the accepted ac6/affc instance, with its existing \(n,h>0,\delta,A_n\), roots, rows and original plane fixed. With ordinary far fields in the matrix formulas,
\[
Z=t_h^2A_n-ikG_h,\quad G_h=F_h^*F_h,\quad
b_h=4\pi F_h(-d),\quad Z\alpha_h=b_h,
\qquad U_{D_*}=v_h^{\rm bg}+w_h\alpha_h,
\]
\[
t_h=h^3e^{-\mu/h},\quad \widehat F_h=F_h/t_h,\quad
\widehat G_h=G_h/t_h^2,\quad \widehat b_h=b_h/t_h,
\qquad
\widehat M_h=A_n-ik\widehat G_h,\quad
c_h=t_h\alpha_h=\widehat M_h^{-1}\widehat b_h.
\]
All three coefficients and all Gram cross entries remain. The lift volume forcing cancels the complementary forcing only in this complete sum (be009 P §5).

On the housing, the exact physical measures are
\[
\mu_{h,j}=t_h^{-1}\operatorname{Tr}_{\Gamma_\delta}w_{h,j}\,dS,
\quad \nu_{\rm bg}=\operatorname{Tr}(v_h^{\rm bg}-U_{C_\delta})\,dS,
\quad \Xi_h=g_\delta dS-\nu_{\rm bg}-\sum_{j=1}^3c_{h,j}\mu_{h,j}.
\]
They are complex measures determined by the physical problem. On the executed path \(C_\delta\Subset B_a\),
\[
z_a=-U_{D_*}|_{\Sigma_a}
 =\left.E_{C_\delta}\Xi_h\right|_{\Sigma_a}-W_0|_{\Sigma_a},
\qquad R_a=\operatorname{Obs}E_{B_a}z_a.                 \tag{1}
\]
This uses the paid continuation of old \(W_0\), not continuation of new \(U_{B_a}\). Exact aperture masses alone are insufficient: replacing each entire aperture measure by its mass at its center retains a first-moment kernel error bounded by \(K_1d_{\rm ap}\|\mu\|_{TV}\).

**2. The exact reality/divisibility criterion.** For a complex measure \(\zeta\) on the current wall, \(\zeta=q_a\mu\) with finite real \(\mu\) requires and, measure-theoretically, is equivalent to: \(\zeta\) has no mass on \(\{q_a=0\}\), \(q_a^{-1}\zeta\) is real off that set, and \(\int_{q_a\ne0}|q_a|^{-1}d|\zeta|<\infty\). Invisible real mass supported on \(\{q_a=0\}\) is immaterial. An atom \(A_p\delta_{x_p}\) therefore requires \(A_p/q_a(x_p)\in\mathbb R\), or \(A_p=0\) if \(q_a(x_p)=0\).

For a smooth physical trace \(z_a\), a smooth real profile additionally requires smooth divisibility:
\[
J_a:=\Im(z_a\overline{q_a})=0,\qquad
z_a/q_a\text{ extends smoothly and really across every zero.} \tag{2}
\]
Vanishing at the same points alone is insufficient. Positive surface Jacobians preserve reality but cannot repair complex phase. Factoring housing data by \(g_\delta\), or by a transported old \(q_0\), is not criterion (2) for the new wall and new Poisson operator.

**3. What passivity actually enforces.** Reciprocity and radiation give \(G_h\) real symmetric and
\[
\Im(c_h^*\widehat b_h)+k c_h^*\widehat G_hc_h=0.       \tag{3}
\]
Positive Gram gives an inverse bound. The linked original load prevents independent adjustment of \(b_h\). None of these identities asserts that each aperture trace is real, that \(c_h=\rho_h(1,i,0)\), or that (2) holds. Be009's symmetric interpolation criterion is precisely one real compatibility equation (3), not pointwise phase alignment.

There is a concrete finite-h conjugation issue: for the vector of aperture measures,
\[
\sum_j\overline{c_{h,j}}\mu_{h,j}
 -\overline{\sum_j c_{h,j}\mu_{h,j}}
 =2i\sum_j\overline{c_{h,j}}\Im\mu_{h,j}.              \tag{4}
\]
The real-row contraction used in the atomic model cannot simply be copied to complex physical traces. Background cancellation and full Gram identities must accompany (4).

For the actual complete pair, a stronger diagnostic is available without any model. The shell energy of \(U_{D_*}\), zero on its complete inner wall, and the outgoing Green formula imply
\[
\int_{\Sigma_a}J_a\,dS
 =-\frac{k}{16\pi^2}\|F_{R_a}\|_{L^2(S^2)}^2.          \tag{5}
\]
Indeed \(\partial_\nu U_{D_*}=q_a-\Lambda_{B_a}z_a\), and shell energy gives \(\Im\int\bar z_aq_a=\Im\int\bar z_a\Lambda_{B_a}z_a\). Ac6 gives \(e_a\ge47e_0/64>0\); Rellich then makes the right side of (5) strictly negative. Thus the actual full phase defect cannot vanish identically. Equality of an exact real Poisson-source representation with this smooth outgoing field would force its distributional boundary trace to be \(q_a\mu=z_a dS\), contradicting (5). This concerns the complete residual, not a nonzero-defect claim for \(Q_{\rm src}\) separately. Its quadratic integrated size does not control the pointwise defect or prove a relative-error floor.

**4. Finite atoms versus the real continuum leading expression.** Put
\[
\mu_{n,j}=\sum_p r_{p,j}\delta_{y_p},\quad
c_n=\rho_n(1,i,0),\quad
\Xi_n=g_\delta dS-\rho_n\sum_p(r_{p,1}+ir_{p,2})\delta_{y_p}.
\]
Here \(c_0=(1,i,0)^T\), \(H_n=(E_{C_\delta}\mu_{n,j})_{j=1}^3\), \(G_n=(H_n^\infty)^*H_n^\infty\), \(b_n=4\pi H_n^\infty(-d)\), and \(\rho_n=-\Im(c_0^*b_n)/(kc_0^*G_nc_0)\) is real. Unperturbed quadrature rows have \(r_{p,1}+ir_{p,2}=s^2J_\delta(y_p)g_\delta(y_p)\). Actual rows include the total \(s^8\) perturbation and the feedback row
\[
\zeta=-2\pi e_{\rm src}^3
 [q_{C_\delta}(y_*)/\rho_n+S^-(y_*)],\qquad
e_{\rm src}=s^3/k.
\]
Its exact local phase test is
\[
\Im(\rho_n\zeta\overline{g_*})
 =-2\pi e_{\rm src}^3
   \Im([q_{C_\delta}+\rho_n S^-]\overline{g_*}).        \tag{6}
\]
Affc writes \(S^-=g_*A_s+E_s\), \(A_s\) real, \(E_s=O(1)\) at fixed \(\delta\). The leading \(s^{-1}g_*\) contribution cancels in (6), leaving an available \(O(e_{\rm src}^3)\) bound, not an exact zero assertion. This is the actual feedback construction, not a free complex-measure example.

R1's AUTHOR continuum notation is
\[
Z=-J_0(y)q_0(y)\operatorname{Obs}P_{B_0,y}
       -r_*\operatorname{Obs}E_{B_0}q_0,
\]
with real distributional profile \(-J_0(y)\delta_y-r_*dS_0\). Its realness uses collapsed kernels, \(g_\delta/\delta\to-q_0\), and the limiting real passive coefficient. Locally, \(W_{\nu\nu}=-Hq_0\) makes the second-order term in \(g_\delta\) phase-aligned; this structural cancellation is useful. It does not identify the finite-gap outgoing kernels, the perturbed finite rows, or the finite-h coefficients with that continuum expression. Retaining \(\Xi_n\) eliminates the named truncation \(Q_{\rm src}\); it retains all these signed terms inside the source.

It also retains a mass issue: mutual singularity gives exactly
\[
\|\Xi_n\|_{TV}=\int_{\Gamma_\delta}|g_\delta|\,dS
 +\rho_n\sum_p|r_{p,1}+ir_{p,2}|.
\]
At positive h, \(\|\Xi_h\|_{TV}\ge\int_{\Gamma_\delta\setminus{\rm apertures}}|g_\delta|\,dS\). Small observed residual comes from cancellation, not small raw housing-source mass. These are costs of these specified representations, not lower bounds on every possible real controller.

**5. An explicit finite-h test for R3.** Define
\[
\Delta b=\widehat b_h-b_n,\quad\Delta G=\widehat G_h-G_n,
\quad\Delta c=\widehat M_h^{-1}(\Delta b+ik\Delta Gc_n),
\]
\[
\Xi_h-\Xi_n=-\nu_{\rm bg}
 -\sum_jc_{n,j}(\mu_{h,j}-\mu_{n,j})
 -\sum_j\Delta c_j\mu_{h,j}.                           \tag{7}
\]
One specific retained phase term on the actual new wall is
\[
-\Im\!\left[
(E_{C_\delta}\mu_{h,3})(x)\,
\mathbf e_3^T\widehat M_h^{-1}(\Delta b+ik\Delta Gc_n)
\overline{q_a(x)}\right].                              \tag{8}
\]
No identity read forces (8) individually nonzero or zero. It must be combined with the other two coefficients, aperture differences, and background in (7), rather than discarded because \(c_{n,3}=0\).

The accepted fixed-design bounds are
\[
\|\nu_{\rm bg}\|_{TV}\le C_{\rm bg}h^3,\quad
e_H^+=\sqrt3(K_0^+e_{\rm mass}+K_1^+d_{\rm ap}M_{TV}),\quad
\|\Delta c\|\le e_c=\frac{2(\Delta_b+k\Delta_G|c_n|)}{kg_K}.
\]
Thus the complete observation error has the familiar bound
\(C_{\rm bg}K_0^+h^3+e_H^+|c_n|+(H_K+e_H^+)e_c\).
Here \(\Delta_b=|\Delta b|\), \(\Delta_G=\|\Delta G\|\). Ac6 already paid the initial observation error against \(s^2\ell\). The exponential \(t_h\) supplies no additional discount after normalization, and division by \(q_a\) is not paid by that observation bound.

A concrete remaining test uses only physical data:
\[
m_\lambda=\frac{\Re(z_a\bar q_a)}{|q_a|^2+\lambda^2},\qquad
d_\lambda=z_a-q_am_\lambda
=\frac{\lambda^2z_a+iq_aJ_a}{|q_a|^2+\lambda^2}.
\]
Prove \(\|\operatorname{Obs}E_{B_a}d_\lambda\|_{Y^+}<\beta e_a\), \(\beta<1\), together with \(\|m_\lambda\|_{L^1}\le Me_a\) and the required \(\|m_\lambda\|_{C^j}\le B_je_a\) budgets, using the signed sum (7), not scalar (5) alone. The denominators and all q-derivatives must be charged. No such comparison is established here. None of \(n,h,\delta\) may be reselected.

For any subsequent transport estimate keep the constructed **straight collar interpolation** \(\Phi_t=I+tH_w\). The quadratic terminal-response remainder is not invariant under arbitrary time reparameterization. Neither this diagnostic nor one successful first path proves renewal or iteration.

<!-- END SYNTHESIS -->

**Complete source/read ledger for this bounded task**

Project root (P): `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`.

Activation root (A): `P/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022`.

Fresh native capture root (N): `A/FINITE_SOURCE_REALITY_SOURCES`.

Pinned-material root (M): `P/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858`.

All abbreviations in this ledger expand against these absolute roots. [SOURCE_HASHES.sha256](FINITE_SOURCE_REALITY_SOURCES/SOURCE_HASHES.sha256) records absolute paths and SHA-256 for the read source files and documentary captures. The separate output manifest binds this report and that source manifest. Hashing, JSON extraction, byte comparison and word counting are documentary checks, not mathematical computation.

| Control/context source | Actual reading in this task | Limits |
|---|---|---|
| P/PROBLEM.md | Complete | Fixed objective; no change |
| P/OPERATOR.md | Current lines 1–48, recovered untruncated | Historical remainder not credited as fully read |
| P/expert_guidance/GUIDANCE.md | Current lines 1–34, recovered untruncated | Earlier broad 1–200 display was partly truncated; no new full historical read claimed. The previous sub71 ledger records its earlier complete read, not a new read here |
| A/PARALLEL24_COMMON.md | Complete | Current bounded-task instructions |
| A/INTERFACE.md | Complete | Master X/Yplus; historical status not promoted |
| M/PHAROS_LONG_TERM_TASK.md | Complete, 1–125 and 126–251 | Initial broad display was truncated; these recovered displays supply coverage |
| M/SOURCE_INDEX.md | Lines 1–48, recovered untruncated | Remainder not used as evidence |
| M/READING_LEDGER.json | Complete | Other readers' coverage not inherited |
| A/TASK_closureprice_exact_finite_source.md | Complete | R3 scope, not R3 proof |
| A/PRICE2_WHOLE_ADVICE.md | Complete | Previous advice, including straight-isotopy clarification; not a fact |
| A/PRICE2_WHOLE_ADVICE_SOURCES/READ_LEDGER.md | Complete | Previous exact coverage/receipt context; no inherited fresh proof-audit claim |
| A/FULL_SOURCE_PRICE_WHOLE_ADVICE.md | Complete | Comparison lead only; not a fact or independent reread of every cited input |

Fresh read-only native `fact_get(with_proof=true)` succeeded through `pharos mcp-call`, with `PHAROS_PROJECT_DIR` set to this exact project, for the five IDs below. Full raw responses are `N/ID.native.json`; statement and proof extractions are `N/ID.S.md` and `N/ID.P.md`. Each extraction adds exactly one terminal LF to the native string. Retrieval of an entire proof is not counted as reading it. Frozen AUTHOR headings inside a graph-returned statement do not override its native fact identity. The in-session connector first returned a generic error; CLI retrieval succeeded without changing services, roles, credentials or actors.

| Native fact | Passages actually read in fresh S/P captures | Use and unreviewed scope |
|---|---|---|
| ac6edaca56e3ddfa | Entire S, 262 lines; P 37–96, 630–659, 700–825 | Frozen physical instance, nonzero first output, exact source and existing joint budget. Other P sections not newly audited |
| affc6ad13adab66d | P 1–230 and 435–569 | Actual rows/feedback; complete same-root Schur, aperture and background equations; fixed-design C0 moduli. S and remaining P retrieved but not newly read |
| be009316fe50f7a8 | S 1–105; P 126–201, 465–547, 789–936 | Original load, real full Gram, forcing cancellation, physical measures, scalar interpolation, error normalization. Other S/P passages not newly read |
| edce6d1507222d53 | P 238–366 and 526–551 | Complete physical source and FF4 paired/diagonal flux. Other S/P passages not newly read |
| 9c6765dbbdd8695f | P 260–425 | Actual scalar shape derivative, Fermi boundary identity, physical Poisson/reciprocity and radiation operator. Other S/P passages not newly read |

Before fresh retrieval, the same ac6 P source equations were read at `A/PRICE2_WHOLE_ADVICE_SOURCES/ac6edaca56e3ddfa.P.md`, lines 755–825. The fresh and previous captures were compared byte-for-byte. Search hits and headings in native proofs served only navigation; they are not additional complete-reading claims.

| AUTHOR source | Actual direct reading | Status/use |
|---|---|---|
| P/workers/closureprice/results/post_first_h_source/S.md | Lines 1–160 | Physical notation, frozen state, exact source and prior proposed real measure |
| Same packet / P.md | Lines 1–115, 207–335, 505–535 | Complete-source algebra; signed discrepancy; local reality and optical derivation; interpolation convention. Remaining sections not newly read; earlier whole review is preserved separately |
| P/workers/closureprice/results/full_source_price/P.md | Lines 1–275 and 470–550 | R1 small-gap/passive/continuum comparison and finite-h obligations; remains AUTHOR. Remaining sections not newly read |

The new deductions in this report use the displayed physical identities and elementary algebra; AUTHOR/advice sources are identified as comparisons and do not become accepted predecessors. No new external literature theorem is invoked, and no primary-paper reading is claimed. The R3 proof packet, other current workers' proofs, and all worker-private memory were not read. This is not a duplicate whole-primal-proof review.

Initial broad concatenated outputs were truncated. Only the untruncated recovered scopes listed above count toward this ledger. File-name searches, `wc`, `rg` navigation, `pharos mcp-call --help`, JSON-key inspection and native-ID checks were documentary operations, not additional mathematical sources. Only this report and its own documentary capture/manifests were written. No actor, gate, Goal, model/account, shared fact/memory store, author source, frozen source, or outward publication was changed; no mathematical computation was performed.
