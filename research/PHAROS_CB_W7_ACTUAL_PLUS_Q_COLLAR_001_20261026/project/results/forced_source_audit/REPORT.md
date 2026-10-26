**W7 bounded forced-source mechanism audit — 2026-10-26**

Exploratory source advice from sub2. This is not a proof, independent correctness review, fact submission, or decision to freeze the candidate. Paths and line numbers below refer to the W7-local files read in this audit.

**Answer.** The inspected sources contain useful inhomogeneous estimates: a complete complementary inverse, an aperture-supported background estimate, and an energy-dual inverse for the limiting mouth cell. None of these, as stated, estimates the actual collar-forced, physically loaded and observed composition on the frozen interval. The precise missing bridge is a quantitative conversion of the remaining **normal wall load**, or its equivalent pulled volume defect, into those favorable forcing/trace norms on the transported geometry. Thus “the old proof has no forced estimate” is too broad. “No supplied estimate controls this particular forced composition at the required amplitude” is supported by the inspected text.

**1. Exactly where the receiver proof uses homogeneity.**

In [BE009](../../materials/W5_FIXED_b9a22aff/project/literature/sources/be009316fe50f7a8.bound.md), §6, lines 710–733, the receiver includes every outer stub and rounded mouth and the complete exterior up to the outgoing sphere. Its form has no artificial-cut boundary term. Equation (6.2),

\[
\operatorname{Re}a^E_{\rm rec}(w,w)\ge c\|w\|_{H^1(\rm rec)}^2,
\]

is restricted to **homogeneous outgoing receiver solutions with zero material-wall trace and arbitrary admissible complex cut traces**. It is not coercivity on the entire receiver energy space.

- **Decisive compactness step:** lines 735–753. Reflection across straight cuts and transverse Poincaré give an ambient extension. At lines 742–747, homogeneity makes the weak limit solve the homogeneous exterior problem away from the mouth points; zero wall trace and the point-removal argument then allow exterior uniqueness to make that limit zero. Only then do the compact mass and outgoing-minus-Laplace terms vanish. A normalized nonvanishing source leaves a forced limiting equation. Nonzero material Dirichlet data also invalidate the zero-extension/zero-wall step. Arbitrary cut data are allowed; arbitrary interior or wall forcing is not.
- **Inlet and weighted identity:** lines 760–807. The inlet value/conormal pairing is $O(h^3)$ because (4.2) gives $H^1$ size $O(h^{3/2})$, followed by homogeneous elliptic estimates on scaled straight strips. At lines 788–797, testing the homogeneous tube/receiver equations leaves only inlet flux; common-interface conormals cancel. For a forced problem the additional functional evaluated on the weighted test remains. Its needed norm is a dual norm for that weighted energy, not an unspecified unweighted source norm. If localization introduces cut jumps, their complete trace/conormal dual pairings must also be retained.
- **Relative Wronskian:** lines 809–892. The source already tolerates a nonzero residual of its *comparison function*: (6.7) controls $e^{-\kappa s}R_r$ in $L^2(ds\,dt)$, while (6.4) supplies $\|e^{\kappa s}U\|_{L^2(ds\,dt)}\le Ch$. Restoring $r^2$ gives an $O(h^3)$ residual pairing and (6.8). For an actual forced field, Green's identity has the additional actual-source/comparison-function pairing; this is not bounded by (6.7). At the straight cuts, all modes use the natural $H^{1/2},H^{-1/2}$ sequence norms (lines 864–887), with a stated polynomial $h^{-N}$ price. The text does not supply a forced cut-to-output operator estimate with a calibrated constant.
- **Cell identification:** §7, lines 929–981. The cavity lift forcing vanishes under the entrance rescaling; the exit identification uses the exponentially normalized receiver bound and vanishing incoming high tail. Compactness and uniqueness identify the unforced limiting cell. They do not estimate a surviving scaled collar forcing or a perturbed cell operator at finite $h$.

The old normalized solutions being homogeneous is therefore essential at identifiable steps, rather than a cosmetic wording restriction. Nevertheless, the compactness argument suggests an extension to approximately homogeneous solutions whose normalized residual vanishes in the appropriate test-space dual. That is a possible new lemma, not an estimate already supplied here.

