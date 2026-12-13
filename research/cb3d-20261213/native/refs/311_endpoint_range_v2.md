# Solving finite real compatibility conditions at a pure-plane endpoint by axial translation

## Statement

Assume a strictly nested pair of the original sound-soft materials \(A\Subset B\) matches the single prescribed \(p=e^{ikd\cdot x}\) in ordinary free space. Let \(T(\mu)\) be the trace on \(\partial B\) of the actual inner total for the uniform probability average of planes on the latitude \(\omega\cdot d=\mu\), \(-1\le\mu\le1\). Thus \(T(1)=0\). Fix any nonzero smooth zonal angular density \(h(\mu)\) which is nonzero on a dense subset of the interval, for example the historical C095 regular seed of degrees zero and three. Let \(R(s)\) be the corresponding outer-wall trace when this regular incidence is translated axially by \(sd\), and the plane phase is removed. These are the true traces for ordinary translated regular Helmholtz incidences.

For every continuous real linear observation \(\ell\) of the trace, the scalar \(\ell R(s)\) either vanishes for all \(s\) or takes both signs. In the latter case a finite axial translation makes it zero. For any finite list of observations, the origin belongs to the relative interior of the convex hull of their vector of values. Consequently a finite positive convex combination of translated copies of this same regular seed simultaneously solves all these linear real conditions. The available convex combinations contain a neighborhood of zero in the actual span of the response vectors.

If \(A,B\) are axisymmetric about the fixed propagation axis, the axial Dirichlet shell multiplicity is two, and the observations are real \(L^2\) functionals **on the space of axisymmetric traces** annihilating all axisymmetric shape derivatives, there is precisely one dimension of functionals for which **all** translations give zero. It is the shell-flux functional \(\Im\int_{\partial B}\bar q_B f\), with \(q_B=\partial_{\nu_B}U_A[p]\). Hence every independent finite set of such functionals modulo this flux sees a full-dimensional neighborhood, including a non-flux axial \(L^2\) cokernel line if present at the pure endpoint. If the observations are instead represented by arbitrary full-wall densities \(\eta\), write \(\Pi\eta\) for their rotational averages. The full-wall densities annihilating all axisymmetric shape variations and all translations are precisely \(\ker\Pi\oplus\mathbb R\,i q_B\); the finite-dimensional full-rank criterion uses independence of their averages modulo that flux line.

This supplies the finite range calculation at a putative pure endpoint identified in [the translation derivative](./resume-pure-endpoint-translation-14-v2.md). The hypothesis of a pure match is used in the exact equation \(T(1)=0\). The result gives neither existence of that endpoint nor uniform solvability of the remaining infinite wall equations along a branch from the known mixed seed. The original problem remains **OPEN / NOT_LEAN_FORMALIZED**.

## Proof

### Sign of one physical trace observation

Choose coordinates with \(d=e_3\), write \(z=x\cdot d\), \(\rho=|x-zd|\), and use the probability average on a latitude. Its incident field is
\[
 V_\mu(x)=e^{ik\mu z}J_0(k\rho\sqrt{1-\mu^2}).
\]
The even power series for \(J_0\) shows that \(V_\mu\) is entire in \(\mu\) in every smooth norm on a fixed compact spatial set. Solving the inner exterior scattering problem and taking its trace on the separated outer wall are bounded linear operations in the necessary boundary and compact-region norms. Thus \(\mu\mapsto T(\mu)\) is smooth, and even entire, as a \(C^j(\partial B)\)-valued function for each fixed \(j\). The same proof works in any chosen norm in which these direct maps act continuously on this entire angular family. Translation gives exactly
\[
 R(s)=\int_{-1}^1 h(\mu)e^{iks(\mu-1)}T(\mu)\,d\mu .                 \tag{1}
\]
The factor from sphere area can be absorbed into \(h\). No reflected plane or field from another scatterer is used.

Given a continuous real functional \(\ell\), put \(\Lambda(f)=\ell(f)-i\ell(if)\). This gives a complex-linear functional with real part \(\ell\). Set \(a(\mu)=h(\mu)\Lambda(T(\mu))\). The pure boundary equality gives \(a(1)=0\). We have
\[
 g(s)=\ell R(s)=\Re\int_{-1}^1 a(\mu)e^{iks(\mu-1)}\,d\mu .          \tag{2}
\]
If \(a\) is nonzero then \(g\) is nonzero. In fact the complex integral has \(s\)-Fourier support in \([-2k,0]\) with an absolutely continuous density. If its real part vanished, it would equal minus its complex conjugate; its Fourier support would also lie in \([0,2k]\), forcing a density supported at one point to vanish.

If \(a(-1)\ne0\), integration by parts twice gives the leading term \(-a(-1)e^{-2iks}/(iks)\) before taking the real part, with remainder \(O(s^{-2})\). Thus \(g\) takes positive and negative values for arbitrarily large positive \(s\). If \(a(-1)=0\), both endpoint values vanish, so \(g(s)=O((1+|s|)^{-2})\). The \(s\)-Fourier density of the complex integral in (2), extended by zero outside \([-2k,0]\), is continuous at zero with value zero. Fourier inversion, or an approximate identity there, gives \(\int_{\mathbb R}g(s)\,ds=0\). Since \(g\) is continuous, integrable and nonzero, it again takes both signs. In either case the intermediate value theorem gives an exact finite root.

