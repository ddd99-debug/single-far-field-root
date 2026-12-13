# Every edge of an arbitrary convex polytope supplies compulsory source contacts for a real-analytic sound-soft smoothing

## Statement

Let \(P=\{x\in\mathbb R^3:a_j\cdot x\le1,\ 1\le j\le J\}\) be a bounded convex polytope given by its distinct irredundant facets with \(0\in\operatorname{int}P\). Let
\[
 D_N=\{x:\ \sum_{j=1}^J e^{N(a_j\cdot x-1)}<1\}.
\]
For all sufficiently large positive integers \(N\), \(D_N\) is a bounded connected material with real-analytic complete boundary, positive principal curvatures and connected own exterior. Constants \(C,N_0<\infty\) depending only on \(P\) have this property. For every \(N\ge N_0\), \(k>0\), unit real \(d\), and every compact real support \(K\) of a distribution generating the same outgoing free-space far field as scattering of the unit plane \(e^{ikd\cdot x}\) by \(D_N\), one has
\[
  \operatorname{dist}(K,\{ru:r\ge1\})\le C/N
        \quad\text{for every point \(u\) of every closed edge of \(P\)}.
\]
No assumption is placed on how many facets meet at a vertex. Consequently the intersection \(C(F)\) of the closed convex hulls of all such supports satisfies
\[
      (1-C'/N)P\ \subset C(F)\ \subset \overline{D_N}\ \subset P
\]
for a constant \(C'\) depending only on \(P\).

At any prescribed fixed \(k>0\) there is a countable Hausdorff-dense collection of strictly positively curved real-analytic convex CB materials (Hausdorff distance on material closures) in the space of all compact convex bodies with nonempty interior. Each material \(A\) in this collection is determined by its one far field among **all convex original CB materials of volume at most \(|A|\)**, simultaneously for every real unit direction. A convex candidate of arbitrary volume with the same datum necessarily contains \(A\). In particular distinct members of the collection have different patterns for each incident direction, even when their volumes differ.

## Proof

**Physical bodies.** For \(N>\log J\) the origin is inside. Boundedness follows from \(D_N\subset P\), and the Hessian of the defining exponential sum is positive definite since the facet covectors span \(\mathbb R^3\). Its level one is regular since it is above the interior minimum. Strict convexity, regularity and the positive-definite tangent Hessian give the asserted geometry.

**Two active facets along a whole edge, including its endpoints.** Fix an edge with midpoint \(m\). Its two incident facets have independent covectors \(a_1,a_2\). All the other facets satisfy \(1-a_j\cdot m>0\). For every \(u\) on the closed edge put \(\delta_j=1-a_j\cdot u\ge0\), \(b=D(m-u)\), and fix a real vector \(q\) with \(a_1\cdot q=1,\ a_2\cdot q=-1\). The positive constant \(D\) is chosen large depending on the finite facet and edge data. Notice \(a_1\cdot b=a_2\cdot b=0\) and \(a_1\cdot u=a_2\cdot u=1\), uniformly at the endpoints as well. On the complex wall use the ansatz
\[
 z=r u+ [b+\sigma q+i(\theta q+\psi u)]/N,\qquad
 \tau=e^{-N(r-1)},\quad \zeta=\sigma+i\theta .
\]
The exact equation for real \(\sigma,\theta,\psi\) and positive \(\tau\) is
\[
  2e^{i\psi}\cosh\zeta-\tau+
 \sum_{j>2}\exp(-(N-D)\delta_j-D(1-a_j\cdot m))\,\tau^{\delta_j}
            e^{\zeta a_j\cdot q+i\psi a_j\cdot u}=0.                 \tag{1}
\]
The coefficients of the extra terms are small uniformly in the position on the closed edge. In particular all higher-valence active facets at an endpoint have been retained. For bounded \(\zeta,\psi\), \(0<\tau\le3\), \(N\ge D+\log 3\), the sum and its first derivatives in \(\sigma,\theta,\psi\) are bounded in modulus by \(C_0e^{-cD}\) with \(c=\min_{j>2}(1-a_j\cdot m)>0\). Its first derivative in \(\tau\) satisfies such a bound on \(1/2\le\tau\le3\), since \(\delta_j\) is uniformly bounded over the compact edge. These bounds can be made uniformly small on all edges by first choosing \(D\) and then \(N\).

First set \(\sigma=0\) and let \(\theta\) grow from zero to \(\pi/3\). The limiting equation with zero remainder has the real solution \((\psi,\tau)=(0,2\cos\theta)\). Its two-real-variable Jacobian has columns \(2i\cos\theta,-1\), uniformly invertible. A uniform small perturbation in the equations and their unknown-derivatives has a unique nearby solution on this compact parameter interval, obtained by contractions on sufficiently small fixed balls around the reference points. These piece together by uniqueness and are real analytic in \(\theta\). At \(\theta=0\), \(\psi=0\) and a real \(\tau\) near 2 solve the real equation by that same inverse. The starting wall point is \(r_0u+b/N\). The affine line \(ru+b/N\) passes through the interior at \(r=0\) for all sufficiently large \(N\), uniformly in \(u\), since \(b\) is bounded and all its real defining summands there are \(e^{-N+a_j\cdot b}\). Its ray outward from \(r_0>0\) lies in the physical exterior after the starting point by strict convexity.

At the end of this initial segment denote the actual values by \(\psi_1,\tau_1\); they are uniformly close to 0 and 1 respectively. Keep \(\psi=\psi_1\) fixed and decrease \(\tau\) from \(\tau_1\) toward zero. For \(0<\tau\le1.1\), treating the small phase and the finite sum as perturbations, the limiting inverse for \((\sigma,\theta)\) is \((0,\arccos(\tau/2))\). Its columns \(2i\sin\theta,-2\sin\theta\) stay uniformly independent all the way to \(\tau=0\). The same uniform contraction gives the required nearby solution for every positive \(\tau\), real analytic there. At \(\tau=\tau_1\) uniqueness matches the previous segment, including its value \(\sigma=0\). This argument uses no derivative in \(\tau\) near zero. All perturbed unknowns stay bounded. Since \(r=1-(\log\tau)/N\), the path escapes with \(r\to+\infty\), while \(r\ge1-(\log3)/N\), \(|\Re z-ru|+|\Im z|\le C_1/N\). The real approach ray obeys the same distance bound from the desired outward ray up to another fixed constant. At every finite path point the complex defining hypersurface is regular. Indeed (1) is the defining holomorphic equation multiplied by \(\tau\); on its zero set a nonzero derivative in the real variables used by either inverse implies a nonzero complex wall differential.

**Source contact.** Suppose a compactly supported distribution \(f\) realizes the measured pattern and its support \(K\) is farther than \(C/N\) from the indicated real ray, with \(C\) exceeding the preceding constants including \(|u|\log3\). The real access ray is free of \(K\), and so are all real \(y\) with \((z-y)\cdot(z-y)=0\) along the complex path. In fact each such \(y\) lies at distance \(|\Im z|\) from \(\Re z\). For real exterior points the outgoing potential
\[
       s_f(x)=\langle f(y),e^{ik|x-y|}/(4\pi|x-y|)\rangle
\]
equals the actual scattered field in the unbounded component outside both \(K\) and the closed material, by the far-field equality, Rellich and continuation. The access ray places the exterior side of a sufficiently small real wall patch at the starting point in this component. Thus \(p+s_f=0\) on that patch. Its holomorphic restriction to the complexified wall vanishes near the starting point by uniqueness from the totally real patch.

The positive real square roots of \(Q_y(z)=(z-y)\cdot(z-y)\) at the starting point can be continued along each finite segment on a neighborhood of compact \(K\), using a finite subdivision and local nonzero discriminants. The resulting potentials are target-holomorphic germs by fixed finite-order distribution pairing, and uniqueness on the regular wall transports the zero trace along the path. On the tail \(Q_y(z)=r^2|u|^2+O(r)\) with imaginary part \(O(r)\) uniformly on a fixed bounded real neighborhood of \(K\). Here \(|u|\) is uniformly bounded below since \(P\) contains a centered ball and \(u\in\partial P\). Both square roots have modulus at least \(c_1r\) and bounded imaginary part. After continuation across one compact initial segment their signs relative to the principal root are locally constant on a fixed neighborhood of \(K\) throughout the tail. The roots' first source derivatives are bounded and derivatives of order \(j\ge2\) are \(O_j(r^{1-j})\), by differentiating the square root of the quadratic. The kernels and all finitely many source derivatives needed for \(f\) are consequently \(O(1/r)\). A fixed cutoff gives \(s_f(z)=O(1/r)\). But \(|p(z)|\ge e^{-kC_1/N}>0\) along the entire path, contradicting the continued trace. This proves the stated uniform contacts. All incident directions have been treated with the same geometric constants.

For every unit normal \(\xi\) select a maximizing vertex \(u\). The support inequality is \(h_K(\xi)\ge h_P(\xi)-C/N\) since \(h_P(\xi)=\xi\cdot u>0\). For a centered inradius \(\rho>0\), this implies \(h_K\ge(1-C/(\rho N))h_P\). Separation and intersection over supports prove the lower estimate. The upper estimate follows using the true wall conormal as compact source (equivalently extend the true total wave by zero inside the material, then subtract the entire plane). This source generates the actual outgoing wave.

**Convex comparison and density.** Set \(\beta=1-C/(\rho N)>0\), \(R=\max_{x\in P}|x|\). A convex CB material \(B\) having the same scattering at the same \(k,d\) must have \(\beta D_N\subset B\) by the closed hull estimate applied to its own conormal and regular openness. The normalized bodies have a common interior origin. Any point outside both closures escapes radially, so their joint exterior is connected. If \(D_N\not\subset B\), \(W=D_N\setminus\bar B\) is nonempty by regular openness. The actual total wave of \(B\) restricts to a nonzero Dirichlet eigenfunction on \(W\) at \(k^2\). Its zero trace on \(\partial W\) follows from its own wall condition and equality with the other field on the exterior side of all points of \(\partial D_N\) outside \(\bar B\). It is nonzero by continuation in the connected own exterior. Its real and imaginary parts extend continuously to \(\bar W\), vanish on its boundary and have finite \(H^1(W)\) norm by own-wall regularity. Positive and negative truncations at \(\epsilon>0\) have support compact in \(W\) and converge in \(H^1\), so the components belong to \(H^1_0(W)\) without regularity assumptions on the mutual contact.

The set \(W\) lies in the radial shell from \(\beta R(\theta)\) to \(R(\theta)\), \(R(\theta)\le R\) the radius of \(D_N\). For compactly supported smooth tests in \(W\), extended by zero, one-dimensional Cauchy–Schwarz from the outer endpoint on every ray gives
\[
 \int_{\beta R(\theta)}^{R(\theta)} |v|^2r^2dr
 \ \le\ \frac{(1-\beta)^2R^2}{2\beta^2}
         \int_{\beta R(\theta)}^{R(\theta)}|\partial_r v|^2 r^2dr.
\]
Indeed \(|v(r)|^2\le(R(\theta)-r)\int |v'|^2\), and the upper/lower endpoint weight ratio is \(\beta^{-2}\). Density and the eigenfunction identity give a contradiction if \(k<\sqrt2\,\beta/[R(1-\beta)]\). Thus \(D_N\subset B\) whenever this strict bound holds. An included distinct regular open material has strictly greater volume. All estimates transport by translations (the incident scalar is constant and nonzero), and arbitrary finite target size can be built directly into the polytope. For any chosen \(P,k\) the displayed threshold tends to infinity with \(N\).

Take the countably many full-dimensional convex hulls of finite rational point sets. They are dense among compact convex bodies with nonempty interior by finite nets and rational approximation. Translate each by a fixed interior point for the construction and translate back afterward. For each such polytope include its \(D_N\) for every sufficiently large integer so the strict threshold above holds at the prescribed \(k\). Its closures converge to that polytope by the two hull inclusions above, so the resulting countable collection is dense. Each member has the one-sided inclusion property against all convex comparators and hence uniqueness among those of at most its own volume. If two members share a pattern, applying each one's inclusion property gives equality of the two open materials.
