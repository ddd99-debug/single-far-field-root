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


# Complete carrying dependency 1: physical analytic, trace and outgoing foundations

# Carrying foundations for the B4 rough-defect theorem

This is the complete dependency boundary intended to accompany PROOF.md. No artificial defect or nonzero-component boundary is assumed regular anywhere. All up-to-boundary regularity below concerns an ORIGINAL physical C-infinity wall only. The predecessor argument actually read in full is `results/c018_original/C018_NATIVE_LEAD_001/phase_010/P.md`, Lemma 2; the old phase strategy is `results/c018_original/C018_NATIVE_LEAD_001/phase_013/P.md`, Section 6. Their verifier verdicts are not premises.

## F1. Smoothness on the original wall and a Lipschitz zero extension

**Statement.** Let D be a bounded open set with compact one-sided C-infinity boundary and let G=R^3 minus closure(D) be connected. Let U be its physical Dirichlet total field for a smooth entire incident Helmholtz wave. On every bounded exterior piece U belongs to H^1, its trace is zero on boundary(D), and U is C-infinity locally up to that boundary from G. On every fixed ball the function W equal to U in G and zero on closure(D) belongs to W^{1,infinity} and has a Lipschitz continuous representative. No claim that W solves the homogeneous Helmholtz equation across the wall is made.

**Argument.** The physical weak Dirichlet solution has the local H^1 regularity and the specified trace. In a boundary chart flatten the physical C-infinity wall to x_3=0 and its exterior to x_3>0. The pulled-back equation has smooth coefficients, real uniformly positive definite principal matrix (a_{ij}), bounded lower-order terms, and a_{33} uniformly separated from zero on a smaller chart. The Dirichlet trace on x_3=0 is zero. Tangential difference quotients preserve that trace. Testing the weak equation by the compactly supported function -delta_{-h}(chi^2 delta_h U), with the difference quotient in x_1 or x_2, gives a uniform L^2 bound for grad(delta_h U): principal ellipticity bounds its squared norm; derivatives of the smooth coefficients and cutoff produce terms bounded by a small multiple of that norm plus a constant times the local H^1 norm. Cauchy's inequality absorbs the small multiple. Letting h tend to zero supplies all second derivatives having at least one tangential differentiation. In nondivergence form the equation solves for a_{33} partial_3^2 U using these derivatives and bounded first-order terms, so the remaining second normal derivative is in L^2. Repeating the tangential quotient argument after differentiating, and then solving the differentiated equation for successive normal derivatives, yields H^m on smaller half-charts for every integer m. Sobolev embedding gives C^r for each fixed r. Away from the wall the same argument is ordinary interior regularity.

In particular U and grad U are bounded on each smaller compact half-chart and U=0 continuously on its flat boundary. Extend U by zero to the other half-chart. Integration by parts against a compactly supported test function produces no value jump, since its boundary trace is zero. Its weak first derivatives are therefore the exterior derivatives extended by zero, and are bounded. In the physical chart the same W^{1,infinity} statement follows by the smooth coordinate map. A finite cover of the compact physical wall and interior charts gives W in W^{1,infinity} on an enclosing ball. Mollify W on a slightly larger ball: the mollified functions have a common gradient bound and converge locally uniformly to its continuous representative, proving the Lipschitz bound by integration along segments. This argument remains valid for any number of original obstacle components; no connectedness of D or its boundary enters.

Only first derivatives of W have been used. Its second derivatives generally carry the genuine normal surface source. The proof never sets that source to zero or uses W as a homogeneous continuation through D.

## F2. Interior analyticity and continuation

**Statement.** A real or complex solution of (Delta+k^2)v=0 on a connected open subset O of R^3 is real analytic. If it vanishes on a nonempty open subset, it vanishes throughout O. A real linear combination of its real and imaginary parts obeys the same assertion. Products and derivatives, such as Im(conj(v) partial_d v), are real analytic as functions, so the ordinary identity theorem applies to them as well.

**Argument.** By interior regularity v is smooth. Around any point choose a ball whose closure lies in O and a smaller concentric ball. Green's formula expresses v at points of the smaller ball as a boundary integral of v and its normal derivative against Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its source normal derivative. Evaluation and source points remain separated. These kernels are real analytic in x on a fixed neighborhood of the smaller ball, with uniformly convergent differentiated local power series there. The boundary data are smooth on a compact sphere, so integrating those series proves local real analyticity. A connected open set is path connected; a compact path is covered by finitely many overlapping interior balls. The identity of analytic expansions propagates a zero open set along that chain. The same identity theorem for arbitrary real-analytic functions gives the assertion about products.

