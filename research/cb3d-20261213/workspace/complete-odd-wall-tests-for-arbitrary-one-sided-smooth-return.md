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


# Scattering intensity from local differential integrals on either wall of a Dirichlet doublet

## Statement

Let \(\overline A\subset B\) be a strictly nested pair of nonempty bounded connected three-dimensional sound-soft materials with smooth compact connected complete walls, one-sided materials in boundary charts, and connected individual exteriors. Allow any genus. Put \(W=B\setminus\overline A\). Suppose at \(k>0\) its real Dirichlet eigenspace for \(k^2\) has dimension two. Fix any ordered real basis \(\phi_1,\phi_2\). On either complete wall \(\Gamma\) use the solid-to-fluid normal of its own material, the jets of the modes from within \(W\), and \(q_i=\partial_\nu\phi_i\). Write \(D=\nabla/(ik)\). For real even sphere polynomials \(P\) and real odd sphere polynomials \(R\) define
\[
 T(P)=-\tfrac12\int_\Gamma[q_1P(D)\phi_2-q_2P(D)\phi_1],\qquad
 C(R)_{ij}=\tfrac1{2i}\int_\Gamma[q_iR(D)\phi_j+q_jR(D)\phi_i].               \tag{1}
\]
Every integral is against surface area. Even and odd mean parity under the central inversion of the argument. Both forms, including the full real symmetric two-by-two matrix \(C(R)\), are independent of which wall is used.

Suppose the two bodies give the same complete complex far field \(F\) for a coefficient-one plane with unknown direction \(d\), in the convention \(e^{ikr}F(\theta)/(4\pi r)\). The numbers and matrices (1) alone yield the following conclusions.

1. The even functional determines the unordered axis \(\{d,-d\}\) and the normalized antipodally even intensity. More explicitly, let \(T_n(e)=T((e\cdot\theta)^{2n})\). Its pointwise limit is zero except at \(d,-d\), where it equals the same number \(s\ne0\). Writing \(M=\int|F|^2\,d\sigma\) and \(g(\theta)=(|F(\theta)|^2+|F(-\theta)|^2)/(2M)\), one has
\[
 g(e)=\lim_{n\to\infty}\frac{2n+1}{4\pi}
       [(e\cdot d)^{2n}-T_n(e)/s]                                                  \tag{2}
\]
in every fixed \(C^j(S^2)\). For all sufficiently large \(n\) the maximizers of \(|T_n|\) are a single antipodal pair. Choose its point \(e_n\) close to \(d\). In the round metric,
\[
 n^2\exp_d^{-1}(e_n)\longrightarrow-\pi\nabla_S g(d).                            \tag{3}
\]
For any \(N\ge1\), the form \((P,Q)\mapsto-T(PQ)/s\) on even sphere polynomials of degree at most \(2N\) has exactly one negative eigenvalue and all remaining eigenvalues strictly positive. An exact kernel in any of these matrices, using a basis of restrictions on the sphere, rules out a match for every incident plane.

2. The real span of all \(C(R)\) has dimension at most two. Those with \(R(d)=0\) are all multiples of a single definite matrix. This includes the possibility that they all vanish. Rank three, or a nonzero nondefinite matrix from such a vanishing test, excludes the corresponding match. If \(F(-d)=0\) the full span has dimension at most one.

3. The local integrals determine the *full* normalized intensity \(h=|F|^2/M\) on the observation sphere, including its odd part. If all \(C(R)\) with \(R(d)=0\) vanish, then \(h=g\). Otherwise, the data also determine the oriented incident direction and the projective complex line of the physical shell field in the chosen real basis. More precisely this latter case occurs exactly when \(h\) has a nonzero odd part. The conclusions require neither an exterior solve nor translated or rotated Cauchy data to evaluate the defining functionals.

These are necessary conditions at an actual match and conditional reconstruction from the eigenspace of the bounded shell. Historically the first translation pressure and the full degree-two current tensor are known. Recovery from a two-dimensional space of solution germs on a separating collar is also known using linear plane tests and the flux of moved fields. Here the all-order real matrix factors, their inertias, the direction asymptotics and the intensity recovery use only equal-point differential integrals (1) of the unlabelled real modes on a wall. No absolute far-field phase is inferred from the scalar intensity. The original conjecture remains open.

