# Control of inner traces by a moving zero patch without a sampling scale

## Statement

Use any fixed \(k>0\), unit \(d\), coefficient-one plane \(p=e^{ikd\cdot x}\) and the outgoing convention \(e^{ikr}F/(4\pi r)\). An original solid is a bounded, nonempty connected open set with connected smooth compact embedded one-sided complete boundary and connected own exterior. Its sound-soft field is \(p+\) an outgoing correction and has zero trace. No genus restriction is imposed.

Let \(D\) be any real analytic original solid, \(U\) its field, \(q=\partial_n U\) on \(\Gamma=\partial D\), with outward normal \(n\). Fix \(b\in\Gamma\) with \(q(b)\ne0\). Write \(q=R e^{i\phi}\) locally with \(R>0\). At a point with \(\nabla_\Gamma\phi\ne0\) let \(l\) be a unit tangent perpendicular to that gradient. A sufficient test at \(b\) will be
\[
 \nabla_\Gamma\phi\ne0,\qquad
 3\nabla_\Gamma^2\phi(l,l)\ne
 \Delta_\Gamma\phi+2\nabla_\Gamma\log R\cdot\nabla_\Gamma\phi .             \tag{1}
\]
For every sufficiently small fixed \(t>0\), take the inward parallel \(\Sigma\) at distance \(t\), bounding \(H\), and put \(x_*=b-tn(b)\). Let \(f=U|_\Sigma\) by analytic continuation. This parallel is used just for taking data. In particular, it need not be a physical wall.

Consider \(V_j=p+\) outgoing, Helmholtz in the exterior of \(H\), smooth up to \(\Sigma\), with trace \(g_j\). Assume the following.
* On the whole plate \(g_j\,dS\to f\,dS\) weak star as finite complex measures.
* Near \(x_*\) there are \(C<\infty\), \(0<\gamma\le1\) such that for every nearby \(x\in\Sigma\), every unit tangent \(v\) and all sufficiently small \(h>0\),
\[
 \int_{\{|x-y|<h,\ |v\cdot(x-y)|<h^2\}} |g_j(y)|\,dS_y
                      \le C h^{2+\gamma}.                              \tag{2}
\]
For example any uniform local \(L^p\) bound with \(p>3\) suffices, by the \(O(h^3)\) area and Hölder.
* For a fixed \(r>1\) and some \((1-\gamma)/2<\beta<1/2\) assume a local uniform \(H^{r+\beta}\) bound on just
\[
                    \overline{g_j}-\rho g_j,\qquad
                        \rho=\bar f/f .                                 \tag{3}
\]
Shrink around \(x_*\) so \(f\ne0\). This includes arbitrary real modulation \(g_j=m_j f\) there subject to (2), without a derivative bound on \(m_j\).

Suppose there are smooth real two-dimensional zero patches of \(V_j\) through \(b_j\to b\). No uniform sizes, curvatures or regularity estimates on the patches are required. Under (1) the traces are bounded in \(H^r\) on a fixed neighborhood of \(x_*\) and converge there to \(f\) in each lower Sobolev norm after shrinking. In particular they converge uniformly. When the row (3) is bounded in all smooth norms the convergence is smooth on a common smaller neighborhood.

Thus in the real modulation example \(m_j\to1\) smoothly locally. Even **one** zero of the trace tending to \(x_*\) rules out the proposed second patches. For example this applies to actual \(V_j=U_{A_j}\) with \(A_j\subset H\) whose walls touch the plate at points tending to \(x_*\). The original full-column equality with any rival having an exposed patch near \(b\) would give precisely such zeros near \(b\) by Rellich and the Dirichlet condition. This includes enclosing rivals with walls converging to \(\Gamma\). No assumption of equality on hidden common fluid is used.

