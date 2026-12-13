# The optical theorem is the only obstruction to prescribing finitely many angular measurements at a transverse conormal zero

## Statement

Let \(D\) be an original smooth sound-soft obstacle in three dimensions, \(k>0\), \(d\in S^2\), and \(U=p+s\) its true total field for the coefficient-one plane \(p=e^{ikd\cdot x}\). Normalize the scattered amplitude by \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\), and put \(\gamma=k/(16\pi^2)\). Suppose that on the open wall patch \(P\) the true conormal \(q=\partial_\nu U\) has a transverse zero: the tangential derivative of \((\operatorname{Re}q,\operatorname{Im}q)\) has rank two there.

For a finite complex Borel measure \(\sigma\) on \(S^2\) set \(L_\sigma(f)=\operatorname{Re}\int f\,d\sigma\). Take any finite collection of real-linearly independent such measures \(\sigma_1,\ldots,\sigma_m\). Vary only the true wall of \(D\), by real smooth normal graphs supported in \(P\), keeping the incident plane and radiation condition. The map to \((L_{\sigma_j}(F_{\rm new}))_{j=1}^m\) is locally open at \(D\) **if and only if** the real span of the selected measures does not contain
\[
                     \sigma_D=-i\,\delta_d-2\gamma\,\overline F\,dS.          \tag{1}
\]
In the open case all sufficiently small target changes of size \(\epsilon\) can be realized with a normal graph in one fixed finite-dimensional space of smooth controls. Its \(C^m\) norm for each prescribed derivative order (using its own constant) is \(O(\sqrt\epsilon)\). Thus either arbitrary distinct finitely many complex point samples, or arbitrary independent real \(L^2\)-density measurements, can be prescribed locally at this **fixed** body. The latter conclusion uses only real shape controls, including when the first shape derivative of those measurements is singular.

Against any other target body \(C\), at the same physical experiment, the squared full \(L^2\) far-field difference has no positive local minimum or maximum at \(D\). At any stationary point of positive discrepancy its Hessian has infinite positive and negative indices even for perturbations supported in \(P\). Equality of the single real functional calibrated by (1) at \(D\) and \(C\) is exactly equality of the entire complex columns, regardless of any conormal hypothesis. Finite local control of all other tests gives no uniform neighborhood as the number of angular tests increases.

## Proof

