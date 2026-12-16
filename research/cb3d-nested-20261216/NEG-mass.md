# NEG. Suppression of the whole near-diagonal root mass at the null-series maximum

This is a partial estimate on the single-puncture alternative NRS-9. Assume that alternative and a hypothetical distinct pair, retaining the true unit axial plane. Use N119 and the exact three-dimensional spherical series of R2243. Write
\[
 X=y/t,\qquad Y=1/(ty),\qquad a=1/Y,\quad b=1/X,\qquad
 t^2=(XY)^{-1},\quad y^2=X/Y.
\]
Thus for given nonzero \(X,Y\) there are two radial determinations related by \((t,y)\mapsto(-t,-y)\). Real physical points have \(Y=\bar X\) and \(t>0\). In these coordinates \(z=(a+b)/2\).

Let \(D\) be the reduced union of selected closed common curves, for instance those carrying the two true complete walls. Count the intersections over \(X\) with vertical multiplicity on \(D\), retaining distinct radial determinations. Put \(A(X)=\sum c_n X^n\) where \(c_n=a_n C_n,\ C_n=4^{-n}\binom{2n}{n}\), as in R2243. The notation \(A(X)\) in this note refers to the null series, not the material. Let \(L(r)=\log\max(e,\max_{|X|=r}|A(X)|)\).

## NEG-01. A Jensen bound on the full two-sheet annulus

Take **any** circle maximum \(|X|=r,\ |A(X)|=e^{L(r)}\) for sufficiently large \(r\), and put \(N=\lfloor L(r)/(4\log r)\rfloor\). Then
\[
 \sum_{\substack{D\ \text{over }X\\ r/2\le |Y|<r}}
                  \log(r/|Y|)\ \le\ C N^{-1/4}\log(2N).                  \tag{1}
\]
The same assertion holds at maxima of the coefficient-reflected series. In the unresolved growth case the bound is smaller than every fixed negative power of \(r\).

In fact \(L(r)\) grows faster than every fixed power there. N119 gives this off a set of finite length in \(\log r\), by its estimate for \(M(r)\) and the unbounded limiting slope of \(G\). Monotonicity of \(L\) gives the assertion at every sufficiently large radius by taking a previous good point within one logarithmic unit.

### A uniform two-end expansion

For \(\zeta=Y/X,\ |\zeta|=1,\ \zeta\ne1\) write
\[
 K_n(\zeta)=\sum_{j=0}^n \frac{C_j C_{n-j}}{C_n}\zeta^j,\qquad
 D_0(\zeta)=(1-\zeta)^{-1/2},
\]
with the square root determined from the unit disk. Then for \(n\ge1\)
\[
 K_n(\zeta)=D_0(\zeta)+\zeta^nD_0(\zeta^{-1})+E_n(\zeta),\qquad
 |E_n(\zeta)|\le \frac{C}{(2n-1)|1-\zeta|^{3/2}}.                        \tag{2}
\]
Indeed \(C_n K_n\) is the \(n\)-th Taylor coefficient of
\((1-w)^{-1/2}(1-\zeta w)^{-1/2}\). Deform the coefficient circle to the two disjoint radial cuts starting at \(1,\zeta^{-1}\). Their contributions are
\[
 \frac1\pi\int_1^\infty \frac{u^{-n-1}(1-\zeta u)^{-1/2}}{\sqrt{u-1}}\,du
 +\frac{\zeta^n}\pi\int_1^\infty
       \frac{u^{-n-1}(1-\zeta^{-1}u)^{-1/2}}{\sqrt{u-1}}\,du .
\]
The large circle vanishes and the endpoint singularities are integrable. With the variable square-root factor removed the integral including \(1/\pi\) is \(C_n\); its first moment in \(u-1\) is \(C_{n-1}-C_n=C_n/(2n-1)\) by the beta integral. Since \(|1-\zeta u|\ge|1-\zeta|\) for \(u\ge1\), replacing the variable factors by their endpoint values gives (2). On the smaller disk \(|\zeta|\le1/2\) one instead has
\[
                 K_n(\zeta)=D_0(\zeta)+O((n+1)^{-1}).                 \tag{3}
\]
For \(j\le n/2\), \(C_{n-j}/C_n=1+O(j/n)\) by the product of the consecutive ratios. The remaining geometric tail gives (3), using \(C_j C_{n-j}/C_n\le1\).

