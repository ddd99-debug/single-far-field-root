# NHJ27. Bounded-ratio blocks and the two clock integrals for all labels

Use the one-axial-puncture setting of R2243. Take the full reduced swap-invariant marked union of joint curves as in N183 and NMA26-reciprocal, or a swap-invariant closed subunion with unbounded-slope maximum as in N119. There is no bound on projection valence. We use the fixed annulus $1\le |T|\le2$ and the two actual signs and determinations in defining $J,K_n,g_n,\ell_n,\omega_n$ in N187. The Green function is extended by zero on its compactum. Put
\[
  F_n(y)=\sum_{b:(b,y)\ {\rm joint}}g_n(b),\quad
  H(b)=\sum_{y:(b,y)\ {\rm joint}}\log^+ |y|,\qquad
  f_n=f_n(1)=\int H\,d\omega_n,\quad
  \alpha_n=\mu_n\{|y|>1\},
\]
where $\mu_n$ counts the heights over $\omega_n$ with projection multiplicity, as in NMA26. Let $D_n=1+\log(1/\ell_n)$.

## Choosing comparable blocks

There are arbitrarily large dyadic $N$ such that
\[
   D_{2N}-D_{N/2}\le 1,\qquad f_{2N}\le C_0 f_{N/2}.                 \tag{1}
\]
On these blocks put $q_N=f_{2N}/\log N$. Then for $N\le n\le2N$,
\[
      \alpha_n\asymp q_N,\qquad
                 D_{2N}/\log N=o(q_N).                               \tag{2}
\]
For every fixed sufficiently large $M$ we also have
\[
 \mu_n\{|y|>M N\}
       \le C\,\frac{1+\log M}{M}\alpha_n+O(e^{-cn}) .               \tag{3}
\]

Here are details including the crude growth input needed for (1). NMA26-reciprocal proves
\[
 f_n(B)=\int_{|y|>B}\log(|y|/B)d\mu_n(y)
       =\frac1{2\pi}\int F_n(Be^{i\phi})d\phi
\]
and $f_n/D_n\to\infty$ by (8) there. Monotonicity in $n$ follows from that of $g_n$. NMA26-price gives $f_n\asymp(\log n)\alpha_n$, by using any fixed $0<\gamma<1/2$ in its moving-band lower bound. Its cone argument with $M_0$ fixed and sufficiently large gives $f_n(M_0 n)\le C\alpha_n+O(e^{-cn})$. For $r\ge M_0 n$, the same proof gives $F_n(y)\le C e^{-cn}$ on $|y|=r,\ |\Im y|\ge4r/(kM_0)$ with an exponentially decreasing bound in $r$, and on enlarging $r$ the excluded angular fraction can be taken smaller. More precisely for the use here take $r=MN/2$ and use the excluded belt $|\Im y|< 4n/k$. The $C\sqrt r$ cost in (4) of NMA26-price is $o(n)$ for each fixed $M$. Divide by the growing plane as there. Off the belt the resulting bound is $C e^{-cn}$ for all sufficiently large $N$ depending on $M$; on the belt it is $3 f_n(r/2)$ by Poisson comparison. For $M$ large enough $r/2\ge M_0 n$, and hence $f_n(r)\le (C/M)\alpha_n+O(e^{-cn})$. This gives (3) with room by the reciprocal formula. Only fixed $M$ followed by large $N$ is intended.

For a crude polynomial bound, at a radial limit $b=\Phi_n(e^{i\theta})$ put
\[
 A_n(\theta)=\int_{1/2}^1|\Phi_n'(v e^{i\theta})|^2\,dv,\qquad
 {\bf E} A_n\le C\ell_n^2 .
\]
Here $\Phi_n$ maps the disk to the exterior with pole at zero. The scattered profile bound (4) of NMA26-price and its small-radius annular extension in NMA26-reciprocal give
\[
 \sup_{1/2\le |t|\le 4M N} |Z_\sigma(t,b)|
           \le e^{C_M N}(1+\sqrt{A_n})
\]
on both marks for either total entry. Indeed start the radial path where $|b|$ is in a fixed compact annulus below $1/4$, with bounded initial data cost $e^{C\sqrt{|t|}+C}$ for the scattered term. Use the double ordered integrals there and length at most $C(1+\sqrt{A_n})$. The extra plane factor costs at most $e^{C_M N}$. The short test supplies one sign of modulus $e^n$ at an interior test mark. The double-annulus Jensen argument of NMA26-price, with the comparison points $1\le |y|\le MN$, now bounds their number by
\[
             C_M\log N\big(N+1+\log(1+A_n)\big).                    \tag{4}
\]
Its second moment in $\omega_n$ is $O_M(N^2\log^2 N)$. The same argument applies at each large individual $n$, without (1). Absorb (3) with fixed large $M$ to obtain $\alpha_n=O(n\log n)$ and $f_n=O(n\log^2 n)$. Now $D_n=o(\log n)$ by the puncture growth bound of N183, valid for the fixed tests by the $T=1$ lower bound. Along the dyadic sequence the number of failures of the first condition of (1) in the first $j$ indices is $o(j)$ by monotonicity. For fixed $C_0$ large the failures of the second are fewer than $j/2$ eventually by telescoping the nonnegative increments of $\log f$. This proves (1),(2).

## Starting and enumerating all lifts

