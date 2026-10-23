**ADVICE_ONLY — sub65 — completed 2026-10-23 11:15:15 UTC — execution_backend: PHAROS**

**The width can be certified at first order; the uniform DtN price remains missing.** An inner Green representation gives an explicit strip exceeding $T=\log(32/19)$ for $q_0$, hence for $g_1=-fq_0$. A checked nonzero-data reflection application also gives that width for each actual fixed-mode DtN trace. What remains unpriced is the DtN bound's dependence on mode and Taylor order. This is an application certificate for a worker to verify, not a new native fact or a proof of the moving family.

Native inputs are **b0d83d237e1e7fff** (actual fixed $W$ on $G_{C_{237/(50k)}}$, including its $M_j$ bounds), **ac6edaca56e3ddfa** (the actual fixed finite polynomial $f$), and **9c6765dbbdd8695f** (complete outgoing inverse, shape derivative, and Green representation). Their historical AUTHOR headers do not change their native acceptance. No AUTHOR moving-family claim is used.

**An explicit width from actual Cauchy data.** Use dimensionless coordinates and put
\[
c=\frac{1899}{400}=\frac{19}{4}-\frac1{400},\quad
T_*=\log\frac8c=\log\frac{3200}{1899},\quad
\Delta=T_*-T=\log\frac{1900}{1899}>0.
\]
Choose once
\[
S=T+3\Delta/4,\qquad L=T+\Delta/2,\qquad s=T+\Delta/4.
\tag{1}
\]
Thus $T<s<L<S<T_*$. The inner torus $\Gamma_c$, of major radius $32$ and minor radius $c$, lies inside the **already bounded** native housing neighborhood $K_h$ after scaling; it is not an assumed new continuation surface.

Let $\widetilde W(z)=W(z/k)$, $p_1(z)=e^{iz_3}$, and retain the actual traces
\[
\psi=(\widetilde W-p_1)|_{\Gamma_c},\qquad
\chi=\partial_{\nu_c}(\widetilde W-p_1)|_{\Gamma_c}.
\]
The outgoing field outside $\Gamma_c$ has the complete representation
\[
\widetilde W(z)=p_1(z)+\int_{\Gamma_c}
 [\partial_{\nu_y}\Phi_1(z-y)\psi(y)-\Phi_1(z-y)\chi(y)]\,dS_y.
\tag{2}
\]
This uses both actual traces, not a freely selected density. It is the arbitrary-Dirichlet Green identity in native 9c, applied to this fixed legal inner torus.

For the complexified original wall
\[
z=((32+8\cos\zeta)\cos\phi,(32+8\cos\zeta)\sin\phi,8\sin\zeta),
\quad \zeta=\theta+i\eta,
\]
with real $\phi$, its real part has distance $8\cosh\eta-c$ from $\Gamma_c$, and $|\operatorname{Im}z|=8|\sinh\eta|$. Consequently, uniformly in **every** source point,
\[
\operatorname{Re}[(z-y)\cdot(z-y)]
\ge64+c^2-16c\cosh\eta
\ge d_S^2:=64+c^2-16c\cosh S>0.
\tag{3}
\]
The square root with positive real part therefore gives a single holomorphic kernel on the entire strip $|\operatorname{Im}\zeta|\le S$, with a small open neighborhood. Formula (2), including its derivatives, defines the actual continuation there by agreement on real points.

This also prices its size. Let $K_1,K_2$ be the respective suprema of $|\nabla_z\Phi_1|$ and $|\nabla_z\partial_{\nu_y}\Phi_1|$ over the compact set in (3), using $\Phi_1(w)=e^{i\sqrt{w\cdot w}}/(4\pi\sqrt{w\cdot w})$. With $d=d_S$ and $R=64+c+8e^S$, direct kernel differentiation gives
\[
K_1\le \frac{e^R}{4\pi}R(d^{-2}+d^{-3}),\qquad
K_2\le \frac{e^R}{4\pi}
[d^{-2}+d^{-3}+R^2(d^{-3}+3d^{-4}+3d^{-5})].
\]
Since $|\Gamma_c|=128\pi^2c$,
\[
\sup_{|\operatorname{Im}\zeta|\le S}|q_0(\zeta)|
\le B_q:=ke^S\{e^{8\sinh S}
+128\pi^2c(K_2\|\psi\|_\infty+K_1\|\chi\|_\infty)\}.
\tag{4}
\]
Here $\|\psi\|_\infty\le M_0+1$ and $\|\chi\|_\infty\le\sqrt3M_1/k+1$, using native $M_j$. The prefactor accounts for the complex normal and physical scaling.

