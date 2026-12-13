# A logarithmic estimate from one far field to the nearest complete convex enclosing solution

## Statement

Fix one original smooth three-dimensional sound-soft body \(A\) of arbitrary topology and a compact positive frequency interval \(I\). Fix a housing ball \(B_R\) and \(v>0\). At the prescribed experiment \(e=(k,d)\in I\times S^2\), let \(F_A(e)\) denote the full complex far field for the coefficient-one plane \(e^{ikd\cdot x}\). Allow every bounded open full-dimensional convex \(D\) with \(A\subset D\), \(\bar D\subset\bar B_R\), and \(|D|\ge |A|+v\). Convex variational Dirichlet scattering, including the original smooth convex walls, is used. Write
\[
       \varepsilon_e(D)=\|F_D(e)-F_A(e)\|_{L^2(S^2)},\qquad
       t_e(D)=\sup_{b\in\partial D}|U_A(e,b)|.
\]
Use the continuous fluid-side trace when \(b\) lies on the fixed wall.

For **each fixed preassigned** \(e\), let \(\mathcal X_e\) consist of the closures of all distinct full-dimensional convex weak enclosures of \(A\) with the exact same single-plane data at that very \(e\). This is the finite family of actual complete enclosures, including its possible nonsmooth members. If \(\mathcal X_e\) is empty, \(\varepsilon_e(D)\) has a strictly positive lower bound. Otherwise there are \(C,\gamma,\varepsilon_0>0\) such that, for every allowed \(D\) with \(0<\varepsilon_e(D)<\varepsilon_0\),
\[
              \min_{K\in\mathcal X_e} d_H(\bar D,K)
                      \ \le\ C(\log(1/\varepsilon_e(D)))^{-\gamma}.
                                                               \tag{1}
\]
The geometric estimate behind this is \(\min_K d_H(\bar D,K)\le C t_e(D)^\gamma\) when \(t_e(D)\) is small, with possibly different constants. The candidate \(D\) has no assumed smoothness, derivative or curvature bound and need not lie in a prescribed family near a known solution. The fixed positive volume excess separates this question from convergence back to \(A\).