Test (1) holds on an open dense set of \(\Gamma\) whenever \(q\) has no zeros and admits a global phase, in particular for nowhere-zero \(q\) on a genus-zero wall. More generally the regularity and convergence conclusion holds for **any** fixed smooth multiplier \(\rho\) in (3) if the following test holds, with no need for (1). Write \(Y=(U^+,U^-)\) for the analytic continuation of \((U,\bar U)\) in the collar. On each complex line
\[
 Z=x_*+\lambda(n(b)+iv),\qquad v\in T_b\Gamma,\quad |v|=1,
\]
let \(\lambda_*(v)=t+O(t^2)\) give the nearby intersection with the complexified wall. Require
\[
  (\partial_\lambda U^- -\rho(x_*)\partial_\lambda U^+)
                  (x_*+\lambda_*(v)(n(b)+iv))\ne0
                    \qquad\text{for every }v.                           \tag{4}
\]

These are implications about an exact zero patch. There is no presumption that the one-row bound or the plate conditions hold for arbitrary matched solids. The general CB problem remains open.

## Proof

### The pressure test

Analytic elliptic boundary regularity and continuation give the collar. Near \(b\), both analytic entries divide by a common analytic defining function with nonzero quotients. Their derivative ratio on the complexified wall is the holomorphic extension of \(P=\bar q/q=e^{-2i\phi}\). In Euclidean tangent graph coordinates \(z\) centered at \(b\) the intersection satisfies \(z=i\lambda_*v\), with \(\lambda_*=t+c(v)t^2+O(t^3)\), \(c(v)\) real, by the real quadratic term of the graph. The surface Christoffel symbols vanish at the origin of these coordinates. The phase continued to this intersection is
\[
 \phi+i(t+c(v)t^2)\phi_v-\tfrac12t^2\nabla_\Gamma^2\phi(v,v)+O(t^3).
\]
On the other hand the phase of \(f(x_*)\) modulo \(\pi\) is
\[
 \phi-\frac{t^2}{6}
      (\Delta_\Gamma\phi+2\nabla_\Gamma\log R\cdot\nabla_\Gamma\phi)
       +O(t^3).
\]
Indeed \(U_{nn}\) on the wall is a real multiple of \(q\), and \(U_{nnn}\) a real multiple of \(q\) minus \(\Delta_\Gamma q\), by differentiating the equation in signed distance. If (4) fails along \(t\downarrow0\) for \(\rho=\bar f/f\), equality of the continued phases modulo \(\pi\) forces every limiting \(v\) to be \(\pm l\) by the imaginary part. The real parts contradict (1).

For the density assertion, constancy of phase on an open patch is impossible by zero Cauchy data for a real quadrature followed by unique continuation to the incident plane. Suppose (1) fails at all regular points in some open set. Multiply the equality by \(|\nabla_\Gamma\phi|^2\), writing the first term as three times the Hessian applied twice to the gradient rotated by a right angle. With the global nonvanishing and phase hypotheses this analytic identity extends everywhere. At a minimum of the phase use orthonormal normal coordinates in the surface. The first nonconstant homogeneous term \(P_m\) is nonnegative of even degree \(m\ge2\). The leading identity where its gradient is nonzero is
\[
                  3 (P_m)_{ee}=2\Delta P_m,\quad
                        e=\nabla P_m/|\nabla P_m|.
\]
At a positive angular maximum on the unit circle \(e\) is radial, giving \(2P_m''=m(m-3)P_m\) with angular derivative on the left. This is impossible for \(m\ge4\). For \(m=2\), in a direction of largest Hessian eigenvalue the relation requires that eigenvalue to be twice the other. The other must then be positive, and interchanging their roles contradicts the same relation. This proves density.

### Continuation to the inner plate

