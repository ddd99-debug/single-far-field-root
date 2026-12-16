# NHR57-4. Exponential angular cost for repeated short oscillations at a fixed fraction of the available bound

This gives a localized estimate with no assumed rate in the approach to a terminal point. In particular the terminal depth of NHR57-3 may be arbitrarily large. We prove the needed analytic estimate directly to allow termination depths depending on the angle.

## 1. A stopped cone estimate

Use the angular coordinate $z=u+it$ on the universal cover, $X=e^{iz}$. Let $f$ be analytic in $0<t<t_0$ on a sufficiently wide interval of angles, and bounded by $M$ on a compact upper substrip $t_0/3\le t\le 2t_0/3$. Fix $a>0$ small and $0<\rho<1/4$. Take any set of directions $E$ in a fixed compact angular interval. For each $\theta\in E$ suppose a positive cutoff $t_\theta<t_0/8$ is given and
\[
            |f(u+it)|\le M
  \quad\text{when}\quad
     |u-\theta|\le at,\qquad (1-\rho)t_\theta\le t\le t_0/2 .       \tag{1}
\]
On $\theta\in E$ count disjoint ordered subintervals of $[t_\theta,t_0/8]$ along the vertical ray whose endpoint values differ by at least $\epsilon M$, for fixed $\epsilon>0$. The outer angular measure of directions with at least $m$ such intervals is
\[
                            \le C_\epsilon e^{-c_\epsilon m}.     \tag{2}
\]
Dependence on the fixed geometric constants is suppressed. Finitely many initial compact levels can be omitted or included if their corresponding cone bounds hold. Finitely many functions can be handled by a union bound.

### A graph of bounded primitives

Let
\[
 g(u)=\min\left(t_0/3,\ \inf_{\theta\in E}
          \max\{(1-\rho)t_\theta,\ |u-\theta|/a\}\right).
\]
Then $0\le g\le t_0/3$ and $g$ is Lipschitz with constant $1/a$. The region $g(u)<t<t_0/2$ has $|f|\le M$ by (1) and the compact bound. A primitive $F$ of $f/M$ there is uniformly Lipschitz up to the graph. In fact two points can be joined by vertical segments and a horizontal segment just above the larger height and the intervening maximum of $g$, with total length bounded by a fixed multiple of their distance. If the larger height is near the upper cap one uses a horizontal segment at that height. This proves the Lipschitz estimate and continuous extension, including places where $g=0$.

Set $Z(u)=u+i g(u)$. Over the dyadic subintervals $J=[d,e]$ of a fixed initial interval use the two complex slopes
\[
 m_J=\frac{F(Z(e))-F(Z(d))}{|J|},\qquad
 z_J=\frac{Z(e)-Z(d)}{|J|}.
\]
The vector $D_J=(m_J,z_J)$ is a bounded dyadic martingale for angular length. In particular $\Re z_J=1$. The map $D\mapsto m/z$ is Lipschitz on the resulting bounded range.

### A local comparison valid even near the sides of a dyadic interval

Take dyadic intervals of length $\ell$ sufficiently small in terms of $a,\rho,t_0$, with a fixed additional angular buffer on either side of the overall interval. For every $\epsilon'>0$ there are a fixed integer $L$ and $\delta>0$ with the following property. If
\[
              |D_I-D_J|\le\delta
   \quad\text{for every descendant }I\subset J
                       \text{ in the first }L\text{ generations},
\]
then for every $\theta\in J\cap E$ and $t_\theta\le t$, $\ell/2\le t\le\ell$,
\[
             |f(\theta+it)/M-m_J/z_J|\le\epsilon'.                 \tag{3}
\]

For a proof by contradiction take $L\to\infty$, $\delta\to0$. Translate the left endpoint of $J$ to zero and dilate by $1/\ell$. Denote the rescaled graph by $h$ and subtract the starting value of $F$, dividing its differences by $\ell$. On $[-1,2]$ the rescaled graphs are uniformly bounded because at the test angle $g(\theta)\le(1-\rho)t\le\ell$. Take a fixed upper height larger than these graph bounds and $2$, allowed by the assumed smallness of $\ell$. The rescaled primitives are uniformly Lipschitz and bounded on this box above their graphs, and may be extended below by vertical projection for compactness. Take uniform limits of graphs and primitives, also limits $m,z$ of the initial slopes. The limit primitive is holomorphic above the limiting graph. The test points stay a fixed distance above the graph by $\rho$ and the Lipschitz bound. Therefore their derivatives converge along a subsequence by Cauchy's formula. At every dyadic endpoint $v$ in $[0,1]$, telescoping the limiting slope identities gives
\[
        v+i h(v)-i h(0)=zv,\qquad F_{\rm lim}(v+i h(v))=mv .
\]
These hold on the whole interval by continuity. Thus the limiting graph is a straight segment there and the primitive agrees on it with the complex affine function of slope $m/z$. Their holomorphic difference vanishes on an open straight boundary segment and extends by reflection as zero. By uniqueness it vanishes throughout the connected region over $[-1,2]$. This contradicts failure of (3), even for a test angle tending to an endpoint of $J$.

