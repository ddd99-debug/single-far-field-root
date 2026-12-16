# NCY43-13. Critical exponent of the low depth at two direct poles

Under the assumptions of NCY43-10, on the candidate tilted event of $l\ge2$ direct poles,
\[
              \frac{\log B_n}{n}\longrightarrow1,\qquad
                          B_n/e^n\longrightarrow0 .                 \tag{1}
\]
Here $B_n$ is the largest negative log low depth reached up to first physical modulus $e^n$ among the retained poles. In particular a log depth of order $|q|^\alpha$ for any fixed $\alpha<1$ is impossible. The second limit is NCY43-11. We prove the first by a sequence of alternating signed tests. The unit value in this limit comes from a one-dimensional Brownian interval probability and a *linear* differential. A crude higher tensor norm would not suffice.

Use countable late restarts and the genuine laws in N297. Every assertion about frequencies on a trajectory is in the limit as the number of tests tends to infinity, after fixing the numerical parameters used in those tests. Rates tending to zero in probability under an unspecified restriction are not used in place of the pathwise frequency statements.

## 1. A schedule based on one tag

Tag one of the poles $Q$ and let $U,V$ be the running maxima of $\Re Q,-\Re Q$ including the starting reference zero. Write $W=U+V$. Start at a signed record with $W>1$, say first $\Re Q=1$ on paths reaching this line on the tail. One can restart at any of a countable choice of levels. The real coordinate reaches arbitrarily large values of either sign by the pole law. At a record time $T_j$, put $W_j=W(T_j)$ and
\[
                 b_j^*=\sup_{t\le T_j}\log^+(1/t(x(t))).
\]
Here $x$ is the low disk input. From a positive record take as next test $T_{j+1}$ the first hit of
\[
                 \Re Q=-V(T_j)-\theta_j W_j ,
\]
and from a negative record use the interchanged sign. Each $\theta_j$ is an independent uniform number in $[\delta_0,2\delta_0]$, for fixed $0<\delta_0<1/8$. The path law does not depend on these numbers. The schedule only observes it. One may reveal the numbers in advance for stopping arguments, or successively for the gate-selection estimates. Thus $W_{j+1}\ge(1+\delta_0) W_j$.

We record the elementary width estimates on the $g(Q)$-transformed path. They hold also on the actual terminal event by absolute continuity:
\[
 \frac{\log W_{j+1}}{\log W_j}\longrightarrow1,\quad
 \log|Q(T_j)|\sim\log W_j,\quad
 \limsup_j\frac{\log W_j}{j}\le 1+\log(1+2\delta_0).                \tag{2}
\]
Indeed before $\max(U,V)$ first reaches $e^{m+1}$ the modulus of $Q$ is a.s. at most $e^{(1+\epsilon)m}$ for every large $m$, by the strip barrier of NCY43-11 and summability after the $O(m)$ change of measure at this radius from a fixed start. Also, on any switch starting with $e^m\le W_j<e^{m+1}$, a ratio $W_{j+1}>e^{(1+\epsilon)m}$ would require hitting one of the real sides of size at least $e^{(1+\epsilon)m}/2$ before the opposite side at $3 e^{m+1}$. From the first time either real modulus reaches $e^{m-1}$ the ordinary probability is $O(e^{-\epsilon m})$ by interval sampling. Earlier the opposite side at $3e^{m+1}$ has not been touched. The upper density at this test is $O(m)$ in expectation on the indicated event up to a summable exceptional loss by imposing radius $e^{(1+2\epsilon)m}$ and using the same strip bound. This proves the first assertion of (2); the second follows from the strip estimates and $|\Re Q(T_j)|\ge\delta_0 W_{j-1}$.

