# NEL55-03. Stability of a growing true word at every fixed signed record on a putative failure of the excursion estimate

Fix $0<a<1$ and suppose there is no $c>0$ with $p(n)=\mathbb P_0(S_n<\infty)\le C e^{-cn^a}$. All assertions below are under the one-sheet finite expanding alternative of N442 and N456. There is a deterministic integer sequence $n\to\infty$, writing $H=\log(1/p(n))$, such that
\[
 H\longrightarrow\infty,\quad H=o(n^a),\quad
 p(sn)\le\exp(-(s-1/n)^a H)\quad(1/n<s\le1),\quad
 p(n-1)\le(1+o(1))p(n).                                           \tag{1}
\]
The estimate for $sn$ uses integer rounding. In fact choose successive record minima of $\log(1/p(j))/j^a$ over integers $j\ge j_0$, with $p(j_0)<1$ by N442, and use monotonicity. For the bounded initial range excluded by $j_0$, one only needs the displayed $sn$ assertion when $\lfloor sn\rfloor\ge j_0$, which is henceforth understood. Bounded support would already give the desired tail. The converse implication from exponential decay on integers to all real thresholds is elementary.

Use any finite list of absolute and single-sign **first** root arrivals of levels in $[\delta n,n]$, for fixed $\delta>0$, retaining those occurring by $S_n$. There is an $\epsilon>0$ such that with $J=\lfloor\epsilon H\rfloor$, off $o(p(n))$ exceptions on the event of $S_n$,

* every low input on the full depth-$J$ tree at any such earlier arrival persists as the same low input up to $S_n$ with exponentially small physical movement and clock square root,
* the low trees and the identities of the attached high leaves at all these arrivals agree by actual continuation, including with the final tree,
* one and the same ancestral word of length $J$ carries $\ge cJ$ parents with a high child at **each** such arrival. Their high physical moduli up to $S_n$, while actually available, are $\le K n J$ for a fixed $K$. Low physical separations of distinct ancestors on the word at the arrivals are at least $e^{-D_n/2}$, $D_n=n/\log^{60}n$.

High leaves may move back toward the material between the tests. These assertions do not exclude such motion. The term $p(n-1)$ in a post-cut test is essential, since $O(1/\log n)$ for an inward crossing of a high leaf on its own is far too weak on this normalization.

## 1. Keeping the small multiplier in N446

