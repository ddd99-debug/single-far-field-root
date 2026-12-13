# Exclusion of passive focal collapse at every frequency near each prolate spheroid

Fix positive reference semiaxes \(a_1^*\ge a_2^*=a_3^*>0\). There is a neighborhood of this triple such that for every ellipsoid in it with \(a_1\ge a_2>a_3>0\), every \(k>0\) and every real unit plane direction tangent to its focal disk, the actual focal-face data violate the pointwise condition
\[
                    \overline w\,g\in[0,\infty)
                      \quad\hbox{on the entire open focal disk}.       \tag{1}
\]
Here \(w\) is the continued total trace and \(g\) is its upper-minus-lower normal-derivative jump in the convention \((\Delta+k^2)U=g\,\delta_P\). Thus none of the previously possible finite set of passive focal-collapse frequencies is present in this neighborhood. The reference includes a sphere and every eccentricity of a prolate spheroid. The conclusion concerns nondegenerate disks of nearby genuine triaxial or oblate ellipsoids, with a uniform choice of neighborhood before \(k,d\). Translations and rotations do not affect the result. [Pointwise focal-collapse equivalence](./resume-passive-focal-collapse-exact-test-11.md)

The proof gives two other conclusions. The high-frequency argument excludes any passive planar source on a fixed compact subset of the material interior of a bounded smooth original obstacle from having that obstacle's entire physical far-field column, uniformly over all incident directions at sufficiently high frequency. It allows smooth convergence of both walls in local charts and Hausdorff control of the planar supports as stated below. For two genuine strictly nested original sound-soft obstacles, the same wall test forces superpolynomial growth of the inner conormal on every high-frequency matching sequence with such geometric control. In particular a fixed nontrapping inner obstacle excludes every such sequence of varying outer walls.

## A bound for the planar forcing

Take the screen plane \(P=\mathbb R^2\times\{0\}\) and a compactly supported density \(g\in H^{-1/2}(\mathbb R^2)\). Write \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), \(U=p-\Phi_k*(g\delta_P)\), \(p(x)=e^{ikd\cdot x}\), and \(w=U|_P\). It suffices here to have the integrated inequality
\[
            \operatorname{Re}\langle \bar g,w\rangle\ge0,\qquad
            \operatorname{Im}\langle \bar g,w\rangle=0                 \tag{2}
\]
in the compact Sobolev pairing. The pointwise focal hypothesis implies (2) because \(w\) is bounded and \(g\) integrable on the disk. The focal field and density are the actual ones. Their representation on all of the outer ellipsoid follows from the jump formula. [Focal-disk source identification](./resume-ellipsoid-focal-disk-recovery-10.md)

With the planar Fourier transform \(\hat u(\zeta)=\int e^{-i\zeta\cdot y}u(y)\,dy\), put
\[
 D_k(g)=\frac1{(2\pi)^2}\int\frac{|\hat g(\zeta)|^2}
                                  {2\sqrt{|k^2-|\zeta|^2|}}\,d\zeta,\qquad
 J_k(H)=\frac2{(2\pi)^2}\int\sqrt{|k^2-|\zeta|^2|}\,
                                      |\hat H(\zeta)|^2\,d\zeta .
\]
For a compact smooth test \(H\), \(|\langle g,H\rangle|\le D_k(g)^{1/2}J_k(H)^{1/2}\), for the usual sesquilinear pairing or its bilinear version with the test conjugated (the weight is even). For any real compact smooth \(\chi=1\) near \(\operatorname{supp}g\), the plane trace \(p_P\) satisfies
\[
                         D_k(g)\le 2 J_k(\chi p_P).                    \tag{3}
\]
Indeed the outgoing planar single-layer symbol is \(i/(2\sqrt{k^2-|\zeta|^2})\) on the propagating disk and \(1/(2\sqrt{|\zeta|^2-k^2})\) off it. The real and imaginary parts of its energy are the two nonnegative summands of \(D_k\). By (2) their sum is at most \(\sqrt2|\langle\bar g,p_P\rangle|\). Weighted Cauchy–Schwarz then gives (3), including the case of zero energy. Compact support controls the integrable frequency-circle singularity, and the assumed \(H^{-1/2}\) regularity controls infinity. This is the Fourier calculation of the passive grazing bound, without restricting the direction in (3). [Energy and planar Fourier representation](./resume-passive-grazing-high-frequency-11.md)

