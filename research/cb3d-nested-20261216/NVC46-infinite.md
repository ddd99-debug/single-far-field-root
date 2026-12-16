# NVC46-2. Infinite same-side opening and a strict centered first moment

Keep the actual physical ray, the clearing and compact companion of NVC46-1, but suppose $y(x)/x\to\infty$, with $y(x)\to0$ on the same side. NEN45-7 allows this when the radial Herglotz atom vanishes. We obtain an exact unit-modulus convolution relating two real limiting traces. A scalar coincidence and its square cannot both survive that transfer unless constant. The argument uses a centered first moment, including at nonintegrable tails. The conclusions here concern the limiting traces.

## 1. The actual two-endpoint law

Let $A(s)$ be the two real quadratures of the actual N333 anchor and take any $s_n\to-\infty$ with $A(s_n+\cdot)\to F$ on compact subsets of a fixed narrower horizontal strip. The limit is bounded with bounded derivatives on the real line. Put
\[
 \mathcal S F(s)=-\operatorname{pv}\int_0^\infty K'(t)F(s+\log t)\,dt,
\]
with $K$ from NVC46-1. The logarithmic kernel of this convolution has a principal-value simple pole at zero, an integrable log remainder and exponential tails; the sign gives $\mathcal S 1=1$. Then
\[
 \lim_{n\to\infty} A(\log x_n)=\mathcal S F(s)
          \quad\text{whenever}\quad y(x_n)=e^{s_n+s},\quad x_n\to0.    \tag{1}
\]
Such preimages exist by continuity on the final real ray. Along any final subinterval bounded away from zero the same-side physical coordinate is positive and has positive minimum on compact subsets, so they can be chosen tending to zero. No inverse derivative estimate is asserted.

Here is a uniform verification when the aperture diverges. The differentiated upper Abel formula in NEN45-1 gives the true unweighted diagonal as
\[
  -\int_u^\infty \frac{(d/dv)A(\log v)}{\sqrt{v-u}}\,dv+O(1),
\]
using a fixed smooth cutoff at the upper end and including the bounded entire signed pair. In the weighted zero condition N327 (2) the error costs $O(\sqrt y)$. The cost of removing the cosine factor is bounded by
\[
 C\sqrt{y-x}\int_x^y u^{-1/2}\sqrt{(u-x)(y-u)}\,du\le C y^2 .
\]
This uses the extra endpoint factors in the cosine remainder, not a uniform relative error multiplying a potentially long logarithmic integral. For each $x>0$ Fubini and integration by parts as in NEN45-3 now give
\[
    A(\log x)+\operatorname{pv}\int_0^\infty
                  K'(t) A(\log(x+(y-x)t))\,dt=O(\sqrt y).
\]
At the pole subtract the value at one using the bounded logarithmic derivative. The tails are uniformly controlled by the bounded anchor and $\int_{t>2}|K'|<\infty$. Thus the given scales give (1). Both $F$ and $\mathcal S F$ take values on the same compact image of the true limiting ordinary profile, with the actual fixed affine normalization and turn of NEN45-4 (1).

For frequency $\nu$ in $e^{i\nu s}$ the multiplier of $\mathcal S$ is
\[
                 M(\nu)=e^{2i\theta_\infty(\nu)},                    \tag{2}
\]
where $\theta_\infty$ is the phase of NEN45-2, extended oddly. For a direct phase check apply the constant aperture kernel of NEN45-3 to the bounded function $e^{i\nu s}$ and choose $x=e^{-2T},y=1$. For $\nu>0$ that expression vanishes at every $T$ with $\nu T+\theta_T(\nu)\in\pi\mathbb Z$ by N333 and NEN45-2. Such $T$ exist tending to infinity by continuity and the bounded phase. The same principal-value limit just used yields $M(\nu)=\lim e^{-2i\nu T}$, giving (2) by convergence of the vertical integrals. Negative frequencies follow by reality. In particular $\mathcal S^{-1}$ is its reflection in the origin. The kernel descriptions, or (2) and smooth multiplier differentiation, give the inverse on bounded smooth inputs in the sense of tempered distributions. Define
\[
     \Theta(\nu)=2\theta_\infty(\nu),\qquad c=\Theta'(0)=4\log2.
\]
The key strict inequality is
\[
       \Theta'(\nu)=2\int_0^\infty
                    \frac{\cos(\nu t)}{1+e^{t/2}}\,dt<c
                                     \quad(\nu\ne0),                 \tag{3}
\]
by NEN45-2 and positivity of the weight.

## 2. A localized square identity

