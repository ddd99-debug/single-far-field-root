ADVICE_ONLY — sub66 — 2026-10-23 UTC — execution_backend: PHAROS.

**The proposed profile scaling works conditionally.** Scaling the neutral baseline as well as the target-dependent carrier changes the averaging certificate to $Ce/N$. On an independently bounded smooth profile class, the complete estimates permit fixed positive damping and positive-power geometry costs. The full physical map is not homogeneous: its linear oscillatory term scales only as $\sqrt e$. The deductions below are advice, not new accepted facts; N48 remains AUTHOR with its prior whole-review scope unchanged.

Freeze the actual positive-$h$ body, unit-plane field, $q,J,\Lambda_D,E_D$, annuli, cutoffs, inverse and prescribed separation from the master observer. Let

\[
\bar r\in\mathcal B\subset\mathcal R_A,\qquad
\sup_{\mathcal B}\|\bar r\|_{C^m}\le B_m<\infty\quad(m\ge0).
\]

The support and **physical-area** mean-zero requirements are those of N37. The class and bounds precede $e$; boundedness only in $C^0$ is insufficient. Where ordinary controls are included, assume separately $f_D=e\bar f_D,f_B=e\bar f_B$, with normalized profiles bounded in the required seminorms. These are hypotheses to test against actual targets.

**The baseline must really scale.** Choose one $\lambda_0\ge1$, using $B_0$, so N37's decomposition has uniform positive coefficient margins for

\[
\bar K^{\pm}=\lambda_0K_0\pm L_{\bar r},\qquad
K_e^{\pm}=e\bar K^{\pm}=e\lambda_0K_0\pm L_{e\bar r}.
\]

Keep its finite phase list fixed and set $a_{j,e}=\sqrt e\,\bar a_j$. This is an admissible positive tensor for every $e>0$, even when $e\lambda_0<1$: positivity follows by scaling the already constructed tensor. It is **not** the printed choice $K_0\pm L_{e\bar r}$. That choice retains a nonzero baseline as $e\to0$ and supplies only the old $O(1/N)$ averaging certificate. No lower bound on its actual averaging error is asserted.

For either sign, suppressing it, write

\[
\bar h_N=\sum_j\bar a_j\cos(N\phi_j),\quad
\bar g_N=H\bar h_N^2+2\bar h_N\Re[\Lambda_D(q\bar h_N)/q].
\]

The exact identities are

\[
h_{e,N}=\sqrt e\,\bar h_N,\quad g_{e,N}=e\bar g_N,
\quad W_{e,N}=\sqrt e\,\bar W_N,\quad Z_{e,N}=e\bar Z_N.
\]

Here $g$ is the **total** compensator. Every curvature product and every $h_i\Lambda_D(qh_j)$, including distinct carriers, scales by $e$. The full outgoing DtN, its smoothing radiative part, physical density, annular divergence and all cutoff terms remain. The phases and their noncollision margins do not change. The quotients remain supported away from actual zeros of $q$; $\int e\bar r\,dS=0$ exactly. No physical field or incident amplitude is scaled.

N37 P(6.6) has error $C_*A_8^2\|b\|_{C^8}/N$. Since $A_{8,e}=\sqrt e\,\bar A_8$, its complete observation estimate becomes

\[
\left\|NZ_{e,N}-\frac i2E_D[e\bar r/\bar q]\right\|_X
\le Ce/N.                                                    \tag{1}
\]

Here and below $X$ is the fixed master norm. The transfer is direct: use N37's complete kernels and their observation derivatives through order two on the separated closed annulus $50/k\le|x|\le52/k$, and angular derivatives through order two on all of $S^2$. Their uniformly bounded source seminorms give the two $H^2$ bounds by integration. This neither identifies N48's **out** with $X$ nor continues through material.

**Actual normalized error.** Prescribe damping $0<\theta\le1/4$, and put

\[
t=\sqrt{N\theta},\quad s=\sqrt e\,t=\sqrt{e\theta N},\quad
x_N=s\bar h_N+\tfrac12s^2\bar g_N,\qquad
\rho_D=x_N+\theta e\bar f_D,\quad\rho_B=\theta e\bar f_B.
\]

Although $t$ may grow, the physical graph parameter is $s$. N37 P(8.2) applies to this exact graph when $sN^3\le1$ and it lies in the fixed inverse ball. Let

\[
\bar m_N=\max_{\pm}\|-E_D[q\bar h_N^{\pm}]\|_X,
\qquad V_{\bar r}=(i/4)E_D[\bar r/\bar q].
\]

With the appropriate sign of $V_{\bar r}$, the inner increment differs from

\[
\theta e\{-E_D[q\bar f_D]+V_{\bar r}\}
\]

by an error bounded, after division by $\theta e$, by

