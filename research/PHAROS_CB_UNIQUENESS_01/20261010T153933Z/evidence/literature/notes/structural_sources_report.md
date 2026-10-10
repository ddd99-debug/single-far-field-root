**Structural source audit — advice only.** Read PROBLEM.md, GUIDANCE.md and RESEARCH_REVIEW.md first, then all ten requested source files. This report identifies supplied arguments and their limits; it creates no proof fact or verification certificate. R007 and R033 are byte-identical copies of the complete C033 dependency.

The common physical hypotheses are: fixed $k>0,d\in S^2$, the same coefficient-one $p=e^{ikd\cdot x}$, bounded one-sided embedded smooth obstacles, connected **own complete exteriors**, actual sound-soft fields zero on every original wall, outgoing scattered parts, and equal full complex far fields. Write $E$ for the unbounded common-fluid component. C033/C044 allow disconnected materials and boundaries; T030 additionally assumes nonempty, distinct CB obstacles, with each material and entire boundary connected. No argument below assumes genus zero or nonresonance.

| Source dependency | What it carries |
|---|---|
| R007 = R033, Lemma 1 → A → B → C–E | Finite boundary order; no tangent secondary sheet; exposed contact classification; component propagation; closed transverse circles and rational angles. |
| R007 + R008 §§2–4,6 → R009(A),(B),(D) | Complete outer-component exhaustion when $T=\varnothing$, actual hybrid gluing, nonempty material overlap, structural dichotomy. |
| R033 + R031 §§1–5 → R032(1) | Whole-wall inclusion in the support of the actual difference. |
| R031 §§1,5–8 → R032(2)–(4) | Compact connected support, same-side relative-source non-silence, exact real-cutoff rigidity. |
| R028; R029; R030; R036 | Respectively: hidden visibility obstruction; scoped energy bookkeeping; actual-source seam regularity; hidden resonance despite complete-material nonresonance. These are scope checks, not additional uniqueness premises. |

**Exact N/X reduction and its load-bearing steps.** For a hypothetical distinct same-data original CB pair, the supplied chain gives precisely either, after relabeling,

\[
\overline{D_-}\Subset D_+,
\qquad\text{or}\qquad
T\ne\varnothing,
\]

where $T=\Gamma_1\cap\Gamma_2\cap\partial E\cap\{\nu_1\not\parallel\nu_2\}$ is a finite disjoint union of smooth embedded circles. On each circle, $\arccos(\nu_1\cdot\nu_2)\in\pi\mathbb Q\cap(0,\pi)$ is constant.

R007/R033 Lemma 1 (lines 31–106) establishes finite order without analytic walls: harmonic lifting, shifted centers $Ar^2e_n$, a nonnegative signed Rellich boundary term, and summable dyadic errors yield a power lower bound. Lemma A uses this to exclude a tangent second zero sheet on any accumulating **open** set, without a cone or thickness assumption. Lemma B uses only accessible common-fluid strips; Lemmas C–D make exposed coincidence clopen and exclude accumulation of transverse curves onto tangencies. Lemma E uses common true-side jets, a nonzero leading harmonic polynomial vanishing on two tangent planes, and continuity into the rational angles. It claims neither constant vanishing order nor convergent boundary Taylor series.

R008 §2 identifies every original material component with the bounded side of one complete boundary component, using connected own exterior. With $T=\varnothing$, §3 proves exposed boundary components are entire components and their enclosed solids exhaust $D_1\cup D_2$. Its decisive steps are $E=G_H$ (line 25), exhaustion (27), and strict separation of each noncommon inner cluster (29). Hidden common-fluid cavities are excluded here by topology and exposed-contact rigidity, not by extending equality into them.

R008 §4 glues **actual** fields through separated full outer collars; its empty-intersection contradiction uses nonzero scattering of the nonempty original obstacle. Section 6, line 80, shows empty material overlap forces $T=\varnothing$, so §4's contradiction applies to arbitrary matched pairs. For CB, connected materials and nonempty overlap make the union connected; exhaustion therefore has one outer solid, itself an original material. Distinctness excludes the common-solid alternative, and line 29 gives strict nesting of the **original pair**. General disconnected C044 only gives recombined nested members; this CB specialization is essential.

