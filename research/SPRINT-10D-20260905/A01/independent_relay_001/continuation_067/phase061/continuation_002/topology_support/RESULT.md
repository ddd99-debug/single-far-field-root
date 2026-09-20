# Bounded overlap topology: complete conditional proof and contact audit

Terminal verdict: **CHECKPOINT**. The bounded topology assignment is complete at author-proof level. No independent verifier was called, and the original inverse-obstacle problem remains unresolved.

RH_MODE=RETHLAS_ONLY. Same single support agent reused; no agents or model sessions spawned. Requested mathematical role: gpt-6-astra / ultra; effective backend identity UNVERIFIED. Writes are restricted to this `topology_support/` directory and append-only native memory.

## 1. Exact question and dependency boundary

Let D_1,D_2 be bounded open smooth physical obstacles in R3, with connected exteriors

\[
G_j=\mathbb R^3\setminus\overline{D_j}.
\]

Smooth boundary is used in the ordinary one-sided domain sense carried explicitly in phase033/P: each boundary point has an obstacle half-chart and an exterior half-chart. Neither D_j nor its boundary is assumed connected. Let O be a nonempty connected component of G_1 intersect G_2, and write Gamma_j=boundary(D_j).

There are two logically separate assertions to check.

**Topology assertion.** Suppose every connected component Sigma of either Gamma_j which meets boundary(O) is wholly contained in boundary(O). Suppose distinct selected surfaces are disjoint after coincident ones are counted once. Then O is unbounded. No PDE, field proportionality, or far-field hypothesis is needed for this assertion.

**Contact-to-topology assertion.** Suppose boundary(O) is a compact embedded C1 surface and the following local contact rule is available for this particular component O:

\[
\begin{array}{ll}
\text{At }q\in\Gamma_1\cap\Gamma_2\cap\partial O,\ n_1(q)=n_2(q)
&\Longrightarrow\text{ the walls and obstacle sides agree near }q;\\
\text{At such a }q,\ n_1(q)=-n_2(q)&\text{is impossible.}
\end{array}
\tag{L_O}
\]

Then the whole-component and disjoint-surface hypotheses of the topology assertion follow. Consequently no bounded O can have those properties.

Rule (L_O) is an **input hypothesis** to this topology report. The exact phase033 theorem is stated for the unbounded component E, so its use for a bounded O must not be inferred merely from the old theorem statement or verdict. The lead is responsible for checking the PDE argument for its intended proportionality hypothesis U_1=c U_2 on O. This report checks all geometry and topology after that rule, and identifies precisely where it is needed. It does not reprove the finite-order or secondary-sheet PDE lemmas.

It is enough that boundary(O) be an embedded C1 surface locally at the relevant contacts; no analyticity, curvature bound, ball condition, spectral simplicity, or convexity is assumed. Its one-sided local structure is obtained below from the fluid charts after transverse and opposite contacts are excluded.

## 2. A boundary bookkeeping fact

Every connected component of an open subset of R3 is open. Moreover,

\[
\partial O\subset\Gamma_1\cup\Gamma_2.
\tag{2.1}
\]

Indeed a point in G_1 intersect G_2 has a small connected ball in that open intersection. If the ball meets O, it belongs to O, so such a point cannot be in boundary(O). A point outside Gamma_1 union Gamma_2 and outside G_1 intersect G_2 is in the interior of an original obstacle and has a neighborhood disjoint from O. These alternatives prove (2.1).

Each Gamma_j has finitely many connected components. It is a compact smooth manifold, its connected components are relatively open by local connectedness, and compactness turns their cover into a finite subcover. Thus every family of selected surfaces considered here is finite. Empty obstacles or an empty selected family cause no difficulty: if boundary(O) is empty, O is both open and closed in R3 and hence equals R3.

## 3. Smooth separation and the occupied bounded side

### Lemma 3.1: the two sides of one connected surface

Let Sigma be a connected compact smooth embedded two-sided surface in R3. Its complement has exactly two connected components, a bounded side I_Sigma and an unbounded side E_Sigma, and

\[
\partial I_\Sigma=\partial E_\Sigma=\Sigma.
\tag{3.1}
\]

This is the smooth separation fact reconstructed in phase033/P Section 2. Here is the proof in the scope used here. A tubular neighborhood of Sigma has two connected collars. Every component of the complement reaches one collar: choose a path from its point to Sigma, make it transverse, and stop immediately before the first crossing. Transversality gives finitely many crossings because the inverse image is a compact zero-dimensional manifold. Thus there are at most two complement components. The collars cannot be connected without crossing Sigma. Otherwise a path joining them, closed by a short transverse normal segment, would give a closed curve with an odd number of transverse intersections with Sigma. Fill that curve by a smooth disk map in R3 and perturb the interior relative to its transverse boundary. The inverse image of Sigma is a compact one-dimensional manifold, whose boundary has even cardinality, contradicting the odd count. Thus there are exactly two components. Outside a large ball containing Sigma the complement is connected, so exactly one component is unbounded. Both local collars meet every point of Sigma, yielding (3.1). No assertion that I_Sigma is a ball is made; positive genus and knotted solids are permitted.