Start planar Brownian motion $b$ with a smooth radial probability density supported on $1<|b|<2$. Use its usual real-part clock and write $\tau_j$ for first hit of $K_j$. The law of $b(\tau_j)$ is exactly $\omega_j$ by harmonic mean in the exterior, and $\tau_j$ is finite almost surely. All roots at the starting point can be enumerated measurably, for instance by local regular inverse germs on a countable chart cover, retaining each marked point once. The projection critical values, singular values of the locally normalized incidence and collisions of distinct local projected values other than germ identities form a countable polar set on compact punctured coordinate ranges and then by exhaustion. Marks are kept even when the base coordinates agree. Ordinary projected inverse charts suffice away from these exceptional values.

Almost surely the countable processes $y_i$ started from these germs account for **all** marked roots at every time up to $\tau_{2N}$, including the later stopping times used below. In the forward direction a compact piece of the $b$ path stays away from zero and infinity, hence $y_i$ is bounded there by R2243. Localizing in such base annuli, the time-changed planar $y_i$ motion has a limit at a finite possible loss, and cannot reach 0 by polarity. Compact normalization continues it. For surjectivity at every time first argue at each rational deterministic $t>0$ for the unrestricted Brownian path, which may be continued after the stops. Conditional on $b(t)$ its reverse to time zero is absolutely continuous with respect to Brownian motion from $b(t)$ on that whole interval. The density is the initial planar density evaluated at the reverse terminal point divided by its heat evolution at $b(t)$, by the symmetric transition kernels. The same lifting argument therefore applies to all countably many labels there in reverse. Any label at a positive random time can be continued a short distance backwards in an ordinary inverse chart to a rational time, so is also accounted for. This argument is why a randomized initial density was used. It does not assume finite valence or ordinary covering through the puncture.

## The clock estimates

Fix $0<\gamma<1/2$ and a large fixed $M$. Write
\[
 {\cal I}_i(v)=\mathbf1_{\{N^\gamma/2\le |y_i(v)|\le 2MN\}} .
\]
In the next bounds all sums are over the entire countable list. The following expectations hold on the blocks (1):
\[
\begin{split}
 {\bf E}\sum_i\int_{\tau_{N/2}}^{\tau_{2N}} {\cal I}_i\,d[b]
       &=o(q_N),\\
 {\bf E}\sum_i\int_0^{\tau_{2N}}{\cal I}_i\,d[y_i]
       &\le C_M N^2 q_N,\\
 {\bf E}\sum_i\int_0^{\tau_{2N}}
                  {\cal I}_i\,\frac{d[y_i]}{|y_i|^2}
       &\le C_M(\log N)^2 q_N.                                      \tag{5}
\end{split}
\]
The brackets are those of the real parts, so $d[y_i]=|y_i'(b)|^2d[b]$ locally. By the uniform escape property all active $b$ lie in $|b|\le\delta_N\to0$.

In that disk the expected occupation density before $\tau_j$ is a universal constant times $g_j(b)$. Indeed the symmetric killed Green function averaged in the starting variable over the radial distribution gives its value at infinity by exterior harmonic mean; the standard Brownian Green normalization introduces only that constant. Equivalently apply the disk map of N183 to both variables, use the disk Green function and return by the area clock. The occupation after $\tau_{N/2}$ and before $\tau_{2N}$ uses the difference $g_{2N}-g_{N/2}$.

On the exterior of $K_{2N}$, at $b=\Phi_{2N}(z)$ with $|z|=r$,
\[
                    H(b)\le \frac{1+r}{1-r} f_{2N}.                  \tag{6}
\]
Indeed $H$ is locally a finite sum of nonnegative subharmonic traces by compact normalization, and is zero near infinity by the escape bound. On circles $|z|=e^{-\delta}$ its mean is the truncated reciprocal quantity $f_{2N,\delta}(1)\le f_{2N}$ of NMA26-reciprocal. Use the interior Poisson majorant and let $\delta\downarrow0$. There is no boundary integrability assumption in this step.

The product of the factor in (6) with $g_{2N}-g_{N/2}$ is bounded uniformly. For $r>1/2$ use $g_{2N}=-\log r$. Elsewhere the difference is bounded by $C+D_{2N}-D_{N/2}$, from the uniform comparisons
\[
  \log^+(|b|/\ell_j)\le g_j(b)\le C+\log^+(|b|/\ell_j)
\]
which follow from inclusion and N183 (4), including the expansion at zero of the inverse exterior parametrization. Thus $\sum_i{\cal I}_i\le C_\gamma H(b)/\log N$ and area integration in $|b|\le\delta_N$ give $O_\gamma(\delta_N^2 q_N)$ in the first line of (5).

For the other two estimates change area from $b$ to $y$ on the normalization. The Jacobian is precisely $|y_i'(b)|^2$ and the sum of the remaining Green functions is $F_{2N}(y)$. This change uses nonnegative integrands, local charts away from polar branch values, and exhaustion. The last line follows by integrating $f_{2N}(r)\le f_{2N}$ against $dr/r$ on the band. For the middle line, the reciprocal formula, (2) and the bound $f_{2N}(2M_0N)\le C\alpha_{2N}+O(e^{-cN})$ give
\[
 f_{2N}(r)\le C q_N(1+\log^+(2M_0N/r))\qquad(r\ge1).
\]
Integration against $r\,dr$ proves (5). The ordinary total variation of a sample path, or a deterministic estimate of the derivative of a multivalued inverse, is not required.
