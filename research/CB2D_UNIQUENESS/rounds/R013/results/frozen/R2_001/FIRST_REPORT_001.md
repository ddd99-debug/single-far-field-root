# R013 R2_001 — immutable first nonauthor report

Scoped review verdict: **correct within stated scope**.

This first report was written after one complete independent reconstruction of the frozen candidate's §§2–7 and the separate calculation in §9, and before any proposed repair or new theorem. No repair is proposed. This file is to remain unchanged; its final delivery hash is recorded in `CHECKSUMS_001.sha256`.

## Identity and review boundary

- Reviewer: fresh R2_001 nonauthor context, not the author or the earlier participating C role.
- RH_MODE: `RETHLAS_ONLY`.
- Original problem: `cb2d/CB2D-R001-20261016`.
- Activation: `CB2D-R013-20261020T074014Z-06ec3192`.
- Original interval: 2026-10-20T07:40:14Z through 2026-10-20T13:40:14Z. The first live clock read in this review was 09:01:00 UTC, within that interval.
- Requested native configuration: Astra/ultra; no configuration change or additional model call was made. Backend weights: UNKNOWN.
- Reviewed object: `input/review/MAIN002_FROZEN.md`, all 530 lines read.
- Actual SHA256: `7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56`; actual size: 28659 bytes. Both match the supplied binding.
- All four listed R001 foundations were read completely and their hashes matched `input/EXACT_REVIEW_INPUTS.json`.

The statement reviewed is: for each original, previously fixed \(k>0,d\in S^1\), with the actual incident field \(p(x)=e^{ikd\cdot x}\) of coefficient exactly one, each complete complex far-field fiber among the original nonempty bounded smooth Jordan materials is finite, possibly empty. For a nonempty fiber, the proof obtains an actual inclusion-minimal member \(D_{\min}\) and
\[
 \#\mathcal F(F)\leq 1+2e_{D_{\min}},
\]
where \(e_{D_{\min}}\) counts the finite regular exterior nodal edges of \(\operatorname{Re}U_{D_{\min}}\) in the common enclosing ball, with the subdivisions described in the proof. This is not a bound by one, nor a bound depending only on \(k\) and an enclosing radius.

No additional geometric, spectral, incident-field, or hidden-fluid hypothesis was needed in the reconstruction.

## First reconstruction findings

### 1. The supplied boundary-order proof closes its own dependency

For the harmonic lift and the weights in the supplied BO proof, direct integration gives
\[
 I=4\int v((x-y)\cdot\nabla v)w,\qquad
 sH'=(n+2)H+\tfrac12 I,\qquad
 sI'=(n+2)I+8J+B.
\]
The boundary term is
\[
 B=\int_{\partial O\cap B_s(y)}((x-y)\cdot\nu)|\nabla v|^2w^2
\]
with the displayed positive sign. The outward normal of the upper graph domain is proportional to \((Df,-1)\); choosing \(y=Ar^2e_n\), \(A>M+1\), makes this term nonnegative for the required radii. Cauchy–Schwarz then gives monotonicity of \(I/H\) and logarithmic convexity of \(H\) in \(\log s\).

The three shifted radii in the supplied proof compare to \(G(r/4),G(r/2),G(r)\) in the correct directions. Their logarithmic coefficient is \(1+O(r)\), not a fixed number greater than one. Consequently the dyadic logarithmic growth ratios are uniformly bounded, giving a polynomial lower bound on \(G\). Infinite-order vanishing would contradict it. The lift \(v(x,t)=e^{kt}h(x)\) is harmonic in three dimensions because \(\Delta_xh=-k^2h\). Its wall is the product of the original smooth wall with an interval. The first planar jet is therefore finite, harmonic, and zero on the tangent line.

This uses the proof actually supplied. An unread historical C033 or three-dimensional ancestor is not an additional missing premise.

### 2. The outer ball applies to every actual fiber member

