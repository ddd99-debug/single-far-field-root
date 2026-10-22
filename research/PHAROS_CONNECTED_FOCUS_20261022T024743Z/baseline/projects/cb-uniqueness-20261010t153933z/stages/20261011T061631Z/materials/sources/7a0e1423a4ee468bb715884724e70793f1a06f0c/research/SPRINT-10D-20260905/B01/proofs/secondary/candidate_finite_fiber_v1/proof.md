# Candidate provenance and exact scope

This complete scoped proof extends the explicitly supplied and independently verified C4 boundary-order/angle theorem. Its complete supporting proof is reproduced below, followed by new one-sided contact arguments. The supplied source remains immutable. The primary Garofalo–Lin PDF has also been downloaded and its hypotheses and strong-continuation proof read in this workspace. No analyticity across an obstacle boundary is assumed. The terminal uniqueness/counterexample alternatives remain unresolved.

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
- Local PDF/text: downloads/fixed-incidence-20260907T223124Z/GarofaloLin1986.pdf and .txt.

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

# proposition thm:visible-crossing-angle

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

# lemma lem:tangent_ball_zero_graph

## statement

Let $q$ be a point of a smooth graph $t=f(y)$ in three-dimensional Euclidean coordinates, $y\in\mathbb R^2$. Let $u$ be a complex Helmholtz solution on its upper side, smooth up to the graph and zero on it. Assume that $u$ has finite vanishing order at $q$. There cannot exist a second smooth graph $t=g(y)$ with the following properties: the two graphs are tangent at $q$; a planar open ball $B$ has the projection $q'$ on its boundary; and throughout $B$ one has $g>f$ and $u(y,g(y))=0$. Only a neighborhood of $q'$ in the ball and graphs is required.

## proof

Translate and rotate Euclidean coordinates so $q=0$, the common tangent plane is $t=0$, and $f(0)=g(0)=0$, $df(0)=dg(0)=0$. The graph property is preserved near the point; the open set of directions entering a tangent planar ball is preserved under this smooth change of projected coordinates. Equivalently one may use that open set of inward tangent directions in the following argument, rather than the shape of the transformed ball.

Flatten the first graph by $t=f(y)+s$ and put $v(y,s)=u(y,f(y)+s)$, $s\ge0$. Since $v(y,0)=0$, one-sided differentiation gives
\[
v(y,s)=s\,a(y,s),\qquad a(y,s)=\int_0^1\partial_s v(y,\tau s)\,d\tau.
\]
The function $a$ is smooth on the closed upper side. Let $m$ be the finite order of $u$ at zero, and $P_m$ its first nonzero homogeneous Taylor term. The original Helmholtz equation makes $P_m$ harmonic. The flattening map has identity linear part, so it preserves this first homogeneous term. Thus $a$ has leading homogeneous Taylor term $Q_{m-1}$ with
\[
P_m(y,s)=s Q_{m-1}(y,s).
\]
Write $h=g-f$, so $h(0)=dh(0)=0$. In the part of the tangent ball under consideration, $h>0$ and the second zero trace gives $a(y,h(y))=0$.

There is a nonempty open half-plane of vectors $b\in\mathbb R^2$ such that $y=\tau b$ lies in that tangent ball for every sufficiently small $\tau>0$. Along these directions $h(\tau b)=O(\tau^2)$. Taylor expansion therefore gives
\[
0=a(\tau b,h(\tau b))=\tau^{m-1}Q_{m-1}(b,0)+o(\tau^{m-1}).
\]
The polynomial $Q_{m-1}(y,0)$ vanishes on a planar open set, hence is identically zero. Thus $P_m$ is divisible by $s^2$.

A harmonic polynomial divisible by $s^2$ is zero: writing it as $\sum_{j\ge0}s^jP_j(y)$ gives $P_0=P_1=0$ and $(j+2)(j+1)P_{j+2}=-\Delta_yP_j$, which makes every coefficient zero. This contradicts the definition of $P_m$. The proof used no solution on the lower side of the first graph.