## F3. Outgoing far-field expansion, Rellich uniqueness and legal comparison domain

**Statement.** Let s solve Helmholtz outside a ball and satisfy the outgoing Sommerfeld radiation condition. In the standard normalization its expansion and first derivative are

    s(r theta)=exp(ikr) f(theta)/r + O(r^-2),
    grad s(r theta)=ik theta exp(ikr) f(theta)/r + O(r^-2),

uniformly in theta, with a smooth f. If f=0, then s=0 outside that ball. If s solves Helmholtz on a connected larger domain, it vanishes on that domain. Therefore equal far fields of two original obstacles imply equality of the scattered fields on the UNBOUNDED connected common exterior and nothing here asserts equality in other common-exterior components.

**Argument.** On a sphere enclosing all singularities, expand s into the complete orthonormal spherical harmonics Y_lm. Each radial coefficient satisfies

    a''+(2/r)a'+[k^2-l(l+1)/r^2]a=0.

Its two independent solutions are h_l^(1)(kr) and h_l^(2)(kr). The outgoing radiation condition excludes the second, so the coefficient is c_lm h_l^(1)(kr). For each fixed degree,

    h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2).

Equivalently, outgoing Green representation on a fixed enclosing sphere S_R, with radial outward normal nu, is

    s(x)=integral_{S_R}[s(y) partial_nu_y Phi_k(x-y)
                       -Phi_k(x-y) partial_nu s(y)] dS_y,
    |x|>R.

This formula follows by Green's identity in the exterior annulus; the outer contribution vanishes on taking the radiation limit, or mode by mode from the preceding outgoing radial solution and its Wronskian. The fixed sphere carries smooth data. Expanding the separated kernel for x=r theta gives

    Phi_k(r theta-y)=exp(ikr)exp(-ik theta dot y)/(4pi r)+O(r^-2),

with uniform differentiated remainders for y in S_R. Applying it to the fixed-sphere integral proves the displayed uniform far-field and first-derivative formulas. It also identifies the l,m coefficient of f with c_lm(-i)^(l+1)/k. If f=0, every c_lm is zero, so harmonic completeness makes s zero outside S_R. This uses each fixed degree, with no exchange of a large-degree and large-radius limit. F2 then continues equality only in a connected domain on which the compared fields are both actually defined.

For two obstacles choose S_R around both. Their scattered difference is outgoing outside it and its far field is zero. The difference is zero outside S_R and solves Helmholtz on G_infinity, so F2 gives zero throughout G_infinity. Bounded overlap pockets are not included in this step. Any other fixed common far-field normalization differs by a fixed known nonzero convention factor and gives the same equality conclusion.

For completeness the standard direct uniqueness needed to identify an explicit outgoing Dirichlet field is as follows: for an outgoing homogeneous solution with zero whole physical Dirichlet trace, integrate its equation against its complex conjugate in the exterior truncated at S_R. The imaginary boundary identity has zero inner-wall term, and its outer limit equals k integral_{S^2}|f|^2. Thus f=0; the argument above and F2 give zero field. With no inner wall the same argument proves that an entire outgoing Helmholtz solution is zero.

## F4. Why the original plane forbids constant phase and gives a forward current at infinity

For the original coefficient-one plane, p_d=exp(ik x dot d), grad p_d=ik d p_d. F3 gives s=O(1/r), grad s=O(1/r), hence

    Im(conj(p_d+s) grad(p_d+s)) dot d = k+O(1/r).

Also if Im(exp(-i alpha)U)=0 on an open subset of connected G_D, F2 gives that identity everywhere. For any e perpendicular to d, x=c d+R e remains in G_D for all large R, and F3 gives

    0=lim_{R->infinity} Im(exp(-i alpha)U(c d+R e))=sin(kc-alpha).

This cannot hold for every real c because k>0. Thus no nonempty exterior open set has a constant complex phase. This is precisely where the traveling coefficient-one plane, rather than a real standing wave or arbitrary entire incidence, enters the rough-defect proof.

## F5. Artificial-boundary assumptions explicitly absent

