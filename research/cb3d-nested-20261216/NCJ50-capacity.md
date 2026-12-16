# NCJ50-03. Nondegenerate tangent pressure forces finite angular derivative outside a set of logarithmic capacity zero

Take a true first-loss limit with the all-base comparison of NSP49-01, and suppose the intrinsic limit $H$ is nonconstant. Equivalently for this result use NSP49-02 (1) on the disk, with the nonconstant output test there. Write $f$ for the disk output and $P_i$ for the finitely many active univalent input charts, centered at zero. Then

1. Off a single set of logarithmic capacity zero, $f$ has a finite angular derivative in the sense of Julia and Carathéodory.
2. For **every** output angle, the nonatomic part of the associated positive Clark measure is carried by the same exceptional set. In particular it cannot have a nonzero restriction of finite logarithmic energy. The boundary measure of the upper half-plane height of the final angular map is included, after Cayley change.
3. More precisely the exceptional set is contained in
\[
  \bigcup_i\left\{\xi:\ \limsup_{\substack{|z|\to1\\
                |z-\xi|<(1-|z|)^\gamma}}|P_i(z)|=\infty\right\}       \tag{1}
\]
for a fixed $\gamma>0$. Only compact relative disks in the original problem have been used. No regularity of the input omitted continuum is required.

Here capacity zero means that no probability carried by the indicated set has finite $\iint\log(4/|\xi-\eta|)\,d\sigma(\xi)d\sigma(\eta)$. This conclusion strengthens the length and power-integrability statements of NSP49-02–03 for nondegenerate tangents. It does not assert that every unscaled typical slot has positive price.

## 1. A truncated Green potential of the output

By NSP49-02–03 $f$ is inner and for some $0<s<1$,
\[
          \int_{\partial\mathbb D}(1-|f(r\eta)|^2)^s\,dm(\eta)
                                            \le C (1-r)^s .        \tag{2}
\]
Set $g=\min(\log 2,-\log|f|)$, bounded nonnegative and superharmonic, so $g\asymp1-|f|^2$. Its positive Riesz measure $\mu=-\Delta g/(2\pi)$ is supported on $|f|=1/2$. There is no harmonic remainder:
\[
      g(z)=\int \log\left|\frac{1-\bar a z}{z-a}\right|d\mu(a).
                                                                       \tag{3}
\]
Indeed on concentric smaller disks the Poisson remainder goes to zero locally by (2) and $0\le g\le C(1-|f|^2)^s$. Use monotone convergence of Green kernels, or take regular radii first. The circular average of the kernel at radius $r$ is $-\log\max(r,|a|)$. Thus (2) at $r=1-2^{-n}$ gives
\[
  \int_{1-|a|\le 2^{-n}}(1-|a|)d\mu(a)\le C_1 2^{-sn}.
\]
In particular $\int (1-|a|)^{1-2\gamma}d\mu(a)<\infty$ for any $0<2\gamma<s$.

Take $\xi$ not in (1). In the indicated approach region all $P_i$ are bounded near this point. By NSP49-02 §1, $|f|\to1$ uniformly on that restricted region. Explicitly, at $|f|\le1/2$ the oscillation of its nonconstant test on a fixed relative ball has a strictly positive lower bound, while $(1-|z|^2)|P_i'(z)|\to0$ along every bounded-image sequence by univalence and Koebe. Thus for $a$ in the support of $\mu$ near the rim we have
$|a-\xi|\ge (1-|a|)^\gamma$. Consequently
\[
                        \int \frac{1-|a|}{|\xi-a|^2}d\mu(a)<\infty .  \tag{4}
\]
For $z=r\xi$, $r$ near one, $|z-a|\ge c_\xi|\xi-a|$ on that support. For $|\xi-a|\ge 2(1-r)$ this is immediate, and otherwise $1-|a|\le(2(1-r))^{1/\gamma}=o(1-r)$, giving the same bound by radial separation. The disk Green kernel in (3) is
$\tfrac12\log(1+(1-|z|^2)(1-|a|^2)/|z-a|^2)$. Thus (4) bounds $g(r\xi)/(1-r)$, proving assertion 1 outside (1) by the angular derivative criterion.

## 2. Power approach regions for univalent maps