For the last assertion, conditional on $T_j,\theta_j$, increase of the width to a factor $r>1+\theta_j$ by the next switch requires reaching the same-sign extension of the record first. The ordinary probability is exactly $(1+\theta_j)/r$ if the real process is continued freely. This follows by taking the opposite stopping line and the prospective outer line at real distance $rW_j$ from it. Killing early only decreases this upper estimate. Under the pole transform the conditional probability is at most the expected endpoint density at that extension on this ordinary event. For each fixed $r$, it is bounded by $(1+2\delta_0)/r+o(1)$ along the indicated paths. To justify both the $o(1)$ and integration over $r$, the excess of the imaginary displacement over $rW_j$ times a constant has an exponential tail in that constant up to either side, by the strip bound. Hence, with $b=\log W_j$,
\[
 g(Q_{\rm hit})\le
  \log(2+|Q(T_j)|+rW_j)+O(1)+Z ,
\]
where $Z\ge0$ has uniformly bounded second moment in ordinary law. Its expectation on the extension event is $O(r^{-1/2})$ by Cauchy–Schwarz. Divide by $g(Q(T_j))\sim b$ and use the second assertion of (2). The resulting tails in $\log r$ have integrable first and second moments uniformly whenever the starting height and initial log modulus are between $b/2$ and $2b$, eventually true here. Thus the conditional mean of $\log(W_{j+1}/W_j)$ has upper limit at most $\log(1+2\delta_0)+1$. For this upper-bound calculation put the increment equal to zero on failed or killed switches and outside the indicated starting bounds. The martingale difference strong law with bounded second moments gives the last assertion in (2).

## 2. Size and regularity of the contacts

All the tagged log heights are asymptotically equal. Their pairwise ratios have finite positive limits by N297. By NCY43-08 on each pair at signed first contacts those ratios tend to one in probability on the common event: take a fixed large radial buffer and then send it to infinity by §3 there. The contact times tend to the terminal time on the event. Hence the a.s. limiting ratios equal one. In particular at any switch and throughout its earlier prefix, all the pole moduli are $\le W_j^{1+o(1)}$, using the strip bound for the tag and fixed compact earlier portions.

In fact throughout every prefix to $T_j$ the two signed real coordinates of **all** poles stay within $C W_j$ in absolute value, for all large $j$. To see this, restrict to the successive scales $e^m\le W_j<e^{m+1}$ and apply NCY43-05 with scale parameter $S=e^{(1+\epsilon)m}$, where $\epsilon>0$ is fixed so small that $(1+\epsilon)(1-\gamma)<1$. Use the single tag for the instantaneous primitive and the two upper budgets $|h|e^{m+1}$. Above the first deep low cutoff continue with the stopped square estimate as in NCY43-11, now using initial allowance $e^{(1+\epsilon)(1-\gamma/2)m}=o(e^m)$ in log, decreasing $\epsilon$ further. The estimates hold simultaneously on the prefixes by stopping at first failure of the imposed tag bounds. The stochastic failure probabilities on the cutoffs are summable over $m$. Therefore both true derivative log prices and the full primitives on the exterior annulus up to $2 e^{(1+\epsilon)m}$ are at most $|h|e^{m+1}+o(e^m)$. The other high roots are within that annulus on the prefixes and the sine log bound is $o(e^m)$, so the asserted real bound follows. This argument allows the other pole moduli to exceed that of the tag.

It follows that except for a proportion as small as desired by fixing $C_1$ large, all high moduli on the prefixes are $\le C_1 W_j$. Indeed on any real band $e^m\le W_j<e^{m+1}$ an offending label must reach radius $C_1 e^m$ before departing the strip $|\Re q_i|\le C e^{m+1}$. From its first radius $C_1e^m/2$ the conditional probability of this is $O(\exp(-cC_1))$ by the strip estimate under the corresponding tag law, since the change of density between those circles is bounded. These radial tests are on disjoint intervals of increasing radii for successive integers $m$; the indicator minus its conditional probability has Cesàro limit zero, with cemetery convention. Transfer under each tag law to the common event. There are at most $1+1/\log(1+\delta_0)$ tests in a band and $\log W_j=O(j)$ by (2), proving the frequency assertion. We also remove an arbitrarily small proportion by imposing $W_{j+1}/W_j\le C_2$ for fixed large $C_2$, by (2) and positivity of the log increments.

On the remaining bands
\[
                 \log W_j=o(b_j^*),\qquad b_j^*=o(W_j),              \tag{3}
\]
by NCY43-10–11: the upper bound uses the first radius above $C_1W_j$ on the whole group and the lower one the first radius just below $W_j/2$. These two estimates need no comparison on the sparsely removed bands. In addition, if $r>1$ and $b_{j+1}^*\le r b_j^*$, the log depth changes by a factor at most $r+o(1)$ within this switch, since its value differs from the running maximum by $O(\log(2+b_{j+1}^*))$ by the Cayley argument. The analogous assertion holds on the preceding switch.

