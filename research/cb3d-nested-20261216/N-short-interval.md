# N217. A final short interval and a power bound for misses of the two banks

Use the one-puncture premises and actual fixed short-test compacta of N213. Work first in the **unweighted** law of the $X$ motion from a smooth rotationally invariant density on a sufficiently large compact annulus. All height labels $Y$ are followed as in NHJ27-clocks. The time $\tau_j$ is the first $X$ hit of $K_j$. The following selection can be added to the levels $m$ of N213 at both ends and at any finite number of fixed positive multiples.

Put $h=m^{3/4}$. Outside an event of probability $O(m^{-c})$ for some $c>0$, if the contact over $X_{\tau_m}$ has a marked height $|Y_{\tau_m}|>1$, then it has only one, and on the entire interval $I=[\tau_{m-h},\tau_m]$ this height satisfies
\[
  \sup_I |Y-Y_{\tau_m}|\le m^{0.94},\qquad
       \left|\tfrac k2|\Im Y|-m\right|\le C m^{0.94},
       \qquad |Y|\le 2m^{1.01}.                                      \tag{1}
\]
For the sign $\sigma$ with $-\sigma\Im Y>0$ the actual **opposite** short-test weighted total has modulus at most $e^{m-h/2}$ over the whole interval, on both determinations. Any high label at $m$ already exists throughout this interval on the actual marked joint normalization. The bound is at the scale of the strip, not the unit precision of NDT28-phase. It is the power error in probability that matters.

## 1. The short $X$ clock

Use $z=\Phi_m^{-1}(X)$. At $\tau_{m-h}$ the log deficit is $h$. By NDT28-area (1) and its early-arc harmonic bound,
\[
               1-|z|\le C D_m m^{-1/4}.                             \tag{2}
\]
Indeed $X$ is small at this earlier contact and outside $K_m$; parameters of radius below $1/2$ in the small physical disk have deficit $\ge c m/D_m$ by the fixed-test interpolation starting at $C_*\ell_m$ (choose the start small enough in physical radius, but fixed). The earlier contact has magnitude tending to zero, so cannot lie before that start.

Put $u=m^{-0.24}$. Apart from a power-small probability the whole disk path on $I$ stays within $u$ of its starting position. This uses the elementary $C(1-|z|)/u$ disk exit bound from (2). For a proof, if the path first reaches displacement $u$, the probability that its eventual boundary value has displacement at least $c_0 u$ from the start is bounded below by an absolute constant by the Poisson kernel there. The latter exit probability from the original point is at most $C(1-|z|)/u$ by the same kernel.

For all angles apart from measure $O(m^{-c})$ the derivative bound of NFA28-gap (2) holds with $\eta=1/100$ at all depths $\le 10u$. At each visited point of depth $r\le 2u$ an angular interval of radius $r$ about its argument contains such a good angle, apart from another power-small path event. Otherwise its Poisson probability of eventual exit at a bad angle is at least a fixed constant. Apply the martingale maximal inequality from the original start, whose total angular exit law is uniform. By fixed hyperbolic distortion this point can be connected to depth $5u$ along that good ray, including an initial transverse arc, at physical length $\le C\ell_m u^{1-\eta}$. At depth $5u$ the parameters needed to join all these paths are at mutual angular distances $O(u)$, so distortion from one good angle gives the same cost there. The terminal point itself has good angle with the stated probability. The $X$ motion on $I$ therefore has diameter $O(\ell_m u^{1-\eta})$, in particular $O(m^{-0.23})$. By stopping at displacement $m^{-0.22}$ from its initial value and using the mean Brownian exit time we get
\[
                       [X]_I\le m^{-0.42}                           \tag{3}
\]
except at power-small probability. Brackets refer to real parts.

## 2. Whole-list height clocks

Use the band $m^{0.95}\le |Y|\le 4m^{1.01}$. By the occupation and area change of NHJ27-clocks,
\[
 \mathbb E\sum_Y\int_I\mathbf1_{\rm band}\,d[Y]
        \le C\int_{\rm band}(F_m(y)-F_{m-h}(y))\,dA(y).              \tag{4}
\]
The occupation of each base point in the active disk is exactly a universal multiple of $g_m-g_{m-h}$. The inverse count after area change is nonnegative and uses the actual marked fibers. All active base points are in that disk for large $m$ by escape. On a dyadic interval $M\le m\le2M$ integrate the right side, enlarging the band to $1\le |y|\le 10M^{1.01}$ and replacing $h$ in that bound by $2M^{3/4}$. Monotonicity and cancellation of translates in $m$ bound this integral by
\[
 C M^{3/4}\int_{1\le |y|\le 10M^{1.01}}F_{2M}(y)\,dA(y)
                   \le C M^{2.77}\log M
\]
by NMA26-reciprocal and NFA28-gap. Consequently (4) is at most $m^{1.79}$ except for a fraction $O(M^{-0.02}\log M)$ of each dyadic interval. The removed sets have finite measure in $dm/(m\log m)$ even after any fixed dilation. This proves the advertised selection.

