# R1 independent initial review: T036 review_packet002

## Review disposition and exact object

**Terminal workflow verdict: CHECKPOINT.** This is a completed cold nonauthor initial review, not a lead adjudication, service acceptance, closure of the reviewer context, or closure of the research stage.

**Mathematical assessment:** the supplied argument supports the whole exact declared implication. I found no missing mathematical implication in that argument or in the complete supplied C033 dependency. **First missing mathematical implication: NONE.** This assessment is confined to the packet bytes bound in `INITIAL_REPORT_BINDING.json`.

The object audited is the following implication, with all the qualifications in the frozen statement retained. Fix $k>0$, $d\in S^2$, and $p(x)=\exp(ikd\cdot x)$. A CB material is nonempty, bounded, open and one-sided smooth, with connected material, entire boundary and own exterior. Let $D_0=D$, $D_1=\rho(D)$, where $\rho(x)=Qx+b$, $Q$ is orthogonal, $Qd=d$, and $\exp(ikd\cdot b)=1$. The fields $U_j=p+s_j$ are the actual sound-soft responses, defined in $G_j=\mathbb R^3\setminus\overline{D_j}$, zero on every donor wall, with outgoing scattered parts and the full FF4 far-field normalization. Let $E$ be the unbounded component of $G_0\cap G_1$ and $K=\mathbb R^3\setminus E$. A CB target $T$ has $\overline T\subset K$. Its field $V\in H^1_{\rm loc}(G_T)$ satisfies the homogeneous weak Helmholtz equation throughout its whole exterior, has zero trace on its entire wall, and equals $U_0$ outside a ball. A finite family of open cells has dense union in $G_T$; on each cell $V=c_\alpha U_0+d_\alpha U_1$, with constant complex coefficients, and any donor with nonzero coefficient is available on that entire cell in its actual exterior. All seams and edges are included in the weak equation. No bounded-cell coefficient row-sum is assumed. The conclusion is

\[
T=D\quad\text{or}\quad D\ne\rho(D)\ \text{and}\ F_0=F_1\ \text{on all of }S^2.
\]

This is neither impossibility of transplantation nor uniqueness for all CB or SC obstacles. In particular, a separately realized nonidentity target satisfying the hypotheses could establish a first donor counterpair. Nothing in this review changes that logical direction.

## Independence, evidence and method

I read the entire frozen statement, proof, dependencies, claim-difference text and binding; all 150 lines of `dependencies/C033_COMPLETE.md`; and both entire C084 R3 prior files (35 and 135 lines). C066 was not semantically read. Its bytes were hashed and its lines counted by the inventory operation, as explicitly distinguished in `READ_SCOPE.json`. No other author output, peer review, live lead commentary, root steering file, actual verification response or service verdict was opened before this report. The frozen binding's status/provenance strings and the authorized prior proof texts were visible; they were not mathematical premises. The user-provided repository instructions and reviewer assignment were also visible.

All packet hashes matched the supplied manifest at the first observation. The binding itself has SHA256 `b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4`. Hashes identify the reviewed bytes; they do not establish any theorem. The final binding records a second byte check.

The calculations below independently reconstruct arguments present in the supplied proof and C033. They are audit calculations, not a replacement proof or a proposed repair. No new carrying lemma, hypothesis or external theorem is introduced to obtain the favorable assessment. No author repair is supplied or self-accepted. I did not run numerical scans, models, Lean, external search or any verification service, and did not create agents or operate Goal/Git/configuration/account/service/permission APIs.

Requested role configuration was `gpt-6-astra`, reasoning effort `ultra`, `fork_context=false`. The actual serving backend/model identity is not independently exposed to this reviewer and is recorded as UNKNOWN, not certified from the request. Review mode is AUDIT_RH with cold, packet-limited history visibility.

## 1. Analytic and physical domain checks

### 1.1 The weak equation is a real carrying hypothesis

The representation on cells is not being used to infer source-free gluing. The global weak equation on **all** $G_T$, including seams and edges, is a separate explicit hypothesis. Multiplication by $e^{kt}$ lifts a weak Helmholtz solution to a weak harmonic function in one extra variable, since

