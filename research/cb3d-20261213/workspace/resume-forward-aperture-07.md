# One forward angular band and two complete sound-soft walls

For \(k>0\), \(d\in S^2\), put \(p(x)=e^{ikd\cdot x}\) and \(Hh(x)=\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,d\sigma(\omega)\), with ordinary area measure. Fix \(0<\alpha<\beta<1\), including arbitrarily narrow bands with \(\alpha\) arbitrarily close to one.

**Result subject to the historical central section.** The corrected C095 local-input section and its two control-loop estimates imply the existence of a smooth zonal \(h\), supported in \(\{\alpha\le\omega\cdot d\le\beta\}\) and real analytic in the interior of the band, with the following property. Two strictly nested bounded materials \(A\Subset B\), each diffeomorphic to a ball and bounded by a single embedded real analytic sphere of revolution, have identical nonzero outgoing scattered fields in the exterior of \(B\) for the same incidence \(p+Hh\). The interior fluid shell has the two complete zero traces. Each obstacle has connected exterior. The angular measure of the incident field has exactly one atom of mass one at \(d\). The continuous density can alternatively be analytic on the *whole* open forward hemisphere and smooth on the sphere, with support in the closed forward hemisphere.

The deduction from the two historical interfaces, the restricted-support approximation, and the energy and spectrum calculations are given below. Global angular real analyticity has a different consequence. A density real analytic on all of the connected sphere and zero on an open hemisphere vanishes identically. That reading gives precisely the original single-plane problem. The original problem remains **OPEN / NOT_LEAN_FORMALIZED**.

## Provenance and exact interfaces

The full corrected source is the Git blob **aad2488611d5e0b451474284eecbd49bc3db2687** in the local bare repository *history.git*, SHA-256 **cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff**. It is the C095 *CORRECTED_PROOF_MINIMAL.md*. The companion statement *A continuous section of the central two-wall problem* is blob **e06af665f52f2aa49f4f700d5cabad77438100bb**, SHA-256 **f5e34dd2ac699929e7b6aafac5fc625fc54e1c487740805337fc5919f574fe75**. Either can be read with *git --git-dir=history.git cat-file -p* followed by the blob ID. The pre-erratum C093 proof has SHA-256 **77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f**. The historical C095 review-status blob **6b71860d670e5831c23ba6804b101cf9993d776f** records an editorial-equivalence and package-completeness review, publication status NOT_SENT_NOT_PUBLIC and formal status NOT_FORMALIZED. This audit checks which mathematical interfaces the corrected proof supplies and how the deduction uses them. It does not independently recertify each interval-arithmetic inequality in the historical infinite inverse.

1. **Spherical seed, Module I.C.** Scale to \(k=1,d=e_3\). Put \(H_\ell=j_\ell+i y_\ell\), \(\mu=x_3/r\), \(T=(-15+\sqrt{160\pi^2-375})/4\), \(a=-\pi+\sqrt{\pi^2+T}\), \(b=a+2\pi\), and \(\bar q=a/b\). The cylinder is \(\mathcal L=[.08,.09]\times(\mathbb R/2\pi\mathbb Z)\), \(\lambda=(u,\chi)\), \(\zeta=u+i/10\). The regular seed is
   \[
   q_0(\lambda)=e^{i\chi}\big[-iH_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P_3(\mu)\big].
   \]
   The total seed replaces each regular term by \(e^{i\chi}\phi_0\) or \(e^{i\chi}\zeta\phi_3P_3\), where \(\phi_\ell(r)=j_\ell(r)y_\ell(a)-y_\ell(r)j_\ell(a)\). Both radial factors vanish at both \(a,b\). In degree three this is the elementary identity \(2T^2+15T+75-20\pi^2=0\). The outgoing seed has degree-zero coefficient \(i e^{i\chi}j_0(a)\ne0\). The historical finite core and infinite-tail bound determine a real two-by-two matrix \(C(u)\) for the *full* plane mismatch. Solving all shifted rows of index at least three leaves rows one and two. The degree-zero real constraint is supplied by the physical shell flux. The rigorous endpoint bounds are \(\det C(.08)>53365\) and \(\det C(.09)<-41181\).

