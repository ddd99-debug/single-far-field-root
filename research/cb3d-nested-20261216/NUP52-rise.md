# NUP52-06. A fixed-height rise test forbids arbitrarily small prices anywhere on the accessible shortest-return charts

Take a typical actual shortest directed marked return as in NUP52-05. Write $u=w_0,\dots,w_m=y$ in the centered angular coordinates, $s_i=\Im w_i$. Retain the regular neighborhoods of N369, N347, N376 and the independent memory determinations for each slot. Shrink them about the actual terminal state $Z_*$ before making the test, and use all the $m$ prefix residuals of N376. Consider actual ordinary points on this same path type, with fixed incidence choices, **accessible** from the observed tail by continuations in the small buffered chart. Equivalently for the component condition below it suffices that each low slot with its independent tests belongs to the same small intrinsic component as the observed tail. States include both ordinary positions. No real-angle unramified continuation is posited.

For every fixed $C,B>0$ there are a neighborhood of $Z_*$ and $\kappa>0$ such that at all these ordinary points, for all sufficiently small $r$,
\[
    \max_i |w_i|\le C r,\qquad
    s_m\ge\delta_B(r)=\exp\{-B/(r\log(1/r))\}
       \quad\Longrightarrow\quad s_0\ge\kappa s_m.                 \tag{1}
\]
This is a bound throughout the indicated charts with their actual state restrictions, including very unlikely motions. The constants are not uniform over degenerating genuine marks. It uses much more than angular expansion or finite degree.

## 1. Suppose the bound fails

Obtain ordinary starts indexed by $n$ with $r=r_n\downarrow0$, $Z\to Z_*$, $h=s_m\ge\delta_B(r)$, $s_0/h\to0$. As in N369, continue the true simultaneous normalization until an angular or state exit from fixed regular buffers, a genuine death, or a designated upper level $s_m=R$, with $R>0$ small and fixed. Use slightly smaller and larger buffers with strict clearance, as detailed below. Each low motion and each physical position is projected Brownian motion with its own clock. The order gives $s_i\le s_m$. Before these exits no lower slot can die with $s_m$ still positive, almost surely by N369 §1. This last assertion for the actual continued marks is essential.

Use the probability tilted by $s_m/h$ at the stopping time. It is a probability because the stopped height is bounded, continuous and harmonic, and the projected motion exits almost surely after projection completion. The same formula applies at earlier bounded stops by optional conditioning, also at successive heights. In particular the tilted mass of a simultaneous death is zero. In the following construction use additional angular and state stops, never anticipating future developments. A completed rise from height $S$ to $S'\ge S$ weights any intervening bad stop by at most $S'/S$ relative to its fresh probability, since all stops are before crossing $S'$. The use of this simple estimate at successively doubled heights avoids a loss $R/h$ on errors at late scales.

## 2. With positive tilted probability the motion reaches a fixed level

First, if $h<r^3$, impose for the rise to $r^3$ extra angular horizontal increments at most $r$ and an arbitrarily small fixed state increment bound. The probability of a horizontal stop is $\le C_1 e^{-c/r^2}$ by the strip argument of NUP52-05. All physical domains have area $E_r=o(r)$ by NUP52-01. The probability of a state stop is $\le C_\eta e^{-c_\eta/(E_r\log(1/E_r))}$ by NUP52-04. These bounds remain $o(1)$ after the factor $r^3/h\le r^3/\delta_B(r)$. Thus the state change tends to zero in tilted probability on this initial rise. One can keep a fixed small stop in the actual trial and use the estimate separately with any smaller fixed threshold to prove convergence in probability. The specified low-slot memory increments are included throughout.

From $S=\max(h,r^3)$ ascend by doubled heights, truncating the last rise at $R$. On a stage $S\to S'\le2S$ stop additionally at any horizontal angular increment of size $S^{1/4}$ or state increment of norm $S^{1/32}$. The horizontal probability is $\le C_1 e^{-c S^{-3/4}}$ by the same strip estimate. All angular positions on this stage are at distance $\le C_2 S^{1/4}$ from their own tips, since previous tolerances sum geometrically and $r\le S^{1/3}$. Thus each physical domain has area at most $C_3 S^{1/4}$. By the heat-kernel clock estimate (3) of NUP52-04, total clock exceeding $S^{1/8}$ costs $\le C_4 e^{-c S^{-1/8}}$. The bounded-field equation N347 and the stopped martingale second-moment maximal estimate therefore give state exception probability at most
\[
                 C_4 e^{-c S^{-1/8}}+C_5 S^{1/8-2/32}.
\]
These are fresh estimates conditionally from the current start, with fixed bounds on the enlarged regular balls. The tilt costs at most 2 on this stage. All accumulated angular and state tolerances fit inside the smaller fixed regular buffers by choosing $R$ sufficiently small and taking a suitably small first-rise tolerance. In particular a regular pivot, ordinary position, component, or collar order cannot be lost before one of the counted exits.

The sum of the stage exception probabilities is $\le C R^{1/16}+o(1)$ after increasing $C$. Fix $R$ so small that the tilted probability of success is at least $3/4$ for all large $n$. Keep this stopping rule, including its failures, and denote its tilted law by $\mathbb P_n^+$. On a successful motion up to any intermediate level $S_*>0$, the accumulated state change before first reaching this level is at most the first-rise increment plus $C S_*^{1/32}$. The bound is uniform as $n\to\infty$ for fixed $S_*$ and holds for the whole initial segment there.