## Proof

Use polynomial representatives with the indicated parity, obtained by symmetrizing in the variables. These definitions factor through sphere restrictions. A polynomial zero on the unit sphere is divisible by \(X_1^2+X_2^2+X_3^2-1\): divide as a monic quadratic in \(X_3\), then evaluate the linear remainder at both real roots over the open unit disk. The corresponding operator vanishes on every Helmholtz mode. Even representatives act by real operators and odd representatives by purely imaginary ones. Green's formula on \(W\), where every \(\phi_i\) has zero Dirichlet trace, gives \(\int_{\partial W}(\partial_{n_W}\phi_i)P(D)\phi_j=0\) for every polynomial. The two physical normals on the walls have opposite signs relative to \(n_W\), proving wall independence. Smooth boundary regularity gives all the one-sided jets in (1).

At a match Rellich's lemma identifies the two physical fields outside \(B\). The total field \(U\) of \(A\) vanishes on both walls and restricts to \(z_1\phi_1+z_2\phi_2\) on \(W\). Its real and imaginary parts there are independent. Otherwise a constant rephasing would be real throughout the connected exterior of \(A\) by unique continuation, whereas its incident plane has nonvanishing imaginary part along a sequence to infinity, where the scattered field decays. In particular \(\Delta=\operatorname{Im}(\bar z_1z_2)\ne0\). Set \(Q=(\operatorname{Re}(\bar z_i z_j))_{ij}\). It is positive definite and \(\det Q=\Delta^2\). The physical column is nonzero for a nonempty sound-soft body, by Rellich and the fact that the incident plane never vanishes. It is analytic on the observation sphere. Hence \(M>0\) and \(g>0\) on a dense open set.

For completeness, for outgoing \(Z\) with trace \(b\) on \(\partial A\) and far amplitude \(H\), the two wall identities are
\[
 \int bq=H(-d),\qquad
 \int b\bar q=H(d)-\tfrac{ik}{8\pi^2}\int H\bar F\,d\sigma,\qquad q=\partial_\nu U.
\]
They follow by pairing \(Z\) with \(U,\bar U\) by the bilinear Green formula in the truncated exterior. The outer outgoing-outgoing Wronskian vanishes. Pairing the incident planes gives the evaluation at \(-d,d\) by the exterior Green representation. With \(\bar U\) the incoming-outgoing flux gives \(2ik/(16\pi^2)\) times the angular pairing, with the displayed sign on solving for the inner wall integral. The full first-pressure derivation with these conventions is supplied in the accompanying proof. For any real polynomial \(L\), apply these identities to \(Z=(L(D)-L(d))U\): the plane cancels exactly, derivatives commute with Helmholtz, and differentiated outgoing asymptotics give \(H=(L(\theta)-L(d))F\). The power asymptotics can also be differentiated via the smooth-layer representation on an enclosing sphere. In particular \(H(d)=0\). Put \(\gamma=k/(16\pi^2)\), \(s=-\gamma M/\Delta\). On expanding the wall pairings in the real basis, one obtains
\[
 \begin{split}
 T(P)/s&=P(d)-\int P h\,d\sigma &&(P\text{ even}),\\
 z^t C(R)z&=2iF(-d)R(d),&
 \int Rh\,d\sigma-R(d)&=\frac{\operatorname{tr}(C(R)Q/\Delta)}{2s}
       &&(R\text{ odd}).
 \end{split}                                                                    \tag{4}
\]
Indeed \(\operatorname{Im}\int\bar q P(D)U=-2\Delta T(P)\) and \(\operatorname{Im}\int\bar q R(D)U=\operatorname{tr}(C(R)Q)\). The bilinear odd pairing is \(i z^t C(R)z=-2F(-d)R(d)\). This fixes the signs independent of the choice or scaling of the real modes.

For \(P=(e\cdot\theta)^{2n}\) denote the convolution of its kernel with \(g\) by \(K_n g(e)\). Its mass is \(4\pi/(2n+1)\) and, off any fixed neighborhoods of the two poles, its normalized kernel decays exponentially. The normalized kernels therefore approximate the identity on continuous even functions, uniformly by uniform continuity. They commute with rotation vector fields, which span tangent spaces and generate all \(C^j\) norms on the compact sphere, so the convergence applies to all the derivatives in (2). In particular \(K_ng=O(1/n)\) in every fixed \(C^j\). This proves the claimed point limits, (2), and \(\|T_n\|_\infty\to|s|\).

