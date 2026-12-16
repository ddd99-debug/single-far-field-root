# NTF35-4. A high-bank obstruction on the fixed model and a limitation of local flux tests

## 1. The two high signs cannot be supplied on the same model by changing the analytic terminal functions

Use NTF35-3. Its unique high at the terminal disk angle $\zeta$ has scaled value
\[
    Y_n(\zeta)=A(\tau\zeta^q)/\tau+o(1)
\]
uniformly in angle. The highest plane sign will mean the sign $\sigma$ satisfying $-\sigma\,\Im Y_n>0$ away from the two endpoints of the limit strip banks. Suppose two analytic disk functions bounded by one could simultaneously satisfy the following.

* On the circle, except on a set of angular measure $o(1)$, the highest sign has modulus $1+o(1)$ and its opposite has modulus $o(1)$, as required by NDT28 when the high occupies almost all angles.
* At the actual low pairs on either face, the moduli of each sign agree to $o(1)$. It suffices that this hold in probability for the fixed-oval exit law below, and it follows from the unsigned part of a putative unsquared low rule with those functions.

This is impossible. The assertion allows completely different disk functions from the specific monomials of NTF35-3.

To see this one may start on just one of the real meridians of (3) of that note, on the genuine positive mark. The initial disk coordinates $z,w$ are $O(d)$ and have equal modulus. Follow the common Brownian motion to the first face $|z|=1$ or $|w|=1$. For this polynomial-scale cut in the fixed model the closed simultaneous bidisk on the divisor is compact and separated from the two axes, by the value 1 of the defining expression there and compactness in $X,Y,Q$ at each fixed scale. Its normalization is locally finite, and neither coordinate is constant, so the exit is defined almost surely. For example one can use the pulled-back martingale of one projection stopped at smaller interior levels. No infinite path can stay in a compact piece of the interior forever, by a finite cover there and a uniform positive probability of reaching the boundary in a bounded time for a smooth conformal metric. The same argument on a compact neighborhood of the cut deals with any boundary critical point. A component without boundary is excluded by the maximum principle.

Call the first face coordinate $z$ by swapping when necessary. Complete the second $w$ from the stopping position to a unit value $W$ by an independent planar path, and keep $Z=z$. In case of a tie no extra path is needed. In the original unswapped orientation each completed angle has Poisson law from its own starting point by optional stopping. Consequently each of $Z,W$ has density bounded above by $2+O(d)$ relative to Haar, even after the path-dependent swap. The probability of a high remaining coordinate at the first face is $O(\log(1/d)/\log n)=o(1)$ by the mean of $-\log|zw|$, harmonic on the compact cut, since any such high costs $\ge\log n-O(1)$. Thus with probability tending to one the pair is a low one.

On every such low pair (6) of NTF35-3 gives
\[
              w^q=-z^q+o(1),\qquad 1-|w|^{2q}=o(1)
\]
uniformly. Completion yields $\mathbb E[|W^q-w^q|^2\mid z,w]=1-|w|^{2q}$, hence $W^q=-Z^q+o(1)$ in probability. The upper density bound shows that the chance $Z^q$ or $W^q$ is within $\epsilon$ of $1$ or $-1$ is $O(\epsilon)$, uniformly. Off those neighborhoods the strip map is continuous through the boundary. Since $A$ is odd, the two highest signs at $Z,W$ are opposite with probability tending to one. This conclusion uses first fixed $\epsilon$ and then its decrease.

On the other hand the highest sign at $z$ has modulus tending to one in probability by the first hypothesized property. By the second property its modulus at $w$ also tends to one. For that sign $f$, selected at the stop, bounded analyticity gives
\[
        \mathbb E[|f(W)-f(w)|^2\mid z,w]\le 1-|f(w)|^2
\]
by the Poisson law. This holds for bounded analytic functions using radial boundary values and the disk Poisson integral, or directly for functions continuous on the closed disk. In the former case use the bounded martingale limit on increasing subcircles. Thus the same sign must have modulus tending to one at $W$, contradicting the opposite high sign and the marginal density bound for $W$.

In particular NTF35-3 isolates a precise failure of a nonphysical construction. The true profile imposes the same saturated sign at both low vertices whenever the actual high label is supplied at both completed angles and the low transfer applies. The model's high exponent supplies opposite signs. This conclusion does not give an opposite-sign law for an arbitrary genuine physical pair.

## 2. The elementary real-current obstruction

One can ask whether a sign-definite divergence argument with real coordinates alone could make the high labels pay just their unit counts. The following restricted obstruction is independent of the model.

Let $u,v$ be the running nonnegative Green coordinates on $0<u<v<M$ and consider
\[
                     X=A(u,v)\nabla u+B(u,v)\nabla v
\]
with $C^1$ coefficients continuous through the closed triangle. Suppose $\operatorname{div}X\le0$ is required pointwise for every local pair of harmonic functions with arbitrary first derivatives in this triangle. Suppose on the equality side one wants a pure nonnegative flux $A(t,t)=-B(t,t)=c(t)\ge0$, and on the first face $A(0,v)=h(v)$, $B(0,v)=0$. Then necessarily
\[
                         c(t)\le \frac{t}{M}\,h(M),\qquad 0<t<M.     \tag{1}
\]
Indeed the symmetric part of the Jacobian of $(A,B)$ must be nonpositive as a quadratic form by applying the assumption to affine harmonic functions with collinear gradients. Such local derivatives are also possible for logarithms of zero-free holomorphic functions. Integrate this matrix inequality along any chord from $p$ to $q$ in the triangle to obtain
\[
             ((A,B)(p)-(A,B)(q))\cdot(p-q)\le0.
\]
Take $p=(t,t),\ q=(0,M)$ by continuity. The left hand side is $M c(t)-t h(M)$, proving (1). The equality choice $A=v/M,\ B=-u/M$ shows that the bound is sharp for $h(M)=1$.

On actual compacta a full test range reaches heights of order $\log n$ at high contacts, whereas an equality contour has height at most $D_n+C=o(\log n)$. Thus in this pointwise class a bounded price at the top cannot enforce a uniform positive charge of a fixed real meridian on the equality side. This calculation includes the sign problem of replacing the linear weight by a concave power. It does not rule out tests involving the true analytic derivatives, signed phases, or other nonlocal information.