2. **Physical propagation and the real inverse, Module I.N,R.** For the common holomorphic meridian map \(\Phi\) on \(D_H=\{e^{-H}<|v|<e^H\}\), the two actual walls are the revolutions of its circles of radii \(Q\) and one. The shape norm is \(\max_{0\le j\le12}\sup_{\overline D_H}|(v\partial_v)^j(\Phi-bv)|\), with \(Q\) in a small compact interval \(I\subset(0,1)\) about \(\bar q\). Fix \(H_0>H_\infty>\max_{Q\in I}\log(1/Q)+\sigma_*\), \(\sigma_*>0\). The two angular widths at every step are \(\sigma=H-\log(1/Q)\) and \(H\). For \(Y_{\ell0}=\sqrt{(2\ell+1)/(4\pi)}P_\ell\),
   \[
   \|f\|_{\mathcal A_\tau^s}^2=\sum_{\ell\ge0}e^{2\tau\ell}(1+\ell)^{2s}|(f,Y_{\ell0})|^2,\qquad s_0=1/4 .
   \]
   The word *propagation* denotes the whole-wall outgoing Dirichlet solution for the true inner obstacle evaluated on the true outer wall. After the explicit meridian multipliers and \(Q^{-\mathcal N}\), where \(\mathcal N Y_{\ell0}=\ell Y_{\ell0}\), its map is an isomorphism on \(\mathcal A_\sigma^{s_0}\). Its unnormalized output has width \(H\). In R5–R9 the two controls \(Q_1(\lambda),Q_2(\lambda)\) are actual entire degree-one and degree-two incidences with real coefficients in each update. The real inverse maps the entire nonconstant projected output into \(\mathcal A_\sigma^{s_0}\times\mathbb R^2\); the outer normal displacement lies in \(\mathcal A_H^{s_0}\). For the high-row inverse the weighted tail has off-diagonal row sum below \(0.1\) and column sum below \(1.2\) past one uniform index, hence operator norm at most \(\sqrt{0.12}<1/2\). Its bounded solution agrees with the all-row solution, including its previously determined finite head. The degree-zero residual left by R9 lies in the real line \(\zeta\mathbb R\); the coefficient of that real scalar in the actual shell flux is nonzero at the base and stays separated from zero, as in R12–R14.

3. **A convergent two-wall update, Module I.J,K.** The J1 erratum is necessary. If \(D(z)=\Lambda_{X_z}-\Lambda_b\) and \(f_z=f\circ R_z\), then the physical variational argument bounds each \(\partial_z^jD(z):H^{1/2}\to H^{-1/2}\) by \(C\epsilon\). The differentiated output is bounded by \(C_r\epsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}}\). Rotation moments yield \(D:\mathcal A_\tau^{s_0+r}\to\mathcal A_\tau^{s_0+r-1}\) at the same angular width, for \(r=0,4\) as used in the proof. The resulting *actual* normal multipliers have input-driven bounds in \(\mathcal A_\sigma^{s_0+3}\) and \(\mathcal A_H^{s_0+3}\). These bounds require incident traces of order \(s_0+4\) on the intervening weighted circles. Pole disks have a fixed spatial margin. J uses the corrected domain \(H-3\delta\) for the twelve-derivative increment of the conformal map. With \(e_n=\|F_n\|_{\mathcal A_{H_n}^{s_0}}\) the full true outer trace, the iteration gives
   \[
   e_{n+1}\le C\delta_n^{-40}e_n^2,\quad
   \|\Phi_{n+1}-\Phi_n\|_{12,H_{n+1}}\le C\delta_n^{-15}e_n,\quad
   |\Delta Q_n|+|\Delta c_n|\le Ce_n .
   \]
   Here \(\delta_n=\delta_0 2^{-n-1}\), \(H_{n+1}=H_n-8\delta_n\), with limiting width as fixed above. Small \(e_0\) gives doubly exponential decay, summable increments and positive limiting separation. Each step imposes zero on the entire inner wall by solving the outgoing problem, and \(e_n\to0\) imposes zero on the entire limiting outer wall. The maps remain real-symmetric and small in the above norm, giving embedded near-round spheres with both poles and each entire meridian. Module I.J10 alone concerns a finite span of incidences. K computes for the converged section at \(q_\lambda=(1-t)q_0(\lambda)+tp\)
   \[
   c(q_\lambda,\lambda)=tC(u)(\cos\chi,\sin\chi)^T+O(t^2)
   \]
   uniformly on the cylinder. The first step gives the leading coefficient by the high-row inverse, the remaining steps contribute \(O(t^2)\). Both controls and the residual are evaluated on actual fields.

