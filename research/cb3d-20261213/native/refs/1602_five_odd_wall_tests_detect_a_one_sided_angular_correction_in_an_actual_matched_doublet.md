# Detecting a smooth return supported in one hemisphere with five odd polynomial wall tests

## Statement

Fix \(k>0\) and two strictly nested original smooth three-dimensional Dirichlet bodies \(\bar A\subset B\), with connected materials, whole smooth one-sided walls and own exteriors. On \(W=B\setminus\bar A\) let \(\phi_1,\phi_2\) span a two-dimensional real plane of shell Dirichlet eigenfunctions at \(k^2\). The plane may be the whole eigenspace. Suppose it is spanned by the independent real and imaginary parts of a true common total \(U=H_\alpha+s\) of both bodies for a finite angular measure \(\alpha\). The outgoing \(s\) has nonzero FF4 column \(F\), with factor \(e^{ikr}/(4\pi r)\). The absolutely continuous part of \(\alpha\) is \(h\,d\sigma\), with \(h\in C^\infty(S^2)\) nonzero and supported in one closed hemisphere. Its remaining singular measure is arbitrary. In particular this allows the unit atom and any nonzero smooth return occupying only the forward hemisphere.

Form on either complete wall the following real symmetric matrices for real odd polynomials on the sphere, using the solid-to-fluid normal of that wall:
\[
 C(R)_{ij}=\frac1{2i}\int_\Gamma[(\partial_\nu\phi_i)R(D)\phi_j+
                     (\partial_\nu\phi_j)R(D)\phi_i]\,dS,\qquad D=\nabla/(ik).
\]
There is a finite degree \(N\) such that almost every five odd real test polynomials \(R_1,\ldots,R_5\) of degree at most \(N\) have the property below. Outside a semialgebraic subset of lower dimension in the fivefold product of the real polynomial space, there exist **no** unit direction \(e\) and nonreal projective coefficient line \([z]\in\mathbb{CP}^1\setminus\mathbb{RP}^1\) solving
\[
 z^t\left[C(R_\ell)-R_\ell(e)\sum_{j=1}^3e_j C(\theta_j)\right]z=0,\qquad
                      1\le\ell\le5 .                                                   \tag{1}
\]
The three first-order matrices are shared by all five tests. Every pure-plane total in the specified two-mode space would have to solve (1). In particular when the plane is the whole shell eigenspace, these eight real two-by-two matrices exclude all directions of the original coefficient-one experiment. The degree bound can depend on the field and the shell.

If \(|F(\theta)|^2\) is not antipodally even, the same generic choice excludes *all* complex lines, including the real lines, and the residual in (1) has a positive minimum for \(|z|=1,\ |e|=1\). If the total conormal transforms \(G_i=-\int_{\partial A}e^{-ik\theta\cdot y}\partial_\nu\phi_i(y)\,dS_y\) are injective on the real span (no nonzero real combination vanishes identically), one additional real identity of degree two in the receiver directions yields a positive residual minimum even when the mixed intensity is even. The latter injectivity holds if \(k^2\) is outside the interior Dirichlet spectrum of \(A\). These gap claims concern the finite wall tests.

The previously verified hemisphere-exclusivity and corrected C095 results already rule out pure matches in their respective doublets. Here the new conclusions are finite certificates involving only odd local differential wall forms, the bound of five freely selected tests beyond the three first moments, and the criterion for a strict residual. The mixed incident measure in the hypotheses is an auxiliary exact realization and does not give a counterexample to CB.

## Proof

