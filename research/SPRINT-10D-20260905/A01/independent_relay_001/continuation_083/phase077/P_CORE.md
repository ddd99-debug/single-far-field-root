# Complete new proof core

This proof establishes exactly S_DRAFT2 A-E. All dependencies are supplied afterward in full; no previous verdict is a premise. Parts A and B are proved in I, part C in II, part D in III, part E in IV. Auxiliary examples and later author follow-through are not claims of this submission.

# I. Global selection and source proof

# Exact classification of static selections on two true physical domains

Author research; no verifier run by R1. RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. This is a conditional classification of candidates built from a hypothetical original same-data pair. It is not a classification or exclusion of all original pairs.

## Objects and hypotheses

Fix the original k>0, d in S^2 and p(x)=exp(ik x dot d), with coefficient one. Let D_1,D_2 be original admissible bounded open obstacles with one-sided C-infinity boundary and connected exteriors G_j=R^3 minus closure(D_j). Let U_j=p+u_j^s be their actual sound-soft fields. Assume their full complex far fields agree. Write E for the unbounded component of G_1 intersect G_2. Thus U_1=U_2 on E. No equality is assumed on a bounded component H of G_1 intersect G_2.

Let A be a separately specified bounded open set with one-sided C-infinity boundary and connected exterior G=R^3 minus closure(A). Require the true-domain cover

    G subset G_1 union G_2.                                      (COVER)

Equivalently closure(D_1) intersect closure(D_2) is contained in closure(A). This condition is a scope hypothesis for the static selection operation, not a property of every arbitrary new obstacle. No field is assigned inside an original obstacle unless the other actual field is defined there.

Put O_j=G intersect G_j. For j in {1,2}, write ell=3-j. A connected component C of O_j is called **forced** if either

1. C is unbounded; or
2. C meets the actual open original material D_ell.

Let V_j be the union of forced components of O_j. A large ball contains all three obstacles. Its exterior belongs to O_1 intersect O_2, and each O_j therefore has exactly one unbounded component.

For every component H of the original common fluid G_1 intersect G_2, call H an agreement component if U_1=U_2 identically on H. Let Q be the union of all agreement components. In particular E subset Q. The complementary common-fluid components will be called disagreement components; on each of them U_1-U_2 is not identically zero. This definition does not assert pointwise inequality everywhere on such a component.

A **static true-field selection** is a C^2 function F on G satisfying (Delta+k^2)F=0 and, for almost every x in G, equal to one of the available U_j(x), with availability requiring x in G_j. This class contains every finite spatial piecewise selection that becomes a genuine smooth source-free candidate. The sufficiency construction below gives a canonical selection on two possibly disconnected sets. It does not assert that the boundaries of those selection sets admit a finite smooth cell decomposition.

## Basic analytic dependency

Every C^2 Helmholtz solution on a Euclidean domain is real analytic in its interior. One direct proof lifts f(x) to exp(kt)f(x), harmonic in the extra real variable t. The Poisson formula on a ball has an analytic kernel at every interior point; differentiating its convergent local expansion proves interior analyticity of the harmonic lift, hence of f. Apply this separately to real and imaginary parts. The identity theorem along a chain of overlapping balls then says that two Helmholtz solutions agreeing on a nonempty open subset of a connected domain agree throughout that domain.

The physical smooth fields extend smoothly to their original one-sided boundaries; on any fixed bounded portion of closure(G_j), each derivative is bounded. These are the usual local regularity properties of the smooth sound-soft direct problem, and are the only boundary regularity properties used below. E equality is the usual same-far-field consequence: the outgoing difference has zero spherical-harmonic outgoing coefficients outside a ball, hence is zero there, and the preceding identity continuation propagates it through E. No equality in another common-fluid component follows.

## Lemma 1: private wall points force an open material patch

### Statement

For a component C of O_j, the following are equivalent:

    C meets R^3 minus G_ell;       C meets D_ell.

Consequently, a component that does not meet D_ell is contained in G_ell, and is contained in exactly one component of O_ell.

### Proof

