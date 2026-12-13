# Identification of every aligned elliptic meridian ring from its preassigned single plane

## Statement

For any prescribed k>0 and d on the unit sphere, let the sole physical incidence be exp(ik d dot x) with coefficient one and let the entire complex far field use the original outgoing FF4 normalization. Among the genuine three-dimensional sound-soft solids obtained by revolving an ellipse with radial/axial semiaxes a,b>0 and radial center R>a around an arbitrary real axis, equal columns force equal bodies. Both possible aspect orders and the circle are included. If either axis is not parallel to d, the corresponding conclusion holds against every original smooth CB competitor. In the remaining axial case the claim here compares two members of this family. The ellipse axes in a meridian are the radial and axial coordinate directions.

## Proof

The nonaxial comparison is the first component below. Otherwise both rotational axes are parallel to d. The rotation derivative identity near infinity propagates through each connected fluid; on the wall nonvanishing of the conormal on a dense open subset implies tangency of both rotation generators. A bounded nonempty material cannot be invariant under rotations around two different parallel axes (the two half-turns generate a nonzero translation). Thus the line is common. Use coordinate origin along it and orient z along d. An axial translation multiplies both translated fields by the same known incident factor and transforms both far fields by the same observation phase. The third component shows that the axial height extent of the convex scattering support is positive exactly when b>a, and then identifies the meridian center height, the focal length and the toroidal radius by the pair of singular focal circles. For a comparison of the two positive-extent rings, the common parameters reduce it exactly to the fourth component. For zero extent the second component gives the full comparison, including the circle. These cases exhaust the stated family. The exact four submitted component texts follow so their interfaces and individual arguments can be checked together.


### Complete component submitted in 20261129T093242Z_511638d98218

# Nonaxial single-plane uniqueness for every smooth body of revolution against unrestricted three-dimensional competitors

## Statement

Fix any \(k>0\), \(d\in S^2\), and exactly the coefficient-one plane \(p(x)=e^{ikd\cdot x}\). Let \(A\) be any original smooth sound-soft CB material invariant under all rotations about a real line \(\ell\). Suppose \(d\) is not parallel to \(\ell\). For any original CB material \(B\), equality of the complete complex FF4 for this one plane implies \(B=A\). The material, entire embedded one-sided smooth boundary, and whole exterior of each body are connected. There is no restriction on size, location, meridian shape, topology, intersection of the exteriors, analyticity of either wall, symmetry of the competitor, or possible interior Dirichlet eigenvalues. This includes every solid circular ring torus at every nonaxial incidence. The unrestricted conjecture for general references and the all-size axial-incidence question are separate.

## Proof

Work in coordinates on the reference axis with cylindrical variables \(r,\phi,z\), \(\xi=e^{i\phi}\). A coordinate translation contributes the same fixed unit phase to the original plane in both physical problems. Its horizontal component is nonzero, so
\[
 p=p_c\exp\{ik(r\mu(\xi)+d_z z)\},\qquad
 \mu(\xi)=c\xi+\bar c/\xi,\quad c\ne0,\quad |p_c|=1 .
\]
The rational map \(\mu:\mathbb C^*\to\mathbb C\) is proper of degree two, and \(|\xi|+|\xi|^{-1}\le C(1+|\mu|)\).

**The actual exterior germ at large radius.** Let \(m\in\mathbb Z\) denote azimuthal order. Projection commutes with the exterior Dirichlet problem for \(A\). On a fixed bounded neighborhood of its wall the \(m\)-th projected incident plane and any fixed finite number of its Cartesian derivatives are bounded by \(C D^{|m|}/|m|!\). Indeed the projection is proportional to \(e^{im\phi+ikd_z z}J_{|m|}(k|d_\perp|r)\). The leading azimuth monomial is a multiple of \((x_1\pm ix_2)^{|m|}/|m|!\), and the remaining Bessel series in \(r^2\) and its fixed derivatives are uniformly bounded after taking a fixed exponential slack. This includes the axis. The bounded fixed-geometry exterior Dirichlet solution map, with ordinary up-to-boundary regularity on the smooth wall, gives the same type of bound in \(L^1(\partial A)\) for each **projected actual conormal** \(q_m\), since its problem has precisely the projected incident field. All constants are independent of \(m\); one may use the solution map from a sufficiently high fixed Sobolev boundary norm to the conormal norm.

For \(|r|>r_*\) and \(z\) in any fixed bounded complex disk, first take real observation azimuth zero. The true layer representation of each scattered projection has physical root
\[
 \sqrt{(Z-y)^2}=r-y_1+O(1/r)
\]
on the entire complex infinity disk, by expanding the root of \(r^2-2r y_1+y_1^2+y_2^2+(z-y_3)^2\), uniformly on the real compact wall. Thus the radial coefficients of \(r e^{-ikr}s_A\) there are bounded by \(C D^{|m|}/|m|!\) and holomorphic even at \(1/r=0\). Normal summation against \(\xi^m\) gives a single-valued holomorphic outgoing amplitude bounded by \(C\exp\{C(1+|\mu|)\}\) for all \(\xi\in\mathbb C^*\), uniformly on this radial exterior and the specified height disk. In particular the total field there is entire as a function of the added complex rotation angle, also locally uniformly on complex neighborhoods of large-radius real points.

**Propagation of entire dependence on rotation through the true fluid of the competitor.** Denote its physical field by \(V=U_B\) and let \(X=-x_2\partial_{x_1}+x_1\partial_{x_2}\). For any \(x\in G_B\), the functions \(a_j(x)=X^jV(x)/j!\) are real analytic. On small complexified neighborhoods of any compact fluid path they are holomorphic and locally bounded by \(C^{j+1}\). Indeed the real analytic solution extends holomorphically to smaller complex balls and \(V(Q_s x)\) there is holomorphic for a fixed small complex angle \(s\), with Taylor coefficients \(a_j(x)\). By Rellich, on a far open region these are the coefficients of the actual reference field. On some open complex ball there the radial estimate above gives
\(\limsup_j\sup|a_j|^{1/j}=0\), by Cauchy's estimate on every fixed circle of the complex rotation angle.

This zero root bound propagates locally uniformly along any compact path in the connected own fluid \(G_B\). To see this take a finite chain of overlapping complex balls along the path, with a larger fixed ball of holomorphy at each step, and use the three-radius inequality for the supremum of a holomorphic function on concentric balls. It follows by applying the one-variable three-circle inequality on complex lines through the center. A root bound tending to zero on an inner ball and the fixed \(C^{j+1}\) bound on the outer ball give a root bound tending to zero on any fixed intermediate ball. The chain can be chosen by taking a uniform sufficiently small radius on each compact complex chart chain, stepping by less than a quarter of that radius, so the next inner ball lies in the previous intermediate one. Analytic extensions on overlaps used along the path agree with the actual fluid germ. Consequently
\[
                 T(s,x)=\sum_{j\ge0}s^j a_j(x)
\]
is entire in \(s\) and holomorphic on a **fixed local complex neighborhood of each fluid point for all \(s\)**, with normal convergence on every compact \(s\)-disk. The function is \(2\pi\)-periodic in \(s\), since this identity holds for the far reference germ and propagates in \(x\) by the identity theorem for each \(s\). For sufficiently small real \(\delta\) in a fluid chart, \(T(s,Q_\delta x)=T(s+\delta,x)\) follows first near small angles from the actual field and then for every complex \(s\) by its identity theorem. Equivalently, on any short real fluid orbit arc the angular continuation agrees with \(V\). These arguments only differentiate the physical solution in its own open fluid.

Suppose that at some \(x_0=(r_0,\phi_0,z_0)\in\partial B\), \(X\cdot\nu_B\ne0\). In particular \(r_0>0\). In a small real chart its smooth wall is the graph \(\phi=f(r,z)\); one side is its fluid. Choose a neighboring angular value \(\phi_*\) on the fluid side at the *same* \((r_0,z_0)\), still in the graph chart. The local angular continuation based at \(\phi_*\) is holomorphic across that graph for \((r,z)\) in a fixed complex bidisk and for all \(\xi\in\mathbb C^*\), by the preceding propagation and periodicity. For real \((r,z)\) near \((r_0,z_0)\) it has value zero at \(\xi=e^{if(r,z)}\), by continuation along the short true fluid arc and continuity at the real wall. This requires no analytic regularity of \(f\).

