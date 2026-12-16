# NST29. A single-strip countertest for the critical conditional identities

Let $S=\{|\Im W|<a\}$, $B(W)=\tanh(\pi W/(4a))$. Fix $L>1$, $n=m/L$, $v=\log m$, $\ell_m\to0$, $s_m=\log(1/\ell_m)=o(v)$ and $V_m=v+s_m+C$ with $C$ a fixed sufficiently large constant. Start at $\zeta\ne0$ in a closed inner substrip of $S$ away from zero, for instance on $\Im\zeta=\pm a/L$. Take any determination $u_0=-\log B(\zeta)$, and run complex Brownian motion $u_t$ from $u_0$ to its first exit $\tau$ of
\[
                            0<\Re u<V_m.
\]
The following functions are holomorphic on that whole open strip,
\[
                Y=mB^{-1}(e^{-u}),\qquad h=u/V_m,\qquad H=\Re h.
\]
There is exactly one label in this test. At the left boundary $Y/m$ lies on the two actual horizontal banks of the model, except for a countable set of infinite values of boundary probability zero. At the right boundary $|Y|\le \ell_m/2$ by the Taylor bound on $B^{-1}$ and the choice of $C$. There is no replacement label. Thus $H$ is exactly the conditional no-high probability and
\[
 \Pr(|Y_\tau|\le 1\mid u_0)=\frac{G_S(\zeta,0)}{V_m}.
\]
The left exit of the full right half-plane in the $u$ coordinate has imaginary displacement distributed as a centered Cauchy variable of scale $\Re u_0=G_S(\zeta,0)$. Its image by $e^{-u}$ is disk harmonic measure at $B(\zeta)$ by bounded holomorphic testing. By using the same Brownian path for the strip and half-plane, the exit is unchanged except with probability $G_S(\zeta,0)/V_m$. This gives the conditional strip exit of $Y_\tau/m$ in N213. Choosing $\zeta$ to be the strip exit from zero divided by $L$ also gives N213's initial law and the $\log L$ mean Green price by the same logarithm formula. The initial distribution makes all these Green prices bounded.

In the continuous determination on the entire path,
\[
 V_m(h(u_t)-h(u_0))+\log B(Y_t/m)-\log B(\zeta)=0.
\]
Replacing $V_m$ by $v$ gives $o_{\Pr}(1)$ uniformly up to exit, since the Brownian maximum of $|u_t-u_0|$ before first hitting $\Re u=0$ is almost surely finite and tight for these bounded initial real parts. This realizes the saturated path rigidity and the critical conditional moments of NST29 in the limit. There is no residual winding obstruction in these identities by themselves. If a second, *different* observation site is desired in this same coupling, take
\[
               Y'=mB^{-1}(e^{u-V_m}),\qquad h'=1-h .
\]
Its high event on the right boundary is disjoint from the original high event. The original and the second labels are not counted together over the same vertex. For fixed $\zeta$, $Y'$ starts at size $O_\zeta(\ell_m)$ and has high exit probability $G_S(\zeta,0)/V_m$. Both analytic countermotions use the same parameter and Brownian clock.

The test is local to one conditional transition. It supplies neither the actual projections and area sums at all levels nor a real obstacle, a genuine pure scattered wave or a joint physical incidence. It cannot serve as a counterexample to strict nesting. It prevents deriving either positive replacement or simultaneous neighboring highs solely from the conditional exit, Cauchy and critical path laws.