For observations \(\ell_1,\ldots,\ell_n\), write \(G(s)=(\ell_1R(s),\ldots,\ell_nR(s))\) and \(E=\operatorname{span}_{\mathbb R}\{G(s):s\in\mathbb R\}\). Every nonzero real functional on \(E\) has both signs on this set by (2). Thus zero is in the interior relative to \(E\) of its convex hull. Indeed a point outside the closure or on its relative boundary admits a weak separating hyperplane through zero, while the interior of a finite-dimensional convex set equals the interior of its closure when taken in its affine hull. The assertion is immediate if \(E=0\).

This uses only finitely many source positions for any prescribed finite list of observations. Choose a real basis of \(E\). A small cross-polytope about zero in this basis lies in the convex hull. Express its finitely many vertices by finite convex combinations of the \(G(s)\), and collect the finitely many positions. Their convex hull contains a neighborhood of zero. After merging coincident positions, zero has a representation with all weights positive: assign small equal positive weights to all points and use the neighborhood to correct the resulting small vector with the remaining total weight. Vary these weights in the sum-zero hyperplane using a linear right inverse of the resulting finite affine map. On a small neighborhood all remain positive, and the vector of observations is exactly the prescribed vector. The resultant regular angular density is nonzero. A finite positive sum of the distinct exponentials \(e^{iks_j(\mu-1)}\) takes value one at \(\mu=1\) and is entire in \(\mu\); multiplication by \(h\), nonzero densely, cannot annihilate it identically.

### The axial trace dual and the full-wall rotational average

Assume the stated axisymmetry and multiplicity. Let \(U=U_A[p]\) on the shell \(\Omega=B\setminus\bar A\) and \(q_R=\partial_{\nu_R}U\) for \(R=A,B\), with normals pointing from the material into its exterior. Write \(P\) for the true outgoing Dirichlet propagation from the inner wall to the outer one. At the matched configuration the physical full outer-trace variation for real normal velocities \(b_A,b_B\) has the form
\[
                       L(b_A,b_B)=q_B b_B-P(q_A b_A).                    \tag{3}
\]
Use the real pairing \(\ell_\eta(f)=\Re\int_{\partial B} f\,\bar\eta\,dS\) with zonal \(\eta\in L^2(\partial B;\mathbb C)\). The complexification defined above is \(\Lambda_\eta(f)=\int f\bar\eta\). Suppose \(\ell_\eta L=0\) for all smooth real axial velocities. For an arbitrary full-wall density \(\xi\), integration of a rotation-invariant trace against \(\bar\xi\) is integration against \(\overline{\Pi\xi}\), by invariance of surface area and averaging. Both (3) on axial velocities and all of (1) are rotation invariant, so the proof below applies to \(\eta=\Pi\xi\).

If \(\ell_\eta R(s)=0\) for every \(s\), the one-sided Fourier argument gives \(a(\mu)\equiv0\). Since \(h\) is nonzero densely, \(\Lambda_\eta(T(\mu))=0\) on the whole interval. With \(p_\omega(x)=e^{ik\omega\cdot x}\), the function
\[
 K_\eta(\omega)=\int_{\partial B}U_A[p_\omega](y)\bar\eta(y)\,dS_y
\]
is zonal by rotational covariance of the body and the density. Its latitude average is \(\Lambda_\eta(T(\mu))\), hence \(K_\eta\equiv0\) pointwise.

To identify \(\eta\), form
\[
 w(x)=\int_{\partial B}G_A^+(x,y)\bar\eta(y)\,dS_y,
\]
where \(G_A^+\) is the outgoing exterior Green function with homogeneous Dirichlet boundary on \(A\). Its FF4 at \(\theta\) is \(K_\eta(-\theta)\). One direct derivation starts with \(G_A^+(x,y)=\Phi^+(x-y)\) plus the outgoing correction with trace \(-\Phi^+(\cdot-y)\) on \(\partial A\). Green's bilinear identity for two Green functions with distinct poles, integrated over a truncated exterior with small balls excised, gives symmetry in the two arguments: the inner wall contributes zero, the outgoing-outgoing outer Wronskian tends to zero, and the small-sphere terms give the two values. For a source at \(x=r\theta\), \(4\pi r e^{-ikr}\Phi^+(\cdot-x)\) converges on compact sets, in every smooth norm, to \(p_{-\theta}\). Continuity of the outgoing Dirichlet correction then gives \(4\pi r e^{-ikr}G_A^+(x,y)\to U_A[p_{-\theta}](y)\) uniformly on \(\partial B\). This proves the formula for \(w\).

