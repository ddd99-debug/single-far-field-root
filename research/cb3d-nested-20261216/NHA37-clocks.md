# NHA37-02. Occupation in the full derivative profile and a forward record estimate

Use NHA37-reverse, with the same freely specified $q\in[N,2N]$ and $N=2^j$. Let $\theta_q$ be the first $a_\sigma(X)=q$. On $\{\theta_q\le\tau\}$ define the distant-history shortage
\[
 B_q=\left(q-\max\{N,\sup_{s\le\theta_q}(-\sigma k\Im Y_s/2+\tfrac12\log N)\}\right)_+ .
\]
For every fixed $0<c<M<\infty$ and $L_N=o(N^{1/3})$ on selected dyadic blocks,
\[
 \frac1N\int_N^{2N}\mathbf E
  \mathbf1_{\{\theta_q\le\tau,\ cN\le |Y_{\theta_q}|\le M N\}}\min(B_q,L_N)\,dq=o(1).     \tag{1}
\]
A competing earlier stop may be inserted. This is a truncated absolute estimate. It is not the forward comparison at a competition-selected winning record in N243.

## 1. A fixed physical profile across the whole dyadic block

Choose $M_1>4M+10$ fixed and use the two-turn cone $\mathcal V=\{1/4<|t|<M_1 N\}$ for $G,H$ of the chosen sign. Fix the small disk $0<|b|<r_*$ of NHA37-reverse. Define
\[
 S_N(b)=N^{1/2}\|H(\cdot,b)\|_{L^4(\mathcal V)},\qquad
 P_N(b)=\log^+ S_N(b).
\]
The norm integrates both turns with ordinary area, independently of the initial mark. At $|b|=r_*$ it has logarithm $O(\sqrt N+\log N)$. From NHA37-01 (2) one has on the exterior of $K_q^\sigma$
\[
 P_N(b)\le q+C_M+U_q(b)-c_* q g_q^\sigma(b)/D_q.                         \tag{2}
\]
For $1\le|w|\le MN$ and a compatible path on the two-turn cone,
\[
 |G(w,b)-G(t_0,b)|\le C_M S_N(b),\qquad 1\le|t_0|\le 2 .
\]
Indeed on the intermediate radii area mean on disks of radius proportional to $|t|$ gives $|H|\le C|t|^{-1/2}\|H\|_4$. Integrate along radial and circular pieces, with up to two turns. At the short hit use a maximizing $t_0$ and determination. If $B_q>T$, then the true anchor at $w=Y_{\theta_q}$ has modulus at most $C_M e^{q-T}$, whereas $|G(t_0,X_{\theta_q})|\ge e^q-C$ by boundedness of the short plane. Thus for sufficiently large $T$,
\[
                    P_N(X_{\theta_q})\ge q-C_M.                       \tag{3}
\]

## 2. Two clock bounds, with the first using occupation only near the profile layer

For dyadic $T\ge T_0$ up to $N/8$ use the set of times before $\theta_q\wedge\tau$ where $X$ is in the small disk, $|P_N(X)-q|\le 2T$, and $U_q(X)\le T$. Denote the accumulated real brackets $[X],[Y]$ there by $A_{q,T},B'_{q,T}$ respectively. These are times in the original filtration. Outside the event $\sup U_q>T$, the upper profile bound $P_N\le q+2T$ holds before the stop, for $T_0$ large fixed. The maximal exceptional event satisfies
\[
  \frac1N\int_N^{2N}\sum_{T\ge T_0}T\Pr(\sup U_q>T)\,dq=o(1)
\]
on the blocks of NHA37-01 by (3) there and $p>1$.

For $X$ the Green occupation density up to its own contact is bounded by $C g_q^\sigma$ inside the physical small disk from the fixed compact starts. This follows by stopping first at an intervening circle with bounded hitting density, then using the Green kernel from the rotation-invariant start there. The disk can be made smaller initially than the starting radii. By (2) the Green weight on the layer is at most $C D_q T/N$, so
\[
 \mathbf E A_{q,T}\le C D_q\,\frac{T}{N}\,
       \operatorname{area}\{0<|b|<r_*: |P_N(b)-q|\le 2T\}.
\]
It follows for a common selection of the blocks that
\[
 \frac1N\int_N^{2N}\sum_{T_0\le T\le N/8}
                 \frac{N^2}{T^2}\mathbf E A_{q,T}\,dq=o(1).           \tag{4}
\]
Here are details of that selection. At a fixed $b$ in the area integral, $q$ ranges over length at most $4T$, and $P_N(b)$ is comparable to $N$. The total dyadic cost at a given $N$ after integrating $q$ and dividing by $N$ is at most $C\log N$ times the integral of $D_{2N}$ on the union of these physical layers. A fixed $b$ might a priori belong to many blocks because $P_N$ depends on $N$. The following two bounds resolve this issue.


