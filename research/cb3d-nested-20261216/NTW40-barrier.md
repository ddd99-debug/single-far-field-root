# NTW40. A genuine high curve in the opposite plane that excludes ordinary returns of a different fixed angular intersection

Use the physical isolated pair and the two weighted columns of NTW40-unwrapped. Put $x(q)=(q-u)/(q-v)$, $b=c-e$. Fix two connected cusp components $\mathcal C_1,\mathcal C_2$ of the same type, $0<|\zeta|<\delta$ in NPH-1, with distinct fixed intersections $m_1,m_2$ and large sections reaching unbounded first height. We do not identify different cusps of the same intersection. The letter $V$ in NPH refers to a piece of the intersection of such a cusp with a fixed $x$ annulus.

Here and below we can take all the sufficiently high points of each fixed $\mathcal C_i$ as its large section in NTC39-pair and NTW40-unwrapped. This minor uniformity matters on a return through an ordinary annulus. Indeed for sufficiently large $|a|$ the whole section has $x(a)$ close to $1$ and $c$ close to $e$ by N152 and the specified cusp, and its edges in the cusp away from the tip are inaccessible. The affine logarithm on this whole section is $\pm\ell$ plus the logarithm of the fixed unit on the bidisk in NPH-5. On a connected cusp the only ratio transport is the power of its shear, fixed by the difference of $\ell$ from its initial value. The common scale contributes only the sign. Thus the bounded-sector short coefficient estimate in NTC39-pair §1 and its same-$\eta$ assertion hold with one fixed constant for the whole cusp. On compact ordinary ranges the relevant intersection is closed since the cusp boundary is excluded, and local normalization is finite. The proof of the pointwise claim in NTC39-pair §§2–6 uses only these properties of the sections: all motions, pair regroupings and selections are above the high cut. The first-height application in §7 needs only one original $V$ and is not an input to that claim. The same is true for NTW40-unwrapped, which uses the pointwise claim. In particular its product constant is available for any return to these high sections without assuming that an earlier low path stayed in the $x$ annulus.

## 1. Ordinary compacta and the assertion

For $q$ in the twice-punctured plane continue the short column $D(q,e)$ from a large exterior anchor. It is a single-valued weighted column there, on the convention of NTW40-unwrapped. Here is the continuation detail. On any compact system of opposite paths in $\mathbb C\setminus\{u,v\}$ choose $|b|$ sufficiently small to avoid all diagonal collisions. The short profile continues through $b=0$ along such paths by the Goursat rectangles, starting at the exterior anchor with the whole regular column as in NTG-4 and a fixed small nonzero opposite value for the other trace. For $b\ne0$ small the ratio stays in the cusp. In the case $e=v$ the scale is $M=-(q-v)(c-u)$ and its square-root sign around a $q$ loop is canceled by $\sqrt{q-c}$, since the loop winds equally about $v$ and $c$. The ratio turn fixes the short cycle. For $e=u$ use the scale $L=-(q-u)(c-v)$ and the inverse ratio. Thus the short column is single-valued on the compact paths and their loops for small $b$, and therefore at $b=0$ too. The other column can gain the usual short multiples. This argument is not a claim that the full frame extends through $b=0$.

By NTW40-unwrapped §1 the simultaneous zero set $Z_e=\{q:D(q,e)=0\}$ is discrete in the twice-punctured plane. Let $K_0$ be any fixed compact subset of $\mathbb C\setminus(\{u,v\}\cup Z_e)$. There is a continuous curve in the projected $b$ plane starting at a nonzero point and tending to zero, consisting of true lifted points of $\mathcal C_1$, such that on its tail
\[
   \text{no point of }\mathcal C_2\text{ at that }b
                         \text{ has }a\in K_0.                       \tag{1}
\]
In particular the forbidden second point is **ordinary**, not required to be high, and no bound on its prior angular coefficient or derivative price is assumed. The curve and the start of the tail can depend on the compactum. If $K_0$ is enlarged, constructing a new curve is allowed.

## 2. Compact extension of the actual price

We describe an auxiliary finite test family. It will be fixed before the large height limit. Take a large finite number $R_3>R_1$, a small radius $r>0$, and include in a compact set of $q$ paths all of
\[
              Q=\{|q|\le R_3,\quad |q-u|,|q-v|\ge r\}.
\]
Choose these constants so that $K_0$ lies in its interior. Include a fixed large anchor $q_0$ from NTW40-unwrapped (5), tubes to a finite disk cover of $Q$, and all the initial portions of the paths from the anchor into those disks. Use a finite refinement and slightly larger compact neighborhoods as necessary. Paths stay at least $r/2$ from both foci and have length bounded by a fixed constant depending on this choice. The disks may be taken simply connected and their reference paths of bounded argument variation about both foci. Use $|b|$ sufficiently small that the ratio along all these paths stays in the cusp. For a chosen homogeneous combination $G_i$ of (1) in NTW40-unwrapped at the exterior anchor, use its continuation along each reference path, including every path prefix as a test location. Add to (3) there, for both entries, the tests
\[
                    \log |(G_i)_q(q,c)|\le K T                       \tag{2}
\]
on this compact family. Here $K$ is the **same fixed coefficient** as in that file, independent of $Q$. Write $\widetilde T_i$ for the enlarged price, $\widetilde\Lambda=\max\widetilde T_i$. We will also use the price of a single column combination without a second one. All tests are analytic on the continued logarithmic charts in $b$.