We use (4) from here on. Write \(x=X(u)\) in a small real coordinate disk on \(\Sigma\), \(n_x\) its outer normal. In the proof, \(s\) denotes outward displacement, not the scattered field. Consider
\[
 Z=x+s n_x+\lambda(n_x+iv),\quad 0\le s\le t,
\]
where \(v\) is any unit tangent. There are smooth reference intersections with \(\lambda_*(s,x,v)=t-s+O((t-s)^2)\). In particular write \(\lambda_0(x,v)=\lambda_*(0,x,v)\). At small \(s\) use complex disks around the reference values, compactly contained in \(|\lambda-t|<t/4\), with slightly larger disks available. Disk radii and the small displacement interval may depend on the fixed \(t\). Use compactness in the angle. For \(y\in\Sigma\) and \(Q=(Z-y)^2\), with bilinear square,
\[
 \frac Q{2\lambda}
    =s+\frac{|x-y|^2+s^2}{2\lambda}
      +(1+s/\lambda)n_x\cdot(x-y)+i v\cdot(x-y).
\]
On the indicated small-\(s\) range,
\[
               |Q|\ge c_t (s+|x-y|^2+|v\cdot(x-y)|).                   \tag{5}
\]
Indeed \(|n_x\cdot(x-y)|\le C|x-y|^2\) globally, with \(C\) bounded for small parallel depths, and the real part of the displayed quotient controls the first two quantities for small \(t\). Then use the imaginary part. Use the product of the near-positive roots of \(2\lambda,Q/(2\lambda)\), agreeing with the exterior by the straight segment of \(\lambda\)'s from zero when \(s>0\). The same reasoning works on the path at \(0<s<t\), using \(\lambda_*/(t-s)=1+O(t-s)\), and at \(s=t\) the point is real and strictly exterior. On compact path portions with \(s>0\) the kernels are regular in a complex neighborhood. For the reference they agree with the continued germs by following the same paths inside the analytic collar, using small \(t\).

