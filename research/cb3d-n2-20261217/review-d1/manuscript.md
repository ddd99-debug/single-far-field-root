# A stream dichotomy at the lowest possible axial double resonance

This proof is for the structural assertion stated at the end. It is independent of any proposed physical exclusion of its two alternatives. Gradients and the ordered Jacobian in the meridian use $(\rho,z)$ in that order. The normal of a wall always points out of its material. Write $U_D$ for the exterior Helmholtz total for D and $\Gamma_D=\partial D$.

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
