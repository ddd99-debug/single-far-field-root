# NTL53-05. A single physical comparison on the entire family of weighted ascents, up to the new ordinary marks

Use the genuine tilted trials of NTL53-04. There is one **fixed** terminal scalar function $\mathcal H(w)$ furnished by N376, with incidence normalization NPR47-04, and fixed coefficients $b_i=T_* C_{i,*}$, $0\le i\le m$, with
\[
                   T_*=(-p_*^2/p_*^1,1).
\]
Here $C_i$ is the pressure difference in NPR47-04 (1). Let $P$ be a point at any time of any retained trial of index $n$, including its terminal time. Write $w(P)$ for the last angular coordinate and $a_i(P)$ for the physical low positions before the last. There are further restrictions of the events of NTL53-04 whose discarded tilted probabilities are summable in $n$, for which
\[
 \left|\mathcal H(w(P))-\mathcal H(w(P'))-
        \sum_{i=0}^m b_i\big(a_i(P)-a_i(P')\big)\right|
                        \le r_n^2 e^{D_{10}(n)}                    \tag{1}
\]
for **every pair** of points on the retained trials at the same index. The two points need not belong to the same trial outcome. They may in particular be two distinct new ordinary marks with low initial positions on different completed motions. The estimate also holds between each of these points and the common radial start. No compact lower bound on the distances of the new ordinary opposites from $L$ is assumed. When the contact is simple this keeps the useful transverse pressure coefficients. At higher contact it can instead express a vanishing transverse combination.

Here $\mathcal H$ is the **undifferentiated** residual, even if higher jet tests were used to get the aperture in NTL53-03. The quadratic scale in (1) is in the original angular $r_n$ with subpower losses as specified. This is not a replacement of the actual oscillating physical chart by its angular derivative.

## 1. Full last-slot clearance along paid trajectories

Write $r=r_n$ and $s^*=s_n^*$. Discard paths whose last height ever falls below $r e^{-D_7(n)}$ before the trial ends. Their tilted probability is at most $r e^{-D_7(n)}/s^*$ by optional sampling at the first dip. Also discard on the paid events those with last modulus ever above $r e^{D_7(n)}$. For this use the unweighted clock of the last coordinate. Its initial modulus is $\le r e^{C D_2(n)}$. Indeed move from the observed hit at depth $r$ to the radial input on the canonical graph by the chain of NTL53-04 §1. The height is positive harmonic on the enlarged strip; Harnack along $O(\log n)$ disks costs a polynomial in $n$ and the harmonic gradient bound controls the real increment on each disk by the corresponding height. At the original hit apply NPR47-07. The ordinary half-plane probability of reaching modulus $r e^{D_7(n)}$ before real exit is thus $\le C e^{C D_2-D_7}$. The terminal tilt on (1) of NTL53-04 is at most $C e^{C D_6}$, so this discard is again summable. Decrease the resulting events for all $K$ by these same rules.

We next verify that throughout the high region
\[
             |w|\le 2r e^{D_7(n)},\qquad
                       \Im w\ge \tfrac12 r e^{-D_7(n)}              \tag{2}
\]
the intrinsic physical data at $c$ are within $r e^{C D_8(n)}$ of their original terminal values, on the original determination. Use the original actual hit of the initial slot at $r$ as reference. At the corresponding last coordinate $w^\circ$, both its physical position and the input $G(c)$ are within $r e^{C D_2(n)}$ by N347 and NPR47-07 on a fixed forward extension to a second mark. From this last coordinate **as a starting vertex**, take a further genuine forward path to two later marks as in N349. The total path from the original mark to both later marks is finite and the expansion precludes repeats. At the reference point all these future low physical distances to $L$ are $\le r e^{C D_2(n)}$, by NPR47-07 and the univalent derivative estimates of NPR47-02.

For clarity the needed quantitative version of the intrinsic disk argument in N349 follows directly from ordinary projection estimates. From the reference point run the later marked diagram until the $w$ projection leaves a hyperbolic disk of radius $C_0 D_7(n)$ about $w^\circ$, with the fixed state buffers and ordinary-chart continuation stops. Use any sufficiently large fixed $C_0$. Such disks fit in the original angular chart, since $D_7(n)=o(n)$. There is no genuine earlier loss from this forward diagram while its first slot remains in that compact disk, by expansion. With
\[
               l=r e^{D_8(n)/4},\qquad T=r^2 e^{D_8(n)},
\]
the probability of any physical displacement above $l$ before these stops is $\le C e^{-c D_8(n)}$, by the continuum-crossing bound used in N349 §2 from each initial distance. This bound follows also by successive fixed-ratio annuli about a closest point of the omitted nondegenerate continuum. Each crossed annulus at these small scales has a continuum joining its sides, giving a fixed chance of contact by a separating Brownian loop. Conditional clock estimates in the radius-$l$ disks before such a departure (or the stopped isometry) bound the probability of total physical clock $>T$ by $C e^{-cD_8(n)}$. The bounded analytic controls of N349 then show by the maximal inequality that the $G$ displacement is $\le r e^{D_8(n)}$ except with the same order of cost. Include all fixed state stops using those same bounds.

The intrinsic input with the remote anchor is holomorphic on the ordinary angular chart with its fixed determination. A larger displacement anywhere on a smaller hyperbolic disk would give a superlevel crossing with hitting probability $\ge c e^{-C D_7(n)}$ via a disk chain and a final separating loop, contradicting the preceding trial bound. The reference angle has depth and offset within the bounds $r e^{\pm C D_2(n)}$ for the depth and $r e^{C D_2(n)}$ for the offset. Thus (2) and a fixed relative enlargement fit in the smaller disk. The same estimate for $c$ is immediate by ordinary univalent distortion along these chains. The physical buffers and intrinsic component then persist throughout. For each independent memory integrate its bounded coefficients on the disk chain: on every disk the physical variation on a segment is bounded by $C r e^{C D_8(n)}$ by the Cauchy estimate for $c$, and there are $O(D_7(n))$ disks. This proves the claimed bounds for all the last data. This use of the forward extension is an intrinsic estimate for the given input at (2); it is not a continuation of earlier inverse histories across a death.

## 2. Earlier input values and their independent memory increments

For each retained point the angular slot $w$ is now in (2). The independent earlier memories and physical positions are within $r e^{C D_2(n)}$ by NTL53-04. Successive substitution backwards in the actual incidence equations gives
\[
                 |F_i-F_{i,*}|+|A-A_*|\le r e^{C D_8(n)}           \tag{3}
\]
for the earlier free input values and the original ordinary mark. Indeed the last equation solves for $F_m$ with the known changes in the last data and the independent earlier memories. Each earlier equation solves for the next unknown input with a fixed nonzero coefficient. Then the original mark has its regular first-entry inverse. No equation for the velocity of the new terminal ordinary opposite has been used.

Let $P_0$ be the common radial start. Each independent earlier memory obeys $dM_i=K_i\, da_i$ in its physical clock by NSC22-01, with $K_i$ analytic in regular state variables, including its own free input. On the retained paths its change from $K_{i,*}$ has norm at most $r e^{C D_8(n)}$ by (3). The total earlier physical clock is at most $r^2 e^{C D_2(n)}$. It follows that, on discarding further events of summable tilted probability, uniformly in time,
\[
     M_i(P)-M_i(P_0)
       = K_{i,*}(a_i(P)-a_i(P_0))+ O(r^2 e^{D_9(n)}).              \tag{4}
\]
To justify the estimate despite selection of future trajectories, use fresh unweighted trials and stop also on the stated coefficient and clock cutoffs, with strict slack. The terminal constants refer to the fixed **original** observed data, deterministic for the new trial. The martingale error in (4) has trace bracket $\le r^4 e^{C D_8(n)}$. The second-moment maximal inequality gives exception cost $\le C e^{C D_8-2D_9}$, still summable after the paid terminal tilt $\le C e^{C D_6}$. All increments persist to first death by limits. This proof controls differences from the radial state, without claiming a stochastic integral starting from the original terminal point.

## 3. The two-entry comparison

In the sum of incidence equations with the normalizations of NPR47-04 the additive earlier inputs cancel exactly. Separate out $Z_*(c)-W_*(A)$, retaining their exact current independent test arguments and last data. All remaining variations are analytic in the earlier positions and their independent memories. Taylor expand in the bounded regular-state balls at the original terminal data. A first-order product involving a change of the current last data or original mark and a change of an earlier coordinate is at most $r^2 e^{C D_8(n)}$ by §1 and (3). Thus for differences between any two retained points the earlier first-order terms have the original constant coefficients. Using (4) their sum, with sign chosen on the right, is exactly
\[
         \Delta\big(Z_*(c)-W_*(A)\big)
                  =\sum_i C_{i,*}\Delta a_i + O(r^2 e^{C D_9(n)}).
\]
Indeed these are the coefficients obtained by differentiating that same elimination at the base with $dM_i=K_{i,*}da_i$, precisely (1) of NPR47-04. The potentially singular derivative $G'$ was not used in this Taylor expansion; only changes of the independent last data were bounded. The ordinary graph satisfies $T_*W_*(A)=O(|A-A_*|^2)$. Its first scalar inverse gives
$\mathcal H(w)=T_*Z_*(c)+O(|Z_*(c)|^2)$.
Insert the bounds in §§1–2. This yields (1), uniformly over the retained families. For example if two new ordinary positions are identical in this chart, every such pair of earlier endpoints obeys a common complex secant cancellation up to the displayed quadratic error. No existence of two identical new ordinary positions has been presumed.

The conclusion connects one pressure comparison to the entire local tilted ascent and its actual terminal shorter mark. A separate compact-relative-disk approximation would not automatically cover the marked endpoints. The obstruction remains that different paid endpoints need not align their ordinary coordinates, and even an aligned pair can have cancelling earlier physical secants.
