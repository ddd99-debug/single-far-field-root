# A single plane identifies strong analytic perturbations of an ellipsoid with a focal disk

Let \(E\) have semiaxes \(a_1\ge a_2>a_3>0\), center \(c\), and a fixed real orthonormal principal frame. Put \(f=\sqrt{a_1^2-a_3^2}\), \(b=(a_2^2-a_3^2)/f^2\), and \(t_0=a_3/f\). Thus \(0<b\le1\). In this frame write
\[
 X(t,\omega)=c+f\big(\sqrt{1+t^2}\,\omega_1,\sqrt{b+t^2}\,\omega_2,t\omega_3\big).
 \tag{1}
\]
For \(t>0\), (1) parametrizes the complement of the closed focal disk \(\Sigma=X(0,S^2)\). Given a real \(g\) on \(S^2\), let \(D_g\) consist of \(\Sigma\) and the points \(X(t,\omega)\) with \(0<t<t_0+g(\omega)\).

**Theorem.** For every compact frequency interval \(I\subset(0,\infty)\), there exist finite \(S>0\) and \(\varepsilon>0\), depending on \(E,I\), with the following property. Suppose \(g\) is real on \(S^2\), holomorphic on
\[
 Q_S=\{\omega\in\mathbb C^3:\omega\cdot\omega=1,\ |\operatorname{Im}\omega|<S\},
 \qquad \sup_{Q_S}|g|<\varepsilon .
\]
For each \(k\in I\) and each \(d\in S^2\), the complete complex far field of \(D_g\) for the single incident plane \(e^{ikd\cdot x}\) determines \(D_g\) among all original smooth three-dimensional sound-soft CB materials. In particular arbitrarily high angular degrees and deformations without any rotational or reflection symmetry are allowed. A single choice of \(\varepsilon\) works for all the stated experiments, each used separately.

The class includes strictly triaxial and oblate references, including incidence tangential to their focal disk at every positive frequency. The perturbed reference is a smooth embedded sphere bounding a connected material and fluid, by the diffeomorphism below. The competitor has the original connectedness conditions and arbitrary allowed topology.

## A consequence of two distinct analytic continuations across a disk

Let \(V_j\) be continuations of the actual exterior total fields of \(A_j=D_{g_j}\) throughout \(\mathbb R^3\setminus\Sigma\). Suppose \(g_j\to0\), \(k_j\to k>0\), \(d_j\to d\), and these fields converge locally in \(C^1\) to the corresponding actual ellipsoid continuation \(V\). Suppose also that on cylinders about compact subdisks of the relative interior of \(\Sigma\), the upper and lower branches have respective real analytic extensions \(H_j^+,H_j^-\) across the plane, converging locally in \(C^1\) to \(H^+,H^-\). The signs denote the half-space from which each physical continuation reaches the disk. The branches may take the same values on the whole disk and have different derivatives.

We use three facts about the genuine ellipsoid column. Its only two-dimensional real analytic zero patches off \(\Sigma\) lie in \(\partial E\). The two extended face germs cannot agree on any relative disk patch. The upper trace of the total is not identically zero on any such patch. The first fact is the local two-ruling argument and full-confocal-wall exclusion of C142 §§7–8, applied to regular zero patches of the continued field. The analytic conormal on \(\partial E\) cannot vanish on an open patch by Cauchy uniqueness. For the second fact, equality of both face Cauchy data on one patch would glue the actual field across the whole open disk by analytic continuation. Near the smooth rim the lifted field is bounded by its convergent analytic expansion in (1). The bounded Helmholtz solution would extend across the polar rim by removability, making its entire outgoing scattered part zero and contradicting the unit plane on \(\partial E\). Equivalently one can use the full face-germ theorem. [C142 full proof, local Git blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354; face-germ argument](./resume-ellipsoid-focal-disk-recovery-10.md)

