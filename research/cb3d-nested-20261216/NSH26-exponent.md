# NSH26. The actual second large height has the same signed plane exponent

Continue with the same $N,n$ and fixed additional germ of NSH26-all-heights. After a further loss of probability $o(1/\log N)$, every preselected such germ satisfying the second-large alternative at $\tau_b=\tau_n$ obeys
\[
          p_\sigma(y(\tau_n))=n+o(N),\qquad
          p_\sigma(t)=-\sigma k\Im t/2 .                             \tag{1}
\]
The sign is that of the chosen high window, not chosen separately for $y$. This is stronger than the common logarithmic order. One can also impose (1) on the original $a$. The proof gives the same statement for a fixed finite list of germs. It is not a claim on an unbounded list of continuations. The real differences are not controlled to order one.

## Full early estimate with a square-root cost

Use $h$ a power of two comparable to $N^{3/4}$. Along the base path before $\tau_{n-h}$ one has
$|G_j(1,b)|\le e^{n-h}+O(1)$ for the two **scattered** profiles, where $G_j(t,b)=\sqrt{t-b}\,s_j(t,b)$. On the actual successful event $|b|<1/8$. The data at the initial fixed point satisfy the fixed-$b$ growth bound of R2243, $e^{O(\sqrt T+\log T)}$ on $3/8\le |t|\le T$. Use the propagated equation of NSH26-all-heights for $G_j(t,b)-G_j(1,b)$ with this moving anchor, now on the two-turn log strip and a small fixed enlargement, to $T=4N^{9/8}$. Use $|b|\le1/4$ and an inner strip edge of radius $3/8$.

For holomorphic functions of the test variable the common propagation operator has the improved bound
\[
                      \|W(b_1,b_0)\|\le \exp(C\sqrt T).              \tag{2}
\]
Indeed a product of $j$ of the primitive operators $L_b$ is bounded by $(CT)^j/j!$, since all nested integrals may use the initial segments of the same test path, of length at most $CT$, and $|V(t-b)|$ is uniformly bounded. The analytic strip ensures independence of the chosen paths there. The iteration in the parameter $b$ along a segment gives a second $1/j!$, hence (2) by comparison with the square of the exponential series. This applies in reverse order as well, and the propagators preserve holomorphy.

Use a single adapted initial frame as in (4)–(5) of NSH26-all-heights, truncating the planar clock at $N$. Itô isometry in log-strip area and the interior mean bound now give at $\tau_{n-h}$ on $7/16\le|t|\le 2N^{9/8}$ a supremum of size at most
\[
       \exp\big(n-h+C N^{9/16}+O(\log N)\big)
\]
except for probability $O(N^{-1})$. To spell out the estimate, the product of the initial frame and primitive of the constant function has norm at most $CT e^{C\sqrt T}$. Hence the expected squared area norm of the forcing integral is bounded by $C N (1+\log T)T^2 e^{2(n-h)+C\sqrt T}$. Take a polynomial slack in the square root, use area mean and (2), and include the initial profile and terminal anchor separately. Cauchy on smaller disks gives the same bound for $H_j=\partial_t G_j$ on $1/2\le |t|\le N^{9/8}$. In particular the early logarithmic cost for N135 is at most
\[
                              n-h+o(h).                              \tag{3}
\]
The distinction between the total and scattered quantities is essential at this larger test radius: the plane itself would cost order $N^{9/8}$ at the initial point.

## Last clocks

Up to $\tau_n$ extend $y$ as a time-changed Brownian motion, with an extra stop at $C_0N\log\log N$. The bound (2) of NSH26-all-heights permits $C_0$ with room on the successful event. For estimates averaged in $n$ the process can be constructed in the $b$ clock until reaching this bound or the boundary of the disk $|b|<1/4$. Critical values and zero are polar, and bounded continuation gives the lift at every compact stop. This gives a single stopped process for the block of levels. For the original $a$ one can also stop at $R_0$ as in NSH26-visible, or continue up to the same large upper bound.

