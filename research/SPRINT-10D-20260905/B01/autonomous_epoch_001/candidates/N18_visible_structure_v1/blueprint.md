# Scope and definitions

This is a scoped necessary condition for the original fixed-incidence problem. It does not prove universal uniqueness and does not construct an equal-data pair.

Fix the prescribed $k>0$ and $d\in S^2$, with incident coefficient exactly one. An admissible obstacle is a bounded open set $D\subset\mathbb R^3$ with smooth one-sided boundary and connected exterior $G_D=\mathbb R^3\setminus\overline D$. Its physical total field is $U_D=e^{ikx\cdot d}+u_D^s$, with zero Dirichlet trace and outgoing scattered field. Smooth boundary elliptic regularity gives $U_D\in C^\infty(\overline{G_D})$ locally near every finite boundary point, in the usual one-sided sense.

For two such obstacles define $E$ as the unbounded connected component of $G_{D_1}\cap G_{D_2}$. A common boundary point is called visible here precisely when it belongs to $\partial E$. A transverse common boundary point has two distinct tangent planes. Its unoriented acute dihedral angle $\alpha$ lies in $(0,\pi/2]$. The order of $U$ at a boundary point is the least total derivative order with a nonzero one-sided jet there.

# cited theorem thm:elliptic-strong-continuation

## statement

Let $\mathcal O\subset\mathbb R^n$ be connected and open, with $n\geq3$. Let $A(x)$ be a real symmetric matrix whose entries are Lipschitz continuous, and suppose that some $\lambda\in(0,1)$ satisfies
\[
\lambda|\xi|^2\leq \xi^T A(x)\xi\leq\lambda^{-1}|\xi|^2
\quad(x\in\mathcal O,\ \xi\in\mathbb R^n).
\]
Let $v\in H^1_{\mathrm{loc}}(\mathcal O;\mathbb R)$ be a weak solution of
$\operatorname{div}(A\nabla v)=0$. If at one $z_0\in\mathcal O$
\[
\int_{B_r(z_0)}v^2=O(r^N)\quad\text{as }r\downarrow0
\quad\text{for every positive integer }N,
\]
then $v$ vanishes identically in $\mathcal O$.

## source and context

This is the strong unique-continuation conclusion of Nicola Garofalo and Fang-Hua Lin, *Monotonicity Properties of Variational Integrals, $A_p$ Weights and Unique Continuation*, Indiana University Mathematics Journal 35 (1986), 245–268.

- paper_id: GarofaloLin1986_Monotonicity
- theorem_id: Theorem 1.2(i)
- arXiv id: not applicable
- DOI: 10.1512/iumj.1986.35.35015
- [Primary paper](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf)
- Local PDF/text: downloads/fixed-incidence-20260907T220853Z/GarofaloLin1986.pdf and .txt.

The paper's equation (1.3) is the real divergence-form weak equation stated above, with Lipschitz and uniform-ellipticity assumptions (1.1)–(1.2). Its infinite-order definition (1.7) is the displayed local $L^2$ condition. Section 2 proves a corrected-frequency monotonicity estimate; Section 3 derives doubling (Theorem 1.3) and iterates that estimate to prove Theorem 1.2(i). These definitions, the relevant proofs, and the dimension requirement have been checked. We apply the theorem on a small connected ball in dimension four after an explicit reflection construction; no boundary version of the theorem is assumed.

# lemma lem:physical-components-and-common-field

## statement

Neither $\operatorname{Re}U_D$ nor $\operatorname{Im}U_D$ vanishes identically on any nonempty open subset of $G_D$. Equal full complex far fields for $D_1,D_2$ imply $U_{D_1}=U_{D_2}$ in $E$.

## proof

The real and imaginary parts solve the real Helmholtz equation. Interior unique continuation here follows from harmonic analyticity: if $(\Delta+k^2)w=0$, then $w(x)e^{ks}$ is harmonic in the additional real variable $s$, hence real analytic. Vanishing on an open set therefore extends throughout a connected domain.

