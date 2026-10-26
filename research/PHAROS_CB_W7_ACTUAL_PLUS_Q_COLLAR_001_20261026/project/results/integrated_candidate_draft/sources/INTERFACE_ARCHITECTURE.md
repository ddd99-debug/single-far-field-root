# W7 common-interface architecture follow-up

2026-10-26 · sub2 · **Exploratory advice; no new theorem, review, or accepted fact.**

**Assessment:** a complete common interface is useful for keeping the comparison on legitimate domains and avoiding artificial poles. It has not supplied a materially cheaper estimate for the frozen paired response. The current [author draft](../max/PAIRED_RESPONSE_PROOF.md), §§1–3, already contains the strongest relevant mechanism: a complete sphere-truncated problem, the actual plane load, an observed forced secant, and physical boundary-stress cancellation. Replacing that problem by its full interface map presently hides the same unpaid quantity. This does not show that the collar fails.

The precise source mechanisms below support that conclusion. Reading coverage, source versions, and the author-draft snapshot are recorded in [READING_LEDGER.md](READING_LEDGER.md).

**1. What a legitimate common interface buys.** Take a fixed smooth enclosing sphere \(\Gamma\) outside every actual body and inside the observation annulus; the author's radius \(45/k\) is the natural candidate, subject to the geometry certificate. For each \(C=B_\lambda,E_\lambda\), retain its own complete fluid region \(\Omega_C=B_{45/k}\setminus\overline C\), including every connected channel, cavity, mouth and complementary field. Only the exterior of \(\Gamma\) is common. No map between \(\Omega_B\) and \(\Omega_E\), or continuation of \(U_B\) through its solid, follows.

With radial normal on \(\Gamma\), let \(T^+:H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma)\) be the exact exterior outgoing DtN, \(g_C=U_C|_\Gamma\), and

\[
j_p=\partial_r p-T^+(p|_\Gamma),\qquad p=e^{ikd\cdot x}.
\]

Where the bounded-fluid Dirichlet map \(\Lambda_C\) exists, the familiar gluing notation is

\[
(\Lambda_C-T^+)g_C=j_p,\qquad
F_\lambda=\mathcal O(g_{B_\lambda}-g_{E_\lambda}),
\]

where \(\mathcal O\) is outgoing extension followed by the full \(Y\) observation. These equations describe the interface architecture, not a new W7 proof. Every spherical harmonic remains in \(T^+\), and the complete interior response remains in \(\Lambda_C\). The total trace is used: the common incident field cancels only in the difference.

This keeps the physical input and observation geometry fixed. It does **not** hold the internal Schur load fixed: changes of that load, lifts, moments and background have been absorbed into the interior response. Smoothness of \(p|_\Gamma\) gives a legitimate fixed input; it does not supply smallness of the output increment. Separated exterior propagation can transfer a proved trace bound to \(Y\), with its actual constants. Small \(F_0\) in \(Y\) does not conversely give a cheap bound on its interface trace or on near-wall conormals.

**2. Artificial poles: the useful source is a complete block, not an assumed DtN inverse.** At an eigenvalue of the bounded-fluid Dirichlet problem, \(\Lambda_C(k)\) is not an ordinary everywhere-defined map. An unforced interior eigenfunction cannot simply be discarded. There are two defensible formulations:

