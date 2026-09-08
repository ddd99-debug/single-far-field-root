# Smooth contact rigidity for nested fixed-incidence competitors

The complete retained finite-boundary-order dependency is reproduced below, followed by the new ordered-gap argument. Prior verification is not used in place of that proof. The analytic-collar/Malgrange exploration is preserved separately and is not a dependency of this stronger smooth theorem.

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


# lemma lem:no-double-plane-leading-term

## statement

A harmonic polynomial on R3 divisible by the square of a nonzero real linear form is zero. For a smooth one-sided Helmholtz solution of finite vanishing order at a smooth boundary point, its first nonzero homogeneous Taylor term, in physical orthonormal coordinates at that point, is a nonzero harmonic polynomial.

## proof

For the first assertion rotate coordinates so that the form is a nonzero multiple of z and write P(y,z)=sum_j z^j P_j(y). Divisibility gives P_0=P_1=0, and harmonicity gives

\[
(j+2)(j+1)P_{j+2}=-\Delta_yP_j.
\]

Induction yields P_j=0 for all j. For the second assertion let m be the finite first nonzero Taylor order. Smooth one-sided Taylor expansions, including their derivatives, and (Delta+k^2)u=0 imply that Delta P_m vanishes on the open tangent half-space. It is a polynomial, so it vanishes identically. The lower-order potential term k^2u cannot affect the term of degree m-2. For m=1 harmonicity is automatic. The defining minimality of m makes P_m nonzero.

# lemma lem:ordered-zero-graphs

## statement

Let X be a connected open disk in R2, let f,w be smooth real functions on X with 0<=w<delta, and suppose u is a real Helmholtz solution on

\[
\{(y,z):y\in X,\ f(y)<z<f(y)+\delta\},
\]

smooth up to its lower boundary. Suppose u vanishes on z=f(y), its one-sided Taylor order there is finite at every point, and

\[
u(y,f(y)+w(y))=0\quad\hbox{whenever }w(y)>0.
\tag{1}
\]

Then either w is positive everywhere on X or w is identically zero on X. In particular the two ordered zero graphs cannot touch and then separate within such a chart. The result requires no analyticity of f or w.

## proof

Define the smooth one-sided function

\[
\widetilde u(y,t)=u(y,f(y)+t),\qquad
a(y,t)=\int_0^1\partial_t\widetilde u(y,s t)\,ds,\quad t\geq0.
\]

The fundamental theorem of calculus gives \(\widetilde u=t a\). Thus (1) implies

\[
a(y,w(y))=0\quad\hbox{on the open set }P=\{w>0\}.\tag{2}
\]

Crucially, a is smooth independently of how small w becomes; no estimate divides a remainder by w.

Suppose both P and Z={w=0} are nonempty. Since X is connected, some q0 in X is a boundary point of P. Choose rho>0 with the closed disk of radius rho about q0 contained in X. Choose x in P within rho/4 of q0. A nearest zero q to x exists within the closed disk of radius rho/2 about q0, since q0 itself is a zero and any point outside that smaller disk is farther from x than q0. With r=|x-q|>0, the open disk B_r(x) lies in X and contains no zero, so B_r(x) subset P. The point q belongs to Z and to its boundary circle. Nonnegativity and smoothness of w give \(\nabla w(q)=0\).

Let m be the finite order of u at the physical point (q,f(q)). The smooth coordinate map (y,t) -> (y,f(y)+t) has an invertible derivative J there, so the first nonzero Taylor term of \(\widetilde u\) has degree m and is \(\widetilde P_m(Y,T)=P_m(J(Y,T))\), where P_m is the physical leading polynomial. Since \(\widetilde u=t a\), a has first nonzero homogeneous term A_(m-1), with \(\widetilde P_m=T A_{m-1}\).

For every vector xi in the nonempty open half-plane

\[
(x-q)\cdot\xi>0,
\]

we have q+s xi in B_r(x) for all sufficiently small s>0: expand the squared distance to x and use \(s^2|\xi|^2<2s(x-q)\cdot\xi\). Also w(q+s xi)=o(s), because w(q)=0 and its gradient there is zero. Inserting these points in (2), dividing by s^(m-1), and using the smooth Taylor expansion of a gives

\[
A_{m-1}(\xi,0)=0.
\]

This holds on an open half-plane, so the polynomial A_(m-1)(Y,0) is identically zero. Therefore A_(m-1) is divisible by T, and \(\widetilde P_m\) is divisible by T^2. Under the invertible linear map J, this says P_m is divisible by the square of a nonzero real linear form. The preceding lemma says this is incompatible with its nonzero harmonic leading term. This contradiction rules out coexistence of P and Z and proves the assertion.

The argument includes gaps flat to every order and arbitrarily thin or irregular positive-gap sets: the interior disk and the smooth factor a provide the needed open set of limiting directions at a possibly different contact point q. No interior-cone hypothesis at the initially chosen q0 was assumed.

# lemma lem:physical-nested-contact-is-local-coincidence

## statement

Let D_- subset D_+ be two admissible smooth obstacles with equal full complex far fields for the fixed coefficient-one plane. Every contact point of their boundaries has a neighborhood on which those boundaries coincide with the same interior side. Neither obstacle nor either boundary is required to be connected.

## proof

