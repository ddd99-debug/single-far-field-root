# NOR41. Contradiction on the isolated toroidal pair by averaging the terminal height of a corridor transfer

Use the conditional hypotheses and notation of N274 and N275. Assume the antecedents of NTW40-price, in particular N270 and NTW40-shear. Under those hypotheses the isolated toroidal pair alternative is impossible. We prove this by changing the distribution of N275's transfers. The resulting paths have finite expected length in a **specific** metric pulled back from the $b$ plane. Every escaping path must instead have infinite length in that metric. We need no Dirichlet gluing across a shear seam and no bound for $d\log T$ at uncontrolled values of the derivative below the high root.

The two ingredients beyond the unweighted area bounds of N275 are the harmonic **sum**, not merely the number, of capped high labels at a fiber and the **entire** ordinary fiber estimate starting with the price of any one ordinary label. We spell out both. The averaging will be over many logarithmically separated choices of terminal size. Intermediate excursions are needed to reach them; choosing the largest terminal size directly from the old starting density is not justified.

## 1. The corridor and three area inequalities

Take the genuine single cusp, comparator and slit of N274. Use N275's deep corridor, section $|q|=R$ and cylinder coordinates
\[
    t=\log(|q|/R),\quad \theta=\arg q,\qquad L=\log(T/R)\ge0.
\]
The fixed integer $j$ on each lifted high piece, given by the continued logarithm of $x$ relative to its exterior branch, increases by $d$ on the ordinary trip with $d$ positive turns about $x=0$. Choose the control constants in N274 larger than $\exp(2)$. Use the finite transverse strip construction of N275 §2, with one choice specified more carefully: the **whole ordinary trip** including the bounded alignment portions must be on compact charts disjoint from the two foci and the simultaneous zeros of $D(q,e)$. This is possible. Take $R$ sufficiently large for the uniform deep bound, avoiding the discrete set of radii of short zeros. Use an alignment thickness $0<t<\delta$ with fixed $\delta>0$ sufficiently small in place of $0<t<1$ if necessary. Join that section to $R_*$ through a fixed ordinary tube in the exterior avoiding the discrete zeros. The tube from there to the $x$ circle and the $x$ circle band are as in N274, with small margins. The entire trip, denoted by $\mathcal O$ in area estimates, uses only finitely many ordinary charts. Its lengths and all chart constants are fixed before taking any of the large transfer parameters.

Use the price from NTW40-price on these charts. The finite enlargement for tests with $g(q)\ge0$ there can be made when setting up the original compact paths, taking the holes small enough to include the fixed system of N274 and all the exterior; the later paths with $|q|\ge R_*$ use the existing exterior tests and fixed connecting paths. Equivalently choose the small $b$ cutoff for the full enlarged comparison system of compact paths first, then take $R$ large in the pre-existing exterior. The derivative tests on the unbounded exterior and the fixed compact family do not require a shrinking $b$ cutoff as $R$ grows. Increase the constant floor for $T$ once. Upper bounds on this enlarged price still imply the high exclusions in N272 and N274. In local ordinary charts different bounded choices of comparison path change $L$ by a bounded constant; use one measurable chart choice on overlapping pieces in area integrals, or count the finite systems separately. During an ordinary trip changes of charts and full-turn resets contribute a total at most $C(1+d)$ to variations of $L$, by N275 §1. On the high cylinder there is no reset. We use
\[
  |dL|\le C |db|\quad\text{on the high part where }L\ge t
       \quad\text{and on the fixed ordinary charts between resets}. \tag{1}
\]

