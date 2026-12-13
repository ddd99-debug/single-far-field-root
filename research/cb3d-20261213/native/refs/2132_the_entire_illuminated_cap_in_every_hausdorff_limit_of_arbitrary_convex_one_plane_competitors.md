# Every convex limit reproduces the illuminated support function

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a convex reference \(A\) with everywhere positive principal curvatures. Suppose \(k_j\to\infty,\ d_j\to d\in S^2\), and at each individual \(k_j,d_j\) the full complex column is reproduced by a convex original solid \(B_j\). Let \(h_D(n)=\max_{\bar D} n\cdot x\) for real unit \(n\), with the same definition for a compact set. Then every Hausdorff subsequential limit \(K\) of \(\bar B_j\) has nonempty interior and satisfies
\[
                   h_K(n)=h_A(n)\qquad(n\cdot d\le0).                 \tag{1}
\]
In particular
\[
           \sup_{n\cdot d_j\le0}|h_{B_j}(n)-h_A(n)|\longrightarrow0
\]
and there is an eventual uniform positive lower bound for the inradii. Hausdorff subsequences exist by the included housing theorem. No curvature, chart or smoothness estimates uniform in the competitors are used. The two obstacles at a given experiment can be unordered. This is a high-frequency result for convex obstacles, with no assertion of general CB uniqueness or equality on the shadow cap.

## Proof

### Uniform bounds and free rays

We give the argument for bounded sequences of smooth convex bodies \(D_j\) in a fixed ball, writing \(K\) for their Hausdorff limit, possibly of empty interior. The housing conclusion in the appendix puts every competing sequence here. The argument will apply also with \(D_j=A\). Put \(h=1/k_j,\ p=e^{id_j\cdot x/h}\); use \(U\) for the true total, extended by zero in the closed material, and \(q=\partial_\nu U\) from the fluid, with normal pointing into the fluid. In estimates we suppress the index \(j\).

On fixed bounded sets
\[
                \|U\|_2+\|h\nabla U\|_2\le C,\qquad
              \int_{\partial D_j}(x-o_j)\cdot\nu\,|h q|^2\le C         \tag{2}
\]
for any \(o_j\in D_j\), with no degeneration in its clearance. Here is the multiplier proof. Cut the plane to zero near a larger fixed ball with a smooth real cutoff \(\chi\) equal to one near infinity, and let \(u=U-\chi p\) in the fluid. This is outgoing, with zero Dirichlet data and forcing \(f=(\Delta+k_j^2)u\) compact in a fixed annulus of \(L^2\) norm \(O(k_j)\). With \(X=x-o_j,\ r=|X|\), choose \(R\) sufficiently large to cover the desired set and annulus. Let \(g(r)=\max(r,R)\), \(Mu=X\cdot\nabla u+u-ik_j g u\). The divergence of
\[
       2\Re(\overline{Mu}\nabla u)+X(k_j^2 |u|^2-|\nabla u|^2)
\]
is
\[
        2\Re(\overline{Mu} f)+|\nabla u|^2+k_j^2|u|^2
                     -2k_j g'\Im(\bar u\,\partial_r u).
\]
The energy part is nonnegative outside \(r=R\) and the full energy inside. The flux at infinity tends to zero by the outgoing expansion with its derivatives (in three dimensions \(Mu=O(r^{-2})\) there). The inner flux is \(-X\cdot\nu\,|q|^2\), nonpositive by convexity. The forcing term is bounded in integral by a constant times \(k_j\) times the interior energy square root. This proves (2), since adding back the cutoff plane has the required local norms. Piecewise differentiation is legitimate since the vector field is continuous at \(R\).

Use the current and symmetric stress measures
\[
  J_h=\Im(\bar U h\nabla U),\qquad
  T_h=\Re(h\nabla U\otimes h\nabla\bar U)
                      +\tfrac12(|U|^2-|h\nabla U|^2)I.
\]
With our extension,
\[
         \operatorname{div}J_h=0,\qquad
         \operatorname{div} T_h=\tfrac12\nu\,|h q|^2 dS .              \tag{3}
\]
These follow by differentiation and the zero trace. In distributions \({h^2}\Delta |U|^2=2(|h\nabla U|^2-|U|^2)\), without a boundary term. Thus all local weak limits of \(T_h\) are positive semidefinite matrix measures by (2). Take subsequences to have joint local weak limits, including those of \(|U|^2\).