### Lemma 3.2: connected original exterior fixes the occupied side

If Sigma is a connected component of the boundary of an original obstacle D with connected G_D, then

\[
G_D\subset E_\Sigma,\qquad I_\Sigma\subset D,
\tag{3.2}
\]

and I_Sigma is a complete connected component of D.

The connected unbounded G_D avoids Sigma, so it lies in E_Sigma. Hence I_Sigma has no G_D point. It also contains no point of boundary(D): a one-sided boundary chart around any such point in the open I_Sigma would have an exterior half-neighborhood in G_D inside I_Sigma. Therefore I_Sigma is contained in D. It is connected and cannot join any other side of Sigma by a path in D, because every such path would cross Sigma, which is disjoint from D. Components of open subsets of R3 are path connected, so it is a full component.

For the later no-pocket conclusion, the weaker inclusion I_Sigma subset closure(D) already suffices. That weaker inclusion follows immediately from connected G_D without using the one-sided boundary step. Thus the essential occupied-side argument is robust, while the identification with an actual open obstacle component uses the conventional smooth-domain hypothesis explicitly.

For every selected surface Sigma coming from D_j,

\[
O\subset G_j\subset E_\Sigma.
\tag{3.3}
\]

This proves the required global unbounded-side placement. It is stronger than merely assuming which local side of a patch O occupies.

## 4. Nested solids cannot both be selected

### Lemma 4.1: disjoint surfaces give nested or separated bounded sides

For two distinct disjoint connected compact smooth surfaces Sigma and Tau, their bounded sides satisfy exactly one of

\[
\overline{I_\Sigma}\subset I_\Tau,\qquad
\overline{I_\Tau}\subset I_\Sigma,\qquad
\overline{I_\Sigma}\cap\overline{I_\Tau}=\varnothing.
\tag{4.1}
\]

To verify the usual nesting assertion without assuming genus zero, connected Tau lies wholly in one component of R3 minus Sigma. If Tau is in I_Sigma, then the connected unbounded E_Sigma avoids Tau and lies in E_Tau. No point of Sigma can be in the open I_Tau, since every neighborhood of such a point meets E_Sigma. Thus I_Tau is contained in I_Sigma, and adding its boundary Tau still leaves its closure inside I_Sigma.

If instead Tau lies in E_Sigma, apply the same argument to Sigma. If Sigma lies in I_Tau, obtain the first nesting alternative. If Sigma lies in E_Tau, then I_Sigma avoids Tau and is connected. It lies either in I_Tau or E_Tau. The first possibility would force its boundary Sigma into closure(I_Tau), contradicting Sigma subset E_Tau. Therefore I_Sigma lies in E_Tau. The interiors, the opposing boundary/interior pairs, and the two boundaries are all disjoint, yielding disjoint closures. This proves (4.1).

### Lemma 4.2: selected nesting is impossible

If both surfaces lie in boundary(O), neither nesting alternative in (4.1) is possible. For example, if closure(I_Tau) is contained in I_Sigma, then Tau lies in the open set I_Sigma. But (3.3) puts O outside closure(I_Sigma), so no point of I_Sigma can even lie in closure(O). This contradicts Tau subset boundary(O).

Consequently, once distinct selected surfaces are disjoint, their enclosed solid closures are automatically pairwise disjoint. There is no need to discard an inner selected surface as a redundant wall: an inner selected surface could not have been a wall of O in the first place. This supplies the precise nested-solids check requested in the root note.

## 5. Complete topology proof

Assume the whole-component and disjoint-surface hypotheses. By (2.1), the finite distinct selected surfaces Sigma_1,...,Sigma_N exhaust the boundary:

\[
\partial O=\bigcup_{a=1}^N\Sigma_a.
\tag{5.1}
\]

Set I_a=I_(Sigma_a). Lemma 4.2 gives pairwise disjoint compact closures. Their mutual distances are positive. Define

\[
H=\bigcup_{a=1}^N I_a,
\qquad X=\mathbb R^3\setminus\overline H.
\tag{5.2}
\]

The open set X is connected and unbounded. To prove connectedness, join any point of X to a far point by a piecewise smooth path transverse to all Sigma_a. There are finitely many crossing intervals. Whenever it enters one I_a, replace the passage between small exterior points just before entry and after exit by a path in the connected exterior collar of Sigma_a. Such collars can be chosen pairwise disjoint because the finitely many compact solid closures are separated. The replacement paths therefore avoid every other solid as well. All boundary crossings are removed, giving a path in X to the common far exterior. This works equally for positive-genus or linked separated solids.

