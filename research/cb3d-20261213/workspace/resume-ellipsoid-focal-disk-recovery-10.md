# Exact recovery of the focal disk and both sheet sources of a triaxial ellipsoid

Let \(E\) be the solid ellipsoid of center \(c\), semiaxes \(a_1\ge a_2>a_3>0\), and principal orthonormal frame \(e_1,e_2,e_3\). At fixed \(k>0,d\in S^2\), \(F\) is its actual outgoing sound-soft far field for the coefficient-one plane \(e^{ikd\cdot x}\), using the far-field normalization \(s=e^{ikr}F(\widehat x)/(4\pi r)+O(r^{-2})\). Set \(f_i=\sqrt{a_i^2-a_3^2}\) for \(i=1,2\). Define the closed elliptical disk
\[
 \Sigma=\left\{c+X_1e_1+X_2e_2:
                 X_1^2/f_1^2+X_2^2/f_2^2\le1\right\}.
\]

**Theorem.** The convex scattering support of \(F\) is exactly \(\Sigma\). It is independent of the frequency and of the direction of the incident plane. The continued exterior scattered field has two real analytic face traces on the open disk. Its full value jump \(h\) and its full normal derivative jump \(g\) give a compactly supported surface source
\[
       -(\Delta+k^2)s=-g\,\delta_\Sigma-\partial_{e_3}(h\,\delta_\Sigma)
                                                                      \tag{1}
\]
when the continued field off \(\Sigma\) is regarded as a locally bounded function on real space. No source concentrated on the rim is needed. Both densities belong to \(L^1(\Sigma)\). The normal derivative jump \(g\) has support equal to the closed disk for every real \(d\). The value jump \(h\) has this same support when \(d\cdot e_3\ne0\) and is identically zero for \(d\cdot e_3=0\). Once the disk is read from the far field, the same datum also determines both full densities with respect to either chosen normal orientation.

For \(a_1>a_2>a_3\), this recovers the center, three principal lines and \(a_1^2-a_3^2,\ a_2^2-a_3^2\) before the confocal layer is identified. No two nonconfocal ellipsoids in the indicated class can have the same datum. The circular disk also covers the oblate endpoint \(a_1=a_2>a_3\), with its usual rotational ambiguity within the disk plane. The prolate line-focus case \(a_2=a_3\) is outside the endpoint estimate used here.

The historical C142 theorem already identifies an arbitrary ellipsoid against *all* smooth original competitors. Its complete carrying proof is Git blob **c466ae4eac3653b03fb737d5d8f8d77c54ec2354** in *history.git*, with its historical terminal mathematical record **0b29184f9599**. The new assertion is the exact source support and its densities. We use only C142 §§1–4 for the genuine angular and radial expansion, and prove the radial endpoint continuation, local trace geometry and support equality below. C012/M69 concerns the continuation of interior ellipsoidal eigenfunctions. C120 recovers a focal segment in its axial prolate setting. C136 rules out distinct layers with a focal system already fixed. None gives (1) for a positive-area triaxial focal disk.

## A regular variable at the focal disk

Work in the principal frame and put
\[
  f=f_1,\quad \alpha=(a_1^2-a_2^2)/f^2,\quad b=1-\alpha>0,\quad
  z_0=a_1/f,\quad t=\sqrt{z^2-1},\quad z=\sqrt{1+t^2},\quad q=kf .
\]
Thus \(f_2=f\sqrt b\). Ellipsoidal coordinates outside the disk are
\[
 X(t,\omega)=c+f\bigl(\sqrt{1+t^2}\,\omega_1,\sqrt{b+t^2}\,\omega_2,
                                      t\omega_3\bigr),\qquad
 t>0,\quad \omega\in S^2.                                          \tag{2}
\]
They are real analytic coordinates on \(\mathbb R^3\setminus\Sigma\), with \(t\to0\) as real points approach the disk, including its rim.

