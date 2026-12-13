# Exponential moments of inaccessible single-plane chambers and their failure to bound the true field from above

## Statement

Fix the original coefficient-one plane \(p=e^{ikd\cdot x}\), \(k>0\), and its full complex FF4. Each candidate is a bounded connected smooth sound-soft material with a compact connected embedded one-sided complete wall and connected own exterior. For a reference \(A\), let \(U=p+s\) in its own fluid \(G\). Write \(T\) for the union of the bounded connected components \(\Omega\) of \(\{U\ne0\}\) in \(G\).

For every unit \(n\), real \(\tau\), and \(\beta=k\,n\cdot d\) with \(\beta^2+\tau^2>0\), set \(z=n\cdot x\) and
\[
 B_{n,\tau}={\beta^2+\tau^2\over k^2+\beta^2+2\tau^2}.
\]
For every such \(\Omega\) and all complex \(c\),
\[
 \int_\Omega e^{2\tau z}|1-c\,\bar pU|^2\,dx
                    > B_{n,\tau}\int_\Omega e^{2\tau z}\,dx.             \tag{1}
\]
For \(n=d\) the factor is exactly \(1/2\) for **every real tilt** \(\tau\). For any \(c\) and \(t\) with \(|1-c|^2<t<B_{n,\tau}\),
\[
 \int_T e^{2\tau z}\,dx
 \ \le\ {1\over B_{n,\tau}-t}
       \int_G e^{2\tau z} (|1-c\,\bar p U|^2-t)_+\,dx .                 \tag{2}
\]
Every integral on the right has bounded spatial support. The left dominates the same exponential volume moment on the union of the portions outside \(\bar A\) of all original matching materials. The only experiment in these assertions is the prescribed plane; \(n,\tau,c,t\) index scalar tests on its physical field.

More precisely slice a component by lines parallel to \(n\), with \(I_x\) the component interval on the line through \(x\). In the following average on each interval the density is proportional to \(e^{2\tau z}\):
\[
 m(x)=\langle\bar p U\rangle_{I_x,\tau},\qquad
 \int_\Omega e^{2\tau z}|m|^2
 \le\eta_{n,\tau}(U)\int_\Omega e^{2\tau z}|\bar p U-m|^2,\qquad
 \eta_{n,\tau}(v)=
 {\|\partial_n(e^{\tau z}v)\|_2^2
       \over (\beta^2+\tau^2)\|e^{\tau z}v\|_2^2}.                     \tag{3}
\]
The right side is the integral of the longitudinal variance of \(\bar p s\) with this same constant. If \(P\subset n^\perp\) is a bounded open set containing \(\pi_n\bar\Omega\), one may replace \(B_{n,\tau}\) in the non-strict version of (1) for this component by the coefficient below. For the same replacement in (2) when \(T\ne\varnothing\), require that this one \(P\) contain \(\pi_n\bar\Omega\) for every bounded component and take \(|1-c|^2<t\) strictly below that coefficient. Such a bounded open \(P\) exists since \(T\) is bounded. The coefficient is
\[
    { \beta^2+\tau^2\over k^2+\beta^2+2\tau^2-\lambda_1^D(P)} .         \tag{4}
\]
In the abstract estimate on bounded Dirichlet eigenspaces leading to (1), the longitudinal factor \(1/2\) cannot be increased uniformly in \(\tau\), already for the first Dirichlet mode of a smooth round ball. This sharpness concerns the eigenspace step.

There is also a countertest in the original physical class. At **every** preassigned \(k,d\) there exist a fixed ball \(D\), a smaller fixed open ball \(V\Subset D\), and a sequence of original smooth obstacles \(A_j\), with \(V\Subset G_{A_j}\), of genus seven, such that all the following hold.
* Every \(A_j\) is universally identifiable among all original competitors at each positive frequency and each single unit incident direction. For any such experiment its nonzero total-field set in its own fluid is connected.
* At the prescribed experiment \(F_{A_j}\to F_D\) uniformly on each compact subset of the entire complex characteristic quadric, with all local derivatives. In contrast \(\|U_{A_j}\|_{L^2(V)}\to\infty\).
* For \(n=d\) and \(\tau=0\) the infimum of the right side of (2) over all admissible \(c,t\) tends to infinity; also \(\|s_{A_j}\|_{L^{3,\infty}(G_{A_j})}\to\infty\). The actual \(T\) is empty for every one of these bodies. The infimum diverges also for each fixed \(n,\tau\) with \(B_{n,\tau}>0\), under its corresponding tests.

Thus arbitrarily large values in the scalar upper estimate can occur where there is no comparison chamber and where the complete patterns converge to those of one fixed ball. The construction makes no original equal-data pair.

## Proof