By (3.3), O is a nonempty open subset of X. Equation (5.1) gives

\[
\partial O\cap X=\varnothing.
\tag{5.3}
\]

It follows that O is relatively closed in X as well: its relative boundary is contained in partial(O) intersect X. Hence O is a nonempty relatively open-and-closed subset of connected X, so

\[
O=X.
\tag{5.4}
\]

Since X contains the exterior of a sufficiently large ball, O is unbounded. This establishes the requested topology assertion. Notice that X was not prematurely assumed to be the original common exterior. Other original components were not silently removed. Its connectedness and the complete boundary identity force (5.4), which is the necessary conclusion.

### Independent orientation check

There is also a short independent contradiction if O is assumed bounded. With the stated complete disjoint wall description, each local exterior half-chart of a selected solid meets O and contains no other boundary; it therefore belongs to O. Thus the outward normal n_O of O equals minus the outward normal n_a of I_a on Sigma_a. The divergence theorem, applied first to bounded O and then to each I_a, gives

\[
3|O|=\int_{\partial O}x\cdot n_O\,dS
=-\sum_a\int_{\Sigma_a}x\cdot n_a\,dS
=-3\sum_a|I_a|<0.
\tag{5.5}
\]

A nonempty bounded open O has positive volume, so this is impossible. This check confirms the orientation issue directly; it does not replace the requested nested-solid and connected-exterior proof.

## 6. Does C1 boundary plus parallel-contact rigidity give whole components?

Yes, provided the parallel-contact rule is genuinely available for **the chosen O**, as in (L_O).

### 6.1 A visible transverse contact would violate C1

Suppose q belongs to both original walls and boundary(O), with nonparallel normals. Use local smooth defining functions a,b for the two exterior sides and a third coordinate along the wall intersection. The inverse function theorem makes (a,b,t) a local coordinate system, and a small coordinate box has common fluid quadrant

\[
a>0,\quad b>0.
\tag{6.1}
\]

This quadrant is connected. It meets O because q lies in boundary(O); therefore the entire quadrant belongs to O. Both open faces a=0,b>0 and b=0,a>0 are consequently in boundary(O). On those faces the boundary tangent planes are exactly the respective original wall tangent planes. Approaching q along the two faces gives the two distinct limiting tangent planes T_q Gamma_1 and T_q Gamma_2. A C1 embedded boundary has a unique continuously varying tangent plane, a contradiction.

This argument is local and does not require O to be unbounded. It also shows why merely declaring a transverse contact “hidden” is unavailable once q is known to lie in boundary(O): its local common-fluid quadrant is connected and actually belongs to O.

### 6.2 The exposed subset of every original surface is clopen

Fix a connected component Sigma of Gamma_j and put A=Sigma intersect boundary(O). This is relatively closed. For q in A there are two cases.

If q is not on the other original wall, then q is in the other fluid exterior: it cannot be in the other obstacle interior while being approached by O. Choose a small ball avoiding that other closed obstacle. The common fluid is just the exterior half-chart of D_j. This half-chart is connected and meets O, hence belongs to O. Its whole wall patch lies in boundary(O), proving openness of A near q.

If q is on both walls, Section 6.1 excludes nonparallel normals. Rule (L_O) excludes opposite normals and gives locally identical walls and obstacle sides for equal normals. Their common exterior half-chart is connected and meets O, so again it belongs to O and its whole wall patch lies in boundary(O). This proves relative openness in the second case.

Thus A is clopen in connected Sigma. If it is nonempty, A=Sigma. This proves exactly the whole-component property; it is not merely propagation of the set where the two walls happen to coincide.

### 6.3 Distinct selected surfaces are disjoint

Surfaces from the same original boundary are distinct connected components and cannot meet. Suppose selected Sigma from Gamma_1 and Tau from Gamma_2 meet. They are both wholly in boundary(O) by Section 6.2. At each intersection point, Section 6.1 and (L_O) force local coincidence and same sides. Their intersection is therefore relatively open in each surface; it is also relatively closed. Connectedness implies Sigma=Tau. Counting coincident surfaces once leaves a pairwise disjoint family, as required by Section 5.

Combining Sections 5 and 6 proves:

> For original smooth obstacles with connected individual exteriors, no bounded common-fluid component can have compact C1 boundary and satisfy (L_O).

No proportionality of fields in an unbounded component has been continued into a bounded component anywhere in this reasoning.

## 7. Hostile tests and necessary hypotheses

### 7.1 Compact smooth pocket boundary alone is insufficient

The exact smooth rounded-shell geometry from the earlier bounded support assignment is a countertest. For a unit nu, L>0, rho=|x|/L, t=x·nu/|x|, set