At a maximizer in the hemisphere about \(d\), \(T_n/s\) is positive for large \(n\) because of its value at \(d\) and the uniform smallness of \(K_ng\). If \(\alpha\) is its distance to \(d\), comparison with \(d\) yields \(\cos^{2n}\alpha\ge1-O(1/n)\). The critical point equation then gives \(2n\cos^{2n-1}\alpha\sin\alpha=O(1/n)\), so \(\alpha=O(n^{-2})\). In normal coordinates of this cap the Hessian of \((e\cdot d)^{2n}\) is \(-2nI+o(n)\) uniformly and that of \(K_ng\) is \(O(1/n)\). Strict concavity gives at most one maximizing point there. Antipodal symmetry supplies the other. The gradient equation in the same coordinates is \(2n\exp_d^{-1}(e_n)=-\nabla K_ng(d)+o(1/n)\). To see the error at this precision, use \(\nabla_y \cos^{2n}|y|=-2ny+O(n^2|y|^3)\) for \(|y|=O(n^{-2})\), and the \(O(1/n)\) Hessian bound for \(K_ng\). Since \(n\nabla K_ng(d)\to 2\pi\nabla g(d)\), (3) follows.

On each finite even polynomial space the form in part 1 equals the positive definite Gram form \(\int PQg\) minus \(P(d)Q(d)\). The constant function has square zero and pairs nontrivially with \((d\cdot\theta)^2\), since its \(g\)-mean is strictly less than one. Hence the form has both signs. It is positive definite on the codimension-one space \(P(d)=0\). Dimension counting for inertia now gives exactly one negative and all other eigenvalues positive.

For a real symmetric matrix \(S\), writing \(z=a+ib\) and \(V=[a\ b]\), the kernel of \(S\mapsto z^tSz\) consists exactly of \(S\) for which \(V^tSV=\lambda I\). Since \(V\) is invertible and \(Q=VV^t\), these are multiples of \(Q^{-1}\). The second identity of (4) gives part 2 by factoring odd polynomials modulo the codimension-one subspace \(R(d)=0\). If the matrices of all vanishing tests are zero, the last identity gives \(\int Rh=0\) on that subspace. Continuous odd tests vanishing at \(\pm d\) are uniform limits of such polynomials: approximate by odd polynomials and subtract their value at \(d\) times \(d\cdot\theta\). Thus the odd part of \(h\,d\sigma\) is supported on the pair, and continuity of its density forces it to vanish. Conversely, when the odd part vanishes, the trace of \(C(R)Q\) is zero for every vanishing test. It lies on the line \(\mathbb R Q^{-1}\) before taking the trace, which forces \(C(R)=0\).

Otherwise choose one nonzero matrix from a vanishing test and select its sign to obtain \(S>0\). Both the space of vanishing odd tests and the even scalar \(s\) are independent of the choice between the two poles. The local integrals now give
\[
 G=\sqrt{\det S}\,S^{-1}=Q/|\Delta|,\qquad J=-\operatorname{sign}(s)\,G=Q/\Delta .
\]
The known odd functional \(R\mapsto\operatorname{tr}(C(R)J)/(2s)\) is represented by a unique odd signed measure, by (4) and density of the odd polynomials in the continuous odd functions. Its smooth density is \((h(\theta)-h(-\theta))/2\) and its two atoms are \(-1/2\) at \(d\) and \(+1/2\) at \(-d\). Here we use the odd representative of a functional on odd tests. Its Lebesgue decomposition therefore recovers the orientation and the missing smooth density. Finally a positive definite real two-by-two \(S\) has two conjugate isotropic lines over \(\mathbb C\); these have opposite nonzero signs of \(\operatorname{Im}(\bar z_1z_2)\), unchanged by multiplying a representative by a nonzero complex number. The sign \(-\operatorname{sign}(s)\) selects the physical line. Changes of real basis act by congruence on the odd forms and by determinant on the alternating one, preserving the recovered geometric data.


# Recovering the incident angular measure and its normalization from one field on an enclosing collar

