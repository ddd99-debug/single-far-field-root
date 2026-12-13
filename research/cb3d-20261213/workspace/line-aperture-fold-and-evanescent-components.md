# No true wall for a line aperture with finitely many polynomial-exponential components and an arbitrary finite real spectrum

## Statement

Fix the prescribed \(k>0,d\in S^2\), the coefficient-one plane, and a real segment \(c+td,\ |t|\le f\), \(f>0\). Allow any finite complex Borel measure \(m\) of compact support on the real longitudinal-frequency axis. Allow in addition any finite list of numbers \(\mu_\ell\in\mathbb C\) and any complex polynomials \(P_\ell\). Use the continuous physical line density
\[
       g(t)=\int_{\mathbb R} e^{ik\mu t}\,dm(\mu)
               +\sum_{\ell=1}^J P_\ell(t)e^{ik\mu_\ell t} .
\]
The outgoing potential of \(g(t)\,dt\) on that segment is **never** the scattered far field of any original smooth sound-soft CB obstacle for this single plane. Precisely, its FF4 cannot equal the complete physical FF4 of any such body. There is no restriction on the lengths, the real or imaginary parts of the \(\mu_\ell\), the polynomial degrees, the support radius of \(m\), or the topology or position of a candidate. This excludes continuous line currents with polynomial or evanescent longitudinal modulations. It is a nonrealizability theorem for proposed data, not the general inverse-obstacle uniqueness theorem.

## Proof

The line density is entire of finite exponential type. By [the entire-density line classification](entire-line-density-prolate-spectral-threshold.md), any realizing original wall would be the full prolate spheroid \(\xi=a>1\) with the segment's foci. We derive an incompatibility at each such \(a\). The relevant real-to-complex prolate representation is recalled here. Let \(q=kf,\ p_0=e^{ikd\cdot c}\), angular coordinate \(\eta\) with \(d\cdot(x-c)=f a\eta\), and \(h(s)=(a^2-1+s^2)^{1/2}\) for \(-1\le s\le1\). For an elementary line density \(e^{ik\mu t}\), its outgoing potential \(v_\mu\) is
\[
 4\pi v_\mu(a,\eta)=\int_{-1}^1 A_\mu(s)e^{iq B_\mu(s)\eta}\,ds,\quad
 A_\mu(s)=e^{iq(h(s)+\mu s)}/h(s),\quad B_\mu(s)=-s+\mu(a-h(s)).
\]
Indeed the physical source coordinate is \(t=f[s+(a-h)\eta]\) and \(dt/\operatorname{dist}=ds/h\); the identity first holds on the real spheroid and then for all complex \(\eta\) by analyticity. The potential for \(P(t)e^{ik\mu t}\) is \(P((ik)^{-1}\partial_\mu)v_\mu\). Combine components with equal \(\mu\) first and absorb real-frequency constant polynomials into \(m\). With the full trace zero, \(4\pi p_0e^{iqa\eta}+4\pi v(a,\eta)=0\) identically.

For real \(\mu\) denote by \(\nu_\mu\) the pushforward of \(A_\mu(s)ds\) under \(b=B_\mu(s)\). Its dependence on \(\mu\) is smooth in distributions, by direct differentiation on compact \(s\)-intervals against smooth tests. Each \(\nu_\mu\) is an absolutely continuous finite complex measure: the nonconstant real analytic map \(B_\mu\) has only finitely many critical points on the compact interval, and ordinary change of variables on their complementary intervals proves absolute continuity. It is nonconstant since its endpoint values are \(1,-1\). Total variations are bounded uniformly for real \(\mu\) by \(\int_{-1}^1h^{-1}ds\). Thus \(\nu_m=\int\nu_\mu\,dm(\mu)\) is also a compactly supported absolutely continuous finite measure, including when \(m\) is singular. Similarly \(\partial_\mu^j\nu_\mu\) at a real \(\mu\) is a compactly supported distribution of finite order.

Put \(\eta=-iy/q\) with real \(y>0\) in the zero-trace identity and integrate in \(y\) against \(e^{-\tau y}\), initially for large real \(\tau\), or complex \(\tau\) with sufficiently large real part. All interchanges are legitimate by compact parameter bounds, with finite powers of \(y\) from the polynomials. The result is
\[
          \frac{4\pi p_0}{\tau-a}+C_\nu(\tau)+J(\tau)=0,              \tag{1}
\]
where \(C_\nu(\tau)=\langle\nu(b),(\tau-b)^{-1}\rangle\) for the compact real distribution
\[
 \nu=\nu_m+
       \left.\sum_{\ell:\,\mu_\ell\in\mathbb R}
         P_\ell((ik)^{-1}\partial_\mu)\nu_\mu\right|_{\mu=\mu_\ell}.
\]
The notation in the sum means evaluate each term at its own \(\mu_\ell\). The nonreal-frequency contribution \(J\) is the finite sum of \(P_\ell((ik)^{-1}\partial_\mu)\int_{-1}^1 A_\mu(s)/(\tau-B_\mu(s))\,ds\) at those frequencies. It is holomorphic on a full neighborhood of every closed ray \([b_0,\infty)\) with \(b_0>1\). In fact where \(-1<s<1\), \(a-h(s)>0\); the imaginary part of \(B_\mu(s)\) has the sign of \(\Im\mu\), and at the endpoints \(B_\mu=\pm1\). The finite collection of compact complex curves therefore has positive distance from this real ray. Differentiation in \(\mu\) preserves holomorphy there.