We recall precisely the free propagation used below. On compact subsets of \(\mathbb R^3\setminus K\), the solutions solve the free equation for large \(j\). Their local semiclassical measure is a positive measure \(\mathfrak m(x,\omega)\) on \(|\omega|=1\) with
\(\omega\cdot\partial_x\mathfrak m=0\). There \(|U|^2,J_h,T_h\) have limits its spatial marginal, first and second velocity moments. These are the standard interior defect measure results (see Zworski, *Semiclassical Analysis*, Ch. 5, https://math.jhu.edu/~lindblad/633/Zworski_final.pdf). For clarity, use a diagonal subsequence for compact phase space tests on a countable exhaustion, positivity by the sharp Gårding inequality, support by the equation, and the free commutator divided by \(h\) for the transport equation. Uniform bounds for every localized semiclassical Sobolev order follow there from (2) and the equation by interior estimates at scale \(h\); thus no mass of the first two moments escapes to large momenta. Only free interior statements are used. In particular no boundary propagation theorem for the changing walls is being invoked.

Label oriented lines by \((b,\omega)\), \(b\perp\omega,\ x=b+t\omega\). On each open segment in the exterior the measure is a line measure times ordinary length \(dt\). This follows in flow boxes by testing the distributional \(t\)-derivative, then gluing boxes. For convex \(K\) every such maximal segment is an incoming or outgoing half-line or an entire line. The line measures on incoming and outgoing ends are locally finite, as seen by integrating over unit-length segments sufficiently far out for bounded \(b\). On missing lines the two end measures coincide. Measurability of the decomposition also follows from these labels: the hit set is closed, and the two extremal line parameters at a hit are Borel by compactness. The restrictions determined at the ends transport to every free point of the corresponding segment by the free equation, including when the removed interval is a singleton.

The incoming end measure is exactly direction \(d\) and transverse area \(db\) in \(d^\perp\). Indeed the scattered wave has no incoming semiclassical components. Cut it to zero in a large fixed ball containing the walls and keep it outside a slightly larger ball. It is the outgoing free Green potential of a source in a fixed annulus, polynomially bounded in \(L^2\) by (2) and the commutator. In a sufficiently remote compact patch and momentum cone pointing back toward the annulus, the localized semiclassical Fourier transform of that potential is rapidly decreasing by repeated nonstationary integration in the receiving variable: the distance phase has derivative pointing outwards, uniformly separated from those momenta. This covers the incoming ends over arbitrary bounded line labels. The plane itself has the claimed measure. Equal complex columns for the same plane give the same outgoing end measures along a common subsequence since the fields agree beyond the common housing by Rellich. Take all measure subsequences used in the proof jointly.

On lines hitting \(K\), mark the first point for incoming rays and the last point for outgoing rays. Write \(\mu\) for the incident measure at these endpoints (direction \(d\) understood), and \(\lambda\) for the outgoing endpoint-direction measure. Misses have been removed from both. These are finite measures. We have
\[
                      \lambda(\mathrm{all})=\mu(\mathrm{all})
                                   =|\pi_d K| ,                      \tag{4}
\]
where \(\pi_d\) denotes orthogonal projection onto \(d^\perp\) and bars denote area. Indeed test the current equation by a compactly supported function one near \(K\); any limiting current on the boundary then makes no contribution. Integrate the free transport along lines. In particular no assumption on transmission of waves through a vanishingly thin solid enters (4).

### Full-dimensional limits, including sharp corners

Suppose for now \(K\) has interior. Compact subsets of its interior lie in the bodies eventually, by convergence of convex support functions and separation. A fixed internal ball in (2) gives a uniform bound for the mass of
\[
             m_j=\tfrac12 |h q|^2 dS
\]
marked by the unit normal. Take a weak limit \(m(x,n)\); every such \(n\) is a supporting normal of \(K\) at \(x\). The area measures of the walls converge to surface area on \(\partial K\). For instance parametrize radially about the internal center; the convex gauges are locally uniformly convergent with uniformly bounded Lipschitz constants and their gradients converge at differentiability points of the limiting gauge by convex difference quotients. Apply the radial graph formula and dominated convergence (homogeneity gives the assertion for almost every direction). Almost every boundary point in area is regular, meaning its supporting unit normal \(n\) is unique. By projection along the incidence,
\[
              d\mu=a\,dS,\qquad a=(-d\cdot n)_+ .
\]
Indeed on the front graph this is the area formula. The rim projects into a set of area zero, and directions over the interior of the projection enter the interior of the convex body.

We need the lower bound on regular lit points
\[
                          dm\ \ge\ 2a^2\,dS .                          \tag{5}
\]
Here and below the regular point carries its unique normal. We give a proof by linear testing. The functions \(\bar p U\) converge weakly in local \(L^2\) to the indicator of the incoming free plane region, away from possible downstream portions on lines meeting \(K\). More precisely their limit \(v\) vanishes inside \(K\), equals one on the entering half-lines of direction \(d\) and on missed lines, and is constant along outgoing free segments of that direction. Indeed the demodulated equation is \(h\Delta(\bar p U)+2i d_j\cdot\nabla(\bar p U)=0\) in the free region. The incoming value follows from the same nonstationary test as above, first on remote upstream boxes, then by transport in the distributional equation. In all space the right side of this equation for the zero extension is \(\bar p h q\,dS\). Thus the linear wall measures converge to \(2i d\cdot\nabla v\), by (2) and the area and conormal bounds. Integrating by parts on the lines through the interior of the projection shows that on regular lit points the latter measure is \(-2i\,a\,dS\). The downstream coefficient is immaterial since the two endpoints are distinct over that interior. The projected boundary has area zero. Cauchy–Schwarz for the linear wall measures gives (5): equivalently test the inequality \(|h q|^2\ge 2\Re(\overline{g}\bar p h q)-|g|^2\) with a nonnegative weight and optimize over continuous \(g\) by density for the limiting area measure. This proves the estimate even in the presence of singular pressure concentrations.

Let \(S\) be the part of the limiting positive semidefinite stress carried by \(\partial K\). There is no interior part inside \(K\). Integrating the free part on the open segments and using (3) gives, for smooth vector fields \(V\),
\[
     \int V\cdot n\,dm
        =\int V(x)\cdot\omega\,d\lambda-\int V\cdot d\,d\mu
                           -\int S:DV .                              \tag{6}
\]
It suffices to use cutoffs one in a neighborhood of \(K\), so the formula uses just the values and derivatives there. In particular \(\operatorname{div}S\) is a finite vector measure.

Define, with \(\Pi_K\) the nearest-point projection,
\[
  f_\epsilon(x)=\frac{\operatorname{dist}(x-\epsilon d,K)^2}{2\epsilon},
  \qquad w_\epsilon=\nabla f_\epsilon
                    =\frac{x-\epsilon d-\Pi_K(x-\epsilon d)}{\epsilon}.
\]
These functions \(f_\epsilon\) are convex and \(C^1\) by the elementary projection inequalities. On the boundary they tend uniformly to zero, \(|w_\epsilon|\le1\), and \(w_\epsilon\to w\) pointwise, where \(w\) is the orthogonal projection of \(-d\) onto the outward normal cone at the point. Indeed the dilated convex sets \((K-x)/\epsilon\) increase to a dense subset of the closed tangent cone, so the nearest points tend to its projection of \(-d\); the residual gives the projection onto the polar cone by orthogonality. We have
\[
                                  S w=0 .                             \tag{7}
\]
To see this, test the measure \(\operatorname{div}S\) against \(f_\epsilon\) times an arbitrary smooth compactly supported vector field, using smooth approximation in \(C^1\). Both measures are supported on the boundary. Pass to the limit using bounded convergence for the gradient term.

Take \(V=d+\beta(x)w_\epsilon\) in (6), first mollifying \(f_\epsilon\), with smooth \(1\le\beta\le2\). The Hessian term paired with \(\beta S\) is nonnegative by convexity and may be discarded for an upper bound on the right. Pass first out of the mollification and then to the limit in \(\epsilon\). The remaining derivative term with \(\nabla\beta\) vanishes by (7). Thus for \(V=d+\beta w\)
\[
            \int V\cdot n\,dm\le
                   \int V\cdot\omega\,d\lambda-\int V\cdot d\,d\mu .    \tag{8}
\]
By \(L^1\) approximation for the three finite projected measures the same holds for any Borel \(\beta\) in this range. Take \(\beta=2\) at regular points, \(1\) elsewhere, a Borel choice by the closed graph of the unit normal sets. On regular points \(V=d+2a n\) is a unit vector, with \(V\cdot n\ge0\). Elsewhere \(V=d+w\) has length at most one and \(V\cdot n\ge0\) for **every** supporting normal, since \(-d-w\) belongs to the tangent cone. At such a point \(|V|=1\) requires \(w=0\).

Consequently (4), (5) and (8) give
\[
        \int 2a^3\,dS\ \le\ \int V\cdot n\,dm
        \ \le\ \int V\cdot\omega\,d\lambda-\int(1-2a^2)\,d\mu
        \ \le\ \int 2a^3\,dS .
\]
In particular \(\omega=V\) almost everywhere for \(\lambda\). Every nonforward outgoing ray, up to a null set of its line measure, thus leaves a **regular** illuminated point with the specular direction of that normal. This step retained any boundary concentration of the stress and did not assume that pressure concentrates only at regular points.

For the fixed reference \(K=\bar A\), its outgoing rays cover the lit face in the following precise sense: their endpoint measure dominates \(a\,dS\) there. Use (6) with \(V=\varphi n\) extended by the signed-distance normal on a tubular neighborhood, for smooth nonnegative \(\varphi\) supported on the lit patch. One has \(S n=0\) there by (7), and \(Dn\) is nonnegative tangentially. Thus
\[
          \int 2\varphi a^2\,dS\le
             \int\varphi\,dm\le\int\varphi a\,d\lambda
                                             +\int\varphi a^2\,dS .
\]
This proves the domination; in fact (4) gives equality and excludes all other hit contributions. In particular the nonforward outgoing angular measure of \(A\) has no atoms: \(n\mapsto d+2a n\) is injective for \(a>0\) and each such normal has just one wall point. It is nonzero. Straight missed lines only contribute in direction \(d\).

### A limit with no interior

Suppose the bodies giving the reference column have a limit \(K\) of empty interior. If its projection onto \(d^\perp\) has zero area, (4) and the identity on missing lines give no nonforward outgoing rays, contradicting the result for \(A\). Otherwise \(K\) is a planar convex plate whose normal \(n\) can be chosen with \(d\cdot n<0\). We show that a positive measure of the reflected rays has the **single** direction \(d-2(d\cdot n)n\), again impossible.

Use orthonormal coordinates \((z,r)\in\mathbb R^2\times\mathbb R\) with the plate at \(r=0\) and \(r\) increasing along \(n\). Work over an open disk with closure in its relative interior. Over a slightly smaller disk the upper walls are graphs \(r=b_j(z)\) with
\[
                 \|b_j\|_\infty+\|\nabla b_j\|_\infty\longrightarrow0 .
\]
Indeed \(\bar D_j\) lies in a vanishing slab and its projection contains the larger compact disk eventually by planar convex convergence. The upper graph is concave, so slopes are bounded by oscillation divided by clearance. Smoothness follows from the smooth wall and the absence of vertical tangency over the interior of the projection. In this cylinder use only the field \(W\) on \(r>b_j(z)\), setting it to zero below this graph. The local \(L^2\) estimates of (2) still hold and (3) holds locally with only the graph source. This last claim uses the zero trace, independently of the distance to the lower wall. In particular
\[
                 \int_{\text{compact subdisk}} |h q|^2\,dz\le C
\]
on the upper graph by testing the stress against a fixed nonnegative cutoff times \(n\), since \(n\cdot\nu\) is bounded below there. In the open upper half-cylinder the limiting free measure is the one already used.

We supply the local Fourier argument to avoid any estimate involving second derivatives of the graphs. Choose real \(\varphi\in C_c^\infty\) in the smaller disk and a real smooth momentum cutoff \(\eta(\xi)\) compactly supported in \(|\xi|<1\). Write \(\alpha(\xi)=\sqrt{1-|\xi|^2}\) there. Let \(\mathcal F_h\) denote the unitary two-dimensional transform with phase \(-z\cdot\xi/h\) and prefactor \((2\pi h)^{-1}\). For each choice of sign define
\[
   Q_\pm(\xi)=\frac{\eta(\xi)}{2\pi h}\int
             e^{-i(z\cdot\xi\ \pm\alpha(\xi)b_j(z))/h}
       \varphi(z) h q(z,b_j(z)) (1+|\nabla b_j|^2)^{1/2}\,dz .
\]
Then
\[
                \|Q_+\|_2^2-\|Q_-\|_2^2=o(1),\qquad
                \|Q_\pm\|_2=O(1).                                   \tag{9}
\]
Indeed the quadratic kernels on the \(z\)-side are bounded by \(C_N h^{-2}(1+|z-z'|/h)^{-N}\) for every \(N\), by integration in \(\xi\) since \(|b_j(z)-b_j(z')|=o(1)|z-z'|\) uniformly. For \(|z-z'|\le Lh\) their difference is \(o_L(1)h^{-2}\). The Schur test, first at fixed \(L\) and then \(L\to\infty\), proves (9) by the graph bound.

Here is the exact interpretation of (9) in free rays. Put \(u(r,\xi)=\mathcal F_h[\varphi W](r,\xi)\) and
\[
   B_\pm(r,\xi)=\eta(\xi)e^{\mp i\alpha r/h}(h\partial_r\pm i\alpha)u .
\]
In distributions in the cylinder, using the equation of the one-sided zero extension,
\[
  \partial_r B_\pm
   =\eta e^{\mp i\alpha r/h}\mathcal F_h\!\left[
          \varphi hq(1+|\nabla b_j|^2)^{1/2}\delta_{r=b_j(z)}
                       +2h\nabla\varphi\cdot\nabla_z W
                       +h\Delta\varphi\, W\right] .                  \tag{10}
\]
This follows by factoring \(h^2\partial_r^2+\alpha^2\). The last two terms have bounded \(L^2(dr\,d\xi)\). Fix a small \(\tau>0\); for large \(j\) the graph lies in \(|r|<\tau/2\) and \(W\) vanishes near \(r=-\tau\) on the chosen support. Integration of (10) gives
\[
                 \|B_\pm(r,\cdot)-Q_\pm\|_2\le C\sqrt{\tau}
                               \qquad(\tau<r<2\tau),
\]
by Cauchy–Schwarz with the constant independent of \(\tau\). Thus averaging the squared norms there with a smooth nonnegative unit-integral weight \(\chi_\tau(r)=\tau^{-1}\chi(r/\tau)\), \(\chi\) supported in \((1,2)\), changes the squared norms of (9) by \(O(\sqrt\tau)\).

For fixed \(\tau\) the limiting averaged norms are the free measure integrals of
\[
            \chi_\tau(r)\,\varphi(z)^2\eta(\omega_z)^2
                      (\omega_r\pm\alpha(\omega_z))^2.
\]
Indeed the exponential drops out of the norm, and Plancherel and the interior semiclassical moment formula apply to the tangential Fourier multiplier and one normal derivative. One may insert a cutoff at arbitrarily large normal momentum with a uniformly vanishing error by the interior Sobolev estimates for fixed \(\tau\). On the support of \(\eta\), \(|\omega_r|\) is bounded below by a positive constant. Thus plus selects upper-going rays and minus lower-going ones. For small \(\tau\) every such ray in the test region hits the relative interior of the plate on following the line to \(r=0\). The integral along it has \(dt=|dr|/|\omega_r|\), so taking \(\tau\downarrow0\) in (9) gives
\[
 \int_{\omega_r>0}\varphi(z)^2\eta(\omega_z)^2\,\omega_r\,d\lambda
       =\int\varphi(z)^2\eta(d_z)^2\,|d_r|\,d\mu .                    \tag{11}
\]
The common factor four was canceled. These endpoint integrals are over the disk with \(z\) evaluated on the plate. Bounded convergence follows from the angular clearance, compact spatial support and finite endpoint measures. For nonzero \(\varphi\) the incoming measure is \(|d_r|\,dz\) there. By choosing cutoffs supported arbitrarily close to \(d_z\) and equal to one there, (11) gives positive outgoing mass with exactly that tangential direction and positive normal component. This is the nonforward atom asserted above. This excludes all collapses.

### Recovering the lit wall from the oriented lines

Apply the full-dimensional result to the limit \(K\) of the competing sequence. Up to a null set of reference reflected line labels, the same line must leave \(K\) from a regular lit point, since the nonforward outgoing line measures agree. The normal is determined by its direction \(\omega\ne d\) as \((\omega-d)/|\omega-d|\). The reflected endpoint measure on \(A\) is \(a\,dS\), and its Gauss map is a smooth diffeomorphism with positive Jacobian. Thus for area almost every \(n\cdot d<0\), the point \(x_A(n)\) of support and a point \(x_K(n)\) of support are on the same oriented line of direction \(d+2a n\). Here the equality of measures is used in the space of **lines**, retaining the transverse offset. The endpoint of a hit line is a Borel function of the line label for each convex set, so exceptional labels may be pulled back by the reference ray map.

The Lipschitz support function \(h_K\) is differentiable almost everywhere on the sphere and there the unique supporting point equals \(h_K n+\nabla_{S^2} h_K\), by differentiation of a maximum of linear forms. Put \(H=h_K-h_A\). For almost every lit \(n\) there exists a real \(t\) such that
\[
        H n+\nabla_{S^2}H=t(d+2a n),\qquad H=t a,\qquad
                  \nabla_{S^2}H=t(d-(d\cdot n)n).
\]
Consequently \(\nabla_{S^2}(aH)=0\) almost everywhere there. This Lipschitz product is constant on the connected open hemisphere, and zero by continuity at the rim. This proves (1).

Finally a contrary sequence for uniform convergence of the lit support functions would have converging directions of support and a Hausdorff convergent subsequence, by the included uniform housing result. The limit would contradict (1). A subsequence of inradii tending to zero would give a limit with no interior by the internal ball argument. None of these conclusions requires equality of the actual fields in bounded common-fluid components.

### Appended uniform housing argument


# All single-plane rivals of a fixed smooth obstacle lie in one ball at every frequency

## Statement

Fix a nonempty bounded sound-soft material \(A\subset\mathbb R^3\) with connected material, compact connected smooth embedded one-sided complete wall \(\Gamma\) and connected own exterior. For each \(k>0,d\in S^2\) use just \(p(x)=e^{ikd\cdot x}\) and the full complex FF4 column with \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). Write \(\mathcal B_A(k,d)\) for all original obstacles giving this column, including \(A\). No topology, size, trapping condition, regularity bound or joint-fluid connectivity is imposed on the competitors beyond the original assumptions.