Only the first implication needs proof. A point x in C outside G_ell belongs to closure(D_ell). If x belongs to D_ell there is nothing to prove. Otherwise x belongs to partial D_ell. Since C is open, it contains a ball about x. The one-sided smooth boundary of D_ell has material points, indeed a nonempty open material half-neighborhood, inside every sufficiently small such ball. Therefore C intersects D_ell in a nonempty open set. The containment conclusion follows by negation and connectedness. Components of the open Euclidean set O_j are open and path connected. This argument is why a point lying on the other original wall may not be dismissed as a negligible exception. QED.

## Lemma 2: forced components cover the candidate exterior

### Statement

    V_1 union V_2 = G.                                         (FC)

Every non-forced component C of O_j is bounded, is contained in exactly one component C' of O_ell, and C' is forced. It has no other opposite-label neighbor in the component-overlap graph.

### Proof

Let x in G. If only one true domain contains x, Lemma 1 makes its component forced. Otherwise let C_j be the component of O_j containing x. Suppose neither C_1 nor C_2 is forced. By Lemma 1, C_1 is contained in G_2 and hence in C_2, while C_2 is contained in C_1. Thus C_1=C_2=:C.

This nonempty set is open in G. It is also closed in G: it is a connected component, hence relatively closed, in each O_j; and G=O_1 union O_2. Equivalently its complement is the union of the two relatively open sets O_j minus C. Connectedness gives C=G. This is impossible because C was a bounded non-forced component whereas G contains the exterior of a large ball. Thus x belongs to at least one V_j.

If C is non-forced, Lemma 1 places it inside one opposite component C'. If C' were also non-forced, the same argument would give C=C'=G, again impossible. The asserted unique neighbor follows from containment. QED.

## Lemma 3: analytic forcing eliminates label freedom

### Statement

Every static true-field selection F satisfies

    F=U_j on V_j, j=1,2.                                     (FORCE)

In particular such a field, if it exists, is unique. Its existence as a C^2 source-free selection is equivalent to

    V_1 intersect V_2 subset Q.                              (MATCH)

Equivalently, whenever opposite forced components overlap in a nonempty open part of an original common-fluid component H, the actual fields agree on all of that original H, including any part later filled by A.

### Proof

If C is forced by meeting D_ell, the open nonempty set C intersect D_ell admits only U_j. Almost-everywhere selection therefore gives F=U_j there; continuity makes the equality pointwise. Interior identity continuation gives equality on all of C.

On the unbounded component of O_j, both true fields agree outside a sufficiently large ball. Any selection equals that common field there almost everywhere, hence pointwise. Identity continuation gives equality on the entire unbounded component. This proves FORCE.

If F exists, FORCE gives U_1=U_2 on V_1 intersect V_2. Any nonempty intersection with an original component H is open in H; identity continuation makes H an agreement component. Thus MATCH is necessary.

Conversely assume MATCH. Define F=U_j on V_j. Lemma 2 gives an open cover, and MATCH makes the definitions agree on its overlap. Around each x in G, one V_j contains a neighborhood of x, so F is locally the actual smooth Helmholtz solution U_j. It is consequently a globally C-infinity, source-free selection. Since V_1 union V_2=G, FORCE also proves uniqueness. This is open-cover gluing, with no unexamined artificial seam and no partition-of-unity coefficient. QED.

## Lemma 4: exact shape of the positive-material escape

### Statement

Assume MATCH. Let H be an original disagreement component and let K be a connected component of G intersect H. Then exactly one j satisfies K subset V_j. Writing ell=3-j, one has:

1. K is a bounded non-forced connected component of O_ell=G intersect G_ell.
2. K is contained in one forced component of O_j.
3. partial K intersect G is nonempty and is contained in partial D_ell intersect G_j. It contains a relatively open smooth old-wall patch through which the retained fluid continues into the original material D_ell using U_j.
4. closure(K) intersect partial D_j is contained in closure(A).