The outgoing scattered field is $O(1/|x|)$ at infinity. For completeness, outside a sphere containing the obstacle, Green representation by its smooth Cauchy data uses the outgoing fundamental solution $e^{ik|x-y|}/(4\pi|x-y|)$ and its normal derivative on that fixed sphere. Their expansions at infinity give this estimate uniformly in direction. Thus along the ray $x=td$, $t\to+\infty$,
\[
U_D(td)=e^{ikt}+O(t^{-1}).
\]
At $t=2\pi n/k$, the real part tends to one; at $t=(2\pi n+\pi/2)/k$, the imaginary part tends to one. Neither component is identically zero, so interior unique continuation gives the first assertion.

For the second, the difference of scattered fields is outgoing outside a ball and has zero far field. Expanding its smooth trace there in spherical harmonics, the outgoing radial solution in degree $\ell$ is a multiple of the spherical Hankel function $h_\ell^{(1)}(kr)$. Its leading outgoing coefficient is a nonzero constant times that multiple. Orthogonality of the spherical harmonics and zero far field make every multiple zero. The difference therefore vanishes outside the ball, and interior unique continuation extends the equality to $E$. This also explains exactly the Rellich uniqueness fact used here.

# lemma lem:finite-boundary-order

## statement

For each nonempty admissible $D$, the physical field $U_D$ has finite vanishing order at every point of $\partial D$. Moreover, there is a finite integer $M_D$ bounding these orders on the entire boundary.

## proof

It suffices first to show that a nontrivial real Helmholtz solution $u$, smooth up to a smooth boundary patch on which $u=0$, cannot have all jets zero at a boundary point $p$.

Write a boundary normal chart as
\[
x=\Phi(y,t)=\gamma(y)+t\nu(y),\qquad y\in\mathbb R^2,\quad t\geq0,
\]
where $\nu$ points into the local exterior and $t=0$ is the boundary. Shrink the chart so it is a smooth diffeomorphism and all coefficient bounds below are uniform. Introduce another variable $s$ and set
\[
v(y,t,s)=u(\Phi(y,t))e^{ks}.
\]
The function $u(x)e^{ks}$ is harmonic in $(x,s)\in\mathbb R^4$ for $t>0$. Pullback of the Euclidean Dirichlet integral gives
\[
\operatorname{div}(A\nabla v)=0,\qquad
A=|\det J|J^{-1}J^{-T},
\]
where $J$ is the Jacobian of $(y,t,s)\mapsto(\Phi(y,t),s)$.

This is a real symmetric smooth uniformly elliptic matrix on a sufficiently small half-ball. Boundary normal coordinates satisfy
\[
\partial_t\Phi\cdot\partial_{y_a}\Phi
=\nu\cdot(\partial_{y_a}\gamma+t\,\partial_{y_a}\nu)=0.
\]
The added $s$ coordinate is orthogonal to the original coordinates as well. Consequently every entry coupling the normal coordinate $t$ to a different coordinate is identically zero throughout the chart, not merely zero on $t=0$.

Let $R(y,t,s)=(y,-t,s)$. On a small full ball centered at $(y(p),0,0)$ define $A_e(y,t,s)=A(y,|t|,s)$ entrywise, and let $v_o$ be the odd extension of $v$ in $t$. The block property just proved means that this even extension is exactly the reflected divergence coefficient matrix. It is Lipschitz, real symmetric, and uniformly elliptic. Because $v$ has zero trace at $t=0$, $v_o\in H^1$.

Here is also the weak equation across the reflecting plane. For a compactly supported smooth full-ball test function $\psi$, substitution $t\mapsto-t$ in the negative half gives
\[
\int A_e\nabla v_o\cdot\nabla\psi
=\int_{t>0} A\nabla v\cdot\nabla(\psi-\psi\circ R)=0.
\]
The final test has zero trace on $t=0$ and compact support away from the remaining half-ball boundary. It is an allowed test by $H^1_0$ approximation in the half-ball. Thus there is no interface distribution or missing boundary source.