**A meridian path to the physical infinity germ.** Take a continuous piecewise smooth path in \(G_B\) from \((r_0,\phi_*,z_0)\) to a distant point and then on a radially outward horizontal ray at fixed height and azimuth. It may be chosen to miss the real axis: a curve in an open three-dimensional set can be perturbed off a line, or one can use a small polygonal perturbation of its compact portion. Its finite portion has positive clearance from the wall and the axis. Parametrize by \(0\le t<\infty\) so \(r_{\rm path}(t)=t+C_0\), \(z_{\rm path}(t)=z_\infty\) for all sufficiently large \(t\), and choose a continuous real lift \(\phi_{\rm path}(t)\). The two continuous functions \(r_{\rm path}(t)-t,z_{\rm path}(t)\) extend to continuous functions of \(u=1/(1+t)\) on \([0,1]\). Approximate them uniformly by real polynomials \(P(u),H(u)\), keeping their values at \(u=1\) exact by an arbitrarily small constant adjustment. Then
\[
                 r(t)=t+P((1+t)^{-1}),\qquad z(t)=H((1+t)^{-1})
\]
are rational functions real on the positive ray. With the approximation sufficiently close, the lift by the same \(\phi_{\rm path}(t)\) stays in the true fluid, has positive radius and starts at \((r_0,\phi_*,z_0)\). On the unbounded tail this follows also from boundedness of \(B\) and divergence of radius. At complex infinity \(r(t)=t+O(1)\) and \(z(t)=O(1)\).

For each finite path point choose a fixed nearby base azimuth \(\phi_b\) from its fluid chart. At \((r(t),\phi_b,z(t))\) apply \(T(s,x)\), with \(\phi_b+s=\phi\) and \(\xi=e^{i\phi}\); the choice of logarithm does not matter by periodicity. This gives holomorphy on a fixed small complex \(t\)-disk times the entire \(\mathbb C^*\). Consecutive such charts along the lifted path agree on overlaps: their nearby real base angles are joined in a common fluid chart, the short-angle shift identity gives equality for every \(\xi\) at nearby real \(t\), and holomorphic uniqueness gives the complex overlap. One may localize the \(t\)-disks in their natural order along the real interval. Repetitions in the spatial projection of the path correspond to different real parameter values and need no identification. The resulting branch therefore exists on a thin complex neighborhood of any fixed compact interval of the positive \(t\)-axis, times \(\mathbb C^*\). On the large positive tail it agrees with the reference germ. On a full complex infinity disk \(|t|>L_0\) that germ exists by the radial estimate, since \(r(t)=t+O(1),z(t)=O(1)\) there.

There is thus a conjugation-invariant compact \(K\subset\mathbb C_t\), with connected complement \(D\) containing \(0\) and \([0,\infty)\), on whose full product \(D\times\mathbb C^*\) this branch \(W(t,\xi)\) is single-valued and holomorphic. Explicitly take a large closed disk together with a narrow open notch removed along the nonnegative real radius, extending a little to the left of 0, and let \(K\) be the remainder. Cut the notch through the right edge of the disk. Take the disk radius well past \(L_0\) and the notch sufficiently narrow inside the path neighborhoods so that its overlap with the infinity germ is confined to the positive end where the two agree. Rounded ends or a finite thin rectangle suffice. The complement of the resulting compact set is connected. Its shape can depend on this individual path. In particular no statement about global continuation through a prescribed flat cut or through the interior of a competing body has been used.

On \(|t|\) large the two physical phases have the form
\[
 W=p_c\exp\{ik(r(t)\mu+d_z z(t))\}+t^{-1}e^{ikt}A_+(t,\xi)
\]
and \(W^\sharp(t,\xi)=\overline{W(\bar t,1/\bar\xi)}\) has the conjugate plane phase and \(t^{-1}e^{-ikt}A_-(t,\xi)\). Both amplitudes are bounded by \(C e^{C(1+|\mu|)}\). The factor \(t/r(t)\) and \(e^{\pm ik(r(t)-t)}\) are bounded at infinity. Removing \(r(t)-t\) and \(d_z z(t)\) from the plane phases costs at most \(C e^{C(1+|\mu|)}\) in either sense.

**Compact-cut argument.** On the common zeros of \(W,W^\sharp\) at large radius the product of their two phase equations gives \(|t|^2=|A_+A_-|\), and their separate absolute values give \(|\operatorname{Im}(k(\mu-1)t)|\le C(1+|\mu|)\). The latter bound extends trivially to bounded \(|t|\). The common zero set is proper, since for large positive real \(t\) and real azimuth the plane has unit modulus while the scattered field decays. On each irreducible one-dimensional analytic component, \(|t|\) is bounded over bounded \(\mu\)-disks by the product bound. The following compact-cut conclusion forces \(t\) constant there.

For completeness, the closure of the part above \(|\mu-1|\le n\) is compact in \(\mathbb C^*\times\mathbb C\) by properness of \(\mu\); added ends are in \(t\in K\). The holomorphic maximum comparison uses the base circle and all cut ends. An excess interior maximum on a local parametrized analytic branch is excluded by adding a small positive multiple of \(|\xi|^2+|t|^2\) to the logarithm of the modulus and applying the subharmonic maximum principle. Weierstrass preparation and local curve parametrization supply the finitely many branches and include ramification and vertical branches. Put \(L_n=L(n+2)\) with \(L\) larger than the phase constant and \(4k(1+\sup_K|t|)\). On the base circle and ends the holomorphic function
\[
 \frac{\tanh\big(\pi k(\mu-1)t/(8L_n)\big)}{\mu-1}
\]
with its removable value at \(\mu=1\), has modulus at most \(1/n\). On the curve the argument has imaginary part of modulus \(\le\pi/8\), so \(|\tanh|\le1\); at cut ends the argument has modulus \(<1/2\) and \(|\tanh w|\le2|w|\). Compact comparison and \(n\to\infty\) give \(|t|\le8L/(\pi k)\) throughout the curve.

For any point there at \(t_1\notin K\), polynomial separation in one complex variable gives a polynomial \(P_1\) with \(\sup_K |P_1|=1<|P_1(t_1)|\). This follows by Runge approximation on \(K\cup\{t_1\}\), whose complement is connected. The logarithm of the supremum of \(\max(1,|P_1(t)|)\) over each \(\mu\)-fiber of the curve, with floor one also at an empty fiber before taking the logarithm, is bounded above, upper semicontinuous, and subharmonic on \(\mathbb C\). Upper semicontinuity follows by the compactness and cut-end floor. For harmonic comparison on a disk with nonnegative harmonic majorant \(h\) at its boundary, take a holomorphic \(H_1\) with real part \(h\) and compare \(P_1(t)e^{-H_1(\mu)}\) on the curve over the disk. The floor ensures the bound also at cut ends. Continuous harmonic boundary data may first be approximated by harmonic polynomials on the closed disk. The subharmonic function is constant by Liouville's theorem, with positive value by the selected fiber. Its maximum is therefore attained at an actual curve point. The maximum principle on the complex curve makes \(P_1(t)\) constant on its irreducible component, hence \(t\) constant. This proves the asserted conclusion, including for cuts not lying on the real line.

At the initial wall chart, for every real \(t\) sufficiently close to zero on the positive side,
\((t,e^{if(r(t),z(t))})\) is a common zero by the physical trace and conjugation. Near its initial point a proper analytic set in the complex surface has finitely many curve branches and isolated points. Each of those branches belongs to a closed irreducible analytic curve component of the one-dimensional part in the product and hence has constant \(t\). This cannot contain the displayed arc with its interval of different \(t\). The contradiction rules out every transverse angular wall point of \(B\).