F1 is applied only to boundary(D_j). Once W is Lipschitz, any bounded open V on whose WHOLE boundary W=0 satisfies |W(x)|<=C dist(x,boundary(V)). All cutoff, H_0^1 and phase conclusions are then proved in PROOF.md without a trace theorem on boundary(V), integration over boundary(V), a tubular neighborhood, finite perimeter, analyticity of boundary(V), or a regular-vortex decomposition. No source on an original wall is discarded.


# Complete carrying dependency 2: finite boundary order, no-tangent-sheet and component topology

# Phase033 complete scoped candidate

This is a complete standalone structural physical bridge, not a proof of the original full uniqueness question. All necessary contact/finite-order arguments are included below. No historical PASS is a premise.

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# New topology, whole-field construction and source proof

## 1. Scope and prerequisites

The complete physical assumptions are exactly those of S. The carrying exposed-contact proof C precedes this argument and is included in the submitted proof, including its full finite-boundary-order lemma, no-cone tangent-sheet argument, accessible opposite-normal exclusion, component propagation and transverse-circle proof. Its old verdict is not a premise. The additional topology and actual PDE construction below use the fields of the given pair, never a prescribed arbitrary source or a hypothetical continuation.

For primary context, Rainer Kress, *Uniqueness and numerical methods in inverse obstacle scattering*, tutorial, section2, states that disjoint obstacles cannot give the same far field for one plane, using entire outgoing continuation. Its definitions, the complete disjoint-case argument and neighboring Schiffer proof were read from the primary PDF K.pdf/K.txt, https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf . paper_id=Kress-kress-sapporo1; theorem_id=section2 unnumbered disjoint-case argument; arXiv_id=not given. That conclusion is background, not a new priority claim. The same section explicitly distinguishes the unbounded common exterior from the possibly disconnected overlap; we prove here the exact topology needed for gluing before performing it. No claimed full-uniqueness paper or overdetermined incident-direction theorem is imported.

## 2. Elementary separation facts in the stated smooth class

We first give the separation facts used, in order not to hide a connected-boundary assumption. A connected compact embedded smooth two-sided surface Sigma in R3 separates its complement into exactly two connected components, one bounded I_Sigma and one unbounded. Here is the usual path proof in this setting. A tubular neighborhood has two connected collars because Sigma is connected. Every complement component joins one of these collars: join a point to Sigma and stop at its first crossing, using a piecewise smooth transverse path. Such transverse paths have finitely many crossings, since their intersections are a compact zero-dimensional manifold. The unbounded component joins a collar in the same way. Thus there are at most two components. The two collars cannot be joined in the complement. Otherwise closing such a path by a short transverse normal segment would give a closed curve with an odd intersection number with Sigma. A spanning disk in R3, perturbed smoothly relative to its transverse boundary, has inverse image of Sigma a compact one-dimensional manifold whose boundary is those crossings; its boundary has even cardinality. This is a contradiction. The elementary perturbation can be made transverse by arbitrarily small finite smooth chart perturbations; all maps here are C-infinity, so the ordinary regular-value argument applies. Outside a ball containing Sigma the complement is connected, so precisely one of the two components is unbounded. This proves the needed smooth separation assertion, including connectedness of the bounded side. It is the standard Jordan separation argument, not a statement that the bounded side is a ball.

Now let D be any original admissible obstacle and Sigma a connected component of its boundary. Its compact boundary has finitely many components because components of a manifold are open and compactness supplies a finite subcover. The unbounded connected G_D avoids Sigma, hence lies on its unbounded side. Therefore the bounded side I_Sigma has no point of G_D. Nor can it contain any boundary point of D: a one-sided boundary chart at such a point has an exterior half-neighborhood in G_D inside I_Sigma, a contradiction. Thus I_Sigma is contained in D. It is a complete connected component of D, since any path in D from it to the other side would cross Sigma, which is disjoint from D. Conversely every component of D has a boundary component, and the preceding argument identifies it with that bounded side. Consequently EACH connected component of D has one connected boundary and connected exterior, as a DERIVED fact; D and its full boundary may have arbitrarily many permitted finite components. Distinct component closures of the same D are disjoint: a common boundary point would have a connected local interior half-chart belonging to both components. Compactness makes their mutual distances positive.

