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
