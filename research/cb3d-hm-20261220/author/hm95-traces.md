# Linear independence of finite Dirichlet normal traces on a nowhere analytic planar arc

Native HM95 author proof. This concerns the planar cross section only. A real analytic arc means a relatively open boundary piece that is locally a real analytic graph in Euclidean coordinates.

**Theorem.** Let $D\subset\mathbb R^2$ be bounded, connected, with $C^\infty$ boundary, and let $I\subset\partial D$ be a nonempty relatively open arc. Suppose $I$ contains no nonempty real analytic open subarc. Then for any finite set of distinct Dirichlet eigenvalues $\lambda_1,\ldots,\lambda_N$, the map
$$
 \bigoplus_{j=1}^N\ker(-\Delta_D-\lambda_j)
       \longrightarrow C^\infty(I),\qquad
 (\phi_j)_j\longmapsto
       \left.\sum_j\partial_\nu\phi_j\right|_I
 \tag{A1}
$$
is injective over $\mathbb C$. Each eigenspace in this formula can have arbitrary multiplicity. In particular the conclusion holds on **every** nonempty open arc when the whole boundary has no analytic open piece. For full-boundary injectivity it suffices that one arc have the stated property.

More locally, if a nonzero tuple gives zero on an open arc $I$, then $I$ contains a relatively open dense set on which the boundary is real analytic. I give a proof including the elliptic estimate and the analytic regularity step, since the normal jets here are degenerate and the direct system for the undifferentiated components has a missing leading boundary condition.

## 1. Obtaining a clamped component with a nonzero second normal derivative

Work with a nonzero **real** relation, taking a real or imaginary part of a complex relation. Discard zero components and use $N$ for the remaining count. Dirichlet eigenfunctions are smooth up to the smooth boundary. One local way to see the needed regularity is to flatten by a smooth graph. In the resulting uniformly elliptic divergence equation, tangential difference quotients preserve the zero trace. Testing the differenced equation by a squared cutoff times the quotient bounds one further tangential derivative in $H^1$ on a smaller patch. The coefficient differences are controlled by the preceding order in $H^1$ and the quotient in $L^2$ by the old tangential derivative. Iterating gives every tangential order, and solving the equation for the second transverse derivative, then differentiating, recovers all remaining orders. Sobolev embedding gives the asserted smoothness.

Write $w=\sum_j\phi_j$. Every $\Delta^\ell w$ has zero Dirichlet trace. If all of $\partial_\nu\Delta^\ell w$ for $0\le\ell<N$ vanished on an open arc, the Vandermonde matrix in $-\lambda_j$ would give $\partial_\nu\phi_j=0$ there for all $j$. Each $\phi_j$ would then extend by zero across that arc as a weak solution of its own Helmholtz equation by Green's formula. Multiplication by $e^{\sqrt{\lambda_j}z}$ in an added variable makes it harmonic. Interior analyticity and connectedness force it to vanish everywhere.

Assume $\partial_\nu w=0$ on $I$. On any nonempty open subarc $I'\subset I$ choose the least $m$ for which $\partial_\nu\Delta^m w$ does not vanish identically on $I'$. Thus $1\le m<N$. Put
$$
              v=\Delta^{m-1}w,\qquad u=\Delta^m w=\Delta v .
$$
Throughout $I'$ we have $v=\partial_\nu v=u=0$. Hence $\nabla v=0$, and differentiating this vector along the arc shows that $D^2v$ annihilates the tangent. Since its trace is zero, the entire Hessian vanishes there.

Choose any point of $I'$ where $\partial_\nu u\ne0$. Translate and rotate so it is the origin, with $y$ pointing inward, $x$ tangent. Multiply the relation by a nonzero real constant so that $u_y(0)=1$. Use the extra component
$$
                    h=\partial_y v .
$$
It satisfies
$$
  h=0,\quad \nabla h=0\quad\text{on }I',\qquad
  \Delta h=u_y,\qquad D^2h(0)=e_y\otimes e_y.                 \tag{A2}
$$
The final identity follows by tangential differentiation of the zero gradient and the equation at the origin. The extra derivative in $h$ is essential to the estimate below.

## 2. Normalization by the simple zero

Complete $u$ to a real basis $u,\psi_1,\ldots,\psi_{N-1}$ of the span of the chosen nonzero eigenfunctions. This span is preserved by $\Delta$, so there are constant linear forms $F,F_j$ such that
$$
         \Delta u=F(u,\psi),\qquad
         \Delta\psi_j=F_j(u,\psi).
