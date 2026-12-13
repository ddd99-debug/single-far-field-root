# Central reflection of a phase-aligned physical column and the mandatory measured zero set

## Statement

At the original preassigned \(k>0,\ d\in S^2\), let \(A\) be any nonempty bounded path-connected sound-soft obstacle in three dimensions with one-sided compact connected smooth complete boundary and connected own fluid. Impose Dirichlet zero on the entire wall and use only the unit plane and its full complex outgoing FF4. Suppose that after centering coordinates at some point \(c\), the centered column \(F(\theta)=e^{-ik(d-\theta)\cdot c}F_{\rm original}(\theta)\) has constant phase modulo sign, that is \(e^{-i\phi}F(\theta)\) is real on the sphere. Use centered spatial coordinates below. Set
\[
 t_k=\frac{k}{8\pi^2},\quad g=i t_k F,\quad \lambda=e^{-2i\phi},\quad
 W(x)=(1-\lambda)e^{ikd\cdot x}+
                   \int_{S^2}\overline{g(\theta)}e^{ik\theta\cdot x}\,dS .
\]
The center \(c\), if it exists, is unique; \(\phi\) is unique modulo \(\pi\), and \(1-\lambda\ne0\).

For every original realizer of this column, its complete wall and its central reflection have a common point on the frontier of their unbounded common fluid. **Every** such point lies in the measured zero set \(Z=\{W=0\}\). This is a compact real analytic zero set of dimension at most one. In particular no realizer is centrally symmetric about the measured center. Moreover
\[
 t_k\|F\|_{L^1(S^2)}\ge 2|\sin\phi|,\qquad
 \|F\|_{L^2(S^2)}> \frac{8\pi^{3/2}}k|\sin\phi|.
\]
The physical total scattering cross section is therefore strictly greater than \(4\pi\sin^2\phi/k^2\) with the FF4 convention. A purely imaginary centered column requires a cross section strictly greater than \(4\pi/k^2\).

If the physical material contains the ball of centered radius \(r>0\), the measured \(Z\) contains an antipodally invariant connected compact subset of the exposed common wall points outside this ball. In particular some connected component of \(Z\) has diameter at least \(2r\). For a universal constant \(C>0\),
\[
 t_k^2\|F\|_2^2\ \ge\ C |1-\lambda|^2
                 \frac{1+kr}{1+\log(2+kr)} .
\]
None of these deductions requires the conjectured uniqueness of a general column.

## Proof

Centering the physical body and dividing the translated wave by the constant incident phase gives exactly the indicated centered column. The scattering amplitude is not zero, since zero radiation would force a zero scattered field by Rellich and the unit plane cannot vanish on the wall. The optical identity
\[
 2\Im F(d)=t_k\int_{S^2}|F|^2\,dS
\]
follows with this normalization either by Green's identity for the exterior sound-soft solution and its conjugate or by unitarity of \(I+i t_k F_{\mathrm{op}}\), with area measure on the incident sphere. Thus \(F(d)\ne0\) and \(\sin\phi\ne0\). If two centers worked their plane modulation \(e^{ik\theta\cdot(c_1-c_2)}\) would have constant argument modulo sign on an open set where \(F\ne0\). Its continuous phase has zero tangential derivative there, forcing \(c_1=c_2\). One nonzero value fixes \(\phi\) modulo \(\pi\).

