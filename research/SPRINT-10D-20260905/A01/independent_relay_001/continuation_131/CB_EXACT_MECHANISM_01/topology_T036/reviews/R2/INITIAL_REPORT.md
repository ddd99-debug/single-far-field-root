# T036 / review_packet002 — R2 independent initial report

## Finding and review boundary

**Correctness finding:** The supplied proof establishes the complete implication declared in the frozen `STATEMENT.md`, under the ordinary genuine sound-soft Dirichlet-trace meaning of its boundary condition. I found no unsupported carrying implication after reconstructing the main argument and the entire supplied C033 dependency, including its finite-order argument, both parallel-contact orientations, propagation, and transverse-contact conclusions.

**First missing implication in the declared theorem: NONE.**

This is an independent nonauthor mathematical assessment of the bound bytes, not a service verdict, root acceptance, claim-ledger promotion, or closure of this stage. The exact implication does not prove a construction impossible, construct a new state, establish a protected range, or solve general CB/SC uniqueness. C084 was read as targeted prior evidence; its equal-data hypothesis was never supplied to the current donors.

The requested role settings were `gpt-6-astra`, reasoning effort `ultra`, and `fork_context=false`. This report does not independently attest the executing model/backend configuration; backend is UNKNOWN. No model test or configuration inspection was performed. No agents, verifier, memory/search service, numerical scan, Lean process, Git operation, or Goal operation was launched. The current review assignment supersedes the historical lead-stage instructions in the supplied prompt.

All paths below are relative to `results/c018_topology/T036/review_packet002` unless expressly identified as review outputs. Line numbers refer to the full local reads recorded in `READ_EVENTS.jsonl` and `READ_SCOPE.md`.

## Exact object audited

The complete frozen statement is reproduced below. Its exclusions and explanatory last two paragraphs are part of the assessed scope.

> # Scoped statement — two-copy transplantation inside the filled donor envelope
> Fix k>0, d in S2 and exactly p(x)=exp(ik d.x). A CB material is a nonempty bounded open one-sided C-infinity set whose material, entire boundary, and own exterior are connected. Handles, nonconvexity, arbitrary permitted contacts and hidden common-fluid components are allowed.
> Let D be CB. Let rho(x)=Qx+b be a Euclidean isometry, Q orthogonal, with Qd=d and exp(ik d.b)=1, so p(rho^-1 x)=p(x). Put D0=D, D1=rho(D), G_j=R3 minus closure(D_j). Let U_j=p+s_j be the ACTUAL sound-soft responses on G_j, zero on EVERY wall, with only s_j outgoing. Use FF4: s_j(r theta)=exp(ikr)F_j(theta)/(4pi r)+O(r^-2).
> Let E be the unbounded connected component of G0 intersect G1 and K=R3 minus E (the compact filled donor union, not a physical obstacle).
> Suppose T is a CB material with closure(T) subset K. Suppose V in H1_loc(G_T) is a weak solution of (Delta+k²)V=0 on the WHOLE G_T, has zero trace on the ENTIRE Gamma_T, and equals U0 outside some ball.
> Assume a finite set of open cells O_alpha subset G_T has dense union in G_T. On each O_alpha,
> V=c_alpha U0+d_alpha U1,
> with constant complex coefficients. A nonzero coefficient is permitted only when that ENTIRE cell lies in the corresponding actual G_j. All artificial seams and edges are included in the weak equation; no missing surface, line or volume source is allowed. No bounded-cell coefficient row-sum is prescribed.
> Then either T=D, or D differs from rho(D) and F0=F1 as COMPLETE complex functions on S2.
> An independently realized nontrivial target T and field V satisfying these hypotheses would therefore prove that the two distinct donors have equal complete original-p data. Donor matching is a CONCLUSION, not an assumed prior fact. The implication does not prohibit this construction from supplying a first counterpair.
> This is a mechanism restriction, not general CB/SC uniqueness. It excludes neither targets protruding outside K nor different multiple-copy/variable-coefficient constructions. It provides no new physical state, protected range or quantitative stability. Finite cells do not truncate angular modes. No unknown physical field is evaluated in solid.

