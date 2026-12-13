# Single-plane separation of fixed twisted torus profiles under a vertical normal condition

**Status.** Author-side partial theorem. The two materials and their scattering problems are three-dimensional. The separation threshold depends on the fixed pair. The unrestricted CB statement is OPEN and NOT_LEAN_FORMALIZED.

Fix \(k>0\), and rotate coordinates so that the prescribed plane is \(p(X)=e^{ikX_3}\). Let \(P,Q\subset\mathbb R^2\) be distinct bounded smooth Jordan domains and \(M_\phi\in SO(2)\) a smooth periodic family such that \(M_\phi^Te_z\) takes infinitely many values. In meridian coordinates \(s=(x,z)\), use the entire swept materials
\[
 D_R=\{X_R(\phi,s):s\in D,\ \phi\in S^1\},\qquad
 X_R(\phi,s)=((R+(M_\phi s)_x)\cos\phi,\,
              (R+(M_\phi s)_x)\sin\phi,\,(M_\phi s)_z).
\]
Here \(D=P,Q\). Let \(n_D(s)\) be the meridian material-outward normal. Suppose that on both profiles
\[
       (M_\phi s)_z (M_\phi n_D(s))_z\ge 0
             \qquad(s\in\partial D,\ \phi\in S^1).                    \tag{1}
\]
Then their exact full complex far fields under the prescribed single plane differ for every sufficiently large \(R\). Furthermore the set of exact matching radii is finite on each \([R_{\rm lo},\infty)\) on which \(R_{\rm lo}>\max_{D,\phi,s\in\bar D}[-(M_\phi s)_x]\). Both materials are smooth solid tori, have connected boundaries, and have connected exteriors. The assertion permits nested and overlapping profile pairs.

## Uniform physical conormal estimate