# lemma lem:visible_tangency_is_coincidence

## statement

Under the physical equal-data hypotheses above, suppose
\[
p\in\partial D_1\cap\partial D_2\cap\partial E
\]
and the two tangent planes at $p$ coincide. Then their exterior unit normals agree at $p$, and on a neighborhood of $p$ both obstacles have the same boundary and occupy the same side. Every point of that common local boundary belongs to $\partial E$.

## proof

Let $M=\max\{2,M_{D_1},M_{D_2}\}$. A visible transverse intersection has angle at least $\pi/M$ by the preceding proved angle proposition. Choose a small cylindrical graph box about $p$ in which the boundaries are graphs $t=f_1(y),t=f_2(y)$ over a disk, strictly between its top and bottom, and in which the acute angle between their tangent planes at every common point is less than $\pi/M$. This is possible by their smoothness and tangency at $p$. Consequently every visible intersection in this box is tangent.

First suppose their exterior normals have the same orientation. By a rigid coordinate choice both local exteriors are the upper sides $t>f_j(y)$. Their common exterior in the box is $t>\max(f_1,f_2)$, and is connected: every point can move vertically to a common horizontal level above both graphs and then move horizontally. Since $p\in\partial E$, this connected open set lies in $E$. In particular all common graph points in this box are visible.

Suppose that $f_2-f_1$ has a positive value arbitrarily near the projection of $p$, which we take to be zero. Choose such a point $y_0$ sufficiently close to zero, and let $r_0$ be its distance to the closed zero set of $f_2-f_1$ in a slightly smaller closed projection disk containing both zero and $y_0$. This distance is positive and at most $|y_0|$. The ball $B(y_0,r_0)$ and a nearest zero $q'$ lie strictly inside the graph box if $y_0$ is sufficiently close to zero. The height difference is positive throughout that ball, since it is continuous, nonzero there, and positive at its center. The common point above $q'$ is visible and therefore tangent by the angle choice.

Over the ball, the second graph lies in $G_1$ and is approached from $E$. Thus $U_1$ vanishes there by equality with $U_2$ on $E$. It also vanishes on its own first graph, and has finite boundary order at the tangent point. Lemma lem:tangent_ball_zero_graph gives a contradiction. If there are instead negative values arbitrarily close to zero, interchange the obstacles. Hence the two graphs agree on a neighborhood of zero. The obstacles then occupy the same side, and the connected common exterior just described makes their whole local boundary visible.

Now suppose their exterior normals have opposite orientations. Write the local exteriors as $t>f_1(y)$ and $t<f_2(y)$. Their common exterior is the gap
\[
f_1(y)<t<f_2(y).
\]
Let $O_E$ be the set of projections $y$ for which this nonempty vertical interval lies in $E$. It is enough for one point of the interval to belong to $E$, since the whole interval is connected. Local connected gap boxes show that $O_E$ is open. They also show that an interior boundary point of $O_E$ in the projection disk must satisfy $f_1=f_2$: a positive gap near a limit point of $O_E$ would be connected to $E$ in a small box and hence belong to $O_E$, while a negative gap cannot be approached by positive gaps. Such a zero-gap boundary point is visible, by taking midpoints of intervals with projections in $O_E$ tending to it.

The projection zero of $p$ is not in $O_E$, but is in its closure because $p\in\partial E$. Choose $y_0\in O_E$ sufficiently close to zero. Its distance to the closed complement of $O_E$ gives a tangent planar ball contained in $O_E$ and a contact point $q'$ strictly inside the graph box. At the point above $q'$, both surfaces are visible and therefore tangent. Over the ball, equality in the gap makes $U_1$ zero on the second graph, and the second graph lies above the first. The tangent-ball lemma is again a contradiction. Thus opposite exterior orientations are impossible, completing the proof.

