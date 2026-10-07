# Complete new argument and dependency boundary

This proves precisely S(A)-(C). Appendix F supplies the complete exact old finite-order/contact proof carried in phase033/P and its elementary separation facts. It is supplied as proof text, not an old verdict. Its historical E denotes the unbounded accessible component; the adaptation to the explicitly given O is proved below, rather than substituting O silently into its theorem statement. No phase059/060 or old sphere calculation is needed. Ordinary divergence, smooth charts, analytic continuation for constant-coefficient Helmholtz and exterior smoothness/radiation are at their stated scopes, with explanations in Appendix F.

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

## 3. Boundedness forces a transverse edge

Suppose first T_O is empty, without presuming C1 regularity of boundary(O). For each connected original boundary component Sigma, Sigma intersect boundary(O) is closed. It is also relatively open. If a point is not on the other boundary, it cannot be in the interior of the other obstacle, because it is approached by O. A sufficiently small common exterior is then the connected exterior half-chart and lies in O. At a point on the other boundary, section2 gives coincident walls/sides and the same half-chart conclusion. Thus the intersection is either empty or all Sigma.

Every point of boundary(O) belongs to Gamma1 union Gamma2. Away from that union a point is either in the interior of an obstacle or in an open common-fluid component; neither can be a boundary point of a different open component. Consequently boundary(O) is a union of finitely many complete original boundary surfaces. If two selected surfaces meet, their point lies on boundary(O); section2 and the clopen coincidence argument make them the same complete surface. Count each once. Distinct selected surfaces are disjoint, so boundary(O) is a smooth compact boundary, with O locally on the exterior side of each selected original wall.

For completeness, the orientation here is essential. A connected compact embedded original boundary surface Sigma separates R3 into a bounded solid I_Sigma and its unbounded exterior. The complete elementary separation proof is in Appendix F. Since the original exterior Gj is connected and unbounded, it lies on the unbounded side. The bounded side can contain neither a point of Gj nor a boundary point of Dj (such a point would have an exterior half-chart there), so it is wholly in Dj and is a complete component of Dj. Thus the original normal nu_Sigma is precisely the outward normal of I_Sigma. Since O lies in both original exteriors, its normal on this selected surface is -nu_Sigma. This conclusion permits all original components and all bounded-side topologies; I_Sigma need not be a ball.

Apply the divergence theorem to bounded nonempty O and to each bounded solid I_Sigma, using the vector field x. It gives

3|O| = integral_boundary(O) x dot nu_O dS
       = -sum_selected_Sigma integral_Sigma x dot nu_Sigma dS
       = -3 sum_selected_Sigma |I_Sigma| < 0.

This contradicts |O|>0. The boundary is nonempty for a bounded nonempty open component. No connectedness of its boundary or maximal-solid deletion is needed for this flux contradiction. Distinct selected nested solids are in fact impossible: the inner surface would lie inside an original obstacle containing the outer solid, and could not be approached by O. This is a check, not an additional assumption of the divergence argument.

Therefore T_O is nonempty. At any q in T_O, the two local boundary faces supplied in section2 have distinct limiting tangent planes. A compact embedded C1 boundary for O would have a unique continuous tangent plane at q and along both approaching faces, a contradiction. This proves all of (A).

## 4. Actual reflection and complete Cauchy matching

Let r reflect across H={x dot nu=t0}, with d dot nu=0. Then r(x) dot d=x dot d, including the affine translation term, so p(r(x))=p(x) exactly. The field U composed with r on r(G_D) has zero whole boundary trace on r(D); its scattered part is outgoing because rigid isometries preserve the radiation condition. It is the actual same-unit-plane total field of r(D), by exterior Dirichlet uniqueness. A short proof of that uniqueness is the imaginary Green identity on the truncated connected exterior: zero whole boundary trace and outgoing radiation force zero far-field norm, the outgoing spherical expansion gives zero near infinity, and unique continuation gives zero throughout. This neither changes incidence nor declares the total field outgoing.

If P is a nonempty open planar patch contained in O, reflection sends O to itself: r(O) is another component of the reflection-invariant common exterior, and it intersects O at every point of P. The physical field is analytic in a full neighborhood of P. If U|P=0, set W=U+U composed with r. On P both W and its normal derivative vanish. If partial_nu U|P=0, use W=U-U composed with r; again both Cauchy traces vanish. In Cartesian coordinates normal to H, the PDE recursively gives partial_nu^(m+2)W=-(Delta_H+k^2)partial_nu^m W. All normal derivatives and tangential derivatives vanish on P; analyticity gives W=0 in a neighborhood, then on connected O. Thus the exceptional traces would give U=-(U composed with r) or U=U composed with r on O, respectively. Both are nonzero constant proportionality cases forbidden by (A) when boundary(O) is C1. This proves the nontriviality assertions in (B).

For constants a,b the exact seam equations against unchanged U are

(a+b-1)U|P=0,
(a-b-1)partial_nu U|P=0.

Each trace is nontrivial as a function on P, so a+b=1 and a-b=1; hence a=1,b=0. The normal derivative uses the SAME orientation on both sides; omitting it would introduce a surface distribution. If an artificial piecewise field has jumps, its Laplacian has the corresponding normal derivative layer and value/double layer. The proof has made both jumps zero where it discusses a valid seam and has never erased a physical wall source.

## 5. Transverse wall switching and its exact local hostile tests

Let Sigma1,Sigma2 be smooth walls meeting transversely at q. Suppose a proposed C1 surface S lies in their local union and contains relatively open patches of each accumulating at q. On an open patch in Sigmaj away from the intersection, the tangent plane of S equals that of Sigmaj. Taking sequences from the two patches to q and using continuity of the tangent planes of all three surfaces would force T_q S=T_q Sigma1=T_q Sigma2, impossible. Thus a borrowed-wall construction cannot round or switch this corner while retaining exactly those wall pieces.

For reflection across H the two wall normals at a rim point on H are nu_D and R nu_D, where R is the linear reflection. Write nu_D=t+a nu with t tangent to H. These normals are parallel exactly when either a=0 or t=0. In the first case they agree; in the second they are opposite. When the point is accessible from a proportional common-fluid component, section2 excludes the opposite case and propagates the agreeing case to whole common components. Otherwise, if both a and t are nonzero, their tangent planes differ and the switching obstruction applies. This is restricted to the stated wall assembly; it does not exclude a third smooth zero surface or an entire different component arrangement.

Finally Delta_(x,y)(xy)=0 and Delta_(x,y)(x^3 y-x y^3)=6xy-6xy=0. Multiplication by exp(ikz) makes each displayed u_even,u_odd solve (Delta+k^2)u=0. Both vanish on the whole local planes x=0 and y=0. Swapping x,y preserves xy and reverses x^2-y^2, giving the stated parity. These exact computations prove the local countertests in (C). Their incoming/radiation/bounded-obstacle conditions are not those of the original problem, so they are not asserted as physical counterexamples.

## 6. Downstream scope and first open original arrow

The smooth nonspherical-pocket escape proposed after the spherical test is now excluded by actual fixed-plane contact/nonflatness and full domain orientation, without an entire eigenfield continuation assumption. A remaining bounded proportional pocket would have transverse rational-angle closed edges. Such edges defeat a direct smooth switch between the two inherited walls, while local PDE models show parity itself is not locally impossible there. The missing original input is still an actual same-plane global field with all complete smooth boundary and seam conditions, or a different argument covering arbitrary original competing obstacles. No such field or full-class exclusion is produced here. The new statement is a standalone physical compatibility theorem, not a terminal original solution.
