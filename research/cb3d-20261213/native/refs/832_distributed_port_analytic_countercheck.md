# How densely the ports of a thin shell must reach a measured wall

## Statement

Let \(\bar C\subset D\) be strictly nested original sound-soft obstacles. On \(W=D\setminus\bar C\) write
\[
 E=\ker(-\Delta^D_W-k^2),\qquad Bv=\partial_{\nu_D}v|_{\partial D},
        \qquad q=\partial_{\nu_D}U_D[p]|_{\partial D}.
\]
Use the same geometrical outward normal on both sides of \(\partial D\), and take the complexification of the real eigenspace. The two full far columns agree at the prescribed unit plane if and only if \(q\in B(E)\). If \(E\ne0\), put \(\sigma=\inf_{\|v\|_{L^2(W)}=1,\ v\in E}\|Bv\|_{L^2(K)}\) on a measured open calibration set \(K\subset\partial D\). This is positive.

Suppose a portion of the measured outer wall has uniform smooth normal coordinates up to a fixed radius \(r_0\), with uniform metric bounds, \(C^2\) bounds and \(kr_0\) bounded by a sufficiently small absolute constant. Feed ports may interrupt the thin shell there. On a port-free coordinate disk of radius \(2r\le r_0\), the adjacent shell has the form
\[
     (y,t),\qquad y\in B_{2r}^{(2)},\quad 0<t<\tau(y)\le\delta ,
                                                                    \tag{1}
\]
where \(t\) points inwards from \(\partial D\), and the graph \(t=\tau(y)\) belongs to \(\partial C\). For \(r\ge\delta\), every \(v\in E\) obeys at the centre \(x\)
\[
         |Bv(x)|\le C r^{-5/2}e^{-c r/\delta}\|v\|_{L^2(W)} .          \tag{2}
\]
Neither a uniform lower bound on \(\tau\) nor bounds on derivatives of the inner graph are required.

Consequently, if \(|q|\ge q_*>0\) on a fixed macroscopic outer patch, then an exact match requires the feed ports to come within
\[
       R_\delta=C\delta\left[1+\log_+
          \frac{C\,\|q\|_{L^2(K)}}{q_*\sigma\delta^{5/2}}\right]       \tag{3}
\]
of every point of each interior subpatch, whenever \(R_\delta\) is smaller than its fixed chart and edge margins. Here the set of ports includes every place where the thin-collar hypothesis (1) fails. For ports contained in \(N\) surface disks of radii \(\rho_i\) in the same uniformly regular atlas, a subpatch of fixed area \(A>0\) needs
\[
                       A\le C\sum_{i=1}^{N}(\rho_i+R_\delta)^2 .        \tag{4}
\]
In particular when \(\sigma\ge e^{-C_0/\epsilon}\), \(\|q\|_{L^2(K)}\le e^{C_0/\epsilon}\) and \(q_*\) is fixed, the allowable uncovered radius is \(O(\delta(1+\epsilon^{-1}+|\log\delta|))\). Arbitrary routing, mixing or phase tuning of the enclosed rooms outside the uncovered local collar does not change this implication.

For the [three actively driven rooms with exact shell doublet](./2026-12-02-three-driven-rooms-exact-shell-doublet-and-phase-plane.md), one can retain every conclusion of that construction and of [its entire two-angle kernel estimate](./2026-12-02-physical-port-normal-derivatives-and-complete-scattering-kernel.md), and in addition obtain, for some \(c_*>0\),
\[
 \operatorname{dist}_{L^2(\partial D_n)}
  \left(\partial_{\nu}U_{D_n}[p],
             \{\partial_\nu v:v\in\ker(-\Delta^D_{W_n}-k^2)\}\right)
                                  \ge c_* .                           \tag{5}
\]
Both complete walls can be chosen globally real analytic, with trivial Euclidean symmetry for each obstacle. Thus even real-analytic walls, exponentially close complete data, an exact internally driven first-excited doublet, and convergence of the two physical volume phases to its complete eigenspace allow an order-one failure of the decisive boundary test. This rules out exact equality for these physical pairs independently of any flat supporting patch. Formula (3) is a necessary covering condition for a distributed repair; it does not settle adequately dense ports or the unrestricted original problem.

## Proof