$$
Near the origin use $s=x,\ t=u(x,y)$ as coordinates, with inverse $y=Y(s,t)$. The inverse function theorem up to the boundary applies because $u_y(0)=1$, $u=0$ on the arc and $D$ lies locally on the positive-$t$ side. Set $U_j=\psi_j(s,Y)$ and $H=h(s,Y)$. For
$$
 Q=Y_s/Y_t,\qquad
 A(\nabla Y)=
 \begin{pmatrix}
             1&-Q\\ -Q&Q^2+Y_t^{-2}
 \end{pmatrix}
$$
the physical Laplacian on a function expressed in these coordinates equals
$$
        A(\nabla Y):D^2+ F(t,U)\,\partial_t.
$$
Indeed the gradients of $s,t$ in the physical coordinates are $(1,0)$ and $(-Q,Y_t^{-1})$, and their Laplacians are $0$ and $F(t,U)$. Applying this formula to $y,\psi_j,h$ gives the exact system. At $t=0$ its boundary conditions are
$$
             U_j=0,\qquad H=H_t=0 .                          \tag{A3}
$$
There is no prescribed value of $Y$ there. We treat $H$ as a separate unknown in this necessary system. The actual field is known to solve it by (A2), and no converse recovering the original relation from an arbitrary solution will be used.

Fix the rectangle $B=(-2,2)\times(0,2)$. Rescale the independent variables by $(s,t)\mapsto(\epsilon s,\epsilon t)$, and divide $Y,U_j$ by $\epsilon$ and $H$ by $\epsilon^2$. Suppress the new subscripts. On $\bar B$ the rescaled solution $Z_\epsilon=(Y,U,H)$ converges in every fixed smooth norm to
$$
              Z_0=(t,(c_j t)_j,t^2/2),\qquad
                         c_j=\partial_y\psi_j(0).
$$
This follows by Taylor's formula using (A2). The rescaled equations, with the same boundary conditions (A3), are
$$
 \begin{split}
     A:D^2Y+\epsilon^2 F(t,U)Y_t&=0,\\
     A:D^2U_j+\epsilon^2 F(t,U)(U_j)_t-\epsilon^2 F_j(t,U)&=0,\\
     A:D^2H+\epsilon^2 F(t,U)H_t-1/Y_t&=0 .
 \end{split}                                                   \tag{A4}
$$
Here $A=A(\nabla Y)$ throughout. In the last row the source is the physical derivative $u_y$, which is exactly $1/Y_t$ with no scaling factor.

Linearizing (A4) at $\epsilon=0,Z_0$ on increments $(P,V,G)$ gives
$$
       L_0(P,V,G)=(\Delta P,\ (\Delta V_j)_j,\ \Delta G-P_t)
                                                               \tag{A5}
$$
with $V_j|_{t=0}=G|_{t=0}=G_t|_{t=0}=0$. In fact the variation of $A_{22}H_{tt}$ from $A$ is $-2P_t$ and that of $-1/Y_t$ is $+P_t$. The remaining base Hessians vanish. One must retain the first derivative of $P$ in (A5). For a decaying tangential mode of frequency $\tau>0$, $P=C e^{-\tau t}$ forces $G=(C/2)t e^{-\tau t}$ after the Dirichlet condition. Its other trace forces $C=0$.

## 3. A bounded left inverse in the correct orders

Use complex Hilbert spaces for the next two sections. Let $\mathcal X$ be the closed subspace of
$$
            H^4(B)^N\times H^5(B)
$$
with the homogeneous trace conditions after (A5) and support in $[-1,1]\times[0,1]$ in the closure. Here the first $N$ entries are $P,V_j$ and the last is $G$. Set $\mathcal Y=H^2(B)^N\times H^3(B)$. We claim
$$
       \|(P,V,G)\|_{\mathcal X}\le C\|L_0(P,V,G)\|_{\mathcal Y}.
                                                               \tag{A6}
$$
The extra order on $G$ makes the coupling in (A5) part of the leading system.

Extend by zero through the top and lateral sides to the upper half-plane. Fourier transform in $s$ and write $\tau=|\xi|>0$, omitting only the null set $\xi=0$. At this frequency write
$$
         |z|_{r,\tau}^2=\sum_{j=0}^r\tau^{2(r-j)}
                              \|z^{(j)}\|_{L^2(0,\infty)}^2,
              \qquad L_\tau=\partial_t^2-\tau^2 .