4. **The full input ball, Module II §§1–5.** The input norm necessary here is
   \[
   \psi_\ell(x)=(2\ell+1)!!\,j_\ell(r)P_\ell(x_3/r),\qquad
   X_L=\bigl\{\textstyle\sum a_\ell\psi_\ell:\ \sum_{\ell\ge0}|a_\ell|L^\ell<\infty\bigr\}.
   \]
   Its elements are complex valued. The physical solver regards the space as real. Choose \(L\) *after* fixing the geometry widths, with all complex rotated embeddings in a spatial compact \(|x|\le M\) satisfying \(3M<L\), with room for Cauchy estimates. The homogeneous harmonic-polynomial bound \((3M)^\ell\) and the Bessel radial series control these compositions and all required finite derivatives by \(\|g\|_{X_L}\). Thus the \(s_0+4\) incident traces of item 3 are controlled at the required widths, and the initial residual satisfies \(e_0\le C\|g-q_0(\lambda)\|_{X_L}\). Module II supplies one continuous selection
   \[
   (g,\lambda)\mapsto(A,B,c,w),\qquad
   \|g-q_0(\lambda)\|_{X_L}<\rho_0 ,
   \]
   uniform on \(\mathcal L\). Here \(c\in\mathbb R^2\), \(w\) is the *actual outgoing solution on the entire exterior of* \(A\), and \(g+c_1Q_1+c_2Q_2+w=0\) on \(\partial A\cup\partial B\). It also gives continuous Cauchy data for \(w\) on a fixed enclosing sphere and retains K's control expansion for this very selection. The subscript restriction in the former finite-span version of J does not supply this statement on its own. The extension uses only the incident traces, their outgoing Dirichlet responses, the local Helmholtz equation in the real shell, and the two controls. The statements on these four inputs and the common width occur in the full blob under “General local analytic input section”, §§2–5.

5. **The historical remote components.** Modules III through V concern actual additional common tori and a coupled return to an unmodified plane. Those obstacles comprise a central component and common remote components. The present argument uses none of III–V. It keeps both central materials single-component by prescribing the specified regular forward incident density. The root obtained below sets the two auxiliary control coefficients to zero. It does not set this forward density to zero.

## Approximation in the norm used by the section