For clarity we specify the historical inputs on the full actual scattering solution. In the joint angular basis \(Y_j\), grouped with multiplicities \(2n+1\), the eigenvalues satisfy \(0\le\beta_j\le\lambda_j\), \(\lambda_j=O((n+1)^2)\). The plane coefficients \(A_j\) at the true wall obey \(|A_j|\le C B^n/n!\), and \(Y_j\) are holomorphic on the complex unit quadric with bounds \(C_K(n+1)B_K^n\) on any compact \(K\). These are C142 (2.1), (2.2), and Lemmas 2.2–2.3. The actual exterior Dirichlet solution with boundary datum \(Y_j\) is \(r_j(z)Y_j(\omega)\), where \(r_j(z_0)=1\) and
\[
 (z^2-\alpha)(z^2-1)r_j''
       +\tfrac12[(z^2-\alpha)(z^2-1)]' r_j'
       +(q^2 z^4-\lambda_j z^2+\beta_j)r_j=0 .
\]
If \(S(z)=\sqrt{z^2-\alpha}\sqrt{z^2-1}\), the real exterior estimate is \(S(z_0)|r_j'(z_0)|\le C(1+\lambda_j)\) by C142 Lemmas 3.1–3.2. In particular these are mode bounds paid on the original physical configuration. The scattered field is the sum with coefficients \(-e^{ikd\cdot c}A_j\).

Write \(\sigma_j=\sqrt{1+\lambda_j}\) and \(Y=(r_j,Sr_j'/\sigma_j)^T\), with the prime still in \(z\). On positive real \(t\) its exact system is
\[
 \frac{dY}{dt}=
 \begin{pmatrix}
 0 & \displaystyle\frac{\sigma_j}{z\sqrt{b+t^2}}\\[4pt]
 \displaystyle\frac{\lambda_j z^2-\beta_j-q^2 z^4}
      {\sigma_j z\sqrt{b+t^2}} &0
 \end{pmatrix}Y .                                                   \tag{3}
\]
The factor \(t\) from \(dz/dt=t/z\) has canceled the factor \(t\) in \(S=t\sqrt{b+t^2}\). The entries are holomorphic in a fixed complex neighborhood of the real interval \([0,\sqrt{z_0^2-1}]\). Take the usual branches of both square roots there and a thinner neighborhood containing short paths to nearby negative \(t\). The matrix norm is bounded by \(C(n+1)\). The real initial state at the physical wall is bounded by \(C(n+1)\). Integration along paths of bounded length gives \(|Y|\le C(n+1)e^{C(n+1)}\), uniformly in \(j\), throughout a smaller neighborhood including \(t=0\). Multiplicity \(2n+1\), the angular bounds and the factorial decay of \(A_j\) now give normal convergence of the entire angular sum and all its fixed-order derivatives on smaller compact subsets. Denote the resulting holomorphic function by \(\mathcal S(t,\omega)\). On \(t>0\) it is the continuation of the actual outgoing scattered field. In particular it is uniformly bounded, with bounded first coordinate derivatives, as \(t\downarrow0\) for all real \(\omega\in S^2\). This extends the \(z\)-cut estimates to the actual real endpoint on its signed \(t\) chart.

## Analytic faces and the whole support

For \(y=c+X_1e_1+X_2e_2\) in the open disk put
\[
 \nu(y)=\sqrt{1-X_1^2/f^2-X_2^2/(f^2b)},\qquad
 \omega^\pm(y)=(X_1/f,\ X_2/(f\sqrt b),\ \pm\nu(y)).
\]
At \((0,\omega^\pm(y))\) the two real analytic maps (2), using \(\omega_1,\omega_2,t\) as coordinates, have nonzero Jacobian. Their normal derivative there is \(f\omega_3^\pm\) and their two tangential scales are \(f,f\sqrt b\). Thus \(\mathcal S\) supplies two genuine local analytic extensions \(s^+,s^-\), agreeing with the exterior germ on their respective sides. Define \([v]=v^+-v^-\) for the chosen normal \(e_3\). On the whole connected open disk,
\[
 \begin{split}
 h(y)&=\mathcal S(0,\omega^+(y))-\mathcal S(0,\omega^-(y)),\\
 g(y)&=\frac{\mathcal S_t(0,\omega^+(y))+
                         \mathcal S_t(0,\omega^-(y))}{f\nu(y)} .
 \end{split}                                                        \tag{4}
\]
Both are real analytic there. The first is \(O(\nu)\) at the rim by the bounded angular derivative, and the second \(O(1/\nu)\). These weights are integrable in disk area.

We first show that \(h\) and \(g\) cannot both vanish on an open disk patch. If they did, analyticity would make them identically zero on the disk interior. The two local analytic solutions would agree across the plane by uniqueness from their identical Cauchy data. Consequently the actual scattered germ would be a single-valued bounded Helmholtz solution off the smooth closed rim curve. A smooth compact curve in three dimensions has Newtonian capacity zero. A direct removability argument uses cutoffs equal to zero near the curve, tending to one off it, with squared gradient integral tending to zero by logarithmic transverse cutoffs. For a bounded Helmholtz solution the Caccioppoli bound applied with these cutoffs and a fixed larger cutoff gives a uniform local squared-gradient bound. It defines an \(H^1_{\rm loc}\) extension (weak compactness of the cutoffs times the solution). Testing by the same cutoffs times any smooth test passes its free equation across the curve. The extension would therefore be an entire outgoing solution and hence zero. This contradicts the true wall trace \(s=-e^{ikd\cdot x}\). This reasoning proves that *no* open disk patch permits gluing of the two actual continuations.

The convex scattering support \(C_F\) is the intersection of the convex hulls of all compact sources with far field \(F\). Every neighborhood of \(C_F\) supports such a source, by the convex scattering support theorem. [Kusiak and Sylvester, *The Scattering Support*](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf)

Because the physical germ continues off \(\Sigma\), cutting it off in an arbitrarily small neighborhood of this convex disk gives an equivalent source there. Hence \(C_F\subset\Sigma\). If this inclusion were strict, some small open disk patch \(P\) would have positive planar distance from \(C_F\). A sufficiently thin neighborhood of \(C_F\) avoids the whole vertical cylinder above and below a slightly smaller such patch. Choose an equivalent compact source supported in that neighborhood. Its outgoing potential is analytic near the patch and up and down that cylinder. Rellich's lemma identifies it with the measured solution in the far exterior. Real unique continuation along the upper and lower vertical paths in the cylinder identifies it there with both canonical face germs separately, using only points off the disk up to the chosen face. Its analytic value and normal derivative give \(h=g=0\) on that patch, already excluded. This proves \(C_F=\Sigma\).

One can separate the two jumps. Reflect about the disk's affine plane and decompose both the incidence and the scattered solution into even and odd parts. Uniqueness of the exterior problems gives these same parity components of the physical scattering response. The even incident component is \(e^{ikd\cdot c}e^{ikd_T\cdot X_T}\cos(k(d\cdot e_3)X_3)\), which is nonzero on the equator of the physical ellipsoid. Its scattered response is nonzero. In (4) its value jump vanishes by evenness. The preceding analytic gluing and removability argument, applied to this component alone, forces its derivative jump to be nonzero on every open disk patch. The odd response contributes zero derivative jump. If \(d\cdot e_3\ne0\), the odd incident component has nonzero trace somewhere on the ellipsoid, since \(X_3\) takes an interval of values. Its response is nonzero and odd. Its derivative jump vanishes by parity, so its value jump must be nonzero on every open disk patch. When \(d\cdot e_3=0\) the actual field is even and \(h=0\). The statements about support use zero extension of the densities in the disk plane and density of its interior.

## Absence of a rim source and inversion of the two densities

Here are the estimates justifying (1) as an identity on real space. Near the rim put \(v=\omega_3\) and parametrize the remaining angular coordinate by \(\omega_1=\sqrt{1-v^2}\cos\varphi,\ \omega_2=\sqrt{1-v^2}\sin\varphi\). In physical coordinates the dimensionless planar defining function and the height satisfy
\[
 \rho=X_1^2/f^2+X_2^2/(f^2b)-1
           =K(\varphi)t^2-v^2-K(\varphi)t^2v^2,\quad
 X_3/f=t v,\quad K(\varphi)=\cos^2\varphi+b^{-1}\sin^2\varphi .
\]
The rim distance is comparable to \(|\rho|+|tv|\) in a fixed tubular neighborhood, since \(\rho,X_3\) have independent real gradients there. This is comparable to \(t^2+v^2\), using \((Kt^2-v^2)^2+4Kt^2v^2=(Kt^2+v^2)^2\) and \(1\le K\le b^{-1}\), absorbing the fourth-order remainder.

Let \(D(t)=\operatorname{diag}(\sqrt{1+t^2},\sqrt{b+t^2},t)\). The radial vector \(fD'(t)\omega\) is orthogonal to the angular tangents \(fD(t)\dot\omega\), since \(D'D=tI\). Its length is comparable to \(\sqrt{t^2+v^2}\) near the rim. The angular area factor relative to spherical area is \(f^2\det D\,|D^{-1}\omega|\), also comparable to \(\sqrt{t^2+v^2}\). The largest angular singular value is bounded, so both angular singular values are bounded below by a constant times \(\sqrt{t^2+v^2}\). The bounded coordinate derivatives of \(\mathcal S\) therefore give
\[
             |\nabla_x s(x)|\le C\,\operatorname{dist}(x,\partial\Sigma)^{-1/2}
\]
off the cut near the rim. Excise a tube of radius \(\epsilon\) around that curve when integrating by parts on both sides of the disk. Its boundary area is \(O(\epsilon)\); the gradient flux and the bounded value term on the tube tend to zero. The face terms tend to their full integrals by the two integrable bounds after (4). With the global function defined by its bounded off-cut values, the resulting distribution is
\((\Delta+k^2)s=g\,\delta_\Sigma+\partial_{e_3}(h\,\delta_\Sigma)\). Since \((\Delta+k^2)\Phi^+=-\delta_0\), its outgoing source is exactly (1).

Choose a unit normal \(n\) to the recovered disk and center the transverse plane coordinates at its recovered \(c\). Take \(n\) in the definitions of upper/lower jump and derivative. For \(\xi\in n^\perp,\ |\xi|<k\), let \(\gamma=\sqrt{k^2-|\xi|^2}\), \(\omega_\pm=(\xi\pm\gamma n)/k\), and \(F_\pm=e^{ik\omega_\pm\cdot c}F(\omega_\pm)\). The real far-field restriction of (1) gives, for the two-dimensional Fourier transforms with kernel \(e^{-i\xi\cdot(y-c)}\),
\[
  F_\pm=-\widehat g(\xi)\mp i\gamma\widehat h(\xi),\qquad
  \widehat g(\xi)=-\tfrac12(F_++F_-),\qquad
  \widehat h(\xi)=-\frac{F_+-F_-}{2i\gamma}.                       \tag{5}
\]
Both transforms are entire in two complex variables by compact support. Their values on the open real frequency disk determine them everywhere, and Fourier inversion determines the densities. Formula (5) is an exact-data uniqueness and reconstruction statement.

The disk itself can be read from the support function
\[
  h_{C_F}(n)=\limsup_{T\to\infty}T^{-1}
        \log\left\|F\!\left((\sqrt{k^2+T^2}\,e+iTn)/k\right)
                                      \right\|_{L^2(e\in S^1(n^\perp))},
\]
as in [the measured half-space continuation formula](exact-convex-source-faces-nonanalytic-wall.md). In the strictly triaxial case the center and axes of this disk give the complete confocal family explicitly. The actual wall is the unique member on which the continued field plus the stipulated plane vanishes identically, by the historical complete confocal-layer exclusion. Thus identification *within ellipsoids* can proceed through the measured focus before selecting a layer. The result concerns real data at one fixed frequency and does not assume that an arbitrary smooth competitor is ellipsoidal. The original unrestricted two-obstacle problem remains **OPEN / NOT_LEAN_FORMALIZED**.
