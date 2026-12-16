# NVM54-06. Quantitative selection cost and unavoidable logarithmic shear of every useful survivor

Work in the setting of NVM54-05, with the log-angle Bessel trial over $y$. Geometric histories, not duplicate memories, are counted throughout.

## 1. A uniform price bound for whole inverse tuples

For every ordinary $Y$ in a sufficiently small collar, summing over the active forward edges ending there,
\[
                     \sum_{X\mapsto Y} s_X\le C S .                \tag{1}
\]
Here $s_X=-\log|X|$, $S=-\log|Y|$. This bound does not use the chosen Green source. Indeed on a fixed annulus $0<s_X<b$ of the forward proper correspondence put
\[
          U_Y(X)=\sum_{j=1}^d
                  \log\left|\frac{1-\bar Y Y_j(X)}{Y_j(X)-Y}\right|.
\]
The expression is nonnegative and superharmonic. The numerator product is nonzero holomorphic and the denominator product holomorphic by the monic symmetric coefficients. Its negative logarithmic Laplacian counts each root with its multiplicity. Take angular means in $t=s_X$, denoted $u(t)$. On $b/3\le t\le 2b/3$ every $|Y_j|\le e^{-\lambda b/3}$, so $u\le C S$. For $S<\lambda b/3$ all counted roots obey $t\le S/\lambda<b/3$. The angular mean is concave, with $-u''$ the unit counting measure of the root heights, and is affine on the stated middle interval. Fix $t_0=b/2$. For $0<t<t_0$,
\[
        0\le u(t)=u(t_0)+(t-t_0)u'(t_0)
                         -\sum_{t<s_X<t_0}(s_X-t).
\]
Since $|u'(t_0)|\le CS$, let $t\downarrow0$ to get (1), with no boundary differentiability. A possible equality at the moving cutoff contributes zero.

For a word of fixed length $m+1$ ending at $Y$, iterating (1) and using the at most $d$ choices of the initial mark gives
\[
       \sum_{\rm histories} Q_0(0)\le C_m,\qquad
                  Q_0(t)=\frac{s_0(t)}{\Im y_t},                   \tag{2}
\]
where $s_0$ is the height of the very first angular slot. We use that slot in (2) since inverse multiplicities from even earlier slots would invalidate the proof for an intermediate height on full histories. One can use any slot after grouping by the suffix beginning there.

## 2. A useful terminal price and the cost of selecting it

Fix the desired small probability error and $\epsilon$ of NVM54-05 and choose the sources, levels and restrictions as there, independently of $h$. At the top $R$ the quantity
\[
       \sum_{P:\,Q_0(P)<\beta}\frac{V_\ell(P)}{2R}
\]
tends to zero as $\beta\downarrow0$ at almost every top point, by domination by $W_\ell$ and ordinary positivity of the first height. Use the bounded top angle density and choose $\beta=\beta(\epsilon,b,\text{error})>0$ giving negligible exceptional probability simultaneously for every class. This choice is independent of $h$. Hence the positive-mass set of top survivors in each class in NVM54-05 can also be required to have $Q_0(T)\ge\beta$, with an arbitrarily small additional probability error and a fixed reduction of the mass threshold. Their initial $q=Q_0(0)$ were at most $\epsilon_h\to0$.

For a list chosen before the fresh tilted ascent, the chance of even one of its histories reaching price $\beta$ at or before $T$ is at most
\[
                      \beta^{-1}\sum_{\rm list}q.
\]
This is the positive martingale bound of NVM54-04 applied separately up to earlier kills. In particular an initial count $o(1/\epsilon_h)$ among the retained states cannot suffice. This concerns the upper price threshold and is independent of the pressure chart. In combination with (2) it describes the cost of any successful retrospective selection.

## 3. A logarithmic bracket law simultaneous over the selected survivors

Let $\gamma_0=\partial_y x_0$ in log angles and put
\[
         J_t=\int_0^t \left|\gamma_0/Q_0-1\right|^2
                                      \frac{dt'}{(\Im y_{t'})^2}.
\]
For the survivors with $Q_0(T)\ge\beta$ and $q\le\epsilon_h$ just obtained, simultaneously for **every** such geometry, with probability tending to one as $h\downarrow0$,
\[
               J_T=(2+o(1))\log\frac{Q_0(T)}q .                    \tag{3}
\]
One can use the running version
\[
 \sup_{t\le T}\big|\log(Q_0(t)/q)-J_t/2\big|
                            =o(\log(1/q))                         \tag{4}
\]
in the same simultaneous probabilistic sense.

Indeed for a fixed ordinary geometry under the common tilt, $Q_0$ stopped by proper death, departure or $T$ is a bounded nonnegative martingale. Its upper bound is given by angular expansion. Tilt this one trial again by its stopped $Q_0/q$. The initial geometric chart can be followed without any memory copies until first exit of the ordered angular domain. Earlier history-specific buffer failures are optional extra stops, or one may ignore them and use the full angular lift for this bound. In this further law
\[
                \log(Q_0(t)/q)=B_{J_t}+J_t/2
\]
for real Brownian motion $B$ possibly continued beyond the stopping clock, by the exact bracket in NVM54-04 and the exponential change of law. Localize first away from zero. A terminal zero has zero mass in the further tilt. On the event $Q_0(T)\ge\beta$ the reverse cost of this change of law is at most $q/\beta$.

For $L=\log(1/q)$ and fixed $\eta>0$ the probability under the further tilt of some $t\le T$ with
$|B_{J_t}|>\eta(L+J_t)$
is at most $2e^{-2\eta^2 L}$ by the exponential Brownian martingale. In the common tilted law, summing all candidates with terminal price at least $\beta$ costs at most
\[
                 2 C_m\beta^{-1}\epsilon_h^{\,2\eta^2}
\]
by (2). There is no union over independent choices of the initial mark memories. On the complementary event $J_T=O(L)$ for $\eta<1/4$, since $Q_0(T)\le1$. As $\beta$ is fixed, $\log(Q_0(T)/q)=L+O_\beta(1)$. Take $\eta\downarrow0$ slowly enough to prove (3),(4).

This shows precisely why applying a fixed-history small-displacement probability bound to an adaptively selected pressure frame fails. The histories contributing positive total mass at fixed top height undergo a diverging amount of relative angular shear. A cancellation, curvature or physical energy estimate would have to compete with (3). The logarithmic law is compatible with subpower growth of the dilation and does not prove N.