If every one-sided jet of $u$ at $p$ were zero, smooth Taylor estimates would give $|u(x)|\leq C_N|x-p|^N$ on the closed local exterior for every $N$. After the smooth coordinate change, multiplication by $e^{ks}$ and odd extension, the corresponding estimates imply
$\int_{B_r}v_o^2=O(r^N)$ for every $N$. The cited theorem applies with $n=4$ and the checked matrix $A_e$; it gives $v_o=0$ in the full ball. Hence $u=0$ on an open exterior subset. Interior unique continuation then gives $u=0$ throughout its connected exterior, a contradiction for either physical real component by the preceding lemma.

In particular $U_D$ has finite order at each boundary point. To obtain a uniform bound, suppose otherwise and choose $p_j\in\partial D$ with order tending to infinity. Compactness of $\partial D$ gives a subsequence converging to $p$. Work in one smooth boundary chart near $p$. Every fixed derivative of $U_D$ is continuous up to the boundary and vanishes at all sufficiently late $p_j$, so it vanishes at $p$. All jets would therefore vanish at $p$, which was excluded. This proves the finite bound $M_D$.

# lemma lem:two-harmonic-planes

## statement

Let $P$ be a nonzero complex homogeneous harmonic polynomial of degree $m$ in three real variables. If $P$ vanishes on two distinct planes through the origin meeting at acute angle $\alpha$, then
\[
\alpha/\pi=p/q
\]
for relatively prime positive integers $p,q$, and $q\leq m$.

## proof

First consider reflection $\sigma$ across one zero plane. The harmonic polynomial $P+P\circ\sigma$ has zero value and zero normal derivative on that plane. Any harmonic polynomial $H$ with those two properties is zero: writing
$H(y,t)=\sum_{j\geq0}t^j H_j(y)$ gives $H_0=H_1=0$ and the recursion
\[
(j+2)(j+1)H_{j+2}=-\Delta_y H_j.
\]
Every coefficient vanishes. Thus $P\circ\sigma=-P$ for either plane reflection.

The product of the two reflections is a rotation through angle $2\alpha$ about their intersection line. It leaves $P$ invariant. If $\alpha/\pi$ were irrational, iterated rotations would be dense in the full circle of rotations about the line. Continuity would make $P$ invariant under all such rotations. But each plane reflection fixes the axial coordinate and the distance from the axis, so rotational invariance would also make $P$ even under that reflection. Its oddness forces $P=0$, a contradiction.

Write $\alpha/\pi=p/q$ in lowest terms. At fixed axial coordinate and cylindrical radius, the restriction of a degree-$m$ polynomial is a trigonometric polynomial in the azimuthal angle, with frequencies between $-m$ and $m$. Rotation invariance forces each nonzero frequency $j$ to satisfy $e^{2\pi i jp/q}=1$, hence $q$ divides $j$. Reflection oddness excludes a zero-frequency term. Some choice of radius and axial coordinate gives a nonzero trigonometric polynomial because $P\neq0$. It has a nonzero frequency with $q\leq |j|\leq m$, as required.

# theorem thm:visible-crossing-angle

## statement

Fix the prescribed $k>0,d\in S^2$ and the coefficient-one incident plane wave. Suppose two arbitrary admissible obstacles $D_1,D_2$ have equal full complex far fields. Let $E$ be the unbounded component of $G_{D_1}\cap G_{D_2}$.

At every transverse point
\[
p\in\partial D_1\cap\partial D_2\cap\partial E,
\]
the acute dihedral angle $\alpha(p)$ between the two tangent planes satisfies
$\alpha(p)/\pi\in\mathbb Q$. Its reduced denominator is no greater than the vanishing order of either physical field at that point, and hence no greater than
$\min(M_{D_1},M_{D_2})$ for finite integers depending on the two obstacles.