- **Keep the full fluid unknown and exact outgoing boundary condition.** Kirsch's fixed-frequency, three-dimensional proof of Theorem 2.1 uses precisely this formulation: the Laplace exterior DtN supplies a coercive part, the Helmholtz changes are compact, and physical scattering uniqueness closes the Fredholm argument. It assumes a \(C^2\) obstacle/deformation and the well-posed exterior Dirichlet scattering problem. It does not first invert the bounded-domain Dirichlet problem or exclude its eigenvalues. See [Kirsch 1993, pp.83–87](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). This is already the author's §1 architecture. Continuous invertibility at each legal body is not a useful-amplitude estimate.
- **Use artificial Robin data throughout the coupling.** [Gillman–Barnett–Martinsson, 1308.5998v1](https://arxiv.org/abs/1308.5998v1), Propositions 2.1–2.2, establish a pole-free interior impedance map by an imaginary-energy identity, unique continuation and Fredholm theory. Crucially, their final conversion back to DtN, equation (31), reintroduces an inverse of \(R-I\); Remark 2.6 explicitly discusses the resulting resonances. Do not copy that conversion at W7's unchecked frequency. [Pedneault–Turc–Boubendir, 1608.00034v1](https://arxiv.org/abs/1608.00034v1), Theorems 2.1/3.2 and equations (2.19)–(2.22), retain the physical Dirichlet obstacle inside an artificial Robin boundary and couple its full map to the exterior with the incident field present. Both papers are **two-dimensional**. Their qualitative energy/uniqueness mechanism suggests a three-dimensional construction, but the trace spaces, connected fluid, outward-normal signs, exterior Robin sign and full coupling must be justified there. Neither supplies W7 constants. Details: [1308 note](../../literature/notes/1308.5998.md), [1608 note](../../literature/notes/1608.00034.md).

Changing an auxiliary surface is not changing the physical body, but it still needs a justified construction and estimates over the consumed interval. A surface nonresonant at one parameter is not automatically nonresonant throughout the path. The existing full block avoids this additional selection problem.

The earlier [Behrndt–Malamud–Neidhardt source](https://arxiv.org/abs/1511.02376v2), Theorem 5.1, remains a structural lead: its Dirichlet scattering application is two-dimensional and almost everywhere in energy. It cannot certify this fixed three-dimensional frequency. Nor does an artificial Robin problem establish the new endpoint's separate incoming56 qualification.

**3. Which estimates really keep load and output attached.** There is a more precise lead than unitarity. [Beck–Canzani–Marzuola, 2103.14700v1](https://arxiv.org/abs/2103.14700v1), §5.2, estimates the merge inverse **composed with the boundary-to-interface loading map**, \(WQ_j\) and \(WR_mQ_j\). The load map provides the extra trace regularity needed by \(W\), removing a derivative loss from the composed estimate. Theorems 1.1–1.2 concern two-dimensional squares, a stated nontrapping potential condition, and, for the quantitative bound, a small difference between the two potentials. Their obstacle discussion uses convex-obstacle/control geometry, not a thin resonant cavity system. Thus there is an exact source mechanism for estimating the physically relevant composition rather than a naked inverse, but no supplied W7 estimate or small shape increment. See the [hypothesis note](../../literature/notes/2103.14700.md).

[Christiansen–Zworski, 0903.3611v3](https://arxiv.org/abs/0903.3611v3), Lemmas 3.3–3.4, Proposition 3.5 and §5, likewise keep coupling factors on both sides of the resolvent. Their pole-removal argument uses meromorphy and bounded **open-channel matrix entries**. The geometry has cylindrical ends and a product collar; the full extended matrix is not the unitary open-channel matrix. It does not give full angular/annular \(H^2\) control, or justify treating a plane wave as a unit \(L^2\) angular density. A source-note sign error was corrected in [the W7 note](../../literature/notes/0903.3611.md) to match the paper's equation (1.5).

For W7 the relevant object is the actual load-to-\(Y\) composition and its **paired increment**. Bounded flux, a bounded local impedance map, or qualitative removability of an apparent pole pays none of that increment. Uniform estimates on two separate full fields may also destroy the needed correlation.

**4. The tangential-transport caution is valid, but its useful cancellation is already exposed.** Kirsch's proof subtracts the material transport term from the pulled derivative. The Eulerian boundary load depends on the normal velocity, not the tangential coordinate motion. This makes an absolute volume-coefficient estimate potentially wasteful. It does not say the prescribed W7 flow is tangential to its actual channel walls.

The current author already converts the full strain tensor into physical boundary products in §3, including rounded mouths and every channel wall intersecting the flow. Consequently an isolated \(\chi'\) term, longitudinal metric stretch, or change of normalization is not a physical obstruction. Conversely, the remaining normal displacement and the two full conormal factors still need estimating. Cancellation for a tangent component at one parameter does not remove normal effects along a finite path. One must retain the actual physical surface measure and normals throughout.

In particular, the common outer interface does not identify the two distinct physical walls. Comparing their stress integrals cannot use \(q_B\) on a surface lying inside \(B\) unless the required extension has separately been proved. The actual \(U_E\) and observation adjoint are also not prescribed transported densities.

The directly inspected historical receiver argument, [BE009 §§6–7](../../materials/W5_FIXED_b9a22aff/project/literature/sources/be009316fe50f7a8.bound.md), couples every mouth and uses a common exponential weight. Its coercivity statement (6.2) is for homogeneous receiver solutions; its mouth-cell identification is a compactness/uniqueness argument. Neither supplies the new forced moving-cell estimate. Encoding those same cells in a boundary map does not improve their quantitative stability by itself.

| Representation | Unpaid quantity after legitimate cancellation |
|---|---|
| Direct full operator, author §1 | Observed action of the complete coefficient defect on the physical field, minus the old outer response. A whole inverse norm is sufficient only if its full price fits. |
| Normalized channel/Schur form, author §§2–3 | The coupled forcing \(t_h^{-1}D_\lambda(w_{\lambda,i},u_0)\), its complement, actual radiation/lift factors and their observed combination with \(Q_\lambda\). |
| Full common interface | Change of the complete interior response **on the actual coupled trace**, followed by the exact exterior observation, paired with the outer system. This contains the same forced mouth/channel/complement problem. |

The author's \(C\varepsilon_\lambda/h\) debit in §5 is explicitly the price of one absolute perturbation/old-weight absorption attempt. It is not a lower bound on the physical paired response. A common interface may avoid paying that particular sufficient condition only if a better estimate for the loaded defect is actually established.

**5. Worker question and allocation advice.** I do not identify a new independent carrying avenue warranting a duplicate R4 author. The full-block and boundary-stress mechanisms are already in max's current derivation. The only source-motivated continuation is within that work:

> Can the actual collar-forced receiver/mouth defect, with its physical plane input and complete \(Y^*\)-observation adjoint attached, be estimated after the normal-stress cancellation without the old absolute \(C\varepsilon/h\) absorption debit? Specify the source/cut-data norm and prove a quantitative bound for this particular composed map at the frozen parameters; include every moved lip, reflected mode and complementary term.

The acceptance test is an integrated bound for the paired response, not a finite constant for the interface inverse. In the task's notation, a sufficient uniform response comparison is \(v_0/(48b)\), or one may directly pay the integral/final difference \(S/48\); an unnecessarily stronger \(O(S)\) derivative requirement should not be imposed. A sharper actual-residual estimate on a certified prefix remains allowed. The new impedance literature gives a model for why the composed map can be better behaved, but does not provide the needed W7 trace gain. If no such gain is proved, this is the same open question as R1/R2.

**6. Independent genuine-progress assessment.** For R4 itself, the classification is **lack of progress on the carrying estimate**: the representation retains an essentially equivalent hard quantity, and no critical inequality has become easier or been paid. This audit provides useful source/hypothesis clarification, not a new carrying result. It is not grounds for declaring the physical strategy impossible or human-closing a route.

For the recent R1/R2 public draft, a provisional assessment is **modest but real diagnostic progress**, subject to verification: its actual strain/stress calculation distinguishes coordinate effects from physical effects, and its weighted attempt locates a specific absorption debit and a separate forced-receiver gap. These are new understanding and comparison with the old obstruction (criteria 1 and 4). The remaining problem has not been substantially reduced, and no useful-amplitude bound on the key paired output is established (criteria 2 and 3). The crucial next input is still a quantitative estimate on the actual forced, observed system, followed separately by endpoint qualification.

No helpers, reviewers, fact submissions, mathematical computations, worker-private reads, route-board changes, or outward publications were performed. The report is available for main to distill into global memory; it is not a predecessor fact.
