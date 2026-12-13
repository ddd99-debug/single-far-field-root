# A radial growth dichotomy at an axial puncture without a bound on the number of roots

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take any prescribed \(k,d\) and an attainable one-column datum. In coordinates about a real point \(o\), with the constant incident phase normalized to one, suppose the scattered germ at infinity is rotational about the \(d\)-axis through \(o\) and has single-valued real Helmholtz continuation on \(\mathbb R^3\setminus\{o\}\). These are assumptions on the one datum. Use \(d=e_3\) in these coordinates. Take
\[
 v=(i,0,1)/2,\qquad u=(-i,0,1)/2,\qquad
 \omega(y)=yv+u/y,\quad y\in\mathbb C^* .
\]
Then \(\omega^2=1\) and on \(|y|=1\) it parametrizes the real meridian. Use complex \(t\ne0\) for radius. Continue the total and its real-space conjugate separately in \((t,y)\) at the point \(t\omega(y)\), starting with real positive radius and the real meridian. Call any nonempty closed **purely one-dimensional** complex analytic subset of their simultaneous zero set in \((\mathbb C^*)^2\) a curve \(D\). Every point of this set must lie on a one-dimensional local complex branch. No isolated common zeros may be adjoined. One can use any irreducible curve component. There is such a curve for these data.

For each such curve define
\[
  T_D(W)=\sup\{|t|:(t,y)\in D,\ W^{-1}\le |y|\le W\},\qquad W\ge1 ,
\]
using zero on empty sets. The following alternative holds.

* If for even one curve \(T_D(W)=O(W^b)\) for some \(0\le b<1\), the body is a ball centred at \(o\) and is identified against **all** original competitors.
* Otherwise every curve satisfies
\[
           T_D(W)=o(W),\qquad
           \lim_{W\to\infty}\frac{\log T_D(W)}{\log W}=1 .             \tag{N1}
\]

No finite order hypothesis on the physical singularity, moment convergence, algebraicity of the wall or finite valence in either coordinate is imposed. The conclusion for one power saving is new relative to the finite-order or bounded-count hypotheses in the supporting results. It does not exclude (N1) and does not assert an isolated centre for general data.

## Proof

### Continuation and the curve

In the given coordinates write the centred FF4 projections as \(f_\ell\), extended as homogeneous harmonic polynomials. The expansion in Appendix I below gives
\[
 t\,s(t\omega)=\sum_{\ell\ge0} Z_\ell(kt)t^{-\ell}H_\ell(\omega),
\quad H_\ell=\frac{(2\ell-1)!!}{4\pi}(i/k)^\ell f_\ell,\quad
 Z_\ell(z)=e^{iz}\sum_{j=0}^\ell
               \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-iz)^j}{j!},
                                                                       \tag{N2}
\]
with falling factorials and the order-zero convention. Here the series has infinite convergence in inverse radius, even without a quantitative growth order. Indeed on every fixed positive real radius centred harmonic projection gives (N2) degree by degree by radial uniqueness from the end. As \(\ell\to\infty\), \(Z_\ell(z)\to1\) at fixed argument by dominated convergence. The projection norm of a smooth trace is bounded with at most polynomial growth. Taking arbitrarily small radii and using real polarization shows that \(\sup_K |H_\ell|^{1/\ell}\to0\) on every compact set \(K\) in complex space. Since \(|Z_\ell(z)|\le e^{2|z|}\), the assertion follows, also on the whole angular quadric, with the analogous reflected expansion. Appendix II supplies the uniform \(o(W)\) estimate on the hypersurface part of the full angular product.

The continued germ agrees with the actual exterior total, including up to every wall point different from \(o\) from the fluid side. Indeed the connected exterior remains connected after deletion of a point. The axial infinitesimal rotation of the total vanishes in the whole exterior by continuation. If this vector field were transverse on a wall patch, the zero trace would give zero conormal there and imply zero total by extension by zero and unique continuation. Thus the full compact wall is rotation invariant by tangency and the rotation flow. Its off-axis part gives a real arc in the meridian away from the origin. In meridian spatial coordinates the transformation to \((t,y)\) is locally invertible at real points off the origin, with a local choice of angle. Two holomorphic functions vanishing on this arc have a common curve by the locally finite analytic decomposition. Neither field is identically zero.

Every curve considered here is covered by the uniform estimate from Appendix II. At a point off the complex axis \(y=\pm1\), the complex rotation parameter through the meridian gives a local third independent coordinate, and the fields are invariant under this rotation. Thus the lifted curve times that coordinate lies in the hypersurface part. A curve contained over an axial value cannot occur since for fixed \(y\) the two fields cannot vanish for arbitrarily large radius. For example the stripped scattered factors \(t e^{\mp ikt}s_\pm\) are bounded for \(|t|\ge1\) at bounded angular argument by (N2) after removing the exponentials, since \(t^{-\ell}\) times the finite polynomial then costs at most \(e^k\) in absolute coefficient sum. The product of the two planes is one. This gives local boundedness of radii for bounded angles as well. Finally \(|\omega(y)|^2=(|y|^2+|y|^{-2})/2\), so the estimate yields \(T_D(W)=o(W)\).