## Byte identity and independence

The supplied expected SHA256 of `FROZEN_BINDING.json` is

`b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4`.

My local recomputation matches. The statement, proof, dependency declaration, claim-difference text, complete C033 text, and both complete C084 texts were read in full. Their actual content hashes agree with the manifest. This establishes identity of the reviewed evidence, not its truth. C066 statement and proof were not read for mathematical content and are not used to endorse any conclusion here. Their manifest entries alone were exposed.

No peer review, service verdict, root steering file, lead commentary, live author output, earlier draft, or broader-history summary was inspected. The supplied packet necessarily contains author-written theorem/proof text and historical provenance/status prose. Those were treated as assertions to check. In particular the manifest's status fields and the prior source's author labels were not mathematical premises. See `EXPOSURE.md` for the precise boundary and the repaired read-log omission.

The calculations below unpack the steps asserted in this packet. They do not amend its frozen proof. No additional carrying lemma or proof repair is proposed or silently accepted. No separate new author proof is submitted by this reviewer.

## Main proof reconstruction

### 1. True domains, source, incidence, and physical identification

`PROOF.md` 5–7 and 13 have the required physical meanings.

For the rigid pullback,

\[
d\cdot\rho^{-1}x=d\cdot Q^T(x-b)=(Qd)\cdot(x-b)=d\cdot x-d\cdot b.
\]

Thus the stated phase condition makes the pulled-back incident wave exactly `p`, with coefficient one. Orthogonality preserves the Laplacian and distance asymptotics, whether `det Q` is +1 or -1. The true domain is exactly `rho(G0)=G1`. A wall point and its material-to-fluid normal transform as `y -> rho(y)` and `n0 -> Q n0`, so zero trace is retained on every actual image wall, and the normal derivative is the transformed actual derivative, not a free control.

The outgoing part remains outgoing. As a check of the phase and full angular dependence, the asymptotics already asserted in the proof give

\[
F_1(\theta)=e^{-ik\theta\cdot b}F_0(Q^T\theta)
\]

under the stated incident phase condition. This formula does **not** itself imply `F1=F0`; that equality is obtained only in the cut branch. No rotational symmetry of the actual response or material is silently assumed.

The source bookkeeping agrees with the signed zero-extension calculation explicitly supplied at C084 proof 93–121. If `Wj` denotes zero extension of an actual zero-wall field, then

\[
(\Delta+k^2)W_j=q_j\,dS_{\Gamma_j},\qquad q_j=\partial_{n_j}U_j.
\]

The plus sign follows because the exterior's inner-wall outward normal is `-n_j`; the value term vanishes and Green's identity leaves `+q_j`. Under the isometry `q1(rho(y))=q0(y)` and the complete surface source is pushed forward. Zero extension is not homogeneous continuation through solid. No such continuation is used by T036. This is a source/transform consistency check of the supplied physical hypotheses, not a further premise imported from C084's recombination theorem.

The global weak equation for `V` is consequential: local constant-coefficient regularity makes it smooth and analytic at artificial interfaces and their edges as well as inside the cells. The proof cannot be read as merely gluing equal values on seams. The hypotheses themselves rule out any distributional sheet, line, or volume source there. A closed nowhere-dense complement of the cells, even if it has positive measure, provides no exception to the equation on the whole true exterior.

At infinity `V-p=s0`, so it has the same coefficient-one incident field and outgoing remainder. Together with the genuine whole-wall Dirichlet condition this identifies it as the actual response of T. For an outgoing homogeneous zero-wall difference, the imaginary Green flux is

\[
\lim_{R\to\infty}\operatorname{Im}\int_{S_R}\overline h\,\partial_r h\,dS
=\frac{k}{16\pi^2}\int_{S^2}|F_h|^2\,d\theta.
\]

The boundary and volume terms make this zero. Each outgoing spherical-harmonic coefficient then vanishes, and continuation in the connected own exterior gives uniqueness. Interior Dirichlet eigenvalues impose no restriction on this exterior uniqueness argument. This also checks the FF4 constant used in the current proof.