Write \(U_R=p+u_R^s\) for the total and \(q_R=\partial_\nu U_R\) for its physical outward normal derivative. We prove
\[
             M_R:=R^{-1}\int_{\partial D_R}|q_R|\,dS\ \le C R^2 .
                                                                         \tag{2}
\]
At a point \(X_R(\phi,s)\), put \(\rho=R+(M_\phi s)_x\) and \(\kappa=(M_\phi n_D)\cdot M_\phi' s\). In the radial-vertical meridian frame, augmented by the unit azimuthal direction \(e_\phi^{\rm az}\), the true normal is
\[
          \nu=\frac{M_\phi n_D-(\kappa/\rho)e_\phi^{\rm az}}
                        {\sqrt{1+(\kappa/\rho)^2}} .
\]
The azimuthal summand is horizontal, so (1) gives \(X_3\nu_3\ge0\). Dilate by \(Y=X/R\). For all large \(R\) the scaled material \(\widetilde D_R\) is compactly contained in \(B_2\), and \(Y_3\nu_3\ge0\) on its entire wall.

We use the explicit bulk estimate of Chandler-Wilde, Spence, Gibbs and Smyshlyaev in the scaled exterior. In their Definition 1.4 take the same cutoff \(\chi\) for every \(R\), zero up to \(r_0=2\), one from \(r_1=5\), strictly increasing between them, and with \(c_\chi=\sup r\chi'(r)<4\). Their Lemma 1.7 constructs such a cutoff since \(5>2e^{1/4}\). Their multiplier on the wall is \(Y_3e_3\), with nonnegative normal component by (1), so Remark 1.8(i) applies for all these smooth materials. Choose the same truncation radius \(T=12>\max(5,\sqrt{13}\,2)\). For the scaled wave number \(K=kR\), every outgoing zero-Dirichlet solution of \((\Delta+K^2)w=-f\) with \(f\) supported in \(6\le|Y|\le7\) satisfies, uniformly for large \(R\),
\[
       \|w\|_{H^1_K(B_T\setminus\overline{\widetilde D_R})}
               \le C K\|f\|_{L^2},\qquad
       \|v\|_{H^1_K}^2=\|\nabla v\|_2^2+K^2\|v\|_2^2.               \tag{3}
\]
Uniformity as the scaled cross-section thins follows directly from their Lemma 3.5, equation (3.22). Its coefficient of the full squared bulk norm is \(5q^2/(128K^2r_0^2)\), \(q=(4-c_\chi)/8>0\). The coefficients of the source norms depend only on \(q,r_0,r_1,T,\|\alpha\|_\infty\), where \(2\alpha=\operatorname{div}Z-q\chi\) uses the fixed multiplier. The \(\chi^{-1}\)-weighted source norm equals its unweighted norm on this annulus. Their lower threshold (3.20) uses only these fixed radial choices and derivatives of \(\alpha\). Indeed \(m_\alpha(r)=\sup_{B_r}\Delta\alpha\) is continuous and vanishes at \(r_0\), so a single \(r_*>r_0\) works in (3.19), with \(\chi(r_*)>0\); also \(\chi(2r_0)>0\). This verifies (3) without an obstacle-dependent estimate on the rescaled boundary trace. [Chandler-Wilde et al., Lemmas 1.7 and 3.5, equations (3.17)–(3.22) and (3.30)](https://arxiv.org/pdf/1708.08415)

Choose a smooth radial function \(\psi=1\) on \(B_6\), zero outside \(B_7\), and set
\[
      w(Y)=u_R^s(RY)+\psi(Y)e^{iK Y_3}.
\]
It is outgoing, zero on the scaled wall, and equals \(U_R(RY)\) in \(B_6\). The source consists of \(-(\Delta\psi)e^{iK Y_3}-2iK(\partial_3\psi)e^{iK Y_3}\), whence \(\|f\|_2\le C(1+K)\). Thus (3) gives \(\|w\|_2\le CK\), \(\|\nabla w\|_2\le CK^2\). Scaling back the two terms separately, with volume factor \(R^3\) and gradient factor \(R^{-1}\), gives
\[
       \|U_R\|_{H^1(B_{3R}\setminus\bar D_R)}\le C_k R^{5/2}.        \tag{4}
\]

The original walls have fixed-size local boundary charts with uniform \(C^{1,1}\) bounds. To see this, parametrize by meridian arclength and by \(\ell=R(\phi-\phi_0)\) near each center. The two coordinate tangent lengths are bounded above and below, their Gram determinant is bounded below, and second derivatives are uniformly bounded. Any second surface point within distance \(\epsilon\) of the center has wrapped angular difference \(O(\epsilon/R)\) by the cylindrical distance formula. Its meridian coordinate is \(O(\epsilon)\) from the original meridian point, hence belongs to the same fixed smooth embedded arc for sufficiently small \(\epsilon\). These facts give one-sided graph charts on uniform balls. Select a maximal fixed-radius separated set of centers to give a cover whose enlarged balls have bounded overlap, by three-dimensional ball packing.

On a smaller half-chart, local Dirichlet \(H^2\) regularity for \(\Delta U_R=-k^2 U_R\), followed by the first-derivative trace estimate, bounds \(\|q_R\|_{L^2}\) there by \(C_k\|U_R\|_{H^1}\) in the enlarged chart. The constants are uniform because the physical chart radius, ellipticity and Lipschitz bounds of its flattened coefficients are uniform and \(k\) is fixed. Summing squares and using (4) yields \(\|q_R\|_{L^2(\partial D_R)}\le C_kR^{5/2}\). The wall area is \(O(R)\) by the Jacobian \(\rho\sqrt{1+(\kappa/\rho)^2}\) in azimuth and meridian arclength. Cauchy–Schwarz gives (2).

## Separation and possible finite radii

For a fixed test \(h\in C^\infty(S^1)\) and fixed exterior meridian point \(y\), the all-order torus comparison, equation (5), applied with \(N=5\), gives
\[
 \left|\int h(\phi)\big[U_R(X_R(\phi,y))-u_D^{M_\phi^Te_z}(y)\big]\,d\phi\right|
       \le C R^{-1/2}+C R^{-5/2}M_R
       \le C' R^{-1/2}.                                                \tag{5}
\]
Here \(u_D^{d_\phi}\) denotes the two-dimensional sound-soft total for the plane \(e^{ikd_\phi\cdot s}\). The physical total in (5) uses only the single original incident direction. [All-order torus comparison](resume-twisted-ring-all-orders-06.md)

There are \(h,y\) for which the limiting integrated difference for \(P,Q\) has positive modulus. Indeed equality on the common planar exterior for every \(d_\phi\) gives linearly independent Dirichlet eigenfunctions on the same bounded comparison chamber for infinitely many distinct directions. Independence follows from continuation to the own exterior and mean-square independence of distinct plane waves there. Compactness of the Dirichlet resolvent on the bounded chamber gives the contradiction. The planar discrepancy persists for \(\phi\) near a witness by continuity, giving the test \(h\). The observation points \(X_R(\phi,y)\) belong to the unbounded common fluid for all large \(R\), as shown by sweeping a fixed planar escape path at each azimuth. Equation (5) for the two materials therefore forces a nonzero integrated difference of their *physical* total fields for every sufficiently large \(R\). Rellich's lemma gives the asserted full far-field separation. [Planar comparison chamber and escape path](resume-twisted-ring-pressure-05.md)

For completeness the physical far-field difference at any fixed observation angle is real analytic in \(R\) on the open interval of positive swept radii specified in the statement. Near any \(R_c\) in that interval, translate radially by \((R-R_c)b(X)e_\rho\), using a smooth \(b\) supported away from the axis and infinity and equal to one near the two reference walls. For sufficiently small \(|R-R_c|\) this is a diffeomorphism carrying each wall to the required wall. On a fixed enclosing ball with the exact outgoing spherical Dirichlet-to-Neumann condition, the pulled-back variational operator depends analytically on the scalar radius, by the formulas for its inverse Jacobian and determinant. The fixed outer boundary incident forcing is unchanged. Exterior Dirichlet uniqueness and Fredholm solvability give a bounded inverse at \(R_c\), hence an analytic inverse near \(R_c\) by the convergent operator Neumann series. The far-field evaluation is a bounded linear function of the field's outer Dirichlet trace after subtracting the prescribed plane, by outgoing propagation from the fixed sphere. Choose an observation angle at which the patterns differ at one sufficiently large radius. The analytic scalar function obtained in this way has isolated zeros. Compactness gives finitely many on \([R_{\rm lo},R_*]\), and the separation already proved rules out all exact matches beyond a sufficiently large \(R_*\).

## Explicit nonaxisymmetric nested pair

In the meridian plane take polar graphs \(r_j(\theta)=j+f_j(\theta)\), \(j=1,2\), where each \(f_j\) is a nonzero single smooth bump supported on a proper short arc contained in \(\sin\theta>3/4\), with \(\|f_j\|_{C^1}\le1/20\). Take \(M_\phi\) to rotate by \(a(\phi)=\delta\sin(2\phi)\), \(0<\delta\le1/20\). The two swept materials are strictly nested in the sense \(\bar P_R\subset Q_R\). In each circular part of a profile, the left side of (1) is \(r_j\sin^2(\theta+a)\). In a bump, the rotated vertical normal has the sign of \(r_j\sin(\theta+a)-r'_j\cos(\theta+a)>0\), since \(\sin(\theta+a)>0.70\) and \(r_j\ge0.95\). Thus (1) holds for every azimuth.

For large \(R\) each body lacks any continuous rotational axis. Each is invariant under the half-turn about the vertical axis because \(a(\phi+\pi)=a(\phi)\). A compact solid torus can have at most one continuous rotational axis. All axes contain its volume barycenter, and two different axes there generate \(SO(3)\). A radially invariant material with smooth connected boundary is a ball, which excludes this topology. The half-turn must therefore preserve any putative axis as an unoriented line. Its direction is vertical or horizontal. A vertical invariant line must coincide with the vertical center axis, which the varying single-bump meridian rules out. A horizontal rotational axis would rotate a horizontal separation perpendicular to that line into vertical separation by a quarter-turn. The material contains the major circle \(\{(R\cos\phi,R\sin\phi,0)\}\), whereas its vertical thickness stays bounded. This excludes a horizontal axis for large \(R\).

The resulting exact pairwise exclusion applies to a class of integrated materials under one prescribed plane. It gives no bound on the number of candidates over all smooth three-dimensional obstacles and leaves individual possible matching radii in this class to further analysis.
