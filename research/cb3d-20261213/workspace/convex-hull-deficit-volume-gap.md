# A uniform spectral volume gap for arbitrary hidden chambers and convex hull deficits

## Statement

Fix \(k>0,d\in S^2\). Suppose two original CB materials \(A,B\), with arbitrary allowed topology and connected own fluids \(G_A,G_B\), give the same full complex far field for the unit incident \(e^{ikd\cdot x}\). Let \(E\) be the unbounded common-fluid component and \(N_j\) the number of connected components of \(Q_j=G_j\setminus\overline E\). Put \(H_j=\operatorname{conv}\bar j\), \(\delta_j=|H_j\setminus\bar j|\). Define a universal three-dimensional number
\[
       \gamma_3=\left[\min\{\lambda_3(O): O\ \text{quasi-open in }\mathbb R^3,\ |O|=1\}\right]^{3/2},
\]
using the Dirichlet spectrum with multiplicities. It satisfies \(\gamma_3>8\pi^4/3\). Each of \(N_A,N_B\) is finite, and for \((j,l)=(A,B),(B,A)\),
\[
 \frac{\gamma_3 N_j}{k^3}\ \le\ |Q_j|\
      \le \delta_j+|H_l\setminus H_j|\
      \le \delta_j+|H_l\setminus C(F)| .
\]
Here \(C(F)\) is the intersection of the convex hulls of real compact supports of all outgoing free-space compact-distribution representations for the one common FF4. Lebesgue volume is used throughout. In particular the two inequalities \(\delta_j+|H_l\setminus H_j|<\gamma_3/k^3\) force \(A=B\), with no diameter, curvature, common-fluid connectivity or topology bound. For either single side such an inequality forces \(l\subset j\) as open materials. The strict universal improvement over the two-ball volume need not be evaluated numerically.

In particular, let \(A\) be any translated, rotated and scaled \(D_m=\{\sum x_i^{2m}<1\}\) with scale \(s\), and use the physical convex-source bound \(c_A+b_m(\bar A-c_A)\subset C(F_A)\) proved by the complex Fermat wall paths, where \(b_m=1-O(m^{-1})\) and \(c_A\) is its center. If a possibly nonconvex original CB competitor fails to contain \(A\) but matches its one measured pattern, then
\[
             \delta_B\ \ge\ \gamma_3/k^3-(1-b_m^3)|A|.
\]
Consequently for fixed bounded \(ks\), at increasingly large \(m\) a genuinely noncontaining competitor must have a convex-hull deficit of at least \((\gamma_3-o(1))/k^3\), including competitors with hidden common-fluid components. A smaller deficit forces containment, and forces equality if also \(|B|\le |A|\).

## Proof

**The uniform constant.** Bucur proved existence of a unit-volume quasi-open minimizer for each Dirichlet eigenvalue on all of Euclidean space. Apply this theorem at index three in dimension three. The minimum for \(\lambda_2\) at unit volume is attained by two disjoint equal balls and is \(2^{2/3}\lambda_1(B_1)\), where \(B_1\) denotes a ball of volume one. Equality permits the usual sets of zero capacity, which leave the variational spectrum unchanged. For the implication needed here one can also work with Lebesgue representatives. On a quasi-open set realizing the minimum of \(\lambda_2\), take an eigenfunction at \(\lambda_2\) orthogonal to the positive first state on its supporting component, or the two independent first states if the bottom is already repeated. There are two nonzero disjointly supported real test states (positive and negative parts, or the two first states), each with Rayleigh quotient at most \(\lambda_2\). Equivalently this is the usual nodal proof of the Hong–Krahn–Szegő inequality on the quasi-open Dirichlet energy space. Faber–Krahn forces each support to have volume at least \(1/2\) at equality. They exhaust the allowed volume and are balls up to null sets by the equality case of Faber–Krahn. Hence every energy-space function of the optimizer vanishes a.e. outside these two balls. Such \(H^1\) functions belong to the Dirichlet space on their disjoint union, by zero exterior trace on the smooth sphere boundaries away from a possible tangency point, which has zero \(H^1\) capacity in dimension three. Thus even a possible null-set change in the optimizer cannot place its third eigenvalue below the third eigenvalue of the two balls.