Take $\rho<e_{\rm num}^{-2}$, $e_{\rm num}=\exp(1)$, and write
\[
            W(b)=\frac1{|b|\log(1/|b|)}\qquad (0<|b|<\rho).
\]
It is bounded below by a positive constant and $W^2$ is integrable with respect to planar area there. All integrals in (2) use the pullback $|db|^2$ of this area to the normalization. For every sufficiently large $H$,
\[
\begin{split}
 \int_{\{0\le t\le2H,\ L\le 4H\}} (1+t) W^2 |db|^2 &\le C H,\\
 \int_{\{t\ \text{sufficiently large},\ L\le t+1\}} W^2 |db|^2 &\le C,\\
 \int_{\mathcal O}\frac{W^2 |db|^2}{1+L} &\le C .                    \tag{2}
\end{split}
\]
The second inequality follows from N272. The last follows from NTW40-price (1), which applies here at **each** root for every fixed $b$ in the small disk. If $N$ is the number over $b$ on the given ordinary compact system, $N\le C(1+L(P))$ at any such point $P$ after adjusting for fixed $R$. Hence the sum of $1/(1+L(P))$ over these $N$ points is bounded, even if the prices vary greatly. This is stronger than a bound on the number with price below a prescribed cap.

For the first inequality use precisely the stopped harmonic sum in NTW40-price §§1–3 as in N275 (1), retaining its initial values. At a common $b$ take any finite sublist of the points of this first set, with $n$ members. All have actual price $\le R e^{4H}$ and modulus $\le R e^{2H}$. Comparing the normalized derivatives at the fixed anchor where at least one short derivative is bounded away from zero (NTW40-unwrapped (5)) gives $\log(1+|\chi_i-\chi_1|)\le C R e^{4H}$. Thus in the proof there one can take $S=C' R e^{4H}$, enlarging the fixed constant if needed. The starting heights are below $S$ and none of the stopped estimates uses bounded initial heights beyond that or a short lower bound at the moving initial points once this coefficient estimate is available. In particular the harmonic function
\[
          g(q)=\tfrac12\log(|(q-u)(q-v)|/d_0^2)
\]
with the fixed small hole parameter $d_0$ has sum over the starting points bounded by $\log S+C+C\log\log(e_{\rm num}+n)$ by (5) and §3 of NTW40-price. For $|q|\ge R$ its initial values satisfy $g(q)\ge c(1+t)$ with a fixed $c>0$. Absorb the double logarithm of $n$ against half of this linear lower bound. This gives $\sum(1+t)\le C H$ over every such fiber. Integrating against $W^2dA(b)$ proves the first assertion. The preceding uses of area only require regular fibers.

We use the lifted paths and transverse initial measure construction of N275 §2. In particular, from the section one may start with mass one on a fixed compact subset, section density $\le C/K_0$ with respect to angle per point, and mass per $j$ at most $C/K_0$, for any sufficiently large fixed integer $K_0$. The initial price bound can depend arbitrarily on $K_0$. All paths below on finite ranges are taken up to their stated stops. The Fubini continuation of N275 applies: on a bounded rectangle at a finite price cap, (2) and the capped counts give finite area for $W^2|db|^2$, so almost every transverse lift cannot approach $b=0$ before these stops. The argument on an ordinary trip uses fixed charts with finitely many resets in each finite trip. Critical values do not interfere by the transverse choices and countable exhaustion.

For any family of paths let $\sigma$ denote its expected arclength density on the normalization in the metric of N275 ($dt^2+d\theta^2$ on the cylinder). We use unnormalized surviving measures throughout. Then the expected $W|db|$ length is the area pairing of $\sigma$ with the norm of $W\,db$ in this metric. All estimates hold for the portions before killing, and include the cost incurred by the paths that are killed. Discarding paths can only decrease the densities.

## 2. One excursion, with arbitrary angular length parameter

Suppose at the section the subprobability law has density $\le D_0$ per point, mass $\le C/K$ per integer $j$ and $L\le H/4$. An excursion at scale $H$ has three parts.

