# A pressure lower bound for exact matches of two smoothly twisted solid rings

**Status.** Author-side theorem on a connected three-dimensional construction. All boundary normal derivatives in the lower bound are those of the true sound-soft solutions for the same prescribed coefficient-one plane. The unrestricted CB problem remains OPEN and NOT_LEAN_FORMALIZED.

Let \(P,Q\subset\mathbb R^2\) be distinct bounded smooth Jordan materials with coordinates \(s=(x,z)\). Let \(M_\phi\in SO(2)\) be a fixed smooth \(2\pi\)-periodic rotation field such that the set \(\{M_\phi^T e_z\}\) contains infinitely many directions. For example, rotate by \(n\phi\) for a nonzero integer \(n\). Define the point
\[
 X_R(\phi,s)=\big((R+(M_\phi s)_x)\cos\phi,\ 
                   (R+(M_\phi s)_x)\sin\phi,\ (M_\phi s)_z\big).
\]
The swept materials \(P_R=\{X_R(\phi,s):s\in P\}\) and \(Q_R\) are single solid tori for large finite \(R\). Their compact smooth walls and complete own exteriors are connected. Indeed these coordinates are one-to-one on the bounded meridian region times the circle, with positive radial coordinate. In each fixed azimuthal half-plane the outside of the Jordan disk reaches a material-free range of heights or radii, where it joins the common far region. This also permits nonconvex connected multi-lobed meridians.

