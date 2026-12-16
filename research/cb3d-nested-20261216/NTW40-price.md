# NTW40. A single price for the entire ordinary fiber of one cusp and stronger angular energy

Use the hypotheses of NTW40-shear, in particular N270 and its consequence NTW40-6 for all logarithms in the same connected cusp $\mathcal C$ of unsigned intersection $m$. The focus is $e$, $b=c-e$, $D$ is the weighted short pair. Let $K_0$ be any compact ordinary set of $q$ values disjoint from $u,v$ and the simultaneous zeros of $D(q,e)$. For fixed sufficiently small $b\ne0$, count **all** points of this cusp over $b$ with $q=a\in K_0$ as $N(b)$, with local normalization multiplicities.

Use an actual label at any one of those points as reference. Its normalized homogeneous pair $G$ is the one in NTW40-unwrapped (1), continued from that ordinary point to the exterior anchor by one of finitely many fixed reference paths. Use its price $T$ in NTW40-unwrapped (3), enlarged by compact tests as in NTW40-barrier (2) and below. No inequality between the initial angular integers is assumed. Then
\[
                   N(b)\le C_{K_0}\{1+\log T\}.                     \tag{1}
\]
This replaces the log-size count NTW40-count (2) by a log of the **price**. The price uses the entire exterior derivative, so the statements have different norms. We also prove energy bounds for the complete exterior tests in §4. The constants need not be uniform as the compact approaches either deleted point.

## 1. Compact tests, moving labels and the angular budget

Choose $d>0$ small so that
\[
            g(q)=\tfrac12\log(|(q-u)(q-v)|/d^2)>c_*>0
                              \quad(q\in K_0).
\]
The region $g\ge0$ excludes two fixed small neighborhoods of the foci. Fix the exterior radius $R$ and a large anchor in the exterior. Include compact derivative tests $\log|\partial_q G_h|\le KT$ as in NTW40-barrier §2 for all $g\ge0$, $|q|\le R+10$ and a finite enlargement by the paths and test disks joining them to the exterior. Use also all initial portions of those paths. The further enlargements can be taken compact away from the foci. All path changes between comparison charts have bounded net increments in the two arguments about $u,v$. Use $|b|\le\rho$ so small that this entire compact family and the remaining exterior stay in the cusp and off the moving diagonal (the cusp ratio is small uniformly since $|x(q)|,1/|x(q)|$ are bounded there). The normalized weighted short column is single-valued on that family for these $b$, as in NTW40-barrier §1.

Start $n$ distinct lifts with $q_j\in K_0$ at the same regular opposite value, taking any finite subset and the reference label among them. Stop each upon $g(q_j)=0$ and call the others active. Before the common stops below, lift one $b$ Brownian motion with all the active labels. At their ordinary starting points all the actual homogeneous combinations differ from the transported reference by $\chi_j D$ on the comparison charts, with
\[
                    \log(1+|\chi_j|)\le C T_0                       \tag{2}
\]
for the starting reference price $T_0$. Indeed the reference has bounded value at its own true anchor by the normalized incident equation. Thus by its compact derivative tests and fixed path integrations it is bounded by $C\exp(KT_0+C)$ on every starting comparison chart. Each other actual normalized combination has bounded value at its own ordinary root. The lower bound on $\|D(q_j,c)\|$ for this compact proves (2).

Continue the reference combination as a function on the common lifted $b$ plane even after its initial root has been frozen. The normalized change of short coefficient for an active point on the local charts is bounded by
\[
   C(1+|\chi_j|+\sup|\Delta\arg(q_j-u)|+\sup|\Delta\arg(q_j-v)|).
                                                                    \tag{3}
\]
Indeed $d\log x(q_j)$ accounts for the additional cusp turn, the common $b$ winding has already been included in the reference, and the scale contributes at most a sign before normalization. The suprema are of *net* argument changes. When a label is in the large exterior chart no further cut there is required.

Let $S=\max(T_0,S_*)$ for a large fixed floor. For $z\ge2$ stop additionally at the first time any active argument displacement in (3) reaches $\exp(Sz^{1/4})$. Up to height cap $|q_j|\le z S$, the cost of this failure is at most
\[
                      C n (z S)^2 \exp(-2 S z^{1/4}).               \tag{4}
\]
In each marginal Brownian clock the quadratic variations of the arguments are bounded by a constant times the clock up to $g=0$, since the foci are separated. The expected clock to exit the disk of radius $z S$ is $O((z S)^2)$, and the maximal inequality and a union bound give (4). Earlier common stops cannot increase this estimate. No angle of $b$ enters the budget.

## 2. Controlling the maximum of the active heights

Use the basic common stops of at most one active label, $|b|=\rho$, or any active modulus reaching a large finite $U$. Until these stops the lifts exist in the usual stopped sense: work first on compact annular $b$ ranges, where normalized finite charts apply and the countable critical values are polar. The cusp boundary and diagonal are inaccessible in these ranges, $q$ has the upper cap and remains away from both foci. The bounded $b$ clock cannot hit zero; exhaust by inner cutoffs. Distinct lifts remain distinct by local uniqueness and reversal.

