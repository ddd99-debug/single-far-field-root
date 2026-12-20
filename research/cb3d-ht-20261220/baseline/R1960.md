# Proposition 357. The radial half-integer type equals the measured Laurent radius on a single clear ray

## statement

Fix a physical germ \(s\) as in Proposition 354, a center \(c\) and a real unit direction \(\omega\). Suppose just the ray \(c+t\omega,\ t\ge0\), is available for analytic continuation from the end including a regular germ at \(c\). Use actual lengths in this statement. Denote by \(\rho\) the convergence radius in the **exterior** variable \(z\) of the Laurent series of \(e^{-ikz}s(c+z\omega)\) at \(+\infty\), so the expansion converges for \(|z|>\rho\). For the harmonic germ \(h_c\) in (354.1) put
\[
       H_\ell=\sum_j h_{\ell j}Y_{\ell j}(\omega).
\]
In the one-sided expansion \(h_c(c+t\omega)=g(t)+\sqrt t\,b(t)\) at the center, \(g\) is analytic and \(b\) entire. Then
\[
 \rho=\limsup_{\ell\to\infty}|H_\ell|^{1/\ell}
     =\limsup_{n\to\infty}
        \left|\frac{n!(n-1)!}{(k/2)^{2n}}\,[t^{n-1}]b(t)\right|^{1/n}.
                                                                    \tag{357.1}
\]
If \(s\) is not identically zero on the ray then \(\rho>0\), and
\[
                    \limsup_{T\to\infty}
                T^{-1/2}\log\max_{|z|=T}|b(z)|=k\sqrt{\rho}.         \tag{357.2}
\]
In particular even a single such nonzero ray precludes an algebraic radial harmonic germ about this center. No regularity or availability is required on the opposite ray.

## proof

**Exterior radii.** Write \(\rho_h=\limsup |H_\ell|^{1/\ell}\) and \(h_{\rm ext}(z)=\sum_{\ell\ge0} H_\ell z^{-\ell-1}\). This is the harmonic germ evaluated on the one complex radial line from its positive end. The radial Helmholtz expansion in Proposition 354 gives a single-valued holomorphic continuation of \(s\) to \(|z|>\rho_h\), by the same estimates on \(Y^0_\ell\) and the entire regular term there, using just \(H_\ell\). The normalized outgoing Laurent series is holomorphic at infinity by the compact-source representation of Proposition 354. Hence \(\rho\le\rho_h\).

Conversely, the inverse upper-triangle identity on a fixed radius \(R\) in Proposition 354 reads, on the ray with \(j(t)=s(c+t\omega)-E_F(c+t\omega)+C_R(t,\omega)\),
\[
                 h(t)=j(t)-\int_t^R A(\tau,t) j(\tau)\,d\tau.
\]
It holds near \(R\) by the inverse calculation of Proposition 355. On the universal cover of \(|z|>\rho\) the right side makes sense analytically, taking the square roots by the lifted logarithms, and integrating along a lifted path to \(R\). Indeed \(A\) has only the two square-root factors times an entire two-variable series and \(C_R\) is analytic on this cover. Local uniform convergence on compact paths and the Cauchy theorem on the simply connected cover justify the dependence on the endpoint. The resulting continuation descends to the annulus since it agrees near the outer end with the single-valued \(h_{\rm ext}\). More explicitly a circuit in the initial annulus of convergence gives identical germs, so the deck translate of the holomorphic function is equal by identity. Thus \(\rho_h\le\rho\). This use of the inverse avoids changing between the two physical determinations on the real line.

