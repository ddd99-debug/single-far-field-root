# NCJ50-05. A whole diameter and all unit phases at a nondegenerate critical limit

On the same genuine first-loss event as NCJ50-04 suppose **some** sequence of ordinary centers has a limit in NSP49-01 with $W'(i)=0$ and $H$ nonconstant. Then the cluster set of $\omega$ on the actual ordinary motion contains
\[
                      [-1,1]\ \cup\ \{|\lambda|=1\}.                \tag{1}
\]
The hypothesis holds if the first alternative of NCJ50-04 fails. Indeed by NPR47-08 there are arbitrarily late normalized disks of radius tending to zero on which univalence fails. On a convergent subsequence the normalized graph must have zero derivative at its center, since otherwise uniform convergence of the derivatives would give univalence on a fixed disk by the straight-segment test. In particular the alternatives can be strengthened to (1) or full pressure degeneration **at critical centers**. These uses of critical centers concern limiting rescalings and do not require that the actual Brownian motion hits a projection critical point.

## A separating arc for the normalized height

Let $V=\Im W$ on $\mathbb H$ and
\[
        G_a(x,y)=\log V(x,y)-a\log y,\qquad -1<a<1.
\]
Its hyperbolic gradient norm is
\[
       |\nabla_{\rm hyp}G_a|
                      =\left|\frac{y W'(x+iy)}{V(x,y)}-a\right|.     \tag{2}
\]
We claim the infimum of this quantity is zero. Indeed the positive boundary measure of $V$ is carried by a set of logarithmic capacity zero by NCJ50-03, including its possible atom at infinity. It has at least two distinct support points, since a sole atom gives a positive multiple of one Poisson kernel, making $W$ a Möbius map by harmonic conjugacy. Such a map has nonzero derivative. A finite real-line part will be denoted by $\nu$ with the convention of NCJ50-04 §2.

Choose two real angles $l<r$ so that the open boundary interval $(l,r)$ and its complementary open arc in the circle including infinity each have positive mass. Take both $l,r$ where $W$ has finite angular dilation and finite real limit. These are full length conditions by NCJ50-03 and bounded holomorphic uniqueness after Cayley change. The open semicircle above $(l,r)$ separates the two parts and $G_a$ is bounded above along this semicircle. Indeed at both ends $V=O(y)$ by the angular derivative on the nontangential approach.

On both sides of this semicircle $G_a$ is unbounded above. If a side has the atom at infinity, then $V(0,y)\ge b y$ with $b>0$ as $y\to\infty$, as required. Otherwise choose a compact interval $J$ on the given side with positive $\nu$ mass. For $s=(1+a)/2>0$ there must be points $t\in J$ and arbitrarily small radii $d$ with $\nu([t-d,t+d])>d^s$. A uniform opposite bound gives a finite-energy positive restriction as in NCJ50-04 §2. At such points
\[
       V(t,d)/d^a\ge \nu([t-d,t+d])/(2d^{1+a})\to\infty .
\]

If the norm (2) were bounded below by $\delta>0$, the smooth vector field $\nabla_{\rm hyp}G_a/|\nabla_{\rm hyp}G_a|^2$ would have norm at most $1/\delta$ on the complete hyperbolic plane. Its forward flow exists for all finite positive times by compactness of closed bounded hyperbolic balls. Along the flow $G_a$ increases at unit speed. Join points on opposite sides with $G_a$ strictly higher than the separating upper bound by a compact path. Flow this path long enough that the entire path has $G_a$ above that bound. Its endpoints cannot have switched sides, since their heights only increased. This is impossible, proving the claim.

## Other phases and transfer

Use the pure inversion rescalings of NCJ50-04 §2 of this same $W$. For $W_0(\zeta)=-1/\zeta$ the normalized derivative at $\zeta$ is $\bar\zeta/\zeta$. These phases are dense in the unit circle as $\arg\zeta$ runs over $(0,\pi)$. Hence the closure of the normalized derivatives of $W$ contains both parts of (1). Transfer to the genuine motion by the fixed interior ball argument of NCJ50-04 §3 for countably many phases, real values and tolerances. This proves (1).

## Countertest

The scalar limit
\[
    W(z)=\tfrac12(z-1/z),\quad H(v)=v-i,\quad
    P_1(z)=z-i,\quad P_2(z)=-1/z-i
\]
satisfies NSP49-01 (3) with $\alpha_1=\alpha_2=1/2$, a critical center, and the all-base estimate even in both directions. In fact
\[
        (\Im z)(|P_1'(z)|+|P_2'(z)|)/2=\Im W(z).
\]
The oscillation of $H$ on a fixed relative disk is a fixed multiple of the latter height. Its velocity $(1+1/z^2)/(1+1/|z|^2)$ realizes the required cluster values on the upper half-plane or in its closure. Thus positivity of height, full-limit analytic pressure and all-base comparisons do not alone rule out these recurrences. This model does not satisfy the assertion of an actual pair of complete physical walls.