Thus a positive-volume separator evades the mismatch exactly by cutting every rejected-branch route from K to infinity or to original material D_j. It may leave a globally connected exterior because paths can leave K through the other original wall and continue using the selected actual field. No assertion is made that such a separator has the required zero trace.

### Proof

By MATCH the open sets K intersect V_1 and K intersect V_2 are disjoint. By Lemma 2 they cover connected K. Exactly one is all of K, say K subset V_j.

For x in K let C_ell be its O_ell component. This component is not forced, since otherwise x would also belong to V_ell. Lemma 1 places C_ell in G_j. It is connected, intersects H, and is contained in the original common fluid, so it lies in H. Consequently C_ell subset K. Conversely K is connected and contained in O_ell, so K subset C_ell. They are equal. Lemma 2 supplies boundedness and the single forced opposite component.

If y in partial K intersect G belonged to G_ell, relative closedness of the component K in O_ell would place y in K, a contradiction. Thus y lies on partial D_ell. COVER gives y in G_j. If partial K intersect G were empty, K would be a nonempty relatively clopen subset of connected G, contrary to boundedness. Choose such a y. A small ball about y lies in G intersect G_j. One-sided smoothness of partial D_ell makes its exterior half-ball connected; because it meets K, that half-ball belongs to K. Its wall is the stated open mouth patch, and its opposite side lies in D_ell.

Finally suppose y in closure(K) intersect partial D_j lay in G. COVER would put y in G_ell, hence in O_ell. Relative closedness of K in O_ell would then put y in K subset G_j, contradicting y in partial D_j. Hence y lies in closure(A). QED.

## Lemma 5: complete boundary trace and complete physical source

### Statement

Assume MATCH and let F be the field of Lemma 3. Set

    S_j = partial A intersect closure(V_j).

Then S_1 union S_2=partial A, S_j subset closure(G_j), and F extends smoothly to partial A. Its full Dirichlet trace is zero if and only if

    U_j=0 on every point of S_j, j=1,2.                       (WALL)

When WALL holds, define the whole-space zero extension W_A=1_G F and use the outward material normal nu_A. Then, as distributions on R^3,

    (Delta+k^2)W_A = (partial_nu_A F) delta_(partial A).      (SOURCE-A)

For the original zero extensions W_j=1_(G_j) U_j,

    (Delta+k^2)(W_A-W_j)
      = (partial_nu_A F) delta_(partial A)
        - (partial_nu_j U_j) delta_(partial D_j).            (SOURCE-DIFF)

All original walls, all new material faces, and their actual normal sources are present in this identity. A physical wall does not require vanishing normal derivative.

### Proof

Every point of partial A is approached from G. Passing to a subsequence of a sequence and using the two-set cover proves S_1 union S_2=partial A. The other containment follows from V_j subset G_j.

On each fixed bounded neighborhood of partial A, all derivatives of both U_j on their true domains are bounded up to their original walls. The locally defined derivatives of F are derivatives of one of these U_j, so have the same uniform bounds. A smooth exterior half-neighborhood at each point of partial A has a bounded-length local path connection. Applying the next-derivative bound along such paths shows that every derivative of F has a unique continuous one-sided limit. This proves smooth extension up to the smooth wall. At a point in S_j its trace equals the corresponding limit of U_j. Therefore the trace vanishes exactly under WALL, including every meeting point of differently supplied wall portions.

For a compactly supported smooth test function phi, Green's identity in G gives

    <(Delta+k^2)W_A,phi>
      = integral_G F(Delta+k^2)phi
      = integral_(partial A) (partial_nu_A F) phi,

because the outward fluid normal is -nu_A and F=0 on partial A. This proves SOURCE-A. The same calculation gives the original sources and subtraction proves SOURCE-DIFF. Compact test support removes an infinity boundary term. Smoothness and the global field prevent additional artificial interface or edge distributions. QED.

### What SOURCE-DIFF permits and forbids

On a retained open physical face with F=U_j and coincident one-sided material orientation, the normal density is the actual q_j=partial_nu_j U_j. It is not set to zero. On a new face inside the common fluid it is the actual normal derivative of the selected branch, and WALL requires only its value trace to vanish.