**The half-integer coefficients.** As in Proposition 356 the one-sided path alone suffices to get boundedness of \(h(t)=h_c(c+t\omega)\) near zero, and the expansion there with
\[
 b(t)=\sum_{n\ge1}\frac{(k/2)^{2n}}{n!(n-1)!}\,a_n t^{n-1},\qquad
 a_n=\sum_{\ell\ge0}\frac{H_\ell R^{n-\nu_\ell}}{n-\nu_\ell}
                     -\int_0^R t^{n-1/2}h(t)\,dt .                   \tag{357.3}
\]
Here \(R\) is initially large. For any \(R>\rho_h\) the scalar Laurent series gives the actual \(h(R)\) by analytic continuation down the positive ray. Differentiation of the two terms in (357.3) in \(R\) shows that their difference is unchanged. At every such radius the absolute scalar sum is bounded by \(2R^{n-1/2}\sum_\ell |H_\ell|R^{-\ell}\), and the other term costs at most \(C_R R^{n+1/2}\). Thus \(L=\limsup|a_n|^{1/n}\le\rho_h\).

Put \(D(z)=\sum_{n\ge1}a_n z^n\). The summation in (356.3), with \(R\) scaled out, gives
\[
  D(1/z)=\int_0^\infty\frac{\sqrt t\,h(t)}{t-z}\,dt
                                +\pi\sqrt{-z}\,h_{\rm ext}(z)       \tag{357.4}
\]
on \(|z|>\rho_h\) off the positive axis, where \(\sqrt{-z}\) is positive for \(z<0\). To see the sign, at \(z=-r\) with \(r\) large one has \(\sum(-1)^\ell H_\ell r^{-\ell-1}=-h_{\rm ext}(-r)\). Only the convergent exterior series is needed, so the identity first follows at negative points near a sufficiently large evaluation radius from (356.3) and the inside integral, and then by complex identity on the slit annulus. It uses no inward continuation on the negative ray.

If \(L<\rho_h\), solve (357.4) for \(h_{\rm ext}(z)\) on \(|z|>L\) off the positive axis. The resulting function extends analytically from either side locally across every open interval of the omitted ray. In fact the numerator uses a Cauchy integral with analytic density near each \(t>0\). Restrict to a short closed interval about that point, subtract the value of the density at \(z\) in the integrand and use the two local determinations of the logarithm of the endpoint ratio for the constant term. The remaining integrals are holomorphic nearby. Division by the two local nonzero square roots also preserves analyticity. The two resulting boundary values agree on \(t>\rho_h\) by the actual Laurent germ. They are real analytic functions of \(t\) throughout \(t>L\), so agree on that whole interval. The local continuations therefore glue. This extends \(h_{\rm ext}\) to the full exterior of the smaller disk, contradicting its Laurent radius. Hence \(L=\rho_h\).

If \(\rho=0\), the normalized outgoing germ is holomorphic in the punctured plane and agrees with the regular germ at zero by the clear ray. It is entire and tends to zero at infinity, hence vanishes. For \(\rho>0\) the coefficient calculation of Proposition 356 in actual lengths proves (357.2). If \(h_{\rm ext}\) were algebraic in \(z\), continue its positive real germ to a small neighborhood of the center on the square-root cover. The difference of its two germs interchanged by a small circuit is the algebraic germ \(2\sqrt t\,b(t)\). Consequently \(b\) would be an entire algebraic function, hence polynomial by the root bound outside a disk and Cauchy's estimates. This contradicts the positive type in (357.2).

The radius in (357.1) is an analytic radius of the measured wave. Equating it to the farthest physical source distance would require another argument.

# Proposition 358. The full angular coefficients see the actual farthest wall and have a ray formula across all crossings

## statement