\[
\frac C N+
\bar m_N\sqrt{\frac N{\theta e}}+
C\sqrt{\theta e}\,N^{13/2}
+C(\|x_N\|_{C^1}+\theta e).                                  \tag{2}
\]

These terms respectively pay averaging, the actual linear oscillation, the complete carrier/compensator Taylor remainder, and ordinary-control interactions. Indeed

\[
\|\operatorname{Rem}\|\le
C[s^3N^5+s^4N^8+(sN+s^2N^4)^3]\le Cs^3N^5,
\]

and the same full-map Hessian bounds the extra ordinary terms by

\[
C\theta e\|\bar f_D\|_{C^1}
(\|x_N\|_{C^1}+\theta e\|\bar f_D\|_{C^1}).
\]

Thus all ordinary/carrier, ordinary/compensator and higher interactions are included. Evolving metric and area effects belong to this exact physical-map remainder. The actual outer increment is $-\theta eE_B[q_B\bar f_B]+O_X((\theta e)^2)$, using $q_B$, with another normalized $C\theta e$ term. Both maps keep the same original load; no retuned map is substituted.

The remaining target dependence is explicit: the linear term in (2) contains $e^{-1/2}$. Moreover $\bar m_N$ depends on the normalized amplitudes **including the baseline**, so it need not decrease with $\|\bar r\|$; it is nonzero even at $\bar r=0$ for large $N$. Fixed frequency therefore does not suffice as $e\to0$. Its uniform bounds are $\bar m_N\le C_LN^{-L}$, with $C_L$ depending on the corresponding $B_m$, fixed kernels and geometry.

**A concrete useful-damping certificate.** Fix $\theta=\theta_0>0$. For the finite-order choice $N=\lceil e^{-1/14}\rceil$, at sufficiently small $e$, the $L=8$ linear bound and (2) give

\[
\|\mathrm{error}\|_X/(\theta_0e)\le C e^{1/28},\qquad
a_2/\theta_0\le C e^{9/28}.                                  \tag{3}
\]

Here $a_j$ is the sum, over both bodies, of integrated $C^j$ ambient-map speeds on their fixed collars. Its bound follows from

\[
a_j\le C_j[\sqrt{\theta_0e}\,N^{j+1/2}
+\theta_0eN^{j+4}+\theta_0e].                                 \tag{4}
\]

The fixed collar extension constants are included. This particular polynomial frequency is only a finite-order certificate.

For **one schedule controlling every fixed order**, define

\[
M_N=\sup_{\bar r\in\mathcal B}\bar m_N\le C_LN^{-L},\quad
N(e)=\min\{N\ge N_*:\sqrt N M_N\le\eta\sqrt{\theta_0e}\}.
\]

Choose $N_*$ beforehand to make $C/N_*\le\eta$. This selector exists without monotonicity or a lower decay law. For every integer $L\ge1$,

\[
N(e)\le C_{L,\eta,\theta_0}e^{-1/(2L-1)}.
\]

Hence it grows more slowly than every fixed negative power of $e$. The nonlinear and mixed terms in (2) tend uniformly to zero; its first two terms are at most $\eta$ each. Equation (4) yields, for every fixed $j$ and $0<\beta<1/2$,

\[
\boxed{a_j/\theta_0\le C_{j,\beta}e^\beta.}                    \tag{5}
\]

Finite derivative losses in fixed extension/regraph/forward estimates preserve this power, with their actual constants still charged. In particular $\beta=1/4$ is available at every fixed order. If the **actual** augmented residual direction

\[
e\{E_D[q\bar f_D]-E_B[q_B\bar f_B]-V_{\bar r}\}
\]

approximates $-\mathcal R$ within $e/8$, where $e=\|\mathcal R\|_X$, choosing $\eta$ small and satisfying the resulting same-body threshold gives

\[
\|\mathcal R^+-(1-\theta_0)\mathcal R\|_X\le\theta_0e/2.
\]

This implication does not establish that actual approximation hypothesis.

The native selector must not be silently retained. In its own complete observer norm, write the unscaled linear size as $\bar m_N^{\rm ph}$. Scaling gives $m_{e,N}^{\rm ph}=\sqrt e\,\bar m_N^{\rm ph}$ and native damping equal to this number. Its relative linear bound is $e^{-3/4}\sqrt{N\bar m_N^{\rm ph}}$, not a uniform useful-damping estimate. Equations (2)–(5) instead use N37's proved arbitrary-amplitude Taylor bounds to choose a different amplitude.

For a complete paid path use, for $0\le u\le1$,

\[
\rho_D(u)=us\bar h_N+\tfrac12u^2s^2\bar g_N+u^2\theta_0e\bar f_D,
\qquad\rho_B(u)=u^2\theta_0e\bar f_B.
\]