Set \(d_j=g_j-f\). Continue the two field differences \(V_j^+-U^+, V_j^--U^-\) by the combined potentials
\[
 B^\pm(Z,y)=
 (\partial_{n_y}\mp i\eta)\frac{\exp(\pm ik\sqrt Q)}{4\pi\sqrt Q},
 \qquad \eta>0,
 \qquad
 B^\pm(2I+L^\pm)d_j^\pm,\qquad d_j^+=d_j,\quad d_j^-=\bar d_j.           \tag{6}
\]
Here and below kernels integrate against surface area. The exterior trace is \(I/2+K^\pm\) with \(K^\pm\) of order \(-1\), and \(2I+L^\pm\) denotes its inverse. The exterior jump and combined representation use the usual smooth-wall formula, see [Chandler-Wilde, Graham, Langdon and Spence, Section 2](https://centaur.reading.ac.uk/28187/1/Numerical-asymptotic%20boundary.pdf#page=38). In detail, \(K\) starts at inverse distance by quadratic normal contact and has a polar expansion in ascending integer powers with smooth angular coefficients. This gives the order by local Fourier transformation, or by rescaling annuli and integrating by parts. The compact perturbation is injective by exterior Dirichlet uniqueness, the jumps and interior impedance uniqueness. Thus it is invertible on every Sobolev space by the order gain and Fredholm theory. \(L\) is of order \(-1\) by the parametrix, or by expanding to arbitrary order with the bounded inverse in the remainder. We use the standard smooth pseudodifferential calculus for these plate operators, as in [Melrose, Chapter 6](https://math.mit.edu/~rbm/iml/Chapter6.pdf). In particular the kernels of \(L\) and first derivatives are bounded by \(C/|x-y|\) and \(C/|x-y|^2\) respectively by dyadic summation. They are smooth away from the diagonal.

Here are some consequences of (2). Constants in the two bounds defining a box may be enlarged by fixed factors using a larger \(h\). The same estimates hold for \(d_j\). On a smaller patch their masses in ordinary disks of radius \(h\) are \(O(h^{1+\gamma})\): in smooth coordinates partition into \(O(1/h)\) strips of length \(O(h)\) and width \(O(h^2)\), choosing the tangent at the center of each strip to measure the short direction. Taylor errors are \(O(h^2)\). Thus near the patch \(L^\pm d_j^\pm\to0\) uniformly, with uniform Hölder bounds for each exponent less than \(\gamma\). For uniform convergence cut off a small disk at cost \(O(h^\gamma)\), then use weak convergence on smooth kernels. For the Hölder bound at separation \(h\), outside twice that distance sum \(C h R^{\gamma-1}\) over dyadic radii \(R\ge 2h\), using the derivative estimate. The inputs are bounded globally in \(H^{-2}\), and all separated smooth kernel terms for the input or its image under \(L\) converge smoothly to zero by duality and weak convergence.

Use \(B^\pm\) at \(s=0\) in the sense of the limit from \(s>0\). The kernels for \(s\ge0\) have a common singular term
\[
                 \frac{(Z-y)\cdot n_y}{4\pi Q^{3/2}},                    \tag{7}
\]
with errors \(O(1+|Q|^{-1/2})\), as follows by expanding the exponentials. Uniformly in the small-\(s\) parameters the error acting on \(d_j^\pm\) tends to zero, by (2), (5), summation on boxes of radii \(h=2^{-m}\) and convergence on the separated part. The same holds for (7) acting on \((\rho(y)-\rho(x))d_j(y)\). Indeed on a box annulus the extra distance factor makes the absolute bound \(C h^\gamma\) after integration. Use a spatial cutoff equal to one on the test patch whenever the multiplier is only local.

The full operators \(B^\pm\) in this parameter range take locally uniformly Hölder data tending uniformly to zero to values tending uniformly to zero, assuming the separated parts tend to zero as above. For the local term subtract the value at \(x\) against a fixed smooth cutoff. The remainder on each box annulus is bounded by a constant times a positive power of its radius, since the box area is \(O(h^3)\). For a smooth cutoff as input the operator stays bounded, with smooth limits at \(s=0\). To see this, integrate by parts once in a tangential integration coordinate where \(\partial_y Q\) stays nonzero near the foot to replace \(Q^{-3/2}\) by \(Q^{-1/2}\). For smooth data any fixed number of parameter derivatives can be handled by repeated such integrations. The last power is uniformly integrable by (5), and separated parts present no problem. This also verifies the limiting definition on smooth data. The same uniform estimates for holomorphic \(\lambda\) derivatives on smaller disks follow by Cauchy's formula.

Consequently with \(Y_j=(V_j^+,V_j^-)\), the row
\[
           W_j=Y_j^--\rho(x)Y_j^+                                     \tag{8}
\]
converges uniformly to the reference row on the full small-\(s\) range, including \(s=0\). Indeed (3) for the difference data is bounded locally in \(H^{r+\beta}\) and tends to zero distributionally, hence tends to zero in some Hölder norm by compact embedding in dimension two. Use (6), commuting the multiplier past the common kernel as just proved. On compact path portions with \(s>0\) the entire pair converges with derivatives.

The small zero patches now force common roots all the way down to \(s=0\). First near \(b\) the plus component has a single analytic graph of simple zeros over a fixed complex tangent disk by convergence and \(\partial_nU(b)\ne0\). For large \(j\) each real patch projects onto an open real subset there, since the normal direction is transverse. The minus component vanishes on the graph by holomorphic identity in two variables. It suffices that this holds on some nonempty real open subset, of any size. Shrink the footprint disk around \(x_*\) so the translated real endpoints at \(s=t\) lie in this box. Follow the simple reference plus roots along the lines for \(s\) bounded away from zero. The perturbed zeros continue as common ones by uniqueness on overlapping disks and the identity theorem in the displacement variable. By (4), shrinking the footprint again, the reference row has uniformly simple roots for small \(s\) at all angles. Use uniform convergence of (8) and its \(\lambda\) derivative. Its simple zeros continue the common zeros by the same argument down to every \(s>0\), and by smooth one-sided limits for each \(j\) to \(s=0\). In particular there are smooth roots \(\lambda_j(x,v)\) at \(s=0\) satisfying
\[
       \lambda_j\longrightarrow\lambda_0\ \text{uniformly},\qquad
       Y_j^\pm(x+\lambda_j(x,v)(n_x+iv))=0 .                            \tag{9}
\]
Only the row has so far been estimated uniformly at the last step.

### The unaveraged transforms at the plate

The quarter derivative below uses square integration in the direction parameter. Keeping that parameter will let us deal with a moving root having only a low norm under control.

In coordinates \(x=X(u)\) use the circle parameter \(e\in S^1\) with
\[
   G=X'^tX',\quad a=(e^t G^{-1}e)^{1/2},\qquad v=X'G^{-1}e/a.
\]
Then \(v\cdot X'(u)z=e\cdot z/a\). Denote
\[
              {\cal H}^\sigma=L^2(S^1_e;H^\sigma(\mathbb R^2_u)).
\]
Use smooth spatial cutoffs in the coordinate disk throughout. We first take a **smooth** parameter \(\lambda(u,e)\) close to \(\lambda_0\), such as \(\lambda_0+\zeta\) for a small complex constant \(\zeta\). At \(s=0\) let \(B_\lambda^\pm\) be the operator in (6) before application of the inverse trace, in this chart. Then
\[
 B_\lambda^\pm:H^p\longrightarrow{\cal H}^{p+1/4}.                      \tag{10}
\]
Its commutator with a smooth spatial multiplier has gain \(3/4\), as does the difference of the two signs at the same parameter. These estimates hold for every real \(p\) and uniformly for the small parameter disk, with constants using finitely many smooth bounds. In a sufficiently small fixed disk the following local converse holds for \(r>1\) and \(a_0\) supported in that disk:
\[
 \|a_0\|_{H^r}
     \le C\big(\|\chi_0 B_{\lambda_0}^+a_0\|_{{\cal H}^{r+1/4}}
                                  +\|a_0\|_{H^{r-1/2}}\big),             \tag{11}
\]
where \(\chi_0\) is one on a slightly larger disk.

Here are details. Write \(y=X(u-z)\), \(z_1=e\cdot z,\ z_2=e^\perp\cdot z\). Give \(z_1\) weight two and \(z_2\) weight one. Up to a smooth cutoff equal to one near zero the leading kernel, including surface measure, is
\[
        A(u,e)\,(i z_1+c(u,e)z_2^2)^{-3/2},\qquad A\ne0,\quad \Re c>0.  \tag{12}
\]
The power is the limit after adding \(\epsilon>0\) inside. Indeed expand \(a Q/(2\lambda)\) in the two weights. Its weight-two part is the displayed expression inside the power. Positivity follows from (5) and its real-part estimate. The numerator in (7) at the diagonal is \(\lambda\). At \(s>0\) give \(s\) weight two and add \(a s\) inside the leading power. Subtraction leaves a kernel bounded by \(C(|z_1|^{1/2}+|z_2|+\sqrt s)^{-2}\), by Taylor expansion and the uniform lower bounds. Thus no distribution supported at zero is lost. At \(s=0\) the remainder on annuli \(|z_1|^{1/2}+|z_2|\asymp h\) has size \(O(h^{-2})\) with the same estimates after any fixed number of \(h^2\partial_{z_1},h\partial_{z_2},\partial_u\) derivatives (cutoffs with the corresponding bounds may be used). The commutator kernel has this remainder estimate by the extra distance factor, as does the sign difference.

For the Fourier convention \(e^{-iz\cdot\xi}\), write \(\xi_1=e\cdot\xi,\ \xi_2=e^\perp\cdot\xi\). The multiplier of the full leading term for frozen \(u,e\) is
\[
    C(u,e){\bf1}_{\xi_1<0}
                 \exp[-\xi_2^2/(4c(u,e)|\xi_1|)],\qquad C\ne0.           \tag{13}
\]
Indeed use the positive Laplace integral for the inverse \(3/2\) power at \(\epsilon>0\), followed by the one-dimensional Gaussian integral and \(\epsilon\downarrow0\). The factor \(|\xi_1|^{1/2}\) from the Laplace integral cancels the Gaussian's inverse half-power. Truncating the kernel gives a rapidly decreasing high-frequency change by integration by parts away from zero (positive-order derivatives of the tail are integrable). At bounded frequencies the truncated distribution has bounded transform. At high frequency the \(L^2_e\) norm of (13) is comparable to \(|\xi|^{-1/4}\): the relevant angular width about \(-\xi/|\xi|\) is \(|\xi|^{-1/2}\). The upper bound holds for all fixed spatial derivatives of the coefficients in the symbol by the same Gaussian estimate.

For the remainder the annular bounds give the symbol estimate
\[
 C_N\sum_{h=2^{-m},\ m\ge0} h(1+h^2|\xi_1|+h|\xi_2|)^{-N}
       \le C(1+|\xi_1|^{1/2}+|\xi_2|)^{-1},
\]
also after spatial derivatives. Its angular square norm (square root taken) is \(O((1+|\xi|)^{-3/4})\), by integrating near the two directions with \(\xi_2=0\). These symbol bounds imply (10) and the stronger remainder bounds directly: Fourier transform also in the compactly supported output parameter \(u\) of the symbol at fixed \(z\)-frequency. Each spatial frequency shift \(\kappa\) then has the same \(L^2_e\) symbol bound times \(C_N(1+|\kappa|)^{-N}\). Use Plancherel, the polynomial cost of shifting a Sobolev weight and integration in \(\kappa\).

For (11) freeze the leading term at the disk center without spatial truncation. By (13) and Plancherel it gives the estimate with a low frequency error. At outputs outside the fixed larger support of interest its interaction with the smaller input disk is smoothing, with \(L^2\) tails for every derivative by (12). Inside a disk of radius \(O(\delta_0)\) about the center the leading difference factors as the displacement coordinates times leading operators satisfying (10) with uniform bounds, by integrating coefficient derivatives along segments in a fixed chart. Multiplication by each displacement cut off on this disk costs \(C\delta_0\) on the top norm plus \(C_{\delta_0}\) times the norm one half order lower. For example commute the multiplier past \(\langle D\rangle^{r+1/4}\) and use the mean value theorem on its Fourier symbol against the rapidly decreasing transform of the multiplier. Apply this with a cutoff equal to one near the input disk and supported where \(\chi_0=1\), treating the complementary separated outputs of the frozen transform as above. Absorb the \(C\delta_0\) term by choosing the disk small. The remainder already gains \(3/4\). This proves (11).

### A low frequency bound uniform in the direction

For either sign applied to \(d_j^\pm\) we also need the following pointwise control at \(s=0\). For each smooth parameter as in (10), let \(T_j=B_\lambda^\pm(2I+L^\pm)d_j^\pm\) with smooth output cutoff. For a fixed smooth low pass \(S_N\) in \(u\), with symbol one near zero rescaled to frequency \(N\ge1\) and compactly supported, we have
\[
            \sup_{e}\|S_N T_j\|_\infty\le C N^\beta .                    \tag{14}
\]
The estimate holds also for homogeneous Taylor coefficients of order \(m\) in \(\zeta\) about zero, with a factor \(C_0^{m+1}\), by the uniform estimates on a slightly larger disk. For clarity these are coefficients of \(\zeta^m\), including the factorial divisor.

The \(L\) term is uniformly bounded as proved for (8). In the coordinate chart boxes \(|z_1|<h^2,\ |z_2|<h\) satisfy (2) up to fixed constants by the tangent choice and Taylor's theorem. The remainder after (12) is uniformly integrable against the data by \(\sum h^\gamma<\infty\). Put \(l=N^{-1}\). Cut (12) to a box of radius \(\sqrt l\) by a smooth rescaled cutoff, equal to one on a smaller such box. The part outside costs \(C\sum_{h\gtrsim\sqrt l} h^{\gamma-1}\le C_\beta N^\beta\) before smoothing. In the inner part use
\[
 (i z_1+c z_2^2)^{-3/2}
                 =2i\partial_{z_1}(i z_1+c z_2^2)^{-1/2}
\]
at fixed coefficients, including the distributional limit. In the \(u\) integration for the low pass at fixed \(y\) integrate by parts, accounting for the smooth coefficients. Differentiating \(c\) in the primitive adds a term bounded by \(C(|z_1|+z_2^2)^{-1/2}\) since the numerator has \(z_2^2\). The cutoff and the rescaled smoothing kernel derivatives cost at most \(C/l\) in addition to the usual kernel bound \(C_M l^{-2}(1+|u-u_0|/l)^{-M}\) at output \(u_0\). The primitive is bounded by \(C|z_1|^{-1/2}\). On \(|u-u_0|\le (m+1)l\) the integral of this last bound in \(u\) is at most \(C((m+1)l)^{3/2}\), uniformly in the input point. In the \(m\)-th shell of width \(l\) this gives a kernel bound \(C_M(1+m)^{-M+2}l^{-3/2}\). The possible input points there belong to an enlarged box at \(u_0\) of radius \(C(1+m)\sqrt l\), with mass at most \(C(1+m)^{2+\gamma}l^{1+\gamma/2}\) by (2) and the total mass bound when the enlargement is large. Output cutoffs stay inside the patch, so smoothing from points a fixed distance away only uses rapidly decreasing tails (or the uniform distributional bound from (10)). Summation proves (14).

### Closing the estimate at a moving root

Put \(\sigma=r+1/4,\ \epsilon=1/2-\beta>0\). We spell out the multiplication bounds used below. If \(u\) is the spatial variable and the same low passes satisfy
\(\sup_e\|S_{2^n} T\|_\infty\le A 2^{n\beta}\), then for \(\sigma>0\)
\[
 \|LT\|_{{\cal H}^{\sigma}}\le C\left(
       \|L\|_\infty\|T\|_{{\cal H}^{\sigma}}
                          +A\|L\|_{{\cal H}^{\sigma+\beta}}\right).       \tag{15}
\]
One may choose a low pass supported on the double unit ball, equal to one on the unit ball. Decompose by differences of successive low passes. Terms with the \(L\) frequency at least four steps lower than the \(T\) frequency use a single low pass of \(L\), bounded by \(C\|L\|_\infty\). The other terms at \(L\) frequency \(2^n\) use \(T\) cut off at \(C2^n\) and cost \(C A2^{n\beta}\) times the \(L^2\) norm of that block of \(L\). In both cases the output support is in a ball of radius \(C2^n\) for the higher index \(n\), up to a fixed shift. Summing in the square Sobolev norm costs a bounded convolution on the index sequence by \(2^{-j\sigma}\) for downward shifts \(j\ge0\). This follows by Plancherel and the finite overlap of the annuli. It proves (15), and also the usual product estimate at any positive order with both factors in \(L^\infty\), using \(\beta=0\). In particular powers of a small function \(L\) cost at most \(C^m\|L\|_\infty^{m-1}\|L\|_{{\cal H}^{p}}\) at order \(p>0\).

Let \(\chi\) be a cutoff supported in the small disk of (11). Successive auxiliary spatial cutoffs are one on slightly enlarged supports. In the following estimates denote by \(\chi'\) a final larger cutoff and by \(h\) a lower bound on the widths of the intervening margins, always using cutoffs with derivatives bounded by the corresponding powers of \(1/h\). Finitely many intermediates may be fitted by reducing \(h\) by a fixed factor. All estimates on lower norms may cost \(C h^{-M}\) for fixed \(M\). This follows from the finite derivatives in (10), commutators, ordinary multiplication, the plate operators and smooth separated kernels. For the last assertion, at separation \(h\) inverse powers in (5) and any fixed number of derivatives cost powers of \(1/h\). In compositions with \(L\), insert an intermediate cutoff to use separation in at least one factor. Global \(H^{-2}\) bounds control all separated input terms. All variable supports are kept in a fixed interior disk.

We claim that for \(L_j=\lambda_j-\lambda_0\),
\[
 \|\chi L_j\|_{{\cal H}^{\sigma+\beta}}\le
                   C h^{-M}(1+\|\chi'd_j\|_{H^{r-\epsilon}}).           \tag{16}
\]
Indeed take a small fixed contour \(|\zeta|=c\) in \(\lambda=\lambda_0(u,e)+\zeta\), on which the reference row never vanishes and enclosing just its simple zero. For the difference \(\delta W\) of the rows at this smooth parameter, (10) gives exactly the bound on the right at order \(\sigma+\beta\). To see the orders, the principal data \(\bar d_j-\rho d_j\) have order \(r+\beta\) by (3). The commutator and sign difference gain \(3/4\) on the data of order \(r-\epsilon\), and the terms with \(L^\pm\) in (6) gain \(1+1/4\). The same bounds hold with a local cutoff divided by the nonvanishing smooth reference row \(W\). The uniform norm of \(\delta W/W\) tends to zero by (8). The argument principle and one integration by parts express \(L_j\) as
\[
          -\frac1{2\pi i}\oint_{|\zeta|=c}
                          \log(1+\delta W/W)\,d\zeta .
\]
Use the power series and the positive-order product bound just proved, with an intermediate cutoff on the quotient, to obtain (16).

Now set \(T_{m,j}\) equal to the Taylor coefficients in \(\zeta\) of the **plus** correction \(B^+_{\lambda_0+\zeta}(2I+L^+)d_j\), using a fixed output cutoff one on the region needed. By the plus equation of (9),
\[
     \chi T_{0,j}= -\chi U^+(x+(\lambda_0+L_j)(n_x+iv))
                              -\chi\sum_{m\ge1} L_j^m T_{m,j}.           \tag{17}
\]
The reference composition costs at most the right side of (16) in \({\cal H}^{\sigma}\), by the smooth holomorphic expansion, the same product bound and a slightly enlarged cutoff in (16).

For the series it is important to multiply the input by \(\chi\) before estimating the top norm. Let \(\widetilde T_{m,j}\) be the same coefficients with input \(\chi d_j\) and fixed output cutoff on a larger chart. Then
\[
 \|\widetilde T_{m,j}\|_{{\cal H}^{\sigma}}
                    \le C_0^{m+1}\|\chi d_j\|_{H^r},\qquad
 \|\chi T_{m,j}-\widetilde T_{m,j}\|_{{\cal H}^{\sigma}}
            \le C_0^{m+1} h^{-M}(1+\|\chi'd_j\|_{H^{r-\epsilon}}).
\]
For the second bound commute \(\chi\) through \(B\) and \(L^+\), using (10) and the one-order gain of \(L^+\). The fixed cutoff in \(\widetilde T_{m,j}\) is one on the support of \(\chi\). Both expressions on the left satisfy (14) with constant \(C_0^{m+1} h^{-M}\), by the same kernel proof or multiplication by smooth cutoffs. None of the exponential bases here depends on \(h\), by Cauchy's formula on a fixed disk.

Use (15) with the factor \(L_j^m\) cut off by taking the \(m\)-th power of \(L_j\) localized just outside \(\operatorname{supp}\chi\). Its uniform norm is at most \(\|L_j\|_\infty^m\) and its higher norm is bounded by (16) times \(C^m\|L_j\|_\infty^{m-1}\). Apply this to the two pieces of \(\chi T_{m,j}\) above. The series in (17) is therefore bounded in \({\cal H}^{\sigma}\) by
\[
       o(1)\|\chi d_j\|_{H^r}
                          +C h^{-M}(1+\|\chi'd_j\|_{H^{r-\epsilon}}),
\]
with \(o(1)\) independent of the cutoff widths. Using the same commutation at \(m=0\), (11) on \(\chi d_j\) and the lower order of \(B^+L^+\), we can absorb the top norm. We obtain for all sufficiently large \(j\), uniformly in the widths,
\[
              \|\chi d_j\|_{H^r}\le
                         C h^{-M}(1+\|\chi'd_j\|_{H^{r-\epsilon}}).      \tag{18}
\]

For completeness choose increasing cutoff disks within a fixed slightly larger one, with successive gaps comparable to \(2^{-n}\) and the indicated derivative bounds. Let \(N_n\) be one plus the \(H^r\) norm after cutoff at step \(n\). Interpolation between \(H^{-2}\) (uniform by total variation and Sobolev embedding) and \(H^r\) gives
\[
            \log N_n\le C(n+1)+\theta\log N_{n+1},
             \qquad \theta=1-\epsilon/(r+2)<1 .
\]
For each fixed \(j\), smoothness of its data bounds the last logarithm by \(C_j+C(n+1)\). Iterate to infinity first for that \(j\), proving a uniform initial bound. Compactness on smaller disks and the weak limit give the claimed convergence. For smooth row bounds use every integer order on the same neighborhood. In (11) one can keep its test disk fixed for the initial order and use smaller disks centered at any point of its interior for later orders, taking finite covers of one fixed compact subdisk. This proves the regularity claims.

Finally if actual competing walls converge to \(\Gamma\) in Hausdorff distance and enclose \(H\), the normal segment at \(b\) from depth \(t/2\) to a fixed small exterior offset starts in the material and ends in its exterior for large \(j\). Indeed connect the deeper endpoint to \(H\) in the inner parallel and connect the other to infinity outside a small outer parallel. The last crossing gives a wall point tending to \(b\) with the outer side in the unbounded common fluid, since the segment to the outer offset stays outside \(\bar H\). Equivalently in strict nesting the whole competitor exterior is the common exterior. Thus the zero patch inference is valid. The hypotheses used no rigidity, symmetry or topology of the inner solids beyond the stated experiment. The argument controls the fine spatial structure only when (2) and the one-row regularity are available.