Two bounds will be used. For \(k\le K\), \(J_k(H)\le C_K\|H\|_{H^{1/2}}^2\). For fixed \(\chi\) and arbitrary \(k,d\), \(J_k(\chi p_P)\le C_\chi(1+k)\), since \(\sqrt{|k^2-|\zeta|^2|}\le k+|\zeta|\) and the Fourier shift is at most \(k\).

## A wall test at high frequency

Let \(k_j\to\infty,\ d_j\to d\), and let a fixed compact set \(K_0\) lie strictly inside a fixed smooth bounded material \(A\). Choose \(n\perp d\). A maximizer \(x_0\) of \(n\cdot x\) on \(\bar A\) has smooth tangent plane orthogonal to \(n\), and every point of \(K_0\) lies strictly on its inner side. Thus, with \(T=T_{x_0}\partial A\),
\[
          \pi_T\!\left(\frac{x_0-y}{|x_0-y|}-d\right)\ne0
                                 \quad\text{for every }y\in K_0.        \tag{4}
\]
Indeed \(d\in T\) is a unit vector, so equality would require \((x_0-y)/|x_0-y|=d\), putting \(y\) in that supporting plane. No convexity or curvature hypothesis is required here.

Take a fixed local parametrization \(x=X(u)\) about \(x_0\), \(u\in\mathbb R^2\). Suppose the actual outer walls have charts \(X_j\to X\) smoothly there. For \(u\) in a sufficiently small compact chart patch and all \(y\) in a fixed neighborhood of \(K_0\), the gradient in \(u\) of \(\phi_j=|X_j(u)-y|-d_j\cdot X_j(u)\) is uniformly bounded below by (4) and compactness. All fixed derivatives of the phase and of the reciprocal distance are bounded. Choose \(\alpha\in C_c^\infty\) supported inside that patch, with \(\int\alpha(u)\,du=1\). For a compact smooth cutoff \(\chi_0(y)=1\) near \(K_0\), supported in the indicated neighborhood, put
\[
        H_j(y)=\chi_0(y)\int\alpha(u)
                   \frac{\exp(ik_j\phi_j(u,y))}{4\pi|X_j(u)-y|}\,du .
                                                                    \tag{5}
\]
For every pair of integers \(m,M\ge0\), \(\|H_j\|_{C^m}\le C_{m,M}k_j^{-M}\). Each \(y\) derivative costs at most a fixed power of \(k_j\). Integrate by parts in \(u\) using \(\nabla_u\phi_j\cdot\nabla_u/(ik_j|\nabla_u\phi_j|^2)\), as often as needed. The amplitude is compactly supported in the parameter chart, and all resulting coefficients are bounded uniformly. Equation (5) may be defined for real three-dimensional \(y\) and then restricted to \(P\).

If \(g_j\) are supported in successively smaller neighborhoods of \(K_0\cap P\), their outgoing single layers cannot equal \(p_j\) on the complete chart \(X_j\) for all large \(j\) under (2). Otherwise, multiplying the equality by \(\alpha(u)e^{-ik_j d_j\cdot X_j(u)}\) and integrating in \(u\) gives \(\langle g_j,H_j\rangle_{\rm bilinear}=1\). But (3) with a fixed planar cutoff gives \(D_{k_j}(g_j)=O(1+k_j)\), whereas \(J_{k_j}(H_j|_P)\) decays faster than any inverse power by (5). This is a contradiction. For a fixed smooth outer obstacle, a fixed interior planar compact and arbitrary incidence, an unbounded sequence of counterexamples would supply a convergent subsequence of directions. Its far-field equality implies the wall equality just used, by Rellich and continuation in the exterior of the outer obstacle. This proves the stated high-frequency exclusion.

## Every frequency near a segment or point focus

If the neighborhood assertion failed, align the principal frames and centers and take ellipsoids \(E_j\) with semiaxes converging to the fixed triple, tangent \(d_j\to d\) after extraction, and \(k_j>0\) satisfying (1). The planes of their disks may be taken to be \(P\). In these coordinates the disks \(\Sigma_j\) converge in Hausdorff distance to \(K_0\), the fixed focal line segment of the limiting prolate spheroid, or to its center for a limiting ball. This lies strictly inside the limiting smooth material. The genuine jump densities have support in \(\Sigma_j\), satisfy (2), and their single layers equal the incident plane on \(\partial E_j\). The outer charts converge smoothly. An unbounded \(k_j\) subsequence is excluded by (4)–(5).

