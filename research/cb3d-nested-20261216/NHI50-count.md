# NHI50-2. Arbitrarily many genuine high leaves at the same pressure contact

Assume the divergent alternative of NLG49-4. Fix $m\ge1$. For some finite depth $J$, arbitrarily large genuine short contacts of NHI50-1 admit a low word of length $J$ with **at least $m$ of its parents carrying a high child each**. These all occur at the same instant on the actual tree. Incidences are counted by word position; distinct limiting points or even distinct nonadjacent coordinates are not assumed. One can require the first parent to have a high child. We prove positive normalized integrated mass.

## 1. A spatial weight

Put $R_0(X)=1$. In the fixed collar define
\[
 R_j(X)=d^{-1}\sum_{Y:\,0<t(Y)<b_0\ {\rm active}} R_{j-1}(Y)
\]
and set $R_j=0$ off the collar for $j\ge1$. This is the fraction of words of $j$ uniform choices retained as low words, a Borel function of the **current** coordinate. Let $p_n^j(z)$ be the expectation of $R_j$ at the first short $n$ hit on a full marginal motion from $z$, zero if no hit. Write $p_n=p_n^0$ and
\[
                 A_L=\int_1^L p_n(0)\,dn\to\infty .
\]
This is the continuous version of NLG49-4. Select one subsequence for all $j$ so the normalized integrals of $p_n^j$ converge on compact disk subsets to $H_j=P\mu_j$. These are harmonic by the Harnack argument of NLG49-4. Indeed for large $n$ one is harmonic on the compact region up to the first hit, with no dependence of the spatial weight on the past. We have $0\le\mu_j\le\mu_0$ and $\mu_0(\mathbb T)=1$.

## 2. Comparing two first-contact trees

Fix an ordinary slot $X$ in the collar and an active output $Y$. Stop this lift at $\tau$ as in NLG49-3, with $I$ the inner return of $X$. Fix $0<\epsilon<1/8$ and put $v=(1-\epsilon)n$. Suppose $X$ first hits $n$ at $S<\tau$ and $Y$ is in the collar at $S$. By NHI50-1 the first $Y$ hit of $v$ is at $S'<S$ in the true motion, off integrable errors. At $S,S'$ we have their finite trees from NHI50-1, with slack $\eta$ arbitrarily small below $\epsilon/100$. The $Y$ test starts at its ordinary initial position under its own projected clock, allowing the common stopping. Neither its tree hit nor the exceptional estimates are conditioned on later success at $S$.

At $S'$ all the low positions, including $Y$, remain within their collars to $S$ off events of finite integrated probability. Indeed they have distances $\le e^{-cn}$ from $L$. A departure before hitting $L$ must cross a fixed positive physical distance. The Beurling estimate in each conformal clock bounds this probability exponentially. Iterate by levels on the finite tree; while earlier low parents are still in the collar their active lists persist by properness. All descendants are continued on actual determinations, permitting permutations. An earlier launch remains in force if its parent was at depth less than $b_0/2$ at $S'$ and did not return to $b_0$. Thus the earlier low tree remains counted at $S$. For equality of the two fractions $R_{j-1}$ it suffices to exclude a high leaf at $S'$ becoming low at $S$.