**Ascent.** Use the vertical ascent and independent uniform level $s\in[H,2H]$ of N275 §3. Kill at $L=3H$ or if $L>s$ at arrival. The lost mass is at most $C\sqrt{D_0}$. Indeed test the continued ascent to $2H$ subject to the price stop, before sampling the target. Its expected arclength density is $\le D_0$ at each point by reversal and its total integral is $\le2H$. The unweighted area bound of N275 gives expected $|db|$ length $\le CH\sqrt{D_0}$. For $w_0=(L-t)_+$ one has $w_0'\le{\bf1}_{L>t}(C|db/dt|-1)$ on each regular vertical path. Reaching the upper price stop thus needs at least $cH$ of variation. Except for paths of that cost, $w_0$ reaches zero by $t=H$ and the length of the remaining set with $w_0>0$ is at most $C\int|db|$. The random level then gives the asserted loss.

A better bound for the expected **weighted** length of an ascent follows from (2). At each fixed $t$ the angular integral of the density is at most one, as paths visit a level at most once. Thus
\[
 \int\frac{\sigma^2}{1+t}\,dA_{\rm cyl}\le C D_0\log(2H),\qquad
             \mathbb E\int_{\rm ascent} W|db|
                 \le C\sqrt{H D_0\log(2H)}.                         \tag{3}
\]
The factor $1+t$ retained in (2) is essential here.

**Rotation.** Move in the increasing angular direction at level $s$ for a uniform length in $[0,M]$, with $M\ge H$ to be chosen, killing at $L=s+1$. The mass at each integer for the ascent endpoints at any proposed level, before any conditioning on survival, is at most $C/K$. By N274 no trajectory staying under the stated cutoff can revisit a point. A revisit along this positive circle would include a whole controlled closed regular level. Therefore the expected rotation length density satisfies
\[
          \|\sigma_{\rm rot}\|_\infty\le C/(K H),\qquad
                  \int \sigma_{\rm rot}^2\le C M/(K H).             \tag{4}
\]
Indeed each starting point of that integer contributes at most one passage at a target angle on its lifted circle, and the factor $1/H$ is the level density. The total expected length is at most $M$. Likewise, conditional on any proposed regular level, the endpoint density per point is at most $C/(K M)$ by the uniform length law. This is still true after averaging for the reverse vertical transport back to the section. To incur a rotation loss requires at least a fixed $|db|$ length on $s\le L\le s+1$ by (1), hence a fixed $W|db|$ length. For $M=H$ the second estimate of (2) and (4) give both expected weighted length and loss $\le C/\sqrt K$. For $M=K H$ use §3 below in place of this last estimate.

**Descent.** Descend vertically to the section, killing at $L=3H$. Both the density of the descending expected arclength and the final density on the section are $\le C/(K M)$ by the preceding endpoint estimate and reversal, with level slices of mass at most one. The same argument as (3) gives
\[
                 \mathbb E\int_{\rm descent} W |db|
                     \le C\sqrt{\frac{H\log(2H)}{K M}}.             \tag{5}
\]
The loss is $\le C/\sqrt{K M}$: use the unweighted $CH$ area estimate, the squared length-density integral $\le C H/(K M)$, and the required $cH$ variation on the part $L\ge2H+1$. None of the three parts changes $j$.

## 3. A block with a random terminal scale

Let $K$ be the current large integer parameter and $A$ a starting scale with $A\ge C K^2$. Put
\[
        B=\lfloor K^{1/5}\rfloor,\qquad
            H_l=16^l A\quad (0\le l<B).
\]
Choose a terminal index $r$ uniformly among $0,\ldots,B-1$. For $l<r$ perform the preceding excursion with $H=H_l$ and $M=H_l$, returning to the section **without** any ordinary trip. At $l=r$ perform the excursion at $H=H_r$ with $M=K H_r$. Only after that terminal excursion make the ordinary trip. The section price before each successive excursion is $\le H_l/4$ since $3H_{l-1}<H_l/4$. We write the estimates conditional on all **earlier blocks' discrete choices** of terminal indices, never conditioning on survival. The current block start $A$ can depend on those earlier indices.

