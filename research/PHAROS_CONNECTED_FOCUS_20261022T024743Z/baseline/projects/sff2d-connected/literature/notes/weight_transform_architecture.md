**W transform and dual-multiplier architecture — 2026-10-21**

Research advice only; no new native fact, verification, computation, source construction, or worker launch. New algebraic reductions below are proposed interfaces for checking, not accepted predecessors.

**Verdict.** At the abstract measure level, all finite exponential pressure signs retain a matrix Laplace-order condition on a *signed cumulative pressure*. They do not imply positivity of that cumulative pressure, positivity of the original source measure, complete monotonicity, or a positive cross-parameter kernel. Extra physical identities can supply richer multiplier tests; an actual-source exclusion still needs information from the complete exterior response.
Native `20f9e688b3a33c06` refutes C_W after exact zero rows. It neither proves nor refutes S_W. Nothing here decides S_W or duplicates max's geometric-optics/glancing screen.

**Exact information retained: abstract transform consequences.**
Fix one actual pair and one direction $a$, with all sources/phases referenced to the same original unit plane. Define the finite symmetric-matrix signed measure
\[
 \mu_a=(a\!\cdot\!x)_\#[(a\!\cdot\!\nu_\Omega)Q_\Omega Q_\Omega^Tds]-(a\!\cdot\!x)_\#[(a\!\cdot\!\nu_D)Q_DQ_D^Tds].
\]
Put $B_a(t)=\Delta P(t/2,a)=\int e^{ts}d\mu_a(s)$. Compact support makes this entire. The zero rows mean precisely $\mu_a(\mathbb R)=0$; by `f6548348a72fbee7` they encode complex backscatter and two real momentum equalities, not full far-field equality.
Since $B_{-a}(t)=-B_a(-t)$, positivity for every positive weight and every direction is exactly
\[
 L_a(t):=B_a(t)/t\succ0\quad(t\in\mathbb R\setminus\{0\}),\qquad L_a(0)=K(a)\succeq0.
\]
The value at zero is the removable limit; strictness at nonzero parameters does not force $K(a)\succ0$.
Let $R_a(s)=\mu_a((s,\infty))$. It is compactly supported and of bounded variation, including possible atoms of $\mu_a$. Distributionally $\mu_a=-dR_a$, hence
\[
 L_a(t)=\int e^{ts}R_a(s)\,ds,\qquad L_a^{(n)}(0)=\frac1{n+1}\int s^{n+1}d\mu_a(s).
\]
Thus the exact non-strict cone information is positivity of $\Psi\mapsto\int\operatorname{tr}(\Psi R_a)ds$ on the uniform closure, on a containing interval, of $\operatorname{cone}\{e^{ts}bb^T:t\in\mathbb R,b\in\mathbb R^2\}$; W additionally requires strictness on its generators for $t\ne0,b\ne0$.
This retains the full phase matrix: $L\succeq0\iff\operatorname{tr}L\ge|L_{11}-L_{22}+2iL_{12}|$. Testing only trace, or only the two coordinate phases, loses information.
These transform inequalities alone give no sign for arbitrary derivatives away from zero or arbitrary higher moments. At a scalar zero, ordinary analyticity/positivity imposes the corresponding even-order leading-jet condition; that is much weaker than an entire Hankel hierarchy.
The original $\mu_a$ cannot be a nonzero positive-semidefinite measure with zero total mass. Even $R_a(s)ds\succeq0$, which would be sufficient for the non-strict inequalities, is an additional assertion.
Positive exponential mixtures have nonnegative convex scalarizations on the height interval; their uniform closure cannot approximate arbitrary nonnegative localized bumps. Density of the *signed linear span* of exponentials does not transfer signs through negative coefficients.
All directions remain coupled: set $V_i=\nu_{\Omega,i}Q_\Omega Q_\Omega^Tds_\Sigma-\nu_{D,i}Q_DQ_D^Tds_\Gamma$. For $z=ta$,
\[
 \langle-\operatorname{div}V,e^{z\cdot x}\rangle=tB_a(t).
\]
Exact values of these entire transforms determine this compactly supported divergence distribution, not an abstract vector measure's divergence-free part. Knowledge of their signs is weaker still. One cannot treat the directional $\mu_a$'s as projections of one positive scalar measure.

**Primary results and their exact mismatch.**