The connected exterior G_+ is contained in G_-. Equal far fields, the outgoing spherical-harmonic Rellich argument, and unique continuation give U_-=U_+ in all of G_+. Consequently U_- vanishes on partial D_+: at points in G_- this follows by its interior continuity and the exterior boundary trace of U_+; at contact points it is already the zero trace on partial D_-.

At a contact point, smoothness and containment give the same oriented tangent plane. For precision, the tangent half-space of D_- must be contained in the tangent half-space of D_+; two half-spaces through one point with this containment are equal. Equivalently, both signs of every tangent direction of partial D_- must be tangent to partial D_+. In local orthonormal coordinates, choose a small common graph cylinder with

\[
\partial D_-:\ z=f(y),\qquad
\partial D_+:\ z=f(y)+w(y),\quad w\geq0,
\]

and both interiors below their graphs. Shrink it so w<delta and the strip above the lower graph belongs to G_-.

Take u=Re U_- in this strip. It is smooth up to the lower boundary, is zero there, and has finite Taylor order at every lower boundary point by the complete physical boundary-order lemma proved earlier in this same document. It is zero on the upper graph wherever w>0 by the preceding field equality argument. The ordered-zero-graphs lemma applies. Since w is zero at the contact point, it is zero throughout the connected graph base. Thus the boundaries and their interior sides coincide locally.

# lemma lem:global-component-consequence

## statement

For such a nested equal-data pair, the common boundary set is open and closed in each of partial D_- and partial D_+. It is therefore a union of whole connected boundary components in both. If partial D_+ is connected and the boundaries touch, then D_-=D_+.

## proof

The intersection is closed in each compact smooth boundary. Local coincidence from the preceding lemma makes it open in each as well, proving the component statement.

If partial D_+ is connected and the intersection is nonempty, all of partial D_+ lies in partial D_-. If there were a point x in D_+\closure D_-, it would lie in G_-. This open connected exterior is path connected and contains the exterior of a large ball. A path in G_- from x to a far-away point must cross partial D_+, which is contained in partial D_- and is therefore excluded from G_-. This is impossible. Hence D_+ subset closure D_-. Smooth one-sided domains are regular open, so the open set D_+ is contained in int(closure D_-)=D_-. The assumed reverse containment proves equality.

# proposition prop:scope-tests-for-contact

## statement

The ordered-graph result does not exclude distinct strictly separated nodal surfaces, and geometric smoothness without the Helmholtz/finite-order restrictions would not suffice.

## proof

The auxiliary entire real Helmholtz solution j_0(k|x|)=sin(k|x|)/(k|x|), extended regularly at the origin, vanishes on the separated spheres of radii pi/k and 2pi/k. Their gap is positive everywhere, as the ordered-graph lemma permits. This is a standing spherical field, not the original one-plane physical solution, and it supplies no terminal obstacle pair.

For a separate test of the differential-equation hypotheses, choose any smooth nonnegative w which is zero on a nonempty open subset of a disk and positive elsewhere, for example w(y)=eta(y_1) with eta(s)=exp(-1/s^2) for s>0 and zero otherwise. The smooth function v(y,t)=t(t-w(y)) vanishes on both ordered graphs t=0 and t=w(y). It is not a Helmholtz solution near a contact point: there w and its first and second derivatives vanish, so Delta v+k^2v has value 2 at t=0. Thus it is not a counterexample to the lemma. The missing PDE is exactly what allows its nonharmonic double-plane leading term.

# theorem thm:smooth-nested-boundary-component-rigidity

## statement

Fix the originally prescribed k>0 and d in S2 and the coefficient-one incident plane exp(ik x dot d). Let D_- subset D_+ be bounded open subsets of R3 with C-infinity one-sided boundaries and connected exteriors. Neither obstacle nor either boundary is assumed connected. Let their complete physical sound-soft solutions have outgoing scattered fields and equal full complex far-field functions in the same normalization.

Then partial D_- intersect partial D_+ is open and closed in each boundary. At every common point the boundaries coincide on a neighborhood with the same interior side. In particular their intersection consists of entire connected boundary components, so an equal-data nested pair cannot be formed by a smooth local peeling or cavity opening that joins a retained boundary component to a departing one.

If partial D_+ is connected and the boundaries meet, D_-=D_+. Consequently, when partial D_+ is connected, any distinct nonempty admissible D_- contained in D_+ with equal full far field must have positive distance between the two boundaries. This applies to every smooth reference obstacle with connected boundary, including every ball, without assuming any analytic continuation across its boundary.

This is a scoped necessary-condition and contact-uniqueness theorem. It leaves strictly separated nested pairs and arbitrary nonnested pairs unresolved. It is not original alternative A and supplies no example for alternative B.

## proof

The physical finite-order lemma proved earlier uses the actual coefficient-one plane, connected exterior, smooth one-sided Dirichlet regularity, and the fully specified Garofalo–Lin strong unique-continuation theorem. It is valid for each obstacle in the stated unrestricted smooth class. Apply the ordered-zero-graphs and physical local-contact lemmas, then the global-component lemma. If a distinct contained competitor to a connected-boundary outer obstacle had any contact, the equality conclusion would contradict distinctness. The disjoint nonempty compact boundaries then have strictly positive Euclidean distance. All fields, incidences, and data are the original physical ones throughout; there is no frequency, amplitude, or coordinate normalization of the terminal target. The scope tests show why this argument does not exclude separated nodal configurations. This completes the scoped proof.