**The exact projection test.** If the two columns agree, Rellich and continuation give the same pressure outside \(D\). Restrict \(U_C\) to \(W\): its two wall traces are zero, and its outer conormal from inside is \(q\). Conversely, if \(v\in E\) has that same conormal, glue \(v\) to the outer true field on \(G_D\). Both traces and the derivatives in the common normal agree on \(\partial D\), so the glued field is a weak Helmholtz solution on \(G_C\), with the true inner Dirichlet condition and exactly the same prescribed incident plus an outgoing wave. Exterior uniqueness gives \(U_C\), hence equal columns. A Dirichlet eigenfunction whose conormal vanishes on any nonempty open piece of \(\partial D\) extends by zero across it as a weak homogeneous solution and vanishes on the connected shell by continuation. The shell is connected because each of its points can be joined to an interior collar of the connected outer boundary by following a path in \(G_C\) up to its first exit from \(D\). The finite-dimensional space \(E\) thus has \(\sigma>0\) on every such \(K\). The same singular bound holds for complex coefficients by separating real and imaginary parts.

For disjoint patches \(G,K\) the following finite-experiment residual estimate will be useful. If \(\|Bv\|_{L^2(G)}\le\eta\|v\|_{L^2(W)}\) on \(E\), put \(h=\eta/\sigma\). Then
\[
  \operatorname{dist}(q,B(E))\ \ge\
       \frac{\bigl(\|q\|_{L^2(G)}-h\|q\|_{L^2(K)}\bigr)_+}
            {\sqrt{1+h^2}} .                                         \tag{6}
\]
Indeed \(e_G+h e_K\ge\|q\|_G-h\|q\|_K\) for \(e_A=\|q-Bv\|_A\), by the two norm bounds and the triangle inequality. Cauchy–Schwarz on the two disjoint sets proves (6).

**Decay through an uncovered double wall.** Work in (1) and suppress the exterior parts of \(W\) beyond this locally identified strip. The strip has exact Dirichlet conditions on its top and bottom. For a tangential cutoff \(\chi(y)\) compactly supported in its coordinate disk, testing the homogeneous equation gives
\[
     \int(|\nabla(\chi v)|^2-k^2|\chi v|^2)
                              =\int |\nabla\chi|^2 |v|^2 .
\]
All integrals here are on the local physical strip. The normal-direction Poincaré inequality on \(0<t<\tau(y)\) and the uniformly comparable normal Jacobians give a lower bound \(c\delta^{-2}\|\chi v\|^2\) for the left side when \(\delta\) is small as in the hypothesis. Cut off across tangential bands of width \(L_0\delta\), where \(L_0\) is a fixed sufficiently large constant. The mass norm in a smaller disk is at most one half of the mass norm in the preceding disk. Iterating from radius \(2r\) to, for example, radius \(r\) gives
\[
     \|v\|_{L^2(\text{strip over }B_r)}\le C e^{-c r/\delta}
                                                  \|v\|_{L^2(W)}.      \tag{7}
\]
For \(r\) comparable to \(\delta\), the harmless constant covers an empty initial iteration. The estimate uses only the two Dirichlet traces and the upper thickness.

For the boundary derivative, extend \(|v|\) from this local strip by zero through both walls within a smaller chart. This is a nonnegative weak subsolution with \((\Delta+k^2)|v|\ge0\). One can regularize the complex modulus by \((|v|^2+s^2)^{1/2}-s\), with zero value and zero normal derivative on the two walls, and let \(s\downarrow0\). The four-dimensional subharmonic lift gives the spatial mean bound by \(C t^{-3/2}\|v\|_{L^2(B_t)}\) on balls of scale \(t\). Combined with (7), this bounds the modulus within a fixed fraction of \(r\) about the central outer-wall point by
\[
                         M=C r^{-3/2}e^{-c r/\delta}\|v\| .
\]
The zero extension here is only of the wall-adjacent strip. Even if the shell reappears behind the inner solid, those other parts are discarded in this local argument.

In a small ball of radius comparable to \(r\) about \(x\) retain the portion on the interior side of the outer wall, filling any intervening inner material with that zero extension. Compare the modulus to \(M H\), where \((\Delta+k^2)H=0\), \(H=0\) on the outer-wall portion and \(H=1\) on the artificial spherical side. The smallness of \(kr_0\) gives the maximum principle. The positive solution is uniformly bounded and has normal derivative bounded by \(C/r\) at the central boundary point. For example, scale to a unit ball, bound the solution by the positive radial Helmholtz supersolution with a fixed uniform maximum, and use homogeneous Dirichlet boundary regularity at the central wall disk, a fixed distance from its edge in the scaled coordinates. The possible discontinuity of the side datum at the lateral rim is immaterial there, or one may use monotone smooth side data tending to the indicated bounded datum. Comparison yields \(|Bv(x)|\le C M/r\), proving (2). This proof avoids use of an interior ball between the two walls.

