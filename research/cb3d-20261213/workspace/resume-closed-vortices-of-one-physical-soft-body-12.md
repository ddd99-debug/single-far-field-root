# Closed regular vortices in the true exterior field of one sound-soft body

For every \(k>0,\ d\in S^2\) and every positive integer \(N\), there is a bounded smooth sound-soft obstacle with connected material, connected boundary of genus zero, and connected exterior whose true total field for \(e^{ikd\cdot x}\) has at least \(N\) disjoint compact regular vortex curves. Each indicated curve is isotopic in a small solid torus to its central circle. The real differential of the total field has rank two along it and its phase has winding number of absolute value one on a small meridian. Thus a closed vortex core is compatible with the actual original illumination, exterior radiation and a single connected physical wall.

There is a related obstruction to promoting nearly real spherical zeros to new complete walls. Given an integer \(m\ge2\), actual smooth one-component obstacles can have fields arbitrarily small on \(m-1\) whole spheres of radii \(j\pi/k,\ 1\leq j<m\), all lying in their own fluid. In a fixed thin annulus about each such sphere their real zero set is a single regular graph; on this graph their imaginary part takes both signs. Consequently each such annulus contains no complete compact embedded complex zero wall. Any of the vortices or spheres here belongs to the fluid of one actual field. No second equal-data obstacle is constructed.

## The charged vortex at a Morse factor

If two real Helmholtz phases have a real-analytic common factor with nondegenerate quadratic term \(Q=x^TAx\), and the two cofactors vanish with linearly independent real linear terms \(L_j=w_j\cdot x\), then \(QL_j\) is harmonic. Thus
\[
 (2A+{\rm tr}(A)I)w_j=0,\qquad j=1,2.
\]
The eigenvalues of \(A\) must be \(a,a,-4a\) with \(a\ne0\). The two cofactors have a regular common zero curve tangent to the simple eigendirection. In principal coordinates this forces exactly the aperture \(\rho^2=4z^2\) treated in the two preceding notes. The computation requires no rotational symmetry. If the entire wall germ is rotationally symmetric, the true exterior exclusion of the second note applies. The existence theorem below bears on nonsymmetric attempts to close the vortex curve within the original geometry. [Exact compact Morse transition](./resume-two-phase-morse-unfolding-12.md) and [true-field obstruction for the circular germ](./resume-physical-morse-symmetry-exclusion-12.md)

## A positive spherical surface reaction

Rescale and rotate to \(k=1,\ d=e_3\). For \(S=m\pi\) consider the unique scattering field \(U_\eta\) of the positive surface reaction \(\eta\,dS_x\) on the sphere \(r=S\), with the same unit incident plane and with \(\eta>0\). The trace is continuous and \(\partial_r U^+-\partial_r U^-=\eta U|_{r=S}\). For the homogeneous outgoing equation, imaginary flux gives zero in the exterior. Its zero trace and this jump give zero interior Cauchy data, so uniqueness holds also at interior Dirichlet eigenvalues. The enclosing-ball variational form with outgoing exterior Dirichlet-to-Neumann condition is Fredholm by the nonnegative reaction and the usual Gårding estimate. Write \(j_l,y_l,h_l=j_l+iy_l\) for spherical Bessel and outgoing Hankel functions, and \(\mu=z/r\). Inside the sphere its regular expansion is
\[
 U_\eta(r,\mu)=\sum_{l=0}^\infty(2l+1)i^l C_l(\eta)j_l(r)P_l(\mu),
 \qquad C_l(\eta)=\frac{1}{1+i\eta S^2j_l(S)h_l(S)} .                 \tag{1}
\]
Indeed match exterior \(j_l+a_lh_l\) to interior \(C_lj_l\), using \(j_lh_l'-j_l'h_l=i/S^2\). At \(S=m\pi\), \(j_0(S)=0\) and \(C_0=1\). For \(l\ge1\), \(j_l(S)\ne0\). At a multiple of \(\pi\), \(j_1(S)=-\cos(S)/S\), and the three-term recurrence starting at \(j_0=0\) gives \(j_l(S)=\cos(S)\) times a nonzero rational polynomial in \(1/S\) of degree \(l\) with nonzero leading coefficient. Transcendence of \(\pi\) excludes its vanishing.

