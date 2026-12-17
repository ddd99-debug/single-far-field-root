Run_id: 20261217T054649Z_72675d52fe66. Statement: Sharpened structural conclusion for the axis-touching three-dimensional strict nesting problem. Fix any prescribed $k>0$ and unit $d$, with the single incident plane $p=\exp(ikd\cdot x)$ of coefficient exactly one. Let $A,B$ be nonempty bounded connected open sound-soft materials in $\mathbb R^3$, each with connected exterior and compact connected smooth embedded one-sided full boundary, $\overline A\subset B$. The open material A meets its axis of revolution parallel to $d$. Assume equality of the complete complex far fields for the exterior Helmholtz totals $U_D$ with zero full Dirichlet data and three-dimensional outgoing Sommerfeld scattered parts $U_D-p$. Then B is coaxial and meets the axis. Suppose there is exactly one strictly lower axisymmetric Dirichlet eigenvalue of $\Omega=B\setminus\overline A$ than $k^2$, counted with multiplicity.  Write $M$ for the open positive-radius shell meridian, $z=d\cdot x$, $E$ for the full real axial eigenspace there at $k^2$ with the original three-dimensional Dirichlet energy and mass, and $\phi>0$ for the shell Dirichlet ground state. Let $u=U_A|_\Omega$. On $\partial M$ let $T$ mean restriction after division by $\phi$, extended across zero Dirichlet walls by the normal derivative quotient.

Then each $0\ne v\in E$ has exactly two distinct zeros of $Tv$ around $\partial M$, both sign-changing, simple when on the open wall arcs or open free axis segments. The continuous boundary value $Tu$ never vanishes, and $Tu/|Tu|$ is a homeomorphism onto the unit circle with degree $-\varepsilon$ in $(\rho,z)$ order, where $\varepsilon$ is the sign inside M of the stream with $S_\rho=\rho\Im(\bar u u_z),\ S_z=-\rho\Im(\bar u u_\rho)$ and $S|_{\partial M}=0$. In particular both material-outward pressures $q_D=\partial_{\nu_D}U_D$ are nonzero everywhere, including poles. For $\tau=(-\nu_z,\nu_\rho)$ and $W_D=\Im(\bar q_D\partial_\tau q_D)$ we have $\varepsilon W_A>0,\ \varepsilon W_B<0$ on the open generating arcs. The absolute phase spans on the two complete generating arcs have sum strictly less than $2\pi$, and no value on one wall is a negative real multiple of any value on the other. At least one wall admits a common rotation of the pair of pressures giving $h+ig$ with $h>0$ throughout that wall and $g/h$ strictly monotone along its meridian. This is a conditional boundary structure conclusion only.. Proof:
# Part I. A stream dichotomy at the lowest possible axial double resonance

This part establishes the initial structural alternatives. The hypotheses in its lemmas are those of the theorem at the end of Part I. Part II then rules out one alternative. Gradients and the ordered Jacobian in the meridian use $(\rho,z)$ in that order. The normal of a wall always points out of its material. Write $U_D$ for the exterior Helmholtz total for D and $\Gamma_D=\partial D$.

# Lemma 1. The meridian and the spectral position

## statement

Under the hypotheses of the final assertion the two walls have a common axis. The positive-radius shell meridian is a Jordan disk. The real and imaginary parts of the shell total are independent axial Dirichlet eigenfunctions at the second eigenvalue counted with multiplicity. Each nonzero real axial eigenfunction at this level has exactly two nodal domains on the open meridian.

## proof

Take the prescribed direction as the vertical unit vector and put the origin on the axis in the plane $d\cdot x=0$. Uniqueness of exterior Dirichlet scattering gives rotational invariance for A's total. The difference of the two scattered fields is outgoing and has zero far amplitude. By the usual Rellich lemma (an outgoing Helmholtz solution outside a ball with zero far amplitude vanishes there), and interior analyticity in the connected $G_B$, the totals agree throughout $G_B$. The infinitesimal rotation therefore annihilates $U_B$ there. By boundary smoothness it annihilates it at $\Gamma_B$. Where the pressure is nonzero this gives tangency of that rotation field. Such points are dense. Indeed any solution with zero trace and zero normal derivative on an open wall patch extends by zero as a distributional Helmholtz solution through the patch by Green's formula and hence vanishes by analyticity and connectedness. A total cannot vanish identically since it has a plane of amplitude one and a scattered wave of order $O(|x|^{-1})$. Tangency extends everywhere. The flow of the smooth tangent vector field on the compact wall preserves it, and rotations preserve its bounded side. Thus B is coaxial, and contains points on the axis by inclusion. The outer wall lies strictly in $G_A$, so there $U_A=0$ and its material-outward derivative from either side equals $q_B$.

Here is the topology used below. A smooth invariant wall meeting the axis has horizontal tangent plane there, the only invariant two-plane. Thus it is locally an axial graph $z=z(\rho)$ over a horizontal disk. Its intersection with the closed positive meridian has an interval chart off the axis (the orbital tangent is transverse to the meridian), and a half-interval chart at each axis point. This intersection is the continuous image under $(\rho,z)$ of the connected compact wall. It is a compact connected one-manifold with boundary, hence an arc with exactly two ends. There are axis points of the wall since the material is bounded and meets the axis. On the axis the inside is the interval between the ends by transversality. Completing each of the disjoint arcs by its axis interval gives a Jordan curve, with the bounded planar side the material at positive radius, by local sidedness and boundedness. The two strictly nested axis intervals, the two wall arcs and the two free axis segments between corresponding ends thus give a shell with one Jordan boundary, using only the free segments, not the material intervals, in this boundary. Indeed at positive radius the winding indicator of its bounded side is the difference of the two material indicators, by cancellation of the overlapping axis intervals. The Jordan–Schoenflies theorem gives a topological disk. Rotation of its interior and addition of the free axis interiors gives a connected shell.

Let $u=U_A|_\Omega$. Both real components are Dirichlet eigenfunctions in the axial sector. No real projection $v=\Re(cu)$ with $|c|=1$ can vanish identically. Otherwise continuation gives zero for that projection in $G_A$, impossible on the remote axial ray where the projected plane is a nonzero sinusoid and the scattered term tends to zero. Exactly one lower state implies that $k^2$ first occurs at index two. All energy and mass forms in this proof are the full three-dimensional ones, equivalently with weight $2\pi\rho$ in the meridian. The full connected shell ground state is strictly positive and simple by the standard first Dirichlet eigenvalue theorem, hence axial by invariance, and is the first axial state.

Any real nonzero axial eigenfunction at $k^2$ changes sign by orthogonality to the ground state. If it has at least three three-dimensional nodal domains, truncate it separately to each of the first two and put it zero elsewhere. These are axial since rotation paths preserve each component. They belong to $H^1_0(\Omega)$ with gradient the corresponding restriction, by first taking the sign-adjusted positive parts above level $\delta>0$ on the component, zero elsewhere, and passing to the limit by dominated convergence. The level truncations are locally Sobolev because they vanish near the component boundary, and have support away from the wall. Testing gives quotient $k^2$ on each and hence on their span by disjointness. A nonzero combination orthogonal to the ground state minimizes the quotient on its axial orthogonal complement, hence is an eigenfunction. Its weak equation holds on general tests by rotational averaging. It vanishes in the third domain, a contradiction to interior continuation. Removing a line from a connected open set in three dimensions preserves path connectedness, as follows by perturbing a finite polygonal connection locally within the open set to avoid the line. Projection of each sign set after deleting the axis preserves connectedness and a meridian path lifts at fixed azimuth. This gives exactly two meridian domains, without imposing Dirichlet data on the free axis.

# Lemma 2. The projection curves

## statement

Every nonzero real axial eigenfunction at the indicated level has nonvanishing meridian gradient at each of its zeros in M. Its interior zero set is connected and is either a smooth properly embedded line or a smooth embedded circle.

## proof

At positive radius the equation is
\[
 v_{\rho\rho}+\rho^{-1}v_\rho+v_{zz}+k^2v=0 .
\]
At a critical zero the first nonzero Taylor term exists by interior analyticity and is a planar harmonic homogeneous polynomial of degree $m\ge2$, by the lowest degrees of this equation. After a local rotation it is a positive multiple of $r^m\cos(m\theta)$. Take short radial segments at angles $0$ and $2\pi/m$ in the positive set apart from their common starting point. Join their far ends by a simple path in the positive domain, possible by Lemma 1. Stop at the first hit on the second segment and retain only the part since the last hit on the first segment. This subarc and the two initial radial parts form a Jordan curve positive except at the zero. The joining subarc is compact away from the zero. Thus points on sufficiently short negative rays at $\pi/m$ and $3\pi/m$ are on opposite sides of the Jordan curve. They cannot be joined in the negative set, a contradiction.