$$
For a Dirichlet function $z(0)=0$ we have
$$
           |z|_{r+2,\tau}\le C_r|L_\tau z|_{r,\tau}.
                                                               \tag{A7}
$$
Indeed the squared $L^2$ norm of $L_\tau z$ is
$\|z''\|_2^2+2\tau^2\|z'\|_2^2+\tau^4\|z\|_2^2$ by integration by parts. Multiply by $\tau^{2r}$ and use $z^{(j+2)}=(L_\tau z)^{(j)}+\tau^2 z^{(j)}$ successively. All these identities hold for the stated Sobolev functions by the one-dimensional weak derivative formulas.

Let $p,g$ denote the Fourier components of $P,G$ and set $f=L_\tau p$, $q=L_\tau g-p'$. Write $p=p_D+c e^{-\tau t}$ with $c=p(0)$, so $|p_D|_{4,\tau}\le C|f|_{2,\tau}$ by (A7). Both traces of $g$ vanish, whence
$$
          0=\int_0^\infty e^{-\tau t} L_\tau g\,dt
           =\int_0^\infty e^{-\tau t}(q+p_D')\,dt-c/2 .
$$
Thus
$$
  |c e^{-\tau t}|_{4,\tau}
      \le C\tau^{7/2}|c|
      \le C\tau^3(\|q\|_2+\|p_D'\|_2)
      \le C\big(|q|_{3,\tau}+|f|_{2,\tau}\big).
$$
This controls all of $p$. Another use of (A7) gives
$|g|_{5,\tau}\le C|q+p'|_{3,\tau}$, and the $V_j$ obey (A7) directly. Squaring and integrating by Plancherel gives the homogeneous highest-order bounds. Every lower derivative of a supported increment is controlled by tangential Poincaré repeatedly on $(-2,2)$, since the increment vanishes in the lateral collars. This proves (A6) including low frequencies.

In particular $L_0$ is injective and has closed range. Let $K:\mathcal Y\to\mathcal X$ be its bounded inverse on the range composed with the orthogonal projection onto that range. Thus $K L_0=I$. No surjectivity of the compactly supported boundary problem is needed.

## 4. Analyticity by localized tangential translation

Take a real smooth cutoff $\chi$ supported in $(-1,1)\times(-1,1)$ and identically one near the origin. For small real $\delta$, the map
$$
             \Phi_\delta(s,t)=(s+\delta\chi(s,t),t)
$$
is a diffeomorphism of $\bar B$ preserving the bottom edge. Pullback of the two original derivatives is given by the operators
$$
        D_s^\delta=(1+\delta\chi_s)^{-1}\partial_s,\qquad
        D_t^\delta=\partial_t-\delta\chi_t(1+\delta\chi_s)^{-1}\partial_s.
$$
Define $\mathcal N_\epsilon(\delta,Z)$ by the left sides of (A4) evaluated on $Z_\epsilon+Z$ with **every** derivative replaced by these operators. For second derivatives this means composition, including derivatives of their coefficients. The $t$ in $F,F_j$ stays unchanged. No coefficient involves evaluation of the unknown base solution at a complex point.

This is holomorphic from a neighborhood of $(0,0)$ in $\mathbb C\times\mathcal X$ into $\mathcal Y$ for fixed sufficiently small $\epsilon$. Indeed $H^2(B),H^3(B)$ are multiplication algebras in dimension two by Sobolev embedding and the product rule. The transformed first derivatives of $Y$ belong to $H^3$ and $D_t^\delta Y$ stays close to one there. Inversion is a norm-convergent power series in this algebra near one. The second derivatives of $Y,U_j$ belong to $H^2$, and those of $H$ to $H^3$. This verifies all row orders, including the last source. In particular
$$
       \mathcal N_\epsilon(0,0)=0,\qquad
       D_Z\mathcal N_\epsilon(0,0)\longrightarrow L_0
               \quad\text{in }\mathcal L(\mathcal X,\mathcal Y)
$$
by $Z_\epsilon\to Z_0$ in smooth norms and (A4).

Fix $\epsilon>0$ so small that $I-K D_Z\mathcal N_\epsilon(0,0)$ has norm below $1/4$. On a sufficiently small closed ball in $\mathcal X$ and for all $\delta$ in a small complex disk, the map
$$
                    Z\longmapsto Z-K\mathcal N_\epsilon(\delta,Z)
$$
has derivative in $Z$ of norm at most $1/2$. By shrinking the parameter disk its value at zero has norm less than half the ball radius. Hence the map has a unique fixed point in that ball, holomorphic in $\delta$ by uniform convergence of the holomorphic iterates from zero.

For real small $\delta$, $Z_\epsilon\circ\Phi_\delta-Z_\epsilon$ is a continuous-in-$\delta$ family in $\mathcal X$ tending to zero. Indeed the support is inside the required strip. The $U_j$ trace conditions are preserved, and the $H$ derivative condition is preserved because both first derivatives vanish on the edge by (A3). This family solves the full pulled-back system, hence the projected fixed point equation. Uniqueness identifies it with the holomorphic family on the real axis. The projection does not require any converse assertion that a projected solution solves the full system for complex parameters.

Point evaluation of the first component at the origin is continuous on $\mathcal X$. Since $\chi=1$ there, this proves that the rescaled $Y(\delta,0)$ is real analytic near $\delta=0$. Undoing the scaling and the rigid coordinate change gives a real analytic graph for the physical boundary in a neighborhood of the chosen point.

Every nonempty $I'\subset I$ that is an open subarc admitted such a point. This proves the open dense assertion and then (A1).

## 5. Scope and check

The proof gives exact linear independence for each finite spectral sum without a common quantitative lower bound as the spectral set grows. It does not assert independence on a boundary that merely fails analyticity at an isolated point. On a round disk two distinct radial Dirichlet modes have nonzero constant normal traces, so a nontrivial relation really can occur when the arc hypothesis is removed. In a repeated eigenspace alone the argument in §1 already gives injectivity without any nonanalyticity requirement. Nothing here identifies the trace of an infinite superposition with a finite spectral sum.
## 6. The supporting-line hypothesis and its stability

For $\Lambda>0$ let $F_\Lambda(D)$ be the sum of the full Dirichlet eigenspaces with eigenvalues at most $\Lambda$. The condition in (L19) of the noncircular aperture test is
$$
  0\ne w\in F_\Lambda(D)\quad\Longrightarrow\quad
     \{\sigma\in\partial D:\partial_\nu w(\sigma)\ne0\}
       \text{ is not contained in any supporting line of }D.   \tag{A8}
$$
A single arc as in (A1) suffices for (A8) for **every** finite $\Lambda$, even in the presence of straight segments elsewhere. Indeed the normal trace is nonzero at some point of that arc, hence on a nonempty relatively open subarc by continuity. Containment in a line would make this a real analytic subarc.

**Stability for a fixed band.** Suppose (A8) holds for $D,\Lambda$. Let $D_n$ be bounded connected smooth planar domains such that every compact subset of $D$ is eventually contained in $D_n$ and
$$
           \sup_{x\in\overline D_n}\operatorname{dist}(x,\bar D)\to0.
$$
Let $\Lambda_n\to\Lambda$ be positive. Then (A8) holds for $D_n,\Lambda_n$ for all sufficiently large $n$. This assertion uses a closed spectral upper bound, so a possible cutoff eigenvalue at $\Lambda$ has already been included in the hypothesis. There is no assumption of common slope bounds, parametrized boundary convergence or uniform spectral gaps.

Suppose it fails on a subsequence, with $w_n$ normalized in $L^2$ and with the indicated set contained in $\ell_n=\{x:e_n\cdot x=a_n\}$, where $|e_n|=1$ and $a_n=\sup_{D_n}e_n\cdot x$. Pass to a subsequence with $e_n\to e$. Domain containment gives $\limsup a_n\le\sup_D e\cdot x$, and eventual inclusion of each $x\in D$ gives the reverse liminf bound. Thus $\ell_n$ tends to a supporting line $\ell$ of $D$.

All late domains lie inside one fixed bounded open square. Zero extension of $H^1_0(D_n)$ functions into that square preserves mass and energy. By the Dirichlet minimum principle the dimensions of $F_{\Lambda_n}(D_n)$ are uniformly bounded by the number of square levels below $\Lambda+1$ for large $n$. Take a subsequence of constant dimension and choose orthonormal Dirichlet eigenvectors $\phi_{n,j}$ spanning these spaces, with eigenvalues $\lambda_{n,j}$. Write $w_n=\sum_j c_{n,j}\phi_{n,j}$. Passing to subsequences, take the limits of the finitely many coefficients and eigenvalues, and take weak $H^1$ and strong $L^2$ limits $\phi_j$ of the zero extensions. The limits remain orthonormal. They vanish off $\bar D$ by the outer inclusion, hence belong to $H^1_0(D)$ by the trace theorem on the smooth limiting boundary. Testing on compact subsets of $D$ gives $-\Delta\phi_j=\lambda_j\phi_j$ with $\lambda_j\le\Lambda$. Thus $w=\sum_j c_j\phi_j$ is a unit vector in $F_\Lambda(D)$.

For any smooth compact ambient test $\zeta$ supported off $\ell$, the moving normal trace pairs to zero with $\zeta$ for all sufficiently large $n$. Green's formula gives
$$
  0=\int_{D_n}\left(\nabla w_n\cdot\nabla\zeta
          - \sum_j\lambda_{n,j}c_{n,j}\phi_{n,j}\zeta\right).
$$
The zero extensions allow passage to the limit in both terms. Green's formula on $D$ now gives $\int_{\partial D}\partial_\nu w\,\zeta=0$. Consequently the smooth trace vanishes everywhere off $\ell$, contradicting (A8). This proves stability. The same argument with all tests, dropping the supporting lines, proves stability of full-boundary injectivity itself. Neither argument asserts a common perturbation radius for unbounded spectral cutoffs.

## 7. Explicit openings and density

A smooth periodic real function with the required lack of analytic arcs is
$$
            b(\theta)=\sum_{j=0}^\infty
                      e^{-2^{j/2}}\cos(2^j\theta).               \tag{A9}
$$
All fixed derivatives converge uniformly by absolute summability. At each $\theta=2\pi p/2^n$ the terms with $j\ge n$ in $(-1)^m b^{(2m)}(\theta)$ are positive. For large $m$ choose $j\ge n$ with $m\le 2^{j/2}<2m$. This single term is at least $e^{-2m}m^{4m}$. The finitely many earlier terms with $j<n$ cost at most $C_n^{2m+1}$. The resulting lower bound contradicts any analytic bound $C^{2m+1}(2m)!$ at the chosen point. Those points are dense.

For example take a disk with polar radius $R_0+c b(\theta)$, $R_0>0$, $0<|c|$ small. It is positive, smooth and star-shaped, with strictly positive curvature by $C^2$ closeness to the circle. The polar angle is an analytic local coordinate on any hypothetical real analytic arc of this curve away from the angle chart cut, which can be moved at will. Indeed its tangential derivative never vanishes, as is seen in the polar parametrization. The radius would be analytic there, impossible by (A9). Measured from the $z$ axis in the $(y,z)$ plane the construction retains the reflection $J$ in $y$. This gives (A1) on every open arc and (A8) for every finite band on a single fixed opening.

More generally the openings satisfying (A8) for every finite band are dense among smooth planar domains in the smooth topology. Take a small boundary graph $y=f(x)$ and a smooth compact cutoff $\chi$ in its parameter interval, identically one on a smaller open interval $I_0$. Change the graph to $f+c\chi b$ using (A9) as a function of $x$. For each subinterval with rational endpoints compactly inside $I_0$ there is at most one $c$ giving an analytic function throughout that subinterval. Otherwise the difference gives an analytic piece of $b$. Consequently all but countably many $c$ produce a graph with no analytic subarc over $I_0$. Analyticity as an embedded arc would imply analytic graph coordinates by the nonvertical tangent. These perturbations tend smoothly to the original graph as $c\to0$. They extend to ambient diffeomorphisms by multiplying the vertical displacement by a smooth normal-coordinate cutoff equal to one near the graph and supported in the chart. In graph coordinates one may use a cutoff in $y-f(x)$, since the resulting vertical derivative stays positive. The topology is unchanged. In a reflection-invariant domain choose the chart disjoint from its reflection and make the reflected perturbation too. Such a chart exists since the whole boundary cannot lie in the reflection line.

Thus for a fixed closed band the supporting-line condition is open and dense in the smooth topology, with the stronger sequential stability of §6. The all-band density uses the same perturbed domain for all finite bands. These are statements only about (A1) and (A8).
