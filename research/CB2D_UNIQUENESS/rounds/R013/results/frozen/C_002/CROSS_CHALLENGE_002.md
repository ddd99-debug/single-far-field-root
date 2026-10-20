# R013 C_002 — targeted cross-challenge and new finite-fiber author argument

2026-10-20. Same participating research/challenge role C; `RH_MODE=RETHLAS_ONLY`. Requested native Astra/ultra; backend weights UNKNOWN. Original activation, fixed k,d, coefficient-one plane wave, and hard end `2026-10-20T13:40:14Z` are unchanged.

**Stage verdict: CHECKPOINT.** This is not a fresh independent full-chain review, a whole-problem proof, or a round-stop recommendation. FIRST_REPORT_002.md was saved before the new arguments below. All 001 outputs remain frozen.

The main findings are:

- A's exact closed-material Hausdorff isolation argument survives this targeted reconstruction, including the common omitted ball and competitors with arbitrarily folded walls.
- The supplied Stefanov–Uhlmann theorem is a small-volume sandwich theorem. Its hypotheses do not follow from closed-material Hausdorff proximity alone.
- Coordinator 004 was an unproved proposal. Section 6 supplies a **NEW author proof candidate** for its finite-fiber conclusion, including the local-germ propagation and finite-edge interfaces. This addition has not received the required fresh nonauthor reviews.
- B's actual nodal-oval construction refutes unrestricted distribution-kernel regularity. It does not use the original delta input or provide original two-phase same-data obstacles.
- The main's dilation scalar is exactly the earlier complete-wall storage identity. The abstract angular models have no claimed obstacle realization.

“PROVED” in the scoped claim table means that a proof/reconstruction is supplied here for the specified mathematical statement. It is not a project acceptance, a verifier result, or a promotion of the original theorem. The new assembled finite-fiber candidate remains CHECKPOINT pending independent scrutiny.

## 1. Exact objects, hypotheses, and source boundaries

Write \(K_D=\overline D\), \(G_D=\mathbb R^2\setminus K_D\), and \(\Gamma_D=\partial D\). Every material is precisely an original admissible bounded smooth Jordan interior, with connected own exterior. The complete complex field is
\[
 U_D=p+s_D,\qquad p=e^{ikd\cdot x},\qquad
 L U_D=0\text{ in }G_D,\quad U_D|_{\Gamma_D}=0,\quad L=\Delta+k^2.
\]
Only \(s_D\) is outgoing. The full far field uses the original normalization
\[
 s_D(r\theta)=\frac{e^{i\pi/4}e^{ikr}}{\sqrt{8\pi kr}}F_D(\theta)
 +O(r^{-3/2}).
\]
Equal far fields initially imply equality only in the unbounded component \(E_{ij}\) of \(G_i\cap G_j\). Every further use of equality below specifies an actual connected open overlap or a boundary limit from one.

For fixed original \(k,d,f\), put
\[
 \mathcal F(f)=\{D:\ D\text{ is original admissible},\ F_D=f\}.
 \tag{1.1}
\]
There are no bounds on competitor curvature, nodal order, number of folds, or eigenvalue multiplicity. No hidden common fluid is removed. A real projection of an actual complex field is only a mathematical test; it does not change the incident field or the measured data.

The R001 sources used below are the complete local files
`R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md`,
`R001/math/C/EXPOSED_GEOMETRY_DRAFT.md`, and
`R001/math/C/ACTIVE_FILLED_CELLS.md` under the supplied reference directory.
The first gives a self-contained boundary finite-order proof, reproduced in substance in §3. Historical ancestors cited inside it were not separately read and are not substituted for that proof. The exposed-geometry draft's historical “BO missing” language is superseded by the supplied complete boundary-order file, not by a model summary.

No claim here needs the assertion that two fields coincide on every hidden common-fluid component. The finite-fiber argument does not require a prior theorem that *all* intersections of two original walls are finite.

## 2. Dated erratum to frozen C_001

**Erratum recorded 2026-10-20, during C_002.** The two reported transcription omissions are confirmed against the supplied primary preprint text:

1. Frozen C_001, displayed `HV-2.10`, line 95, lacks the plus sign preceding \(i\widetilde\lambda x'_1v\).
2. Frozen C_001, displayed equation (2.1), line 137, lacks the plus sign preceding \(V'\cdot(i,1)\).

The correct formulas are
\[
 I(\lambda)=\int_{-\pi}^{\pi}
 \left[(x'_2,-x'_1)\cdot V+i\lambda g'v
 {}+i\widetilde\lambda x'_1v\right]
 e^{\lambda g+i\widetilde\lambda x_2}\,dt
 \tag{E1}
\]
and
\[
 \lambda I(\lambda)=\int_{-\pi}^{\pi}
 \left[\lambda\widetilde\lambda(x'_2+ix'_1)v
 {}+V'\cdot(i,1)+i\widetilde\lambda x'_2V\cdot(i,1)\right]
 e^{\lambda g+i\widetilde\lambda x_2}\,dt .
 \tag{E2}
\]
Source anchors: arXiv:2507.13986v1, equation (2.10), extracted lines 163–178; equation (5.1), extracted lines 1142–1164. The original text explicitly has both plus signs. The frozen artifact's already displayed definition
\[
 f=\frac{k^2q}{2}(x'_2+ix'_1)v+V'\cdot(i,1)
\]
and its calculation
\[
 f(t_0)=k^2(q-1)x'_2(t_0)v(t_0)
\]
use the correct addition. The same-operator cancellation is unchanged. This is a transcription correction, not a new external result or a revised claim of applicability. No 001 bytes have been edited.

Source bytes remain the coordinator-acquired preprint, not an asserted journal-version match:
PDF SHA256 `75c38bcca55240b00f7431bf6c2beb3eb3b14e51c24c612a06a663d602ab6eb6`;
text SHA256 `350506f89bf70c02dd28bf23bb07b28c86c40d5aa8a20969cca01993cb4873ee`.

## 3. Reconstructed load-bearing R001 boundary facts

### 3.1 Finite order at a smooth Dirichlet wall

**Statement.** A nonzero real Helmholtz solution on a connected domain, smooth up to a local \(C^\infty\) wall and zero on that wall, has a finite nonzero boundary Taylor jet at every wall point. Its first homogeneous term \(P_m\) is harmonic and vanishes on the tangent line.

**Dependencies.** Smooth boundary regularity, interior unique continuation, elementary weighted integration by parts, and the following local calculation. No analytic wall or continuation through material is assumed.

For completeness, lift \(h(x)\) to the harmonic function
\[
 v(x,t)=e^{kt}h(x).
\]
Near the lifted point let the fluid be \(O=\{x_n>f(x')\}\), with \(f(0)=Df(0)=0\), bounded second derivatives, and \(n=3\). For \(y\) in the fluid, \(X=x-y\), and \(w=s^2-|X|^2\), set
\[
 H_y(s)=\int_{O\cap B_s(y)}v^2w,\quad
 I_y(s)=\int_{O\cap B_s(y)}|\nabla v|^2w^2,\quad
 J_y(s)=\int_{O\cap B_s(y)}(X\cdot\nabla v)^2w.
\]
The zero wall trace and zero spherical weights give
\[
 I_y=4\int v(X\cdot\nabla v)w,\qquad
 sH_y'=(n+2)H_y+\tfrac12 I_y .
 \tag{3.1}
\]
Applying the Rellich vector
\(R=|\nabla v|^2X-2(X\cdot\nabla v)\nabla v\) with weight \(w^2\) gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial O\cap B_s(y)}(X\cdot\nu)|\nabla v|^2w^2.
 \tag{3.2}
\]
On the wall \(R\cdot\nu=-(X\cdot\nu)|\nabla v|^2\); moving this term gives the positive sign in (3.2). These identities hold first at regular radii and then in integrated form by absolute continuity.

Choose \(a=Ar^2\), \(y=ae_n\), with \(A>\|D^2f\|_\infty+1\). On the portion of the wall in \(B_r(0)\),
\[
 X\cdot\nu
 =\frac{x'\cdot Df-f+a}{\sqrt{1+|Df|^2}}\ge0.
\]
Thus \(B_y\ge0\) for \(s\le r-a\). Since \(I_y^2\le16H_yJ_y\), \(N_y=I_y/H_y\) satisfies
\[
 N_y'=\frac{8J_y+B_y}{sH_y}-\frac{N_y^2}{2s}\ge0.
\]
Therefore \(\log H_y\) is convex in \(\log s\).

To control the moving center, put
\[
 G(r)=\int_{O\cap B_r(0)}v^2(r^2-|x|^2).
\]
The positive-part weights at centers a distance \(a\) apart are ordered by increasing the radius by \(a\). With
\[
 s_1=r/4-a,\quad s_2=r/2+a,\quad s_3=r-a,
\]
this yields \(H_y(s_1)\le G(r/4)\), \(H_y(s_2)\ge G(r/2)\), and \(H_y(s_3)\le G(r)\). Log convexity consequently gives
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le
 \frac{\log[(1/2+Ar)/(1/4-Ar)]}
      {\log[(1-Ar)/(1/2+Ar)]}
 \log\frac{G(r)}{G(r/2)}.
 \tag{3.3}
\]
The coefficient is \(1+O(Ar)\). On dyadic radii \(r_j=2^{-j}r_0\), the successive logarithmic ratios are bounded by a convergent product \(\prod_j(1+CAr_j)\). Hence \(G(r)\ge c r^\beta\) for some finite \(\beta\). Infinite-order vanishing would give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

Returning to \(h\), its first nonzero homogeneous term satisfies \(\Delta P_m=0\) by the PDE at the boundary. Substituting the wall graph into the zero trace gives \(P_m\) zero on the tangent line. An arbitrary smooth extension across the wall is used solely to name its Taylor coefficients. It is not an extension as a Helmholtz solution.

**Scope/first open line.** This proves finite order, not analytic continuation through a general smooth wall and not original uniqueness. There is no unproved local implication in the displayed frequency reconstruction under its stated regularity hypotheses.

### 3.2 No tangential second zero graph on the actual fluid side

Let the original wall be \(y=f(s)\), with fluid above it, and suppose another smooth graph \(y=g(s)\) has the same point and tangent at zero. There cannot be an open set of parameters accumulating at zero on which \(g>f\) and \(h(s,g(s))=0\).

Indeed, using a smooth jet extension \(\widetilde h\), define
\[
 R(s)=\int_0^1\partial_y\widetilde h
       (s,f(s)+t(g(s)-f(s)))\,dt .
 \tag{3.4}
\]
On that open set, the entire segment is on the true fluid side and
\((g-f)R=h(s,g)-h(s,f)=0\). Every derivative of \(R\) vanishes on the open set, hence at its accumulation point. If \(P_m\) is the first jet, the leading term of \(R\) is \(\partial_yP_m(s,0)\), since \(f,g=O(s^2)\). Thus both \(P_m(s,0)\) and \(\partial_yP_m(s,0)\) are zero. A harmonic polynomial with these two traces is zero: writing \(P=\sum_a y^ap_a(s)\), harmonicity gives
\((a+2)(a+1)p_{a+2}=-p_a''\), starting from \(p_0=p_1=0\). This contradicts §3.1.

The lemma concerns a graph tangent to an actual zero wall. It does not assert the absence of transverse nodal branches or the nonvanishing of every normal derivative.

### 3.3 Accessible common-wall propagation used by A

Suppose two original same-data obstacles share an open wall arc with the same material side, and its common fluid collar is in \(E_{12}\). Let \(C\subset\Gamma_1\) be the set of points with this property. It is open. At a limit point of \(C\), both smooth walls pass through the point with equal normals. In a small rectangle write their fluid sides as \(y>f_1(s)\), \(y>f_2(s)\). The local region
\[
 \{(s,y):y>\max(f_1(s),f_2(s))\}
 \tag{3.5}
\]
below a common horizontal top is connected and meets the known accessible collar, so it is in \(E_{12}\).

If \(f_2>f_1\) on intervals accumulating at the point, \(U_1=0\) on that portion of the second graph by a boundary limit from (3.5). A nonzero real phase of \(U_1\) and §3.2 forbid this. The reversed inequality is excluded the same way. Therefore the walls agree near the limit point, with the accessible collar retained. The set \(C\) is closed as well as open, hence is all of connected \(\Gamma_1\). Local coincidence and compactness then give \(\Gamma_1=\Gamma_2\). Both materials are the bounded Jordan interior, so \(D_1=D_2\).

Actual real phases are nonzero: for any constant phase \(\alpha\), on \(x=cd+Re\), \(e\perp d\), one has \(\Re(e^{i\alpha}U_D)\to\cos(kc+\alpha)\). Choosing \(c\) makes the limit nonzero. This also checks that the phases used in §§3.1–3.2 do not silently become the zero solution.

## 4. A_001: exact Hausdorff theorem and adversarial reconstruction

### 4.1 The statement being tested

For every original \(D,k,d\), there is an \(\varepsilon(D;k,d)>0\) such that
\[
 F_{\widetilde D}=F_D,\qquad
 d_H(K_{\widetilde D},K_D)<\varepsilon
 \quad\Longrightarrow\quad \widetilde D=D
 \tag{A}
\]
for every original admissible \(\widetilde D\). This is the Hausdorff metric on the **closed materials**, not on the walls, not normal-graph distance, and not a fixed-core sandwich condition.

Dependencies are the original direct problem, equality in \(E\), smooth boundary regularity, §3, and the tubular geometry of the *fixed reference wall*. No uniform tubular radius is required for competitors.

### 4.2 Fixed zero-free patch and the outward first intersection

There is a point \(x_0\in\Gamma_D\) with \(q_D(x_0)\ne0\). Otherwise the zero extension would satisfy \(LW_D=0\) on the plane, vanish in \(D\), and vanish everywhere by elliptic regularity and continuation, contradicting \(U_D=p+O(r^{-1/2})\).

Choose reference normal coordinates \(\Psi(s,t)=\gamma(s)+t\nu_D(s)\) and a fixed \(|\zeta|=1\) so that, after shrinking the chart,
\[
 \partial_t\Re(\zeta U_D)(\Psi(s,t))\ge c>0
 \quad (|s|<a,\ 0\le t\le b).
\]
Thus
\[
 \Re(\zeta U_D)(\Psi(s,t))\ge ct>0\quad(0<t\le b).
 \tag{4.1}
\]
The fixed smooth compact embedded wall has a positive tubular radius: local normal injectivity follows from bounded curvature; a hypothetical sequence of global collisions in shrinking tubes would converge to a single base point and contradict local injectivity there. The positive parallel boundary is a Jordan curve.

Take \(0<\delta_0<b/2\) within this radius. Its outer envelope
\(D^{+\delta_0}=\{\operatorname{dist}(x,K_D)<\delta_0\}\)
has connected exterior. Consider a distinct same-data competitor with
\(K_{\widetilde D}\subset D^{+\delta_0}\).

If a positive fiber contains competitor material, take the **maximum occupied parameter** \(t_*\) between that point and \(b\). Compactness supplies the maximum, and the envelope implies \(0<t_*<\delta_0\). Above \(t_*\), the fiber avoids both materials and reaches the exterior of the envelope; it therefore lies in \(E_{D,\widetilde D}\). At the last occupied point, the competitor's zero Dirichlet condition and the limit from that segment force \(U_D=0\), contradicting (4.1).

This works even if a competitor crosses a fiber arbitrarily many times. It never selects a graph of the competitor or its first intersection from the material side. The maximal occupied parameter is the relevant intersection.

### 4.3 Contact at the reference wall

The entire positive patch is now free of competitor material. If \(\gamma(s)\in K_{\widetilde D}\), it lies on the competitor wall, with the same tangent and material side. The positive patch lies in \(E_{D,\widetilde D}\), so the actual gradients agree at contact and the real normal derivative is nonzero.

On its own fluid side, the competitor's real projected field factors as its signed normal coordinate times a nonzero smooth factor. It has no other zero near that wall. Every nearby point of the reference wall is either on the competitor wall or in its fluid; it cannot be competitor interior, since positive reference points approach it and have already been excluded from that closed material. At a point in the competitor fluid the boundary limit from the positive patch would make its field zero, contradicting the factorization. Thus an open accessible same-side common wall arc exists. Section 3.3 forces the two complete walls to agree, contrary to distinctness.

Consequently every distinct competitor in the envelope avoids the selected reference arc as well as its positive patch. A's use of full common-wall propagation here is necessary: local coincidence alone would not give the stated exclusion.

### 4.4 Actual inward continuation and the second first intersection

Let \(\mathcal C\) be the family of distinct same-data competitors contained in this fixed envelope. If it is empty, (A) follows with \(\varepsilon=\delta_0\).

If it is nonempty, choose one member \(D^a\). The preceding contact exclusion gives \(x_0\notin K_{D^a}\). Hence a full open ball around \(x_0\) is in the **actual** fluid \(G_{D^a}\). On it put \(V=U_{D^a}\). This is an analytic Helmholtz solution agreeing with \(U_D\) on the accessible positive cap. On a smaller two-sided reference rectangle \(P\),
\[
 \Re(\zeta V)(\Psi(s,t))
 =t\int_0^1\partial_t\Re(\zeta V)(\Psi(s,\lambda t))\,d\lambda,
 \qquad \partial_t\Re(\zeta V)>c_1>0.
 \tag{4.2}
\]
The only zeros of this projection in \(P\) have \(t=0\).

Now fix an arbitrary other member \(\widetilde D\in\mathcal C\). If it occupies a negative fiber point in \(P\), take its maximum occupied parameter \(t_*\) up to a positive height in \(P\). The positive patch and wall exclusion make \(t_*<0\). Above \(t_*\), the fiber segment is in \(P\cap G_{\widetilde D}\), and connects to the open positive rectangle \(P_+\).

On \(P_+\), \(\widetilde U=U_D=V\) by the earlier paths to infinity. Interior unique continuation applies to the connected component of \(P\cap G_{\widetilde D}\) containing \(P_+\) and that segment, because both \(\widetilde U\) and \(V\) are actual homogeneous solutions there. At its lower endpoint the competitor wall makes \(V=0\), contrary to (4.2). Thus
\[
 K_{\widetilde D}\cap P=\varnothing
 \quad\text{for every }\widetilde D\in\mathcal C.
 \tag{4.3}
\]
The argument does not need that this negative segment belongs to \(G_D\), or to \(E_{D^a,\widetilde D}\). The field \(V\) is defined on all of \(P\); continuation is made only in the exhibited local open intersection. This resolves the hidden-fluid objection without assuming any global hidden-fluid equality.

Choose one ball \(B(y_0,r_0)\subset P\cap D\). Equation (4.3) gives
\[
 d_H(K_D,K_{\widetilde D})
 \ge\operatorname{dist}(y_0,K_{\widetilde D})\ge r_0
 \quad(\widetilde D\in\mathcal C).
 \tag{4.4}
\]
Therefore \(\varepsilon=\min(\delta_0,r_0)\) proves (A).

The quantifiers are legitimate:
\[
 \forall D\ \bigl[\mathcal C=\varnothing
 \ \text{or}\ 
 (\exists D^a\in\mathcal C)(\exists P,r_0>0)
 (\forall\widetilde D\in\mathcal C)\ (4.3),(4.4)\bigr].
\]
The chosen continuation and ball are fixed before testing the other competitors. Their sizes may depend on the chosen \(D^a\). This still proves existence of an isolation radius for that fixed \(D,k,d\); it does not prove a computable bound uniform over all reference obstacles.

**Verdict on (A): PROVED at this targeted reconstruction level.** No first unsupported mathematical implication was found after expanding the supplied BO and propagation proofs. This is one participating-role reconstruction, not either of the required fresh final reviews.

### 4.5 Consequences and limits

The fiber is discrete in the hyperspace of nonempty compact sets with \(d_H\), hence countable. A countable base is obtained from rational-radius balls centered at finite nonempty sets of rational points. Assigning to each isolated fiber point the first base neighborhood containing no other fiber point is injective.

Uniform confinement plus this discreteness would *not* prove finiteness. A discrete subset of a compact metric space can accumulate at points outside that subset. Limits of admissible smooth materials may cease to be admissible, and no same-data continuity under arbitrary such limits has been proved.

A's earlier crossing-continuation attempt remains open. Its complete local zero-extension source is
\[
 LT=q_1\delta_{B_1}+q_2\delta_{B_2};
\quad
 L(\chi T)=\chi LT+2\nabla\chi\cdot\nabla T+(\Delta\chi)T.
\]
The buried sources and localization terms do not vanish. The actual inward ball in §4.4 is a different, paid mechanism, not an assertion that these terms can be deleted.

## 5. Stefanov–Uhlmann: exact source theorem and topology comparison

**Source.** Plamen Stefanov and Gunther Uhlmann,
*Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*,
supplied complete three-page primary text; [author-hosted PDF](https://www.math.purdue.edu/~stefanov/publications/obst.pdf).
`paper_id=Stefanov-Uhlmann-local-obst`; `theorem_id=Theorem 1, Proposition 1, Lemma 1`; no arXiv identifier asserted.

**Complete theorem assumptions and conclusion.** In \(\mathbb R^n\), \(n\ge2\), an obstacle is a compact set with \(C^2\) boundary and connected complement. Fix \(k_0>0\) and \(\theta_0\in S^{n-1}\). If two such bounding obstacles satisfy \(O_-\subset O_+\) and
\[
 \operatorname{Vol}(O_+\setminus O_-)<\omega_n k_0^{-n},
 \tag{5.1}
\]
then any two obstacles \(O_-\subset O_j\subset O_+\) with equal full observation-angle scattering amplitudes at this fixed energy and incident direction must be equal. Here \(\omega_n\) is the volume of the unit ball. In dimension two the threshold is \(\pi/k^2\).

The paper explicitly derives normal-graph local uniqueness: for a fixed smooth obstacle, a sufficiently small displacement \(x_n=f(x')\) in boundary normal coordinates is unique from the single fixed column. Its statement is not uniqueness of all obstacles in an unrestricted closed-material Hausdorff neighborhood.

**Bearing full proof read.** Let \(\Omega_{\rm ext}\) be the unbounded common fluid and let \(\Omega_{\rm int}\) be its filled complement, taking open interiors where needed. Equal amplitudes identify the fields in \(\Omega_{\rm ext}\). A nonempty component \(G\) of \(\Omega_{\rm int}\setminus O_j\) carries the actual \(u_j\) with zero trace on its complete boundary. The source invokes [CK, Theorem 5.1 and Lemma 3.8] for \(u_j|_G\in H^1_0(G)\) when that component is rough. This referenced proof was not supplied/read; that is an explicit imported trace dependency of their general proposition.

Their Lemma 1 applies the [GT] Poincaré inequality to this eigenfunction and obtains
\[
 |G|\ge\omega_n k_0^{-n}.
 \tag{5.2}
\]
The geometric sandwich bounds every such component by \(O_+\setminus O_-\). To see that hidden components are included, a point outside \(O_+\) has a path to infinity in its connected exterior, which avoids both \(O_j\); it cannot lie in hidden common fluid. Thus (5.1) contradicts (5.2). The complete three-page proof, including this hidden-fluid step, was read.

The extraction has two harmless presentation issues that are not imported into our notation: it displays a plane term in an expansion labeled \(v\), although \(v\) was just defined as the scattered field, and calls a filled complement open. The arguments above use the intended total/scattered distinction and interiors. No formula in this report uses that displayed scattered-field typo.

### 5.1 Why closed-material Hausdorff proximity does not supply the sandwich

Here is a geometric countertest, with **no same-data claim**. Let \(K\) be the closed unit disk and \(\epsilon_n\downarrow0\). Choose a finite \(\epsilon_n\)-net of \(K\) lying in its interior. Pick an interior center off the finitely many lines through pairs of net points, and join the center to every net point by straight segments. Convexity keeps this finite embedded star tree in the disk; different edges meet only at the center. It is a positive distance from the circle.

A sufficiently thin regular neighborhood of this finite tree is a topological disk. Round its finitely many junctions and endpoints smoothly while retaining the net. Its closure \(K_n\) is an admissible smooth Jordan material, with connected exterior and \(K_n\subset\operatorname{int}K\). The thickness can be chosen so small that \(|K_n|<\epsilon_n\): a finite union of strips and junction disks has area tending to zero with thickness. Because it contains the net,
\[
 d_H(K_n,K)\le\epsilon_n,\qquad |K_n|\longrightarrow0.
 \tag{5.3}
\]
These thin folded competitors need not contain any prescribed nonempty interior obstacle \(O_-\). Any such fixed core has positive area, whereas \(|K_n|\to0\). Moreover, for any sandwich containing both \(K\) and \(K_n\),
\[
 |O_+\setminus O_-|\ge |K|-|K_n|.
 \tag{5.4}
\]
For a sufficiently large reference disk relative to \(1/k\), this lower bound violates the small-volume threshold. Thus the supplied theorem cannot be applied merely from \(d_H(K_n,K)\to0\).

Their walls are not close to the reference wall in boundary Hausdorff distance: the tree can include a point near the center, where its thin neighborhood has boundary far from the unit circle. They are not normal graphs over that circle. This example distinguishes the metrics; it is not a scattering counterexample to either local theorem.

**Novelty verdict.** The exact supplied sandwich theorem does not directly cover A's metric. It also does not itself assert finite ambiguity. Literature-wide priority for A or §6 is **UNKNOWN**. The targeted retrieval returned no full primary finite-ambiguity theorem on these exact hypotheses. Titles/snippets concerning finitely many *incident directions* have different quantifiers and were not used. A precise full primary theorem/proof on finite ambiguity for one fixed complex plane wave, if available to the coordinator, remains the appropriate source request.

## 6. Coordinator 004: NEW author proof candidate for finite ambiguity

Everything newly proved in this section is C's author work after FIRST_REPORT_002, prompted by the unreviewed coordinator proposal. It is not a correction silently credited to A, an inherited R001 theorem, or an independent acceptance of coordinator 004.

### 6.1 Common-germ wall propagation, without an accessibility assumption

**Lemma G (NEW author proof).** Let \(D_1,D_2\) be smooth bounded Jordan materials. Let \(U_j\) be nonzero Helmholtz solutions in their connected exteriors, smooth to and zero on their full walls. Suppose the fields have a common nonzero real projection on their identical local germ, or, equivalently for actual original fields, use any nontrivial real phase. If an open wall arc coincides with the same material side and \(U_1=U_2\) on an adjacent open common-fluid collar, then \(D_1=D_2\). The collar need not lie in the unbounded component of \(G_1\cap G_2\).

**Proof.** Let \(C\subset\Gamma_1\) consist of points having a neighborhood where the walls agree with the same material side and the actual fields agree on a fluid collar. It is nonempty and relatively open. At a limit point \(x\), compactness gives \(x\in\Gamma_2\), and continuity of tangents and material normals along common arcs gives equal normals at \(x\).

In a small rectangle about \(x\), write the fluids as \(y>f_j(s)\). The connected open set \(T=\{y>\max(f_1,f_2)\}\) under a common top edge contains a nonempty open part of a collar associated with a point of \(C\) near \(x\). Both actual fields are defined and solve \(L=0\) on \(T\), so interior unique continuation gives \(U_1=U_2\) on **this local set \(T\)**.

If \(f_2>f_1\) on parameters accumulating at \(x\), the actual \(U_1\) vanishes there on \(f_2\) by its limit from \(T\). Section 3.2 forbids this for a nonzero real projection. The reverse inequality is equally impossible. Thus \(f_1=f_2\) in a neighborhood of \(x\), and the already proved equality on \(T\) supplies the collar there. Hence \(x\in C\).

The open-and-closed argument on the connected walls and the Jordan interior conclusion are now the same as in §3.3. This proves the lemma. At no point was equality asserted on another component of common fluid.

**Additional actual property used.** The field germs come from solutions on their own complete connected exteriors with full zero Dirichlet walls. Their boundary finite order prevents tangential departure as one propagates the wall. Abstract smoothing operators and arbitrary data-space kernels have none of this wall/germ structure.

### 6.2 A finite one-sided nodal fan at every original wall point

**Lemma F (NEW author proof).** For a nonzero real original phase \(u\), the one-sided nodal set near any point of its smooth zero wall has finitely many branches, no accumulating small loops, and no interior critical zero sufficiently near the point except possibly at the point itself.

**Calculation.** Rotate and translate the point so the tangent is horizontal, and use smooth boundary normal coordinates \((s,t)\), \(t\ge0\). The pullback \(\widehat u(s,t)\) is smooth up to \(t=0\), zero there, and its first homogeneous Taylor polynomial is
\[
 P_m(s,t)=c\,\operatorname{Im}(s+it)^m,\qquad c\ne0.
 \tag{6.1}
\]
This follows from §3.1: the coordinate change has identity orthogonal linear part, and a two-dimensional harmonic homogeneous polynomial vanishing on \(t=0\) has this form.

Hadamard division, performed on the genuine one-sided smooth function, gives
\[
 \widehat u(s,t)=t\,a(s,t),\qquad
 a(s,t)=\int_0^1\partial_t\widehat u(s,\lambda t)\,d\lambda .
\]
The leading polynomial of \(a\) is \(Q_{m-1}=P_m/t\). Taylor's theorem gives, uniformly on the closed half-plane chart,
\[
 a(s,t)=Q_{m-1}(s,t)+R(s,t),\quad
 |R|\le C r^m,\quad |\nabla R|\le C r^{m-1}.
 \tag{6.2}
\]
For \(m=1\), \(a=c+O(r)\) is nonzero; there are no exterior nodal branches.

For \(m\ge2\), with \(s=r\cos\theta,t=r\sin\theta\), define
\[
 b(r,\theta)=r^{1-m}a(r\cos\theta,r\sin\theta).
\]
Equation (6.2) gives
\[
 \|b(r,\cdot)-q(\cdot)\|_{C^1([0,\pi])}\le Cr,\qquad
 q(\theta)=c\,\frac{\sin(m\theta)}{\sin\theta}.
 \tag{6.3}
\]
At the endpoints the quotient is interpreted by continuity; its values are \(cm\) and \(c(-1)^{m+1}m\), both nonzero. Its only zeros in \((0,\pi)\) are the \(m-1\) simple roots \(j\pi/m\).

Choose disjoint small angular intervals about these roots, with \(|q'|\ge c_0>0\) and fixed sign on each, and with \(q\) bounded away from zero on their complement, including the two tangential sectors. For all sufficiently small \(r>0\), (6.3) gives exactly one zero \(\theta_j(r)\) in each interval, by endpoint signs and strict monotonicity; there are no other zeros. The implicit function theorem makes \(\theta_j\) smooth for \(r>0\), and \(\theta_j(r)\to j\pi/m\).

Thus the whole exterior nodal set in this punctured coordinate half-disk is
\[
 \{(r\cos\theta_j(r),r\sin\theta_j(r)):0<r<\rho,\ 1\le j<m\}.
 \tag{6.4}
\]
At every point of these arcs, \(\partial_\theta\widehat u=t\,r^{m-1}\partial_\theta b\ne0\). Therefore the gradient is nonzero there. Each arc meets every sufficiently small radius exactly once, so it cannot be a small loop or an extra accumulating component.

On the wall,
\[
 \partial_t\widehat u(s,0)=cm\,s^{m-1}+O(s^m).
 \tag{6.5}
\]
This is nonzero for small \(s\ne0\). Consequently the zeros of this *real-phase* normal derivative on the compact wall are isolated and finite. Complex normal zeros are retained; they are a subset of those zeros for this chosen phase.

No analytic extension of the original wall or physical field through material was used. The remainders in (6.2) are controlled derivatives of a one-sided smooth function, not an uncontrolled pointwise leading-order ansatz.

### 6.3 The fixed reference real nodal set is a finite graph

**Lemma N (NEW author proof).** Fix an original reference field \(U_0\), and put \(u=\Re U_0\). In a sufficiently large closed disk, its nodal set on the exterior side of \(\Gamma_0\), together with \(\Gamma_0\), is a finite graph after introducing finitely many vertices. In particular it has finitely many regular open edges contained in \(G_0\).

First, \(u\not\equiv0\) by the perpendicular-line asymptotic in §3.3. At an interior zero of a real analytic Helmholtz solution, its first nonzero term is a homogeneous harmonic polynomial. The same angular argument, now on the full circle and without dividing by \(t\), gives \(2m\) simple radial branches near a zero of order \(m\). In this analytic case, dividing the convergent polar Taylor series by \(r^m\) extends it analytically to \(r=0\); the implicit function theorem at each simple angular root gives an analytic branch parametrization. Hence an interior critical zero is isolated and its punctured neighborhood contains no other critical zero.

Lemma F gives neighborhoods of every original wall point free of interior critical zeros. A finite subcover of the compact wall excludes accumulation there. In a compact portion of \(G_0\), critical zeros cannot accumulate either: any accumulation point is itself a critical zero and its local analytic fan excludes the accumulation. Thus there are only finitely many interior critical zeros in the bounded region under consideration.

Choose a large physical radius \(R\) with \(K_0\subset B_R\) and \(|s_0|<1/2\) on \(|x|\ge R\). On \(C_R\), the restriction of \(u\) is real analytic and is not identically zero: at \(x=Re\), \(e\perp d\), it is \(1+\Re s_0>1/2\). It therefore has finitely many zeros. The field is analytic on a neighborhood of the circle. Its local nodal branches meet the circle with finite order unless they coincide on an arc; an arc of coincidence would force the analytic circle restriction to vanish identically, already excluded. Thus finitely many additional vertices handle all intersections and tangencies with this artificial circle. No generic perturbation of either material has been made.

Use as vertices the finitely many boundary normal zeros, interior critical zeros, and artificial-circle contacts. Around each choose a small neighborhood in which the preceding fan description is exhaustive. Each such neighborhood has finitely many radial branches and no extra components; its small radial boundary intersects those branches transversely. On the remainder, the nodal set is a compact regular one-dimensional submanifold, possibly with boundary at the chosen neighborhood edges. It admits a finite cover by charts in which the nodal set is a single connected arc. This implies finitely many components, since every component contains a chart and each chart lies in just one component. Each compact component is an interval or a circle. Adding one vertex to each vertex-free circle gives a finite graph.

The original zero wall is included. If it has no boundary normal zeros, add a marked point to regard that circle as a graph component. This does not add an exterior edge or impose any regularity on a competitor.

### 6.4 Confinement by the original complex plane wave

For the above reference \(D_0\), choose \(R\) as in §6.3. Since \(|p|=1\),
\[
 |U_0(x)|\ge1-|s_0(x)|>1/2\qquad(|x|\ge R).
 \tag{6.6}
\]
If a same-data material has any point with radius at least \(R\), choose a maximum-radius point \(y\) of its compact closure. It is a wall point, and the outward radial ray from it avoids that material and \(K_0\). It reaches infinity and belongs to \(E_{0D}\). Taking the actual Dirichlet limit from the ray gives \(U_0(y)=0\), contradicting (6.6). Hence
\[
 K_D\subset B_R\quad\text{for every }D\in\mathcal F(f).
 \tag{6.7}
\]
This is specific to the original nonvanishing complex plane wave at infinity. A one-phase entire incident field such as B's nodal-oval input does not satisfy (6.6).

### 6.5 Every noncontained rival supplies an exposed regular edge

Let \(K_D\not\subset K_0\). There is \(x\in D\cap G_0\): a point of \(K_D\setminus K_0\) has positive distance from \(K_0\), and nearby points of \(D\) still lie in \(G_0\).

Because \(G_0\) is connected and open, choose a path in it from \(x\) to a point far outside both materials, followed by a path to infinity. On the compact initial part take the last parameter at which the path belongs to \(K_D\). Its point \(y\) belongs to \(\Gamma_D\cap G_0\); the path after it lies in \(E_{0D}\).

In a small competitor boundary chart around \(y\), contained entirely in \(G_0\), the local \(D\)-fluid side is connected and meets that final path. The whole fluid half-chart therefore belongs to \(E_{0D}\). Its wall arc has
\[
 U_0=U_D=0.
 \tag{6.8}
\]
The arc contains a regular point of \(u=\Re U_0\), since the interior critical zeros are finite and the arc is nontrivial. It lies on one of the finitely many regular exterior edges \(e\) from §6.3.

This path argument needs neither a global support direction exposing a prescribed point nor a tubular distance function outside an arbitrary nonconvex reference. Hidden components elsewhere are irrelevant to the exhibited final path.

### 6.6 The whole edge and its material-side orientation

Fix such a regular connected edge \(e\subset G_0\). Let \(S_D\subset e\) be the points where the competitor wall coincides locally with \(e\) and its local fluid collar lies in \(E_{0D}\). The initial exposed arc makes \(S_D\ne\varnothing\), and it is open in \(e\).

If \(x_n\in S_D\) tends to \(x\in e\), compactness of \(\Gamma_D\) gives \(x\in\Gamma_D\). A small competitor boundary chart about \(x\) lies in \(G_0\); its fluid half-chart is connected and contains nearby points of the collars at \(x_n\), hence lies in \(E_{0D}\). Consequently \(U_0=0\) on the whole local competitor wall by boundary limits. Since \(\nabla u(x)\ne0\), the implicit function theorem says that the only local zero curve of \(u\) is \(e\). Thus the competitor wall agrees with \(e\) near \(x\), and \(x\in S_D\).

Therefore \(S_D=e\). The material-side choice is constant along the connected edge. A rival cannot stop or depart at a regular point. Departures are possible only at the finitely many vertices already removed in defining the edges. If an edge approaches the artificial circle, the preceding conclusion simply prevents its use by a confined rival; it does not add competitors.

There are two possible orientations for each edge. If two rivals use the same oriented edge, their walls coincide there with the same fluid side, and both actual fields equal \(U_0\) on an adjacent common open collar. Lemma G applies even if this collar is hidden relative to the pair of rivals. It forces the rivals to be identical.

Thus, if the fixed reference graph has \(N_0\) exterior regular edges,
\[
 \#\{D\in\mathcal F(f):K_D\not\subset K_0\}\le2N_0.
 \tag{6.9}
\]
For a formal assignment, order the finite list of oriented edges and assign each rival the first edge it uses. Each label has at most one rival by Lemma G. No edge point, arbitrary length, or continuum of starting positions is being used as an extra label.

### 6.7 Contained touching materials are not an uncounted case

Suppose \(K_D\subset K_0\) and the two walls touch. At a contact point their tangent lines and material normals agree; a transverse crossing or opposite material side would violate local containment. Also \(G_0\subset G_D\), and \(E_{0D}=G_0\), so the actual fields agree there.

Write the local graphs with fluids above them. Containment gives \(f_D\le f_0\). If strict inequality occurs on parameters accumulating at contact, \(U_D\) is zero on the higher graph \(f_0\) by the actual equality on \(G_0\). Section 3.2 forbids this tangential extra zero graph. Therefore the walls agree locally; §3.3 gives \(D=D_0\).

Every distinct contained rival is consequently **strictly** contained:
\[
 K_D\subset D_0.
 \tag{6.10}
\]
For every reference member, there are finitely many members not strictly inside it: the reference itself and those counted by (6.9).

### 6.8 Complete annular area gap, with a direct constant calculation

If \(K_{D_{\rm in}}\subset D_{\rm out}\) are distinct members of the original fiber, then the complete annulus
\[
 A=D_{\rm out}\setminus K_{D_{\rm in}}
\]
has two smooth full boundary components. The actual \(v=U_{D_{\rm in}}|_A\) is zero on the inner wall. On the outer wall it is zero because \(U_{D_{\rm in}}=U_{D_{\rm out}}\) in \(G_{D_{\rm out}}\), with boundary limits taken in the actual exterior of the inner material. Thus
\[
 0\ne v\in H^1_0(A),\qquad Lv=0,\qquad
 \|\nabla v\|_2^2=k^2\|v\|_2^2.
 \tag{6.11}
\]
Nonzero follows from continuation in \(G_{D_{\rm in}}\) and the original behavior at infinity. The full Dirichlet eigenspace is allowed; no first-eigenvalue or simple-spectrum assumption is used.

Here is a self-contained two-dimensional lower bound, so that the new proof does not depend on the unread [GT] or rough-domain [CK] proof inside the Stefanov–Uhlmann references. Extend \(v\) by zero to \(\mathbb R^2\) and use the unitary Fourier transform
\(\widehat v(\xi)=(2\pi)^{-1}\int e^{-ix\cdot\xi}v(x)\,dx\).
Cauchy–Schwarz gives
\[
 |\widehat v(\xi)|\le(2\pi)^{-1}|A|^{1/2}\|v\|_2.
\]
For any \(\rho>0\), Plancherel and a split into the frequency disk and its complement give
\[
 \|v\|_2^2
 \le \frac{|A|\rho^2}{4\pi}\|v\|_2^2
 {}+\rho^{-2}\|\nabla v\|_2^2.
 \tag{6.12}
\]
Take \(\rho^2=2\pi/|A|\), divide by the nonzero norm, and use (6.11):
\[
 1\le\tfrac12+\frac{k^2|A|}{2\pi},
 \qquad\boxed{|A|\ge\pi/k^2}.
 \tag{6.13}
\]
This reproduces the weaker constant needed here by a direct proof. Complex \(v\) causes no change. Zero extension in \(H^1\) is legitimate because this complete annulus is smooth and \(v\in H^1_0(A)\).

### 6.9 Assembled finite-fiber author candidate

**Theorem candidate FF-C002 (NEW author proof).** Under exactly the original admissible smooth Jordan class, fixed \(k>0,d\in S^1\), and coefficient-one incident \(p\), every nonempty equal-far-field fiber \(\mathcal F(f)\) is finite.

**Proof.** Suppose the fiber is infinite and fix a member \(D_0\). By §§6.5–6.7 only finitely many members are not strictly inside \(D_0\), so choose \(D_1\) strictly inside it. Apply the same result with \(D_1\) as reference; the fiber is still infinite, so choose \(D_2\) strictly inside \(D_1\), and continue. This gives
\[
 K_{D_{n+1}}\subset D_n .
 \tag{6.14}
\]
The complete annuli \(A_n=D_n\setminus K_{D_{n+1}}\) are pairwise disjoint subsets of \(D_0\). Every one satisfies (6.13). Therefore for every \(m\),
\[
 |D_0|\ge\sum_{n=0}^{m-1}|A_n|\ge m\pi/k^2,
\]
impossible for sufficiently large \(m\). This proves the candidate conclusion.

**Scope and proof status.** This assembled argument is complete at the present author level; its fragile interfaces have explicit proofs above. It still needs fresh nonauthor reconstruction, especially of Lemma G and the compact finite-graph argument. No such review has occurred in this artifact, and coordinator 004 was not a previously established theorem. No canonical claim has been promoted.

The area lower bound is paired with the independent finite upper bound \(|D_0|\) for disjoint annuli. This is not R012's rejected use of a correction-cost lower bound without an opposing upper bound.

The graph and its size depend on the reference field. No effective uniform bound on the number of members, algorithm enumerating them from measured data, or stability theorem is claimed. The theorem permits two or more isolated members. Consequently it closes none of full M, N2, X2, X0, or original CB2D uniqueness.

## 7. B_001: full-kernel injection, actual nodal ovals, and the exact input limitation

### 7.1 Distribution-input injection does not prove input regularity

B defines
\[
 H_g(x)=\langle g(\omega),e^{ik\omega\cdot x}\rangle,\qquad
 g\in\mathcal D'(S^1).
\]
The Jacobi–Anger expansion has coefficients
\[
 H_g(r,\phi)=\sum_{n\in\mathbb Z}
 i^nJ_n(kr)e^{in\phi}\langle g,e^{-in\cdot}\rangle.
 \tag{7.1}
\]
Distributional Fourier coefficients grow at most polynomially; the Bessel coefficients and their spatial derivatives decay factorially on compact sets as \(|n|\to\infty\). Thus \(H_g\) is entire, solves Helmholtz, and \(H_g=0\) forces every angular coefficient of \(g\) to vanish. In particular \(H_{\delta_d}=p\) exactly, and \(\delta_d\) has not been replaced by an \(L^2\) input.

The combined-potential forward construction in B's §3 avoids inversion of the single-layer trace at an interior resonance. It yields the mathematical all-input map \(F_Dg\), with the full determined normal source and analytic angular kernel. This does not mean all its columns are measured.

For a putative original same-data pair, the R001 complete cells \(V\subset Q_j=G_j\setminus\overline E\) are fixed by its original actual geometry. If \((F_{D_1}-F_{D_2})g=0\), equality in \(E\) and complete wall conditions give
\[
 U_{D_j,g}|_V\in\mathcal E_k(V)
 =\{v\in H^1_0(V):Lv=0\}.
 \tag{7.2}
\]
Own-wall arcs have zero trace directly; other-wall exposed arcs have zero trace by a boundary limit from \(E\). Hidden arcs of the other obstacle lying inside \(Q_j\) are not made artificial zero boundaries.

If the restriction in (7.2) is zero, own-exterior continuation gives \(U_{D_j,g}=0\) throughout \(G_j\). Therefore the entire \(H_g\) is outgoing, hence zero: in a disk its Fourier coefficients are multiples of \(J_n\), whereas outgoing radial coefficients are multiples of \(H_n^{(1)}\), and their nonzero Wronskians exclude a nonzero entire outgoing solution. Equation (7.1) then gives \(g=0\).

This proves the injection
\[
 \ker_{\mathcal D'}(F_{D_1}-F_{D_2})
 \hookrightarrow\mathcal E_k(V).
 \tag{7.3}
\]
Compactness of \(H^1_0(V)\hookrightarrow L^2(V)\) makes the full eigenspace finite dimensional. None of this supplies an elliptic equation on the *input angle* for \(g\), so it supplies no angular regularity.

This use of the R001 complete cells was checked against their full proof. It does not assume all hidden wall contacts finite. For B's nested countertest below, the smooth complete annulus itself suffices, without importing original equal-data geometry for a changed input.

### 7.2 Exact reconstruction of the nodal-oval example

The function \(J_0(r)\) has infinitely many simple positive zeros. B's proof is direct: \(y=\sqrt rJ_0(r)\) satisfies
\[
 y''+(1+1/(4r^2))y=0.
\]
Writing \(y=\rho\sin\alpha,y'=\rho\cos\alpha\) gives
\[
 \alpha'=\frac{(y')^2+(1+1/(4r^2))y^2}{(y')^2+y^2}\ge1.
\]
The vector \((y,y')\) never vanishes by ODE uniqueness. Thus the angle crosses infinitely many multiples of \(\pi\), with simple zeros.

Take two consecutive zeros \(a_1<a_2\), disjoint small intervals \(I_i\) around them, and constants
\[
 c=\min_{I_1\cup I_2}|J_0'|>0,\qquad
 b=\min_{\partial I_1\cup\partial I_2}|J_0|>0.
\]
Choose real \(0<|\epsilon|<\min(c,b)/2\). For
\[
 h_\epsilon(x)=J_0(k|x|)+\epsilon\cos(kd\cdot x),
 \tag{7.4}
\]
the polar equation is \(J_0(z)+\epsilon\cos(z\cos t)=0\). Endpoint signs in each \(I_i\) persist, and its \(z\)-derivative differs from \(J_0'\) by at most \(|\epsilon|\). There is exactly one root \(z_i(t)\in I_i\); its derivative in \(z\) has modulus at least \(c/2\). The analytic implicit function theorem gives a periodic positive analytic radius \(r_i(t)=z_i(t)/k\).

The enclosed domains are legal strictly nested smooth Jordan interiors. Their walls are full zero curves of \(h_\epsilon\), and the gradient is nonzero there because its radial derivative is nonzero. Since the function is real and its tangential derivative vanishes on the wall, the actual normal derivatives for this input are nowhere zero.

The precise angular distribution is
\[
 g_\epsilon=\frac{d\omega}{2\pi}
 {}+\frac{\epsilon}{2}(\delta_d+\delta_{-d}),\qquad
 H_{g_\epsilon}=h_\epsilon .
 \tag{7.5}
\]
The total field on either exterior is \(h_\epsilon\) and the scattered field is zero, by the entire equation, full wall trace, and exterior uniqueness. Therefore
\[
 F_{D_1^\epsilon}g_\epsilon
 =F_{D_2^\epsilon}g_\epsilon=0.
 \tag{7.6}
\]
The annular version of (7.3) makes this pair's distributional difference kernel finite dimensional, yet it contains the nonsmooth \(g_\epsilon\).

**Exact verdict: REFUTED** for the unrestricted assertion “analytic angular kernel plus finite-dimensional distribution nullspace, even for legal obstacle forward operators, forces all null inputs smooth.”

**Not refuted:** a theorem requiring as a separate premise an actual original pure-\(\delta_d\), two-phase equal-data pair and using an additional property of that pair. Equation (7.6) establishes no equality of its original pure-plane-wave columns.

Replacing the cosine in (7.4) by \(\epsilon e^{ikd\cdot x}\) while keeping the other summand real makes the imaginary part \(\epsilon\sin(kd\cdot x)\). A connected zero wall would lie in a single line \(kd\cdot x\in\pi\mathbb Z\), impossible for a Jordan boundary enclosing an open set. This only defeats that proposed replacement; it is not a theorem about an unknown complex outgoing scattered field.

Coordinator 003's displayed distribution has another visible missing plus sign between the smooth term and the atoms. Equation (7.5) records the intended sum directly from B's actual equation (5.2). The coordinator file is left unchanged; the substantive example and its scope are unaffected.

### 7.3 The monotone-path test is already limited

The two ovals have a smooth strict nested interpolation
\[
 r_t(\theta)=(1-t)r_1(\theta)+tr_2(\theta),\qquad
 h_t=\frac{r_2-r_1}{\sqrt{1+(r_t'/r_t)^2}}>0.
 \tag{7.7}
\]
This follows by dotting \(\partial_t(r_t\omega)=(r_2-r_1)\omega\) with the outward unit normal
\((\omega-(r_t'/r_t)\omega^\perp)/\sqrt{1+(r_t'/r_t)^2}\).
It is an actual path of legal mathematical obstacles. Its endpoint scattering operators return the singular input (7.5). Thus unrestricted endpoint regularity for every such path is false.

The general path's intermediate total field need not be (7.4), and no equality along the entire path is asserted. Endpoint equality is enough for this test. Neither injectivity of each individual wall-normal map nor a positive infinitesimal quadratic form makes this endpoint example disappear.

Coordinator 002 explicitly retained the smooth-loop term. If \(g_t=\delta_d+z_t\), \(\dot g_t=iK_tg_t\), and \(z_0=z_T=0\), then legitimate integrated pairings give
\[
 \int_0^T\langle K_tg_t,g_t\rangle\,dt
 =-i\int_0^T\langle\dot z_t,z_t\rangle\,dt.
 \tag{7.8}
\]
Only the constant-\(\delta_d\) contribution integrates to zero. The right-hand side may be nonzero; positivity on the left is not a contradiction. The autonomous spectral lemma in that note has an extra fixed-generator hypothesis and cannot be transferred to a noncommuting geometric path.

**Keep/drop:** drop a general return-kernel regularity theorem. A pure-atom continuation would need a new property of the original source and two actual phases, plus a paid treatment of (7.8). It is not the next preferred task merely because the static models lack a geometric path.

### 7.4 Time reversal: the exact smooth correction remains

For the ordinary \(d\omega\) density convention, stationary phase gives
\[
 H_h(r\theta)=\sqrt{\frac{2\pi}{kr}}
 \left[e^{ikr-i\pi/4}h(\theta)+e^{-ikr+i\pi/4}h(-\theta)\right]
 +O(r^{-3/2}).
\]
Relative to the original outgoing normalization and its conjugate, the outgoing coefficient is \(-4\pi i h(\theta)\), and the incoming coefficient is \(4\pi i h(-\theta)\).

For actual far field \(f\), let \(Jh(\omega)=h(-\omega)\) and
\[
 h_f=\frac1{4\pi i}J\overline f.
\]
Then \(\overline s-H_{h_f}\) is outgoing with far field \(J\overline f\). Its sum with \(H_{\delta_{-d}+h_f}\) is \(\overline U\), which has zero trace on the same complete wall. Consequently
\[
 F_D(\delta_{-d}+h_f)=J\overline f.
 \tag{7.9}
\]
For an original equal-data pair, writing \(A=F_{D_1}-F_{D_2}\),
\[
 g^\sharp=\delta_{-d}-\frac{i}{4\pi}J\overline f
 \in\ker_{\mathcal D'}A,\qquad
 A\delta_{-d}=\frac{i}{4\pi}A(J\overline f).
 \tag{7.10}
\]
This is not \(A\delta_{-d}=0\). The density on the right is known from \(f\), but its image under the unknown all-input difference operator is not extra measured data.

The two singular classes \(\delta_d\) and \(g^\sharp\) are independent even modulo smooth functions because their atoms occur at distinct points. This recovers the old two-phase dimension lower bound, not a new configuration exclusion.

## 8. Main/coordinator models and precise historical deduplication

### 8.1 The main's dilation test reduces exactly to the earlier scalar

For a strict nested pair, index \(D_1\) as the inner material and \(D_2\) as the outer one, with \(A=D_2\setminus K_1\). Put \(X=x-o\). The commutator gives
\[
 L(X\cdot\nabla U_j)=-2k^2U_j.
\]
Let \(Z_j^0=(X\cdot\nabla U_j)/(2k^2)\), and let the outgoing correction \(h_j\) have full original-wall value
\[
 h_j|_{\Gamma_j}=-\frac{X\cdot\nu_j}{2k^2}q_j .
\]
Then \(Z_j=Z_j^0+h_j\) satisfies \(LZ_j=-U_j\) and zero own-wall trace. It is not outgoing: the particular part contains the differentiated original plane wave and the full differentiated scattered field.

On \(G_2\), equal original fields cancel the particular parts, leaving \(w=Z_1-Z_2=h_1-h_2\), an outgoing homogeneous field. For \(v=U_1|_A\), full annular Green gives
\[
 \int_{\Gamma_2}w\,\overline{q_2}=\int_A|v|^2>0 .
 \tag{8.1}
\]
For every full Dirichlet-kernel vector \(\psi\), the same calculation gives
\(\int_{\Gamma_2}w\,\partial_{\nu_2}\overline\psi=\int_Av\overline\psi\).
No resonance modes are lost.

The exact full-source functional is
\[
 \mathcal J_F(H)=H(d)-\frac{i}{4\pi}\int_{S^1}H\overline F .
\]
It sends an outgoing field's far field to the integral of its complete wall trace against \(\overline q\). With
\(M_j(o)=\int_{\Gamma_j}(X\cdot\nu_j)|q_j|^2\), substitution of the actual correction trace gives
\[
 \mathcal J_F(F_{h_j})=-\frac{M_j(o)}{2k^2}.
\]
Thus (8.1) is exactly
\[
 M_2(o)-M_1(o)=2k^2\int_A|U_1|^2.
 \tag{8.2}
\]
This is R012 C_002 §3.1, equation (3.10), with its inner/outer indexing translated. That entire predecessor was read. The new outgoing-adjoint presentation retains a boundary residual but adds no scalar source exclusion.

**False inference tested:** original \(U_1=U_2\) on \(G_2\) forces \(F_{h_1}=F_{h_2}\). The different complete wall trace problems are not identified by the original data; (8.1) would in fact force a nonzero difference under a hypothetical nested pair. This conditional obstruction does not construct such a pair.

### 8.2 Abstract angular constructions: what the calculations prove

The main's positive smoothing construction uses
\[
 T=(I-P_{a u})M_a,\qquad
 a(\theta)=\sin^2(\theta-\theta_d),\quad u=1,\qquad K_0=T^*CT,
\]
where \(C\) has positive rapidly decaying Fourier multipliers. Its \(L^2\) nullspace is the constant space, yet the point masses at the zeros of \(a\) are annihilated. Commuting unitary exponentials and a nontrivial phase on the constants produce two distinct reciprocal analytic response operators with a common nonzero delta column. In its chosen normalization that column is \(2+2i\); indeed
\(\operatorname{Im}(2+2i)=2=\|2+2i\|_{L^2(d\theta)}^2/(8\pi)\).
This retains the displayed optical identity as abstract algebra.

Coordinator 001 makes the distribution-nullspace calculation fully explicit. With normalized measure, it constructs a continuous projection \(P\) on
\[
 E=\operatorname{span}\{1,\delta_0,\delta_\pi\},
\]
using biorthogonal functionals against \(1,\cos2\theta,\cos\theta\). A convolution \(T\) with nonzero multipliers \(\rho^{|n|}/|n|!\) is injective on distributions and entire smoothing. Set \(A=T(I-P)\), \(N=A^*A\). Its real analytic kernel gives the legitimate distribution identity
\[
 u(\overline{Nu})=\int|Au|^2\,dm .
 \tag{8.3}
\]
The argument of the distribution on the left is smooth. Thus \(\ker_{\mathcal D'}N=E\), without treating a distribution as an \(L^2\) vector.

Since \(NP_0=P_0N=0\), the operators
\(S_t=e^{i\alpha P_0}e^{itN}\)
are unitary. For \(0<a<b<2\pi/\|N\|\), set \(\tau=b-a\) and
\[
 \psi(\lambda)=
 \begin{cases}(e^{i\tau\lambda}-1)/\lambda,&\lambda>0,\\i\tau,&\lambda=0.\end{cases}
\]
It has no zeros on \([0,\|N\|]\). For any distribution \(u\), \(Nu\) is smooth and
\[
 (S_b-S_a)u=e^{i\alpha P_0}e^{iaN}\psi(N)Nu.
\]
The factors acting on \(Nu\in L^2\) are invertible, so the difference kernel is exactly \(E\). Each individual delta response has nonzero constant component \((e^{i\alpha}-1)1\). The real symmetric kernels and antipodal commutation supply the stated abstract reciprocity.

These are valid operator countermodels to the listed abstract implications. The C_001, B_001, MAIN_001, and coordinator variants share mechanisms; their agreement is not several independent acceptances of a physical theorem. There are no obstacles, original normals, full actual walls, or obstacle-realization proof in these models.

The property that §6 uses beyond these models is concrete: a same-data rival must realize an oriented zero edge of one actual reference field, with actual matching local germs, and a complete zero wall that cannot depart tangentially. This is an obstacle-specific geometric implication. It proves no angular-kernel regularity theorem.

### 8.3 What the fully read targeted predecessors do and do not contain

| Entire predecessor read | Actual bearing content | Exact comparison with the current work |
|---|---|---|
| R011 frozen B_001 | A real positive-frequency flat perturbation of \(J_2(kr)\sin2\theta\), two full smooth transverse zero walls, no analytic extension through their meeting point; complete quotient/defect calculation | Refutes scalar full-wall continuation from jets. It has one phase and no original scattering realization. It does not refute A's actual field on a ball supplied by a separated rival, Lemma G's shared *open* wall germ, or the finite one-sided fan. |
| R012 frozen C_002 | Full original derivatives and stresses; complete-cell/whole-wall dilation storage; retained buried normal terms and forcing | Equation (8.2) is exact reuse. Positive storage is not a contradiction. No finite-fiber theorem is proved in that predecessor. |
| R012 frozen A_001 | Single-color/Fredholm annihilation, full correction matrices, endpoint trace conditions, optical correction and original full-source growth countercheck | Different from the distribution-input injection and nodal-oval falsification. Its \(-d\) bilinear moments cannot be read as an uncorrected time-reversed physical column. |
| R012 frozen B_002 | Full two-color/control costs, complete-cell kernels, global source terms, finite-row restrictions, and the annular approximation gap for entire-disk tests | Does not prove angular input regularity. The present annular restriction is on actual forward fields, not that old approximation class. No copy of (7.5) or (7.10) is established there. |
| R012 frozen MAIN_003 | The complete combined-source adjudication: \(P(H)=-\langle F,p\rangle\), \(P+I+T_B=0\), full surface jump source, whole-kernel correction and derivative budgets | Confirms that the old nonzero normalized moment is borne by the retained compensation. It does not turn a cost lower bound into exclusion or provide a finite-fiber proof. |

For the R011 test, the actual flat function is built from
\[
 f_0(z)=\exp[-(e^{-i\theta_0}z)^{-a}],\quad
 Q(z,w)=\sum_{n\ge0}\frac{(-k^2w/4)^n}{n!}F_n(z),\quad F_n'=F_{n-1},
\]
so \(4Q_{zw}+k^2Q=0\). The real physical slice is flat but nonzero on a sector of opening greater than \(\pi\); adding it to \(J_2(kr)\sin2\theta\) moves both full zero walls by flat amounts. It does not give a flat nonzero difference of two solutions vanishing on the **same** unchanged full wall. That distinction is exactly why it is compatible with §3.

Its quotient defect also retains, in its notation,
\[
 E_\epsilon=
 \int_C\frac{\epsilon^2v^2|\nabla u|^2}{(u^2+\epsilon^2)^2}
 {}+k^2\int_C\frac{\epsilon^2v^2}{u^2+\epsilon^2}.
 \tag{8.4}
\]
At a regular interior \(u=0\) arc where \(v\ne0\), the first term can grow like \(1/\epsilon\). The finite real nodal graph in §6 does not delete such arcs or divide by \(u\); it merely overcounts possible complex-zero walls by real-zero edges. Thus the defect remains, and is not contradicted or “repaired” by the graph argument.

These comparisons are restricted to the five full bodies supplied. A coordinator-produced text index was only incidentally/partially displayed; its snippets are not proof reading of other history. Project-wide first occurrence and literature-wide novelty remain UNKNOWN.

R005 C retains its original same-source/same-S/same-original-angular-measure scope and positive mixed witness only. R007/R008/R010/R011 old accepted or conditional scopes are not enlarged here. R009 and R012 source-compensation routes are not reopened by renaming tests.

## 9. Exact claim verdicts, nonleading choice, and the next executable step

| Claim tested | Verdict | Evidence and limit |
|---|---|---|
| The two indicated C_001 formulas omit visible plus signs | PROVED | Direct comparison with primary equations (2.10) and (5.1); erratum §2, no frozen overwrite. |
| A's actual closed-material Hausdorff isolation | PROVED | Targeted reconstruction §4 with the full local BO and accessible-wall proof in §3. This is one participating-role audit only. |
| A obtains one ball omitted by every competitor in its fixed outer-envelope family | PROVED | Select one actual inward continuation, then run the same local negative first-intersection test for every member; §4.4. |
| Closed-material Hausdorff proximity alone supplies a small-volume common-core sandwich | REFUTED | Thin smooth tree neighborhoods, (5.3)–(5.4). No same-data counterexample claimed. |
| Confinement and discreteness alone imply finiteness | REFUTED | Discrete subsets may accumulate outside the admissible subset; §4.5. |
| Equality of a local germ alone licenses identification of all hidden common fluid | CHECKPOINT | No such implication is used or proved; §6.1 proves the different local wall-propagation statement under complete actual-wall hypotheses. |
| Common-germ propagation under Lemma G's exact hypotheses | PROVED | NEW author proof §6.1, not an inherited reviewed result. |
| Finite one-sided nodal fans and a finite fixed exterior real nodal graph | PROVED | NEW author proofs §§6.2–6.3, including divided remainder, loop exclusion and circle contacts. |
| Every noncontained rival uses a complete oriented edge, and each such label has at most one rival | PROVED | NEW author proofs §§6.5–6.6; relies on Lemma G, not hidden-fluid equality. |
| Complete nested annuli have area at least \(\pi/k^2\) | PROVED | Direct Fourier split §6.8; entire resonance kernel permitted. |
| Coordinator 004's finite-fiber conclusion, as an accepted project theorem | CHECKPOINT | Complete NEW author candidate FF-C002 in §6.9; fresh nonauthor review still absent. |
| Analytic smoothing and finite-dimensional distribution nullspace force smooth null inputs | REFUTED | B's actual operator example §§7.1–7.2 and the explicit abstract constructions. |
| B's nodal ovals are original pure-plane-wave same-data obstacles | CHECKPOINT | Not established; input (7.5) is different and one-phase. They supply no original counterexample. |
| Unrestricted singular-input exclusion for every monotone obstacle path | REFUTED | The explicit nested path and endpoint input (7.5), §7.3. |
| B's time reversal supplies equality of the uncorrected \(-d\) columns | CHECKPOINT | The calculation supplies only (7.10); deleting its nonzero smooth correction is unsupported. No actual counterexample to the unmeasured equality is claimed. |
| Main's new scalar dilation information differs from R012 storage | REFUTED | Exact substitution (8.2) and full predecessor comparison. |
| The abstract angular models realize original obstacles | CHECKPOINT | No realization proof; not asserted by their authors. |
| Full original CB2D uniqueness, or any full M/N2/X2/X0 branch | CHECKPOINT | A second isolated admissible member has not been excluded. |

The “REFUTED” entries concern the precise general assertions or duplicate-information claims displayed in the table; they do not manufacture an actual same-data obstacle pair. The uncorrected time-reversal column is instead left CHECKPOINT: (7.10) retains an uncomputed correction, and does not establish the existence of a physical pair with unequal \(-d\) columns.

**Nonleading keep/drop choice.** Keep A's local theorem and the new finite-fiber candidate as the strongest concrete outputs for targeted challenge. Drop the unrestricted angular/path regularity shortcut. Freeze the main's dilation scalar as exact reuse of the old storage budget. This choice follows the reconstructed interfaces, not a preference for the main's selection or agreement among models.

**Executable next step.** The coordinator can freeze §6 and ask a fresh reader to reconstruct precisely (i) the open/closed proof of Lemma G when the initial collar is hidden relative to the two rivals, and (ii) the passage from one-sided Taylor remainders to the compact finite graph and complete oriented-edge assignment. A second reader, if the coordinator chooses to advance this partial theorem, should reconstruct the entire §3→§6 chain independently. This C role does not perform or count as either review.

For continued discovery, the exact remaining original-problem task is to test a hypothetical *second isolated member* with its actual complex field and complete walls. Finiteness is not an exclusion certificate for that member, and a request for a generic positive-path estimate does not address B's countertest. No concrete estimate closing that last task is supplied here.

**Exactly one first open mathematical arrow toward the original target:**
\[
 \text{the original fixed unit-plane-wave constraints on a finite equal-data fiber}
 \quad\Longrightarrow\quad
 \text{that fiber contains no second admissible member}.
 \tag{OPEN}
\]
No accepted global exclusion count is increased by this participating-role report. If FF-C002 survives independent review, it will exclude infinite ambiguity while still leaving (OPEN). No whole verifier was called because a complete original uniqueness blueprint is absent.

## 10. Reproduction, read scope, and operational limits

Reproduce the mathematics in this order:

1. Check the weighted boundary identities (3.1)–(3.3), then the tangential zero-graph calculation (3.4).
2. In A's proof, exhibit both maximal-parameter fluid paths; check that the inward field is the actual \(U_{D^a}\) on a full ball and that the same ball works for the whole restricted family.
3. Compare the complete supplied Stefanov–Uhlmann theorem with the explicit thin-tree material sequence.
4. For the new proof, verify (6.2) in \(C^1\) angular norm, the local-germ open/closed argument, and each path/component assertion in §§6.5–6.7.
5. Check the Fourier normalization and frequency split (6.12); then sum the disjoint complete annuli.
6. Check the nodal-oval root inequalities and its actual distribution (7.5), the time-reversal constants, and the full-source substitution reducing the main's scalar to (8.2).

All mathematical calculations are analytic. There is no numerical certificate, physical optimization, truncated spectral validation, or formal proof. The accompanying script checks artifact bytes, frozen-file preservation, source hashes, and JSON/time bindings only.

READ_LEDGER_002.md distinguishes full proof reading, selected source rereads, hash-only files, summaries and unexamined external dependencies. No memory/search MCP operation, store write, model launch, Git/Goal operation, service/config/permission change, or whole verifier call occurred. Two targeted built-in public-source query batches were used under the supplied permission for primary-source retrieval; no exact finite-ambiguity proof was acquired. No denial was bypassed, and prior denied/missing persistence remains missing.

Only new 002 files under `results/R013_C/` are written in this stage. The newer C_002 path restriction supersedes C_001's runtime-write instruction; the stage's progress record is consequently `PROGRESS_002.md` in this results directory. This return enables subsequent targeted work and does not end R013.