1. There is one finite ball \(H_A\), depending only on the fixed reference and the coordinate origin, that contains the closures of **every** member of **every** \(\mathcal B_A(k,d)\), for all \(k>0,d\in S^2\) at once. In particular the outer volume of the union, even over all experiments, is bounded by a constant of \(A\), and the number of realizers in each individual fiber is \(O_A((1+k)^3)\).

2. For \(k\ge1\), write \(q=\partial_\nu U_A(\cdot;k,d)\) for the actual conormal, \(K=\pi_d\bar A\) for the transverse planar projection, and \(\operatorname{fill}(L)\) for the compact planar set obtained by adjoining the bounded complementary components of a compact set \(L\). With constants \(C_A\ge 2\) depending only on \(A\), put
\[
 \rho_A(k,d)=C_A\left(\frac{\log(C_A(1+\|q\|_{L^\infty(\Gamma)}))}{k}\right)^{1/3}.
\]
For every \(B\in\mathcal B_A(k,d)\), even when it crosses the reference,
\[
           \pi_d\bar B\ \subset\ \operatorname{fill}\bigl(\{b:\operatorname{dist}(b,K)\le\rho_A(k,d)\}\bigr). \tag{1}
\]
In particular \((h_B(n)-h_A(n))_+\le\rho_A(k,d)\) for every unit \(n\perp d\), where \(h_D(n)=\sup_{x\in\bar D}x\cdot n\). A transverse protrusion by \(\delta>0\) requires \(C_A(1+\|q\|_\infty)\ge \exp(c_A k\delta^3)\) on the **smaller-in-that-direction fixed reference**. The field, resonant energy and curvature of the protruding obstacle are unrestricted.

For every \(\epsilon>0\) there is a measurable exceptional set \(J_{A,\epsilon}\subset[1,\infty)\) of length at most \(\epsilon\), independent of \(d\) and \(B\), outside which the radius in (1) can be taken to be \(C_{A,\epsilon}(\log(2+k)/k)^{1/3}\). The same rate holds without exclusions along any family where the physical conormal grows at most polynomially, with the constants depending on that bound. Along a sequence \(k_j\to\infty,\ d_j\to d_0\) with \(\log(2+\|q_j\|_\infty)=o(k_j)\), every Hausdorff limit \(L\) of the compact material closures of matched \(B_j\) satisfies
\[
                        \pi_{d_0} L\ \subset\ \operatorname{fill}(\pi_{d_0}\bar A).
\]
Such subsequential limits exist by part 1. Filling is retained for a general nonconvex projection.

## Proof

**The established contact input.** For completeness the packet includes the oblique signed-contact proof, the longitudinal source-cone proof and the full exterior-circle projection argument. For a unit normal \(n\) of a support gap \(g=h_B(n)-h_A(n)>0\), choose any \(e\perp n\) with \(\alpha=|d\cdot e|>0\), and start above the midpoint of the gap. The oblique theorem produces \(z=x+it e\), with \(x\cdot n>h_A(n)+g/2\), and a real source point \(y_*\in\Gamma\) satisfying
\[
 (x-y_*)\cdot e=0,\qquad |x-y_*|=T,\qquad T=|t|>g/2 .
\]
There is a single limiting family \(r_y^2=Q_y(z)=(z-y)\cdot(z-y)\) on the complement of the contact circle in \(\Gamma\), with both equations
\[
 4\pi p(z)=\int_\Gamma q(y)e^{ikr_y}/r_y\,dS_y,\qquad
 4\pi p(z)^{-1}=\int_\Gamma\bar q(y)e^{-ikr_y}/r_y\,dS_y .                    \tag{2}
\]
The longitudinal projection theorem uses these equations for \(e=d\). Its set of exterior contact centers is denoted by \(\mathcal C_A\subset d^\perp\setminus K\) here. It gives \(\pi_d\bar B\subset\operatorname{fill}(K\cup\mathcal C_A)\). At each center \(b\) in that set one has \(b=\pi_d x\) and a point \(y_*\) satisfying the same two displayed geometric identities. All these results compare fields only on the unbounded common fluid. Their original fixed-frequency constants are not taken to be uniform in \(k\) in what follows.

**An integrable kernel uniformly down to a real contact.** There is \(C_\Gamma\) independent of the real unit \(e\), \(x\) and \(T\) such that, for all the contacts above,
\[
                              \int_\Gamma |Q_y(z)|^{-1/2}\,dS_y\le C_\Gamma .    \tag{3}
\]
For large \(T\) the large-target estimate in the attached oblique argument gives (3), in fact \(O(T^{-1/2})\). For \(T\) in a compact subinterval of \((0,\infty)\), \(x\) ranges in a compact set because \(|x-y_*|=T\). At any zero of \(Q_y\) the two real vectors \((x-y)/T,e\) are perpendicular and unit. Projected into a two-dimensional tangent plane, at least one has projection length at least \(1/\sqrt2\). A tangential coordinate derivative of \(\Re Q/T\) or \(\Im Q/T\) is therefore bounded away from zero on a neighborhood. Integration of \(|u|^{-1/2}\) in that coordinate is uniformly bounded there, also if the chosen real coordinate vanishes; a finite cover and the bound away from zeros prove the assertion on the compact parameter set.