### Comparing the two outer means

Along \(|\zeta|=1\) set
\[
 B(\zeta)=\frac{A(X\zeta)}{A(X)},\qquad
 \chi(\zeta)=\frac{D_0(\zeta^{-1})}{D_0(\zeta)}
             =-i e^{i\theta/2}\quad(\zeta=e^{i\theta},\ 0<\theta<2\pi).
\]
Then \(\|B\|_{H^\infty(\mathbb D)}\le1\). Its Taylor polynomial through \(N-1\) has disk norm \(O(e^{-L/2})\), since the \(c_n\) are bounded and \(N\log r\le L/4\). Write \(B_0\) for \(B\) after removing this polynomial, divided by \(1+C e^{-L/2}\) so that \(\|B_0\|_\infty\le1\); then \(\|B-B_0\|_\infty\le C'e^{-L/2}\).

For either determination the actual equation for \(tU_+\) is
\[
 F_t(\zeta)=\sum_{n\ge0} c_n X^n K_n(\zeta)Z_n(kt)
               +t\exp(ik(1/X+1/Y)/2),
\quad
 Z_n(q)=e^{iq}\sum_{j=0}^n\frac{2^j(n)_j}{(2n)_j}\frac{(-iq)^j}{j!}.
\]
Here the factorials in the ratio are falling and \(Z_0=e^{iq}\). Along either circle \(|\zeta|=1,1/2\), \(|kt|=O(r^{-1})\), and \(Z_n(kt)=1+O(1/n)\) for \(n\ge1\). For the latter estimate the multiplier on the \(j\)-th exponential coefficient is \(\prod_{h=0}^{j-1}(1-h/(2n-h))\) in \(0\le j\le n\); its difference from 1 is bounded by \(C j^2/n\). The same bound holds after putting the multiplier equal to zero when \(j>n\). Sum against \(|kt|^j/j!\).

By (2), the error in replacing \(K_n Z_n\) by the two leading terms of (2) is bounded by \(C/(n|1-\zeta|^{3/2})\) for \(n\ge1\). The normalized coefficients \(c_n X^n/A(X)\) have squared sum at most 1, so the contribution of \(n\ge N\) to this error is at most \(C N^{-1/2}|1-\zeta|^{-3/2}\). The lower indices and the plane cost \(O(e^{-L/2})\) after normalization, allowing a polynomial factor in \(N\) in the low-index estimate since \(\log N=o(L)\). This uses the elementary bound \(|K_n|\le n+1\) there. Consequently, for either determination,
\[
 \left|\frac{F_t(\zeta)}{A(X)D_0(\zeta)}
                       -1-\chi(\zeta)B_0(\zeta)\right|
       \le \frac{C}{\sqrt N |1-\zeta|} \qquad (|\zeta|=1,\ \zeta\ne1).  \tag{4}
\]
On \(|\zeta|=1/2\) the corresponding estimate by (3) is
\[
                  F_t(\zeta)/A(X)=D_0(\zeta)+O(N^{-1/2}).             \tag{5}
\]

Let brackets denote normalized angular mean. Uniformly for \(0<\lambda<1\),
\[
 \left|\left\langle\log|1+\lambda\chi B_0|\right\rangle\right|
      \le C N^{-1/2}.
\]
Indeed \(B_0^j\) has no Fourier degrees below \(jN\), and the norm of its coefficient sequence is at most one. For even \(j\), \(\langle\chi^j B_0^j\rangle=0\). For odd \(j\), the mean against frequency \(n\ge jN\) is bounded by \(C/(n+j/2)\); hence
\(|\langle\chi^j B_0^j\rangle|\le C(jN)^{-1/2}\) by Cauchy–Schwarz. Sum the convergent logarithmic expansion for \(\lambda<1\).

For \(|w|\le1\), \(|1+w|\le\lambda^{-1/2}|1+\lambda w|\) since the difference of the relevant squares is \((1-\lambda)(1-\lambda |w|^2)\). Use (4) with \(\lambda=1-N^{-1/4}\) and \(|1+\lambda\chi B_0|\ge1-\lambda\). The extra logarithmic error in the upper estimate is bounded in mean by
\[
 \left\langle\log\left(1+\frac{C N^{-1/4}}{|1-\zeta|}\right)\right\rangle
              \le C' N^{-1/4}\log(2N)
\]
by elementary integration near the endpoint. Also \(\langle\log|D_0|\rangle=0\).

The product \(\mathcal F(\zeta)=F_t(\zeta)F_{-t}(\zeta)/A(X)^2\) is single-valued holomorphic on the punctured \(\zeta\)-plane. Its outer log mean is at most \(C N^{-1/4}\log(2N)\) by the preceding calculation, and its inner log mean on \(|\zeta|=1/2\) is \(O(N^{-1/2})\) by (5). Its winding about zero there is zero, by uniform comparison with \(1/(1-\zeta)\). Annular Jensen, starting at the inner circle with this zero winding, bounds the sum of \(\log(1/|\zeta|)\) over all zeros in the annulus by the difference of these two means. Boundary zeros on \(|\zeta|=1\) cost zero and the logarithmic integrals are well-defined. Every reduced joint branch contributes at least its vertical intersection multiplicity, by local divisibility of \(F_t\) on its determination. This proves (1). The reflected series uses the reflected radial multiplier and the opposite plane, with the same proof.

## NEG-02. The real-wall mass and the common maximum dichotomy

For \(\pi(X,Y,t)=X\) define the **full** quantity on the selected curves
\[
          H(X)=\sum_{\pi^{-1}(X)\cap D}\log^+(|X|/|Y|).                \tag{6}
\]
At a maximum of \(A\), let \(m_*(X)\) count the roots with \(|Y|\le r/2\), with vertical multiplicities on both determinations. At the normal radii of N119,
\[
 H(X)= m_*(X)\{\log(2rL(r)/k)+o(1)\}
                       +O(N^{-1/4}\log(2N)).                           \tag{7}
\]
The statement with \(m_*(X)=0\) holds at every large radius. At normal radii all the \(m_*(X)\) points have
\[
             a=1/Y=-2iL(r)/k+o(L(r))
\]
uniformly at those maxima. The sign reverses at maxima of \(A^\#\). Indeed \(|Y|\le r/2\) gives \(|y|\ge\sqrt2\), so N119 bounds \(|a|\le (2/k+o(1))L\) and gives the matching imaginary extreme at every such point. For the other terms use (1). In particular there is no unaccounted contribution of numerous individual roots just inside the equal-modulus circle.

When the selected union includes both true signed meridian walls,
\[
 \frac1{2\pi}\int_0^{2\pi} H(re^{i\alpha})\,d\alpha \ \ge\
 \begin{cases}
   4\log r-O(1),& o\in A,\\
   3\log r-O(1),& o\in\Gamma_A .
 \end{cases}                                                       \tag{8}
\]
Here \(o\) is the sole missing point from NRS-9. It lies in \(\bar A\), and \(A\) in that alternative meets the axis. The puncture-on-wall case is not silently removed.

### Proof of the real mass estimate

The curves in reciprocal coordinates cannot have a sequence with \(X,Y\) both bounded and at least one tending to zero. Indeed \(|t|=|XY|^{-1/2}\to\infty\); if the angular variable stays in a compact annulus this contradicts the compact-angle bound of R2243. If it escapes an annulus, the uniform \(o(W)\) estimate there says \(|t|/\max(|y|,|y|^{-1})\to0\), whereas this quotient is \(1/\max(|X|,|Y|)\). The two-sheet covering is proper over compact subsets of \((\mathbb C^*)^2\). No constant-\(X\) component can occur, since varying a free \(Y\) to zero along such a component would give the forbidden escape. Thus (6) is a finite sum over the contributing points locally with bounded projection multiplicities. It is identically zero near \(X=0\).

On the normalization the function \(\log^+|X/Y|\) is subharmonic. Over a compact \(X\) set its support is confined to a compact subset of the normalization by the preceding paragraph. Consequently \(H\) is continuous subharmonic by local trace under a finite mapping, counting multiplicities, and
\[
            \Delta H=\pi_*\Delta\log^+|X/Y|.                          \tag{9}
\]
For the local trace one may isolate the finitely many points on and inside the radius cutoff by small finite projection charts. All remaining terms vanish locally. Formula (9) follows by testing on a base disk, pulling the test function back to the normalization and applying integration by parts. This works also at critical points since the Laplacian is conformally invariant as an area density.

On the regular part of the set \(|X|=|Y|\) the surface measure on the right of (9) before projection is \(|d\arg(X/Y)|\). This follows by the local coordinate \(\log(X/Y)\) and the one-dimensional distributional second derivative of the positive part. Where \(X/Y\) is constant the corresponding contribution is zero. Along a real signed wall, \(Y=\bar X\), so the contribution equals \(2|d\arg X|\). The signed meridian uses both sides of the real axis; rotation symmetry, smooth embeddedness and connectedness give the signed Jordan curve through the two axis poles. Every physical point off the puncture has real-analytic ambient Helmholtz fields by NRS-9. The smooth real wall arc lies in the reduced simultaneous analytic set by local decomposition, including across any isolated pressure zeros. Isolated complex singularities, projection branch points and critical points of the above local coordinate cost no real arc length. One only needs the regular open pieces of the wall to get the stated lower bounds. The two walls are disjoint, so their regular arcs contribute additively even if their complexifications lie in one irreducible component.

In the signed physical plane, \(X=e^{i\theta}/t\) on real points for the appropriate signed polar angle. On any full wall enclosing \(o\), the angular total variation is at least \(2\pi\) by the winding number. Since the outer wall encloses \(o\), it supplies \(4\pi\) of measure supported in a bounded region of the \(X\)-plane, and the inner wall does likewise when \(o\in A\). If \(o\in\Gamma_A\), puncturing that smooth signed Jordan curve gives an open arc with opposite limiting polar directions, hence angular variation at least \(\pi\). The contribution to \(\int\log^+|X|\,|d\arg X|\) is finite even at the puncture: signed arclength \(s\) from this point gives \(t\asymp|s|\), and the derivative of the polar angle is bounded by smoothness since the linear term cancels from the numerator of the angular derivative. Thus the inner wall supplies at least \(2\pi\) with finite logarithmic moment. Finally apply the radial Jensen formula to the continuous subharmonic \(H\), using \(H(0)=0\) and the nonnegative kernel \(\log^+(r/|X|)\) on these contributions in (9). This proves (8).

## NEG-03. Phase separation of extreme roots and suppression of the reflected series

Fix \(0<\alpha<1/2\), \(s=\log r\), \(\nu=(d/ds)_+L(e^s)\), \(J=L(r)^\alpha\). In addition to the exceptions in N119 omit a set of finite length in \(s\) depending on \(\alpha\). At any maximum \(|A(X)|=e^{L(r)}\), the following statements hold for the extreme common points in NEG-02.

* With \(a=1/Y\), any two distinct extreme points over \(X\), counting both radial determinations, satisfy
\[
           a_1-a_2=2\pi n/k+o(1),\qquad n\in\mathbb Z\setminus\{0\}.  \tag{10}
\]
  They are simple in the \(X\) projection. There are \(o(L(r))\) such points.
* Through each such point \(a_0\), a single analytic branch of the joint curve continues throughout \(|u|\le J/4\) above \(X_u=Xe^{u/\nu}\), with
\[
           a(u)=a_0+2u/(ik)+o(1)                                      \tag{11}
\]
  uniformly on this disk.
* If even one such point exists, then for constants \(c,C>0\),
\[
              |A^\#(X)|\le C\exp\{L(r)-c L(r)^\alpha\}.               \tag{12}
\]
  The reflected version reverses the sign in (11) and exchanges the series. In particular the two-wall mass in (6) is superalgebraically small at a maximum where the other series does not have this deep a relative deficit.

### Normal scales of the null series

Write \(L=L(r)\) and view \(L(e^s)\) as a convex function of \(s\) by the three-circles theorem. At large \(s\),
\[
 \nu\ge L/(2s),\qquad \nu\le L^2,\qquad
 L(r e^{v/\nu})=L+v+o(1)\quad(|v|\le J).                               \tag{13}
\]
The lower bound follows by a fixed secant and the upper bound holds off a set of finite length by integrating \(\nu/L^2\). For the last assertion take \(\alpha<\alpha_1<\alpha_2<1/2\). Since \(s=O(\log L)\), we have \(J\le \nu^{\alpha_1}\) eventually. Divide each slope band \([2^j,2^{j+1})\) into \(O(2^{j\alpha_2})\) equal parts of width at most \(2^{j(1-\alpha_2)}\). Exclude intervals of radius \(4\cdot 2^{-j(1-\alpha_1)}\) around the finite endpoints of each nonempty preimage interval in \(s\). Their total length is finite since \(\alpha_1+\alpha_2<1\). At remaining points the relative slope variation over the indicated distance is \(O(2^{-j\alpha_2})\), which after integration gives absolute error \(o(1)\).

Consequently \(e^{-u} A(X_u)/A(X)\) has modulus at most \(1+o(1)\) for \(|u|\le J\), and equals one at zero. Applying Schwarz–Pick after dividing by this bound on the rescaled unit disk gives convergence to 1 uniformly on \(|u|\le J/2\). In particular
\[
                    A(X_u)=A(X)e^u(1+o(1)).                           \tag{14}
\]

### The first equation gives a simple analytic branch

Consider the disk \(\mathcal A\) about \(-2iL/k\) of radius \(L/k\). Uniformly on that disk for \(|u|\le J/2\), the scattered multiplier sum of the first entry, for either local determination, is
\[
          S_+(X_u,a)=A(X_u)(1+o(1)).                                 \tag{15}
\]
Indeed \(|t|^2=|a/X_u|=O(L/r)\), \(|\zeta|=|1/(aX_u)|=O(1/(rL))\). Apply the high-degree multiplier bound of N119 with cutoff \(N_0=\lfloor L/(4s)\rfloor\). It is uniform here since \(|kt|^2/N_0=O(s/r)\), and the angular multiplier differs from 1 in norm by \(O(1/(rL))\). The low terms cost at most \(\exp(L/3+O(\sqrt{L/r}))\) by bounded coefficients, while (13)–(14) give disk supremum at \(|X_u|\) within a \(1+o(1)\) factor of \(|A(X_u)|\). The error in (15) is holomorphic in \(a\) on the disk for either fixed choice of the square root, as is a logarithm of the normalized sum close to zero. Its derivative is \(o(1/L)\) on any fixed smaller concentric disk.

At \(u=0\) write \(t=\varepsilon\sqrt{a/X}\), \(\varepsilon=\pm1\), with the square root fixed on the disk. Every extreme root is in its middle half by N119. The actual first equation is
\[
   e^{ik(a+1/X)/2}=-\varepsilon\sqrt{X/a}\,A(X)(1+o(1)).
\]
Taking consistent analytic logarithms of the square roots and the small error, and allowing both signs, subtraction at two roots gives
\[
       (ik/2)(a_1-a_2)=-\tfrac12\log(a_1/a_2)+i\pi n+o(1).
\]
The log difference is \(o(1)\) since both \(a_j=-2iL/k+o(L)\). The parity of \(n\) distinguishes the two determinations. If \(n=0\) the two errors use the same branch and their difference, together with the logarithmic term, is bounded by \(O(1/L)|a_1-a_2|\) by the derivative estimate. Thus the roots coincide. The same derivative bound gives simplicity of the first zero equation in \(a\), and hence of each joint curve there. The separation (10) and the extent \(o(L)\) along the real axis give the count.

For \(X_u\) continue the same logarithm choice from one extreme point \(a_0\). Subtract the equation there from the new one. For \(a=a_0+2u/(ik)+v\), \(|v|\le1\), the resulting equation is \((ik/2)v=o(1)\) uniformly, by (14)–(15), \(|u|/\nu=o(1)\), \(|a-a_0|/L=o(1)\) and the small change in \(1/X_u\). Rouché on \(|v|=1\) gives a unique simple zero, depending holomorphically on \(u\), with \(v=o(1)\). At the initial point the first zero set is smooth and its germ is a common component. Thus the reflected equation holds along the whole continued graph by the identity theorem. This proves (11) without selecting a maximal root through any crossing.

### Lower-frequency suppression and a contraction for the other entry

Let \(B=A^\#\). Take the branch just found, and evaluate along \(u=-v\) for \(0\le v\le J/4\). Write \(X_v'=Xe^{-v/\nu}\) and \(B_H\) for the terms of degree \(n\ge\nu/2\) in \(B\). At radius \(r e^{-J/\nu}\) the full disk supremum is \(\le e^{L-J+o(1)}\). Consequently each of the lower terms at radius \(r\) has size \(\le e^{L-J/2+o(1)}\) by Cauchy. Their sum remains \(\le e^{L-J/2+O(\log L)}\) using (13). The same lower-band sum after the two frozen multipliers is \(\le e^{L-c_0J}\) uniformly on the chosen segment for some fixed \(c_0>1/4\). In detail, below \(N_0\) use the crude estimate as for (15); between \(N_0\) and \(\nu/2\) the individual multipliers are uniformly bounded by the high-degree estimates already used. Empty ranges are omitted.

Set
\[
           B_*=\sup_{v\ge0} e^{-L+v/4}|B_H(X_v')|.
\]
For \(J/4\le v\le J\), (13) and the lower-band bound give \(O(e^{-c_1 J})\) in this norm for some \(c_1>0\). For \(v\ge J\), at radius \(r e^{-J/\nu}\) the disk supremum of \(B_H\) is at most \(C(1+\nu)e^{L-J+o(1)}\) by subtracting the Taylor polynomial there. Its zero of order at least \(\nu/2\) supplies the additional decay \(e^{-(v-J)/2}\) on the remaining inward ray. This proves the same bound there.

For \(0\le v\le J/4\), evaluate the reflected scattered expression using the angular parameter \(\zeta=1/(a(-v)X_v')\) and the radial argument \(q=-kt\) on the chosen determination. We claim that the error in replacing the two frozen multipliers on \(B_H\) by the identity is bounded after multiplication by \(e^{-L+v/4}\) by
\[
                        o(1)B_*+O(e^{-c_2J}).                         \tag{16}
\]
For clarity, a frozen inverse-degree operator \((n-d)^{-1}\), \(d\le\nu/8\), is represented on this ray by the integral
\[
                \int_0^\infty e^{d w}B_H(X_{v+\nu w}')\,dw .
\]
In the norm defining \(B_*\) its cost is at most \(1/(\nu/4-d)\). Thus truncate the angular sum after \(j=\lfloor\nu/16\rfloor\) and use the products
\(\prod_{h=0}^{j-1}(1+(2n-2h-1)^{-1})\).
Their norm on this ray is bounded by \(e^{Cj/\nu}\), and the nonconstant angular part costs \(O(|\zeta|)\). Truncate the radial Taylor expansion at the even terms through the same index, using the factors \((2n-2h+1)^{-1}\) in N119. Its nonconstant terms cost at most
\(\exp(C|q|^2/\nu)-1=o(1)\) by (13). These are estimates at fixed parameters on the entire inward ray, so their composition gives the first term in (16) when the parameters are frozen at the desired point.

For the remainders use instead the full disk norm at radius \(r\), in which \(B_H\) costs at most \(2e^L\). The angular tail has norm at most \(\sum_{j>\nu/16}(1+j)|\zeta|^j\), by the inverse-degree and cutoff estimate of N119. In the radial Taylor formula, the explicit terms from indices \(j>\nu/16\) on degrees \(n\ge4j\) cost at most
\(\sum (1+4j)(C|q|^2/j)^j/j!\).
The remaining errors on degrees \(n\ge\nu/2\) are bounded by
\(\sum_n 2e^{2n}(|q|/n)^{2\lfloor n/4\rfloor+1}\) as in N119. These bounds are exponentially small in \(\nu\) since \(|q|^2/\nu=o(1)\). The retained multipliers are uniformly bounded in this disk norm on these degrees by the same inverse-degree estimates. As \(J=o(\nu)\), all the tails after composition have the second bound in (16), even after the ray weight.

The full reflected scattered expression on the continued joint branch equals the negative of the reflected plane times \(t\). Its modulus is bounded by \(\exp(-L+o(L))\), since \(\Im a(-v)=-2L/k+o(L)\) uniformly. Combining this with the low terms, (16), and the earlier tail estimate in \(v\), gives
\[
                     B_*\le o(1)B_*+C e^{-c_3J}
\]
for some \(c_3>0\). This proves (12) after adding back the lower degrees at \(X\). The argument controls the genuine opposite determination through its corrected scattered sum. It would not apply to the extra illumination term of R998 without a bound on that term on this graph.

## NEG-F1. A two-oval analytic test for the remaining angular gap

This is only a test of the complex-curve growth and maximum-point estimates. No Helmholtz field or physical match is asserted. Put
\[
          g(w)=w e^{-e^w},\qquad g(X)g(Y)=c,
\]
for two distinct small positive constants \(c\). Use the following **specified** lift on each curve:
\[
       t=c^{-1/2}\exp(-(e^X+e^Y)/2),\qquad y=Xt .                     \tag{13}
\]
Indeed \(XY=c\exp(e^X+e^Y)\), so \(t^2=1/(XY)\), \(y/t=X\) and \(1/(ty)=Y\). The lift is symmetric under \(X,Y\) interchange, which sends \(y\) to \(1/y\), and \(t>0\) on \(Y=\bar X\). It has no finite coordinate-axis contact in the reciprocal plane. The two-dimensional torus of nonzero coordinates is being used only as a complex chart.

Since \(g(0)=0,\ g'(0)=e^{-1}\), each small level \(|g(X)|=\sqrt c\) gives a real analytic Jordan oval around zero in the inverse-function chart. The ovals are nested and symmetric under conjugation. On these ovals \(t=1/|X|\), so radial inversion gives two smooth nested signed meridians with ordinary axis caps. More explicitly \(X=\sqrt c\,e^{1+i\theta}+O(c)\) in the inverse chart with the same estimate after any fixed number of angular derivatives. They are small smooth perturbations of circles after constant dilation and their rotations give smooth boundaries. Neither ovals nor rotations are claimed to be nodal walls for the prescribed fields.

The component carrying each oval also has a large-escape path. Start at the point \(X=Y\) on the small positive axis with \(g(X)=\sqrt c\). Increase \(X\) on the real axis to a fixed small \(x_0>0\) where \(g\) is still increasing. Next go vertically to \(x_0+i\pi\), and then take \(X=R+i\pi,\ R\to+\infty\). The fixed vertical segment has a positive minimum of \(|g|\) and the final ray has \(|g(X)|=|X|e^{e^R}\). Thus for small \(c\), \(Y=g^{-1}(c/g(X))\) uses the same local inverse at zero all along this path. On the final ray
\[
 Y\sim \frac{ce}{X}e^{-e^R},\qquad
 |t|\sim(ce)^{-1/2}e^{e^R/2},\qquad |y|=|X|\,|t|.
\]
In particular the radial exponent on this path tends to one. For any sequence on the lifted curves with \(|y|\) tending to infinity, if \(|t|/|y|\) were bounded below by a positive constant, \(X=y/t\) would be bounded and \(Y=1/(ty)\to0\), contradicting the curve equation. The analogous bound holds as \(|y|\to0\). Also \(|t|\) is bounded over compact angular annuli by the same finite-axis argument. Along the final ray \(|y|\) is continuous and reaches all sufficiently large values, proving the full exponent-one alternative, not just a subsequential lower bound.

The test series
\[
          A_{\rm mod}(X)=\exp(\exp(2e^X))
\]
is real under coefficient reflection and attains its maximum modulus only at \(X=r\) on each large circle. Its logarithmic maximum is \(L_{\rm mod}(r)=\exp(2e^r)\). Over \(|X|=r\) the equation implies \(M(r)\le C(1+r e^{e^r})=o(L_{\rm mod}(r))\): if \(Y\) is small, use \(|g(Y)|\le C|Y|\), and otherwise \(1/|Y|\) is bounded. Yet at \(X=r\) there are no roots with \(|Y|\le r\). To see this, \(\Re(-e^Y)\le0\) when \(|\Im Y|\le\pi/2\), and otherwise \(\Re Y\le\sqrt{r^2-\pi^2/4}\le r-c_0/r\) for some \(c_0>0\). Thus
\[
 \sup_{|Y|\le r}|g(r)g(Y)|
       \le r^2\exp(-e^r+e^{r-c_0/r})\ \longrightarrow\ 0 .
\]
This model has the real-oval charges, superpolynomial \(M\), the upper scale comparison and vanishing Jensen mass at all the distinguished maxima of the model series. It shows why those conditions alone do not transfer the lower bound (8) to the maxima in (7). In particular the estimates leave the whole first alternative at a maximum, with no extreme roots there. This test does not satisfy or replace the full two Helmholtz equations (N5). Applying their constraints on other rays is a separate question.
