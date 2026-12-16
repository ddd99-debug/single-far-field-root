# N243. A simultaneous near and far sign test on both meridians

Use the physical single axial puncture alternative of N241, including the actual two signed meridians, $\Gamma_1$ strictly inside $\Gamma_2$, their marked joint germs and their conjugate coordinates. The odd signed starting measure $\sigma$ and $\mathcal M>0$ in N241 (1) are fixed. Normalize neither it nor the dominating positive start $|\sigma|$. We still use $\sigma$ for that measure and here use $j\in\{+1,-1\}$ for a physical sign.

This result needs **no estimates on the number of heights**, no moving price selection, and no assumption on single or multiple contacts. It turns transfer of either physical sign, including the distant plane, into an unscaled discrepancy of two running records. In particular a prior distant height of the correct sign counts, even if it has fallen substantially by the time of a short contact.

## Gates and records

Let $n\to\infty$. In each coordinate use the genuine fixed short tests
\[
 a_j(x)=\log^+ \max_{1\le |t|\le2,\ {\rm marks}}
                |\sqrt{t-x}\,U_j(t,x)|
\]
near 0, with a continuous cutoff to zero, equal to one on $|x|\le1/8$ and vanishing for $|x|\ge1/4$ (apply to the logarithm). Use both physical signs separately. Put
\[
 f_j(x)=\max\{a_j(x),-jk\Im x/2+\tfrac12\log n\},\qquad
 h_j(t)=-j(2t-\log n)/k.                                      \tag{1}
\]
For $u,v\in[n,2n]$ set $u_+=u,u_-=v$. The two decisions for a coordinate are its **first** reaches of $f_j=u_j$. The earlier decision wins, with either fixed convention at a tie. Denote the payment for winning $j$ by $h_j(u_j)$, both on the short gate and on the corresponding distant line. The distant decision is at $\Im x=h_j(u_j)$, with the same payment as the actual imaginary part there. The $\frac12\log n$ in (1) accounts for the size of the radial weight at heights of order $n$. Formula (1) is only a test on the two projections. It prescribes no change to the incident wave.

From each start $(x,\bar x)$ use the same conformal Brownian motion on the genuine normalized joint curve until $T$, the first time either coordinate has either record at $2n$. Up to that time write $X,Y$ for the projections, and
\[
 R_{P,j}(t)=\max_{s\le t} f_j(P(s)),\qquad P=X,Y .
\]
For defining individual winners after $T$, continue the planar coordinates by independent Brownian motions from their endpoints. This is a test, not a sheet continuation claim.

The construction up to $T$ is legitimate. Before this time both imaginary coordinates are confined to a finite strip. Neither planar clock can run forever in that strip almost surely. At any finite-clock limit the coordinate has a finite limit, not zero by polarity. The compact normalization argument of N183 gives continuation on the true cover until a gate. One can first stop on compact exhaustions. The nonconstant projections are Brownian in their respective clocks, also for the enlarged filtration by time change and localization. Appending independent motions gives ordinary planar marginal hitting laws for all comparisons below, even though the actual pair before $T$ is generally dependent. Write $\mathbf E_{\sigma}$ and $\mathbf E_{|\sigma|}$ for integration of the laws with the two indicated starting measures.

## 1. The two decisions differ with probability at least of order $1/n$

For one planar coordinate let $W(z)$ be the mean payment. Let $K$ denote the filled compactum of the union of the two short superlevels with zero adjoined. Then $K\subset\{|z|\le\ell\}$ with $\ell\to0$ uniformly in these levels. On the exterior of $K$ the expected short-gate payment $H$ **without the distant lines** is bounded harmonic including infinity, of size at most $Cn$. Indeed the compactum has positive capacity for large $n$ by the fixed-test growth in N183 (one can take the smaller common compactum at $2n$). The first short contact is at one of the assigned levels, since paths start outside the filled compactum and a fill cannot first be hit away from the original superlevels. Simultaneous gate ties are assigned the same value in $W,H$. Only the harmonic hitting representation is needed.

In the strip $h_+(u)<\Im z<h_-(v)$ exterior to $K$, write $V=W-\Im z-H$. Stopping the coordinate and the harmonic extension at the first short or distant hit gives
\[
       V(z)=-\mathbf E_z[H(Z_{\rm hit})\,;\ \text{distant first}].   \tag{2}
\]
Here $H$ at a short hit is interpreted via the conditional payment, so no continuity at a tie is needed. The stopped imaginary part is bounded. At distant points $H=H(\infty)+O(\ell)$ by the Poisson estimate outside the circle of radius $2\ell$, since their moduli are at least $c n$. At a circle $|z|=c_0 n$, $c_0$ small and fixed, the probability of a short hit before the two lines is $o(1)$ uniformly. Indeed the chance to reach radius $2\ell$ before radius $L n$ in the plane is at most $\log(L/c_0)/\log(Ln/(2\ell))$, whereas the chance to reach radius $L n$ while confined to the strip tends to zero uniformly as $L\to\infty$ by Brownian scaling and finite exit time from a fixed enclosing strip. Consequently
\[
        \sup_{|z|=c_0 n}|V(z)+H(\infty)|=o(n).                       \tag{3}
\]