For $\|h\|_{A_s}=\sum_\ell e^{s|\ell|}|\widehat h_\ell|$, contour shifting gives
\[
\|\partial_\theta^j q_0\|_{A_s}
\le B_q\sum_{\ell\in\mathbb Z}|\ell|^j e^{-(S-s)|\ell|},
\tag{5}
\]
with the $j=0$ factor interpreted as $1$. Multiplication by the actual finite polynomial pays $g_1$ and its tangential derivatives by the corresponding finite sums of $|f_{\ell m}|e^{S|\ell|}$. Its degree and coefficients need not be guessed; no finite meridional cutoff for $q_0$ is asserted.

**The actual DtN trace.** Let $u_m$ be the $m$-th azimuthal mode of the actual outgoing $u_1=E_B^+g_1$, and set
\[
F_m(t,\theta)=\sqrt{32+8e^t\cos\theta}\,u_m(t,\theta).
\]
Mode separation is exact because the reference torus and its outgoing inverse are rotationally invariant. In $(a,b)=(t+i\theta,t-i\theta)$, the equation is
\[
F_{m,ab}+c_mF_m=0,\quad
c_m=64e^{a+b}\left[\frac14+
\frac{1/4-m^2}{(64+8e^a+8e^b)^2}\right].
\tag{6}
\]
Take the exterior rectangle $0<t<L,\ |\theta-\theta_c|<1/4$, its reflection across $t=0$, and their common open arc. These are adjacent Jordan domains with injective reflection $G(a)=-a$; on the doubled product, $L<\log(7/4)$ keeps the coefficient denominator away from zero.

The important **data** check is now paid. Write $h_m(\theta)=\sqrt{32+8\cos\theta}\,g_{1,m}(\theta)$. It is holomorphic on the full strip of width $S$; the gauge is nonzero since $\operatorname{Re}(32+8\cos\theta)\ge32-8\cosh S>0$. On the doubled product,
\[
F_{m,a}-F_{m,b}+i h_m'((a-b)/(2i))=0
\quad\text{along }t=0.
\tag{7}
\]
The boundary coefficients are $1,-1,0$, both derivative coefficients nonzero; the datum is holomorphic because $|\operatorname{Im}((a-b)/(2i))|<L<S$. The actual exterior solution is smooth up to the arc by native 9c.

These meet **Carleton, Lemma 2.2, pp.51–60**, with Definitions 0.1/1.1/2.2 and the disjoint-side convention. Applied to real and imaginary parts, it supplies the actual solution's holomorphic extension on the doubled product. This uses the proved first-order boundary version, rather than relying solely on the Dirichlet remark. [Primary dissertation](https://ntrs.nasa.gov/api/citations/19730023750/downloads/19730023750.pdf).

At $t=0,\ \theta=\theta_r+i\eta$, the product coordinates have real parts $-\eta,+\eta$. Thus both $F_m$ and $F_{m,t}$ extend for $|\eta|<L$. Overlaps and periods agree with the same original exterior solution. The actual relation is
\[
F_{m,t}(0,\theta)=\frac8k\sqrt{\rho_0}\,(\Lambda_Bg_1)_m
+\frac{4\cos\theta}{\sqrt{\rho_0}}g_{1,m},
\qquad \rho_0=32+8\cos\theta.
\tag{8}
\]
Hence the normal trace also belongs to $A_s$. This is not inferred from coefficient analyticity alone.

For this fixed $B,k$ there is a precise **finite-mode**, but still unpriced, operator bound:
\[
\|\Lambda_{B,m}h\|_{A_s}\le C_m(S,s)\|h\|_{H^\infty(S)},
\qquad C_m(S,s)<\infty.
\tag{9}
\]
Indeed the reflection works for every periodic $h\in H^\infty(S)$. On smaller strips it yields $A_s$ membership. Its graph is closed: input convergence implies convergence in every real smooth norm, native 9c gives real DtN convergence, and an $A_s$ limit is identified by its real trace. The closed graph theorem gives (9). For the actual finite support $|m|\le M$, its maximum is finite, so **the actual first-order Cauchy norm required by the previous estimate is finite on one fixed width $s>T$**.

**Remaining input for R4.** Equation (9) gives no bound on $C_m$ as $|m|\to\infty$. Neither Carleton's statement nor native 9c's smooth estimates supply the spectral price. A uniform estimate such as $C_m\le C(1+|m|)^r e^{C|m|}$, together with control of width loss and the actual higher boundary recursion, remains to be established. Even that operator estimate alone does not prove geometric Taylor growth. R4 still needs an actual fixed-strip bound
\[
\sum_{|m|\le nM}D_{n,m}\le CB^n
\]
or a sufficient root bound for the continued coefficients. There is no common moving-family conclusion here.