# lemma lem:shared_component_continuation

## statement

If a connected boundary component $S$ of $D_1$ contains a visible tangent contact with $\partial D_2$, then $S$ is an entire connected boundary component of $D_2$, all its points are visible, and the exterior normals of the two obstacles agree on $S$.

## proof

Inside $S$ let $A$ be the points which are visible and at which the two boundaries and obstacle sides coincide locally. The preceding lemma makes $A$ nonempty and relatively open. If $p_n\in A$ tends to $p\in S$, compactness and closedness of $\partial D_2$ give $p\in\partial D_2$. Closedness of $\partial E$ gives visibility at $p$. Continuity of the normals and their equality at $p_n$ gives equality at $p$. Thus the preceding lemma applies again and puts $p$ in $A$. The set $A$ is also relatively closed, so connectedness makes $A=S$.

The compact connected surface $S$ is now a relatively open and closed subset of the connected component of $\partial D_2$ containing it. It equals that whole component. The remaining assertions hold by construction of $A$.

# proposition thm:finite_visible_contact_structure

## statement

Fix exactly the prescribed $k>0,d\in S^2$ and coefficient-one incident plane wave. Let $D_1,D_2$ be arbitrary bounded open smooth sound-soft obstacles with connected exteriors, without requiring their bodies or boundaries to be connected. Suppose their outgoing physical solutions have equal full complex far fields. Let $E$ be the unbounded component of their common exterior and set
\[
K=\partial D_1\cap\partial D_2\cap\partial E.
\]
Then $K$ is the disjoint union of finitely many shared whole connected boundary components, on which the obstacle sides agree, and finitely many smooth embedded closed curves of transverse intersection. Along each of these curves the acute dihedral angle is constant, a rational multiple of $\pi$, and its reduced denominator is at most $\min(M_{D_1},M_{D_2})$ for finite boundary-order bounds as proved above. There are no other visible tangent contacts.

In particular, two nested equal-data obstacles can meet only along shared whole boundary components. If their boundaries are both connected, then a distinct nested pair has disjoint boundaries at positive distance. This is a necessary structure theorem; it does not exclude such a strictly separated pair or transverse intersection curves, and does not resolve terminal A or B.

## proof

The set $K$ is compact. Let $T\subset K$ consist of its tangent contacts. The tangency and shared-component lemmas show that $T$ is a union of shared whole connected boundary components with matching obstacle sides, all visible. A compact smooth manifold has only finitely many connected components: cover it by finitely many connected coordinate neighborhoods. Thus $T$ is such a finite union and is compact. The local coincidence assertion also makes $T$ relatively open in $K$. Therefore $K\setminus T$ is compact.

At every point of $K\setminus T$, the intersection of the two smooth boundaries is a smooth curve by the implicit function theorem. Moreover the local common exterior is a connected wedge in coordinates made from two independent boundary defining functions and an intersection coordinate. Because the point is visible, the whole sufficiently small common wedge belongs to $E$. Thus all nearby points of the intersection curve are visible. This proves that $K\setminus T$ is an embedded smooth one-dimensional manifold without boundary. Its compactness makes it a finite disjoint union of circles (each is a smooth closed embedded curve). The angle statements follow from the fully proved angle proposition. This proves the asserted disjoint decomposition and excludes all remaining visible tangencies.

For $D_1\subset D_2$, the common exterior is the connected set $G_2$, so every common boundary point is visible. Inclusion of two smooth one-sided domains forces their boundaries to be tangent at a contact point, with matching exterior normals: different tangent planes or opposite sides would put interior points of $D_1$ outside $D_2$ arbitrarily close to that point. Hence the preceding shared-component conclusion applies to every contact. If both boundaries are connected and a contact exists, they coincide entirely. Their connected exteriors are the unbounded component of the complement of this same boundary, so the exteriors agree, and regular openness makes the obstacles agree. Thus a distinct nested pair with connected boundaries has disjoint compact boundaries, whose mutual distance is positive. No global uniqueness conclusion is drawn from these necessary conditions.