We include the capacity argument because radial convergence of the $P_i$ alone would not give (4). Fix one $P=P_i$ and suppose a probability $\sigma$ of finite logarithmic energy is carried by its set in (1). There are $z$ in the region with arbitrarily large $|P(z)|$, and by continuity one may select measurably $z=z(\xi)$ with $|P(z)|>2M$, $1-|z|=\delta<1/4$, $|z-\xi|<\delta^\gamma$, using a countable dense list. On the Euclidean disk $B(z,\delta/16)$ one has $|P|>M$ for these choices. In fact $P(0)=0$ and $P$ is univalent, so Koebe on $B(z,\delta)$ gives $\delta|P'(z)|\le4|P(z)|$. The standard growth bound on this same disk gives change at most $4(1/16)(1-1/16)^{-2}|P(z)|<|P(z)|/2$.

Replace each selected point by normalized area on $B(z,\delta/16)$ and average with $\sigma$ to obtain a probability $\nu_M$ on $|P|>M$. Its logarithmic energy is bounded independently of $M$. For clarity, for two inputs distance $d$ apart, if $\max(\delta,\delta')^\gamma<d/4$, their centers are at distance at least $d/2$ and so all pairs in the chosen disks are at distance at least $d/4$. Otherwise the larger disk has radius at least $c_\gamma d^{1/\gamma}$. Averaging the positive logarithm against normalized area on that disk costs at most $C_\gamma+\gamma^{-1}\log(4/d)$ against any point, by rescaling and integrability of the logarithm. This proves the uniform bound by integration, since $\sigma$ has no atoms.

For large $M$ put
\[
          U_M(z)= \min\left(1,
             \frac{(\log|P(z)|-\tfrac12\log M)_+}{\tfrac12\log M}\right).
\]
Its Dirichlet energy on the disk is at most $C/\log M$, by change of variables to $P(z)$ and integration on $\sqrt M<|P|<M$. Also $U_M=0$ on $|z|\le1/2$ eventually. Reflect across the unit circle by $z\mapsto 1/\bar z$ and extend by zero outside radius 2. This gives a compactly supported Sobolev function on the radius-3 disk, with energy at most $2C/\log M$. For example the reflection formula on the annulus follows directly by taking radial lines and using the one-dimensional absolutely continuous representatives of an $H^1$ function on almost every such line; the tangential weak derivative matches by change of variables on each side. No boundary value of $P$ on the exceptional set is needed.

The Dirichlet pairing with $\nu_M$ has norm bounded independently of $M$. Indeed the radius-3 disk Green function on the unit disk is at most $C+\log(4/|z-w|)$. Its averaged energy gives, for bounded area densities by Green's identity and Cauchy–Schwarz,
\[
           \left|\int U_M\,d\nu_M\right|^2
                 \le C_\sigma\int_{|z|<3}|\nabla U_M|^2\,dA.
\]
For the present $\nu_M$ use truncation of its nonnegative area density to a finite bound, and monotone convergence, using positivity of the Green kernel. The left side is one because $U_M=1$ on its support up to a null set. The right side tends to zero, a contradiction. The finite union in (1) is still of capacity zero: restricting any finite-energy probability to a subset of positive mass and renormalizing preserves finite energy.

## 3. Boundary height measures

For an output angle $\alpha$ the positive harmonic function
$u_\alpha=(1-|f|^2)/|\alpha-f|^2$ has a finite positive boundary measure. It is singular by innerness and nonconstant bounded holomorphic uniqueness applied to $\alpha-f$. At measure-a.e. angle $\xi$, $u_\alpha(r\xi)\to\infty$ since the measure has infinite symmetric density there (differentiate Lebesgue measure with respect to the singular measure, then use the local Poisson lower bound). Thus $f(r\xi)\to\alpha$ there. At an angle with finite angular derivative this implies an atom, since $(1-r)u_\alpha(r\xi)\to 2/|f'(\xi)|$ by the radial expansion, and the limit equals twice the point mass by dominated convergence. Thus every nonatomic part is carried by the exceptional set in (1), proving 2.

A nonzero finite-energy submeasure of a diffuse height tangent is therefore an obstruction to *any* nonconstant limiting pressure, even if that pressure is bounded at infinity. For example a submeasure satisfying an upper power bound on masses of centered intervals has finite logarithmic energy by integrating its scale bounds. A nonatomic measure on a capacity-zero compact set is still possible abstractly. No lower growth of the output primitive at infinity, as in NSP49-07, has been assumed.
