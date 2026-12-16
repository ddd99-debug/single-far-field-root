# NDS. Weighted directional comparison at both reciprocal endpoints

This note treats the unrestricted-growth single-puncture alternative of NRS-9, not a claimed reduction of arbitrary obstacles to this alternative. Use R2243 (N2)–(N5), N119, N123 and NEG. The reciprocal coordinates are \(X=y/t=1/b,\ Y=1/(ty)=1/a\); \(t^2=1/(XY)\) and \(z=(1/X+1/Y)/2\). The same two determinations as in NEG are retained. The uncorrected planes are \(e^{\sigma ikz}\), \(\sigma=\pm1\), from the one physical experiment and its conjugate. Write \(A=A_\sigma=\sum c_n X^n\) for either corresponding null series; \(c_n=a_n C_n\) or its conjugate. Each is entire by R2243 and in particular \(\sum |c_n|<\infty\).

The directional record used here is
\[
       H(X)=1+\max_{0\le u\le1}\sqrt{|uX|}\,|A(uX)|.
\]
Use \(\|f\|_{X}=\sup_{0<u\le1}\sqrt{|uX|}|f(uX)|\). A multiplier \(T_n\) applied to \(A\) always means \(\sum_n T_n c_n x^n\), evaluated at some \(x=uX\) with **all multiplier parameters fixed**.

## NDS-01. Even radial summation removes the loss from the longer ray

Let \(s=|X|\ge1\), \(w=|Y|>0\), \(q=\sigma kt\), \(t^2=1/(XY)\) on either sheet. For \(Z_n\) in (N2) one has
\[
 \|(Z_n(q)-1)A\|_X
 \le C e^{C/\sqrt w}\left(\frac{H(X)}{w}+\frac1{\sqrt w}\right).
                                                                    \tag{1}
\]
Constants may depend on the fixed \(k\) and series. In particular there is no loss growing with \(s\) in this estimate.

### Proof

