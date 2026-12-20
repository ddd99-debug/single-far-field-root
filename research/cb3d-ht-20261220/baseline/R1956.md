# Proposition 356. The half-integer part on just one ray recovers the regular field on a whole free line

## statement

Use the outgoing wave, \(h=h_c\), \(R\), \(F\) and \(E_F\) of Proposition 354, increasing \(R\) if necessary. Suppose that the real line through \(c\) in direction \(\omega\) carries one analytic continuation of \(s\) agreeing at **both** ends with the outgoing germ. For instance the entire line may be in an actual own exterior. Use dimensionless ray parameters and write
\[
 h_\pm(t)=h(c\pm Rt\omega),\qquad
 u_\pm(t)=(s-E_F)(c\pm Rt\omega),\quad t>0 ,
\]
continuing \(h\) from the respective ends as in Proposition 354. Set \(K=kR\) and let \(V_K\) denote the radial operator of Proposition 351 with parameter \(K\). Then near zero
\[
       h_\pm(t)=g_\pm(t)+\sqrt t\,b_\pm(t),\qquad
       g_\pm=V_K^{-1}u_\pm,\qquad g_+(t)=g_-(-t),                     \tag{356.1}
\]
where \(b_\pm\) are entire. Define the unweighted generating functions \(D_\pm\) by
\[
 b_\pm(t)=\sum_{n\ge1}\frac{(K/2)^{2n}}{n!(n-1)!}\,a_n^\pm t^{n-1},
      \qquad D_\pm(z)=\sum_{n\ge1}a_n^\pm z^n .
\]
The latter converge near zero. No agreement of the harmonic germs across the center is required.

The germ of \(D_+\) alone determines the entire regular germ \(g_-\). In fact \(D_+\) continues along the negative real axis, and as \(r\downarrow0\)
\[
 D_+(-1/r)= A_0(r)+r\log r\,b_+(-r)-2\pi\sqrt r\,g_-(r),             \tag{356.2}
\]
with \(A_0\) analytic at zero. This is an equality of convergent expressions for positive small \(r\). Thus \(u_-\) and its whole line continuation are determined by just the half-integer part in (356.1).

Unless \(s-E_F\) vanishes on the line, \(D_+\) has strictly positive **finite** Taylor radius. In that case \(b_+\) is entire of order \(1/2\) and strictly positive finite type, and \(D_+\) has infinitely many determinations around infinity. These conclusions hold also in the opposite orientation. For a nonzero physical outgoing field and any open set of directions of lines through a fixed center entirely in its own exterior, both conclusions about finite radius hold for almost every such direction. In particular the decaying harmonic germ of (354.1) cannot extend even smoothly to the center along an open set of such rays.

## proof

All radial calculations in (354.3) scale to outside radius one with parameter \(K\). Put \(h_1(\eta)=h(c+R\eta)\), and
\[
   a_n=((n-\Lambda)^{-1}h_1)(\omega)
                      -\int_0^1 t^{n-1/2} h_+(t)\,dt .
\]
First \(h_+\) is bounded near zero. Indeed (354.3) expresses \(h_++\int_t^1 B(\tau,t) h_+(\tau)d\tau\) by a bounded function, since the correction series is \(O(\sqrt t)\) and \(u_+\) is regular. The kernel is bounded even at the corner \(t=\tau=0\) by its series. The Volterra iteration on \([\epsilon,1]\) has a norm bound independent of \(\epsilon\), proving boundedness. Thus the \(a_n\) are bounded using the smooth angular series of \(h_1\) and half-integer separation.

The expansion of \(A(t,\tau)\), valid on both sides of the diagonal, and (354.3) now give
\[
      V_K h_+(t)=u_+(t)+
          \sum_{n\ge1}\frac{(K/2)^n}{(n-1)!}\psi_n^{K}(t)a_n,
\]
where \(\psi_n^K=t^{-1/2}J_n(Kt)\). The monomial calculation of Proposition 351 gives \(V_K^{-1}[(K/2)^n\psi_n^K/(n-1)!]=(K/2)^{2n}t^{n-1/2}/[n!(n-1)!]\). Applying the inverse on any smaller interval gives (356.1) with \(a_n^+=a_n\), and the factorials give entire convergence for \(b_+\). The regular part is analytic since the inverse in Proposition 355 preserves convergent power series and shifts exponents by even increments. The opposite ray gives the same proof and the agreement of \(g_\pm\) on reversal follows from that of \(u_\pm\).

