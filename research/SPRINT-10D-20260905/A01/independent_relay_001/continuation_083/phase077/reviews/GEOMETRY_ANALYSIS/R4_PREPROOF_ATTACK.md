# R4 attachment claim: independent pre-proof reconstruction

Terminal verdict: CHECKPOINT.

This reconstruction was written before reading R4's frozen proof. R4 owns the proposed theorem; this document is an independent hostile review, not an authored replacement theorem or service acceptance. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; requested Astra/ultra. Target supplied at 2026-09-26 09:03:31 UTC.

## Proposed claim and exact hypotheses needed

The original hypothetical same-data pair D1,D2 and actual fields U1,U2 retain all original conditions. A is an admissible obstacle and F its actual total field. G_A is contained in G1 union G2. The proposed field is selected from the available U1,U2 branches. H is a bounded connected component of G1 intersect G2 on which U1-U2 is not identically zero. P is relatively open in Gamma_A intersect H and the adjacent fluid has F=U1. Proposed conclusion: closure(P) does not meet Gamma1.

Two phrases require literal hypotheses in the frozen statement:

1. **Available-branch selection.** The covering condition alone is geometric. It does not imply F=U2 on G_A intersect D1. The proof needs actual selection there, for example the pointwise rule that F(x)=Uj(x) for at least one j with x in Gj at every x in G_A. An equivalent local-open branch rule also suffices.
2. **Adjacent equality.** The proof needs F=U1 on a nonempty open fluid collar near each relevant face point, or enough such open sets accumulating at every proposed contact. Equality of Dirichlet traces alone says only 0=0 and cannot replace this condition.

The following reconstruction assumes these intended precise meanings. Boundedness of H is not used in the local contradiction, but its connectedness and actual-domain status are essential.

## 1. Preliminary exact deductions

Suppose q belongs to closure(P) intersect Gamma1. Since Gamma_A is closed, q belongs to Gamma_A. Since P is in H, q belongs to closure(H), which is contained in both closures of G1 and G2. Therefore q cannot lie inside D2: it is either in G2 or on Gamma2. This exhausts the location cases; a buried point in the interior of D2 must not be introduced as a third case.

At each p in P, shrink its selected fluid collar to lie in H. The equality F=U1 there and F's zero Dirichlet trace imply U1(p)=0 by continuity. This is a trace consequence on the true domain G1, since p lies inside G1.

## 2. Parallel Gamma_A/Gamma1 tangent planes

Use a chart in which Gamma1 is z=f(s), its true exterior is z>f(s), and Gamma_A is z=g(s), with f(0)=g(0)=0 and Df(0)=Dg(0)=0. The projected part of P is an open set of s accumulating at 0. On it g(s)>f(s), since P lies in G1, and Re U1(s,g(s))=0.

Exact C033 Lemma A applies to Re U1 on the true exterior side of Gamma1. The physical plane asymptotic ensures that Re U1 is not identically zero on any open original exterior chart. The lemma excludes this accumulating open set, including finite-order critical contact and arbitrarily thin or flat projected sets. It does not require the outward normals of A and D1 to agree: only tangent-plane equality and the true exterior location of P enter the lemma.

Thus both parallel normal orientations are excluded. This is an old dependency, not a new result.

## 3. Transverse Gamma_A/Gamma1 with q in G2

Choose a sufficiently small smooth half-chart Q for G_A contained in G2. Transversality of Gamma_A and Gamma1 gives a nonempty open wedge Q intersect D1. The covering condition and available-branch selection force F=U2 on this wedge. Both F and U2 solve Helmholtz on the connected Q, so they agree throughout Q.

Choose p in P sufficiently close to q and a portion of its selected fluid collar lying in Q and H. There F=U1 and F=U2. Thus U1-U2 vanishes on a nonempty open subset of H. True-domain unique continuation on connected H contradicts the stipulated nonidentical branches.

The selected collars may shrink arbitrarily rapidly as p approaches q. No uniform collar width is needed: for any fixed small Q, take one p inside it and then a sufficiently small open collar about that p.

## 4. Transverse Gamma_A/Gamma1 with q on Gamma2

