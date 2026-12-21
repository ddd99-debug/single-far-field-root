## N1. Fixed problems, signs and the pressure residual

All volume norms in the exterior are taken in a fixed large truncation when needed. The following details also apply when there are finitely many separate smooth closed Dirichlet components in the room, as a temporary intermediate step.

We recall the boundary estimates used here and give their proofs below in G2. With $T$ the exterior outgoing Dirichlet to Neumann operator on the whole $\partial E$ in the direction into $E$, an outgoing field $W$ with trace $\tilde f$ (zero extension of $f$ to the other face) has
$$
 \|W\|_{L^2(E\cap B_R)}\le K_R\|f\|_2,\qquad
 \Re\langle\tilde f,T\tilde f\rangle
      \le -\|\nabla W\|_{L^2(E\cap B_R)}^2+K_R^2\|f\|_2^2.           \tag{N4}
$$
Initially $\tilde f\in H^{1/2}(\partial E)$. For the first estimate solve the zero-trace exterior outgoing problem with arbitrary $L^2$ volume source supported in the truncation. Green's bilinear identity and symmetry on the sphere give the estimate by the $L^2$ normal derivative bound from G2. The real part estimate is integration of the energy identity, since the real part of the outer sphere map is nonpositive. Local $H^2$ up to the right edge gives $q\in L^2$. The far-field map is bounded from the $L^2$ boundary norm to the uniform norm by (N4), interior estimates on a surrounding sphere and outgoing Green representation. The map for both faces together is injective in the $L^2$ extension. Indeed approximating solutions converge in local $L^2$ up to the boundary by the first estimate, and smoothly on compact interior sets. Green representation outside a sphere passes to the limit. Zero far field gives zero solution by Rellich and continuation. Pairing the approximants with compactly supported smooth tests vanishing on the boundary, whose normal derivative on either open face is an arbitrary compactly supported smooth function there, gives zero limiting data by Green's identity. This proves injectivity, including for merely $L^2$ data.

In the room use the Hermitian form
$$
   b(w,u)=\int(\nabla\bar w\cdot\nabla u-\bar w u).
$$
It acts on tests zero on the buried wall. The bounded Robin trace perturbation of this form is Fredholm of index zero by compact trace into $L^2$ and the coercive shift by twice the mass. Homogeneous solutions have zero trace on $\Sigma$ by the imaginary part and then zero normal derivative there, hence vanish by Cauchy uniqueness. This proves solvability. The same imaginary part gives $\Phi=\sum_j\langle t_j,Ht_j\rangle$. Every Dirichlet mode at one has a nontrivial normal trace on the open face unless it is zero, by the same Cauchy argument. If both $g_j$ are in the real trace space, combine the two real modes with those normal derivatives as real and imaginary parts, and join to $Z$ on $\Sigma$. Values and same-direction normal derivatives agree. This is an $H^1_{\rm loc}$ solution on the entire exterior of $A$ with zero wall trace and the original outgoing scattered field. The seam is on the physical boundary and no interior source is introduced. By uniqueness and reflection through $M$ the far fields agree. Conversely equality implies, by Rellich, equality of the two physical totals on $E$, where the common total has zero trace on both faces and is $Z$. Restriction to the room gives two real modes with the indicated pressures. This proves the assertion about $d$, independent of weight. It also proves the zero interpretation of $\Phi$ by uniqueness of the two auxiliary problems.

## N2. Balls, the trace bound and trial functions

First excise finitely many disjoint closed balls from the room. Each will ultimately be joined to the buried material. Near a compact patch of $I$ away from the edge allow three small smooth normal controls, constructed below. They are supported in a fixed region at positive distance from $\bar\Sigma$. All constants below are uniform for small controls.

For small $h>0$ take a maximal $h$-separated net in the part of $\bar\Sigma$ of face distance at least $10h$ from $\Gamma$, in the intrinsic metric. Assign the entire face to nearest points with measurable tie breaking. Cells $D_j$ have diameters at most $K h$, areas $m_j$ between $c h^2$ and $C h^2$, and the disks of radius $K'h$ around these centers have bounded overlap for each fixed $K'$. Indeed use the edge collar to move the excluded strip inward and use maximality, while disks of radius $h/3$ are disjoint. Smooth compact charts give the area and overlap bounds.

