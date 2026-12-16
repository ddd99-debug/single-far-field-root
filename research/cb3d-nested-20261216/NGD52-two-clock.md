# NGD52-2. A second price without assuming independent primitive drawdowns

This result concerns the **actual** retained finite word and entries of N416, N418 and N432. In the divergent alternative take a nonlattice subword $x_0,\ldots,x_m$ having high leaves at both ends. As there, write $T$ for the strong band start, $\omega$ for its opposite sign, and $T_s^\omega$ for the absolute first hit of the sign $\omega$ at threshold $sn$ on a fixed small signed grid before $T$. Use
\[
 b(t)=n^{-1}\log(1/(1-|X_m(t)|^2)),\quad b_s=b(T_s^\omega),
   \qquad \ell_i=n^{-1}\log M_i(T),\qquad e=\max(\ell_0,\ell_m).
\]
The following applies in particular to all fixed exponents and subsequences in NEE51-3. All limits exclude fixed-slack violations of positive normalized mass. The main result for **one intermediate position**, $m=2$, is
\[
      b(T)+2 b_s+e \ \le\ s+\epsilon,\qquad
                             T_s^\omega<T                          \tag{1}
\]
for some actual earlier grid hit, for each fixed $\epsilon>0$ after choosing the mesh sufficiently small. Thus the creation of the unobserved pressure surplus in this case must pay at least twice at a prior depth. No assumption is made about where the transverse primitive achieves its largest value. In particular a polynomial pressure constant $P$ as in NEE51-3 gives an opposite ratio requirement at least $1/(P-2)$ when $P>2$, up to the strong-band and grid tolerances, on such retained intervals. The argument below also gives the cost and differential tests for longer words, where the algebraic step in §4 need not follow.

## 1. Exact coefficients, on the true determinations

Take the genuine opposite weighted cosine $Z(x,t)$ in N408 and its Laurent coefficients about the moving low point in the exterior variable,
\[
           Z(x,x+w)=\sum_{j\in\mathbb Z}p_j(x)w^j .
\]
Take the fixed coefficient circle $|w|=3/2$ with the low points in the disk $|x|<1/4$. The cosine is single-valued there with the weight; low continuations use the compatible signs of N408. In particular
\[
 j p_j'=h^2p_{j-1}+(j+1/2)^2p_{j+1},\quad
    p_{-1}=-a p_1,\quad a=1/(4h^2)>0,\qquad
                 p_1'=h^2p_0+\tfrac94p_2.                         \tag{2}
\]
This follows by comparing coefficients of $w^{j-1}$ in
$(\partial_x-\partial_w)\partial_w Z=(h^2+1/(4w^2))Z$,
including $j=0$. No continuation through an unknown axis point is used. For the estimates below put $\chi(u)=u-a/u$.

Here are the needed **value** consequences of N414. For any arbitrarily small fixed allowance $\alpha>0$ and some fixed $l$ depending on the allowance, on a low edge $x,y$ the actual value is
\[
 Z(x,y)=\zeta_x\sum_{|j|\le l}p_j(x)(y-x)^j+
         \zeta_y\sum_{|j|\le l}p_j(y)(x-y)^j+O(e^{\alpha n}).       \tag{3}
\]
The orientation factors have $\zeta_x^2=-\zeta_y^2$ as usual. On the short ring at a vertex there is the one-polynomial formula with the same allowance. To check (3), apply N414 §§1–2 to the two separated legs, with the small remainder allowance there taken below $\alpha/4$. The contributions are precisely (5) of N414 and its exchange plus the earlier integrals and corner, whose log price can be taken below $\alpha/3$. Each polynomial of that formula, with its anchor determination, gives the exterior expansion on the coefficient circle with absolute error $\le e^{\alpha n/3}$. Cauchy on that circle replaces every coefficient by the actual one for fixed degree, absorbing the constant. Take a common degree as in N414 for all the tests, increasing it and padding with zero and applying the same coefficient estimate if necessary. The low separation can be taken $\ge e^{-\lambda_0 n}$ with $\lambda_0\ll\alpha/(l+1)$ **after** this choice, so the evaluation errors in (3) are absorbed. An anchor short value on the entire short ring has the same expansion by N414 (1) and the fixed-order coefficient comparisons. The sign choices in (3) can be held throughout the low motion under these estimates by the clearance and monodromy proof of N408. In particular one may use constant factors $\theta_i$ of modulus one along the word such that retaining only the degree-zero terms gives a difference $\theta_i p_0(x_i)-\theta_{i+1}p_0(x_{i+1})$. These are chosen recursively, without any assertion about signs around a loop.