| Result actually read | Required hypotheses; consequence | What W does not provide |
|---|---|---|
| Laplace-transform order: Tepedelenlioglu–Rajan–Zhang, §II.C, (5)–(7), [arXiv:1101.4617v1](https://arxiv.org/abs/1101.4617v1). | Nonnegative random variables; $E e^{-rX}\ge E e^{-rY}$ for every $r>0$. This is equivalent to the same expectation order for completely monotone tests whenever the expectations exist. | For each fixed $b$, the Jordan pieces of $b^T\mu_ab$ have equal mass and can be shifted/normalized to probabilities. This is only a scalar order interpretation; the original wall measures are signed. Neither CDF order nor positivity on all nonnegative tests follows. |
| Bernstein, §14 (72), with §6 Theorem E; [original paper](../papers/bernstein-1929-monotones.pdf). | After reversing the variable: $f\in C^\infty(0,\infty)$, $(-1)^nf^{(n)}\ge0$ for **every** $n\ge0$, equivalent to a positive Laplace measure on $[0,\infty)$; finite $f(0+)$ gives finite mass. | If $\operatorname{supp}R_a\subset[\alpha,\beta]$, apply this to $e^{-\beta t}L_a(t)$, scalarized in every $b$. All alternating derivative inequalities would recover positivity of the known $R_a(s)ds$ by uniqueness. W supplies only the zeroth inequality. |
| Exponential convexity: Bernstein §15, Theorem M/(85); Buescu–Paixão, published Definition 3.3/Theorem 3.4, [primary article](https://doi.org/10.1007/s11117-020-00784-4). | On an open interval $I$, continuity and nonnegativity of every quadratic form with entries $g(t_i+t_j)$, for all finite collections whose sums lie in $I$, characterize a positive bilateral Laplace measure. | The matrix version requires block positivity $[L_a(t_i+t_j)]_{ij}\succeq0$, allowing independent phase vectors at different indices. Pointwise $L_a(t)\succeq0$ is only the one-index test. Neither entire extension nor phase polarization at one weight supplies the missing cross-weight forms. |
| Matricial Hausdorff problem: Fritzsche–Kirstein–Mädler, [1701.04246v2](https://arxiv.org/abs/1701.04246v2), Theorem 2.4. | Given $\alpha<\beta$, $n\ge1$, and $q\times q$ data $S_0,\ldots,S_{2n}$, a nonnegative Hermitian matrix measure on $[\alpha,\beta]$ represents them iff both $[S_{i+j}]_{0\le i,j\le n}$ and $[-\alpha\beta S_{i+j}+(\alpha+\beta)S_{i+j+1}-S_{i+j+2}]_{0\le i,j<n}$ are positive semidefinite. | Here the candidate data are $S_j=L_a^{(j)}(0)$, with $q=2$. W does not give these block/localizing inequalities. A finite feasible truncation represents *some* measure, not necessarily the actual signed $R_a ds$. All orders plus compact-support uniqueness would be needed. |
| Fourier–Laplace continuation: Buescu–Paixão, published Theorems 5.3/5.5. | Holomorphy in a horizontal strip, plus positive-definiteness of a whole horizontal Fourier section, equivalently exponential-convex kernel positivity on the imaginary section, yields the unique positive representing measure. | “Positive on the real weight axis” is not this kernel condition. Analytic continuation determines values, but does not continue an inequality into Fourier positive-definiteness. |

No theorem above upgrades an inequality merely because every finite parameter was checked. Positive combinations or integrals of the existing W tests cannot exclude a pair that passes all of them; a new dual certificate must use a genuinely stronger physical identity or a larger justified test class.
A convex measure relaxation also forgets rank-one $QQ^T$, the common phase reference, normals attached to complete walls, and the nonlinear actual-source realization constraint. Feasibility in that relaxation is not physical realizability; failure to separate it is not failure of S_W.

**Two alternative mechanisms: formal interfaces, not actual-source conclusions.**
First, the matched-field identity has a *cross-weight* lift which ordinary exponential convexity misses. Let $\Phi=(\Re U_D,\Im U_D)^T$ on the actual annulus $A$, $s=a\cdot x$, and write
\[
 C_a(r)=\int_Ae^{rs}\Phi\Phi^Tdx,\qquad J_a(r)=\int_Ae^{rs}(\partial_a\Phi\,\Phi^T-\Phi\,\partial_a\Phi^T)dx.
\]
If the entire outer trace vanishes, integration by parts with both zero walls suggests the exact lift
\[
 \mathscr K_a(u,v)=\tfrac12L_a(u+v)-\tfrac{(u-v)^2}{4}C_a(u+v)+\tfrac{v-u}{2}J_a(u+v)
 =\int_A\partial_a(e^{us}\Phi)\,\partial_a(e^{vs}\Phi)^Tdx.
\]
Consequently all finite block matrices of this kernel would be positive semidefinite. Its diagonal is the paid W Gram; its off-diagonal includes an actual mass matrix and the skew two-phase current. It is **not** $L_a(u+v)/2$. For arbitrary actual pairs the displayed equality acquires outer-trace corrections; imposing it off match would repeat the historical error.
The source-derived left side can be formed using the same $U_D$, without new illumination. Signed superpositions across weights would permit axial phase profiles, with their derivative costs retained. This supplies a plausible stronger test architecture; no violation on an actual pair passing W has been established here.

Second, non-exponential multipliers have a transparent positive bulk criterion. This uses the generalized Rellich identity, not an inference from transform signs: [Spence–Kamotski–Smyshlyaev](https://people.bath.ac.uk/eas25/SpKaSm13.pdf), Lemmas 2.1–2.2 and 2.5–2.6.
For smooth real $\psi$, set $w=\psi'>0$, assume $(\log w)''\ge0$ on the entire height interval, and let $\mathcal B_{\psi,a}=\int\psi(s)d\mu_a(s)$. With two zero walls, the suggested factorization is
\[
 \mathcal B_{\psi,a}=\mathcal A_w:=2\int_Aw\,VV^Tdx+\tfrac12\int_Aw(\log w)''\Phi\Phi^Tdx,\qquad V=\partial_a\Phi+\tfrac12(\log w)'\Phi.
\]
This is positive definite on the actual two-phase span by the same compact zero-extension argument used in P002. Exponential $w$ recovers W. General log-convex $w$ must not be identified with a positive exponential mixture without checking exponential convexity.
The complete off-match version, using the native $E_a,T,N_\Sigma=\partial_{\nu_\Omega}\Phi$, is
\[
 \mathcal B_{\psi,a}=\mathcal A_w-\int_\Sigma\{\psi E_a+w\,\operatorname{sym}(TN_\Sigma^T)+\tfrac12w'(a\cdot\nu_\Omega)TT^T\}ds,
 \qquad\operatorname{sym}M=(M+M^T)/2.
\]
Thus even this enlarged multiplier family needs an estimate for the *whole* boundary correction. A compactly supported positive bump generally fails the log-convex condition; arbitrary localization is not free. The factorization alone is not a source-separation theorem.

**Precisely where the physical information must enter.**
For each complete wall $\Gamma_j$, the actual complex source is fixed by
\[
 q_j=\partial_{\nu_j}p-\Lambda_{j,\mathrm{out}}(p|_{\Gamma_j}),\qquad U_j=p-S_{\Gamma_j}q_j,
\]
with the full outgoing exterior map and the zero extension inside the material. This retains all modes and needs no interior nonresonance. On $\Sigma$, $N_\Sigma-Q_\Omega$ is the realification of $\Lambda_{\Omega,\mathrm{out}}T_c$, where $T_c=U_D|_\Sigma$; realification couples the two phases.
An additional hypothesis capable of upgrading the *abstract* tests would be full Hankel/localizing positivity for this same source-derived $R_a ds$, or all Bernstein derivative inequalities above. These are concrete stronger hypotheses, not consequences of connectedness or of four scalar rows; even proving them would still require a contradictory source property to obtain exclusion.
For a *physical dual* proof, the missing input is instead a signed estimate on the actual trace class for the full correction above, or on the cross-weight kernel defect, using $q=(\partial_\nu-\Lambda_{\rm out})p$ on the entire single Jordan wall. A negative quadratic form of a necessary matched kernel, or a nonpositive $\mathcal B_{\psi,a}$, could then separate. Abstract passivity controls a radiative imaginary pairing; it does not supply these weighted real cross-term estimates.
The cited coercivity paper illustrates the extra cost: its 2D Condition B requires a piecewise $C^3$ vector field on both sides, $Z=C_\Gamma\nu$ and matching divergence on the wall, $Z=x$ near a surrounding sphere, and nonnegative symmetric gradient throughout. Theorem 3.2 yields high-frequency coercivity. An arbitrary complete smooth Jordan wall at the original fixed $k$ supplies neither this vector field nor that frequency hypothesis.
C093–C095 is positive architectural evidence that the same global plane permits flexible physical local illumination and exact coupled compensation. The relevant distinction here is that *all* source support must lie on the one complete Jordan wall: a theorem must use that fact to restrict its full response. Local illumination rigidity, local phase signs, or a central two-wall inverse cannot substitute for it. The historical disconnected 3D construction is not a 2D pressure theorem or an all-weight example.

**One bounded unpaid probe, if main judges it useful.**
Audit the source-derived **two-weight, two-phase block** $[\mathscr K_a(u_i,u_j)]_{i,j=1}^2$, with distinct real $u_1,u_2$, against the complete actual exterior response. Derive its exact nonzero-trace defect, then seek a signed estimate using the full single-Jordan equation $q=(\partial_\nu-\Lambda_{\rm out})p$ that is unavailable to positive mixtures of diagonal W tests. The decisive output is a source-sensitive negative-block criterion or a precise demonstration that only the old unconstrained response remains; writing down the Gram lift alone is not progress. No geometric-optics deformation, actual pair construction, original counterexample search, extra data, or computation is proposed. I do not recommend a second probe merely to package the non-exponential identity.

**Reading ledger and evidence boundary.**
All paths below are in this project. Papers actually used were saved with extracted text in `literature/papers/`; external queries contained only public mathematical terminology.

- Context read: fixed `PROBLEM.md`; current `expert_guidance/GUIDANCE.md`; `ROUTES.md` W; `tasks/max_weight_separator_20261021.md`; both specified history/interface notes. C093–C095 reuse here is at the supplied positive-interface note's precise scope; its 2044-line proof was not independently reread in this helper.
- Native graph: `fact_graph/facts/f6548348a72fbee7.md`, complete statement and proof A–D; `20f9e688b3a33c06.md`, statement only. MCP `fact_get`/`gm_search` returned tool errors, so these were read directly without modifying graph or memory. No construction proof was duplicated.
- Historical root: `materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/`, supplied commit `a3331d9111f12cbdccee1ec8171929016b26866d`. Read `results/frozen/P_002/P002/PERSONAL_DERIVATION.md` §§1–6; `MAIN_002/MAIN002/PERSONAL_DERIVATION.md` §3 statement/proof and §§5.1–5.2; `MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md` §3 in full; `MAIN_001/PERSONAL_DERIVATION_001.md` §6; `R_003/R003/REVIEW_MATRIX.md` in full. Paths after the first are relative to `results/frozen/`. P002's exact SHA256 is `3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c`; other bindings are in `history_r017_interfaces.md`.
- [Bernstein, *Sur les fonctions absolument monotones*, Acta Math. 52 (1929)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5418-11511_2007_Article_BF02592679.pdf): saved `bernstein-1929-monotones.pdf/.txt`; read §14 pp.55–56, (72), and §15 pp.60–63, quadratic-form argument, Theorem M and (85). The original uses absolute monotonicity on the negative half-axis; reversal gives the convention above.
- [Buescu–Paixão, Positivity 25 (2021), 731–750](https://doi.org/10.1007/s11117-020-00784-4): saved `buescu-paixao-2021-positive-definiteness.pdf/.txt`; read Definition 3.3, Theorem 3.4, Corollary 3.5, Definition 5.1 and Theorems 5.3/5.5. Earlier `1801.09537v1.pdf/.txt` was also read in those sections; final theorem numbering is used. The paper locates representation proofs in its cited earlier work; Bernstein's original approximation mechanism was read separately. Widder's 1934 original PDF returned 403 and is not claimed read.
- [Fritzsche–Kirstein–Mädler, arXiv:1701.04246v2, 25 January 2017](https://arxiv.org/abs/1701.04246v2): saved `1701.04246v2.pdf/.txt`; read §2, measure definitions, Theorems 2.3–2.4 and their stated proof provenance/perturbation mechanism. The referenced original 2006/2007 proofs were not separately read; no Schur-algorithm or optimization claim is imported.
- [Tepedelenlioglu–Rajan–Zhang, arXiv:1101.4617v1](https://arxiv.org/abs/1101.4617v1): saved `1101.4617v1.pdf/.txt`; read §II.A–C, especially (5)–(7). Used only for order conventions and the completely monotone test class, not wireless results; measure representation is taken from Bernstein, not the paper's informal density notation.
- [Spence–Kamotski–Smyshlyaev, author manuscript dated 5 February 2014](https://people.bath.ac.uk/eas25/SpKaSm13.pdf), published CPAM 68 (2015), 1587–1639: saved `spence-kamotski-smyshlyaev-2015-coercivity.pdf/.txt`; read Lemmas 2.1–2.2 with product-rule proof, Lemmas 2.5–2.6, Conditions 3.1/A/B, Theorem 3.2 and Remark 3.7. No high-frequency estimate is used for the original fixed $k$ class.
- Search coverage: theorem search for matrix CM/exponential convexity, then primary-source searches for bilateral representation, matrix Hausdorff conditions, Laplace order and general Morawetz multipliers. Latest displayed arXiv versions checked; published Buescu–Paixão supersedes its preprint numbering. No claim of an exhaustive literature search or impossibility of stronger source methods.