Denote net points by $X_j$ (the index here is a cell index). Place centers $P_j=X_j-h\nu(X_j)$, set $a_j=a(X_j)$, and take outer spheres of radius $L=h/8$. Their closed balls lie disjointly in the room for small $h$ by smooth normal coordinates and orthogonality at the seam. The actual removed radii $r_j$ satisfy
$$
       \kappa_j=\frac{4\pi}{1/r_j-1/L}=\frac{m_j}{\sigma a_j}.
                                                                    \tag{N5}
$$
Thus $r_j\asymp h^{3/2}$ and are much smaller than $h$. Write $\rho_j$ for the continuous function one inside the removed ball, zero outside the outer sphere and harmonic in the annulus. It is radial, equals $(1/r-1/L)/(1/r_j-1/L)$ in the annulus, and has gradient energy $\kappa_j$.

For $w$ zero on the balls and the buried face, extend by zero into the balls. Let $\bar w_j$ here denote the average (without conjugation) over the sphere of radius $L$ about $P_j$. Then
$$
 \sum_j \int_{D_j}|t-\bar w_j|^2\le C h\|\nabla w\|_2^2,\qquad
 \sum_j\kappa_j|\bar w_j|^2\le\int|\nabla w|^2,\qquad
 \|t\|_2\le C\sqrt\sigma\|\nabla w\|_2, \quad t=\gamma w .
                                                                    \tag{N6}
$$

For the first bound, on a patch of diameter $O(h)$ containing the cell and sphere rescale to size one and subtract the volume average. The face and interior sphere traces cost at most the gradient norm by trace and Poincaré. Such patches with bounded overlap can be taken in smooth half boxes, or flattened quadrant boxes for cells at distance $O(h)$ from the edge, with uniformly bounded scaled changes of coordinates. In the latter case include the segment to the seam in the box, and choose the constant in its diameter large enough using the cell diameter bound. The spheres have a fixed scaled interior clearance. The second inequality is radial integration and Cauchy–Schwarz with weight $r^2$ from the zero inner trace. The third follows from (N5), adding the first two. Another consequence for arbitrary sequences on which $\|\nabla w\|_2=O(\sqrt\sigma)$ is
$$
  \left\|\frac t\sigma-\sum_j\mathbf1_{D_j}\frac{\bar w_j}{\sigma}\right\|_2
        =O(\sqrt{h/\sigma})=o(1),\qquad
 \int_\Sigma \frac{|t/\sigma|^2}{a}\le
                      \sigma^{-1}\int|\nabla w|^2+o(1).             \tag{N7}
$$
We used the uniform continuity of $a$ and its positive minimum.

Given a smooth function $\psi$ compactly supported on the open face, take a smooth extension $\Psi$ supported in a small collar away from the seam and the buried wall. The admissible test
$$
                      Y=\Psi(1-\textstyle\sum_j\rho_j)
$$
has trace $\psi$, $L^2$ norm bounded and $H^1$ norm $O(\sigma^{-1/2})$. For $\|w\|_{H^1}=O(\sqrt\sigma)$, with the same zero traces as in (N6), it satisfies
$$
            b(Y,w)=\int_\Sigma \bar\psi\,\frac{t}{\sigma a}+o(1).      \tag{N8}
$$
Indeed derivatives of $\Psi$ and the mass term give $O(\sqrt\sigma)$. On each annulus replace $\Psi$ in the remaining term by $\psi(X_j)$, at cost $O(h)$ in the sum by Cauchy–Schwarz and $\sum\kappa_j=O(1/\sigma)$. Integration of $-\nabla\rho_j\cdot\nabla w$ gives $\kappa_j\bar w_j$ by the zero inner trace and the sign at the outer sphere. Use (N5) and (N7).

## N3. The complete spectral subspace and normal traces

Before any restoration, every fixed-index Dirichlet eigenvalue converges. The original room gives the lower bound by zero extension. For the upper bound use compactly supported smooth approximations of the first finitely many modes. Their supports avoid the balls for sufficiently small $h$. Along subsequences normalized eigenvectors converge strongly in $H^1_0$ after zero extension. Indeed weak compactness, strong $L^2$ convergence and interior testing identify a normalized eigenvector in the original room, with convergence of the gradient norm by eigenvalue convergence. We next quantify this on the doublet.

