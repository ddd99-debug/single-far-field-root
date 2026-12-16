# NML53-5. Local approximate square roots can be charged at separate values

This extends NML53-4 to a conditional obstruction with no specified global inverse functions. A small approximation error at a branch value by itself does not imply that an analytic quotient has a removable pole. The test below uses overlapping subharmonic comparisons.

Let $X$ be a disk Brownian input with the same clock convention as NML53-4 and $B=\log(1/(1-|X|^2))$. Work up to honest observed cutoffs with $B\le Cn$. Let $T$ be holomorphic along the lift, initially in a fixed compact annulus of the nonzero plane, with
\[
                       \frac{|T'|}{1+|T|^2}\le e^{B+o(n)}.         \tag{1}
\]
Choose $m>8$ distinct points $r_j$ of the plane, fixed or earlier measurable. Their moduli are at most $e^{o(n)}$ and their mutual separations are at least $e^{-o(n)}$. Use disjoint disks about them of radii $R_j\le1$, $R_j\ge e^{-o(n)}$, less than one third of the minimum separation. Suppose, while $|T-r_j|<R_j$, we have a continued holomorphic $L_j$ with
\[
 |L_j'|\le e^{B+o(n)}.
\]
On the crossing annulus $2^{-24}R_j\le |T-r_j|\le R_j$ require
\[
       |L_j| \ \in [\tfrac12,2]\sqrt{|T-r_j|},\qquad
                       |T'-2L_jL_j'|\le e^{B-\delta n}             \tag{2}
\]
for fixed $\delta>0$. In particular these hypotheses allow small analytic perturbations of a square root, without actual divisibility or any assumption on the values of $L_j$ at the center. Cauchy on charts of radius at least $e^{-B-o(n)}$ gives the derivative condition from an exponentially accurate square approximation on those charts. A sign change of an $L_j$ does not matter. Until an earlier stopping condition, its continued modulus of the derivative in its test disk must be well defined on the used charts.

Then
\[
          \limsup_{n\to\infty}\Pr\{\text{reach }|T|\le e^{-\gamma n}
                                  \text{ before cutoff}\}
                 \le \frac{2 C}{\gamma(m/8-1)}.                     \tag{3}
\]
Uniform little-oh bounds are understood with $m$ fixed before the limit.

## 1. Patching the differential

Set $a=1/4$, $b=m/8-1$, $D_T=1+|T|^2$. Use outside the smaller disks the function
\[
      U_0=\log|T'|-a\sum_j\log|T-r_j|+b\log D_T .
\]
Inside disk $j$ use
\[
      U_j=\log|L_j'|+\log(R_j^{1/4}/4)
               -a\sum_{l\ne j}\log|T-r_l|+b\log D_T .
\]
All these expressions are subharmonic on their specified regions, with drift at least $b$ times the drift of $\log D_T$. At large $T$ the powers in $U_0$ leave $|T'|/D_T$ after exponentiation, so $U_0\le B+o(n)$ by (1). On bounded or subexponentially large parts away from the smaller disks the same estimate holds by separation and the radii. The $U_j$ satisfy the same upper bound.

Use a common floor $B-\epsilon n$ with $0<\epsilon<\delta/4$. On each overlap annulus use the maximum of this floor, $U_0$ and $U_j$. Elsewhere use the maximum of the floor and the available expression. This gives a continuous subharmonic function $U$ through the seams. In detail, with $u=|T-r_j|$, divide the exponentials of the two unfloored expressions by their common factor. The resulting numbers are
\[
                   |T'|u^{-1/4},\qquad |L_j'| R_j^{1/4}/4 .
\]
The first is between $u^{1/4}|L_j'|$ and $4u^{1/4}|L_j'|$ up to additive error $e^{B-\delta n}u^{-1/4}$ by (2). At $u=R_j$ the first dominates the second with a fixed strict factor, and at $u=2^{-24}R_j$ the second dominates the first with a fixed strict factor, whenever the larger test exceeds the floor. Indeed the common factor and $u^{-1/4}$ are $e^{o(n)}$ on these overlaps, so the additive error is absorbed otherwise. These comparisons hold in neighborhoods inside the corresponding annular boundaries. This proves the assertion on the maxima. With derivative bounds imposed as observed tests, use strict buffers and stop on their violation. All comparisons are determinations on the actual chart.

## 2. Drift where the floor is active

Write $E$ for the sphere drift integral of NML53-4. Wherever an unfloored term is strictly above the floor the local maximum has drift at least $b\,dE$. Everywhere the drift is nonnegative. In particular,
\[
 {\bf E}\int 1_{\{U>B-\epsilon n\}} b\,dE\le (C+\epsilon)n+o(n),    \tag{4}
\]
by the global bound and initial floor. For clarity this follows by applying local subharmonic comparison to $U-b\log D_T$ in the open set where $U$ exceeds the floor and to $U$ globally. Their local Brownian finite-variation measures give the asserted inequality there and elsewhere. Equivalently localize to interior charts and use smooth convex regularizations of maxima, then exhaust the strict open set. The floor itself is subharmonic. Earlier killing only shortens the tests.

On the floor outside the small disks, $U_0\le B-\epsilon n$ forces $|T'|/D_T\le e^{B-\epsilon n+o(n)}$. Inside a disk an upper estimate for $|L_j'|$ alone does not suffice at its center under (2). To account for these inner regions use the following bounded correction to the **energy being tested**.

Choose a smooth function $\chi(t)$ with $0\le\chi\le1$, equal to zero on the closed disks about $r_j$ of radii $2^{-23}R_j$, and equal to one off those of radii $2^{-22}R_j$. Set $dE_\chi=\chi(T)\,dE$. Then all the $\chi$-energy on the floor is negligible: its expectation is at most
\[
       2 e^{-2\epsilon n+o(n)}
               {\bf E}\int e^{2B}\,d[\Re X]=o(1),
\]
since the expectation on the right is $O(n)$ by the drift identity for $B$. Thus (4) bounds the expected $E_\chi$ up to $o(1)$. To avoid any dependence on $m$, shrink the initially chosen radii if necessary, or use their disjointness. The removed area in the probability measure $d\mu(t)=\pi^{-1}(1+|t|^2)^{-2}dA(t)$ is bounded by $C_1\,2^{-44}$ with an absolute $C_1$, since this density has bounded ratio on each disk of radius at most one. The same proof permits $2^{-24}$ in (2) replaced by any smaller fixed factor. 

## 3. The inner hit still forces this restricted energy

Put $a_\chi=\int\chi\,d\mu>1/2$, by the preceding bound. More explicitly the density ratio in any unit disk is at most $81$, by $1+(r+2)^2\le9(1+r^2)$, so $81\cdot 2^{-44}$ suffices. Use
\[
 \Theta(t)=2\int \chi(w)\log|t-w|\,d\mu(w)-a_\chi\log|t|.
\]
Its drift up to hitting the inner circle is precisely $dE_\chi$ by $\Delta\log|t-w|=2\pi\delta_w$. It has a uniform lower bound, is bounded above on the initial compact annulus, and on the inner hit is at least $a_\chi\gamma n-O(1)$. Indeed the negative part of the first integral is uniformly bounded by the bounded density and local integrability of the logarithm. For $|t|\ge2$ restrict to $|w|\le|t|/2$, losing measure at most $4/|t|^2$ and bounding the positive part there from below by $\log(|t|/2)$. The initial upper bound uses the finite logarithmic moment of $\mu$. These facts also justify sampling on compact localizations and removing the cuts with nonnegative shifts. Consequently (4) yields (3) with the stated factor two by sending $\epsilon$ down. 

The proposition charges only a common scalar parameter $T$ admitting these distinct local tests. In the exact N412 instance one takes the appropriate roots of $1+c_j^2T^2$ and divides $\cosh(W_j/2)$ by the regular square root of the other factor. In general neither the existence of such tests nor the hypothesized crossing comparison follows merely from simultaneous exponential accuracy at the end. In particular this is not a substitute for identifying a common parameter from the true wall equations.
