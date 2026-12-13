# Simultaneous complete sound-soft walls for a single plane and the limit of axial return without the remote array

## Statement

For each finite \(N\ge1\), each prescribed \(k>0\) and each \(d\in S^2\), there are \(N\) separated centers on a common line parallel to \(d\), and around the \(j\)-th center two strictly nested smooth ball-like solids \(\overline A_j\subset B_j\). There is also a finite array \(C\) of separated concentric-axis solid tori outside all the central windows. The closures of the \(B_j\)'s are pairwise disjoint. The single true physical total field for the unit plane and obstacle \(C\cup\bigcup_j A_j\) has zero trace on every one of the \(2N\) central complete walls and on every remote torus. In particular all \(2^N\) hard configurations
\[
             C\ \cup\ \bigcup_{j=1}^N D_j,\qquad D_j\in\{A_j,B_j\},
                                                                            \tag{1}
\]
have exactly the same single-plane complex far field for **every** observation direction. All body components and all distances are finite, and each union has connected own exterior. Its material is disconnected. The central spacings may be required to exceed any specified lower bound. Each central shell can have full Dirichlet multiplicity exactly two at \(k^2\), using the separated spectral construction of [the two-dimensional reference eigenspace](./resume-arbitrary-angular-functionals-23.md).

There is a different conclusion if one removes the remote tori and tries to obtain the C095-mixed local loads from the other separated, bounded-strength, coaxial central modules themselves. The number of modules can then be unbounded without closing their local analytic distance to the seed. At separation \(D\), all contributions except the two counterpropagating local plane waves are \(O(D^{-2})\) in a fixed central analytic coefficient norm, uniformly in the finite number of modules. Precise hypotheses and the positive seed gap are given below.

## Proof

Normalize to \(k=1,d=e_3\) for the C095 section. For fixed small \(t>0\) its compact cylinder parameter \(\lambda=(u,\chi)\) has a target \(q_\lambda\) in a fixed finite regular span plus a plane. Inside a fixed local analytic ball about that target, its selected outputs are inner/outer complete sphere deformations, two real coefficients \(c\), and the actual outgoing field \(w\) exterior to the inner component. Both walls carry zero trace for \(g+c\cdot Q+w\). The two controls \(Q\) are finite regular zonal modes. On the two boundary circles in \(\lambda\) the controls at the unperturbed targets have positive margins and different windings. Uniform small perturbation of \(g\) leaves each boundary map away from zero. These are the local section and winding of frozen C095 blob \(\mathtt{aad2488611d5e0b451474284eecbd49bc3db2687}\), Modules J, K, and II with the archived J1 correction. Use either the original affine targets or the finite spectral perturbation of the linked proof. Work in identical local coordinates at the different centers, with a common analytic coefficient space \(X_L\) and a common closed radius \(\rho>0\) sufficiently small for these bounds. All central outputs have fixed real size bounds, separated from their own fixed enclosing spheres, and their outgoing Cauchy norms there are uniformly bounded. For the perturbed target choose \(\rho\) small enough also to retain the gaps in nonzero azimuth.

**Independent axial illumination on disjoint balls.** Fix centers \(z_jd\) with disjoint closed balls \(\overline B_s(z_jd)\), where \(s>L\) and \(j_l(ks)\ne0\) for every \(l\); such radii omit at most countably many values. In \(X_L\) a zonal regular field has coefficients \(a_l\) in the basis \((2l+1)!!\,k^{-l}j_l(kr)P_l(\mu)\) and norm \(\sum|a_l|L^l\). For fields regular near \(\overline B_s\), this norm is bounded by \(C\|u(s\,\cdot\,)\|_{L^2(S^2)}\). Indeed the radial factors are \(s^l(1+O(l^{-1}))\) and the zonal angular normalization costs only a polynomial in \(l\). The same observation applies with a slightly larger coefficient weight when \(s\) is chosen larger still.

The restrictions of finite sums of the global latitude beams
\[
        V_\mu(x)=\frac1{2\pi}\int_0^{2\pi}
             e^{ik(\sqrt{1-\mu^2}\cos\phi,\sqrt{1-\mu^2}\sin\phi,\mu)\cdot x}\,d\phi,
                    \qquad -1<\mu<1 ,
\]
are dense in the product of the \(N\) zonal local coefficient spaces. To prove this, any continuous dual annihilator acts on entire tuples via a sum of \(N\) zonal \(L^2\) densities on those \(s\)-spheres. For each individual functional this is the trace inequality and Hahn–Banach on the trace space, followed by orthogonal rotation averaging. Equivalently, the traces of the finite regular modes already span all finite zonal harmonic sums. The outgoing single-layer potential of the resulting densities has zero far field: its amplitude at a direction is the dual applied to the corresponding negative plane, which equals its azimuthal average because all the spheres and densities have the same axis. The endpoint directions follow by continuity. Rellich continuation gives zero outside all balls, whose common exterior is connected. The single layer is continuous across each sphere and the entire interior Dirichlet problem in each ball is nonresonant by the choice of \(s\). Hence it is zero in every ball. The jump of its normal derivative gives zero densities everywhere, and applying the dual again to finite local modes shows the original annihilator vanishes on the whole product. This proves density.