The relatively closed zero set is now an embedded one-manifold without boundary. Each of its connected components is closed in M, hence properly embedded. A connected such curve is a circle or a line. Each separates M into two components. For a line this follows by carrying M homeomorphically onto the plane and compactifying the proper line by the single point at infinity, giving a Jordan curve on the sphere. For a circle use ordinary Jordan separation there. If there were two distinct such components the second would lie on one side of the first and split that side at least into two, by points near the second on its two sides. These open pieces and the other side of the first all contain points outside the zero set, which has no interior. They cannot communicate in its complement. This contradicts Lemma 1. No assertion about distinct endpoint limits is needed.

The short-ray separation proof is the planar device of Chen, Long and Zhang, arXiv:2612.11171, §2, Lemma 2.1, whose unweighted planar Dirichlet statement is that every nonzero second eigenfunction has two nodal domains and no interior critical zero. We proved both facts here in the axial setting. No unweighted planar nodal-line theorem is used.

# Lemma 3. The weighted stream

## statement

The stream of the assertion exists with the stated common normalization. Its critical points in M are exactly the simple zeros of u and have the claimed Hessian. Each positive or negative component is simply connected and contains exactly one critical point. Zero is a regular value in M, with the empty level permitted.

## proof

Write $a=\Re u,\ b=\Im u$. Then $J=a\nabla b-b\nabla a$ and $\partial_\rho(\rho J_\rho)+\partial_z(\rho J_z)=0$. Hence $(\rho J_z,-\rho J_\rho)$ is a gradient on the disk. The three-dimensional fields are smooth up to both walls and even in signed radius on the free axis with $u_\rho=0$ there. In particular this gradient extends continuously and vanishes both on the axis and on the walls. Its primitive extends continuously to the closed meridian since the gradient is bounded and the domain has local smooth or right-angle corner charts with paths of length bounded by a constant times the distance to the chart center. Integration on curves offset slightly into M gives constancy on each boundary piece, hence the same value by continuity at the four corners. Subtract this value.

At a point with $u\ne0$, rotate its value to be real positive. Vanishing of J would make the rotated imaginary part have a critical zero, forbidden by Lemma 2. At a zero of u, linear dependence of the two gradients would likewise give a forbidden real projection. Thus every zero is simple, every such point is critical for S, and direct differentiation gives
\[
 S_{\rho\rho}=S_{zz}=\rho(a_\rho b_z-a_z b_\rho),\qquad S_{\rho z}=0
\]
there. All critical points are nondegenerate extrema.

For clarity we detail the level argument. For a positive regular threshold $t$, $\{S\ge t\}$ is compact in M. There are finitely many critical points in it by isolation and compactness. As the level descends from above the maximum to $t$, every intermediate regular superlevel consists of finitely many disjoint closed disks, each containing just one maximum. Indeed, across a compact band with no critical point the flow of $-\nabla S/|\nabla S|^2$ attaches product collars. Near a critical point the Morse lemma gives $S=S_0\pm |y|^2$ in smooth coordinates. A maximum creates one disk in a small coordinate ball. A minimum would cap a circle of the preceding regular superlevel by a disk. To see the latter precisely, just above the value of a minimum the coordinate circle bounding its small excluded disk is a whole boundary component of the superlevel, which lies locally on the outside of the circle. A closed disk embedded in the plane with this single boundary must instead occupy its bounded side by Jordan separation. Thus a first such minimum is impossible. These arguments apply in disjoint charts at equal critical values with product flow elsewhere. They prove the claim by finite descent without requiring distinct critical values.

Every point of $\{S>0\}$ thus belongs to a disk of some sufficiently low positive regular superlevel and connects there to a maximum. Two maxima in one positive component would be connected by a compact path in it and hence in the same disk for some still lower positive regular level. This is impossible. Every loop likewise contracts in such a disk. The existence of regular thresholds arbitrarily close to zero follows already from finiteness of critical points above each positive bound. The argument for $-S$ is identical. A critical point at zero would be a strict nondegenerate extremum surrounded by a small circle in one sign component. Such a circle has nonzero winding about the point and cannot contract in that component. This excludes zero critical values. These proofs use no bound on the full number of critical points near the physical boundary.

# Lemma 4. Repeated crossings

## statement

If S changes sign there are exactly two vortices in M, with opposite indices, its zero set in M is one proper embedded line, and some real projection has an interior nodal circle.

## proof

The zero set of S in M is nonempty, regular and relatively closed. As in Lemma 2 each component C is a proper line or a circle, separating M. A circle is impossible. A close parallel circle on its outside belongs to one strict sign component by regularity and compactness, and has nonzero winding around a point of C. It contradicts simple connectedness in Lemma 3.

Fix a proper line C. There are two fixed sign components adjacent along the whole of C, one positive and one negative. Indeed each regular local chart has two connected half-neighborhoods of opposite signs and their global component labels are locally constant along C. The two components lie on opposite sides of the separating line. By Lemma 3 each contains a vortex, and every real projection vanishes at both. Its nodal curve is connected by Lemma 2 and must cross C.

The function u never vanishes on C. Lift its phase only on this line, parametrized by oriented arclength on an open interval. The absolute value of the derivative of the lifted phase is $|J|/|u|^2>0$ because J is nonzero and tangent to the regular level of S. Its range is an open interval. Since every real projection vanishes somewhere on C, the phase range maps onto all directions modulo $\pi$. An open interval of length at most $\pi$ cannot do so. Choose two phase values separated by $\pi$ and the unit c for which $v=\Re(cu)$ vanishes at these values. Its nodal curve L meets C at two distinct points $p_1,p_2$. At all points of $L\cap\{S=0\}$ we have transversality. Indeed with $w=\Im(cu)$ and arclength $s$ on L,
\[
             |dS/ds|=\rho |w|\,|\nabla v| ,
\]
since $J=-w\nabla v$ on L. This is nonzero there by Lemmas 2 and 3.

Every connected component of $L\cap\{S>0\}$ contains the unique vortex of the positive component it visits. To prove this, take a positive value on that interval of L and maximize S on its portion above half that value, including equality. This portion is compact because the superlevel is compact in M, L is relatively closed, and the component is closed relative to $L\cap\{S>0\}$. The maximum is an interior critical point of the restriction to L, hence $w=0$ by the displayed identity. Apply the same proof to negative intervals using $-S$. In particular two distinct intervals of the same sign cannot visit the same sign component, since each would contain the same point on the embedded curve.

At $p_1,p_2$ the adjacent positive intervals therefore coincide, and so do the adjacent negative intervals. Each of the two intervals has both $p_1$ and $p_2$ as endpoints by transversality. A line has just one connected interval between those two points, so L must be a circle, exhausted by the two intervals and their endpoints. Every vortex in M lies on L. The two intervals carry precisely two vortices, of opposite indices by the Hessian formula, and neither endpoint is a vortex. Finally every other component of $\{S=0\}$ would also separate its two adjacent vortices and hence would meet L, impossible since the only zero-level points of S on L are $p_1,p_2\in C$. This proves the assertions.

# Theorem. Structural alternatives at the first possible axial resonance

## statement
In the setting of the axial strict nesting question, let $A,B$ be nonempty bounded connected open materials in $\mathbb R^3$ with compact connected smooth embedded one-sided complete boundaries and connected own exteriors, $\overline A\subset B$. The open material A meets its axis of revolution, parallel to the prescribed unit direction $d$. For one prescribed $k>0$ and exactly $p=e^{ik d\cdot x}$ let the sound-soft Helmholtz totals, with three-dimensional outgoing scattered parts, have identical full complex far fields. Then B has the same axis and meets it. Suppose that exactly one eigenvalue in the axisymmetric Dirichlet spectrum of $\Omega=B\setminus\overline A$, counted with multiplicity, is strictly below $k^2$. Use cylindrical coordinates $(\rho,z)$ with $z=d\cdot x$, and the positive-radius open meridian M of the shell. Write $u$ for the common total restricted from the exterior of A to the shell. For $D=A,B$ take material-outward normal $\nu$, $\tau=(-\nu_z,\nu_\rho)$, $q_D=\partial_\nu U_D$, $W_D=\Im(\overline{q_D}\partial_\tau q_D)$. Let $J=\Im(\bar u\nabla u)$ and $S_\rho=\rho J_z,\ S_z=-\rho J_\rho$.

Then M is a Jordan disk and S is single valued with common boundary value normalized to zero. For each unit $c$ the real projection $\Re(cu)$ has two nodal domains in M and its interior zero set is one smooth proper embedded line or one smooth simple closed curve. The critical points of S in M are exactly the simple zeros of u, with $\operatorname{Hess} S=\rho\det D(\Re u,\Im u)I$ there. Each component of either strict sign of S is simply connected with exactly one such point. Exactly one of the following alternatives holds.

1. S has a strict constant sign $\varepsilon$ throughout M. There is exactly one vortex in M, of index $-\varepsilon$. We have $\varepsilon W_A\ge0$ and $\varepsilon W_B\le0$ throughout the two open generating arcs. Neither W vanishes identically on any open arc.
2. S changes sign. There are exactly two vortices in M of opposite indices. The interior zero set of S is one proper embedded line. For some unit $c$, $\Re(cu)$ has a simple closed interior nodal curve, $\Re(cq_A)>0$ throughout the entire inner wall and $\Re(cq_B)<0$ throughout the entire outer wall, including their poles. Correspondingly $\Re(cq_A)dS_A-\Re(cq_B)dS_B$ is a positive measure with Fourier transform zero on $|\xi|=k$.