There is a concrete limitation of a **particular representation**, not of the field: the unshifted free-space layer on the original wall encounters its characteristic cone for every $\eta>0$. At $\theta=0$, a real wall point on the outer equator gives zero complex squared distance when
\[
1-\cos\phi=\frac{\cosh\eta-1}{5(4+\cosh\eta)}.
\]
Thus that pointwise kernel estimate cannot prove a strip. Moving the representation to the already paid inner surface fixes this for $q_0$. Likewise equality at $T_*$ in (3) only limits this kernel bound. Neither collision, nor an $e^{Cm^2}$ majorant, establishes a singularity of the actual field.
---

**Complete source/read ledger — separate from the synthesis word limit**

Reader: sub65, in its existing native home. No reading credit is transferred to main. Main's complete receipt of the preceding report is confirmed by a fresh full read of GM **a6ad4c082006e4b8**; this does not make that advice a fact.

Path abbreviations, all absolute:

- P = `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`
- H = `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub65`
- A = `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022`
- LIT = `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers`
- PIN = `P/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858`
- OLD = `H/MOVING_DEEP_READBACK`; NEW = `H/DEEP_DATA_STRIP_READBACK`.

Ranges below refer to the existing saved text files. Retrieval and byte comparison are not substantive reading. Truncated displays receive no whole-file credit.

| Direction/context | Actual fresh reading |
|---|---|
| Current user assignment and supplied AGENTS contract | Complete. This bounded ADVICE_ONLY task overrides main-role actor/Goal workflows; no new round or gate authorized. |
| P/PROBLEM.md | Complete. Initial relative `PROBLEM.md` and `OPERATOR.md` reads in H returned absent; the explicitly authorized project files were then used. |
| P/OPERATOR.md | Controlling lines 1–70 restored separately without truncation. Initial 1–180 display included history, but no whole-file credit. |
| P/expert_guidance/GUIDANCE.md | Controlling lines 1–46 separately and completely read. Earlier whole/1–100 displays were truncated; remaining historical sections are not claimed freshly read. |
| A/PARALLEL24_COMMON.md | Complete. Accepted/author distinctions and protected scopes preserved. |
| PIN/PHAROS_LONG_TERM_TASK.md | Complete 1–251 in two bounded reads, 1–135 and 136–251. No goal edit or reinterpretation. |
| PIN/SOURCE_INDEX.md | Opening provenance/current-object rows visible in the initial truncated display; relevant native table 29–46 restored fully. Final external-source/read-accounting paragraphs were also visible. Not a complete 149-line read or an archive reread. |
| PIN/READING_LEDGER.json | Complete 67 lines. Its historical reader credits are not inherited. |
| A/TASK_closuredeep_moving_outer_domain.md | Complete. R4 owns the full moving-family question; this report is only an input audit. |
| A/MOVING_DEEP_PRIMARY_METHOD_ADVICE.md | Complete preceding synthesis and complete ledger. Its earlier primary reads remain earlier reads. |
| P/literature/notes/MOVING_DEEP_PRIMARY_METHOD_SOURCES_20261023.md | Complete existing method/source note. Advice, not an accepted theorem. |
| H/CARLETON_SCALAR_DEPENDENCY_ADVICE.md | Complete existing dependency audit; fresh primary rereads are listed below. |
| File indexes / rg hits / tool metadata | Locators only. Searches were confined to H, this activation and this project's literature. No worker-private memory or results tree was inspected. |

**Native graph access and exact binding.** Fresh pinned-default `fact_get(with_proof=true)` succeeded for b0, 9c and ac6. Their complete returned statement/proof strings were compared with the preserved OLD S/P files: each file equals its native string plus exactly one final LF. All six comparisons were true. See [NATIVE_COMPARISON.json](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub65/DEEP_DATA_STRIP_READBACK/NATIVE_COMPARISON.json). This grants no extra proof-reading credit and changes no acceptance.

| Native object | Fresh substantive scope |
|---|---|
| b0d83d237e1e7fff | Full S. P 1–73 and 223–420: actual reduction/exterior source representation, chart compatibility, exact imported local formula, exterior-only reflection and housing bounds. Other proof bytes fetched/compared, not credited as a new whole-P audit. |
| 9c6765dbbdd8695f | Full S. P 74–168 (embedded carrying statement), 169–337 (complete inverse and actual first shape derivative), 590–642 (layer identity and smooth DtN parametrix). Other rg matches were locators. Its 146436-character P was fetched and compared, not wholly reread. |
| ac6edaca56e3ddfa | S 1–95, including actual torus, q0, Poisson convention and fixed finite polynomial selection. Remaining S/P fetched and byte-compared only. No new entire proof reading claimed. |
| GM a6ad4c082006e4b8 | Entire entry and evidence. Saved at NEW/MAIN_RECEIPT_a6ad4c082006e4b8.json. It is main's documentary receipt, fact_id null. |
| Native search | Query `torus analytic strip Poisson Dirichlet Neumann reflection`, six locators: be009316fe50f7a8, 34fbf721b9d4334b, b0d83d237e1e7fff, edd0edcc980e8fcc, 0344a2af43a272ae, affc6ad13adab66d. Returned snippets/some statement text are search context only. In particular the new 34fb hit is not a dependency or an audited price result here. Saved locator receipt in NEW. |

