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

Thus a proposed positive-thickness separator with one U1 face and one U2 face cannot close its rim by making those faces meet at a joint original-wall curve. Its U1 side must exit H through the exclusive Γ2 wall, while its U2 side must exit through exclusive Γ1. The rest of the connected smooth boundary, all remaining wall traces, and the global exterior still need to be supplied. The theorem does not assert they cannot be supplied elsewhere.

**Endpoint test.** For A=D1, G_A=G1, (2) holds, and (3) holds because G_A∩D1 is empty and F=U1 everywhere in G1. However Σ=Γ1 has no face inside H. The theorem is vacuous, not contradictory. The same holds for A=D2. Therefore this restriction does not manufacture a contradiction to the original pair.

**Equal-pocket test.** If U1=U2 on H, the last continuation step is not a contradiction. Such pockets must remain a separate branch of any selection scheme.

**Removed-cover test.** If candidate fluid enters D1∩D2, the original branches are both undefined there. Fact I then need not yield an available U2 branch, and the proof fails at exactly that step. A separately constructed true field through such material removal is outside this two-branch result.

**Prescribed-source test.** A real material face needs zero trace, not zero normal derivative. No step sets ∂n Uj=0 on a material face or discards the corresponding wall layer. Equality is propagated only through candidate fluid.

## 6. Exact local hostile test: a regular foreign attachment survives

This construction refutes the stronger **local** statement that every smooth attachment of a new branch face to an old wall requires a critical zero or matching of the two old Cauchy data. It is not a physical original pair: no common far field, outgoing field, or complete obstacle is asserted.

Let ψ(x)=0 for x≤0 and ψ(x)=exp(−1/x²) for x>0. It is C∞ and flat at 0. For ε>0 small put, near the origin,

    f(x,y)=−ε ψ(x),    Γ2={z=f(x,y)},    G2,loc={z>f(x,y)}.

Let the new material wall be Σ={z=0}, with exterior z>0, and use

    U1(x,y,z)=sin(kz).

This is an exact Helmholtz field. It vanishes on Σ, with ∂z U1(0)=k≠0. For x>0 the new face z=0 lies strictly in G2,loc. For x≤0 it agrees with the old wall; the attachment is smooth and infinitely flat. It is a foreign-wall attachment for U1.

We now supply a genuine, different local old-wall Helmholtz field U2 rather than merely drawing a graph. Choose a bounded connected smooth domain Ω whose lower boundary agrees with z=f near 0 and which is contained in a cube of side L with k²L²<1. Such a domain can be specified by taking the ball of radius r centered at r e_z, replacing its lower graph b(s)=r−sqrt(r²−|s|²) by

    ell(s)=b(s)+χ(s)(f(s)−b(s)),

where χ=1 near 0 and χ=0 for |s|≥r/2; the upper graph remains r+sqrt(r²−|s|²). Near the equatorial rim the original sphere is unchanged, so the closed boundary is smooth. Take r and ε small, and extend f smoothly with support in |s|<r/2.

Choose nonnegative smooth boundary data g, zero on a neighborhood of the lower patch and nonzero on an upper patch. The bilinear form

    B(v,w)=∫Ω ∇v·∇w−k²vw

is coercive on H01(Ω): extending by zero to the containing cube and applying the one-dimensional fundamental-theorem/Cauchy–Schwarz estimate gives ||v||²≤L²||∇v||². Thus B(v,v)≥(1−k²L²)||∇v||². Hilbert-space representation applied to B gives a unique weak v with trace g and B(v,w)=0 for every w∈H01(Ω). Smooth interior regularity and the same local zero-Dirichlet boundary regularity used in C033 make v smooth to the lower patch.

Testing with v^- gives ∫|∇v^-|²−k²∫|v^-|²=0, so v≥0 by coercivity. It is not identically zero, by the nonzero boundary trace. Since Δv=−k²v≤0, the sphere-average minimum argument makes v>0 in Ω: an interior zero would force zero on every sufficiently small ball and then everywhere.