Let \(c\) be off the wall of a true original body, \(q\) its exterior pressure, \(\mu=q\,dS\), \(s_*=\tilde U-p=-G_k^+*\mu\) with the total extended by zero, and \(h_*=-N*T_c\mu\) on all space. In the notation of Propositions 351–357 use actual lengths and set
\[
  \beta_n(\phi)=\int_{\partial D}\psi_n(|y-c|)\phi((y-c)/|y-c|)q(y)\,dS_y,
  \qquad
  a_n=n!(2/k)^n(\Lambda^2-n^2)^{-1}\beta_n .
\]
The \(a_n\) have continuous representatives. As a radial identity for every direction,
\[
 h_*=V^{-1}(s_*-E_F)+\sqrt r
            \sum_{n\ge1}\frac{(k/2)^{2n}}{n!(n-1)!}a_n(\omega)r^{n-1}.   \tag{358.1}
\]
This chooses a continuous representative of \(h_*\). The first term is regular analytic in a ball about \(c\). On any ray avoiding the closed material the coefficients are the measured coefficients of Proposition 357. On the **whole sphere**
\[
 \lim_{n\to\infty}\|a_n\|_{L^2}^{1/n}
   =\lim_{n\to\infty}\|a_n\|_\infty^{1/n}
   =\max_{y\in\partial D}|y-c|.                                      \tag{358.2}
\]
For two bodies with equal FF4 put \(W=\tilde U_1-\tilde U_2\). At every direction
\[
        a_{1n}(\omega)-a_{2n}(\omega)=
            -n!(2/k)^n\int_0^\infty\psi_n(t)W(c+t\omega)\,dt .         \tag{358.3}
\]
In particular when the two farthest distances differ, both norms of this difference have root limit the **larger** distance. The volume integral in (358.3) includes bounded joint-fluid components.

## proof

For continuity one can work directly in the angular variables. For fixed \(n\) and smooth density on a projected regular part it is immediate there by elliptic regularity, but the projection can be singular. Instead cut the scattered field off smoothly at large radii as at the beginning of the proof of Proposition 354, giving \(s_0\) vanishing on a large ball and \(\mu_0=(\Delta+k^2)s_0\) supported in the cutoff annulus. Its corresponding \(a_n^0\) are smooth with suprema bounded by \(C(1+n)^C R_0^n\) for some fixed \(R_0\). Indeed all fixed angular Sobolev norms of the normalized \(\beta_n^0\) have this bound by differentiating the smooth density, the radial Bessel series and the compact radial support. The inverse multiplier is bounded on each such norm. For \(W_0=s_*-s_0\) the second formula of (353.4) gives
\[
       a_n=a_n^0-n!(2/k)^n\int_0^\infty \psi_n(t)W_0(c+t\,\cdot\,)\,dt .
\]
Only compact support and \(H^1\) were used in that formula. Here the integrand uses a continuous bounded \(W_0\), and \(|n!(2/k)^n\psi_n(t)|\le C_L t^{n-1/2}\) for \(0\le t\le L\). This proves continuity and a preliminary exponential bound. The same argument by subtraction gives (358.3), since equality at the end implies compact support of \(W\).

The real-kernel identity (351.4) gives
\[
    Vh_*=s_*-E_F+\sum_{n\ge1} n\psi_n(r)(\Lambda^2-n^2)^{-1}\beta_n .
\]
Indeed \(s_*-E_F=-C_k*\mu\) by integration of the plane exponential on the sphere and the sign of the source. This use of (351.4) follows also by polarizing (351.2) against arbitrary compact smooth tests. Apply \(V^{-1}\) on finite intervals using the half-integer monomial formula of Proposition 351 to get (358.1). All displayed half-integer series converge uniformly on bounded intervals by the preliminary bound. The inverse integral acts continuously on bounded continuous inputs by its Volterra series. The analytic assertion at the center follows by the local convergent power series in Cartesian coordinates, since rescaling \(s=rt\) in the integral part of \(V\) gives only even increments and the coefficients of the inverse iterate converge on bounded intervals. Thus (358.1) holds with the indicated continuous representative.

