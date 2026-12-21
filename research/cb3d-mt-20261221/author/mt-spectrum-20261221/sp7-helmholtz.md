# Anisotropic continuation and the exact radial Helmholtz factor in the projected norm

This note uses the real-ball complex-line and shifted-sector estimates (W6)–(W9) of **sp7-wedge.md**. The radial factor is exactly (K2) in **../mt-20261221/kelvin-01.md**, with its index \(n\) equal to the homogeneous degree. The test space, angular projection, transverse weight and radial cutoff are specified here independently.

## 1. Statement

Use coordinates \(X=(a,u,s)\), \(a=\rho\cos\phi,\ u=\rho\sin\phi,\ R=|X|\), and take either pair \((\Phi,\Psi)\) of (W1), in particular \(\Phi(R)=R^2/\log^\lambda(e+R)\), \(\Psi(R)=R^2/\log^{\lambda-1}(e+R)\), \(\lambda>1\). Fix \(\gamma>0\), including \(\gamma=1\). The measured region and weight are
\[
 \mathcal A=\{a<0,\ R\ge1\},\qquad
 w(X)=\exp\!\left[-\gamma\Phi(R)-\frac1{\sqrt\rho}
                                -\frac1{\sqrt{-\cos\phi}}\right].
                                                                  \tag{H1}
\]
On \(I=(\pi/2,3\pi/2)\) let \(\Pi\) be orthogonal projection in
\(L^2(I,e^{-2/\sqrt{-\cos\phi}}d\phi)\) onto the span of \(e^{im\phi}\), \(|m|\le2\). Let \(J=1-\Pi\), acting at each \(\rho,s\). For a function \(f\) on \(\mathcal A\) write
\[
                  \|f\|_w=\|w f\|_{L^2(\mathcal A,dX)},\qquad
                  \mathcal N(f)=\|J f\|_w.                       \tag{H2}
\]
Then \(J\) is a contraction in \(\|\cdot\|_w\). The angular measure and interval are fixed. For functions defined off the measured set as well, \(J\) commutes with positive dilation in the sense of the same angular operation at the dilated slice. A value of \(J f\) on an unmeasured slice is **not** controlled by (H2) without further argument.