Each fixed original mode $e$ at one has $|e|\le K\operatorname{dist}(\cdot,\partial B)$ on $Q$. In fact $e$ is bounded by the right-angle $H^2$ estimate and embedding. Compare $\pm e$ on $Q$ with the solution of $-\Delta z=\|e\|_\infty$ on the original smooth material $B$, with zero boundary values. This dominates on the entire boundary and has bounded gradient. Thus $|e|\le C h$ on balls of radius $4r_j$ about $P_j$. Cutting off to zero on each removed ball, with cutoff completed at radius $2r_j$, costs at most
$$
         C \left(\sum_j h^2 r_j\right)^{1/2}
                 \le C h/\sqrt\sigma = C h^{3/4}                    \tag{N9}
$$
in $H^1$. The original gradient on each twice enlarged ball satisfies the squared bound $C h^2 r_j$ by testing the equation with $e$ times a squared cutoff on the fourfold ball. This proves the estimate including the gradient terms.

The cut modes have energy-minus-mass residual $O(h^{3/4})$ in the dual of $H^1_0$ on the punctured room by testing the original equations with zero extensions. Outside the two-dimensional cluster the inverse of the shifted form there is uniformly bounded from that dual to $H^1_0$ on the corresponding subspace, since $|\lambda-1|/(1+\lambda)$ is bounded below there. Thus the orthogonal projections of the cut modes into the cluster still approximate the original modes with the rate (N9). Their mass Gram matrix tends to identity with that rate. Orthonormalizing retains it and the restricted energy matrix minus identity is $O(h^{3/4})$.

On any open buried patch with compact closure in $I$ the three functions $(\partial_\nu e_1)^2,\partial_\nu e_1\partial_\nu e_2,(\partial_\nu e_2)^2$ are linearly independent. On an open connected subpatch where the first derivative is nonzero a quadratic relation would force the ratio into a finite set, hence constant, contradicting boundary Cauchy uniqueness. Here and on $I$ the normal points out of the room. Therefore choose three real smooth compact speeds on that patch giving an invertible matrix of integrals against these products. Implement them by an affine three-parameter deformation of the identity with smooth vector fields supported away from all balls and the edge, preserving the one-room geometry.

Here and in the last step we detail the uniformity needed to solve the full matrix equation. Pull back the mass and energy forms to the initial room at each $h$. Their derivatives of each fixed order are uniformly bounded in the $H^1$ form norm on a common small parameter ball, by the Jacobian formulas. On a fixed circle enclosing the cluster alone the unperturbed complex resolvent has a uniform $H^{-1}$ to $H^1_0$ bound in the Dirichlet scale by the same spectral ratio, now with complex shift. Small form changes preserve it by Neumann series. Thus projection by contour integration of the resolvent applied to the mass operator is uniformly bounded with two derivatives on $H^1_0$. Apply this to the above frames and use inverse square root of the mass Gram matrix to obtain varying frames with the same bounds. The projected energy matrix minus identity has uniform second derivative bound.

Its differential at zero converges to the original three-control matrix with the negative sign. Indeed frame derivatives in the differential of energy minus mass are paired with near-cluster vectors whose eigenvalue errors are $O(h^{3/4})$, so their contributions tend to zero. The remaining differential passes to the limit by energy convergence and the fixed compact supports. For an original pair of modes $e,f$ and extension $X$ with normal speed $H_X$, the resulting integrand is
$$
 (\operatorname{div} X)(\nabla e\cdot\nabla f-ef)
   -\nabla e\cdot(DX+DX^{\mathsf T})\nabla f.
$$
It is the divergence of $X(\nabla e\cdot\nabla f-ef)-(X\cdot\nabla e)\nabla f-(X\cdot\nabla f)\nabla e$ by the equations. Its integral is $-\int H_X\partial_\nu e\partial_\nu f$.

Subtract the inverse differential at zero times the matrix residual from the parameters. For small $h$ this map is a contraction on a ball of radius $C h^{3/4}$ with $C$ sufficiently large, by the uniform bounds and invertible limiting differential. It restores the full cluster at one, preserving all strict gaps. Since the deformation tends to identity in every smooth norm, all fixed-index eigenvalues still converge by comparison of forms. In the transported frames (N9) still holds by the uniform bounds.