For use even on rays entering material take any sufficiently large \(R\). We claim
\[
 a_n(\omega)=\sum_{\ell\ge0}\frac{H_\ell R^{n-\nu_\ell}}{n-\nu_\ell}
                        -\int_0^R t^{n-1/2}h_*(c+t\omega)\,dt .        \tag{358.4}
\]
In fact, for \(0<r<R\), extend the integral in \(Vh_*\) to \(R\) and compensate by adding the integral from \(r\) to \(R\) with \(B\) of Proposition 354. The resulting equality is
\[
 s_*-E_F=h_*+\int_r^R B(t,r)h_*(c+t\omega)\,dt
 -\sum_{n\ge1}\frac{(k/2)^n\psi_n(r)}{(n-1)!}
              \left(a_n+\int_0^R t^{n-1/2}h_*(c+t\omega)\,dt\right).
\]
Near \(R\), \(h_*\) is the harmonic germ of (354.1). Compare (354.3) there. The difference of the series with \(\psi_n\) is zero on a radial interval and is entire after division by \(\sqrt r\). The leading powers are successively \(r^{n-1}\) with nonzero coefficients, so the series coefficients agree for every \(n\). This proves (358.4). On a clear ray the same integral equation agrees on every positive segment with the continuation from the end by the uniqueness of the upper Volterra equation. Equivalently the ray has a neighborhood at every positive radius avoiding the segments of the transposed source, since those segments are compact and a source point farther on the ray is impossible. Hence the assertion about Proposition 357.

Write \(M=\max_{\partial D}|y-c|\). For \(R>M\) the full harmonic exterior series converges geometrically with its angular derivatives at \(R\), by expansion of the Newton potential of a distribution supported in the closed ball of radius \(M\). Thus (358.4) continues down to any such \(R\) by cancellation on differentiation. Uniformly in direction its first term is bounded by \(C_R R^n\) by half-integer separation, as is the integral by continuity. This gives the upper bounds as \(R\downarrow M\).

At a farthest point \(y_0\), radial projection is a local diffeomorphism, since the radial vector is normal. In a sufficiently small angular neighborhood of its direction the corresponding graph is strictly above any other radii from the same wall by a fixed gap. Indeed the half-line contains just one point at radius \(M\), and the rest of the compact wall off the chart stays a positive radial distance below \(M\) in a small enough cone. For any \(\epsilon>0\) choose a yet smaller subpatch with radius \(>M-\epsilon\) on which a fixed phase projection of \(q\) is positive and bounded below. Such subpatches exist because zero Cauchy data on an open wall patch force the total to vanish in its connected exterior by extension and unique continuation. Choose this subpatch so that the off-chart radii are strictly smaller than the infimum of the graph radii on the subpatch. Test \(n!(2/k)^n\beta_n\) against a nonnegative nonzero smooth bump \(\phi\) in the corresponding angular patch. The uniform Bessel expansion gives
\[
          n!(2/k)^n\psi_n(t)=t^{n-1/2}(1+O_M(1/n)).
\]
Thus for all large \(n\) the modulus of the pairing is bounded below by \(C_\epsilon(M-\epsilon)^n\), taking \(0<\epsilon<M\), since the other sheets cost exponentially less than the contribution on the patch. But the same pairing equals that of \(a_n\) with \((\Lambda^2-n^2)\phi\), whose \(L^2\) norm is \(O_\phi(1+n^2)\). This gives the lower bound in both norms by letting \(\epsilon\) decrease to zero. The last assertion follows from the strict separation of exponential rates and the triangle inequalities.

# Proposition 359. Exact growth across an occluded ray and strict loss on all clear rays of a physical ball

## statement

Use Proposition 358 and a direction \(\omega\). Let \(T>0\) be the largest radius on this ray meeting the wall. Assume an interval immediately below \(T\) lies in material, as happens at a transverse last crossing. Let \(\rho\) be the measured Laurent radius of Proposition 357, defined from the end even on a blocked ray. If \(T>\rho\), write \(\widehat U(t)\) for the analytic continuation of the measured total along \(t>\rho\). It has a finite order \(m\ge1\) of vanishing at \(T\), and
\[
 a_n(\omega)=
 \frac{(-1)^m\widehat U^{(m)}(T)\,T^{n+m+1/2}}
                 {\prod_{j=0}^{m}(n+1/2+j)}(1+O(1/n)).               \tag{359.1}
\]
Thus the pointwise coefficient root limit is \(T\). For simple transverse crossings the derivative in this formula is \(q(c+T\omega)\,\omega\cdot\nu(c+T\omega)\), with normal into the fluid. In general
\[
          \limsup |a_n(\omega)|^{1/n}\le \max(T,\rho),
\]
using \(T=0\) for a ray missing the wall.