Here the small \(T\) endpoint matters. A fixed compact smooth embedded surface has \(|\Gamma\cap B_r(x)|\le C r^2\) at all sufficiently small radii, uniformly in the center, by a finite family of graph charts. On \(|x-y|\ge2T\), \(|Q_y|\ge \frac34 |x-y|^2\), so the integral is uniformly bounded by this area bound and dyadic annuli. On \(|x-y|\le2T\) use coordinates \(Y=(y-x)/T\); in these coordinates the surface inside \(B_2(0)\) is covered by a bounded number of small graph rectangles with uniformly bounded metric and a uniform modulus of variation of their tangent planes, for all sufficiently small \(T\). For clarity, all their physical points lie within \(3T\) of the same contact point \(y_*\). The uniformly parametrized graph of the fixed embedded surface through \(y_*\) contains all those points for \(T\) small, and after rescaling it has bounded slopes and second derivatives on a fixed larger disk. One may cover a disk of fixed size by fixed smaller squares. Where the normalized quantity \(T^{-2}Q_y=(ie\,\operatorname{sgn}t-Y)^2\) is small, some tangential coordinate derivative of its real or imaginary part is bounded below in modulus by a universal positive constant up to graph metric constants, using the same projection observation. Small rectangles preserve this sign and lower bound, and the other derivative bounds are uniform. Integrating one coordinate and then the other bounds the normalized integral on the graph. The Jacobian and kernel prefactors contribute \(T^2/T=T\). This proves (3).