\[
\Delta_{x,t}(e^{kt}V)=e^{kt}(\Delta_x V+k^2V)=0.
\]

Interior harmonic regularity and analyticity therefore apply to $V$ at every interior point of $G_T$, including artificial seams. Connected-domain propagation of a zero open set is legitimate. Cellwise value matching alone would not suffice, but the proof does not assert that it does. No derivative-jump surface source, edge source or volume source is silently discarded.

The zero wall condition is read as the stated genuine Dirichlet trace on the entire smooth wall. It is not read as pointwise vanishing almost everywhere with an allowance for singular untraced wall points. Merely writing $H^1_{\rm loc}(G_T)$ would not, by itself, supply a boundary trace; the additional trace condition is part of the statement. This is the ordinary trace convention needed for the packet's Dirichlet regularity and Green identity. I do not identify a missing theorem step under that convention. Making boundary-local Sobolev regularity explicit would improve notation, but no such edit or extra assumption is silently substituted here.

### 1.2 Physical identification, outgoing identity, and every angular mode

Because $V=U_0$ outside a ball, its scattered remainder (V-p) is outgoing there with exactly the coefficient-one original incident wave. Together with its whole-domain PDE and whole-wall zero trace, this is the target's physical scattering problem. The imaginary Green identity for the difference $w$ of two solutions has zero inner-wall term. With the specified FF4 convention,

\[
\lim_{R\to\infty}\operatorname{Im}\int_{|x|=R}\overline w\,\partial_r w\,dS
=\frac{k}{16\pi^2}\int_{S^2}|F_w(\theta)|^2\,d\theta.
\]

The volume contribution is real, hence this is zero. Since $k>0$, the entire far-field function vanishes. In the outgoing spherical-harmonic expansion, each coefficient has a nonzero scalar multiple as its far-field coefficient. Completeness eliminates every mode; continuation occurs only in the connected actual exterior. This does not assume nonresonance of an interior domain or a simple eigenvalue. Conversion of C033's FF1 zero/equality conclusion to FF4 is harmless; the numerical factor above agrees with FF4.

A physical total field cannot vanish on any exterior open set: analytic continuation would make it vanish on its connected own exterior, contradicting $p+O(r^{-1})$ with $|p|=1$ at infinity. C033 additionally uses nontriviality of the **real** component. This is justified there by $x_N=(2\pi N/k)d$, for which $\operatorname{Re} U_j(x_N)=1+O(N^{-1})$. Thus its real boundary-order lemma applies to the actual fields, including $V$ when needed.

### 1.3 Envelope and accessible exterior

The complement of a sufficiently large ball is contained in the common donor fluid and in its unique unbounded component. Consequently $E$ is connected and open and $K$ is compact. Containment $\overline T\subset K$ gives $E\subset G_T\cap G_0$. The analytic difference $V-U_0$ vanishes near infinity and hence on all of $E$. This conclusion is not propagated into any bounded common-fluid component.

Later, when C033 is applied to $D_0,T$, the relevant unbounded common exterior is the one for **that** pair. The connected unbounded set $E$ is contained in it. Thus a collar already proved to lie in $E$ really is accessible for the new pair; the proof is not conflating two potentially different common exteriors.

## 2. Independent reconstruction of the complete C033 dependency

This section covers all of `C033_COMPLETE.md`, including the finite-boundary-order lemma and Lemmas A--E, not just its asserted common-patch conclusion. Its historical correctness labels are not used.

### 2.1 Regularity and local extensions (lines 19--27)

A one-sided smooth wall supplies regular openness and smooth local Dirichlet regularity. Compact smooth boundary components form a finite family because components are open in a locally connected manifold and compactness gives a finite subcover. The smooth extensions through a wall are used solely to discuss boundary jets and Taylor polynomials. They are never assumed to solve Helmholtz inside material. Equal far fields give equal actual fields only in the unbounded common exterior, by the all-mode argument above. These are the precise domains required later.