**2. Quantitative ingredients that really are available.**

| Source and norm | What the source supplies | Restriction relevant to W7 |
|---|---|---|
| BE009 §4, lines 575–607 | Uniform $W_h'\to W_h$ inverse, with the ambient $H^1$ norm, at the fixed finite design; continuation to a small complex cavity-control ball. | This is the moment complement, not an arbitrary full resonant inverse, and its moving-collar continuation is not included. |
| BE009 §5, lines 693–706; AFFC §6, lines 863–900 | For $V=U_C$ extended by zero, the residual is $t\mapsto\int_{\rm apertures}(\partial_\nu V)t$. Fixed-wall $H^1\to L^4$ trace and aperture area $O(h^2)$ give dual norm $O(h^{3/2})$; the complementary inverse gives $H^1$ error $O(h^{3/2})$. A second aperture trace factor gives $L^1$ trace $O(h^3)$, then the complete separated Poisson map gives the observation bound. | The smallness comes from the **support and bounded density of this particular residual**, not from arbitrary $H^1$-dual forcing. The housing and its Poisson operator are fixed. |
| BE009 §7, lines 896–927 | $D_0+\Lambda_H:E\to E'$ is coercive and invertible for the complete disk/tube/half-space cell. Its right-hand sides are $1$ at entrance and $2\mu\psi_1$ at exit. | This controls a forced *limiting cell trace*. It does not identify the actual transported collar residual as a bounded, small element of $E'$, nor pay the passage from the finite rounded cell to this limit. |
| AFFC §8, (8.6)–(8.7), lines 1143–1169 | Full $H^1$-dual-to-$H^1$ inverse bounded by $C_m(1+2/(kg_Kt_h^2))$, with finite higher wall/conormal bounds. | These are explicit finite-price tools on the original family; the source expressly says the full inverse is not a favorable estimate uniform in $h$. They do not remove the resonant loss from the new load. |

Here the cell norm is exactly

\[
\|f\|_E^2=\sum_j\sqrt{\lambda_j}|\langle f,\psi_j\rangle|^2+
\int_{\mathbb R^2}|\zeta|\,|\widehat{E_0f}(\zeta)|^2\,d\zeta.
\]

It combines the complete decaying tube and half-space energies, including all reflected modes. A forced-cell use must estimate the induced functional in **this** $E'$ after physical rescaling. A raw pointwise load or a three-component coefficient is not that estimate.

The background estimate is already a useful load/inverse/trace/observation composition. It avoids the full $t_h^{-2}$ inverse price by solving on $W_h$ and exploiting aperture support twice. The old normalized Gram bound also avoids a naked $t_h^{-2}$ price for the old three-dimensional normalized inverse. Neither fact extends automatically to the collar. These are the concrete source mechanisms worth preserving.

**3. What remains after physical stress cancellation.**

The [author calculation](../max/PAIRED_RESPONSE_PROOF.md), §3, has already combined the full strain terms into

\[
\int_{\partial E_\lambda}(W\cdot\nu)q_{w_i}q_{E_\lambda}\,dS.
\]

The relevant distinction is between two equivalent formulations of the shape response. The pulled material derivative has zero material trace and a volume-functional forcing. The Eulerian derivative has homogeneous Helmholtz equation in the fluid but material-wall trace

\[
-g_\lambda,\qquad g_\lambda=(W\cdot\nu_{E_\lambda})q_{E_\lambda}.
\]

Consequently “the physical derivative is homogeneous” does not put it in the class of BE009 (6.2): its wall trace is nonzero. Removing that trace by a lifting creates a source and demands a priced lifting norm. The natural Dirichlet/conormal duality is $H^{1/2}\times H^{-1/2}$; smoothness at fixed $h$ alone does not bound it at the useful scale. This is an architectural consequence of the stated shape-response convention, not a new proof of differentiability.

The load $g_\lambda$ is on the exposed housing, every moved lip, and every channel wall with nonzero $W\cdot\nu$. The source does not confine it to apertures of area $O(h^2)$ or prove that the paired subtraction against the old outer response leaves only such a load. Thus the $h^{3/2}\times h^{3/2}$ background gain cannot simply be copied. In particular, normal-stress cancellation removes tangential transport artifacts; it does not set the remaining wall data to zero or supply the needed adjoint conormal norm.