The harmonic lift `exp(kt)u(x)` verifies local analyticity: its four-dimensional Laplacian is `exp(kt)(Delta_x+k^2)u=0`. Applied componentwise to weak complex fields, harmonic regularity and overlapping interior balls give continuation in the stated connected domains. A total field cannot vanish on an open set in its connected own exterior, since that would contradict `p+O(1/r)` with `|p|=1` at infinity.

### 2. The filled envelope and hidden fluid

`PROOF.md` 9–11 is valid without boundary regularity of K. Both closed donors lie in one ball, whose exterior belongs to the unique unbounded common-fluid component E. Hence E is open and connected, and its complement K is compact. The inclusion `closure(T) subset K` gives `E subset G_T`, as well as `E subset G0 intersect G1` by definition. The analytic field `V-U0` is zero near infinity in E and is therefore zero throughout E.

Nothing in this reasoning gives `U0=U1` on E before the cut argument, or equality of any of these fields on a bounded common-fluid component. Hidden components can have arbitrary permitted topology and spectra. They are inside K, but K is not treated as a physical obstacle. The proof neither fills them physically without a field nor integrates over a potentially irregular boundary of K.

### 3. An actually accessible donor patch for distinct rigid images

`PROOF.md` 13–17 supplies an actual exposed patch rather than assuming one.

The isometry gives equal finite volumes. If `D0 subset closure(D1)`, openness and regular openness give `D0 subset D1`. Strict inclusion would leave a positive-volume open difference: a difference point either is already outside `closure(D0)`, or lies on its smooth wall, whose exterior half-chart intersects the open D1. Equal volumes therefore exclude strict inclusion. Consequently distinct donors have a point `x in D0 minus closure(D1)`.

Connected open G1 is path connected. A path in G1 from x to the far region has a last time in `closure(D0)`: the preimage of this closed set is compact, nonempty, and separated from the terminal time. The last point z is on `Gamma_D0`, still in G1. Every later path point lies in `G0 intersect G1` and joins infinity there, hence lies in E. Infinitely many earlier crossings, tangencies, and complicated handles do not change this last-exit fact.

A sufficiently small smooth half-chart neighborhood at z is contained in G1. Its connected D0-exterior half meets that escaping tail, so the entire half lies in E. Its wall and D0-interior half do not belong to E. This establishes the claimed local equality `K intersect B=closure(D0) intersect B`. One may choose a smaller smooth-chart ball as in the proof. The patch P is an open patch of a real donor wall with a collar accessible to infinity in the actual common exterior.

### 4. Retaining the patch: the precise C033 application

By envelope containment no point of P is an interior point of T: every small neighborhood has an outward piece in E. If `P subset closure(T)`, then `P subset Gamma_T`. Inclusion of an open piece of one smooth embedded surface in another surface of the same dimension gives coincident local graphs after shrinking. T must occupy the inward side, since the outward half lies in E and hence outside `closure(T)`.

The pair to which C033 is applied is **D0 and T**, with fields **U0 and V**. They have equal full far fields because they agree outside a ball. Both are bounded, smooth, one-sided, have connected own exteriors, and have the same original `p`. Their common outward collar is in E, which connects it to infinity inside `G0 intersect G_T`. Thus it lies in the unbounded common exterior required for this particular pair. No equivalence of that pair's entire common exterior with the donor E is needed.

The fully reconstructed C033 consequence then makes the shared component an entire component of each boundary. Each entire boundary is connected by the CB assumptions, so the boundaries are equal. Each connected material is a component of the complement of that common boundary: it is open there and has no relative boundary there. The common inward collar selects the same component. Therefore `T=D0`.

This checks the exact component-to-material implication even for handles and nonconvex boundaries; it does not use a sphere or ball topology theorem.

### 5. Cutting the patch: true-domain access forces donor matching

If P is not contained in `closure(T)`, a point `z' in P minus closure(T)` has a small ball `B' subset B intersect G_T intersect G1`. The set `B' intersect D0` is nonempty and open. The dense union of open representation cells meets it in a nonempty open subset W of one cell.