The expected total real-part quadratic variation of a stopped $y$ is at most $C N^2(\log\log N)^2$. Since the interval $(\tau_{n-h},\tau_n)$ uses each clock increment at most $h$ times in the sum, its expected $y$ clock averaged over $n$ is at most $C h N(\log\log N)^2$. Thus outside probability $o(1/\log N)$ the following can be imposed, writing $L=\log N$:
\[
 \Delta[y]\le hN L^5,\quad
 \sup_{\tau_{n-h}\le v\le\tau_n}|y(v)-y(\tau_{n-h})|
                    \le (hN)^{1/2} L^4,\quad
 \Delta[b]\le (h L^{2B}/N)^2 .                                       \tag{4}
\]
The displacement bound follows by Brownian maximal inequality after each restart with the clock cutoff, and the $b$ bound is (3) of NSH26-all-heights. All these probability estimates are before conditioning on success. A second large endpoint has $|y(\tau_n)|\ge N/L^{4B}$ by (1) there. Hence $y$ stays above $N/(2L^{4B})$ throughout this last interval since $(hN)^{1/2}L^4=o(N/L^{4B})$. Its upper bound is still $C_0 N\log\log N$.

## Using the true root equation on the entire last interval

Apply the martingale computation of N135 to the scattered field with the moving anchor $y$, inner radius $1/2$, outer radius $N^{9/8}$, and
\[
                        \eta=N^{-9/16}.
\]
The same constants apply as in NSH26-visible, since a center in this band is much farther than $3/\eta$ from either test rim. The factors in the forcing norm involving the square root of the height are polynomial. Use a stop at the band edges and at the clock cutoffs in (4), with the start at $\tau_{n-h}$ restricted by the early bound (3) and the band. If necessary use a slightly larger band to avoid equality at a stop. The drift and bracket budget is
\[
  C(\eta^2 \Delta[y]+\eta^{-2}\Delta[b])
             =O(N^{5/8} L^{4B+5})=o(h) .
\]
The martingale term is $o(h)$ outside probability $o(1/\log N)$ by the maximal inequality with, for example, an $N^{7/10}$ cutoff. The starting area norm costs at most (3) plus $O(\log N)$ since the exponential weight is bounded. Removing the weight at the test radius $1\le|t|\le N^{1/100}$ costs $O(\eta N^{9/8}+1)=O(N^{9/16})$. With
\[
   G_\sigma(y,b)=-\sqrt{y-b}\exp(\sigma ik(y+b)/2)
\]
on the actual continuation, the resulting estimate is
\[
 \log^+\sup_{1\le|t|\le N^{1/100}}|G_\sigma(t,b(\tau_n))|
 \le \max\{n-h+o(h),\ \sup_{\tau_{n-h}\le v\le\tau_n}p_\sigma(y(v))\}
                     +o(h).                                        \tag{5}
\]
The sign $\sigma$ attains the short level $e^n$ on this event by NSH26-visible. The test plane there has size at most $\exp(O(N^{1/100}))$, so the left hand side is at least $n-o(1)$. Thus $p_\sigma(y(\tau_n))\ge n-o(N)$ by (4). For the upper bound use the early estimate just proved with level $n$ in place of $n-h$. The anchor now costs $e^n+O(1)$, and (2) gives $\log^+\sup |G_\sigma|\le n+O(N^{9/16}+\log N)$ on the whole allowed cone except probability $O(N^{-1})$. Evaluating at the true $y$ and using the root equation proves (1). The same argument works with $a$ in place of $y$ throughout the last clocks. This completes the proof.

This calculation consumes the true pure-plane values and separates the aperture only when there actually is a second large root. In the separated low alternative the profile transfer (3) of NSH26-neighbor remains possible. The estimate here cannot be applied to it by a reselection of a large root over its endpoint.