If an old wall patch is now inside G, COVER guarantees that the other actual field is defined on a full neighborhood of it. If U_j is still used on an adjacent open exterior collar, matching with the field across the old wall forces an actual analytic continuation: the value is zero there and the normal derivatives agree. In a decomposition that zero-extends the old exterior piece, its old surface source is canceled by the opposite contribution of this genuine interior continuation. If U_j is not used on that collar, the other field replaces a full neighborhood. Neither case is deletion of a nonzero source while holding the full old field fixed. SOURCE-DIFF records the entire change globally.

## Main theorem: necessary and sufficient classification, with exact scope

### Statement

Under the Objects and hypotheses above, a physical sound-soft field for A can be obtained as a static true-field selection from the two actual U_j if and only if MATCH and WALL both hold. If they hold, the selected field is unique, equals U_j on V_j, has exactly the original coefficient-one incident field p and the same full complex far field as D_1,D_2, and obeys SOURCE-A and SOURCE-DIFF. Every retained disagreement component obeys the containment-leaf classification of Lemma 4.

The criterion applies to every finite spatial selection within the stated true-domain cover. Its sufficiency produces a genuine physical field without needing a chosen smooth artificial partition. It makes no finite-component assertion about intersections of arbitrary smooth boundaries. It neither constructs A nor asserts that an arbitrary hypothetical original pair admits a new nonendpoint A satisfying COVER, MATCH and WALL.

### Proof

Any physical selected field is a smooth homogeneous field, so Lemma 3 gives MATCH, uniqueness and FORCE. Its zero material trace gives WALL by Lemma 5.

Conversely MATCH supplies the globally smooth homogeneous selected F. WALL makes its full trace on the entire smooth one-sided boundary of A zero. Outside a sufficiently large ball both V_j contain the exterior and F=U_1=U_2. Hence F-p equals the actual outgoing u_1^s there; it is homogeneous throughout G and satisfies the same Sommerfeld radiation condition. Thus F is the physical sound-soft solution for A, by the uniqueness of the exterior direct problem. Its far field and its incident coefficient are exactly those of U_1. Lemmas 4 and 5 give the remaining conclusions. QED.



# II. Attachment proof

# R4 — An unequal hidden-pocket face cannot attach to its own original wall

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE after the recorded initial judgment. Author-side mathematical argument; no verifier call and no original-theorem claim. The object in Sections 1–5 is a hypothetical original same-data pair, plus a **conditional candidate** in the prescribed two-branch selection class. Section 6 is an exact **local auxiliary** construction.

## 1. Exact hypotheses and what is not supplied by the original pair

Fix the original k>0, d and p(x)=exp(ik x·d), with coefficient one. Let D1,D2 be distinct original-admissible bounded one-sided smooth obstacles with connected exteriors Gj, actual sound-soft fields Uj, and the same complete complex far field. Let E be the unbounded component of G1∩G2. Let H be a bounded connected component of G1∩G2, and assume

    δ=U1−U2 is not identically zero on H.                       (1)

The fields are smooth up to their respective original walls Γj and analytic on their true domains Gj. The original same-data assumption gives U1=U2 on E; it gives no equality on H. Every real component Re Uj is nontrivial on every exterior open set, because analytic continuation and the actual unit-plane asymptotics exclude otherwise.

For the conditional new wall, let A be another admissible obstacle with smooth boundary Σ and connected exterior G_A. Let F be its actual physical total field. The following are **additional selection hypotheses**, not consequences of existence of D1,D2:

    G_A∩D1∩D2=∅;                                            (2)
    F=U2 on G_A∩D1, and F=U1 on G_A∩D2.                       (3)

They hold for a construction that uses only available original branches on their true domains. They also hold for a physical pointwise/a.e. selector of their zero extensions: on the open common material both selected extensions are zero, so retaining any such open fluid would make the candidate field identically zero by continuation. In particular a fluid point in D1 cannot use U1, so its available branch is U2. Condition (2) excludes retained candidate fluid in the common original material; it does not exclude an isolated retained joint-wall point merely because neither original field is initially defined at that point. It does not assume G_A⊂Gj, nor that H∩G_A is connected. Both original endpoints satisfy (2)–(3).

