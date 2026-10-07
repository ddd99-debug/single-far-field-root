from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
s=r'''# Further actual critical-edge test

Author derivation after req2b submission. NOT part of either submitted request and NOT covered by their verdicts. It is retained as a possible next physical test; the original goal is unresolved.

Use precisely the actual infinite homogeneous family, K, E and O_i from S2b, if its hypotheses were to hold. For any i and any point y in the relative boundary of O_i in boundary(K), the following local conclusions follow directly from the physical fields:

 y belongs to boundary(D_j) for every j;
 U_j(y)=0 and grad U_j(y)=0 for every j;
 all one-sided exterior Taylor jets of all U_j agree at y.

Proof. Every O_j is relatively open and disjoint from O_i. A relative boundary point y of O_i cannot belong to any O_j, including i. Since y is on boundary(K), this means y is not in G_j, hence is in closure(D_j). It cannot be an interior point of D_j, since every neighborhood of y meets E, which is outside closure(D_j). Thus y is on every boundary(D_j). The zero values follow from the physical trace condition.

All fields agree on E. Their derivatives of every finite order are continuous up to their individual C-infinity boundaries, so approaching y through E identifies their exterior derivative jets at y. In particular their gradients agree; call the common complex gradient g. If g were nonzero, fix the index i whose opening has y on its edge. The Dirichlet boundary condition implies g=a nu_i(y) for a nonzero complex number a. In exterior normal coordinates of D_i,

 U_i(s,n)=n A_i(s,n),  n>=0,
 A_i(s,n)=integral_0^1 partial_n U_i(s,theta n) dtheta.

Here A_i is continuous and A_i(y,0)=a!=0, so A_i has no zero in a sufficiently small one-sided collar about y. Hence U_i has no zero at ANY exterior point of D_i sufficiently near y. But points of O_i are exterior to D_i, have U_i=0 by actual common-wall equality, and approach y. Contradiction. Thus g=0. This proves the stated local edge condition without assuming analytic obstacle boundaries or a noncritical nodal graph.

Actual repair tested. One might try to use normal displacement eta=-residual/partial_nu U along the hull opening edges. This expression is undefined at the just-identified common critical set. A coupled repair would have to handle the complete vanishing trace and its higher jets there. The common Taylor jets do not automatically give a common analytic field across all walls: the fields are known on their different real exteriors; their bounded intersections can have separate components and cusp contacts. The C-infinity Taylor series at a boundary point has not been proved convergent. No boundary continuation theorem across that actual configuration has been established here.

The possible presence of a relatively open-and-closed opening is not ignored: such an opening has no relative edge, and this lemma asserts nothing for it. I have NOT inferred, without an additional topological argument, that all shrinking openings have edge points accumulating at one specified point. The finite-area and macroscopic-cavity conclusions in S2b do not need that extra inference.

First open physical implication for the retained finiteness route: exclude or exactly realize the actual same-plane family with fixed pairwise filled hull, matching exterior Cauchy data, shrinking disjoint openings and macroscopic common-exterior cavities. The present local critical-edge identity does not settle that implication. Even finiteness of the full fiber would leave original uniqueness versus a distinct exact pair.
'''
(p/'EDGE.md').write_bytes(s.encode('utf-8'))
print('EDGE.md saved; requests unchanged; author-only scope explicit.')