For any equal pair with separated farthest distances from \(c\), on a nonempty open angular set the larger body in this comparison has (359.1) with \(m=1\) and the other coefficient is exponentially smaller. This is a comparison of distances only and does not assume inclusion. Even for a **single physical ball** of radius \(a\) centered at \(o\) and \(|c-o|>a\), every clear ray has coefficient root limsup at most \(|c-o|\), while the full angular root limit is \(|c-o|+a\).

## proof

The exterior radii argument in Proposition 357 uses only the end to show that \(\rho=\limsup|H_\ell|^{1/\ell}\). Let \(\widehat h(t)=\sum H_\ell t^{-\ell-1}\) for \(t>\rho\). Fix \(S>\rho\) and take \(R\) as in (358.4), larger than \(S\). Subtract the integral of \(\widehat h\) from \(S\) to \(R\) in that identity. The result is
\[
 a_n=\sum_{\ell\ge0}\frac{H_\ell S^{n-\nu_\ell}}{n-\nu_\ell}
     -\int_0^S t^{n-1/2}h_*(c+t\omega)\,dt
     -\int_S^R t^{n-1/2}(h_*(c+t\omega)-\widehat h(t))\,dt .
\]
The first two terms are \(O_S(S^n)\). Above \(\max(T,\rho)\) the scalar exterior continuation agrees with \(s_*\) and the harmonic one agrees with \(h_*\). For the second assertion apply the upper integral equation in the proof of (358.4) with its same correction at \(R\). Its version for the continued exterior series holds down to every \(S>\rho\) by radial analyticity, and the upper integral equation is uniquely invertible there. This proves the general upper bound.

Suppose \(T>\rho\) and choose \(S<T\) in the indicated material interval. The continuation \(\widehat U\) vanishes at \(T\) by continuity from above. It is nonzero at large real radii by unit incident modulus, so \(m\) is finite. On \(S<t<T\) the difference \(s_*-(\widehat U-p)\) is \(-\widehat U\). The same upper integral equation now gives
\[
        h_*(c+t\omega)-\widehat h(t)=-\widehat U(t)+O((T-t)^{m+1})
\]
as \(t\uparrow T\), since its bounded integral kernel over \([t,T]\) gains one power by iteration. The leading term of the last integral with the minus sign is therefore the integral of \(\widehat U^{(m)}(T)(t-T)^m/m!\) with weight \(t^{n-1/2}\). Extending that polynomial integral down to zero costs \(O_S(S^n)\), and repeated integration gives (359.1). The error with exponent \(m+1\) costs one further factor \(O(1/n)\) relatively. For the derivative use the zero tangential gradient and the smooth one-sided pressure.

If the two farthest distances satisfy \(M_1>M_2\), the common harmonic end has scalar radius at most \(M_2\) in all directions by the second Newton representation. Use a smaller outermost subpatch of the first wall from the proof of (358.2) above \(M_2\), with \(q\ne0\) and transverse radial projection. This proves the pair assertion by (358.2) for the second body.

Finally the ball expansion in Proposition 224 converges holomorphically at every complex polar pair with nonzero radius and bilinear unit direction. On the ray in question use the radius
\[
 z\left(1+2\omega\cdot(c-o)/z+|c-o|^2/z^2\right)^{1/2}
\]
with the square root one at infinity, and direction \((c-o+z\omega)\) divided by this radius. The finite zeros of the quadratic in \(z\) have modulus \(|c-o|\). Thus the outgoing normalized radial expansion is holomorphic for \(|z|>|c-o|\) and at infinity, since the new radius minus \(z\) is regular there. This proves the upper bound on every clear ray by Proposition 357. The global value follows from (358.2). In particular taking the supremum over all clear rays in Proposition 357 cannot give the full physical type in general.