For detail on the disjoint test states if \(\lambda_1<\lambda_2\) and a second eigenfunction has only one sign, choose a nonnegative ground state; orthogonality then gives disjoint supports for the two. If a ground eigenvalue is repeated, a sign-changing real eigenfunction gives the two disjoint parts, or two nonnegative orthogonal eigenfunctions give the assertion. All support statements here can be read as positivity domains of the nonnegative Sobolev test functions and their quasi-continuous representatives. The first-eigenvalue inequality and its equality case also follow directly from the functional Faber–Krahn inequality applied to each zero-extended nonnegative test.

If the \(\lambda_3\) minimum equalled the \(\lambda_2\) minimum, its attained optimizer would minimize \(\lambda_2\), by \(\lambda_2\le\lambda_3\). On two equal balls the first eigenvalue has multiplicity exactly two and the third is strictly larger. The preceding space inclusion contradicts equality. Therefore the gap is uniform, rather than merely strict separately for each test domain. The first eigenvalue of a three-dimensional radius-\(r\) ball is \(\pi^2/r^2\); hence the three-halves power of the two-ball minimum at volume one is \(8\pi^4/3\). We do not need the shape of the third-eigenvalue optimizer. Primary sources for the attained minimum and spectral inequalities are [Bucur, Minimization of the k-th eigenvalue of the Dirichlet Laplacian](https://cvgmt.sns.it/media/doc/paper/1792/lbk-bucur.pdf) and [Brasco and Pratelli, Sharp stability of some spectral inequalities](https://cvgmt.sns.it/media/doc/paper/1034/brascopratelli_SI_revised.pdf).

**Physical comparison components.** Each component \(V\) of \(Q_j\) is open, connected and bounded. The boundary of \(V\) in \(G_j\) lies on the other wall at \(\partial E\): the common fluid is open with locally connected small balls, so a common fluid point cannot be approached by one component while belonging to another. All other boundary points of \(V\) lie on the true \(j\)-wall. Equality of data gives equality of the two physical fields on \(E\) by Rellich. It follows by continuity from that component, and by the actual own-wall zeros, that the restriction \(U_j|_V\) vanishes continuously on the whole boundary. No equality of the fields on another common component is used. Its two real quadratures are \(H^1(V)\) by smoothness up to each true wall on bounded sets. Truncating at \(\pm\epsilon\) gives compactly supported approximants converging in \(H^1\), hence membership in \(H^1_0(V)\). The weak Helmholtz equation puts each in the \(k^2\) Dirichlet eigenspace. They are independent: a vanishing fixed real phase projection on the open \(V\) would vanish throughout the connected \(G_j\) by continuation, whereas along rays at infinity the nonzero oscillating phase projection of the unit incoming plane cannot be canceled by \(O(1/r)\). On the connected \(V\) the first Dirichlet eigenvalue is simple (positivity of the ground state and the strong maximum principle), also for an irregular bounded open set. Thus \(\lambda_1(V)<k^2\) and \(\lambda_3(V)\le k^2\). Dilation to unit volume gives \(|V|\ge\gamma_3/k^3\). This uses the historical third-eigenvalue observation from M52, full written proof in git blob 17730eaba; its strict two-ball volume is strengthened by the preceding attained-minimum argument. Summing disjoint component volumes gives the first bound and finiteness.

**Covering all the hidden space.** Every real \(x\notin H_A\cup H_B\) admits strict separating planes for \(x\) and the two compact convex hulls. Pick a real nonzero vector perpendicular to both plane normals. Its whole line through \(x\) remains in both strict outer halfspaces, hence in the common fluid, and reaches infinity. Therefore every \(Q_j\) lies in \(H_A\cup H_B\), up to no omitted open points. Because \(Q_j\subset G_j\), its portion in \(H_j\) has volume at most \(\delta_j\); its remaining portion lies in \(H_l\setminus H_j\). The genuine physical conormal layer of each body has its support on that body's complete compact wall and represents its scattered field. Thus \(C(F)\subset H_j\cap H_l\), giving the last inequality even if the intersection of all source hulls is small.

If \(l\) has a material point outside \(\bar j\), then a small open ball in \(l\cap G_j\) is disjoint from \(\overline E\), hence \(N_j\ge1\). Consequently \(N_j=0\) forces \(l\subset\bar j\), and \(l\) open plus \(\operatorname{int}\bar j=j\) gives the inclusion of materials. Applying both sides proves the geometric uniqueness criterion. For the claimed Fermat consequence substitute \(H_A=\bar A\) and the enclosed homothet; the volume removed is at most \((1-b_m^3)|A|\). Since the normalized Fermat volume is at most 8 and \(ks\) is bounded, \(k^3(1-b_m^3)|A|=o(1)\). Strict proper inclusion of regular open smooth bodies has positive volume difference. This proves the last assertion. The full derivation of the physical Fermat bound used only in this application is appended.

### Physical Fermat source bound and its proof

Fix the physical wave number \(k>0\) and unit incident direction \(d\). Let \(D_m=\{x:\sum_{i=1}^3 x_i^{2m}<1\}\), \(m\ge2\). Define \(p_m=2m,\ q_m=p_m/(p_m-1),\ \phi_0=\pi/(4m),\ \eta_m=\tan\phi_0/\sqrt{1-\tan^2\phi_0}\), write \(h_m=[2\cos(\pi/4+\pi/(4(2m-1)))]^{1-1/(2m)}\), and put
\[
 b_m=\frac{h_m}{\sqrt2}\left(1-\frac{\eta_m}{\sqrt2}\right),\qquad
 L_m=\sqrt{\frac23}\frac{b_m}{1-b_m}.
\]
For the actual single FF4 of \(D_m\) the intersection \(C(F)\) of the convex hulls of **all** compact supports of outgoing free-space source distributions for \(F\) satisfies
\[
             b_m\bar D_m\ \subset\ C(F)\ \subset\ \bar D_m .
\]
One has \(0<b_m<1,\ b_m=1-O(1/m)\), and \(C(F)\) tends to the entire closed unit cube in Hausdorff distance as \(m\to\infty\), uniformly in both \(k>0\) and \(d\). In fact an explicit \(O(1/m)\) Hausdorff bound holds uniformly. The same inclusions hold about the true center and in the true frame after any Euclidean similarity.


We include the full physical source-contact proof below. It guarantees, for every compact real source support \(K\) realizing \(F\), every \(-1<t<1\), each signed coordinate bisector \(n=(\pm e_i\pm e_j)/\sqrt2\) and the remaining axis \(e_\ell\), a point \(y=u n+w e_\ell\in K\) with
\[
         u\ge h_m(1-t^{2m})^{1/(2m)},\qquad |w-t|\le\eta_m u.
\]
This simultaneously accounts for the access ray and the real characteristic circles on the complex wall curve. It applies to arbitrary finite-order sources, hence in particular to any matching physical complete wall source.

For a unit vector \(\xi\), write its ordered component magnitudes as \(a\ge b\ge c_0\ge0\). Choose \(i,j\) carrying its two largest magnitudes, and signs so \(\xi\cdot n=(a+b)/\sqrt2\). Given \(0\le v<1\), let \(t\) have magnitude \(v\) and the sign of \(\xi_\ell\) (arbitrary if that component is zero). At the supplied point,
\[
 h_K(\xi)\ge \xi\cdot y
 \ge c_0 v + h_m\big((a+b)/\sqrt2-\eta_m c_0\big)(1-v^{2m})^{1/(2m)} .
\]
The parenthetical coefficient is positive: \(a+b\ge2c_0\), \(\eta_m<1\), and not all components vanish. Maximizing over \(v\) by \(\ell^p\) duality gives the \(q_m\) norm of \(c_0\) and \(h_m((a+b)/\sqrt2-\eta_m c_0)\). The latter is at least \(b_m(a+b)\), hence at least \(b_m(a^{q_m}+b^{q_m})^{1/q_m}\). The expression for \(h_m\) implies \(0<h_m\le 2^{1/2-1/(2m)}<\sqrt2\) (or evaluate the minimum at the real starting point in the appended proof). Also \(0<\eta_m<1\). Thus \(0<b_m<1\) and
\[
                     h_K(\xi)\ge b_m\|\xi\|_{q_m}
                              = h_{b_m\bar D_m}(\xi).
\]
Intersection over all \(K\) gives the lower inclusion. The genuine wall source supplies the upper one. In the closed formula for \(h_m\), \(\pi/[4(2m-1)]=O(1/m)\), \(\log h_m=\log\sqrt2+O(1/m)\) and \(\eta_m=O(1/m)\). Finally \(3^{-1/(2m)}[-1,1]^3\subset\bar D_m\subset[-1,1]^3\). Squeezing between concentric cubes gives the uniform rate, including for arbitrary varying \(k,d\).




In this appendix \(r(\phi)=[(1-t^{2m})/(2\cos(2m\phi))]^{1/(2m)}\), \(c(\phi)=\sqrt2r(\phi)\cos\phi\), \(b(\phi)=\sqrt2r(\phi)\sin\phi\), \(0\le\phi<\phi_0\). The test consists of the real ray \(u n+t e_\ell,\ u\ge c(0)\), and the real circles of radius \(b(\phi)\) about \(c(\phi)n+t e_\ell\) in the plane spanned by \(n,e_\ell\). Here \(p=e^{ikd\cdot x}\).



The reference is a bounded smooth connected convex body with smooth connected entire wall and connected own exterior, since its radial level function is positive homogeneous and the level gradient is nonzero. Translate and change orthonormal coordinates as needed; we prove the result in the displayed frame. Write \(s_f(x)=\langle f(y),\exp(ik|x-y|)/(4\pi |x-y|)\rangle\) for the outgoing potential of the source supported in \(K\). In the real unbounded component of \(G_{D_m}\setminus K\) it equals the actual scattered field by Rellich and continuation from infinity.

Fix \(n,t\) as in the statement, recording the signs by \(s_i,s_j\in\{\pm1\}\). On the complexified wall consider the exact curve
\[
  z(\phi)=s_i e_i\,r(\phi)e^{i\phi}
            +s_j e_j\,r(\phi)e^{-i\phi}+t e_\ell .
\]
Indeed \(z_i^{2m}+z_j^{2m}+z_\ell^{2m}=1\). The curve starts at the real wall point \(y_0=c(0)n+t e_\ell\) and leaves every compact set at the other end since \(r\to\infty\). It is real-analytic along every finite subarc, and lies on the smooth complexified wall there because its first two coordinates are nonzero. Its real part is \(c(\phi)n+t e_\ell\) and its imaginary part is \(b(\phi)(s_i e_i-s_j e_j)/\sqrt2\). Consequently for real \(y\), the kernel discriminant \(Q_y(z)=(z-y)\cdot(z-y)\) vanishes precisely on the indicated circle when \(\phi>0\), by taking real and imaginary parts. At \(\phi=0\) it vanishes only at \(y_0\).

If \(K\) avoids both the ray and the circles, the open real ray beyond \(y_0\) stays outside \(D_m\) and reaches infinity without meeting \(K\). A small ball about \(y_0\) misses the compact \(K\), and the exterior side of a small wall chart there is in the same unbounded common fluid with the exterior of the sources. Hence the physical real-germ trace of \(p+s_f\) on that chart vanishes. Its sharp \(p^\#+s_f^\#\), where the sharp means conjugating the coefficients and the real restriction, has zero trace as well. Both complexified restrictions vanish as holomorphic germs on the wall, by identity on a maximally totally real surface patch.

On any compact initial segment of the displayed curve, \(Q_y(z)\) is nonzero uniformly for \(y\in K\). Both restrictions continue along this segment using the square root pulled continuously from its positive value at the real starting point. To verify compatibility for a distributional source, subdivide the compact target segment into finitely many target neighborhoods so that the previous smooth source-dependent roots continue uniquely near the compact \(K\). This may also be done on a slightly enlarged compact source neighborhood by the uniform nonvanishing. The locally transported kernel is holomorphic in target and smooth in real sources with all finite derivatives, so distributional pairing transports the holomorphic germ. The sharp uses the negative exponential and conjugated source with the same initially positive real root. Thus the two continued zero traces persist along every finite part of the curve; no assumption about either field on another global sheet is needed.

Along the escaping end one has
\[
       z\cdot z= 2r^2\cos(2\phi)+t^2\in\mathbb R,\qquad
       Q_y(z)= 2r^2\cos(2\phi)+O_K(r).
\]
Here \(\cos(2\phi)\) stays bounded below by the positive \(\cos(2\phi_0)\) since \(m\ge2\). Every determination of \(\sqrt{Q_y}\), uniformly in a fixed bounded real neighborhood of \(K\), has modulus at least \(c r\) and imaginary part bounded by a constant there. This follows by expanding around the positive square root of \(2r^2\cos(2\phi)\), up to sign. The first real source derivatives of either root are \(O(1)\), and each order \(j\ge2\) is \(O_j(r^{1-j})\), by differentiating the square root of the quadratic. Signs of the continued branches do not affect these bounds. Consequently both transported kernels and all their finitely many needed source derivatives are \(O_{K,k,j}(1/r)\). More explicitly choose an initial compact curve segment past which the above positive-leading estimate holds on a fixed bounded neighborhood, then shrink the neighborhood of \(K\) for that compact initial segment. The two determinations already reached near \(K\) remain locally constant signs relative to the principal root throughout the tail on this fixed neighborhood. A single cutoff and the finite-order seminorm for the compactly supported distribution now give \(s_f(z),s_f^\#(z)=O(1/r)\) on their respective transported germs. But \(p(z)p^\#(z)=1\) identically. The two zero traces would make this product \(O(r^{-2})\), a contradiction. This proves the exact real support contact. It used neither symmetry of the prescribed direction nor a limit in frequency.

For a circle point \(y=u n+w e_\ell\) with center \(c n+t e_\ell\) and radius \(b\), one has \(u\ge c-b>0\) and \((u-c)^2+(w-t)^2=b^2\le(\tan\phi_0)^2c^2\). Maximizing the quadratic upper bound in \(c\) at fixed \(u\) gives \((w-t)^2\le\eta_m^2u^2\). The ray obeys the same inequality. For the other lower bound minimize \(c-b\) over \(\phi\). Apart from the constant \(\sqrt2[(1-t^{2m})/2]^{1/(2m)}\), the function is \((\cos\phi-\sin\phi)(\cos(2m\phi))^{-1/(2m)}\). Its logarithmic derivative is \(\tan(2m\phi)-\tan(\pi/4+\phi)\), negative then positive with its only zero at \(\pi/[4(2m-1)]\); the endpoint limit at \(\phi_0\) is infinite. At the minimizer \(\cos\phi-\sin\phi=\sqrt2\cos(2m\phi)\). Substitution yields \((1-t^{2m})^{1/(2m)}h_m\). The starting ray gives at least this same bound.

Set \(t=0\). For each real unit vector \(\xi\), let its component magnitudes, in descending order, be \(A\ge B\ge C\ge0\). Choose the pair \((i,j)\) carrying the largest two magnitudes and their signs so that \(\xi\cdot n=(A+B)/\sqrt2\). The support point just proved for this cap satisfies
\[
        \xi\cdot y
        \ge u\left((A+B)/\sqrt2-\eta_m C\right)
        \ge h_m\min\{1/\sqrt2,(\sqrt2-\eta_m)/\sqrt3\}.
\]
For the last step the linear functional \(L(A,B,C)=(A+B)/\sqrt2-\eta_m C\) on this ordered cone has \(L(v)/|v|\) taking values \(1/\sqrt2,1,(\sqrt2-\eta_m)/\sqrt3\) on its three generating rays \((1,0,0),(1,1,0),(1,1,1)\). The minimum of those three values is positive since \(m\ge2\). By linearity, nonnegative combination and the triangle inequality it lower bounds \(L(v)/|v|\) everywhere in the cone. The support function inequality in all real directions gives the closed ball of radius \(h_m\min\{1/\sqrt2,(\sqrt2-\eta_m)/\sqrt3\}\) centered at zero in the convex hull of compact \(K\). An original CB competitor supplies its complete compact conormal single-layer source by zero extension of its total field (the precise sign is immaterial to the support). If its closure is in \(\rho\bar D_m\), the maximum \(n\cdot y\) there is \(\rho 2^{1/2-1/(2m)}\) by Hölder, while the required planar support contact has \(n\cdot y\ge h_m\). This excludes the indicated range. A rigid motion transports the entire proof and scaling changes all real support lengths by the scale factor. The argument and constants hold for every real \(k>0\) and every unit direction, with the exact physical incident coefficient.