Take any finite harmonic polynomial \(P=\sum_{n\ge0}P_n\) in \(\mathbb R^3\) with homogeneous terms of degree \(n\), satisfying
\[
             P(a,u,s)=-P(u,a,s),\qquad
        [e^{im\phi}]P(\rho,\phi,s)=0\quad(|m|\le2)
\]
on every **full** circle. All the \(P_n\) have the same parity and gap by scaling and degree comparison. The result holds equally for the other exchange sign. Define
\[
 \begin{split}
           \mathcal H_\kappa P(X)&=\sum_n P_n(X)S_n(\kappa/R),\\
              S_n(z)&=\sum_{j\ge0}\frac{z^{2j}}
                    {2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
 \end{split}                                                       \tag{H3}
\]
All the integer odd factors in the denominator are nonzero. The series is absolutely bounded by \(\exp(|z|^2/2)\).

**Theorem.** There are constants \(C,\kappa_0>0\), independent of the degree of \(P\), such that for \(|\kappa|\le\kappa_0\),
\[
 \begin{split}
       \mathcal N((\mathcal H_\kappa-1)P)&\le C|\kappa|^2\mathcal N(P),\\
 (1-C|\kappa|^2)\mathcal N(P)&\le\mathcal N(\mathcal H_\kappa P)
                              \le(1+C|\kappa|^2)\mathcal N(P),
                  \qquad C\kappa_0^2\le1/2 .                     \tag{H4}
 \end{split}
\]
In particular the measured norms are equivalent. For every multi-index \(\alpha\), every \(B\ge0\) and \(|\kappa|\le\kappa_0\),
\[
    \sup_{|X|\le B}|\partial^\alpha P(X)|
        \le C_\alpha e^{C\Psi(B+5)}\mathcal N(P)
        \le 2 C_\alpha e^{C\Psi(B+5)}\mathcal N(\mathcal H_\kappa P).
                                                                  \tag{H5}
\]
The estimates are for the original harmonic polynomial and the measured norm of the exact singular probe. They do not bound the singular probe through \(R=0\).

## 2. The near-axis estimate with an arbitrarily small loss in the axial exponent

Set \(N=\mathcal N(P)\). We first prove, for every \(\epsilon>0\),
\[
  |P(X)|+|Q(X)|\le C_\epsilon N
       \exp\big[(\gamma+\epsilon)\Phi(|s|)+C_\epsilon\Psi(\rho+5)\big],
       \quad Q=\Omega(\Omega^2+1)(\Omega^2+4)P .                   \tag{H6}
\]
The separation of \(|s|\) from \(\rho\) in this bound is essential.

The polynomial \(Q\) is harmonic with opposite parity, by the angular commutation and exchange rules in **sp7-wedge.md**. On the open part of \(\mathcal A\), it is the same fifth-order operator applied to \(J P\), in the sense of distributions, because the five discarded angular modes are killed on the open interval. No derivative of the angular weight enters this identity. As in (W5), testing with a unit-radius radial mean kernel in ordinary Lebesgue measure gives for \(a<-3\)
\[
   |Q(X)|\le C(1+\rho)^5
           \exp\!\left(\gamma\sup_{|Y-X|\le1}\Phi(|Y|)
                                     +C\sqrt{1+\rho}\right)N.     \tag{H7}
\]
Indeed on this ball \(Y_a<-2,\ |Y|>1\), and its transverse radius is in \([2,\rho+1]\). The two additional inverse weight exponents are bounded by \(1+\sqrt{(\rho+1)/2}\). Derivatives of the kernel with the angular vector field have cost \(C(1+\rho)^5\). Reflection gives (H7) also on \(u<-3\). In particular \(N=0\) forces \(Q=0\) and then \(P=0\) by the full-circle gap. Assume \(N>0\) below.

For fixed \(\epsilon>0\) the elementary radial inequality
\[
         \gamma\sup_{0\le v\le r+t}\Phi(v)
             \le(\gamma+\epsilon)\Phi(r)+C_\epsilon(1+\Phi(t)),
                         \qquad r,t\ge0,                          \tag{H8}
\]
holds for both weights. In the logarithmic case \(\Phi\) is eventually increasing, and
\(\Phi((1+\eta)r)\le(1+\eta)^2\Phi(r)\). The same inequality holds for the power case. Take \(\eta>0\) sufficiently small and split into \(t\le\eta r\) and \(t>\eta r\), using boundedness on the initial compact interval in the first case and \(r+t\le(1+\eta^{-1})t\) in the second.

For a target \(X_0=(a_0,u_0,s_0)\) set \(h=\rho_0+5\), \(\rho_0=\sqrt{a_0^2+u_0^2}\). Use the line \((a_0+z,u_0-z,s_0)\), \(z=x+i y\), and the balls of **sp7-wedge.md** §3 on \(|x|=h+|y|\). These balls are in \(a\le-4\) or \(u\le-4\), respectively. All their points and unit neighborhoods have transverse radius at most \(C_0(h+|y|)\) and norm at most \(|s_0|+C_0(h+|y|)\). Apply (W6) to \(Q\) and use (H7)–(H8). The complex polynomial
\[
           F(z)= e^{-(\gamma+\epsilon)\Phi(|s_0|)}
                                  Q(a_0+z,u_0-z,s_0)/N
\]
satisfies \(\log^+|F|\le C_\epsilon\Phi(h+|y|)\) on those sloping sides. In fact the polynomial factors, ball volume and extra \(C\sqrt{h+|y|}\) in the logarithm all fit this bound. The shifted-sector argument (W8)–(W9) now gives \(\log^+|F(0)|\le C_\epsilon\Psi(h)\). The inverse symbol of the fifth-order angular operator is
\[
          \frac{1}{im(1-m^2)(4-m^2)}\qquad (|m|\ge3),
\]
which is absolutely summable. As in (W10) the full-circle supremum of \(P\) is bounded by a constant times that of \(Q\), and the right side of (H6) is constant on that circle. This proves (H6) also on the axis by continuity.

Taking \(\epsilon=1\) gives the first bound of (H5) for the values. Use a differentiated smooth radial mean kernel for fixed derivatives. The all-order version (W11) also holds with \(N\) since its proof uses only the resulting real ball supremum estimates. For later use, on real arguments,
\[
                         |P_n(X)|\le C N (R/2)^n.                \tag{H9}
\]
Indeed apply (W6) on the ball of radius four centered at zero, using the just proved bound there, and Cauchy's estimate on \(|\zeta|=2\) along each real unit direction.

## 3. Dilations on the measured exterior, including the thin axial region

For \(0<t\le1\) and \(j\ge1\), we claim
\[
 \left\|\mathbf 1_{\{tR\ge1\}}\,R^{-2j} J[P(t\,\cdot\,)]\right\|_w
                            \le C t^{2j-1/2}N .                  \tag{H10}
\]
The indicator and all additional cutoffs used here depend only on \(\rho,s\) and thus commute with \(J\).

We use the radial gain, for some \(c_0>0,\ R_0\ge2\),
\[
            \gamma(\Phi(R)-\Phi(tR))\ge c_0(1-t)\Phi(R)
                           \quad(R\ge R_0,\ tR\ge1).              \tag{H11}
\]
Indeed \(\Phi(v)/v\) is eventually increasing for both weights. If \(tR\) is in that final range, \(\Phi(tR)\le t\Phi(R)\). Otherwise \(\Phi(tR)\) is bounded independently, and one takes \(R_0\) large enough to ensure \(\Phi(tR)\le\Phi(R)/2\) in this case.

Fix \(\eta=c_0/2>0\). First restrict to
\[
                   (t\rho)^{-1/2}\le \eta\Phi(R).
\]
Since the angular weight is unchanged, there is a uniform bound
\[
       \frac{w(X)}{w(tX)}
       =\exp\!\left[-\gamma(\Phi(R)-\Phi(tR))
                              +(1-\sqrt t)(t\rho)^{-1/2}\right]
       \le C t .                                                  \tag{H12}
\]
For \(R\ge R_0\) the exponent is at most \(-c_0(1-t)\Phi(R)/2\). This gives the desired bound at \(t\ge1/2\), and at \(t<1/2\) use \(R\ge1/t\) and \(e^{-c_0\Phi(R)/4}\le C/R\). For \(R\le R_0\) use the bounded exponent on the restricted set and \(t\ge1/R_0\). Changing variables to \(tX\) now gives (H10) on this part: the volume norm costs \(t^{-3/2}\), the radial power gains \(t^{2j}\) and (H12) gains \(C t\). The new points are in the measured region and \(J[P(t\,\cdot\,)](X)=(JP)(tX)\).

On the remaining set
\[
                   (t\rho)^{-1/2}>\eta\Phi(R),\qquad tR\ge1,
\]
the ratio in (H12) can be unbounded. Instead \(t\rho\) is bounded by a fixed constant, since \(\Phi(R)\) is bounded below positively for \(R\ge1\). The near-axis bound (H6) gives
\[
        |P(tX)|\le C_\epsilon N\,\exp((\gamma+\epsilon)\Phi(tR)).
\]
Here \(\Phi(t|s|)\le\Phi(tR)+C\) by eventual monotonicity. Choose \(\epsilon>0\) small depending on \(c_0,\eta\). At \(R\ge R_0\) and \(t\le1/2\), (H11) absorbs \(\epsilon\Phi(tR)\) with at least \(c_0\Phi(R)/4\) remaining, since \(\Phi(tR)\le\Phi(R)\). At \(R\ge R_0\) and \(t\ge1/2\) use
\[
                      \rho^{-1/2}=\sqrt t\,(t\rho)^{-1/2}
                                     >\eta\Phi(R)/\sqrt2 .
\]
This term in the original weight absorbs \(\epsilon\Phi(tR)\) with a positive multiple of \(\Phi(R)\) left. Thus, adjusting constants on \(1\le R\le R_0\),
\[
                       w(X)|P(tX)|\le C N e^{-c\Phi(R)} .         \tag{H13}
\]
The right side is square integrable in the three real variables uniformly in \(t\). The weighted angular projection \(J\) is a contraction on each such slice. As \(R^{-2j}\le t^{2j}\), this part is bounded by \(C t^{2j}N\), completing (H10). In particular no use of a pointwise bound with the full isotropic exponent \(\Psi(R)\) has been made at large \(|s|\) in the small transverse region.

## 4. Exact summation of the singular radial corrections

For \(j\ge1\), write \(P_{\ge j}=\sum_{n\ge j}P_n\), \(P_{<j}=P-P_{\ge j}\). We need the full range including \(tR<1\):
\[
                  \mathcal N(R^{-2j}P_{\ge j}(t\,\cdot\,))
                          \le C t^j N,\qquad 0<t\le1 .            \tag{H14}
\]
When \(tR<1\), (H9) gives \(|P_{\ge j}(tX)|\le C N(tR)^j\). When \(tR\ge1\), (H9) gives \(|P_{<j}(tX)|\le C N(tR)^j\), by summing the factors \(2^{-n}\). For each of these estimates multiply by \(R^{-2j}\), use \(R\ge1\), and apply angular contraction. The resulting \(\mathcal N\) bound is \(C t^j N\) since \(\|1\|_w<\infty\). The remaining full-polynomial term on \(tR\ge1\) is bounded by (H10) and \(2j-1/2\ge j\). This proves (H14).

For \(n\ge j\) the exact denominator identity, by \(j-1\) integrations by parts, is
\[
 \frac{1}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
   =\frac{2^{-j}}{(j-1)!}
          \int_0^1 t^{n-j-1/2}(1-t)^{j-1}\,dt .                 \tag{H15}
\]
The exponent is \(n-j-1/2\) because the degree in (H3) is \(n\) itself. Consequently the norm of
\[
             R^{-2j}\sum_{n\ge j}
                  \frac{P_n(X)}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
\]
is bounded in \(\mathcal N\) by
\[
       \frac{C\,2^{-j}}{(j-1)!}N
                \int_0^1 t^{-j-1/2}(1-t)^{j-1} t^j\,dt
                        \le\frac{2C\,2^{-j}}{(j-1)!}N .
\]
This uses Minkowski and (H14), all sums over \(n\) being finite. For \(n<j\) each reciprocal product has absolute value at most one, including when some odd factors are negative. By (H9) the absolute value of the corresponding sum times \(R^{-2j}\) is at most \(C N\) on \(R\ge1\), with a constant independent of \(j\). Its \(\mathcal N\)-bound is at most \(C' N\) by integrability of \(w^2\).

Finally multiply the two estimates by \(|\kappa|^{2j}/(2^j j!)\) and sum for \(j\ge1\). This bounds the exact projected error by \(C(\exp(|\kappa|^2/2)-1)N\). For a finite polynomial the radial series converges also in ordinary weighted \(L^2(\mathcal A)\), by its absolute bound for \(R\ge1\) applied to each of the finitely many pieces. Thus the series just estimated indeed equals the measured error, and the triangle inequalities give (H4). This finishes (H5) as well.

## 5. Scope of the norm equivalence

The map \(P\mapsto J\mathcal H_\kappa P\) into \(L^2_w(\mathcal A)\) extends to the completion in \(N\) with the same upper and lower bounds. This follows immediately from (H4) applied to differences. Its range there is closed. The fixed-ball estimates (H5) make each Cauchy sequence locally convergent with all derivatives to a harmonic representative. To see that the representative determines the element, convergence on bounded full circles implies convergence of \(J P\) in the weighted norm on each bounded part of \(\mathcal A\) by angular contraction and finite volume. Thus the \(L^2_w\) limit of \(JP\) agrees there with the projection of the representative, and these bounded regions exhaust \(\mathcal A\). The equivalence claims no surjectivity onto the full ambient \(L^2_w\) space. Neither (H4) nor the exponential weights alone establish the smoothness of a boundary potential for any particular physical geometry.
