# Physical ambiguity forces trapped phase circulation and incident-current reversal

Fix k>0 and d in S^2. For every bounded one-sided C-infinity open obstacle D in R^3 with connected exterior G_D=R^3\closure(D), let U_D=exp(ik x dot d)+u_D^s be its coefficient-one sound-soft total field: (Delta+k^2)U_D=0 in G_D, U_D=0 on the whole boundary, and u_D^s outgoing. Write T_D={x in G_D:U_D(x) != 0}, rho=|U_D|, and j_D=Im(conjugate(U_D) grad U_D).

1. For every bounded connected component Omega of T_D, there is a piecewise C-infinity closed curve gamma in Omega such that

       (1/(2 pi)) integral_gamma Im(dU_D/U_D) is a nonzero integer.

   In particular the phase has no globally single-valued continuous real lift on Omega; Omega is not simply connected. No boundedness assumption on a putative lift, and no regularity assumption on partial Omega, is needed.

2. The zero extension j_Omega=1_Omega j_D is compactly supported and divergence-free in the sense of distributions on R^3. For every real smooth phi on R^3,

       integral_Omega j_D dot grad phi = 0.

   In particular integral_Omega j_D=0. The scalar j_D dot d takes strictly positive and strictly negative values on nonempty open subsets of Omega. The signed incident-direction flux through every plane x dot d=t is zero, with the current extended by zero outside Omega. For all but at most countably many t in the open interval {x dot d:x in Omega}, that plane has both strictly positive and strictly negative current values within Omega.

3. Suppose D and H are two obstacles in this original class with the same full complex far field for this fixed k,d, and E is the unbounded component of G_D intersect G_H. If H is not contained in D, at least one bounded component Omega of T_D is wholly excluded from E, meets H\closure(D), and satisfies conclusions 1 and 2. Consequently every distinct same-data pair has such a circulation and reversal obstruction in at least one orientation. These conclusions permit crossing boundaries and bounded common-exterior pockets.

4. If D is strictly contained in H and their full complex far fields agree, every nonempty connected component A of H\closure(D) contains a bounded component Omega of T_D with the above nonzero phase period and current reversal. In this nested case the loop lies wholly in A. If a same-data family contains a member D whose bounded nonzero components all have zero phase periods (in particular, if all such components are simply connected), then D contains every member of the family; at most one member of the family can have that property. This does not assert that this member is the only obstacle in the family.

This is an unconditional necessary condition on ambiguity in the complete original physical class, not the original uniqueness theorem or a distinct physical same-data pair. It makes no assertion that the required circulation or incident-current reversal is impossible for physical scattering.