For estimating the probability that an active modulus first reaches $zS\le U$, add temporarily the argument stop above and the upper price stop
\[
      T=C_2 S z^{1/2},\qquad
                   F=C_2 S z^{1/4}\ \text{as clipping floor}.
\]
Choose $C_2$ fixed so large that the log of (3) is at most $F/10$ up to these temporary stops, by (2). Write $\tau=\max(T,F)$ where $T$ is the current price of the continued reference alone. The actual exterior price of **every** large active label is at most $C\tau$, by adding the short multiple from (3) to the reference tests. The short derivative costs $C\exp(C\sqrt{|q|})$, so this follows from the plateau and exterior growth in NTW40-unwrapped (3) with a fixed enlargement of $\tau$. Thus at least one active label lies at $|q|\le L\tau$. In fact if there are two labels above the fixed high threshold, NTW40-shear (1) gives a smaller modulus $\le C\sqrt{\tau}$. If not, at least one is below that fixed threshold. Increase $S_*$ once.

The clipped $\log\tau$ has a bounded local gradient in the $b$ coordinate on the open lifted band of the still active comparisons. To check the moving anchor, at the smaller label above the reference value is bounded by the weighted entire term divided by $m$, plus its relative change (3) times $D$. This gives $C\exp(K\tau)$ there by $|q|\le L\tau$, the original large $K$ and the bound $F/10$ on the log change. Compact-chart transitions add at most fixed constants. Integrating as in NTW40-barrier §2 and NTW40-unwrapped §3 gives the bound on the values of the reference needed for the derivative of the tests, hence the claimed log gradient. It is enough that a root with this anchor inequality be present at each projected point. Equivalently use the open union of the projected bands allowing twice the angular budget and a slightly enlarged height cutoff; at an interior point all needed local inequalities have room by choosing $C_2$ and the floor with fixed slack. On these open sets the price is a function of the continued reference on the $b$ logarithmic plane. It does not require knowing which labels remain active on a particular path.

The lifted oscillation estimate NTW40-unwrapped (7) therefore bounds the upper price failure by $C z^{-c}$, since the change of the clipped log needed is $\frac14\log z$. Up to the temporary stops, integration to every active label from the same smaller anchor, using (3) for each other label, gives
\[
                |\Re q_j|\le C S z^{7/8}.
\]
Indeed the reference derivative test up to $zS$ has log at most $C S z^{1/2}+C\log(e_{\rm num}S z)(zS)^{3/4}\le C'S z^{7/8}$. The short terms and sine costs are smaller, and the two genuine exponents test either sign of $\Re q_j$. Thus the first displacement to $zS$ before the other stops costs at most $Cn\exp(-c z^{1/8})$ for sufficiently large $z$, by the marginal Brownian strip estimate. The floor ensures all starting moduli are $\le S$.

With $M$ the supremum of all active moduli up to the basic stops, combine (4) and these bounds:
\[
             \Pr(M\ge zS)\le Cz^{-c}
                     +\min(1,C n\exp(-c z^{1/8})),\qquad z\ge2.
\]
This is uniform in $U$ (the event is empty if $z S>U$). Integration gives
\[
             \mathbb E\log(1+M/S)\le C+C\log\log(e_{\rm num}+n).     \tag{5}
\]
For example split the integral in $dz/z$ at a fixed large multiple of $(1+\log(e_{\rm num}+n))^8$.

## 3. Summing the harmonic weights

The sum of the $g(q_j)$, each frozen at its own lower exit, is a bounded martingale up to the basic stops at fixed $U$. At $|b|=\rho$ all active points are in a fixed compact part of the normalization by N152, local properness and exclusion of both foci. The fiber count with multiplicities there and the moduli are uniformly bounded by compact local finiteness with nonconstant opposite projection. Hence the terminal sum there is bounded uniformly even if the initial family was large. At a stop with at most one active label the sum is at most $C+\log(1+M)$. At the upper cap the sum is $O(n(1+\log U))$, whose expected contribution tends to zero as $U\to\infty$ by the tail bound with fixed $n,S$. Taking expectations and using (5) yields
\[
          n c_*\le \log S+C+C\log\log(e_{\rm num}+n).
\]
Absorb the last term to obtain (1). Approximation by nearby regular values and local finite normalization give the same assertion with multiplicities; take a slightly larger compact avoiding the same deleted set and short zeros, and continue the reference chart near the selected point. The price is continuous in that chart.

## 4. Consequence on the ordinary inverse orbits

