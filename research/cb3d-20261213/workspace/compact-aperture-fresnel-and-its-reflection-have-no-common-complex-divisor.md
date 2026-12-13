# The Fresnel continuation of a compact aperture and its conjugate have no common complex hypersurface

## Statement

Let \(T\) be any compactly supported complex distribution on \(\mathbb R^2\). On \(\mathbb C^2_v\times\mathbb C_t^*\) define
\[
 W(v,t)=1+\frac{1}{4\pi t}\left\langle T(y),\exp\!\left(\frac{i(v-y)\cdot(v-y)}{2t}\right)\right\rangle,\qquad
 W^\sharp(v,t)=\overline{W(\bar v,\bar t)}.
\]
The complex Euclidean dot product is bilinear. Through every complex point the two germs have **no nonunit common holomorphic factor**. More precisely, on every surface \(v=t(b+\zeta e)\) with fixed \(b,e\in\mathbb C^2,\ e\cdot e\ne0\), their common zero set in \((\zeta,t)\in\mathbb C\times\mathbb C^*\) is discrete, possibly empty. The assertion includes every nonzero complex time and also complex common hypersurfaces without regular real loci. It does not exclude ordinary complex common curves in three variables or real point vortices.

This is an aperture theorem applicable to the forward high-frequency limit of the original physical single plane. The earlier checked real Fresnel result 59-PD1 excluded regular real sheets and intervals of real times but allowed exceptional isolated times in the real common-divisor locus. No positivity, integrability beyond the distribution hypothesis, or control of its order is required here.

## Proof

Use the biholomorphic coordinates \(w=v/t,\ t\ne0\), and fix the indicated line \(w=b+\zeta e\). Write \(\mu(\zeta)=w\cdot w/2\). This is a proper quadratic polynomial, with \(|\zeta|\le C(1+\sqrt{|\mu|})\). In these coordinates the two functions are
\[
 1+\frac{e^{it\mu}}{4\pi t} A_+(w,t),\qquad
 1+\frac{e^{-it\mu}}{4\pi t} A_-(w,t),
\]
where \(A_+=\langle T,\exp(-iw\cdot y+i|y|^2/(2t))\rangle\), and \(A_-\) uses \(\bar T\) and the opposite signs. These are the restrictions of the full conjugate functions; even a nonreal line is permitted. Pair with a fixed smooth cutoff equal to one near the support. For each \(\epsilon>0\) and \(|t|\ge\epsilon\) a finite-order estimate of the compact distribution and its conjugate gives
\[
 |A_\pm|\le C_\epsilon(1+|\zeta|)^m\exp(C|\zeta|).
\]
The constant absorbs the fixed support radius and \(1/\epsilon\). Distributional holomorphy follows from the same estimate on compact parameter sets.

At a simultaneous zero, \(|A_+A_-|=(4\pi)^2 |t|^2\). Hence \(|t|\) is bounded on the part with \(|t|\ge\epsilon,\ |\mu|\le n\), for every finite \(n\). The separate equations also imply, in that part,
\[
          |\operatorname{Im}(\mu t)|\le C_\epsilon(1+\sqrt n), \qquad n\ge1.                 \tag{1}
\]
Indeed each equation bounds one of the two signs of \(\operatorname{Im}(\mu t)\) by the log of the amplitude bound divided by \(4\pi|t|\). The logarithm of the polynomial term is absorbed by the displayed square-root growth. Both conclusions hold on every sheet.

If the common zero set in this two-dimensional surface had a positive-dimensional component, choose an irreducible closed analytic curve component \(C\) of it. A two-dimensional component is excluded since for fixed \(w\), both amplitudes are bounded at \(t=\infty\), and their product condition does not hold for all \(t\). Fix \(P\in C\) and any \(0<\epsilon<|t(P)|\). Its truncated part \(\{Q\in C:|\mu(Q)|\le n,\ |t(Q)|\ge\epsilon\}\) is compact by properness of the quadratic, the product bound and closedness of \(C\) in the punctured product. Set
\[
 L_n=8\{\epsilon n+C_\epsilon(1+\sqrt n)+1\},\qquad
 H_n=\frac{\tanh(\mu t/L_n)}{\mu},
\]
with the value \(t/L_n\) at \(\mu=0\). On the truncated curve, (1) gives \(|\operatorname{Im}(\mu t/L_n)|\le1/8\), so \(H_n\) is holomorphic on a neighborhood there and \(|\tanh(\mu t/L_n)|\le1\). On \(|\mu|=n\), \(|H_n|\le1/n\). On \(|t|=\epsilon,\ |\mu|\le n\), one has \(|\mu t/L_n|\le1/8\), so \(|H_n|\le2\epsilon/L_n\le1/n\), including at zero.

These boundary estimates give \(|H_n|\le1/n\) on the entire truncated curve. For example add a positive multiple tending to zero of \(|\zeta|^2+|t|^2\) to \(|H_n|^2\) on this compact truncation. An interior maximum is impossible, since a nonconstant local holomorphic branch parametrization through any curve point makes that sum strictly subharmonic off isolated derivative zeros and precludes a local maximum. This also handles singular points and constant coordinate branches. Thus the maximum is on the indicated truncating faces; then let the positive multiple tend to zero with \(n\) fixed.

At \(P\), for all large \(n\), we get \(n|H_n(P)|\le1\). Since \(L_n/n\to8\epsilon\), this implies \(|t(P)|\le8\epsilon\), including when \(\mu(P)=0\). Taking \(\epsilon\) arbitrarily small contradicts \(t(P)\ne0\). A complex analytic set of dimension zero is locally discrete. Finally if a common hypersurface germ existed in the full product, take any of these complex two-dimensional line surfaces through the point. Restrict a defining common factor to it. Either it is identically zero or it has a zero germ of complex codimension one in the two-dimensional surface. Both contradict discreteness there. This proves the full complex assertion.