The three lift pairings alone do not bound the full $Y$ response. The observed formulation must keep the complete observation-transpose field for every $\zeta\in Y^*$ with $\|\zeta\|=1$, as in the author's §1. No estimate in the inspected passages supplies that field's paired wall contribution for the new load.

One could instead compare each physical field on its own transported geometry, or subtract the complete field of the transported undrilled housing. That could restore homogeneous receiver pieces or an aperture-supported background residual. It would still require the new complement bound, the corresponding housing Poisson constants, the full cell/column transfer, and the comparison of the housing response with $V_\lambda$. Those inputs are not present in the inspected theorem. This is a possible construction, not an overlooked direct invocation.

**4. Can the old constants or weight cover the transport?**

[AFFC](../../materials/W5_FIXED_b9a22aff/project/materials/W4_FIXED_3e77d17/project/materials/history/HISTORICAL_CORPUS/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md) §6, lines 765–865, is uniform over the compact radius/control box: the housing, limiting exterior, route curves, endpoints, and straight end lengths stay fixed. The complex $u$ variation changes only inlet data in the receiver argument, since its controls are away from all channels (BE009 lines 760–807). The Cauchy estimate $\|D_u\operatorname{Tr}w_j\|_{L^1}\le Ct_h/h^2$, (7.4), is for those six controls. It is not a collar-direction derivative estimate.

The old weight has a common terminal value $e^{\mu/h-C_*}$. Its deficit pays the $O(r_p)$ curved circular-tube metric perturbation, leaving a mass margin of order $h^{-1}$. The [actual collar tensor](../max/ACTUAL_FLOW.md), lines 42–88, includes transverse strain and shear as well as axial stretch; its perturbation is not asserted to be $O(h)$. The author's $C\varepsilon_\lambda/h$ absorption charge describes the resulting absolute old-weight test. Enlarging a fixed $C_*$ does not, without a new comparison, pay an uncontrolled $\varepsilon_\lambda h^{-2}$ threshold change while retaining an $O(1)$ deficit and the old exponential normalization.

An adapted weight might avoid that charge. It must also connect its attenuation and cell scaling to the original $t_h$, or establish cancellation directly in the complete loaded output. Neither the common terminal normalization nor the moved-cut/cell constants are paid by the compact-$\beta$ theorem. Smooth compact transport may permit a new uniform qualitative proof, but its threshold for sufficiently small $h$ must cover the already frozen $h$; it cannot be enforced by choosing a new one. Nothing here proves that an adapted estimate is impossible or that the sufficient absorption test numerically fails at the frozen member.

**5. The actual composed-load mechanism in 2103.14700.**

In the locally supplied [Beck–Canzani–Marzuola v1 text](../../literature/papers/2103.14700v1.txt), §5.2, lines 1377–1409, $Q_j$ loads the other sides of a square and imposes **zero incoming Robin data on the interface $A$**. Proposition 2.1 controls the interface tangential derivative. The exact identity

\[
k^{-1}\partial_y Q_jh=-2i\partial_y w_j|_A
\]

therefore supplies the extra derivative required by $W=(I-R_1R_2)^{-1}:H_k^1(A)\to L^2(A)$. The source gives $L^2$-input estimates for $WQ_j$ and the merge compositions $WR_mQ_j$. This is a proved regularity mechanism, not a general rule that attaching a physical load improves any inverse.

The quantitative theorem assumes two two-dimensional unit squares, reflected real $C^1$ potentials from one rectangle, $2V_j+(x-1,y)\cdot\nabla V_j\ge c>0$, and $\|V_2-V_1\|_\infty\le\epsilon_\sigma(1+k)^{-3(1+\sigma)}$. Its estimate still carries $C_\sigma(1+k)^{3(1+\sigma)}$. Proposition 2.1 also allows an $L^2$ volume source, under its stated smooth-potential/nontrapping square assumptions. W7's coefficient defect is naturally an $H^1$-dual functional and its post-cancellation load is Dirichlet data on a thin resonant geometry. No supplied input maps that load to the analogue of the controlled $Q_j$ range. The paper's obstacle section adds convex-obstacle/control assumptions and loses regularity; it does not repair this applicability gap. No estimate from this paper is invoked for W7.