An elementary consequence needed below is G_A∩D1⊂G2. Indeed G_A∩D1 is open and avoids D2 by (2); if it contained a point of Γ2, the one-sided boundary chart would put D2 points in that same open set, a contradiction. The symmetric inclusion holds as well.

To justify (3) for an a.e. selector of the two zero extensions, on the open G_A∩D1 the continuous field F takes the values 0 or U2 a.e., hence everywhere in the sense F(F−U2)=0. Near a point where U2≠0, the continuous ratio F/U2 takes values in {0,1} and is locally constant. A value zero on an open set would make the actual physical F identically zero by continuation, contradicting its unit incident plane. Thus F/U2=1 there; density and continuity give F=U2 throughout that open region. Interchange the indices for the other equality. This is a consequence for the zero-extension **selector** class, not for arbitrary combinations or arbitrary physical same-data candidates.

A **j-face** is a nonempty relatively open subset M of Σ∩H such that at each x∈M there is an exterior half-neighborhood on which F=Uj. No finiteness or connectedness of M is needed. Smoothness and the candidate Dirichlet condition imply Uj=0 on M. The term “face” refers to a genuine material boundary; no normal-derivative matching with material is imposed.

## 2. Exact dependency boundary

The only non-elementary carrying lemma is the following statement from staged_continuation/terminal_stage_20260926c/carrying_inputs/C033_P.md, **Lemma A**, together with its finite-order Lemma 1. Its complete proof was read, including the signed boundary-frequency calculation and the open-set argument; an old verdict is not used as a premise.

**No tangent secondary sheet.** Let u be a nonzero real Helmholtz solution on the side z>f(s) of a smooth graph, smooth to the graph, with u(s,f(s))=0. Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0. There is no open parameter set B accumulating at 0 on which g>f and u(s,g(s))=0.

For clarity, the final step of that proof is this. A smooth extension of u gives the smooth divided difference

    Q(s)=∫_0^1 ∂z u~(s,f(s)+t(g(s)−f(s))) dt.

It is zero on B, so all its derivatives at 0 vanish. The first nonzero finite-order harmonic boundary jet P_m of u satisfies P_m(s,0)=0, and the first possible term of Q is ∂zP_m(s,0). Thus this polynomial also vanishes. A harmonic polynomial with both zero planar Cauchy polynomials is zero, contradicting finite order. Only the true-side segment is used; the smooth extension is not asserted to solve the PDE through the wall.

Interior analytic continuation is used only for Helmholtz solutions on explicitly connected open sets. Smooth one-sided boundary charts are used only on their true sides. No equality on all of G1∩G2, no interior DtN operator, and no spectral nonresonance is assumed.

## 3. Two local geometry facts, proved here

Write n_B for the outward obstacle normal, so the exterior tangent halfspace is n_B·v>0.

**Fact I: a nonmatching normal exposes old material to candidate fluid.** If q∈Σ∩Γ1 and n_A(q)≠n1(q), set v=n_A−n1. Since both normals are unit,

    n_A·v=1−n_A·n1>0,
    n1·v=n_A·n1−1<0.                                      (4)

Smooth defining functions then give a nonempty open cone, arbitrarily near q, in G_A∩D1. The open-set consequence of (2) above puts that cone in G2. At a joint point q∈Γ2, the possibility n_A=−n2 is therefore impossible: (4) would also give n2·v<0 and would produce candidate fluid in D1∩D2, contradicting (2).

**Fact II: nonopposite normals give a connected local common exterior.** If q lies on two smooth walls whose outward unit normals n and m are not opposite, choose the vertical direction v=n+m. Both n·v and m·v are positive. In a sufficiently small common cylinder the two walls are graphs z=a(s), z=b(s), and their exterior sides are above the graphs. Choose the top of the cylinder above both graphs throughout its base. Their common exterior is

    z>max(a(s),b(s)),

