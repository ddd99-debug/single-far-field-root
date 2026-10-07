# Author-side check of the lead's stronger common-background-control direction

This is a bounded mathematical check requested by the lead, not independent final audit or an additional selected theorem in this packet.

Suppose a nonempty active rough chamber Omega_j has a real Dirichlet eigenspace of dimension m, and all corrected fields below restrict to it with complete zero trace. If a real common-background normal velocity can absorb a ball forcing at each of N distinct centers z_l with U(z_l)!=0, form the associated corrected outgoing Green fields w_l. They have distinct nonzero point poles in the actual connected G_j, outside the chamber. Their restrictions are complex linearly independent: an interior zero combination continues to the punctured exterior and its separate poles force every coefficient zero.

The spaces span_C{w_l}, its complex conjugate, and span_C{U,conjugate U} are jointly independent. Any relation continues outside all sources. Plane-versus-decay first forces the two original plane coefficients zero. The remaining outgoing/incoming equality forces both sides zero outside a sphere; source poles then remove the individual coefficients. Hence 2N+2<=m.

Two necessary limitations were sent to the lead:
1. The finite count MUST restrict to U(z)!=0. At any nodal center, first-order forcing b(z)=0 automatically and the zero velocity repairs that first order. Nodal centers need not form a finite set. The auxiliary exact test in check.py records this logical issue without asserting a nodal geometry for the original plane problem.
2. A weakly convergent sequence of normalized smooth controls bounded in H^s need not have a smooth limit. A compact-control argument must define the linear response on REAL H^s controls and prove the same finite-rank obstruction for that class. The source-continuation proof survives this extension, since only the proper zero traces, finite energy and interior analyticity are used.

With s high enough for H^s(surface)->C^1, a bounded normal-graph extension gives a uniformly C2 pulled-back variational operator, and the exact source-ball solve has a uniform quadratic remainder. If ||h_n||_Hs<=M a_n and exact repairs existed, weak compactness and compactness of the smoothing far-field derivative A_C would imply b(z) belongs to range_Hs A_C. At a center outside that range this is impossible. Thus any putative exact repair sequence approaching zero would have ||h_n||_Hs/a_n -> infinity. This does not exclude sqrt(a) or another superlinear-cost path; the exact polynomial countertest explains why.