**A diameter estimate at the actual source contact.** Put \(D=\operatorname{diam}\Gamma\). Since \(Q_{y_*}=0\) and the complex vector \(z-y_*\) has Hermitian norm \(\sqrt{2}T\),
\[
 |Q_y(z)|=\bigl|-2(z-y_*)\cdot(y-y_*)+|y-y_*|^2\bigr|
            \ \le D^2+2\sqrt2 DT .
\]
In particular every sign of every root satisfies \(|\Im r_y|\le \sqrt{D^2+2\sqrt2 DT}\). Choosing the larger incident exponential in (2), (3) gives
\[
                k\left(\alpha T-\sqrt{D^2+2\sqrt2 DT}\right)
                   \le \log\!\big(C_\Gamma'(1+\|q\|_\infty)\big).               \tag{4}
\]
Multiplying the old far-target constants by frequency-dependent factors would not yield this estimate. It uses the actual finite contact and the same real source point \(y_*\) for the bound over the whole wall.

For the fixed smooth obstacle, \(\|q(\cdot;k,d)\|_\infty\le C_A e^{C_A k}\) for \(k\ge1\) uniformly in direction, including trapping. Indeed take a smooth spatial cutoff \(\chi=1\) near \(A\) with compact support. The total minus \((1-\chi)p\) is an outgoing field of zero Dirichlet trace with compact volume source given up to sign by \([\Delta,\chi]p\), of polynomial norm. Burq's cutoff exterior Dirichlet resolvent bound, Theorem 2, equation (0.5) and Remark 0.1, controls its local \(H^1\) norm by an exponential. Changing the sign convention for the radiation is harmless by conjugation. Fixed smooth boundary elliptic estimates applied to \(\Delta U=-k^2 U\), with nested cutoffs, give a fixed power of \(1+k\) times this norm as an \(H^4\) bound on a smaller collar. The trace theorem and Sobolev embedding on the two-dimensional compact wall bound the conormal in \(L^\infty\). On a compact positive band continuity of the exterior problem fills in bounded frequencies. [Burq, Acta Mathematica, Theorem 2](https://doi.org/10.1007/BF02392877).

Thus whenever \(k\ge1,\ \alpha\ge c_0>0\), (4) bounds \(T\) by a constant \(T_A(c_0)\) independent of frequency, incidence and unknown competitor: a linear function of \(T\) exceeds a fixed square root plus a fixed constant for large \(T\). Choose an orthonormal basis \(n_1,n_2,n_3\) with \(|n_i\cdot d|=1/\sqrt3\), by orthogonal invariance. For each of its six signed normals choose \(e\) along the normalized projection of \(d\) onto \(n^\perp\), so that \(\alpha=\sqrt{2/3}\). Every positive support gap in one of these directions is bounded by \(2T_A(\sqrt{2/3})\). The support inequalities in these orthonormal coordinates enclose each \(B\) in a ball of radius \(\sqrt3(\max_{\bar A}|x|+2T_A(\sqrt{2/3}))\) independent of the chosen frame.

At \(0<k\le1\) the physical conormals on the fixed reference are uniformly bounded. One direct justification is truncation on a large sphere: the outgoing spherical DtN has a continuous limit at zero (the decaying harmonic exterior map), with operator-norm continuity \(H^{1/2}\to H^{-1/2}\) by the spherical harmonic multipliers. Equivalently use the compact smooth combined-field equation whose kernels extend continuously to \(k=0\). The exterior decaying harmonic zero-Dirichlet problem is unique and the static truncated variational form is coercive (the gradient and the positive form of minus the harmonic exterior DtN control constants). Bounded inversion near zero and ordinary compact positive-band estimates, followed by the same fixed smooth-boundary estimates for the total, give the uniform conormal bound. The real single layer then has \(|s_A(x)|\le C_A/\operatorname{dist}(x,\Gamma)\), so no physical zero occurs outside a fixed large ball. If a candidate \(B\) protruded past that ball, its point of largest radius would be approached along a radial half-ray lying outside both obstacles in the unbounded common fluid, forcing the total of \(A\) to vanish there. This completes uniform confinement. Alternatively the established unrestricted fiber housing bound \(C_A(1+k)\) already covers this compact range.

Enlarge the resulting ball slightly. All closed representatives in one experiment fit strictly in this same housing. The attached original spectral-budget proof gives \(3(m-1)\le n_H(k^2)\) for \(m\) such representatives. Dirichlet monotonicity and comparison with a containing cube whose sine modes have an explicit integer-lattice count imply \(n_H(k^2)\le C_H(1+k)^3\). The volume of any union is bounded by the housing volume.

**Transverse penetration of the measured plane.** Apply (4) for \(e=d\), \(\alpha=1\). On every exterior contact producing a center \(b\in\mathcal C_A\), \(0<T\le T_A(1)\). Put \(\delta=\operatorname{dist}(b,K)>0\), so \(T\ge\delta\). For \(r_y=u+iv\) write \(R_y=|\pi_d(x-y)|\ge\delta\). The real and imaginary parts of the square-root equation give exactly
\[
          (T^2-v^2)(T^2+u^2)=T^2R_y^2 .
\]
This follows by using \(u^2-v^2=(d\cdot(x-y))^2+R_y^2-T^2\) and \(uv=t\,d\cdot(x-y)\). It holds for either sign and at a zero by continuity. Hence \(|v|\le T\). Also \(T^2+u^2\le T^2+D^2+2\sqrt2 DT\le C_A\). Consequently
\[
                     T-|v|=\frac{T^2R_y^2}{(T+|v|)(T^2+u^2)}
                                 \ge c_A T\delta^2\ge c_A\delta^3 .
\]
Select the growing longitudinal incident exponential in (2). With (3) this gives \(e^{c_A k\delta^3}\le C_A(1+\|q\|_\infty)\). All centers in \(\mathcal C_A\) therefore lie within the radius in (1) of \(K\). Filling is monotone under inclusion, which proves (1). The convex hull of a compact planar set contains its fill, and the support function of the closed \(\rho\)-neighborhood increases by exactly \(\rho\), yielding the support inequality.

Lafontaine, Spence and Wunsch give a polynomial cutoff-resolvent estimate outside a frequency set of prescribed arbitrarily small total measure for a fixed smooth Dirichlet obstacle. Their Theorem 1.1 applies in dimension three (see also Corollary 3.7 for the Dirichlet case). Apply it to the fixed cutoff enclosing the above forcing. The cutoff, obstacle and exceptional set depend on no incident direction, and the forcing bounds and elliptic estimates are uniform in \(d\). This yields \(C_{A,\epsilon}(1+k)^M\) for the physical conormal there, hence the claimed rate. [Lafontaine, Spence and Wunsch, CPAM](https://doi.org/10.1002/cpa.21932).

Finally if \(\rho_A(k_j,d_j)\to0\), rotate the varying transverse planes to the limiting one by rotations tending to the identity. The projections of the fixed compact material then converge in Hausdorff distance. Every compact subset of the unbounded complement of \(\pi_{d_0}\bar A\) is eventually outside the filled neighborhoods in (1): each of its points has a path of positive clearance to a circle enclosing all the sets, with an open tube around an initial neighborhood, and finitely many such neighborhoods cover the compactum. Together with compactness of all the \(B_j\) in one ball this proves the stated limit inclusion. It does not require limits of the walls to be smooth.

## Comparison with the existing arguments

The mathematical inputs about contact and spectral counts are enclosed below. The former high-frequency estimate for an unrestricted competitor was \(|x|\le C_A(1+k)\) with transverse size \(O_A(\sqrt{1+k})\); the volume and cardinality bounds were \(O_A(1+k)\) and \(O_A((1+k)^4)\). The analytic transverse-cap estimate controlled pressure on a lower obstacle using a fixed analytic upper reference and a supplied housing. Here the body with smaller transverse support is the fixed smooth reference, the other wall is arbitrary, and the entire filled planar inclusion retains nonconvex information. A rival contained inside the new housing and projected sets remains possible. The original CB question is open.



# Full supporting source — oblique-signed-contacts.md

# Oblique common zeros and the signed real-source contact for original CB pairs

## Statement

Let \(D\) be any original CB obstacle in \(\mathbb R^3\), let \(p(z)=\exp(ikd\cdot z)\) be its one prescribed unit plane, and let \(q=\partial_\nu U_D\) be its actual material-outward conormal on the entire wall \(\Gamma\). Use the outgoing convention \(U_D=p-S^+_\Gamma q\), with kernel \(e^{ikr}/(4\pi r)\). Write \(z=x+iv\), \(R=(|x|^2+|v|^2)^{1/2}\), \(L=z\cdot z\), and \(Q_y=(z-y)\cdot(z-y)\), using the complex bilinear dot product. If \(Q_y\ne0\) on the source, a continuous square-root family \(r_y^2=Q_y\) on \(\Gamma\) is called a lift. For any lift define the two fields
\[
 U^+(z)=p(z)-\frac1{4\pi}\int_\Gamma q(y)\frac{e^{ikr_y}}{r_y}\,dS,\qquad
 U^-(z)=p(z)^{-1}-\frac1{4\pi}\int_\Gamma \overline{q(y)}\frac{e^{-ikr_y}}{r_y}\,dS.
\]
They agree near the real fluid with the physical and reflected analytic germs on the positive lift. At any simultaneous zero on any lift with sufficiently large \(R\), constants depending on the fixed obstacle, origin, \(k,d,q\) give
\[
 |L|^{1/2}+|d\cdot v|\ \le C\,R/\log(2+R).                                      \tag{1}
\]
In particular the simultaneous zero targets with \(v=t e\), \(|d\cdot e|\ge c>0\), \(e\) any real unit vector, lie in a bounded set. The bound is uniform in those \(e\) and in the transverse base. Characteristic contacts are excluded only when evaluating a lift before taking limits.

Suppose now \(A,B\) have equal complete original far fields. Let \(h_D(n)=\sup_{\bar D}n\cdot x\), assume \(h_B(n)>h_A(n)\) for a real unit \(n\), and let \(e\perp n\) be any unit vector with \(d\cdot e\ne0\). Write \(\pi_e\) for orthogonal projection to \(e^\perp\). Choose \(h_A(n)<h<h_B(n)\). For **every** regular value \(b_0\in\pi_e B\) of \(\pi_e|_{\partial B}\) with \(b_0\cdot n>h\) for which the top point in direction \(e\) has nonzero physical \(q_B\), there is a contact at
\[
 b_*=b_0+Tn,\quad T>0,\qquad z_*=b_*+(s+it)e,\quad s,t\in\mathbb R,\ t\ne0.
\]
Such starting bases fill a nonempty open subset of the cap. The real characteristic circle
\[
 C_*=\{y:y\cdot e=s,\ |\pi_e y-b_*|=|t|\}
\]
meets \(\Gamma_A\), and its tangent line belongs to \(T_y\Gamma_A\) at each intersection. There is one limiting square-root family \(r_*(y)\) continuous locally on \(\Gamma_A\setminus C_*\) with \(r_*^2=Q_y(z_*)\), for which **both** equalities hold:
\[
 4\pi e^{ikd\cdot z_*}=\int_{\Gamma_A}q_A(y)\frac{e^{ikr_*(y)}}{r_*(y)}\,dS,\qquad
 4\pi e^{-ikd\cdot z_*}=\int_{\Gamma_A}\bar q_A(y)\frac{e^{-ikr_*(y)}}{r_*(y)}\,dS .       \tag{2}
\]
The integrals use surface measure, converge absolutely, and ignore the measure-zero contact circle. The statement covers crossing pairs and bounded hidden common fluid. It does not assume fields agree there. Every strictly nested pair has the stated support gaps in the outward order. For pairs without a support gap in a particular direction the contact assertion makes no inference in that direction.

## Proof

### The far-target product estimate

For any fixed compact smooth wall there are constants with
\[
   \int_\Gamma |Q_y|^{-1/2}\,dS_y\le C R^{-1/2}                                   \tag{3}
\]
for all large \(R\). For a sequence tending to infinity take a limiting normalized \(z/R=u+iw\). If its bilinear square is nonzero, \(Q_y\) has magnitude comparable to \(R^2\) uniformly. Otherwise \(u,w\) are nonzero orthogonal real vectors of equal lengths. On every real two-dimensional tangent plane to the source, at least one of \(u,w\) defines a nonzero linear functional. In finitely many fixed surface rectangles covering the wall, choose a source coordinate in which either \(\Re(Q_y/R)\) or \(\Im(Q_y/R)\) has derivative of fixed sign bounded away from zero, uniformly sufficiently far along this subsequence. The derivatives converge to those of the linear functions \(-2u\cdot y,-2w\cdot y\). They are also bounded above. For the chosen real component \(a\), change variable in that coordinate and use \(|Q_y/R|^{-1/2}\le |a|^{-1/2}\) and bounded integrals of the latter over real intervals of bounded length at arbitrary positions. This proves (3) by subsequence contradiction, including near characteristic targets.

For all \(y\), \(|Q_y-L|\le C_0 R\) for \(R\ge1\), increasing \(C_0>0\) if needed. Suppose first \(|L|>2C_0R\). In the disc \(|w-L|\le C_0R\), a chosen analytic square root has size comparable to \(\sqrt{|L|}\) and derivative bounded by \(C/\sqrt{|L|}\). Connectedness of the full wall makes any lift equal to this choice everywhere or to its negative everywhere. Thus the oscillation of \(\Im r_y\) over \(\Gamma\) is at most \(C R/\sqrt{|L|}\). At a common zero multiply the two bounds of the integrals in the definition. The product of the moduli of the two prescribed incident terms is exactly one. It follows that
\[
                  1\le C |L|^{-1}\exp(CR/\sqrt{|L|}).                              \tag{4}
\]
Since \(|L|>2C_0R\), \(\log(|L|/C)\ge c_0\log(2+R)\) for all sufficiently large \(R\). Taking logs proves the bound for \(\sqrt{|L|}\) in (1). In the other case it is at most \(\sqrt{2C_0R}\), which obeys the same conclusion. Equation (3), applied to the incident term of larger modulus in the two equalities, then gives
\[
  e^{k|d\cdot v|}\le C R^{-1/2}\exp\!\left(k\sqrt{|L|+C_0 R}\right).
\]
This proves (1). If \(R\) tends to infinity along such zeros, \(L/R^2\to0\), so \(|x|/R\) and \(|v|/R\) both tend to \(1/\sqrt2\). This contradicts the remaining bound in (1) when \(|d\cdot v|\ge c|v|\). It also excludes large real targets. No frequency variation is used.

### A cap in the unbounded common exterior

Fix \(e,n,h\) as stated. On every line \(b+\mathbb R e\) with \(b\cdot n>h\), material \(A\) is absent. For \(b\in\pi_e B\) a regular value of the compact wall projection, its top boundary point is transverse to \(e\), and its upward ray goes to infinity outside both materials. The top sheet is a smooth local graph: regular fibres are finite, the projection is locally invertible at their points, and compactness excludes additional sheets near that fibre. The upper side is in the unbounded common exterior. This cap in \(\pi_e B\) has nonempty interior by \(h_B(n)>h\) and openness of \(B\). Sard's theorem and compactness of the set of critical values give a nonempty open set of regular values there. On an open top graph the conormal cannot vanish identically; zero Cauchy data would force the physical exterior total field to vanish, contradicting its incident wave and radiation condition. Hence the eligible starting set is open and nonempty.

Rellich and unique continuation give equality on the upper side of the top graph. The true \(U_A\) is analytic through it, and its trace on the graph vanishes. At an eligible base \(b_0\), \(\partial_e U_A=(e\cdot\nu_B)q_B\ne0\). The graph is real analytic there by the real implicit function theorem for a suitable real component of \(U_A\). On the complex plane \(z=b_0+\zeta n+\lambda e\) its real restriction to \(b=b_0+\zeta n\) thus supplies a common holomorphic curve germ for the actual outgoing and reflected fields. Its \(\zeta\)-projection is nonconstant.

### A contact on every indicated ray

Take the open component where every \(Q_y\) on \(\Gamma_A\) is nonzero, through the starting target, in this complex two-plane. The continuation of the positive roots is on a one- or two-sheeted cover. Local lifts follow by the square-root series uniformly on the compact source, and at one target two lifts differ only by a common sign on the connected wall. The two integrals are holomorphic on this cover. The irreducible component \(Z\) of their simultaneous zero set through the indicated germ is a closed analytic curve there, since one field has nonzero \(\lambda\)-derivative at the starting point. Projection to \(\zeta\) is open on \(Z\) by normalization and the open mapping theorem. No branch can be locally constant for this projection on an irreducible nonvertical curve. By (1) the interval issuing from zero along the positive real ray in that projection has a finite right endpoint \(T>0\), and all \(\lambda\)'s over its real points are bounded. Take a sequence \(\zeta_j\uparrow T\), with corresponding lifts in \(Z\), and extract a convergent subsequence of \(\lambda_j\). In the absence of a real-source zero at the limiting target an evenly covered neighborhood and closedness give a point of \(Z\) over \(T\); openness would extend the interval. Thus at least one \(Q_y(z_*)=0\).

The real and imaginary parts yield \(C_*\) as in the statement; \(t\ne0\) since \(b_*\cdot n>h_A(n)\). A transverse intersection between \(C_*\) and the source would give rank two for \(d_y(\Re Q_y,\Im Q_y)\) restricted to the wall and hence a real-source zero for every nearby complex target by the real implicit function theorem. The preceding targets are source-free. Thus every intersection is tangent.

It remains to retain the signs and phases at this limit. On each sufficiently small connected precompact rectangle in \(\Gamma_A\setminus C_*\), a fixed nonvanishing local root at \(z_*\) extends to nearby targets. Relative to that choice each preceding lift has a constant sign there. A countable cover of such rectangles and diagonal extraction give simultaneous locally uniform convergence to a continuous root on their union, with consistent values on intersections. At every source zero at \(z_*\), the ambient real differentials of \(\Re Q_y,\Im Q_y\) are independent: the two vectors \(x_*-y,v_*\) are perpendicular and have the same nonzero length. As in (3) one real source-coordinate derivative of one component is bounded away from zero on each of finitely many small rectangles near the contact set. Away from it use ordinary uniform bounds. Fix \(1<p_0<2\). Changing a coordinate and integrating \(|a|^{-p_0/2}\) yields a uniform \(L^{p_0}(\Gamma_A)\) bound for \(|Q_y|^{-1/2}\) at nearby targets. The exponential factors are uniformly bounded there. A circle has zero two-dimensional surface measure on a smooth wall. Uniform integrability and the pointwise limit off that circle now give convergence of **both** complex source integrals on the very same subsequence, proving (2). No regularity of \(q_A\) across a complexified source was assumed.


# Full supporting source — transverse-source-cone-contacts-for-nested-walls.md

# Nonreal source-cone contacts forced by every strictly enclosing zero wall of a true plane

## Statement

For one original smooth sound-soft obstacle \(A\) at arbitrary fixed \(k>0,d\in S^2\), let \(\Gamma=\partial A\), \(q=\partial_{\nu_A}U_A\), \(p=e^{ikd\cdot x}\) and \(Q_y(z)=(z-y)\cdot(z-y)\) with bilinear dot. For any \(z=x+iv\) avoiding all \(Q_y=0,\ y\in\Gamma\), and any continuous choice \(r_y^2=Q_y(z)\) on the connected source wall, form the two continued layers
\[
 L_+(z)=e^{ikd\cdot z}-\int_\Gamma {e^{ik r_y}q(y)\over4\pi r_y}\,dS_y,\qquad
 L_-(z)=e^{-ikd\cdot z}-\int_\Gamma {e^{-ik r_y}\overline{q(y)}\over4\pi r_y}\,dS_y .  \tag{1}
\]
At the real positive branch these are the actual total and its conjugate continuation. At every simultaneous zero on any such sheet,
\[
    k(|v|-|d\cdot v|)\ \ge\ \tfrac12\log(1+|v|)-C_A .              \tag{2}
\]
For \(v\) parallel to \(d\) all these simultaneous zeros, including both signs of the roots, are contained in a single fixed compact set of \(z\). Constants may depend on this physical experiment; no analyticity of \(\Gamma\) is required.

Suppose an original \(B\) with \(\bar A\Subset B\) produces exactly the same full complex far field for the very same unit plane. Fix **any** transverse unit \(e\perp d\). Write \(h_A(e),h_B(e)\) for the solid support heights. For every \(h_A(e)<h<h_B(e)\), there must exist a *nonreal* \(z_*=b_*+(s_*+it_*)d\), \(b_*\perp d,\ b_*\cdot e>h\), with \(0<|t_*|\) bounded by the above compactness, such that
\[
 \{y\in\Gamma:\ y\cdot d=s_*,\quad |y-(y\cdot d)d-b_*|=|t_*|\}\ne\varnothing . \tag{3}
\]
In particular \(|t_*|\ge h-h_A(e)\). The two equalities \(L_+(z_*)=L_-(z_*)=0\) still hold as absolutely convergent integrals for limiting root signs on the complement in \(\Gamma\) of this characteristic circle. The *same* limiting signs are used in the two equalities. These contacts are limits of simultaneous zeros on the holomorphic source-root cover; so a circle intersecting \(\Gamma\) without the two integral conditions is insufficient. A strict nesting cannot admit a continuation free of such obstructions on the indicated exterior projection half-plane. This is a necessary test in the original geometry, and does not exclude all possible contacts or settle the unrestricted conjecture.

## Proof

The physical formulas follow from the outgoing representation of the zero-extended total and conjugating on the real positive branch. Off all source cones the two square root signs, when available continuously over \(\Gamma\), give a holomorphic two-sheeted covering over the open base where they exist. Indeed nearby \(Q_y(z')/Q_y(z)\) are uniformly close to one on the compact wall and have the unique roots close to one. If a continuous root exists there are exactly two by connectedness. Existence or failure is locally constant within the cone-free base. The integrals are holomorphic on this cover by uniform separation from zero.

**A uniform absolute majorant at large imaginary part.** For a fixed compact smooth embedded wall there is a constant \(C\) with
\[
       \sup_x\int_\Gamma |Q_y(x+iv)|^{-1/2}\,dS_y\le C |v|^{-1/2}
                                          \quad(|v|\ge T_0).          \tag{4}
\]
The singular kernel at a circle is integrable. Here are details uniform in \(x\) and the direction of \(v\). Write \(T=|v|\). Where \(|Q_y|\ge cT^2\) the integrated bound is \(C/T\). Where \(|Q_y|<cT^2\), take a sufficiently small fixed \(c>0\). The vectors \(u=(x-y)/T\) and \(w=v/T\) there have lengths comparable to one and satisfy \(|u\cdot w|\le c/2\), since \(\Re Q=|x-y|^2-T^2,\ \Im Q=2(x-y)\cdot v\). At least one of their projections onto the two-dimensional tangent plane of \(\Gamma\) has length bounded below by a fixed positive number. Use a finite cover by small fixed smooth parametrized patches, with bounded derivative and inverse tangent metric, and a smaller cover by rectangular chart boxes. Choose each patch sufficiently small that its coordinate tangents change by a fixed small amount. If the small-\(Q\) region meets a box, one coordinate derivative of either \(\Re Q/T\) or \(\Im Q/T\) has fixed sign and is bounded away from zero throughout that box, by the above projection at one meeting point, bounded chart distortion and \(|(x-y')/T-u|\le \operatorname{diam}\Gamma/T\) for large \(T\). The same derivative is uniformly bounded above. Along a fixed coordinate line the range of this chosen real component thus has bounded length (its center may vary). Integrating its inverse absolute square root on this interval is uniformly bounded, also when the interval contains zero. Since \(|Q/T|\) dominates that component, integrating along the other coordinate and summing the finitely many boxes proves (4). The same local argument at bounded parameters with \(v\ne0,\ Q_y=0\), taking small boxes about the circle intersections and a positive lower bound on \(|v|\), gives locally uniform integrability even for \(|Q_y|^{-p/2}\) for each fixed \(1<p<2\). Away from those boxes use continuity and compactness.

For any branch of the square root one has \(|\Im r_y|\le|v|\), by squaring the formula for the imaginary part of a square root and using \(|Q_y|\le|x-y|^2+|v|^2\). Thus when (1) both vanish, choose the sign whose plane modulus is \(e^{k|d\cdot v|}\). Its layer modulus is at most \(C\|q\|_\infty e^{k|v|}/\sqrt{|v|}\) for \(|v|\ge T_0\), proving (2) after enlarging \(C_A\). For \(v\parallel d\) the imaginary part is now bounded; as \(|x|\to\infty\) the kernel denominator grows uniformly and both exponential moduli stay bounded, whereas the larger plane modulus is at least one. This proves compactness on all real-transverse fibers. No continuation through the complete source wall is used.

**An obstruction in every exterior height strip.** Put \(D=\{b\in d^\perp:b\cdot e>h\}\), a connected real half-plane. The set of possible sheets in (1) includes the positive real sheet at all \(b+s d,\ b\in D\), since these lines miss \(\bar A\). Let \(Y\subset D\) consist of the real transverse coordinates \(b\) of all simultaneous zeros above \(z=b+\lambda d\) on the cone-free root cover, where \(\lambda\) is complex. This set has nonempty interior. Indeed there is a point in the material of \(B\) with transverse height greater than \(h\); its projection has an open neighborhood in the projection of \(B\), within \(D\). Choose there a regular value of the smooth projection \(\partial B\to d^\perp\) by Sard's theorem (the boundary of a bounded open body is encountered on the line). A neighboring open set of projected wall points gives actual real simultaneous zeros, since \(U_A\) vanishes on all of \(\partial B\) by equality of the single far fields and strict nesting. All these real points use the physical positive root.

Suppose for contradiction that no sequence of simultaneous zeros with \(b_j\in D\), \(b_j\to b_*\in D\), hits a source cone in the limit. By the compactness on longitudinal fibers, every such sequence has a convergent target subsequence, and the assumption makes its limit cone free. Root choices, of which there are only two locally, then converge after extraction as well. In particular \(Y\) is closed relative to \(D\). For each fixed \(b_0\in D\) the simultaneous zeros on its complex longitudinal fiber form a compact complex analytic set on the root cover of an open subset of the \(\lambda\)-plane. It must be finite: otherwise an accumulation would give an entire open component in the common set by one-variable analyticity, but a compact complex analytic curve cannot have the nonconstant holomorphic local coordinate \(\lambda\) (equivalently apply its maximum modulus principle). This includes the possibility of an empty fiber.

Near a nonempty finite fiber the projection has a local finite analytic description, also for real \(b\). Around each lift choose a small isolating \(\lambda\)-disk in a cone-free product neighborhood over complex transverse parameters. At least one of the two functions is not identically zero on the central disk and has an isolated zero there. Weierstrass preparation or a finite contour factorization gives a monic polynomial in \(\lambda\) representing its nearby zeros in that disk. Divide the other holomorphic function by that polynomial and take the resultant with the polynomial remainder. The vanishing of this one holomorphic function of the two complex transverse coordinates describes the projected common zeros on that neighborhood, including the case of identically zero resultant. Shrink if necessary so that all polynomial roots remain in the disk. An empty central fiber has a real neighborhood with empty projection by the compactness argument. Near a nonempty fiber no further common zeros can occur for real \(b\) outside the finitely many selected neighborhoods, again by compactness and local lifting. Thus \(Y\) is locally on the real plane a finite union of complex-holomorphic zero loci restricted to real arguments. If a point is in the closure of its interior, the product of the finitely many defining functions vanishes on a real open subset of a connected neighborhood; the real analytic identity theorem makes the entire neighborhood part of \(Y\). The interior of \(Y\) is therefore closed as well as open relative to \(D\). Since it is nonempty, it would fill this unbounded half-plane, contrary to the boundedness from (2) and (4).

There must consequently be a sequence of simultaneous zeros converging over some \(b_*\in D\) to a cone contact in that fiber. It cannot be a real target since the half-plane's longitudinal lines miss \(\Gamma\). The real and imaginary parts of \(Q_y=0\) give exactly (3), and taking the transverse \(e\)-projection gives the claimed lower bound on \(|t_*|\). Outside the contact circle, along the chosen subsequence the square roots converge locally uniformly in \(y\) after further extraction: fix a base point in each component of the relatively open surface complement of the circle (there are at most countably many), select converging signs there by diagonalization and continue along compact paths in that component using the nonvanishing of the limiting \(Q_y\). This also rules out incompatible signs around any closed path there, as the approximating roots were single-valued on the real wall. The exceptional circle has surface measure zero. The locally uniform \(L^p\) bound above, \(1<p<2\), and bounded exponentials at the finite target give uniform integrability. Passing to the limit in the two zero equations (1) by Vitali convergence establishes both absolutely convergent contact conditions.


# Full supporting source — all-competitor-projections-and-exterior-circle-contacts.md

# Projected silhouettes of every exact competitor are screened by exterior tangent characteristic circles

## Statement

Let \(A\) be any original three-dimensional obstacle, with its actual plane-wave density \(q=\partial_{\nu_A}U_A\) for the specified \(k,d\). Denote the solid transverse projection by \(K=\pi_d\bar A\subset d^\perp\). At \(z=b+(s+it)d\), \(b\in d^\perp,\ t\ne0\), put \(C_z=\{y:y\cdot d=s,\ |\pi_d y-b|=|t|\}\). Call \(b\notin K\) a contact center if the following three tests hold for some such \(z\).

1. \(C_z\) meets \(\partial A\), is disjoint from the open material \(A\), and at every meeting point its tangent line belongs to \(T_y\partial A\).
2. The two absolutely convergent equations (1) of the [source-cone proof](transverse-source-cone-contacts-for-nested-walls.md) hold for limits of one continuous square root on \(\partial A\), with the same signs in the two kernels. More precisely, there exist \(z_j=b_j+(s_j+it_j)d\to z\) with \(b_j\) real, missing all the source cones, for which the circles (or their point limits at \(t_j=0\)) are in the own exterior of \(A\), and both continued totals on some continuous root sheets vanish.
3. These equations use the physical density of \(A\) and the two opposite plane exponentials, even when the limiting root is not the positive real sheet.

Write \(H_A\) for the set of these centers. Then \(D_A=K\cup H_A\) is compact. Let \(\operatorname{fill}(D_A)\) be the compact planar set obtained by adjoining all bounded components of its complement. For **every** original \(B\) with exactly the same single far field, including intersecting or partially overlapping bodies,
\[
                       \pi_d\bar B\ \subset\ \operatorname{fill}(D_A).          \tag{1}
\]
The conclusion is also true after interchanging \(A,B\). For any affine transverse ray \(b(\tau)=w+\tau e\), \(|e|=1\), suppose \(\tau>a\) is disjoint from \(K\) and that an open subinterval in \((a,\infty)\) lies in \(\pi_d B\). Then there is a contact center on that ray at a parameter \(\tau\ge\sup\{\sigma>a:b(\sigma)\in\pi_d B\}\). Every point of such a circle lies in the closed own exterior, and its radius is at least \(\operatorname{dist}(b(\tau),K)\). This gives a necessary condition on the projected outlines of all actual competitors. It allows nonempty sets of tangent contacts.

## Proof

Use the compact bound for all cone-free longitudinal simultaneous zeros, the uniform local \(L^p\) majorant for their layer kernels at every nonreal finite contact, and the two-root holomorphic cover proved in the [source-cone proof](transverse-source-cone-contacts-for-nested-walls.md). On the real base \((b,s,t)\) keep only those cone-free points whose circle is wholly in the own exterior. At \(t=0\) interpret the circle as its center \(b+sd\). A cone-free circle is connected and disjoint from the compact separating smooth wall, so it lies on one side. For fixed parameters with positive distance from the wall which side occurs is locally constant, also at a point circle. Thus this restriction is both open and closed relative to the cone-free real base.

Let \(E\) be the collection of all cone-free simultaneous zero lifts on this restricted base with \(b\notin K\), and use their projected triples \((b,s,t)\) for taking limits. All their triples lie in a fixed compact ball. A limit with \(b\notin K\) hitting a source cone necessarily has \(t\ne0\). Its circle is in the closed exterior by uniform circle convergence. In a smooth local defining function for \(\partial A\) positive on the exterior, the function on the limiting circle has a minimum at every intersection. The circle tangent consequently belongs to the boundary tangent plane at every intersection. Convergence of the common limiting square root signs away from the intersection circle, uniform integrability, and passage to the two integrals are exactly as in the source-cone proof. Conversely the definition of contact center uses just such limits (eventually \(b_j\notin K\)). Hence \(H_A\) is the transverse projection of the part of the compact closure of these triples supported on the closed source-cone incidence, restricted to \(b\notin K\). This proves boundedness and closedness relative to the complement of \(K\), and compactness of \(D_A\).

Let \(O\) be the unbounded connected component of the complement of \(D_A\). In \(O\), the transverse image \(Y\) of \(E\) has locally proper fibers: for any convergent sequence of base values in \(O\), simultaneous-zero lifts have convergent subsequences whenever they exist, and a limit cannot be a cone contact by definition. At a cone-free limit choose the one local sheet after a subsequence. The exterior-circle property persists. Each fiber is finite. In fact it is a compact analytic set on an open part of a covering of the complex longitudinal plane; a positive-dimensional component would contradict the maximum principle for the nonconstant holomorphic coordinate \(\lambda=s+it\). The exterior-circle selection is locally constant on this complex plane considered as a real two-manifold, so entails no cut inside any such component.

As a consequence \(Y\) is a closed locally real-analytic subset of \(O\). For clarity, near a nonempty fiber choose pairwise disjoint small disks at its finitely many lifts. On each disk at least one of the two holomorphic totals has an isolated zero at the central fiber point; otherwise both vanish on an entire local component. Prepare that function as a monic polynomial in the longitudinal coordinate, divide the other by it, and take their resultant in the complexified transverse coordinates. Its zero set gives exactly the existence of a common root on that disk, shrinking the base as needed. Properness precludes additional roots and exterior-circle membership persists throughout the chosen real neighborhoods. The union is locally the zero set of a finite product of the resultants, restricted to real transverse coordinates. Empty fibers have an open root-free neighborhood. A closed locally analytic set with interior in a connected real domain must be the entire domain: apply the identity theorem near each accumulation point of its interior. Here \(Y\) has bounded extent and \(O\) is unbounded, so \(Y\) has empty interior.

If \(\pi_d B\) met \(O\), their intersection would contain an open set by openness of the linear projection. For every center in that open set, the line through it in direction \(d\) misses \(\bar A\) and meets the open solid \(B\). Coming from \(+\infty\), the uppermost intersection with \(\bar B\) is approached by a straight free half-line in the unbounded common exterior. Equality of the far fields gives equality of the two totals there by Rellich and continuation. Continuity up to the wall yields \(U_A=0\) at this uppermost point. The point is also a zero for its conjugate using the real positive sheet, and its point circle is exterior to \(A\). Thus the open set would lie in \(Y\), a contradiction. Taking the closure gives (1) because \(\pi_d\bar B=\overline{\pi_d B}\).

For the ray assertion, set \(M=\sup\{\sigma>a:b(\sigma)\in\pi_d B\}\); this is finite and \(M>a\). For each sufficiently small \(\epsilon>0\), the half-ray \(\tau>M-\epsilon\) contains an open subinterval in \(\pi_d B\). If it contained no contact center, repeat the preceding local properness and resultant argument restricted to the single real analytic parameter \(\tau\). The root image would contain an interval and hence the entire half-ray, contrary to boundedness of the triples. Thus there are centers with \(\tau>M-\epsilon\); compactness and \(b(\tau)\notin K\) for \(\tau\ge M\) give a limiting center with \(\tau\ge M\). At a touching point \(y\in\partial A\), the circle radius is \(|\pi_d y-b|\ge\operatorname{dist}(b,K)\). No part of this ray argument assumes analytic obstacle boundaries.


# Full supporting source — spectral-budget-of-the-entire-single-column-fiber-v2.md

# A spectral bound linear in the number of distinct realizers of one full column

## Statement

Fix \(k>0,d\in S^2\) and the single coefficient-one plane \(p=e^{ikd\cdot x}\). Consider every original smooth three-dimensional sound-soft CB material giving a specified attainable complete complex far field, with connected material, connected full one-sided compact smooth wall, connected own exterior, and arbitrary topology. Let \(H\) be any fixed bounded connected smooth open housing with connected exterior. Write \(n_H(k^2)\) for the number of its Dirichlet eigenvalues strictly below \(k^2\), counted with multiplicity. If \(m\) distinct realizers have closures in \(\bar H\), then
\[
           3(m-1)\ \le\ n_H(k^2),\qquad
           (m-1)\frac{8\pi^4}{3 k^3}\ \le\ |H|-\min_{1\le i\le m}|D_i|.       \tag{1}
\]
In particular every entire data fiber in \(H\) has at most \(1+\lfloor n_H(k^2)/3\rfloor\) original members, regardless of hidden common fluid or possible intersections. For example at \(k^2\le\lambda_6(H)\) it has at most two. A housing ball for the unrestricted fiber can be specified from the single far field: any radius beyond which the exterior spherical outgoing expansion determined by the data converges locally smoothly and its scattered value has modulus strictly less than one throughout the open exterior ball suffices. Such radii exist. Thus (1) gives a finite bound directly from a single attainable column. On each bounded frequency interval the fiber sizes of all experiments of any fixed original body are bounded uniformly also over direction.

There is a more local form. For any finite family choose a direction \(e\), arbitrarily close to any preassigned support direction, for which their support heights are all distinct. Number them in increasing order, and anchor at \(D_1\). In its true exterior the measured physical field \(U_1\) then has at least \(m-1\) different bounded connected components of \(\{U_1\ne0\}\). One can select disjoint bounded open connected sets \(W_2,\ldots,W_m\subset H\setminus\bar D_1\), each meeting the material added at its step and each supporting two independent real physical Dirichlet eigenfunctions at \(k^2\), as well as a strictly lower ground mode. The volume in (1) can be replaced by \(|H|-|D_1|\) for each such order. For any fixed anchor and almost every \(e\), the number of other realizers whose support height strictly exceeds its own in direction \(e\) is at most the number of its bounded nonzero fluid components. These cardinality bounds allow an isolated pair.

## Proof

We use the exposed contact result of C033 and the original Pharos proof: distinct matching CB materials cannot share a point on the boundary of their unbounded common fluid with the same outward unit normal. The scope includes crossing walls and bounded components of any other overlap. Recall its local argument. At co-oriented contact write both walls as smooth graphs with upper exterior. The connected local epigraph above the maximum meets the unbounded common fluid there, so it lies in that component. If a strict graph separation has an open set accumulating at the contact, the lower body's nonzero real Dirichlet field vanishes also on the upper graph there. A smooth extension through the lower graph factors as its signed vertical distance times a smooth function. This latter function restricted to the upper graph has all jets zero at the contact, by continuity from the open set. Formal substitution therefore gives a repeated linear tangent-plane factor for the first nonzero homogeneous boundary Taylor term. That term exists by the boundary finite-order result in C033 and is harmonic by the equation. A harmonic polynomial divisible by the square of a real linear form is zero, by zero Cauchy data and the elementary normal Taylor recursion. Either possible strict separation gives this contradiction. Local identical co-oriented accessible wall germs form an open and closed set of either connected wall: at a limit point their normals still agree and the upper epigraph still meets the given common fluid. The same local argument applies. Hence such a contact forces equality of the complete walls and bounded materials. [C033, complete source and boundary finite-order proof](https://github.com/ddd99-debug/single-far-field-root/blob/b745d6a2764287594f39b27269f88a81f9a5359c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md), [Pharos actual-pair proof](upstream-rethlas/agents/generation/data/cb3d/original.refs/27_Pharos_original_NX_full.md)

For a compact closure \(D\) write \(h_D(e)=\max_{\bar D} e\cdot x\). These functions are Lipschitz on \(S^2\). At a point of differentiability the supporting point is unique and is \(h_D(e)e+\nabla_{S^2}h_D(e)\). Indeed each maximizing point supplies the same directional supporting inequality; taking its derivatives in both signs identifies its two tangential coordinates, and its height fixes the third. If two heights coincide on a positive-area set then at a density point where both are differentiable their tangential gradients agree: the differential of a Lipschitz difference vanishes at differentiability points of density one in its zero set, as follows from the derivative definition on cones of positive density. The two materials would then have the same maximizing point, necessarily a wall point with outward normal \(e\) on both surfaces. Its outward ray approaches from the unbounded common fluid. This is the forbidden contact. Thus equal heights occur on a null set for each distinct pair. Outside their finite union we may order the entire family by strict increasing height; the support direction need not coincide with the incident direction.

Write \(E_j\) for the unbounded component of \(\bigcap_{i=1}^j G_{D_i}\). These are open and nested with \(E_1=G_{D_1}\). On \(E_j\), all the first \(j\) actual fields equal \(U_1\), by Rellich and continuation from infinity in that open set. Every boundary point of \(E_j\) belongs to the wall of at least one of those bodies: it is not in any material interior and a ball entirely in their common fluid meeting \(E_j\) lies in \(E_j\). Hence \(U_1\) tends to zero from within \(E_j\) at its whole boundary, by comparison with the appropriate true Dirichlet field. We never identify fields across a bounded joint-fluid chamber.

For \(j\ge2\) set \(L_j=E_{j-1}\setminus\overline{E_j}\). These are disjoint bounded open sets. The common exterior of the housing, \(\mathbb R^3\setminus\bar H\), is connected, unbounded and contained in every \(E_j\). Thus \(L_j\subset H\setminus\bar D_1\), using regular openness of the smooth housing. The cap of \(D_j\) strictly above the maximum height of all earlier bodies has nonempty interior. Its upward rays avoid the earlier bodies, so it lies in \(E_{j-1}\); being interior to \(D_j\), it is disjoint from \(\overline{E_j}\). Choose one component \(W_j\) of \(L_j\) meeting that cap. If \(x\in\partial W_j\) is in \(\partial E_{j-1}\), then \(U_1\) tends to zero from \(W_j\) by the preceding boundary fact. Otherwise \(x\in E_{j-1}\cap\partial E_j\), where the same fact from \(E_j\) makes the value zero by interior continuity of \(U_1\) on \(E_{j-1}\). We used here that connected components of an open set in Euclidean space are open and relatively closed, and the boundary of a difference \(E_{j-1}\setminus\bar E_j\) in \(E_{j-1}\) lies in \(\partial E_j\).

The nonzero set of \(U_1\) in \(W_j\) is nonempty by unique continuation. It has a point in a connected component of \(\{U_1\ne0\}\subset G_{D_1}\) that cannot exit \(W_j\), because any path in that nonzero set leaving \(W_j\) would meet its zero boundary within \(G_{D_1}\). Thus different \(j\) give different bounded nonzero components. The argument applies with any specified anchor first if only those with larger support height are subsequently listed.

Both real physical phases restricted to \(W_j\) belong to \(H^1_0(W_j)\). They and their gradients are bounded on this compact housing on the fluid side up to the fixed smooth anchor wall. For a real phase \(v\), truncate its positive and negative parts at levels \(\pm\epsilon\); the resulting functions have compact support in \(W_j\) by the full continuous zero limit on its boundary. Smooth interior approximation followed by \(\epsilon\downarrow0\) gives the claim, using that the gradient of a Sobolev function vanishes almost everywhere on its zero level. They solve the Dirichlet eigen-equation there by the local equation and this density. They are real-linearly independent: otherwise a nontrivial \(\Re(\zeta U_1)\) vanishes on an open set, hence throughout the connected own exterior, contradicting the plane-plus-decaying-wave behavior at infinity. The connected bounded open set \(W_j\) has a simple first Dirichlet eigenvalue, strictly below \(k^2\) by this independence and ground-state simplicity. Its real positive normalized ground state and the two real phases give a three-dimensional real space of Rayleigh quotients at most \(k^2\).

Extending by zero and taking the direct sum over the disjoint \(W_j\) gives a \(3(m-1)\)-dimensional subspace in \(H^1_0(H)\) with this Rayleigh bound. The forms on different components are orthogonal, including if their closures touch, by zero extension and the zero-level gradient property. Every vector vanishes throughout the nonempty open \(D_1\). If \(n_H(k^2)<3(m-1)\), some nonzero vector in this sum is orthogonal to all lower eigenmodes of \(H\). Its Rayleigh quotient forces it into the \(k^2\) eigenspace of \(H\) by spectral expansion. It would vanish on \(D_1\subset H\), violating interior unique continuation in the connected \(H\). This proves the strict-count version of (1).

Any nontrivial real physical phase on \(W_j\) changes sign by orthogonality to its positive ground state. Testing the equation with each sign part gives eigenvalue Rayleigh quotient \(k^2\) on that sign set, with zero-trace membership again by truncations. The Faber–Krahn inequality makes each sign set at least the volume of a ball of radius \(\pi/k\), since its first Dirichlet eigenvalue is at most \(k^2\). Summing the two sign volumes over the disjoint \(W_j\)'s proves the second bound. All bounds apply to arbitrary finite subfamilies, hence give unconditional cardinal bounds without presupposing C023 finiteness.

Finally, the coefficients of the outgoing spherical Hankel expansion about the chosen origin are fixed by the measured real-sphere angular coefficients. For a true attainable column the series equals the physical scattered field outside a sufficiently large ball, where it has modulus smaller than one. If any other realizer exceeded a proposed data-derived radius with the stated convergence and strict bound, approach its largest-radius point from larger radii. In the exterior of that outer sphere the reconstructed scattered wave equals the true one by Rellich (equivalently by the outgoing radial coefficients), and its continuation to the point is continuous. There the Dirichlet trace requires modulus one, a contradiction. Thus the open-ball estimate indeed puts all closures in the closed housing. Uniformity for a fixed \(A\) and \(0<k\le K\) also follows without an inverse series test: the verified fixed-template all-directions enclosure bounds the radii of all its possible competitors by \(C_A(1+K)\), even with trapping. Insert this fixed ball and the count below \(K^2\) in (1). [C023, full qualitative finiteness and physical zero-component proof](https://github.com/ddd99-debug/single-far-field-root/blob/1bc1f1b5c3f710a6e8e904b095733426ce0031ef/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_023/native_phase_009/P.md), [fixed-reference enclosure](trapping-templates-and-single-column-transverse-extent.md)


# Full supporting source — 27_Pharos_original_NX_full.md

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