For each fixed choice $r$, the incoming density to any excursion after the first in the block is $\le C/(K H_{l-1})$ by (4) and reversal. The count per $j$ is preserved as an upper bound. If the initial section density is $\le C/(K A)$, (3) and (5) bound the weighted length of all radial legs in this block by
\[
                      C B\sqrt{\log(2H_{B-1})/K}.                   \tag{6}
\]
The initial density requirement here can be dropped in the first block, replacing its very first ascent bound by the finite number $C\sqrt{A D_0\log(2A)}$ with $D_0\le C/K$. This possible large cost is incurred only once. The **loss** on all radial legs is $\le C B/\sqrt K$ even in the first block, by the separate loss estimates of §2. The intermediate rotations cost at most $C B/\sqrt K$ in weighted length and in loss.

For the terminal rotation, let $\sigma_l$ denote the expected density for the choice $r=l$, conditional on that discrete choice but still including all previous killing. By (4), its squared integral is $\le C$ and its support is in $H_l\le t\le2H_l$, $L\le t+1$. These supports are disjoint for different $l$. Thus the averaged terminal rotation has
\[
                  \int \left(\frac1B\sum_l\sigma_l\right)^2
                         \le C/B .
\]
The second inequality of (2) gives expected weighted length at most $C/\sqrt B$, and hence the same order of loss. The factor $K$ in the terminal length $M=K H_l$ is allowed because of this averaging. There is no assumption of independence of the actual arrival distributions at different levels.

For each fixed terminal index the descending section density per point is now $\le C/(K^2 H_l)$. Perform the ordinary trip of N275 §2 with $d$ independently uniform on $K,\ldots,2K-1$, killing at $|b|=\rho/2$ or $L\ge4H_l$. In specifying the trip use the finite charts of §1. Let $\tau_l$ be its expected length density conditional on that index. We have
\[
      \|\tau_l\|_\infty\le C/(K H_l),\qquad
      \int\tau_l\le C K,\qquad
                    \operatorname{supp}\tau_l\subset\{L\le5H_l\}.
                                                                    \tag{7}
\]
For the first inequality each of the $O(K)$ passages has density bounded by a fixed multiple of the incoming density by the fixed strip transport, including the uniform auxiliary level for alignment. For the full-turn portions one may use the same lifted angular coordinate on successive turns with the fixed base transversal parameter, so that the transverse distortion does not multiply with $d$. The last bound allows all fixed chart changes with slack. At a price failure the necessary continuous variation of $L$ is at least $c H_l$ since all jumps together cost $O(K)$, and therefore the weighted length is at least a constant. A radial cutoff failure also needs at least a constant weighted length because $|b|<\rho/8$ at the initial section.

Use the third inequality of (2). For $i\le l$, (7) yields
\[
        \int_{\mathcal O}(1+L)\tau_i\tau_l
             \le C H_i\,\|\tau_l\|_\infty\int\tau_i
             \le C H_i/H_l .
\]
This includes $i=l$. Consequently
\[
        \int_{\mathcal O}(1+L)
              \left(\frac1B\sum_l\tau_l\right)^2\le C/B .
\]
By Cauchy–Schwarz the averaged expected weighted ordinary length is $\le C/\sqrt B$, as is its loss. This argument uses the full count with the price at the **cheapest** ordinary point available in the fiber, and keeps the same cost convention up to bounded chart resets. A mere upper bound for a sublist with prescribed price cap would not justify the third inequality of (2).

For each fixed choice $r=l$ the **endpoint** density per point of the ordinary trip on the section is $\le C/(K^2 H_l)$. Indeed at fixed $d$ each complete trip transports the starting transverse density with uniformly bounded multiplicity and distortion by the construction in N275 §2. Averaging over the choices of $d$ preserves that bound. The mass per integer $j$ is $\le 1/K$: each starting integer can reach any specified final integer for at most one choice of $d$, and killing only reduces the contribution.

## 4. Iteration and contradiction