By Rellich, \(w=0\) outside \(B\). Its interior trace on \(\partial B\) is zero by continuity of the weak single-layer trace, and \(w=0\) on \(\partial A\). Thus \(e=\bar w|_\Omega\) belongs to the axial shell eigenspace. The usual single-layer derivative jump is \(\partial_{\nu_B}w^+-\partial_{\nu_B}w^-=-\bar\eta\), so \(\partial_{\nu_B}e=\eta\). The jump also follows by testing \((\Delta+k^2)w=-\bar\eta\,dS_{\partial B}\) across the smooth surface. The \(L^2\) density defines an \(H^1_{\rm loc}\) layer and the reflected part of \(G_A^+\) is smooth there.

The shell functions \(U,\bar U\) are independent: any relation extends to the exterior of \(A\), where its two leading terms are opposite planes and its remaining terms decay. By multiplicity two, \(e=cU+b\bar U\), hence \(\eta=cq_B+b\bar q_B\). Taking \(b_A=0\) in (3) gives \(\Re(\bar\eta q_B)=0\) on \(\partial B\); initially it holds against zonal tests, which suffice for these zonal quantities. On a connected patch where \(q_B\ne0\), \(q_B/\bar q_B\) is nonconstant. If its phase were constant there, a real rotated quadrature of the total would have both zero Dirichlet and zero Neumann data on the patch. Real Cauchy uniqueness and continuation would contradict the independent opposite leading planes. There is such a patch by the same Cauchy uniqueness for the nonzero total. Hence the values of this ratio contain infinitely many points of the unit circle. The equation \(\Re(\bar c+\bar b\,q_B/\bar q_B)=0\) forces \(b=0,\ \Re c=0\). This proves \(\eta=i C q_B\) for real \(C\).

Conversely this one-dimensional family annihilates every physical shape derivative and every incoming trace. Green's identity with \(\bar U\) in the shell gives
\[
 \int_{\partial B} Pf\,\bar q_B\,dS=\int_{\partial A} f\,\bar q_A\,dS,\qquad
 \int_{\partial B} U_A[J]\,\bar q_B\,dS=0
\]
for an outgoing inner Dirichlet solution with boundary value \(f\) in the first identity and any physical inner total with entire incidence \(J\) in the second. Taking the imaginary part in (3) leaves real multiples of \(|q_A|^2,|q_B|^2\), so gives zero. Thus the axial-dual invisible space is \(\mathbb R\,i q_B\), and the full-wall invisible space is \(\{\xi:\Pi\xi\in\mathbb R\,i q_B\}=\ker\Pi\oplus\mathbb R\,i q_B\), as real spaces of representing densities. In particular all nonzonal angular Fourier sectors are invisible on these axial tests. For full-wall observations annihilating the axial shape range, the span of the \(n\) responses is \(\mathbb R^n\) precisely when \(\Pi\xi_1,\ldots,\Pi\xi_n\) are real-linearly independent modulo \(\mathbb R\,i q_B\). Indeed a linear dependence of response coordinates is exactly a combination of the densities in the invisible space.

### Consequence for a nonlinear reduction

Suppose, additionally, that a center-fixed construction about a putative pure root solves its infinite equations and yields a continuous residual in a finite-dimensional space \(E\) for the perturbation \(p+\epsilon\sum w_jJ_{s_j}\), where \(J_s=e^{-iks}Hh(\cdot+sd)\). Suppose its residual, on the positive weight ball above, is uniformly \(\epsilon\sum w_jG(s_j)+o(\epsilon)\) and the response span equals \(E\). In the coordinates from that ball the leading map is \(\epsilon x\). On a fixed small sphere its straight homotopy to the actual residual avoids zero for sufficiently small nonzero \(\epsilon\). Brouwer degree therefore supplies positive weights at which the **entire** residual is zero. There is a separate sufficient condition for a nonlinear root using just one translated seed. Choose finite \(s_-<s_+\) with \(g(s_-)g(s_+)<0\). Suppose the infinite equations admit a physical reduction for every single translated input \(p+\epsilon J_s\) on that interval, the resulting scalar residual \(F_\epsilon(s)\) is continuous in \(s\), and at these **two endpoints** it satisfies \(F_\epsilon(s_\pm)=\epsilon g(s_\pm)+o(|\epsilon|)\) as \(\epsilon\to0\). Then for each sufficiently small nonzero \(\epsilon\) the two actual endpoint residuals have opposite signs, and the intermediate value theorem yields a genuine zero on the interval. For instance the two endpoint estimates follow if this single-translation reduction is differentiable in \(\epsilon\) there with the stated leading derivatives. The positive-weight-ball estimates used for Brouwer degree above do not by themselves give either endpoint estimate.

The sign result is unconditional under the single matched-pair hypothesis. To run this local argument as a global continuation from the independent C095 seed would require a branch or a degree domain connecting the two regions, maintained geometric regularity, and control of all infinite-dimensional equations and their actual cokernel topology. In particular an arbitrary continuous functional on the dual of an analytic wall space need not admit the \(L^2\) representation used in the second part.