On every compact interior annulus, in every fixed \(C^q\) norm,
\[
 \eta(U_\eta-j_0(r))\longrightarrow
 V(r,\mu)=\sum_{l\ge1}
       \frac{(2l+1)i^l j_l(r)P_l(\mu)}
            {iS^2j_l(S)h_l(S)} .                                    \tag{2}
\]
For large \(l\), \(j_l(S)>0,\ y_l(S)<0,\ y_{l-1}(S)<0\), by their fixed-argument leading terms. The adjacent-order Wronskian and recurrence imply
\[
 \frac1{S^2j_l(S)|y_l(S)|}
 =\frac{y_{l+1}(S)}{y_l(S)}-\frac{j_{l+1}(S)}{j_l(S)}
 <\frac{2l+1}{S}.
\]
The real part of the denominator in (1) is \(1+\eta S^2j_l(S)|y_l(S)|\) for these degrees. This supplies a polynomial bound on \(\eta |C_l(\eta)|\), uniformly as \(\eta\to\infty\). The finitely many other degrees have nonzero limiting denominators after division by \(\eta\). The regular spherical Bessel series at bounded radius has factorial decay overcoming every polynomial derivative factor. This proves (2), for instance by first estimating on a slightly larger interior annulus and applying interior elliptic estimates.

At \(r_j=j\pi,\ 1\leq j<m\), the function \(\operatorname{Im}V(r_j,\mu)\) has mean zero and is nonzero. Its degree-one Legendre coefficient has imaginary part
\[
 \frac{-3j_1(r_j)y_1(S)}
           {S^2j_1(S)\big(j_1(S)^2+y_1(S)^2\big)}\ne0,
\]
since \(j_1(r_j)=-\cos(r_j)/r_j,\ y_1(S)=-\cos(S)/S^2\). The mean-zero nonzero real-analytic function takes both signs at interior angles. The radial root \(j_0(r_j)=0\) is simple. For all large finite \(\eta\) the entire real zero set in a sufficiently thin fixed annulus around \(r_j\) is a radial graph \(r=r_{j,\eta}(\mu)\), converging in \(C^1\) to \(r_j\). This follows from monotonicity in the radial variable and opposite signs at its two ends, uniformly on the sphere. By (2), \(\eta\operatorname{Im} U_\eta(r_{j,\eta}(\mu),\mu)\) converges in \(C^1\) to \(\operatorname{Im}V(r_j,\mu)\), since the zeroth partial wave is exactly real. Each perturbed graph therefore retains both signs. A compact boundaryless smooth surface contained in the graph would fill it by equality of dimensions and compactness, which the two signs preclude.

## A certified transverse ring

Take \(m=2,\ S=2\pi,\ r_1=\pi\). The entirely rational outward-rounded computation attached to this note proves that \(B(\mu)=\operatorname{Im}V(\pi,\mu)\) satisfies
\[
 B(-31/100)>0.03,\quad B(-29/100)<-0.02,\qquad
 B'(\mu)<-3 \quad(-31/100\leq\mu\leq-29/100).
 \tag{3}
\]
The code uses Machin's formula for \(\pi\) with alternating rational remainders, the three-term Bessel recurrences at \(\pi,2\pi\) and the Legendre polynomial and derivative recurrences. All inequalities are checked with rational arithmetic; the printed floating-point numbers only display the results. For degrees \(l\ge25\), the alternating series gives \(j_l(2\pi)>0\) and \(0<j_l(\pi)\leq\pi^l/(2l+1)!!\). The program verifies \(y_{24}(2\pi)<0,\ y_{25}/y_{24}>1\), so the recurrence keeps both signs negative and their adjacent ratio greater than one at all subsequent degrees. The Wronskian bound above, \(|P_l|\leq1\) and \(|P_l'|\leq l^2\) bound the sum of function and derivative tails by
\[
 \sum_{l\ge25}\frac{(2l+1)^2(1+l^2)}{2\pi}
               \frac{\pi^l}{(2l+1)!!}<10^{-12}.
\]
The ratio of consecutive majorants is at most \(1/8\), as checked in the code. The computed endpoint intervals lie inside \((0.04033,0.04034)\) and \((-0.02839,-0.02837)\), and the whole derivative interval is contained in \((-3.611,-3.261)\). [Executable rational certificate](./resume-physical-vortex-shell-cert-12.py)

By (2) and (3), for each sufficiently large finite \(\eta\) there is a simple real root of \(\operatorname{Im}U_\eta(r_{1,\eta}(\mu),\mu)\) in this interval. The normal radial derivative of its real part is nonzero. Rotation of the meridian root gives a compact circle on which the total field has real rank two. A small fixed tubular neighborhood of this circle is parametrized by the angle around it and the two normal coordinates. The derivative in the latter two is invertible uniformly. Every sufficiently \(C^1\)-close field there has one nearby smooth closed zero curve, by uniform parametric implicit inversion on the compact circle. Its meridian phase degree is \(+1\) or \(-1\).

## Realization by original one-component obstacles