Only positive-radius zeros of u in M are counted. No multiplicity upper bound is assumed. This structural assertion does not claim that either alternative is impossible.

## proof

Lemmas 1–4 give the geometry, the interior assertions and the sign-changing alternative up to its wall consequences. The stream is not identically zero by Lemma 3 and nontriviality of u. If it does not change sign it is nowhere zero in M since zero is regular. There is a single extremum by Lemma 3, with index of u equal to the sign of the ordered Jacobian, which is $-\varepsilon$ by the Hessian formula.

For a positive-radius wall point $y$, use signed material-outward distance $t$ and arclength in the direction $\tau=(-\nu_z,\nu_\rho)$. We have $u(y+t\nu)=tq_D(y)+O(t^2)$ with tangential derivatives on the shell side. The tangential gradient on the parallel curve includes a real metric factor $1+O(t)$. Hence
\[
  \partial_t S(y+t\nu)=(\rho(y)+t\nu_\rho)J(y+t\nu)\cdot\tau
    =\rho(y)t^2 W_D(y)+O(t^3).
\]
Integration gives $S(y+t\nu)=\rho(y)W_D(y)t^3/3+O(t^4)$. The shell is on $t>0$ at A and $t<0$ at B. These facts give both weak inequalities. On any open subarc the pressure is nonzero somewhere by the Cauchy argument of Lemma 1. If W vanished throughout that arc, a smaller interval of nonzero pressure would have constant argument. A nontrivial real projection would then have zero Cauchy data on an open wall patch and vanish in the shell, impossible. This uses no quotient at a pressure zero.

If S changes sign, use the projection of Lemma 4. The compact nodal circle in M has its entire bounded inside in M since M is a disk. Its outside in M is connected and contains a relative neighborhood of the entire boundary. Replace c by $-c$ if necessary to make $v=\Re(cu)$ positive there. In three dimensions the rotated circle stays a positive distance from the walls and the axis. At interior points on the free axis, v is nonnegative nearby by continuity and strictly positive by the strong minimum principle applied to $\Delta v=-k^2v\le0$ locally. Thus on the shell side of every wall point, including every pole, v is positive in a neighborhood in the fluid. At each point the interior ball condition and the three-dimensional Hopf boundary point lemma for this superharmonic function give a strictly positive derivative into the shell. Those derivatives are $\Re(cq_A)$ and $-\Re(cq_B)$ respectively. Finally take the second Green identity on the shell for v against $e^{-i\xi\cdot x}$ with $|\xi|=k$. The zero traces remove the values of v, and the outward shell normals are $-\nu_A$ and $\nu_B$. Multiplying the remaining equality by $-1$ proves the stated Fourier vanishing with both densities positive.

This proves the structural alternatives only.

# Part II. Exclusion of closed nodal circles at the second axial level