On that cell the U0 coefficient must be zero: a cell containing W cannot be wholly in G0. This is precisely the entire-cell availability rule, not evaluation or continuation of U0 in its solid. Hence `V=d_alpha U1` on W. The coefficient cannot be zero, since V cannot vanish on a true-exterior open set.

Both sides of this last equality are analytic on the whole B', because B' is contained in `G_T intersect G1`. Continuation across B' is therefore legal, including its part inside D0. On the outer half of B', which lies in E, section 2 also gives `V=U0`. Thus `U0=d_alpha U1` on an open subset of E, and then throughout connected E. Only U1 and V were continued across the donor D0 wall; both were physically defined there.

At infinity the exact equality yields

\[
0=(1-d_\alpha)p+s_0-d_\alpha s_1=(1-d_\alpha)p+O(1/r).
\]

Since the scalar is constant and `|p|=1`, letting r tend to infinity forces `d_alpha=1`. The two scattered fields are identical outside a ball; hence all their complex far-field coefficients, equivalently their entire far-field functions, agree. This step uses no bounded-cell row-sum rule, finite angular cutoff, spectral simplicity, or small residual. The donors in this branch were already assumed distinct. This is the second disjunct of the statement.

### 6. Coincident donors and exhaustion of cases

If `D0=D1`, their own connected exterior is E and `K=closure(D0)`. A nonempty `G_T intersect D0` would contain an open piece of a representation cell. Neither donor is available on that cell, forcing both coefficients to zero and contradicting nonvanishing of V. Thus `D0 subset closure(T)`. Since D0 is open and T is regular open, this implies `D0 subset T`; the reverse inclusion follows from `closure(T) subset closure(D0)` and regular openness of D0. Consequently `T=D0`.

These are exhaustive cases. In particular the proof does not suppress the symmetric-donor case, does not require a nontrivial rho to move the material, and does not overlook an identity isometry.

## Full C033 reconstruction

The complete 150-line `dependencies/C033_COMPLETE.md` was read. None of its old correctness or provenance labels was used as evidence of the result. Although T036 only carries its exposed common-patch consequence, I checked the additional transverse-set and angle conclusions in the provided text as well.

### A. Smoothness, real-component nontriviality, and the leading jet

C033 19–27 supplies the scopes of the ordinary PDE facts. Smooth zero-Dirichlet regularity is local on each one-sided smooth wall: flattening, tangential elliptic estimates, recovery of normal derivatives from the equation, iteration, and Sobolev embedding give smoothness up to the wall. No analytic boundary is asserted. Its interior harmonic-lift continuation agrees with the calculation above.

Equal complete far fields eliminate every outgoing spherical-harmonic coefficient outside a large sphere, then give equality only on the unbounded common exterior by continuation. Its FF1 normalization changes no zero/equality inference when converted to FF4. For the actual coefficient-one plane, `Re U_j` cannot vanish on an open set: continuation would make it zero throughout the connected own exterior, whereas along `x=(2 pi N/k)d`, `Re U_j=1+O(1/N)`. The real component used in the boundary argument is therefore legitimately nontrivial in every true-side chart.

A smooth wall extension is used solely to form Taylor jets. It is not assigned a Helmholtz equation on the material side. The leading-jet equation comes from true-side PDE derivatives and their smooth limits at the wall, which is a different and valid operation.

### B. The signed weighted identities

C033 35–70 uses a harmonic real v, zero on the graph. With `X=x-y` and `w=s^2-|X|^2`, let

\[
H=\int v^2w,\qquad I=\int |\nabla v|^2w^2,\qquad
J=\int (X\cdot\nabla v)^2w,
\]

over the stated truncated true-side domain. Positivity of H follows from nontriviality on every interior open set.

I independently expanded the integrations by parts:

1. Integrating `div(v grad(v) w^2)` gives `I=4 integral v(X dot grad v)w`.
2. Integrating `div(X v^2w)` and using `H'=2s integral v^2` gives `sH'=(n+2)H+I/2`.
3. For `R=|grad v|^2 X-2(X dot grad v)grad v`, `div R=(n-2)|grad v|^2`. On the graph `R dot nu=-(X dot nu)|grad v|^2`. Integrating `div(Rw^2)` therefore gives