First, omit from the area computation $g_q^\sigma(b)<e^{-N}$. By the original Green occupation bound this costs at most $O(N^2e^{-N})$ in (4). For any remaining occurrence, a radial path in the exterior disk to $b$ from a fixed compact punctured annulus of physical starts has length $O(N+1)$ and $J_\sigma\le e^q$ along the path. Indeed use the start $|z|=C_0\ell_q$ of NDT28-area, keeping the small parameter in $|b|<1/16$, and the derivative bound $C/(1-|z|)$ on $1/2\le |z|<1$ from boundedness. The earlier portion has bounded length by distortion near the pole. Propagating on this path to any larger testing radius $M_1 N'$ by the ordered-integral estimate used in NHA37-01 gives
\[
             P_{N'}(b)\le 2N+C_M\sqrt {N'}+C_M\log(N'+N).
\]
Thus the same $b$ cannot contribute to any $N'\ge8N$ for late blocks.

Second, if $P_N(b)\ge N/2$, radial propagation from the **physical** circle of radius $r_*$ along the segment to $b$ forces some point of this segment to have $\log J_\sigma\ge N/3$. Otherwise the same ordered propagation gives at most $N/3+C_M\sqrt N+C_M\log N$. Hence $|b|\le\ell_{N/3}$. The maximum of $\log J_\sigma$ on a circle is convex in $\log(1/r)$ by the annulus maximum principle, including the locally holomorphic radial determinations. At large levels it is increasing and its inverse is concave. It follows that $D_{2N}\le C D_{N/3}\le C(1+\log(1/|b|))$ on this layer.

Multiplying the block means on the left of (4) by $1/j$ thus gives a summable sequence by integration against $C(1+\log(1/|b|))dA(b)$ with bounded overlap. Both bounds were used only at points in the Green occupation integral. One may intersect the corresponding full-density selection in the weighting $1/j$ with the selection for (3) of NHA37-01.

For the $Y$ clock we have
\[
           \frac1N\int_N^{2N}\mathbf E B'_{q,T}\,dq\le C T N .          \tag{5}
\]
Indeed drop all restrictions in the indicator except $|P_N(X)-q|\le2T$ and the global stop at $2N$ of N243. A common underlying motion up to this latter stop is permitted. The range of $q$ at each time costs $4T$, and the expected $Y$ clock is bounded by $C N^2$ by stopping in the strip. Both clock arguments count visits before contact, without a requirement that the path remains near a particular radial ray or that a last entrance be a stopping time.

## 3. Growth during the final profile interval

On the event of (1) with $B_q>T$, take the last passage of $P_N(X)=q-T/4$ before $\theta_q$, for $T_0$ large enough to use (3). Such a passage exists since the initial and entry-circle costs are $O(\sqrt N+\log N)$. Ignore $\sup U_q>T$. The interval is contained in the layer used in (4)–(5). If at any time in this interval $Y$ is outside
\[
                     cN/2<|Y|<(M+1)N ,
\]
the oscillation of the integral of the layer indicator against $dY$ is at least $c' N$. Its probability is bounded by $C\mathbf E B'_{q,T}/N^2$ using the maximal inequality on that integral over the whole stopped path.

In the remaining case the anchor $G(Y,X)$ throughout the interval has modulus at most $C_M e^{q-T}$. Use the smoothed cone distance $\mathscr D(Y,t)$ of N135 with $\eta=\delta T/N$ for a fixed sufficiently small $\delta>0$. The smoothing radius $1/\eta$ fits in the band margins for $T\ge T_0$ after increasing $T_0$. The fixed inner radius $1/4$ is admissible by the same proof, since $X$ stays in the small disk and the constants can depend on the inner radius. Define
\[
 E=N^2\int_{\mathcal V}|H(t,X)|^4 e^{-4\eta\mathscr D(Y,t)}\,dA(t),
       \qquad D_0=e^{4(q-T/2)} .
\]
At the earlier endpoint $E^{1/4}\le e^{q-T/4}$. At the terminal endpoint it is at least $e^{q-C_M-C_M\delta T}$ by (3) and the diameter bound in the cone. Thus $\log(E+D_0)$ increases by at least $c' T$, choosing $\delta$ small and then $T_0$ large.

In the band with the anchor bound, N135 (3) gives in weighted fourth norm
\[
  N^{1/2}\|V G\| \le C_M\eta^{-1}
        \left(E^{1/4}+\sqrt{\eta N} e^{q-T}\right)
  \le C_M\eta^{-1}(E+D_0)^{1/4}.
\]
The factor $N^{1/2}$ outside the norm is necessary for a bound without a polynomial logarithmic loss. Since $dH=VG\,dX$ on the actual branch, the calculation of N135 (5) bounds the drift of $\log(E+D_0)$ from above and the bracket of its martingale part by
$C_M(\eta^2 d[Y]+\eta^{-2} d[X])$.
For the last-entrance issue, multiply that martingale integrand by the indicators of the layer, the band and the current anchor bound, and integrate over all times up to the stop. The latter bound can be taken as $|G(Y,X)|\le C_M e^{q-T}$ with a fixed large $C_M$. The oscillation of this adapted integral bounds the required martingale increment on the chosen interval. Charts and cone marks can be stopped first on compact exhaustions as in N135. No selection of a future root enters the martingale.

Consequently Markov applied to the drift bound and the martingale maximal inequality bound the probability of the event under consideration by
\[
 C_M\left(
       \frac{N^2}{T^3}\mathbf E A_{q,T}
            +\frac{T}{N^2}\mathbf E B'_{q,T}\right)
       +\Pr(\sup U_q>T).
\]
The earlier displacement exception is included. Multiply by $T$, sum over dyadic $T\le L_N$, and average over $q$. Equation (4) makes the first cost $o(1)$, and (5) bounds the second by $C_M L_N^3/N=o(1)$. The maximal error was handled above. The bounded first range $T<T_0$ costs $o(1)$ by the probability of reaching $|Y|\ge cN$ before the $2N$ gate as in NHA37-01. This proves (1).

The price in (5) is the limitation of this argument. The process may accumulate substantial $Y$ clock while paying little $X$ clock. The calculation proves neither an uncapped mean nor a moment at the last level selected by a competing gate.