inside that cylinder. It is connected: raise points vertically to a common top level, join horizontally, and descend. This statement is local and does not replace the connectedness requirement for the full G_A.

## 4. Main conditional attachment theorem

**Theorem.** Under (1)–(3), every 1-face M satisfies

    closure(M)∩Γ1=∅.                                       (5)

Every 2-face satisfies the analogous statement with indices interchanged. In particular a new face carrying Uj in an unequal hidden pocket cannot attach to **any** point of its own old wall, including a joint original-wall contact. If its closure reaches ∂H, the attachment can only be on the exclusive foreign wall Γ_(3−j)∩Gj.

**Proof for j=1.** Suppose q∈closure(M)∩Γ1. Since M⊂H⊂G2, q∈closure(G2), so q is either in G2 or on Γ2; it cannot lie in the interior of D2. Also q∈Σ because Σ is closed.

First suppose n_A(q)=n1(q). Use common tangent coordinates with G1 given by z>f(s), Σ by z=g(s), and both tangent planes z=0. The projection of M in this chart is an open set accumulating at 0; on it g(s)>f(s), because M⊂G1, and U1(s,g(s))=0 by the true exterior trace of F. Apply the carrying no-tangent-secondary-sheet lemma to Re U1. Its finite nonzero order at q follows from the original physical field hypotheses. This is a contradiction. This argument does not presume that the whole candidate exterior remains in G1.

Now suppose n_A(q)≠n1(q). Fact I gives a nonempty open set V⊂G_A∩D1 arbitrarily close to q. By (2), V⊂G2, and by (3), F=U2 there.

If q∈G2, take a sufficiently small smooth candidate boundary chart contained in G2. Its candidate exterior is connected, and F,U2 are Helmholtz solutions there. Continuation of equality from V gives F=U2 on that chart exterior. A point of M sufficiently close to q has an exterior open collar in H in that chart, on which also F=U1. Thus U1=U2 on an open subset of H, and then on all connected H, contradicting (1).

If q∈Γ2, Fact I also rules out n_A(q)=−n2(q). Fact II therefore supplies a connected local common exterior C⊂G_A∩G2, incident to q. Shrink the chart so both the open cone V from (4) and an exterior collar of some nearby M-point lie in C. On V, F=U2. Both solve Helmholtz throughout C, so F=U2 throughout C. On the M collar F=U1. Again U1=U2 on an open subset of H, contradicting (1).

Both normal cases are impossible, proving (5). The symmetric proof proves the second assertion. Since ∂H⊂Γ1∪Γ2, (5) leaves only the stated exclusive foreign wall. □

Notice exactly where joint contact was resolved: it was **not** handled by presuming a connected local H or assigning equality to H. The common exterior used for continuation was G_A∩G2, and the only point where a local topology difficulty could arise—opposite candidate/Γ2 normals—was eliminated by the true-domain cover (2).

## 5. Consequences for complete separator design and hostile checks

Take M_j to be the union of **all** j-faces in Σ∩H. It is still a relatively open set with the pointwise open-collar property, so the theorem applies to that entire union, even if it has infinitely many connected pieces. Its closure is compact and disjoint from compact Γj. Whenever M_j is nonempty,

    dist(closure(M_j),Γj)>0.                                (6)

This is a fixed-candidate, fixed-pocket separation; no bound uniform in A or H is claimed.

**No common closure point for different labels.** Let M1 be any 1-face and M2 any 2-face in this fixed unequal H. Then closure(M1) and closure(M2) are disjoint.

To prove this, a common limit point q belongs to compact Σ∩closure(H). If q∈H, a sufficiently small connected candidate exterior chart is contained in H. Equality of F with U1 on one approaching face collar and U2 on the other propagates in that chart, hence on H, contradicting (1). If q∈∂H, then q∈Γ1∪Γ2; (5) for M1 excludes Γ1, while its symmetric form for M2 excludes Γ2. This is again impossible. Because Σ is compact, the two nonempty closed loci consequently have positive distance for this fixed candidate. No uniform lower bound across candidates is claimed.