# Definition and dependency boundary for the fiber extension

Fix the originally prescribed $k>0,d\in S^2$ and coefficient-one plane wave. A fiber $\mathcal F$ is the collection of all admissible smooth obstacles producing one specified full complex far-field function. All exteriors are connected; boundary and body components need not be connected. The complete visible-contact proof, including its analytic and physical dependencies, precedes this extension in the combined candidate. In particular, a shared visible boundary patch extends to a shared whole connected boundary component. No result about the annular plane forcing is used.

# lemma lem:cutoff_and_ball_spectrum

## statement

If a bounded open set $W$ has a function $v$ Lipschitz on a neighborhood of $\overline W$ and zero on $\partial W$, then $v|_W\in H^1_0(W)$. If it also solves $(\Delta+k^2)v=0$ in $W$, its restriction satisfies the variational equation and has Rayleigh quotient $k^2$ when nonzero.

For a ball $B_R$, the Dirichlet form on $H^1_0(B_R)$ has a finite counting function
\[
N_R(k^2)=\#\{j:\lambda_j(B_R)\le k^2\}.
\]
Thus a subspace of $H^1_0(B_R)$ on which every nonzero vector has Rayleigh quotient $k^2$ has dimension at most $N_R(k^2)$.

## proof

Near $\partial W$, $|v(x)|\le L\operatorname{dist}(x,\partial W)$ and $|\nabla v|\le L$ for a uniform local Lipschitz constant. Multiply by a cutoff which vanishes within distance $\varepsilon$ of $W^c$, is one beyond distance $2\varepsilon$, and has gradient at most $2/\varepsilon$. The product is compactly supported in $W$ and can be mollified there. The cutoff error tends to zero in $H^1$: its gradient is bounded on a layer whose volume tends to zero. This proves membership in $H^1_0(W)$ without boundary regularity. The differential equation first holds against compactly supported smooth tests; density gives the variational equation and testing with $v$ gives the energy identity. Real and imaginary parts can be treated separately.

For completeness, the Poincare inequality makes the Dirichlet form coercive, and compactness of the embedding $H^1_0(B_R)\hookrightarrow L^2(B_R)$ gives a compact self-adjoint inverse. The spectral theorem yields positive eigenvalues tending to infinity and the minmax characterization. That characterization proves the last assertion. These are the standard Dirichlet-form spectrum on a ball, with multiplicities included; no boundary spectrum of an irregular set is being assumed.

# lemma lem:uniform_fiber_enclosure_and_chains

## statement

For every nonempty fiber $\mathcal F$ there is $R_0<\infty$ such that $\overline D\subset B_{R_0}$ for every $D\in\mathcal F$. For any larger fixed $R$, an inclusion chain of distinct members of $\mathcal F$ has at most $N_R(k^2)+1$ members. Every nonempty subcollection of $\mathcal F$ consequently has an inclusion-minimal member.

## proof

Choose $D_0\in\mathcal F$ and its field $U_0=p_d+w_0$. Choose $R_0$ so $\overline{D_0}\subset B_{R_0}$ and $|w_0(x)|<1$ for $|x|\ge R_0$. The outgoing decay makes this possible. If another nonempty $D\in\mathcal F$ has maximal radius $r_*\ge R_0$, choose a boundary point $x_*$ of that radius. The outward radial ray from $x_*$ lies outside both closed obstacles and belongs to their unbounded common exterior. Equality of the total fields on that exterior, followed by the zero boundary trace for $D$, makes $U_0(x_*)=0$. But $|U_0(x_*)|\ge1-|w_0(x_*)|>0$, a contradiction. This gives the enclosure; the empty obstacle is already enclosed.