Take $K_n=2^n K_0$ and choose a fixed sufficiently large $A_0\ge C K_0^2$ so the compact initial law of §1 has $L\le A_0/4$. On completing a block at index $r$ set
\[
                    A_{n+1}=16 H_r .
\]
This is a random scale, known after the discrete choices through that block. The incoming section law to the next block, conditional on these discrete choices only and still using subprobabilities, has price $\le4H_r=A_{n+1}/4$, density per point $\le C/(K_{n+1}A_{n+1})$ and mass per integer $\le2/K_{n+1}$. All constants are independent of the number of blocks: the rotation regenerates its endpoint bound from the mass per integer, and the ordinary random turn regenerates the mass-per-integer bound from total mass at most one. No normalization by a small conditional survival probability is made. Also $A_{n+1}\ge C K_{n+1}^2$ remains true.

Write $B_n=\lfloor K_n^{1/5}\rfloor$. By the per-block loss estimates the total discarded mass is at most
\[
                C\sum_{n\ge0}\left(B_n/\sqrt{K_n}+B_n^{-1/2}\right).
\]
Choose $K_0$ sufficiently large so this is less than $1/2$. The first-block loss estimate did not use any relation of the initial compact price to $K_0$. For the weighted length estimate note that for **every** history
\[
       \log(2\cdot16^{B_n-1}A_n)
          \le \log(2A_0)+(\log16)\sum_{i\le n} B_i
          \le \log(2A_0)+C K_n^{1/5}.
\]
Hence (6), including the one finite first-ascent correction, and the bounds for the rotations and ordinary trips give finite total expected $W|db|$ length. Indeed the additional series is bounded by a constant times
\[
         \sum_n K_n^{1/5-1/2}
                 \left(\sqrt{\log(2A_0)}+K_n^{1/10}\right)<\infty .
\]
All estimates concern countably many finite choices and nonnegative lengths; they pass to the infinite product law by ordinary monotone convergence. Restricting to paths surviving forever does not increase any of the total expected lengths.

On each surviving path the section integer $j$ increases by at least $K_n$ in block $n$. The same deep logarithm of $x$ is continued on the corridor throughout, with the exterior value differing from the bounded reference by $2\pi i j$ on the section. Thus at the successive returns to the section $b\to0$. To verify this implication, for any fixed $\epsilon>0$ the portion of the section with $\epsilon\le |b|\le \rho/8$ is compact on the normalization by NMQ-3 and N152 with the fixed margins to the slit and the ordinary edges. The continued logarithm is bounded there; use the component of the starting point, or the continuous choice of branches on the disjoint open components meeting a compact neighborhood, as in N275 §4. In particular unbounded $j$ is impossible on that compact part. One needs escape on the section only.

Finally every such path has **infinite** $W|db|$ length, since along each piece
\[
                |d\log\log(1/|b|)|\le W(b)|db|.
\]
The net changes up to successive section returns are unbounded. This contradicts the finite expected length on a set of paths of positive mass. This proves the asserted impossibility conditional on the cited analytic and physical antecedents.

## 5. Checks on the mechanism

* A single long terminal rotation of order $K H$ has only an order-one bound for its squared expected length density. Replacing $H$ by an enormous predetermined value alone would not force small losses. Disjoint random terminal levels give the gain in the rotation. The ordinary part gains by a different estimate, the summable cross terms in (7). Returning to a random next-block starting scale avoids transporting a population with a poor initial density directly to the largest proposed height.
* The high price may vary arbitrarily on $L<t$. Only the controlled **multiplicity** there is used. The clipped radial estimate and angular failure estimates apply (1) only on their active parts. The resulting contradiction uses one specified escaping flow and does not assert an unconditional relative capacity theorem for every abstract surface.
* The angular non-return and multiplicity estimates require N274, N272, NTW40-shear and N270, together with their genuine two-plane comparisons. A general mixed incident density is not known to obey the opposite-growing-sign suppression or the uniform pure strip controls there. Thus this argument cannot be substituted into the physical mixed example R998 without losing its hypotheses.
* This is a candidate deduction in the isolated-pair toroidal alternative only. It does not treat a different inward continuation surface or verify any prior proof on which it depends. No partial verification service has been invoked.