\[
-B=(n-2)I-4\int |X|^2|\nabla v|^2w+8J
=(n+2)I-sI'+8J,
\]

so `sI'=(n+2)I+8J+B`, with the **plus** boundary term B claimed by the source.

The graph value or the spherical weight kills the other boundary fluxes. At nonregular radii the integrated identities follow by absolute continuity from almost-everywhere transverse radii, as stated in C033. No unsigned boundary term is dropped.

It follows that

\[
N'=\frac{B}{sH}+\frac{8J}{sH}-\frac{N^2}{2s}\ge0
\]

when `X dot nu>=0`, because `I^2<=16HJ`. Thus `log H` is convex in `log s`; the direction of the three-radius inequality in C033 69–70 is correct.

### C. Shifted centers, comparison, and finite order

In C033 72–106 the choice `y=Ar^2 e_n`, `A>M+1`, makes the outward graph normal satisfy

\[
(x-y)\cdot\nu=\frac{x'\cdot Df-f+Ar^2}{\sqrt{1+|Df|^2}}\ge0
\]

for graph points in `B_r(0)`, since `|x' dot Df-f|<=M|x'|^2/2`. The whole ball `B_(r-a)(y)` is in `B_r(0)`, so the frequency comparison uses one fixed center on a genuinely signed interval. This avoids asserting monotonicity for a boundary-centered non-star-shaped graph.

The positive-part weight comparisons hold pointwise, not only by set inclusion: for centers at distance a and `|x-y|<s`,

`|x|^2-|x-y|^2 <= 2as+a^2`.

Consequently the three radii give `H(s1)<=G(r/4)`, `H(s2)>=G(r/2)`, and `H(s3)<=G(r)`. Substitution into log convexity has the correct inequality direction on both sides and yields

\[
\log\frac{G(r/2)}{G(r/4)}\le L(Ar)\log\frac{G(r)}{G(r/2)}.
\]

For small r all radii are positive and ordered. The explicit L is smooth at zero with `L(0)=1` and is bounded by `1+CAr`. If `r_j=2^{-j}r0`, the dyadic log ratio satisfies `F_(j+1)<=L(Ar_j) F_j`, and the product is bounded because `sum r_j=2r0`. Thus `G(r_j)>=G(r0)exp(-j C_*)`; monotonicity gives a fixed finite power lower bound at all sufficiently small radii.

Infinite-order smooth boundary vanishing would instead give `G(r)<=C_N r^(2N+n+2)` for every N. Taking N large contradicts that fixed power lower bound. This proves the harmonic finite-order assertion. The four-dimensional lift `exp(kt)u` on the product graph has zero trace, the same smooth graph Hessian control (with the extra tangential coordinate), and is nontrivial on interior open sets. Infinite order of u would imply infinite order of the lift. The Helmholtz finite-order conclusion therefore follows, without a uniform order bound or analytic wall assumption.

### D. Tangent secondary sheets, without a cone hypothesis

For C033 111–119, on the open set `A={g>f}` where the second sheet is zero, the fundamental theorem of calculus gives

\[
0=u(s,g(s))-u(s,f(s))=(g(s)-f(s))F(s).
\]

The supplied extension makes F smooth on a full disk even where the gap is not positive. It follows that F and all its derivatives vanish on the open set A; if A accumulates at the origin, continuity makes every jet of F vanish there. A cone in A, a gap lower bound, or a nonzero first normal derivative is unnecessary.

Finite boundary order supplies a nonzero leading homogeneous polynomial `P_m`. Zero trace on `z=f(s)=O(|s|^2)` gives `P_m(s,0)=0`. True-side differentiation of Helmholtz gives `Delta P_m=0`. The first possible homogeneous term in F is `partial_z P_m(s,0)`, of degree `m-1`; substitution of either graph's quadratic-height terms contributes only higher degree. Flatness of F therefore gives zero normal polynomial as well. Writing `P=sum z^a p_a(s)`, the recursion

\[
(a+2)(a+1)p_{a+2}=-\Delta_s p_a,
\]

with `p0=p1=0`, forces every coefficient to vanish, a contradiction. The only gap division is by the strictly positive `g-f` at points in A. This rules out the tangent secondary sheet in exactly the claimed thin-accumulation scope.

### E. Both parallel orientations and common-patch propagation

At same-normal contact, both materials occupy `z<f_j(s)`. After shrinking, the local common exterior above `max(f1,f2)` is connected by vertical paths to one top height and horizontal paths there. It meets E because the contact is in `boundary(E)`, hence lies in E. On any open sign set `f2>f1`, the second zero wall is reached from E inside G1, so U1 vanishes on it. The tangent-sheet lemma excludes accumulation of that sign set; exchanging the fields excludes the other sign. The two graphs must agree on a neighborhood. This is local coincidence with the correct material sides and accessible collar.

At opposite-normal contact, the common exterior is instead the possibly disconnected strip `f(s)<z<g(s)`. C033 correctly takes only the projection of its portion belonging to E. Projection of an open set is open, and contact with `boundary(E)` gives accumulation at the origin. Once one point in a vertical fiber is in E, the whole open fiber is connected in the common fluid and belongs to E. Its upper endpoint therefore supplies the second zero sheet for U1 on that projected open set. The same tangent-sheet lemma gives a contradiction. The proof never assigns every locally possible strip to E.

For the common-patch set C, relative openness follows by definition. If points of C converge on either compact wall, closedness of the other wall and `boundary(E)` preserves exposed contact, while continuity preserves equal normals. The already-proved same-normal case yields a common same-side neighborhood and accessible collar at the limit. Thus C is also relatively closed in each boundary. It is a union of entire connected boundary components; compact smooth boundaries have finitely many such components. This is the complete chain actually used in T036's retained arm. A same-wall patch with opposite material sides would leave no local common exterior and cannot masquerade as the required exposed patch.

### F. Remaining supplied C033 assertions

For completeness I also checked C033 135–149. Independent defining functions at a transverse contact produce coordinates `(a,b,t)` with common fluid `a>0,b>0`. A small positive-quadrant box is connected and meets E, so its entire intersection axis is exposed. This makes the transverse set locally a smooth embedded one-manifold without boundary. Its limits remain exposed; opposite parallel normals are impossible by the preceding argument, and equal parallel normals give a locally coincident wall with no transverse points. It is therefore closed and bounded, hence compact. A compact one-manifold without boundary has finitely many circle components.

At a transverse point, equality of the actual fields on E and smooth limits give equality of all boundary jets. Their common finite nonzero leading harmonic polynomial vanishes on the two tangent planes. Expanding along their intersection axis and choosing the highest nonzero axial power leaves a nonzero homogeneous two-dimensional harmonic polynomial vanishing on both lines. Its degree is positive and its angular form is `A cos(n phi)+B sin(n phi)`. The two zero lines consequently have rational angle in units of pi. The actual normal angle is that angle or its supplement, also rational in units of pi. On each connected transverse component the normal angle is continuous with values in a countable subset of the real line, hence constant. This does not assume analytic curves, a fixed vanishing order, or simple normal derivatives.

## Targeted C084 comparison, after reading both full originals in the packet

I read all of `priors/C084_R3_STATEMENT.md` (1–35) and `priors/C084_R3_PROOF.md` (1–135), not just their titles or the current claim-difference table.

The original starts with an arbitrary hypothetical pair of actual same-original-p, equal-full-data obstacles, potentially with multiple material components. Its construction is component selection within their compact filled union. The proof's finite-component and enclosure arguments retain complete original material closures; its open cover uses common equality on E and one actual selected field inside each enclosure. Its first-exit arguments prove the new exterior is connected, including retained hidden pockets. Its whole-wall collar and source calculations retain both the original material sources and the same-oriented Cauchy data. Its one-active-component reduction retains all unchanged physical background. Its compact source moments do not erase the nonzero actual localized source difference. Its explicit limitation is that the operation does not create or split a new zero wall inside an old hidden pocket and does not create the first matching pair.

The full proof supports those features needed for the present comparison: equal data is a premise at C084 statement 5 and proof 47; selection is by complete filled components at proof 49–61; hidden pockets are retained whole at 85–89; source preservation is explicit at 91–125. I did not treat its quoted historical B4/C033 labels as premises. I did not separately read the broader original-input files it mentions, and I make no provenance claim for those unread files or a general certification of the entire historical corpus.

T036 has a different conditional direction. Its two rigid-image donors are actual responses for the same original plane, but are not assumed to match. A separately realized target is required to equal U0 near infinity and satisfy a global lawful constant-cell representation inside their envelope. The exposed retained-or-cut dichotomy then forces either the original target or matching of the two distinct donors. This necessity statement for the specified target is not supplied by simply invoking C084's recombination conclusion backwards. The present proof does not do that.

Accordingly `CLAIM_DIFFERENCE.md` 4–5 and 7–10 accurately describe the targeted C033/C084 relation and the restricted current conclusion. The entry at line 6 describing C066 is **not independently assessed** here because both optional C066 texts remain unread. It is noncarrying. Whether the present exact implication occurs in any additional source is UNKNOWN. No broad novelty, new method, physical state, or uniqueness-range claim is supported by this comparison.

## Findings by category

| Category | Independent finding |
|---|---|
| Exact mathematical implication | Established by the supplied chain; no carrying gap found. |
| First false or unproved carrying line | NONE. |
| Physical/source bookkeeping | Actual domains, every original wall, fixed original plane, true normal derivatives, weak seams, and all angular modes are retained. |
| Topology | Own-exterior and entire-boundary connectedness are used where declared; no hidden simply-connected, convex, ball-like, or finite-intersection assumption. |
| Targeted increment versus C084 | Different necessity direction for a lawful target; not an assumed equal-data recombination or prohibition of first construction. |
| Actual state or range | No example, matched pair, protected geometric range, quantitative stability, or construction-impossibility result is supplied. |
| CB/SC terminal contribution | A scoped conditional mechanism restriction only. General existence/exclusion remains unsettled. |
| External acceptance and closure | Not queried or asserted by this reviewer. Initial report is for the lead's separate gates. |
| Incomplete required source coverage | NONE for this theorem and the targeted C084 comparison. Optional C066 and broader history remain unread. |

One **nonblocking wording precision** is worth keeping distinct from a mathematical gap. `H1_loc(G_T)` alone does not define a boundary trace, but the statement separately requires a zero trace on the entire wall and calls the result sound-soft. I use the ordinary genuine homogeneous Dirichlet trace, not a merely almost-everywhere radial boundary value that could hide singular sources. Spelling out local H1 regularity up to bounded boundary collars would make that convention more explicit in a formal restatement. No change to the theorem's physical hypotheses, no singular-trace counterexample, and no repair acceptance is asserted here.

The finiteness of the cell family is harmless; the actual access argument only needs an open cell in each relevant nonempty open set. This is not angular truncation, and the report does not promote the observation into a broader theorem.

## Reproducibility, exact open boundary, and disposition

Read the eight FULL files and line ranges listed in `READ_SCOPE.md`; independently calculate the weighted identities above; follow the last-exit, retained, cut, and coincident-donor cases. The source dependencies are entirely in the supplied packet for this implication. No numerical calculation, service verdict, or formal assistant axiom is necessary for these symbolic checks. `HASH_BINDING.json` binds this initial report, its exposure/read records, the reader script, and the exact evidence hashes. The report was saved before any peer or external verdict exposure. Later edits to any bound file do not inherit this assessment.

There is no remaining proof arrow **inside the declared implication**. The one unresolved physical arrow exposed by this scoped result is the actual independent realization or exclusion of a nontrivial lawful target satisfying the frozen hypotheses. The current proof supplies neither outcome, and that unresolved arrow must not be rewritten as an impossibility conclusion.

**Terminal verdict: CHECKPOINT.** This records a completed independent initial review with a favorable mathematical finding on the exact implication, while leaving acceptance, subsequent verification, project claims, and stage closure to the lead.