For a compact tuple of targets in a **fixed finite-dimensional** family, choose global beam approximations to a basis of this family, with any prescribed positive errors. Combining them gives a single finite set of latitudes with bounded continuous weights realizing the tuple up to uniform error, with no discontinuous choice over the product of parameter cylinders. Apply this to the translated local tuples \(q_{\lambda_j}(x-z_jd)-p(x)\); the fixed global plane is present only once in the physical experiment.

**Finite geometry and mutual feedback.** Choose first \(N,t,\rho\) and the local norm radii. Place the centers at equally spaced positions \(z_j=jD\) with \(D\) large compared with the central windows. For all allowed input tuples the other central contributions obey
\[
   \Big\|\sum_{\ell\ne j}(w_\ell+H_\ell)\Big\|_{X_L(j)}
       \le \frac{C}{D}\sum_{m=1}^{N-1}\frac{2}{m},
       \qquad H_\ell(x)=c_\ell\cdot Q_{\lambda_\ell}(x-z_\ell d).       \tag{2}
\]
For \(w_\ell\) the representation on its fixed local enclosing sphere gives \(O(|z_j-z_\ell|^{-1})\) on a slightly larger real ball about the receiving center from uniformly bounded physical Cauchy data. For \(H_\ell\) this follows from the finite regular spherical Bessel expansions at real infinity, with uniform control coefficients. The local trace inequality gives (2), also with a fixed larger coefficient weight if desired. Take \(D\) so this bound is below \(\rho/4\) and the stated spacing lower bound holds. This choice precedes the torus synthesis.

Apply the product approximation above to the chosen centers. Module III of the frozen proof physically implements the finite latitude list on a single complex compact large enough to contain all their enlarged real balls. It uses ordinary Dirichlet scattering of the one unit plane on one finite common torus array \(C_{\boldsymbol\lambda}\), with parameters continuous on the product of compact cylinders. Thus its physical background totals \(U_C[p]\) differ from every \(q_{\lambda_j}\) by less than \(\rho/4\) in the respective analytic norm. The same finite array may be chosen to satisfy
\[
  \Big\|S_C\Big[\sum_{\ell=1}^N(w_\ell+H_\ell)\Big]\Big\|_{X_L(j)}
                               <\rho/4                                                \tag{3}
\]
uniformly in parameters and allowed input corrections. Indeed the centered sum of outgoing fields is zonal about the same global axis and is outgoing outside one fixed ball containing all central components. Its Cauchy data on a single such sphere are bounded by a finite constant depending on \(N,D\) via the individual enclosing-sphere representations. The original Module III axisymmetric torus estimate makes its scattered return on any fixed larger calibration compact arbitrarily small. Each \(H_\ell\) is an entire translated finite combination of regular modes with ordinary \(O(1/R)\) values on these distant real tori. The true torus inverse in Module III gives the same small return for these finitely many extra traces. They need not be outgoing. Distances may depend on \(N,D\), the chosen beams and tolerance, but are then fixed finite distances.

Write each input as \(g_j=q_{\lambda_j}+v_j\) in its local coordinates. Set
\[
 T_j(\boldsymbol v,\boldsymbol\lambda)=
     U_C[p]-q_{\lambda_j}
       +\sum_{\ell\ne j}(w_\ell+H_\ell)
       +S_C\Big[\sum_\ell(w_\ell+H_\ell)\Big]                            \tag{4}
\]
on the \(j\)-th local window. The sum omits the self outgoing and self control only in the direct term. This maps the product of closed \(\rho\)-balls strictly inside itself. It is continuous because the local selected geometry, controls, outgoing Cauchy data, and physical torus solution operators are continuous in the indicated inputs. Its image has compact closure in the product of \(X_L\)'s. For this last assertion take uniform bounds on fixed slightly larger real balls: cross fields and the torus outputs have them by the same estimates, the targets form a finite-dimensional compact family, and the trace inequality at radius \(s>L'>L\) then bounds the larger coefficient norms \(X_{L'}\). Weighted sequence truncation is compact from \(X_{L'}\) to \(X_L\). The uniform bound on the larger balls does not require that the full **inputs** \(v_j\) extend to them.