### What one power saving implies for the opposite projection

Suppose \(T_D(W)=O(W^b)\), \(0\le b<1\). Make the biholomorphic coordinate change \(X=y/t\), retaining \(y\). For \((X,y)\) on the transformed pure curve,
\[
 \begin{cases}
 |y|^{1-b}\le C |X| & (|y|\ge1),\\
 |y|^{1+b}\le C |X| & (|y|\le1).
 \end{cases}                                                         \tag{N3}
\]
Define \(h(X)\) as the supremum of \(\log |y|\) over this fiber, with empty supremum \(-\infty\). It is subharmonic on the punctured plane. The local upper bound and upper semicontinuity follow from (N3) and closedness away from \(y=0\). A finite supremum is attained and the fiber is discrete, since an entire vertical curve is excluded by the upper bound. The biholomorphic transformation preserves pure dimension, so each maximizing point lies on a local analytic curve branch. Projection cannot be constant on it by discreteness. On a local branch through the maximum the mean inequality follows by normalizing the branch and using a power as the projection coordinate. Empty fibers pose no constraint. Thus infinitely many roots tending to zero require no summation. By (N3) we may extend by \(-\infty\) at zero and \(h\) is nontrivial. We have
\[
 h(X)\le \frac{\log|X|}{1+b}+O(1)\quad (X\to0),\qquad
 h(X)\le C_1\log |X|+O(1)\quad (X\to\infty).
\]
Consequently the circle maximum at radius \(r\to\infty\) is at least
\((1+b)^{-1}\log r-O(1)\) by convexity in \(\log r\), using secants from arbitrarily small radii.

We need a uniform lower estimate somewhere on each large scale. We give the details. For all sufficiently large \(R\) there exists \(r\in[R,2R]\) such that
\[
                      h(X)\ge \tfrac14\log R
                           \quad\text{on } |X|=r.                      \tag{N4}
\]
The Riesz measure \(\mu=\Delta h/(2\pi)\) has finite total mass, by Jensen's formula about any point of finite value and the logarithmic upper bound (a mass \(m\) in a fixed disk costs at least \(m\log r-O(1)\) in the large-radius circular mean). Take a disk of radius \(S\) about zero between \(R^2\) and \(2R^2\) and use the Riesz decomposition
\[
 h(X)=H(X)-\int_{|\zeta|<S}
       \log\left|\frac{S^2-\bar\zeta X}{S(X-\zeta)}\right|d\mu(\zeta),
\]
with \(H\) the harmonic majorant given by the boundary mean with Poisson kernel, choosing a regular radius for the decomposition. It is at most \(C_2\log R\) and at least \(h\). In particular, at a maximizing \(X_0\) with \(|X_0|=R\), \(H(X_0)\ge \frac12\log R-O(1)\). Harnack applied to \(C_2\log R+1-H\) shows \(H(X)=H(X_0)+o(1)\) uniformly for \(|X|\le2R\).

For \(|X|=r\) in the indicated range the difference between the integrand at \(X\) and at \(X_0\) is bounded above by
\[
        O(1/R)+\log^+\frac{R+|\zeta|}{|r-|\zeta||}.
\]
The last term has uniformly bounded average over \(R\le r\le2R\), by scaling and local integrability of the logarithm in one real variable. Thus at some radius the potential increases over its finite value at \(X_0\) by at most a fixed constant uniformly around the circle. This proves (N4).

### The spherical sum at the radial maximum of the null series

By rotation invariance \(H_\ell(\omega)=a_\ell P_\ell(\omega_3)\) on the unit quadric, where \(P_\ell\) is the Legendre polynomial normalized at one. This follows from the usual zonal harmonic on the real sphere and identity. Put
\[
 C_n=4^{-n}\binom{2n}{n},\qquad
 A(X)=\sum_{\ell\ge0} a_\ell C_\ell X^\ell,\quad
 L(R)=\log\max(e,\max_{|X|=R}|A(X)|).
\]
The entire series \(A\) contains all the harmonic coefficients since \(C_\ell\ne0\). The Legendre generating function factors as
\((1-y z)^{-1/2}(1-z/y)^{-1/2}\), so that
\[
 y^{-\ell}P_\ell((y+y^{-1})/2)
          =C_\ell M_\ell(y),\qquad
 M_\ell(y)=\sum_{j=0}^{\ell} C_j\frac{C_{\ell-j}}{C_\ell}y^{-2j}.
\]
In particular the equation of the first field on the curve reads
\[
 \sum_{\ell\ge0} a_\ell C_\ell X^\ell M_\ell(y) Z_\ell(k y/X)
       =-\frac yX \exp\left(\frac{ik(y^2+1)}{2X}\right).              \tag{N5}
\]

