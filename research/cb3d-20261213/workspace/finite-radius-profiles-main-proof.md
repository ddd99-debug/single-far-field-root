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