## 3. The first moving low slot

Write $\mathcal G_n$ for success to $R$. On $\mathcal G_n$ the first angular height $s_0$ has supremum tending to zero in tilted probability: for fixed $b>0$
\[
       \mathbb P_n^+\{\sup s_0\ge b\}
                   \le R\, s_0(\text{start})/(b h)\longrightarrow0 .
\]
Here use the positive unweighted height martingale of the first slot up to the actual stops. Choose the first $j\ge1$ such that for some fixed $\epsilon>0$ the events
$\mathcal G_n\cap\{\sup s_j\ge\epsilon\}$ have positive limiting upper probability. It exists since $s_m$ reaches $R$ on success. Pass to that subsequence. For all $i<j$, $\sup s_i\to0$ in probability on $\mathcal G_n$, in the sense of restriction of the tilted measures.

For each $i<j$, uniformly along successful paths, in this same probabilistic sense,
\[
       a_i\longrightarrow a_{i,*},\qquad
       M_i\longrightarrow M_{i,*}.                                \tag{2}
\]
Here $M_i$ denotes the **independent memories**, not the free inputs $F_i$. To verify (2), first cut at the initial attainment of a small fixed $S_*$ by $s_m$. Until then use the end of §2 and convergence of the initial states. After attainment the tilt costs at most $R/S_*$, now a fixed constant. Stop also if $s_i\ge b$. The physical image of its fixed small angular interval at heights $0<s_i<b$ has area tending to zero with $b$ by univalence and finite collar area. The expected remaining scalar clock up to these stops is at most a constant times that area, by the heat-kernel iteration of NUP52-04, uniformly over the starting position if inside the strip. If outside it, the additional stop has already occurred. Physical and memory increments are bounded martingale integrals in this individual's clock by NSC22-01 (1). Their fixed-threshold exception tends to zero by the maximal inequality as $b\downarrow0$ at fixed $S_*$. The event $\sup s_i\ge b$ on success has probability tending to zero for each such fixed $b$. Finally let $S_*\downarrow0$. This proves (2) in the stated order of limits. It avoids assuming that a small angular height has uniformly small physical oscillation.

Choose one successful motion for each index on a further subsequence so that $\sup s_j\ge\epsilon$ and all errors in (2) tend uniformly to zero. The fixed small state and angular buffers are respected along all these motions.

## 4. The actual frozen residual cannot vanish on a continuum

Use the prefix through $b=j-1$ as in N376 and N378. By (2), with $f_i=F_i-F_{i,*}$, uniformly on the chosen motions,
\[
 \begin{split}
             f_0&=-P_*(A_{\rm current})+o(1),\\
       \sigma_{i,e_i} f_i+\sigma_{i+1,e_i} f_{i+1}&=o(1)
                                                   &&(i<b),\\
             f_b&=-Q_*(a_j)+o(1).
 \end{split}                                                       \tag{3}
\]
Here the last equation uses the exact current $j$ data. The same prescribed independent determination in that slot is available on all these paths by accessibility and N376 §1. Eliminate the $f_i$ as in N378. The ordinary mark stays in its inverse neighborhood, so the first coordinate can be inverted and the scalar residual $H_*(w_j)$ of N376 satisfies
\[
                          H_*(w_j)=o(1)                             \tag{4}
\]
on the motions. The errors are uniform because the evaluation systems have fixed inner buffers. In particular no ordinary input was assumed to converge throughout the final high motion.

We spell out the domain issue in using (4). Fix angular and physical disks and the independent data of N376 §1. Restrict the actual continuation to the open component there where the argument for the scalar inverse lies in its fixed small target ball about zero, taking the component containing the late observed tail. The inverse is the one given by the terminal regular pressure pivot. The original small chart, the starting connections and the motions lie in this component by choosing buffers first: on it the position, remote data and memories of the $j$ slot are close to their terminal values, so the frozen $Q_*$ is small by its explicit formula N376 (3). The chosen buffers give a strict margin to all these thresholds. The compact angular substrip $\epsilon/2\le\Im w_j\le\epsilon$ of these motions, with the horizontal bounds of §2, has closure inside the same open component. Indeed at any convergent subsequence the limiting angle is ordinary and inside the angular disk; its physical image is strictly inside the physical disk by continuity. A small connected disk about this point lies in the same physical component since it meets the sequence. The intrinsic evaluations are holomorphic there and the strict inverse-target clearance then gives the same conclusion for the restricted component. This does not assert continuity through the ideal circle.

Take the portions between the last height $\epsilon/2$ before the first height $\epsilon$ and that first attained height. They stay in this compact subset of the ordinary component. For every fixed height in $[\epsilon/2,\epsilon]$ there is a subsequential limit point on that height, and (4) makes it a zero of the same holomorphic $H_*$. Compactness therefore forces $H_*$ identically zero on the component. But the scaled disks about $iR_l$ of N376 belong to it for all large $l$ by N376 §1, and N376 (2) gives a nonzero test there. This contradiction proves (1).

The argument uses the exact ordinary input elimination and the nonidentity of the actual frozen profiles. Its price conclusion relies essentially on the absence of a proper dying block in the chosen trial. For a longer retained word with shorter returns, the tilted probability may be spent at an earlier death with positive last height. Such a death is not ruled out by the proof.