We also need a finite-union fact. If I_1,...,I_r are bounded smooth connected solids of this kind with mutually disjoint closures, their union has connected exterior. To see this, join any exterior point to a far point by a piecewise smooth path transverse to all boundaries. Whenever the path enters a solid, replace that portion by a path in its connected exterior collar. The collars can be chosen mutually disjoint because there are finitely many positively separated solids. There are only finitely many crossing intervals. The replaced path lies entirely in the complement of all closures. The common far exterior is connected, which proves the assertion. The same proof applies to any subunion. No estimate or uniform geometry hypothesis is involved.

## 3. Exposed components exhaust the union when T is empty

Assume T is empty. For any connected component Sigma of either original boundary, the subset Sigma intersect boundary(E) is closed. It is also open in Sigma. At an exposed point which is not on the other boundary, a sufficiently small common exterior is just the local exterior half-chart, connected and meeting E; hence that half-chart lies in E and its wall patch lies in boundary(E). At an exposed point on both boundaries, C's parallel-contact theorem applies because T is empty: the two boundaries and their interior sides agree locally, and their common exterior half-chart lies in E. This again proves relative openness. Therefore a connected Sigma is either wholly exposed or not exposed at all.

The whole exposed boundary is the union of these complete exposed Sigma. Indeed every boundary point of E lies on at least one original boundary: away from their union it is in an open component of G_1 intersect G_2 or in the interior of an obstacle, neither of which can contain such a boundary point. At an exposed contact C's propagation theorem says that the two complete connected surfaces coincide, with the same bounded interior solid. Count such a common surface only once.

Let O_1,...,O_N be the bounded solids enclosed by the exposed surfaces. Each is a complete component of an original obstacle by section2. Distinct O_i have disjoint closures. Their surfaces cannot intersect: an intersection would be exposed and, since T is empty, would force the surfaces and corresponding components to be identical. If two distinct such solids had overlapping interiors despite disjoint boundaries, connected-surface separation would place one inside the other. The inner surface would then lie in the interior of an original obstacle containing the outer solid and could not be exposed to E. This is impossible. Finally boundary/interior contact without an intersection is also excluded by the same separation and openness. Thus all closures are disjoint, and their distances are positive.

Put H=union_i O_i. By section2, G_H is connected. The boundary description gives boundary(E)=boundary(H). Also E is contained in G_H. It is relatively closed there as well as open: its relative boundary is contained in boundary(E) intersect G_H, which is empty. Since G_H is connected and E is nonempty, E=G_H.

Every original obstacle component lies in closure(H), since it is disjoint from E. It actually lies in H: an open obstacle component cannot have an interior point on the smooth exposed boundary, which is in boundary(E), because that point would then have an obstacle-free E point arbitrarily nearby inside the obstacle. Since the O_i closures are separated and a component is connected, each original component is contained in one O_i. Conversely each O_i is itself a component of at least one D_j. Hence H=D_1 union D_2. In particular G_1 intersect G_2=G_H=E: bounded common-exterior cavities have now been excluded by the argument, rather than silently assigned equal fields.

If O_i is a component of both obstacles, neither has other components in its interior. Otherwise suppose it belongs to D_1 alone. All D_2 components in O_i form a finite union A_i, possibly empty. Their closures lie strictly inside O_i. If the boundary of any such component touched boundary(O_i), that point would be exposed; C would force common same-side boundary components, hence equality with O_i, contradicting the present case. Compactness yields positive distance to the outer wall. Components of D_1 other than O_i cannot lie there because O_i is already its full component. This proves the exact alternatives in(A). Interchanging labels handles the other case.

This proof also explicitly defeats a proposed geometrical countertest: a group of buried touching components cannot enclose an additional cavity without producing an exposed seam or an exposed enclosing component. An exposed opposite-normal seam is forbidden by the actual finite-order field argument; a full exposed enclosing component already fills its bounded side and leaves no disjoint original component hidden there. No equality on a trapped cavity was used in deriving this fact.

## 4. Genuine physical fields on every cluster hybrid

Choose for each noncommon cluster either its outer O_i or its inner A_i, and retain all common clusters. These are finite unions of bounded smooth component solids with disjoint closures; the inner components lie at positive distance from their outer walls and from every other cluster. Section2 proves that each hybrid has connected exterior, while its boundary is exactly the chosen complete smooth components, with the inherited one-sidedness. The empty choice is temporarily allowed and has the empty obstacle's exterior R3. Thus the geometry is genuinely admissible; no nonsmooth zero envelope is rounded or assumed smooth.