Write \(q_i=\partial_\nu\phi_i\). Green's formula on the shell applied to \(\phi_i\) and \(R(D)\phi_j\) proves equality of the integrals at its inner and outer walls in their material-normal conventions. Helmholtz gives independence of the representative of a sphere polynomial. For an actual pure-plane field \(Z\) of direction \(e\), \(R(D)Z-R(e)Z\) is outgoing with complex amplitude \((R(\theta)-R(e))F_Z\). The Dirichlet Green pairing without conjugation gives \(\int_\Gamma (\partial_\nu Z)R(D)Z=-2R(e)F_Z(-e)\) for the unit incident coefficient, and acquires the same common incident prefactor in this equation for any rescaling of \(Z\). Applying it to \(R_e(\theta)=e\cdot\theta\) and subtracting eliminates that coefficient and the backscattering value, yielding (1) for every odd \(R\). Both quadratures of a pure wave are independent on the shell by unique continuation and its unit plane behavior at infinity, so its coefficient line is nonreal.

We prove that the equations for all odd \(R\) have no common nonreal solution. For any shell trial \(Z=z_1\phi_1+z_2\phi_2=aU+b\bar U\), use this last expression to continue into the connected exterior of \(A\). Its quadratures are independent if and only if \(|a|\ne|b|\), by comparing its coefficient vectors with those of \(\bar Z\) in the basis \(U,\bar U\). Denote \(j(\theta)=-\theta\), \(\widetilde f(\theta)=\overline{f(-\theta)}\) and \(\beta=k/(8\pi^2)\). For the outgoing decomposition of this trial, its far column \(G\) and its incoming measure's smooth density \(g\) are
\[
        G=aF+b\widetilde F,\qquad
        g=ah+b\widetilde h-i\beta b\widetilde F.                                      \tag{2}
\]
Indeed the conjugate of a compact outgoing Cauchy layer is incoming. Subtract its outgoing counterpart with conjugated sources and use
\(\Phi_k(x)-\overline{\Phi_k(x)}=i\beta\int_{S^2}e^{ik\theta\cdot x}\,d\sigma\).
The corresponding entire correction is \(-i\beta H_{\widetilde F}\). Reflection and conjugation keep any singular part mutually singular to sphere area. Compact enclosing layers give real analyticity of \(F,G\). If \(|a|\ne|b|\) then \(G\not\equiv0\) by comparing \(L^2\) norms in (2).

Choose a smooth closed separating surface in the shell enclosing the inner body. For the bilinear Green flux of \(Z(x+t)\) against \(Z(x)\), with sign \(\int[Z(x+t)\partial_\nu Z(x)-Z(x)\partial_\nu Z(x+t)]\), its translation germ is the spherical Fourier transform (using \(e^{ik\theta\cdot t}\)) of the odd finite complex measure
\[
                   M=G\, j_*\alpha_Z-(G\circ j)\alpha_Z .                            \tag{3}
\]
This follows by splitting the two fields into entire and outgoing pieces: two entire fields have zero flux inside, two outgoing fields zero flux at infinity, and the two cross terms evaluate the far field against the incident measure with the indicated reversal. At \(t=0\) apply \(R(D_t)\) on the separating surface, then move the resulting flux to the inner wall using the solutions \(R(D)Z,Z\). Its value is \(\int_\Gamma (\partial_\nu Z)R(D)Z=i z^t C(R)z\). Differentiation in \(t\) thus gives the odd polynomial moments of \(M\), with a fixed factor \(i\) relative to (1). The full finite-measure flux derivation is supplied in the accompanying proof.

If (1) holds for all odd \(R\) at some \(e,[z]\), all odd moments of \(M\) are a fixed complex multiple of evaluation at \(e\). By parity and polynomial density, \(M\) is supported on \(\{\pm e\}\). Its absolutely continuous part must vanish, which gives at every \(\theta\)
\[
             G(\theta)g(-\theta)-G(-\theta)g(\theta)=0.                               \tag{4}
\]
At every point of the equator bounding the specified hemisphere, \(h,\widetilde h\) and all their derivatives vanish, since \(h\) is smooth and zero on the opposite open hemisphere. Using (2) in (4), the analytic function
\[
               ab\,[|F(\theta)|^2-|F(-\theta)|^2]
\]
therefore has zero infinite jet at an equatorial point. It vanishes identically on the sphere. When \(ab=0\) and the trial is nonzero, (4) is impossible: for \(b=0\) it would force \(F(-\theta)h(\theta)=0\) in the open hemisphere containing the nonzero density, and the case \(a=0\) follows by inversion and conjugation. There is an open patch with \(h\ne0\); a nonzero analytic \(F\) cannot vanish on its reflected patch.