S/P SHA-256 values of the unchanged, native-matched OLD copies:

- b0 S: `d460c2454b59036d1ff5367d9d0dea6cb1c491593de07d6976db0e4f334cb69a`
- b0 P: `d093746f149784a0c3e966e578723ad422e94bdaeebe92d788c951750f314e8c`
- 9c S: `43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b`
- 9c P: `10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07`
- ac6 S: `438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576`
- ac6 P: `f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661`

**Existing primary sources — exact fresh scope.** No new paper was downloaded, no existing extraction overwritten, and no inaccessible source promoted into evidence.

| Primary source | Fresh read and use |
|---|---|
| Oleg Carleton, UCSB dissertation, June 1972, NASA-CR-135667 / NTRS 19730023750 | Existing LIT/NASA_19730023750_Reflection.txt lines 401–568, 1709–1825, 2620–3172, in bounded reads. This includes definitions/conventions and the complete text of Lemma 2.2's statement and proof, printed pp.51–60. The existing LIT/sub65_Carleton_p52.png was freshly viewed to check conjugation bars, coefficients and the full product conclusion. Other pages' formulas were read in OCR; this is not a fresh image audit of every formula or a complete dissertation read. The main new application uses the first-order boundary condition with coefficients 1 and -1. |
| Carleton web access | Reopened the same official NASA PDF URL through web; title/version and opening material displayed. No fresh whole-PDF read credit beyond the local ranges above. The original-book Vekua dependencies were not newly obtained or read. |
| J. M. Melenk, *Operator Adapted Spectral Element Methods I: Harmonic and Generalized Harmonic Polynomials*, ETH report 97-07, May 1997 | Existing LIT/Melenk_1997_07_Bergman_Vekua.txt lines 1–135 and 1164–1375: opening, §3.1, Theorems 3.3/3.7/3.8 and beginning of supporting estimates. Consulted as a cross-check on product complexification and fixed-operator norm scope. It is **not a carrying citation** for (9); no explicit m-growth estimate was extracted and the full proof of Theorem 3.8 was not read. The journal-version file was merely located, not read. |
| Savina, Grenier–Nguyen, Nicholls–Reitich, Vekua book and other earlier leads | No fresh primary reading this invocation. Their descriptions in the previous report/note are historical context only; no new theorem imported from them. The previous mode-scaled estimate remains advice. |

Primary PDF/text hashes, checked afresh:

- Carleton PDF: `9303600a23ec836f8f190d03293a11fdcae47b5d53b6946d4054ab3457c041e1`
- Carleton text: `d47097253fb879232d94f81cfa53616b9b319680d572bd61de0dd3ab84e9e523`
- Melenk 97-07 PDF: `fa8a1d2894d3809c588896ed0264c939ab2da20b2197a3770c1938cdad6cf4c4`
- Melenk 97-07 text: `d57200d154bd8356ada178a9b45b3cc98ffef1be1d225d961f4e73144241ed43`

**Claim and cost boundaries.** Equations (1)–(9) and the layer-collision calculation are this helper's new analytical synthesis, not accepted additions to the fact graph. q0's bound uses native M0/M1 at their fixed-field scope. The polynomial is the actual ac6 polynomial, with no uniform bound in its selected degree invented. The normal-trace conclusion uses an explicitly matched external primary lemma; its cost C_m is finite but not spectrally priced. No geometric Taylor majorant, renewed physical source class, real control price, exact pair, or invariant iteration is claimed. Main/closuredeep must decide whether to incorporate and verify this certificate within the whole consumer.

**Writes and preservation.** Outputs are this new advice file and NEW documentary binding/hash records, including [SOURCES_AND_OUTPUT.sha256](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub65/DEEP_DATA_STRIP_READBACK/SOURCES_AND_OUTPUT.sha256). Final readback checks the full delivered body, the synthesis word limit, and absence of accidental control characters. All prior packets, literature files and native stores were left unchanged. No mathematical computation, fact submission, GM write, gate/service/actor launch, Goal/model/account operation, private-worker access, other-project access, outward message or publication occurred. This is one bounded return with no automatic successor.