\[
\eta(s)=e^{-1/s}\ (s>0),\quad\eta(s)=0\ (s\le0),\quad
\chi(s)=\frac{\eta(s)}{\eta(s)+\eta(1-s)},\quad
h(t)=\tfrac12\chi(4t-2),
\]

\[
D=\{x\ne0:(\rho-1)(\rho-2)+h(t)<0\},
\quad D_2=rD,
\tag{7.1}
\]

where r reflects t to -t. The boundary is smooth: its only possible zero radial derivative is at rho=3/2,h=1/4,t=5/8, where the tangential derivative is nonzero. Each exterior is connected because the inner region joins infinity through its rounded cap aperture. Since h(t) and h(-t) have disjoint supports,

\[
D\cup rD=\{L<|x|<2L\},\qquad
G_D\cap G_{rD}=B_L\ \dot\cup\ \{|x|>2L\}.
\tag{7.2}
\]

Thus O=B_L has compact C-infinity boundary. Yet its original wall component is not wholly in boundary(O): follow the inner radial root

\[
\rho_-(t)=\tfrac32-\sqrt{\tfrac14-h(t)}
\]

up to t=5/8, where it joins the outer root rho_+(t), and follow the outer root back toward the equator. This continuous path lies on a single original boundary component, begins on |x|=L, and reaches |x|=2L outside boundary(O).

At an inner-sphere point with t=1/2, the two boundaries have equal normals and infinite-order tangency, but they cease to coincide for t>1/2. This is precisely a violation of (L_O). Therefore the example refutes the implication “compact C1 boundary alone implies whole original components,” while fully respecting the original geometric obstacle class. It is not a counterexample to the contact rule under actual proportional physical fields. No such fields are assigned to (7.1) in this topology countertest.

### 7.2 Connected individual exteriors are essential

Let both obstacles be the closed-aperture shell 1<|x|<2. Then O=B_1 is a bounded common-fluid component whose entire boundary is a complete original boundary component, and O is locally on that wall's obstacle-exterior side. However the original exterior is disconnected. The inner sphere's bounded side is fluid rather than an occupied obstacle solid, so (3.2) fails and the normal in (5.5) has the opposite sign. This example identifies exactly why the original connected-exterior condition is required. It is outside the admissible class and is only a hypothesis countertest.

### 7.3 A statement only about the unbounded E is not enough

The phase033/P parallel-contact theorem is formulated for contacts on boundary(E), with E the unbounded common-fluid component. That statement alone says nothing about a point on the boundary of a different bounded component. The local half-chart and quadrant steps above remain valid for any O, but the PDE no-secondary-sheet conclusion must be carried in the correct O-scope. The root packet explicitly proposes that extension; this support treats it as the one remaining imported premise, not as an already proved consequence of topology.

## 8. Sources, actual exposure, and reproducibility

Read inside this workspace:

- the original problem input earlier in this same support context;
- `phase_061/ROOT_CHECK_INPUT.md`, an explicitly author/unverified research packet;
- `phase_033/P.md`, especially its parallel-contact and clopen sections and Section 2's full elementary separation proof;
- the support's own earlier rounded-shell derivation.

No historical verifier verdict is a premise. The separation proof is reconstructed above and is not assumed merely from phase033's status. An actual native `search_arxiv_theorems` query for smooth separating surfaces and connected complements returned a related separation theorem in arXiv:1809.08334, Appendix A.1, along with off-target items. None was imported; the local carrying proof already supplies the exact smooth compact two-sided statement needed here. No numerical campaign, PDE computation, or verifier call was made.

A tooling correction was communicated to the parent: the earlier default `rg --files` search respected ignore rules and hid the result tree. `rg --files --hidden --no-ignore` found the allowed phase033 and root-input files. The earlier phase049 negative filename search was therefore not reliable evidence of absence; phase049 was still not read by this support.

Reproduction consists of checking the finite topological chain in Sections 2-6, then the explicit hostile geometries in Section 7. Source-input hashes, the state delta, dependency graph, and checksums accompany this report. No new executable claim requires source code or numerical logs.

## 9. First unproved implication and scope

The complete topology chain contains no remaining open arrow under its stated hypotheses. For the parent's proposed physical strengthening, the first imported/unproved arrow in this support is exactly

> Actual proportionality U_1=c U_2 on a chosen bounded common-fluid component O → the same-oriented coincidence and opposite-oriented exclusion rule (L_O) at every boundary contact of O.

If that O-scoped rule is established, compact C1 pockets are excluded by the proof here, including nonspherical pockets and arbitrary spectral multiplicity. If it is not established, Section 7.1 shows that geometry alone cannot replace it. Pockets with visible transverse contacts, and equality only on the unbounded common exterior, remain outside this conditional conclusion.