For each of those finitely many high leaves $q$, one signed coordinate $p=\pm h\Im q$ has $p\ge v-C\log n$ at $S'$. Until $S$ its absolute vertical coordinate is at most $(1+2\eta)n$ off an integrable error by NHI50-1 §2 on the retained histories, applied to the continued leaf with parent still active. If low by $S$, it must cross $p\le h+1$ before the upper line $(1+3\eta)n$. Conditional on the observations at $S'$, this costs at most $C(\epsilon+\eta+\log n/n)$ by completing its vertical Brownian motion to exit that interval. Earlier chart failure can only reduce the probability of a required prior crossing. The unconditional error in replacing $R_{j-1}(Y(S))$ by $R_{j-1}(Y(S'))$ on the event above is thus bounded by an integrable error plus
\[
                 C_j(\epsilon+\eta+\log n/n)p_v(Y).               \tag{1}
\]
The constants here depend on fixed $j$, not on the small slacks. Only the integrable errors may depend on the slacks. This compares whole trees, without evaluating discontinuous terminal tests under weak convergence.

## 3. Contraction

Put
\[
 h_{j,X}=H_j(X)-{\bf E}[1_I H_j(X_\tau)],\qquad
 h_{j,Y}=H_j(Y)-{\bf E}[1_{\{|Y_\tau|<1\}} H_j(Y_\tau)].
\]
Then
\[
                    h_{j,X}\le \frac1d\sum_Y h_{j-1,Y}.              \tag{2}
\]
Indeed the expectation of $R_j(X(S))$ on $S<\tau$ is at least $p_n^j(X)-{\bf E}[1_I p_n^j(X_\tau)]$. Each retained child costs at most the expectation of $R_{j-1}(Y(S'))$ on $S'<\tau$, plus (1) and integrable errors. This former expectation is at most
\[
 p_v^{j-1}(Y)-{\bf E}[1_{\{|Y_\tau|<1\}}1_{\{\text{no earlier $Y$ hit of $v$}\}}
                                      p_v^{j-1}(Y_\tau)].
\]
Change variables to $v$ in its normalized integral; $p_v^{j-1}$ need not be monotone. Omitting $[(1-\epsilon)L,L]$ costs at most $C\epsilon H_0(z)+o(1)$ at fixed interior $z$ since $p_u^{j-1}\le p_u$ with $p_u$ decreasing and $L p_{(1-\epsilon)L}(z)\le(1-\epsilon)^{-1}\int_0^L p_u(z)du$. At the interior stop the earlier short record is finite, so Fatou applies to the subtraction as in NLG49-4. Errors are controlled by
\[
               {\bf E}[1_{\{|Y_\tau|<1\}}H_0(Y_\tau)]\le H_0(Y).
\]
The term with $(\log n)/n$ in (1) costs $o(1)$ after dividing by $A_L$. Send $\epsilon$ to zero, proving (2) first on ordinary starts and then by harmonicity of the symmetric average.

Apply the boundary calculation of N293 §4. Here only the **averaged scalar** inequality (2) is needed. The left outer measure is $\mu_j$, since the bounded inner-circle correction has zero outer measure. On the right use the positive harmonic trace $d^{-1}\sum_Y H_{j-1}(Y)$ before subtracting ordinary arrivals. Integrating its boundary measure against the analytic stationary density $w$ of N283 gives exactly $\int w\,d\mu_{j-1}$ by N293 (4)'s contour calculation at every output angle. In the subtraction keep at least the interior $Y$ arrivals at the outer $X$ circle. Their symmetric average is the annular Poisson extension with zero inner data of $1_M(\xi)H_{j-1}(b(\xi))/d$, since the active boundary list has precisely those ordinary outputs. This holds first for bounded cutoffs of the endpoint test and then by monotone convergence, using domination by the trace of finite outer measure. Thus
\[
 \int w\,d\mu_j\le\int(w-k_o)d\mu_{j-1}
       \le(1-\epsilon_*)\int w\,d\mu_{j-1},\qquad
 k_o(\eta)=\int_M \frac{w(\xi)}d P_\eta(b(\xi))\,d\ell(\xi).          \tag{3}
\]
Here $\epsilon_*>0$ since $k_o$ is bounded below strictly by N291, and $w$ is bounded and bounded below by N293. No ordinary mark was evaluated on a singular input measure.

## 4. Actual counts

On a good tree at most one high child is lost per low parent, and every such parent has some low child. If every low path of length $j$ has fewer than $m$ parents losing a child, then $R_j\ge((d-1)/d)^{m-1}$. Indeed choose uniformly among low children at each parent. The expectation of the product of their low fractions along this path is exactly $R_j$. Also $1-R_1$ equals $1/d$ if the root has a high child, zero otherwise, at these good hits. This concerns high children at the **current contact**, not ordinary output marks at the limiting angle.

By (3) the normalized mass at the disk pole of $1-R_1$ tends to a strictly positive limit, since $\mu_1\le\mu_0$ and $w$ is strictly positive. But the mass of $R_j$ tends to $\mu_j(\mathbb T)\le C(1-\epsilon_*)^j$. Choose $J$ sufficiently large for fixed $m$, then apply these inequalities at $j=J$, discarding the integrable exceptions of NHI50-1. This proves the claim at the disk pole with positive normalized integrated mass, requiring a high child at the root. The pole start is merely the ordinary disk law evaluating a harmonic hitting distribution. The resulting hits are genuine points of the active collar. Equivalently the indicated spatial event has positive normalized mass from any fixed ordinary start by compact Harnack.

## 5. Bounded proportions for the high moduli

The high leaves can be required to have $|q|\le K n$ for a fixed sufficiently large $K$, throughout their retained histories. For a launched output motion write $B=\sup|\Im q|$ and $D=\sup |q|$ up to the end of that launch. From the line argument of NHI50-1 §2,
\[
    \int_1^L\Pr(B>n)\,dn\le C(1+A_L)
\]
uniformly on its compact starting pairs. Indeed a line at $n$ must be preceded by a parent short reach at $c n$ for a small fixed $c>0$, off an integrable error, and the latter costs at most $C p_{c n}(0)$ by Harnack and ordinary marginal completion. The integrated comparison of the two maxima in NLG49-4 §3 gives the same bound with $D$ instead, by absorbing on finite cutoffs and allowing the bounded initial positions.

Until the observation all the retained vertical records obey $|\Im q|\le C_0 n$ off integrable errors. After first reaching $|q|=n$ the chance to travel on to $K n$ before leaving the strip of this width is at most $C e^{-c'K}$ by the ordinary strip bound. Thus the normalized integrated cost of the modulus cutoff is at most $C_J e^{-c'K}+o(1)$ after summing over the finite expected number of launches. Choose $K$ large after $J$. This argument controls only the histories up to the tested observation under the vertical bound, not all ordinary motions after that stop.

The result concerns real finite contacts. A conclusion about their limiting poles, distinct physical low positions, or the price in the opposite sign would need additional arguments. The high contacts use the pure unit-plane signs via NHI50-1, and the analytic input from N293 uses the ordinary stopping mass forced by N291.