Let \(\mu=-(\Delta+k^2)(\widetilde U-p)\), using the zero extension of the true total in the material. This is a compact distribution on the complete wall and \(s^+=\Phi^+*\mu\) is the actual scattered field on its fluid, where \(\Phi^\pm=e^{\pm ik|x|}/(4\pi |x|)\). Put \(s^-=\Phi^-*\mu\). Their difference is the entire Herglotz field \(H_g\) because \(\Phi^+-\Phi^-=it_k\int_{S^2}e^{ik\theta\cdot x}\,dS\). Write \(A'=-A\) and \(v(x)=\overline{U(-x)}\) in its fluid. Its trace on \(\partial A'\) is zero and
\[
 v=p+H_{\bar g}+\Phi^+*\widetilde\mu,\qquad
             \widetilde\mu(x)=\overline{\mu(-x)}
\]
in distribution notation. The last outgoing term has FF4 \(\overline{F(\theta)}=\lambda F(\theta)\). Rellich and unique continuation in the unbounded common fluid \(E\) give \(v-\lambda U=W\) there. Both true fields are continuous from their own fluids to their complete walls. Therefore \(W=0\) on \(S=\partial E\cap\partial A\cap\partial A'\).

If \(S\) were empty, each nonempty exposed portion \(\partial E\cap\partial A_j\) would be both closed and open in its connected smooth wall. Indeed an exposed point on just one wall lies outside the other closed material; its local exterior half-ball belongs to \(E\). At least one portion is nonempty, and inversion preserves \(E\) and exchanges the portions. Thus both entire walls would be exposed and disjoint. Their materials must then have disjoint closures: each connected open material lies on one side of the other complete connected separating wall, and neither can strictly contain the other since they have equal volume. More explicitly the possibility of overlapping without nesting for disjoint walls is excluded by Jordan–Brouwer separation applied to their bounded sides. For disjoint closures the common fluid is connected (for example Alexander duality, since each compact smooth solid has zero second cohomology by connectedness of its own exterior, and their disjoint union does also). The two outgoing solutions \(s^+\) on \(G_A\) and \(\lambda^{-1}\Phi^+*\widetilde\mu\) on \(G_{A'}\) then agree on the entire overlap and glue to a globally homogeneous outgoing field, since those two fluids cover all real space. This field is zero and gives the excluded zero column. This proves \(S\ne\varnothing\).

The smooth angular Herglotz correction tends to zero as \(|x|\to\infty\) by stationary phase on the sphere (or by uniform approximation of its density in \(L^1\) by spherical polynomials). Hence \(Z\) is compact. We use the established one-atom trace theorem in physical-root-parity.md and angular-polar-mass-for-single-plane-on-any-wall-patch.md: for \(k>0\), a nonzero real-direction plane atom plus a smooth angular density cannot vanish together on any open smooth real surface patch, independently of that density's norm. Its hypotheses apply literally to \(W\). A two-dimensional real analytic zero set in \(\mathbb R^3\) contains a smooth surface patch by local analytic stratification, and an open three-dimensional zero would force \(W\equiv0\). Consequently \(Z\) has dimension at most one. If \(A=A'\), then \(S\) contains the entire smooth wall, a contradiction. At any point of \(S\), \(|H_{\bar g}|=|1-\lambda|\); the triangle inequality gives the \(L^1\) bound, and Cauchy–Schwarz on the area-\(4\pi\) sphere gives the stated \(L^2\) lower bound, initially non-strict. Equality in this last bound would force \(|F|\) constant, hence \(F\) constant since it is nonzero and of constant phase modulo sign. No genuine centered column can be a nonzero constant \(F_0\). Its outgoing solution would equal \(F_0 e^{ik|x|}/(4\pi|x|)\) everywhere in the connected punctured physical fluid by Rellich and continuation. At each noncentral wall point the zero trace forces \(|x|=|F_0|/(4\pi)\), so the entire smooth wall is the sphere of this radius. More directly any open part of the wall away from the origin is then an open spherical patch, on which the radial scattered value is constant and the incident plane is not. This proves strictness.

For the stronger conclusion assume the centered open ball of radius \(r\) lies in \(A\). Put \(\Omega=\mathbb R^3\setminus\overline E\); it is bounded, open, inversion invariant, contains the ball, and \(\partial\Omega\subset\partial E\subset\partial A\cup\partial A'\). On \(\partial\Omega\) the continuous odd function \(f(x)=\mathrm{dist}(x,\partial A)-\mathrm{dist}(x,\partial A')\) has zero locus \(S_0=\partial\Omega\cap\partial A\cap\partial A'\subset S\). Every continuous odd map from \(\partial\Omega\) to \(\mathbb R^2\) has a zero. Indeed, otherwise extend its two components to the closure by Tietze and antisymmetrize. Appending a third zero component gives an odd map \(\bar\Omega\to\mathbb R^3\) nonzero on its boundary. The odd mapping theorem for Brouwer degree on a bounded symmetric neighborhood of the origin makes its degree at zero odd. It has degree zero since its image lies in a plane (a small nearby value off the plane has no preimages). This proves the assertion even if \(\partial\Omega\) is nonsmooth.

If \(S_0\) had no antipodally invariant connected component, it would carry a continuous odd function into \(\{-1,1\}\). To check this directly, compact Hausdorff component and quasicomponent coincide. For each component \(K\) disjoint from \(-K\), a clopen neighborhood separates them, by a finite intersection using compactness of \(-K\). Intersect this neighborhood with the complement of its reflection to get a clopen neighborhood of \(K\) disjoint from its reflected neighborhood. Finitely many of the resulting neighborhoods and their reflections cover \(S_0\). Their finite common clopen refinement is permuted in disjoint pairs by inversion, providing the odd labeling. If \(S_0\) is empty the labeling is vacuous. Extend that function continuously to \(\partial\Omega\) and antisymmetrize. Paired with \(f\) it gives a nowhere-zero odd map to \(\mathbb R^2\), impossible. A connected compact invariant component \(L\subset S_0\subset Z\) thus exists. It lies outside the open ball; any \(x\in L\) has antipode in \(L\) and \(|x|\ge r\).

Fix such an \(x\) and \(e=x/|x|\). The projection \(e\cdot L\) contains \([-r,r]\) by connectedness. With \(N=1+\lfloor 2kr\rfloor\) select \(x_1,\ldots,x_N\in L\) with successive projected coordinates separated by \(1/k\), beginning at \(-r\). For \(i\ne j\), \(k|x_i-x_j|\ge |i-j|\). The Gram matrix for the \(N\) angular evaluation vectors \(e^{-ik\theta\cdot x_i}\) in area-\(L^2\) is \(G_{ij}=4\pi\,\mathrm{sinc}(k|x_i-x_j|)\). Its spectral norm is bounded by \(4\pi[1+2\sum_{j<N}1/j]\) by the absolute row sums. Each value of \(H_{\bar g}(x_i)\) has modulus \(|1-\lambda|\), so the squared norm of the evaluation vector gives \(N|1-\lambda|^2\le\|G\|\,\|g\|_2^2\). This proves the final universal bound as well as the stated diameter test.