## Statement

Use \(k>0\), the area measure \(d\sigma\) on the unit sphere and the far-field convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Let \(Z=H_\alpha+s\) outside a compact source, where \(H_\alpha(x)=\int e^{ik a\cdot x}\,d\alpha(a)\) for a finite complex measure and \(s\) is outgoing with nonzero far amplitude. Take any smooth enclosing closed surface \(S\) in source-free space and use its exterior normal. The germ of the bilinear flux of \(Z(Rx+t)\) and \(Z(x)\) for rotations \(R\) near the identity and \(t\) near zero, and its linear flux against entire planes, determine \(\alpha\) modulo exactly the complex line \(\mathbb C F\,d\sigma\). There is an explicit rotational averaging formula recovering the representative orthogonal to \(F\) in the sense of measure pairing. In particular the rigid-motion flux coincides with the pure incident formula for \(c\,e^{ik e\cdot x}\) if and only if
\[
                 \alpha=c\delta_e+\lambda F\,d\sigma.                    \tag{1}
\]
This ambiguity statement compares general entire-plus-outgoing fields with the same outgoing amplitude. Imposing the usual lossless Dirichlet energy balance and the energy balance for the proposed pure input with the same \(F\) forces \(\lambda\) real. For a given collar field the remaining complex scalar is recovered by one regular interior Green integral. These identities concern individual physical fields and do not make a second scattering experiment.

Suppose that a bounded aperture surrounding all sources, or a separating surface surrounding the inner source of a strictly nested comparison, is supplied with an **unlabelled real two-dimensional space** of solution germs. If it is spanned by the real and imaginary parts of a true total field for a nonempty smooth sound-soft body and a coefficient-one plane, the germ determines the *oriented* propagation direction, the correctly normalized complex total field on the collar, and the full complex far amplitude. They are recovered using a quadratic bilinear test on complex combinations of the two real germs, linear plane tests, and the sign of the forward imaginary part. The sign test is insensitive to any geometric symmetry or antipodal equality of the far intensities. The same conclusion applies to an actual matching pair if its paired bounded real solution space has dimension two. The proof below uses no shape perturbation and also gives a bounded-data test for the residual scalar in (1). The comparison statement is conditional on the existence of such a match.

## Proof

For solutions on a neighborhood of \(S\) define
\[
 B(f,g)=\int_S (f\,\partial_\nu g-g\,\partial_\nu f)\,dS,\quad
 A_Z(\eta)=-B(e^{-ik\eta\cdot x},Z),\quad B_Z(R,t)=B(Z(Rx+t),Z(x)).
\]
Transforms sufficiently close to the identity keep both source supports in the enclosed region. For any entire plane \(p_a=e^{ika\cdot x}\), \(B(p_a,s)=-F(-a)\). This follows either by the outgoing Green representation on \(S\) and its far asymptotic, or by Green's identity against a regular point-source approximation. Two outgoing solutions have zero bilinear flux by the Sommerfeld condition at infinity, and two entire solutions have zero flux by the interior Green identity. Hence \(A_Z=F\). The rotated outgoing field has amplitude \(e^{ik R\theta\cdot t}F(R\theta)\), while the transformed plane from direction \(a\) is \(e^{ika\cdot t}p_{R^Ta}\). Consequently
\[
 B_Z(R,t)=\int_{S^2} e^{ik\eta\cdot t}\,dM_R(\eta),\qquad
 M_R=F\,(\iota_R)_*\alpha-(F\circ\iota_R^{-1})\,\alpha,\qquad
                \iota_R(a)=-Ra .                                     \tag{2}
\]
All signs refer to the displayed definition of \(B\). Both terms in (2), when integrated against \(e^{ik\eta\cdot t}\), are real analytic in \(R\) and \(t\). Indeed one can change variables in the first term to \(\eta=-Ra\); \(F\) extends holomorphically to a neighborhood of the compact sphere by its exterior layer representation. Thus the local data determine the entire real group expression by analytic continuation. For each \(R\), Fourier uniqueness for finite compactly supported measures recovers \(M_R\) from its transform on an open translation ball. This step concerns exact data.