The angle is constant on any connected subset of these visible transverse intersection points. This assertion neither restricts the original class to transverse intersections nor asserts that such an intersection must exist.

## proof

Fix such a point $p$. Smooth defining functions $h_1,h_2$ can be chosen positive on the respective local exteriors. Transversality says their gradients at $p$ are linearly independent. Append one smooth coordinate along the intersection curve; the inverse function theorem gives a local coordinate box in which the common exterior is exactly the connected wedge $h_1>0,h_2>0$. Because $p\in\partial E$, this wedge meets $E$ after the box is shrunk. Being connected and contained in $G_{D_1}\cap G_{D_2}$, the whole local wedge lies in $E$.

The common-field lemma shows $U_{D_1}=U_{D_2}$ in this wedge. Approaching its face $h_2=0,h_1>0$ and using the zero boundary trace of $U_{D_2}$ proves that $U_{D_1}$ vanishes on the adjacent half-patch of $\partial D_2$ lying inside $G_{D_1}$. It also vanishes on its own full boundary patch $\partial D_1$.

Let $m$ be the finite boundary order of $U_{D_1}$ at $p$. Taylor expansion from the exterior gives
\[
U_{D_1}(p+x)=P_m(x)+o(|x|^m),
\]
where $P_m\neq0$ is homogeneous of degree $m$. The Helmholtz equation, differentiated up to the boundary from its valid side, implies $\Delta P_m=0$: the degree-$m-2$ term of $\Delta U+k^2U$ is $\Delta P_m$, and all lower jets of $U$ vanish. For $m=1$ harmonicity is automatic.

Curves in the zero patch of $\partial D_1$ show that $P_m$ vanishes on its tangent plane. Curves in the zero half-patch of $\partial D_2$ show vanishing on an open half of its tangent plane. The restriction of a polynomial to a plane vanishing on a nonempty planar open set is zero on the whole plane. Thus the two-harmonic-planes lemma applies and proves that $\alpha(p)/\pi$ is rational, with denominator at most $m$.

The argument with $D_1,D_2$ interchanged gives the bound by the second field's order. The preceding finite-order lemma supplies the finite uniform integers $M_{D_j}$.

Finally $\alpha(p)$ is a continuous function of the two smooth tangent planes on the transverse set. The continuous image of a connected set in $\mathbb R$ is an interval. An interval contained in $\pi\mathbb Q$ has only one point. Hence the angle is constant on any connected subset as stated.

# lemma lem:factor-at-a-positive-gap-disk

## statement

Let a real Helmholtz solution u be smooth on the closed upper side of a smooth graph z=f(y), and zero on that graph. Assume that u has finite Taylor order at every graph point under consideration. Let w be a smooth real function, allowed to change sign. Suppose an open base disk B_r(x) consists of points with w>0, q is on its boundary with w(q)=0 and grad w(q)=0, and

\[
u(y,f(y)+w(y))=0\qquad(y\in B_r(x)).
\]

Assume the disk and these graph points lie inside the given smooth chart and exterior strip. Then this configuration is impossible.

## proof

Flatten the lower graph and write

\[
\widetilde u(y,t)=u(y,f(y)+t)=t a(y,t),\qquad
a(y,t)=\int_0^1\partial_t\widetilde u(y,st)\,ds.
\]

The function a is smooth for t>=0, including t=0, and a(y,w(y))=0 on the disk. Let m be the finite first order of u at (q,f(q)). Its physical leading homogeneous polynomial P_m is nonzero and harmonic, by the degree m-2 part of the Helmholtz equation. Under the derivative J of the flattening map, the leading term is P_m(J(Y,T))=T A_(m-1)(Y,T), where A_(m-1) is the leading term of a.