### Counting exceptional levels and large increments

Call $J$ bad if the slope hypothesis of (3) fails. For every dyadic $J_0$ of small enough initial size,
\[
                   \sum_{J\subset J_0,\ J\ {\rm bad}} |J|
                                     \le C_{\epsilon'}|J_0|.       \tag{4}
\]
Indeed each such $J$ has a subinterval at depth $\le L$ where $|D_I-D_J|>\delta$. The conditional squared increment over the next $L$ generations has mean at least $2^{-L}\delta^2$ by convexity. Summing, each one-step squared increment is counted at most $L$ times by orthogonality of martingale differences. The total one-step mean squared increments below $J_0$ sum to at most a constant by boundedness, proving (4). Consequently the number of bad ancestors along a dyadic ray has an exponential tail. To see it, the count below every such $J_0$ has uniformly bounded mean by (4), so the probability of traversing $2\lceil C_{\epsilon'}+1\rceil$ bad intervals is at most one half. Restart at the children after this count and iterate. Statements about parent intervals here are deterministic properties of the slopes, even though the definition uses finitely many later generations.

The number of disjoint index pairs along a dyadic ray with vector change at least a fixed $\beta>0$ also has an exponential tail. Start at the initial interval and successively stop when the vector has changed by $\beta/3$ from its last stopped value. The expected number of these stops is uniformly bounded by the squared martingale estimate at stopped times, first at finite depth and then by monotone convergence. Restart as for (4). Every pair of size $\beta$ contains a stop strictly after its first index and no later than its second, because a stop-free segment has change at most $2\beta/3$.

Apply (3) with $\epsilon'=\epsilon/4$ to the levels $\ell/2<t\le\ell$. A fixed level can account for only a bounded number of endpoints of disjoint intervals of oscillation at least $\epsilon M$. At most two such intervals can meet a level and also extend outside it, apart from shared endpoints. For those inside, Cauchy's derivative estimate gives $|f'|\le C M/t$ at the selected positions since $g(\theta)\le(1-\rho)t$ and $g$ is Lipschitz. Thus the total variation in one level is $O(M)$. The finitely many larger initial levels obey the same bound. All pairs not charged to these or to bad endpoints give vector changes bounded below by a positive constant by (3) and the Lipschitz ratio estimate. The two exponential counts prove (2), by covering the angular interval with finitely many initial dyadic intervals. Dyadic endpoints of the cover are null. The upper bounds are on measurable dyadic counts, so no measurability of the chosen cutoffs is required.

## 2. Application to actual high outputs

Fix $C_2>0$. In the setting of NHR57-2 let $E_R$ consist of directions admitting some finite $T$ and an active root with $|v_T|=R$, and such that $A(T)\le C_2\sqrt R$ and $H\le e^{\eta(K)\sqrt R}/2$. Here take $C_0=1$ in NHR57-3 and the resulting fixed $K$. Then
\[
                            |E_R|\le C e^{-cR}.                   \tag{5}
\]
Indeed for large $R$ the early test and (1) of NHR57-3 hold. Take one witnessing $T$ per direction. The short tube gives (1) of the present proof for fixed small $a,\rho$ and $t_\theta=e^{-T}$, on restricting to a sufficiently small fixed outer collar. Explicitly for $t\ge e^{-T}$ write the point as $X(s+w)$ with $s=-\log t$ and $w=-\log(1-i(u-\theta)/t)$, of modulus $\le c_0$ for small $a$. For $(1-\rho)e^{-T}\le t<e^{-T}$ take $s=T$ and add $\log(e^{-T}/t)$ to that shift. The remaining upper strip is compact. Each short branch can be continued as a holomorphic function on each angular lift, with a fixed finite cover of the angular circle by buffered intervals and both determinations retained. Apply (2) to the $cR$ separated oscillations of NHR57-3, trimming to their first witnessing endpoints and retaining a common sign and determination. Their size is at least $c'\sqrt R$ against $M=C_2\sqrt R$, so the fraction is fixed. This proves (5).

Estimate (5) is conditional on the path prices. It is strictly stronger than a square-root exponential estimate on these directions. The complement has not been shown to have comparable measure. In particular $A(T)$ can be much larger than $\sqrt R$ and neither (2) nor (5) has constants uniform when the fraction tends to zero. The $H$ cutoff alone also costs only a square-root exponential by area. No determination with an extra incident term of linear high type was used in deriving the separated oscillations.