**Exact whole-wall support statement.** With material-to-fluid normals, set

\[
W_j=\mathbf1_{G_j}U_j,\quad V=W_1-W_2,\quad
LV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2},\quad
q_j=\partial_{\nu_j}U_j,\quad L=\Delta+k^2.
\]

R032 asserts $V\in H^1(\mathbb R^3)$ has nonempty compact connected support $S\supset\Gamma_1\cup\Gamma_2$. On every same-material-side common open patch, $q_1-q_2$ is not identically zero on any open subpatch, including hidden patches. If real $\chi\in C_c^\infty$ satisfies $L(\chi V)=\chi LV$, then $\chi=b$ on $S$ and $\chi V=bV$.

R031 §2 first rules out an actual $q_j$ vanishing on an open own-wall patch, by zero extension and continuation in connected $G_j$. Section 4 proves an important conditional interface: equality in **any independently known common-fluid component $J$** plus one same-side common wall patch adjoining $J$ implies $D_1=D_2$. Its clopen proof uses connected entire boundaries and R033's tangent-sheet lemma. Section 5 turns an ambient zero neighborhood of $V$ into precisely this situation; opposite material sides instead contradict nontriviality of an actual field. Thus hidden equality is obtained only where the assumed zero neighborhood supplies it.

Section 7 separates the entire compact support, assigns each connected whole wall to one side, and rules out a compact field carrying one complete actual source by comparison with the global outgoing extension $W_j-p$. Section 8 uses the real-cutoff energy identity and this same whole-source argument. Neither support connectedness nor source non-silence supplies positivity, connected interior, positive connecting width, or $\operatorname{supp}(LV)=\Gamma_1\cup\Gamma_2$.

**Smallest usable X interfaces.**

1. Retain the global $H^1$ distributional equation above, all actual $q_j$, and equality only on $E$. Smooth original-wall traces may be handled in $H^{1/2}$, conormals in $H^{-1/2}$. R031 §7 also identifies $W_j-p=-\mathcal S_jq_j$; hence actual sources retain $\mathcal S_jq_j=p$ throughout the complete material, including its phase and coefficient.
2. At exposed transverse circles, use common one-sided jets and finite leading order. R030 §3 gives $q_1=q_2=0$ there from the common gradient and distinct normals. No analogous conclusion holds at hidden seams without equality there. These data do not supply curved-wall reflection, analytic continuation through material, or finite-dimensional monodromy.
3. Use R031 §4 only after independently proving equality in the chosen $J$. R028's explicit materials diffeomorphic to balls have hidden common fluid and disconnected portions of a whole wall lying in opponent fluid, separated by a buried belt. It supplies no matched pair; it blocks topology-only propagation along a connected wall.
4. R029's hidden-cell formulas assume no shared open wall and a finite transverse/Lipschitz comparison geometry. Under those hypotheses, $I_{1,H}=\overline{I_{2,H}}$ and $Q(V)=2\sum_H\operatorname{Re}I_{1,H}$; this is Green's identity, with no sign. Global distributional bookkeeping remains the safer general interface.
5. R030 §§1–4 gives the seam kink coefficient $\mp\sin\beta\,q_{\rm opposite}$. Across a transverse chart, the cross trace is $H^{3/2}$ exactly when the opposite actual normal vanishes along its seam. Generally retain $H^1$ for $V$: nonzero surface sources forbid global $H^2$.
6. R036 §§2–4 retains a resonant hidden component while removing complete-$D_2$ resonance. Hidden-only densities cannot equal the complete actual $q_2$, because they vanish on an exposed open patch. Coupled exposed/hidden/material source defects remain unexcluded.

**Verification needs and first missing bridge.** I found no definite internal gap in the supplied C033/C044/T030 chain during this bounded read. Before using it as evidence, workers should verify the finite-order signed-frequency argument, component exhaustion, and the patch propagation for arbitrary known $J$ with their exact hypotheses. A concrete scope gap would arise if R029's finite Lipschitz-cell setting were inferred from C033: C033 controls only **exposed** intersections, not all hidden intersections. The unresolved X arrow is a new restriction on the complete actual Cauchy/source system forcing incompatibility; finite rational-angle jets, support, and hidden Green identities do not provide it.