On E use the common actual field U=U_1=U_2, which is justified by Rellich and continuation in E as in C. If cluster i is chosen as its inner A_i, use within O_i minus closure(A_i) the actual original field U_(j_i) for the original member whose components there are A_i. This is an actual solution throughout that open set. It extends smoothly across the WHOLE outer boundary of O_i: this boundary is separated from all components of that original member, so it has a two-sided solution collar. On the exterior part of that collar it agrees with the field on E. Thus these fields glue on OPEN overlaps to a single Helmholtz solution on the entire exterior of the hybrid. There is no jump in the field or its derivatives across the artificial outer interfaces. Different clusters are separated, so these definitions cannot conflict.

The total field vanishes on every chosen boundary. For an inner A_i component this is the original whole Dirichlet trace of U_(j_i). For a chosen outer O_i, the trace from E is the zero trace of the original member having O_i as a component. Common components have the same zero trace. The glued field equals p plus the original outgoing scattered field outside H, so it has the SAME coefficient-one incoming plane and identical full complex far field.

For completeness uniqueness of this physical scattering solution does not hide an extra spectral hypothesis. A homogeneous outgoing solution with zero trace on the whole smooth hybrid boundary satisfies the imaginary Green identity on its exterior truncated by a sphere: the inner boundary contribution is zero. Letting the sphere radius tend to infinity gives k times the squared far-field L2 norm equal0. The full outgoing expansion or Rellich proof in C then makes the field zero near infinity and, because this hybrid exterior is connected, everywhere. This establishes that the field just constructed is its actual physical sound-soft field.

Choosing all inner unions gives exactly D_min=D_1 intersect D_2; choosing all outer solids gives D_max=D_1 union D_2. If the original pair is distinct, there is at least one noncommon cluster, since otherwise both would equal H. In each such cluster A_i is a proper subset of O_i with a nonempty open shell between them. Therefore different independent choices give different open sets, and there are exactly 2^m distinct hybrids when m clusters are noncommon. In particular D_min is properly contained in D_max for a distinct original pair.

If an original obstacle is nonempty, its far field cannot be zero for this p: zero far field would make its outgoing scattered part zero on its connected exterior, while p, which is nowhere zero on real space, cannot satisfy its whole Dirichlet trace. If D_min were empty, the gluing construction would give an entire outgoing scattered field with this nonzero far field. The same imaginary Green argument on a ball, with no inner boundary, shows every entire outgoing Helmholtz field is zero, a contradiction. Hence D_min is nonempty in the nonempty case. This proves(B). Shared whole components remain in both min and max; no deletion of a nonempty physical background has occurred.

## 5. Exact compact shell and signed-source bookkeeping

For a noncommon cluster i let Omega_i=O_i minus closure(A_i). The actual inner-member field U_(j_i) is smooth up to its disjoint inner and outer boundaries, with zero trace on both. It gives

 w_i=1_Omega_i U_(j_i) in H_0^1(Omega_i), extended by zero to R3,
 integral|grad w_i|^2=k^2 integral|w_i|^2.

If A_i is empty, use H_0^1(O_i). The assertions follow from the smooth zero traces and Green's identity on each component, or from the weak Dirichlet test with the field itself. It is nonzero because Omega_i contains an open set and an actual plane total cannot vanish on an open part of its connected original exterior. No normalization is introduced.

Its real and imaginary parts are linearly independent. Otherwise a nontrivial real combination of Re U_(j_i), Im U_(j_i) would vanish on an open subset of Omega_i, hence throughout connected G_(j_i) by real-analytic unique continuation. At points x=r d with r arbitrarily large, the corresponding combination of cos(kr), sin(kr) takes a fixed nonzero value along a sequence, while the scattered part is O(1/r). This is a contradiction. Both parts have zero whole trace and solve the real Dirichlet eigenvalue problem on Omega_i; this familiar multiplicity consequence is included for the actual fields, not claimed as a new spectral theorem.

Write u_min for the actual total extended by zero into D_min. On Omega_i it equals U_(j_i). Choosing the outer solid in that cluster replaces precisely this field by zero there, leaving it unchanged everywhere else. The disjoint clusters therefore give the EXACT H1_loc identity

 u_hybrid=u_min-sum_(i in J) w_i.                     (10)