In the part next to $\Sigma$ the charts are unchanged. In a collar of width $c_0 h$ with $c_0>0$ small, the differences of restored modes from original modes solve the same Helmholtz equation and have zero trace on $\Sigma$ and also on $I$ near the edge. A cover by boxes of size comparable with $h$ with bounded overlap, using smaller boxes for the traces, gives
$$
 \|n_{j,h}-n_j\|_{L^2(\Sigma)}
       \le C h^{-1/2}\|e_{j,h}-e_j\|_{H^1(\text{larger boxes})}
       =O(h^{1/4}).                                                 \tag{N10}
$$
Indeed choose the larger boxes still avoiding the excisions. Use a smooth half box or, at distance $O(h)$ from the seam, a quadrant box cut off before normal distance $h/2$ from $\Sigma$, including the wet edge. After dilation to unit scale, Poincaré from the zero face bounds the mass by the gradient norm. The $H^2$ local estimate of G2 for homogeneous Dirichlet data and the ordinary trace estimate give the gradient trace bound by the bulk gradient on the scaled larger box. The charts have uniformly bounded scaled coefficients and retain the right angle. Scaling back gives the displayed factor. Thus the normal traces converge as entire functions in the $L^2$ norm, with no normalization based on their small projection readings.

## N4. Removing exactly the resonant part

For the moment use the rooms with the separate balls, after restoration. Treat one auxiliary solution with datum $G=g_j$, or the actual total restricted to the room with datum $G=q$. The latter problem is the physical scattering problem for the temporarily disconnected material with the extra balls and the moved patch of $I$. Its exterior is connected since balls strictly inside the room do not disconnect it. The field is obtained by the ordinary outgoing exterior solve. In $E$ it is $Z+W$ with the outgoing field $W$ of boundary data $t$ on $\Sigma$, zero on $M\Sigma$, where $t$ is now the trace of the solution under consideration.

Call the solution $u$ and decompose
$$
        u=\sum_{i=1}^2 c_i e_{i,h}+w,\qquad w\perp e_{i,h}
$$
in the complex mass space. In either problem the trace $t=\gamma w$ is orthogonal to both $n_{i,h}$ by testing with the modes and transferring derivatives to them. The bulk equation is homogeneous. Write $D t=-Ct$ for the auxiliary problem, $D t=(T\tilde t)|_\Sigma$ in the physical problem. Use zero extension of the physical test traces across the edge, valid by the zero condition on the buried face (in quadrant charts, identify the other face with $M\Sigma$ by the smooth full physical wall across the edge, giving a bi-Lipschitz change on the union of the two faces). Then
$$
   b(Y,w)=\langle\gamma Y,G+D t-\sum_i c_i n_{i,h}\rangle,\qquad
   b(w,w)\le\Re\langle t,G\rangle+C_0\|t\|_2^2.                      \tag{N11}
$$
Indeed $b(Y,u)=\langle\gamma Y,G+D t\rangle$ by the physical same-direction conormal law or the Robin condition. Use (N4) in the physical case.

We have
$$
 \|w\|_{H^1}=O(\sqrt\sigma),\qquad
 \|t\|_2=O(\sigma),\qquad
 \|w\|_2=o(\sqrt\sigma).                                             \tag{N12}
$$
If the first assertion fails take a sequence with that ratio unbounded and divide $w$ by its $H^1$ norm. The normalized trace is $O(\sqrt\sigma)$ by (N6), and the normalized energy minus mass has upper limit at most zero by (N11). Pull back the compactly supported control and extend by zero into the balls. A subsequence converges weakly in $H^1(Q)$ and strongly in mass. The limit has zero trace on all walls and solves the Helmholtz equation in $Q$ by compact interior testing, since the balls approach $\Sigma$ and the changes of variables tend smoothly to the identity. The limit is orthogonal to the full doublet, hence zero. Vanishing mass and the energy inequality contradict unit norm.

The second assertion follows from (N6) and the third follows by the same compactness and identification applied now to $w/\sqrt\sigma$.

## N5. Identification and strong convergence