## 3. Observable estimates at randomized contacts

Denote by $R_h$ the differential (3) of NCY43-12, now represented in the **original** low disk coordinate $x$. Write $\sigma_j$ for the sign of the real record at $T_j$. For fixed $r>1$ and arbitrarily small $\epsilon>0$ one can retain all but an arbitrarily small upper frequency of the tests with
\[
  b_j^*/b_{j-1}^*\le r,\quad W_j/W_{j-1}\le C_2
\]
and the adequate radial buffers on these endpoints, such that
\[
   \log |R_{\sigma_j k/2}(T_j)|\le \epsilon b_j^*,\qquad
   \log |R_{-\sigma_j k/2}(T_j)|\ge (1-\epsilon)b_j^*.               \tag{4}
\]
We give the extra details needed for these stronger exponents.

First, take a small fixed $\gamma_0>0$. In the prospective interval of signed real levels of length $\delta_0 W_{j-1}$ for the test at $T_j$, consider the record-time running log depth as a nondecreasing function of the level. Let $\ell=\lambda_0 W_{j-1}$ with $\lambda_0\ll\delta_0$, chosen fixed later. Up to the cap $r b_{j-1}^*$, the measure of levels at which the increment over the previous $\ell$ is larger than $\gamma_0 b_{j-1}^*$ is bounded by $\ell r/\gamma_0$ by integration of this monotone function. The preceding $\ell$ lies beyond the previous signed maximum by choosing $\lambda_0<\delta_0/2$. Given the whole ordinary trajectory and the previous random numbers, the level is uniform and independent. Thus these unfavorable choices have upper frequency at most $\lambda_0 r/(\delta_0\gamma_0)$ by the bounded martingale difference law for the independent randomizations. If the prospective level is not reached, one may set the depth at and above that level equal to the cap. This calculation does not condition on future successful growth. For favorable levels the running log depth at the lower contact is at least $(1-\gamma_0)b_j^*$.

At that lower signed contact the exterior derivative log price for the current sign is at most the signed current level times $|h|$ minus $\tfrac12 |h|\ell$, by the argument of §2 with the running signed maximum at that contact as budget. To obtain the estimate for the random lower gate with summable stochastic losses one may round its budget upwards to multiples of $e^m \lambda_0/100$ when $e^m\le W_{j-1}< e^{m+1}$, using only boundedly many values per band and the uniform upper cap $C_2e^{m+1}$. The same deterministic rounding may be used for the upper budget at mesh one in the following finer estimate; $O(e^m)$ choices are absorbed by its exponential gain. From the lower contact the remaining physical clock is at most $\exp(-(2-o(1))(1-\gamma_0)b_j^*)$ and drift variation at most $\exp(-(1-o(1))(1-\gamma_0)b_j^*)$. This sharper form follows from the band proof of NCY43-06 §3 with $|\psi'|\le t^{-o(1)}$ of NCY43-02 in place of the coarse quarter exponent.

Consequently the upper derivative log price at the tested contact is at most
\[
               |h|\,\sigma_j\Re Q(T_j)-(1-4\gamma_0)b_j^*.          \tag{5}
\]
To see the precision, stop at deterministic clock and drift cutoffs with exponents $2(1-2\gamma_0)b$ and $(1-2\gamma_0)b$ for integer $b$ bracketing $b_j^*$ to unit accuracy. Take the norm cutoff with log exponent $|h|\,\sigma_j\Re Q(T_j)-(1-3\gamma_0)b$ using the rounded real budget, allowing the fixed polynomial factors of the enlarged annulus. The lower price is negligible by $\ell\gg b$ from (3); the integrand again costs at most a fixed polynomial in $W_j$ times the exponential of the upper signed budget, since the contact level is at least $\delta_0 W_{j-1}$ and the sine log is $o(W_{j-1})$. The square bound costs at most $\exp(Cm-\gamma_0 b)$ and the deterministic drift is absorbed. Sum over all $b\ge K m$, with fixed $K$ arbitrarily large by (3), and over the at most exponentially many rounded budgets and initial levels or switch indices ($O(m)$ relevant switch indices by deterministic width increase). For example the integer-rounded upper level minus a fixed fraction of $\ell$ rounded at the earlier coarse mesh provides a lower stopping contact with the same depth bound by monotonicity. The integrals start at that contact. Thus the stopped estimate need not anticipate either $b_j^*$ or the winning randomization on a future path. These sums and the chart transfers are valid on the restricted terminal law by the same absolute continuity as NCY43-12.