For every xi with (x-q) dot xi>0, the points q+s xi belong to B_r(x) for all sufficiently small s>0. Since w(q)=0 and grad w(q)=0, their gap is o(s). Taylor expansion of a at (q,0), followed by division by s^(m-1), gives A_(m-1)(xi,0)=0. This holds on an open half-plane, so A_(m-1)(Y,0) is identically zero. Consequently P_m is divisible by the square of a nonzero linear form. A harmonic polynomial with such a factor is zero: in coordinates where that form is z, write P=sum_j z^j P_j and use P_0=P_1=0 and (j+2)(j+1)P_(j+2)=-Delta_y P_j. This contradicts P_m nonzero. This proof also covers m=1 and gaps flat to all orders.

# lemma lem:small-angle-exclusion-near-tangency

## statement

Let D1,D2 be an arbitrary equal-full-data pair in the original physical class. Put E equal to the unbounded component of their common exterior. At a common tangency point p, whether initially known to be visible or not, there is a neighborhood V in which every visible common boundary point is tangent.

## proof

The fully proved preceding boundary-order and visible-angle results give finite integers M1,M2. At every visible transverse point, the acute angle is alpha=pi a/b with positive relatively prime integers a,b and b<=M=min(M1,M2), hence alpha>=pi/M. The acute angle between the smooth tangent planes tends to zero at p. Shrink V so that their angle is less than pi/M wherever both graph patches are compared at a common point in V. There are then no visible transverse points in V. This argument makes no assertion about hidden intersection points.

# lemma lem:same-oriented-visible-tangency

## statement

For an arbitrary equal-data pair, if p belongs to both boundaries and to partial E and their outward normals agree at p, then those boundaries coincide in a neighborhood of p, with the same interior side. All points of that common local patch are visible.

## proof

Choose a small cylinder about p in which the boundaries are graphs z=f1(y), z=f2(y), with both interiors below. Put w=f2-f1. Choose a fixed top level above both graphs; the common exterior within the cylinder is the cap

\[
C=\{(y,z):\max(f1(y),f2(y))<z<z_{\rm top}\}.
\]

After shrinking the base, C is connected: every point can be moved vertically to a common level above both graphs and then horizontally. Because p is visible, C meets E. Thus C is contained in E. Every nearby common graph point is consequently visible. The small-angle lemma allows us to shrink again so that every zero of w has grad w=0.

Where w>0, the upper graph lies in G1 and is in the boundary of C. Rellich equality U1=U2 in E and continuity therefore give U1(y,f1(y)+w(y))=0. Suppose the positive set P={w>0} and the zero set Z={w=0} both meet the connected base. Choose an interior boundary point q0 of P and a small closed disk about it contained in the base. Select x in P sufficiently close to q0. A nearest zero q to x lies in that disk; the open disk of radius r=|x-q| about x lies entirely in P and remains in the chart. These claims follow by choosing x within one quarter of the enclosing radius of q0; q0 is itself a zero, so every candidate farther outside the chosen disk is more distant than q0. At q, grad w(q)=0 by the preceding paragraph. The factor-at-a-positive-gap-disk lemma applied to Re U1 gives a contradiction. Finite boundary order of this real component follows from the complete physical finite-order proof already included above.

The base has the zero p, so P must be empty. Interchanging D1 and D2 gives the same conclusion for {w<0}. Hence w is identically zero on a smaller connected base. Their interior sides agree by construction, and the common cap proves visibility of the full local patch.

# lemma lem:no-oppositely-oriented-visible-tangency

## statement

For an arbitrary equal-data pair, no visible common point can have opposite outward normals.

## proof

Suppose p were such a point. Choose coordinates and a small cylinder so that D1 lies below z=f1(y), D2 lies above z=f2(y), and both graphs are tangent at p. Write w=f2-f1. The local common exterior is the possibly disconnected thin gap

\[
W=\{(y,z):f1(y)<z<f2(y)\}.
\]