The zero extension of an exterior Dirichlet total satisfies

 L_k u_D=alpha_D dS_boundary(D), alpha_D=partial_nu_D U_D,   (11)

with a PLUS sign. Indeed the outward normal of the exterior domain at its inner boundary is -nu_D, and integration of u_D Delta phi leaves +phi partial_nu_D U_D after its zero value eliminates the other term. Applying L_k to(10) gives the source formula in(C). In a shell its outward normal is nu_outer on the outer wall and -nu_inner on the inner wall. A compact interior zero extension has source -partial_nu_shell U. Hence explicitly

 L_k w_i=alpha_inner dS_boundary(A_i)-alpha_outer dS_boundary(O_i),  (12)

with an empty inner term when A_i is empty. The normal derivatives are those of the ACTUAL common continuation just constructed. Thus replacement removes the inner source and adds the outer one; it never removes the sources of unchanged clusters.

Every L_k w_i is nonzero: if it vanished as a global distribution, the compactly supported H1 field w_i would be an entire Helmholtz solution and would vanish by interior analyticity and its exterior zero open set. This contradicts w_i!=0. Nevertheless for every entire Helmholtz q,

 <L_k w_i,q>=0,

by inserting a smooth cutoff equal1 near the compact support and integrating L_k onto q. This includes all moments, with no truncation, but does not erase the source(12). These are physical compact source differences, not arbitrary nonradiating loads. This proves(C).

## 6. Empty overlap, common core, and the full-class structural dichotomy

If D_1 intersect D_2 is empty, two exposed boundary normals cannot be transverse: the two corresponding interior half-spaces would have an open cone of intersection, and by the smooth graph expansions that cone would give an open subset of both obstacles near the point. Nor can their normals agree. Thus any exposed contact would have opposite normals, forbidden by C. In particular T is empty, so(B) applies. It makes the empty intersection a same-data obstacle, which is impossible unless both original obstacles are empty. This recovers the classical disjoint-obstacle conclusion with the contact/cavity steps explicit and without assuming connected obstacles.

More generally suppose intersecting components from opposite original obstacles are always identical. At a transverse exposed contact their local interior cone would force such an intersecting pair of components to be identical, contradicting the transverse normals. Thus T is again empty. The actual intersection is precisely the finite union C of shared components; (B) makes it an admissible same-data obstacle, nonempty unless both originals are empty. Each unmatched component now lies outside closure(C) and is a complete additional whole zero wall of U_C. Formulas(10)-(12) retain T_C and the nonzero nonradiating source associated to adding that component. A common nonempty background is not the free plane, so this argument does NOT exclude those additions.

Conversely, if an actual admissible C and finitely many mutually separated admissible component solids outside closure(C) have U_C=0 on every one of their whole boundaries, every subunion added to C is genuinely admissible with connected exterior by section2, and U_C restricted to its exterior is its physical field by the same uniqueness argument. Thus the common-core conclusion is a concrete physical construction/reduction. It does not assert the missing extra zero walls exist. The empty-core special case fails immediately because p itself has no zeros.

Finally take any distinct pair in the full original class. If T is nonempty, the complete carrying proof C gives a compact transverse circle with constant rational multiple of pi angle. If T is empty, (A)-(C) construct the exact nested pair D_min,D_max with the original incidence and data. No third physical member was assumed: these members and the intermediate hybrids were built by verified geometry and actual PDE gluing. No deformation, common field on a disconnected overlap, unchanged-source deletion, or parameter compactness hypothesis is used. This proves(D) and the full stated structural reduction.

## 7. First unresolved physical implication and reproducibility

Neither nested same-plane ambiguity nor the remaining exposed transverse configurations have been excluded or constructed. A nonempty common core carries its own normal source and can only acquire an additional component if its ACTUAL total field has a complete admissible zero wall there; the proof supplies no such wall from a local vortex, eigenfunction, or moment identity. Independent hybrid choices yield finitely many actual members and do not contradict mere finiteness of the full fiber. No repeated use of time reversal is used to fabricate infinitely many incidences.

The theorem is a complete pair-level physical bridge, not original success. The basic disjoint conclusion, separation principles, local contact facts and spectral multiplicity test are antecedents. The new carrying composition is the exhaustion by complete outer components and the actual union/intersection/all-hybrid construction with signed sources, including its exact limitations. No global novelty or priority claim is made from the bounded search.