Consider a chain $D_1\subsetneq\cdots\subsetneq D_n$. For each consecutive pair set $W_j=D_{j+1}\setminus\overline{D_j}$. Smooth regular openness makes $W_j$ nonempty. Their common exterior is the connected set $G_{D_{j+1}}$. Equality there and the two zero traces show that $U_{D_j}$ vanishes on $\partial W_j$. Its smooth exterior boundary regularity gives the Lipschitz zero extension across $\partial D_j$ used in the preceding physical proofs. The real part $v_j$ is not identically zero on $W_j$, by unique continuation and its plane-wave values at infinity. The cutoff lemma gives a nonzero real $H^1_0(W_j)$ function with Rayleigh quotient $k^2$.

Extend each $v_j$ by zero into $B_R$. The sets $W_j$ are disjoint. Weak gradients of their zero extensions also vanish almost everywhere outside the corresponding sets, so these functions are orthogonal for both the $L^2$ product and the Dirichlet form. Their $(n-1)$-dimensional span has quotient $k^2$. The spectral bound gives $n-1\le N_R(k^2)$. This also bounds an arbitrary, possibly infinite, chain, since any finite subset can be ordered. Starting with a member of a nonempty subcollection and taking a strict subset whenever it is not minimal must terminate within this finite bound. A minimal member exists.

# lemma lem:finite_real_nodal_chambers

## statement

For a physical total field $U_0=p_d+w_0$ of a fixed admissible obstacle $D_0$, there are arbitrarily large radii $R$ for which the open set
\[
\{x\in G_{D_0}\cap B_R:\Re U_0(x)\ne0\}
\]
has only finitely many connected components.

## proof

Outside a ball containing $D_0$, outgoing Green representation and its first spatial derivatives give
\[
|w_0(x)|+|\nabla w_0(x)|\le C/|x|
\]
with a fixed constant $C$. The derivative bound follows either by differentiating that representation on a fixed enclosing sphere or by its uniform far-field expansion; each derivative of $e^{ik|x-y|}/|x-y|$ is $O(1/|x|)$ for $y$ on that sphere.

Choose $R=2\pi n/k$ large and set $u=\Re U_0$, $z=x\cdot d$. At a zero of $u$ on $S_R$ we have $|\cos(kz)|\le C/R<1/4$. Since $kR=2\pi n$, this implies $R-|z|\ge\pi/(3k)$: otherwise $\cos(kz)=\cos(k(R-|z|))>1/2$. Also $|\sin(kz)|>1/2$. Therefore, with $\omega=x/R$,
\[
|\nabla_{S_R}\cos(kz)|
=k|\sin(kz)|\sqrt{1-(z/R)^2}
\ge\sqrt{\frac{k\pi}{12R}}.
\]
For sufficiently large $R$ this exceeds $C/R\ge|\nabla_{S_R}\Re w_0|$. Thus $u|_{S_R}$ has no critical zero.

At a sphere point where $u\ne0$, a small neighborhood has fixed sign and its intersection with $B_R$ is connected. At a point where $u=0$, the gradients of $u$ and $|x|-R$ are independent by the preceding tangential bound. Complete them with a third smooth coordinate and use the inverse function theorem. In a coordinate box the two sets $u>0,|x|<R$ and $u<0,|x|<R$ are connected. Take smaller boxes whose closures lie in such boxes. Compactness of $S_R$ gives a finite covering by these smaller neighborhoods. Every nodal chamber whose closure meets $S_R$ contains one of the corresponding finitely many connected inner sign pieces of a larger box: a sequence in the chamber approaching a covered sphere point eventually enters that box, and the local sign piece is connected. Consequently only finitely many chambers can have closures meeting $S_R$.