The observations for (3) need not themselves be pressure records. Start the estimates at the first small weak grid hit $T_\delta^\omega$ and continue to $T$ on paths which reach the required grid levels. Use NHI50-5 for persistence of these low slots. Their physical distances to $L$, displacements and clock square roots are exponentially small with fixed rate depending on $\delta>0$. On all earlier histories each sign is capped by the final two-sign bounds, so N414 applies at each test stop in this entire interval, with the tiny exponents chosen after the motion and separation tolerances are available. In particular uniform value estimates for (3) follow by first violation of the **actual coefficient** formula, with exponent slack; this rule need not use prospective legs. For each orientation choose the reference factors as in N408 using the initial ordinary test and its two legs. The base disks containing the low motions and meeting $L$ can be chosen smaller than the fixed leg clearance scales there. Sum the exceptional estimates before selection of the finite word, testing all launches.

## 2. Two clock savings

Write $\bar b_s=\min(b_s,3)$. On a grid segment from $T_s^\omega$ to the next signed grid hit or $T$, whichever comes first, define observed prices at the segment start
\[
 R_j(s)=\max\big(2\delta,\ \max_{v\le s}(v-j\bar b_v)\big),
                         \quad j=1,2 ,
\]
and write $R_j$ for the final values. Only actually reached earlier grid levels are included. Throughout the motion the following hold simultaneously up to fixed errors in the exponents tending to zero with $\delta$:
\[
\begin{array}{ll}
 n^{-1}\log^+|p_i(x_u)|\le R_1(s)+O(\delta)+o(1),
                               &1\le |i|\le l+2,\\
 n^{-1}\log^+|p_i(x_u)|\le R_2(s)+O(\delta)+o(1),
                               &2\le |i|\le l+1 .
\end{array}                                                         \tag{4}
\]
Here $x_u$ denotes any low vertex. Moreover
\[
 \left|\theta_i p_0(x_i)-\theta_j p_0(x_j)\right|
                   \le e^{[R_1(s)+O(\delta)+o(1)]n}.                \tag{5}
\]
Use the whole short coefficient ring, not just a single test. The initial values cost $\le e^{(2\delta+o(1))n}$ by N418 §1 and the low short record there. On the segment following $s$ the coefficients at every fixed order cost at most $e^{(s+2\delta+o(1))n}$ by that same one-sign estimate. The remaining square roots of the low physical clocks are bounded by $\exp[(-\bar b_s+\delta)n]$ by N416 §1 since the last point has the smallest logarithmic depth. The stopped martingale integral for each nonzero coefficient in (2) then proves the first bound in (4), by the squared maximal inequality with exponent slack and summation of a fixed number of grid segments. Equivalently apply the bound with threshold $e^{(s-\bar b_s+4\delta)n}$ for each increment, retaining the initial floor. For indices of modulus at least two the derivative uses only nonzero indices, so the first bound saves a further clock factor. Indeed for every earlier pair of fixed grid levels $v\le s$ one has $\bar b_s\ge\bar b_v-\delta$ off exponentially small errors by the ordinary depth-retreat estimate in NEE51-3 (5), using fixed finer depth cuts for the possible observed $b_v$. Consequently
\[
                        R_1(s)-\bar b_s\le R_2(s)+\delta .
\]
This proves the second line in (4). In both estimates one stops first at any violation of the input bounds and the chosen clocks and uses only data known at the segment start. All grid lengths, Laurent orders and incoming launch counts are handled as in N418 and N414. Choose the allowance in (3) below $\delta$ and the separation loss $l\lambda_0$ below $\delta$ also. Equation (5) follows by (3), the bounded true value at a low pair, and the nonconstant bounds in (4).

These arguments leave a particular high price possible at $T$: the only terms not bounded by $e^{(R_2+O(\delta)+o(1))n}$ in the short and low evaluations are
\[
                          p_0(x_i)+p_1(x_i)\chi(t-x_i).            \tag{6}
\]
Evaluation may use the same tolerance when the error is multiplied by a fixed power of an inverse low distance, with the separation chosen still smaller.

## 3. The exceptional geometry for a single intermediate price

Now $m=2$. Suppose (1) fails with a fixed positive slack on a positive normalized part. By N416,
\[
           \ell_1\ge e+b(T)-o(1).
\]
By the supposition on $R_2$, $\ell_1\ge R_2+\epsilon'$ for some fixed $\epsilon'>0$ after making $\delta$ sufficiently small, since $b(T)$ has a fixed positive lower bound. The same bound relative to $e$ holds with another fixed positive slack. The short expansions and the low edge comparisons (3),(6) imply
\[
 \begin{split}
 |p_0(x_1)+p_1(x_1)\chi(x_0-x_1)|&\le e^{(\ell_1-\epsilon'')n},\\
 |p_0(x_1)+p_1(x_1)\chi(x_2-x_1)|&\le e^{(\ell_1-\epsilon'')n}        \tag{7}
 \end{split}
\]
at $T$, decreasing the positive slack. Here the endpoint polynomial coefficients cost $\le e^{(e+o(1))n}$ by their current short norms. The short expansion at $x_1$ forces $|p_1(x_1)|\ge e^{(\ell_1-o(1))n}$, using the first of (7) to control its constant coefficient and choosing the separation loss arbitrarily small. Since
\[
          \chi(r)-\chi(t)=(r-t)(1+a/(rt)),
\]
and $|x_0-x_2|\ge e^{-o(n)}$ in the separation convention of NHI50-3, these estimates imply
\[
                 |(x_0-x_1)(x_2-x_1)+a|\le e^{-c n}                \tag{8}
\]
for a fixed $c>0$. All the little-oh separations here may instead be fixed small exponents in order after the strict price gap.