With probability Haar measure \(dR\), multiply (2) by \(\overline{F\circ\iota_R^{-1}}\) and integrate weakly in \(R\). The pushforward of any finite measure under uniformly distributed \(\iota_R\) averages to its total mass times \(d\sigma/(4\pi)\). Therefore
\[
 -{4\pi\over I}\int_{SO(3)}(\overline F\circ\iota_R^{-1})\,dM_R\,dR
 =d\alpha-{F\,d\sigma\over I}\int_{S^2}\overline F\,d\alpha,\qquad
                 I=\int_{S^2}|F|^2d\sigma>0.                         \tag{3}
\]
Conversely replacing \(\alpha\) by \(\alpha+\lambda F\,d\sigma\) changes no \(M_R\), since the two products in (2) coincide. This gives the exact kernel, including singular measures. Substituting \(c\delta_e\) into (2) gives the pure incident formula
\[
 B_Z(R,t)=c\left[e^{-ik Re\cdot t}A_Z(-Re)
              -e^{ik e\cdot t}A_Z(-R^Te)\right].                      \tag{4}
\]
Together with (3) this proves (1).

For a genuine lossless Dirichlet body, integration on the complete wall gives \(B(\overline Z,Z)=0\) on \(S\). The outgoing-plus-incoming spherical flux is \(2ik I/(16\pi^2)\), and the two plane–spherical terms are \(-2i\operatorname{Im}\int F\,d\overline{\alpha}\). This computation applies to finite measures by linearity in each mixed term, with the entire–entire term zero. Thus \(\operatorname{Im}\int F\,d\overline\alpha=kI/(16\pi^2)\). Subtracting the pure optical identity \(\operatorname{Im}(\overline c F(e))=kI/(16\pi^2)\) under (1) gives \(\operatorname{Im}\lambda=0\).

For the scalar calculation, the interior Green integral
\[
 L_Z(x)=\int_S\{\Phi_k(x-y)\partial_\nu Z(y)-Z(y)\partial_{\nu_y}\Phi_k(x-y)\}\,dS_y,\qquad
 \Phi_k(X)=e^{ik|X|}/(4\pi|X|)
\]
equals \(H_\alpha\) throughout the enclosed open region. The entire field gives this contribution by Green's formula. The outgoing field gives zero by the exterior formula (an interior observation point is not a source in the exterior Green region). If \(\alpha_0\) is the measure on the right of (3), \(L_Z-H_{\alpha_0}=\lambda_0 H_{F\,d\sigma}\) there. The latter Herglotz wave is nonzero on some open subball in any interior ball by Fourier uniqueness and real analytic continuation. Taking the ratio there, or its scalar \(L^2\) projection on any such ball, determines \(\lambda_0\) and hence all of \(\alpha\). In particular if (4) holds, one can use \(c p_e\) as representative and check the residual scalar directly.

For the last assertion denote the actual wave by \(U=p_d+s\) with nonzero \(F\). The physical exterior field cannot have a fixed complex phase: at infinity its plane and conjugate plane in opposite directions are independent, while the spherical remainders decay. Thus the complexification of its real two-plane has basis \(U,\overline U\). A trial \(Z=aU+b\overline U\) has independent real quadratures exactly when \(|a|\ne |b|\); this follows by comparing \(Z,\bar Z\) in this basis. For such a trial
\[
 A_Z(\eta)=aF(\eta)+b\,\overline{F(-\eta)}\not\equiv0 .
\]
Indeed if the combination vanishes then its \(L^2\) norms force equal coefficient moduli or \(a=b=0\).

To apply (2) to this trial one needs its *outgoing* decomposition. The conjugate scattered wave is incoming. The same single-layer or enclosing-surface representation with the outgoing kernel gives an outgoing wave having amplitude \(\overline{F(-\eta)}\): concretely take the conjugates of the surface densities in the outgoing representation of \(s\), without conjugating the outgoing fundamental solution. The difference from \(\bar s\) is entire and is a Herglotz wave with smooth density, since \(\Phi_k-\bar\Phi_k=(ik/(8\pi^2))\int_{S^2}e^{ik\eta\cdot X}\,d\sigma(\eta)\); normal differentiations preserve smoothness of that density. Therefore the incoming measure of the trial in the sense of (2) has **atomic part exactly** \(a\delta_d+b\delta_{-d}\). The adjustment \(\lambda A_Z\,d\sigma\) in (1) is smooth. If (4) holds for this trial for some unit \(e\) and \(c\ne0\), comparison of atomic parts forces either \(b=0,e=d,c=a\) or \(a=0,e=-d,c=b\). Both alternatives do satisfy (4). For \(Z=b\bar U\) the extra smooth incident density is proportional to \(b\,\overline{F(-\eta)}=A_Z\) by the same kernel identity (both the single-layer and double-layer terms come with the far-amplitude density), or simply conjugate the real-flux expression (4) for \(U\). For \(Z=aU\) the relation follows directly from (2).