Fix \(k>0\) and \(p=e^{ikz}\), at any prescribed direction by a common rigid rotation. Write \(U_{P,R}\) for the actual total on the entire own exterior and \(q_{P,R}=\partial_\nu U_{P,R}\) for its material-outward conormal, and likewise for \(Q\). There are \(c>0,R_0<\infty\), depending only on the fixed templates, twist and \(k\), such that an exact full complex far-field match at \(R\ge R_0\) requires
\[
     \int_{\partial P_R}|q_{P,R}|\,dS+
     \int_{\partial Q_R}|q_{Q,R}|\,dS\ \ge\ c R^{3/2}.                 \tag{1}
\]
The combined area is \(O(R)\), so the mean absolute pressure derivative on the two walls grows at least as \(c'\sqrt R\). There is no assumed regularity bound in azimuth on the true densities. The lower bound is uniform in sufficiently small smooth \(C^2\) neighborhoods of these two fixed meridian templates, keeping the displayed twist and \(k\) fixed.

## A weak physical field formula

Write \(G_3(D)=e^{ikD}/(4\pi D)\) and \(G_2(\delta)=iH_0^{(1)}(k\delta)/4\). For each fixed \(y\) in the planar exterior of \(P\) and smooth real or complex periodic \(\chi\), the following quantitative formula holds:
\[
 \left|\int_0^{2\pi}\chi(\phi)
   \big[U_{P,R}(X_R(\phi,y))-u_P^{d_\phi}(y)\big]\,d\phi\right|
   \le \frac{C_{\chi,y,P}}{\sqrt R}\,
        \frac1R\int_{\partial P_R}|q_{P,R}|\,dS ,
 \qquad d_\phi=M_\phi^T e_z .                                       \tag{2}
\]
Here \(u_P^{d_\phi}\) is the actual planar sound-soft exterior total under the indicated plane. Only the original illumination is used on the three-dimensional material. The planar directions in (2) arise from its values in the turning local cross-section.

We give the kernel estimates, including for tests on the wall. Fix source variables \(\phi',s'\), receiver meridian variable \(s\), and set \(\delta=|s-s'|>0\). The variables \(s,s'\) stay in fixed bounded sets. For any smooth weight \(w(\phi,s)\) with bounded first azimuthal derivative,
\[
 \int_{-\pi}^{\pi} Rw(\phi'+a,s)
 G_3\big(|X_R(\phi'+a,s)-X_R(\phi',s')|\big)\,da
  =w(\phi',s)G_2(\delta)
       +O\left(R^{-1/2}+R^{-1}|\log\delta|\right).                    \tag{3}
\]
All constants are uniform in the source variables; \(\delta=0\) is used only after integration on a smooth receiver curve. To verify the estimate, put \(t=Ra\), \(h=\sqrt R\), and \(D_0=\sqrt{\delta^2+t^2}\). The actual squared distance is
\[
 D_R^2=|M_{\phi'+a}s-M_{\phi'}s'|^2+
   4\big(R+(M_{\phi'+a}s)_x\big)\big(R+(M_{\phi'}s')_x\big)\sin^2(a/2).
\]
On \(|t|\le h\), the error in the first term relative to \(\delta^2\) is bounded by \(C(\delta |t|/R+t^2/R^2)\). The second term differs from \(t^2\) by at most \(C(t^2/R+t^4/R^2)\). Hence \(|D_R^2-D_0^2|\le C D_0^2/R\). The kernel difference is bounded by \(C(R^{-1}+(R D_0)^{-1})\), and the error from varying \(w\) integrates to \(O(h/R)\). The resulting local error is \(O(R^{-1/2}+R^{-1}|\log\delta|)\), using \(R^{-1}\log(1+h)=O(R^{-1/2})\). The two omitted tails of the straight-line integral are \(O(1/h)\) by integration by parts with phase \(\sqrt{\delta^2+t^2}\). The complete straight-line integral of \(G_3\) is \(G_2(\delta)\), either by the outgoing fundamental solution in two dimensions or the substitution \(t=\delta\sinh u\) in the Hankel representation. [NIST DLMF §10.9](https://dlmf.nist.gov/10.9)

For \(h/R\le |a|\le\pi-c_0\), with a fixed small \(c_0>0\), \(D_R\asymp R|a|\), \(|D'_R|\ge cR\), and \(|D''_R|\le CR/|a|\), uniformly for large \(R\). In fact \((D_R^2)'=2R^2\sin a+O(R|a|+1)\) and \((D_R^2)''=O(R^2)\). The amplitude \(Rw/D_R\) and its derivative are bounded by \(C/|a|\) and \(C/a^2\). Integration by parts therefore costs at most \(C/(R(h/R))=C/h\), including the two cutoff endpoints. In a fixed neighborhood of the opposite azimuth, \(D_R/R\) converges in \(C^2\) to \(2|\sin(a/2)|\), whose second derivative has one sign bounded away from zero there. The amplitude and its first derivative are bounded. The elementary second-derivative oscillatory estimate gives \(O(R^{-1/2})\); equivalently remove a phase-derivative sublevel interval of length \(O(R^{-1/2})\) and integrate by parts on either side, using monotonicity of the derivative. This proves (3).

Write \(\nu_R\) for the complex measure on \(S^1\times\partial P\) obtained by pulling back \(q_{P,R}\,dS/R\). Its total variation is exactly the pressure integral in (2) divided by \(R\). The physical single-layer identities are
\[
 U_{P,R}=p-S_3q_{P,R}\quad\hbox{outside},\qquad S_3q_{P,R}=p
       \quad\hbox{on the wall and in the material}.
\]
For example, glue \(p\) inside to \(p-U_{P,R}\) outside. The traces agree, the exterior-minus-interior normal derivative jump is \(-q_{P,R}\), and uniqueness for the outgoing whole-space remainder gives these identities. The analogous planar identities hold.

For the selected exterior receiver \(y\), choose a smooth density \(\beta_y\) on \(\partial P\) for which
\[
        \int_{\partial P}G_2(|s-s'|)\beta_y(s)\,ds
                  =G_2(|y-s'|)\qquad(s'\in\partial P).              \tag{4}
\]
There is no exception at interior eigenfrequencies. Take \(G_2(|y-\cdot|)\) inside \(P\), and glue to the unique outgoing exterior solution with its smooth Dirichlet trace. The negative conormal jump of this continuous piecewise field gives \(\beta_y\); the whole-space outgoing identity proves (4).

Apply (3) first to the exterior observation \(s=y\), with \(w=\chi\). Its integrated scattered contribution differs from \(\int\chi(\phi')G_2(|y-s'|)\,d\nu_R(\phi',s')\) by at most \(CR^{-1/2}\|\nu_R\|\). Next integrate the exact **wall equation** against \(\chi(\phi)\beta_y(s)\,ds\,d\phi\), and apply (3) in the receiver azimuth before integrating the receiver arclength. The error is again at most \(CR^{-1/2}\|\nu_R\|\). The logarithm in (3) integrates uniformly along the smooth embedded receiver curve even when the source is on that same curve. Fubini is valid since the original diagonal singularity is surface-integrable and the exact conormal is smooth for every individual finite \(R\). By (4), the leading term is the same unknown measure integral as at the exterior receiver. The exact wall value on the other side is
\[
        \int\chi(\phi)\int_{\partial P}\beta_y(s)e^{ikd_\phi\cdot s}\,ds\,d\phi .
\]
The inner integral equals \(p_\phi(y)-u_P^{d_\phi}(y)\), where \(p_\phi(s)=e^{ikd_\phi\cdot s}\): insert the planar physical single layer for the plane on the wall, interchange the two smooth density integrals and use (4). Subtracting the two weak tests proves (2). In particular (2) uses the entire coupled physical wall source and permits arbitrary angular oscillations of that source.

## A planar discrepancy is forced

Let \(E\) be the unbounded planar common exterior of \(P,Q\). There are \(\phi_0\) and \(y\in E\) such that \(u_P^{d_{\phi_0}}(y)\ne u_Q^{d_{\phi_0}}(y)\). Otherwise the complete planar fields agree on \(E\) for infinitely many distinct plane directions. Take a nonempty bounded comparison chamber \(W\) in one own exterior with \(\bar E\) removed. Such a chamber exists on at least one side for distinct smooth regular open Jordan materials. Each of the matched complex total fields on this side vanishes on all of \(\partial W\), by its own wall condition and by continuity at the other wall from \(E\). Its restriction is in \(H^1_0(W)\), by truncating the real and imaginary quadratures at levels tending to zero and smoothing the compactly supported truncations. It is a Dirichlet eigenfunction at \(k^2\). Any finite list of these functions for distinct directions is linearly independent: a dependence would extend across the whole connected own exterior, where the corresponding finite exponential sum would be \(O(r^{-1/2})\). Its squared mean on large disks tends to the sum of the squared coefficients. This would give infinitely many independent functions in one eigenspace on the bounded chamber, contrary to compactness of the zero-extended \(H^1_0\) unit ball in \(L^2\).

Planar dependence on direction is continuous. Choose a smooth test \(\chi\) supported near \(\phi_0\) so the integral of this planar field difference at \(y\) has positive modulus \(\eta\). For sufficiently large \(R\), all the points \(X_R(\phi,y)\) are in the **unbounded** common three-dimensional exterior. Indeed first fix a bounded path in \(E\) from \(y\) to a point outside a large meridian disk containing both templates. Its image at any fixed \(\phi\) stays outside both sections; outside that disk the rotated meridian can be followed to a free upward ray without approaching the physical axis for large \(R\). Thus equality of the original three-dimensional patterns gives equal true fields at all those receivers by Rellich and continuation. Subtract the two instances of (2); this gives \(\eta\le CR^{-3/2}(\int |q_{P,R}|+\int |q_{Q,R}|)\), as asserted.

For nearby \(C^2\) templates the same witness \(y,\chi\) and path persist with positive clearance, and the limiting discrepancy is at least \(\eta/2\) by continuity of the planar exterior Dirichlet problem. The \(L^1\) norms of \(\beta_y\) and the logarithmic curve integrals used above are uniformly bounded there. For \(\beta_y\), flatten the \(C^2\) wall perturbations on a fixed enclosing annulus and use the bounded interior and exterior conormals of the solution with the fixed smooth point-source trace. More explicitly the exterior field with that trace is uniformly \(H^2\) in a fixed collar in pulled coordinates, by the bounded \(H^1\) inverse and local boundary \(H^2\) regularity; its conormal is uniformly \(L^2\) in meridian arclength and therefore \(L^1\). For the logarithm in the testing error, Cauchy–Schwarz gives uniform control from this same \(L^2\) bound and the uniform arclength \(L^2\) bound of \(1+|\log|s-s'||\). This justifies all constants needed for the uniform assertion.

The fixed untwisted meridian calculation resolves a radial return at order \(R^{-1/2}\). Here the twist already places infinitely many local directions at leading order. A sequence with divergent actual wall pressure at the rate in (1), or a configuration at one finite radius, remains possible under this theorem. [Untwisted connected rings](resume-connected-ring-return-04.md)