Every remaining chamber $Q$ has compact closure in $B_R$. On its boundary, $u$ is zero: interior boundary points are nodal points, and any boundary point on $\partial D_0$ has the physical zero trace. The Lipschitz zero extension of $u$ across $\partial D_0$ is defined on a neighborhood of $\overline Q$. By the cutoff lemma, $u|_Q\in H^1_0(Q)$ and has quotient $k^2$. Zero extensions of restrictions to distinct such chambers have disjoint supports in $B_R$. Any finite collection therefore spans a space of quotient $k^2$ and has cardinality at most $N_R(k^2)$. There can be no larger, including infinite, collection. Combining both types of chambers proves the lemma.

# lemma lem:regular_open_components

## statement

An open set is called regular open if it equals the interior of its closure. The exteriors of smooth obstacles, their finite intersections, and the connected components of those intersections are regular open. Two such components with the same closure are equal.

## proof

For a smooth one-sided obstacle $D$, $D=\operatorname{int}\overline D$. Consequently, for $G=\mathbb R^3\setminus\overline D$,
\[
\operatorname{int}\overline G
=\mathbb R^3\setminus\overline{\operatorname{int}\overline D}=G.
\]
For two regular-open sets $A,B$,
\[
\operatorname{int}\overline{A\cap B}
\subset\operatorname{int}(\overline A\cap\overline B)
=A\cap B;
\]
the reverse inclusion always holds for an open set. Finally, let $E$ be a component of a regular-open set $A$. Then $\operatorname{int}\overline E\subset A$. Any point of the former has a connected ball in $A$ which meets $E$, since $E$ is dense in its closure. That ball belongs to $E$. Hence $\operatorname{int}\overline E=E$. The last assertion follows immediately.

# lemma lem:finite_filled_unions

## statement

Fix a nonempty fiber $\mathcal F$ and $D_0\in\mathcal F$. As $D$ varies in $\mathcal F$, only finitely many different sets
\[
E(D_0,D)=\text{the unbounded component of }G_{D_0}\cap G_D
\]
occur. In particular, only finitely many members of $\mathcal F$ contain $D_0$.

## proof

Choose a radius $R$ which encloses the entire fiber as above and also satisfies the finite-nodal-chamber lemma for $u=\Re U_0$. Write its finitely many real nodal chambers in $G_{D_0}\cap B_R$ as $Q_1,\ldots,Q_N$. Let $E=E(D_0,D)$. If a point of $\partial E$ lies in $G_{D_0}$, it lies on $\partial D$: otherwise a small common-exterior ball meeting $E$ would be in its same component. Approaching it from $E$ gives $U_0=0$ there. Thus $\partial E\cap G_{D_0}\subset\{u=0\}$.

It follows that each connected $Q_i$ either lies in $E$ or is disjoint from $\overline E$. Indeed $Q_i\cap E$ is relatively open, and the absence of boundary points of $E$ in $Q_i$ makes it also relatively closed. The real analytic function $u$ is not identically zero on any exterior open set; hence its nonzero set is dense in every exterior open set. Since $E$ contains $\mathbb R^3\setminus\overline{B_R}$, we obtain
\[
\overline E=
\overline{\left(\mathbb R^3\setminus\overline{B_R}\right)
\cup\bigcup_{\{i:Q_i\subset E\}}Q_i}.
\]
There are at most $2^N$ choices for this closure. The regular-open lemma says the closure uniquely determines $E$, proving finiteness. If $D_0\subset D$, the common exterior is exactly $G_D$, and it determines $D=\operatorname{int}(\mathbb R^3\setminus G_D)$. The final assertion follows.

# lemma lem:one_new_shared_component

## statement

Let $\mathcal C\subset\mathcal F$ be a nonempty subcollection and $D_*\in\mathcal C$ an inclusion-minimal member. Partition $\mathcal C\setminus\{D_*\}$ by the finitely many values of $E(D_*,D)$. Each nonempty class has a connected boundary component $S$ common to every member of that class and containing a point outside $\overline{D_*}$. In particular, $S$ is distinct from every boundary component prescribed as common to all of $\mathcal C$.

## proof