For an exact match take \(Bv=q\). The calibration inequality controls \(\|v\|\le\|q\|_K/\sigma\). At a point with \(|q|\ge q_*\), (2) excludes an uncovered radius \(r\ge\delta\) exceeding the right hand side of (3), after replacing \(r^{-5/2}\) by \(\delta^{-5/2}\). Distances to the edge of the patch are accounted for by restricting to a fixed interior subpatch. Uniform coordinate and geodesic distances differ only by bounded factors. Covering that subpatch by the indicated enlarged disks proves (4).

**The actual three-room conormal gap.** Use first the exactly fitted smooth positive collars of the three-room construction, before any real-analytic approximation. Work in its auxiliary coordinates; all limiting dilation factors are bounded above and away from zero. A small fixed subpatch \(G\) on a head face, offset slightly from the aperture and clear of the marks, has \(|q|\ge c>0\) uniformly. The derivative of the fixed filled head solution at the aperture is within a small relative error of a nonzero unit-phase multiple of its positive electrostatic derivative, and smoothness transfers this bound across a sufficiently small fixed offset patch. For a blind body capped in \(.30L<q_\epsilon<.75L\), outgoing Mosco compactness and elliptic regularity up to the unchanged face transfer this lower bound to the physical normal derivative there. Smoothing and the cap fit take place with arbitrarily small widths at each fixed index, so the same estimate holds on the parallel outer patch. Choose these collars literally of uniform thickness \(\delta\) on a slightly larger neighborhood of \(G\).

For \(K\) take three protected central subdisks of the new cap faces. Before the collar is introduced the three sealed room ground states \(\varphi_{q_\epsilon}\) have on their central subdisks
\[
        \|\partial_z\varphi_{q_\epsilon}\|_{L^2(\text{central disk})}
                                      \ge e^{-.80\gamma L/\epsilon}.  \tag{8}
\]
Indeed their first transverse cap derivative has modulus
\(\kappa_1|v_1(\epsilon)|/\sinh(\kappa_1(q_\epsilon-\epsilon))\).
The entrance Harnack bound in the three-room proof has a fixed exponential cost less than \(.01\gamma L\), and \(q_\epsilon<.75L\). The remaining transverse cap derivatives are bounded relative to the first by a summable polynomial in \(\gamma_j\) times \(e^{-(\kappa_j-\kappa_1)(q_\epsilon-\epsilon)}\): at the early section positivity bounds each coefficient by a polynomial times \(v_1(\epsilon)\), and differentiation of the exact terminal hyperbolic factors costs only a further polynomial factor. Thus the higher-cap-derivative \(L^2\) norm is \(o(1)\) times the first. The middle third disk contains a fixed fraction of the normalized first transverse mode. This proves (8).

At each fixed \(\epsilon\) the conormals of the fitted shell doublet on these protected disks converge as \(\delta\downarrow0\), in their respective cap charts, to the conormals of the two-dimensional plane of sealed modes with coefficients summing to zero. Interior and flat-boundary regularity give this conormal convergence directly from the spectral projection convergence. The three disjoint disks detect the full coefficient norm; by choosing the collar sufficiently small we have \(\sigma\ge \tfrac12e^{-.80\gamma L/\epsilon}\). On those disks the true outer blind conormal is bounded, in fact exponentially small: propagate its bounded incident solution backwards down the blind tube from an averaging section in \((.90L,.93L)\) to the cap. Terminal differentiation costs \(\kappa_j/\sinh(\kappa_j(z_1-q_\epsilon))\) and the gap is at least \(.15L\). The physical fitted smooth collars approach that blind solution on the protected subdisks by the same local regularity. Thus one may arrange \(\|q\|_K\le1\), enlarging a fixed constant if necessary.

Formula (2) on the larger fixed-radius uncovered collar disk yields \(\eta\le C e^{-c/\delta}\) on \(G\). Choose the fitted collar widths also to be \(o(\epsilon)\). The freedom to take them arbitrarily small at fixed \(\epsilon\) was part of the exact doublet fitting. Now \(\eta/\sigma\to0\). Formula (6) gives a fixed positive bound in (5). It has a strict margin measured on the two protected open sets. The small symmetry-breaking perturbations and local cap adjustments in the preceding construction preserve this margin, by continuity of their finite-dimensional conormals and of the actual exterior conormal on these compact subpatches at each fixed index. They also preserve all preceding near-field and far-field estimates. This already excludes full equality without reference to an exposed-plane continuation.