For the third fact, a vanishing upper trace on a patch makes the analytic lift \(V(0,\omega)\) zero on all \(S^2\). Write \(\lambda,\beta\) for the joint angular eigenvalues in (5) below, with \(0\le\beta\le\lambda\), and put \(s=\int_0^t du/\sqrt{(1+u^2)(b+u^2)}\). Each total radial coefficient then has zeros at \(s=0\) and \(s=s_0=s(t_0)\). With \(q=kf\) its equation is
\[
 -R_{ss}+\big[\lambda(1+t(s)^2)-\beta\big]R=q^2(1+t(s)^2)^2 R .
\]
On this compact interval \(t(s)^2\ge c_1s^2\) for some \(c_1>0\). Integration of \(|R_s+\sqrt{c_1\lambda}\,sR|^2\) and the two zero endpoints give \(\sqrt{c_1\lambda}\|R\|^2\le \|R_s\|^2+\int c_1\lambda s^2|R|^2\). All sufficiently large angular modes of the total therefore vanish identically. At large \(t\) the outgoing correction is \(O(1/t)\) uniformly in \(\omega\), while the incident trace is a unit phase times \(\exp(iq D(t)d\cdot\omega)\) with \(D(t)=\operatorname{diag}(\sqrt{1+t^2},\sqrt{b+t^2},t)\). The incident trace tends weakly to zero in \(L^2(S^2)\) as \(t\to\infty\), but has norm \(\sqrt{4\pi}\). Indeed \(D(t)d=td+O(t^{-1})\), and latitude integration and the Riemann–Lebesgue lemma give weak convergence for smooth tests, then for all \(L^2\) tests. Its distance to any fixed finite-dimensional subspace tends to \(\sqrt{4\pi}\). This contradicts the finite angular support of the total. [Hard ellipsoid realizers, proof at the focal disk](./ellipsoid-hard-realizers-and-convex-stability-v2.md)

Assume distinct matching bodies \(B_j\) exist. The ellipsoid exterior nonzero locus is connected by the first fact, since removal of a relatively closed stratified analytic set of dimension at most one does not disconnect a connected three-dimensional open set. Smooth graph convergence implies Mosco convergence of the Dirichlet spaces. The stable connected-nonzero-set theorem and its exposed-contact consequence yield \(\bar B_j\Subset A_j\) for all sufficiently large \(j\). In particular both bodies lie in a fixed ball. [Stable connected nonzero sets](./stable-connected-nonzero-sets.md)

Factor out the entire known zero wall on the real positive \(t\) chart. Set
\[
 W_j(t,\omega)=\int_0^1\partial_t V_j\big(X(t_j(\omega)+v(t-t_j(\omega)),\omega)\big)\,dv,
 \qquad t_j(\omega)=t_0+g_j(\omega).
\]
Here \(\partial_t V_j(X(t,\omega))\) means the derivative of the composition at fixed \(\omega\). Then \(V_j(X(t,\omega))=(t-t_j(\omega))W_j\) by its actual Dirichlet trace. The same formula defines \(W=V/(t-t_0)\) across the reference wall. The \(W_j\) converge locally uniformly to \(W\) off \(\Sigma\). There the closed analytic zero set \(Z=\{W=0\}\) has dimension at most one by the zero-patch and conormal facts. It is countably covered by smooth curve pieces and points. The complement of \(\Sigma\cup Z\) is path connected, by perturbing a compact path in the connected complement of the disk off the locally finite analytic strata.

Take a Hausdorff convergent subsequence \(\bar B_j\to K\). Then
\[
                         K\subset\Sigma\cup Z .                         \tag{2}
\]
For each \(x\notin\Sigma\cup Z\), join a small closed ball about \(x\) to the far exterior by a compact path in that complement. The ball can be chosen so that the path and all its short terminal segments avoid the exceptional set. On their compact union \(W_j\ne0\) for large \(j\). If \(\bar B_j\) met any such path, approach its first encounter from the far end. Up to that encounter the \(B_j\) total equals \(V_j\) by physical far-field equality, Rellich and continuation in its own fluid along the path. At the encounter the Dirichlet trace makes \(V_j=0\). Strict containment in \(A_j\) puts it away from the known wall factor, contradicting \(W_j\ne0\). This proves (2).

