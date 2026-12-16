# NUP52-08. A suffix Green bound at arbitrary tilt, exponential-depth prices and compulsory earlier death

Consider any one actual finite directed marked-to-marked path in the expanding one-sheet alternative with the regular data of N347, N386 and N388. Write $u=w_0,\ldots,w_m=y$, $s_i=\Im w_i$. Here $m$ denotes the chosen path length, not necessarily the minimum. Stop the ordinary trial as in NUP52-06 §1, including true first death (possibly only a proper dying block), angular and state exits and an upper level $s_m=R$. Start at $s_m=h>0$. Use the probability tilted by the stopped $s_m/h$, denoting its expectation by $\mathbb E^+$. The results below use the finite **forward** degree and do not require finite inverse degree.

## 1. Expected physical clocks do not cost the ratio $R/h$

Suppose each angular slot is restricted until stopping to a specified small box. Let $E_i$ be the area of its univalent physical image. Then for the scalar planar clock $T_i$ of its physical position $a_i$ one has
\[
                         \mathbb E^+ T_i\le C_m E_i .               \tag{1}
\]
First, on $|y-y_0|<h/2$ the density at the current time is at most $3/2$. The expected **unweighted** full clock is $\le C E_i$ by heat-kernel iteration in the physical domain, as in NUP52-04 (3). This handles the singular part without evaluating an inverse derivative at the starting point.

Elsewhere, take $y$ as the planar Brownian clock. At an ordinary projected point $v$ the squared derivative $|da_i/dy|^2$ of the actual motion is bounded by the sum over all ordered suffixes $w_i\to\cdots\to v$ in the specified boxes. Denote that sum by $D_i(v)$. As in NUP52-01 §1 it is measurable off a polar set of projection critical values and
\[
                           \int D_i(v)\,dA(v)\le d^{m-i} E_i
\]
by changing variables to $w_i$ and using the forward degree $d$. No earlier histories are counted in the multiplicity. For $i=m$ use the single physical derivative. Complete the $y$ projection to ordinary upper half-plane exit. By conditional tilt at the current time and the occupation formula, the remaining part of $\mathbb E^+T_i$ is bounded by
\[
             \int_{|v-y_0|\ge h/2} G_{\mathbb H}(y_0,v)
                                     \frac{\Im v}{h} D_i(v)\,dA(v).
\]
Here $G_{\mathbb H}(y_0,v)= (2\pi)^{-1}\log(1+4h\Im v/|v-y_0|^2)$ for Brownian generator $\Delta/2$. On that region $G_{\mathbb H}\Im v/h\le C(\Im v)^2/|v-y_0|^2\le C'$ since $\Im v\le |v-y_0|+h$. This proves (1). The projection may encounter different suffixes on different visits; use of their positive sum justifies the estimate without selecting one as a function of $v$. All occupation comparisons may first be made before ordinary compact stops and then exhausted.

## 2. The entire state in the tilted law

For the N347 state $Z$ in its fixed regular buffers,
\[
       \mathbb E^+\sup_t\|Z_t-Z_0\|
            \le C_m\left[\left(\sum E_i\right)
                              (1+\log(R/h))\right]^{1/2}.          \tag{2}
\]
Indeed under the tilted law each unweighted continuous local martingale $M$ has drift $d\langle M,s_m\rangle/s_m$, by integration by parts against the density martingale up to positive lower cutoffs. Its centered local martingale retains the bracket. Applied to $\log s_m$, Itô's formula now gives
\[
             \mathbb E^+\int\frac{d\langle s_m\rangle}{s_m^2}
                                      \le2\log(R/h)
\]
by stopping first at finite clock and positive lower levels, then taking limits. A zero terminal $s_m$ has tilted probability zero. The state has trace bracket dominated by $C\sum dT_i$ by the finite-driver equation. Its centered martingale part has expected maximum $\le C(\sum E_i)^{1/2}$ by (1). The pathwise total norm of the drift is bounded by the square root of the product of trace bracket and the displayed integral, by Cauchy–Schwarz for the bracket densities. Applying Cauchy–Schwarz in expectation proves (2). This argument does not require pathwise derivative bounds in the angular variables.

## 3. Exponential-depth price and the actual earlier-death alternative

At a typical observed path use the same accessibility and buffer requirements as NUP52-06. For a **shortest** directed return the conclusion (1) of that note holds with
\[
                         \delta_B(r)=e^{-B/r}                       \tag{3}
\]
for every fixed $B>0$. More generally one can use any lower height for which $E(r)\log^+(r^3/h)\to0$, with $E(r)$ the maximum physical area of the enlarged angular boxes of radius $O(r)$.

To check this, repeat the contradiction of NUP52-06. On the initial rise to $r^3$ when needed, the factor on the horizontal strip exceptions costs at most $r^3/h$ and is harmless in (3). For the stated more general variant use (2) also for each angular coordinate, with its strip area $O(r^4)$, to bound its expected tilted displacement by $O(r^2\sqrt{1+\log(r^3/h)})$. In this more general variant require also $r^2\log^+(r^3/h)\to0$ so the crossing of distance $r$ is negligible; this extra requirement is automatic in (3). For the physical states apply (2) with $E_i=o(r)$ from the typical angular area estimate. The initial state displacement tends to zero in tilted probability. All subsequent rises and the first-moving-slot contradiction in NUP52-06 are unchanged. For precision, the general variant has **both** smallness requirements just specified.

For a longer path one obtains the following statement at arbitrary accessible regular starts in these neighborhoods, without the assumption that they are the original typical radial starts. Suppose
\[
  Z_n\to Z_*,\qquad\max|w_i|\le C r_n,\qquad
  h_n=s_m\ge e^{-B/r_n},\qquad s_0/h_n\to0 .
\]
For every sufficiently small fixed $R>0$, under the weighted first-rise trial of NUP52-06 §§1–2 modified as above, the probability of reaching $R$ before a true earlier death or a charged buffer stop tends to **zero**. In fact if success has positive limsup, NUP52-06 §§3–4 work on that positive subevent without any shortest assumption. For the prefix residual nonidentity in the general case use N386 and N388: their arbitrarily small nonzero tests in the ordinary component rule out identical vanishing just as N376 does. Accessibility is essential for identifying that component. All horizontal and state stop probabilities through $R$ have total tilted bound $\le C R^{1/16}+o(1)$ as before. Consequently, in the limit $n\to\infty$ then $R\downarrow0$, a proper earlier death carries asymptotically **all** the terminal tilted mass. In the original law this means the expectation of $s_m(\mathrm{death})/h_n$ on that first-loss event tends to one in these successive limits. By order, the dying slots form an initial block and the first survivor is a genuine ordinary opposite of the last dying slot, with the original initial mark still present. Thus the block gives an actual shorter return. No microscopic earlier death with positive $s_m$ may be dropped from this account.

For comparison with N396, this assertion applies to accessible uniformized interior histories at a marked-to-marked path where the degree, area and component controls apply. Its estimate need not be obtained by moving a typical radial center and declaring that every such displaced center has the same limiting angle data. Conversely it gives no impossibility for the shorter returns that pay the weighted amount. It does not apply directly at an unmarked final slot without a regular state equation and the independent frozen prefix tests.