All normals point from the material into the exterior. The optical theorem in this convention is \(\operatorname{Im}F(d)=\gamma\int|F|^2dS\). It follows by computing the sesquilinear Green flux of the physical total on a large sphere and on the Dirichlet wall. In particular \(F\ne0\), since otherwise the outgoing scattered field vanishes by Rellich whereas its trace is \(-p\). For every actual new column \(F'\), the optical theorem gives the global identity
\[
             L_{\sigma_D}(F'-F)=\gamma\|F'-F\|_2^2 .                    \tag{2}
\]
Thus a list containing (1) cannot be locally open. No point sample or smooth density has been added to the input illumination.

**Derivative and the local quadratic form.** Let \(N\) be the outgoing exterior Dirichlet-to-Neumann map on the whole smooth wall, using this same normal. A radiating solution \(v\) with boundary value \(g\) has \(F_v(\theta)=\int_{\partial D}g\,q_{-\theta}\), where \(q_{-\theta}\) is the conormal for the unit incident plane in direction \(-\theta\). Indeed the bilinear Green flux of \(U_{-\theta}\) and \(v\) on the boundary equals \(-\int gq_{-\theta}\), and at infinity equals \(-F_v(\theta)\) by outgoing representation. Define
\[
             r_\sigma(y)=\int q_{-\theta}(y)\,d\sigma(\theta).
\]
It is the actual total conormal for the entire incidence \(\int e^{-ik\theta\cdot x}d\sigma(\theta)\). It is smooth because the plane solutions depend smoothly on direction into every local wall norm. If \(r_\sigma=0\) on a nonempty wall patch, that total has zero Cauchy data there and hence vanishes in the connected exterior. Its entire incident then agrees outside with an outgoing field, so it is globally zero by uniqueness of an entire outgoing Helmholtz solution. Fourier uniqueness of finite sphere measures gives \(\sigma=0\).

For a smooth real graph velocity \(h\) supported in \(P\), the material-independent spatial first and second derivatives of \(U\) have outgoing Dirichlet boundary data
\[
              -hq,\qquad 2hN(hq)+Hh^2q ,
\]
respectively, with \(H=\operatorname{div}_\Gamma\nu\). These follow by differentiating \(U_t(y+th\nu)=0\) twice, using \(\partial_{\nu\nu}U=-Hq\) on the wall. Shape differentiability along finite-dimensional smooth graphs follows by pulling the boundary integral or transparent exterior problem to the fixed geometry. Consequently
\[
 D L_\sigma[h]=-\int h\operatorname{Re}(r_\sigma q),\qquad
 Q_\sigma[h]=D^2 L_\sigma[h,h]
       =\operatorname{Re}\int r_\sigma(2hN(hq)+Hh^2q).                 \tag{3}
\]
The localized oscillatory sign argument below adapts the physical conormal calculation of archived PHAROS rounds 18 (restating the round 17 calculation) and 53 (frozen blobs e5b04d6c5 and 8d5dd3409). The full-column \(L^2\) functional here has an adjoint produced solely by an entire angular measure; no volume receiver contributes to its adjoint.

If the first derivative vanishes for all graph controls, \(\operatorname{Re}(r_\sigma q)=0\) on \(P\). On the punctured chart at the transverse zero write \(r_\sigma=i a\bar q\), for smooth real \(a\), and write \(q=|q|e^{i\phi}\) locally. The real form in (3), microlocalized on this punctured chart, is a real symmetric operator of order at most \(-1\), with principal symbol on real velocities
\[
             \frac{|q|^2}{|\xi|}\,
                \langle \nabla_\Gamma a,\Pi_{\xi^\perp}\nabla_\Gamma\phi\rangle. \tag{4}
\]
Here the metric identifies tangent vectors and covectors and \(\phi\) can be any local choice of argument. For details, \(N_0=(N+\bar N)/2\) is real symmetric by bilinear reciprocity, with principal symbol \(n=-|\xi|\) in the physical area density. Its imaginary part is smoothing, by the far-field flux factorization or the local outgoing/incoming parametrices. The leading symbol also follows by the decaying normal solution in the flattened exterior half-space. The curvature in (3) vanishes in the real part. With \(u=qh\) the remaining contribution modulo smoothing quadratic forms is
\[
              2\operatorname{Re} i\langle u,aN_0 u\rangle
                       =i\langle u,[a,N_0]u\rangle ,
\]
using the usual complex inner product linear in its second argument. For the real function \(|q|h\), the quadratic form of the real skew-adjoint \([a,N_0]\) vanishes. Inside the last expression one can thus use \(e^{-i\phi}[a,N_0]e^{i\phi}-[a,N_0]\) on \(|q|h\). The order-zero symbol of \([a,N_0]\) is \(i\partial_\xi n\cdot da\), and conjugation by \(e^{i\phi}\) changes it at the next order by \(i\partial^2_{\xi\xi}n(da,d\phi)\). Multiplication by \(i\) and by the two moduli gives (4). All these statements are local with cutoffs equal to one on the compact support of the test under consideration.

If (4) is everywhere nonnegative on the punctured chart, then \((v\cdot\nabla a)(v\cdot\nabla\phi)\ge0\) for every tangent \(v\) because the wall has dimension two. Hence \(da=\lambda\,d\arg q,\ \lambda\ge0\) wherever \(d\arg q\ne0\). The \(q\)-coordinates identify a smaller punctured disk with a punctured complex disk, so that this one-form never vanishes and each circle \(|q|=\rho\) has a positive angular parametrization. Integrating \(da\) around each circle forces \(\lambda=0\) on the circle. Thus \(a\) is constant on a nonempty punctured disk. With signs reversed the identical argument holds for a nonpositive symbol. It follows that every first-critical measure admitting a semidefinite symbol gives \(r_\sigma=i a\bar q\) on an open patch with one real constant.

Apply this to (1) itself. By (2) its first derivative is zero and its Hessian is nonnegative; a strictly negative symbol value in (4) would give a negative Hessian using localized real oscillations as below. Hence \(r_{\sigma_D}=i a_0\bar q\) on the punctured disk with \(a_0\ne0\) by injectivity of \(\sigma\mapsto r_\sigma|_{\text{patch}}\). For any other first-critical measure with a semidefinite symbol, subtract \((a/a_0)\sigma_D\). Its conormal is zero on an open common subdisk, so the measure is zero by the same injectivity. Thus every first-critical real covector outside the real line through (1) has both positive and negative symbol values in the punctured patch.

Each strict sign implies infinite index of that sign. Within a small open cotangent region realizing the sign, choose any finite number of disjoint smaller coordinate disks and real wave packets \(h_{j,L}=\chi_j\cos(L\,v_j\cdot y)\) with smooth bump and nonzero covector \(v_j\) in the sign cone. After multiplication by \(L\), their diagonal quadratic entries tend to one-half the bump-weighted integrals of the principal symbol at \(v_j\), of the required strict sign. Off-diagonal entries are \(O(L^{-M})\) for every fixed \(M\) by disjoint supports and integration by parts against the smooth off-diagonal kernel. The smoothing terms have the same estimates. This gives arbitrarily large definite subspaces of real smooth controls in \(P\). Restriction to the kernel of any finite-dimensional first derivative reduces dimension by at most its finite rank.

**Local prescription.** Write \(G(h)\in\mathbb R^m\) for the chosen measurements. If \(DG\) is onto, restrict to finitely many smooth velocities spanning its range and use the ordinary inverse function theorem. Otherwise assume the chosen real span avoids (1). For every nonzero covector annihilating \(DG\), the corresponding measure is nonzero by independence and is outside the optical line. Its second derivative has arbitrarily large negative index on \(\ker DG\) by (4). These statements initially concern compactly supported smooth velocities. They apply on one common finite-dimensional space of such velocities: for each unit annihilating covector take \(m+1\) strictly negative directions spanning a negative-definite subspace in \(\ker DG\); definiteness persists on a neighborhood on the unit covector sphere. Take a finite cover, span all these test subspaces, and add finitely many controls giving the entire first-derivative range. On this finite-dimensional space \(G\) is smooth, its derivative has the initial range, and each abnormal covector has negative index at least \(m+1\) on its kernel. The second-order open mapping theorem with quantitative square-root bound now gives a ball of target measurements and the claimed graph estimate. One precise version is [L. Rifford, Theorem A.1](https://jep.centre-mersenne.org/item/10.5802/jep.242.pdf), applied with the auxiliary map to \(\mathbb R\) identically zero. Equivalence of norms on the chosen space gives each specified \(C^m\) estimate. Small graphs preserve all original connectedness and smoothness requirements. A pure point-measure span misses (1) because \(F\) is nonzero and analytic; a span of densities misses its atom.

Finally fix any other true column \(F_C\) at the specified plane. By (2), squared full discrepancy as a function of the varying obstacle equals \(\gamma^{-1}L_{\sigma_C}\) plus a constant. If \(F_C\ne F\), then \(\sigma_C\) is not a real multiple of \(\sigma_D\): comparison of their equal nonzero atomic parts forces the multiplier one, and equality of their diffuse parts would give identical columns. At a critical point (4) therefore gives infinite Hessian indices of both signs. At a noncritical point the two first-order signs exclude both extrema. This proof does not furnish a compact family on which minimizing the full discrepancy must attain an interior minimum, and it does not construct a second original obstacle.