Return to the fixed ordinary band of NTW40-returns, now included in $K_0$ with margins. Use the enlarged actual reference price at the current label in its fixed test system, reset on each $x$ turn exactly as in NTW40-count §3. Here are two useful choices of weights for the exterior derivative tests, leaving the compact tests $\log|\partial_q G_h|\le K t$ unchanged:
\[
 \begin{array}{ll}
   W_t^{(1)}(l)=Kt+\log(e_{\rm num}t)l^{3/4},&
   W_t^{(2)}(l)=Kt+t^{1/4}l^{3/4}.
 \end{array}
\]
Denote by $t_1,t_2$ their least prices above a sufficiently large fixed floor. The price $T$ in (1) satisfies
\[
                 T\le C t_1,\qquad \log T\le C t_2^{1/4}.            \tag{6}
\]
For $t_1$, at $T=Ct_1$ the missing plateau loss is $O((C t_1)^{3/4}\log(e_{\rm num}C t_1))$, absorbed in the increased linear term for a large fixed choice of $C$ and floor. For $t_2$ take $T=\exp(Ct_2^{1/4})$ so that the same plateau loss is negligible and the exterior coefficient is larger. In particular $t_1$ is comparable to the original clipped price.

On an ordinary turn with no reset, at an active level $t=t_i$ the mixed equation at a fixed exterior test gives
\[
  |\partial_b\log\partial_q G_h|
              \le C(1+l^{1/4}/a_i(t)),\qquad
       a_1(t)=\log(e_{\rm num}t),\quad a_2(t)=t^{1/4}.                \tag{7}
\]
Indeed integrate the derivative from the true ordinary anchor using compact paths then a radial primitive. For $0\le r\le l$, $l^{3/4}-r^{3/4}\ge(3/4)(l-r) l^{-1/4}$, giving the stated primitive cost relative to the active bound. The compact parts have bounded path lengths, the ordinary forcing is bounded and all mixed coefficients are bounded on these tests. Rotating to the radial direction costs only a bounded path at the fixed inner radius. At the fixed compact tests the right side can be replaced by a constant. Thus dividing by $\partial_t W_t^{(i)}$ yields along the lift
\[
                      |d t_1^{2/3}|\le C|db|,
               \qquad |d t_2|\le C|db|.                             \tag{8}
\]
For the first quotient use $(1+l^{1/4})/(1+l^{3/4}/t)\le C t^{1/3}$. For the second use $(1+(l/t)^{1/4})/(1+(l/t)^{3/4})\le C$. These active-test arguments apply to the locally Lipschitz sup price as usual by discarding distant tests locally. At a turn reset the change in the price itself is $O(e^{-c t_i})$ with either limiting value, since only a fixed short multiple is added to the reference, and its exterior log cost $C+C\sqrt l$ is below either weight by at least $c t_i-C$ uniformly after raising the floor. The same applies on the finite compact comparison systems, by continuation from fixed paths at the reset. Inside each turn one test system based on a fixed unwrapped comparison rectangle can be used, without further resets.

At every fiber point (1),(6) bound $N(b)$ by both $C(1+\log t_1)$ and $C t_2^{1/4}$. The area formula thus gives, on the ordinary cusp band for small $b$,
\[
   \int \left(\frac{1}{1+\log t_1}+\frac{1}{t_2^{1/4}}\right)
                  \frac{|db|^2}{|b|^2\log^2(1/|b|)}<\infty .
\]
As in NTW40-count (4), along both tails of every nonperiodic orbit for almost every regular radius, this implies finite ordinary angular Dirichlet integrals for the two real quantities
\[
              t_1^{2/3}/\sqrt{1+\log t_1},\qquad t_2^{7/8}
\]
away from resets, by (8). To handle the reset jumps replace each $t_i$ by its maximum with $C_3\log(3+\theta)$ for a sufficiently large fixed $C_3$ and elapsed absolute angle $\theta$ along the chosen tail. The new floor contributes a square-integrable derivative, the jumps cost $O((3+\theta)^{-2})$, and one may drop the floor in upper estimates. The variation and discrete Hardy argument of NTW40-count (5) gives
\[
       \sum_{j\ge1}\frac{1}{j^2}
         \sup_{2\pi j\le\theta\le2\pi(j+1)}
            \left(\frac{t_1^{4/3}}{1+\log t_1}+ t_2^{7/4}\right)
                                                            <\infty. \tag{9}
\]
The quantities with finite squared increments are $o(\sqrt j)$ uniformly on the $j$-th turn by Cauchy–Schwarz applied after an arbitrarily late fixed index. In particular the log-size $\mu$ of every fixed compact profile in NTW40-count using this test family is $o(j^{4/7})$, since $1+\mu\le C t_2$ by definition and the ordinary primitive. The original exterior price is $o(j^{3/4}(\log j)^{3/4})$ by $t_1$. One can enlarge the compact path system a fixed amount before starting.

These estimates leave open arbitrary growth on the *rest* of the deleted disk. For example positive costs of order $\log(3+j)$ satisfy both sums in (9), while a linearly increasing integer shear costs just such a logarithm at the level of log-size. This comparison is not an example of fields satisfying the wall equations. In particular no assertion of contradiction from (9) alone is made. The product bound and the strip bound in §2 use the pure incident pair, and need not hold under a general mixed incident density.