This also describes a recovery entirely in terms of the given plane of germs. Test each projective complex line with independent quadratures by (3): its atomic part is read without knowing \(a,b,d\), and one seeks just one atom and zero residual in (4). Its location and mass are \(e,c\). Equivalently solve (4) directly. Normalize the corresponding trial by \(c\); the two normalized solutions are exactly \(U,\bar U\). For \(U\), \(\operatorname{Im}A_U(d)=kI/(16\pi^2)>0\). For \(\bar U\), \(A_{\bar U}(-d)=\overline{F(d)}\), whose imaginary part is negative. Hence exactly one survives, giving \(d,U,A_U=F\) with the original absolute phase convention. For a fixed pair use the common germs on an enclosing free annulus. In the strict-shell case one can instead use any separating surface in the shell around the inner solid. A common physical column already gives the stated two-dimensional span when the bounded real space has dimension two, independent of any hidden fluid. The result distinguishes the orientation of a possible match; it does not establish its existence or exclude it for every pair.



# A direction-independent spectral exclusion at a fixed nested pair

## Statement

Each original solid herein is a nonempty bounded path-connected open subset of real three-space. Its entire boundary is a compact connected embedded \(C^\infty\) surface. In local boundary charts the solid occupies one open side, and its own full exterior (the complement of its closure) is connected. All ambient isotopy types are admitted. Use sound-soft scattering in three dimensions with the unit incident plane \(e^{ikd\cdot x}\), \(k>0\), \(d\in S^2\). Write \(F(\theta)\) for the actual complete column in the convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). For any original body \(C\), write \(q=\partial_{\nu_C}U_C\) with solid-to-fluid normal and \(P=\int_{\partial C}\nu_C |q|^2\). Then
\[
 P={k^2\over 8\pi^2}\int_{S^2}(\theta-d)|F(\theta)|^2\,d\theta,\qquad
 \int_{\partial C}\nu_C q^2=-2ik\,d\,F(-d),\qquad P\cdot d<0. \tag{1}
\]
For \(X(x)=d\times(x-o)\), every \(o\), one also has \(\int_{\partial C}(X\cdot\nu_C)q^2=0\). These are single-experiment identities.

For a fixed strictly nested original pair \(\bar C\subset D\), let \(W=D\setminus\bar C\). Let \(E\) be the real Dirichlet eigenspace of this shell at \(k^2\); the conclusions apply with arbitrary topology. For \(v\in\mathbb R^3\) and \(f,g\in E\) define the intrinsic symmetric form
\[
 B_v(f,g)=\int_{\partial C}(v\cdot\nu_C)\,\partial_{\nu_C}f\,\partial_{\nu_C}g .
\]
If the pair matches at the specified plane, \(E\) contains a real plane \(L\), with a basis \(u,w\) obtained from the real and imaginary components of one constant rephasing of the actual pressure. In this basis, simultaneously for all \(v\),
\[
 [B_v|_L]=\tfrac12
 \begin{pmatrix}
 v\cdot P+2k|F(-d)|\,v\cdot d&0\\
 0&v\cdot P-2k|F(-d)|\,v\cdot d
 \end{pmatrix}. \tag{2}
\]
The \(F\) in this formula is the common complete column. Both normal conventions on the shell give the same products of normal derivatives. The same basis makes the form with weight \(X\cdot\nu_C\) a scalar matrix. The identities also hold with the outer wall and its solid-to-fluid normal replacing the inner wall.