Thus a proposed positive-thickness separator with one U1 face and one U2 face cannot close its rim by making those faces meet at a joint original-wall curve. If a U1 face exits H, it can do so only through the exclusive Γ2 wall; if a U2 face exits H, it can do so only through exclusive Γ1. No exit is asserted for an arbitrary face. The rest of the connected smooth boundary, all remaining wall traces, and the global exterior still need to be supplied. The theorem does not assert they cannot be supplied elsewhere.

**Endpoint test.** For A=D1, G_A=G1, (2) holds, and (3) holds because G_A∩D1 is empty and F=U1 everywhere in G1. However Σ=Γ1 has no face inside H. The theorem is vacuous, not contradictory. The same holds for A=D2. Therefore this restriction does not manufacture a contradiction to the original pair.

**Equal-pocket test.** If U1=U2 on H, the last continuation step is not a contradiction. Such pockets must remain a separate branch of any selection scheme.

**Removed-cover test.** If candidate fluid enters D1∩D2, the original branches are both undefined there. Fact I then need not yield an available U2 branch, and the proof fails at exactly that step. A separately constructed true field through such material removal is outside this two-branch result.

**Prescribed-source test.** A real material face needs zero trace, not zero normal derivative. No step sets ∂n Uj=0 on a material face or discards the corresponding wall layer. Equality is propagated only through candidate fluid.



# III. Complete-boundary topology proof



**Lemma.** Let H be any connected open subset of R3 and A be an admissible smooth obstacle as above. Suppose every connected component Sigma of boundary(A) meeting H is contained in H. If H intersect G_A is nonempty, it is path connected.

**Proof.** Take a,b in H intersect G_A. An open connected subset of Euclidean space is polygonally connected: the points reachable from a by finite polygonal paths in H form an open and relatively closed subset. Choose such a path to b. Its image is compact in H. Perturb it slightly, fixing endpoints, to a piecewise smooth path transverse to each of the finitely many compact smooth boundary components of A. Small perturbations stay in H. One can make the perturbation in finitely many boundary charts by the regular-value theorem, with corner points chosen off the walls. The inverse image of each wall is a compact discrete subset of a compact parameter interval, hence finite.

Every boundary crossed by this path meets H and therefore, by hypothesis and compactness, has a positive-distance tubular neighborhood inside H. The C033 component/separation facts provide, for each such boundary Sigma, a connected exterior collar Sigma times (0,epsilon), entirely in G_A. Choose the finitely many collars disjoint and avoid every other material component; positive separation permits this.

Whenever the path enters a material component and then exits, replace that entire excursion, including small exterior endpoint pieces, by a path in this component's connected exterior collar. The excursion endpoints belong to the SAME connected boundary component: C033 identifies that material component with its bounded solid and gives it one connected boundary. Each replacement stays in H intersect G_A and meets no other material component. There are only finitely many crossing intervals, so finitely many replacements give a path from a to b in H intersect G_A. QED.

The material bounded by Sigma need NOT itself be contained in H. It may surround holes outside H; only the full exterior collar is used. This avoids silently assuming H is simply connected or that Sigma bounds a ball in H.

**Corollary (intrinsic candidate attachment requirement).** If H intersect G_A has at least two components, then some COMPLETE connected component Sigma of boundary(A) meets both H and R3\H. Since Sigma is connected, it meets boundary(H). Consequently a smooth separator that actually separates two retained H-fluid regions must close outside H or attach to the original walls forming boundary(H). A compact floating wall system cannot do this while preserving a connected GLOBAL exterior.

This is intrinsic to every admissible candidate A and H; no PDE ansatz occurs. It is NOT a restriction that every original hypothetical pair must already violate, nor a reduction of every such pair to a separator construction.



The topology facts used in III are exactly those proved in the complete C033 dependency below, Section 2. No analytic-zero-face theorem is needed for A-E. The original full problem remains unresolved.


# Clarification of the ancillary zero-extension-selector observation