Only base points in P={w>0} occur in W. Shrink the cylinder so that every visible intersection in it is tangent, by the small-angle lemma. Visibility of p supplies points of E in W arbitrarily close to p. Choose such a point whose base x is so close to the base of p that the following nearest-zero disk stays strictly inside the chart. Since w=0 at the base of p, a nearest zero q to x exists in the chart, with r=|x-q| bounded by the distance from x to that base. Then B_r(x) is contained in P.

The whole gap over B_r(x) is connected: it is the image of B_r(x) times (0,1) under the continuous homeomorphism

\[
(y,s)\longmapsto(y,f1(y)+s w(y)).
\]

It contains the chosen point of E, and it is a subset of G1 intersect G2. Hence it is contained in E. At the endpoint q the graphs meet. Points of this gap tend to (q,f1(q)), so that endpoint is visible. By our small-angle exclusion it is tangent, which in graph coordinates says grad w(q)=0.

For every y in B_r(x), the field U1 is defined up to the upper graph from its exterior and equals U2 in the gap. Its value on that upper graph is therefore zero. Take u=Re U1. It has finite boundary order at (q,f1(q)) and is smooth in the whole upper strip over its own graph. The factor-at-a-positive-gap-disk lemma now gives a contradiction. Thus the assumed visible opposite-normal contact cannot exist.

This proof does not assume that the entire thin gap is connected or visible. Only the disk-containing gap component is placed in E, and its nearest-zero endpoint is shown to be visible before the angle bound is used.

# lemma lem:compact-visible-intersection-structure

## statement

For an arbitrary equal-data pair, the visible common boundary K=partial D1 intersect partial D2 intersect partial E is the disjoint union of:

1. finitely many entire common connected boundary components, with agreeing outward normals; and
2. finitely many disjoint smooth embedded closed curves, each everywhere transverse, with constant acute angle a rational multiple of pi whose reduced denominator is at most M=min(M1,M2).

Either part can be empty. No assertion about hidden intersections is made.

## proof

The set K is compact. Let S be the subset on which the outward normals agree. It is closed in each compact boundary. The same-oriented tangency lemma shows that S is also open in each boundary, since a whole local patch coincides and is visible. Therefore S is a union of entire connected components of both smooth boundaries. Each compact smooth boundary has finitely many connected components: connected coordinate patches give an open cover, a finite subcover exists, and each such patch belongs to one component. Thus S is the finite common-component part in the statement.

Every remaining point of K is transverse, since equal tangent planes would give either agreeing normals (already in S) or opposite normals (excluded). Call this remainder T. The angle bound alpha>=pi/M shows T is closed in K and therefore compact; a sequence of its points cannot approach angle zero. Near any point of T, smooth defining functions h1,h2 with linearly independent gradients put the common exterior in the connected wedge h1>0,h2>0. Since the point is visible, this wedge is in E, so the whole nearby intersection curve is visible. Consequently T is a smooth embedded one-dimensional compact manifold without boundary.

For clarity, such a manifold has finitely many connected components by a finite cover of connected coordinate intervals. Each component is a circle. One elementary justification of the latter fact uses the nowhere-zero smooth tangent field nu1 cross nu2 along the component. Its complete integral curve is locally an interval and its orbit is open. Orbits partition the connected component into open subsets, so one orbit covers it. If that orbit had no period, its parameterization by R would be a bijective local homeomorphism onto a compact space, hence a homeomorphism, which is impossible. Its period subgroup is therefore nonzero and discrete, giving the circle R/(a Z) for a>0. This also supplies smooth embedded closed parameterizations. Finally the preceding visible-angle theorem makes the angle constant on every connected such curve and gives the stated denominator bound.

# proposition prop:closed-crossing-curve-scope-test

## statement

A closed transverse intersection curve, finite vanishing order, and independent real and imaginary Helmholtz components do not by themselves contradict the local nodal geometry of the preceding theorem.

## proof

This is an auxiliary entire field, not the physical one-plane solution. Write r=|x| in Cartesian coordinates (x1,x2,z), and let

