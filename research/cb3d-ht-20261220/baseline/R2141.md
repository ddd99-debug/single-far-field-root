# Proposition 428. Strict weighted area stability of all zero walls of a physical field, including zeros of the pressure

## statement

Let \(U\) be the prescribed physical total on its own exterior. On a smooth two-sided surface patch \(M\) with zero trace of \(U\), write \(\nu\) for a normal pointing into a side on which \(U\) is defined, \(q=\partial_\nu U,\ r=|q|\), and \(b=\Im(\nabla_M q/q)\) on \(r>0\). This includes the own wall with its one-sided jets, interior zero surfaces, and the smooth parts of comparison boundaries on the respective physical sides. For a surface \(S\) put
\[
 \mathcal A_{\lambda,a}(S)=
 \int_S R_{\lambda,a}\,dS,\qquad
 R_{\lambda,a}=\big(|\nabla U|^2+\lambda^2|U|^2
       -2a\cdot\Im(\bar U\nabla U)\big)^{1/2},
\]
where \(\lambda>0\) and \(a\) is a smooth real vector field with \(|a|\le\lambda\). In particular \(R_{k,kd}=|(\nabla-ikd)U|\) is the norm of a purely outgoing vector. Vary the surface with **the field held fixed**.

Each such area is stationary at \(M\). In a normal variation \(M_\tau=\{x+\tau h(x)\nu(x)\}\) with smooth compactly supported real speed \(h\), using only allowed sides, the limit of \(2(\mathcal A_{\lambda,a}(M_\tau)-\mathcal A_{\lambda,a}(M))/\tau^2\) is
\[
 \int_{r>0}\left\{\frac{|\nabla_M(rh)|^2}{r}
      +r h^2\left(2|b|^2-2a\cdot b+\lambda^2-k^2\right)\right\}\,dS.       \tag{428.1}
\]
It is \(+\infty\) if \(\int_{r>0} h^2|\nabla_M q|^2/r=\infty\), with the same interpretation of (428.1) below. Differences on patches can be taken on any relatively compact neighborhood of the varying support. For \(\lambda=k,\ a=0\) this gives **strictly positive** second variation in every nonzero smooth direction, also on complete compact walls with arbitrarily many pressure zeros. No strict convexity or restriction on genus enters.

## proof

Use normal coordinates \((x,t)\) and write \(J(x,t)\) for the parallel surface area factor with \(J(x,0)=1\), and \(g_t\) for the parallel metric. The equation is
\[
      \partial_t(J U_t)=-J(\Delta_{g_t}U+k^2 U).
\]
It follows that
\[
      J U_t=q-\tfrac12 t^2(\Delta_M q+k^2 q)+O(t^3),\qquad
      \nabla_{g_t}U=t\nabla_M q+O(t^2)
\]
using the natural tangential identifications. Also \(U_{tt}(x,0)=-(\partial_t J)(x,0)q\) is a real multiple of \(q\), so
\[
                 \Im(\bar U\nabla U)=t^2\Im(\bar q\nabla_M q)+O(t^3).
\]
In particular \(J^2 R_{\lambda,a}^2\) has constant term \(r^2\), no linear term and quadratic coefficient
\[
 P=|\nabla_Mq|^2-\Re(\bar q\Delta_Mq)
           +(\lambda^2-k^2)r^2-2 a\cdot\Im(\bar q\nabla_M q).
\]
The remaining area factor on the graph is
\(\sqrt{1+\tau^2|\nabla_{g_{\tau h}} h|^2}\).
Thus on \(r>0\) the pointwise second variation is \(r|\nabla_M h|^2+h^2 P/r\).

