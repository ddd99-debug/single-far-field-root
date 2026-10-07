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


# Appendix F: exact carrying old contact proof and separation argument

The following source excerpts are copied verbatim at the decoded-text level, including historical E notation and historical scope. Only newline representation is normalized to LF in this new submission. Their application to O is proved in the new core. Source: phase_033/P.md. No verifier verdict is a dependency.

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




## 2. Elementary separation facts in the stated smooth class

We first give the separation facts used, in order not to hide a connected-boundary assumption. A connected compact embedded smooth two-sided surface Sigma in R3 separates its complement into exactly two connected components, one bounded I_Sigma and one unbounded. Here is the usual path proof in this setting. A tubular neighborhood has two connected collars because Sigma is connected. Every complement component joins one of these collars: join a point to Sigma and stop at its first crossing, using a piecewise smooth transverse path. Such transverse paths have finitely many crossings, since their intersections are a compact zero-dimensional manifold. The unbounded component joins a collar in the same way. Thus there are at most two components. The two collars cannot be joined in the complement. Otherwise closing such a path by a short transverse normal segment would give a closed curve with an odd intersection number with Sigma. A spanning disk in R3, perturbed smoothly relative to its transverse boundary, has inverse image of Sigma a compact one-dimensional manifold whose boundary is those crossings; its boundary has even cardinality. This is a contradiction. The elementary perturbation can be made transverse by arbitrarily small finite smooth chart perturbations; all maps here are C-infinity, so the ordinary regular-value argument applies. Outside a ball containing Sigma the complement is connected, so precisely one of the two components is unbounded. This proves the needed smooth separation assertion, including connectedness of the bounded side. It is the standard Jordan separation argument, not a statement that the bounded side is a ball.

Now let D be any original admissible obstacle and Sigma a connected component of its boundary. Its compact boundary has finitely many components because components of a manifold are open and compactness supplies a finite subcover. The unbounded connected G_D avoids Sigma, hence lies on its unbounded side. Therefore the bounded side I_Sigma has no point of G_D. Nor can it contain any boundary point of D: a one-sided boundary chart at such a point has an exterior half-neighborhood in G_D inside I_Sigma, a contradiction. Thus I_Sigma is contained in D. It is a complete connected component of D, since any path in D from it to the other side would cross Sigma, which is disjoint from D. Conversely every component of D has a boundary component, and the preceding argument identifies it with that bounded side. Consequently EACH connected component of D has one connected boundary and connected exterior, as a DERIVED fact; D and its full boundary may have arbitrarily many permitted finite components. Distinct component closures of the same D are disjoint: a common boundary point would have a connected local interior half-chart belonging to both components. Compactness makes their mutual distances positive.

We also need a finite-union fact. If I_1,...,I_r are bounded smooth connected solids of this kind with mutually disjoint closures, their union has connected exterior. To see this, join any exterior point to a far point by a piecewise smooth path transverse to all boundaries. Whenever the path enters a solid, replace that portion by a path in its connected exterior collar. The collars can be chosen mutually disjoint because there are finitely many positively separated solids. There are only finitely many crossing intervals. The replaced path lies entirely in the complement of all closures. The common far exterior is connected, which proves the assertion. The same proof applies to any subunion. No estimate or uniform geometry hypothesis is involved.



# Main scoped statement

# Bounded proportional physical pockets and reflection seams

First fix k>0 and d in S2, and p(x)=exp(ik x dot d), with coefficient exactly one. For j=1,2 let Dj be a bounded open one-sided C-infinity obstacle in R3 with connected exterior Gj=R3 minus closure(Dj), with all permitted components/topologies allowed. Let Uj=p+sj be its actual sound-soft total field: (Delta+k^2)Uj=0 in Gj, Uj=0 on the WHOLE boundary Gammaj, and sj outgoing.

(A) Let O be a nonempty bounded connected component of G1 intersect G2. If U1=c U2 on O for a constant c in C minus {0}, define T_O to be the points of Gamma1 intersect Gamma2 intersect boundary(O) at which the two outward obstacle normals are not parallel. Then T_O is nonempty and is a finite disjoint union of smooth embedded closed curves. On each curve arccos(nu1 dot nu2) is a constant rational multiple of pi in (0,pi). At every other contact in boundary(O), the walls and obstacle sides agree locally; the coincident contact set is a union of whole connected boundary components of both obstacles. In particular, boundary(O) cannot be a compact embedded C1 boundary (with O locally on one side). Proportionality on O is an explicit hypothesis; equality of the far fields on the unbounded common exterior is NOT used or asserted to imply it.

(B) Let D be one such original-admissible obstacle with actual field U. Let r be reflection across any affine plane H with normal nu satisfying d dot nu=0, so p composed with r=p exactly. Let O be a bounded connected component of G_D intersect r(G_D), and suppose its whole boundary is compact C1. On every nonempty relatively open patch P of H contained in O, neither U|P nor partial_nu U|P vanishes identically. Consequently constants a,b in C can make aU+b(U composed with r) match both the value and the same-oriented normal derivative of U across P only when a=1,b=0. This excludes the constant two-copy even/odd seam exception in EVERY such smooth bounded pocket, not only spherical pockets.

(C) The following limitation and exact geometric obstruction accompany (A)-(B). At a transverse contact q of two smooth walls, a C1 surface contained locally in their union cannot switch between open patches of the two walls while both accumulate at q: their tangent planes differ. In particular a cut-and-reflect boundary made from opposite wall pieces across H cannot be C1 at a rim point where nu_D and its reflected normal are nonparallel. If the two reflected obstacle normals are opposite and the rim is accessible from a component on which U and U composed with r are proportional, that contact is impossible by (A)'s local argument. If they agree, the same local argument propagates the wall coincidence to whole components.

Local PDE alone does not exclude transverse parity: u_even(x,y,z)=xy exp(ikz) and u_odd(x,y,z)=xy(x^2-y^2) exp(ikz), with local solids x<0 and y<0 and reflection r(x,y,z)=(y,x,z), solve Helmholtz, vanish on both local faces, and have the indicated parity. These are expressly local auxiliary models, NOT bounded original obstacles or unit-plane outgoing physical fields. They demonstrate only why the C1/whole-component argument cannot be replaced by a local corner prohibition.

Scope: no original full-class uniqueness or same-data counterpair is asserted. No fields are continued through solids, no common source is deleted, no path from an isolated pair is assumed, and the actual incident plane is unchanged. The finite-order/contact and separation foundations are reused from the complete supplied phase033 proof. The new use is on an explicitly proportional BOUNDED accessible component, its global volume contradiction, and the exact reflection-seam application. No worldwide novelty claim is made.