Apply §2 of NCY43-12. On a normalized low disk, $\log^+$ of all the high root bounds and normalized derivatives at that point is $O(m)$ by the signed comparison, fixed radial buffer and Harnack. All poles are on the signed line to bounded error by the primitive comparison using (5), so the true roots are separated. The normalized derivative of the low variable is bounded by $\exp(-(1-o(1))b_j^*)$. The derivative estimate giving (4) of NCY43-12 now gives upper log cost $-(1-5\gamma_0)b_j^*$ in the normalized coordinate for large $j$. The lower estimate from its §3 holds with any fixed small loss in the exponent. For this use the same online list up to the current dyadic log-depth band; the excluded length $O(\operatorname{poly}(b)e^{-\epsilon_1 b/4})$ is summable over $j$ and $b$ with $b$ at least a fixed large multiple of $j$, by (3) and deterministic growth of $W_j$. Uniform randomization on an interval of length $\delta_0 W_{j-1}$ still avoids it by conditioning on the full path and previous levels. The list for the current band need not use the current randomization. Converting the two derivative tests back to the original coordinate adds $b_j^*+o(b_j^*)$ in the logarithm. First take $\gamma_0,\epsilon_1$ small enough for (4), then $\lambda_0$ small enough for the desired upper loss in frequency. This proves (4).

## 4. A lower tail forced by subharmonic sampling

Take a fixed large $r_*>1$ and any $1<r\le r_*$. Call a starting index admissible if the **current** lower bound (4) holds for the opposite sign, all the current high poles are in the signed buffered test region and all other outputs in their bounded low group, and the current depth and width satisfy
\[
                    b_j^*\ge K\log W_j,\qquad b_j^*\le W_j .
\]
Also require the current high moduli to lie between $W_j/C_3$ and $C_3 W_j$ for a fixed large $C_3$. These are observable conditions, and the sign used for the next test is already determined. On the actual event, except for as small an upper frequency as desired, the only additional reason an index need not be admissible is $b_j^*/b_{j-1}^*>r_*$. This follows from (3), (4) and the buffer choices; for the lower modulus use the record size $\delta_0 W_{j-1}$ and the bound $C_2$.

From an admissible start stop ordinary motion at the next contact, or if the running depth reaches $r b_j^*$, or if any of the following tests fails before that contact:
* the separated group and low collar buffers;
* an upper modulus cutoff $C_4 W_j$ for the high labels, with $C_4$ large and fixed;
* $g(Q)>(1-\epsilon)\log W_j$.

The last test can use a slightly smaller $\epsilon$ as needed. The differential $R_h$ for the next sign is holomorphic in the unscaled input on the buffered group, including through internal group collisions. The log upper bound throughout is
\[
                  \log |R_h|\le r b_j^*+C\log W_j
                                      \le (r+\epsilon)b_j^* .        \tag{6}
\]
Indeed Harnack of the total opposite height and the fixed cluster gap give the polynomial bound in the **current** normalized coordinate as in NCY43-12 §4; returning to $x$ costs the current negative log depth at most $r b_j^*$. For fixed buffers the constant $C$ can be taken independent of sufficiently large $j$, then take $K$ large. The dependence on $C_4$ in this calculation can be absorbed into the threshold on $j$.

Call a stopped test good if it reaches the next contact before the other cutoffs and its **upper** bound (4) holds, so $\log |R_h|\le\epsilon r b_j^*$. Subharmonic sampling of the logarithm truncated below at $-b_j^*$, using (6) at all other exits, gives a lower bound for the probability of a bad test in ordinary law:
\[
                        p_{\rm bad}\ \ge\
                 \frac{1-\epsilon-\epsilon r}{r+\epsilon}.          \tag{7}
\]
This uses precisely that the initial sign is opposite to the next sign. The stopped domain is relatively compact in its projected angular collar for each fixed test by the finite depth cutoff and the inner buffer. One may follow the actual labels on the normalized finite cover up to the cutoffs, so no loss to a missing chart at a regular point occurs. On every such stop $g(Q)/g(Q(T_j))\ge1-2\epsilon$ for large $j$, since the starting tag has comparable modulus. Thus (7) times $1-2\epsilon$ also bounds the conditional failure probability below in the tagged law. One can condition on the chosen next randomization before this argument.