### 2.2 Weighted frequency identities and their sign (lines 31--70)

For the harmonic function $v$ in the true-side chart, set $X=x-y$, $w=s^2-|X|^2$, and use the packet's weighted quantities $H=\int v^2w$, $I=\int|\nabla v|^2w^2$, $J=\int(X\cdot\nabla v)^2w$. All integrals are over the actual chart side intersected with the ball. The graph has zero value trace; the sphere weights vanish.

Integration of $\operatorname{div}(v\nabla v\,w^2)$ gives $I=4\int v(X\cdot\nabla v)w$. Integration of $\operatorname{div}(Xv^2w)$, together with $H'=2s\int v^2$, gives

\[
sH'=(n+2)H+I/2.
\]

For $P=|\nabla v|^2X-2(X\cdot\nabla v)\nabla v$, one has $\operatorname{div}P=(n-2)|\nabla v|^2$. On the graph, $P\cdot\nu=-(X\cdot\nu)|\nabla v|^2$. Keeping that negative flux when moving terms yields exactly

\[
sI'=(n+2)I+8J+B,\qquad
B=\int_{\partial\Omega\cap B_s(y)}(X\cdot\nu)|\nabla v|^2w^2.
\]

The packet's plus sign on $B$ is correct. Since $I^2\le16HJ$, the frequency $N=I/H$ satisfies

\[
N'=\frac B{sH}+\frac{8J}{sH}-\frac{N^2}{2s}\ge0
\]

whenever the graph sign is nonnegative. This gives convexity of $\log H$ in $\log s$. The restriction to regular radii and subsequent absolutely continuous integrated identities is sufficient; no artificial chart boundary is present.

### 2.3 Scale-dependent inward centers and finite boundary order (lines 72--106)