**Weighted projections.** The chamber entrance is recalled below from the fixed-plane energy proof. The two actual real components restrict to \(H^1_0(\Omega)\) Dirichlet eigenfunctions at \(k^2\) even when \(\Omega\) has singular boundary. Every protruding rival lies in \(T\) outside \(\bar A\), up to the single fixed spatial null set \(\{U=0\}\) in \(G\), by equality only in the unbounded common fluid. All chambers together are bounded because the total has modulus approaching one at infinity. Now take any bounded open \(\Omega\) and a nonzero complex \(v\) in its Dirichlet eigenspace \(E\) at \(k^2\). All integrals below are on \(\Omega\). Put \(f=e^{\tau z}v,\ D_n=-i\partial_n\). For every bounded real smooth \(a(z)\) on the relevant bounded interval,
\[
                         \Im\int a'(z)\bar v\partial_n v=0 .
\]
Indeed take the imaginary part of the weak eigenfunction equation tested against \(a(z)v\in H^1_0(\Omega)\). Choosing a real primitive of \(e^{2\tau z}\) shows that the expectation \(\langle f,D_nf\rangle=0\); the derivative of the real exponential contributes no real momentum, and \(\langle f,D_n f\rangle\) is real by zero extension and integration by parts. Here the scalar product is conjugate-linear first. The real equation tested against \(e^{2\tau z}v\) gives in addition the exact identity
\[
                    \|\nabla f\|^2=(k^2+\tau^2)\|f\|^2 .                \tag{5}
\]
Every transverse derivative cannot vanish simultaneously for the nonzero \(H^1_0\) function \(f\) extended by zero. Its transverse energy is at least \(\lambda_1^D(P)\|f\|^2\) under the stated projection condition, by transverse Dirichlet slices or smooth approximation.

In ordinary \(L^2(\Omega)\) project onto the closed subspace consisting on each component interval of a line parallel to \(n\) of the functions \(e^{\tau z}p\,a_I\), \(a_I\) an arbitrary measurable line-component constant. Denote the projection by \(Q\). The formula is intervalwise weighted averaging after division by \(e^{\tau z}p\). The endpoints are measurable using the positive distance of interior closed line segments from the complement, and Fubini gives self-adjointness and idempotence. Integration by parts with the known profile on each interval gives
\[
             QD_n f=(\beta+i\tau)Qf .                                   \tag{6}
\]
Indeed \(D_n(e^{\tau z}p)=(\beta-i\tau)e^{\tau z}p\). First verify (6) for compactly supported smooth \(f\) and then approximate in \(H^1_0\). No regularity of slice endpoints is required. The vector \(g=D_nf/(\beta+i\tau)\) is orthogonal to \(f\) and \(Q(f-g)=0\). Orthogonally projecting away the line through \(f-g\) yields
\[
 \|Qf\|^2\le{\eta_{n,\tau}(v)\over 1+\eta_{n,\tau}(v)}\|f\|^2,\qquad
 \|Qf\|^2\le\eta_{n,\tau}(v)\|(I-Q)f\|^2 .                             \tag{7}
\]
The second relation with \(v=U\) is exactly (3). On the finite-dimensional subspace \(e^{\tau z}E\) the maximum of \(\eta\) is strictly smaller than \((k^2+\tau^2)/(\beta^2+\tau^2)\) by (5) and positive transverse energy. Alternatively subtract the transverse eigenvalue in its numerator. By duality of the projection from \(e^{\tau z}E\) to \(\operatorname{ran}Q\), the \(L^2\) squared distance to \(e^{\tau z}E\) of \(e^{\tau z}p\in\operatorname{ran}Q\) is at least its squared norm divided by one plus this maximal \(\eta\). Testing against \(c e^{\tau z}U\) proves (1) and (4). For (2), use the uniform coefficient in (1), or use (4) with a single projection set for all the components. Subtract \(t e^{2\tau z}\) on each component, discard the negative part, and sum the resulting bounds over the disjoint chambers. Each coefficient used in this sum has the same stated lower bound.