**Returning to the original pair.** The vector field \(X\) is thus tangent to the full smooth compact wall of \(B\), including the axis where \(X=0\). Its rotation flow preserves the wall and its bounded material side. Both obstacles now possess the same rotation symmetry. Rotating the one measured equality gives equality of the two *actual* columns for every incident direction \(Qd\) in the nontrivial circular orbit, with the common unit phase from any affine origin correctly canceling. If \(A,B\) were distinct, regular openness gives for one \(j\) a nonempty bounded open \(W_j=G_j\setminus\bar E\), where \(E\) is the unbounded common exterior: take an interior point of the other material outside the first closure. For each such direction the true \(U_j\) vanishes continuously on the boundary of \(W_j\), coming from its own smooth wall or from the exposed boundary of \(E\) by equality there. The restriction belongs to \(H^1_0(W_j)\), by truncating each continuous real and imaginary part away from its zero level then smoothing in the interior; bounded gradients up to the true wall on the bounded region and vanishing of the gradient almost everywhere on the zero set give convergence in \(H^1\). These are Dirichlet eigenfunctions at \(k^2\). Any finite number associated to distinct directions are linearly independent: a dependence continues throughout connected \(G_j\), while at infinity a sum of distinct plane waves cannot decay unless all coefficients vanish, as its growing-ball mean squared modulus tends to their squared-coefficient sum. There are infinitely many distinct \(Qd\). Bounded open sets have finite-dimensional Dirichlet eigenspaces by the compact embedding of zero-extended \(H^1_0\). This contradiction proves \(A=B\).

The two-phase compact-cut continuation uses the historical C140/C142 curve method. The transport of entire angular dependence through the unrestricted competitor's **own** fluid and the rational meridian through a transverse wall chart are what allow the compact exceptional parameter set to be chosen afresh for every path.


### Complete component submitted in 20261129T114259Z_ddc4eae9afef

# Identification of horizontally elliptic solid ring tori at one prescribed plane, including axial incidence

## Statement

A material in the following family is the solid swept out by revolving
\[
       \frac{(\rho-R)^2}{a^2}+\frac{(z-z_c)^2}{b^2}<1,\qquad
                    R>a\ge b>0
\]
about the \(\rho=0\) line, in some rigid cylindrical coordinate system. The horizontal meridian semiaxis is at least the axial semiaxis; the circles \(a=b\) are included. The line, position, \(R,a,b\), and incidence relative to the line are unknown. All are original smooth three-dimensional CB sound-soft materials, with connected material, entire compact smooth embedded one-sided boundary and connected own fluid.

For every preassigned \(k>0\) and every single preassigned coefficient-one incident plane \(e^{ikd\cdot x}\), its complete complex FF4 uniquely identifies a member **among this whole family**. The two compared ellipses may have different focal lengths, shape ratios, centers and scales. At a nonaxial incidence the previously established conclusion is stronger and permits every smooth CB competitor. The new assertion concerns the axial comparison, including a circular versus a strictly elliptic section. It does not assert general axial or unrestricted CB uniqueness.

## Proof

If either material is illuminated nonaxially, apply the whole smooth-competitor theorem nonaxial-body-of-revolution-singleton.md, native 20261129T093242Z_511638d98218. It suffices to handle axial incidence. Put \(d=e_z\). The reference datum is invariant under rotations about its actual axis after centering the observed far-field phase there. On the competitor's connected fluid the corresponding angular Killing derivative of its total vanishes: it is zero in the common far region by Rellich, commutes with Helmholtz, and hence is zero everywhere in that fluid. Its wall trace is \((X\cdot\nu)\partial_\nu U=0\); the conormal is nonzero on a dense set by Cauchy uniqueness on open patches. The Killing flow preserves the whole compact smooth wall and its bounded material. The axes of the two axially illuminated rings are parallel to \(d\); if two different parallel lines preserved the same compact body, their two half turns would supply a nonzero translation symmetry. Thus the axes coincide. Both physical fields are azimuth independent.

Write \(c=\sqrt{a^2-b^2}\) for a strictly elliptic section and \(p_0>0\) for the unique number satisfying \(a=c\cosh p_0,\ b=c\sinh p_0\). Set \(f=R+c\), its right focus radius. For a circle set \(c=0,f=R\). We first recover the common right focus circle including its height. We then compare the two full complexified zero boundaries on a common set of real characteristic coordinates. The branch at the focus will matter in this comparison.

**Continuation of one elliptic ring.** Work for now with \(c>0\), \(z_c=0\), restoring the height by translation and its constant plane phase. With \(\alpha=\rho+iz,\ \beta=\rho-iz\), the weighted total \(\psi=\sqrt{\rho}\,U\) obeys
\[
 \psi_{\alpha\beta}=-\tfrac14\{k^2+(\alpha+\beta)^{-2}\}\psi .
\]
Take the signed characteristic coordinates
\[
           \alpha=R+c\cosh s,\qquad \beta=R+c\cosh t.                 \tag{2}
\]
Their pullback \(B\) has mixed derivative \(B_{st}=W(s,t)B\), where
\[
 W=-\tfrac14 c^2\sinh s\sinh t\{k^2+
                   (2R+c\cosh s+c\cosh t)^{-2}\}.                    \tag{3}
\]
There is one real-analytic field \(B(s,t)\) on the **entire real \((s,t)\) plane** reached from the physical branch \(s,t>p_0\). It vanishes on \(s+t=2p_0\). Negative values of a coordinate specify analytic continuations across its fold; their two signs must not be identified as field branches.

Here are the continuation details. Analytic Dirichlet regularity at the real analytic wall and the analytic Cauchy problem give a uniform real interior collar. Use both actual Cauchy data of the continued scattered field on the smaller confocal ellipse \(p_0-\delta>0\), rotated around the same axis, in its outgoing Green representation. Fix a real angle \(\vartheta\) with \(\cos\vartheta>0\), including zero. Initially use \(s=p_0+i\vartheta+x,\ t=p_0-i\vartheta+y\), near the real \(x,y\) axes with \(\Re x,\Re y>-\delta\) (shrinking \(\delta\) slightly if needed). On any compact interval of these real offsets we can take narrow complex rectangles so that \(\Re\alpha,\Re\beta>0\). Neither independent coordinate meets the positive signed smaller source ellipse: its exterior is parametrized by \(R+c\cosh(\sigma+i\theta)\), \(\sigma>p_0-\delta\), with the usual unique positive elliptic radius off its focal segment. Nor does either coordinate meet any negative-radius mirror of the smaller source ellipse, since all its radii are positive. The axisymmetric angular source integral therefore continues holomorphically on these simply connected initial rectangles. Explicitly at source meridian \((r',z')\) its angular-distance polynomial is
\[
   \rho^2+r'^2+(z-z')^2-\rho r'(\eta+\eta^{-1}).