On a fixed circle $|z|=r$ strictly inside $\Gamma_1$ one has $|V|\le Cn$. On the intervening annulus a single-valued harmonic function has its constant and logarithm terms, increasing harmonics $z^m$ and decreasing harmonics $z^{-m}$ in real parts. The constant and logarithm cancel in $V(x)-V(\bar x)$, and the decreasing parts integrate to zero by N241 (1). The increasing harmonics together contribute $o(1)$ on the meridians by (3). Explicitly with $R=c_0 n$ the increasing coefficient at order $m\ge1$ is bounded by
\[
     C R^{-m}\{o(n)+Cn(r/R)^m\}/(1-(r/R)^{2m}),
\]
with uniform little-oh from the outer boundary bound. Sum the geometric series on a fixed compact containing the meridians. Since $H$ is also killed by the signed starting measure, the payments $P_X,P_Y$ satisfy uniformly
\[
       \mathbf E_\sigma(P_X-P_Y)
        =\int (W(x)-W(\bar x))\,d\sigma(x)=\mathcal M+o(1).
                                                                    \tag{4}
\]
In particular
\[
       \mathbf E_{|\sigma|}\mathbf1_{\{\text{winners differ}\}}
          \ \ge\ \frac{k(\mathcal M-o(1))}{2(u+v-\log n)}
          \ \ge\ c/n .                                            \tag{5}
\]
The possibly large average payment on $K$ has been retained. Dropping it in an asymmetric version of N241 (3) would not be justified.

## 2. Opposing thresholds force an unscaled record discrepancy

For $v\in[n,2n]$ let $T_v$ be the earlier of $T$ and the **first** $-$ decision at $v$ by either projection. Put
\[
       B_P(v)=\max\{n,\min\{2n,R_{P,+}(T_v)\}\}.
\]
A mismatch may arise from a first joint minus decision before either projection has reached $u$. The other projection can win with plus later. For this reason a single interval between $B_X(v),B_Y(v)$ cannot count all mismatches at fixed $v$. The two orientations of the first sign need separate bounds.

If the first joint win is $+$, the record of its projection by $T_v$ is at least $u$ and the other record is at most $u$ whenever the winners differ. This proves
\[
  \int_n^{2n}\mathbf E_{|\sigma|}\mathbf1_{\{\text{different},\
                \text{first joint sign }+\}}\,du
       \ \le\ \mathbf E_{|\sigma|}|B_X(v)-B_Y(v)|.                   \tag{6}
\]
At a simultaneous joint hit use an order of projections and the individual tie convention. For the other first sign, interchange $+,u$ with $-,v$. Hence (5) integrated over the square gives
\[
 \frac1n\int_n^{2n}\mathbf E_{|\sigma|}
           |B_X(v)-B_Y(v)|\,dv
 +\frac1n\int_n^{2n}\mathbf E_{|\sigma|}
           |\widetilde B_X(u)-\widetilde B_Y(u)|\,du
                           \ge c>0,                               \tag{7}
\]
where $\widetilde B$ is the interchanged construction. In the actual conjugation-symmetric setting the two integrals are equal. Indeed conjugation interchanges the two full physical signs, the symmetric normalization and $|\sigma|$ are invariant, and the real starting germs transform accordingly. There is no tie convention in the records. In particular the first integral alone is bounded below by $c/2$.

There is a more localized version. On the individual extended path put $M_P(v)$ equal to the clipped $+$ record at that projection's own first $-$ hit of $v$, continuing the plane if needed. Its first $+$ payments, as a function of $u$, occur precisely below $M_P(v)$ up to endpoints. Thus (4) gives
\[
 \mathbf E_\sigma(M_X(v)-M_Y(v))=
 -\frac{k\mathcal M}2\log\frac{2n+v-\log n}{n+v-\log n}+o(1).          \tag{8}
\]
This is the one-opposing-threshold identity. It uses the **individual** clocks for the two records, unlike (7). Hitting the $-$ threshold after $T$ is well defined by recurrence. For (6) one may bound the width, orientation by orientation, by
$(B_X(v)-M_Y(v))_+$ or $(B_Y(v)-M_X(v))_+$, which can be smaller than the right side there.

## 3. Actual transfers, including a return from a high bank

At any genuine time $t\le T$ consider a new $+$ record $q=R_{X,+}(t)=f_+(X(t))\in[n,2n]$. Call
\[
        (q-\max(n,R_{Y,+}(t)))_+                                  \tag{9}
\]
the missing amount, and use the other orientation too. Let $D_+$ be the supremum of these quantities with zero included. If $B_X(v)>B_Y(v)$, take the first time of the larger record by $T_v$. Its missing amount is at least $B_X(v)-B_Y(v)$. Consequently (7) forces $\mathbf E_{|\sigma|}D_+\ge c/2$. More sharply, it suffices for (7) to measure (9) at the **last record height by** $T_v$, assessed at its **first attainment**, and average over the single $v$. There is no averaging over the winning height in this assertion.

Therefore the following two estimates together, in the indicated averaged $L^1$ sense at the competing records, would exclude the two meridians in this alternative.

* At a short record at $X$, the running record at $Y$ of the same short sign **or** the corresponding distant signed height reaches $q-o(1)$ after clipping below at $n$.
* At a distant record at $X$, the matching record at $Y$ reaches $q-o(1)$ in the same convention. At that instant $Y$ is small by the genuine escape bound, and $G_j(X,Y)$ equals the prescribed negative weighted plane exactly.

A much earlier correct distant height is sufficient for (9). In particular a subsequent downward excursion is not itself an error to be estimated, and when the two coordinates reach the small region together only the correct running short record needs to be compared. Estimates valid outside an event of probability $n^{-c}$, $0<c<1$, do not alone give these conclusions. Even an estimate averaged over a free winning height can fail at the last record chosen by competition.

## Scope

The angular averaging, two-wall forcing and threshold comparison are harmonic and probabilistic. They are not by themselves peculiar to pure illumination. The distant gate in (1) is keyed to the logarithm of the exact plane, and obtaining either actual transfer uses the two physical PDEs with their radial weight. For mixed illumination, at the joint zero the added incident terms occur at the full complex heights, not at the short tests alone. No such transfer or contradiction has been established for the physical problem here. The argument uses no assumption about the absence of vortices, and does not deduce a single puncture from general nesting.