**The two rays.** For every \(x>0\) continuation from \(x=0\) gives the identity
\[
 \sum_{n\ge1}\frac{(-x)^n}{n-\nu_\ell}
    = \int_1^\infty t^{-\ell-3/2}\frac{x t}{1+x t}\,dt
                         -\pi(-1)^\ell x^{\ell+1/2}.                \tag{356.3}
\]
For \(\ell=0\) the series is \(-2\sqrt x\arctan\sqrt x\) for \(0<x<1\), proving the formula by direct integration. The step \(\ell\to\ell+1\) multiplies by \(-x\) after subtracting \(1/\nu_\ell\) from the previous expression, both in the series and on the right. This proves the continuation one mode at a time.

Use (356.3) first near \(x=1\), where the harmonic series converges geometrically even after the factor \(x^\ell\). In its integral term the angular sum uses \(h_+(t)\) for \(t\ge1\). In the last term the angular parity \((-1)^\ell\) changes the direction to \(-\omega\). The integral part of the definition of \(a_n\) supplies \(0<t<1\) by summing a geometric series for \(x<1\). Thus, writing \(r=1/x\),
\[
    D_+(-1/r)=
          \int_0^\infty \frac{\sqrt t\,h_+(t)}{t+r}\,dt
                      -\pi\sqrt r\,h_-(r).                           \tag{356.4}
\]
Indeed \(\sqrt r\,r^{-\ell-1}=x^{\ell+1/2}\). Both terms continue for every \(r>0\). The integral converges at infinity since \(h_+(t)=O(t^{-1})\). The second term uses the incoming radial path from the opposite real end for the **same outgoing solution**. This proves the negative-axis continuation. In particular the opposite harmonic value cannot be chosen independently in (356.4).

Take \(\epsilon\) strictly within the convergence intervals in (356.1). The integral above \(\epsilon\) is analytic at \(r=0\). On \((0,\epsilon)\) substitute (356.1). The basic integrals are
\[
 \begin{split}
   \int_0^\epsilon\frac{\sqrt t}{t+r}\,dt
      &=2\sqrt\epsilon-2\sqrt r\arctan\sqrt{\epsilon/r}
        =\text{analytic at zero}-\pi\sqrt r,\\
   \int_0^\epsilon\frac{t}{t+r}\,dt
      &=\epsilon-r\log(\epsilon+r)+r\log r .
 \end{split}
\]
With either analytic multiplier, subtract its value at \(-r\) and divide the difference by \(t+r\), leaving an analytic remainder after integration. Thus the integral in (356.4) contributes \(-\pi\sqrt r\,g_+(-r)\) besides the analytic and \(r\log r\) terms. Its last term contributes \(-\pi\sqrt r\,g_-(r)\) and an analytic term. The coefficient of \(r\log r\) is \(b_+(-r)\) by the second basic integral. This proves (356.2), including the sign and factor two. The three types of coefficients are uniquely separable, for example by the least nonzero power and the logarithmic growth at any tied integer power.

If \(D_+\) were entire, \(D_+(-1/r)\) would be single valued in a punctured disk about zero. Twice going around zero in (356.2) forces the logarithmic coefficient to vanish. Once around then forces \(g_-=0\), hence \(u_-=0\) on the line by analyticity. Consequently for a nonzero line restriction \(L=\limsup |a_n|^{1/n}\) lies in \((0,1]\) and \(b_+\ne0\). The logarithmic term in (356.2) then adds a nonzero germ after each double circuit, giving infinitely many determinations. Moreover
\[
     \limsup_{t\to\infty}
             \frac{\log\max_{|z|=t}|b_+(z)|}{\sqrt t}=K\sqrt L .
\]
For the upper bound use \(|a_n|\le C_\epsilon(L+\epsilon)^n\) and sum the series by bounding its diagonal products by the product of two exponential series with argument \(K\sqrt{(L+\epsilon)t}/2\). For the lower bound take a subsequence with \(|a_n|^{1/n}\to L\), use the coefficient bound on the circle \(t=4n^2/(K^2 L)\) and \(\log(n!)=n\log n-n+O(\log n)\). This gives the stated order and type. A smooth limit of \(h_+\) through every derivative at zero forces \(b_+=0\) there as a germ, since a first nonzero half-integer term would violate smoothness. Finally \(s-E_F\) cannot be identically zero on a genuine exterior with nonzero radiation. Otherwise the entire \(E_F\) would be outgoing and vanish. At the regular center the first nonzero homogeneous Taylor term of \(s-E_F\) excludes a line of identical zeros in every direction except a sphere-area null set, proving the almost-everywhere assertion.