Suppose \(L\) is not bounded by any polynomial in \(R\). Take \(R\to\infty\) with \(L(R)\) larger than every fixed power along this sequence, and use (N4) to take \(r\in[R,2R]\). By monotonicity \(L=L(r)\) is still larger than every power of \(r\). Choose \(|X|=r\) with \(|A(X)|=e^L\). There is a root in (N5) with
\[
                        R^{1/4}\le |y|\le r^P                         \tag{N6}
\]
for some fixed \(P>1/(1-b)+1\), by attainment and (N3). The right side of (N5) has modulus \(\le\exp(o(L))\). We prove that the left side is \(A(X)+o(e^L)\), an impossibility.

Fix \(N=\lceil r^{4P+8}\rceil\). Contributions with \(\ell<N\) to either sum are \(\exp(o(L))\) in absolute upper bound. Indeed \(|a_\ell C_\ell|\) is bounded, \(C_j C_{\ell-j}/C_\ell\le1\) by the product of successive ratios, and \(|Z_\ell(k y/X)|\le e^{2k r^P}\). The remaining function
\[
                      f(\xi)=\sum_{\ell\ge N}a_\ell C_\ell \xi^\ell
\]
has supremum norm at most \(2e^L\) on \(|\xi|\le r\). Freeze \(y\) and the argument \(z=k y/X\) in the multipliers. We show that each multiplier differs from the identity by \(o(1)\) in this disk norm on the high degrees, independently of the uppermost degree. We can first work on polynomials and pass to the present entire series by uniform convergence.

Multiplication on degree \(\ell\ge n\) by \((\ell-c)^{-1}\) for \(c<n\) real has norm at most \(1/(n-c)\), by integrating \(f(t\xi)t^{-c-1}\) on \((0,1)\) and using the zero of order \(n\). For \(1\le j\le N\) the multiplier
\[
             C_j C_{\ell-j}/C_\ell
                 =C_j\prod_{a=0}^{j-1}
                           \left(1+\frac{1}{2(\ell-a)-1}\right)
\]
has norm at most the displayed product at \(\ell=N\), at most one. For \(j>N\) first cut off the degrees below \(j\), at cost at most \(1+j\) by Cauchy, and use the same estimate with \(n=j\). Therefore the operator norm of \(M_\ell(y)-1\) is bounded by \(\sum_{j\ge1}(1+j)|y|^{-2j}=o(1)\).

For the radial multiplier the Taylor expansion through degree \(2\lfloor N/4\rfloor\) is
\[
                    \sum_{a=0}^{\lfloor N/4\rfloor}
       \frac{z^{2a}}{2^a a!\prod_{h=1}^a(2\ell-2h+1)} .
\]
This follows from \(Z_\ell''-2\ell Z_\ell'/z+Z_\ell=0\) and \(Z_\ell(0)=1\) as in Appendix I. The nonconstant terms have total multiplier norm at most \(\exp(C|z|^2/N)-1=o(1)\). To bound the remainder on an **infinite** band, use instead the same Taylor formula through \(2\lfloor\ell/4\rfloor\) on individual degrees. All explicit extra terms in between are also summable in operator norm. More precisely the term with \(a>\lfloor N/4\rfloor\) acts only on \(\ell\ge4a\), whose cutoff costs at most \(1+4a\). On these degrees the inverse factors give total norm at most
\[
                 (1+4a)\frac{(C|z|^2/a)^a}{a!}.
\]
The sum is \(o(1)\) by the choice of \(N\). Finally on degree \(\ell\) the error beyond the longer Taylor polynomial is at most
\[
          2e^{2\ell}(|z|/\ell)^{2\lfloor\ell/4\rfloor+1}
\]
by Cauchy on radius \(\ell\), using \(|Z_\ell|\le e^{2\ell}\) there. These numbers sum to \(o(1)\) over \(\ell\ge N\), and projection to a single monomial has norm at most one. This proves the asserted radial estimate. Composing the two multipliers and evaluating at \(X\) gives the contradiction to (N5).

### Returning to the complete physical wall

We have \(L(r)\le C(1+r)^g\) for some finite \(g>1\). Using radius \(\ell^{1/g}\) in Cauchy's bound and \(C_\ell^{-1}\le 4^\ell\) gives
\[
                 |a_\ell|\le C_3^{\ell+1}\ell^{-\ell/g}\quad(\ell\ge1).
\]
Since \(|P_\ell|\le1\) on \([-1,1]\), (N2) and \((2\ell-1)!!\ge\ell!\) give the bound (*) of Appendix I at \(o\), for instance with \(\eta=1/g\). Its theorem gives the centred ball and the claimed unrestricted identification of that ball.

Finally \(\log T_D(e^s)\) is convex wherever \(s>0\) is sufficiently large. Pure dimension at every point is also needed for this projection. The fiber supremum of \(\log|t|\) over \(y\) is subharmonic on \(\mathbb C^*\) by the same argument as for \(h\), using local boundedness and absence of vertical fibers. Its circle maximum is finite and convex in \(\log|y|\), and taking the maximum on \([-s,s]\) just takes the larger of its two endpoint values. Hence the limiting quotient in (N1) exists, is at most one by the uniform estimate, and if less than one would give a power saving. This proves the alternative.

## Appendix I. The angular order theorem and its full dependencies