For fixed $\psi\in C^\infty_c(\Sigma)$ we have $\langle\psi,D t\rangle=O(\sigma)$. For the physical operator this uses bilinear symmetry of the exterior map by Green's identity, pairing with the exterior solution for the fixed conjugate test, whose conormal belongs to $L^2$ by G2. Combining (N11) and (N8) for this test yields
$$
        \langle\psi,t/(\sigma a)\rangle
                  =\langle\psi,G-\sum_i c_i n_{i,h}\rangle+o(1).
$$
Choose two such tests with invertible pairings against the original two independent normal traces, possible by density. By (N10) and (N12) this bounds both $c_i$. Any subsequential weak limit $T_0$ of $t/\sigma$, after convergence of the coefficients, therefore satisfies
$$
 T_0=a(G-\sum_i c_{i,0}n_i),\qquad \langle n_i,T_0\rangle=0 .
$$
This determines the limiting combination as $\Pi^a G$ and the weak limit uniquely. In fact
$$
 \limsup\int_\Sigma |t/\sigma|^2/a
    \le\limsup b(w,w)/\sigma
    \le\Re\langle T_0,G\rangle=\int_\Sigma |T_0|^2/a
$$
by (N7), (N11), (N12). Weak convergence and norm convergence give strong convergence. This proves (N2) before joining the balls. In the auxiliary problem the limiting combination for each real input is real, even with nonlocal impedance.

The two scalar limits for $\Phi,V$ in (N3) follow by boundedness, the energy identity and weighted orthogonality. Since $d\ne0$ the limiting matrix for $V/\sigma$ has strictly positive trace. In the physical case the total is $Z+W$ in $E$ and $Z$ is invariant under $M$ by exterior uniqueness. The reflected material has the reflected total because the sole plane is invariant. By (N4) and far-field continuity this gives the uniform limit in (N3). Its vanishing would force identical boundary data on the two faces under reflection, by injectivity. These are $ad$ and zero, which is impossible.

## N6. Restoring a single material, preserving the exact spectral equations

All limits in connector radius are taken first at a fixed $h$. In the punctured room choose disjoint smooth embedded arcs from distinct points in a small buried patch to distinct balls, transverse at their ends, one arc per ball, meeting no other wall. Keep them off the controls and seam. The controls can be supported in one small boundary half box. Removing a slightly larger closed half box at that patch leaves the region connected since any traversal can be detoured over its interior faces. No ball lies near the box. Likewise detour about the finitely many removed balls with clearance. Take distinct short endpoint segments normal in boundary charts, join by paths in the open region, then approximate the middle parts by finite polygonal paths. Small generic vertex changes avoid crossings and self-intersections of nonadjacent segments in three dimensions. Smooth the finitely many corners. The chosen arcs have positive distance to $\bar\Sigma$ at fixed $h$.

Thicken the arcs to smooth solid fingers. Near the ends flatten the receiving boundary to a plane with the endpoint segment as transverse axis. Use cylinders in these charts, changing to normal disks along the arc by cutting off the graph subtraction along the straight segments. At the two junctions replace the right angle of solid plus cylinder by a smooth outward fillet on scale the radius. A planar section is obtained by integrating a smooth unit tangent turning monotonically through $\pi/2$, constant near both ends, with straight continuations at the plane and cylinder, then revolving about the segment. This adds material, leaves each original ball in place and changes the receiving walls only in disks of order the radius about the ends. For small radius $\epsilon$ the additions are disjoint and avoid the controls. They have added volume $O_h(\epsilon^2)$ and added surface area $O_h(\epsilon)$.

Each replacement trades a disk of the buried wall for another disk, a tube ending in a punctured sphere. Thus the smooth connected complete physical wall remains of the same genus. The material is path connected by construction. The new room is connected: between any two remaining points, take an interior path transverse to the finitely many new surfaces. Detour each excursion through a removed finger and ball along the connected substitute disk just inside the fluid, using paths on compact subsets of its interior. The same argument works for either end of a traversal near the original wall because the initial path is interior. The smooth deformation at the controls is a diffeomorphism. All material changes are inside the negative half of the envelope on the room side or the neighboring material side of the buried patch. The reflected changes are on the positive side. The negative side of $B$ remains unchanged and contains $Q$ and the adjoining small control region (shrink it about the buried patch). Thus the regular union and exposed faces are unchanged, the new $Q$ is exactly the reflected material minus the closure of the first, and the own exterior is exactly the connected union through $\Sigma$ of this room and $E$. Reflection gives the other own exterior. The seam and the true smooth joining persist.