For a fixed *finite* \(\eta\), the positive finite surface measure on the sphere is a Kato measure: the integral of the Newtonian kernel over a spherical cap inside a radius-\(h\) ball is \(O(\eta h)\) uniformly. Dal Maso and Malusa's perforated-domain construction assigns one disjoint ball of the appropriate relative capacity to each active mesh cube in a fixed enclosing ball. For the measure in (1) their zero-boundary Laplace solutions converge to the solutions with the prescribed surface reaction. The centers and radii remain in a shrinking neighborhood of the sphere. [Dal Maso and Malusa, *Approximation of relaxed Dirichlet problems by boundary value problems in perforated domains*, Definition 1.7 and Theorem 2.5](https://arxiv.org/pdf/funct-an/9303004)

For clarity, the surface encloses a cavity at a Dirichlet resonance, so uniqueness of the homogeneous finite-reaction transmission problem is needed when passing to the outgoing Helmholtz limit. Work on an enclosing ball with its exact outgoing Dirichlet-to-Neumann condition. The array solutions extended by zero have uniformly bounded \(H^1\) norm. Otherwise normalize an unbounded sequence by that norm. The incident outer forcing then tends to zero. Weak \(H^1\) compactness and strong \(L^2\) compactness hold on the enclosing ball. For a cutoff \(\chi=1\) near the array and zero near the outer sphere, the zero-boundary Laplace problem for \(\chi U_h\) has loads
\[
 k^2\chi U_h-2\nabla\chi\cdot\nabla U_h-(\Delta\chi)U_h .
\]
They converge strongly in \(H^{-1}\) by compactness of \(L^2\hookrightarrow H^{-1}\) and weak \(H^1\) convergence. Uniform energy bounds for the zero-boundary Laplace inverses and the cited convergence for fixed loads identify the limit with the finite surface-reaction equation. Away from the sphere the free equation passes directly and the outer boundary condition is homogeneous outgoing. The zero exterior gives zero inner trace and inner conormal by the finite jump, hence the normalized limit is zero even in the enclosed ball. The uniform outgoing Gårding inequality then contradicts normalization. Applying the same identification with the unscaled incident forcing proves convergence to \(U_\eta\), smoothly on each compact set disjoint from the reaction sphere by interior elliptic regularity.

For each finite array join its balls along an embedded tree of smooth arcs lying in a thin neighborhood of the reaction sphere. Smooth arbitrarily thin tubular connections at the junctions. A regular neighborhood of this tree and balls is a connected smooth genus-zero solid with connected exterior. As the tubes shrink for this fixed array, the Dirichlet spaces converge to the array spaces in the Mosco sense. One inclusion follows from containment of the balls; recovery uses smooth functions supported off the balls followed by logarithmic cutoffs at the arcs, which have zero Newtonian capacity in three dimensions. Outgoing uniqueness and compactness again give convergence of the true fields in \(C^1\) on the chosen interior annuli. This two-stage argument uses the permeable *finite* surface reaction before any limit of its strength. [Fixed-array smooth connection proof](./physical-connected-finite-angular-interpolation.md)

Choose the strength first, the mesh second, and the tube width last. The \(C^1\)-stable transverse circle persists for genuine obstacles. For the claim on the \(m-1\) shells, take \(\eta\) sufficiently large for the required smallness on the exact spheres and sign margins on the real zero graphs. Perturbation sufficiently small in \(C^1\) preserves radial monotonicity, both end signs, and the two nonzero imaginary signs on each graph. The actual real zero graph may depend on azimuth. This proves the announced exclusion of any compact complex zero surface contained in these annuli.

Finally, for a prescribed \(N\), take \(N\) translated copies of the fixed \(m=2\) finite-reaction sphere with centers far apart. Each isolated incident field in its own centered coordinates acquires only a constant phase. The off-diagonal single-layer maps between different reaction spheres have operator norm \(O(1/L)\) on \(L^2\) of the spheres, for separation at least \(L\), since the outgoing kernel is bounded by \(C/L\) there. The individual trace equation on each sphere is \(w+\eta S^+w=p\); its inverse on \(L^2\) is bounded by compactness of the single layer and the homogeneous uniqueness just proved. Thus a Neumann series for the coupled finite block system gives trace convergence at each sphere to its isolated solution as \(L\to\infty\). The resulting fields converge in \(C^1\) on the chosen interior vortex tubes, since the remote kernels and their first spatial derivatives there are \(O(1/L)\) as well. With \(N\) fixed, choose a sufficiently large finite separation; all \(N\) rings persist. Approximate the union of these finite positive surface measures by ball arrays as above. Uniqueness across all the spheres follows by the zero exterior and the individual finite jumps. Join the whole array by thin trees, using extra exterior arcs between the separated configurations and avoiding every chosen interior tube. The resulting one-component smooth obstacle has the claimed \(N\) compact regular vortex curves. Scaling the geometry and rotating the incidence give every prescribed \(k,d\).