The proof uses ideas of Chen, Long and Zhang, [arXiv:2612.11171](https://arxiv.org/abs/2612.11171), in particular their three streams, Bochner argument, and three marked boundary points. We supply the arguments we need. We work with a positive potential with subharmonic logarithm. We use three concentrated positive potentials, with six adjustable parameters including the marked points and the spectral shift, to obtain the three-point property. A separate approximation and collar argument treats the axis. No planar nodal-line or multiplicity assertion is used as an external theorem.

# Lemma 5. An obstruction on a regular disk

## statement

On the unit disk let W be real analytic in a neighborhood of the closed disk, strictly positive there, with $\Delta\log W\ge0$ on the disk. If the Dirichlet form for $-\Delta-W$ has exactly one negative eigenvalue counted with multiplicity, its nullity is at most two.

## proof

Suppose the kernel has three independent real elements. Each nonzero kernel element has two nodal domains and no interior critical zero. Indeed the first eigenfunction is simple, positive, at a negative eigenvalue, and the component truncation and minimization proof in Lemma 1 applies with form $\int(|\nabla h|^2-Wh^2)$ and no rotation step. The short-ray proof in Lemma 2 then applies verbatim using the first nonzero homogeneous Taylor term. Here we use the classical analytic elliptic regularity theorem, including its Dirichlet boundary version: for a strongly elliptic scalar operator with analytic coefficients, analytic forcing and analytic Dirichlet data on an analytic noncharacteristic boundary, a smooth solution is analytic up to the boundary locally. All data here are zero apart from the analytic coefficients, and smooth regularity first follows by ordinary Dirichlet bootstrap on the circle.

At a boundary point each nonzero kernel element has order at most three. In orthonormal tangential and inward normal Cartesian coordinates $(s,t)$ centered there, its leading polynomial of degree m is harmonic and zero on the tangent line, hence a nonzero multiple of $\Im(s+it)^m$. If $m\ge4$ the open inward half-plane contains four strictly interior short rays in angular order with alternating signs. Joining the first and third on their sign side as in Lemma 2 gives a Jordan curve with vertex on the boundary. The second and fourth rays start on opposite sides, contradicting connectedness of the other sign domain. Since at each order only one independent leading term is possible, in any three-dimensional kernel subspace a basis adapted to successive orders at this point has orders $1,2,3$.

Write $U=(u_1,u_2,u_3)$ for a fixed real basis of such a subspace. Use subscripts $x,y$ for planar Cartesian derivatives. The determinant
\[
 D=\det(U,U_x,U_y)
\]
never vanishes inside, by absence of critical zeros of nontrivial linear combinations. Orient the basis so $D>0$. With $d$ now distance to the circle we have $D\asymp d^4$ near it. Indeed in the adapted basis along each inward normal the leading determinant from $t,2st,3s^2t-t^3$ is $-4t^4$ up to nonzero scaling and orientation. Replacing the basis multiplies by a nonzero constant. In the fixed basis all lower normal coefficients vanish, and the fourth coefficient is continuous and nowhere zero on the compact circle, giving uniform bounds.

The identities $\Delta U=-WU$ and determinant differentiation give
\[
 \Delta D=-WD+4\det(U,U_{xx},U_{xy}),\qquad
 -\Delta\log D-W=(b-f)^2+(e+c)^2\ge0 .
\]
Indeed put $U_{xx}=aU+bU_x+cU_y$, $U_{xy}=hU+eU_x+fU_y$ and $U_{yy}=-WU-U_{xx}$. Terms involving first derivatives of W have a repeated U. The logarithmic first derivatives of D are $b+f,e-c$, and $\det(U,U_{xx},U_{xy})/D=bf-ce$.

Define a vector of primitives by $P_x=-U\times U_y,\ P_y=U\times U_x$, with $P=0$ on the circle. The equation gives integrability, the disk is simply connected, and both derivatives vanish on its boundary. Set $Q=U\cdot P$. Since $U_x\cdot P_x=U_y\cdot P_y=D$ and $\Delta P=-2U_x\times U_y$,
\[
 \Delta Q+W Q=2D,\qquad Q=O(d^6),\qquad \nabla Q=O(d^5).
\]
For the estimates, changing basis by C sends P to $(\det C)C^{-T}P$ and Q to $(\det C)Q$. In a basis adapted at a boundary point, the i-th component of P along that normal vanishes to order at least the sum of the other two orders by integration. This gives order at least six for Q, uniformly by Taylor expansion of the fixed smooth Q in boundary normal coordinates, also giving the gradient estimate.

For any smooth compactly supported h, integrated Bochner in the conformal metric $D(dx^2+dy^2)$ gives
\[
 \int\frac{(\Delta h)^2}{D}\ \ge\ \int\frac{-\Delta\log D}{D}|\nabla h|^2 .
\]
In fact the integral of the squared metric Laplacian is that of the squared metric Hessian plus the curvature times the squared metric gradient. The Hessian term is at least half the left side, and the curvature is $-(2D)^{-1}\Delta\log D$. All displayed planar integrals use Lebesgue measure. Since $\Delta\log(W/D)\ge W$, we have $\Delta(W/D)\ge W^2/D$. Integrating the cross term by parts now gives
\[
 \int\frac{\Delta h\,(\Delta h+Wh)}{D}
 \ \ge\ \frac12\int\frac{W^2h^2}{D}.
\]
Use h equal to Q times a cutoff zero for $d<\delta$ and one for $d>2\delta$, with derivatives of orders one and two bounded by $C/\delta$ and $C/\delta^2$. The equation and boundary estimates give $\Delta h=O(d^4)$ uniformly near the boundary. Dominated convergence yields left side $2\int\Delta Q=0$ by the boundary gradient estimate. The right side is strictly positive since Q cannot be identically zero. This contradiction proves the lemma.

The conclusion also holds on any image of the disk under a univalent analytic map F extending univalently past the closed disk, for potentials analytic past that closure satisfying the same inequalities. Conformal pullback preserves the energy and the signs and kernel of the form, and replaces W by $|F'|^2 W\circ F$, which has subharmonic logarithm.

# Lemma 6. Axial multiplicity without a spectral gap assumption at index four

## statement

In the setting of Part I the axial eigenvalue $\lambda=k^2$ has multiplicity exactly two.

## proof

Use $x=\rho>0$ and vertical coordinate z. Omitting a common factor $2\pi$, multiplication by $\sqrt x$ identifies the weighted real $L^2$ space with ordinary planar $L^2(M)$. The transformed operator is the Friedrichs operator
\[
 H=-\Delta-V,\qquad V=\frac{1}{4x^2},
\]
with form initially on $C^\infty_c(M)$. Indeed the form identity follows by integrating the cross term in $\int x|\nabla(f/\sqrt x)|^2$ on this core. The core is dense for the physical energy. Approximate in the invariant space of $H^1_0(\Omega)$ first by rotational averages of smooth compactly supported tests, then cut these off at the axis with a function zero below $\delta^2$, one above $\delta$, affine in $\log x$ in between. The cost of the derivative term squared is $O(1/|\log\delta|)$ by the weight x and bounded axial length, and the remaining errors tend to zero by dominated convergence. Smooth the cutoffs away from the axis. Conversely core tests divided by $\sqrt x$ lift to smooth compactly supported tests in three dimensions. The completed form, denoted by $\mathfrak h$, thus has positive lower bound and compact embedding into $L^2(M)$ by the physical Dirichlet properties. In particular this construction does not impose a zero trace for the original eigenfunction along the free axis.

Choose a Riemann map F of the unit disk onto M and let $D_j=F(r_j\mathbb D)$ with $0<r_j\uparrow1$. These exhaust M by relatively compact analytic disks with parametrizations $F_j(z)=F(r_j z)$ extending conformally past their closures. Let $H_j$ denote the ordinary Dirichlet realization of $-\Delta-V$ there. Extend form functions by zero. The eigenvalues approach those of H from above by min-max and core density, since any finite dimensional trial space can be approximated on a common compact support. For orthonormal eigenvectors at finitely many fixed indices, physical form compactness gives, along a subsequence, strong $L^2$ convergence and weak form convergence. Testing against the core identifies the limits as orthonormal eigenvectors with the limiting eigenvalues. Convergence is smooth on compact subsets by interior elliptic estimates.

The real axial eigenspace at $\lambda$ has dimension at least two and at most three, by independence and injectivity of the value and two first derivatives at an interior point (Lemmas 1–2). Multiplication by $\sqrt x$ preserves this injectivity. Suppose its dimension is three. Take a subsequence for the cluster at indices 2,3,4 as above with real limit basis $\psi_1,\psi_2,\psi_3$. The six products $\psi_a\psi_b$, $a\le b$, are independent in $L^1(M)$. A relation would give a homogeneous quadratic vanishing on the vector of values everywhere by continuity. Where $\psi_1\ne0$ the ratios $\psi_2/\psi_1,\psi_3/\psi_1$ have nonsingular derivative by first-jet injectivity, so the polynomial vanishes on an open set of ratios and all coefficients vanish. There are consequently six real polynomials $g_s(x,z)$ with matrices $(\int g_s\psi_a\psi_b)$ spanning the symmetric three by three matrices. Otherwise a linear functional would annihilate these matrices for all polynomials and hence, by uniform approximation on $\overline M$, for all continuous tests, contradicting independence. On the approximating cluster the associated linear maps $L_j:t\mapsto\sum_s t_s(\int g_s\psi_{a,j}\psi_{b,j})$ are invertible with uniformly bounded inverses for large j by strong convergence.

Consider $H_j-\lambda-\sum_s t_sg_s$ on $D_j$. On the complement of that cluster the compression is invertible with a uniform spectral gap and exactly one negative direction for all sufficiently small t, by the limiting gaps at indices one and five and boundedness of the multipliers. Elimination of the complement gives the symmetric matrix
\[
 D^*_j-L_jt+R_j(t),\qquad
 D^*_j=\operatorname{diag}(\lambda_{\ell,j}-\lambda)_{\ell=2,3,4},
 \quad \|R_j(t)\|\le C|t|^2 .
\]
Indeed the correction is minus the off-block multiplier times the complementary inverse times its transpose, continuous by the resolvent identity. Since $D^*_j\to0$, Brouwer applied to $t=L_j^{-1}(D^*_j+R_j(t))$ on the ball of radius $2\|L_j^{-1}\|\|D^*_j\|$ gives a zero matrix for some $t_j\to0$ (take zero if $D^*_j=0$). Completing the square shows that the new form has exactly one negative direction and nullity three.

Yet $W=\lambda+V+\sum_s t_{j,s} g_s$ is strictly positive with subharmonic logarithm for all large j, uniformly up to arbitrarily small positive x. In fact for $c_0=1/4$ the unperturbed numerator $x^6(W\Delta W-|\nabla W|^2)$ is $6c_0\lambda x^2+2c_0^2$, and the perturbation changes this by $O(|t_j|)$ on bounded M. On each closed $D_j$ the potential is analytic past the boundary. Lemma 5 rules out this triple kernel. Thus the limit multiplicity equals two.

# Lemma 7. Three boundary points on each approximating disk

## statement

For any $D_j$ and any $\lambda_{1,j}<\beta<\lambda_{2,j}$ let $G_\beta$ denote the Dirichlet Green function of $H_j-\beta$, and $K_\beta(s,t)=\partial_{n_s}\partial_{n_t}G_\beta(s,t)$ on distinct boundary points, with both normals outward. For every prescribed boundary point $s_1$ there are two more distinct points $s_2,s_3$, different from $s_1$, such that all three pairwise kernel values are nonpositive.

## proof

**Coordinates and estimates.** Work from now until the end of this lemma on the unit disk, pulling back by $F_j$ with j fixed. Put $J=|F'_j|^2$, and
\[
 W_\mu=J(V\circ F_j+\mu),\qquad L_\mu=-\Delta-W_\mu .
\]
The Green kernel pulls back without a multiplier by the two-dimensional form identity, and each boundary normal derivative acquires a positive scale factor. Write $G_\mu$ and $K_\mu$ for these disk kernels. The generalized eigenvalues with mass J are the $\lambda_{i,j}$. In the gap the form of $L_\mu$ has precisely one negative direction and no kernel. For $\mu>0$, $W_\mu$ is positive analytic with subharmonic logarithm by the calculation in Lemma 6 and conformality.

Write $\lambda_*=\lambda_{1,j}$, let $e_1$ be the positive first eigenfunction normalized by $\int J e_1^2=1$, and put $A(s)=-\partial_n e_1(s)>0$ by Hopf. For $s,t$ on the circle at oriented angular separation $\ell\in(0,2\pi)$ put $d=\min(\ell,2\pi-\ell)$. Uniformly for $\lambda_*<\mu\le\beta$,
\[
 K_\mu(s,t)=H_0(\ell)-\frac{A(s)A(t)}{\mu-\lambda_*}
                +O(1+|\log d|),\qquad
 H_0(\ell)=\frac{1}{4\pi\sin^2(\ell/2)}.                       \tag{1}
\]
Here and below constants may depend on j and $\beta$. To verify (1), let L be the inverse Dirichlet Laplacian on the disk, with kernel
\[
 L(z,w)=\frac1{4\pi}\log\left(1+
 \frac{(1-|z|^2)(1-|w|^2)}{|z-w|^2}\right).
\]
Treating Green functions also as operators, the twice iterated resolvent identity is
\[
 G_\mu=L+LW_\mu L+LW_\mu G_\mu W_\mu L .
\]
The mixed derivative of the first term is $H_0$. Each outer L contributes minus the harmonic Poisson kernel $P_s(z)=(1-|z|^2)/(2\pi|s-z|^2)$, bounded by $C/|s-z|$. Their product integrated in the second term is $O(1+|\log d|)$ by splitting at distance twice the chord from s, scaling in the near part and integrating $C/r^2$ in the far part. In the last term
\[
 G_\mu=-\frac{e_1\otimes e_1}{\mu-\lambda_*}+\mathcal R_\mu .
\]
The remainder is bounded uniformly from $L^p$ into continuous functions for any fixed $1<p<2$. Indeed the weighted spectral decomposition with mass J gives a uniform $L^2$ bound after removing the pole (J and its inverse are bounded). It solves $L_\mu\mathcal R_\mu f=f-J e_1\int e_1 f$. Thus elliptic $H^2$ estimates give $L^2\to C^0$, duality by symmetry gives $L^p\to L^2$, and then $W^{2,p}$ estimates give the asserted bound. Since $LW_{\lambda_*}e_1=e_1$, the residue supplies exactly the pole in (1), with bounded error on replacing $W_{\lambda_*}$ by $W_\mu$ in the numerator. The differentiated formulas follow also by inward difference quotients. For $L((1-h)s,z)/h$ the explicit logarithm gives $C/|s-z|$ outside $|z-s|<2h$ and an $L^p$ norm $O(h^{2/p-1})$ inside by scaling the logarithm. This gives $L^p$ convergence to $P_s$, sufficient also for the product at distinct marks by separating their neighborhoods. Smoothness of the Green kernels off the diagonal up to the boundary follows from ordinary elliptic regularity, uniformly on compact subintervals of the gap.

**A degree under the contrary hypothesis.** Suppose the conclusion fails for $s_1$ and $\beta$. Take $\alpha=\lambda_*+\delta<\beta$ with $\delta>0$ small. Use three counterclockwise successive gaps $\ell_i$ from $s_1$ around the circle, with sum $2\pi$, $s_4=s_1$. Use as parameter region
\[
 \mathcal P=\{\ell_1,\ell_2,\ell_3>h,\ \ell_1+\ell_2+\ell_3=2\pi\}
              \times(\alpha,\beta),
\]
in coordinates $\ell_1,\ell_2,\mu$, where $h>0$ will be chosen after $\delta$. The continuous map with three components
\[
 f_i=\frac{K_\mu(s_i,s_{i+1})}{A(s_i)A(s_{i+1})}
\]
has nonzero Brouwer degree at zero there. Indeed deform it by straight segments to the map
\[
 f_i^0=H_0(\ell_i)-\frac{\beta-\mu}{\delta(\beta-\alpha)} .
\]
On the upper face at least one actual component is positive by our supposition and all model components are positive. On the lower face no simultaneous zero is possible for all sufficiently small $\delta$, even allowing any positive gaps. Otherwise take a sequence $\delta\downarrow0$ with homotopy parameters $t\in[0,1]$ and zeros. Equation (1) forces all three shorter distances $d_i$ to tend to zero, so all marks converge to $s_1$. Multiplying each equation by $d_i^2$ gives
\[
 \frac{d_i^2}{\delta}=\frac{1-t}{\pi A(s_1)^2}+\frac{t}{\pi}+o(1).
\]
The largest of these three short distances equals the sum of the other two, impossible since their ratios tend to one. With $\delta$ fixed sufficiently small, on each lateral face the component for $\ell_i=h$ is positive throughout the homotopy by (1) for h sufficiently small. Finally the model has a single zero at three equal gaps $2\pi/3$ (equal chords force an equilateral triple), and the unique $\mu$ solving the scalar equation is interior for small $\delta$. Its Jacobian is nonsingular since $H'_0(2\pi/3)\ne0$ and the last column is a nonzero constant times $(1,1,1)$. Homotopy invariance gives degree of absolute value one.

We will not infer multiplicity from vanishing of the three entries alone. We realize the degree in a family to which Lemma 5 applies.

**Concentration at the three marks.** Fix the compact parameter closure just obtained. Identify the plane with $\mathbb C$. For $\epsilon>0$ small take
\[
 b_i(z)=\epsilon^{-2}\left|\frac{z-(1+\epsilon)s_i}{\epsilon}\right|^{-2m},
 \qquad m=8 .
\]
These functions are positive analytic past the closed disk and their logarithms harmonic. For any positive coefficients $a_i$ the potential $W_\mu+\sum a_i b_i$ has subharmonic logarithm. Indeed the Laplacian of the logarithm of a positive sum equals the weighted average of the individual logarithmic Laplacians plus the weighted variance of the logarithmic gradients, with weights proportional to the summands.

On three copies of $L^2(\mathbb D)$ let $Cu=(\sqrt{b_i}u)_i$ and put
\[
 T=C G_\mu C^*,\qquad
 B=\operatorname{diag}(a_i^{-1}I)-T .
\]
For each fixed parameter this is a compact self-adjoint T. The form of $L_\mu-\sum a_i b_i$ has negative index $1+\operatorname{ind}_-(B)$ and nullity $\dim\ker B$. To see this, complete the square in either variable in the block form with diagonal entries $L_\mu,\operatorname{diag}(a_i^{-1}I)$ and off-diagonal entries $-C^*,-C$. In the first variable the shift uses $G_\mu C^*$, mapping into the Dirichlet form domain, and the original first block has index one and is invertible. In the second variable the original diagonal block is strictly positive.

Use $z=s_i(1-\epsilon X)$ in copy i. The unitary rescaling carries a function to $\epsilon$ times its pullback on $\mathcal H_\epsilon=\{2X_1>\epsilon |X|^2\}$ where $X_1=\Re X$. Extend the operators T by zero on the remaining space of three copies of $L^2(\mathcal H)$ for $\mathcal H=\{X_1>0\}$, and keep the diagonal scalar blocks of B everywhere. This adds only a positive direct summand. The new ij kernel, zero off $\mathcal H_\epsilon^2$, is
\[
 w(X)G_\mu(s_i(1-\epsilon X),s_j(1-\epsilon Y))w(Y),
 \qquad w(X)=|1+X|^{-m}.
\]
For fixed $\epsilon$ these operators vary continuously in the parameters in Hilbert-Schmidt norm, as follows from rotation continuity in $L^2$ for the Green kernels and resolvent continuity. Uniformly on the parameter closure the following convergences hold in the same norm:
\[
 \begin{split}
 T_{ii}&\longrightarrow T_0,\qquad
 T_0(X,Y)=\frac{w(X)w(Y)}{4\pi}
     \log\left(1+\frac{4X_1Y_1}{|X-Y|^2}\right),\\
 \epsilon^{-2}T_{ij}&=K_\mu(s_i,s_j)\,r\otimes r+o(1)
       \quad(i\ne j),\qquad r(X)=X_1 w(X).
 \end{split}                                                     \tag{2}
\]
For the first line use the exact formula for L, replacing $2X_1$ in the limiting numerator factors by $2X_1-\epsilon|X|^2$, and likewise for Y. The limiting weighted logarithm is square integrable. Indeed the log is bounded by a constant times $1+\log(1+|X|)+\log(1+|Y|)+\log^+(1/|X-Y|)$, and the last singularity is locally square integrable with a uniform bound in the other variable after weighting. The remainder $G_\mu-L$ is bounded continuous and zero at the boundary in either variable, uniformly for $\mu\in[\alpha,\beta]$, by the twice iterated identity and continuity of $z\mapsto L(z,\cdot)$ in $L^2$ up to the boundary (split off a small disk around the logarithm). This proves the first convergence. For distinct marks choose disjoint neighborhoods of fixed radius about each mark uniformly by the gap truncation. In the corresponding product the mixed Taylor coefficient gives the stated second limit, since both boundary traces are zero and the inward components of the displacements are $\epsilon X_1,\epsilon Y_1$. A dominating bound after division is $Cw(X)w(Y)|X||Y|$, by integrating the bounded mixed derivatives on the two line segments from the marks. Outside the product at least one weight is $O(\epsilon^m)$, whereas the unweighted rescaled kernel has $L^2$ norm at most $C\epsilon^{-2}$ by change of variables and the uniform Green kernel bound in $L^2$. The scaled tail is therefore $O(\epsilon^{m-4})$. These estimates, or passage to convergent parameter subsequences, yield uniformity.

The compact operator $T_0$ has a simple largest eigenvalue $\sigma>0$ with a positive unit eigenvector e. A nonnegative test gives a positive quotient by strict positivity of the kernel almost everywhere. Taking absolute values strictly improves the maximal quotient of any sign-changing real maximizer. A nonnegative maximizing eigenvector is strictly positive almost everywhere by its equation, ruling out an orthogonal second one. Thus there is a uniform positive gap from $\sigma$ to the supremum of the spectrum on $e^\perp$.

**Realization of a triple kernel.** Set $a_i^{-1}=\sigma+t_i$ for $|t_i|\le\gamma$ with $\gamma>0$ fixed smaller than half both $\sigma$ and that gap. Split off the three lines spanned by e in their respective copies. The compression of B to their joint orthogonal complement is uniformly positive for small $\epsilon$ by (2). Eliminating it gives a continuous real symmetric three by three matrix R with uniform estimates
\[
 R_{ii}=t_i+o(1),\qquad
 R_{ij}=-\epsilon^2\langle r,e\rangle^2 K_\mu(s_i,s_j)+o(\epsilon^2)
 \quad (i\ne j).
\]
Indeed the couplings from a line to its own complement are $o(1)$ since $T_0e=\sigma e$, and to the other complements $O(\epsilon^2)$. The inverse on the complement has off-diagonal blocks $O(\epsilon^2)$ by comparison with its block diagonal inverse. In each off-diagonal correction this yields $o(\epsilon^2)$, and the diagonal correction is $o(1)$.

Use the three entries $R_{i,i+1}$ with cyclic indices divided by $-\epsilon^2\langle r,e\rangle^2 A(s_i)A(s_{i+1})$, followed by the three diagonal entries. Since $\langle r,e\rangle>0$, the resulting six-component map converges uniformly to $(f,t)$ on the closed product of the parameter region and cube. The latter is nonzero on the boundary and has nonzero degree by the product rule. Thus for small $\epsilon$ all six entries vanish simultaneously somewhere in the interior. By completing squares, B then has no negative directions and nullity three. It follows that $-\Delta-(W_\mu+\sum a_i b_i)$ has exactly one negative direction and nullity three, contradicting Lemma 5. This proves the three-point assertion for each j.

# Lemma 8. Passing back through an interior collar

## statement

No nonzero real axial eigenfunction at $\lambda=k^2$ in the setting of Part I can have an interior nodal circle in M.

## proof

Return to the planar operators H and $H_j$ of Lemma 6 in the original $(x,z)$ coordinates. Suppose such a circle exists. Let v be the eigenfunction, choosing its sign positive on the outer side of that circle, which by Lemma 2 contains all points sufficiently near the boundary of M. Normalize its transform $v_1=\mathrm{const}\cdot\sqrt x\,v$ by a positive factor, and complete it to a real orthonormal basis $v_1,v_2$ of the transformed eigenspace at $\lambda$ by Lemma 6.

Choose a fixed large N with the entire nodal circle and its bounded inside contained in $D_N$, so that on $\Gamma=\partial D_N$ we have $v_1\ge m_0>0$. Take N large enough that for every $j>N$ the Dirichlet first eigenvalue of $-\Delta-V$ on the collar $C_j=D_j\setminus\overline{D_N}$ exceeds $\lambda+1$. This is possible since otherwise with $N\to\infty$ one obtains unit functions supported outside $D_N$ with bounded physical form after zero extension, contradicting compactness in Lemma 6 as every strong limit must vanish on each compact subset of M.

Use $\beta=\lambda-\eta$ with $0<\eta$ small so $\lambda_{1,j}<\beta<\lambda_{2,j}$ for all sufficiently large j. Write $G_{j,\beta}$ for the Green function on $D_j$. On the fixed $\Gamma$, for distinct s,t we have
\[
 G_{j,\beta}(s,t)\ \ge\
 \eta^{-1}\big(v_1(s)v_1(t)+v_2(s)v_2(t)\big)-C,                \tag{3}
\]
where C is independent of small $\eta$ and j can be taken sufficiently large depending on $\eta$. To see this, $G_{j,0}$ is positive by the maximum principle below the first eigenvalue. The norms $\|G_{j,0}(s,\cdot)\|_2$ for $s\in\Gamma$ are bounded independently of large j. Indeed $H_j^{-1}$ maps $L^2$ to $L^2$ uniformly by the positive spectral lower bound, and local $H^2$ estimates on a fixed neighborhood of $\Gamma$ followed by planar Sobolev embedding bound point evaluation. They also give continuity of the evaluation vector in $L^2$. In the difference $G_{j,\beta}-G_{j,0}$ the coefficient at an eigenvalue l is $\beta/[l(l-\beta)]$. Off indices 2 and 3 these coefficients are bounded in absolute value by $C/l^2$ by Lemma 6 and the limiting spectral gaps, with $\eta$ restricted to less than half the limiting lower gap. The resulting kernel is uniformly bounded on $\Gamma^2$ by Cauchy–Schwarz on the two evaluation vectors. Equivalently this part factors as $H_j^{-1}$, a uniformly bounded spectral multiplier, and $H_j^{-1}$, giving the continuous representative locally. At the two remaining indices the cluster kernel for the difference converges uniformly for fixed $\eta$ to
\[
 (\eta^{-1}-\lambda^{-1})\sum_{i=1}^2 v_i(s)v_i(t).
\]
This follows by subsequence compactness as in Lemma 6, the sum being independent of the limiting orthonormal basis. For each fixed $\eta$ take j large enough for an error at most one. Dropping the positive $G_{j,0}$ and absorbing the bounded subtraction proves (3), without uniform boundary estimates at the axis.

Put $K_{j,\beta}=\partial_n\partial_{n'}G_{j,\beta}$ at distinct points of the outer boundary $\partial D_j$. Use $K^C$ for the corresponding kernel on $C_j$ at $\beta$, with normals outward from the collar on both of its boundaries. Below the collar ground state this kernel is strictly positive at all distinct boundary points. Indeed coercivity gives positivity of the Dirichlet inverse by testing the negative part. The positive interior Green function gives a positive Poisson kernel by Hopf, and for a fixed boundary source this kernel is positive inside, zero on every other boundary patch, so another Hopf derivative gives the assertion. Here $V+\beta>0$, so positive solutions are superharmonic. Define the positive measure $dT_a(s)=K^C(a,s)\,ds$ on $\Gamma$ for $a\in\partial D_j$. For distinct $a,b\in\partial D_j$ we have
\[
 K_{j,\beta}(a,b)=K^C(a,b)+
       \iint_{\Gamma^2}G_{j,\beta}(s,t)\,dT_a(s)\,dT_b(t).       \tag{4}
\]
Indeed for both source variables in the collar, subtract the collar Green function. The difference in the first variable solves the homogeneous equation with zero outer values and inner trace the full Green function. Represent it by the collar Poisson kernel $-\partial_{n_s}G^C$ on $\Gamma$, and similarly represent that trace in the other variable. For a source exactly on $\Gamma$ one obtains this last representation by taking the source from inside $D_N$, using local logarithmic integrability for the trace limit. In smooth curve coordinates a normal displacement h gives a singularity bounded by $C(1+|\log|s-t||)$ locally, by the usual planar logarithmic fundamental solution with bounded remainder for a smooth potential. Differentiating at the two outer marks is legitimate since the two boundary curves are separated for fixed j. Each differentiated Poisson factor contributes a minus sign, giving (4).

For $a\in\partial D_j$ set $p_a=T_a(v_1)>0$ and $\theta_a=T_a(v_2)/p_a$, using T for integration. By (3)–(4) and $T_a(1)\le p_a/m_0$,
\[
 K_{j,\beta}(a,b)\ge K^C(a,b)
       +p_a p_b\left(\frac{1+\theta_a\theta_b}{\eta}
                                    -\frac{C}{m_0^2}\right).
\]
The ratio is continuous on the connected outer circle. If it vanishes somewhere, take that point for a. If it never vanishes, it has a single sign and we may take any a. In either case $1+\theta_a\theta_b\ge1$ for every b. Choose $\eta$ sufficiently small and then j sufficiently large. Every entry with this a and $b\ne a$ is strictly positive, contrary to Lemma 7. This excludes the circle.

# Theorem. Sharpened structural conclusion at the lowest possible axial resonance

## statement
Sharpened structural conclusion for the axis-touching three-dimensional strict nesting problem. Fix any prescribed $k>0$ and unit $d$, with the single incident plane $p=\exp(ikd\cdot x)$ of coefficient exactly one. Let $A,B$ be nonempty bounded connected open sound-soft materials in $\mathbb R^3$, each with connected exterior and compact connected smooth embedded one-sided full boundary, $\overline A\subset B$. The open material A meets its axis of revolution parallel to $d$. Assume equality of the complete complex far fields for the exterior Helmholtz totals $U_D$ with zero full Dirichlet data and three-dimensional outgoing Sommerfeld scattered parts $U_D-p$. Then B is coaxial and meets the axis. Suppose there is exactly one strictly lower axisymmetric Dirichlet eigenvalue of $\Omega=B\setminus\overline A$ than $k^2$, counted with multiplicity. Then $k^2$ has multiplicity exactly two in that sector. For the shell restriction $u$ of $U_A$, every nonzero real projection $\Re(cu)$, $|c|=1$, has in the open positive-radius meridian M a single proper embedded nodal line, never an interior nodal circle. The stream
$S_\rho=\rho\Im(\bar u u_z)$, $S_z=-\rho\Im(\bar u u_\rho)$, normalized by its common zero value on the meridian boundary, has a strict constant sign $\varepsilon$ on M. There is precisely one zero of u there, simple and of index $-\varepsilon$ in the coordinates $(\rho,z)$, $z=d\cdot x$. With material-outward normal $\nu$, meridian tangent $\tau=(-\nu_z,\nu_\rho)$ and $q_D=\partial_\nu U_D$, one has
$\varepsilon\Im(\overline{q_A}\partial_\tau q_A)\ge0$ and $\varepsilon\Im(\overline{q_B}\partial_\tau q_B)\le0$ throughout the open generating arcs, neither expression identically zero on any open subarc. This is a conditional structural statement excluding the sign-changing stream alternative only. It does not assert that the remaining alternative is impossible.

## proof

Lemmas 1 and 6 give the common axis, the spectral position and exact multiplicity. Lemmas 2 and 8 force every projection curve to be a proper line. Lemma 4 would produce a circle if S changed sign, so that alternative is excluded. The first alternative of Part I now gives the remaining conclusions, with the same material normals and no division by pressure at its zeros. The only zeros counted here are in M. This proof does not exclude the strict one-sign stream or prove the proposed lower bound of two strictly lower eigenvalues.


# Part III. Boundary direction of the full axial doublet

Parts I and II above are the unchanged G4 proof from commit 8560c0de34ba48aff209868cf59c10743f7bb0bc, research/cb3d-n2-20261217/review-g4/manuscript.md. In this part we use those hypotheses and notation. The following auxiliary perturbations act on the three-dimensional shell eigenproblem alone. They are never used to vary the physical scattering experiment. In particular the base factor $\phi$ in T remains fixed.

# Lemma 9. Perturbations preserving the double kernel

## statement

Fix a real basis $v,w$ of E. If F is a real polynomial in $(\rho^2,z)$ with
\[
 \int_\Omega Fv^2=\int_\Omega Fvw=\int_\Omega Fw^2=0,
\]
and $e\in E$, there is a family of real polynomial potentials $V_t=tF+O(t^2)$ in a fixed finite-dimensional space, such that $-\Delta - V_t$ with the same three-dimensional Dirichlet condition has exactly one lower axial eigenvalue and multiplicity two at $\lambda=k^2$, for small t. With $\mathcal R$ denoting the reduced inverse of $-\Delta-\lambda$ in the real axial sector, zero on E, there are real eigenfunctions
\[
 v_t=v+t(\mathcal R(Fv)+e)+O(t^2).
\]
The expansion holds in every fixed smooth norm. Their positive-radius meridian nodal sets are single proper lines with exactly two sign domains, for small t.

## proof

All integrals here use physical volume. The three moment functionals are independent. A relation on the polynomials extends to every continuous axial test by Stone–Weierstrass on the compact meridian, since $\rho^2,z$ separate its points. It would imply that a real homogeneous quadratic in $v,w$ vanishes pointwise. On a connected open ball with $v\ne0$, $w/v$ is nonconstant by unique continuation and independence, so the quadratic would vanish identically. Choose three polynomial directions spanning the symmetric two by two moment matrices.

Write $\Pi$ for the physical orthogonal projection onto E and $Q=1-\Pi$. For a small potential V in the span of the four indicated polynomials, the compression of $H(V)=-\Delta-\lambda-V$ to Q is invertible by the gaps from Part II. For each $f\in E$ the vector
\[
 f+y(V,f),\qquad y(V,f)=(QH(V)Q)^{-1}Q(Vf)
\]
solves the complementary equation, using the inverse only on Q. The remaining equation has symmetric matrix on E given by the bilinear form pairing $H(V)(f+y)$ with E. At zero its derivative is minus the moment matrix, since $H(0)E=0$. The real implicit function theorem applied to the three corrections about $tF$ sets this whole matrix equal to zero, with the three correction coefficients $O(t^2)$. This remains valid if F itself is zero. The gaps and bounded perturbation preserve the lower count and exclude additional kernel elements. Take $f=v+te$. The Neumann series gives the expansion with the indicated sign, initially in $L^2$. In the equation for y the terms $Q(Vf)$ and $Q(Vy)$ gain the available regularity of f and y, respectively, Q subtracting smooth functions. Standard smooth Dirichlet elliptic estimates iterated on the fixed domain, also applied to the difference after subtracting the linear term, give the asserted expansion by Sobolev embedding.

We check the nodal conclusion for these potentials. The proof of Lemmas 1–2 concerning the positive simple ground state, invariant truncations in the three-dimensional form, continuation and short-ray separation applies to $-\Delta - V_t$ without change to the topology. Here analyticity at positive radius follows from the analytic coefficients, and the zero-order term does not change the leading harmonic polynomial. Thus only an interior circle must still be excluded. We give the details of transferring Lemmas 5–8 to this situation to avoid assuming stability of the zero set.

After the same unitary transformation put $V=1/(4\rho^2)+V_t$ in Lemmas 6–8. The smooth bounded addition leaves the form domain, core cutoff estimate, compactness, exhaustion convergence of eigenvalues and local eigenfunction convergence unchanged. The lower bound stays positive by making t small. Multiplicity two is already exact by construction. For all the approximating disks at once, the gap parameters $\mu\in[\lambda_{1,j},\lambda_{2,j}]$ of this perturbed operator lie in a fixed positive compact interval: the lower bound follows from the full ground level and the upper from the first fixed disk and min-max. In the disk argument before conformal pullback,
\[
 W=\frac1{4\rho^2}+\mu+V_t,\qquad
 \rho^6(W\Delta_2W-|\nabla W|^2)=\frac18+\frac32\mu\rho^2+O(\|V_t\|_{C^2}),
\]
uniformly on the bounded meridian for small t. Consequently W is positive with subharmonic logarithm there. On each exhaustion disk it is analytic past the boundary. After conformal pullback the logarithm remains subharmonic. Thus Lemma 5 and the whole proof of Lemma 7 apply, including the added positive peaks, the gap resolvent and the prescribed first mark. For Lemma 8 the compactness estimate on shrinking collars still holds, $V+\beta$ is positive for $\beta$ just below $\lambda$, and the local $H^2$ estimates on the fixed interface hold with a smooth bounded coefficient there. The exact two-dimensional limiting eigenspace and both gaps give (3) for the perturbed operator by the same spectral argument. The maximum principle below the collar ground level and representation (4) are unchanged. A circle again gives a strictly positive first coordinate on the fixed interface and then an everywhere positive off-diagonal row, contradicting the three-mark property. No auxiliary field is required to be outgoing.

# Lemma 10. Variation of the entire normalized boundary value

## statement

For fixed $v\ne0$ the space of $T(\mathcal R(Fv)+e)$ in Lemma 9 is dense in the real $C(\partial M)$. In addition arbitrary values and first arclength derivatives at any finite set of distinct points of the open boundary pieces can be prescribed exactly for this first variation.

## proof

The physical ground state is smooth, positive within the shell and has nonzero inward normal derivative at every wall point by Hopf in three dimensions. In a smooth collar of each three-dimensional wall divide a Dirichlet function and the ground state separately by the inward distance, using the integral of the normal derivative along the normal segment. This shows continuity through the four meridian corners, including along the free axis, and bounds division as a map from $C^r$ functions of zero trace to $C^{r-1}$ in the collar for integers $r\ge1$. Elsewhere ordinary division suffices. In particular the quotient on A is the quotient of material normal derivatives, and on B the quotient of either the inward or the material normal derivatives. The phase of $Tu$ is that of $q_A,-q_B,u$ on A, B and the free axis respectively.

We prove the two assertions with the same transposition argument. Let $\sigma$ be either a finite real signed measure on the circle annihilating the variations or a real linear combination of the finitely many value and derivative evaluations annihilating them. In either case $\sigma(T e)=0$ on E. Fix a finite $p>3$. In the measure case let Y be the real axial $L^p(\Omega)$. In the jet case let Y be the real axial $W^{1,p}_0(\Omega)$, so that its smooth members have zero boundary trace. The map
\[
 g\longmapsto K(g):=\sigma(T\mathcal R g)
\]
is continuous on Y. Indeed $\mathcal R$ maps $L^p$ boundedly into $W^{2,p}$, and $W^{1,p}$ into $W^{3,p}$, by the reduced $L^2$ bound, the equation $(-\Delta-\lambda)\mathcal Rg=Qg$ and the usual global Dirichlet estimates on a smooth domain. For the first step one can first use $H^2\hookrightarrow L^\infty$ in dimension three. The equation holds on general tests by rotational averaging. Sobolev embedding and the preceding division estimates give the required boundedness. In the measure case K therefore has an axial $L^{p/(p-1)}$ representative, by extending by rotation averaging to general data.

In both cases extend K to compact interior tests by rotation averaging. It is a distribution in the full three-dimensional interior, and it solves $(-\Delta-\lambda)K=0$ off the axis. In fact on an axial compact test supported away from the axis $\psi$,
\[
 K((-\Delta-\lambda)\psi)=\sigma(T(\psi-\Pi\psi))=0 .
\]
Here $T\psi$ can be nonzero on the free axis even for a compact three-dimensional test. Accordingly this displayed zero is justified initially **only for tests supported away from the axis**, whose averages are also away from it. The equation and interior smoothness are asserted on the off-axis interior at this step. To complete the argument one must rule out distributions supported on the free axis, as we do below.

The moment condition and linear algebra give, for all polynomial F,
\[
 K(Fv)=\int_\Omega F(\alpha v^2+\beta vw+\delta w^2)
\]
for three real constants. This extends to all smooth axial compact interior tests F, including in the jet case. Indeed approximate F and its first derivatives uniformly on a containing ball by polynomials in Cartesian coordinates (for example smooth by a Gaussian after compact extension, then take its convergent Taylor polynomials on that ball), and rotate-average the polynomials. Rotation averages are polynomials in $\rho^2,z$, and the products with v converge in $W^{1,p}_0$. Thus $vK=\alpha v^2+\beta vw+\delta w^2$ as distributions throughout the interior. Off the axis it is pointwise by the preceding elliptic equation. There is an off-axis nodal point of v where w is nonzero by G4: the projection line contains more than the single common vortex. Hence $\delta=0$. By continuity and analyticity away from the axis we have $K=\alpha v+\beta w$ there.

In the measure case its $L^{p/(p-1)}$ representative therefore equals this same function everywhere almost surely. In the jet case all evaluated points are in open boundary pieces. If some are on the free axis, a further argument is required at them.

In fact in the jet case the same elliptic equation holds in the whole interior except for the finitely many marked free-axis points: compact tests supported away from them give zero on their jets after averaging. Thus $K-\alpha v-\beta w$ has support in these points, by smoothness and the established off-axis identity. Its image by $-\Delta-\lambda$ is a distribution of order at most one there, because on an interior test it is precisely $\sigma(T\psi_{\rm av})$ with $\psi_{\rm av}$ the rotation average, and $\phi$ is strictly positive at the marked points. A distribution supported at finitely many points is a finite sum of derivatives of point masses. At any one point the highest nonzero order would increase by two under $-\Delta-\lambda$, since its highest symbol is multiplied by a nonzero quadratic polynomial. This is impossible, hence no point terms remain.

In both cases smooth compact axial tests are dense in Y by averaging, crucially using the zero-trace space in the jet case. It follows that K acts on all Y by integration against $\alpha v+\beta w$. But $K(v)=K(w)=0$ by the definition of $\mathcal R$ and both eigenfunctions belong to Y. Thus $K=0$ on Y.

For smooth axial zero-trace h with $g=(-\Delta-\lambda)h\in Y$, we obtain
\[
 \sigma(Th)=K(g)+\sigma(T\Pi h)=0 .
\]
In the measure case take $h=\phi P(\rho^2,z)$ for all real polynomials P. Their restrictions are dense on the whole circle by separation of points. Thus $\sigma=0$ and real Hahn–Banach and the representation of continuous functionals by measures prove uniform density. In the jet case take $h=\phi H$, with H smooth axial and constant in normal distance in a collar of both walls. Then $(-\Delta-\lambda)h$ vanishes on the walls by the product rule, so it belongs to Y. Such H prescribe arbitrary first jets at the indicated points. On each open wall use disjoint arclength bump functions and their linear multiples, continued constantly in normal distance and then cut off. At a free-axis mark use a bump in z and $\rho^2$ inside the shell, times an affine function of z. Hence no nonzero combination of the finite jet evaluations annihilates the variations. Finite-dimensional linear algebra proves exact surjectivity.

# Lemma 11. Boundary alternation, including the corners

## statement

Each nonzero $v\in E$ has exactly two zeros of $Tv$ on the whole meridian circle. They change sign there, with nonzero first derivative at any such zero in an open piece.

## proof

For each small perturbation in Lemma 9, including the zero perturbation, four strictly alternating values of $Tv_t$ in cyclic order are impossible. A nonzero boundary value of the quotient has that sign throughout a relative neighborhood. In a closed-disk chart start four disjoint short radial segments there, having the prescribed signs on their interior parts. Connect the two positive segments in the positive domain by a simple arc, trimming it between the last visit to the first segment and the first visit to the second, to obtain a crosscut with interior in the positive domain. The other two segments start on opposite sides and cannot be connected through negative points. This contradicts the two sign domains. This argument works also at a corner or on a free axis, since the quotient is continuous there and the physical factor is strictly positive in M.

If $Tv$ were nonnegative everywhere (including identically zero), use Lemma 10 to make the first variation strictly positive on the whole circle. Lemma 9 and the division estimate make $Tv_t$ strictly positive for small positive t. A negative nodal domain still exists and the zero set must now be compactly contained in M, contradicting the proper line of Lemma 9. Apply this also to $-v$. Thus both signs occur and at least two distinct zeros exist. If three distinct zeros existed, choose a fourth point of nonzero value and prescribe by uniform density the three first variation signs giving strict alternation with that fourth point. For small positive t this contradicts the crosscut argument. Exactly two zeros remain, necessarily both sign-changing.

If at an open-piece zero the first derivative vanished, choose a local oriented coordinate s centered there so that the signs on the two sides are negative and positive respectively. By Lemma 10 choose variations with jets $(0,-1)$ and $(1,0)$ in this coordinate. Combine the two polynomial directions and the two E corrections using independent parameters in Lemma 9 (the same implicit function proof with two parameters). Since the first derivative of the value with respect to the second parameter is one at the origin, we may solve for that parameter as $O(t^2)$ to keep the value at the point exactly zero. Then the s-derivative there is $-t+O(t^2)$, by the smooth expansion and division. For small positive t retain the two original strict signs at fixed nearby points and insert between them the new signs positive and negative immediately beside the zero. This gives four strict alternations, impossible. No nonzero arclength derivative is asserted at the poles.

# Theorem. Boundary phase of the axial doublet

## statement
Sharpened structural conclusion for the axis-touching three-dimensional strict nesting problem. Fix any prescribed $k>0$ and unit $d$, with the single incident plane $p=\exp(ikd\cdot x)$ of coefficient exactly one. Let $A,B$ be nonempty bounded connected open sound-soft materials in $\mathbb R^3$, each with connected exterior and compact connected smooth embedded one-sided full boundary, $\overline A\subset B$. The open material A meets its axis of revolution parallel to $d$. Assume equality of the complete complex far fields for the exterior Helmholtz totals $U_D$ with zero full Dirichlet data and three-dimensional outgoing Sommerfeld scattered parts $U_D-p$. Then B is coaxial and meets the axis. Suppose there is exactly one strictly lower axisymmetric Dirichlet eigenvalue of $\Omega=B\setminus\overline A$ than $k^2$, counted with multiplicity.  Write $M$ for the open positive-radius shell meridian, $z=d\cdot x$, $E$ for the full real axial eigenspace there at $k^2$ with the original three-dimensional Dirichlet energy and mass, and $\phi>0$ for the shell Dirichlet ground state. Let $u=U_A|_\Omega$. On $\partial M$ let $T$ mean restriction after division by $\phi$, extended across zero Dirichlet walls by the normal derivative quotient.

Then each $0\ne v\in E$ has exactly two distinct zeros of $Tv$ around $\partial M$, both sign-changing, simple when on the open wall arcs or open free axis segments. The continuous boundary value $Tu$ never vanishes, and $Tu/|Tu|$ is a homeomorphism onto the unit circle with degree $-\varepsilon$ in $(\rho,z)$ order, where $\varepsilon$ is the sign inside M of the stream with $S_\rho=\rho\Im(\bar u u_z),\ S_z=-\rho\Im(\bar u u_\rho)$ and $S|_{\partial M}=0$. In particular both material-outward pressures $q_D=\partial_{\nu_D}U_D$ are nonzero everywhere, including poles. For $\tau=(-\nu_z,\nu_\rho)$ and $W_D=\Im(\bar q_D\partial_\tau q_D)$ we have $\varepsilon W_A>0,\ \varepsilon W_B<0$ on the open generating arcs. The absolute phase spans on the two complete generating arcs have sum strictly less than $2\pi$, and no value on one wall is a negative real multiple of any value on the other. At least one wall admits a common rotation of the pair of pressures giving $h+ig$ with $h>0$ throughout that wall and $g/h$ strictly monotone along its meridian. This is a conditional boundary structure conclusion only.

## proof

The preceding lemmas apply to every real projection, since the two components of u span E. Suppose $Tu$ vanishes at two distinct boundary points. A projection vanishing at any further point where $Tu\ne0$ then has three zeros. If $Tu$ vanishes at exactly one point, the complementary open arc maps continuously and injectively to the projective circle by taking the direction of $Tu$ modulo $\pi$, again by the two-zero bound. On the open interval a continuous phase lift of $Tu$ is therefore injective modulo $\pi$, hence monotone with range of length at most $\pi$. One real projection must have a single weak sign on the arc and thus on the whole boundary. This contradicts Lemma 11. Consequently $Tu$ is nowhere zero, including at the four poles.

The degree of its normalized direction on the positively oriented boundary in $(\rho,z)$ coordinates is the sum of interior indices of $u/\phi$, hence $-\varepsilon$ by Part II. This uses the continuous quotient on the closed Jordan disk and the single simple interior zero, with $\phi>0$ there. Nonzero degree implies surjectivity. Each antipodal pair has only two preimages in total by Lemma 11, so each direction occurs once, giving a homeomorphism. At any point of an open boundary piece, the projection vanishing at that point has nonzero derivative there, hence the phase derivative does not vanish. In particular the weak signs of Part II are strict on both open generating arcs. The pole values of q are nonzero by Hopf for $\phi$ and the nonvanishing quotient.

The four consecutive boundary pieces map to arcs of strictly positive length partitioning a single turn, so the two absolute pressure phase spans sum to less than $2\pi$. Negative proportionality between $q_A$ and $q_B$ would give the same direction for $Tu$ at two different points, since the ground-state derivatives have opposite signs in the material normals. At least one wall has span strictly below $\pi$. Center that phase interval at zero by a common rotation. Its real part h is then strictly positive on that entire wall, and $g/h$ is the tangent of the rotated phase, strictly monotone, with nonzero derivative on the open meridian. We do not identify this wall with a specified sign of W.

An invertible real change of basis postcomposes boundary directions with the normalization of an invertible linear plane map. It preserves the homeomorphism, disjointness and the property of lying in an open semicircle. It need not preserve numerical lengths of arcs. It multiplies each W by the determinant, as it does the current and the signed stream. Only a common scalar rotation was used to center the physical phases.


Use AGENTS.md to verify the above proof for the statement.