The integrated graph speeds satisfy (4); compensation is retained along the path. The same estimates bound intermediate observation increments by $C\theta_0e$. Small $C^2$ graphs preserve the fixed positive geometric margins and complete CB topology. Updated-area mean conditions, actual new annuli and uniform inverse/chart bounds are renewal obligations, not consequences of profile homogeneity.

**Scope:** the calculation exhibits no homogeneity obstruction at this fixed-body, bounded-normalized-profile level. Actual target occupancy, the actual residual satisfying its own body's threshold, and renewal with affordable constants remain unproved. This supplies neither the worker's whole actual-cost theorem nor a convergent physical trajectory. The neutral baseline has been paid, not discarded.

---

Complete honest reading ledger. All paths below are relative to project root `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`. This invocation is a bounded mechanism probe; earlier full-review credit is not relabeled as fresh reading.

- Read the entire current request and `activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL24_COMMON.md`. The initial home-relative `PROBLEM.md` lookup failed because this helper home has none; the project-root `PROBLEM.md` was then read completely. No new goal was inferred or created.
- Fresh context: current `OPERATOR.md` headers through line 80, with lines 1–59 redisplayed separately; `expert_guidance/GUIDANCE.md` current directions through line 60. Additional historical passages appeared in initially oversized output, without whole-document reading credit. No main-role actor instructions were executed.
- Read the complete pinned `materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md` (251 lines), its complete `READING_LEDGER.json`, and `SOURCE_INDEX.md` lines 1–45 and 139–149. Other index matches were discovery only. No archive-wide audit is claimed.
- Read the complete activation `INTERFACE.md`, `PHASE_ACTUATOR_BUDGET_ADVICE.md`, and `N48_WHOLE_ADVICE.md`. Their author/advice status and historical scopes remain unchanged. `rg` discovery of other phase/interface filenames or snippets is not credited as mathematical reading.
- Fresh native `fact_get(with_proof=true)` retrieved accepted `91c17995419db195`, including all S/P and predecessor ids. Entire S (141 lines) and the complete repaired main proof, P lines 1–976, were read: §§1–3 circulation/divergence/decomposition; §§4–5 fixed physical inverse and total compensation; §§6a–6e full calculus, DtN, density, commutator and mixed remainder; §§7–9 complete observer, arbitrary amplitude, costs and exclusions. The appended historical source library was retrieved, not freshly reviewed. The retained AUTHOR headings are historical; retrieval is from the native fact endpoint. Its two predecessor proofs were not newly opened.
- Native N37 S/P were compared with `subagents/sub66/reading_sources/phase_budget_20261023/91c17995419db195_{S,P}.md`; each local reading copy equals the fresh native field plus one terminal LF. This comparison succeeded on complete strings. The script's displayed `retrieval_truncated:true` was an incorrectly named check for presence of token-count metadata; it does not override the exact complete-string equality. No reading credit is assigned to omitted/truncated displays.
- Read the full prior `subagents/sub66/reading_sources/phase_budget_20261023/READ_BINDINGS.json` as provenance, not as a replacement for source reading. Its other native objects were not freshly retrieved in this probe.
- Fresh targeted N48 reading: `workers/stage11n/results/actual_step_n48/P.md`, lines 574–707, entire §7 and §8 heading. This checks the ordinary mixed estimate against the same physical map. The rest of N48 retains the previously completed whole-review ledger already received by main; no new whole review, native acceptance or amended scope is asserted. Its P hash still matches that reviewed version.
- No external primary text was newly opened. The cited Grubb/Taylor constructions were read within accepted N37's specialized proof; this advice adds no external theorem premise or new claim of independently checking those books. No fresh R18/R35/R31 or current first-H proof review is claimed.

Documentary SHA-256 checks:

| Document | SHA-256 |
|---|---|
| N37 S reading copy, native plus LF | `210ac2666700d1304573f2e87b34b368a1ed3d5a5d4d5ca503257df0a6350fee` |
| N37 repaired P reading copy, native plus LF | `39cecea703919c6569181621d6ef51648d2fbed18ddd551ecfdb195e969ec282` |
| N48 P | `bf90949bfa94c8d42609a8ece7bc88ec4515b4a8a0ec1c924440328fcb28ac4b` |
| Prior phase-budget advice | `e8b3bf436ead123f7719053ef2fd02dd0595d49dd3343607dd88cfe8da69a254` |
| Prior N48 whole advice | `a91ca5fa9560f0238e8da18db26417c260b48becd2cc4e2be0d7a4fade3ca9a9` |

No mathematical computation, gate, submission, new actor, Goal/model/account change, private-worker read, frozen-source edit, global-memory mutation or outward publication occurred. Only this requested advice file was created. The estimates are a bounded new deduction for subsequent worker scrutiny, not a fact-graph insertion.