On actual paths, a failed test from an admissible start implies $b_{j+1}^*/b_j^*\ge r$ except for a proportion as small as desired. To verify this:
* The collar and cluster buffers hold eventually.
* The upper modulus bound can lose arbitrarily little by the frequency estimates in §2 and the bound on the width ratio, enlarging $C_4$ as needed.
* The lower height test has frequency zero. In the real width band with $\log W_j\asymp m$, before reaching the upper modulus cutoff, the ordinary probability to fall from height $\log W_j+O(1)$ to $(1-\epsilon)\log W_j$ is at most $O(1/(\epsilon\log W_j))$ by stopping the harmonic $g(Q)$ between these heights and $\log W_j+O_{C_4}(1)$ as upper barrier. This remains an upper bound up to a fixed constant in the tag law. Earlier killing removes the event. Apply the bounded martingale difference law to these indicators, including only admissible starts.
* If the ratio stays below $r$ and none of the cutoffs intervenes, failure of the next-contact upper estimate has arbitrarily small upper frequency by §3 with cap $r_*$. The occurrence of this failure before the rare discarded buffer events was not used as an ordinary conditional estimate.

Apply the bounded martingale difference law to the failed-test indicators times the current admissibility indicator, with the conditional probability (7) in the tagged law. The corresponding statement transfers to the actual event. If $f_N$ is the fraction of indices up to $N$ with $b_{j+1}^*/b_j^*>r_*$, we have, simultaneously for any fixed finite list of $r\in(1,r_*)$,
\[
  \frac1N\#\{j\le N:b_{j+1}^*/b_j^*\ge r\}
         \ \ge\ (1-f_N-\eta_*)\frac{(1-2\epsilon)(1-\epsilon-\epsilon r)}
                                         {r+\epsilon}
                   -\eta_*-o(1).                                  \tag{8}
\]
Here $\eta_*$ is arbitrary by the choices of buffers, level losses, $K$ and the preceding localizations. All parameter selections can be taken from a countable family.

## 5. The limiting exponent

Integrate the tail estimate (8) over $\log r\in(0,\log r_*)$ by finite lower sums, and then let $\epsilon,\eta_*$ tend to zero and refine the partitions for fixed $r_*$. The integral of $1/r$ in this variable is $1-1/r_*$. Hence
\[
 \liminf_N \left[\frac{\log b_{N+1}^*}{N}
                 -(1-f_N)(1-1/r_*)\right]\ge0.
\]
The same log average is at least $f_N\log r_*-o(1)$ outright. These estimates are consistent in the order of the parameters since the schedule uses only $\delta_0$, not the other tests. Thus its lower limit is at least
\[
      \frac{(1-1/r_*)\log r_*}{1-1/r_*+\log r_*}.
\]
Let $r_*\to\infty$. Together with (2) this gives
\[
            \liminf_j\frac{\log b_j^*}{\log W_j}
                                  \ge\frac1{1+\log(1+2\delta_0)}.
\]
To return to the original $H_n$, take $T_j\le H_n<T_{j+1}$. The largest pole modulus reached by $T_{j+1}$ is at most $W_{j+1}^{1+o(1)}$ by §2, and $B_n\ge b_j^*$. Since consecutive log widths are asymptotically equal this proves the same lower bound for $\liminf \log B_n/n$. Finally decrease $\delta_0$ through a countable sequence. The auxiliaries can be removed by Fubini because the resulting assertion concerns only original projected paths. The upper bound in (1) follows from NCY43-11. This completes the proof of the critical exponent.

The statement is a restriction on the genuine multiple-pole part and does not settle N299(i). A remaining model rate at the level of these inequalities is $B_n=e^n/n$. The interval estimate of §1 and the lower tail $1/r$ of §4 have the same logarithmic mean. Using only their leading exponents cannot rule out a slowly vanishing ratio in (1).