Write n_A,n1,n2 for the outward obstacle normals at q. First rule out n2=-n_A. Because n_A and n1 are nonparallel, there is a vector v with n_A dot v>0 and n1 dot v<0. If n2=-n_A then n2 dot v<0. Smooth defining-function expansions imply that q+tv belongs simultaneously to G_A, D1, and D2 for all sufficiently small t>0. This contradicts G_A subset G1 union G2. Only strict first-order signs are used.

There are two remaining possibilities.

* If n2=n_A, write the two exterior domains in common graph coordinates as z>f_A(s) and z>f_2(s). On a small cylinder their intersection is z>max(f_A,f_2), below a common top height, hence connected by vertical lifts and horizontal paths at that top height.
* If n2 and n_A are nonparallel, the two smooth defining functions, completed with one transverse coordinate, form a local coordinate system. Their exterior intersection is a positive quadrant times an interval in a sufficiently small coordinate box, hence connected.

In either case let Q be the resulting connected local G_A intersect G2 region. Transversality of Gamma_A and Gamma1 yields nonempty open G_A intersect D1 arbitrarily near q. The covering condition puts all of this wedge in G2, so some nonempty open wedge lies in Q. Available-branch selection gives F=U2 on it, and continuation gives F=U2 on all of Q.

Points of P approach q from inside G2. Select one sufficiently close to q; a small open piece of its selected fluid collar lies in Q and H. Again U1=F=U2 on that open piece, and continuation on H is the required contradiction.

This argument does not use equality of U1,U2 on H beforehand; it derives that forbidden equality. It does not assume the joint Gamma1/Gamma2 contact is exposed to the unbounded E. It does not apply the old exposed-contact angle theorem to a hidden contact.

## 5. Hostile attempts and outcomes

1. **Arbitrarily thin opposite-normal cusp in G_A intersect G2.** Such cusps can disconnect local common exterior for arbitrary tangent surfaces, so their connectivity cannot be assumed. Here opposite normals are specifically excluded by the cover and Gamma_A/Gamma1 transversality, using the strict sign vector above. This attack fails under the stated cover.
2. **Hidden Gamma1/Gamma2 contact, possibly opposite original normals.** The proof never requires those original normals to be nonparallel or uses an exposed-contact theorem for them. The relevant comparison is Gamma_A/Gamma2. The local-chart analysis still exhausts its possibilities. No counterexample found.
3. **Different components of local G_A intersect G2.** For the two surviving normal cases a specific connected chart is constructed, and both the U2-only wedge and one selected P collar enter that same chart. Merely naming the full intersection connected would have been insufficient; the max-graph/quadrant construction repairs this issue.
4. **P disconnected or shrinking collar widths.** Only a sequence of P points approaching q and one small open collar inside a fixed chart are needed. No connectedness of P or uniform radius is used.
5. **Critical U1 boundary zero.** Nonparallel contact uses only branch continuation. Parallel contact uses the exact C033 finite-order argument, not division by a normal derivative. Criticality does not defeat either case.
6. **Geometric covering without branch selection.** This is a real missing hypothesis if the frozen wording omits selection. A third actual field F on G_A is not forced to equal U2 merely because U2 is the only original field defined at a point. The theorem must restrict to an actual selected-field construction.
7. **Zero trace without adjacent field equality.** This is also a real missing hypothesis if omitted. A material face always has F=0; the argument needs actual equality with U1 on an open fluid set to derive a forbidden equality of the two original branches.
8. **Conclusion promoted to original uniqueness.** No such implication is justified. The theorem is conditional on a selected candidate A and the geometric cover, and it excludes only a specified kind of attachment. It neither supplies a candidate nor proves that arbitrary same-data pairs admit such a candidate.

## Audit status and remaining review

No geometric counterexample or unsupported implication was found in the reconstructed claim with the two explicit selection/collar hypotheses. This is a pre-proof audit assessment only. The next action is to read the exact frozen R4 statement and proof, bind their hashes, and verify that these precise hypotheses and every local case appear without strengthening the original pair assumptions.

First open arrow for this review: the exact frozen author statement/proof must match the complete reconstructed hypotheses and normal-case argument. The original problem remains unresolved regardless of this scoped result.