Choose \(R\) from one member so that \(\overline D_0\subset B_R\) and \(|s_0|<1/2\) outside. The original \(|p|=1\) gives \(|U_0|>1/2\) there. If another member reaches radius \(r_*\ge R\), a maximum-radius point is on its wall. The outward radial ray beyond that point avoids both closed materials and belongs to their actual unbounded common fluid. Equality there and continuity to the competing wall force \(U_0=0\) at the maximum point. This is a contradiction. No access through hidden fluid is used.

### 3. The finite graph argument establishes branches, not only tangent directions

The phase \(u=\operatorname{Re}U_D\) is nonzero, as seen along \(x=tJd\) at infinity. In normal coordinates, the exact division \(f=tg\) occurs before any angular remainder estimate. If the first jet is \(c\operatorname{Im}(s+it)^m\), the divided leading angular function is
\[
 q_m(\theta)=c\frac{\sin(m\theta)}{\sin\theta}.
\]
Its endpoint limits are \(cm\) and \((-1)^{m-1}cm\), both nonzero. Its \(m-1\) interior zeros are simple. The uniform \(C^1\) angular error is \(O(r)\), so each small positive radius has exactly one zero near each such angle and none elsewhere. The implicit branches vary with radius; each is regular away from the wall point. This excludes small extra loops and tangent entrances, including in the angular endpoint regions.

The wall normal derivative is \(cm\,s^{m-1}+O(|s|^m)\), so each of its zeros is isolated. Compactness makes their number finite. Interior critical zeros are isolated by the corresponding analytic polar expansion, and cannot accumulate at the wall or the artificial circle. The circle has finitely many intersections because its analytic restriction is not identically zero: at either point perpendicular to \(d\), \(u>1/2\). After finite fan neighborhoods are removed with finite cuts, the compact regular remainder has a finite cover by connected implicit-function arcs. This gives finitely many components and edges; vertex-free loops can be marked once. The proof does not need the two competing walls' hidden intersections to be finite.

### 4. The new common-germ theorem is established locally

The older exposed-geometry proof propagated collars in the unbounded common component. The frozen candidate makes a stronger, separately justified assertion about a possibly hidden common germ.

At a limit point of locally coincident walls with identical fluid-side germs, the two normals agree. The region above the maximum of the two local wall graphs is connected, lies in both actual exterior domains, and contains a previously equal open patch. Unique continuation therefore applies on this local region. It makes the upper wall a zero wall for the lower wall's field wherever the graphs differ.

For either ordering of the two graphs, the divided difference \(H(s)\) in (5.2) is smooth; if positive gaps accumulate, it and all its derivatives vanish along an accumulating open set. Its first possible Taylor term is \(\partial_yP_m(s,0)\). Together with \(P_m(s,0)=0\), this would give zero Cauchy data for a nonzero harmonic polynomial, which is impossible. Thus the walls agree near the limit point. The coincidence-and-germ set is consequently open and closed on the connected original wall, and both Jordan walls and bounded interiors agree.

This argument does not extend equality to a different hidden fluid component. It does not invoke a Helmholtz extension through an arbitrary smooth wall.

### 5. Touching containment is genuinely ruled out