Select an open disk patch \(P\Subset\operatorname{int}_{\rm rel}\Sigma\) where the upper trace is nonzero. Shrink \(P\) to a connected open disk and take a common cylinder of signed heights \(|z|<h\) on which the two face germs extend. Shrinking its closure inside a slightly larger such cylinder ensures convergence there. The two limiting analytic functions differ somewhere in this cylinder, and consequently \(H_j^+\) and \(H_j^-\) differ as analytic functions on it for all large \(j\).

Every normal line through \(P\) must then meet \(\bar B_j\). If one missed the compact body, a tube about the line would miss it too. On the upper half of that tube, the \(B_j\) field agrees with \(V_j\) from its upper end at infinity, and on the lower half it agrees from its lower end. Its single physical analytic germ at the crossing would identify \(H_j^+\) and \(H_j^-\) in a neighborhood of that disk point. Analytic uniqueness on the connected cylinder contradicts the preceding paragraph. This line argument only uses an open far germ at each end and the actual one-body exterior. [Physical line-intersection argument](./resume-focal-disk-source-blocking-10.md)

The projection of \(Z\) along the normal onto the disk plane has zero planar area because \(Z\) is countably covered by smooth arcs and points. Choose \(y\in P\) outside that projection, and write \(n\) for the upper unit normal. Let \(z_j\) be the maximum signed height at which \(y+\mathbb R n\) meets \(\bar B_j\). Compactness and (2) give \(z_j\to0\). For all large \(j\) the highest encounter lies inside the fixed face cylinder. Starting from the upper far end in the real \(B_j\) fluid, the total continues to that encounter as \(H_j^+\). If \(z_j<0\), continue the *upper* analytic extension through the disk inside the cylinder down to \(z_j\). The open line above the highest point stays in the actual fluid. Local analytic uniqueness along it identifies the continued germ all the way to the Dirichlet trace, irrespective of the sign of \(z_j\). Thus \(H_j^+(y+z_j n)=0\). Uniform convergence on the cylinder gives \(H^+(y)=0\), contradicting the choice of \(P\). This excludes the pair sequence. The proof applies also to tangential incidence, for which a normal-derivative jump can distinguish two face germs with identical values.

## The physical continuation under analytic deformations

We prove the continuation and convergence just used, retaining every angular mode. The previously accepted axial prolate and oblate neighborhoods allowed arbitrary angular deformations and prescribed their reference symmetry axis to be the incident direction. Their same-weight variational method is used here in the ellipsoidal metric. The two differences needed for strict triaxial geometry are a bound for entire angular spectral projections, including nonseparable multiplicities, and the weak form below. [Axial prolate input](./pharos/facts/536348d713ad1b11.md), [axial oblate input](./pharos/facts/c20a00c4648e849b.md)

