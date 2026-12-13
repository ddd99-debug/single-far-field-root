# A length-zero bound on nonanalytic points supported by balls, with a uniform collar of test centers

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take the smooth projective hyperbolic reference \(A\) of degree at least three in the appended uniform counting proof, with smooth characteristic complete intersection and the same conditions at infinity. There exists an open neighborhood \(D\supset\bar A\) depending only on \(A\), independent of all positive frequencies and directions, with the following property. For **every** experiment and **every smooth original rival** \(B\) giving that same complete one-plane datum, including with arbitrary topology and hidden common fluid, the set
\[
 \left\{y\in\partial B:\ 
 \begin{array}{l}
 \partial B\text{ has no real analytic germ at }y,\ \text{and}\\
 |y-c|=\max_{\bar B}|z-c|\ \text{for some }c\in D
 \end{array}\right\}
\]
has zero one-dimensional Hausdorff measure. The maximum notation means \(\max_{z\in\bar B}|z-c|\).

In particular the pair count of (D1) in the appendix applies, with one uniform bound, to **smooth** rivals whose wall, off a set of length zero, is at each point either analytic or supported by an enclosing ball centered in \(D\). The center may vary from point to point, and the eligible family need not have quantitative analytic bounds. Thus this includes smooth bodies given by intersections of closed balls with centers in a fixed compact subset of \(D\), taking the open interior with the original hypotheses. It also includes smooth rivals analytic off a closed set of length zero without any ball requirement. The assertion is a restriction on where a hypothetical nonanalytic rival can branch away from another wall. It does not exclude rivals with unsupported nonanalytic curves or patches, or prove uniqueness even among the counted class.

## Proof

### A collar of centers

Use the notation \(R(c)\) and \(K\) of the appended sphere proofs for any one experiment, keeping its dependence on the experiment implicit. We need three preliminary facts.

1. \(K\Subset A\) is the intersection of all limiting balls, and also \(K\subset\operatorname{conv}\bar B\), since all balls containing \(\bar B\) give upper bounds for the radii. A point separated from the compact convex hull is missed by some containing ball, by approximating a strictly separating plane on a bounded set by sphere boundaries.
2. There is a constant \(\delta>0\) such that \(R(c)\ge\delta\) on \(\bar A\) **simultaneously for all experiments**. Indeed the appended finite-profile proof gives finitely many continuous profiles on \(\bar A\). None has a zero. Such a zero would force \(K\) to be a singleton. In that event the real failure point at almost every center in \(A\) would be the same fixed point. This is impossible by the polar argument in the section on a useful sphere of the counting proof: on the irreducible characteristic curve only finitely many tangent planes contain a fixed real point, and almost every center has a forbidden line reaching a characteristic contact, while finitely many directions cost a null set of centers. This proves the positive bound and also that \(K\) has at least two points for every experiment.
3. For \(c\) sufficiently close to \(\bar A\), uniformly over real unit vectors \(u\), **every nonreal finite zero** of \(P(c+t u,1)\) has \(|t|<\delta/4\). To prove this, suppose \(c_j\to c_0\in\bar A\), \(u_j\to u_0\) unit, and take failing roots, passing to a projective limit in the complex \(t\)-line. At \(c_0\in\partial A\) no real line through it is contained in the surface: otherwise a real segment would belong to the wall by smoothness, contradicting compactness by continuation along the line. Equivalently the line would be in the connected real component which is the wall. At an interior center noncontainment is immediate. The limiting binary form \(P(v c_0+t u_0,v)\) is therefore nonzero. All its projective roots are real, by hyperbolicity for interior centers and continuity on approaching the boundary. **Each projective root other than \(t=0\) in the affine chart \(v=1\) is simple, including a possible root at infinity**. Indeed at a multiple root with \(t\ne0\) the projective derivative in the line direction vanishes, and a real variation of \(u_0\) has nonzero first derivative in the polynomial at that point. In detail \(P_X\ne0\) by affine smoothness and Euler's identity at a finite root, and by smoothness of the top plane curve at infinity. In the finite chart multiplicity gives \(P_X\cdot u_0=0\), and at infinity this equality follows by Euler. Thus a tangential variation of \(u_0\) on the real unit sphere gives the nonzero derivative. All nearby direction polynomials at the **fixed** \(c_0\) have only real projective roots by the same limiting argument. This contradicts multiplicity, by the signed perturbation and root rescaling proof of the appended profile theorem, using \(v/t\) at infinity. A sequence of conjugate nonreal pairs at distance at least \(\delta/4\) must have a limiting real root of multiplicity at least two away from zero, now impossible.

Take \(D=\{c:\operatorname{dist}(c,\bar A)<\epsilon\}\) small enough for fact 3 and with \(\epsilon<\delta/4\). It is semialgebraic. By the Lipschitz radius estimate \(R(c)>3\delta/4\) there.

### Real curves of failure for this enlarged set of centers

We check explicitly why the sphere and curve arguments still work throughout \(D\). At almost every center choose \(R=R(c)\), real failure \(y=c+Rn\), and singular direction \(v\). We have \(y\in K\Subset A\), so the ray from \(y\) out along \(n\) hits the wall at \(c+hn\), \(h>R\), transversely, since the material is convex and \(y\) is interior. The segment \(R\le a<h\) in the notation of the plane proof lies inside \(A\) even if \(c\) is outside. At any planar point with \(|a|=|b|>R\) the displacement from \(c\) is a complex multiple of a unit real vector with multiplier of modulus \(|a|\). By fact 3 it can be a root only at a real planar point. The root starting at the wall thus stays in \(|b|>|a|\) on the detoured path inside the material section, \(|a|>R\), with strict inequality also at the endpoint by the same estimate. At equality with modulus \(R\) the estimate still applies. The normal dot product needed for the starting derivative is positive since \(y\) is interior. Hence the full planar zero trace and singular contact arguments in the appendices apply. The finite exceptional projective directions and locally discrete exceptions of the tangency charts are disposed of as before. In particular the same fixed-point exclusion holds. Propositions 393–395 apply at almost every such center and the failure expansion precludes smooth continuation on any outward open cone.

For precision about exceptional centers, the radius \(R|_D\) is semialgebraic and on a dense open semialgebraic part of \(D\) the analytic map
\[
                         c\longmapsto Y(c)=c-R(c)\nabla R(c)
\]
has image of dimension at most one. Here and below \(Y(c)\) denotes a point map, distinct from the arclength notation in Proposition 393. These statements follow by the appended finite-profile argument **with \(D\) as the center set**, for which the needed changes are exactly the planar access check above. In detail, the plane through \(y\) with spatial normal \(n+iv\) belongs to the fixed algebraic image of the characteristic curve. For almost every center the envelope relation (2) of that argument holds, by the rank test on the normal parametrization of \(K\), which did not assume an interior center. Thus \(y\) is in a fixed compact semialgebraic locus of dimension at most one in \(\bar A\). The arc critical-value and countably many one-sided endpoints argument, using finite plane directions at a fixed point here, puts \(R\) almost everywhere on a finite list of semialgebraic distance graphs. Semialgebraic decomposition and continuity on \(D\) give the claimed analytic open cells. On them the image assertion follows by density. These operations use the same \(K\) over **all** centers, without intersecting only balls with centers in \(D\).

Let \(Y_*\) be the closure of the image of these open cells. This is compact, semialgebraic and of dimension at most one, and \(Y_*\subset K\). Proposition 388 gives the inclusion on the cells, and continuity of \(R\) and compactness give
\[
                    R(c)=\max_{x\in Y_*}|x-c|\qquad(c\in D).        \tag{1}
\]
An almost-every-center assertion cannot on its own be applied to centers prescribed by the unknown wall. We use the dimension and regularity of this particular image.

### From centers to exposed wall points

For a full-measure set of the open-cell centers just chosen, \(Y(c)\) **cannot be on a supporting plane of** \(\bar B\) at a wall point \(Y(c)\in\partial B\). In fact let \(\nu\) be its unit supporting outward normal. Then \(\nu\ne-n\), as \(K\subset\operatorname{conv}\bar B\) has another point, and every such point \(z\ne y\) satisfies \(n\cdot(z-y)\le-|z-y|^2/(2R)\). There is an open cone of displacements having positive dot products with both \(n\) and \(\nu\). The resulting rays from \(y\) apart from their origins lie in the true fluid of \(B\) outside the limiting ball all the way to infinity. Hence the continued datum on this cone is smooth up to \(y\) from \(B\), contradicting Proposition 395. This uses its conclusion on any outward open cone: if necessary the real power representation continues from the original sector to the given directions by following a smaller positive-radius hemisphere with \(n\) dot product strictly positive, avoiding the real edge since its tangent is perpendicular to \(n\).

The subset of \(Y_*\) consisting of such supported wall points has zero length. To see this precisely, restrict the analytic open cells further to their open maximal-rank parts, splitting into connected cells first. The image closures are unchanged by density. The image of the rank-zero parts is finite by semialgebraicity. On each rank-one chart the image is locally a smooth embedded arc and in smooth local coordinates the map is projection onto one variable followed by an embedding. A positive-length subset there would have a positive-volume inverse image on a product subchart by Fubini, contradicting the preceding conclusion. Use countably many relatively compact charts. Supported wall points form a closed set by compactness and the supporting inequalities. Finally the closure of the semialgebraic image of dimension at most one adds only finitely many points, by the strict frontier dimension inequality. This proves the length assertion.

At any point \(y\) supported by a containing ball centered at \(c\in D\), if \(|y-c|>R(c)\), the wall is analytic there. Indeed locally the true fluid is accessible outside that limiting ball, starting with the outward radial ray. Its boundary lies in the zero set of a nonzero real analytic component of the continued total. A smooth graph contained in that analytic zero is analytic, even at a vanishing gradient. For instance choose a vertical direction transverse to the graph on which the leading nonzero homogeneous term does not vanish, apply Weierstrass preparation and then the smooth-root proof given below. If instead \(|y-c|=R(c)\), move the center a little in the direction from \(y\) to \(c\), keeping it in \(D\). The radius needed to contain \(\bar B\) increases by precisely the displacement size, and \(y\) is now the unique farthest point of **the old containing ball** about the new center, by strict equality in the triangle inequality. To conclude \(y\in Y_*\) one must ensure the new radius is still the measured radius. If \(y\) has no analytic germ, strict inequality for the new center is impossible by the argument just given. Thus equality persists and (1), with \(Y_*\subset K\) in the old closed ball, forces \(y\in Y_*\). Such a point has a supporting plane of \(\bar B\) by the original ball, so the length-zero conclusion applies.

For the smooth-root argument the one-variable restriction in any horizontal direction has a smooth root of the monic polynomial with analytic coefficients. Convergent Puiseux parametrization on the two half intervals and smoothness give the ordinary Taylor series on both with agreement. Distinct branches are separated on sufficiently short punctured half intervals after removal of repetitions. For joint convergence, homogeneous Taylor terms \(H_j\) satisfy \(|H_j(1,t)|\le M^{j+1}\) for all \(j\) on an interval of slopes by Baire applied to the closed sets for integer \(M\). Polynomial interpolation at \(j+1\) equally spaced nodes on a fixed closed subinterval gives exponential bounds on all coefficients (denominators have magnitude \((a/j)^j l!(j-l)!\) for interval length \(a\), and numerator coefficient sums are at most exponential). Thus the joint series converges, and represents the graph by analytic identity along each line, since the same one-variable argument works at every base point.

### Counting consequence

In the stated smooth class every matching wall is analytic outside a relatively closed set of length zero. Two such connected walls agreeing on a patch agree globally. Indeed in the first wall remove the union of both bad sets, leaving a connected dense surface. For connectedness, in any small coordinate disk a closed length-zero set cannot block polygonal paths: from each of two points of its complement almost every ray misses the set by local Lipschitz angular projection away from its vertex. A common intermediate point in a convex disk can thus be chosen. Chain disks along ordinary paths in the wall with overlaps still meeting the complement. Local agreement on the remaining surface is open and closed by real analytic identity in wall charts and closedness of the second wall. Taking closure and using connectedness of the second wall gives equality, and the bounded material is determined. Thus one can apply precisely the patch-determined counting argument of the appendix, restricting the class to walls analytic off sets of length zero. The first part has placed every matched wall covered by the statement in that fixed class. For an intersection of the indicated closed balls, every wall point has a supporting ball with center in the same compact set: take a sequence of slack distances tending to zero (otherwise the point is interior), and extract a limiting center and radius. This proves all claims.

### Appended dependencies

The first excerpt gives the finite-profile proof. Only its geometric envelope and finite list calculations, and the conclusion on interior centers, are needed. For the smooth reference here its planar input follows directly from the subsequent regular polynomial proof. The rest gives the counting proof with the single-experiment branching and parameter arguments.



# Finite variation of the measured continuation radius over all frequencies and plane directions for every hyperbolic solid

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let an original solid \(B\) be a bounded component of \(\{x: Q(x,1)\ne0\}\) for a homogeneous real polynomial hyperbolic in a direction \((o,1),\ o\in B\). There is no condition on its complex singularities or degree. For every \(k>0,\ d\in S^2\), let \(R_{k,d}(c)\) be the infimum of radii of closed balls about \(c\) outside which the outgoing germ fixed by this one complete column has a single-valued real Helmholtz continuation.

There is a **finite list independent of both \(k,d\)** of nonempty compact semialgebraic sets \(Y_j\) in \(\bar B\) of real dimension at most one such that for each experiment there is one index with
\[
                        R_{k,d}(c)=\max_{y\in Y_j}|c-y|
                                \qquad(c\in B).                      \tag{1}
\]
The same representation holds by continuity on \(\bar B\). One can take each retained \(Y_j\) compactly inside \(B\). Each \(Y_j\) is the closure of actual extreme points of the limiting compact for a corresponding experiment in the sense specified below. In particular only finitely many different functions \(R_{k,d}|_B\) are possible, all semialgebraic. This allows arbitrary positive frequencies, not just a compact band. The result does not assert which index occurs, a formula outside \(\bar B\), or uniqueness among general CB bodies.

## Proof

### Geometry of the possible planes

We use the proofs appended below, with their local notation. In particular we use the ball exterior and null ruling arguments of Propositions 386–389, and the planar continuation construction. We explain how to perform it **without any other reference body** or degree comparison. In the appended preliminary reduction concerning the rival polynomial only the single body \(B\) is required for analyticity of its smooth real wall and extraction of the irreducible real equation. Use that equation from now on. The hyperbolicity cone argument and (2) of the appended regular theorem apply inside \(B\). The true layer has nonzero scattered field and the compact intersection \(K\) of all closed limiting balls is nonempty and strictly inside \(B\) by the analytic continuation and convexity argument there. The current experiment is fixed temporarily. Starting at a point on the sphere of failure for center \(c\), the true wall in the outward radial direction is accessible on the real exterior of this ball exactly as in the appended argument. We never require the whole limiting ball to lie inside \(B\).

Use almost every \(c\in B\). As in Proposition 388 take \(R=R_{k,d}(c)>0\), a failure \(y=c+Rn\in K\), and a forbidden ruling direction \(m=n+i v\), with \(n,v\) real orthonormal. Consider the plane \([m:p]\) with \(p=-m\cdot y\). We claim that these planes lie in a **fixed finite union of algebraic curves** in the projective dual space, independent of the experiment. We may drop any finite number of projective directions since each only admits \(n\) on one real great circle, as justified in Proposition 389.

* First form the generic highest coefficient \(B_0(m,m\cdot Z)\) of \(Q(Z+b m,1)\) on null directions, by the harmonic decomposition calculation in the appended preliminary reduction. It is a nonzero homogeneous polynomial on the cone of plane coordinates \((m,-m\cdot Z)\), in the sense that it does not vanish identically on this cone. Include the projective curve of its vanishing there. If the plane in question lies on it, no access along that ruling is needed.
* If the coefficient is nonzero at \((m,-p)\), the planar argument of the appendices applies with \(B\) alone. In particular its leading coefficient in the plane parameter \(b\) is nonzero at the terminal \(a=R\). No comparison with another curve of planes is needed here. The real-root barrier, the initial analytic real graph, the detours around discriminant and leading-coefficient zeros, and the forbidden transverse trace give a tangency on \(Q=0\) on the required portion of the ruling. Proposition 389 removes the noncharacteristic ordinary tangencies and point strata at null cost for centers. At a regular contact the tangent plane is exactly \([m:p]\). Include the closures of the Gauss images of the affine regular characteristic locus of \(Q=0\), of dimension at most one since a real regular patch is noncharacteristic. At an ordinary point \(Z\) of a singular curve the tangent to that curve is annihilated by \(m\). Include the closures of the images \([m:-m\cdot Z]\) on the incidences of the projective null directions with those smooth affine curve points. There are at most two directions over each such point, so again these have dimension at most one.

All sets here have only finitely many algebraic components. Discard point components and curves with constant spatial direction at null cost. Thus for almost every center as above the plane belongs to one of the remaining curves \(L\). On each, away from finitely many directions we have smooth holomorphic charts \([m:p(m)]\) locally over the conic, by normalization and nonconstant projection. We allow all local branches and use homogeneous lifts of the offset when rescaling \(m\).

### The envelope condition also at missing roots at infinity

For almost every \(c\) and every plane so obtained, the second relation holds as well as the first:
\[
                           m\cdot y+p=0,\qquad m'\cdot y+p'=0,         \tag{2}
\]
where prime means a derivative in a local coordinate of the projective null direction. This is essential for the first case in the previous list; a single plane equation by itself does not give a curve of possible real failures.