For weak closed containment, \(G_D\subset G_{D'}\), and equality holds throughout the connected \(G_D\). At a contact point, the wall normals agree and the outer graph lies above the inner graph. If the walls do not agree locally, their positive gap produces exactly the forbidden tangential zero graph for the inner member's actual field. If they do agree locally, the common-germ theorem gives equality of the materials. Thus distinct weakly contained members are strictly separated, \(\overline{D'}\subset D\). The later annulus argument is not being applied to a touching or cusped difference.

### 6. The edge assignment is an injection on actual materials

A noncontained member has interior in \(G_D\). A path in \(G_D\) from a far exterior point to that interior has a first contact with its closed material. A small fluid half-neighborhood at this contact is connected to the preceding path, so it is in the actual unbounded common component. This yields an exposed zero arc of \(U_D\) containing a regular graph subarc.

For a fixed regular edge, the set of points occupied by the competing wall with an accessible fluid collar is nonempty and relatively open. At a limit point in the edge, closedness of the competing wall and connectedness of its local fluid half-neighborhood preserve accessibility. The unique local regular zero arc then forces local wall coincidence. The occupancy set is closed and hence the entire edge. The material side cannot change on this edge.

If two members occupy the same oriented edge, their actual fields equal the reference field on a common local fluid patch. The common-germ theorem applies even if that patch is hidden relative to those two members. Hence each oriented edge labels at most one material, establishing the bound \(2e_D\) on noncontained members.

### 7. The minimal member is obtained by finite descent

For strict containment, the actual inner-member field on the smooth annulus is a nonzero complex Dirichlet \(k^2\)-eigenfunction. Nonzero follows from unique continuation in that member's connected exterior and the original incident/outgoing condition. No part of the annular kernel is discarded.

For its \(L^2\)-normalized zero extension,
\[
 \int|\widehat v|^2=1,\quad
 \int|\xi|^2|\widehat v|^2=k^2,\quad
 |\widehat v|^2\le |A|/(4\pi^2).
\]
At least half of the mass lies in the frequency disk of radius \(\sqrt2k\). Therefore \(|A|\ge\pi/k^2\). In a descending chain the annuli are pairwise disjoint inside the fixed original \(D_0\), so their total area is at most \(|D_0|<\infty\). More than \(|D_0|k^2/\pi\) steps are impossible. A finite sequence of choices therefore reaches an actual minimal member; there is no limit domain or compactness assumption. All other members are noncontained relative to it and are counted by the oriented edges.

### 8. Section 9 has the correct full-source signs and constants

Under its explicitly conditional complete complex zero-loop assumption, the exterior restriction of \(U_0\) is the actual scattering solution for \(D_\Sigma\). For the actual zero extensions,
\[
 L(U_0\mathbf1_A)=q_0\delta_{\Gamma_0}-q_\Sigma\delta_\Sigma,\qquad
 S_\Sigma q_\Sigma-S_{\Gamma_0}q_0=U_0\mathbf1_A.
\]
The signs follow from the annular outward normals \(-\nu_0\) and \(\nu_\Sigma\), and \(L\Phi=-\delta\). The nonzero annular field remains present. The complete Hankel fundamental solution, not just its singular term, enters both layers.

Distributional testing gives (9.5) without conjugation. With the explicit test \(\bar p\), both wall moments are \(-F(d)\). Independently checking the large-circle Wronskian with coefficient \(e^{i\pi/4}/\sqrt{8\pi k}\) gives the factor \(i/(4\pi)\), hence
\[
 \operatorname{Im}F(d)=\|F\|_{L^2(S^1)}^2/(8\pi)>0.
\]
Finally,
\[
 L(\bar p h)=\bar p(\Delta h-2ikd\cdot\nabla h),\qquad
 L(ph)=p(\Delta h+2ikd\cdot\nabla h).
\]
The frozen calculation retains these terms, both wall sources, and the full actual annular field. It provides no contradiction and does not claim to construct the hypothesized loop.

## Defects, scope, and remaining arrow

First invalid line in the reviewed chain: **none found**. No fatal defect, missing proof, or additional hypothesis was identified in §§2–7 or the separate §9 calculation. The detailed expansions in `FULL_RECONSTRUCTION_001.md` document this reconstruction; they are not repairs of a rejected step.

This report does not verify the historical claims in §1, the external literature attribution in §8, novelty, the unsupplied A/B/C work, unrelated radiation-Gram conclusions in the source foundation, or original uniqueness. Reading those passages is not acceptance of their claims.

Exactly one first open arrow for the original target remains: **finite actual far-field fiber \(\Longrightarrow\) at most one actual original material**. The conditional annular source calculation does not supply this arrow. This is one fresh nonauthor report, not the coordinator's final adjudication or the second independent reconstruction.

Terminal project verdict: **CHECKPOINT**. The bounded R2_001 review is complete; the original uniqueness problem and the round are not declared complete.
