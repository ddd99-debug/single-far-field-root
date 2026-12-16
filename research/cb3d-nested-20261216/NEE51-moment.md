# NEE51-3. A forced positive fractional moment and the logarithmic pressure threshold

Keep the genuine one-sheet finite expanding case and the antecedents of N418. For the true two-sign short log pressure $f$ of NHI50-1 assume
\[
 f(\psi(X))\le (P+o(1))\log\frac1{1-|X|^2}\quad (|X|\to1),\qquad P>2. \tag{1}
\]
An unspecified finite $P$ is available by NLS45-09. Only the corresponding asymptotic lower depth bounds at the finitely many true observations tested below are needed. The fixed rotation of physical coordinates does not change (1). If $0<p\le1$ and
\[
              I(p,P,1/(P-1))<1                                    \tag{2}
\]
with NEE51-2 (1), then from any fixed ordinary disk start
\[
                     {\bf E}\big(\sup_{\rm trajectory} f\big)^p<\infty .
                                                                    \tag{3}
\]
Thus some strictly positive moment holds without specifying the constant in (1). If $P\le14/3$ suffices in (1), we get the first moment, excluding the divergent alternative of NLG49-4. At smaller constants use $14/3$ itself. This is a **conditional threshold** for the first moment, not an assertion that the true constant is that small.

## 1. A normalized test at power $p$

Let $p_n(z)$ be the full marginal chance of reaching $f=n$ before the unit circle. By compact Harnack it suffices to start at the disk pole 0. Assume (3) fails, so
\[
              A_{p,L}=\int_1^L n^{p-1}p_n(0)\,dn\longrightarrow\infty .
\]
Use this denominator and the numerator weight $n^{p-1}dn$ throughout NHI50-1–5, N416 and N418. We give the details that make these applications valid.

* The integrated exceptions in the launch, stopped geometry, pressure transfer and separation arguments remain integrable. A comparison via earlier reaches of $\sigma n$ with $\sigma\in(0,1)$ fixed costs at most the factor $\sigma^{-p}$ plus a bounded additive term in the numerator. Thus relative errors $o(1)$ times such a reach have vanishing normalized cost. For a finite set of fixed proportions one may choose all slacks after fixing those proportions.
* For the subsequence of spatial weights in NHI50-2, use the same harmonic functions formed with $n^{p-1}dn$. The measure comparisons in §3 are unchanged. The rescaling $v=(1-\epsilon)n$ introduces factor $(1-\epsilon)^{-p}$ tending to one. The lost upper interval in the integral of $p_v^{j-1}(z)$ is bounded by $C_p\epsilon L^p p_{(1-\epsilon)L}(z)$, hence by $O_p(\epsilon)$ after normalization on compact sets by monotonicity of $p_v$ and Harnack. Fatou on the interior subtraction is unchanged. The error terms with $\log n/n$ still vanish. Thus (3) of NHI50-2 gives a positive fixed lower bound on the normalized mass with first parent marked high and arbitrarily many marked parents on some low path of fixed length. That bound is independent of any later grid of thresholds.
* For the $K n$ history cutoff there, the integration of the two-maxima inequality of NLG49-4 §3 is now against $n^{p-1}dn$. The factors are $2^p$ and $(\delta')^{-p}$ in the two rescalings, so the last term $C2^pe^{-c/\delta'}$ can again be absorbed on finite cutoffs. The subsequent strip bound is unchanged. Fix $K$ large enough once so a fixed positive mass remains.
* For band selection with any finitely many thresholds $t n$, $0<t\le1$, the normalized losses from the vertical gambler estimates are at most $C_{J,K,t}(\varrho+\eta)$ for fixed desired band lower fraction, plus $o(1)$. The constants may diverge as $t\downarrow0$, so choose the grid first, then these slacks separately for the finite list. The analytic conclusions of N416 and N418 hold off vanishing further losses at those fixed choices. For example N416 uses contradiction on a positive normalized part with a fixed inequality violation. The elementary probability costs there either integrate or are $o(1)$ times a fixed earlier reach. The changes described here apply before any selection by a subsequent hit.

In particular choose a fixed depth by NHI50-5 for two high leaves with nonlattice ancestors in the compact low disk, and require a high leaf of the root also. There is a fixed normalized mass lower bound $a_*>0$ that can be retained simultaneously for any subsequent fixed finite collection of the above tests by taking their discarded masses small enough. The root need not be one of the two nonlattice parents. We will use its high motion as the scalar martingale. All estimates can be summed over the fixed finite candidate words.

## 2. Chronology on the same labeled tree

Let $\beta=1/(P-1)$. By strictness in (2) choose $q>p$ and $0<\beta'<\beta$ with $I(q,P,\beta')<1$. Take an arbitrarily small but fixed $r\in(0,1/8)$. At the root first two-sign pressure hit $S_{rn}$ use the actual list of high leaves. For each proposed root high leaf $A$ follow the scalar
\[
                         z=\Re((k/2)A)
\]
in the rotated physical coordinate from there, stopping if lost. It is a real continuous local martingale in the joint filtration. Seed $R,U_\pm$ of NEE51-2 with $2rn$. At this start the scalar is within the seed by NHI50-1. To apply the scalar estimate we will keep only paths also satisfying the tests through $S_n$, never conditioning the sampling at $S_{rn}$ on those tests.