For completeness its inward derivative at 0 is strictly positive. Use an interior tangent ball B_R(c), the annulus R/2<|x−c|<R, and b(x)=exp(−α|x−c|²)−exp(−αR²), with α large enough that Δb≥0 on the annulus. Positivity of v on the inner sphere supplies t>0 with v≥tb there. On the outer sphere v≥0=tb, and Δ(v−tb)≤0. The ordinary minimum argument yields v≥tb throughout the annulus. Along the inward normal at the tangent point this gives ∂νin v(0)>0. Scale v by a positive constant so that this derivative is exactly 2k, and call the resulting field U2.

Both fields are therefore regular at the attachment, with distinct normal derivatives k and 2k. On the new face x>0,z=0, U1=0 while U2>0, so they differ on the connected local common fluid. On the inherited wall x<0,z=0 both Dirichlet values vanish. The new material keeps the U1 normal wall source; it does not match or delete the U2 source. This is precisely the foreign-wall escape left open by (5), and it violates neither the true-side no-tangent lemma nor any fluid Cauchy matching rule.

**Whole-closure countertest.** The preceding exact local freedom does not produce a whole new wall. Indeed every connected surface on which this U1 vanishes lies in a single plane z=nπ/k: the continuous height takes values in a discrete set. No nonempty compact embedded smooth boundaryless two-dimensional surface can lie in a plane, since its planar inclusion is locally open while its image is compact. Consequently even the two exact zero faces z=0 and z=π/k cannot be capped by a bounded smooth complete U1-zero rim. A geometrically connected exterior after rounding such a slab does not preserve its zero trace. This tests the implication “legal zero faces and regular attachments imply complete legal wall,” not the original inverse problem.

## 7. Failed extensions preserved and the unique first open arrow

1. Smooth geometry alone was initially considered as a way to deny finite reduction. C033's exposed-contact theorem forbids its naive exposed flat-oscillation test for a physical pair. No such geometry is claimed to be a same-data counterpair.
2. Compact floating separators do not supply the needed split, but R2 owns that complete argument; it is not counted as this packet's main result.
3. The first attachment proof treated only exclusive Γj contacts. The joint-contact gap was repaired by (2), Fact I and the nonopposite-normal common-exterior chart, not by assuming equality on H.
4. The stronger assertion “all attachments are critical or impossible” is false at the level of local equations, as Section 6 shows. The surviving foreign-wall attachment is retained.
5. Neither the absence of same-branch attachment nor the separated label closures forces any nonendpoint selector to exist. The two original endpoints remain exact admissible cases.

**First open arrow:** obtain from an arbitrary original hypothetical pair a nonendpoint complete smooth branch-selected wall whose unequal-pocket faces attach only to the exclusive foreign walls, with all remaining boundary portions and global exterior supplied. No such implication or complete physical realization is proved here.

The next concrete test is to take an explicit proposed attached separator and identify its entire two labeled face closures: a hit of a j-face closure on Γj is now an exact rejection, while foreign attachments proceed to full wall/response checking. If a proposal leaves the two-branch cover, its replacement field must be constructed through the newly exposed common material; it cannot be supplied by renaming the available branches.

The regular local existence method in Section 6 is used only as a hostile fixture, with no novelty claim for local boundary regularity or the maximum principle. The new carrying claim is (5), its joint-contact closure, and (6) under the explicit prescribed-branch hypotheses.

## 8. Reproducibility and evidence level

Read Sections 1–5 with the exact C033 Lemmas 1 and A named in Section 2. The new proof requires only (4), the local epigraph construction, true-domain field selection and analytic continuation. Section 6 is an exact existence proof, not a numerical PDE solve. `exact_checks.py` and its raw output check the rational normal-cone identities and the flat-function derivative recurrence; these finite algebra checks are supporting diagnostics and not a certificate of the physical theorem. No verifier, formalization, Git, Goal, installation, or nested model call was performed by this support author.
