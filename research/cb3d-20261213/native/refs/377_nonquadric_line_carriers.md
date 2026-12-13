# Nonquadratic analytic obstacles with a real analytic line-source density and no distinct real continuation germs

Fix a real unit vector \(e\), a center \(c\), a focal length \(f>0\), and a prolate level \(\xi_0>1\). Put \(\Sigma=[c-fe,c+fe]\) and use the prolate coordinates
\[
 X(\xi,\omega)=c+f\big(\sqrt{\xi^2-1}(\omega-\mu e)+\xi\mu e\big),\qquad
 \mu=e\cdot\omega,\quad \xi>1.
\]
Prescribe \(k>0\) and one of the coefficient-one axial planes \(p(x)=\exp(\pm ik e\cdot x)\). There exist finite \(S>0\) and \(\varepsilon>0\) with the following property. Take any zonal \(h(\omega)=h_0(e\cdot\omega)\), real on the unit sphere, holomorphic and bounded by \(\varepsilon\) on \(\{\omega\cdot\omega=1,\ |\operatorname{Im}\omega|<S\}\). The sound-soft solid with wall \(\xi=\xi_0+h(\omega)\) has a genuine scattered far field admitting the exact outgoing representation
\[
   s(x)=\int_{-f}^{f}\frac{e^{ik|x-c-le|}}{4\pi|x-c-le|}\,g(l)\,dl,
                           \qquad x\in\mathbb R^3\setminus\Sigma,       \tag{1}
\]
where \(g\) is a nonidentically-zero complex-valued real analytic function on a neighborhood of the closed interval \([-f,f]\). Both the scattering support, defined by intersection of filled equivalent distributional supports, and its convex counterpart are exactly \(\Sigma\). No two continuations of the measured germ along real tubes from infinity can give distinct function germs at a real middle point. The finite analytic width and allowed amplitude may be taken uniformly for \(k\) in a compact positive band and either sign of this axial plane.

This statement includes strictly convex nonquadratic real analytic solids arbitrarily close to each reference and, on varying the references, data arbitrarily close to the true column of any ball in ordinary \(C^\infty(S^2)\). The exact prolate classification C140–C141 has no restriction to nearby models; the additional assertion here is the actual full segment density for the perturbed physical columns. The narrower known hypothesis of an entire line density of finite exponential type would force the realizing wall to be an exact prolate spheroid. Thus the densities for the nonquadratic examples below cannot extend to entire functions of finite exponential type. [Finite-exponential-type classification](./entire-line-density-prolate-spectral-threshold.md)

## Inward propagation in the zero azimuthal mode

Fix an outer leaf \(\xi=B>\xi_0\) and put \(\tau=\operatorname{arcosh}\xi\), \(\tau_B=\operatorname{arcosh}B\), \(q=kf\). The shape and real incident plane are both invariant under rotations about the axis. Exterior uniqueness therefore confines their true total and scattered fields to azimuthal mode zero. In this mode the real prolate equation is
\[
 U_{\tau\tau}+\coth\tau\,U_\tau+\Delta_{S^2}U+
                              q^2(\cosh^2\tau-\mu^2)U=0 .              \tag{2}
\]
It holds also for the true scattered part. Take the complete orthonormal zonal eigenbasis \(\Phi_\ell\) of \(-\Delta_{S^2}+q^2\mu^2\) for standard sphere area measure \(d\omega\) of total mass \(4\pi\), with eigenvalues \(\lambda_\ell=\ell(\ell+1)+O(q^2)\) by min–max on zonal functions. Set \(\nu_\ell=\sqrt{1+\lambda_\ell}=\ell+O(1)\), uniformly on the band.

For each prescribed finite \(T>0\), a finite analytic shape width \(S=S(T)\) and a positive allowable norm give actual scattered trace coefficients \(a_\ell\) at \(B\) obeying
\[
                         \sum_{\ell\ge0}e^{2T\ell}(1+\ell)|a_\ell|^2\le C_T .
                                                                    \tag{3}
\]
This is the full fixed-domain angular weighted outgoing inverse in the prolate forward proof, applied before inward propagation; it keeps the physical total-field load and then subtracts the prescribed incident trace. Its fixed outer and inner leaves and angular graph are exactly those above. The index in the zonal block is the ordinary zonal spectral index (bounded low reassignments are immaterial). If \(k\) varies within a compact positive band, use the whole-block estimate (6) and the fixed bounded physical inverse from the all-directions proof; one may equivalently change its positive graph variable \(t=\sqrt{\xi^2-1}\) to \(\xi\) on the fixed annulus. Smallness on a slightly larger angular tube controls the coordinate change and one angular derivative. [Prolate weighted forward proof, §§3–6](./pharos/facts/536348d713ad1b11.md), [uniform compact-band implementation](./resume-prolate-all-directions-small-core-14.md)