On a positive normalized part (8) requires the corresponding **exact analytic germ identity** on the continued low word. To justify this, use NEE51-1 §§1–2 with the bounded product
\[
       X_2\big[(x_0-x_1)(x_2-x_1)+a\big]
\]
at the last-edge launch, instead of the displaced product there. The first two positions are bounded and the last pole is removed by $X_2$. Unless the identity holds, zeros are isolated and polar, and launches with product initially below a small fixed threshold have arbitrarily small normalized contribution by the compact third-slot probability estimate at the later large contact. On the others use the positive harmonic negative log with a fixed additive constant. Terminal tail integrability follows from nonnegative sampling; when all three positions are low at $T$ they stay physically exponentially close until the end of the launch off integrable exceptions. Thus the same negative-log tail argument applies. In fact the same proof works for any fixed polynomial of the finite low-word positions, clearing the last pole by the necessary power. At an exact identity the analytic equality continues throughout the connected lift.

## 4. The exact identity has its own derivative obstruction

On this identity write $r=x_0-x_1$, $t'=x_2-x_1$, so $rt'=-a$. Their sum cannot be exponentially small on a positive part. Otherwise the preceding polar argument gives $r+t'\equiv0$, whence $r^2\equiv a$, an exact adjacent nonzero translation excluded by NEE51-1 §3. Apply the sum test at the first weak grid hit so the denominator is $\ge e^{-\lambda_1 n}$ there for every fixed sufficiently small $\lambda_1>0$, then preserve it throughout the interval by the exponentially small movements. The differential identity is
\[
          dx_1=L_0\,dx_0+L_2\,dx_2,\qquad
                L_0=t'/(r+t'),\qquad L_2=r/(r+t').
\]
The factors and their first derivatives in all three low positions have cost $\le C e^{2\lambda_1 n}$, with $\lambda_1$ arbitrarily small. Put $v_i=\theta_i p_1(x_i)$ and $u_i=\theta_i p_0(x_i)$. Then
\[
 \begin{split}
 d(v_1-L_0 v_0-L_2 v_2)
   &=\sum_{i=0,2} L_i\big[
           h^2(u_1-u_i)+\tfrac94(\theta_1p_2(x_1)-\theta_i p_2(x_i))
                          \big]\,dx_i
      -\sum_{i=0,2}v_i\,dL_i .                                   \tag{9}
 \end{split}
\]
No quadratic correction is present since all these are holomorphic along one continued motion. By (4),(5) every coefficient of a low increment in (9) costs at most $\exp[(R_1(s)+O(\delta)+o(1))n]$, taking $\lambda_1<\delta/10$. Integrating against the remaining physical clocks from that segment start and summing exactly as in (4) gives
\[
        |v_1-L_0v_0-L_2v_2|(T)
                       \le e^{(R_2+O(\delta)+o(1))n}.
\]
Indeed the initial value costs at most the floor plus the small denominator loss, and the segment estimate uses $R_1(s)-\bar b_s\le R_2(s)+\delta$. A complex linear combination has bracket square root at most the sum of the separate stopped bracket square roots. The actual initial factors and denominator are tested before any selection using the terminal prices. The last display contradicts (7)'s lower bound on $|p_1(x_1)|$ and the two endpoint prices. Thus (1) holds. The floor $2\delta$ and a depth truncated at 3 cannot realize the required final maximum when $\delta$ is small.

## 5. Scope of the improvement

The same proof applies whenever a low position has a current price strictly above the two adjacent prices and above its two-clock allowance by fixed amounts, with a common last-vertex depth used to bound its clocks. Thus an isolated strict local maximum of this size is excluded even without a high leaf at its immediate neighbors. In longer words this permits a plateau of at least two consecutive elevated positions. For a string of two such positions the two degree-zero coefficients and two degree-one coefficients need satisfy only three leading edge equations. The isolated exceptional polynomial (8) no longer follows. This distinction is important: the conclusion is a physical survival constraint on real gaps of length two and isolated price spikes, not a reduction to an assumed shortest length, nor a global phase determination. It uses the exact coefficient signs and $1/4$ radial weight. General mixed incident belts need not have the N416 pressure loss provided by the pure longitudinal experiment.
