# NDT28. Why even the absolute bank phase does not by itself give overlap

This countertest concerns **terminal equations only**. There is no claim of a true scattering field, a marked analytic high curve, an entire correspondence with Green-count laws, or even a pair of physical real ovals. It addresses the missing inference from the strengthened phase and the marginal bank law to simultaneous large markers at two neighboring vertices.

Let $\ell=1/\log(n+3)$ and $\Phi(z)=\ell/z$. Use the holomorphic edge $x=\Phi(z),\ y=\Phi(-z)=-x$. Its radial marks are $\pm i x$. A Brownian disk parameter, started at $z=\ell/x_*$ with fixed $x_*\ne0$, reaches the unit circle with density $1+O(\ell)$ relative to arclength. The two coordinates reach their circles at the same time with opposite angles. All holomorphic martingale relations on the disk for the two angular variables hold, and the edge separation is $2\ell$.

For $\sigma=\pm1$ define analytic functions
\[
 f_{\sigma,n}(z)=z^{2n+1}\exp\left\{-4n
   \int_{\sigma\sin t<0}\frac{e^{it}+z^2}{e^{it}-z^2}
                                \frac{dt}{2\pi}\right\},
\]
where $n$ is integral and the integration is over one turn. The real part of the integral is the Poisson extension of the indicated semicircle's characteristic function at $z^2$. Thus the two functions have modulus at most 1, are $\le e^{-n/2}$ on $|z|\le C\ell$ for fixed $C$ and large $n$, and are interchanged by coefficient reflection. On $z=e^{i\theta}$ away from four angles, the sign $\sigma=\operatorname{sgn}(\sin 2\theta)$ has modulus one and the opposite has modulus $e^{-4n}$. Both functions are odd, so
\[
                 f_{\sigma,n}(-z)=-i e^{-i\pi/2}f_{\sigma,n}(z).
\]
This is the unsquared terminal spin equation of NOR26-order. Normalize the squared anchors by
\[
                   C_\sigma(x)^2=e^{2n}z f_{\sigma,n}(z)^2.
\]
The edge therefore has opposite squared anchors and the **same** maximizing sign at both vertices. Coefficient reflection holds for the squares also. No scalar zero or common profile defining the anchors is presumed.

Fix $0<c<1$. Declare a high marker at a vertex precisely when the real part of its disk parameter exceeds $c$. This event has limiting probability $\arccos(c)/\pi$ at either end, and these events are disjoint. Each is symmetric between the two maximizing signs. On the positive-angle part $0<\theta<\arccos c$, let $T(\theta)$ be the quantile at $\theta/\arccos c$ of the probability density $1/(2a_0\cosh(\pi t/(2a_0)))$, $a_0=2/k$. Use the even reflection on negative angles. One may clip the values of $T$ to $[-\log n,\log n]$ without changing the limiting law. For the dominant sign put
\[
              a^{(0)}=nT(\theta)-2\sigma i n/k.
\]
There is a measurable choice $a=a^{(0)}+O(\log n)$ satisfying **exactly**
\[
                  (a-x)e^{\sigma ik(a+x)}=C_\sigma(x)^2.
\]
Indeed write the bounded unit phase as $\exp(i\varphi)=C_\sigma(x)^2 e^{-2n}$. Take the principal logarithm of $a-x$ in the indicated half-plane. Solve
\[
   \sigma ik(a-a^{(0)}) =
       i\{\varphi+2\pi m-\sigma k n T(\theta)\}
                             -\log(a-x)-\sigma ik x.
\]
Choose an integer $m$ so the braces have absolute value $\le\pi$. After division by $\sigma ik$, the right side maps a sufficiently large closed radius-$C\log n$ displacement disk into itself and has Lipschitz constant $O(1/n)$. The fixed point gives the label. For negative angles use conjugation of the corresponding positive-angle construction. This also gives $k|\Im a|/2=n-\frac12\log|a|+o(1)$ uniformly. Under either marginal high event the scaled label law converges to the two banks of NHJ27-lines, each of mass $1/2$, including the correct real weights.

Consequently one must use additional facts about the physical high curve or the common continuation to obtain overlap. The label assignment here is merely measurable and can jump by a phase period. It does **not** implement analytic continuation of a physical high label, or the independent later Green thresholds of NDT28-transfer. In particular the construction is not a counterexample to strict nesting.