build.py materializes the exact selected statement and this proof together with the complete necessary C closure using write_bytes. No numerical certificate, finite spectral cutoff or formalization is required. A fresh independent verifier must check the entire exact statement and proof; author acceptance is scoped and cannot substitute for the original final nonauthor audit.


## Main scoped theorem statement

# Actual component recombination and nested-pair reduction

Fix the SAME k>0 and d in S2 and the coefficient-one plane p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 with connected exterior; all permitted components are allowed. For j=1,2 let U_j=p+s_j be its actual sound-soft total field, zero on the WHOLE boundary with s_j outgoing. Suppose their full complex far fields agree. Let E be the unbounded connected component of G_1 intersect G_2. Let T consist of points in boundary(D_1) intersect boundary(D_2) intersect boundary(E) where the two outward normals are not parallel.

Assume first that T is empty. Then the following assertions hold.

(A) There are finitely many bounded connected smooth solids O_1,...,O_N, with mutually disjoint closures and connected exteriors, such that D_1 union D_2 is their disjoint union and E=R3 minus closure(D_1 union D_2). Each O_i is a COMPLETE connected component of at least one original obstacle. For each i either it is a component of both, or it is a component of exactly one and the other obstacle inside O_i is a finite union A_i of its complete connected components, with closure(A_i) compactly contained in O_i; A_i may be empty. No unknown bounded overlap components or unidentified buried field equality is assumed.

(B) For each noncommon O_i choose independently either its full outer solid O_i or its inner union A_i; retain every common O_i. The resulting open set is an admissible actual sound-soft obstacle for the SAME p and has exactly the original full far field. The chosen fields agree with U_1=U_2 on E. On a cluster chosen as A_i, the field is the actual field of the original obstacle whose components there are A_i, continued through the complete outer collar. This specifies a genuine Helmholtz field on its whole connected exterior.

In particular D_min=D_1 intersect D_2 and D_max=D_1 union D_2 are admissible and have the same original far field. If either original obstacle is nonempty, D_min is nonempty. If D_1!=D_2 then D_min!=D_max, giving an exact distinct nested same-plane pair. The nesting may retain common whole components; removing them is not asserted. If there are m noncommon outer clusters, all 2^m independent choices are distinct actual members of this same-data fiber.

(C) Extend each actual total field by zero into its obstacle, calling the H1_loc extension u_D, and set L_k=Delta+k^2 and T_D=L_k u_D. With nu_D pointing out of the obstacle, T_D=(partial_nu_D U_D) dS_boundary(D). For each noncommon cluster define the ACTUAL compact shell field

 w_i=1_(O_i minus closure(A_i)) U_(inner original member).

It is nonzero, belongs to H_0^1 of that smooth shell (or of O_i when A_i is empty), and obeys integral|grad w_i|^2=k^2 integral|w_i|^2. Its real and imaginary parts are linearly independent real Dirichlet eigenfunctions. For a hybrid which chooses outer solids in a subset J,

 u_hybrid=u_min-sum_(i in J) w_i,
 T_hybrid=T_min-sum_(i in J) L_k w_i.

In each L_k w_i the inner normal source has a plus sign and the outer one a minus sign. L_k w_i is nonzero and has zero pairing with EVERY entire Helmholtz test. These exact nonradiating differences do not erase the common-core source or any physical normal source.

(D) Consequently, any nonempty original same-data pair must have D_1 intersect D_2 nonempty, even if only boundary touching and trapped common-exterior cavities were initially permitted. More generally, if each intersection of a connected component of D_1 with a connected component of D_2 is either empty or the two components are identical, then T is automatically empty and the union C of their common complete components is D_min: C is nonempty and is itself an actual admissible obstacle with the same far field. The remaining components are invisible additions to this ACTUAL common background, with the source identities in(C); no assertion that such additions exist is made.

For a fully arbitrary distinct original pair, either T is nonempty, in which case the complete carrying exposed-contact theorem gives at least one smooth compact transverse circle of constant rational multiple of pi angle, or (A)-(C) construct an actual distinct nested pair from it. This is a structural reduction, not full-class uniqueness. No original pair is constructed without the initial actual-pair hypothesis. The basic disjoint-obstacle exclusion is classical background; no new priority claim is made for it. The result does not exclude genuine overlap of unequal components, separated nested whole walls, or the remaining transverse configurations.