Use an arbitrarily fine **finite** absolute mesh of two-sign levels $tn$ from $r n$ to $n$, including the endpoints. Its maximal gap in units of $n$ is $\xi\ll r$. At each first hit the whole low word and its selected high incidences are the same, transported by the true continuations. Indeed lows persist from each earlier hit by Beurling. High-to-low returns before the last hit cost at most $C_{r,K}/\log n$ times the earlier hit probability by the annular estimate of NHI50-5 §3, also on the two-sign mesh. Sum these costs over all the finitely many choices. This gives persistence without knowing the selected later high indices in advance. The same argument works for the band starts and for all required absolute first hits of a single lower sign, using the one-sign version of NHI50-5. The nonlattice choice persists by the exponential proximity of the low points. For every absolute mesh level, with arbitrarily small fixed slack $\xi$ in units of $n$, the following hold after the preceding losses.
* The scalar on the root leaf attains oriented value $tn+O(\log n)$ at $S_{tn}$, of sign equal to the winning entry there. Before that hit the scalar has $|z|\le(t+\xi)n$ from the earlier starting time, by the NHI50-1 history bound. Use a smaller history slack than $\xi$ if needed.
* At the start of its final band $T_t=S_{(1-\varrho_t)tn}$ we apply (1) of N418 with threshold $tn$ and the nonlattice subword. Write $B(\tau)=n^{-1}\log(1/(1-|X_m(\tau)|^2))$ for the depth of the last low parent there. We get an actual **prior opposite** first hit $\tau=T^\omega_{u n}<T_t$ of level $u n$, where $u$ is from a finite mesh depending on $t$. With all errors smaller than $\xi$ by the choice of the band and mesh, we have
\[
         P u \ \ge\ t+P B(\tau)-C_P\xi .                            \tag{4}
\]
This is N418 with the nonnegative endpoint price dropped and $B(T_t)\ge (t-\xi)/P-o(1)$ by the actual earlier pressure and (1). We need this test only for $t\ge 2r$, and $u$ is bounded below by a positive constant depending on $r$ in these tests. At $\tau$ the same root high leaf has the opposite signed value $un+O(\log n)$.
* The bound $P B(\tau)\ge u-o(1)$ follows from the same instantaneous actual transmission of this sign at $\tau$. Moreover for every absolute mesh level $j$ with $S_{jn}\le \tau$,
\[
                 P B(\tau)\ge j-C_P\xi .                            \tag{5}
\]
Indeed $P B(S_{jn})\ge j-o(1)$. From this observed disk depth, the probability of subsequently retreating to depth below $(j/P-\xi)n$ in the **unscaled** logarithmic coordinate before disk death is exponentially small by sampling $-\log|X_m|$ up to that retreat or disk exit. Earlier termination only decreases this cost. More explicitly the starting value of this latter positive harmonic function is $\le C e^{-n(j/P-o(1))}$, whereas the retreat needs value $\ge c e^{-n(j/P-\xi)}$. The retained list is still the same; use all slots and all finite choices before testing this statement. Conditioning on a fresh observation of the earlier level suffices.

At a two-sign mesh hit the winning budget is at least $tn-C_P\xi n$ or already covered by the seed, by its attained value and the preceding upper bound on the absolute record. For the opposite budget distinguish two cases. If $u\le2r+2\xi$, (4) and $P B(\tau)\ge u-o(1)$ show $t\le (P-1)\,2r+C_P'\xi$, so the seed covers the required amount up to this slack. If $u>2r+2\xi$, its first hit comes after $S_{rn}$. At $\tau$, $R(\tau)/n\le P B(\tau)+C_P'\xi$: the seed is smaller than $u$, and for the actual scalar record use the first absolute mesh hit *following* $\tau$ for the scalar upper bound and the preceding mesh hit in (5). Thus (4) gives
\[
           \frac{P u n-R(\tau)}{P-1}\ \ge\ \beta tn-C_P''\xi n .
\]
This is the opposite budget at that time up to the $O(\log n)$ error in the attained value. Hence at all absolute mesh hits $\min U_\pm\ge\beta t n-C_P'''\xi n$, including the small ones by seeding. The two budgets cannot decrease. Between consecutive mesh hits the upper bound from the latter gives $R/n\le 2r$ or $R/n\le t+2\xi$ with $t$ the earlier level. Choose $\xi$ sufficiently small in comparison with $r(\beta-\beta')$ and the fixed constants. We have proved
\[
               \min(U_+,U_-)/R\ge\beta'
\]
throughout from $S_{rn}$ until the scalar record reaches at least $n/2$, as it must before or at $S_n$. This includes any unobserved rapid movements between the finitely many threshold tests.

## 3. Integrated contradiction

By NEE51-2 at $S_{rn}$ the cost of the necessary scalar event is at most $C(4r)^q$ per proposed root leaf, with constant independent of the mesh and of $r$. There are at most $d$ proposals at the root at that time. No factor for the number of grid levels, the possible nonlattice words, or the two orientations belongs in this upper bound. Those choices were used to establish a single necessary event on each actual scalar. Thus the retained mass is bounded by
\[
 \limsup_{L\to\infty}
 \frac{d C(4r)^q}{A_{p,L}}\int_1^L n^{p-1}p_{rn}(0)\,dn
                    \ \le\ d C 4^q r^{q-p}.
\]
The common positive lower bound $a_*$ is fixed before $r$. Since $q>p$ this is impossible as $r\downarrow0$. This proves (3).

The multiple signed hits and depth lower bounds are essential. A scalar martingale on a single switch need not have any such gain. The first-moment obstruction requires (2) with $p=1$ or a separate improvement of the necessary signed budgets. In particular mere polynomial pressure with an unspecified exponent is used here only for a positive fractional moment. The angular survival or the true mixed two-wall examples do not supply the pure high-line test, the two high pressure transfer, N404 or N418.