Let $T$ denote the centered transform $(Tf)(s)=(\mathcal S f)(s-c)$, of multiplier $\tau=e^{i(\Theta-c\nu)}$. Let $f$ be real smooth with bounded derivatives, bounded on the line and $h=f'\in L^2$. Then for smooth compactly supported $\chi$ equal to one near zero we have
\[
 \lim_{R\to\infty}\int s\,\chi(s/R)\{(Tf)^2-T(f^2)\}\,ds
       =\frac1{2\pi}\int_{\mathbb R}
        \frac{c-\Theta'(\nu)}{\nu^2}|\widehat h(\nu)|^2\,d\nu .        \tag{4}
\]
We use $\widehat h(\nu)=\int e^{-i\nu s}h(s)\,ds$. In particular an identity $\mathcal S(f^2)=(\mathcal S f)^2$ forces constancy for this class. The limit in (4) does not assume either a finite first moment of $h$ or that $f$ tends to the same constant at both ends.

First take $f$ Schwartz. Since $T$ is unitary, the first moment of $(Tf)^2$ differs from that of $f^2$ by $\int(c-\Theta')|\widehat f|^2/(2\pi)$ by differentiating the multiplier. The first moment of $T(f^2)$ equals that of $f^2$ as $\tau(0)=1,\tau'(0)=0$. This gives (4) there.

To extend, the distribution kernel of $T-I$ has mass zero and is the derivative of an integrable real function $J$ with all absolute moments finite. Indeed take its primitive vanishing at negative infinity; the simple principal value gives at most a logarithm, the delta a jump, and both tails decay exponentially by the kernel in §1 and the zero mass. Hence $Tf=f+J*h$. Expanding the left defect pointwise gives
\[
  (Tf)^2-T(f^2)
   =\int J(t)J(u)h(s-t)h(s-u)\,dt\,du
       +2\int J(t)h(s-t)\int_0^t h(s-u)\,du\,dt .
\]
This is a quadratic integral with symmetric finite signed measure $dM(t,u)$ after symmetrizing, having finite first absolute moments. Its pushforward under $(t,u)\mapsto t-u$ is zero. Indeed for every real Schwartz $f$ the integral over $s$ is zero by unitarity and preservation of mass. The correlation formula thus annihilates $|\widehat h|^2$ for every such $h=f'$. Testing derivatives supported in arbitrarily small reflected frequency intervals away from zero yields vanishing of the Fourier transform of the even finite pushforward there and then also at zero by continuity. Fourier uniqueness proves the assertion.

For $\chi_R(s)=s\chi(s/R)$, we may therefore replace the weight $\chi_R(s)$ in this quadratic integral by $\chi_R(s)-\chi_R(s-t)$. The deleted term depends on $(t,u)$ only via their difference after integration in $s$. The new weight is bounded by a constant times $|t|$ uniformly, so the resulting quadratic forms are bounded by $C\|h\|_2^2$, uniformly in $R$, by Cauchy–Schwarz. Derivatives of Schwartz functions are dense in real $L^2$, and the right multiplier in (4) is bounded by (3) including its finite limit at zero. Approximation proves (4).

## 3. Automatic finite energy for a quadratic graph

Suppose $f$ is a real bounded smooth trace with bounded derivatives, $g=\mathcal S f$ and $\mathcal S(f^2)=g^2$. If $f$ is nonconstant, evaluate the derivative of $\mathcal S$ at the input $(f-f(s))^2$ with the constant frozen. Integration by parts gives
\[
            2(g(s)-f(s))g'(s)
              =\int_0^\infty (tK')'(t)(f(s+\log t)-f(s))^2\,dt>0 .   \tag{5}
\]
The notation $(tK')'(t)$ denotes the derivative of $tK'(t)$. The strict kernel sign is NVC46-1 and the subtraction cancels both singular boundary terms. Thus $g$ is bounded strictly monotone. The same argument on the reflected inverse gives $f$ strictly monotone as well, since the inverse preserves the two identities. Its derivative is bounded and integrable, hence in $L^2$. This contradicts (4).

Consequently, if the two-endpoint limiting ranges of (1) were contained in the same real affine parabola, each limit would be constant. This statement permits an arbitrary divergent ratio and does not require a derivative of $y(x)$ to have a limit. More generally the monotonicity argument alone applies when both ranges lie on one differentiable strictly convex graph, replacing the square in (5) by the defect from its tangent. The strict square identity (4) is not proved for that general graph. The true ordinary profile of N323 is not a prescribed polynomial graph. One still needs a valid reduction to the normalized square or another obstruction on the unnormalized curve. Affine growth is also an obstruction to dropping the boundedness or energy hypothesis in the limit: $Tf=f$ and $T(f^2)=f^2$ for affine $f$, since $\tau(\nu)=1+O(\nu^3)$ near zero.