Here are details of the limiting operation. Write first \(a=0\). The area integrand is a Euclidean norm of a smooth vector \(v(\tau)\), using \(J\), the graph factor and the ambient components of \((\nabla U,\lambda U)\). At zero its derivative vector has size bounded by \(C|h|(|\nabla_M q|+r)\) and is real orthogonal to \(v(0)\). The uniform second-order remainder in \(v\) shows the integrand is at least \(r-C\tau^2\). Off \(r=0\) its absolute difference from \(r\) is at most
\[
                 C\tau^2(1+h^2|\nabla_M q|^2/r)
\]
by taking the norm of \(v(0)+\tau v'(0)\) first. For general \(a\) the same bounds follow by using the components \(\nabla U-iaU\) and \((\lambda^2-|a|^2)^{1/2}U\). The latter real coefficient is locally Lipschitz for a smooth nonnegative radicand on an open neighborhood. Alternatively one may freeze it at each surface point for the Taylor calculation of the vector, retaining a bounded error of order \(O(|\tau|^3 |q|^2+|\tau|^5)\) in the squared norm. To avoid any two-sided assumption on \(a\), one can simply keep that coefficient at the displaced point throughout, multiplying the first-order Taylor term of \(U\) by this same bounded number. The approximate derivative vector still satisfies the orthogonality and size estimates for every \(\tau\), which suffices for both bounds.

At almost every point of \(r=0\), \(\nabla_M q=0\), by the implicit function theorem on either real component at points with nonzero differential. Likewise all second derivatives vanish almost everywhere on that set, by applying this argument to the first derivatives. At such points \(J U_t=o(t^2)\) and the other components are \(o(t^2)\) as well, since \(\nabla_M U_{tt}(x,0)=0\). This gives zero contribution to the first and second pointwise limits there. The first divided differences are bounded by the norm estimate with the first-order Taylor vector, even without integrability of the second bound. Thus stationarity holds. For finite weighted integral we can integrate the second variation by domination. In the infinite case Fatou's lemma with the uniform lower bound gives \(+\infty\), since all terms of \(P/r\) other than \(|\nabla_M q|^2/r\) are bounded on the patch.

In the finite case integrate \(-h^2\Re(\bar q\Delta_M q)/r\) by parts, first using \(r_\epsilon=(r^2+\epsilon^2)^{1/2}\) in the denominator. The limit of the integrated expression is
\[
     \int_{r>0} 2h\nabla_M h\cdot\nabla_M r
                    +h^2\frac{|\nabla_M q|^2-|\nabla_M r|^2}{r}.
\]
Indeed the differentiated coefficient terms are dominated by \(2h^2|\nabla_M q|^2/r\) off the zero set, and vanish almost everywhere on the zero set. The identity
\(|\nabla_M q|^2=|\nabla_M r|^2+r^2|b|^2\) gives (428.1). If the weighted integral diverges, then either the phase term diverges or \(\int h^2|\nabla_M r|^2/r\) does, the latter forcing divergence of the first square in (428.1). The linear \(b\) term is integrable by \(r|b|\le|\nabla_M q|\).

Finally \(q\) cannot vanish on a wall disk and cannot have constant argument even modulo \(\pi\) on a disk of nonvanishing values. In the first case the field, in the second case a real quadrature, has zero Cauchy data there. Zero extension locally to the other side gives a weak homogeneous solution, hence vanishing by analytic continuation, and then vanishing on the connected own fluid. Both conclusions contradict the coefficient-one traveling incident wave at infinity. Thus every nonzero smooth speed is nonzero on a disk with \(r>0\) and \(b\ne0\) after shrinking. This proves strictness at the indicated weight. It concerns a static area and does not vary the scattering solution with the wall.

# Proposition 429. A weighted inequality on every complete nonzero region of the physical field

## statement

Let \(G\) be the own fluid of any original body, \(U\) its total, \(\rho=|U|\), and \(V_i\) the connected components of \(\{\rho>0\}\) in \(G\). There are finitely many, with a single unbounded \(V_0\). Take a closed ball \(L_i\) of positive radius inside each \(V_i\), and \(h_i\) the ordinary volume mean of \(h\) on \(L_i\). For every fixed \(R>0\) there is a finite constant \(C\) such that
\[
 \sum_i\int_{V_i\cap B_R}\rho\,|h-h_i|\,dx
       \le C\int_{\{\rho>0\}}
            \frac{\rho^2}{\sqrt{|\nabla U|^2+\rho^2}}\,|\nabla h|\,dx .   \tag{429.1}
\]
Here \(h\) can be any smooth function on the nonzero set, without requiring extension across its boundary. One can restrict the right hand side to a sufficiently large fixed ball. The constants depend on the field, the balls and \(R\). No hypothesis on the geometry of the critical zero set, or on paths between nearby points of a component, is made.

## proof

We include the finite vanishing order argument for clarity. This is also the boundary conclusion used in native 71-VPF4. There is a nonzero jet of \(U\) of finite order at every point in the closed fluid. In the interior this follows by analyticity. At a wall point lift a nontrivial real quadrature to a harmonic function in four dimensions by multiplication by \(e^{ks}\) in one extra coordinate. Use normal coordinates to the product wall, orthonormal at the given point. Odd reflection of the lifted function \(v\) and even reflection of the matrix \(A=\sqrt{\det g}\,g^{-1}\) of the Euclidean metric in these coordinates give \(\operatorname{div}(A\nabla v)=0\) on a ball about zero. The mixed tangential-normal entries vanish in normal coordinates. The original trace is zero, the fluxes agree across the plane, \(v\) is \(C^1\) and piecewise smooth, and \(A\) is Lipschitz, positive definite, \(A(0)=I\).

Here are the frequency estimates on this ball in dimension \(n=4\). Write \(r=|x|\), \(\nu=x/r\), \(m=\nu\cdot A\nu\), \(Z=Ax/m\), \(p_A=\nu\cdot A\nabla v\),
\[
 H(r)=\int_{\partial B_r}m v^2,\qquad
 D(r)=\int_{B_r}\nabla v\cdot A\nabla v=\int_{\partial B_r}v p_A .
\]
Both are positive for small \(r>0\), since otherwise \(v\) vanishes locally by the plane trace and the energy identity. We have \(m=1+O(r),\ \nabla m=O(1),\ Z=x+O(r^2),\ DZ=I+O(r)\). Differentiation gives almost everywhere
\[
 H'=\frac{n-1}{r}H+2D+O(H),\qquad
 rD'=(n-2)D+2r\int_{\partial B_r}p_A^2/m+O(rD).
\]
For the first equation integrate the contribution of the tangential vector \(A\nu-m\nu\) by parts on the sphere. Its surface divergence is bounded since \(A-I=O(r)\) is Lipschitz. For the second integrate the divergence of
\(Z(\nabla v\cdot A\nabla v)-2(Z\cdot\nabla v)A\nabla v\).
The Hessian terms cancel, leaving \((n-2)\nabla v\cdot A\nabla v+O(r)|\nabla v|^2\), and on the sphere \(Z\cdot\nu=r,\ Z\cdot\nabla v=rp_A/m\). The plane contributes no jump. Cauchy-Schwarz gives \((\log(rD/H))'\ge-C\) so \(rD/H\) is bounded above toward zero. Integrating \(H'/H\le C'/r\) gives a polynomial lower bound, excluding an infinite-order zero on the original side.

Choose a large closed ball containing the wall, all zeros, \(B_R\) and all the chosen pins, allowing a fixed margin. All sufficiently remote points are nonzero since \(U=p+O(|x|^{-1})\). Compactness gives a common integer \(N\ge1\) and a positive lower bound on \(\max_{0\le j\le N}|D^j U|\) throughout the compact portion of the closed fluid. Use ordinary Euclidean derivative tensors. The argument below also proves finiteness of the components before the choice of pins is needed. In this compact region put
\[
 \delta(x)=\min\left(1,\ \min_{1\le j\le N}
              \left(\frac{\rho(x)}{|D^j U(x)|}\right)^{1/j}\right)
                     \qquad(\rho(x)>0),
\]
omitting zero denominators. Then \(\delta\to0\) precisely on approach to the zeros, and \(\rho\ge c\delta^N\) near the zeros. For a sufficiently small constant \(a>0\), the balls \(B_x=B(x,a\delta(x))\) for all small \(\delta(x)\) lie in the same component as \(x\), with both \(\rho,\delta\) comparable to their values at \(x\) on twice the ball. This follows from Taylor's formula at scale \(\delta(x)\), detailed next.

**Increasing both the scale and the modulus.** For \(x_j\) with \(\delta_j=\delta(x_j)\to0\), the functions
\[
                P_j(y)=U(x_j+\delta_j y)/\rho(x_j)
\]
have a subsequence converging in \(C^N\) on every fixed compact set to a nonconstant complex harmonic polynomial \(P\) of degree at most \(N\), with \(|P(0)|=1\). For this statement use a smooth extension through the wall in a collar only for taking Taylor expansions. All coefficients through \(N\) are bounded and at least one derivative of positive order has norm one at zero. The scaled remainders through \(N\) tend to zero since \(\delta_j^{N+1}/\rho(x_j)=O(\delta_j)\). The same estimate holds using two derivatives when \(N=1\), by boundedness of the original second derivatives. On a subsequence the fluid fills the limit or is on one side of a limiting plane. In the latter case \(P\) vanishes on the plane, so the origin is strictly on the fluid side. The scaled equation gives harmonicity there and hence everywhere by the polynomial identity. In particular a small uniform ball about zero is inside the rescaled fluid with modulus bounded away from zero. On that ball the normalized derivative attaining one at zero stays bounded below after shrinking the ball. The formula for \(\delta\) now gives the claimed comparabilities, by contradiction along such sequences.

For every sufficiently small scale point \(x\) there is a point \(x'\) in the same component with
\[
        \rho(x')\ge2\rho(x), \qquad \delta(x')\ge2\delta(x),           \tag{429.2}
\]
joined to \(x\) by a path of length \(\le C\delta(x)\). In a tube of radius \(c\delta(x)\) about that path, the modulus and scale stay within fixed positive factors of their values at \(x\), and the tube is in the fluid. To prove this, take a limit polynomial as above and the component \(O\) of \(\{|P|>1/2\}\) containing zero. It stays on the fluid side if there is a limiting plane. The function equal to \(|P|-1/2\) in \(O\) and zero elsewhere is subharmonic. For example first truncate at \(1/2+\epsilon\) in \(O\), using the positive part there, which vanishes locally at its boundary in the sense of the boundary of \(O\), and then take the uniform limit. The mean inequality for this function, with supremum \(M(s)\) on \(B_s\), gives
\[
          M(s)\le C\,\frac{|O\cap B_{2s}|}{s^3}\,M(2s).
\]
Since \(M(s)\ge1/2\) and the growth is at most polynomial, the volume fraction of \(O\) cannot tend to zero at infinity. Along arbitrarily large radii \(s\) there are points \(y\in O\cap B_s\) where \(|P_m(y/s)|\ge c_0>0\), with \(P_m\) the top homogeneous part of degree \(m\). Indeed the small sublevel sets of this nonzero polynomial in the unit ball have volume tending to zero. Thus at such points \(|P(y)|\gtrsim s^m\) and \(|D^jP(y)|/|P(y)|=O(s^{-j})\) for \(1\le j\le N\).

Fix one such point with modulus greater than three and all the last ratios strictly below \(3^{-j}\). Join it to zero by a compact polygonal path in \(O\) and use a small closed tube there. The scaled jet formula on this fixed tube bounds \(\delta(x_j+\delta_j y)/\delta_j\) above and below by positive constants for large \(j\). For the upper bound, some positive-order jet of \(P\) is nonzero everywhere, for instance \(D^mP\). At the endpoint we get (429.2). All properties transfer back along the subsequence, including containment in the actual fluid. If there were no uniform constants, we could take a sequence on which the assertion fails with length and comparability bounds tending to infinity and radius factors tending to zero. The limiting path just constructed contradicts this. This proof requires no uniform chain between arbitrary nearby points on different sides of a singular zero.

Iterate (429.2) until a fixed small threshold of \(\delta\) is reached. Starting sufficiently near the zeros, the steps stay inside the chosen large ball by the geometric bound on their total lengths and the margin. The terminal balls and the remaining compact portion away from the zeros meet only finitely many components by compactness inside the nonzero open set. Every remote point is in the same unbounded component. This proves the finiteness assertion. Enlargements to include any pins farther out can be handled inside that component.

**Integration of the estimates.** Write \(g=\rho\delta|\nabla h|\) and \(h_x=\fint_{B_x}h\). For an initial \(y\) of small scale let \(x_0=y,x_1,\ldots,x_J\) be its chain. On a fixed bounded number of overlapping balls along the \(j\)-th path, with radii comparable to \(\delta(x_j)\), the \(L^1\) mean oscillation inequality gives
\[
 |h_{x_j}-h_{x_{j+1}}|
       \le C\int_{N_j}\frac{g(z)}{\rho(z)\delta(z)^3}\,dz ,
\]
where \(N_j\) consists of the path tube and the two end balls with comparable scale and modulus. To see this directly, on a ball of radius \(l\), integration along segments to the other points bounds the difference from the mean at \(x\) by \(C\int_{B}|\nabla h(z)|\,|x-z|^{-2}dz\). Averaging this bound gives \(C l^{-2}\int_B|\nabla h|\) for the mean oscillation. Consecutive balls can have overlap of a fixed fraction of their volumes, and the starting and ending averages can be compared on smaller concentric balls as needed. This proves the estimate. Comparability in the end balls follows from the preceding small-ball estimate, taking the stopping threshold sufficiently small.

Each \(z\) occurs in only boundedly many \(N_j\) along any one chain, by doubling of the scale. Moreover when \(z\in N_j\),
\[
             |y-z|\le C\delta(z),\qquad \rho(y)\le C\rho(z).
\]
The first estimate sums all preceding path lengths, the second uses the modulus increase. Thus we may sum by enlarging to the measurable region described by these two inequalities, with a constant factor, without any measurable choice of chains. Integrating in \(y\) against \(\rho(y)\,dy\) and using Fubini bounds the resulting quantity by \(C\int g\). The initial difference \(|h(y)-h_y|\) has the same integrated bound by the segment estimate and \(\int_{|y-z|<C\delta(z)} |y-z|^{-2}dy=O(\delta(z))\).

All terminal means in a component can be compared to its pin mean at cost \(C\int g\) by finitely many overlapping balls on compact nonzero subsets. Indeed the terminal centers lie in a compact portion with scale bounded below. Use a finite cover there and finitely many paths to the pin inside the component. The same argument and the mean oscillation inequality control the remaining compact part of the initial integral. The scale function may be taken on a larger compact region to cover these paths, using any continuous positive extension away from the zeros. Finally \(\rho\delta\le C\rho^2/\sqrt{|\nabla U|^2+\rho^2}\) by the first derivative in the definition and the bound by one. This proves (429.1).

# Proposition 430. An exact finite weighted cut problem on the whole physical exterior

## statement

Use Proposition 429 and extend \(U\) by zero in the material. Set
\[
 U_i={\bf1}_{V_i}U,\qquad \mu_i=(\Delta+k^2)U_i,\qquad
 \mu(l)=\sum_i l_i\mu_i,\qquad R_\lambda=\sqrt{|\nabla U|^2+\lambda^2\rho^2}
 \quad\text{in }G.
\]
There is a finite weighted graph with vertices the \(V_i\) and one further vertex \(D\) for the material. For distinct vertices \(i,j\), including the material, let \(C_{ij}\) be the integral of \(|\nabla U|\) over the regular zero faces separating them, using the fluid trace at the physical wall. A regular face here means a relatively open smooth piece of the zero set with nonzero gradient and those regions on the two local sides. Each interface is counted once, with no choice of a decomposition into smaller patches. All weights are finite. For arbitrary real or complex labels with \(l_D=0\),
\[
         \|\mu(l)\|_{\rm TV}=\sum_{i<j} C_{ij}|l_i-l_j|.              \tag{430.1}
\]
The measure \(-\mu(l)\) radiates the measured FF4 whenever \(l_0=1\), using the outgoing fundamental solution with right hand side \(-\delta\).

For every sufficiently large **finite** \(\lambda\), independent of the labels, one has the identity
\[
 \boxed{\quad
 \inf_h \int_G R_\lambda|\nabla h|\,dx
      =\sum_{i<j} C_{ij}|l_i-l_j| .\quad}                              \tag{430.2}
\]
Here \(h\) is smooth on space, zero in a neighborhood of \(\bar D\), equal to \(l_0\) off a compact set of its own choosing, and \(h=l_i\) on the pins \(L_i\) for the bounded components. In the lower bound the last equalities can be relaxed to the pin means.

For binary labels \(l_0=1,\ l_i\in\{0,1\}\) the same infimum is obtained for actual smooth separating surfaces, with cost \(\int_S R_\lambda\,dS\). These are boundaries of open sets containing \(\bar D\) on the zero side and with infinity on the one side, disjoint from \(\bar D\) and putting each bounded pin strictly on its assigned side. No restriction on the number of surface components is imposed in this assertion. For an arbitrary smooth cut enclosing \(\bar D\), one can take the majority side in each bounded pin, even if the pin meets the cut. With these labels,
\[
 \int_S R_\lambda\,dS
 \ \ge\ \sum_{i<j} C_{ij}|l_i-l_j|
             +\frac{\lambda}{4}\int_S \frac{\rho^2}{R_1}\,dS          \tag{430.3}
\]
for all sufficiently large \(\lambda\). The quotient is set to zero when \(R_1=0\). Thus equality with the graph cost requires the entire cut to lie in the zero set. Any smooth cut with that property attains equality for its labels. No clearance from critical zeros, uniform geometry of cuts, or bounded housing of the cuts enters the lower bound.

## proof

**The charges.** The functions \(U_i,\rho_i=|U_i|\) are locally Lipschitz, including across the wall and all zeros. Indeed the gradient is bounded on bounded fluid sets, and the functions are zero at every endpoint where a segment leaves their open region. One may apply the ordinary line estimate interval by interval. The distributions
\[
                    m_i=(\Delta+k^2)\rho_i
\]
are positive locally finite measures dominating \(|\mu_i|\). To see this, for any constant \(|\alpha|=1\) use \(w=\rho_i-\Re(\alpha U_i)\). It is nonnegative, zero off \(V_i\), and \((\Delta+k^2)w\ge0\) in \(V_i\) by the formula for the Laplacian of the modulus. The same holds there for \(w=\rho_i\). For a nonnegative compact test, first replace \(w\) by \((w-\epsilon)_+\). The replacement vanishes near the boundary locally, and \(\Delta(w-\epsilon)_+\ge-k^2{\bf1}_{w>\epsilon}w\) by convex approximation of the positive part. Passing to the limit proves the assertion on space. Positivity makes the distributions measures, and taking a countable dense set of phases gives domination of total variation by the Radon-Nikodym inequality. Each \(\mu_i\) is supported on the compact set \(Z\) consisting of the wall and the zeros in \(G\), and
\(\sum_i\mu_i=q\,dS_{\partial D}\) by integration by parts, using the material-outward normal. If \(l_0=1\), then \(\sum_i l_iU_i-p\) is the true outgoing field outside a compact set and has right hand side \(\mu(l)\) on space. Subtracting the potential of \(-\mu(l)\) leaves an entire outgoing homogeneous solution, zero by exterior uniqueness and continuation.

Define \(H_l\) to have value \(l_i\) in \(V_i\) and zero in \(D\), disregarding the null set \(Z\). Extend \(R_\lambda\) as a Lipschitz weight locally through the material using a smooth extension of the fluid jets of \(U\) in a collar and taking the norm there. Consider the vector distribution
\[
     R_\lambda\nabla H_l=\nabla(R_\lambda H_l)-H_l\nabla R_\lambda .
\]
It is a finite measure with the **same variation measure** as \(\mu(l)\). In fact near a fluid zero with \(\nabla U\ne0\) choose a real quadrature with nonzero derivative. Its regular zero disk separates two half-boxes of nonzero total. If their labels agree, both distributions vanish in the box. If different, \(U\) must vanish on the entire intervening disk, since any nonzero point on it would connect the two sides. The two variations are then exactly \(|l_i-l_j||\nabla U|\,dS\), by integration by parts. The same calculation at the wall applies wherever \(q\ne0\), since the physical side is locally nonzero there.

There is no missing measure on \(Z_c=\{x\in Z:\nabla U(x)=0\}\) with fluid values understood. It has volume zero by analyticity in the fluid and wall smoothness. On its \(\epsilon\)-neighborhood both the extended \(R_\lambda\) and the magnitude of each weak \(\nabla U_i\) are \(O_\lambda(\epsilon)\) by the bounded smooth jets. Test either distribution after multiplying the test by a cutoff to this neighborhood, one on the half-neighborhood with gradient \(O(1/\epsilon)\). The resulting pairings tend to zero by the volume bound and the distribution formulas. For \(\mu(l)\) this rules out any charge there, since it is already a measure. The variation identity off \(Z_c\) now gives finite mass there also for the first distribution, and the cutoff shows it is exactly that measure extended by zero. This proves (430.1) by summation. Finiteness of each \(C_{ij}\) follows by separating those two vertices by labels.

**Estimate at finite penalty.** Write \(w=\rho^2/R_1\), continuously zero where \(\rho=0\). On any fixed large ball containing \(Z\), Proposition 429 gives
\[
           \sum_i\int_{V_i\cap B_R}\rho |h-l_i|
                           \le C\int_G w|\nabla h|                  \tag{430.4}
\]
when the bounded pin means are \(l_i\). For \(V_0\) take a pin in a remote annulus where \(w\) is bounded below, with this same lower bound farther out by the plane and differentiated radiation asymptotics. The integral of \(|h-l_0|\) on that pin is bounded by \(C\int_G w|\nabla h|\) by integrating derivatives along each outward radius to infinity and then using polar coordinates. This replaces its mean in (429.1). For other choices of the bounded labels we may add \(C\sum_{i\ne0}|h_i-l_i|\) on the right.

Take a compact cutoff \(\chi\) equal to one near \(Z\), between zero and one and with derivative in a remote nonzero annulus. Since \(h\sum_i\mu_i=0\),
\[
\begin{split}
 \|\mu(l)\|_{\rm TV}
 &\le\sum_i\int \chi |l_i-h|\,dm_i\\
 &\le \int_G |\nabla\rho|\,|\nabla h|
              + C\sum_i\int_{V_i\cap B_R}\rho |l_i-h| .
\end{split}                                                         \tag{430.5}
\]
Here \(R\) is large enough for the cutoff. This follows by the weak definition of \(m_i\), with \(|\nabla|l_i-h||\le|\nabla h|\), and \(|\nabla\rho|\le C\rho\) on the derivative annulus. Smooth approximation of the absolute value justifies the test. Now for \(\lambda\ge1\),
\[
 R_\lambda-|\nabla\rho|\ \ge\
 R_\lambda-|\nabla U|\ \ge\ \frac{\lambda}{2}\,w .
\]
This proves the lower bound in (430.2) with the extra margin in (430.3) for sufficiently large \(\lambda\).

For a cut \(S\) use smooth transitions across it in signed distance converging to the indicator \(h\) of the one side. Their weighted variation integrals converge to the surface integrals for each continuous weight \(R_\lambda,w,\chi|\nabla\rho|\) where continuous. In (430.5) one should use \(|\nabla U|\) as the continuous majorant of \(|\nabla\rho|\) before this passage. The left side of (430.4) passes to the indicator by bounded convergence. With majority labels, \(|h_i-l_i|\) is at most the mean of \(|h-h_i|\) on \(L_i\), since for a binary function with mean \(p\) this mean deviation is \(2p(1-p)\). Proposition 429, with the ball enlarged to contain the pins, controls these mean deviations by \(C\int_S w\) in the limit, as \(\rho\) is bounded below there. This proves (430.3) after increasing the common threshold. If the whole cut is zero, each \(V_i\) is on one side and at any regular point of \(S\) the interface gives exactly its cost. Conversely every nonzero point of \(S\) gives positive margin on an open piece. Critical zeros cost zero.

**Sharpness of the reduction.** Mollify \(H_l\) on space by a smooth nonnegative unit-mass kernel of radius \(\epsilon\), giving \(h^\epsilon\). Then
\[
 \int_{\mathbb R^3} R_\lambda|\nabla h^\epsilon|
                   \le \|\mu(l)\|_{\rm TV}+o(1).
\]
Indeed compare \(R_\lambda\nabla h^\epsilon\) with the convolution of \(R_\lambda\nabla H_l\). The difference is supported in the \(\epsilon\)-neighborhood of \(Z\), since on any ball with constant \(H_l\) it vanishes. It is uniformly bounded by a constant times the Lipschitz bound of \(R_\lambda\) there times \(\|H_l\|_\infty\). This follows by moving the derivative to the kernel, using \(|R_\lambda(x)-R_\lambda(y)|\le C\epsilon\) and bounding the term with \(\nabla R_\lambda\) separately. Its \(L^1\) norm tends to zero.

To ensure vanishing on a neighborhood of the closed material transport this mollification outward by \(3\epsilon\) in a fixed normal collar, using a smooth ambient flow equal to outward normal translation near the wall and zero outside the collar. The displacement and differential changes from identity are \(O(\epsilon)\). The error in weighted variation is \(o(1)\), since the additional term is bounded by \(C\epsilon\int|\nabla h^\epsilon|\), and \(|\nabla h^\epsilon|\le C/\epsilon\) on a set of volume tending to zero and vanishes elsewhere. The collar can miss all pins. The resulting smooth functions satisfy the required exact constants there and at infinity. In the binary case they are between zero and one. By coarea and regular values, some smooth separating levels have cost at most the bound plus \(o(1)\). This proves both infimum statements.

The formula uses the actual entire own exterior, including any hidden common fluid when applied to a member of a pair. It does not take the gradient cost in a conjectural common continuation through inaccessible material.

# Proposition 431. A common surface cost with separate finite choices for the two true fields

## statement

Take any two original bodies \(A,B\), with or without equal columns. Let \(E\) be their unbounded joint fluid, \(f={\bf1}_E\), \(Df=n\sigma\) the distributional derivative with \(\sigma=|Df|\). This measure is finite and \(n\) is the normal into \(E\) on ordinary boundary patches. All integrals below use the fluid jets on the side of \(E\). For each \(D=A,B\) use the individual quantities of Propositions 429–430 with subscripts \(D\). Take the binary majority labels \(l_i^D\) of \(f\) on the bounded pins of that field, set \(l_0^D=1,\ l_D^D=0\), and put \(H_D=H_{l^D}\). For any \(\lambda>0\) put
\[
 \begin{split}
   a_D&=\int R_{\lambda,D}\,d\sigma,\qquad
   m_D=\|\mu_D(l^D)\|_{\rm TV},\qquad e_D=a_D-m_D,\\
   T_D^2&=|\nabla U_D|^2-|n\cdot\nabla U_D|^2.
 \end{split}
\]
For any fixed observation ball \(B_R\) there are constants \(\lambda_D,c_D>0\) for that single physical field, the pins and the observation ball, independent of the rival. For \(\lambda\ge\lambda_D\),
\[
 e_D\ \ge\ \frac14\int
        \frac{T_D^2+\lambda^2|U_D|^2}{R_{\lambda,D}}\,d\sigma
       +c_D\lambda\int_{G_D\cap B_R}
                       |U_D|\,|f-H_D|\,dx .                          \tag{431.1}
\]
Use zero for a quotient with zero denominator. In particular if \(\lambda\) is above both thresholds then
\[
 \frac{k}{16\pi^2}\|F_A-F_B\|_2^2
 \ \le\ \frac{2M}{\lambda}
                  \sqrt{(a_A+a_B)(e_A+e_B)},\qquad
 M=\|\nabla U_A\|_{\infty,G_A}+\|\nabla U_B\|_{\infty,G_B}.           \tag{431.2}
\]
Equality of the columns is **equivalent** to simultaneous saturation \(e_A=e_B=0\). Each graph choice from the finite list gives a source with its field's full column. At equality both selected measures are exactly the same on space, namely
\[
                 (n\cdot\nabla U_A)\sigma=(n\cdot\nabla U_B)\sigma.
\]
No agreement in a bounded joint component is necessary.

## proof

Since \(\partial E\subset\partial A\cup\partial B\), its \(\epsilon\)-neighborhood has volume \(O(\epsilon)\) by the tubular neighborhoods of the two compact smooth walls. Mollifying \(f\) gives gradients supported there and bounded by \(C/\epsilon\). Thus \(Df\) is a finite vector measure supported on \(\partial E\), with the asserted orientation by ordinary integration by parts on regular disks. On \(\partial E\) both fields have well-defined smooth extensions of the fluid jets in a neighborhood, using their own collars where needed. Integrals against \(\sigma\) do not require a limit of normals from regular portions.

Fix \(D\), temporarily omit its subscript and take \(h_\epsilon\) smoothing \(f\) at radius \(\epsilon\), then transported outward near \(\partial D\) as in Proposition 430. It is zero near the material since \(f\) was zero there on the material side. It tends to \(f\) in local \(L^1\) and equals one far out. For any continuous nonnegative weight \(b\) on the compact region in question, and any continuous vector field \(Y\) there, we have
\[
 \limsup\int b|\nabla h_\epsilon|\le\int b\,d\sigma,\qquad
 \limsup\int|Y\cdot\nabla h_\epsilon|\le \int|Y\cdot n|\,d\sigma.       \tag{431.3}
\]
For the second estimate \(Y\) can be complex. Indeed before transport the gradient is the convolution of \(n\sigma\). Move the coefficient inside the integral with error bounded by its modulus of continuity times \(\sigma(\mathbb R^3)\). The smooth transport changes the coefficients by \(o(1)\) uniformly and the gradient factors and Jacobian by \(O(\epsilon)\). We use (431.3) with continuous extensions, and \(w=|U|^2/R_1\) is extended by zero in the material.

In (430.4), use means for the bounded pins first. As in the proof for a binary cut, the error in replacing the means by the limiting majority labels is controlled by the mean deviations of the limiting indicator on those pins. Consequently on a fixed ball containing \(B_R\), the pins, and the support of the cutoff of (430.5),
\[
               \int_{G\cap B_{R'}} |U|\,|f-H_D|
                          \le C\int w\,d\sigma .                      \tag{431.4}
\]
All constants on the right depend only on the single-field choices. In (430.5), keep the scalar product with \(\nabla h_\epsilon\) in the term from differentiating the absolute value. On the nonzero part,
\[
              |\nabla\rho\cdot\nabla h_\epsilon|
                    \le |\nabla U\cdot\nabla h_\epsilon| .
\]
The remaining terms are bounded by (431.4) in the limit. Thus (431.3) gives
\[
                         m_D\le\int|n\cdot\nabla U|\,d\sigma
                                             +C'\int w\,d\sigma .
\]
On the other hand
\[
 R_\lambda-|n\cdot\nabla U|
       \ge\frac{T_D^2+\lambda^2|U|^2}{2R_\lambda},\qquad
             \frac{\lambda^2|U|^2}{R_\lambda}\ge\lambda w
                     \quad(\lambda\ge1).
\]
Split the first bound in halves and absorb \(C'\) with the second half for sufficiently large \(\lambda\), leaving at least \((\lambda/8)\int w\,d\sigma\) to use in (431.4). This proves (431.1).

In \(E\), \(W=U_A-U_B\) is outgoing and \(\operatorname{div}\Im(\bar W\nabla W)=0\). Using the field extensions near \(\partial E\), distributional differentiation of \(f\) times this current and integration to a large sphere give
\[
 \frac{k}{16\pi^2}\|F_A-F_B\|_2^2
           =\int\Im(\bar W\partial_n W)\,d\sigma .
\]
Bound the right hand side by Cauchy-Schwarz with weight \(R_{\lambda,A}+R_{\lambda,B}\). The squared modulus of \(W\) divided by that weight is bounded by \(\sum_D |U_D|^2/R_{\lambda,D}\), with the same zero convention. This proves (431.2).

For the converse suppose the columns agree. On \(E\) the physical totals agree by exterior uniqueness and continuation, and on its boundary both vanish since at least one has hard trace. In each individual nonzero region \(f\) is thus constant. It has the assigned label by the pins and at infinity, whence \(f=H_D\) almost everywhere on space. The variation identity in Proposition 430 gives \(a_D=m_D\). Direct differentiation of \(fU_D\) gives \((\Delta+k^2)(fU_D)=(n\cdot\nabla U_D)\sigma\) because \(U_D Df=0\). The products \(fU_D\) are identical. This gives the last assertion and proves the equivalence. In a hidden fluid both products are zero regardless of the values of the two actual solutions there.

The formula provides a discrete set of exact costs and controls the discrepancy when the costs are nearly attained. It does not imply that the finite list for the inner member of a strict pair reduces to its own boundary cost.

# Proposition 432. Failure of a uniform penalty even for identifiable bodies with bounded energy and just one nonzero region

## statement

Fix the original \(k,d\). There is a housing and a number \(c>0\) with the following property. Given any sequence \(\lambda_j\to+\infty\), there are original solids \(A_j\) diffeomorphic to balls and concentric spherical cuts \(S_j\) strictly enclosing \(\bar A_j\) in the housing such that
\[
       \int_{S_j} R_{\lambda_j,A_j}\,dS
               \le\int_{\partial A_j}|q_{A_j}|\,dS-c .
\]
Each \(A_j\) has connected nonzero set of its actual total and is identifiable against every original rival. The zero-extended fields have uniformly bounded \(H^1\) norm in the housing. Their full columns tend smoothly to the column of one fixed ball. Hence the one-field thresholds in Propositions 430 and 431 cannot be bounded in terms of just the frequency, housing, connectedness of the nonzero set and an upper bound on that energy. This is a countertest to uniformity, not an equal-column pair.

## proof

We specify the local inputs. The filled-ball argument P1–P2 of archive C139 (blob \(\mathtt{fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87}\)), reproduced in reference 1709 with receipt 1712, gives connectedness of the nonzero set of the unit-plane total outside every ball. Indeed the two reflected analytic meridian functions have no common curve germ at a positive radius other than the ball radius. Away from the axis this excludes any two-dimensional real zero stratum in the exterior, and the axis itself has dimension one. Take \(D=B_R(0)\), \(R=\pi/k\). The first interior Dirichlet eigenvalue is \(k^2\), simple, with a real radial eigenfunction \(\phi\) normalized here by \(\partial_\nu\phi=1\) on the entire sphere, using the nonzero derivative of \(\sin(kr)/r\) at \(R\).

We use the simple-resonance case of reference 1706, *One shrinking opening on an arbitrary closed wall, including any simple Dirichlet resonance*, with receipt 1708. Its local hypotheses are a smooth original filled body, connected exterior nonzero set and interior multiplicity at most one. Off a countable union of smooth curves of window centers, for all sufficiently small windows scaled in geodesic coordinates between fixed concentric disks of radii \(\eta\) and one (\(0<\eta<1\)), the finite-energy screen total has connected nonzero set. For each such window all original smooth thickenings sufficiently close in tubular containment and projected coverage are individually identifiable against every original rival, and their nonzero sets are connected by the proof of that result. We need only geodesic disks. Choose an allowed center \(s\) where \(q_D(s)\ne0\), possible on an open disk by Cauchy uniqueness and the curve exclusion.

For clarity, in this normalization the two limits supplied by (4)–(6) and the simple-resonance computation in 1706 are \(U_D\) outside the sphere and \(q_D(s)\phi\) inside. The common window trace \(g\) annihilates the constant conormal by Green's identity, and the interior field is the reduced Dirichlet lift of \(g\) plus \(c_\epsilon\phi\). After scaling a disk of radius \(\epsilon\) to unit size and the trace by \(\epsilon q_D(s)\), the trace equation has the sum of the two normal operators tending to \(2|D_y|\) on zero-extension \(H^{1/2}\) of the disk, with the additional scalar multiplying the constant in the limit and with zero mean constraint. The constrained inverse is bounded by coercivity and the strictly positive inverse pairing on constants. The load tends to one, so \(c_\epsilon/q_D(s)\to1\) and \(\|g\|_{H^{1/2}}\to0\). Boundedness of the reduced interior lift and the exterior outgoing lift gives strong \(H^1\) convergence on both sides in a fixed large ball. Away from the center of the opening both conormals converge on compact wall patches as well. This follows either by smooth zero-trace boundary estimates on the fixed patches or by weak Green testing on the separate sides. In particular the inner contribution to absolute pressure does not vanish.

With the opening fixed, take smooth normal thickenings of the remaining disk with the two parallel faces rounded together at its rim. They may be chosen to agree with the two parallel faces on any prescribed compact subpatches away from the rim. These are smooth regular neighborhoods of a disk with connected wall and exterior. The hard solutions converge strongly in \(H^1\) after zero extension to the screen field as the thickness tends to zero, by the physical-material step of 1706. On compact subpatches the two absolute pressure contributions have lower limit at least the sum of the two limiting integrals there. To justify this without uniform rim bounds, test each normal trace against a smooth function supported inside its subpatch, extending the test on the corresponding fluid side with support in a small collar of the patch. Green's formula on that side gives convergence of the signed pairings by strong \(H^1\) convergence and the smooth parallel displacement. Taking the supremum over tests of modulus at most one gives the lower bound. The same argument applies to the preceding screen-to-sphere limit.

Write \(Q=\int_{\partial D}|q_D|\) and \(P=4\pi R^2|q_D(s)|>0\). Exhausting the sphere away from \(s\) by compact patches shows that by first taking the opening small and then its thickness sufficiently small, the physical pressure integral is at least \(Q+3P/4\). At each \(j\) choose a radius \(R+t_j\), \(0<t_j<1/j\), so close to \(R\) that the integral for the filled exterior at \(\lambda_j\) is at most \(Q+P/8\). This uses just continuity at fixed finite \(\lambda_j\) and \(U_D=0\) at \(R\). Now take the above opening and thickness sufficiently small to achieve the pressure bound and strict containment, and approximate the filled integral on that sphere to within \(P/8\). The last condition holds by compact interior estimates at this fixed positive distance. Impose also the identification tolerance at the chosen window and convergence in \(H^1\) to the two-sided limit to accuracy \(1/j\) in a fixed larger ball. These are compatible successive choices. The difference of costs is at least \(P/2\). Exterior convergence at an enclosing sphere gives the full smooth column convergence by its representation formula.

Since the nonzero set of \(A_j\) is connected, its only graph cost with the terminal labels is exactly its full physical pressure integral. The cut \(S_j\) is also the boundary of the unbounded joint fluid with its filled ball as rival. Thus both claimed uniform inferences fail for actual smooth positive-thickness members, without any use of a changed illumination.