Write \(R_\ell(\tau)\) for the outgoing radial mode normalized to one at \(\tau_B\). By the physical exterior conormal bound on this fixed leaf, \(|R_\ell'(\tau_B)|\le C(1+\ell)\), as follows by pairing its Dirichlet-to-Neumann image with unit \(\Phi_\ell\), whose squared \(H^{1/2}\) norm is \(O(1+\ell)\). Equation (2) gives the exact first-order system for \(w_\ell=(\nu_\ell R_\ell,R_\ell')\) with matrix
\[
       \begin{pmatrix}0&\nu_\ell\\ \nu_\ell&0\end{pmatrix}
       +\begin{pmatrix}0&0\\ -(1+q^2\cosh^2\tau)/\nu_\ell&-\coth\tau\end{pmatrix}.
\]
On \(0<\tau\le\tau_B\) its norm is bounded by \(\nu_\ell+C+\coth\tau\). Backward Grönwall and the initial estimates yield
\[
 |R_\ell(\tau)|+\nu_\ell^{-1}|R_\ell'(\tau)|
       \le C\,\frac{\sinh\tau_B}{\sinh\tau}\,
                         \exp\big(\nu_\ell(\tau_B-\tau)\big).          \tag{4}
\]
Here the angular exponential cost stays below a fixed finite value even as \(\tau\downarrow0\). The remaining factor \(1/\sinh\tau\) has no dependence on \(\ell\).

On a fixed small complex angular neighborhood of the real sphere the eigenfunctions have bounds \(C(1+\ell)^C e^{C_1\ell}\), uniformly on the band. This follows from the complete degree-two potential estimates and complex spherical-harmonic addition formula of C142 §2, or the prolate basis estimates in the cited forward proof. Choose \(T>\tau_B+C_1+2\) in (3). Equations (3)–(4) and angular Cauchy estimates give local convergence, with every fixed derivative on \(0<\tau\le\tau_B\), of \(\sum_\ell a_\ell R_\ell\Phi_\ell\). Higher local radial derivatives follow from (2) on compact positive subintervals. This is a homogeneous Helmholtz solution, equal to the actual scattered field by the genuine Cauchy data at \(B\); attach the true distant exterior there. The real coordinate map is a diffeomorphism off \(\Sigma\), hence this is one single-valued real analytic \(s\) on the entire segment complement.

More precisely, (3)–(4) give \(|\sinh\tau\,\partial_\tau s|\le C\) *uniformly* down to \(\tau=0\) on a fixed angular complex neighborhood. Integrating in \(\tau\) improves the field bound to \(C(1+|\log\tau|)\), with the same bound for angular derivatives on a smaller neighborhood. The divergence form of (2) reads
\[
 \partial_\tau(\sinh\tau\,s_\tau)
            =-\sinh\tau\,[\Delta_{S^2}s+q^2(\cosh^2\tau-\mu^2)s].
\]
The right side is \(O(\tau(1+|\log\tau|))\) there. Thus there is a holomorphic angular limit
\[
               G(\omega)=\lim_{\tau\downarrow0}\sinh\tau\,s_\tau(\tau,\omega)
\]
with uniform error \(O(\tau^2(1+|\log\tau|))\). On the real sphere it is zonal, \(G(\omega)=G_0(\mu)\). The scalar \(G_0\) is analytic through both endpoints: at a pole the analytic meridian restriction is an even function of meridian angle by a half-turn about the symmetry axis. Its Taylor series is analytic in the squared angle, and \(1-\cos\theta\) has a locally invertible analytic series in that squared angle. Away from the poles an ordinary analytic meridian chart gives the assertion.

## The exact physical source