On bands of the following type the logarithm of the enlarged price clipped at a large floor has a bounded local gradient in $b$, with a constant allowed to depend on $Q$ and any fixed turn budgets. For the single-price version use an actual large root of this combination with $|a|\le LT$ at the active level $T$. For the two-price version it suffices to have one actual root in $Q$ using one of the reference frames up to an additional short coefficient of bounded size. In fact at that root the true value (1) of NTW40-unwrapped, with the bounded change times $D$, has a fixed bound depending on $Q$ and the budget. Integrating (2) back to the anchor costs at most $C_Q e^{KT}$. In the single large-root version use the ordinary exterior integration from NTW40-unwrapped §3. For the second combination, (5)–(6) there then bound the anchor value by $C_Q T e^{KT}$. All values on the compact family are bounded by $C_Q T e^{KT}$ by forward integration. Thus the active derivative bounds follow by the mixed equation at each path prefix, also for the exterior tests by the primitive argument there. On a clipped band apply the lifted Green oscillation estimate NTW40-unwrapped (7). The projected band may have arbitrary shape. In the two-price use the bounded extra short coefficient is required only along the motion: at each interior chart it continues for nearby roots. One may enlarge the fixed budget by a constant to allow a chart change. This is sufficient for the local gradient bound on the open projection of the stopped band.

All constants in gradients just described may deteriorate as $r\downarrow0$ or $R_3$ increases. In contrast, at a price $\le C_*t$ the logarithmic costs on any of the fixed compact charts are at most $K C_*t+O_Q(\log t)$ for the values, when the anchor information of this paragraph holds. In these estimates $t\to\infty$ **after** fixing the charts.

## 3. An unbounded first lift with enlarged price at most a fixed multiple of its height

For any such fixed compact family a continuous lift on $\mathcal C_1$ can be found tending to $|a_1|=\infty$ with
\[
                    \widetilde T_1\le C_a |a_1|,                    \tag{3}
\]
where $C_a$ is absolute, independent of $Q$. We give the details including a possible very expensive starting price.

Start with one root of large enough fixed modulus $S_0$ on its high section. Before a lower stop at $S_0/2$, N152 confines $b$ to a small disk where all the charts are valid. The actual initial price is finite. Use the motion until first reaching $S$ or $S_0/2$ in the height, for large $S>S_0$ exceeding the initial price. Its probability of the upper hit is $\log 2/\log(2S/S_0)$. The stopped lifts use the compact-band argument of NPH-2: the height projection is Brownian in its own clock and the $b$ coordinate stays in a bounded disk up to its clock. A possible finite $b$ limit cannot be zero by polarity, and the actual normalization is proper over compact coordinate bands. The higher log-power price failure
\[
                        \widetilde T_1>S(\log S)^A
\]
before these stops costs $O((\log S)^{-c_Q A})$ by clipping below at $S$ and using §§1–2 of the lifted estimate; here $c_Q>0$ is fixed. Take $A$ large enough. Thus an upper hit with price at most this bound exists for each sufficiently large $S$.

From there continue to $S'=10 S(\log S)^A$ before $\sqrt S$. The probability of reaching $S'$ tends to one by the annular log test, and the price clipped at $S'$ stays $\le2S'$ except with probability tending to zero, since N152 gives a shrinking projected disk. Start the desired path at one such hit. From a height $H$ with price $\le 2H$, run to $2H$ before $H/2$. The probability of reaching the upper circle first is $1/2$. With clipping at $2H$ the chance of exceeding price $4H$ tends to zero uniformly. Take a successful path segment including the price restriction, and repeat. The resulting countable concatenation has $|a_1|\to\infty$, $b\to0$ uniformly on tails, and gives (3) with $C_a=8$. Parameterize the segments over successive unit intervals and append the limiting $b$ value if needed. The construction takes a possible segment at each stage and does not require a random infinite concatenation of positive probability.

## 4. Excluding an ordinary competing point

Suppose a violation of (1) occurs on a sequence on this path with $t=|a_1|\to\infty$ and $a_2\in K_0$. Choose for the second combination an exterior determination by transporting its actual frame **back** along one reference path from $a_2$. In that comparison the difference of the normalized columns is $\chi D$. At $a_2$ the second value is bounded by (1) of NTW40-unwrapped. The first is bounded by $\exp(K C_a t+O_Q(\log t))$ by (3) and integration through the compact paths. Since $\|D(a_2,e)\|$ has a positive minimum on $K_0$, we conclude
\[
           \log(1+|\chi|)\le K C_a t+O_Q(\log t).
\]
In particular the enlarged price of the second combination at the start is at most $C_b t$ with $C_b$ fixed independently of $Q$ and $K_0$. Indeed add $\chi D_q$ to the first tests. On the compact paths the short derivatives are bounded, and on the exterior annulus their bound is $C\exp(C\sqrt{|q|})$ by N158 and NPH-4. This additional term fits (3) of NTW40-unwrapped with a fixed larger multiple of $C_a t$, using the plateau and the $3/4$ radial power. A bounded change in chart at $a_2$ makes no difference to the conclusion.