In particular if \(\dim E=2\), the linear map \(\mathbb R^3\to\operatorname{Sym}(E)\), \(v\mapsto B_v\), has rank at most two. There is a unit \(v\perp d\) such that both eigenvalue branches through \(k^2\) have zero first derivative when only the inner solid translates in direction \(v\). If its rank is three, the pair cannot match at **any** direction at that frequency. Rank and this exclusion are invariant under basis changes. For a higher multiplicity (2) must hold on a compression, without any claim for the other eigendirections.

## Proof

For any outgoing solution \(Z\) in the exterior with boundary data \(b\) and normalized far field \(H\), Green's identity with the true total field gives
\[
 \int_{\partial C} b q=H(-d),\qquad
 \int_{\partial C} b\bar q=H(d)-{ik\over 8\pi^2}\int_{S^2}H\bar F .
\]
Indeed, apply the identity on the domain between the solid and an enclosing sphere, taking the flux \(\partial_rZ\,V-Z\partial_r V\) on the sphere for \(V=U,\bar U\). The wall flux is \(bq\) or \(b\bar q\). The outgoing–outgoing flux vanishes at infinity. The outgoing–incoming spherical flux contributes \(2ik(4\pi)^{-2}\int H\bar F\). The plane contribution for \(e^{-ik\omega\cdot x}\) is \(-H(\omega)\) by the outgoing free-space Green representation on the enclosing sphere (equivalently the plane far-field coefficient of its Cauchy layers). These formulas include the conjugations and signs for the normalization in the statement.

For constant real \(v\), take \(Z=v\cdot\nabla U-ik(v\cdot d)U\). Its plane cancels identically and its remaining differentiated outgoing field is outgoing, with \(H(\theta)=ik\,v\cdot(\theta-d)F(\theta)\). On the wall \(b=(v\cdot\nu_C)q\). Substitution gives both vector identities. The column is nonzero: otherwise Rellich forces \(U=e^{ikd\cdot x}\) in the connected exterior, contradicting its zero boundary trace. Its continuity and \(\theta\cdot d<1\) off \(d\) now give strict negativity. The rotation field \(Z=X\cdot\nabla U\) annihilates the plane, commutes with the Helmholtz operator, and has H equal to the tangential rotational derivative of \(F\) plus the translation term \(-ik(d\times o)\cdot\theta\,F(\theta)\). Both vanish at \(-d\). Consequently the \(q^2\)-integral with this weight vanishes.

At a match Rellich gives the same physical field outside the outer body. Its continuation from the inner solid across the smooth outer wall is the physical inner field throughout \(W\). It vanishes on both boundaries, so belongs to the complexification of \(E\). Its real and imaginary parts on \(W\) are linearly independent. Otherwise the imaginary part of a constant rephasing would vanish on an open set and throughout the inner exterior by unique continuation. The imaginary part of the rephased incident plane there takes values of modulus one arbitrarily far out while the scattered field is \(O(1/r)\). Choose a constant rephasing to make the coefficient \(-2ik F(-d)\) in the complex-square moment real and nonnegative, choosing any rephasing if it vanishes. Separating real and imaginary parts of the complex square and using the absolute-square moment yields (2) and its rotation assertion. On the outer boundary the traces and conormals agree from both sides for the physical continuation. For constant \(v\), equality of the inner and outer forms also follows for *all* pairs of shell eigenfunctions by the translation Rellich identity, applying the second Green identity to \(v\cdot\nabla f,g\) on \(W\).

Choose a unit \(v\) orthogonal to both \(d\) and \(P\). Then the form vanishes on \(L\). At multiplicity exactly two this is the whole eigenspace. Under rigid translation of the inner obstacle the pullback to the fixed domain is a real analytic form family for small real translation time, using a smooth spatial vector cutoff equal to the translation near the inner obstacle and zero near the outer one. The first derivatives of the isolated eigenvalue cluster are the eigenvalues of the Hadamard form on an orthonormal basis of \(E\). The outward normal of \(W\) on the inner solid is \(-\nu_C\), so this form is \(+B_v\). This last formula can also be obtained by differentiating the Dirichlet condition and applying Green's identity against each fixed eigenfunction; no differentiation of a split eigenvalue across distinct directions is assumed. Thus both first derivatives vanish. Formula (2) has image contained in the two-dimensional diagonal subspace in a single basis, with actual rank equal to the dimension of the real span of \(P\) and \(2k|F(-d)|d\), proving the stated spectral exclusion.