Fix \(B>t_0+1\) as outer confocal coordinate, and choose a smooth cutoff \(\chi\) supported in \(0<t<B\), equal to one near \(t_0\). Put \(T=t+\chi(t)g(\omega)\), \(J=1+\chi'g\). For small real \(C^1\) norm this is an increasing diffeomorphism on each coordinate ray, the identity near both the focal disk and infinity. It induces an ambient smooth diffeomorphism with image \(D_g\) of \(E\).

Put \(\gamma=(1,b,0)\), \(s_i(t)=t^2+\gamma_i\), \(w(t)=\sqrt{(1+t^2)(b+t^2)}\), and \(M(t,\omega)=\sum_i\omega_i^2\prod_{\ell\ne i}s_\ell(t)\). Write \(L_{ij}=\omega_i\partial_j-\omega_j\partial_i\). Up to a common factor \(f\), the positive-energy-sign weak form of the reference Helmholtz equation on \(t_0<t<B\) has volume terms
\[
 \int\!\left[
 w u_t\overline{v_t}
 +\sum_{i<j}\frac{s_\ell}{w} L_{ij}u\,\overline{L_{ij}v}
 -q^2\frac{M}{w}u\bar v\right]dt\,d\omega,\qquad
 \{i,j,\ell\}=\{1,2,3\}.                                         \tag{3}
\]
Indeed in \(u_{\rm rad}=1+t^2\) the real metric identity C142 (1.2) has volume density \(f^3\sqrt{\prod s_i}\,(\sum_i\omega_i^2/s_i)/2\) relative to \(du_{\rm rad}\,d\omega\). Its radial inverse coefficient is \(4/[f^2\sum_i\omega_i^2/s_i]\). The angular cofactor is \(\sum_{i<j}s_\ell L_{ij}\otimes L_{ij}\). The substitution \(du_{\rm rad}=2t\,dt\) gives (3). In particular all angular dependence of the zero-order scalar in (3) is polynomial.

The variational space \(\mathcal V\) is \(H^1((t_0,B)\times S^2)\) with zero inner trace and free outer trace. Subtract the exact outgoing conormal form at \(B\) from (3), and denote the resulting isomorphism \(\mathcal V\to\mathcal V'\) by \(\mathcal B_0\). The fixed smooth exterior Dirichlet inverse and the outgoing Dirichlet-to-Neumann operator on the outer ellipsoid give boundedness and uniqueness at every \(k>0\). Explicitly the latter operator is obtained by solving the layer between the outer ellipsoid and a larger spherical transparent boundary. Solving the whole layer from \(t_0\) to that larger sphere with a compact variational forcing in the inner annulus gives surjectivity at the confocal truncation. An annulus test is obtained by restriction of the larger-layer test, so the forcing extends boundedly. Homogeneous uniqueness follows by gluing the outgoing exterior. These fixed-domain inverses and trace operators are norm-continuous in \(k>0\) by the operator perturbation formula for the standard spherical transparent inverse. Their ordinary norms are bounded for \(k\in I\).

With \(\alpha=1-b\) the genuine commuting angular operators of C142 are
\[
 \mathcal A=-\Delta_{S^2}+q^2(1+\alpha-\alpha\omega_2^2-\omega_3^2),\qquad
 \mathcal C=-L_{12}^2-\alpha L_{13}^2+q^2\alpha\omega_1^2 .         \tag{4}
\]
Use the complete orthonormal joint basis \(Y_j\) satisfying \(\mathcal A Y_j=\lambda_jY_j,\ \mathcal C Y_j=\beta_jY_j\), \(0\le\beta_j\le\lambda_j\). Order eigenfunctions by \(\mathcal A\) including multiplicities, grouping positions \(n^2+1,\ldots,(n+1)^2\) into the orthogonal spaces \(P_nL^2\). The notation \(P_n\) denotes their projectors. In a repeated low eigenspace use the indicated joint basis. The scalar radial equation for either a total or outgoing mode is
\[
 (wR')'+\frac{q^2(1+t^2)^2-\lambda_j(1+t^2)+\beta_j}{w}\,R=0.
                                                                    \tag{5}
\]
This is C142 (3.1) upon substituting \(z=\sqrt{1+t^2}\). The real outward map \(\partial_t\) at \(B\) for outgoing Dirichlet data is diagonal on this joint basis: one outgoing Cauchy mode solves the true exterior, and uniqueness gives its physical Dirichlet solution. The boundary form at \(B\) is \(w(B)\) times the angular pairing with this map. Equations (3)–(5) therefore diagonalize \(\mathcal B_0\) as a radial form for every angular basis element, including the outer boundary term.

**Entire angular blocks.** Let \(\Pi_\ell\) be the orthogonal degree \(\ell\) spherical harmonic projection. For every \(a>0\) there is \(C_a(I)<\infty\) with
\[
             \|\Pi_\ell P_n\|_{L^2\to L^2}
                    \le C_a(I)e^{-a|\ell-n|}.                    \tag{6}
\]
Here and below constants may also depend on \(E\). To prove this without a dimension factor, subtract the scalar \(q^2\alpha\) from \(\mathcal A\), giving \(H=-\Delta+V\) with \(0\le V=q^2(\omega_1^2+b\omega_2^2)\le Q=\max_{k\in I}q^2\). Its multiplication matrix changes degree by at most two. Put \(d_n=n(n+1)\). Min–max places the whole \(n\) block in \([d_n,d_n+Q]\). Let \(n\ge N=\lceil 2Q\rceil+4\) and \(p=n-2r\ge0\), \(r\ge1\). With \(\Pi_{\le p}=\sum_{\ell\le p}\Pi_\ell\), set \(X=\Pi_{\le p}P_n\) as a map from \(P_nL^2\) into the lower block. The equation
\[
  H_{\le p}X-XH_n=-\Pi_{\le p}V\Pi_{>p}P_n
\]
uses the respective compressed operators. Its right side has norm at most \(Q\|\Pi_{\le p+2}P_n\|\). The spectral gap between the lower compression and \(H_n\) is at least \(d_n-d_{n-2r}-Q\ge nr\). For ordered self-adjoint spectra separated by \(h>0\) the inverse Sylvester map on bounded operators has norm at most \(1/h\), by integrating the decaying product \(e^{sH_{\rm low}}D e^{-sH_{\rm high}}\) on \(s>0\). Iterating gives \(\|\Pi_{\le n-2r}P_n\|\le (Q/n)^r/r!\).

For \(p=n+2r\), compress instead to the degrees \(\ge p\). The lower spectral edge there is \(d_p\), above \(d_n+Q\) by at least \(r(n+r)\) for \(n\ge N\). The cross term sees only degrees \(\ge p-2\). The same ordered-spectrum integral gives \(\|\Pi_{\ge n+2r}P_n\|\le Q^r/(r!)^2\). For each bounded \(n<N\), use the high compression starting at \(p=N+2r\) instead. Its gap from \(H_n\) is at least \(r(N+r)\) for \(r\ge1\), giving the same eventual factorial bound. A shift of one degree is absorbed by monotonicity of the cutoffs. These bounds prove (6), uniformly in \(k\), without summing the norms of separate eigenvectors of a degenerate block.

For any fixed exponential weight \(T\) and fixed Sobolev power \(s\), the two angular norms
\[
 \sum_n e^{2Tn}(1+n)^{2s}\|P_n v\|^2,\qquad
 \sum_\ell e^{2T\ell}(1+\ell)^{2s}\|\Pi_\ell v\|^2                 \tag{7}
\]
are equivalent, also for negative \(T\). In both directions the matrix of the identity between the two block decompositions has entries bounded after weighting by (6) times \(e^{|T||\ell-n|}(1+|\ell-n|)^{|s|}\). A summable majorant for both row and column sums gives (7) by the block Schur bound. In particular if \(W_T=\sum_n e^{Tn}P_n\), the norm \(\|W_Tu\|_{\mathcal V}\) is equivalent to the round angularly weighted annular \(H^1\) norm, by applying (7) to \(u\) and \(u_t\). The unweighted norm of \(\mathcal V\) can also be replaced by the diagonal norm with squared radial-mode integrands \(|u_j'|^2+(1+n)^2|u_j|^2\). The same holds for the trace at its usual \(H^{1/2}\) order. Identify the weighted forcing space by completion in the same-sign norm \(\|W_T F\|_{\mathcal V'}\), using \(L^2\) angular pairings and then duality. Since \(\mathcal B_0\) is diagonal in the joint basis, its inverse has the same bounded norm between these weighted spaces as in the unweighted diagonal norms. One proves the commutation first for finite mode sums, then uses their density. Uniformity follows from the ordinary inverse above and (7).

For clarity, the angular multiplication estimate needed for a weak-form perturbation also follows directly from (7). If \(c(\omega)\) is holomorphic and bounded on \(Q_{S'}\), with \(S'>\sinh(|T|+2)\), then \(\|\Pi_r c\|_\infty\le C(2r+1)e^{-(|T|+1)r}\sup_{Q_{S'}}|c|\). At a fixed real pole average \(c\) over longitude at the complex meridian angle. The result is even, \(2\pi\)-periodic and bounded in a strip wider than \(|T|+1\). Its truncated cosine series through degree \(r-1\) is a polynomial in the latitude of that degree, with uniform error \(Ce^{-(|T|+1)r}\sup|c|\). Legendre orthogonality and \(\|P^{\rm Leg}_r\|_\infty\le1\) give the bound, uniformly in the pole. Multiplication by \(\Pi_r c\) changes a spherical degree by at most \(r\), in both directions by the product rule for spherical harmonics and its adjoint. Thus its conjugate by the round weight has \(L^2\) norm at most \((2r+1)e^{|T|r}\|\Pi_r c\|_\infty\) by the same row and column bound. Summing and using (7) yields
\[
          \|W_{\pm T} M_c W_{\pm T}^{-1}\|_{2\to2}
                          \le C_T\sup_{Q_{S'}}|c| .               \tag{8}
\]
The round weight commutes with \(\partial_t,L_{ij}\). By (7) the conjugates of these first-order operators by either signed joint weight are bounded \(\mathcal V\to L^2\). For their variational adjoints the opposite-sign identity \(W_T D^*W_T^{-1}=(W_{-T}DW_{-T}^{-1})^*\) on finite modes gives the \(L^2\to\mathcal V'\) bound.

**True data on the outer leaf.** Pull (3) back by \(t\mapsto T_g=t+\chi g\). Replace every geometric occurrence of \(t\) by \(T_g\), multiply the density by \(J\), and replace the differentiated arguments by \(u_t/J\) and \(L_{ij}u-(L_{ij}T_g)u_t/J\). For the test argument the same real coefficient multiplies its conjugated derivative and the coefficient is continued holomorphically. On the compact annulus the square roots in \(w(T_g)\) use their continuations from \(t>0\). For any prescribed finite \(T>0\) choose \(S'>\sinh(T+2)\), then a larger \(S\). Angular Cauchy estimates give \(\sup_{Q_{S'}}|L_{ij}g|\le C\|g\|_{Q_S}\) via the real rotation vector fields and their complex flows. Small \(\|g\|_{Q_S}\) keeps \(J\) and the two square roots away from zero and makes every scalar coefficient change \(O(\|g\|_{Q_S})\) on that smaller neighborhood, uniformly in \(t,k\). The outer conormal term is unchanged. Applying (8) to the expanded terms \(D^*M_cD'\), together with the first-order bounds, proves
\[
    \|W_T(\mathcal B_g-\mathcal B_0)W_T^{-1}\|_{\mathcal V\to\mathcal V'}
                               \le C_T\|g\|_{Q_S}.                 \tag{9}
\]

Write \(p_B=e^{ikd\cdot X(B,\omega)}\) and \(\dot p_B=\partial_t e^{ikd\cdot X(t,\omega)}|_{t=B}\). With \(D_B\) the exact outgoing map for the coordinate derivative at \(B\), the transparent total-field load is \(w(B)\langle\dot p_B-D_Bp_B,v_B\rangle\). It is independent of \(g\). Both incident functions are entire in \(\omega\) and bounded on every finite \(Q_{S'}\) uniformly for \(k\in I,d\in S^2\); explicitly the derivative multiplies the plane by \(iq D'(B)d\cdot\omega\). The angular estimate preceding (8) gives every fixed exponential Sobolev norm of these traces. The outgoing \(D_B:H^{1/2}\to H^{-1/2}\) is uniformly bounded in these weighted Sobolev spaces because it is diagonal in the same basis; use (7) and ordinary physical boundedness. The load is therefore uniformly bounded in the indicated weighted dual. The Neumann inverse of (9), for sufficiently small \(\|g\|_{Q_S}\), gives a uniform weighted \(\mathcal V\) bound on the solution and an \(O(\|g\|_{Q_S})\) bound on its difference from the reference at the same \(k,d\). For real \(g\), push the pulled-back solution to the true outer annulus and attach \(p+\mathcal P_B(u_B-p_B)\) outside, with \(\mathcal P_B\) the exact outgoing Dirichlet solution. Both Cauchy traces match by the variational load, and the entire inner wall has zero trace. The exterior Dirichlet uniqueness theorem identifies this field with the actual physical total. No analytic incoming family other than the stated unit plane is required.

**Continuation to both sides of the focal plane.** Use the actual scattered trace \(h=u_B-p_B\). Its coefficients in the joint basis have uniformly bounded squared sum \(\sum_{n,j\in n}(1+n)e^{2Tn}|h_j|^2\). The outgoing radial mode for \(Y_j\) is normalized to one at \(B\). Its derivative there is \(O(1+n)\), uniformly in \(k\). Indeed it is the eigenvalue of \(D_B\) at \(Y_j\); its absolute value is at most \(C\|Y_j\|_{H^{1/2}}^2\) by the actual conormal pairing and unit \(L^2\) normalization. Formula (7) gives the claimed bound.

Choose a fixed complex rectangle surrounding the real interval \([-h_0,B+1]\), for some \(h_0>0\), on which \(w\) is holomorphic and bounded away from zero. This is possible because \(b>0\). In (5) the first-order vector \((R,wR'/(1+n))\) has coefficient matrix of norm at most \(C_I(1+n)\) on this rectangle since \(\lambda_j=O_I((1+n)^2)\) and \(0\le\beta_j\le\lambda_j\). Integration along straight segments from \(B\) bounds its norm by \(C e^{C'(1+n)}\) on the smaller closed rectangle. C142 (2.5) gives \(|Y_j(\omega)|\le C(1+n)e^{C'' n}\) on any fixed compact angular quadric tube, uniformly on the frequency band (the constants in that estimate use only an upper bound on \(q\)). Choose this angular tube to contain the real sphere in its interior. First fix these radial and angular rectangles and constants. Then choose \(T>C'+C''+2\) in (7)–(9), and finally choose \(S,\varepsilon\). Cauchy–Schwarz with \(2n+1\) angular modes per block gives normal convergence on these product neighborhoods of
\[
 e^{ikd\cdot X(t,\omega)}
                       +\sum_j h_jR_j(t;B)Y_j(\omega).             \tag{10}
\]
In the first term the two square roots in (1) take branches continuing their positive real values, as permitted by the same rectangle. The derivative series converge on slightly smaller product neighborhoods by Cauchy estimates. The bound is uniform for small \(g\) and on the whole parameter band. At the same \(k,d\) the difference in (10) from its \(g=0\) counterpart is \(O(\|g\|_{Q_S})\) on smaller products.

At \(B\), (10) has the actual total trace and coordinate derivative, since the scattered derivative is exactly \(D_B h\). It solves the physical equation on the nonsingular real chart \(t>0\) by (3)–(5). Uniqueness from its Cauchy data and continuation in the connected true outer annulus identify it with the actual field up to the full deformed wall. It thus gives a single-valued physical exterior-germ continuation for all real \(t>0\), gluing to the genuine far exterior at \(B\). Near each interior disk point the two inverse charts of (1) at \(t=0\), \(\omega_3>0\) and \(\omega_3<0\), are nonsingular. Indeed \(\partial_t X=f\omega_3e_3\) at zero, and the disk projection of either angular hemisphere is regular. Thus (10) gives both required face extensions, on fixed neighborhoods of compact disk patches. There is no step that identifies their germs a priori.

To check convergence for \(g_j\to0,\ k_j\to k,\ d_j\to d\), (10) is a uniformly bounded holomorphic family on fixed smaller products. On a real open exterior collar its only possible limit is the physical field of \((E,k,d)\), by ordinary real forward continuity on fixed domains and smooth convergence of the deformations. Normal-family compactness, uniqueness on the real collar, and analytic continuation on the connected product give local convergence of the entire sequence and of its derivatives, including in both face charts. This does not require a continuous choice of eigenvectors through a multiplicity. Beyond \(B\) the true exterior convergence holds on compact sets by the fixed-domain outgoing solution. All hypotheses of the preceding comparison now hold. A sequence violating the uniform theorem would have \(\|g_j\|_{Q_S}\to0\) and, by compactness, such a convergent parameter subsequence. This proves the theorem.

The argument leaves arbitrary smooth references open. The analytic band is used to follow the measured outgoing field through both sides of the focal disk. The proof of the line obstruction needs the full upper and lower actual germs and the original complex far-field equality.