The radial equation \(Z_n''-2n Z_n'/q+Z_n=0\) and \(Z_n(0)=1\) determine its Taylor coefficients through degree \(2n\). Explicitly
\[
 Z_n(q)=\sum_{j=0}^n
   \frac{q^{2j}}{2^j j!\prod_{h=1}^j(2n-2h+1)}+R_n(q),\qquad
 |R_n(q)|\le e^{2|q|}\frac{(2|q|)^{2n+1}}{(2n+1)!}.                  \tag{2}
\]
For the bound, all Taylor coefficients of the product in (N2) are dominated in absolute value by those of \(e^{2|q|}\), since every raw falling-factorial multiplier is at most one. This covers \(n=0\) as well. The remainder contribution in \(\|\cdot\|_X\) is bounded by
\(C e^{2|q|}\sinh(2|q|\sqrt s)\le C e^{C/\sqrt w}/\sqrt w\).

For \(j\ge1\) use the beta integral
\[
 \prod_{h=1}^j(2n-2h+1)^{-1}
     =\frac1{2^j(j-1)!}\int_0^1 v^{n-j-1/2}(1-v)^{j-1}dv,\qquad n\ge j.
\]
With \(A_{\ge j}\) the Taylor tail, for \(x=uX,\ h=|x|\) one has
\[
 \sqrt h\int_0^1 v^{-j-1/2}|A_{\ge j}(vx)|\,dv
                      \le C H(X)\max(1,h)^j .                        \tag{3}
\]
For \(hv\le1\) use \(|A_{\ge j}(vx)|\le C(hv)^j\) and integrate up to \(\min(1,1/h)\). For \(h>1,\ v\ge1/h\) the whole series costs at most \(H(X)/\sqrt{hv}\), giving at most \(H(X)h^j/j\) after weighting. A removed monomial of degree \(n<j\) costs at most \(|c_n| h^j/(j-n-1/2)\); summing proves (3). Thus the nonconstant terms in (2) cost at most
\[
 C H(X)\sum_{j\ge1}\frac{(s |q|^2/4)^j}{j!(j-1)!}
       \le C H(X)w^{-1} e^{C/\sqrt w}.
\]
This proves (1) directly on the ray with the full infinite tail. In all these computations one may first sum polynomials, or interchange terms by absolute convergence using the same estimates for the absolute series on the fixed finite segment.

### Weighted crest refinement

For later use suppose \(N\to\infty\) is integral, \(s\to\infty\), and
\[
 |A(vX)|\le v^N |A(X)|\quad(1/s\le v\le1),\qquad
                (2s)^N=o(|A(X)|).                                  \tag{4}
\]
Then \(\sqrt s |A(X)|=(1+o(1))H(X)\). If \(w\ge w_0>0\), the left side of (1) is \(o(H(X))\), uniformly in that range. To see this return to (3). On \(hv\ge1\) the full-series contribution to its integral is bounded, after including \(\sqrt h\), by
\[
 \sqrt s\,|A(X)|\,u^{N+1/2}\int_{1/h}^1 v^{N-j-1/2}dv
 \le \frac{\sqrt s |A(X)|}{N-j+1/2}\qquad(1\le j\le N).
\]
The terms with \(hv\le1\) and removed monomials together cost \(C s^j\) as before. Consequently for every fixed \(j\) its contribution divided by \(H(X)\) tends to zero. For the whole series apply domination by the summable previous majorant with \(s|q|^2\le k^2/w_0\); the remainder in (2) is uniformly bounded.

## NDS-02. Both endpoints of every angularly separated true root

For \(s=|X|\ge1,\ w=|Y|\ge1\), assume \({\rm dist}(\arg(Y/X),2\pi\mathbb Z)\ge\delta>0\), with no comparison of the two moduli. At every joint point fulfilling the weighted record condition (4) for one sign along a sequence,
\[
                          H(Y)\ \ge\ c_\delta H(X).                    \tag{5}
\]
This applies even when the projection over \(X\) contains no roots with \(|a|\ge8\). It applies to each remaining angularly separated root individually, including those for which \(w/s\to\infty\). If both endpoints fulfill (4), with their own orders tending to infinity, there is the additional phase restriction
\[
                    X A(X)^2+Y A(Y)^2=o\big(H(X)^2\big).               \tag{6}
\]
These assertions also hold with \(w\) bounded below by any fixed positive constant in (5), with the lower bound allowed in the constants. In that case (5) implies \(w\to\infty\) along the sequence.

### Exact endpoint operators

Set \(\zeta=Y/X\) and \(D(\zeta)=(1-\zeta)^{-1/2}\), the determination from \(\zeta=0\) on the slit plane. For
\[
 K_n(\zeta)=\sum_{j=0}^n C_j C_{n-j}\zeta^j/C_n
\]
one has the exact splitting
\[
 K_n(\zeta)=D_n(\zeta)+\zeta^nD_n(1/\zeta),\qquad
 D_n(\zeta)=\frac1{\pi C_n}\int_0^1
       \frac{v^n}{\sqrt{1-v}\sqrt{v-\zeta}}\,dv .                       \tag{7}
\]
One may deform the coefficient contour of \((1-z)^{-1/2}(1-\zeta z)^{-1/2}\) around its two disjoint cuts as in NEG-01, or obtain the formula first on the unit circle from those integrals by inversion and then continue holomorphically to \(\mathbb C\setminus[0,\infty)\).

To use (7) on rays write
\[
 \frac1{\pi C_n}=\frac{n+1/2}{\pi}\int_0^1 u^n(1-u)^{-1/2}\,du.
\]
Combining the integrals with new variable \(x=uv\) gives
\[
 D_n(\zeta)=(n+1/2)\int_0^1 x^{n-1/2}J_\zeta(x)\,dx,\quad
 J_\zeta(x)=\frac{\sqrt{x}}{\pi}
   \int_x^1\frac{dv}{\sqrt{v(v-x)(1-v)}\sqrt{v-\zeta}} .
\]
The substitution \(v=x/[1-(1-x)t]\) gives
\[
 J_\zeta(x)=\frac1\pi\int_0^1
       \big[1-\zeta(t+(1-t)/x)\big]^{-1/2}\frac{dt}{\sqrt{t(1-t)}} .
\]
In particular \(J_\zeta(1)=D(\zeta)\), \(J_\zeta(0)=0\) by dominated convergence, and
\[
 \int_0^1 |J'_\zeta(x)|\,dx\le C_\delta |D(\zeta)|,\qquad
      \sup_{1/2\le x\le1}|J'_\zeta(x)|\le C_\delta |D(\zeta)|.          \tag{8}
\]
For the total variation integrate the absolute derivative first with respect to \(x\). The changing positive factor \(v=t+(1-t)/x\) runs from infinity to one for fixed \(t<1\). Use
\(\int_1^\infty |\zeta|(1+|\zeta|v)^{-3/2}\,dv=2(1+|\zeta|)^{-1/2}\)
and \(|1-\zeta v|\ge c_\delta(1+|\zeta|v)\). For the supremum simply differentiate where \(x\ge1/2\) and the positive factor is in \([1,2]\).

Integration by parts in (7) now gives the exact ray formula
\[
 (D_n(\zeta)f)(X)=D(\zeta)f(X)
                   -\int_0^1 \sqrt{x}f(xX)J_\zeta'(x)\,dx .           \tag{9}
\]
The operator has norm at most \(C_\delta|D(\zeta)|\) in the weighted ray norm, uniformly in both endpoint lengths. In particular if (4) holds, then
\[
 \sqrt s\,|(D_n(\zeta)A)(X)-D(\zeta)A(X)|=o(|D(\zeta)| H(X)).
\]
For \(x\le1/s\) the weighted integrand apart from the kernel is bounded, and for \(1/s\le x\le1\) it is at most \(H(X)x^{N+1/2}\); use both bounds in (8).

### Applying both genuine wall equations

With the actual \(q=\sigma kt\), the full scattered part \(t s_\sigma\) is exactly
\[
     (D_n(\zeta)Z_n(q)A)(X)
       +(D_n(1/\zeta)Z_n(q)A)(Y).                                     \tag{10}
\]
At a root this is \(-t e^{\sigma ik(1/X+1/Y)/2}\). The first term on the left, multiplied by \(\sqrt{|X-Y|}\), has modulus \((1+o(1))H(X)\) by (4), (8)–(9) and the refined (1). The second has modulus at most \(C_\delta H(Y)\) with the same weight by (1), since
\[
 |D(\zeta)|\sqrt{|X-Y|}=\sqrt s,\qquad
 |D(1/\zeta)|\sqrt{|X-Y|}=\sqrt w.
\]
The weighted plane costs at most
\(\sqrt{1/s+1/w}\exp(k(1/s+1/w)/2)\).
If \(w\in[w_0,1]\), use the bounded disk for the second endpoint and (8)–(9), giving a bounded cost there too. This proves (5). Under the two record assumptions both terms are asymptotic to the endpoint expressions in (9). Their opposite signs at leading order in (10), together with \(D(\zeta)^2=X/(X-Y)\) and \(D(1/\zeta)^2=-Y/(X-Y)\), give (6). Applying the same reasoning separately to the conjugate equation is legitimate. The record assumption itself for one sign does not give a record for the other.

## NDS-F1. A test of the older global and directional bounds

Take \(g(X)=X(1+X)e^{-e^X},\,h(X)=X^2 e^{-e^X}\), and the two analytic curves
\[
                  g(X)g(Y)+\lambda h(X)h(Y)=c,\quad \lambda=0,1
\]
with \(c>0\) sufficiently small. Take the pullback \(t^2=1/(XY),\,y=Xt\), keeping \(t>0\) on the two real ovals near zero. The contours \(|g(X)|^2+\lambda |h(X)|^2=c\) there are strictly nested smooth analytic circles up to a small smooth perturbation and symmetric under reflection, since the radial derivative of their defining function is \(2e^{-2}|X|+O(|X|^2)\) and \(h\) has no other zero nearby. These are abstract test curves, not physical fields.

For \(|X|=s\to\infty,\ |Y|\le1/8\), the second summand changes the product by a relative factor \(\lambda X Y/((1+X)(1+Y))=O(|Y|)\) of modulus less than \(1/2\). Thus **every** such root satisfies \(a=1/Y=Cg(X)+O(1)\), \(C=e^{-1}/c\), by the small-\(Y\) expansion. In particular \(\exp(\Re e^X)\le C' s^2/|a|\) there. On the ray \(X=R+i\pi\) the inverse near \(Y=0\) exists by the analytic implicit function theorem applied to \(g(Y)+\lambda Xh(Y)/(1+X)=c/g(X)\), and the resulting \(M\) dominates all powers. These inverse branches connect to the local ovals via the positive interval to a fixed small \(x_0\), the vertical segment from \(x_0\) to \(x_0+i\pi\), and that final ray. Along this path \(X/(1+X)\) is bounded and \(c/g(X)\) is uniformly small for small \(c\).

Use the series
\[
 A_\sigma(X)=\exp(v(X))+\exp(u_\sigma(X)),\qquad
 v=e^{2e^X},\quad u_\sigma=\sigma ik Cg(X)/2 .
\]
The two signs are conjugate-reflections. The maximum logarithm is asymptotic to \(\exp(2e^r)\) and hence much larger than \(M(r)=O(r^2\exp(e^r))\). Every maximizing point satisfies \(\Re e^X\ge e^r-o(1)\) by the triangle inequality and evaluation at \(r\). As in NEG-F1, \(\Re(-e^Y)\le\exp(r-c_0/r)\) for \(|Y|\le r\); the extra polynomial factors in \(g,h\) cannot compensate this gap. There are no such roots at any maximizing point. Finite axes are avoided, giving the sublinear radial escape bound as in NEG-F1.

The two bounds (1)–(2) of N123 hold for this model. For the upper record inequality, over a nonempty fiber at a large coordinate \(X\) one has \(|v|\le C' s^4\) and \(\Re u_\sigma=-\sigma k\Im a/2+O(1)\) for every selected \(a\). Thus the instantaneous log modulus costs at most the minimum signed record there plus a fixed polynomial error. Taking the running maximum, allowing earlier and empty rays exactly as in N123, proves the required upper inequality at every superpolynomial scale.

For the other inequality, set \(U=\Re u_\sigma\). If \(U\le C_1\sqrt{s|a|}\) there is nothing to prove. Otherwise \(|a|\gtrsim s\) and \(U\gtrsim s\). Unless \(|U-\Re v|\le1\), the instantaneous value of the larger exponential controls the sum up to a fixed factor. In the remaining case \(|e^X|\ge\Re e^X=\frac12\log|v|\gtrsim\log s\) and \(|u_\sigma|+|v|\le C_2 s^2\), using \(|v|\le C' s^4/|a|^2\) and \(|a|\le C's^2/\sqrt{|v|}\). With \(w=u_\sigma-v\),
\[
 w'=-e^X(u_\sigma+2v)+u_\sigma(1/X+1/(1+X)).
\]
Hence \(|w'|\gtrsim |e^X|U\). On the inward ray segment of length \(s^{-8}/|e^X|\), both exponents change by \(O(s^{-6})\) and the second derivatives are \(O(s^2|e^X|^2)\) directly from the formulas. The two endpoint \(w\) values differ by at least \(c_2s^{-7}\), and by \(o(1)\) from above. The quantities \(1+e^{-w}\) at the endpoints therefore cannot both have modulus below \(c_3s^{-7}\) for a small fixed \(c_3>0\). This gives the lower directional record up to \(O(\log s)\), sufficient for N123 (1). This model tests only those bounds, not the exact equations or later two-end comparisons.