There is also a uniform result over \(e\in I\times S^2\). In both estimates replace the distance on the left by
\[
 \inf_{\substack{e'=(k',d')\in I\times S^2\\ K'\in\mathcal X_{e'}}}
             \big(|k-k'|+|d-d'|+d_H(\bar D,K')\big).
\]
Then a single set of constants works throughout the band; when the exact union is empty there is a common positive lower discrepancy. Every measured error on the right still uses only the single indicated \(e\). If all members of an exact fiber have full smooth walls, (1) gives the distance to actual original CB competitors. Weak limits with nonsmooth walls are otherwise retained. These estimates do not decide whether a distinct original pair exists.

## Proof

### A compact region in the true fluid

The contact and uniform convex clearance theorem for the actual inner field (nearest-points-of-enclosing-physical-zero-walls-contact-curvature-and-quadratic-jets.md) gives a number \(r>0\) such that all distinct exact convex enclosures over the full parameter set contain the \(4r\)-neighborhood of \(\bar A\), after decreasing \(r\). All exact walls also lie in one fixed ball by the uniform \(O(1/|x|)\) scattered decay and the unit incident modulus. Increase the working housing to contain this ball and \(\bar B_R\) in its interior.

If \(t_{e_j}(D_j)\to0\), the convex closures have a Hausdorff-convergent subsequence, and \(e_j\to e\) along a subsequence. The limit \(K_*\) contains \(\bar A\), which has an interior ball. For convex bodies with a common interior ball, Hausdorff convergence implies convergence of boundaries and volumes: interior compacts of the limit eventually lie in the bodies, by the supporting inequalities and the positive distance to the boundary; exterior compacts eventually miss them. Their boundaries have zero volume. The true field of the fixed \(A\) depends continuously on \(e\) locally uniformly up to its smooth wall, by the exterior boundary-value problem. Consequently \(U_A(e)\) vanishes on the limit wall, including a possible contact with \(\partial A\). The volume bound makes \(K_*\ne\bar A\). Its open interior is an exact weak enclosure by exterior uniqueness. Its clearance is at least \(4r\). This proves, by contradiction, that all sufficiently small wall residuals in this class ensure clearance at least \(2r\), uniformly in \(e\). This implication uses no smallness of boundary slopes. The same argument works on one fixed parameter slice.

Choose a finite union \(Q\) of closed boxes with \(\bar A\subset\operatorname{int}Q\), \(Q\) in the \(r\)-neighborhood of \(\bar A\), and a closed ball \(B_*\) containing all housings in its interior. All the enclosures just considered contain \(Q\) in their interiors. In the compact semialgebraic annulus \(B_*\setminus\operatorname{int}Q\) the fixed smooth \(A\) is absent. For \(0\le t\le1\) put
\[
 Z_{e,t}=\{x\in B_*\setminus\operatorname{int}Q:|U_A(e,x)|\le t\}.
\]
This is a globally subanalytic family of compact sets. Indeed the fixed-geometry exterior combined layer depends real analytically in local parameter charts on positive \(k,d\), and its kernels are spatially analytic away from \(\partial A\), uniformly on smaller compact boxes. One may use finite analytic charts on \(S^2\). Each \(Z_{e,0}\) has empty interior. These are the same physical sets used for the exact complete-wall selection in full-convex-enclosures-of-a-fixed-physical-field-finite-regularity-and-definable-completion.md.

### Convex approximants obtained from sublevel sets

Take a finite cylindrical cell decomposition, parameter coordinates \(e,t\) first, compatible with \(\{(e,t,x):x\in Z_{e,t}\}\). In each fiber all complement cells are connected. Enumerate the finitely many choices of a union of these complement cells. Take the closed convex hull of its union with \(Q\). Convex hulls in three dimensions are definable using at most four points per convex combination, and fiberwise closure is definable. Retain the hulls \(C\subset B_*\) having \(\partial C\subset Z_{e,t}\). They contain \(Q\), in particular a fixed ball \(B_\rho(x_0)\). All these retained families are globally subanalytic. Components of an arbitrary unknown boundary have never been parametrized.

For an admissible \(D\) with \(t=t_e(D)\) sufficiently small, select all complement cells lying in \(D\). Every such cell lies either wholly inside or wholly outside, since it is connected and disjoint from \(\partial D\). Its associated hull satisfies \(Q\subset C\subset\bar D\). Every point of \(D\setminus Z_{e,t}\) is in the interior of \(C\), since this set is open and is contained in \(C\). A point on \(\partial C\) outside \(D\) would have to be on \(\partial D\). Thus \(\partial C\subset Z_{e,t}\) and \(D\setminus C\subset Z_{e,t}\). In particular at \(t=0\) every distinct actual convex exact enclosure is recovered exactly (the zero set has empty interior). Conversely every retained hull at \(t=0\) gives an exact convex enclosure by the complete zero trace in the true fluid and the exterior uniqueness theorem. It is distinct from \(A\) because it contains a neighborhood of \(\bar A\).

The supremum \(s(t)\) of the radii of balls contained in any \(Z_{e,t}\), with zero allowed, tends to zero as \(t\downarrow0\). Otherwise a subsequential limiting open ball would lie in \(Z_{e_*,0}\). This supremum is definable. The one-variable growth property of globally subanalytic functions yields \(s(t)\le C_1 t^\alpha\), \(\alpha>0\), for small \(t\) (equivalently apply subanalytic Łojasiewicz). For the underlying semianalytic and subanalytic facts see E. Bierstone and P. Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHÉS 67 (1988), https://www.numdam.org/articles/10.1007/BF02699126/.

Let \(h=d_H(\bar D,C)>0\), attained at \(x\in\bar D\). A separating supporting plane of \(C\), with unit normal in the direction from a closest point to \(x\), is distance \(h\) below \(x\). Fix \(L\ge1+\operatorname{diam}B_*\) and put \(\lambda=h/(2L)\). The open ball \((1-\lambda)x+\lambda B_\rho(x_0)\) is inside the open convex \(D\), and lies entirely on the far side of that plane by a margin at least \(h/2\). It belongs to \(D\setminus C\subset Z_{e,t}\), so
\[
                        h\le (2L/\rho)\,s(t).
\]

In the product of the experiment and the Hausdorff metric, the distances from all retained \(t\)-hulls to the union of exact zero-hulls tend uniformly to zero as \(t\downarrow0\), when the latter is nonempty. Indeed any contradicting sequence has a Hausdorff and parameter limit. Common interior ball and bounded housing give convergence of the boundaries; the full limiting boundary lies in \(Z_{e_*,0}\), giving a retained exact hull. If the exact union is empty, no retained hull exists for all sufficiently small \(t\). Hausdorff distance between definable compact fibers, and the supremum over retained \(t\)-hulls of their distance to the exact union, are definable by quantifiers over coordinates and parameters. With the value zero for an empty family, the same one-variable growth argument gives a uniform power upper bound for the supremum. Combining it with the bound for \(h\) proves the product wall-residual assertion. Apply **this entire construction with parameter space \(\{e\}\)** to obtain the stated fixed-experiment assertion with exact partners at precisely \(e\); the constants on distinct slices need not be uniform.

### From the measured far field to a uniform physical wall residual

Let \(w=U_D-U_A\) on the exterior of \(D\). It is outgoing there, with measured far-field norm \(\varepsilon=\varepsilon_e(D)\). We give the uniform bounds needed for all convex \(D\) in the original housing, even at boundary contact.

Their true totals, zero extended on the materials, are bounded in \(H^1\) on fixed larger balls. To verify this use the exact outgoing Dirichlet-to-Neumann condition on a fixed outer sphere. If uniform bounds fail, divide by the growing norms and pass to a Hausdorff limit of convex bodies containing the fixed interior ball. Interior compacts of the limiting convex body are eventually in the approximating materials. Every smooth test supported away from the limiting body is eventually admissible, with free outer trace. Such tests are dense in the limiting zero-trace space by Lipschitz boundary density (there is positive separation from the outer sphere). Weak \(H^1\), strong \(L^2\) on the ball and strong \(L^2\) convergence of outer traces pass the normalized equation to the homogeneous outgoing problem for the Lipschitz convex limit. Here the outer radiation maps are continuous in \(k\) in the trace spaces on a compact positive band. Uniqueness gives zero. The real Gårding estimate then forces the gradients also to tend to zero, contradicting normalization: on a sphere the radiation map has nonpositive elliptic principal part, with the real part bounded above by a fixed multiple of the squared \(L^2\) trace modulo that nonpositive part. The incident forcing stays uniformly bounded before normalization. The same argument works on any selected larger fixed ball.

Uniform \(L^\infty\) bounds and a boundary decay estimate for \(U_D\) follow directly. In four dimensions \(U_D(x)e^{ks}\) is harmonic in the lifted fluid. The modulus of this complex harmonic vector, zero extended through \(D\times\mathbb R\), is subharmonic locally. For example approximate each real positive part by nonnegative convex smooth truncations vanishing near zero, test the weak Dirichlet equation and pass to the limit; one can instead apply this separately to the positive and negative real and imaginary parts and sum them. This latter sum controls the modulus and has the same zero extension and submean property. The \(L^2\) estimate and the local submean inequality give uniform sup bounds on the required compact balls. At any \(b\in\partial D\) a fixed fraction of every sufficiently small ball centered at \((b,0)\) is contained in \(D\times\mathbb R\), uniformly in \(b,D\): use the cone of segments from \(b\) to the fixed inner ball and the bounded housing. For any point in the concentric ball of radius \(s/4\), its radius-\(s/2\) ball lies in the radius-\(s\) ball and contains the concentric ball of radius \(s/4\). Applying the volume submean bound thus improves the sup by a factor \(1-c<1\) from radius \(s\) to \(s/4\). Iteration gives
\[
                   |U_D(b+\tau n)|\le C\tau^\sigma,\qquad 0<\tau<\tau_0 ,
\]
for each external support normal \(n\), with common \(\sigma>0\). On this exterior ray the fixed inner field varies by at most \(C\tau\) from its value at \(b\), using smooth exterior wall regularity of \(A\), uniformly over the compact parameter band.

Choose coordinates centered at the housing center and a fixed \(R_0\gg R\), with \(R_0>1\). Uniformly on the subannulus \(2.2 R_0\le |x|\le2.8 R_0\) one has, for sufficiently small \(0<\varepsilon<1\),
\[
       |w(x)|\le C\exp[-c\sqrt{\log(1/\varepsilon)}].
\]
Here are the details. The outgoing spherical harmonic coefficient in degree \(l\) is the measured coefficient times \(h_l^{(1)}(k|x|)\) times a scalar of absolute size bounded by a band constant in the FF4 normalization. Put \(m=\lfloor\sqrt{\log(1/\varepsilon)}\rfloor\). On the annulus \(2R_0\le |x|\le3R_0\) the low harmonics in angular \(L^2\) have size at most \(C\varepsilon[C(m+1)]^{m+1}\). The high harmonics have size at most \(C\,q^m\), \(q<1\), by the uniform angular \(L^2\) bound at \(R_0\) and
\[
        |h_l^{(1)}(kr)/h_l^{(1)}(kR_0)|\le Cq^l
        \quad(2R_0\le r\le3R_0).
\]
Both estimates follow from the fixed-positive-argument large-order Hankel estimates, uniformly on compact argument intervals (the leading size for spherical Hankel is \((2l-1)!! z^{-l-1}\)). The finite exceptional degrees have no real positive Hankel zeros. See NIST DLMF §§10.19, 10.47, https://dlmf.nist.gov/10.19 and https://dlmf.nist.gov/10.47 . The two bounds integrate to the required \(L^2\) estimate on the annulus. Interior Helmholtz estimates on the smaller subannulus give the displayed sup bound.

Fix \(b\in\partial D\), any outer support normal \(n\), and choose \(\tau_0'\) so \(|b+\tau_0'n|=2.5R_0\). It is bounded above and below by fixed positive constants. The ball of radius \(\tau_0'/16\) there lies inside the small-data subannulus, by making \(R_0\) sufficiently large relative to the housing. Define \(\tau_i=(31/32)^i\tau_0'\), \(y_i=b+\tau_i n\), \(r_i=\tau_i/16\). The four-ball of radius \(4r_i\) about \((y_i,0)\) projects completely outside \(D\), by the supporting plane, and the \(r_{i+1}\)-ball is inside the \(2r_i\)-ball. Lift \(w\) harmonically as \(w(x)e^{ks}\). Its normalized \(L^2\) means \(M(r)\) over concentric four-balls are log-convex in \(\log r\), by orthogonal homogeneous harmonic expansion. Thus \(M(2r_i)\le M(r_i)^{1/2}M(4r_i)^{1/2}\). All the latter outer means are uniformly bounded by the preceding local sup estimates on a fixed ball (the lift variable also stays in a fixed interval). The volume ratio when recentering is a common constant. Iteration and the submean bound at the resulting centers give
\[
          |w(y_i)|\le C\exp[-c\,2^{-i}\sqrt{\log(1/\varepsilon)}].
\]
Write \(\mu=\log(2)/\log(32/31)>0\), so \(2^{-i}=(\tau_i/\tau_0')^\mu\). Choose \(i\) with \(\tau_i\) comparable to \((\log(1/\varepsilon))^{-1/(4\mu)}\). At that point the exponent is at least a constant times \((\log(1/\varepsilon))^{1/4}\). Combining this with the boundary decay for \(U_D\) and the uniform Lipschitz bound for \(U_A\) on the same segment yields
\[
             |U_A(e,b)|\le C(\log(1/\varepsilon))^{-\beta}
\]
for some \(\beta>0\) independent of \(D,b,e\). Substitution in the sublevel-set estimates proves (1) and the product version. A sequence of measured errors tending to zero in a class with empty exact set would instead produce wall residuals tending to zero and a forbidden exact enclosing limit. This completes the proof.

The logarithmic exterior propagation estimate uses a convex housing class and one measured complex column. Local single-measurement stability has an earlier literature, including E. Sincich and M. Sini, *Local stability for soft obstacles by a single measurement*, Inverse Problems and Imaging 2 (2008), 301–315 (https://www.aimsciences.org/article/doi/10.3934/ipi.2008.2.301). The convex hulls of components of the physical sublevel complements give the additional global estimate to complete exact enclosing solutions with possibly multiple or singular representatives.