With \(k=1\), let \(\rho=(x_1^2+x_2^2)^{1/2}\). The average of plane waves on the real latitude \(\omega_3=s\) is
\[
 V_s(x)=e^{isx_3}J_0(\sqrt{1-s^2}\,\rho)
       =\sum_{\ell\ge0}\frac{(2\ell+1)i^\ell P_\ell(s)}{(2\ell+1)!!}\psi_\ell(x).
\]
The last equality follows by longitude averaging of the plane-wave expansion and the addition theorem for spherical harmonics. The Bessel series removes the apparent square root. On each compact subset of the complex \(s\)-plane, the three-term Legendre recurrence bounds \(|P_\ell(s)|\le C^{\ell+1}\). The double factorial then gives uniform \(X_L\) convergence. In particular \(s\mapsto V_s\) is an entire Banach-valued map for *every already chosen finite* \(L\). [NIST DLMF, equation 10.60.7](https://dlmf.nist.gov/10.60.E7)

Define \(m(s)=\exp[-1/((s-\alpha)(\beta-s))]\) on \((\alpha,\beta)\) and zero off this interval. The fields
\[
 V[P]=\int_\alpha^\beta m(s)P(s)V_s\,ds,
 \qquad P\in\mathbb C[s],
\]
are dense in \(X_L\). To verify this, a continuous complex linear functional \(\Lambda\) annihilating them satisfies \(\int_\alpha^\beta m(s)P(s)\Lambda(V_s)\,ds=0\) for every polynomial. Polynomial approximation to \(\overline{\Lambda(V_s)}\) on the real interval gives \(\Lambda(V_s)=0\) there. Entire continuation gives the same equality for \(-1\le s\le1\). Termwise integration against \(P_n(s)\), by Legendre orthogonality, gives \(\Lambda(\psi_n)=0\) for every \(n\). The finite sequences are dense in \(X_L\). Hahn–Banach proves density, including for the underlying real norm since the subspace is complex linear. In area-measure normalization \(V[P]=H[m(\omega_3)P(\omega_3)/(2\pi)]\). For the whole-open-hemisphere assertion take \(m(s)=e^{-1/s}\) on \(s>0\) and zero on \(s\le0\), integrate on \([0,1]\) and use the identical proof. Composing this weight with \(\omega\mapsto\omega_3\) is analytic near the north pole as well.

## A simultaneous exact zero

Choose a sufficiently small \(0<t<1\) at which item 4 applies on the entire seed cylinder. At its endpoints in \(u\) the control loops have respective winding \(+1\) and \(-1\), by the determinant signs and the uniform expansion. Their distance from zero is positive for this *fixed* \(t\). Compactness of the parameter circles and continuity of the selected section give \(\epsilon_t>0\) such that every continuous perturbation \(v(\lambda)\) of sup \(X_L\)-norm less than \(\epsilon_t\) stays in the section on the whole cylinder, and the paths \(c(q_\lambda+\theta v(\lambda),\lambda)\), \(0\le\theta\le1\), avoid zero at both boundary circles. For example, failure of such a radius would yield perturbations tending to zero and a convergent subsequence of boundary parameters violating the positive margin.

Approximate just the two fixed fields \(j_0(r)\) and \(j_3(r)P_3(\mu)\) by two fields \(V[P_0]\) and \(V[P_3]\). The continuous seed coefficients are uniformly bounded, so their same linear combinations \(\widetilde q_0(\lambda)\) approximate \(q_0(\lambda)\) uniformly on the entire cylinder to arbitrary \(X_L\) accuracy. Write \(\widetilde q_0(\lambda)=H[mP_\lambda/(2\pi)]\). Choose the error \(\eta\) so that \((1-t)\eta<\epsilon_t\) and define \(g_\lambda=(1-t)\widetilde q_0(\lambda)+tp\). If \(c(g_\lambda,\lambda)\) never vanished, its normalization would homotope the \(+1\) loop to the \(-1\) loop. Hence some interior \(\lambda_*\) has \(c_1=c_2=0\). The whole-wall assertion of item 4 now applies to \(g_{\lambda_*}+w\). The fixed-sphere degree-zero outgoing coefficient remains nonzero by continuity from the compact seed cylinder, on choosing \(t\) and then \(\eta\) sufficiently small. Uniqueness of each exterior Dirichlet solution identifies \(w\) on the exterior of \(B\) with the scattered wave for \(B\).

Divide both solutions by the one fixed nonzero number \(t\). The complete traces remain zero, and \(w/t\) remains the same nonzero outgoing solution outside \(B\). The incidence is exactly
\[
 p+Hh,\qquad h(\omega)=\frac{1-t}{2\pi t}m(\omega_3)P_{\lambda_*}(\omega_3).
\]
The densities are smooth, with the stated support and analyticity. The division requires no uniform limit as \(t\to0\). Rotation taking \(e_3\) to \(d\) and spatial dilation by \(1/k\) give the assertion at the prescribed \(k,d\).

Two quantitative checks distinguish this solution from a single-plane collision. First, for the pure plane the degree-one far fields of the two seed balls differ, since \(|j_1(b)y_1(a)-j_1(a)y_1(b)|=(b-a)/(a^2b^2)>0\). Physical forward continuity near these smooth balls preserves a positive pure-plane discrepancy throughout sufficiently small neighborhoods. The actual pair can be kept there by the choices of \(t,\eta\). Second, let \(c_0=\min_{\lambda\in\mathcal L}\operatorname{dist}_{X_L}(q_0(\lambda),\mathbb Cp)>0\). This follows from compactness, the closedness of the complex line, and the nonzero degree-zero seed with no degree-one term, whereas the degree-one coefficient of \(p\) is nonzero. Since \(V_1=p\) and \(\sup_{[0,1]}\|\partial_s V_s\|_{X_L}=M_L<\infty\), every zonal cap density satisfies
\[
 \|Hh-(\textstyle\int h\,d\sigma)p\|_{X_L}\le M_L(1-\alpha)\|h\|_{L^1(S^2)} .
\]
Using \(\eta<c_0/2\) in this construction gives \(\|h\|_1\ge(1-t)c_0/[2tM_L(1-\alpha)]\). This bound refers to the approximants of the displayed nonplane seed and explains the cost of squeezing the aperture toward its single direction.

## Entire illumination, local current and physical evanescence

The *incident field by itself* has no open real surface of zeros for any \(h\in L^1(S^2)\) added to a unit atom. For completeness, put \(x=b+\lambda d\), real \(b\in d^\perp\), complex \(\lambda=s+iy\), and \(f=p+Hh\), \(f^\sharp(x)=\overline{f(\bar x)}\). As \(y\to-\infty\), \(e^{ky}f(b+(s+iy)d)\to e^{iks}\) uniformly in \(b,s\), by dominated convergence away from the area-zero pole \(d\). The reflected field is nonzero uniformly for large positive \(y\). On a bounded \(y\)-strip the regular term tends to zero at real spatial infinity, uniformly in \(y\), by approximation in \(L^1\) by spherical harmonics and compactness of the set of densities \(h(\omega)e^{-ky\omega\cdot d}\). Therefore the common roots of the two slices, for real \(b\), lie in a compact subset of \(d^\perp\times\mathbb C\). Their projection is locally the zero set of a real analytic resultant. Indeed choose a large circle containing all common roots and missing both individual slice zero sets at the basepoint; the argument principle, its power sums, and Newton's identities give two holomorphic monic polynomials for the enclosed roots in a neighborhood. The projected common set is compact, so a local real analytic description prevents it from containing an open subset of the connected plane. A real surface patch would either project submersively somewhere or have \(d\) tangent throughout. The second case gives a zero segment parallel to \(d\), then a whole complex zero line, contradicting the half-line estimate. A full proof also treats the constant-polynomial cases in [the archived entire-field result](./plane-regular-divisor.md). Thus the scattered field matters in the two-wall construction.

Purely forward incident directions permit negative *pointwise* longitudinal current. Take a nonnegative smooth weight \(a(s)\) supported on \([\alpha,\beta]\), of integral one, analytic in the band, and set \(\bar s=\int s a(s)\,ds\). For \(1<c<1/\bar s\), the unit atom plus the regular forward density giving \(I=p-c\int a(s)V_s\,ds\) has at the origin
\[
 J_d(I)=\Im(\overline I\,\partial_d I)=k(1-c)(1-c\bar s)<0
\]
after the usual rescaling of \(V_s\) to \(k,d\). For an upward propagating angular spectrum with square integrable transverse Fourier amplitude \(A(\xi)\), supported strictly inside \(|\xi|<k\), Plancherel instead gives a nonnegative *whole-plane* current proportional to \(\int\sqrt{k^2-|\xi|^2}\,|A(\xi)|^2\,d\xi\). The spatially uniform incident plane atom has infinite transverse integrated flux. On a bounded smooth shell with homogeneous Dirichlet eigenfield \(U\), \(\int J_d(U)=0\) follows by integrating \(\operatorname{div}[(d\cdot x)\Im(\overline U\nabla U)]\); this shell integral gives no pointwise sign.

Every nonempty obstacle under the original pure plane has an evanescent scattered spectrum above *any* plane that separates it from the observation half-space. In the convention \(w=e^{ikr}F(\widehat x)/(4\pi r)+O(r^{-2})\), write \(z=x\cdot n\), \(\xi\in n^\perp\), \(\gamma=\sqrt{k^2-|\xi|^2}\) with the outgoing root. For \(z>\sup_{y\in\overline D} n\cdot y\), the tangential Fourier transform of the outgoing layer potential is
\[
 \widehat w(\xi,z)=\frac{i\,e^{i\gamma z}}{2\gamma}
 F((\xi+\gamma n)/k).
\]
Indeed the transformed fundamental solution is \(i e^{i\gamma|z-z'|}/(2\gamma)\) by its derivative jump. The physical surface source is compactly supported and its Fourier transform gives the indicated holomorphic extension of \(F\) to the connected quadric \(\zeta\cdot\zeta=1\). For \(|\xi|>k\), \(\gamma=i\sqrt{|\xi|^2-k^2}\); the parametrization uses real values of two independent local holomorphic coordinates \(\xi\). Vanishing of the amplitude on any open evanescent sector would therefore force \(F\) to vanish identically, by the holomorphic identity theorem. Rellich and the nonzero trace of the pure plane on the sound-soft wall exclude this. Consequently the evanescent amplitude is nonzero on an open dense subset of \(\{|\xi|>k\}\), for every plane orientation. The same conclusion applies to the two-wall fields above because their far field is nonzero. Even above the entire scatterer the outgoing angular spectrum generally includes these decaying modes; the free real-direction forward incidence does not describe the full shell field. The detailed transform convention is also given in [the equivalent-source calculation](./exact-convex-source-faces-nonanalytic-wall.md).