We detail the rank calculation. Use the Lipschitz normal charts and density points of (389.3)–(389.4). Thus \(y=Y(n)\) and \(D=Y'(n)\) on the indicated full-measure subset of normals, \(D u\perp n\), \(u\cdot D u\ge |D u|^2/R\). Vary the orthonormal frame by
\[
  \delta n=\alpha v+\beta e,\quad \delta v=-\alpha n+\gamma e,
              \quad e=n\times v,\quad
  \delta m=-i\alpha m+(\beta+i\gamma)e .
\]
The differential of the first equation with the lifted offset is
\[
                    i\,v\cdot D(\alpha v+\beta e)
                              +\Lambda(\beta+i\gamma).                \tag{3}
\]
Indeed the rescaling term cancels by the first equation, and \(\Lambda\) is the differential of \(m\cdot y+p\) along \(e\) at fixed \(y\), so \(\Lambda=0\) is the second equation in (2). The vector \(e\) spans the projective tangent over the complex numbers. If \(\Lambda\ne0\) the real rank is two, with nonzero circle derivative at fixed \(n\). Set \(\beta=1\) and choose \(\alpha\) to kill the term involving \(D\). If \(v\cdot Dv=0\), the inequality gives \(Dv=0\), then \(v\cdot De=0\) by testing \(v+t e\) for small real \(t\) of either sign. Thus this choice is always possible, and varying \(\gamma\) gives an independent image. As in the detailed projection argument of Proposition 389, eliminate the circle variable by one real equation **before** inserting \(Y(n)\), using \(n,y\) as independent variables. After substitution the other equation is Lipschitz with nonzero differential there, so has a null set of such zeros by the density theorem. Countably many charts and the Lipschitz passage from normals and radii to centers give the assertion even with existential choice of the ruling. This argument applies also if a plane lies on more than one of the listed curves, after removing finitely many exceptional directions.

### A semialgebraic locus of real points

For each \(L\) take the affine complex locus swept by the lines (2) over its ordinary variable-direction part, and its algebraic closure. This is algebraic incidence with a curve, since the derivative relation is the tangent-space relation on the curve. In particular the closure has complex dimension at most two. Each line has direction \(m\), because \(m,m'\) are independent and both orthogonal to \(m\). At any ordinary image point of rank two the conormal is \(m\): differentiate the first incidence in the line and parameter directions using the second. Thus on each dimension-two image closure its smooth tangent planes have null conormal by algebraic identity. The rank assertion follows also by using a rational chart on an open part of the family of lines over the curve and the generic rank theorem in characteristic zero. One may work in local lifts on the normalization over the ordinary set.

Its real points have real semialgebraic dimension at most one. Indeed the complex singular locus has dimension at most one. At a smooth point a real surface of dimension two would supply two independent real vectors in the tangent plane, so its conormal would be proportional to a real vector and could not be null. Here a nonzero complex conormal proportional to a real one has nonzero bilinear square. The real locus of any complex algebraic curve has dimension at most one by the same tangent-dimension argument on its regular part and finiteness of singular points. Taking the finite union and intersecting with \(\bar B\) gives a fixed compact semialgebraic set \(Y\) of real dimension at most one. Almost every \(c\in B\) has a maximizing \(y\in Y\cap K\): the failure used above belongs to this set and has distance \(R(c)\), while every point of \(K\) has distance at most \(R(c)\).

### Finite choices, including at exceptional centers

Use a finite semialgebraic stratification of \(Y\) into smooth real analytic arcs and points. We use the standard real semialgebraic cell decomposition and quantifier elimination theorems. For any fixed \(c\), list the distances to point strata and the critical values of distance squared on each arc, taking nonnegative square roots for the list. These are semialgebraic data in \(c\), and the list at each \(c\) is finite, since the critical set on each arc is semialgebraic with finitely many connected components and the function is constant on each connected component. A maximizer among points of the closed subset \(Y\cap K\) on an arc which is accumulated there need not be stationary if it is an endpoint of that subset. We give the argument retaining those endpoints.

On an embedded regular arc, points of a subset which are not accumulation points from **both** sides form an at most countable set: one-sided gaps are detected by rational subintervals on that side, with the point an endpoint of a complementary interval for a relatively closed subset. Add also the finitely many point strata. For a fixed \(y\) in this countable set, any curve of planes in (2) gives only finitely many directions through \(y\) unless the entire curve lies in the set of planes through \(y\). This is the intersection of a projective curve with a hyperplane. The former case occurs for a null set of centers by the normal parametrization for each fixed direction. In the latter case add \(y\) to the original fixed list of points, without consulting \(K\): for each \(L\) there is at most one real point common to all its planes as its directions are Zariski dense in the conic and span three-space. Include all such points in \(\bar B\) in the distance list. This step includes conical envelopes. For the remaining maximizing points on arcs, two-sided accumulation along that arc in \(K\) gives ordinary criticality by the first derivative test along sequences. Thus almost everywhere \(R(c)\) belongs to this fixed semialgebraic finite-valued list. This argument imposes no definability of \(K\).

Decompose the open parameter set \(B\) of centers into finitely many semialgebraic cells on which the distinct listed values have continuous ordered graphs, by cell decomposition. On each full-dimensional cell the continuous \(R(c)\) is one of these functions throughout, by density from the almost-everywhere conclusion and closedness of a finite union of continuous graphs over that cell. It must be a single choice there by connectedness and strict ordering. The full-dimensional cells are dense, so by continuity only finitely many functions \(R|_B\) occur, each semialgebraic by closure of the selected graphs. A given experiment uses the same full-dimensional cells even though the null sets in the argument could depend on that experiment.

For each attained profile take the closure of the points
\[
                    c-R(c)\nabla R(c),\qquad c\in B,\quad R(c)>0,
                  \quad R\text{ differentiable at }c .
\]
By Proposition 388 these are the unique failures at their centers and belong to \(K\). To ensure the dimension conclusion one can use just the open dense set of differentiability on the analytic full-dimensional cells (refine the semialgebraic decomposition to analytic cells). On that set the map is continuous and therefore takes values in \(Y\) by the almost-everywhere assertion and closedness. In fact it suffices to define \(Y_j\) using **only** those cells and positive radii; the resulting closure is semialgebraic, nonempty, and contained in \(Y\cap K\Subset B\). The distance maximum equals \(R\) on these dense cells and then on all \(\bar B\) by continuity. Each of the points before closure maximizes the distance on \(K\) and is extreme by strict convexity of squared distance. If all differentiability points are used, the same closure results: along a sequence of the indicated cell points approaching any differentiability point of positive radius, each subsequential limit is a maximizing point there by compactness. Such a maximizer is unique by differentiating the supporting inequality \(R(c')\ge |c'-y|\) at equality. This proves (1) and all assertions.

### Appended polynomial and exterior arguments

The first excerpt gives the preliminary reduction and planar access for a possibly singular polynomial. The reference-side notation and the degree test there are for the earlier pair theorem only. In the proof above we take the leading-coefficient vanishing locus as a separate curve of planes, and use the access argument at all other directions. No degree test or regular comparison body is needed for this use.



### Auxiliary reduction on the rival side

The cone argument in the appendix makes \(B\) convex and gives the real-root property (2) at every point of \(B\). Its smooth wall is real analytic even in the presence of polynomial multiplicities. We give details. Near each point take it as a smooth graph in the normal coordinate \(w\) over the real tangent plane. The restriction of \(Q\) to the normal line is a nonzero polynomial, since this line enters \(B\). On a sufficiently small base disk a fixed coefficient of the polynomial in \(w\) is nonzero. Along every real line in the base disk the smooth graph is therefore analytic. Indeed at an arbitrary point on the line the bounded roots have convergent one-variable Puiseux expansions on either side, by the plane curve Puiseux theorem after discarding repetitions. A continuous selection chooses one such expansion on a sufficiently short one-sided interval since distinct branches cannot keep crossing there. Smoothness removes all nonintegral powers and fixes the same Taylor expansion on both sides. To see joint analyticity, the homogeneous Taylor polynomials \(H_j\) of the graph at the origin have \(|H_j(e)|\le M^{j+1}\) for all \(j\) in each real direction \(e\), with some direction-dependent integer \(M\). By Baire there is an open arc with one bound. After a linear rotation, homogeneity gives such an exponential bound for the one-variable polynomials \(H_j(1,t)\) on a fixed nonempty real interval. The Chebyshev expansion on that interval bounds their coefficients exponentially (the Chebyshev polynomials obey a fixed three-term recurrence after rescaling). Thus the Taylor series converges in a disk, and equals the graph there by analytic identity on each radial segment.

On this connected analytic wall at least one complex irreducible homogeneous factor vanishes identically by analytic identity. Its conjugate must be proportional to it, since otherwise two different surfaces contain the same complexified open wall patch. Take a real scaling and now denote this factor by \(Q\), with degree \(s\le r\). Hyperbolicity is inherited by factors and the component is unchanged, since the original wall is contained in its zero set and \(B\) remains connected and disjoint from the zero set. Necessarily \(s\ge2\). A bounded convex body with an analytic wall contains no straight open wall segment, by continuation along the line and compactness. The singular locus of the complex surface has dimension at most one. Avoid, in choosing the common centers \(c\) of the appendix, the finitely many real affine planes which contain a nonlinear affine curve component of that singular locus. Each nonlinear curve lies in at most one plane. The limiting compact set is strictly interior to both bodies by the same wall continuation argument as in the appendix.

For almost every common \(c\) use a failure \(y=c+Rn\) with a forbidden direction \(m=n+i v\) as in (3) of the appendix. Exclude also finitely many projective null directions as needed below. The argument for \(A\) is unchanged and gives
\[
                           [m:-m\cdot y]\in L.                         \tag{10}
\]
These values range over infinitely many directions even after the exclusions.

We explain why the leading coefficient for a line parallel to \(m\) on the second surface cannot prevent reaching the line. For a general null \(m\), expand \(Q(Z+b m,1)\) in \(b\). Its highest generically nonzero coefficient has the form
\[
                              B(m,m\cdot Z)
\]
where \(B(m,t)\) is polynomial of degree at most \(s\) in \(t\) and is not identically zero for general \(m\). To see this decompose the affine polynomial into a finite sum of \((Z^2)^l H_j(Z)\) with \(H_j\) homogeneous harmonic of degree \(j\), by homogeneous harmonic decomposition. Combine like terms. A term has highest coefficient \((2m\cdot Z)^l H_j(m)\) at \(b^{l+j}\). For the largest \(l+j\) occurring, different terms have different \(l\), and a nonzero harmonic homogeneous polynomial does not vanish identically on the null cone (it would be divisible by \(Z^2\), contrary to the direct harmonic decomposition). This proves the claim, including its covariance under rescaling \(m\). For a general \(m\) at most \(s\) offsets are lost, whereas \(N>s\) in (9). Consequently the exceptional values on the irreducible curve \(L\) are finite: the vanishing equation is homogeneous in the plane coordinates with the sign of the offset reversed, and cannot hold identically. Thus we may and do assume the coefficient is nonzero at (10).

Use \(a,b\) of the planar continuation in the appendix on side \(B\). The leading coefficient in \(b\) is now possibly variable, but is nonzero at \(a=R\), by the preceding paragraph with the constant scaling of \(b\) taken into account. Along the inward ray near \(a=b=h\) the real analytic wall germ itself has a simple implicit graph in \(b\), by the same real normal calculation as before. This holds for the analytic graph equation of the wall regardless of the multiplicity of \(Q\) there. The graph is a zero trace of the reached total. Along the graph the spatial gradient of \(Q\) cannot vanish identically in this plane. Otherwise the real arc of the planar wall section would be in the singular locus, forcing a nonlinear singular curve in the chosen real plane, which was excluded. At neighboring ordinary points the gradient of \(Q\) is proportional to the local wall conormal, since the analytic wall complexification is contained in its surface. Hence on the planar graph the \(b\)-root is simple for \(Q\) except possibly at isolated parameters near the starting point. Start slightly inside with such a simple root. Avoid also the finitely many zeros of the leading coefficient on the remaining path. Real-rootedness gives the same modulus barrier (4) in the appendix. The continuation has a finite limit, since the leading coefficient is nonzero at \(R\). Just as in the appendix this gives a nontransverse contact in (3). Proposition 389 applies to the reduced irreducible surface \(Q=0\), which has a regular real wall patch. Thus the contact point \(Z\) either is regular with spatial normal proportional to \(m\), or belongs to a singular curve whose tangent there is perpendicular to \(m\). In the latter alternative one may take the curve at an ordinary point: the finite point strata are excluded as in the incidence argument of Proposition 389. In either case \(m\cdot Z=m\cdot y\).





# A uniform bound for all analytic walls matching on any one wavevector curve, including smaller walls

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a reference \(A\) in the open polynomial class of the appended identification theorem. More explicitly, it is a bounded nonvanishing component of a real homogeneous hyperbolic polynomial \(P(X,T)\) in the slice \(T=1\), with a hyperbolicity direction in that component, degree \(r\ge3\), smooth complex projective surface, smooth top plane curve transverse to \(X^2=0\), and smooth projective complete intersection \(C_P=\{P=0,\ P_X^2=0\}\) with the two-equation Jacobian of rank two there. The appended proof gives nonempty open classes in all these degrees.

Fix any compact positive frequency band and any semialgebraic family of semialgebraic subsets of wavevector space of dimension at most one per fiber. There is a **single finite upper bound**, depending on these choices and \(A\), for the following number for **each** member \(C\) of the family:
\[
 \#\{(p,B):p=kd\in C,\ k\text{ in the band},\
 B\ne A\text{ an original solid with real analytic wall},\
                       F_B(\cdot;d)=F_A(\cdot;d)\text{ at }k\}.
                                                               \tag{D1}
\]
This counts bodies, as located in the original coordinates, and not just wavevectors. For example there is one bound for all lines and circles. It includes every strictly smaller analytic rival. There is no algebraic, curvature, topology, common chart, size or quantitative analyticity restriction on \(B\). There is no claim that the bound is zero, or that this identifies an arbitrary smooth obstacle at a prescribed wavevector.

The reason for an analytic-wall hypothesis on \(B\) is specific. The proof uses only one patch near its farthest point. That patch determines an entire connected analytic wall. The argument also works if all eligible rivals are in a class where coincidence of two walls on any relatively open patch implies equality of the bodies, since all the exposed patches tested below are analytic even for smooth rivals, as detailed below.

## Proof

We append the arguments used for the profile, for finite local branching at a real curve, and for algebraic families of waves. The \(+\) and \(-\) labels in the profile theorem mark distance roots. The two families in the wavevector argument are instead the physical total and its reflected conjugate on real physical parameters. Only the positive real determination from the end is used to select a real patch.

### A useful sphere, with a finite covering near its failure

Write \(R_e(c)\) as in the profile theorem. Choose one generic experiment \(e_*\) testing all continuation paths of the full family in the last appendix. This also tests the conjugate family on real paths by reflection. By that path theorem it has the simultaneous maximum radius at every center. Write \(R(c)=R_{e_*}(c)\). Only finitely many physical wavevectors in the band can have any smaller radius on \(\bar A\) by the appended profile theorem. Call them exceptional for the profile. First we make a geometric construction for \(e_*\). The **individual** construction applies also to any single other experiment with its own radii.

For almost every \(c\in A\) the radius is positive, there is a unique real failure \(y=c+Rn\), and the field has analytic continuation through all other points of the sphere. At each singular direction \(v\) at \(y\) the planar access from the real wall in the appended polynomial argument gives an analytic zero contact on the exterior portion of the line. It works for every such \(v\) by the exclusions of Proposition 389, including the finitely many directions with vanishing top coefficient. Here singular means failure of ambient continuation on the lifted portion, equivalent to failure at every point on that lift by Proposition 387. The polynomial is smooth and the tangent plane obtained is a characteristic tangent plane belonging to the Gauss image of \(C_P\). All choices are covered by the almost-every-center assertions of Propositions 389–391.

We justify that the countable exceptional **locations** in Proposition 393 can be excluded. For each fixed real \(y'\) only finitely many points of \(C_P\) have tangent plane through \(y'\). Otherwise the irreducible complete intersection curve (connected and smooth as in the polynomial appendix) would be contained in the polar hypersurface
\[
                        y'\cdot P_X+P_T=0 .
\]
A form of degree \(r-1\) vanishing on this reduced complete intersection must be zero. Indeed its two ideal generators have degrees \(r,2r-2\), or use the Koszul sequence given in the appendix twisted by \(r-1\) and vanishing of intermediate cohomology of line bundles on projective three-space. Identical vanishing would make \(P\) independent of one coordinate in a linear frame, giving a singular vertex in degree at least two. Hence each fixed \(y'\) costs only finitely many projective directions and thus a null set of centers by Proposition 389. This argument also applies to the countable collection of all point exceptions.

Consequently Proposition 393 gives a real analytic arclength curve \(Y(s)\) through \(y\), and at most two opposite singular directions. We can and do take
\[
                    n\cdot Y''(0)<-1/R.                             \tag{D2}
\]
Indeed there are countably many fixed real curve charts in that proof. For each, if equality holds, the center is obtained from the arc parameter and a unit normal direction by \(c=Y+ n/(n\cdot Y'')\). The image has zero three-dimensional measure by countable smooth charts away from a zero denominator. This proves the strict choice.

Use the real analytic normal frame of (393.2), namely
\[
 X=Y(s)+uN(s)+wV(s),\quad a=u+iw,\quad b=u-iw ,
\]
with \(N(0)=n\). On a real sector pointing outward the actual total has the representation of Propositions 394–395, analytic after taking fractional powers of \(a\) and \(b\) separately. In particular for an integer \(q\) divisible by the at most two cover degrees, the substitution
\[
                         a=\zeta^q,\qquad b=\bar\zeta^q             \tag{D3}
\]
gives a real analytic function on a full neighborhood of \((\Re\zeta,\Im\zeta,s)=(0,0,0)\). Positive roots on the outward ray specify the reading. In a small real coordinate box the entire strict exterior of the sphere is covered by this reading using \(-\pi<\arg a<\pi\). In fact the signed squared radius excess at \(u=w=0\) is strictly negative for small \(s\ne0\) by (D2). Its derivative in \(u\) is strictly positive. Thus the strict exterior misses \(w=0,u\le0\), and in a smaller neighborhood its points connect in the exterior within the chart to the outward sector by first increasing \(u\), then moving \(w,s\) to zero. Analytic identity gives the asserted agreement.

### Joint analyticity at the chosen sphere

For the choice \(e_*\) the construction gives charts jointly real analytic also in **all** wavevectors in the band. We supply the details because common continuation on strict exteriors alone would not give uniformity as a smaller rival approaches this sphere.

On ordinary real exterior charts and through nonfailure points this follows from the all-path theorem in the appendix, using local analytic \(k=|p|>0\), \(d=p/k\) and removing the nonzero scalar pole multiplier there. Likewise on the two complex sphere lifts in Proposition 387, at points of the strict outside and through every nonsingular rim point used for \(e_*\), it follows by the path theorem. Paths to the old-side germs are described in Proposition 391. The physical fields for other parameters agree with their respective sphere determinations there, by initial agreement and continuation. In particular at every singular direction of \(e_*\) each physical parameter has the same **reached root graph with zero trace** near its contact: the planar continuation of the real wall uses only the geometry and the common strict outside. There is no need that all these parameters have singularities.

In the proof of Proposition 390 choose that contact chart and graph once. The power-cover solution is jointly holomorphic with the physical parameters complexified locally. Indeed the initial data for (390.2) sit strictly on the old side and are jointly holomorphic, with the graph identity valid by analytic identity from real parameters. The coefficients are holomorphic also in the parameters. On a small compact parameter polydisk the coefficient bounds in that proof hold uniformly by the boundedness of \(k\), and the initial bound is taken after fixing the small geometric scales. The same convergent majorant thus gives joint convergence by normal convergence on smaller disks. The power-series splitting in Proposition 394 is a finite average followed by subtraction and is valid even for zero fractional part. Its iterated integral bound uses just a uniform bound for holomorphic coefficients and data on compact subcharts. The fixed finite path and the old-side propagation of Proposition 387 similarly use uniform bounds on \(k\) and fixed smaller initial charts, with the step sizes from its displayed estimate. Thus there are jointly holomorphic fractional terms near the real curve. Subtracting them, the disk reconstruction of Proposition 395 uses finitely many holomorphic neighborhoods on the compact disk and the fixed integral (387.2). At ordinary rim points use the all-path continuations for \(e_*\) already noted, at the other one or two use the continued differences. The integrands for the remainder are jointly holomorphic in a common spatial neighborhood of evaluation and a small parameter polydisk by the finite cover. This gives joint analyticity of the ordinary part too. Cover the compact band by finitely many parameter charts and shrink the spatial box as necessary. This proves the joint claim including at \(\zeta=0\). In taking the single cover (D3) use the contact graph degrees, allowing vanishing coefficients at special experiments.

### Capturing one open patch of every rival

All matched bodies lie in a common large ball. On the real free end the reference totals are nonzero uniformly in the band by the uniform \(O(1/|x|)\) estimate, from the combined layers and compactness. An outermost point of a proposed body beyond this ball is accessible from farther out, and the reference total there would have to vanish by Rellich uniqueness and the wall condition.

For a matching experiment \(e\) without profile exception set \(h=\max_{\bar B}|x-c|\). Then \(h\ge R\). Equality is impossible by Proposition 395. If the entire body were in that limiting ball, the actual total for \(B\) on the whole strict exterior would be the continued field. At \(y\) it would be smooth up to the boundary or regular, impossible by the fractional expansion for **this** experiment if it has that expansion. To be precise, for an analytic \(B\) one needs no expansion: analytic extension in its full collar gives \(h>R\) immediately, as enclosing a slightly eroded body still suffices. For a smooth \(B\) we give the argument without choosing the center generically anew. Since \(R_e=R\) as functions on the open material, differentiability at our chosen center gives the same unique failure \(y\) by Proposition 388. We take such a differentiability center throughout. The representation (D3) is valid for the whole family. Some noninteger term must be present for \(e\), since otherwise the ordinary part continues through \(y\). The last argument in Proposition 395 therefore excludes smooth agreement on the outward sector.

A point of \(\partial B\) at distance \(h>R\) and a relatively open patch about it are accessible on the physical side outside the ball of radius \(R\) from the end. Indeed approach along the outward radial ray from the maximizing point, then use a small one-sided wall chart. On this patch the ball continuation vanishes. It is an analytic patch even for smooth \(B\), at least after passing to a smaller open patch: the gradient is nonzero somewhere, for otherwise both Cauchy data vanish on an open smooth patch and extension by zero across it gives a weak solution zero on one side, impossible by unique continuation. A real or imaginary component with nonzero gradient gives an analytic surface by the implicit theorem and the wall occupies an open part of it.

The whole bounded shell \(R<|x-c|<M\) needed here, enlarging the uniform outer bound \(M\) about \(c\), is handled by finitely many open coordinate domains on which the physical continued total is given by jointly restricted real analytic functions. Near \(y\) take (D3) with \(|\arg\zeta|<\pi/q\) and \(\zeta\ne0\), restricting also to the strict exterior. The power map is a diffeomorphism there onto its image. The sector and all these restrictions are globally subanalytic, using small boxes with closures inside the real analytic domains. Away from \(y\) use compactness including the rest of the inner sphere. Products with finitely many parameter boxes suffice by compactness, or take finitely many common smaller spatial boxes with the functions defined piecewise in parameter, agreeing on overlaps. Hence, writing \(Z_p\) for the real zero set **in this open shell**, the family \((p,x):x\in Z_p\) is globally subanalytic. Only these real sets enter the counting below.

### Uniform counting

For each \(p\) take the part of \(Z_p\) where at least one of the two real gradients is nonzero and \(Z_p\) is locally the full zero surface of that component. This is a definable condition using a ball and quantification, and gives a real analytic two-manifold with uniformly finitely many connected components. A patch as above meets this part in an open subset. We use standard cell decomposition and uniform finiteness in the o-minimal structure of restricted analytic functions, see Coste, *An Introduction to O-minimal Geometry*, Theorems 3.9 and 3.12, https://arxiv.org/pdf/2611.32426 . For connected **analytic** rival walls each connected component here accounts for at most one possible rival: a real analytic connected surface sharing an open patch with a closed analytic wall is contained in it by propagation in local analytic defining charts. Two compact connected analytic walls sharing an open patch agree by the same argument, and the bounded side is determined. Thus there is a uniform finite bound for the number of analytic rivals per such \(p\).

For clarity about the extension to classes determined by a patch, for a merely smooth member the connected component of a regular zero surface still propagates in that wall **as long as it stays regular in the shell**. Indeed the set of points of local agreement is open there. At a limit point of agreement the wall is closed, and locally its fluid side is connected inside the shell, meeting points of agreement. Take agreement including accessibility of that local fluid from the end in the fluid outside the limiting ball. This condition starts at the farthest patch. In a sufficiently small wall box about the limit point the fluid side connects to those accessible points, so remains accessible. The trace therefore vanishes on the wall patch in the box, and regularity of the zero sheet gives local agreement. This proves closedness in the component. When using a **different** parameter's zero set to count such walls below, this propagation would require further care. We give the additional argument there.

For a fixed \(p_0\) in the band define the test on \(p\)
\[
                            \dim_{\mathbb R}(Z_p\setminus Z_{p_0})\ge2 .
                                                                    \tag{D4}
\]
This too is definable, for example by nonempty interior of a projection onto two coordinate axes. On a nonconstant connected real analytic semialgebraic arc of wavevectors in the band, take \(p_0\) anywhere on that arc. The test is true at only finitely many \(p\) of the arc. Indeed the arc lies on an algebraic curve, and the joint wavevector argument in the appendix gives stationarity of every real zero surface outside a countable set on this arc. One can omit finitely many singular and ramification values and work on a connected lifted normalization with \(k>0\) on the arc, or restrict to a subarc first and continue identities along the real analytic arc. Here are the details for that application. On countably many ordinary spatial charts in the strict exterior the normalized complex parameter family is obtained by continuation along real exterior paths after pole clearing. The path lemma in the wavevector proof gives this for all complex curve parameters since **every** physical wave on the arc has continuation along these paths, so an experiment off its polar exception can be used. The opposite family continues by reflection on real paths at the physical parameters and the same lemma. The common-hypersurface exclusion and spatial resultant argument in that proof therefore apply on these charts. They yield stationarity there apart from a countable union of discrete tests. Any regular real two-dimensional zero patch then vanishes for all parameters of the arc, by analytic identity along the arc. If (D4) holds, the difference contains a real two-dimensional smooth open piece of a surface by subanalytic stratification, since the total is not identically zero. It even has a regular subpiece by the zero Cauchy data argument. Hence the true set of the test on this arc is countable and definable, thus finite.

There is a uniform bound for these finite counts when the member \(C\) varies. Intersect first with the compact band. Split the semialgebraic family by cylindrical semialgebraic decomposition with family parameters first, into uniformly finitely many points and open analytic semialgebraic arcs in the fibers. For the latter one can use analytic cells of semialgebraic decomposition (Nash cell decomposition), or split further into the regular implicit branches of the defining polynomials. Each arc is parameterized by one free coordinate. The test including \(p_0\) as an additional parameter restricted to this same fiber arc is one definable family with finite fibers, so uniform finiteness applies. For all its true points and the isolated points use the per-parameter count already proved, setting aside the finitely many profile exceptions.

On the rest of one such arc every qualifying patch for \(B\) in \(Z_p\) lies also in \(Z_{p_0}\): a point outside would give an open subpatch outside, contradicting failure of (D4). Again it has an open piece in the regular part used for counting at \(p_0\) by the Cauchy data argument, this time for the \(p_0\) field. The uniform component bound now gives a uniform finite list of analytic walls for the **whole remaining arc**. For the stated more general patch-determined class, let \(S\) be a connected component of this regular part at \(p_0\). If it shares an accessible patch with a candidate \(B\) at \(p\), the trace of the \(p\) field vanishes on the whole of \(S\) by analytic identity. To propagate the accessible agreement, take a limit point in \(S\) as before. Local fluid connectivity and accessibility put the local smooth wall patch in \(Z_p\). Since (D4) fails, this local wall is also contained in \(Z_{p_0}\), so regularity at **\(p_0\)** gives agreement across the limit point. Thus \(S\) lies on every such candidate, proving the same list bound.

Each fixed \(B\ne A\) in the list accounts for at most the number of Dirichlet eigenvalues, counted with multiplicity up to \(k_+^2\), in the fixed large enclosing ball, where \(k_+\) is the upper band endpoint. Indeed fix the unbounded component of the joint fluid and remove its closure from either own fluid. At least one difference is nonempty, since otherwise each own fluid is contained in the closure of the other, implying equality by smooth one-sidedness. Choose a nonempty connected component of such a difference. It is bounded in the enclosing ball. The corresponding own total is zero on its boundary, by the physical wall and agreement from the unbounded component. It is a Dirichlet eigenfunction there, including for rough differences: cut it off near zero modulus, obtaining compactly supported \(H^1\) functions with gradients bounded by a constant times the original gradient, and pass to the limit by dominated convergence (the interior zero set has measure zero). It is nonzero by continuation in its own connected fluid. At fixed frequency distinct incident directions give independent functions by continuation there and independence of the planes modulo decay. Compactness of the zero extension embedding and domain monotonicity give the asserted bound by the ball. This counts all wavevectors in the band for this candidate and does not require that an unobserved joint chamber be connected to infinity.

Finally for each of the finitely many profile exceptions use the individual construction with its own generic sphere and finite covering. The same argument gives a single subanalytic \(Z_p\) on that shell and hence finitely many rivals there by the per-parameter count. Adding these finitely many numbers, independently of \(C\), completes (D1).

### Proofs used

The first appendix contains the profile proof, the polynomial proof and Propositions 386–390. The next gives the single-experiment real-curve argument of Propositions 391, 393–395. Proposition 392 is an example and unused. The final appendix gives the joint parameter and path arguments.



# Rigidity and a locally finite spectrum for the exterior continuation radii of a real-zero surface

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be such a solid which is a bounded component of \(P(x,1)\ne0\), for a real homogeneous polynomial \(P(X,T)\) hyperbolic in a direction \((o,1)\) with \(o\in A\). Suppose the **affine complex** surface \(P(x,1)=0\) is smooth with nonvanishing gradient there, and \(P(X,0)\) is not identically zero on the spatial null cone \(X^2=0\). These hypotheses do not require smoothness of the curve of characteristic tangencies. Write \(R_e(c)\) for the infimum radius about \(c\) admitting single-valued real continuation of the scattered solution on the strict exterior, measured from a single experiment \(e=(k,d)\).

* On \(\bar A\) all experiments have the **same** profile \(R_e\) except possibly a set finite on \(0<k\le L\) for every \(L<\infty\), counting all frequency-direction pairs together. The common profile is the pointwise maximum. If the only compact connected component of \(P(x,1)=0\) in real space is \(\partial A\), there is **no exception**, at any frequency or direction. In particular the latter conclusion holds in degrees two and three under these hypotheses.
* More precisely, on the real exterior of \(A\) set \(U_e^+=U_A\). Write \(U_e^-\) for the plane plus the scattered part obtained by reversing the distance square root in the exterior layer of \(A\). This changes \(e^{ikr}/r\) to \(-e^{-ikr}/r\) and uses the same density. Define \(J_e\) to be the set of all pairs of another compact connected real component and a sign on which the corresponding total vanishes identically. Then
\[
               J_e\subseteq J_f\quad\Longrightarrow\quad
               R_e(c)\ge R_f(c)\qquad (c\in\bar A).
\]
Every such component is a complete smooth nested wall enclosing \(A\). A positive sign gives an actual CB collision at that experiment. A negative sign is a separate necessary alternative which does not by itself give a physical collision.

The distinction between a compact component and just an extra local real branch is important. In the proof, every additional root carrying a zero is forced out to a real wall. Loss to complex infinity is impossible for the prescribed plane. The conclusions concern profiles restricted to centers in the given solid and say nothing about identifying all possible smooth competitors from those profiles.

## Proof

### Two exterior determinations

For a smooth density \(\psi\) solving the exterior combined equation on the true wall use
\[
 s^+=(D_k-iS_k)\psi,\qquad s^-=-(D_{-k}-iS_{-k})\psi,\qquad
 (\tfrac12 I+K_k-iV_k)\psi=-p|_{\partial A},\qquad p=e^{ikd\cdot x}.
\]
Here \(D\) uses the derivative at the source along the outward normal, \(S\) is the single layer, \(K,V\) are the corresponding principal or continuous boundary operators. We use the classical layer jump formulas and smooth boundary potential theory, see e.g. Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, §§2.5–2.6, https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf . The two volume potentials in this display are evaluated in the fluid. Put \(U^\pm=p+s^\pm\). In particular \(s^\pm=O(|x|^{-1})\) at real infinity. A useful identity is that
\[
                              s^++s^-
\]
is entire in space. Indeed the difference of the kernels is proportional to \(\sin(kr)/r\), entire in \(r^2\), and similarly for its source derivative.

Use the appended exterior arguments of Propositions 386–389. At a real point exterior to a limiting ball, the negative determination of the scattered solution from the spherical representation is its entire sum with the positive determination minus that positive determination. The entire sum is the same as for the true layer above. To check the latter equality, choose a real point sufficiently far out and use a loop changing the distance square root. In a real orthonormal two-plane use the coordinates \(a,b\) below, both initially equal to a large positive number \(M\). Keep \(a=M\) and wind \(b=M\exp(i t)\) once for \(0\le t\le 2\pi\). The minimum distance of the characteristic circle from \(c\) is \(M\), beyond both the wall and the representing sphere. Both representations agree initially as holomorphic germs, and both distance roots change sign since the squared distance at \(c\) is \(ab\). Thus the sums agree as entire functions by identity. This proves independence from the choice of valid layer. At any real exterior point accessible from infinity in the physical fluid outside the limiting ball, both determinations are consequently the indicated \(U^\pm\), including their analytic germs.

### Real branches

By the hyperbolicity cone theorem as used in the appended proof, \(A\) is convex and every real line through any \(c\in A\) meets the complex affine surface only at real affine points, when the line is complexified. Every intersection with a real radial line is simple. Indeed at a multiple zero along the line, some transverse derivative of the polynomial is nonzero by affine smoothness. Perturb the line direction keeping \(c\) fixed, using that the root is away from \(c\). If its multiplicity is \(l\ge2\), a small real perturbation of signed size \(\pm\epsilon^l\) with line variable displaced by \(\epsilon z\), after dividing by \(\epsilon^l\), has limit \(Cz^l\pm C'\) with \(CC'\ne0\) real. One sign gives a simple nonreal zero and hence nonreal zeros nearby, a contradiction.

Every real component other than the wall is in the physical exterior, since the wall is open and closed on the smooth real surface. Radial projection from \(c\) on any compact component is a local diffeomorphism and thus a covering of the sphere. On a connected component this is a diffeomorphism by simple connectivity. The corresponding radial graphs are strictly nested and each additional one encloses \(\bar A\). They bound admissible star-shaped materials. There are only finitely many since each meets each line through \(c\) twice. A noncompact component is unbounded by closedness, and neither sign vanishes identically there by the real far-field bound. Vanishing on any open real patch propagates throughout its connected real component by analyticity in the exterior.

### Comparing two experiments at a contact

Suppose instead that \(R_e<R_f\) somewhere on \(\bar A\). By continuity we can use almost every \(c\) on a nonempty open subset of \(A\) with strict inequality. Write \(R=R_f(c)>0\). The appended proof for a single reference gives a real failure \(y=c+Rn\) strictly inside \(A\) and a forbidden direction \(m=n+i v\), with \(n,v\) real orthonormal, for experiment \(f\). Indeed the intersection of the limiting balls is compactly inside the material by its analytic wall and convexity. Use Proposition 389, discarding also the locally discrete parameters of Proposition 390 on its countable contact charts. We can discard the finitely many projective null directions with \(P(m,0)=0\). No noncharacteristic-component problem occurs here. One can use the connected complex surface component containing the real wall, which is noncharacteristic there. If necessary use the affine irreducible factor containing the wall. It is real up to scale by smoothness, has nonzero top coefficient at the retained directions, and no other factor meets it at a finite point. The proof below only transports germs on that component.

On the complexified plane through \(c\) use
\[
 Z=c+\tfrac12(a\bar m+b m),\qquad a=(Z-c)\cdot m,\qquad b=(Z-c)\cdot\bar m .
\]
For this entire plane, a point of \(P=0\) with \(|a|=|b|\) is real. In fact the displacement is a complex multiple of a real vector and we have the line property above. This use of the line property also **outside** the material will matter. On the plane the minimum characteristic-circle radius is \(\min(|a|,|b|)\), as in Proposition 387.

Start on the real wall on the ray \(n\), at \(a=b=h>R\). Continue the root just as in the appended planar argument towards \(a=R\) with \(|b|>|a|>R\) and only finite detours in the \(a\)-plane. For clarity, the starting root is simple and the selected irreducible plane factor occurs once. Its discriminant and intersections with the remaining factors need only finitely many detours. There are no roots at infinity over finite \(a\) since the top coefficient in \(b\) is a nonzero constant. The real segment \(R\le a<h\) is in the material section, so the initial inequality cannot reverse. At the endpoint the branch has a finite limit \(b_0\) with \(|b_0|>R\). The zero trace continues for **both** experiments on the same lift of the plane path, since the exterior for \(f\) here is contained in that for \(e\). It is a zero trace on open germs of the full complex surface, starting by the analytic wall identity and continuing by overlapping surface charts.

At \(Z_0=c+(R\bar m+b_0m)/2\) the surface is tangent to the line, else Proposition 387 contradicts the choice for \(f\). Proposition 389 supplies the family of contacts and Proposition 390 applies. In particular in the coordinates there the surface is given locally by roots in the line coordinate, and if all conjugate roots of the reached germ carry zero trace for \(f\) on its **same** determination, that determination extends holomorphically through \(Z_0\), impossible. The initial trace hypothesis there follows by taking the side (386.1) in the adapted coordinates. To see the correspondence directly, on the final approach the displacement from the contact is \((a-R)\bar m/2+(b-b_0)m/2\). In the coordinates of Proposition 390 this has parameter \(s=0\) and positive adapted first coordinate \(2(a-R)\). The full surface trace holds in neighborhoods of these points.

For \(e\) the sphere formula already gives an ambient holomorphic germ at \(Z_0\), because \(R_e(c)<R\). The surface is smooth there. On this lift the trace for \(e\) is zero on the **whole** surface germ by identity. Thus on the old side near \(Z_0\) there is another local root of the surface with zero trace for \(e\) and without identically zero trace for \(f\). We next use a point on this root. It is enough that the trace for \(f\) is not the zero **germ on the surface**. No nonvanishing of its restriction to the particular plane is needed.

### Following the additional root

In the coordinates \(\Psi\) of Proposition 390 the fixed plane is \(s=0\), locally, by invertibility and the affine expression there. The other root exists over \(s=0\) and all sufficiently small positive adapted first coordinates on the chosen lift. The discriminant after removing the power of the adapted first coordinate is nonzero there, so this point is simple in \(b\) for the plane polynomial. Still \(|b|>|a|>R\). Even if \(U_f\) vanishes identically on this one plane curve, its full surface trace germ at the point is nonzero as a germ, by identity on the connected side of the root graph. We may shift slightly in the complex \(a\)-plane on this root to avoid any finite set of radii and angles.

Choose the ray \(a=t\exp(i\theta)\), \(t\ge t_0>R\), through such a shifted point. Avoid all nonzero critical values in the base of the chosen plane factor and its intersections with other factors, by the choice of angle. This is a finite exclusion, since the factor has a simple point in the fiber, hence occurs just once, and the leading coefficient is constant. Follow the root outwards as long as \(|b|>|a|\). All along it the two fields are defined on the matching lifts, the first trace is identically zero and the second is nonzero as a germ by analytic continuation on the smooth surface. At any finite first equality a real point is reached. Both fields are still holomorphic there by \(t>R\). The real point is outside the material or on its wall, and is accessible along the increasing real radial ray from that point because \(c\in A\) and \(A\) is convex. The initial wall cannot be the positive determination there since both positive traces vanish on that wall.

To keep the terminal point off the initial wall even on the negative determination, we specify a preliminary part of the path before using the generic increasing ray. The additional root can be taken with \(a>R\) real and close to \(R\). Reverse the original path for the first root in the \(a\)-plane starting there, making the same small detours to \(h\). For the additional root the continuation exists up to \(h\) with \(|b|>|a|\) before the endpoint because the base remains in the real section of the material. Avoid **all** exceptional values of both selected factors along this common path, taking the factors without repetition and avoiding their intersections with the other factors. This is possible already in selecting the original path by avoiding all exceptional values of the square-free plane polynomial. Near \(a=R\) use the same final real segment. The reached extra root is distinct in this plane fiber by the discriminant assertion of Proposition 390 (if several labelings coincide, take a distinct root carrying the missing trace). It stays distinct along the reversed path. At \(h\) the unique real point over \(a=h\) has simple root \(b=h\), already taken by the first root. Consequently the other one cannot tend there. If an exceptional value for the additional root occurs over \(h\), stop just short of it and detour in a small disk. All possible roots there in the continuing cluster of the additional root are strictly outside \(|b|=|a|\), by finiteness and simplicity of the excluded root. This gives a new starting point just beyond \(h\) with \(|b|>|a|\), and with \(a\) in the exterior of the closed real section. Perturb its angle generically as above and use the increasing ray **from this new point**. By convexity the base ray thereafter is outside the initial closed material. Thus only a different real component can be reached. This argument does not use any separate exclusion of a negative-sheet zero on the initial wall.

It remains to rule out a ray never meeting equality. Since the leading coefficient is constant, continuation over finite subintervals is possible, and as \(a\) goes to infinity, \(b/a\) stays bounded by a polynomial root bound after dividing by \(a^{\deg P}\). It stays bounded away from zero by \(|b|>|a|\). At infinity the branch has a convergent Puiseux expansion, or equivalently a meromorphic parametrization on a disk with local coordinate \(z\), \(a=z^{-l}\) up to a constant. Thus \(b/a\) has a nonzero finite limit and \(\rho^2=ab\) has a meromorphic square root on that disk matching the chosen one. On the whole sufficiently small punctured disk both moduli tend uniformly to infinity. The zero trace for \(e\) therefore continues there by identity. For a fixed enclosing sphere about \(c\) the distance root to each integration point \(x\) is
\[
     \rho\left(1-2(Z-c)\cdot(x-c)/\rho^2+(x-c)^2/\rho^2\right)^{1/2}
             =\rho+O(1).
\]
Here \(Z/\rho\) stays bounded, the square root in parentheses is near 1, and the source derivatives of the distance are bounded. The layer representation at frequency \(k_e\) gives
\[
                   |\exp(i k_e(d_e\cdot Z-\rho))|=O(1/|\rho|).
\]
The exponent is meromorphic at zero. In the removable case the exponential tends to a nonzero value, and in the pole case it is unbounded along some ray. Both contradict this bound.

Hence a separate real component is reached. Its trace for \(e\) vanishes identically on the corresponding sign, while that of \(f\) cannot vanish on an open piece there, by the nonzero full surface germ and maximal total reality. The component is compact by the estimate at real infinity. This proves \(J_e\not\subseteq J_f\), as desired.

### The exceptional experiments on fixed outer components

Write \(B\) for the bounded material enclosed by one of the finitely many other compact components. For the positive sign the shell \(B\setminus\bar A\) carries a Dirichlet eigenfunction with eigenvalue \(k^2\). For distinct directions at the same frequency the restrictions are linearly independent. Indeed a relation continues on the connected exterior of \(A\), where the scattered part decays, while distinct planes are independent modulo decay. For the latter fact restrict to a generic ray and take the limiting mean square of the trigonometric polynomial there. Compact resolvent and finite multiplicity prove the finiteness on the claimed band. The positive sign gives the stated collision by exterior uniqueness.

We give the negative-sign argument even for arbitrary fixed smooth strictly nested bodies in the original class. The exterior combined trace operator used at the start is invertible on \(C(\partial A)\) for each \(k\ge0\). For details, both integral operators there are compact by the weak \(O(|x-y|^{-1})\) bound on the smooth two-dimensional wall, cutting off the diagonal and using uniform integrability. They depend holomorphically in operator norm on \(k\), by the same bounds locally on complex frequency disks. A homogeneous density is smooth by the standard order-minus-one smoothing of these smooth-wall layer operators and bootstrapping from \(L^2\). The exterior field vanishes by exterior uniqueness, using decay at zero. The interior field has trace \(-\psi\) and normal derivative \(i\) times its trace by the jumps, forcing zero trace by the imaginary part of Green's identity. This proves invertibility by Fredholm theory. Consequently on a connected complex neighborhood of the nonnegative real axis the inversion, and hence the map
\[
            T(k):g\in C(\partial A)\longmapsto s^-|_{\partial B}
\]
with equation right side \(-g\), is holomorphic. The latter map is compact by separation of the walls. At zero, \(s^-=-s^+\) and \(s^-\) is the decaying harmonic extension of \(g\) to the exterior of \(A\).

Work on \(C(\bar B)\). Denote by \(H_B\) the harmonic Dirichlet extension on \(B\), and by \(G_B^0\) the zero-boundary inverse of \(-\Delta\) there. The first is bounded by the maximum principle and the second compact by elliptic \(W^{2,p}\) estimates for finite \(p>3\) and compact embedding. A negative-sign zero on the outer wall implies that the actual plane restricted to \(\bar B\) belongs to the kernel of the analytic family
\[
             I-k^2G_B^0+H_B T(k)\operatorname{tr}_{\partial A}.
\]
Indeed \(-\Delta p=k^2p\) in \(B\) and its outer trace is \(-T(k)(p|_{\partial A})\). The family is identity plus compact. At zero its kernel is trivial. A kernel vector \(w\) is harmonic and has supremum norm bounded by \(\|T(0)g\|_\infty\) for \(g=w|_{\partial A}\). If \(g\ne0\), this is strictly less than \(\|g\|_\infty\) by decay, the strong maximum principle for the modulus and compactness of the outer wall in the connected exterior. If \(g=0\), directly \(w=0\). Analytic Fredholm theory now gives a discrete set of possible frequencies and a finite-dimensional kernel at each. Distinct plane restrictions are linearly independent. This proves finiteness for this sign too.

Outside the finite union of these locally finite sets \(J\) is empty. The proved ordering gives the common maximum profile, including boundary centers by continuity. If there is no additional compact component the argument applies without exclusions. The two-intersections count on a real line gives the degree-two and degree-three conclusions.

### Appended proofs

We use the geometric exterior, real-root and planar arguments of the appended comparison and Propositions 386–390. The degree and contact-curve reconstruction in that comparison are not hypotheses or conclusions required here.



# Identification by one plane for an open class of algebraic solids in every degree at least three

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any prescribed \(k>0,d\in S^2\). We consider real homogeneous polynomials \(P(X,T)\), \(X\in\mathbb C^3\), of degree \(r\ge2\) with the following conditions.

1. The material \(D\) is a nonempty bounded component of \(\{x:P(x,1)\ne0\}\) and \(P\) is hyperbolic with respect to \((o,1)\) for some \(o\in D\). This means \(P(o,1)\ne0\) and every polynomial \(t\mapsto P(Z+t(o,1))\) for real \(Z\in\mathbb R^4\) has only real zeros.
2. The complex projective surface \(P=0\) is smooth. At infinity \(P(X,0)=0\) is a smooth plane curve transverse to \(X\cdot X=0\). All complex dot products are bilinear.

Let \(A,B\) be two original solids of this type. Only for \(A\) require degree \(r\ge3\) and the following further condition, writing \(N=P_X\) for the three spatial partials of the polynomial of \(A\).
\[
           C_P=\{P=0,\quad N\cdot N=0\}\subset\mathbb P^3
     \quad\text{is a smooth complete intersection of the two equations}.      \tag{1}
\]
In particular smoothness here includes the Jacobian rank two condition. There is no requirement that \(B\) have the same degree, that (1) hold for \(B\), or that the two bodies be nested.

**If the complete complex far fields of these two solids agree for the one prescribed plane, the two polynomials are proportional and the solids agree.** The coefficient restrictions on the complex geometry, including (1), hold on a nonempty Zariski open set in every degree \(r\ge3\), and the hypotheses with the real solid hold on nonempty Euclidean open sets in all those degrees. This is a uniqueness result within the stated class, not against arbitrary smooth rivals.

The mechanism is that any common scattered field forces the two projective surfaces to have an entire common curve of tangent planes with null spatial normal. The parameter dependence of the planes recovers the poles of the points of contact. In higher degree this precludes motion of the point along a null ruling even when the map to the curve of planes is many to one.

## Proof

### Real geometry and the exterior determined by the data

We use the hyperbolicity cone theorem of Gårding (for example Bauschke, Güler, Lewis and Sendov, *Hyperbolic Polynomials and Convex Analysis*, Fact 2.7, https://people.orie.cornell.edu/aslewis/publications/01-hyperbolic.pdf). The cone containing \((o,1)\) is convex and every point of it is a hyperbolicity direction. This is the component of nonvanishing there, since all characteristic roots stay strictly positive along paths starting there in that component. Its affine slice is exactly \(D\) by convexity and the component definition. Hence \(D\) is convex and for every \(c\in D\) and every real direction \(w\ne0\), every finite root of
\[
                              P(c+t w,1)=0                            \tag{2}
\]
is real. Indeed a nonzero root gives the reciprocal root along \((c,1)\) from \((w,0)\). We do not need strict hyperbolicity. Smoothness in condition 2 gives a real analytic wall since the affine spatial gradient never vanishes there, by Euler's identity.

The common scattered wave at infinity is fixed by Rellich. It is nonzero since the incident plane is nowhere zero. We use Propositions 386–389, included with their proofs below. For a real center \(c\) let \(R=\mathcal R(c)\) be the limiting exterior radius defined there. All real failures of continuation at this sphere lie in the intersection \(K\) of the closed limiting balls over all centers, by Proposition 388. At positive radius a failure exists, and at most one center has zero radius. Thus \(K\ne\varnothing\).

In fact \(K\) is strictly inside each solid. To see this, analytic boundary regularity for the homogeneous Dirichlet problem continues the true solution through the wall locally, for example by the analytic boundary shift theorem, Theorem 2.7.1 in https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Its hypotheses hold locally on the analytic wall for the constant-coefficient elliptic scalar Helmholtz equation with zero Dirichlet data. Local analytic extensions agree in a small collar, by uniqueness of the germs along the wall and compactness, using tubular charts over overlapping wall patches. The scattered solution thus exists on the exterior of a strictly inward parallel compact body. Every ball containing that smaller body gives a radius bound at its center. The intersection of all enclosing closed balls is its convex hull, since a strictly separating plane can be approximated on a bounded set by boundaries of enclosing balls. This hull is compact inside \(D\) by convexity. Apply the argument separately to both materials. In particular \(A\cap B\) is open and nonempty.

Use \(c\) in this intersection, with \(R>0\). By the appended results, for a real failure \(y=c+Rn\), \(|n|=1\), there is a real unit \(v\perp n\) such that on
\[
                     Z=y+\lambda m,\qquad m=n+i v,\qquad
                     |R+2\lambda|>R                                  \tag{3}
\]
no point on either determination admits the holomorphic transverse trace of Proposition 387. Take the total field, adding the known entire incident plane. We can work at almost every such center as in Proposition 389 for the two projective surfaces in their affine charts. These surfaces are irreducible, since two factors of positive degree must meet projectively and would cause a singularity. Neither is identically characteristic since the spatial gradient at a real wall point is nonzero and real.

We may discard any fixed finite set of projective null directions \([m]\). Indeed a fixed direction allows \(n\) only on one real great circle, and the Lipschitz parametrization \(c=Y(n)-Rn\) on bounded radius sets in Proposition 389 excludes these centers at zero volume cost, even for existential choices of \(v\). In particular we discard the finite set at which either top form \(P(m,0)\) vanishes, using transversality at infinity. As the centers vary outside the exceptional sets the chosen directions must take infinitely many projective values.

### Reaching a tangency by a planar algebraic continuation

For either body write its polynomial as \(P\) in this step. Take complex coordinates in the plane through \(c\) with axes \(n,v\),
\[
          a=(Z-c)\cdot(n+i v),\qquad b=(Z-c)\cdot(n-i v),\qquad
          Z=c+\tfrac12(a\bar m+b m).
\]
The exterior used in Proposition 387 here is precisely \(\min(|a|,|b|)>R\), since the squared minimum in its formula equals \(\min(|a|^2,|b|^2)\). For real plane points \(b=\bar a\). Denote the open real plane section of the solid by \(\Omega\) in the \(a\)-plane. We claim
\[
    a\in\Omega,\quad P(Z,1)=0\quad\Longrightarrow\quad |a|\ne|b|.       \tag{4}
\]
Indeed when the moduli are equal and nonzero \(Z-c\) is a complex scalar times a real vector in the plane. By (2) the point would be real, hence \(b=\bar a\) and that interior point would lie on \(P=0\). The zero-modulus case is also impossible.

The ray from \(c\) along \(n\) hits the boundary at \(a=b=h>R\) since \(y\) is in the open solid. The polynomial has a simple root in \(b\) there. In fact the real outward normal has strictly positive dot product with \(n\), by the supporting plane of the convex solid and the interior position of \(c\). If \(g=P_X(c+hn,1)\cdot m\), then \(\Re g\ne0\) and
\[
                        b'(h)=-\bar g/g,\qquad \Re b'(h)<1.
\]
Thus just to the left of \(h\) on the real \(a\)-axis the root has \(|b|>|a|\). The physical wall gives zero trace on its complex surface germ at the starting point. Indeed that point is reachable from infinity outside the radius-\(R\) ball in the true fluid up to the wall by the same ray. The local analytic Dirichlet continuation therefore agrees with the ball determination by the identity theorem, and the real analytic patch is maximally totally real in the surface.

Continue this root, starting just below \(h\), along a path arbitrarily close to the interval down to \(R\), with \(a\in\Omega,\ |a|>R\) and ending in a straight real approach \(a\downarrow R\). This is possible as follows. The planar polynomial in \(b\) has constant nonzero leading coefficient \(2^{-r}P(m,0)\) for degree \(r\). Its factor containing the simple starting root occurs once, and one need avoid only finitely many base points from its discriminant and its intersections with other factors. One may take the factor monic since the whole polynomial has constant leading coefficient. The open segment \(R<a<h\) is inside \(\Omega\), so finite detours are available. A possible exceptional point at \(R\) is approached without crossing it. By (4) the root always has \(|b|>|a|\). Thus the path stays on the lifted exterior, and the full two-complex-dimensional zero trace propagates on the smooth surface germs, by using successive implicit charts with nonzero \(b\) derivative. Only the determination reached along this path is asserted to vanish.

At \(a=R\) the root has a finite limit \(b_0\), by boundedness and the finite limiting root set (the cluster set of a continuous bounded branch at the end of an interval is connected). Here \(R\in\Omega\), so (4) gives \(|b_0|>R\). We have reached (3). If the line intersection were transverse the implicit graph, now also with the third coordinate free, would give a holomorphic zero trace on the exterior side. More explicitly, in the centered-at-\(y\) coordinates of Proposition 387 the side (386.1) for a sufficiently large constant lies in this exterior uniformly near \(b_0\). The connected side of the graph contains the terminating real approach in its base. The continued zero holds there by holomorphic identity, and is a trace of exactly the prohibited kind. This proves tangency. The argument works simultaneously for both bodies, possibly with different \(b_0\)'s and sheet determinations.

By Proposition 389 the reached tangency belongs to a family \(C(s),m(s)\) with \(m\cdot C'=0,\ C'\notin\mathbb C m\) and \(C(s)\) on the surface. Since the tangent plane at the point contains the independent vectors \(m,C'\), it is precisely \(m^\perp\) in spatial tangent coordinates. Thus its projective tangent covector is
\[
                       [m:-m\cdot y].                                \tag{5}
\]
In particular **the entire tangent plane**, including its offset, agrees for the two bodies whatever the two values of \(\lambda\).

### The common plane curve

For either polynomial write \(S_P\) for its projective surface, \(C_P\) for the locus in (1) even when not assumed smooth, and
\[
                 g_P=[P_X:P_T]\colon S_P\longrightarrow(\mathbb P^3)^*
\]
for its Gauss map. It has no base points. On \(C_P\) the spatial part \(P_X\) is nowhere zero, by Euler's identity at finite points and smoothness of the top plane curve at infinity. Also \(C_P\) is a projective curve, since the second equation is nonzero at the real wall and the surface is irreducible. For \(A\) the curve is irreducible. Indeed a smooth projective complete intersection curve is connected. Here the usual Koszul resolution
\[
  0\to\mathcal O(-r-2r+2)\to\mathcal O(-r)\oplus\mathcal O(-2r+2)
       \to\mathcal I_{C_P}\to0
\]
and vanishing of the intermediate cohomologies of line bundles on \(\mathbb P^3\) give \(H^0(C_P,\mathcal O)=\mathbb C\), whence connectedness, and smooth components would be disjoint. For the vanishing see https://stacks.math.columbia.edu/tag/01XS . Its degree is \(2r(r-1)\) by Bézout.

There are infinitely many common values (5) with infinitely many directions. Projective images are closed, so there are irreducible curve components on the two sides with a common image curve \(L\) under the respective Gauss maps, on which the spatial direction is nonconstant. Indeed distinct irreducible projective curves intersect in only finitely many points, and there are only finitely many components. Use the reduced curves for this step. The component on side \(A\) is all of \(C_P\) there.

Take a smooth connected projective curve \(H\) mapping finitely and surjectively onto both chosen components with the same plane map. For instance normalize a component dominating \(L\) of their fiber product over \(L\). Nonconstant maps of projective integral curves are finite, and a dominating component exists by surjectivity and finiteness of the number of components. Denote the two point maps by \([X_i:T_i]\) on \(H\), and their common tangent plane by \([m:p]\), with direction map \([m]\) to the spatial conic. The \(X_i,T_i\) are the coordinate sections of the respective pulled-back hyperplane bundles. The following calculation uses holomorphic local lifts with one nonzero component of \(m\) normalized to one.

### Recovering the points from the tangent planes

With prime denoting a local derivative on \(H\), incidence and tangency give
\[
                  m\cdot X_i+p T_i=0,\qquad
                  m'\cdot X_i+p' T_i=0.                              \tag{6}
\]
The second identity follows by differentiation since the point derivative lies in the projective tangent plane. Write \(\alpha\) for the minimum order of the entries of \(m'\) in this normalization at the point of \(H\). It is finite by nonconstancy. The leading derivative vector \(e\) is perpendicular to \(m\), by \(m^2=0\), and independent of \(m\) since the normalized entry has zero derivative. Hence the orthogonal complement of \(m,e\) is exactly \(\mathbb C m\).

Neither \(T_i\) vanishes identically. Indeed at an infinity point \(X_i\) cannot be proportional to \(m\), since that would put \(X_i\) on the isotropic conic with the same tangent as the corresponding top form, contrary to transversality. If the component were entirely at infinity (6) at an ordinary point would force that proportionality. At a zero of \(T_i\) the first identity in (6) gives \(m\cdot X_i=0\), so \(e\cdot X_i\ne0\). Therefore \(\operatorname{ord}(m'\cdot X_i)=\alpha\) there. At every finite point the second identity gives \(\operatorname{ord}p'\ge\alpha\). Consequently
\[
           \operatorname{ord} T_i=\max(0,\alpha-\operatorname{ord}p') .      \tag{7}
\]
Use order \(+\infty\) for an identically zero derivative. This formula compares the two point maps using the same local lifts of the plane and works also at ramification points of either map. Let \(D_\infty\) denote the common effective divisor of the two \(T_i\)'s and \(h=\deg D_\infty>0\), positive by nonconstancy of the point maps and projectivity.

Let \(M\) be the hyperplane bundle pulled back by the common direction map \([m]\) into \(\mathbb P^2\). For each side of degree \(r_i\) the spatial partial derivatives of degree \(r_i-1\) define this map without a base point on the corresponding component. Therefore
\[
                       \deg M=(r_i-1)h .                              \tag{8}
\]
In particular the two degrees are equal, hence both are \(r\ge3\).

The difference \(X_1/T_1-X_2/T_2\) has poles bounded by \(D_\infty\). It is perpendicular to \(m,m'\) by (6) at generic points, so is a vector along the null direction \(m\). Thus it is a holomorphic section of \(M^{-1}\otimes\mathcal O(D_\infty)\): the tautological direction line is \(M^{-1}\) in the trivial rank-three bundle, and the containment extends after pole removal by closedness. The degree of that bundle is \((2-r)h<0\), so the section is zero. This proves equality of the point maps, without assuming an injective Gauss map.

The polynomial of \(B\) now vanishes on the whole curve \(C_P\) of \(A\). Two distinct irreducible degree \(r\) surfaces could not contain this irreducible curve of degree \(2r(r-1)>r^2\), by Bézout. Thus the polynomials are proportional. The real components have common interior and must coincide.

### Nonempty families

For clarity we verify genericity of the complex conditions. In the space of homogeneous forms of degree \(r\ge3\), singular projective surfaces, singular top plane curves and failures of transversality to the fixed smooth conic at infinity are avoided on a nonempty Zariski open set. At a fixed projective point the value and the three first derivatives in a chart impose four independent linear conditions for singularity. For the top form this count is three on a plane. For nontransversality, value and derivative along the conic impose two conditions at a point of the one-dimensional conic. These counts suffice by incidence dimension and projectivity.

For (1) at a fixed affine point the value is zero and the nonzero spatial gradient is null, two conditions on the first jet. With this fixed gradient \(N\), failure of independence requires the spatial Hessian times \(N\) to be proportional to \(N\), two more independent conditions since symmetric matrices applied to a fixed nonzero vector span the vector space. The affine two-jet is free, giving total codimension four over a three-dimensional base. At infinity write \(P_0(X)=P(X,0)\). At a point with \(P_0=0\) and nonzero null gradient \(N\), transversality already ensures \(N\notin\mathbb C X\). The value-zero and null-gradient constraints impose at least two conditions. In fact after fixing value zero the gradient ranges over \(X^\perp\), whose quadratic form is not identically zero. The vector \(N\) gives a nonzero projective tangent to the top curve because \(N^2=0\). Failure of rank two for the two full equations requires
\[
                         N^t P_0''(X)N=0 .
\]
This is another independent condition by varying the second jet in the indicated nonzero projective direction with the first jet fixed. Thus there are at least three conditions over a plane. The bad incidences have smaller dimension than the parameter space, so their algebraic closures can be avoided. All these tests are defined over the reals.

Finally take a product of the homogeneous quadrics \(R_j^2 T^2-X^2\) for distinct positive radii, times \(T\) if the prescribed degree is odd. It is hyperbolic with respect to \((0,1)\). For each real unit \(w\) the polynomial in \(t\) at \((w,t)\) has all roots simple, real and uniformly separated, including the extra root zero in odd degree. This persists under small real coefficient perturbations by compactness and preserves hyperbolicity by shifting and scaling. The innermost wall persists as a smooth radial graph enclosing a bounded component at the origin, by the simple radial root and uniform nonvanishing inside away from that wall. This gives original solids, and the complex open conditions hold for a dense open subset of this real neighborhood since a proper algebraic subset has empty real interior. This finishes the proof.

### Included proofs of the exterior continuation and incidence results

The following proof components retain their local notation and numbering. The minimum-distance symbol in the exterior argument is unrelated to the later projective direction coordinate.



# Proposition 386. One holomorphic trace across a complex null ruling suffices for ambient continuation

## statement

In complex Cartesian coordinates \(a=x_1+i x_2,\ b=x_1-i x_2,\ z=x_3\) allow arbitrary translations. Suppose \(U\) satisfies
\[
                      4U_{ab}+U_{zz}+k^2U=0
\]
holomorphically near \(a=z=0,\ b=b_0\) on the side
\[
                  \Re a>C\big((\Im a)^2+|z|^2\big),                  \tag{386.1}
\]
with a fixed open \(b\)-disk and fixed small coordinate bounds. There are **no bounds** assumed towards the edge. If \(\beta(a,z)\) and \(f(a,z)\) are holomorphic germs at zero with \(\beta(0,0)=b_0\) and
\[
                    U(a,\beta(a,z),z)=f(a,z)
\]
on the indicated side, then \(U\) extends holomorphically across \((0,b_0,0)\). In particular the trace can be identically zero. Neither a transverse conormal derivative of \(U\) nor a second independent zero is required. The transversality here is of the prescribed analytic graph to the null line.

## proof

Write \(\xi=b-\beta(a,z)\), \(W(a,\xi,z)=U(a,\xi+\beta(a,z),z)\), \(v=W_\xi\). Write \(I v=\int_0^\xi v(a,\eta,z)\,d\eta\), so \(W=f+I v\). The equation becomes
\[
 v_a=(\beta_a-\beta_z^2/4)v_\xi
       +\tfrac12\beta_z v_z+\tfrac14\beta_{zz}v
       -\tfrac14(\partial_z^2+k^2)I v
       -\tfrac14(f_{zz}+k^2 f).                                    \tag{386.2}
\]
This is an evolution in \(a\) with all coefficients analytic on a fixed polydisk, including the prescribed term.

Center at \(a=\delta>0\), sufficiently small, and put \(t=a-\delta\). There is a fixed \(c>0\) such that the initial data \(v(\delta,\xi,z)\) are holomorphic on \(|\xi|,|z|\le2r,\ r=c\sqrt\delta\), by (386.1). Their bounds may depend arbitrarily on \(\delta\). We show the time radius of the Taylor solution is at least \(r/K\) at \(\xi=z=0\) with a fixed \(K\).

Use coefficientwise majorants, replacing each coefficient by its modulus. With \(s=\xi+z\), the initial data are majorized by \(M/(1-s/r)\) for some \(M=M(\delta)\ge1\) by Cauchy estimates. For a positive-coefficient series \(V(t,s)\) majorizing \(v\), the two first derivatives in \(\xi,z\) are majorized by \(V_s\). Crucially, \(I\partial_z^2 v\) is majorized by \(V_s\) as well, since
\[
          \int_0^\xi V_{ss}(t,\eta+z)\,d\eta
                           =V_s(t,\xi+z)-V_s(t,z).
\]
The series \(I V\) is bounded coefficientwise by \(sV\). Thus a majorant for the right side of (386.2) is
\[
                \frac{C_1}{1-(t+s)/r_0}(1+V+V_s)
\]
for fixed \(C_1,r_0>0\), by shrinking the fixed coefficient polydisk and enlarging \(C_1\) for the factor \(s\).

Take \(V=M/(1-(K t+s)/r)\) with \(K\ge1\) and \(r<\min(1,r_0/2)\). Then \(1,V\) are each bounded coefficientwise by \(V_s\). Multiplying \(V_s\) by the displayed geometric factor without \(C_1\) costs a factor at most two: replace \(t+s\) by \(K t+s\) and use \(\sum_{j\ge0}(r/r_0)^j\le2\) in the single variable. Choosing \(K\ge6 C_1\) gives \(V_t=K V_s\) dominating the full right side. Induction on the powers of \(t\) in (386.2) proves convergence for \(K|t|+|\xi|+|z|<r\). This radius does not depend on \(M\).

The convergent Taylor solution is the old one near the initial point by the differential recurrence. For small \(\delta\), \(K\delta<r/2\). The new region contains the endpoint and a neighborhood, and agrees with the old solution along the intervening positive real \(a\)-segment. In the shifted coordinates the overlap with (386.1) in sufficiently small coordinate bounds is connected, by convexity after using a uniform small \(\xi\)-disk. Recover \(W=f+Iv\) and undo the change. This proves the assertion.

# Proposition 387. Exact recovery of real continuation from traces on the complex rulings of a sphere

## statement

Let \(s\) be an outgoing Helmholtz germ at infinity, continued as a single-valued solution on \(|x-c|>R\), \(R>0\). One can add any entire Helmholtz field, in particular the prescribed plane, and denote the result by \(U\). Fix \(y=c+Rn\), \(n\) real unit. For \(v\) any real unit vector perpendicular to \(n\), consider the full portion of a complex line
\[
                  Z=y+\tfrac b2(n+i v),\qquad |R+b|>R.                \tag{387.1}
\]
Write \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), and \(z\) for the third orthogonal coordinate relative to \(y\). The two determinations on the adjoining outside are marked by \(\rho^2=(Z-c)^2\), as specified in the proof.

The following are equivalent.

1. \(U\) continues analytically as a real-space Helmholtz solution through \(y\).
2. For each \(v\), at some point of (387.1) on at least one determination, there is a graph \(b=\beta(a,z)\) holomorphic across \((a,z)=(0,0)\) on which the trace of \(U\) from the adjoining outside is holomorphic through zero.
3. \(U\) on **both** determinations continues as an ambient holomorphic field through **every** point of (387.1), for every \(v\).

Thus at a real obstruction there is a direction \(v\) where even one analytic Dirichlet trace transverse to this line, anywhere on its entire indicated part, is impossible.

## proof

Translate to \(c=0\). Let \(m(Z)\) be the minimum distance to the origin on the real characteristic circle
\(\{x\in\mathbb R^3:(Z-x)^2=0\}\), using the singleton for real \(Z\). Direct minimization in the plane perpendicular to \(\Im Z\) gives
\[
           m(Z)^2=|Z|^2-\sqrt{|Z|^4-|Z^2|^2}.
\]
For \(m(Z)>R\) use any concentric sphere of radius \(R'\) strictly between these numbers to represent the outgoing part by the real exterior Green formula. Each kernel distance root is specified by its value \(\rho\) at the origin and continuation in the whole real ball of radius \(R'\), which is simply connected and free of zeros. This gives a holomorphic germ in \(Z\) because the ball is compact, and the integral is independent of the chosen intermediate sphere by Green's identity in the intervening annulus. At a real exterior point the positive choice gives the original \(U\). No growth or boundary values at the radius \(R\) are needed.

On \(z=0\), \(m=\min(|R+a|,|R+b|)\). Along any compact path of (387.1), the smaller value at \(a=0\) is strictly separated. The formula for \(m^2\) then gives \(m\ge |R+a|-C_0|z|^2\) nearby, since the two squared quantities in it have no linear term in the third coordinate. This gives a common neighborhood of the form (386.1) for the exterior determinations. Proposition 386 gives local ambient continuation at the point supplied in condition 2.

We give the propagation along (387.1) explicitly, following the characteristic integration argument in the earlier native record 39-postcut. On a compact lifted path of \(b\)'s there is a fixed disk size in \(b\) and \(h>0\) such that the old fields at \(a=\delta>0\) are holomorphic in those disks for \(|z|\le2h\sqrt\delta\) for all sufficiently small \(\delta\). If continuation is known at \(b_0\), choose \(\delta\) so small that the data there extend to \(|a-\delta|\le2\delta,\ |z|\le 2h\sqrt\delta\). Write
\[
 G=U(\delta,b,z)+U(a,b_0,z)-U(\delta,b_0,z),\qquad
 {\cal T}=-(\partial_z^2+k^2)/4 .
\]
With \(I_a,I_b\) integrations from \(\delta,b_0\), respectively, the series
\[
               \sum_{j\ge0}{\cal T}^j I_a^j I_b^j G
\]
solves the equation with these data. In fact, for \(r=h\sqrt\delta\) and \(|z|\le r\), Cauchy estimates for \({\cal T}^j\) on the \(2r\)-disk cost at most
\(4^{-j}(2j)!\, r^{-2j}(1+k^2r^2)^j\).
Integration contributes \((|a-\delta||b-b_0|)^j/(j!)^2\). Hence the series converges on \(|a-\delta|<2\delta\) for a fixed sufficiently small step in \(b\) independent of \(\delta\). Uniqueness by the integrated Taylor recurrence gives agreement near the initial data and then on the old side. A finite chain of these steps, allowing smaller \(\delta\) at each one, transports continuation along the path. The lifted \(b\)-region is connected: \(\rho^2=R(R+b)\) and \(|\rho|>R\) parametrize it. Thus continuation at one point on one determination suffices for this \(v\) on both determinations.

If condition 1 holds, all directions have ambient continuation near \(b=0\) at small positive \(b\) on the original determination by complexification at \(y\), with agreement from the outside by identity. This gives condition 2, and the preceding argument proves 2 implies 3.

To prove the converse use coordinates \((x_1,x')\) along and perpendicular to \(n\), with \(y=(R,0)\). Fix \(\lambda>0\). For \(|\omega'|\le1\), the complex points
\[
                      (R+\lambda,i\lambda\omega')
\]
have \(m=R+\lambda-\lambda|\omega'|\). The interior of the disk is on the known exterior determination and the rim is covered by condition 3 with \(b=2\lambda\). The extension germs agree with the disk from that side. They give uniform neighborhoods of evaluation for values and first derivatives over the closed disk by compactness. Equivalently one may take finitely many small charts and a partition on the parameter disk, choosing the branches reached from the interior. At every chart the determination agrees for a sufficiently small positive outward displacement of the disk.

For real \(x=(x_1,x')\) close to \(y\) with \(x_1>R\), consider in three real auxiliary variables \(p=(p',p_3)\) the wave
\[
               W(t,p)=e^{ikp_3}U(x_1+\lambda-t,x'+i p').
\]
It satisfies \(W_{tt}=\Delta_p W\) on the backward cone of \((\lambda,0)\) from \(t=0\), since \(|p'|\le\lambda-t\) there and every corresponding characteristic circle has first coordinate at least \(x_1\). The determination is obtained by increasing the imaginary part continuously from zero. If \({\rm Av}\) denotes normalized sphere average, the spherical mean formula gives
\[
 \begin{split}
 U(x)={\rm Av}_{|\omega|=1}\, e^{ik\lambda\omega_3}
 \big[&(1+ik\lambda\omega_3)U
            +i\lambda\omega'\cdot\nabla' U-\lambda\partial_1 U\big]
                      (x_1+\lambda,x'+i\lambda\omega').             \tag{387.2}
 \end{split}
\]
Indeed the radius times the spherical average solves the one-dimensional wave equation by the divergence theorem and has odd extension in radius. The one-dimensional formula differentiated at radius zero gives the average of \(W(0,\lambda\omega)+\lambda\omega\cdot\nabla_pW(0,\lambda\omega)+\lambda W_t(0,\lambda\omega)\), as displayed. The right side is holomorphic in \(x\) near \(y\) by the uniform neighborhoods just established, and equals the real field on an exterior open set. This proves 1.

# Proposition 388. A data-determined family of forbidden traces for all original realizers, with a converse test

## statement

For the one prescribed FF4 let \(\mathcal R(c)\) be the infimum over \(r>0\) such that the measured outgoing germ has a single-valued Helmholtz continuation on the entire real exterior of \(\bar B(c,r)\). The following assertions hold without compact-source assumptions beyond the original experiment.

* The infimum gives a solution on the strict exterior of the limiting ball. The function is 1-Lipschitz, positive except possibly at one center, and
\[
           \mathcal R(c)\le\max_{x\in\partial D}|x-c|
\]
for every realizer \(D\). If \(\mathcal R(c)>0\), the sphere has at least one real failure of continuation.
* At **each** such real failure \(y=c+\mathcal R(c)n\), the entire lifted portion (387.1) for some \(v\) admits no single holomorphic transverse trace of the measured total. For the reflected conjugate the conclusion holds with \(-v\). This excludes a transverse analytic extension of any zero sheet along which the measured total on the specified side vanishes. It also excludes traces of nonzero holomorphic functions. Conversely if at each point on the sphere and for every \(v\) any one such trace is available, the measured field continues to an exterior with strictly smaller radius.
* For almost every center there is exactly one real failure \(y\), and its location is given by
\[
                    y=c-\mathcal R(c)\nabla\mathcal R(c).
\]
In fact this formula holds at every point of differentiability with \(\mathcal R(c)>0\).

Only equations on the actual exterior determination or its specified continuation are being tested. At a real point outside the ball, a realizer gives this determination whenever the point is accessible from infinity through its own fluid outside that ball. No access is inferred in a hidden joint component.

## proof

The outgoing germ is fixed by the FF4 by Rellich. Solutions on concentric strict exteriors agree by continuation on their overlap. This glues them on the strict exterior of the limiting ball. Enclosing a realizing body gives the upper bound. Ball inclusion gives \(\mathcal R(c')\le\mathcal R(c)+|c'-c|\), and then the Lipschitz assertion by symmetry.

In fact the intersection of the exteriors of any two closed balls in three dimensions is connected. From any of its points take a ray perpendicular to both center displacements, increasing both squared distances, to join a large exterior. Thus the two measured solutions for these balls agree everywhere in the intersection. The same argument holds for radius zero. If two distinct centers have radius zero, the solutions on the respective punctured spaces glue to a global outgoing solution. The latter vanishes by whole-space uniqueness, impossible since the original incident wave is nowhere zero on the nonempty hard wall.

If the sphere of positive limiting radius admitted real continuation at all points, compactness would give a full collar of continuation. To see the gluing explicitly, take small real balls at the spherical points, retaining on each the exterior germ. By a finite subcover and shrinking, there is a uniform radius \(r_0>0\) for which every point on the sphere has a continuation in a ball of radius \(4r_0\) centered there, agreeing with the germ on nearby points immediately outside. Such agreement holds on the entire exterior part of this small ball by connectivity. When balls of radius \(r_0\) overlap the larger balls have a connected convex intersection containing an exterior open set near one center, so their solutions agree. The resulting collar contradicts minimality. Apply Proposition 387 to each failure, adding the prescribed plane, which is entire, and conjugate the coordinates for the other sign. The collar argument gives the converse as well.

Finally, fix a real failure \(y\). Every closed limiting ball at another center \(c'\) contains \(y\), since otherwise agreement on the joint ball exterior supplies continuation through \(y\). Hence \(\mathcal R(c')\ge |c'-y|\), with equality at \(c\). At a differentiability point the two gradients there are identical, giving the formula. The almost-everywhere assertion follows from the almost-everywhere differentiability of Lipschitz functions on Euclidean space.


# Proposition 389. Tangencies that can persist as the center varies

## statement

Take any **countable** family of reduced complex analytic surface charts \(S\) in three-space with no identically characteristic component. Thus on each component some regular point has a conormal with nonzero bilinear square. Use the real failures of Proposition 388, for the actual one-column data. For almost every center \(c\) with \(R=\mathcal R(c)>0\), simultaneously for every failure \(y=c+Rn\), every \(v\perp n\) real unit, and every
\[
            Z=y+\lambda m\in S,\qquad m=n+i v,\qquad |R+2\lambda|>R,
                                                                        \tag{389.1}
\]
the line meets \(S\) properly at \(Z\). Moreover either it meets the regular locus transversely, or the marked point and line are in a holomorphic family
\[
               Z=C(s),\qquad [m]=[m(s)],\quad m(s)^2=0,\qquad
      m(s)\cdot C'(s)=0,\qquad C'(s)\notin\mathbb C m(s).            \tag{389.2}
\]
Here \(C(s)\in S\) throughout and \(s\) is one complex parameter. Within the latter families any locally discrete exceptional parameters can be discarded, for any countable collection of such exceptional sets specified on a countable chart cover. The family of tangencies in (389.2) can be taken from countably many charts depending only on the given surfaces.

In particular the assertion controls the direction of Proposition 388 even if that direction is the only one at a real failure. It does not assert that the unknown wall has an analytic continuation to the point in (389.1).

## proof

Let \(K\) be the intersection of the closed limiting balls at all centers. Each real failure belongs to \(K\) by Proposition 388. For a fixed normal \(n\) there is only one possible contact \(y=Y(n)\) since the ball of radius \(R\) gives
\[
                n\cdot(x-y)\le -|x-y|^2/(2R),\qquad x\in K .        \tag{389.3}
\]
For a positive integer \(M\) restrict first to normals with such contact for \(R\le M\). One may enlarge their set to the compact set of normals with a point \(Y(n)\in K\) satisfying (389.3) with \(M\) in place of \(R\). Interchanging two such points gives
\[
 (n'-n)\cdot (Y(n')-Y(n))\ge |Y(n')-Y(n)|^2/M .
\]
In particular \(Y\) is Lipschitz there. Work in sphere charts, extending Lipschitzly in the chart, for instance by extending each scalar coordinate by the infimum of its Lipschitz cones. At almost every normal in this set we have a density point and a derivative \(D\) of the extension, by Lebesgue differentiation and the differentiability theorem for Lipschitz maps. For **each actual** \(R\) at such a normal,
\[
          D u\perp n,\qquad u\cdot D u\ \ge\ |D u|^2/R
                                   \quad(u\perp n).                \tag{389.4}
\]
For the second inequality it is useful to make the density-point choices simultaneously for the compact sets just defined with **all positive rational bounds** in place of \(M\), using the same extension on the subsets with smaller bound. Approach every tangent direction within each such subset containing \(n\), apply the last two-point estimate there, then decrease the rational bound to \(R\). Use the next larger integer for the initial extension if necessary. The first assertion follows also from (389.3) in the two directions, which bound the normal displacement by \(O(|n-n'|^2)\). A null set of normals loses only a null set of centers by the Lipschitz formula \(c=Y(n)-Rn\) on bounded radii times these charts. Thus we can work with normals.

The complex manifold of affine null lines has dimension three: locally choose a projective null direction and a position modulo that direction. Consider first any incidence chart of pairs \((Z,[m])\) whose map to this line space has constant rank and locally a smooth complex image \(J\). Suppose at an incidence there is a complex covector, written as a vector \(N\) by the bilinear dot product, annihilating the \(Z\)-derivatives of the chart and \(m\), with
\[
                N=A m+B e,\qquad e=n\times v,\qquad B\ne0.
\]
For a line based at \(y\) the functional on its variation given by \(N\cdot(\delta y+\lambda\delta m)\) annihilates \(T J\). Indeed the additional displacement from varying the line parameter is a multiple of \(m\), killed by \(N\). This expression is well defined at the indicated line in any local choice of representative and base point. A complex linear combination of local defining functions of \(J\) has this differential there.

Vary \(n,v\) by
\[
       \delta n=\alpha v+\beta e,\quad
       \delta v=-\alpha n+\gamma e,\quad
       \delta m=-i\alpha m+(\beta+i\gamma)e .
\]
The rotation \(\gamma\) is free at fixed \(n\). If \(D\delta n=P v+Q e\), the differential in question becomes
\[
                     iA P+B\big(Q+\lambda(\beta+i\gamma)\big).      \tag{389.5}
\]
It has real rank two. One may choose \(\beta=1\) and \(P=0\) by varying \(\alpha\). If the coefficient of \(\alpha\) in \(P\) is zero, (389.4) first gives \(Dv=0\) and then \(v\cdot De=0\) by considering \(v+t e\) for both signs of small \(t\), so the choice still exists. With \(P=0,\ \beta=1\) we have \(0\le Q\le R\) by (389.4). Now \(Q+\lambda\) and \(i\lambda\) are real independent, because
\(1+Q\Re(1/\lambda)>0\) by (389.1).

For precision on the projection in \(v\), take countable local defining systems for the images \(J\). Some scalar equation in a system has real rank two after this pullback, with nonzero derivative in the circle variable, by (389.5) and complex linearity. Indeed if each individual complex coordinate equation does not have that rank, use a countable dense set of complex linear combinations, since both rank conditions are open on the differential. Eliminate the circle variable by one real component using the smooth implicit function theorem with \(y,n\) treated independently. After substituting \(y=Y(n)\), the remaining real component is Lipschitz with nonzero differential at the point under consideration. Its zero set at such points has area zero by the density theorem: a differentiable function with nonzero derivative cannot vanish on a set of density one there. All local implicit charts can be chosen in a countable cover, so these incidences cost only a null set of normals. This argument eliminates an existentially chosen \(v\), not just almost every \(v\).

Here is the enumeration of the required incidence charts. On the regular noncharacteristic part of \(S\) a tangent null direction has the preceding \(B\ne0\) with \(N\) the conormal. The singular locus together with the regular characteristic locus is contained in an analytic set of complex dimension at most one by reducedness and the noncharacteristic hypothesis. Use its smooth curve pieces and points. At a point stratum choose \(N=e\). For a curve with tangent \(T\), if \(T\cdot m\ne0\), take \(N=e-(e\cdot T)m/(m\cdot T)\). If \(T\) is parallel to \(m\), take \(N=e\), working on the incidence chart over this curve. The only cases left have \(T\cdot m=0,\ T\notin\mathbb C m\). Then \(T\) is non-null since the radical of \(m^\perp\) is \(\mathbb C m\) and the quotient is one-dimensional nondegenerate. There are just two local holomorphic choices of projective null direction perpendicular to \(T\), giving (389.2).

The chart operations above require only countably many smooth pieces of analytic sets, each with constant rank for the indicated maps. For example one can first separate the regular part and its lower dimensional singular set, then on each smooth piece take the maximal-rank open sets for the line map and repeat on the lower dimensional locus of vanishing minors, working locally on irreducible components. Local finiteness of components and second countability give countable covers. In the curve case the map can first be taken on the whole product of the curve and the directions, since only annihilation of its position derivatives is needed when such an \(N\) exists.

A line locally contained in the surface and having any regular noncharacteristic point in the indicated open portion has already been excluded by tangency there. A line locally contained entirely in the exceptional analytic curve set is one of countably many lines, by its curve components. Each fixed projective null direction allows \(n\) only on one real great circle, the real plane of its real and imaginary parts. Thus these lines, and likewise locally discrete special parameters in the countably many remaining families, are removed at null cost. This proves the assertions.



# Proposition 390. Finite branching of the actual field at a persistent analytic contact

## statement

Use the family (389.2) near a contact (389.1), moving its parameter origin to that contact. Outside locally discrete parameter exceptions, suppose \(U\) of Proposition 387 on one exterior determination vanishes on a local branch of \(S\) reaching the line contact. More precisely, use the side (386.1) in the coordinates below and require vanishing on one of the root graphs there, or on a nonempty open part of that graph. No regularity of \(U\) is required at the contact. Then \(U\) continues to the contact as a holomorphic function on a finite branched cover with branch surface the characteristic ruled surface of (389.2). If the trace vanishes on **all** local determinations of this same root, the ambient field extends holomorphically without branching. Consequently the latter case is impossible on a singular line of Proposition 388.

## proof

Write \(m_0=n+i v\), take \(p=\overline{m_0}/4\), and use the local holomorphic representative \(m(s)\) with \(2m(s)\cdot p=1\). Use coordinates
\[
            \Psi(a,b,s)=C(s)+b m(s)+a p .
\]
Then \(\Psi(0,0,0)=Z\). Choose a local holomorphic \(E(s)\) perpendicular to \(m(s),p\), with \(E^2=1\). By (389.2),
\[
              C'(s)+b m'(s)=\kappa(s)m(s)+\eta(b,s) E(s),
                   \qquad \eta(0,0)\ne0 .
\]
Indeed \(m'\) is perpendicular to both \(m,p\). This proves local invertibility. The function \(m(Z)\) denoting minimum distance in Proposition 387, here calculated about \(c\), has differential \(\Re(m_0\cdot dZ)\) at each point of the nearby original line, by the strict gap \(|R+2\lambda|>R\). Thus on \(a=s=0\) the differential in these new coordinates is \(\Re(da)/2\), with zero transverse \(s\)-term, uniformly on a small \(b\)-disk. Taylor expansion gives a side (386.1) with \(s\) replacing \(z\).

The metric in these coordinates is
\[
                 da\,db+\kappa\,da\,ds+\eta^2 ds^2 .
\]
In the Laplacian the terms with an \(a\)-derivative are exactly \(4\partial_a\partial_b+2\eta_b\partial_a/\eta\), by inversion of the metric and the volume factor proportional to \(\eta\). Thus
\[
        Y=\sqrt{\eta}\,(U\circ\Psi),\qquad
        4Y_{ab}={\cal D}(b,s,\partial_b,\partial_s)Y                 \tag{390.1}
\]
with a linear differential operator of order at most two, with holomorphic coefficients. This conjugation removes the first \(a\)-derivative and requires only a fixed local square root.

The line intersection is isolated by Proposition 389. Use a monic Weierstrass polynomial in \(b\) for the reduced surface. Its discriminant is not identically zero by reducedness in characteristic zero. Locally factor it as \(a^j D_0(a,s)\) with \(D_0(0,s)\) not identically zero. At parameters with \(D_0(0,s)\ne0\), shrinking about that contact gives simple roots off \(a=0\). One may apply the argument on countably many charts along the family, separating the cluster at \(b=0\) if necessary. The discarded parameters are locally discrete in each such chart. On a cover \(a=t^q\) all these roots are holomorphic \(b=\beta(t,s)\): continuation off \(a=0\) only permutes finitely many roots around the puncture, and boundedness gives removal at \(t=0\) by the Laurent expansion in \(t\). Take a root carrying the assumed vanishing, with the determination chosen for \(t>0\) at small real positive \(a\). The old side can be chosen connected and simply connected, so the graph identity propagates on it.

We prove that \(Y(t^q,b,s)\) is holomorphic through \(t=0\), rather than just a formal solution in fractional powers. Use
\[
   t=\tau T,\qquad s=l\tau^{q/2}S_1,\qquad b=\beta(t,s)+h X ,
\]
where \(\tau,l,h\) are positive. Use \(W\) for the pullback of \(Y\), \(w=W_X\), and \(I_X w=\int_0^X w(T,\xi,S_1)\,d\xi\). The zero trace gives \(W=I_X w\). At \(T=1\) the old solution exists for \(|S_1|,|X|\le 2\) if \(l\) is chosen small for the side inequality, \(h\) small for the \(b\)-disk, then \(\tau\) sufficiently small. It is holomorphic also near these initial data.

After the substitution (390.1) becomes
\[
 w_T=\frac{\tau\beta_t}{h}w_X
      +\frac{q\tau^q T^{q-1} h}{4}
       {\cal D}\left(b,s,h^{-1}\partial_X,
          (l\tau^{q/2})^{-1}\partial_{S_1}
                      -h^{-1}\beta_s\partial_X\right) I_X w .       \tag{390.2}
\]
The differential substitutions include differentiation of coefficients, in particular the term containing \(\beta_{ss}\). All coefficient functions after expanding are holomorphic on \(|T-1|\le 4,\ |X|,|S_1|\le2\), and can be made uniformly as small as desired there. In fact for fixed \(l\) they are bounded by a constant times
\[
              \tau/h+\tau^q/h+\tau^{q/2}/l+h/l^2 .
\]
For the last term choose \(h\) small first, then choose \(\tau\) small. Derivatives of \(\beta\) in its original coordinates are bounded on a fixed smaller bidisk. The only second derivative not canceled by \(I_X\) is \(I_X w_{S_1 S_1}\).

Here is a convergent majorant for this longer time interval. In the variable \(t'=T-1\), use
\[
          V=M_0/(1-H),\qquad H=t'/2+2(X+S_1),
\]
with \(M_0\) chosen for the initial data, of unrestricted size. As in Proposition 386, \(I_X\partial_{S_1}^2 w\) is bounded coefficientwise by \(V_X\) under this majorization. All other terms before coefficient multiplication are bounded by a fixed multiple of \(V_X\), by integration of positive series and \(V_{S_1}=V_X\). Each coefficient with polydisk bound \(\epsilon\) is majorized by
\(\epsilon/(1-t'/4-(X+S_1)/2)\), dominated by \(\epsilon/(1-H/2)\). This last multiplier costs at most \(2\epsilon\) times \(V_X\) on \(V_X\). Since \(V_{t'}=V_X/4\), choosing \(\epsilon\) sufficiently small proves convergence by induction on time powers. In particular the solution crosses \(T=0\) at small \(X,S_1\). Recovering \(W\) by integration gives continuation of the old solution along the positive segment by uniqueness of its Taylor recurrence and then by identity. Undoing the changes yields the asserted holomorphic germ in \(t,b,s\).

Write it as \(\sum_{j\ge0}t^j Y_j(b,s)\). If \(j\) is the least index not divisible by \(q\) with \(Y_j\ne0\), then \(\partial_bY_j=0\) by (390.1) in the variable \(t\), since the right side of \(4Y_{tb}=q t^{q-1}{\cal D}Y\) uses only index \(j-q\). If all conjugate root graphs carry zero trace on the original determination, then
\[
       \frac1q\sum_{\omega^q=1}Y(t^q,\beta(\omega t,s),s)=0
\]
where \(Y(t^q,\cdot,\cdot)\) denotes the same continued germ on the chosen \(t\)-sheet throughout the sum. Terms of index less than \(j\) have only powers divisible by \(q\) after averaging. The coefficient at \(j\) is exactly \(Y_j(s)\), a contradiction. Consequently only integral powers of \(a\) occur and the ambient solution extends. This last step explicitly requires the other root traces on the same field determination.



# Proposition 391. A one-dimensional exceptional set for analytic wall contacts of all possible realizers

## statement

There is a set \(E_1\) in real space contained in a countable union of real analytic arcs and points, depending only on the input and the measured column, with the following property. For almost every center \(c\) in Proposition 388 use the real failure \(y\) and **any** direction \(v\) for which the measured total fails to extend on the whole lifted portion (387.1). At any point there, on either determination, consider any irreducible complex analytic surface germ \(S\) not everywhere characteristic. Suppose it gives a zero of the measured field on a local open-side branch reaching the point, in the sense of Proposition 390. Then

* \(y\in E_1\),
* the contact lies on a characteristic ruled surface as in (389.2), and the field admits the finite holomorphic branching of Proposition 390 with at least one genuinely fractional term,
* at least one other local determination of this root fails to give a zero on the same field determination.

In particular, vanishing on the entire exterior part of the analytic surface germ is impossible. The assertion includes analytic continuations of any genuine real wall patch whenever the indicated open-side zero identity holds. No a priori family of candidate walls has to be specified.

## proof

First there are only countably many charts required. The holomorphic germs obtained along paths from one regular germ at infinity can be covered by countably many analytic elements. Indeed use a countable basis of complex balls with rational centers and radii. Any continuation path is covered by a finite chain of overlapping such balls on each of which there is a holomorphic function, and the overlaps determine the functions uniquely from the initial germ by the identity theorem. Both determinations in Proposition 387 are included: the marking can be transported from the real exterior to any old-side point needed here. One way to see this is to write \(Z=X+iV\) relative to \(c\). A phase rotation \(e^{i\phi}Z\) preserves \(m(Z)\) and makes the real and imaginary parts perpendicular with the real part longer. Shrinking the imaginary part then increases the minimum circle distance to the origin, since it is the difference of the two lengths in this position. This reaches a real exterior point. A phase rotation by \(\pi\) of a real point followed by a real path back changes the radical sign. Thus no extra unrelated determination has been introduced.

On each such chart the nontrivial total has only countably many local irreducible zero sheets on a countable refinement. Analytic surface extensions of these sheets also need only countably many charts. In detail take a basis ball containing the proposed contact inside the domain of the proposed analytic surface. An irreducible component carrying the prescribed branch is determined there by any open piece of it in the old side. Two irreducible closed analytic hypersurfaces in this same ball sharing a relatively open piece agree by analytic identity. One can take the open piece at a common regular point of the reduced sheet and use a smaller basis ball there. This gives countably many choices. The same argument works for either physical sign. For a continuation from a smooth real open hypersurface the complex conormal there has nonzero square, so a component continued from such an analytic patch is not identically characteristic.

Apply Proposition 389 to this countable collection. The transverse alternative gives a holomorphic graph on which the trace vanishes, hence is impossible by Proposition 386. In the other alternative use Proposition 390, discarding its countably many chartwise discrete exceptions as in Proposition 389. Taking coordinates as in its proof gives the second and third assertions, since an unbranched extension would contradict the choice of the ruling.

It remains to localize \(y\) independently of \(c\). For each family (389.2) the real point \(y\) belongs to
\[
                    X(s,b)=C(s)+b m(s),\qquad b\in\mathbb C .
\]
Where this map has rank two its conormal is \(m(s)\), a nonzero complex null vector. Its real and imaginary parts are real linearly independent. The complex surface therefore meets real space in a real analytic curve locally at any real point of that chart, by the real implicit function theorem applied to the real and imaginary parts of a defining equation.

For rank loss use the normalization and frame of Proposition 390. The coefficient of \(E(s)\) in \(X_s\) is \(\eta_0(s)+b\eta_1(s)\), where \(\eta_0\ne0\) on a small chart. Its vanishing gives \(b=-\eta_0/\eta_1\) on \(\eta_1\ne0\), and along that graph the image has derivative proportional to \(m(s)\). A constant image contributes at most a point. At noncritical parameters of a nonconstant image the real points are isolated, since a nonzero complex null tangent has no nonzero real vector in its complex span. Explicitly the imaginary part of the image has injective real differential there. Critical parameters are discrete. Countable covers now give the asserted \(E_1\).



# Proposition 393. The real curve and its curvature at a singular contact

## statement

Use Proposition 391. There is a **countable** set \(E_0\subset E_1\) with the following property for almost every center. At a real failure \(y\notin E_0\), if at least one singular direction has the contact of Proposition 391, all singular directions having such a contact give the same local real analytic curve \(Y\) through \(y\). This curve has tangent perpendicular to \(n,v\). In real arclength \(s\), with \(Y(0)=y\),
\[
                      n\cdot Y''(0)\le -1/R,\qquad R=\mathcal R(c).   \tag{393.1}
\]
In particular at most two directions, opposite to one another, can have such contacts at this \(y\). Their characteristic surfaces are the complex normal null rulings of this same curve.

The exception at a countable set of locations is important. Centers having their real failure at a single location can occupy positive volume.

## proof

Use all the countably many parameter charts from Proposition 391, adding both physical signs to the enumeration. Include in \(E_0\) all point contributions there, including every real critical image of the ruled surfaces. The remaining real loci are covered by countably many small embedded real analytic curves. Add the points of distinct curve intersections where their germs differ. For each pair these points are isolated locally by real analytic identity on a regular curve and are countable. Also discard all isolated points on each curve of the intersection with the compact set \(K\) of Proposition 389. These additions are countable.

At a remaining point the real curve in the characteristic surface has tangent perpendicular to the real and imaginary parts of the conormal \(m=n+i v\). In particular \(n\cdot Y'(0)=0\). There are nonzero \(s_j\to0\) with \(Y(s_j)\in K\). Substitution in (389.3) at this very normal gives (393.1) by Taylor expansion. Uniqueness of the curve germ and the fixed \(n\) leave only opposite choices of \(v\).

For the last assertion, in a regular ruled chart \(C(u)+b m(u)\) through the real point, project the real arc to \(u\). Its derivative is nonzero, since otherwise the nonzero real tangent would be a complex multiple of a null vector. On the arc the projective direction is one of the two null directions perpendicular to its tangent. Extend the arc by real analyticity in complex arclength. The projection is then locally holomorphically invertible, and by identity the ruled surface is obtained by taking that same normal null family over the complexified real arc, also in a neighborhood of the original complex contact.

Explicitly, choose parallel real orthonormal normals \(N,V\) to \(Y\), \(N(0)=n,\ V(0)=v\), by solving \(N'=-(N\cdot Y'')Y'\) and likewise for \(V\). They are real analytic by the equation and retain their orthonormality. Extend them holomorphically and write
\[
       m_\pm=N\pm iV,\qquad m_\pm'=\alpha_\pm Y' .
\]
The surface of this contact is \(a=0\) in the local coordinates
\[
        X=Y(s)+\tfrac12(a m_-(s)+b m_+(s)),\qquad
        h=1+\tfrac12(a\alpha_-+b\alpha_+).                           \tag{393.2}
\]
The metric is \(da\,db+h^2 ds^2\). On \(a=s=0\) the factor \(h\) never vanishes for \(|R+b|>R\), since
\(\Re\alpha_+(0)=-n\cdot Y''(0)\ge1/R\) gives \(|R-2/\alpha_+(0)|\le R\). Thus these coordinates are locally available along the full exterior part of the line as well as at the real point itself. A global one-to-one normal chart is unnecessary.



# Proposition 394. Transport of the fractional terms all the way to the real curve

## statement

Under Proposition 393, at a contact for a singular direction \(v\), take the coordinates (393.2). There exists a nonzero local Helmholtz solution at \(y\) on a cover \(a=t^q\), holomorphic in \(t,b,s\), of the form
\[
        W_v=h^{-1/2}\sum_{j=1}^{q-1} a^{j/q} A_{v,j}(a,b,s),        \tag{394.1}
\]
with the \(A_{v,j}\) holomorphic. Use the branch towards positive real \(a\). For every sufficiently small real \(b_0>0\), at \((a,b,s)=(0,b_0,0)\) the difference \(U-W_v\) on the exterior determination reached from the nearby real exterior extends holomorphically, without branching. If \(p\) is the smallest positive power index of \(t\) in \(\sqrt h W_v\) with nonzero coefficient as a germ, that coefficient is a function of \(s\) alone.

There is one such fractional germ for this determination at the real curve, independent of which contact along the singular direction was used. The two labels \(v,-v\) use interchanged normal coordinates. No claim that the entire field is regular in these coordinates at \(y\) is needed.

## proof

In (393.2) the field \(F=\sqrt h\,U\) satisfies
\[
                 4F_{ab}=D(a,b,s,\partial_s)F ,                     \tag{394.2}
\]
where \(D\) has analytic coefficients of order at most two and only differentiates in \(s\). Indeed the unscaled Laplacian is
\[
 4\partial_a\partial_b+2(h_b/h)\partial_a+2(h_a/h)\partial_b
                          + h^{-1}\partial_s(h^{-1}\partial_s).
\]
Conjugation cancels both first normal derivatives. At the contact the branch coordinate of Proposition 390 and \(a\) define the same regular characteristic hypersurface, so they differ by a nonvanishing analytic factor. Taking a local \(q\)-th root of that factor transfers the conclusion of Proposition 390 to the new coordinates.

At this end write \(F=F_{\rm int}+G\) by averaging over \(t\mapsto\omega t,\ \omega^q=1\), to get the integral-power part \(F_{\rm int}\), and subtracting. Both solve (394.2) on their covers, and \(G\ne0\) by singularity. In particular \(G(0,b,s)=0\) and
\[
                4G_{tb}=q t^{q-1}D(t^q,b,s,\partial_s)G .           \tag{394.3}
\]
For the first index present on the left the right side contributes zero at the corresponding differentiated degree, so that coefficient is independent of \(b\).

Choose a finite smooth or polygonal path in the \(b\)-plane from the contact to a small positive value and then to zero. Up to the last real endpoint take it in \(|R+b|>R\). Choose its lift so that the original exterior determination near the positive end agrees with the one obtained from the contact. This is possible by the connected double cover in Proposition 387. Take a continuous local choice of \(\sqrt h\) along the path, possible by (393.1)–(393.2). The \(a\) coordinate itself is fixed on this whole chain. At \(a=s=0\) on any compact exterior subpath the old side contains a common wedge (386.1) with \(s\) replacing \(z\), since \(m_+\cdot dX=da\) at \(s=0,a=0\) in the notation of the minimum-distance differential. Here \(m_+=n+i v\) at \(s=0\). Thus positive \(a\) gives a consistent choice for the root coordinate in following the old field.

The fractional terms can be carried to \(b=0\) independently of the old field's size there. In fact give (394.3) the data \(G(t,b_*,s)\) at the original contact parameter \(b_*\) and zero data at \(t=0\). Iterate
\[
  G(t,b,s)=G(t,b_*,s)
      +\tfrac14\int_{b_*}^b\int_0^t
              q u^{q-1}D(u^q,\beta,s,\partial_s)G(u,\beta,s)
                                                    \,du\,d\beta .
\]
Here integrals in \(b\) follow the chosen path, with local open neighborhoods to give analytic continuations. On a fixed thin chain along it all coefficients are bounded holomorphic for \(|s|<r\) and small \(t\), shrinking \(r\) to fit the initial datum too. For the \(l\)-th iterate pass from radius \(r\) to \(r/2\) in \(l\) equal losses. Each application of \(D\) costs at most \(C l^2/r^2\) by Cauchy estimates, taking \(r\le1\). Ordered path integration costs \(L^l/l!\) for a fixed length bound \(L\), including short local terminal variations, and the ordered \(t\)-integration costs \(|t|^{ql}/l!\). The product is geometrically summable for sufficiently small \(|t|\), since \(l^{2l}/(l!)^2\le e^{2l}\). The solution agrees with the initial one by local integration or the power series recurrence. It continues along the path, including at \(b=0\). No integral powers of \(a\) have been created since each operation preserves the nonzero residue classes of the exponents modulo \(q\). The first nonzero coefficient survives at every \(b\) as a germ in \(s\).

Subtract \(G/\sqrt h\) from the old field in the common wedges along any compact exterior subpath. This solves Helmholtz and has ambient continuation at the starting contact by the integral part. Propagate that continuation to each exterior point of the subpath by the fixed Cartesian Goursat argument of Proposition 387. Its use is legitimate on the difference: at the line the new \(a\) and the original linear characteristic coordinate have the same differential and coincide there, so in a smaller Cartesian wedge the root is well defined with the transported choice. More explicitly their difference is bounded by \(C(|a_{\rm lin}|+|z_{\rm lin}|)^2\) uniformly on the compact subpath, by Taylor expansion in those two variables. The resulting \(G/\sqrt h\) at the real endpoint gives (394.1), with the sign fixed by the transported square root. Any two such fractional parts agree at small positive \(b_0\): their difference there is an ordinary holomorphic germ as well as a sum of nonintegral powers on a common multiple cover. It must vanish. Identity continues this equality to \(b=0\).



# Proposition 395. Real branching forced by coverage of the singular directions

## statement

At a point of Proposition 393 suppose **every singular direction** of \(U\) in Proposition 388 admits an analytic zero contact as in Proposition 391. No contacts are required of the other directions. Then on a real exterior sector at \(y\), the actual measured total has the convergent representation
\[
                     U=U_0+\sum_{v\ {\rm singular}} W_v,             \tag{395.1}
\]
where \(U_0\) is a holomorphic Helmholtz germ through \(y\) and the one or two \(W_v\)'s are as in Proposition 394 in opposite normal coordinates. Thus the germ admits continuation around the real analytic curve in a punctured real neighborhood, with finite nontrivial change of branch. The continued values are bounded near the edge. The continuation cannot agree with a \(C^\infty\) function through \(y\) even on any open cone of directions pointing strictly outwards.

In particular, an original realizer having its entire closed material in this limiting ball is impossible under the coverage hypothesis at this point. More locally, any single-valued realization of the germ on an exterior sector must fail to be available along a complete small normal circle about the curve reached from that sector. This last implication requires an actual path of agreement, including when testing a compact source inside an unknown material.

## proof

Use the common analytic frame from Proposition 393. For the direction \(v\) denote the normal coordinate \(a\) of (393.2) by \(a_v\), so \(a_{-v}=b\). On real space the normal coordinates are conjugates. On the complex disk of (387.2) write the points in vector notation as \(Z=y+\lambda n+i\lambda w\), \(w\perp n,\ |w|\le1\). For sufficiently small \(\lambda>0\),
\[
              \Re a_v(Z)\ \ge\ \tfrac12\lambda(1-v\cdot w).        \tag{395.2}
\]
Indeed at the rim point corresponding to \(v\), \(a_v=0\) and its differential is \(m_+(0)\cdot dZ\), since the \(s\)-derivative of \(X\) there is parallel to \(Y'(0)\). The error from the linear expression \(\lambda(1-v\cdot w)\) is \(O(\lambda^2 |w-v|^2)\), and \(|w-v|^2\le2(1-v\cdot w)\). At a small outward shift of the entire disk by \(\delta n\) the lower bound gains at least \(\delta/2\) by continuity of the normal derivative. The same reasoning applies to the opposite sign.

Consequently all fractional solutions of Proposition 394, with the powers taken from the positive half-plane, are available over the interior disk and on those shifted closed disks. At a singular rim direction the matching term makes the difference holomorphic through the rim by Proposition 394. Any term of the opposite direction is already holomorphic there by (395.2). At every other rim direction the old field itself extends there, by the propagation in Proposition 387 and the definition of the singular directions. Thus the remainder has holomorphic germs on the entire closed disk with agreement from the exterior. Use (387.2) on that remainder to extend it through \(y\). In applying the wave formula, the intermediate disks have the same estimates with \(0\le\lambda-t\le\lambda\) and a strict positive shift, so the wave cone is available. Real starting points in a small open cone about the outward direction also work, shrinking the angular aperture to preserve the strict bound from the shift. This gives \(U_0\) and proves (395.1).

For a real normal circle around the arc the two normal coordinates wind oppositely. The finite power series classes therefore acquire their corresponding roots of unity. A cancellation of the full branch change as a germ is impossible: after complexification the two normal coordinates are independent, and a nonzero term in a fractional class in one of them has only integer powers of the other. The same argument after a common finite root substitution in both normal variables shows that the sum of the fractional terms cannot be an ordinary holomorphic germ. The representation is bounded on the finite cover since the exponents are positive.

For the smooth assertion, order the terms in the convergent expansions in \(a_v,a_{-v},s\) by total degree, counting fractional powers with their actual positive exponents. The least degree of a nonzero fractional part is nonintegral. Its homogeneous sum is nonzero on some ray of every open real cone on the branch in question. Otherwise analytic identity on an open totally real subset away from the arc and independence of the power classes would make that homogeneous sum identically zero. The analytic frame coordinates are a real analytic diffeomorphism on real space, so one may test on straight rays in these coordinates with the corresponding initial directions in the given cone. Subtraction of the ordinary analytic part leaves a leading nonzero noninteger power on such a ray, impossible for a smooth extension by Taylor's theorem.

For a material inside the limiting ball the exterior determination agrees with the actual physical solution on the entire real sphere exterior. At \(y\) it would be smooth from that side by the smooth sound-soft boundary problem or ordinary interior regularity of its own fluid. This gives the contradiction. Finally a single-valued analytic realization along a complete small normal circuit starting with the germ would preserve the germ at return by uniqueness of analytic continuation. This contradicts the nontrivial branch change above. The argument does not continue a solution across an unknown barrier merely because a circuit can be drawn geometrically.



# One-plane identification on every algebraic curve of physical wavevectors, including simultaneous changes of frequency and angle

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any original smooth reference \(A\). For a real wavevector \(p\ne0\) let \(k=|p|,\ d=p/k\), so the illumination is \(e^{ip\cdot x}\). On **each real algebraic curve of wavevectors** the set of points permitting even one different original competitor with the identical full complex column is locally polar in the complexified curve parameter on the regular real arcs. In particular its length is zero on every such curve. The competitors may depend arbitrarily on the point. This includes every displaced straight line, and permits both the frequency and incident direction to vary along a curve chosen after the reference has been fixed.

More precisely use a compact connected Riemann surface with meromorphic \(\lambda,p_1,p_2,p_3\), nonconstant \(p\), satisfying \(p\cdot p=\lambda^2\), and remove the finite set of their poles. On real arcs where \(p\) is real and \(\lambda>0\), the exceptional set is contained in a polar set of parameters (locally, including all the arcs at once). The algebraic formulation follows by taking projective normalization and adjoining the square root if necessary. Singular points of the original curves and isolated real points cost only a finite set. At a nonconstant parametrization ramification can likewise be discarded.

Only the one plane at the point in question is measured. This is an exceptional-set theorem. It leaves the original question at a single arbitrary prescribed point open.

## Proof

### The family and the free end

Denote the punctured parameter surface by \(M\), its points by \(t\). Bounded-above subharmonic functions on \(M\) are constant by removability at the punctures. We use the path lemma in the appendix for this \(M\). Write \(U_+\) for the true family with incident \(e^{ip\cdot x}\), continued with frequency \(\lambda\), and \(U_-\) for the family at \((-p,-\lambda)\). They are conjugate on real space at the physical parameters. Their meromorphic dependence, after clearing frequency poles by the factors \(h(\lambda),h(-\lambda)\) of the appended frequency proof, gives holomorphic spatial families on initial charts. In that proof the incident cutoff source is simply replaced by
\[
       f=(-\Delta-\lambda^2)(\psi e^{ip\cdot x})
\]
for the plus family, and with opposite signs for the minus family. The same meromorphic solution operators work on these sources. In detail, the zeros of \(h\) are chosen only in the lower half-plane to remove all possible poles of the localized solution operator of the fixed boundary problem, of sufficient orders, using the meromorphic Fredholm construction there. Upper half-plane and real regularity hold for arbitrary compact volume sources by the decaying resolvent in the upper half-plane, outgoing uniqueness and the layer construction on the real axis (including the static decaying solution). At negative real frequency use conjugation. Thus \(h(\lambda),h(-\lambda)\) never vanish simultaneously.

Use a real open patch of observation directions \(\omega\) chosen as follows. At each deleted point let \(m\ge1\) be the largest pole order of the entries of \(p\). The order \(q\) of a pole of \(\lambda\), taken as zero for finite \(\lambda\), satisfies \(q\le m\). Choose the patch with compact closure avoiding cancellation of the coefficient of order \(m\) in
\[
                              L(t)=\lambda(t)-p(t)\cdot\omega .
\]
This just avoids finitely many proper real analytic sets by the nonzero leading vector of \(p\). The end formulas for \(x=\omega/z\) are
\[
          U_\pm=e^{\pm i p\cdot\omega/z}
                     +z e^{\pm i\lambda/z} a_\pm(z,t).              \tag{V1}
\]
The \(a_\pm\) multiplied by the respective \(h\)'s are holomorphic through \(z=0\) locally in \(t\), on one fixed disk \(|z|<\epsilon\), also locally in complex angular coordinates. This follows by the compact-source formula in the appendix.

At fixed \(\omega\) let \(\mathcal C\) be the reduced union of common curve components of \(h(\lambda)U_+=h(-\lambda)U_-=0\) in \(0<|z|<\epsilon,\ t\in M\). They lie in
\[
             h(\lambda)h(-\lambda)
                 -z^2(h(\lambda)a_+)(h(-\lambda)a_-)=0 .            \tag{V2}
\]
There is no component with \(t\) constant. One of the factors \(h\) is nonzero, and dividing out its outgoing exponential would equate \(e^{\mp i L/z}\) to a function vanishing at zero, impossible even if \(L=0\). There is no component with \(z\) constant by (V2) at a fixed physical parameter for small \(\epsilon\). We assume a physical arc exists throughout the proof. As \(z\to0\), all points on \(\mathcal C\) escape compact subsets of \(M\). Indeed any finite limit must be a zero of one multiplier. In the nonconstant \(\lambda\) case these are isolated parameters. The constant case has none. Locally (V2) gives finitely many Puiseux branches in \(z\) about such a limit. Along each, after uniformizing \(z=w^a\), the equation for the sign with nonzero multiplier at the limit would equate an exponential of a meromorphic germ to a holomorphic function vanishing at zero. Neither a pole nor a removable exponent allows this. To apply the identity, decompose the reduced product equation into branches and use that every one-dimensional common component locally contains an open piece of such a branch. Thus, for small \(|z|\), the analysis can be done separately in each disjoint puncture disk with no points of the common curves near its outer circle.

### Counts and traces at a puncture

Use a local uniformizer \(u=0\) at a puncture. When \(q>0\) choose it so that \(\lambda=u^{-q}\) exactly. We record two polynomial bounds, with an exponent \(B<\infty\) which may be increased finitely many times.

1. For each \(z\) small and nonzero, on \(1/(2T)\le |u|\le 1/T\) the number of common curve points in that fiber with projection multiplicities is \(O(T^B)\), uniformly in \(z\), for \(T\) large.
2. On compact base disks in \(0<|z|<\epsilon\), in the same annulus, the area of that reduced curve for the metric \(|dz|^2+T^2 |du|^2\) is \(O(T^B)\).

Here are details for these assertions when no global bound on the multipliers has been assumed. Use the disk determinants of (5)–(6) of the frequency proof below, with frequency radius \(R_T=C T^m\) enlarged to cover the compact part of \(M\) and all puncture charts cut off at \(1/(8T)\) in their local coordinates, taking the maximum \(m\) over punctures for this purpose. On that region \(|p|+|\lambda|\le C' R_T\). Set
\[
  P_T=D_{R_T}(\lambda)D_{R_T}(-\lambda)
         -z^2 (D_{R_T}(\lambda)a_+)(D_{R_T}(-\lambda)a_-).
\]
It is holomorphic with \(\log |P_T|\le C T^b\) for some finite \(b\), on the indicated region times \(|z|<\epsilon\), by the same estimates as in (5) with the new incident norm at most \(\exp(C R_T)\). It vanishes on the common curve, by analytic continuation from parameters off the discrete poles. For constant \(\lambda\) one can take the determinants to be one and use directly the fixed physical solution operator. There is a fixed physical point \(t_0\) with
\[
                      \log |P_T(z,t_0)|\ge -C T^b
\]
uniformly in this \(z\)-disk after shrinking. In the nonconstant case choose \(t_0\) so \(I+K(\pm\lambda(t_0))\) of (6) are invertible, avoiding a discrete set by the invertibility at frequency zero. The finite determinant factor \(I+\Pi K V^{-1}=(I+K)V^{-1}\) at these two fixed frequencies has inverse of uniformly bounded norm, since \(V=I+(1-\Pi)K\) has bounded norm there. Its restriction to the finite projection space therefore has all singular values bounded below by a fixed positive number, and its rank parameter is at most polynomial in \(T\). At this point \(1-z^2 a_+a_-\) is bounded away from zero by (V1) on a smaller disk. This proves the lower bound.

For each \(z\) apply the submean inequality in the parameter coordinate to the nonnegative superharmonic deficit \(C T^b-\log |P_T(z,\cdot)|\), with the constant enlarged. From the bound at \(t_0\) we get integral bounds polynomial in \(T\) on a fixed compact core and then on the scaled annuli in each puncture. To spell out uniformity, cover paths from \(t_0\) to fixed puncture annuli by finitely many coordinate disks with smaller overlapping disks. An integral bound on a disk supplies a point of bounded deficit (up to a fixed factor) in any predetermined subdisk of a fixed relative radius. Use the mean inequality centered there on a larger disk still in the chart to get the next integral average bound. One can subdivide each path in equal small steps within coordinate charts with larger compact margins and change charts on a fixed overlap, with bounded area distortions. In the puncture chart repeat this on dyadic rings scaled to unit size. A fixed finite chain covers a ring and reaches a disk in the next one, using disks contained in a fixed enlargement away from zero. More explicitly, in each ring use radii at most one sixteenth of the inner radius, advance by at most one fourth of this disk radius and choose the averaging center within one fourth of the radius about the preceding center, using the mean inequality at up to twice that radius. The cost in integral averages is bounded by a fixed factor per ring. There are \(O(\log T)\) rings down to the desired annulus, including a fixed enlargement of it. Thus in the scaled coordinate \(Tu\) the integral of \(|\log|P_T||\) on an enlarged annulus is \(O(T^B)\) for a fixed finite \(B\), uniformly in \(z\).

The one-dimensional zero counting formula with a smooth cutoff on this enlarged annulus now gives assertion 1, since the common curve divides \(P_T\) locally and no fiber equation is identically zero. Integrating the log bound in \(z\) and applying Poincaré–Lelong with smooth cutoffs on a slightly enlarged compact base disk times the enlarged scaled annulus gives assertion 2 as in the appendix. Exponents can be uniform for the compact base disks, with constants depending on the disks.

We will use the following consequence. On an open region of the base consider the portion of the reduced curve at this puncture, possibly selected by angular inequalities with **no finite points on their cutting boundaries**, locally over the region. For any holomorphic weight bounded by \(C|u|^j\) there, \(j>B+2\), locally uniformly over the base, its sum over the fiber with multiplicities is holomorphic. This follows by summing the dyadic bounds and cutting off at \(|u|\simeq T^{-1}\): on the finite part use the Weierstrass trace, and the distributional \(\bar\partial\) of the sum with cutoff costs \(O(T^{B-j})\) because the cutoff has bounded differential in the stated scaled metric. Equivalently integrate by parts on the normalization against a compactly supported base test form as in the appendix. Uniform convergence on compact sets and the same argument apply for holomorphically varying exponents on compact subsets of the allowed range.
### A forbidden ray for a joint monomial

At the chosen puncture write \(L=c u^{-m}(1+O(u))\) with \(c\ne0\). We claim that for sufficiently small \(0<|z|<\epsilon\) the following monomial (multiplied by \(-i\) when \(q=0\))
\[
                             W=z u^{m-q}/c                            \tag{V3}
\]
on the common curve avoids the **positive** real ray. The case \(m=q\) is included. It is enough to argue for each fixed \(\omega\).

If \(q=0\), then the two signs of the fixed-obstacle resolvent at the finite limiting frequencies have at most meromorphic losses in \(u\). In case of constant frequency they are regular. Away from the puncture there are no other poles nearby, after shrinking. Both amplitudes are bounded by \(C |u|^{-b} \exp(C |u|^{-m})\) by the compact incident cutoff formula. Equation (V1) for both signs gives
\[
                   |\sin\arg(L/z)|\le C|z|
\]
on the common curve, since \(|L|\ge c'|u|^{-m}\). Thus the unrotated expression stays close in angle to the real axis. The unrotated expression avoids the positive imaginary ray, so the specified rotation gives the claim.

Let \(q>0\). Put \(z=e^{-x-iy}\), \(\theta=\arg u,\ \gamma=\arg c\). In particular \(\arg\lambda=-q\theta\). If \(|\Im\lambda|\ge e^{-x}\), use the sign with frequency in the upper half-plane. That multiplier is nonzero. The resolvent estimate proved in the appendix bounds that amplitude by \(\exp(C|u|^{-m}+2x+C)\), since \(|p|+|\lambda|\le C|u|^{-m}\). Thus on the common curve
\[
 \operatorname{sign}(\sin(-q\theta))\,
       \sin(\gamma+y-m\theta+\varepsilon(u))\le C(1+x)e^{-x},
                  \qquad |\varepsilon(u)|\le C|u|.                   \tag{V4}
\]
Indeed (V1) equates the modulus \(\exp(\pm\Im(L/z))\) to \(|z a_\pm|\). If \(|\Im\lambda|< e^{-x}\), we have instead
\[
                           |\sin(-q\theta)|\le e^{-x}.                \tag{V5}
\]
These estimates need no bound in the resonant half-plane.

Suppose \(W\) is positive real at points with \(x\to\infty\). By escape, \(u\to0\). Pass to limiting angles \(\theta_0,y_0\) modulo \(2\pi\). Then \(\gamma+y_0-m\theta_0\equiv-q\theta_0\), and (V4)–(V5) force \(\sin(-q\theta_0)=0\). There are just finitely many such pairs of angles. Fix one. We show the entire small angular box about that pair is empty for large \(x\).

Take a fixed integer \(j>B+2\), then \(\delta>0\) sufficiently small that \(j\delta<\pi/8,\ m\delta<\pi/8\). Put \(0<\sigma<\min(m\delta/4,\pi/8)\). Use the strip coordinate \(\xi=x+iY\) with \(y=y_0+Y,\ |Y|\le\sigma\) and the sector \(|\Theta|=|\theta-\theta_0|<\delta\). On its two cutting rays \(\Theta=\pm\delta\), the two sines in (V4) have the same sign and absolute values bounded below for large \(x\). This follows since after their common sign at the multiple of \(\pi\) is removed they are \(\sin(-q\Theta)\) and \(\sin(Y-m\Theta+\varepsilon(u))\). Thus the rays are free of the common curve, even with slight enlargement of the strip. On the upper horizontal edge \(Y=\sigma\) any \(\Theta<0\) gives these same equal signs with the second sine bounded away from zero. Only (V5) is then possible and \(\Theta\ge-C e^{-x}\) there. On the lower edge \(\Theta\le C e^{-x}\) by the opposite calculation.

Sum over the portion in the sector at this puncture:
\[
        T(\xi)=\sum \left(e^{-i\theta_0}u\right)^j
                                     \exp(-j e^{-\xi/2}) .           \tag{V6}
\]
By the trace assertion the sum is holomorphic through the horizontal edges. It tends uniformly to zero as \(x\to\infty\) by escape and the uniform dyadic bound. Every term has strictly positive real part. The additional angle \(j e^{-x/2}\sin(Y/2)\) makes every term have positive imaginary part on the upper edge and negative imaginary part on the lower edge, for all sufficiently large \(x\). Consequently
\[
       I(x)=\int_{-\sigma}^{\sigma}\Re T(x+iY)\,dY\ge0,\qquad
       I'(x)=\Im T(x+i\sigma)-\Im T(x-i\sigma)\ge0 .
\]
As \(I\to0\), there are no points in that sector over the open strip. This contradicts the sequence with limiting angles \(\theta_0,y_0\) and proves the slit claim.

### Complex powers remove all remaining sectors

In all cases sum over the puncture
\[
                          \sum u^j W^s,\qquad j>B+2
\]
with \(j\) an integer. Use \(0<\arg W<2\pi\) in the power, with the constant rotation specified above when \(q=0\). Every \(s\) with \(\Re s>0\) is allowed. The slit makes the summands single-valued and holomorphic on the curve even if its projection has infinitely many sheets. By the trace result these sums \(T_j(z,s)\) are holomorphic on the punctured base disk, jointly with \(s\). They satisfy
\[
                           |T_j(z,s)|\le C_{j,K}|z|^{\Re s}
                                \quad(s\in K\Subset\{\Re s>0\}),      \tag{V7}
\]
by \(m\ge q\) and the uniform count. Here the disk can be shrunk for this puncture but is independent of the exponent. Thus they extend at \(z=0\). The Taylor coefficient of each degree \(n\) is holomorphic in \(s\) by integration on a small fixed circle. By (V7) it vanishes on \(\Re s>n\), so vanishes identically. All traces are zero.

At \(s=1\) and fixed nonzero \(z\) it follows that \(\sum u^{j+m-q}=0\) for every integer \(j>B+2\). A discrete nonempty fiber with the given summability cannot have these vanishing moments. Indeed for a sufficiently large integer \(l\) the function \(\sum u^l/(1-wu)\) of \(w\) is meromorphic on the plane by normal convergence away from the locally finite reciprocals. At each reciprocal its residue is nonzero, since repeated points contribute identically. Its Taylor coefficients at zero would all vanish. Hence the fiber must be empty. This proves that no common curves occur for small \(|z|\), since there were only finitely many punctures.

### Propagation and the physical comparison

Choose a meromorphic linear combination \(\ell\) of \(p,\lambda\) plus a constant, having a pole at every deleted point, with finite zero set avoiding zeros of either multiplier. This is possible by avoiding finitely many linear constraints and countably many constant values. Then \(\ell:M\to\mathbb C\) is proper with finite fibers. The absence of common curves extends throughout one fixed punctured \(z\)-disk for the original observation patch, independent of \(\omega\). Indeed take the fixed small disk where (V2) is nonzero at the finitely many zeros of \(\ell\), using compactness of the closed angular patch. On that punctured disk the supremum of \(-\log|\ell|\) on common curve fibers, with empty value \(-\infty\), is subharmonic or identically \(-\infty\). Properness gives local upper bounds and upper semicontinuity, and the submean inequality at a maximizing root follows by taking the arithmetic average of the log moduli over its local Weierstrass cluster, harmonic by the nonvanishing product. The supremum is \(-\infty\) on an open punctured subdisk by the previous argument, hence everywhere.

On any spatial chart with both holomorphic multiplied families obtained from the end, form the union of the common hypersurface components of their zeros in the product with \(M\). Remove in the spatial base the zero sets of the plus family at the finitely many zeros of \(\ell\). Each is proper because the family there cannot vanish identically back at the end. In (V1), dividing out the outgoing exponential would give an exponential equal to a function zero at zero, which is impossible. The remaining spatial domain is connected. On it the very same fiber supremum is plurisubharmonic or identically minus infinity by the cluster argument. Thus a common hypersurface projecting dominantly to space gives roots over open subsets of every open spatial subchart. The conclusion propagates back along overlaps all the way to the free end. At a real spatial end point of the chosen open patch, any hypersurface root would give a common curve upon fixing \(\omega\) and restricting to \((z,t)\), since a single nonunit equation cuts out a curve there or vanishes identically. The latter case would imply both functions vanish throughout that product, already impossible. Thus over the real open patch there are no such roots. The plurisubharmonic supremum would be minus infinity on a real open set, impossible for a nontrivial such function by successive one-variable restrictions to coordinate disks. This excludes every dominant common hypersurface.

We finish exactly by the spatial resultant and competitor comparison arguments appended below, specifying the parameter changes. On a common chart every remaining common hypersurface projects to a stationary spatial zero hypersurface for all parameters: its projection has rank at most two, so at ordinary rank points it contains open parameter fibers, and analytic identity gives the assertion, extending by continuity. At any physical zero not universal in the parameter, use the spatial Weierstrass resultant in the appendix. One nonidentically zero spatial Taylor coefficient of that resultant as a function of the local curve parameter costs only a discrete exclusion. Countable charts and subcovers therefore give only a countable exclusion for open real zero surfaces to be stationary, including the charts of the physical reference fluid.

The path lemma applies simultaneously to the multiplied families on real continuation paths, since \(M\) has the bounded-above subharmonic Liouville property. At a physical parameter the conjugate continues along such paths together with the plus family, and both multipliers are nonzero there. Off a polar set all needed paths and branch equalities transfer as in the appended comparison. Thus for any two competitors at good parameters the true field on either side vanishes on every part of the boundary of the unbounded joint fluid lying inside that side's own fluid. Each nonempty omitted component gives a Dirichlet eigenfunction. With frequencies bounded above by an integer \(N\) its volume is at least \(c N^{-3}\), so again only countably many different competitors occur. For each different competitor a fixed nonempty omitted component for its pair with \(A\) has discrete spectrum. If \(\lambda\) is nonconstant this permits only countably many parameters. If \(\lambda\) is constant then the plane directions giving the same column for this fixed pair are finite: the true modes on the fixed component are independent for distinct directions by continuation to infinity and averaging squared sums of plane waves over large spheres, while the Dirichlet eigenspace is finite dimensional. Nonconstant meromorphic \(p\) has finite fibers on the compactification. This completes the countable enlargement of the polar exclusion.

### Included frequency and path proofs

The fixed-direction frequency proof provides the compact-source, determinant, spatial resultant and countability arguments used above. Its final appendix proves the path lemma.



# Every fixed reference and fixed incident direction have at most a polar set of exceptional positive frequencies

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any one such \(A\) and any prescribed real unit direction \(d\). The set of positive \(k\) allowing even one different original \(B\) with the identical full complex column at \(k,d\) is contained in a polar subset of the frequency plane. In particular it has length zero. Every competing solid may depend on the frequency. There is no symmetry, convexity, topology, analytic-boundary or a priori compactness requirement on the bodies. Only the single experiment at that \(k\) is given for identification. This leaves possible exceptional individual frequencies and does not resolve the unrestricted CB conjecture.

We prove a stationary-zero-patch assertion outside a countable set of frequencies in the actual fluid. The polar enlargement permits comparison of real continuation paths through different competitors. The argument below is for the frequency variable, which need not satisfy an exponential type bound for general complex frequencies.

## Proof

### Meromorphic dependence and two estimates on an end

Use complex frequency \(\lambda\). Write \(U(x,\lambda)\) for the continuation in frequency of the unit-plane total for \(A\), starting in the physical exterior. For real frequency the reflected family is \(U(x,-\lambda)\) for real \(x\), by uniqueness with the opposite radiation sign. We use the appended path lemma and its meromorphic layer argument. The physical family has no poles on the closed upper half-plane. Indeed at \(\Im\lambda>0\) the scattered wave can be calculated from the Dirichlet resolvent of the nonnegative exterior Laplacian at \(\lambda^2\), which is off its spectrum. More explicitly choose a smooth compactly supported real cutoff \(\psi=1\) near the closed solid. With \(p_\lambda=e^{i\lambda d\cdot x}\), the scattered wave is
\[
         s=-\psi p_\lambda+R_D(\lambda) f_\lambda,\qquad
         f_\lambda=(-\Delta-\lambda^2)(\psi p_\lambda).
\]
Here \(R_D\) inverts \(-\Delta-\lambda^2\) with zero boundary trace. This agrees with the meromorphic layer solution away from its integral-equation poles by decay and uniqueness, and removes any spurious poles there. Use a scalar entire multiplier \(h\) with zeros only at possible **lower** half-plane poles of that layer representation of sufficient orders. Any removals on the upper half-plane hold jointly in a fixed spatial end chart: the negative Laurent coefficients vanish on the real open end, hence identically by analyticity. Equivalently use the cutoff resolvent representation below. Then \(h\) has no zeros on the closed upper half-plane. The appended family lemma applies with this choice, since it requires only joint holomorphy on an initial end chart.

Fix a real open patch of unit directions \(\omega\) with \(\beta=1-d\cdot\omega>\beta_0>0\). Put \(z=1/r\) at \(x=r\omega\), with \(r\) initially real positive and large. For some fixed \(\epsilon>0\) the end expression is
\[
       U(\omega/z,\lambda)=e^{i\lambda d\cdot\omega/z}
                      + z e^{i\lambda/z} a(z,\omega,\lambda),         \tag{1}
\]
where \(a\) is holomorphic through \(z=0\) and meromorphic in frequency. The product \(h(\lambda)a\) is jointly holomorphic on \(|z|<\epsilon,\lambda\in\mathbb C\). These assertions follow by the layer expansion in the appendix or by the following free volume representation. Cut the scattered wave off to zero in a large ball and retain it near infinity. Its free source is supported in a fixed annulus in the true exterior, by applying \(-\Delta-\lambda^2\) to this cutoff wave. The free outgoing potential of that source agrees near infinity by uniqueness, first at positive frequencies and then meromorphically. The amplitude in (1) uses the kernel with
\[
           \text{distance}=z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}
\]
on the branch near one, removing \(z e^{i\lambda/z}\) from the kernel. The difference of the distance and \(1/z\) stays bounded in this disk for the fixed source annulus. These formulas also hold in local complex \(\omega\)-charts of the quadric.

We need two estimates. The frequency in the second estimate is unrestricted.

* For \(\Im\lambda\ge1\),
\[
                  |a(z,\omega,\lambda)|\le C e^{C|\lambda|}.          \tag{2}
\]
The spectral theorem gives \(\|R_D(\lambda)\|\le(\Im\lambda)^{-2}\) since the distance of \(\lambda^2\) to \([0,\infty)\) is at least \((\Im\lambda)^2\). Use the compact source formula above, the bound \(C(1+|\lambda|)^2 e^{C|\lambda|}\) on the incident cutoff source, and local elliptic estimates on a slightly larger annulus to bound the cutoff commutator. This proves (2).
* For each fixed small nonzero \(z\), the number of points, counted with reduced component multiplicities of intersection with that \(z\)-fiber, on the common **curve part** of
\[
              h(\lambda)U(\omega/z,\lambda)=
              h(-\lambda)U(\omega/z,-\lambda)=0                     \tag{3}
\]
in \(|\lambda|\le L\) is bounded by \(C(1+L)^b\) for absolute finite exponent \(b\) independent of \(z\). Constants may depend on the body. Here the curve part is formed in the two variables \(z,\lambda\).

We prove the second estimate in detail to avoid a global growth hypothesis on a chosen pole-clearing factor. Any curve in (3) is contained in
\[
         h(\lambda)h(-\lambda)
          -z^2(h(\lambda)a(z,\omega,\lambda))
                       (h(-\lambda)a(z,\omega,-\lambda))=0.           \tag{4}
\]
It has no component \(\lambda\) constant. For a fixed nonzero \(\lambda\), at least one of the two multipliers is nonzero, and (1) for that sign would equate a nonconstant exponential in \(1/z\) to a function holomorphic at zero after division by its outgoing factor. At zero frequency the incident term is one and the scattered term \(O(z)\). No component has \(z\) constant either, by evaluation at zero frequency for \(\epsilon\) small. In particular every such curve is also contained in the product equation using **any** local holomorphic denominators clearing \(a\) and its reflected frequency, by restriction to frequencies off their zeros and then analytic identity.

Here is a polynomial count using finite-dimensional determinants on disks. Fix a large radius \(L\ge2\). We produce on \(|\lambda|<2L\) a scalar denominator \(D_L(0)=1\), holomorphic with
\[
          |D_L(\lambda)|+|D_L(\lambda)a(z,\omega,\lambda)|
                                  \le \exp(C L^b)                     \tag{5}
\]
for a possibly enlarged finite \(b\), uniformly for \(|z|<\epsilon\). Use the Hilbert space of \(L^2\) exterior sources in a fixed sufficiently large ball, supported by zero extension. Let \(R_D(0)\) solve the decaying exterior Poisson problem with zero Dirichlet data. It maps these sources boundedly into \(H^2\) on bounded pieces up to the smooth boundary. For instance use the free Newton potential and harmonic boundary correction, or the homogeneous Dirichlet energy space by Sobolev and Lax–Milgram followed by local boundary regularity. The latter solution has a decaying harmonic expansion on the end, since it belongs to \(L^6\) there. Take smooth compact cutoffs \(\chi_1,\chi\) equal to one near the obstacle, with \(\chi=1\) near \(\operatorname{supp}\chi_1\), supported well inside the source ball. Put
\[
 \begin{split}
       Ff&=-\Delta((1-\chi_1)R_D(0)f),\\
       {\cal P}(\lambda) f
          &= \chi R_D(0)f+(1-\chi)R_0(\lambda)Ff ,
 \end{split}
\]
where the first expression is on all space by zero extension and \(R_0\) is the free outgoing kernel. \(F\) maps boundedly to free compact sources inside the same ball. At zero, \(R_0(0)Ff=(1-\chi_1)R_D(0)f\) by harmonic uniqueness. Thus \({\cal P}(0)=R_D(0)\). Direct differentiation gives
\[
      (-\Delta-\lambda^2){\cal P}(\lambda)=I+K(\lambda),\qquad
      K(\lambda)=-\lambda^2\chi R_D(0)
              +[-\Delta,1-\chi](R_0(\lambda)-R_0(0))F .             \tag{6}
\]
In particular \(K(0)=0\); this is a holomorphic compact operator on the indicated source space. On the frequency disk the norm of \(K\) and the local \(H^1\) operator norm of \({\cal P}\) on fixed bounded sets are at most \(\exp(C L)\), directly by the kernel and its integrable first derivative, or local elliptic regularity.

There is one orthogonal projection \(\Pi_L\) of rank at most \(C L^b\) with
\[
                     \|(1-\Pi_L)K(\lambda)\|\le1/2
                         \qquad(|\lambda|<2L).
\]
In the closed upper half-plane the cutoff free resolvent maps into local \(H^2\) with polynomial norm: its kernel is bounded in modulus by the Newton kernel, then use the equation and interior estimates. Consequently the corresponding terms of (6) have \(H^1\) norm on the bounded source region at most \(C(1+L)^b\). The same holds with \(-\lambda\) in that half-plane. A fixed polynomial-size range approximating this bounded \(H^1\) family within \(1/4\) in \(L^2\) is obtained by bounded Sobolev extension to a box and cell averages on a grid of sufficiently small inverse polynomial mesh, by Poincaré on the cells. For the remaining free resolvent difference in the lower half-plane, the kernel of \(R_0(\lambda)-R_0(-\lambda)\) is a constant times \(\sin(\lambda |x-y|)/|x-y|\). On our bounded sets its Taylor sum through \(C_1 L\) terms, with \(C_1\) sufficiently large, approximates this kernel and its first spatial derivatives with arbitrarily small fixed error uniformly on the disk. This follows from the factorial tail using bounded distances and the polynomial derivatives of \(|x-y|^{2j}\), including at zero. It is a polynomial in \(x\) of degree \(O(L)\). Include the range of these polynomials acted on by the fixed commutator in the projection space, allowing for the bounded \(F\). This proves the assertion with a common space for both half-planes. Exponents denoted \(b\) can be enlarged finitely throughout these estimates.

Factor
\[
       I+K=(I+\Pi_L K V^{-1}) V,\qquad V=I+(1-\Pi_L)K .
\]
Here \(V^{-1}\) is holomorphic of norm at most two. Use \(D_L\) equal to the determinant of the first factor on the range of \(\Pi_L\), so \(D_L(0)=1\). By the adjugate formula and the triangular blocks with identity on the quotient, \(D_L(I+K)^{-1}\) is holomorphic with norm \(\le\exp(C L^b)\) for some fixed \(b\). The determinant has the same bound. Apply \({\cal P}\) to this cleared inverse on \(f_\lambda\) in the cutoff formula, with the original source ball chosen to include all fixed cutoffs. This agrees with the physical formula after multiplying by \(D_L\) by uniqueness for real frequencies near zero and analytic identity. It bounds the cleared field in local \(H^1\) on the source annulus. The free volume representation now proves (5).

Replace \(h(\pm\lambda)\) by \(D_L(\pm\lambda)\) in (4). This holomorphic function is bounded by \(\exp(C L^b)\), and at \(\lambda=0\) has modulus at least \(1/2\) by the static bound, on shrinking the fixed \(\epsilon\). Thus Jensen's formula on a circle of radius between \(3L/2\) and \(2L\) gives the second estimate. A reduced common curve contributes at most the fiber multiplicities of this equation by local divisibility. This explains why the bound has no positive power of \(1/|z|\).

### Escape of the common curves and a logarithmic strip

Fix \(\omega\) as above. On the union \(\mathcal C\) of common curve components of (3), one has
\[
                            |\lambda|\to\infty\quad(z\to0).           \tag{7}
\]
Indeed a bounded sequence on such curves has a limit over a zero \(\lambda_*\) of \(h(\lambda)h(-\lambda)\) by (4), necessarily nonzero. Near this point (4) has finitely many local Puiseux branches \(\lambda=\lambda(w)\), \(z=w^q\), holomorphic at zero since the limiting fiber is isolated there. After shrinking, off \(z=0\) the reduced branches are smooth and separate locally, with possible holomorphic repetition removed. A common curve there must give the identity of (3) on an open part of one branch and hence throughout its punctured parameter disk. Use the sign with multiplier nonzero at \(\lambda_*\). Removing the outgoing factor gives \(e^{\mp i\beta\lambda(w)/w^q}\) equal to a holomorphic function through zero. Its essential singularity is impossible. This proves (7).

Write \(r=e^\xi=1/z,\ \xi=x+i y\) and work for \(x\) sufficiently large in a strip \(|y|\le\theta\), where \(\theta>0\) will be small. By (7) we use only \(|\lambda|>1\). On the curve, for \(\Im\lambda\ge1\), (1)–(3) and (2) give
\[
                    \beta\,\Im(\lambda e^\xi)\le C|\lambda|.
\]
For \(\Im\lambda\le-1\) use the same bound with \(-\lambda\). Replace \(\lambda\) by \(\kappa=\lambda\) or \(-\lambda\) chosen with nonnegative real part, and write \(\alpha=\arg\kappa\in[-\pi/2,\pi/2]\). The two bounds together say that for \(|\Im\kappa|\ge1\),
\[
                     \operatorname{sign}(\alpha)\sin(\alpha+y)
                                                        \le C e^{-x}.
\]
For \(|y|\le\theta<\pi/8\) this means \(\alpha\) is between \(0\) and \(-y\), up to errors \(O(e^{-x})\) at the endpoints. To handle \(|\Im\kappa|<1\) **with the same exponential accuracy in \(x\)** we give the additional estimate. For \(0<|\Im\kappa|<1\) the upper sign resolvent bound in (2) gains a factor at most \(C|\Im\kappa|^{-2}\), by the identical spectral proof. If \(|\Im\kappa|<e^{-x}\), then \(|\alpha|\le C e^{-x}\). Otherwise the additional logarithmic cost is at most \(2x+C\), giving an error \(O((1+x)e^{-x})\). Real \(\kappa\) causes no error. We conclude uniformly that
\[
          \min(0,y)-C(1+x)e^{-x}\le \arg(1/\kappa)
                          \le\max(0,y)+C(1+x)e^{-x}.                 \tag{8}
\]
In particular no imaginary-axis ambiguity remains.

Choose an even integer \(j>b+2\) and \(0<\theta<\pi/(8j)\). Form the sum over \(\mathcal C\) at \(z=e^{-\xi}\), with fiber multiplicities,
\[
                T(\xi)=\sum_{\lambda} e^{-j e^{-\xi/2}}\lambda^{-j}.  \tag{9}
\]
The polynomial counting estimate and (7) bound the absolute sum uniformly and give convergence to zero uniformly as \(x\to\infty\) in this strip. The sum is holomorphic also locally across the horizontal edges, using (7) in the punctured disk. Indeed at any base point separate all roots up to a large circle missing the fiber. On a sufficiently small base disk the finite sum inside is holomorphic by the Weierstrass trace formula, with the remainder uniformly small by the polynomial count. For clarity, this local approximation with possibly shrinking disks can be justified by the following distribution argument. On a fixed compact base disk away from \(z=0\), use a smooth cutoff in \(\lambda/L\), one up to \(L\), zero beyond \(2L\), with derivative \(O(1/L)\). The trace is a continuous sum, by finite local Weierstrass charts and continuity of symmetric sums. Its distributional \(\bar\partial\) arises only from the cutoff. We verify that this tends to zero.

On each such base disk the area of the reduced common curve in the product of the disk and \(|\lambda|\le 2L\), using the metric \(|dz|^2+|d\lambda|^2/L^2\), is \(O(L^b)\), increasing the fixed counting exponent \(b\) if necessary **before** choosing \(j\). Indeed (4) with a disk denominator \(D_{4L}\) yields a holomorphic defining multiple in the coordinates \(z,\lambda/L\) on the product \(|z|<\epsilon,\ |\lambda/L|<8\), with log modulus bounded above by \(C L^b\) and bounded below at the origin by a constant. The logarithm has \(L^1\) norm \(O(L^b)\) on compact subsets by the submean estimate for plurisubharmonic functions, or by integration over centered product circles whose mean is at least the origin value. By the Poincaré–Lelong formula and a fixed smooth nonnegative test cutoff equal to one on the desired compact set, this bounds the area of its zero divisor with multiplicities, hence of the reduced subcurve. In the scaled metric the cutoff derivative is bounded. Testing the \(\bar\partial\) of the pushed-down trace against a compactly supported base form, or integrating by parts on the curve normalization, now gives \(O(L^{b-j})\) from the transition annulus, since \(|\lambda^{-j}|\le L^{-j}\). There is no inner boundary term because the curve avoids zero there, and the holomorphic prefactor in (9) is bounded on the test chart. Thus the uniformly convergent traces give a holomorphic sum. The argument is local in the base coordinate, hence applies in \(\xi\).

Every nonempty summand in (9) has strictly positive real part by (8) and the chosen angle, since \(j\) is even and the additional argument in units of \(j\) is \(e^{-x/2}\sin(y/2)\). On the upper horizontal edge every term has strictly positive imaginary part and on the lower edge strictly negative imaginary part, by dominance over the error in (8). Thus
\[
           I(x)=\int_{-\theta}^{\theta}\Re T(x+i y)\,dy\ge0,\qquad
           I'(x)=\Im T(x+i\theta)-\Im T(x-i\theta)\ge0 .
\]
Uniform decay gives \(I(x)\to0\), hence there are no roots on those curves in this open strip. In fact there are no common curves anywhere in \(0<|z|<\epsilon\) after shrinking \(\epsilon\) if needed. As in the projection argument below, the supremum of \(-\log|\lambda|\) on the common curve fibers is subharmonic, with value \(-\infty\) on empty fibers, since at zero frequency (4) is nonzero on the disk. It is already \(-\infty\) on an open subset, so is identically so. The initial disk for this last conclusion can be chosen uniformly for the original angular patch by the zero-frequency estimate. The onset of the empty strip itself did not need to be uniform.

### No moving zero surface in space and frequency

Use spatial charts and real continuation chains of the appendix with the multiplier \(h\). The second family is the first with \(\lambda\) replaced by \(-\lambda\), using its own multiplier \(h(-\lambda)\). For real \(\lambda\) their real spatial zeros coincide, and the multiplied germs extend jointly on the charts being considered. The same holds on charts of the actual fluid independently of the path lemma.

We claim there is no common local hypersurface germ projecting dominantly onto the spatial coordinates on any of these charts. On a connected chart \(X\) take the closed analytic union of the codimension-one components of the simultaneous zero set in \(X\times\mathbb C\). Omit the zero set in \(X\) of the first function at frequency zero, a proper analytic subset by continuation back to the end. On the resulting connected domain the fiber supremum of \(-\log|\lambda|\) on this union is plurisubharmonic or identically minus infinity. Indeed fibers do not contain zero, are discrete, and the supremum is upper semicontinuous and locally bounded above by compactness in bounded parameter disks. At a maximizing root take the Weierstrass cluster there. The average of \(-\log|\lambda|\) over the cluster is pluriharmonic by the product of the roots, giving the submean inequality for the maximum. This also proves the one-variable version used above.

If there were a dominant common hypersurface on any chart, the supremum would not be identically minus infinity. Every nonempty open subchart would then contain a point with a root, projecting locally with an open image by Weierstrass. Propagate this observation backwards on each chain of overlaps to the physical end, and then to charts around any sufficiently distant real free-end patch. This contradicts the preceding conclusion on radial curves. Indeed a common hypersurface passing over a real point in the indicated end patch restricts, with \(\omega\) fixed there, to a nonunit equation in \(z,\lambda\), giving a common curve of (3). An identically vanishing restriction would force the whole radial product to be common zeros, impossible at zero frequency. Thus over a real open end patch the supremum would be minus infinity throughout, impossible by the totally real slice argument in the appendix.

It follows that on each chart the only common hypersurfaces are spatial ones independent of frequency. At a regular point of a reduced equation a nonzero frequency derivative would give a forbidden graph. Otherwise the frequency tangent preserves the regular locus locally, giving product patches, and identity in frequency and then on each irreducible germ gives vanishing for all frequencies there. At a simultaneous real zero which is not such a universal zero there is no common hypersurface germ. For positive real frequency neither spatial function is identically zero by continuation to infinity. Prepare both by Weierstrass in a real spatial axis of finite order for both. Their resultant is nonzero as a holomorphic germ in the remaining two spatial coordinates and frequency, since a common factor would give a common hypersurface. Exclude the discrete set where one chosen nonzero spatial Taylor coefficient of that resultant vanishes in frequency, locally. For every other frequency a smooth real open surface patch of simultaneous zeros in that neighborhood is impossible: its projection in the two base coordinates has finite fibers by preparation, hence rank two somewhere by the constant rank theorem, forcing vanishing of the resultant on an open real set and thus identically in the spatial base. Take a countable subcover of the nonuniversal points and countably many charts. Thus outside a countable set every real open zero patch in any of the charts vanishes at all real frequencies. On the physical fluid alone this conclusion requires no path exclusion.

### From patches to all competitors

Also exclude the polar set of the appended path lemma. Use the countable charts there for real paths, with rational real centers, and the end germs of \(A\). For a good frequency \(k_i\), take any body \(B_i\) realizing the same complete column and put \(G_i=G_{B_i}\). The whole family of \(A\) continues single-valuedly on \(G_i\), since this is true at \(k_i\) and the path lemma transfers all paths and all branch identities. One may first move together along the reference end to a point beyond any chosen bodies. On that exterior the member at \(k_i\) is the actual \(B_i\) field. Given two such bodies at possibly different good frequencies, the families agree on the unbounded common component \(E\). At each point of \(G_i\cap\partial E\), the smooth wall of \(B_j\) has a patch in \(G_i\) with its local fluid side in \(E\). There the continued member at \(k_j\) vanishes by its true trace. By stationarity on the continuation chart the member at \(k_i\) also vanishes. Use this in both directions, without identifying hidden chambers.

Every nonempty component \(W\) of \(G_i\setminus\bar E\) thus has a nonzero Dirichlet mode at \(k_i^2\) given by that true field. Its restriction belongs to \(H^1_0(W)\) by cutting off at small modulus: use a cutoff zero up to \(\epsilon\), one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\), and use the bounded field and gradient up to the smooth own wall, continuity with zero traces at every frontier point, and dominated convergence. Nontriviality follows by continuation to infinity. Sobolev on zero extension and the energy identity give volume at least \(c k_i^{-3}\) with a universal constant.

For each positive integer \(N\), only countably many distinct bodies can occur at good frequencies at most \(N\). The set of pairs of their compact closed materials and compact walls is discrete in the product Hausdorff metric. Otherwise take a sequence of different such bodies converging in this metric to a member of the set. Outside any sufficiently small outward tubular enlargement of that smooth limiting solid the exterior is connected by collar isotopy and belongs to each pair's unbounded common exterior eventually. Compact subsets of the limiting open material lie inside the approximating materials eventually by positive clearance from the walls and convergence of the closed materials. Thus both omitted regions are in an arbitrarily thin fixed collar for late terms. This is impossible since distinct smooth one-sided solids have at least one open protrusion beyond the other's closure and thus a nonempty omitted component of volume at least \(c N^{-3}\). The compact-pair space is second countable by approximation with rational finite sets, proving countability.

For a fixed \(B\ne A\), take one nonempty omitted component of this pair. At any matching frequency the same trace and cutoff reasoning supplies a nonzero Dirichlet mode on this fixed bounded open set. Its spectrum is discrete by compact embedding of \(H^1_0\) by zero extension into a ball. Only countably many frequencies can therefore occur for this \(B\). Taking the countable union over the bodies and bounds \(N\) and adding the polar exclusion proves the assertion.

### Appended continuation argument



# One plane tests all spatial continuation paths and branch coincidences of a fixed smooth scatterer outside a pluripolar set

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such reference \(A\) without an analyticity or genericity condition on its shape. Only the measurement for a single plane is given. We make a statement about which paths and branches this datum detects, not about the numerical values for other illuminations.

Use one of the following sets of parameters:
* all positive frequencies and real unit directions;
* all directions at **any one prescribed** \(k>0\);
* all positive frequencies for **any one prescribed** \(d\).

For each choice there is an exceptional set \(P_A\), locally pluripolar in its own complexified parameters. It has real parameter measure zero. For the last choice it is polar in frequency. The set may depend on the choice. Fix any experiment outside that exceptional set.

1. Consider the analytic total-field germ at a fixed real point on the free end, determined by the single full complex column and the given plane. Along **every** spatial path from there in \(\mathbb C^3\) on which this germ continues, the germs for **all** the parameters in the chosen set continue. For any two such paths with the same endpoint, equality of the two resulting germs for the one experiment implies equality for every parameter. Both assertions are equivalences if stated as a test against the entire family, since the experiment belongs to it. They include arbitrary real paths, paths through zeros and all sheets reachable from the specified germ. On each lifted chart there is joint holomorphic dependence, with continuation to all complexified parameters after multiplication by one scalar entire pole-clearing factor in frequency. This factor can be chosen nonzero on the entire real frequency axis. No finite complexity or prescribed list of paths is required.
2. For either choice allowing variation of direction, the conclusions include incident angular distributions of every finite order at each available positive frequency. For the full parameter choice they include **all exterior harmonic Dirichlet responses to harmonic polynomial incidence** at frequency zero, using decaying scattered solutions. The fixed-direction varying-frequency choice also includes the capacitary experiment with incident constant one at zero. Coincidence of branches always refers to the corresponding family member on the two paths.
3. In particular if any original \(B\) matches this one column, the entire indicated family for \(A\) admits single-valued continuation from the free end throughout \(G_B\). In any hidden common-fluid chamber, agreement of the physical fields of this experiment is equivalent to agreement throughout that chamber of the two continuations of every family member of \(A\), one via \(G_A\), one via \(G_B\). There is **no** assertion of a zero trace of the other family members on \(B\).
4. Simultaneously at all real centers, the smallest exterior-ball continuation radii read from this one column equal the suprema of those radii for the family, allowing the auxiliary incidences of item 2 in the suprema. In particular the profile of radii for a fixed solid is the same outside a locally pluripolar exception in the chosen parameters. Likewise, for every connected real open set containing the end, single-valued continuation from infinity for this one experiment is equivalent to single-valued continuation for the whole family there.

This is conditional on the stated parameter exclusion, which is not imposed in the original CB problem. The result does not prove that one of the two obstacles in a hypothetical collision can be treated as generic at the prescribed experiment.

## Proof

### A continuation lemma for holomorphic families

Let \(M\) be a connected second countable complex manifold on which every bounded-above plurisubharmonic function is constant (allow also the identically minus infinity function). Consider a scalar function jointly holomorphic on \(M\times V\), with \(V\) a connected spatial neighborhood in complex Euclidean space, with a fixed spatial base point. We show that outside one locally pluripolar set of parameters, the corresponding spatial germ tests all continuable paths and all germ coincidences for the entire family.

First work at a point \(z_0\) of any already constructed common spatial chart, with a polydisk of fixed radius \(r_0>0\) there for **all** parameters and joint holomorphy. Take the homogeneous Taylor polynomials \(P_j(\lambda,h)\) of degree \(j\) in \(h=z-z_0\), with parameter \(\lambda\in M\). Put
\[
         u_j(\lambda)=j^{-1}\log\max_{\|h\|_\infty\le1}
                              |P_j(\lambda,h)|,\qquad j\ge1 ,
\]
with \(\log 0=-\infty\). These are plurisubharmonic by the submean inequality for a maximizing vector and upper semicontinuity. Cauchy estimates on compact parameter neighborhoods give local uniform upper bounds and
\[
             \limsup_j u_j \ \le\ -\log r_0
\]
locally in the sense of upper regularization of the limiting tails. Indeed for every smaller radius \(r\) one has \(u_j\le-\log r+(\log C)/j\) on each compact neighborhood by one-variable Cauchy along \(h\).

Let \(w_N=(\sup_{j\ge N}u_j)^*\) be the upper semicontinuous regularization. By the plurisubharmonic envelope theorem and the Bedford–Taylor theorem that negligible sets are pluripolar (e.g. Błocki, Theorem 3.1.2, https://academicweb.nd.edu/~jdiller/teaching/archive/spring11_80380/blocki1.pdf ), \(w_N\) is plurisubharmonic and equals the unregularized supremum off a locally pluripolar set. An identically minus infinity tail is harmless. These are local statements on coordinate balls, and we use the usual countable-union property of locally pluripolar sets there. The decreasing limit is plurisubharmonic or identically minus infinity and bounded above by \(-\log r_0\), so is a constant \(w\) on \(M\). Thus everywhere
\[
                       \limsup_j u_j\le w ,
\]
with equality off one locally pluripolar set. For every \(b>w\) and compact parameter set, all tails are eventually bounded by \(b\) there, by compactness and the decreasing upper semicontinuous \(w_N\). This also works for every finite \(b\) when \(w=-\infty\). Consequently the series converges normally jointly on \(M\) times the open polydisk of radius \(R=\exp(-w)\), possibly infinite, on all compact subsets. Off the exception this is the exact polydisk Taylor radius. Indeed any holomorphic extension to a larger concentric polydisk would contradict the Taylor growth formula by Cauchy's estimate. In particular the disk for all parameters extends as far as the disk for one parameter off the exception.

Now choose the initial common polydisk about the base point small enough to lie in \(V\). At every point with rational real and imaginary coordinates in that disk apply the preceding step. Make a new chart for each rational radius less than its common Taylor radius, keeping the history of the chart even when two polydisks intersect. Repeat over all finite generations. This is a countable collection with a countable union of exceptions. For every pair of charts with nonempty intersection, either the jointly holomorphic functions agree on the intersection for all parameters, or the set of parameters at which their spatial functions agree on it is contained in a proper analytic zero set. Indeed choose a fixed point of the intersection at which the difference is not identically zero in the parameter. Exclude those zero sets too. Polydisk intersections are connected, so agreement of spatial germs anywhere in one suffices.

This construction sees every path of the one tested member outside the resulting exception. For details, a continuation along a compact path interval is represented by successive spatial functions on finitely many open neighborhoods of successive subarcs, agreeing near their successive transition points. Subdivide further so that each subarc has diameter much smaller than its distance to the complement of its representing neighborhood, which is possible by compactness and uniform continuity. Starting with the initial chart, take a rational center in it arbitrarily near the initial path point in the overlap of agreement. The tested member has its Taylor disk there at least up to the distance to the complement of the next representing neighborhood. Hence a rational radius large enough to contain the subarc with margin, and small enough to stay in that neighborhood, occurs in the next generation. The chart agrees with the tested function along that subarc by Taylor identity. At its endpoint repeat using a nearby rational center in the overlap of agreement. This yields a simultaneous continuation through the final point. The same procedure for a second path uses the comparison of endpoint charts already made, and detects germ equality. This proves the lemma. All arguments concern spatial analytic elements, without global single-valued assumptions.

### An entire parameter space for the physical germ

Use \(M=\mathbb C\times\mathcal Q\), \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\), or \(\mathcal Q\) or \(\mathbb C\) for the two restricted choices. These have the Liouville property of the lemma. On each complex frequency line this follows by the subharmonic Liouville theorem. On the smooth connected affine quadric use the complex rotation flows \(d\mapsto\exp(tS)d\) for arbitrary complex skew-symmetric matrices \(S\), entire in \(t\in\mathbb C\). A bounded-above plurisubharmonic function is constant along each flow. The tangent vectors span since for \(b\cdot d=0\) one can use \(S=b d^t-d b^t\). The flow orbits are therefore open and the quadric is connected, so constancy follows.

We give details of the fixed spatial neighborhood for these unbounded parameter spaces. On the true wall use the outgoing kernel \(\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)\), with the Laplace kernel at zero, and take the combined double layer minus \(i\) times the single layer, using the normal into the fluid. The exterior trace is \(\tfrac12 I+K_k-i S_k\) in the usual double and single layer notation. On a smooth compact surface the last two terms are compact on continuous densities and depend holomorphically in operator norm on all complex \(k\). For instance off the diagonal this is immediate, and both kernels are bounded on compact frequency sets by \(C/|x-y|\) on the surface, using the quadratic vanishing of the normal chord for the double layer. Uniform smallness of the deleted diagonal part gives the assertions by approximation. We use the classical smooth-surface layer jump formulas and elliptic regularity for the Dirichlet problem. For the homogeneous integral equation the density is smooth by the order-minus-one smoothing of the two surface operators on a smooth surface, or by the standard weakly singular layer bootstrap. At real nonzero \(k\) the zero exterior trace gives a zero exterior field by uniqueness, with incoming uniqueness at negative \(k\), and at zero use decay and harmonic uniqueness. The interior trace is then minus the density and the interior normal derivative is \(i\) times that trace by the jump formulas. The imaginary part of Green's identity gives zero interior trace, so the density vanishes. The Fredholm alternative gives invertibility at every real \(k\), including zero.

By analytic Fredholm theory the inverse is meromorphic in the whole frequency plane with poles in a discrete set, of finite order at each pole. Choose an entire multiplier \(h(k)\) by the Weierstrass product theorem with zeros precisely there, of sufficient orders. It is nonzero on the real axis. The boundary data \(-e^{ikd\cdot y}\) are jointly holomorphic with values in continuous functions on the wall. Thus the densities multiplied by \(h(k)\) are jointly holomorphic on all \(M\). Near any fixed real free-end point, the complex distance roots to the whole wall have single-valued determinations positive on the real part of a sufficiently small common polydisk. The integral, plus the multiplied incident term, gives the required joint holomorphic function there. This works without any bound on the growth of the inverse as \(k\) tends to complex infinity. The physical parameter spaces are maximally totally real analytic submanifolds of these complex parameter spaces. Locally pluripolar sets meet them in measure zero. One can see this by straightening such a submanifold by holomorphic coordinates, then using one-variable polarity on real intervals and induction by slices: if a plurisubharmonic function is \(-\infty\) on a set of positive real measure, a positive measure of real base slices have positive length, hence are identically \(-\infty\) in the last complex variable; then for each fixed last complex coordinate apply induction. Use a countable local cover.

Apply the lemma and divide by \(h(k)\) at the real parameters. This proves item 1. In fact the multiplied family on the continued charts still satisfies the corresponding Helmholtz equation by analytic identity. Adding or subtracting an entire incident field does not affect paths or agreement of branches of any particular member.

### Auxiliary solutions and competitors

A distribution on the compact real sphere may act on the holomorphic family in direction on every common chart at any available real frequency, by derivative estimates on compact sets. The resulting continuations agree on all required overlaps and start as the true linear scattering response by the integral equation. For the full parameter choice let \(Y_m\) be any spherical harmonic of degree \(m\). Integrate the incidence with density \(Y_m(d)\) and take the coefficient of \(k^m\) at zero. This gives a nonzero constant multiple of the solid harmonic \(|x|^mY_m(\hat x)\) for \(Y_m\ne0\), by the spherical plane expansion or the harmonic addition formula. All lower coefficients vanish by orthogonality. The density of this integrated scattering solution likewise vanishes through degree \(m-1\) since the inverse is holomorphic at zero. Thus its coefficient of degree \(m\) is precisely the decaying Laplace scattered solution for that harmonic polynomial incidence, with the same constant multiple, directly by the zero-frequency layer formula. These coefficients exist on every continued chart by joint holomorphy and \(h(0)\ne0\). Harmonic polynomials are sums of such solid harmonics. For a fixed direction evaluation at zero directly gives the constant incidence. This proves item 2.

If \(B\) gives the tested column, the germ continues single-valuedly through \(G_B\) by Rellich and the true solution there. Every path in that connected open set from the free end has a spatial analytic continuation by interior analyticity. If needed, move the base point to a larger real radius along the fixed free end of \(A\), beyond both bodies, using that same initial path in all comparisons. The lemma gives the continuation of the entire family on \(G_B\) and path independence, since the tested germ has both properties. In any component of \(G_A\cap G_B\) compare paths through the two exteriors to an interior point. Apply the coincidence statement and unique continuation on that component. There is no use of connectivity of the common fluid. The same reasoning applies to every connected open set containing the end, including each strict exterior of a closed ball, even if chosen after the experiment. The infimum of the radii of these exteriors agrees with the supremum of the family infima: first the tested member belongs to the family, and every radius strictly larger than its infimum works simultaneously by restriction and the lemma. This proves items 3 and 4.