**Real-analytic complete walls.** We explain why the whole example, including the exact doublet and (5), can be realized without any planar wall patch or nonanalytic join. At each fixed finite stage both true boundaries are disjoint smooth compact embedded walls. For either, extend its signed distance from a two-sided tubular neighborhood to a smooth defining function which is constant outside a large ball and is bounded away from zero outside a smaller tubular neighborhood. Subtract the exterior constant, convolve with a Gaussian, and add that constant back. These globally real-analytic functions approximate the defining function in every prescribed finite \(C^m\) norm. Their zero sets are compact real-analytic embedded normal graphs with no other components, by the uniform nonzero bounds outside the tube and the implicit function theorem inside it. This preserves nesting, the topology and all connectedness requirements at fixed stage.

The three independent cap variations at the smooth exact fit span all real symmetric forms on the true doublet. Approximate their compactly supported ambient vector fields in sufficiently high \(C^m\) norm by Gaussian convolution as well and apply to the *outer* wall the real-analytic chart \(x\mapsto x+\sum t_i X_i(x)\). This is an analytic diffeomorphism for small real \(t_i\), by the globally small Lipschitz displacement and the inverse function theorem. The inner wall stays fixed during the three-parameter fit. The rank-two isolated shell cluster is identified with a fixed real two-space by orthogonal transport of its spectral projector. Its symmetric \(2\times2\) matrix, minus \(s_\epsilon^2 I\), has an invertible Jacobian in those three parameters at the original fit. Dirichlet forms pulled back to a fixed shell and the contour-resolvent construction give continuous dependence of the matrix on the two smooth wall charts and these parameterized diffeomorphisms. The local Brouwer degree on a small ball about the nondegenerate zero is nonzero. Sufficiently close real-analytic approximations have the same degree and a zero inside that ball. The radius may be chosen arbitrarily small at each fixed index. This retains the prescribed exact double energy and both neighboring spectral gaps.

A compact solid with trivial Euclidean symmetry continues to have trivial symmetry under sufficiently close Hausdorff perturbations by such smooth solids. To see this, if nontrivial symmetries existed along a convergent sequence, centre each at the centre of its unique smallest enclosing ball, which is invariant and stays bounded. In \(O(3)\) a nonidentity element has some power a fixed matrix distance away from the identity: this is immediate for negative determinant, and for a nonzero rotation angle use a power whose rotation angle modulo \(2\pi\) has modulus at least \(\pi/2\). A subsequence of these centred isometries converges to a nonidentity isometry preserving the limit compact body, a contradiction. Thus the previously marked trivial symmetry survives real-analytic smoothing; retaining the marks as literal spherical patches is unnecessary.

At fixed \(n\), \(C^m\)-small chart changes and the small cap fit preserve conormal values in \(L^2\) on smoothly transported calibration and observation subpatches: the finite-dimensional normalized shell eigenfunctions converge there by the transported spectral projector and boundary elliptic regularity, and the physical outer solution does so by unique real-frequency exterior solvability. Therefore the strict positive margin in (6) persists. This last argument uses the already established strict margin, not a requirement that a planar chart survive. The same fixed-index continuous dependence in any prescribed finite angular order, on the free sphere and on the true outer wall separated from the inner one, preserves the whole-wall and two-angle exponential error bounds by diagonal approximation. For (2) of the port-operator paper one may compare via small diffeomorphisms of the reference receiving regions or zero-extend the slightly changed inner field through its own material; at fixed \(n\) the latter fields converge strongly in local \(L^2\), uniformly for the unit incident class by compactness of incident Cauchy data on a smaller enclosing sphere. Choose the required approximation errors below \(1/n\) after scaling that assertion. The ordinary frequency derivative, two-quasimode pole count and real two-pressure lower bounds persist by fixed-index resolvent continuity, as in the preceding construction. On each fixed interior bridge interval one may preserve the estimate on the union of the three middle-half-radius fluid cores instead of on their full disks: the positive first transverse mode there retains a fixed fraction of its mass, by the two-ended transverse estimate in the three-room proof. Choose the analytic charts small enough to leave those cores in \(W_n\) and to preserve their physical fields in \(L^2\) on the whole short bridge. This makes the approximation independent of which fixed smaller ball is later used in that estimate.

Finally rotate and dilate to the original \(k,d\). The \(L^2\) conormal norm on a two-dimensional surface in dimension three is invariant under a common geometric dilation of a scalar Helmholtz solution, since the inverse length derivative cancels the surface \(L^2\) factor. The remainder of the physical statements transfers as before. Formula (5) and the exact projection test force a strictly different complete column at every index.
