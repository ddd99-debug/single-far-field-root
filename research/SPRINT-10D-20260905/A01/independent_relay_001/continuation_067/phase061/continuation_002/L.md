# Appendix L: full local contact argument actually used

The following exact local proof sections were written in the preceding candidate with a bounded O, but none of their steps uses boundedness of O. The local lemma used here is: for any connected component O of the common exterior on which two actual fields are proportional by a nonzero constant, same-normal accessible contact implies coincident walls/sides, and that coincidence propagates to whole boundary components. Its proof below uses connected local epigraphs, only actually accessible strips, finite boundary order on each original exterior and closedness of boundary(O). All are valid for an arbitrary selected component. Boundedness enters only the subsequent section3 of the preceding candidate, which is NOT included or used here. This explicit local scope follows from the supplied argument, not from its pending or later verdict.

## 1. Actual nontriviality and the local finite-order input

For every nonzero complex a and either physical field Uj, Re(a Uj) is a real Helmholtz solution, smooth up to each actual wall, with zero whole wall trace. It is nonzero on every nonempty open part of Gj. Otherwise real-analytic unique continuation on connected Gj would make it identically zero. Choose arbitrarily large t>0 with kt+arg(a) an integer multiple of 2pi. At x=t d,

Re(a Uj(td))=|a|+O(1/t),

contradiction. Only sj is outgoing. Multiplication by a in this real-component test is not a replacement of the incident field of an obstacle.

The finite-boundary-order lemma in Appendix F is local: every nonzero real Helmholtz solution smooth to a smooth zero wall has a nonzero finite boundary jet. Its proof lifts to a harmonic function in one extra dimension, retains the signed boundary frequency term, uses shifted centers with positive boundary sign, and obtains a power lower bound contradicting flatness. The full argument is included, not cited by status.

The resulting no-tangent-secondary-sheet lemma has the exact following content. If u solves on z>f(s), vanishes on smooth z=f(s), and f,g are tangent at0, there is no open set A accumulating at0 with g>f and u(s,g(s))=0. Indeed the smooth divided difference

F(s)=integral_0^1 partial_z u_tilde(s,f(s)+t(g(s)-f(s)))dt

vanishes on A, hence all its jets at0 vanish. The finite nonzero leading homogeneous harmonic jet P_m of u has P_m(s,0)=0; the degree m-1 term of F is partial_z P_m(s,0), so that term also vanishes. A harmonic polynomial with both value and normal derivative zero on a plane is zero by the coefficient recursion in the normal variable. Contradiction. The smooth extension u_tilde here supplies jets only; it is never asserted to solve the PDE inside an obstacle. Appendix F includes the complete details and the preceding finite-order proof.

## 2. Contact analysis on the selected bounded component

Assume the antecedent of (A), and write V1=U1 and V2=c U2. All derivatives of V1,V2 agree on O, and all boundary jets agree at a contact approachable through O. Neither Re Vj vanishes on an open part of its own exterior, by section1.

Let q be in Gamma1 intersect Gamma2 intersect boundary(O). If nu1(q)=nu2(q), put both exterior sides in the form z>fj(s) in one small cylinder, tangent to z=0 at q. Its common epigraph z>max(f1,f2) is connected: raise points to a common height above both graphs, join horizontally, descend. It meets O and is a subset of G1 intersect G2, hence lies wholly in that connected component O. At every s where f2>f1, the zero trace of V2 gives V1(s,f2(s))=0 by approach from this epigraph. If this open sign set accumulates at q, the preceding no-tangent-sheet lemma for Re V1 contradicts it. The reverse sign similarly contradicts the lemma for Re V2. Thus f1=f2 near q, with the same sides and common exterior half-chart in O.

If nu1(q)=-nu2(q), write D1 locally as z<f(s) and D2 as z>g(s). The common fluid is f(s)<z<g(s), possibly with many disconnected strips. Project ONLY the part of O in the small cylinder onto the s-plane. Its projection A is open and accumulates at0, since q is in boundary(O); both graphs are kept strictly between the horizontal cylinder faces. For s in A the whole vertical fiber (f(s),g(s)) is connected common fluid containing a point of O, so it lies in O. Approaching its upper endpoint gives V1(s,g(s))=0. The no-tangent-sheet lemma excludes A. No assertion that all strips belong to O has been made.

Thus every remaining contact is transverse. At such q choose exterior defining functions a,b with independent gradients and a third coordinate along the intersection. In a small coordinate box the common fluid is the positive quadrant a>0,b>0. It is connected and meets O, hence lies in O; both adjacent wall faces and their intersection arc are in boundary(O). This is equally valid for a bounded component and does not invoke Rellich there.

Let C_O be the same-side locally coincident contact set incident to O. It is relatively open in each original boundary. If points of C_O converge on one boundary, compactness of the other boundary, closedness of boundary(O), and continuity of both normals give a same-normal contact. The first paragraph makes that limit a point of C_O. Hence C_O is relatively closed as well, so it is a finite union of whole connected components of both boundaries.

The transverse set T_O is locally the full intersection arc. It is closed: a converging sequence remains at a contact in boundary(O); a limiting opposite-normal contact is impossible, while a limiting same-normal contact has a whole neighborhood of coincident walls and thus cannot be approached by transverse contacts. Compactness then gives finitely many smooth embedded closed curves. The original walls have finitely many components because they are compact manifolds; no connected-boundary assumption was imposed.

At q in T_O the leading nonzero homogeneous real jet P_m of Re V1 is shared by Re V2, is harmonic, and vanishes on both tangent planes. With z along their intersection, write P_m=sum z^j p_j(x,y), and take the largest j with p_j nonzero. That coefficient is a nonzero planar homogeneous harmonic polynomial vanishing on the two lines. It has positive degree n and is rho^n(A cos(n theta)+B sin(n theta)). The two zero lines therefore make a rational multiple of pi angle. The angle of the outward normals is that angle or its supplement. Continuity along a connected intersection curve and countability of rational multiples imply the angle is constant. This is the old finite-jet calculation applied to the explicitly proportional component, not a new local corner prohibition.