For the convergence in this operation use the following elementary cutoff fact. A finite collection of smooth arcs in dimension three admits functions zero on the tubes of radius $C_h\epsilon$, tending to one in $H^1$ on bounded sets. Use a logarithmic interpolation in distance out to radius $\sqrt\epsilon$. The squared gradient integral is $O_h(1/|\log\epsilon|)$ by the tubular volume bound $O_h(r^2)$, summing on dyadic annuli. The cutoffs can equal one on the entire interface and near the controls. Thus any fixed $H^1$ test on the unconnected-ball room with zero buried trace (including balls) is approximable strongly by tests vanishing on the new fingers. First truncate the real and imaginary parts to bounded values, then multiply by the cutoffs and diagonalize. The trace remains zero on the required faces. Conversely the zero extensions through the fingers of such energy functions are in the old space. This applies to the full Dirichlet space as well.

It follows by min-max and compactness as in N3 that at fixed $h$ the unretuned eigenvalues converge to those before connection, with strong energy convergence of the doublet frames chosen by projection and mass normalization. Indeed the cutoff approximation gives the upper bound and the inclusion of the zero-extended spaces the lower bound. In passing the eigenfunction equation to the limit use the strongly approximating tests. The same contour and three-control argument of N3 gives a further retuning tending to zero with $\epsilon$ that preserves the **exact** entire doublet. The differential is invertible for small $h$ at the preconnection restored cluster by the same limiting matrix, and the differential at the connected near-cluster converges to it by energy convergence. The uniform second derivative estimates at fixed $h$ require only the spectral separation and the fixed supports, which are unchanged. After pulling back this last retuning, the frames still converge strongly and their normal derivatives converge in $L^2(\Sigma)$ by the local estimates of (N10) at a now fixed sufficiently small scale, since all connectors stay away from $\bar\Sigma$ for fixed $h$.

For the auxiliary solves pull back the retuning, extend by zero and use the fixed preconnection mixed space. The changed bulk forms differ in operator norm on the subspaces by $o_\epsilon(1)$. The boundary terms are unchanged. If solutions were unbounded in energy, normalize, pass to a weak limit and test with the strongly approximating functions. The limiting homogeneous problem has only the zero solution. Compactness gives strong mass and $L^2$ trace convergence to zero, so testing the equation on the normalized solution forces its gradient to zero as well, a contradiction. Thus the solutions are bounded. Passing again to the limit yields by uniqueness strong convergence of the traces to the desired preconnection values.

The physical solve has the identical compactness argument on the smooth preconnection exterior truncated by a sphere. The change is supported in the room. Use the outgoing sphere operator with the same fixed incident functional. In the homogeneous-limit contradiction the real part of the sphere contribution on the left is nonnegative, so vanishing mass still forces vanishing gradient. Traces on $\Sigma$ converge strongly by compact trace on the fixed room after zero extension. This proves all required continuity with exact spectral retuning.

Choose $\epsilon$ for each small $h$ so that the changes of the two auxiliary traces and physical trace have norms less than $h^2$, those of the two modal traces less than $h$, and the changes of the first $\lfloor1/h\rfloor$ Dirichlet eigenvalues less than $h$. Also require the added area and volume and the final control parameters to be at most $h$. The original excisions have total area $O(h)$ and volume $O(h^{5/2})$ by (N5), and the first control is $O(h^{3/4})$ in a fixed smooth family. This proves the area, volume and spectral limits. The connected completions satisfy (N1)–(N3) by the choice of errors. All of them use exactly the specified single wave. They can be selected successively with positive losses decreasing by at least a factor two, since the leading constant in (N3) is positive. They cannot converge in a safe smooth chart to a legal wall. Volume convergence would give the initial material (smooth one-sided materials coinciding almost everywhere coincide), whereas the new walls approach every point of the open face $\Sigma$ at distance $O(h)$ by the net of spheres with a small junction disk, and those points are interior to the original fluid. Equivalently continuity in such a chart would force zero loss at the initial material. This completes the proof.