It remains to consider \(k_j\le K\), including \(k_j\downarrow0\). There are real functions \(\chi_m\in C_c^\infty(P)\), equal to one in a planar neighborhood of \(K_0\), with \(\|\chi_m\|_{H^{1/2}(P)}\to0\). A compact point or line segment has zero three-dimensional Newtonian capacity; logarithmic transverse cutoffs give this explicitly for a segment. Localize capacitary tests to a fixed ball and truncate smoothly to be one near the compact set. Their \(H^1(\mathbb R^3)\) norms tend to zero by the Sobolev inequality, and their restrictions to the plane tend to zero in \(H^{1/2}(P)\) by the flat trace theorem. The functions are smooth before restriction. By diagonal choice there are \(m(j)\to\infty\) with \(\chi_{m(j)}=1\) near the whole \(\Sigma_j\). Modulation by \(e^{ik_j(d_j)_T\cdot y}\) is uniformly bounded on \(H^{1/2}\) for \(k_j\le K\). Equation (3) gives \(D_{k_j}(g_j)\to0\).

At the upper shortest-axis pole \(x_j=c+a_{3,j}e_3\) of the actual wall, the distance to \(P\) stays positive. For a fixed compact planar cutoff \(\chi=1\) near all disks, the functions \(\chi(y)\Phi_{k_j}(x_j-y)\) have uniformly bounded \(H^{1/2}\) norms. Thus the absolute values of the single layers at these wall points tend to zero by the \(D_k,J_k\) pairing. The Dirichlet condition requires these same absolute values to equal \(|p_j(x_j)|=1\), a contradiction. This rules out the bounded-frequency subsequence and proves the neighborhood assertion. Nontangent incidence already has a nonzero value jump, which also excludes actual passive focal collapse. The present proof eliminates the tangential residual set in the stated neighborhoods, without testing a finite list of frequencies numerically.

## True nested sound-soft bodies

The wall test does not require a planar support for \(\chi_0\) or a passive bound in order to give a lower estimate. Suppose \(B_j\Subset A_j\) are original smooth materials with exactly equal data for \(k_j\to\infty,d_j\to d\). Assume that \(\bar B_j\) are eventually contained in each neighborhood of a fixed compact \(K_0\Subset A\), and \(\partial A_j\) has the smoothly convergent exposed charts above at the chosen support of \(A\). On \(\partial A_j\) the actual \(B_j\) total vanishes, since the whole outer wall is reached in its own exterior from infinity. Its actual scattered field is \(\Phi_{k_j}*\sigma_j\), \(\sigma_j=-\partial_{\nu_{B_j}}U_{B_j}\,dS\) in the material-outward convention. Equation (5) therefore gives \(|\langle\sigma_j,H_j\rangle|=1\). For each fixed \(s>1/2\) this smooth surface density belongs to \(H^{-s}(\mathbb R^3)\) for each \(j\), and for every \(M>0\) it satisfies
\[
                        \|\sigma_j\|_{H^{-s}(\mathbb R^3)}
                                   \ge c_{s,M}k_j^M                     \tag{6}
\]
eventually, because the compactly supported \(H_j\) have opposite Sobolev norms \(O_{s,M}(k_j^{-M})\). The fixed constants use the wall charts and support clearance. They impose no regularity bound on the varying inner walls.

For a fixed smooth nontrapping inner material \(B\), its physical conormal instead has \(L^2(\partial B)\) norm \(O_B(1+k)\) for the unit planes uniformly in \(d\). The sharp exterior Dirichlet-to-Neumann estimate for the outgoing scattered field bounds its \(L^2\) normal derivative by the \(k\)-weighted \(H^1(\partial B)\) norm of its actual boundary value \(-p\), which is \(O_B(1+k)\). The incident derivative itself satisfies the same bound. The fixed trace theorem gives a polynomial bound for \(\sigma\) in every \(H^{-s},s>1/2\). Thus this fixed inner body has no exact high-frequency matches among any family of enclosing outer walls with the above smooth limiting chart and compact inclusion, uniformly in the direction. An a priori polynomial conormal bound suffices in place of nontrapping. General trapping geometries and the arbitrary-intermediate-frequency focal case away from the stated semiaxis neighborhoods remain open. [Baskin, Spence and Wunsch, Theorem 1.4](https://arxiv.org/abs/1504.01037)