This observation is not needed beyond the explicit hypotheses of part C. If a physical F is an almost-everywhere selector of the two zero extensions, any retained open common material would force F=0 there and hence globally, contrary to its original plane at infinity. On a component of the open set G intersect D1, one-sidedness and absence of common material put the set in G2. The analytic functions F and F-U2 have product zero almost everywhere and therefore everywhere. Since F cannot vanish on an open subset of connected G, F-U2 vanishes on a nonempty open subset of each component and then throughout it. Thus the explicit forced-branch condition follows; the symmetric argument is identical. No field value inside its own original solid is used.


# IV. Actual split forces a maximal foreign attachment

# Per-retained-component attachment existence under an actual split

This is the complete lead proof of part E, with independent review recorded separately. It is a dependent strengthening of the topology/attachment combination, not an unconditional exit claim for arbitrary face patches.

## Geometric lemma
Let H be connected open, A admissible, G its connected exterior. Let K be a connected component of H intersect G. Call a complete boundary component Sigma of A incident to K in H if some x in Sigma intersect H has its candidate exterior half-neighborhood in K. If every such Sigma is contained in H, then K=H intersect G.

Proof. Choose a in K and any b in H intersect G. Join them by a finite piecewise smooth H-path transverse to the finitely many complete boundary components, with endpoints off the walls. There are finitely many crossings. Follow the path from a. Its first exterior segment is in K. At the first entry to material, the crossed complete component Sigma is incident to K, hence wholly contained in H by assumption. Its full connected exterior collar lies in H intersect G and meets K, so lies wholly in K. The path's excursion through that material component exits through the same complete Sigma (the old admissible-component topology). Its exterior exit segment therefore also belongs to K. Repeat at every subsequent material excursion. Each entry occurs from K and so meets a Sigma of the assumed type; the induction ends with b in K. This proves the lemma. It is an argument about all true global material components, not an assumption that a local H cut is globally disconnected.

## Forced face attachment theorem
Assume the physical static-selection hypotheses of draft A-C, fix a disagreement H, and suppose H intersect G has at least two connected components. For EACH retained component K, with its actual selected label j, there is a complete candidate boundary component Sigma not contained in H and a connected component S of Sigma intersect H incident to K. The closure of S reaches partial H, and every such limit lies on the exclusive foreign original wall Gamma_(3-j) intersect G_j. In particular one genuine labeled material face actually exits H in this situation; an arbitrary small subface need not.

Proof. The geometric lemma gives an incident Sigma not contained in H. The exterior incidence label is locally constant along Sigma intersect H: connected overlapping smooth half-charts inside H supply the same retained fluid component. Thus its connected component S through an incident point has exterior collar in K everywhere, so F=U_j there. If closure(S) avoided partial H, its closure in compact Sigma would lie in H. A connected component of the open surface Sigma intersect H is closed relative to it, hence S would then be both open and closed in connected Sigma. It would equal Sigma, contradicting Sigma not contained in H. Thus closure(S) reaches partial H. The exact own-wall exclusion C applies to all of S, so no limit is on Gamma_j, including joint contacts. Since partial H lies in Gamma_1 union Gamma_2, all exit points are on the exclusive foreign wall, where U_j is actually defined on a full neighborhood.

The proof assumes a REAL split H intersect G, the separately specified admissible candidate and its actual selected field. It does not establish those objects from an arbitrary original pair, nor force exits of arbitrary nonmaximal faces. It retains allowed nonzero material normal source and says nothing about a uniform attachment distance across candidates. It is not an original solution.

## Hostile checks
A tiny face subpatch with compact closure in H does not contradict the theorem, because the selected S is a full connected component of Sigma intersect H. Floating components may still exist, but cannot account for all candidate boundaries incident to a separated K. The independent oblate ellipsoid topology example passes the necessity: each retained cap meets the same complete ellipsoid boundary that leaves H. R1's angular local model has incomplete radial/axial caps and is not an admissible global candidate for this theorem. Equal-field H is deliberately outside the label-specific conclusion.