The real distribution
\[
                       4\pi p_0\delta_a+\nu                         \tag{2}
\]
vanishes on \((1,\infty)\); here “real” refers to the domain of the distribution, not its complex values. To verify this, continue (1) from large real \(\tau\) along paths immediately above and below any compact part of \((1,\infty)\) inside the preceding neighborhood. Both Cauchy transforms are single-valued away from their compact real supports. Subtract their upper and lower distributional boundary values. The nonreal part \(J\) has no jump, while the jump of \(C_T\) for a compact real-line distribution \(T\) is \(-2\pi i\,T\). This follows from the identity for \((x+i\epsilon)^{-1}-(x-i\epsilon)^{-1}\), the Poisson approximate identity, and convolution with \(T\). The equality of analytic germs at large real \(\tau\) permits both continuations in that same corridor. This proves the stated restriction of (2).

For \(\mu\le a\) real, \(B_\mu(s)\le1\) everywhere. For negative \(\mu\) this follows from \(a-h\ge0\); for \(0\le\mu\le a\) the derivative is nonpositive and the maximum is at \(s=-1\). All parameter derivatives evaluated at \(\mu\le a\) also have distributional support within its image \(B_\mu([-1,1])\), by differentiating the test function at \(B_\mu(s)\). In particular the case \(\mu=a\) causes no issue off the endpoint \(1\).

For real \(\mu>a\), there is a unique nondegenerate interior maximum at
\[
 s_*(\mu)=-\sqrt{(a^2-1)/(\mu^2-1)},\qquad
 b_*(\mu)=a\mu-\sqrt{(a^2-1)(\mu^2-1)}>1 .
\]
Its value is strictly increasing, with derivative \(a-h(s_*)>0\). If a polynomial term of positive degree exists at any such real frequency, choose the largest such \(\mu_*\) and write \(j\ge1\) for its degree. Near \(b=b_*(\mu_*)\) on the strictly lower side, all other positive-degree real components with distinct frequencies have no support, after shrinking the interval. Move the constant part if necessary into \(\nu_m\), which is locally integrable throughout.

On that side the density of \(\nu_{\mu}\), for \(\mu\) near \(\mu_*\), has the form
\[
 (b_*(\mu)-b)^{-1/2}\,D(\mu,b_*(\mu)-b),\qquad D(\mu,0)\ne0 ,
\]
with \(D\) real analytic in its arguments and complex valued. To see this, near the strict maximum use the signed real coordinate \(u=(s-s_*)[(b_*-B_\mu(s))/(s-s_*)^2]^{1/2}\). It is analytic and has nonzero derivative. The two inverse Jacobians in the pushforward add the two evaluations of the same analytic amplitude at \(u,\,-u\) after including their positive Jacobian factor. At zero the sum is a nonzero multiple of \(A_\mu(s_*)\), and the even sum is analytic in \(u^2=b_*-b\). The rest of the integration interval has no preimage near the maximum. On each open interval strictly below the endpoint, derivatives of the distributions agree locally with ordinary derivatives of this density with respect to \(\mu\).

Applying the nonzero degree-\(j\) polynomial in \((ik)^{-1}\partial_\mu\) consequently gives leading order
\[
                  c\,(b_*(\mu_*)-b)^{-j-1/2},\qquad c\ne0 ,
\]
as \(b\uparrow b_*(\mu_*)\), since \(b_*'(\mu_*)\ne0\). Every lower-order term is smaller by at least one power. This ordinary function on the punctured lower interval is not integrable there. Choose the interval with \(a\) absent from its interior (it may be the endpoint). Then (2) would require this nonintegrable density to equal the negative of an \(L^1\) density almost everywhere up to the endpoint. This is impossible. We have excluded every positive-degree polynomial component at a real \(\mu>a\).

The remaining real terms in (2) are now absolutely continuous on \((1,\infty)\), because all derivative contributions there are zero. They cannot cancel the nonzero atom \(4\pi p_0\delta_a\). This final contradiction proves the assertion at every prescribed \(k,d\).