In N446 §3 (3) keep the final factor $p_{n-j\varepsilon_n}(0)$ when iterating, with $\varepsilon_n=e^{-c_0 n}$ the small pressure decrement there. The constants for comparison of $L$ with values at zero enter only before and after the iteration. Hence
\[
              p_n^j(0)\le C\theta^j p(n-1)+Ce^{-cn},
                        \qquad j\le\Delta n .
\]
For a good tree with no low ancestral word carrying at least $b j$ high parents, $R_j\ge((d-1)/d)^{b j}$ by N446. Taking $b$ small gives the upper bound
\[
                 C e^{-c'j} p(n-1)+C e^{-c''n}                      \tag{2}
\]
for the missed count, after decreasing the linear range if necessary. For $j=J$ this is $o(p(n))$ by (1). It is important that this works for every fixed positive $\epsilon$, however small.

## 2. Absolute and single-sign arrival tests

Use the N446 compact launches through generation $J+1$ with expected count $\le C C_2^{J+2}$. From N446 part 1 the estimates hold at the final hit. Use the same proof at every tested absolute first hit. For a first hit of a single sign at level $l\in[\delta n,n]$ by $S_n$, use the following details to get errors $o(p(n))$ even for growing $J$. First impose through $S_n$ the absolute ceiling $(1+\eta)n$ of N446. As in N456, the two-sign high tests with N454 on the genuine radial leg give $|A|\le K nJ$ throughout all launches, outside $C C_2^{J+2}e^{-cKJ}+C e^{-c'n}$. Indeed the two-line test at $2n$ costs extra log $O_K(\sqrt{nJ}+\log n)=o(n)$, and escaping to modulus $K nJ$ before these lines costs $C e^{-cKJ}$ per compact launch. Choose $K$ large fixed after $\epsilon$ so that the sum is $o(p(n))$.

For the signed ceiling replace the successive fixed-depth slack of NHI50-5 §3 by the **single** upper violation rule of N446 and NEE51-6 at $(1+\eta')l$ in the chosen sign, up to its first root hit or earlier termination. Use the one-sign short exterior at $(1+2\eta')l$ containing the corresponding histories. On a low pair where one entry has log at least $l-1$ and the other position has modulus at most one, the additive error in the one-sign amplitude transfer is $O(e^{(1-c_1)l})$ per edge with exceptions $O(e^{-c_2 l})$ per launch. This is exactly NEE51-6 §2 on the one-sign exterior: the ordered height gap, compact start separation and physical clock estimates do not use the other sign, polynomial pressure bounds the low cutoff from the same one-sign lower bound and NHI50-5 §3 supplies the single-entry anchor comparison on both turns. Choose its cutoffs then $\eta'$ as there. At the proposed upper violation all ancestors are active inputs in the small physical disk. Transfer upward through at most $J$ edges, adding the amplitude errors, giving a contradiction at the root. At the genuine arrival transfer downward on every bounded child, also adding only $J$ amplitude errors. All closed tests here concern actual observation times and current labels. The estimates are uniform since $\delta$ is fixed, $J=o(n)$ and the expected launch count is $\exp(o(n))$.

An output of physical modulus $>1$ then satisfies the corresponding signed line test of NHI50-5 (3) with $-\omega h\Im A$ in its coordinates equal to $l-\frac12\log|A|+O(1)$. The enlarged range is allowed by the same earlier-leg estimate N454 with log $o(l)$ and the exponentially small terminal absorption in N456. In particular it has modulus at least $c_\delta n$. Two such outputs at the same input are excluded by the two-sign product estimate in N446 §1, valid at this stop under the original two-sign ceiling through $S_n$. Every bounded child is therefore in the half-collar with short value in the tested sign $l+O(e^{-c_3n})$. It has depth $B\ge c_\delta n$. By the clock estimate N416 §1 from earlier compact launches at a slightly smaller fixed depth, its remaining physical clock square root and displacement are exponentially small. A low input leaving its active collar after that arrival costs $O(e^{-c_4 n})$ per label directly by the log-height gambler estimate. Sum over the $O(d^{J+1})$ current choices. This proves persistence of all earlier low vertices. The same comparison also proves, for a tested sign, the corresponding one-sign short history ceiling on *all* these launches up to its first root reach or the earlier chosen stopping horizon; it does not require that a first signed reach has actually occurred by that horizon.

## 3. A genuine high becoming low

At each earlier tested stop $S$, all currently high outputs $Y$ have disk position in a fixed compact subdisk, including the pole in the compact set. If that output under its continued parent is low at the final root hit, it must reach $f\ge n-1$ on its own clock after $S$, by N446 part 1. Its conditional chance at $S$ is at most $C p(n-1)$ by compact Harnack and marginal completion. This estimate is for the intersection with persistence of the earlier parents and with the actual final low classification. It is not conditional on those future requirements. The unconditional total charge is thus at most
\[
        C d^{J+1} p(\delta n) p(n-1)=o(p(n))                       \tag{3}
\]
by (1) for $\epsilon\log d<\delta^a/3$. The estimate is made on the event of the actual earlier observation with its current classification; preceding comparison failures have already been discarded. Existing branch permutations can be followed individually. By the low persistence just proved and the exclusion (3), the two classifications agree by continuation at all tested times. This is stronger than a separate high displacement comparison and does not require that every high label avoid a compact set during the intervening times.

Finally the separation estimate of N456 applies on all the required ancestral comparisons, since its per-launch cost $C e^{-c n/\log^{120}n}$ absorbs $\exp(O(J))$ and is $o(p(n))$. Combine this with (2) to get the common word. The positions forcing its high incidences are true positions of both signed physical equations. Mixed incident fields do not supply the genuine line and product estimates used before (3).