For a member $D\ne D_*$ of $\mathcal C$, $E(D_*,D)$ is not $G_{D_*}$. Otherwise $G_{D_*}\subset G_D$, so $\overline D\subset\overline{D_*}$ and regular openness would give $D\subset D_*$, contradicting minimality. Fix a nonempty class with common value $E\ne G_{D_*}$. The set $E$ is a nonempty proper open subset of connected $G_{D_*}$, so there is a point $p\in\partial E\cap G_{D_*}$.

For every $D$ in the class, this point is on $\partial D$. In a small ball avoiding $\overline{D_*}$ and giving a smooth boundary chart for that $D$, the local exterior of $D$ is connected and meets $E$, so belongs to $E$. Therefore $\partial D$ and $\partial E$ agree locally at $p$. Any two members of the class consequently share a boundary patch at $p$. They also have the same far field, and their own unbounded common exterior contains $E$. Thus $p$ is visible for that pair. The proved shared-component continuation lemma makes their entire connected boundary components through $p$ identical. Choose one member to define this common component $S$. It contains $p\in G_{D_*}$. A boundary component common to all of $\mathcal C$ would be contained in $\partial D_*$ and could not contain $p$. This proves the last assertion.

# theorem thm:finite_fiber_with_component_bound

## statement

Fix exactly the originally prescribed $k>0,d\in S^2$ and the coefficient-one incident plane wave. For any specified full complex far-field function $F$, consider all bounded open $C^\infty$ sound-soft obstacles with connected exterior which produce $F$ in one common normalization. No geometric, spectral, diameter, symmetry, nesting, or parametrization condition is imposed.

For every integer $m\ge0$, only finitely many obstacles in this fiber have at most $m$ connected boundary components. In addition, the whole fiber is contained in one ball; its inclusion chains have a uniform finite length bound; and, relative to any fixed member $D_0$, there are only finitely many possible unbounded common exteriors $E(D_0,D)$ and finitely many same-data supersets of $D_0$.

These are finiteness assertions. They do not assert that any nonempty fiber is a singleton, do not provide distinct equal-data obstacles, and do not resolve either original terminal alternative.

## proof

An empty fiber is immediate, so suppose it is nonempty. The enclosure, chain, filled-union, and superset conclusions have already been proved. Fix $m$. We prove a slightly stronger induction statement: for any prescribed collection of $r$ distinct connected compact smooth surfaces $S_1,\ldots,S_r$, where $0\le r\le m$, the subcollection
\[
\mathcal F(S_1,\ldots,S_r;m)
\]
of the fiber consisting of obstacles with at most $m$ connected boundary components and having each $S_i$ as an entire connected boundary component is finite. No existence or realizability of the prescribed collection is assumed; it may define an empty subcollection.

For $r=m$, every member has boundary exactly $S_1\cup\cdots\cup S_m$. A bounded smooth obstacle with connected exterior is determined by its boundary: its exterior is the unbounded component of the complement of that boundary, and the obstacle is the interior of the complement of that exterior. Thus the subcollection has at most one member. This also covers $m=r=0$, when a bounded open set with empty boundary is empty.

Suppose the assertion holds for all prescribed collections of $r+1$ surfaces, and consider a nonempty collection with $r$ prescribed surfaces. Choose an inclusion-minimal member $D_*$, whose existence follows from the uniform chain bound. The other members split into finitely many classes according to $E(D_*,D)$. For each nonempty class the preceding lemma supplies a new entire boundary component $S$ shared by that class and distinct from the $r$ prescribed ones. The class is contained in $\mathcal F(S_1,\ldots,S_r,S;m)$, which is finite by the induction hypothesis. There are only finitely many classes, and adding the single reference $D_*$ preserves finiteness. This proves the induction from $r=m$ down to $r=0$ and gives the theorem for the whole fiber with the stated component bound.

All physical steps used the original fixed illumination and outgoing solutions. The remaining possibility of two or more isolated members, even with one boundary component each, is not removed by this proof.