**All complete walls at one physical root.** In each central input space let \(P_m\) truncate after harmonic order \(m\). On the product of the finite-dimensional balls and parameter cylinders consider the map
\[
        \big(\boldsymbol v-P_m\boldsymbol T(\boldsymbol v,\boldsymbol\lambda),
               (c_j(v_j,\lambda_j))_{j=1}^N\big).
\]
Here \(c_j(v_j,\lambda_j)\) is shorthand for the local section evaluated at \(q_{\lambda_j}+v_j\). Along the homotopy replacing \(P_mT\) by \(\tau P_mT\) and \(c_j(v_j,\lambda_j)\) by \(c_j(\tau v_j,\lambda_j)\), \(0\le\tau\le1\), a \(v_j\)-boundary cannot be a zero by strict ball containment and contractivity of the truncations. On any cylinder boundary its respective control is nonzero by the choice of \(\rho\). At \(\tau=0\) the first factor is the identity; the degree of the other factors is the product of the \(N\) nonzero winding differences. Each parameter cylinder is viewed as a planar annulus. The product-degree rule follows by small regular-value perturbations of the individual planar maps and the block-diagonal derivatives. Hence the full degree is nonzero, giving an exact finite-dimensional zero. Compactness of the image in (4) makes \(P_mT-T\to0\) uniformly. Passing through a subsequence using compactness of the cylinder product gives a fixed point of (4) with all \(2N\) real controls exactly zero.

At this root the globally defined total in the fluid exterior to \(C\cup\bigcup A_j\) is
\[
                 p+\sum_j w_j+S_C\Big[p+\sum_jw_j\Big].
\]
It is the fixed unit plane plus an outgoing field. It is zero on every remote torus by the exact exterior response, and on each local window it equals \(g_j+w_j\), so is zero on both complete walls there. Its restriction is the true Dirichlet total for every configuration (1) by uniqueness; all these exteriors are connected since the separated ball-like modules and solid tori leave a connected common fluid. The choices are pairwise different by strict nesting at the index where they differ. With the spectral modification all nonzonal levels stay away from the target energy on the local input neighborhoods. At the physical root the total and its conjugate yield two independent shell eigenfunctions on each shell by continuation in the original connected smallest exterior to their opposite limiting planes. Thus the multiplicity is exactly two there. Scaling by \(y=kO^T x\), \(Oe_3=d\), gives all the claimed statements at the prescribed \(k,d\).

**Why an axial line of bounded-strength modules cannot itself furnish the missing seed loads.** This calculation needs no torus or equality assumption. Let \(z_jd\) be any finite set of centers on the axis of the fixed unit plane, with spacing at least \(D\). Suppose each donor contributes an actual outgoing Helmholtz field \(w_j\) outside a fixed-radius ball about its center, with Cauchy norm at most \(M\) on a common-radius local enclosing sphere. Assume these fields are zonal, so the local norm stated above applies; the same estimate on larger real calibration balls holds without symmetry. At any recipient \(j\), if the incident load from all other donors is
\[
                       g_j=p+\sum_{\ell\ne j}w_\ell ,
\]
then in its centered coordinates
\[
   \operatorname{dist}_{X_L}\big(g_j,\operatorname{span}_{\mathbb C}
                     \{e^{ikd\cdot x},e^{-ikd\cdot x}\}\big)
                         \le C_{L,k}M D^{-2}                              \tag{5}
\]
for \(D\) larger than a fixed multiple of the window and enclosing radii. The constant also depends on the fixed enclosing radius.

Indeed if \(r=|z_j-z_\ell|\) and \(\sigma=\operatorname{sign}(z_j-z_\ell)\), the separated fixed-sphere Green formula gives, uniformly on the receiver's enlarged fixed real ball in coordinates \(x\),
\[
 w_\ell(z_jd+x)=
      \frac{e^{ikr}}{4\pi r}F_\ell(\sigma d)
                        e^{ik\sigma d\cdot x}+O_{L,k}(M r^{-2}).
\]
Here \(F_\ell\) uses coordinates centered at its own donor. The corresponding source-normal derivatives have the same expansion with their leading factors differentiated before integration. This follows from the uniform expansion of \(|r\sigma d+x-y|=r+\sigma d\cdot(x-y)+O(r^{-1})\) for the fixed receiver and source windows, including bounded derivatives in \(y\) to pair the trace data. Sorting the donors separately on each side gives \(\sum_{\ell\ne j}|z_j-z_\ell|^{-2}\le 2D^{-2}\sum_{m\ge1}m^{-2}\). Thus the full remainder sums independently of \(N\), and the coefficient norm follows from the trace estimate. The leading terms may be large when \(N\) grows but span only the indicated two planes.

The original spherical seed inputs \(q_{0,\lambda}\) lie in the nonzero fixed degree-zero-plus-three regular-mode family and have a uniform positive distance from the span of those two planes in \(X_L\). Indeed an element of the plane span has even coefficients proportional to the sum of its two multipliers and odd coefficients proportional to their difference, with nonzero radial normalizations at every harmonic order. Finite angular support forces both multipliers zero. The seed family is compact, contains no zero field, and the plane span is closed. The same positive gap, reduced by a fixed factor, holds in a sufficiently small uniform seed neighborhood. Formula (5) thus rules out filling all such local input windows by this pure-plane axial donor array alone for large \(D\) and uniformly bounded \(M\), regardless of its number of modules. It does not rule out fields with increasing local amplitudes or a different spatial arrangement. The exact finite arrays in (1) use the separate remote tori; the original connected-material problem remains open.