For $\Omega=\{x_n>f(x')\}$, $f(0)=Df(0)=0$, the outward normal is $(Df,-1)/\sqrt{1+|Df|^2}$. At the **fixed center for a given scale** $y=Ar^2e_n$,

\[
(x-y)\cdot\nu=\frac{x'\cdot Df(x')-f(x')+Ar^2}{\sqrt{1+|Df|^2}}\ge0
\]

on graph points in $B_r(0)$. The Hessian bound gives $|x'\cdot Df-f|\le M|x'|^2/2$, so the prescribed $A>M+1$ suffices. All balls of radius at most $r-Ar^2$ about this center remain in that signed range. Frequency differentiation is done with $y$ fixed, not while moving it with $s$.

The positive-part weight comparison follows from the triangle inequality with displacement $a=Ar^2$. For $s_1=r/4-a$, $s_2=r/2+a$, $s_3=r-a$, the comparisons have exactly the needed directions: $H_y(s_1)\le G(r/4)$, $H_y(s_2)\ge G(r/2)$, $H_y(s_3)\le G(r)$. Inserting them into logarithmic convexity gives the displayed adjacent-doubling inequality, with multiplier $L(Ar)=1+O(r)$.

At $r_j=2^{-j}r_0$, its losses have summable logarithms. Hence the adjacent log-growths $F_j=\log[G(r_j)/G(r_{j+1})]$ are bounded, and $G(r_j)\ge G(r_0)e^{-C_*j}$. Monotonicity interpolates a fixed power lower bound at every sufficiently small radius. Infinite boundary vanishing would instead imply $G(r)\le C_Nr^{2N+n+2}$ for every $N$, a contradiction. The lift $e^{kt}u$ uses the four-dimensional graph independent of $t$, with the same type of Hessian bound. It proves finite boundary order for a nontrivial real Helmholtz component. No analytic boundary, uniform order, nonzero first normal derivative, or quantitatively uniform estimate is inserted.

### 2.4 No tangent secondary sheet on an accumulating open set (lines 109--119)

The divided difference is formed as the smooth integral

\[
F(s)=\int_0^1\partial_z\widetilde u(s,f(s)+\tau(g(s)-f(s)))\,d\tau.
\]

On the open set where $g>f$ and the second graph is a true-side zero, the full segment is in the actual solution side; the fundamental theorem of calculus makes $F=0$. All derivatives vanish there. Continuity of each derivative makes every jet at the accumulating base point zero. This does not need a cone or a lower bound for the sheet gap.

Let $P_m$ be the first nonzero homogeneous boundary Taylor polynomial supplied by finite order. The true-side equation gives $\Delta P_m=0$, and the original wall gives $P_m(s,0)=0$. Both graphs are $O(|s|^2)$, so the degree (m-1) part of $F$ is exactly $\partial_zP_m(s,0)$. Flatness forces it to vanish. Writing $P_m=\sum_a z^ap_a(s)$, zero value and normal data give $p_0=p_1=0$; the harmonic recurrence forces every coefficient zero. This contradicts the definition of $P_m$. The proof never divides by a normal derivative. Its only division is by a strictly positive geometric gap at points where that gap exists.

### 2.5 Same and opposite normal contacts with actual common-fluid access (lines 121--127)

At a same-normal exposed contact, the local common exterior $z>\max(f_1,f_2)$ is connected and meets $E$, so all of it is in $E$. On any open set $f_2>f_1$, the upper donor wall is in the first donor's true fluid; approaching it from that collar gives a genuine secondary zero sheet. Lemma A excludes its accumulation at the contact. Interchanging the donors excludes the opposite sign. If the two graphs differed arbitrarily close, one sign would have an accumulating subsequence. Therefore they coincide locally, including material sides and the exposed collar.

At an opposite-normal contact, the local common fluid is the strip $f<z<g$, which can have inaccessible components. The proof uses only the projection of the actual $E$-part. That projection is open and accumulates at the contact. Every selected vertical fiber is connected in the common fluid and meets $E$, hence is entirely in $E$. Its upper-wall trace again gives the secondary true-side zero sheet, contradicting Lemma A. This checks the essential access distinction: unselected hidden strips are never presumed accessible.

### 2.6 Clopen propagation to whole boundary components (lines 129--133)

The common exposed same-side set $C$ is relatively open in each wall by definition. For a sequence in $C$ converging on the first wall, the limit is on the second wall and on $\partial E$, both closed sets. Equality of continuous outward normals survives at the limit. The same-normal result then restores local coincidence, same sides and an exposed collar; the limit is in $C$. The argument is symmetric for the other wall. Thus $C$ is clopen on each wall and is a finite union of complete boundary components. A same-side exposed open patch supplies a point in $C$. This is the complete carrying common-patch conclusion used by T036; it is not accepted merely from its label.

### 2.7 Remaining exposed transverse curves and rational angle (lines 135--149)

I also checked the portions not needed for the retained-patch arm. Independent local defining functions for two transverse walls, plus a coordinate along their intersection, identify their local common exterior with a connected positive quadrant. Its access to $E$ makes the entire local intersection axis exposed. Thus $T$ is locally an embedded one-manifold without boundary. A convergent sequence of transverse contacts cannot limit to opposite normals, by Lemma B, or to equal normals, because local wall equality would eliminate nearby transverse points. The transverse set is therefore compact. Its connected components are open in this compact manifold, hence finite in number, and each compact connected one-manifold without boundary is a circle.

Equal actual fields on $E$ give equal boundary jets at a transverse contact by taking true-side derivative limits. Their finite nonzero leading polynomial is harmonic and zero on both tangent planes. In coordinates along their intersection line, select the largest nonzero power of that line coordinate. Its coefficient is a nonzero homogeneous planar harmonic polynomial and vanishes on the two lines. Its sine/cosine angular form forces the line angle, and hence the normal angle or its supplement, to be a rational multiple of $\pi$. Continuity on each connected transverse circle makes this rational-valued angle constant. This uses neither convergent boundary Taylor series nor constancy of the vanishing order.

**C033 result of reconstruction:** all supplied assertions 1--3 are supported by the supplied proof. No missing signed term, tangent access premise or closure step was found. Only the exposed common-patch consequence is needed in the current theorem.

## 3. Last-exit geometry and the retain-or-cut alternatives

### 3.1 Distinct rigid images expose a wall away from the other donor

The phase condition has the correct sign: $p(\rho^{-1}x)=e^{ikd\cdot x}e^{-ikd\cdot b}=p(x)$. Orthogonality preserves the Laplacian and outgoing scattering, including orientation-reversing isometries. The two donor materials have the same volume and are regular open.

If $D_0\ne D_1$ but $D_0\setminus\overline{D_1}$ were empty, openness and regular openness would imply $D_0\subset D_1$. A proper inclusion of these smooth regular-open sets leaves an open strict difference: a point on the smaller wall has an exterior half-chart inside a sufficiently small ball of the larger open set. That positive-volume difference contradicts equal volume. Thus the starting $x\in D_0\cap G_1$ exists.

The connected open exterior $G_1$ is path connected. Along a continuous path to a far point, the preimage of $\overline{D_0}$ is a nonempty compact set missing the final endpoint. Its maximum parameter $t_*$ is on $\Gamma_{D_0}$; every later point is in the common fluid and connected there to the far endpoint, hence in $E$. This argument permits infinitely many earlier crossings and any tangencies. The last-exit point is still in the actual open $G_1$.

A sufficiently small smooth boundary ball there lies in $G_1$. Its connected exterior half meets the escaping tail and lies in $E$. Its donor-material half and wall cannot lie in $E$. Hence exactly $K\cap B=\overline{D_0}\cap B$. This does not claim regularity of the whole filled envelope or exclude hidden pockets elsewhere.

### 3.2 Retained patch

Every point of the selected open patch $P$ has adjacent exterior points in $E$. It cannot be interior to $T$, since $\overline T\subset K$. If $P\subset\overline T$, then it lies in $\Gamma_T$. Inclusion of an open surface patch in another embedded smooth surface makes the graphs agree locally. The target cannot occupy the outward $E$-side, so the material sides agree. The outward collar is in the unbounded common exterior of $D_0,T$, as checked above. Their actual original-plane outputs agree because $V=U_0$ near infinity.

C033 therefore propagates the patch to an entire shared boundary component. Both **entire** boundaries are connected by CB, so their boundaries coincide. A connected material is a component of the complement of its boundary (it is open and closed relative to that complement). The shared inward collar puts $T,D_0$ in the same such component; thus $T=D_0$. No ball topology, simple connectivity or genus restriction is used.

### 3.3 Cut patch and dense-cell single survivor

If $P\not\subset\overline T$, choose $z'\in P\setminus\overline T$ and a smaller ball $B'\subset B\cap G_T\cap G_1$. Taking it within the previous ball is the ordinary shrinking implicit in the packet. Its inward part is a nonempty open subset of $D_0\cap G_T$. The dense union of open cells meets it in a nonempty open set $W$ belonging to a single cell.

The coefficient of $U_0$ on that cell must be zero: otherwise the **entire-cell** domain rule would put that cell in $G_0$, contrary to $W\subset D_0$. Thus $V=d_\alpha U_1$ on $W$. This coefficient cannot vanish, since that would make $V$ zero on a true exterior open set. Both remaining fields are analytic on all of (B'). Their equality propagates through this actual ball, across the old $D_0$ wall, without extending $U_0$ through its material. In the outward half, it yields $U_0=d_\alpha U_1$, and both fields are legitimately analytic on connected $E$. Hence that equality holds throughout $E$.

At infinity, $(1-d_\alpha)p=O(r^{-1})$. Since the coefficient is a constant and $|p|=1$, $d_\alpha=1$. This is exactly where the common coefficient-one incidence fixes the scalar. There is no assumed bounded-cell row-sum. Thus the **whole** exterior scattered fields, and therefore their complete complex far fields, coincide. Finite cells do not select finitely many spherical modes.

### 3.4 Identical donors

If $D_0=D_1$, their common exterior is connected and $K=\overline{D_0}$. If $D_0\cap G_T$ were nonempty, it would contain a nonempty open set meeting a representation cell. Neither donor is available there, so both coefficients are zero, contradicting nontriviality of $V$. Hence $D_0\subset\overline T$. Together with $\overline T\subset\overline{D_0}$, closure and regular openness give $T=D_0$. The conclusion does not accidentally count an identical donor as a distinct equal-data pair.

## 4. Prior scope, actual contribution, and limitations

| Dimension | Independent finding |
|---|---|
| Correctness of the exact implication | Supported by the packet proof and the reconstructed complete C033 dependency; no first missing mathematical implication found. |
| Carrying dependency | C033's exposed common-patch consequence, with its full local proof reconstructed; ordinary analytic and topological steps have the actual domains checked above. |
| Targeted C084 relation | Both full C084 R3 files were read. C084 assumes an already equal-data pair and selects complete material configurations by filled components, retaining hidden pockets and actual background. The current implication instead assumes an independently lawful target and deduces equality of the two donors in its nonidentity case. C084's equal-data premise is not imported. |
| C084 acceptance scope | The files were read for exact hypothesis/conclusion comparison. This review does not issue a fresh acceptance of every C084 theorem or chase its noncarrying historical references. The present proof does not depend on those references. |
| Targeted novelty | The conditional implication and ordering of its premises/conclusion differ from the read C084 statement. The local tools are carried tools. No whole-corpus novelty, historical priority, or new proof method is established. |
| C066 comparison | Optional C066 texts were not semantically read. I do not independently endorse the C066 comparison row in `CLAIM_DIFFERENCE.md`. This is an explicitly limited prior-comparison scope, not a gap in the declared theorem. |
| Actual physical state | No nonidentity (T,V), distinct donor counterpair, numerical certificate or physical realization is supplied. The theorem is conditional. |
| Range and stability | No quantitative stability, protected parameter/geometric range, or general uniqueness subclass is established by this packet. |
| CB/SC terminal contribution | No terminal CB/SC construction or exclusion is obtained. The theorem gives a necessary consequence for the exact two-copy, constant-cell, envelope-contained mechanism. |
| Acceptance state | This is one independent initial review of fixed bytes. No peer report, service acceptance, formalization, root adjudication, archive or closure is claimed. |

The exact argument includes hidden fluid through the whole actual exterior of $T$, rather than assigning donor equality in hidden pockets. It treats $K$ as a compact filled set, not a new physical wall. The two-survivor alternative for more than two donors is outside its proof; variable coefficients and targets protruding outside $K$ are also outside scope. The full outgoing DtN relation retains the inhomogeneous original incident term. No scalar-mode surrogate, field in an opponent's solid, changed illumination or silently introduced geometry is used.

The trace notation clarification above and the unread optional C066 comparison are scope/documentation observations. They are not asserted counterexamples or mathematical gaps. No repair of the frozen packet is requested or made by this reviewer.

## 5. Reproducibility and handback

1. Verify the packet binding and the nine declared packet-file SHA256 values against `INPUT_HASH_OBSERVATION.json` and the second check in `INITIAL_REPORT_BINDING.json`.
2. Read the ranges recorded as FULL in `READ_SCOPE.json`. The complete carrying source is C033 lines 1--150; C084 is targeted comparison evidence only. The source paths mentioned by the binding were not separately opened or claimed to have been compared live with their packet copies.
3. Reproduce the signed weighted identities, center/weight comparisons, tangent-sheet jet contradiction and clopen propagation in section 2, then the actual-domain and geometric deductions in sections 1 and 3.
4. Keep the implication separate from realization of a nonidentity target, global uniqueness, novelty and subsequent acceptance gates.

No part of the exact declared theorem or of the complete supplied C033 proof was left unread or deliberately unaudited. There were no tool rejections or pending reviewer-owned requests in this review. Optional C066 and out-of-packet history remain outside the semantic read scope. The assigned initial report is now ready for the lead to consume; the lead retains integration, further review/verification, and context closure authority.