In the remaining case \(ab\ne0\) and \(|F|=|F\circ j|\). Now \(|G|=|G\circ j|\) as well, since the cross product \(F(\theta)F(-\theta)\) is unchanged by \(j\). On a patch in the occupied open hemisphere with \(h\ne0\), equation (4) reduces to
\[
                    bG(\theta)\overline{h(\theta)}
                      =aG(-\theta)h(\theta).
\]
For \(|a|\ne|b|\), taking moduli contradicts analyticity and \(G\not\equiv0\). This proves the asserted exclusion. If \(|F|^2\) is not even the earlier zero-jet argument already requires \(ab=0\) even for a real projective line, which was impossible.

To pass to finitely many polynomials take the ideal generated by the real and imaginary parts of all equations (1) with \(R\) arbitrary in the real polynomial ring in the entries of \(e,\Re z,\Im z\). It is generated by a finite subcollection of the original equations by the Hilbert basis theorem. Choose \(N\ge1\) encompassing the degrees of this subcollection, and let \(V_N\) be the real finite-dimensional space of odd polynomial restrictions through degree \(N\). At each remaining parameter \(x=(e,[z])\) in \(S^2\times(\mathbb{CP}^1\setminus\mathbb{RP}^1)\), the real-linear equation in \(R\in V_N\) is nontrivial, since the whole collection cannot vanish there. Its kernel has real codimension at least one. For five independent test slots the incidence set of bad pairs of parameters and tests has dimension at most \(4+5(\dim V_N-1)<5\dim V_N\). Projective charts and real and imaginary parts make all these sets semialgebraic, so the projection of the bad set has at most this dimension and has Lebesgue measure zero. The identical argument on all of \(S^2\times\mathbb{CP}^1\) applies when the intensity is not even. The projective residual for \(|z|=1\) is continuous in magnitude and then has a strictly positive minimum by compactness.

For the additional real test put \(Z=z_1\phi_1+z_2\phi_2\), \(P_e(\theta)=(\theta\cdot e)^2\), \(G_z=\sum z_iG_i\), \(\gamma=k/(16\pi^2)\). Use the residual
\[
 -\tfrac12\Im\int_{\partial A}\overline{\partial_\nu Z}\,P_e(D)Z
 -\gamma\int_{S^2}[(\theta\cdot e)^2-1]|G_z(\theta)|^2\,d\sigma .                   \tag{5}
\]
It vanishes for every true pure-plane trial, also under complex rescaling, by the conjugated Green pairing in the accompanying local wall proof. The conormal representation gives exactly \(G_z\) as that trial's outgoing amplitude. On a real projective line the first term is zero and the second is strictly positive by the assumed injectivity and analyticity of \(G_z\). If \(k^2\) is outside the inner Dirichlet spectrum, a conormal single layer with zero far amplitude would be zero outside \(A\) by Rellich, have zero inner trace by continuity, and be zero inside by nonresonance, so its normal-derivative jump vanishes. The mode then has both traces zero at the inner wall and is zero in the shell by unique continuation (the shell is connected: any point within it reaches the outer interior collar by first exit along a path in the connected exterior of \(A\), and that collar is connected). This proves the sufficient condition. The combined continuous absolute residuals (1) and (5) now have positive minimum on \(|z|=|e|=1\). For (5) the angular matrices needed in addition to the local derivative data are just the finitely many zeroth and second moments of the conormal transforms' products; no exterior Dirichlet problem is solved.