Run the common $b$ motion with these two lifted reference combinations until the first of the following stops:
\[
 \begin{gathered}
   |a_2|=R_3\quad\text{or}\quad
       \min(|a_2-u|,|a_2-v|)=r,\qquad
   |a_1|=\epsilon t\quad\text{or}\quad |a_1|=B t,\\
   \widetilde\Lambda=2 C_b t,\qquad
   \text{a fixed angular budget for the }a_2\text{ path is reached}.
 \end{gathered}                                                       \tag{4}
\]
The budget uses the maxima of absolute changes in the two continuous arguments of $a_2-u$ and $a_2-v$, not their total variations. Since $a_1$ stays large, $b$ stays uniformly small by N152, and $a_2$ in the fixed compact range stays in the original cusp (the ratio remains small there). Under the angular budget its actual combination on reference charts differs from the continued second one by bounded short multiples, with a possible common sign. Indeed the common-log motion of $b$ is already in the reference continuation. In the scaled cusp the remaining winding is that of $x(a_2)$ relative to the reference path, bounded by the two argument budgets and the fixed chart constants. The common scale contributes only a sign. This is precisely why the clipping estimate of §2 applies with the *ordinary* second root until (4). The fixed logarithm of $b$ is never required to stay bounded independently of the initial lifts. Continuation to the stops follows by the finite-band clock and properness argument; while $b$ stays small the potential diagonal $a_2=c$ is separated by the prescribed compact range.

At all these stops and the preceding times the price bound, integration to the exterior annulus from the second root and the comparison at the anchor imply
\[
                        |\Re a_1|\le C_d t                            \tag{5}
\]
for large $t$, with $C_d$ independent of the fixed $B,\epsilon,Q$ and angular budget. To see this, the derivative bound on $R\le |q|\le Bt$ has log at most $2 K C_b t+o_B(t)$ by the power $3/4$ in (3) of NTW40-unwrapped. At a fixed anchor the bound is the same to $O_Q(\log t)$ by §2. Integration adds at most logarithmic costs and the actual two planes at $a_1$ give (5), since the sine term is $\exp(O_B(\sqrt t))$ there. One may first choose $C_d$ larger than the resulting leading constant, then take the scale large depending on the other fixed cutoffs. The price exit itself costs $o(1)$ by clipping at $C_b t$, since the projected disk shrinks.

Here is the order of all choices. Fix the product threshold and constant of NTW40-unwrapped for $\mathcal C_1,\mathcal C_2$ first. The constants $C_a,C_b,C_d$ above are independent of the auxiliary compact test family. Choose $B$ so large that the displacement to modulus $Bt$ before leaving the strip (5) costs less than $1/10$ in the first height's planar clock. Next choose $\epsilon>0$ so small that the lower height loss is less than $1/10$ by $\log B/\log(B/\epsilon)$. Now choose $R_3$ large relative to $K_0$, the original high cutoff, and so large that
\[
                            R_3\epsilon>4 C_0 C_b
\]
where $C_0$ is the product constant, and $R_3$ exceeds its lower threshold. Fix $r$ small enough that ordinary planar Brownian motion from $K_0$ has probability less than $1/10$ of hitting either small hole before the outer circle. This follows uniformly by the elementary concentric-annulus test centered at each hole. Choose the angular budget so the cost before these planar exits is less than $1/10$. For example the expected exit time is bounded by $C R_3^2$, the argument clock integrands are bounded by $r^{-2}$, and the martingale maximal bound gives this assertion. Fix the charts of §2 accordingly, then construct the curve in §3. These exit estimates are for the unrestricted marginals, so they bound the corresponding exits before any competing stop.

For large $t$ there must be an outcome with $|a_2|=R_3$ before any competing loss. At this time both points are high in their fixed cusp components and their actual exterior prices are at most $4 C_b t$. For the second one this follows by adding the bounded-budget short coefficient at the change back to a large-$q$ frame, again using (3) of NTW40-unwrapped. The product bound gives
\[
                    R_3\epsilon t\le |a_2 a_1|\le4C_0 C_b t ,
\]
a contradiction. This proves (1). In particular merely allowing uncontrolled initial shear of the ordinary second point cannot supply a passage across this curve.

The argument uses the actual prescribed two signs in the high strip and the actual weight in the mixed derivative estimate. An additional entire incident density is not bounded by the compact sine term in (5). This is a restriction of genuine continuations, not an argument from the geometry of unrelated analytic tracts.