By Markov the total tested clock is $\le m^{1.82}$ apart from a power-small event. The sum over all labels of the stochastic integrals of their band indicators against each of the two coordinate increments, taking **squared suprema before summing**, has expectation $\le C m^{1.79}$ by the martingale maximal inequality. Hence, outside a power-small event, on every connected time interval staying in the band every height moves by at most $m^{0.94}$. Use the countable enumeration at the ordinary initial time as in NHJ27-clocks. No inverse weights have been assigned to a single favorite label.

The terminal height count in $1<|Y|\le m^{0.96}$ and any excess over one above 1 are power-small in expectation by NFA28-gap. The tail count for $|Y|>m^{1.01}$ is also power-small: in NMA26-price on the circle of radius $m^{1.01}/2$ the growing plane gives $F_m\le C e^{-c m}$ outside $|\Im y|\le 4m/k$, since the square-root cost is $o(m)$. The remaining belt has angular fraction $O(m^{-0.01})$ and the Poisson bound there is $O(f_m)=O(\log m)$. Apply the radial reciprocal formula to bound the count by this mean divided by $\log 2$. The surviving terminal height must therefore have stayed in the band throughout $I$, by its distance from either edge and the displacement estimate. We now have the first and last bounds in (1) and the clock bound for that label.

## 3. The physical cost of the earlier contact

At the contact $j=m-h$ the weighted scattered derivative
$H_\pm(t,X)=\partial_t(\sqrt{t-X}\,s_\pm(t,X))$ has
\[
 \log^+\sup_{1/4\le |t|\le 20 m^{1.01}}
       |H_\pm(t,X_{\tau_j})|\le j+C m^{0.51}                        \tag{5}
\]
on the double cone except at power-small probability. This is the scattered-profile propagation in NMA26-price (4), using the actual short anchor, an inner test radius $1/8$ and the fixed compact start well inside $|X|<1/16$. The ordered integral estimate costs $\exp(C m^{0.505})$; length of the later path is at most $m$ off angular measure $O(m^{-2})$ by the area bound there. Use a slightly larger cone and Cauchy to include the derivative. At $j=m$ the same estimate for both scattered terms and the true plane relation give
\[
                      \tfrac k2|\Im Y_{\tau_m}|\le m+C m^{0.51}.      \tag{6}
\]

Now apply the calculation of N135 with $b=X,\ a=Y$ on $I$, test cone $1/4<|t|<20m^{1.01}$, and smoothing parameter $\eta=m^{-0.55}$. Here the inner radius $1/4$ is allowed because $X=o(1)$ throughout the interval in the preceding estimates. Stop the argument also at $|X|=1/16$, band exit and the clock bounds. The constants in the weighted primitive estimate N135 (3) remain uniform: the smoothing disk has radius $m^{0.55}$ at a center of modulus $\ge m^{0.95}$ and $\le4m^{1.01}$, with the same outer margin. The detour inside a fixed small radius costs a bounded length and the path can be chosen at fixed positive distance from $|t|=1/4$ until reaching the target's last radial portion. The operator $V$ is bounded on the cone. Applying (5) of N135 now costs at most
\[
         C(\eta^2 m^{1.82}+\eta^{-2}m^{-0.42})
                    \le C(m^{0.72}+m^{0.68}).
\]
The log martingale has at most this same bound on its quadratic variation. Its supremum in absolute value exceeds $m^{0.73}$ at power-small probability by the maximal inequality. These estimates may be imposed on **every** starting band label with its own stops. Their expected number at the earlier level is $O(1)$ since each costs at least $0.95\log m$ in $f_{m-h}$. In particular no future choice of the starting label enters any stochastic equation.

Removing the weights in the fixed short test costs $O(\eta m^{1.01}+1)$ in logarithms; all polynomial factors in N135 cost $O(\log m)$. Integrate the derivative from the actual height $Y$ using the true plane value there, and add the bounded short-test plane. Uniformly on $I$, for both signs, we obtain
\[
 \log^+\sup_{1\le |t|\le2,\ {\rm marks}} |Z_\sigma(t,X)|
       \le \max\{m-h+C m^{0.51},\ \sup_I(-\sigma k\Im Y/2)\}
                                             +O(m^{0.73}).          \tag{7}
\]
This uses the physical mixed differential $dH_\sigma=V G_\sigma dX$ with its anchor $G_\sigma(Y,X)=-\sqrt{Y-X}\,\exp(\sigma ik(Y+X)/2)$, not a derivative equation for the free plane imposed on a scattered solution.

At the final time a short-test modulus equals $e^m$. By (7) the corresponding running signed imaginary part reaches $m-O(m^{0.73})$. Apply the displacement estimate, (6), and then (7) for the opposite sign. This proves all of (1) and the opposite sign bound.

An angular high label that arises with only inverse-logarithmic relative probability is therefore still subject to the linear-scale bank law in (1), even after the selection by a joint stopping history whose original motion has this marginal. We have not obtained the $o(1)$ unscaled error of NDT28 on every such event. A correction to the incident plane would change the anchoring equation as well as the off-strip estimate.