**6. One concrete next worker question, if this continuation is pursued.**

> Can a forced analogue of BE009 (6.4)–(7.4) be proved for the **actual** collar load $g_\lambda=(W\cdot\nu)q_{E_\lambda}$, with its complete moment/background correction, by quantifying the boundary-lifting residual in the weighted energy dual and the induced cut/cell functionals in the rescaled $E'$ norms? Keep the plane load and complete observation attached. The lemma must give a calibrated bound $d(\lambda)\ge\|\operatorname{Obs}E^+_{E_\lambda}(g_\lambda)-V_\lambda\|_Y$ with $\int_0^a d(\lambda)\,d\lambda\le S/48$, or directly bound the integrated paired difference in $Y$ by $S/48$, on a proved range reaching the useful amplitude. Identify explicitly whether the old aperture-support gain survives the outer-response subtraction; retain any non-aperture remainder with its price.

This targets the missing conversion into the source's favorable norms, rather than another full-inverse existence proof. A uniform derivative bound $v_0/(48b)$ is sufficient; an $O(S)$ derivative bound is not required. No such lemma was established in this audit. Absence of that lemma from these sources is not mathematical impossibility, a counterexample, or a correctness verdict on the candidate.

**Read coverage and source identity.**

All reads were inside this W7 project. Embedded historical files below are the project's supplied copies, not reads of another live project. AFFC was resolved through `control/W6_SOURCE_LOCAL_MAP.json`, lines 178–188. BE009 was resolved through the existing input ledger and `control/INPUT_BINDING.json`, lines 9526–9534. Both local SHA256 values agree with those bindings. No inherited reading claim was treated as a new personal read.

| File | Direct reading in this audit |
|---|---|
| `tasks/helper_forced_source_audit.md`; `expert_guidance/GUIDANCE.md` | Complete brief; guidance lines 1–34. |
| `PROBLEM.md` | Initial read with a truncated middle; lines 270–330 reread explicitly. No claim of a complete dependency review. |
| `results/max/PAIRED_RESPONSE_PROOF.md` | Lines 1–106 for notation; §§3–7, lines 107–229, including a separate reread of 107–152 and 153–229. |
| `results/max/ACTUAL_FLOW.md`; `results/max/DEPENDENCIES.md` | Flow lines 1–88; dependencies lines 40–68. |
| `results/interface_architecture/REPORT.md` | Lines 1–69, complete prior report; its source summaries were then checked against the passages listed here. |
| BE009 bound source linked above | Header lines 1–10; §1 lines 245–304; §§4–7 lines 505–1013 continuously. Other sections received only heading/keyword search. |
| AFFC bound source linked above | Header lines 1–10; §1 lines 338–410; §6 lines 763–903; §8 lines 1107–1186. Other sections received only heading/keyword search. |
| `literature/papers/2103.14700v1.txt` | Lines 100–235 (setup/theorems), 318–384 (Proposition 2.1 and its proof), 1084–1188 (obstacle mechanism), 1373–1411 (§5.2). Prior hypothesis note lines 1–15 also read. No whole-paper audit. |

SHA256 snapshot, checked at 2026-10-26T11:55:44Z:

```text
BE009 bound: 289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67
AFFC bound: 564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4
2103.14700v1 text: 764cbae2fd05333dfc2f327904140a529ed7acb19126b5dbc8cc0aa2e79c2f60
PAIRED_RESPONSE_PROOF: 8b4d4ccaf5a0261f1a7e5f5862ae8b47500ae498380f24f6456ae16e2367a813
ACTUAL_FLOW: 216031213bccbb428613ab4a76403d61336f061a87aef853c7f1bf06bb45e9d4
prior interface REPORT: ea1b7d83baa274e026b3673627bf8a40206746c7b5b33353282bcb0e0358b854
```

No helper, mathematical computation, worker-private memory, fact submission, new review, route mutation, or publication was used. The report is advice for main to synthesize at the existing evidence level.
