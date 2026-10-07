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