The continued \(s\) is locally integrable through the segment. The prolate volume element is \(f^3(\xi^2-\mu^2)\sinh\tau\,d\tau\,d\omega\); this and the logarithmic bound include both focal endpoints. For a smooth compactly supported test \(\varphi\), apply Green's identity outside the leaf \(\tau=h>0\). On that inner boundary the normal points toward the segment, and
\[
                    dS\,\partial_{\nu_{\rm ext}}
                                =-f\sinh h\,d\omega\,\partial_\tau .
\]
This follows from the prolate metric, or the radial coefficient \(f(\xi^2-1)\partial_\xi=f\sinh\tau\,\partial_\tau\) in the weak form. Also \(\partial_\tau(\varphi\circ X)\) stays bounded uniformly at the two endpoints. Letting \(h\downarrow0\), the term with \(s\sinh h\,\partial_\tau\varphi\) vanishes, and the other boundary term gives
\[
 \langle-(\Delta+k^2)s,\varphi\rangle
    =-f\int_{S^2}G_0(\mu)\,\varphi(c+f\mu e)\,d\omega
    =\int_{-f}^f g(l)\varphi(c+le)\,dl,\qquad g(l)=-2\pi G_0(l/f).
                                                                    \tag{5}
\]
In particular no independent endpoint distribution has been discarded. The integral in (1) has the same global distributional Helmholtz source and is outgoing. Their difference is an entire outgoing solution by elliptic regularity, hence zero. If \(g\) were identically zero then \(s\) would be identically zero, contradicting the actual wall trace of the unit plane. Its analyticity now gives support equal to the full closed segment.

For any equivalent compact distribution supported on \(K\), let \(O\) denote the unbounded component of \(\mathbb R^3\setminus K\). The equivalent outgoing solution is analytic throughout \(O\). The set \(O\setminus\Sigma\) is path connected: perturb compact polygonal paths in the open set \(O\) off the straight segment. The solution therefore agrees there with (1) by its far field. If \(x\in O\cap\Sigma\), equality almost everywhere in a small ball about \(x\) and local integrability would force (5) to vanish on that ball, contradicting full segment support. Hence \(\Sigma\subset\mathbb R^3\setminus O=\operatorname{fill}(K)\) for every equivalent compact carrier. Since \(\operatorname{fill}(K)\subset\operatorname{conv}(K)\) and (5) is itself supported on \(\Sigma\), the claimed two support intersections follow.

## The obstruction to distinct real germs

If a measured total extends single-valuedly to \(\mathbb R^3\setminus\Sigma\), any other analytic continuation from infinity on a connected real tube equals it throughout that tube minus \(\Sigma\). Indeed removal of a line segment does not disconnect any connected open three-dimensional set. At a common real point of two continuation tubes outside \(\Sigma\) their germs consequently agree. At a common point on \(\Sigma\), the two analytic functions on a small ball would already agree on its dense open part outside \(\Sigma\), hence on the whole ball. The same argument works for any closed exceptional set whose removal leaves each connected open tube connected and dense. Thus the [two-ended different-germ test](./resume-two-ended-analytic-path-count-12.md) cannot hold for these data, even if one tries to put the middle point on some putative removable part of the segment.

For explicit nonquadratic examples take \(h_0(\mu)=\epsilon\mu^2\) with small nonzero real \(\epsilon\). The resulting symmetric strictly convex wall, if quadratic, would be a centered spheroid of revolution about the axis. A meridian equation \(A r_\perp^2+B z^2=C\), \(A,B>0\), would require, in centered coordinates,
\[
 (\xi_0+\epsilon\mu^2)^2\,[A+(B-A)\mu^2]-A(1-\mu^2)=C/f^2 .
\]
The degree-six coefficient forces \(A=B\), after which the degree-four coefficient is \(A\epsilon^2\ne0\). The claim of strict convexity is ensured by the \(C^2\) smallness of this fixed polynomial deformation of a strictly convex reference. Finally, fix a sphere and let prolate references with the same long-axis direction tend smoothly to it as \(f\downarrow0\). For each member choose a nonzero amplitude small enough for the fixed-frequency theorem and for its additional physical deformation to tend to zero in every \(C^m\) by a diagonal choice. The genuine scattered far fields then converge smoothly to the sphere column by the ordinary forward Dirichlet inverse. Hence the obstruction to distinct real germs occurs for actual nonquadratic shape data arbitrarily close to the ball as well.