**Sharpness of the weighted chamber inequality.** Take \(\Omega=B_R(0)\), \(R=\pi/k\), \(n=d\) as vertical axis, and the real ground mode \(\phi(r)=\sin(kr)/r\) continued regularly at zero. Write \(f_\tau=e^{\tau z}\phi,\ g_\tau=e^{\tau z}p\). We compute
\[
        \lim_{\tau\to+\infty}{|\langle g_\tau,f_\tau\rangle|^2
                 \over\|g_\tau\|^2\|f_\tau\|^2}=\tfrac12 .              \tag{8}
\]
For horizontal \(b\in B_R^2\), set \(h(b)=\sqrt{R^2-|b|^2}\) and use \(y=\sqrt{\tau}\,b,\ u=\tau(h(b)-z)\) along the whole vertical chord. The Jacobian is \(\tau^{-2}\). With the scaled weight \(e^{2\tau(z-R)}\), on fixed \(y,u>0\) the limiting weight is \(e^{-|y|^2/R-2u}\), the plane tends to \(e^{ikR}\), and \(\tau\phi\to-\phi'(R)u\). The domains exhaust \(\mathbb R^2\times(0,\infty)\) pointwise. The same Gaussian times \(e^{-2u}\) majorizes the scaled weight because \(h(b)\le R-|b|^2/(2R)\); also \(R-r\le h(b)-z\) by the vertical segment to the upper endpoint, so \(|\tau\phi|\le C u\). Dominated convergence in all three integrals now gives (8), since the exponential distribution of rate 2 on \(u\) has squared mean divided by second moment \(1/2\). Optimal scalar projection of \(g_\tau\) onto \(\mathbb C f_\tau\) has relative squared error tending to \(1/2\). This asserts sharpness over tilts for the chamber inequality and requires no second physical wall.

**A physical countertest.** We enclose the full earlier construction prescribing any two complex chamber coefficients with one fixed ball-column limit, as well as the earlier smooth residual theorem for all single planes. The former supplies a ball \(D\), an open interior ball \(V\), and a nonzero real mode \(\phi_1\) in its connected annular chamber, with \(V\) retained in the fluid of the constructed genus-seven solids. Unique continuation ensures \(\|\phi_1\|_{L^2(V)}>0\). At step \(j\) prescribe coefficients \((j,0)\). The old theorem supplies an actual original \(B_j\Subset D\) of genus seven whose zero-extended true total is within \(1/j\) in \(H^1(B_L)\) of the piecewise field equal to \(j\phi_1\) in the fixed chamber and to the sphere total outside \(D\), for a single fixed \(B_L\) containing \(\bar D\) with a free annulus. Thus its norm on \(V\) diverges and its \(H^1\) difference from the ball total on that exterior annulus tends to zero.

At each fixed \(j\), choose a sufficiently small open smooth shape neighborhood of \(B_j\) keeping its closure in \(D\), the closure of \(V\) in its own exterior, and its ambient topology. Interior evaluation on \(V\) and the annulus is continuous in these shape coordinates for this one experiment, by smooth changes of variables in the invertible outgoing problem. Shrink so their local norms change by at most \(1/j\). The enclosed residual theorem supplies in this neighborhood an \(A_j\) universally identifiable among original solids and with no two-dimensional open smooth zero sheet in its own exterior at any experiment. To see the nonzero set is connected, take any two of its points and a compact path between them in the connected own fluid. In a relatively compact neighborhood of this path, the zero set is real analytic and has real dimension at most one; otherwise its regular surface stratum would give an open smooth sheet. A finite subdivision and small perturbation of the path in open balls avoids this set. For example in each ball a segment from a fixed nonzero endpoint through a point of a smooth zero stratum belongs to the cone on that stratum, of dimension at most two and of zero three-dimensional measure. Choose intermediate nonzero endpoints in the successive overlaps, and in each ball use a two-segment path via a point outside the two such null cones, treating countably many smooth strata or a finite compact stratification. Hence the two points remain connected off the zero set. In particular \(T\) is empty.

To check the topology of convergence of the actual far amplitudes, let \(v_j=U_{A_j}-U_D\) outside \(D\); it is outgoing. Cut it to zero on the inside of the comparison annulus and to itself on the outside. Its free Helmholtz volume source, up to the sign convention, is the commutator with this fixed smooth cutoff, bounded by \(C\|v_j\|_{H^1(\mathrm{annulus})}\) in \(L^2\) with fixed compact support. The Fourier--Laplace integral of the source against \(e^{-ik\zeta\cdot x}\) gives its FF4 on the complex quadric \(\zeta\cdot\zeta=1\), by the free outgoing kernel and analytic continuation. Every fixed compact complex angular derivative has bound \(C_K\|v_j\|_{H^1(\mathrm{annulus})}\). This gives the asserted single-column convergence.

Finally \(B_{n,\tau}\le1/2\). Every admissible \(c\) therefore satisfies \(|c|\ge1-1/\sqrt2=:a>0\). On the fixed interior ball \(V\), \(\|\bar p U_{A_j}\|_{L^2(V)}=\|U_{A_j}\|_{L^2(V)}\to\infty\). For all large \(j\), the triangle inequality gives, uniformly in allowable \(c,t\),
\[
 \int_V (|1-c\,\bar pU_{A_j}|^2-t)_+
 \ \ge\ (a\|U_{A_j}\|_{L^2(V)}-|V|^{1/2})^2-\tfrac12|V|\to\infty .
\]
The exponential has positive minimum on \(\bar V\) for each fixed \(\tau,n\), while \(B_{n,\tau}-t\le1/2\). For the weak \(L^3\) assertion the elementary distribution-function inequality \(\|s_{A_j}\|_{L^2(V)}^2\le3|V|^{1/3}\|s_{A_j}\|_{L^{3,\infty}}^2\) and \(s_{A_j}=U_{A_j}-p\) suffice. The genus, prescribed frequency and plane, exterior connectivity and complete real walls are retained for every \(j\). The unrestricted CB decision remains open.