\]
Its two roots on \(\mathbb C^*\) collide only when \(\alpha=\pm r'+iz'\) or \(\beta=\pm r'-iz'\), and \(0,\infty\) stay distinct from them for \(\rho r'\ne0\). Along a compact parameter path transport the original angular contour and its square root by local isotopies of the two separated roots fixing \(0,\infty\). The contours may be chosen uniformly on small patches of the real source meridian by compactness and a partition of unity. At an endpoint they can be held fixed for nearby target values. The resulting integrals, including the source-normal derivative, are holomorphic. Homotopy continuation on the initial rectangles gives their physical branch. This is the period argument also used in round-torus-axial-rigidity.md; it does not treat a mere contour crossing as a singularity.

On \(y=-x\) the true physical wall for small purely imaginary \(x\) gives \(B=0\); the one-complex-variable identity theorem gives the full local identity. The coefficient (3) on the rectangles can be continued as far as desired in both real offsets since \(R+c\cosh(\Re s)\cos\vartheta>0\), and likewise for \(t\), with sufficiently narrow widths for each finite range. To continue the solution inward, write \(\Psi(x,y)=B(s,t)\), \(F(x)=\Psi(x,0)\), \(G(y)=\Psi(0,y)\), using the corresponding translated coefficient \(W_0\). For positive real \(u\), solve on \(0\le r,l\le1\)
\[
 T_u(r,l)=F(ru)-F(lu)+
           \int_l^r\!\int_0^l(-u^2)W_0(vu,-hu)T_u(v,h)\,dh\,dv.
\]
Near zero this is exactly the integrated equation for \(\Psi(ru,-lu)\) from its zero wall. The \(n\)-fold iterates on compact \(u\)-sets have norm at most \(M^n/n!\) because the inner variables are ordered and all signed outer intervals have length at most one. Hence \(G(-u)=T_u(0,1)\) continues holomorphically along all such real \(u\). Interchanging \(x,y\) gives \(F(-u)\). The ordinary rectangle Volterra equation with these two characteristic data, whose iterates are bounded by \((M|xy|)^n/(n!)^2\), now gives the continuation on any prescribed finite pair of offset intervals. The continuations on overlapping rectangles agree from the original germ. At \(\vartheta=0\) this gives (2)–(3) on all real \(s,t\) with the claimed full zero line.

At general \(\cos\vartheta>0\) the same construction at real equal offsets gives the physical continuation to the interior point
\[
      \rho+iz=R+c\cosh(\tau+i\vartheta),\qquad \tau>0,\quad \rho>R .
\]
The point is off the real focal segment; these positive elliptic coordinates are unique modulo the ordinary angular period. Neighboring angular charts agree by continuing along their real elliptic radial paths from the common exterior collar: equivalently take overlapping narrow complex rectangles along a compact radial interval and match their germs successively from the exterior. This gives a single-valued real analytic field wherever \(\rho>R\) off the focal segment, coinciding with the true exterior there, as the path outwards in \(\tau\) remains on that side. Together with the true fluid it therefore continues outside the compact set
\[
 K=\bigl(\bar A\cap\{\rho\le R\}\bigr)\ \cup\
              \{z=0,\ R\le\rho\le f\}.
\]
Here all sets are rotated in three-space. Cutting the continued scattered field off to zero near \(K\), keeping it at all points outside any prescribed neighborhood of \(K\), produces a compact smooth equivalent source within that neighborhood. The maximum of any horizontal linear coordinate, say \(x_1\), on \(K\) is \(f\), attained only at the corresponding point \((f,0,0)\). For a circular section the already proved flat-annulus support theorem round-torus-planar-annulus-and-support-nonattainment.md supplies an analogous compact set with maximum \(f=R\), attained only at the same height.

**Recovering the common right focus and height.** Consider the actual strictly elliptic wall arc
\[
 Z(q)=(R+a\cosh q,0,z_c-i b\sinh q),\qquad q\ge0 .
\]
Near zero, continuation of the real wall identity from purely imaginary \(q\) makes the total field zero along this path whenever there is an equivalent source avoided by the path's real characteristic circles and the start is reached from the common far germ. The circles are horizontal at \(z=z_c\), with minimum \(x_1\) equal to \(R+a\cosh q-b\sinh q\ge f\). This minimum equals \(f\) at just \(q=\operatorname{arctanh}(b/a)\), at the point \((f,0,z_c)\); it tends to infinity at large \(q\). A compact set whose \(x_1\)-maximum is \(<f\), or is \(f\) only at a point of another height, thus has a fixed small neighborhood avoiding all the circles. At \(q=0\) the starting wall cap is reached from the exterior in \(x_1>f\), away from such a sufficiently small source neighborhood. The physical kernel's roots continue there and down the whole path. At large \(q\), uniformly on any fixed compact source neighborhood, the squared distance has real part \(c^2 e^{2q}/4+O(e^q)\) and imaginary part \(O(e^q)\). Either continued square root has bounded imaginary part there, and finitely many source derivatives of the kernel have at most polynomial growth in \(e^q\). They cannot cancel the incident plane of modulus \(\exp(kb\sinh q)\). This excludes such an equivalent source. In particular comparison with the upper sets of the two rings first forces \(f_1=f_2\), using the elliptic arc for a larger elliptic focus; for a larger circular focus use its established convex-support disk of radius \(R\). If the heights differ and at least one section is strictly elliptic, apply its arc and the other's upper set with this now common maximum. Hence the heights also coincide. The two-circle case is already covered by the complete round torus theorem. For the rest take the common height as zero.

**A circular section cannot substitute for an elliptic one.** Use the elliptic ring's real signed chart (2), writing \(X=c\cosh s\). Fix \(t_0>p_0\). Along \(s\to+\infty,\ t=t_0\), the original scattered field on this chart, weighted by \(\sqrt\rho\), is \(O(e^{C\sqrt X})\). Indeed \(\beta=R+c\cosh t_0>R+a\); the true wall is in \(x_1\le R+a\), the real part of squared distance is at least \(c_1 X\) and its modulus is \(O(X)\) there. This branch is physical: start on the diagonal \(s=t_0\) in the exterior and vary \(s\ge t_0\); the physical roots stay separated there since the real characteristic circles have minimum \(x_1=\beta\). The same argument works with any fixed \(t_0>p_0\). In the strip \(0\le t\le t_0\) that same subexponential bound holds uniformly for the weighted **scattered** field. Subtract from \(B\) the explicit weighted plane; each solves (3). Its characteristic data on \(s=S_0\) are bounded for all \(t\) in the compact interval, and on \(t=t_0\) the bound has just been proved. The rectangle Volterra formula from these two sides has absolute iterates bounded by
\[
 \frac{\{C(\int_{S_0}^s c|\sinh u|\,du)(\int_0^{t_0}c|\sinh v|\,dv)\}^n}
      {(n!)^2}.
\]
Taking the supremum of the data up to \(s\) gives \(O(e^{C'\sqrt X})\).

A circular meridian with the same focus \(f\), height and radius \(a'>0\) would give the zero trace on \((\alpha-f)(\beta-f)=a'^2\) in the chart \(s,t>0\). To see the physical starting identity, continue the common diagonal exterior germ down to its rightmost point \(\alpha=\beta=f+a'\); the ellipse chart exists all the way there, and the circle has an actual analytic collar. Continue the zero trace on the connected positive real graph by the identity theorem. As \(s\to\infty\), this graph has \(\beta\downarrow f\), hence \(t\downarrow0\). The weighted plane there has modulus \(\sqrt{\rho}\exp(k(\alpha-\beta)/2)\), which exceeds \(e^{C'\sqrt X}\). This contradiction handles the mixed case.

**Two noncircular ellipses.** Choose the first ellipse's \(c,R,p_0\) as coordinates. For the other ellipse, write \(c_i>0,p_i>0\). Because its right focus is the same \(f\), its signed parameter for \(\alpha\) is
\[
 s_i=g_i(s)=2\,\operatorname{arsinh}\!\big(\sqrt{c/c_i}\sinh(s/2)\big),
\]
and likewise \(t_i=g_i(t)\). This is a real-analytic increasing odd diffeomorphism of the whole line. It matches both physical positive branches; the two continued weighted fields therefore coincide on the entire connected real \((s,t)\) plane by real analytic identity. In \(P=(s+t)/2,\ Q=(s-t)/2\) the common \(B\) solves
\[
 B_{PP}-B_{QQ}+V B=0,\quad
 V=c^2(\sinh^2P-\sinh^2Q)
       \bigl\{k^2+(2R+2c\cosh P\cosh Q)^{-2}\bigr\}.               \tag{4}
\]
One zero line is \(P=p_0\). The other is \(P=l(Q)\), the unique root of
\[
       g_i(l+Q)+g_i(l-Q)=2p_i.
\]
It is even and real analytic. Its slope has magnitude bounded strictly below one, by differentiating and using upper and positive lower bounds for \(g_i'\). At positive infinity \(l(Q)\to p_i\) and it is real analytic in \(\tau=e^{-Q}\) near \(\tau=0\): for positive large \(s\), \(g_i(s)=s+\log(c/c_i)+H(e^{-s})\) with \(H\) analytic near zero and \(H(0)=0\), by the displayed square root and logarithm formula for \(\operatorname{arsinh}\). Oddness cancels the constants in the two terms of the equation, whose derivative in \(l\) at \(\tau=0\) is 2. If \(l\) is identically \(p_0\), the two real physical meridian ellipses share an arc: complexify the local identical curves at their diagonal rightmost point and take \(s=\bar t\) there. The discrete parameters describe the same real ellipse, hence the same torus. Assume otherwise. For sufficiently large \(Q\) the signed difference \(w(Q)=l(Q)-p_0\) is nonzero and has a convergent expansion with some nonzero leading term \(c_0 e^{-mQ}\), integer \(m\ge0\). Thus \(w,w'\) are bounded and \(a_0=w'/w,\ a_0'\) are bounded even when the strip narrows exponentially.

**The normal data on the fixed line grow at most exponentially in integral mean.** On the strip between the lines set \(P=p_0+w(Q)y\), \(0\le y\le1\), and call the pulled-back field \(b(Q,y)\). In these variables (4) in its \(Q\)-time direction is
\[
 b_{QQ}-2a_0y\, b_{Qy}-D b_{yy}+(a_0^2-a_0')y b_y+M b=0,\quad
 D=w^{-2}-a_0^2 y^2,\qquad M=-V(p_0+w y,Q).
\]
Both fixed endpoints have \(b=b_Q=0\). For all large \(Q\), \(D\) is bounded below by a positive constant, \(D\asymp w^{-2}\), \(|D_Q|\le C D,\ |D_y|\le C\), and \(M\asymp e^{2Q}\) is real positive with \(|M_Q|+|M_y|\le C M\). These follow from (4), bounded \(P,w'\) and \(|w'|<1\) uniformly. Multiplication by \(\bar b_Q\) and integration in \(y\) bound the derivative of
\[
 \mathcal E(Q)=\tfrac12\int_0^1(|b_Q|^2+D|b_y|^2+M|b|^2)\,dy
\]
above by \(C\mathcal E\). In particular the mixed real part \(2a_0y\Re(b_{Qy}\bar b_Q)\) is integrated in \(y\) and has zero endpoint contribution. All other spatial endpoint fluxes vanish as well. Gronwall gives \(\mathcal E\le Ce^{CQ}\).

To bound the fixed-line normal data use a smooth multiplier \(m_0(y)\bar b_y\), \(m_0(0)=1,m_0(1)=0\), and integrate its real part in \(y,Q\) with a smooth nonnegative time cutoff equal to one on \([L,L+1]\), supported in \([L-1,L+2]\), with uniformly bounded derivative. The term \(-D b_{yy}\) yields \(D(Q,0)|b_y(Q,0)|^2/2\) at the boundary. Integrate \(b_{QQ}\) once in \(Q\) then its \(\Re(b_Q\bar b_{Qy})\) in \(y\); \(b_Q=0\) on the endpoints. The mixed term is a bounded multiple of \(\partial_Q |b_y|^2\), so integrate it in \(Q\). The potential term is integrated in \(y\), using \(b=0\) at both ends and \(|M_y|\le C M\). All volume and cutoff terms are bounded by a constant times the time integral of \(\mathcal E\). As \(D(Q,0)|b_y(Q,0)|^2=|B_P(p_0,Q)|^2\), we obtain
\[
          \int_L^{L+1}|B_P(p_0,Q)|^2\,dQ\le C e^{C L}\quad(L\gg1). \tag{5}
\]
On bounded intervals the trace is analytic. Only the positive end of (5) is needed. The proof did not assume a noncollapsing strip.

**Propagation to the actual axial plane.** Fix \(p_0<t_0<2p_0\) and let \(s\to+\infty,\ t=t_0\). Treat \(P\) as the time in (4). The zero value on \(P=p_0\) and the velocity \(g(Q)=B_P(p_0,Q)\) give
\[
 B(s,t_0)=\tfrac12\int_{2p_0-t_0}^{s}g(\sigma-p_0)\,
       {\cal R}(s,t_0;\sigma,2p_0-\sigma)\,d\sigma .                \tag{6}
\]
Here \({\cal R}\) is the solution of the characteristic rectangle equation with mixed derivative (3) and data 1 on its bottom and left sides from the indicated vertex. To derive (6), start with the one-dimensional d'Alembert formula with zero displacement and add the cone integral for \(4W B\); in \(s,t\) variables its coefficient is \(W\). Iterating and interchanging the finite integrals groups the rectangles above each emitting vertex into the ordinary Volterra series for \(\mathcal R\). Compact-cone absolute convergence follows from bounded coefficients on each finite cone. Thus no stability assertion about a sideways elliptic problem is being used.

Set \(X=c\cosh s,\ X'=c\cosh\sigma\). The lower endpoint in (6) is positive. On a rectangle emitted at \(\sigma\), if \(K_\sigma\) bounds the square root of the brace in (3), its absolutely summed Volterra series gives
\[
 |{\cal R}|\le\exp\!\left(K_\sigma
        \sqrt{(X-X')\int_{2p_0-\sigma}^{t_0} c|\sinh t|\,dt}\right).
\]
Indeed each \(n\)-term is bounded by \((K_\sigma^2\,A B'/4)^n/(n!)^2\), where \(A,B'\) are the displayed two nonnegative coordinate variations. For \(\sigma\) on a fixed compact interval the bound is \(e^{C\sqrt X}\). For all larger \(\sigma\), the second variation is at most \(e^{-2p_0}X'+C\). This follows by integrating across \(t=0\) and using \(c\cosh(\sigma-2p_0)=e^{-2p_0}c\cosh\sigma+O(e^{-\sigma})\). The maximum over \(X'\) of \((X-X')X'\) is \(X^2/4\). Also \(K_\sigma\to k\) as \(\sigma\to+\infty\), uniformly on each whole emitted rectangle: \(2R+c\cosh u+c\cosh v\ge 2R+c\cosh\sigma\) there. Choose a fixed splitting threshold sufficiently large that some \(K_*>k\) bounds every remaining \(K_\sigma\) and satisfies \(K_*e^{-p_0}<k\). The exponential for those rectangles is bounded by
\[
           \exp\{K_* e^{-p_0}X/2+O(1)\}.
\]
The uniform additive constant follows by taking the square root of \(e^{-2p_0}X^2/4+CX\). By (5) and Cauchy–Schwarz on unit intervals the integral of \(|g(\sigma-p_0)|\) in (6) is at most \(Ce^{Cs}\), a polynomial bound in \(1+X\). Equations (5)–(6) therefore bound the growth on this line strictly below \(\exp(kX/2)\) in exponential rate.

But \(t_0>p_0\) is precisely a physical exterior branch as proved above. There \(\beta=R+c\cosh t_0\) is fixed, \(\alpha=R+X\), and the weighted true scattered field is \(O(e^{C\sqrt X})\). The weighted unit incident plane has modulus \(\sqrt{\rho}\exp\{k(\alpha-\beta)/2\}\). It has exponential rate \(k/2\) in \(X\), a contradiction. The second zero line must have coincided with the first, completing the axial comparison and the stated family identification.

### Complete component submitted in 20261202T063211Z_97f81352ace4

# Recovering both vertical focal circles of an axially illuminated elliptic ring torus

## Statement

Fix \(k>0,d\in S^2\) and the coefficient-one incident plane \(p=e^{ikd\cdot x}\). In cylindrical coordinates about an axis parallel to \(d\), let \(D\) be the solid obtained by revolving
\[
             (\rho-R)^2/a^2+(z-z_c)^2/b^2<1,\qquad R>a>0,\quad b>0 .
\]
Use the original complete sound-soft wall, connected material and connected own exterior, with the full complex FF4. Orient the \(z\) axis along \(d\). The top and bottom heights of the convex scattering support in ordinary \(z\) coordinates are
\[
                 z_c\pm\sqrt{\max(b^2-a^2,0)}.                        \tag{1}
\]
They are determined by this one column through the evanescent indicator or the halfspace continuation threshold.

If \(b>a\), write \(c=\sqrt{b^2-a^2}\). At the top critical plane \(z=z_c+c\), the points where the upper halfspace Helmholtz germ fails to extend through the plane are exactly the circle \(\rho=R\). The lower plane has the same conclusion from below. Thus the data determine the axial center height, the center circle radius and the vertical focal length. Two vertically elliptic axial rings giving the same data must be confocal, and cannot give the data of a circular or horizontally elliptic axial ring. The horizontal zero vertical thickness in (1) holds for all ratios \(R>a>b\).

## Proof

Set \(z_c=0\) by translation, retaining the incident phase. Let \(K_F\) be the nonempty compact convex scattering support of the nonzero physical column. Its height \(h=h_{K_F}(e_z)\) is the least upper continuation height. The outgoing field extends throughout \(z>h\) and has equivalent smooth compact sources in \(z<h+\epsilon\) for every \(\epsilon>0\). The sources follow by gluing to the complement of a ball and applying a smooth cutoff. The exact evanescent support formula is verified in run 20261130T092658Z_83008831b0ca; see also Potthast–Sylvester–Kusiak, Lemmas 3.1–3.3, https://sites.math.washington.edu/~sylvest/papers/rangetest.pdf. One point of \(z=h\) must lack an upper-side local continuation. Otherwise cover the bounded part of the plane by finitely many smaller balls carrying continuations, glue the larger balls centered on the plane by agreement on their upper sides, and use the far exterior for the remainder, giving a strictly lower continuation height. The analytic physical wall gives \(h<b\) by the same argument at the top of the torus. Smooth volume sources can be averaged about the axis without changing the datum or the halfspace.

Write \(\alpha=\rho+iz,\ \beta=\rho-iz\). Away from \(\rho=0\) the weighted axisymmetric total \(\psi=\sqrt{\rho}\,U\) satisfies \(\psi_{\alpha\beta}=-\{k^2+(\alpha+\beta)^{-2}\}\psi/4\). For \(b>a\) write \(a=c\sinh p_0,\ b=c\cosh p_0\), and set
\[
   A(s)=R+ic\cosh s,\quad B(t)=R-ic\cosh t,\quad \alpha=A(s),\quad\beta=B(t).
\]
The real meridian has \(s=\tau+i\theta,\ t=\tau-i\theta\), \(\rho=R-c\sinh\tau\sin\theta,\ z=c\cosh\tau\cos\theta\), and wall \(\tau=p_0\). Off the focal segment the real positive coordinate \(\tau\) and the angular coordinate modulo \(2\pi\) are unique. For \(a>b\) put \(c=\sqrt{a^2-b^2},\ a=c\cosh p_0,\ b=c\sinh p_0\), and take \(A(s)=R+c\cosh s,\ B(t)=R+c\cosh t\). Then \(\rho=R+c\cosh\tau\cos\theta,\ z=c\sinh\tau\sin\theta\). In either set of variables the composed field satisfies \(\psi_{st}=W\psi\) with \(W=-A'(s)B'(t)\{k^2+(A+B)^{-2}\}/4\).

Consider a height \(H=h>0\) at or above the upper focus in the vertical case, or above zero in the horizontal case. A material interior point on that plane off the focal segment has \(0<\tau<p_0\). The height increases strictly as the elliptic radius increases along its fixed angle: \(\cos\theta>0\) in the vertical case, \(\sin\theta>0\) in the horizontal case. Its outward wall point therefore has height \(H_0>H\). Use a smooth compact equivalent source below \(H+\epsilon<H_0\). The characteristic data with either variable fixed at its wall value and the other's real part increased above \(p_0\) continue along every needed finite interval. Indeed \(\Im A(s)\) and \(-\Im B(t)\) are at least \(H_0\) on these two rays, above both signed source meridians.

For detail, the squared complex distance around a source azimuth at real \((r',z')\) is
\[
    \rho^2+r'^2+(z-z')^2-\rho r'(\eta+\eta^{-1}).
\]
Its two nonzero roots in \(\eta\) collide only when \(\alpha=\pm r'+iz'\) or \(\beta=\pm r'-iz'\). Avoiding these and \(\rho=0\), transport the initial angular contour and its square-root sheet by local isotopies of the separated roots fixing 0 and infinity. The resulting integrals give holomorphic germs; on a fixed compact target path take finitely many local choices for the compact real source region and integrate a partition of unity. At source radius zero the polynomial is independent of angle and nonzero all along the path. For all sufficiently small source radii there is then no zero on the original unit contour, uniformly along that compact path. The same undisplaced contour works there. Also \(A+B\) cannot vanish on either data ray: its imaginary part does not vanish at unequal positive real offsets in the stated angular sectors, and at the initial point the radius is positive. All starting values come from the true upper physical branch. This uses the angular period continuation proved for horizontal rings in native run 20261129T114259Z_ddc4eae9afef.

Center offsets \(x,y\) at the two wall values \(p_0+i\theta,p_0-i\theta\), write \(\Psi\) for the composed field and \(W_0\) for the translated coefficient. The wall identity is \(\Psi(x,-x)=0\) locally by continuation from purely imaginary \(x\). To obtain the second negative axis from the positive first one, put \(F_1(x)=\Psi(x,0)\). For \(0\le u\le p_0-\tau\) solve on \(0\le r,l\le1\)
\[
 T_u(r,l)=F_1(ru)-F_1(lu)
           -u^2\int_l^r\!\int_0^l W_0(vu,-hu)T_u(v,h)\,dh\,dv.
\]
Near zero this is the integrated equation for \(\Psi(ru,-lu)\) with its diagonal wall value. Iteration converges uniformly on compact complex parameter neighborhoods because the successive inner variables are ordered and all signed outer intervals have length at most one, giving a factorial denominator. Thus \(T_u(0,1)\) continues \(\Psi(0,-u)\). Interchange the axes to obtain \(\Psi(-u,0)\). Throughout these mixed rectangles one real part is at least \(p_0\), the other is between \(\tau\) and \(p_0\); at unequal real parts the imaginary part of \(A+B\) does not vanish, and their equality there is the wall vertex. In the remaining two-negative square equality gives the real meridian radius \(\rho\ge R-a>0\). Ordinary characteristic rectangle integration of the PDE with the two axis data, with iterates bounded by \((C|xy|)^j/(j!)^2\), now continues the solution down to the real target \(x=y=\tau-p_0\). Each compact construction persists on complex parameter neighborhoods. It gives a local holomorphic function of the two independent characteristic variables, since \(A',B'\) are nonzero there. Real axial rotation gives the local spatial Helmholtz germ as \(\rho>0\). The real elliptic radial path until its endpoint is in \(z>H\), so these germs agree with the upper branch along that path by uniqueness.

At exterior points on the same height plane the true fluid germs agree with the upper branch: from a positive-height exterior point one can go vertically upward to infinity since the ring's radial solid intervals shrink with height. At physical wall contacts its analytic collar gives the extension as well. The axis stays in the fluid. Thus \(h>c\) for a vertical section and \(h>0\) for a horizontal section would each give continuation at every point of the critical plane, a contradiction. Reflection of the coordinate argument to the lower side works with either sign of axial incidence. Therefore \(K_F\) lies in \([-c,c]\) vertically in the first case and in \(\{z=0\}\) in the second. In the horizontal case nonemptiness gives both heights exactly zero. For circular sections use the verified planar-annulus carrier for the axially illuminated round torus in round-torus-planar-annulus-and-support-nonattainment.md.

For the remaining vertical lower bound follow the complexified zero wall from its top along
\[
                       Z(q)=(R+i a\sinh q,0,b\cosh q),\qquad q\ge0 .
\]
Its real characteristic circle lies in \(x_1=R\) with lowest height \(b\cosh q-a\sinh q\ge c\). If \(h<c\), choose a compact smooth equivalent source below \(c\). Its fundamental kernels continue for all real source points with no collision along this path, starting on the analytic wall accessible from the upper far germ. The zero wall identity from purely imaginary \(q\) holds all along the path. But the squared complex distances have real part \(c^2e^{2q}/4+O(e^q)\) and imaginary part \(O(e^q)\), uniformly on the compact source. Every continued square root has modulus comparable to \(e^q\) and bounded imaginary part. The compact smooth volume source therefore contributes \(O(e^{-q})\), whereas the axial plane has modulus one. This precludes \(h<c\). The bottom ray proves the other height.

At \(h=c\) the same local construction at every interior point on this plane off the focal endpoint \((R,c)\) works, since each has \(\tau>0\) and the strict margin \(H_0>c\). Exterior and wall points were already treated. Thus obstruction can occur only on the focal circle. It must occur somewhere, and the upper germ is rotation invariant, so every point of that circle obstructs continuation. Likewise on the bottom plane. For comparing two axial rings their axes agree: the rotation Killing derivative of the second total for the first axis vanishes near infinity, hence throughout its fluid, and on its wall gives \((X\cdot N)\partial_NU=0\). The physical conormal cannot vanish on any open patch by Cauchy uniqueness, so the rotation flow preserves that body. Two parallel distinct axes would give a nonzero translation preserving a nonempty compact object by composing their half turns. This completes the proof.



### Complete component submitted in 20261202T063211Z_d0d3b7e7e8da

# Two different vertically confocal elliptic ring tori cannot match one original axial plane

## Statement

Fix the actual coefficient-one plane \(e^{ikz}\), \(k>0\), and the full complex outgoing FF4 with Dirichlet data on each complete physical wall. Fix a common axis, meridian center \((R,0)\), and vertical focal length \(c>0\). Consider the genuine three-dimensional solid ring tori with meridian
\[
   \frac{(\rho-R)^2}{c^2\sinh^2 p}+\frac{z^2}{c^2\cosh^2 p}<1,
               \qquad p>0,\qquad R>c\sinh p .
\]
Their complete physical data at this one plane distinguish *every* two different \(p\), without a size, aspect ratio or frequency restriction. The same holds after axial translation with its known incident phase. Together with recovery of the two vertical focal circles, the previously verified all horizontal/circular elliptic-meridian theorem, and unrestricted identification of nonaxially illuminated bodies of revolution, this gives identification among the family of all elliptic meridian solid ring tori, with arbitrary positive vertical semiaxis and radial semiaxis less than the ring radius. The confocal comparison below needs none of the other three statements. A general smooth axial competitor need not belong to this family.

## Proof

Assume two parameters \(0<p_1<p_2\) give the same complete original datum. Their axisymmetric total fields agree on the unbounded common fluid by Rellich and unique continuation. Scale no physical parameter. Write \(\alpha=\rho+iz,\ \beta=\rho-iz\), and \(\psi=\sqrt{\rho}U\). Away from the axis
\[
        \psi_{\alpha\beta}=-\tfrac14(k^2+(\alpha+\beta)^{-2})\psi .
\]
Use a horizontal meridian chart
\[
        X=\alpha=R+c\sinh s,\qquad Y=\beta=R+c\sinh t,\qquad
        P=(s+t)/2,\quad Q=(s-t)/2.
\]
The real physical meridian of parameter \(p\) is \(s=p+i\theta,t=p-i\theta\); at \(\theta=0\) it meets the outward equatorial vertex. For real \(s,t\) in the full halfplane \(P>0\) the coordinate sum is \(X+Y=2R+2c\sinh P\cosh Q>0\). The pulled-back field \(B\) satisfies
\[
 B_{st}=W B,\quad W=-\tfrac14 c^2\cosh s\cosh t\{k^2+(X+Y)^{-2}\},
 \quad B_{QQ}-B_{PP}-V B=0,
\]
where \(V=c^2(\sinh^2P+\cosh^2Q)\{k^2+(2R+2c\sinh P\cosh Q)^{-2}\}\).

We justify that either physical torus supplies a real analytic \(B\) on this whole halfplane with zero values on the complete straight line \(P=p\). Its real analytic wall and homogeneous Dirichlet condition allow true analytic continuation into a fixed interior collar and a smooth equivalent compact source strictly inside the solid, by cutting the continued scattered field off inside the collar. In particular its maximum horizontal radial coordinate is strictly below \(R+c\sinh p\). For \(s\ge p,t=p\) or \(t\ge p,s=p\), the real characteristic circle of the complex target \(( (X+Y)/2,0,(X-Y)/(2i))\) is horizontal at height zero and has least \(x_1=\min(X,Y)=R+c\sinh p\). Thus it misses this source. Both outward characteristic data from the vertex are actual analytic continuations for every finite offset. The zero identity \(B(p+x,p-x)=0\) holds locally by analytic continuation from purely imaginary \(x\).

To extend its normal Cauchy data globally without crossing the axis divisor, consider only the triangle \(x\ge l\ge0\), with \(T(x,l)=B(p+x,p-l)\), \(F_1(x)=B(p+x,p)\). It stays in \(P\ge p\). The integrated equation and wall zero give
\[
   T(x,l)=F_1(x)-F_1(l)-\int_l^x\!\int_0^l
                   W(p+v,p-h)T(v,h)\,dh\,dv .                       \tag{1}
\]
All sampled points have \(v\ge l\ge h\). On every finite triangle iteration converges by a factorial bound from the ordering of the successive inner variables. This extends the locally correct solution on the whole triangle. The diagonal normal derivative exists real analytically for all \(l\): one may scale \(x,l\) by the diagonal parameter \(u\) on a fixed unit triangle and complexify \(u\) near each finite positive real value; (1) converges there uniformly. On the diagonal \(g(l)=B_P(p,l)=2T_x(l,l)\), and \(T_x(l,l)=F_1'(l)-\int_0^l W(p+l,p-h)T(l,h)\,dh\). Interchange \(s,t\) to obtain \(g(Q)\) for \(Q<0\); the two definitions coincide with the initial germ near zero. Now pose the ordinary one-space-dimensional wave Cauchy problem in \(P\) with zero displacement and velocity \(g(Q)\) at \(P=p\). It has a single real analytic solution on \(P>0\): each finite characteristic cone between \(P=p\) and a target stays in \(P>0\), where the coefficient is analytic and bounded on the compact cone. The d'Alembert–Volterra iteration converges there and on a complex neighborhood by deforming the finite segments affinely, using the holomorphic neighborhoods of the finite initial interval and cone. This solution agrees with the original physical germ near the vertex. Along \(s=t\ge p\) it agrees with the physical outer equatorial meridian by continuation along the real exterior radial path. The two tori therefore give identical germs at a common far diagonal point, and one identical real analytic solution on the connected halfplane \(P>0\). In particular it vanishes at both \(P=p_1,p_2\) for every real \(Q\).

On this fixed strip \(p_1\le P\le p_2\) the normal data \(g(Q)=B_P(p_2,Q)\) obey the sharp exponential-rate upper bound
\[
               |g(Q)|\le C\exp(kc\sinh Q+C Q),\quad Q\ge1.           \tag{2}
\]
Indeed \(m(Q)=kc\cosh Q>0\) gives \(V=m^2+O(1)\), \(|V_Q|\le C m^2\), uniformly on the strip as \(Q\to+\infty\) since \(p_1>0\). For \(v=B\) use the positive energy \(E[v]=\tfrac12\int_{p_1}^{p_2}(|v_Q|^2+|v_P|^2+m^2|v|^2)dP\). Both endpoints have \(B=B_Q=0\). Differentiation and the equation give \(E'[B]\le(2m+C)E[B]\): in particular \(\int|B B_Q|\le E[B]/m\) and the coefficient there is \(V+m^2\). Thus \(\sqrt{E[B]}\le C\exp(kc\sinh Q+CQ)\). For \(v=B_Q\) the same Dirichlet endpoints hold and the inhomogeneity is \(V_QB\), with norm at most \(Cm\sqrt{E[B]}\). The square-root energy inequality for this inhomogeneous equation has homogeneous coefficient \(m+C\). Integration gives the same exponential-rate bound with an enlarged \(CQ\) term, since the integral of \(m\) grows only exponentially in \(Q\). Now \(B_{PP}=B_{QQ}-VB\) has this bound in \(L^2_P\), with polynomial factors in \(\cosh Q\) absorbed into \(CQ\). The one-dimensional \(H^1\) trace of \(B_P\) at \(p_2\) proves (2).

Put \(p_0=p_2\), choose \(p_0<t_0<2p_0\), \(s_0=2p_0-t_0\) and \(Y_0=R+c\sinh t_0\). For real \(s\ge s_0\) the zero line and its normal velocity give the retarded formula
\[
 B(s,t_0)=\tfrac12\int_{s_0}^s g(\sigma-p_0)
          {\cal R}(X-X',\,Y_0-Y';\,X'+Y')\,d\sigma ,               \tag{3}
\]
where \(X=R+c\sinh s,\ X'=R+c\sinh\sigma,\ Y'=R+c\sinh(2p_0-\sigma)\). The group of rectangles above each line vertex in the d'Alembert–Volterra expansion is precisely the Riemann kernel
\[
 {\cal R}_{xv}=-\tfrac14\{k^2+(L+x+v)^{-2}\}{\cal R},
 \qquad {\cal R}(x,0;L)={\cal R}(0,v;L)=1,\quad L=X'+Y'>0.        \tag{4}
\]
Indeed each iteration integrates \(W\) on successively nested characteristic rectangles; the monotone changes \(s\mapsto X,t\mapsto Y\) absorb their two Jacobians. Grouping the absolutely convergent integrals on any finite cone gives (3), including the factor \(1/2\) from the free wave solution at zero displacement. Notice \(v=Y_0-Y'\ge0\): both coordinate maps really are monotone through zero in this horizontal chart. For \(\sigma\to\infty\) set \(\lambda=e^{-2p_0}<1\). Then
\[
 v_0:=Y_0-Y'=\lambda X'+O(1),\quad
 L=(1-\lambda)X'+O(1),\quad
 |g(\sigma-p_0)|\le C(1+X')^C e^{k\sqrt\lambda X'} .              \tag{5}
\]
The last inequality follows from \(c\sinh(\sigma-p_0)=e^{-p_0}X'+O(1)\).

We prove an exponential attenuation statement for the *Laplace transform* of (4). For \(z\) in the right halfplane put
\[
  H(z,v;L)=\int_0^\infty e^{-zx}{\cal R}(x,v;L)\,dx .
\]
For finite \(v,L>0\) this is holomorphic there by the Volterra estimate \(|{\cal R}|\le\exp(\sqrt{k^2+L^{-2}}\sqrt{xv})\). Direct transformation of (4) gives
\[
 \partial_v H=-\frac{k^2}{4z}H-\frac1{4z}
       \int_0^\infty a e^{-a(L+v)}H(z+a,v;L)\,da,\qquad H(z,0;L)=1/z .
                                                                    \tag{6}
\]
Here \(\partial_v{\cal R}(0,v)=0\) and \((L+x+v)^{-2}=\int_0^\infty a e^{-a(L+x+v)}\,da\); all exchanges are absolutely convergent for fixed \(v\). Choose \(z_{\min}<k/2\) close enough to \(k/2\) that for the large \(\sigma\) in (5)
\[
             L+v(1-k^2/(4z_{\min}^2))\ge L/2,\quad 0\le v\le v_0 .
\]
This is possible because \(v_0/L\) is bounded for the fixed \(p_0>0\). For \(G(z,v)=z e^{k^2v/(4z)}H(z,v;L)\), (6) has integral coefficient
\[
 -\frac{a}{4(z+a)}
  \exp\{-a(L+v)+(k^2v/4)(1/z-1/(z+a))\}
\]
against \(G(z+a,v)\). On \(\Re z\ge z_{\min}\) its modulus is bounded by \(a e^{-a L/2}/(4z_{\min})\), since \(\Re(1/z-1/(z+a))\le a/z_{\min}^2\). Apply Grönwall to the supremum over the real shifts \(z+a\) of the fixed starting \(z\), starting with \(G=1\). This supremum is finite on finite \(v\)-intervals by the defining Laplace integral, uniformly as the real shift tends to infinity (bound \(|z+a|\int e^{-\Re(z+a)x}|{\cal R}|dx\) using the preceding square-root Volterra bound). It follows that for all sufficiently large \(\sigma\)
\[
 |H(z,v_0;L)|\le |z|^{-1}
    \exp\{C v_0/L^2-(k^2/4)\Re(1/z)\,v_0\}.                      \tag{7}
\]
The constants can depend on \(k,p_0,t_0,R,c\). The signed plus in \(z+\lambda k^2/(4z)\) below is essential.

Consider \({\cal B}(z)=\int_{X(s_0)}^\infty e^{-zX}B(s(X),t_0)\,dX\). At first take \(\Re z\) sufficiently large. Equation (3), Fubini and (4) give
\[
 {\cal B}(z)=\tfrac12\int_{s_0}^\infty
       g(\sigma-p_0)e^{-zX'}H(z,v_0;L)\,d\sigma .                  \tag{8}
\]
For this initial exchange, absolute integration of the elementary \(\exp(\sqrt{k^2+L^{-2}}\sqrt{xv_0})\) bound against \(e^{-\Re z x}\) costs at most \(C_z\exp(Cv_0/\Re z)\) at large \(\sigma\); the strict \(e^{-\Re z X'}\) factor dominates (5). For bounded \(\sigma\) the kernel transform in (8) is holomorphic for \(\Re z>0\). By (5) and (7) the large-\(\sigma\) integral is locally uniformly holomorphic wherever, in a neighborhood of the positive real ray from \(k/2\) to infinity,
\[
        \Re z+(\lambda k^2/4)\Re(1/z)>k\sqrt\lambda .
\]
This strict inequality holds on the *whole* real ray \(z\ge k/2\): at its left endpoint the excess is \(k(1-\sqrt\lambda)^2/2>0\), and the function is increasing thereafter. Taking small overlapping discs with real part at least \(z_{\min}\) yields a holomorphic continuation of \({\cal B}\) across \(k/2\), in particular a finite limit there from above.

On the other hand this outer characteristic is physical for \(s\ge t_0\): \(Y_0>R+c\sinh p_0\), so the least \(x_1=Y_0\) of its real characteristic circles stays beyond all actual outer-wall sources. Uniformly on a fixed compact source inside that wall, the squared distances have real part at least \(c_1 X\) for large \(X\) and magnitude \(O(X)\); this follows directly by expanding \(((X+Y_0)/2-y_1)^2+y_2^2+((X-Y_0)/(2i)-y_3)^2\). The weighted scattered field is therefore \(O(e^{C\sqrt X})\). The actual single incident plane contributes exactly
\[
             \sqrt{(X+Y_0)/2}\,\exp\big(k(X-Y_0)/2\big).
\]
Its Laplace integral diverges in modulus like a positive constant times \((z-k/2)^{-3/2}\) as real \(z\downarrow k/2\), whereas the scattered remainder has a transform analytic for \(\Re z>0\). The finite initial segment is entire. On \(\Re z>k/2\) the physical transform agrees with (8) by continuation from large positive \(z\). This contradicts its finite continuation through \(k/2\). Therefore two distinct confocal parameters cannot have matched.

For the family conclusion the vertical focal-circle recovery, proved in elliptic-ring-tori-all-aspects-vertical-focal-circle-recovery.md, determines \(R,z_c,c\) and separates vertical from horizontal/circular axial rings by the two height values. The complete comparison of two horizontal or circular sections was verified in native 20261129T114259Z_ddc4eae9afef. If either ring is illuminated nonaxially, the unrestricted smooth-competitor body-of-revolution theorem from independent run 20261129T093242Z_511638d98218 applies. In the remaining axial case the axes are common by rotational covariance of the plane and unique continuation, as in the focal-circle proof. This proves the stated exact class result.