\[
j_2(t)=\left(\frac{3}{t^3}-\frac1t\right)\sin t-\frac{3}{t^2}\cos t,
\qquad
V(x)=\frac{j_2(kr)}{r^2}\,z(x1+i x2).
\]

The removable expression at r=0 is defined by its Taylor series, since j_2(t)=t^2/15+O(t^4). The factor j_2(kr)/r^2 has a convergent series in r^2, so V is real analytic everywhere. The polynomials z x1 and z x2 are homogeneous harmonic of degree two. For such a polynomial H2,

\[
\Delta\big(a(r)H_2(x)\big)
=\big(a''(r)+6a'(r)/r\big)H_2(x),
\]

and the displayed formula for j2 satisfies the radial equation which makes (Delta+k^2)V=0. This identity can also be checked by differentiating the elementary sine-cosine formula. It continues through the origin by smoothness.

At t=pi, j2(t)=3/pi^2>0, whereas at t=2pi its value is -3/(4pi^2)<0. Thus there is t0 between pi and 2pi with j2(t0)=0. This zero is simple: the second-order radial differential equation has smooth coefficients for t>0, and simultaneous zero value and first derivative would force its nonzero solution to be identically zero by uniqueness for a linear ODE.

The field V vanishes on the sphere r=t0/k and the plane z=0. They meet on an embedded closed circle at angle pi/2. Along that circle the factor x1+i x2 is nonzero, the radial zero is simple, and the leading local term is the product of two perpendicular real linear forms times a nonzero complex coefficient. Its order is exactly two. The real and imaginary parts are linearly independent: their leading origin polynomials z x1 and z x2 are independent. At infinity V is O(1/r), and consequently V-exp(ik x dot d) cannot be an outgoing field with the O(1/r) far-field asymptotics of the original physical problem. It is expressly not an admissible equal-data pair.

This exact model leaves the physical incoming/outgoing compatibility as a further obligation; the compact crossing-curve conclusion alone cannot establish alternative A.

# theorem thm:visible-intersection-rigidity-for-arbitrary-smooth-pairs

## statement

Fix the originally prescribed k>0 and d in S2 and incident field exp(ik x dot d) with coefficient one. Let D1,D2 be any bounded open subsets of R3 with C-infinity one-sided boundaries and connected exteriors. Do not assume either obstacle or boundary connected, and impose no nesting, analyticity, convexity, symmetry, or size restriction. Suppose their physical sound-soft outgoing solutions have exactly equal full complex far-field functions in the same normalization. Let E be the unbounded connected component of their common exterior, and let K=partial D1 intersect partial D2 intersect partial E.

At every tangent point of K the outward normals agree and the boundaries coincide on a neighborhood with the same interior side. In particular visible opposite-normal tangencies cannot occur. The entire set K consists of finitely many whole common connected boundary components and finitely many transverse smooth embedded closed curves. On each such curve the acute dihedral angle is constant and is a rational multiple of pi. Its reduced denominator is no greater than either field's finite uniform boundary vanishing-order bound.

This is a scoped necessary-condition theorem for completely general equal-data pairs. It does not exclude the remaining transverse curves, hidden intersections, distinct separated boundaries, or extra disjoint components. It is not original alternative A and constructs no pair for alternative B.

## proof

The complete finite-order and crossing-angle proofs appear earlier in this document, including the precise Garofalo-Lin strong unique-continuation theorem, its source identifiers and its instantiated reflection construction. The factor-at-a-positive-gap-disk lemma uses those finite orders and the physical Helmholtz equation. The same-oriented and opposite-oriented tangency lemmas treat both possibilities for the two outward normals at a tangent point. The compact-structure lemma then proves every global structural assertion. The exact auxiliary model in the scope test shows why the resulting geometric restriction does not complete the original problem. No coordinate or amplitude normalization changes the prescribed physical field or data.
