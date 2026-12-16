# NEE51-6. Linear depth of actual low descent at typical pressure records

Use NLS45-09, NHI50-1, NEE51-5. Fix $D>0$ and any available finite positive constant $P_0$ such that
\[
                 f(\psi(X))\le (P_0+o(1))T(X),\qquad
                   T(X)=\log(1/(1-|X|^2)).
\]
This is a global bound. Constants below may depend on the genuine geometry including the expansion $\lambda>1$, but not on the word length. There exist $\delta,c>0$ such that at a first ordinary absolute pressure hit $S_n$, outside probability $C e^{-cn}$, if $T(X)\le D n$ then there is an actual active low word of length
\[
                             J=\lfloor\delta n\rfloor
\]
there, and **every** retained low slot through that depth has pressure $n+O(e^{-cn})$. Each such parent before depth $J$ has at least $d-1$ low children. In particular
\[
                  T(X)\ \ge\ (1/P_0+\delta\log\lambda-o(1))n.       \tag{1}
\]
This is a gain for actual contacts over the a priori estimate. It is not a replacement global pressure constant. There is a version at a first hit of one sign, under a fixed proportional two-sign ceiling, as explained below.

## 1. A uniform launch bound and a single upper stop for the entire tree

From the pole marginal start use the cut launches of NEE51-5 §2. For each tested descendant its incoming parent begins at the fixed compact cut, the previous launch in that slot encompasses the current interval and remains in the active collar. Every currently active slot on an ancestral lift is stopped when an ancestor's launch ends. The conditional expected number of child launches per ordered edge from its compact starting pair is bounded by an absolute constant from the log-height gambler estimate. Thus for depth $J$ the expected total number of launches is at most $C_2^{J+1}$, with all launch starting pairs in fixed compact sets. This upper bound also holds starting from any fixed compact subset of the disk by taking the collar sufficiently small to use the same first cut. This suffices in particular for an ordinary marginal restarted as a single new root from a compact set. On the simultaneous tree at a short pressure hit we only need launches for vertices that are then genuinely low, necessarily inside the half-collar. While a launch is absent at a vertex its children are not being counted; a late entrance into its half-collar starts their tracking. Branch permutations change no conclusion.

Fix $\eta>0$ sufficiently small as in NHI50-1, **independent of $J$**. Before or at $S_n$, also stop globally if any observed slot through depth $J$ first attains $f=(1+\eta)n$ on its current tracked interval, testing each launched child in its own history from the parent's launch, even before the child itself enters the half-collar. Initial short values for tracked intervals are bounded by compactness. With probability one the finite expected launch count gives only finitely many such proposals; first violation is a stopping time. At a violation all ancestors of the attaining vertex are still in their collars, up to a possible coincident cut return, and all the histories relevant to them are bounded by $(1+\eta)n$. Coincident interior cuts may be included by continuity; a singular killing before a reach is not a hit. All currently compared slots have stayed in the shared exterior $\Omega_{(1+2\eta)n}$ from their respective compact starts as in NHI50-1. We will exclude this upper stop by transmitting **upwards**, without incurring an increasing budget at each stage.

## 2. Uniform local absolute error

At either this first proposed violation or the root hit use the two-leg estimates of NHI50-1 §3 on all currently tracked pairs, retaining only applications where one point has $f\ge n-1$ and the other has physical modulus at most one. Then the difference between their short amplitudes (maximum of the weighted moduli over both determinations and signs, including the harmless cutoff floor) is
\[
                                O(e^{(1-\kappa)n})                  \tag{2}
\]
for fixed $\kappa>0$, outside probability $C e^{-c_1 n}$ **per launch**. The comparison is symmetric in which point is higher. Before describing the union bound here are details of the exponent.

* Wherever the indicated short value is large the disk depth is at least $a n$ with $a>0$ fixed by the global polynomial bound. If this is the child, the parent has at least as large a depth by expansion. Thus the first coordinate of the active pair has depth $\ge a n$ in all cases. Physical separation $\ge e^{-\gamma_0 n}$ follows with exponential exceptions from (2) of NEE51-5 on the dyadic ranges from $a n$ onward. The distance of the large short point to $L$ is exponentially small by the disk marginal distortion estimate of that note, on the input or output motion as appropriate. Any additional required comparisons with $\gamma_0$ can be arranged by taking it smaller.
* The remaining exceptions in NHI50-1 §3 for the two bent legs in the shared chart are exponential. Indeed at cutoff $v=e^{-\gamma n}$ the stopped square-length estimate of NLG49-3 §2 gives probability at most $C v^{1/2}$ for length above $v^{1/4}$, with the ordinary chart start on fixed compacta. This holds at each global observation stop by marginal completion, summing the two possible bend choices and the radial leg if used. The cutoff order $\gamma_0\ll\gamma\ll a$ then $2\eta\ll\gamma$ suffices.
* The genuine kernel and anchor estimates (4) of NHI50-1 and just after it therefore hold with a fixed additive error $O(e^{(1-\kappa)n})$. The short value lower bound was used there for depth and separation, now available independently in either ordering. Both sign entries transfer in modulus with this additive error, by exchange and the actual phase factors. Taking a maximum gives (2). If the other point has not yet been assigned a low short value, the same anchor comparison and the bounded cost outside the small disk force it into the low set and give (2), as in NHI50-1 §3.

The probability bounds apply by testing the two ordinary global stops on each tracked interval, with earlier killing allowed, before retrospectively choosing a winning word. Sum over the expected $C_2^{J+1}$ intervals. On the complement of these failures the proposed violation would give root short amplitude at least $e^{(1+\eta)n}-C J e^{(1-\kappa)n}$ by (2) through each bounded low ancestor. All those ancestors have modulus less than one by the collar choice. For the induction each next amplitude is still larger than $e^{n-1}$, so all steps are eligible. This contradicts the first root hit definition for $J=O(n)$. In particular all the required ceilings hold at the root observation without a depth-dependent slack.

## 3. Going down through all small outputs

At $S_n$ take a low slot with $f\ge n-1$ and $T\le D n$. By NLS45-09 its second largest physical output has modulus $\le C_D\sqrt n$. We claim that no output with
\[
                            1<|q|\le C_D\sqrt n
\]
is possible at such a slot on the retained event, off exponential exceptions per launch. Indeed the high comparison of NHI50-1 §4 applies with an exponentially controlled length on this range. In the $\Omega_{(1+2\eta)n}$ chart use the radial portion down to disk depth $e^{-\gamma n}$, then the terminal portion. The latter has length $\le e^{-\gamma n/4}$ off the same stopped area exception. The **first** portion has length $O(1+\sqrt n)$ deterministically: Koebe on the univalent inverse and the area inequality bound the squared speed integrated in log depth by a uniform constant on this outer collar. More explicitly, at each unit-depth interval the speed in log depth is bounded by a constant times the square root of the physical area of the image of a surrounding annular band, by disk submean comparison for the derivative. The bands have bounded overlap and the total physical area is bounded by the uniform compactness estimates of NLG49-3. Apply Cauchy–Schwarz over $O(n)$ intervals. The fixed portion starting at modulus 2 has uniform length by compact chart distortion as in that proof.

The earlier rectangle in NHI50-1 §4 now has log budget $C(1+\gamma n)+O(\sqrt n)$ from the compact-source bound, two ordered factorials, and exterior length $O(1+\sqrt n)$. The terminal absorption with the shared upper ceiling is unchanged. Before squaring that comparison the actual weighted growing plane at the high leaf would have to have amplitude at least $e^{n-1}-O(e^{(1-\kappa')n})$ for some fixed $\kappa'>0$, but for the moduli just specified it is at most $e^{C_D'\sqrt n}$. This proves the claim. This step is where larger high-modulus estimates with polynomial rather than exponential probability loss can be avoided entirely.

Consequently at least $d-1$ outputs have modulus $\le1$. Equation (2) propagates the root value through each such output with additive amplitude loss at most $C e^{(1-\kappa)n}$ per step. The accumulated loss over $J=O(n)$ steps stays exponentially small relative to $e^n$. Every low point lies inside its active half-collar, so its outgoing list through the proposed depth has been tracked as required. Its disk depth is no greater than the root depth by expansion. Choose $\delta>0$ with $\delta\log C_2$ smaller than half the minimum of the fixed probability saving exponents in §§2–3. The exceptional union is then exponentially small. This proves the simultaneous claim for $J=\lfloor\delta n\rfloor$. On a retained word of that length the last position satisfies $T(X_J)\ge n/P_0-o(n)$ by the global bound. Since $t(X_J)\ge\lambda^J t(X)$ and all these depths go to infinity, comparison of $t$ with $(1-|X|^2)/2$ gives $T(X)\ge T(X_J)+J\log\lambda-o(1)$. This is (1).

## 4. A single sign and the limit of the improvement

For the first root hit $f_\omega=n$ use only that entry throughout the proof, including the common upper stop. All the radial, bent and high estimates for a small output hold for the single entry and its two actual determinations by NHI50-5 §3; no upper bound from the other entry is needed on these small-output tests, since NLS45-09 already supplies the global second-modulus bound from $T\le D n$. Thus (1) applies to such observations too. At a first absolute or signed **root** observation for NEE51-4, a finite upper depth cutoff $D$ larger than the proposed target is harmless. Positive normalized bad root mass therefore requires
\[
                   1/P_0+\delta\log\lambda \ \le\ 1/P_*
\]
for the bad-root exponent there. A variant with a fixed larger compact-start class uses the original cut or a smaller one throughout.

This improvement has a real constant cost. Replacing $P_0$ in the last-step global bound by a previous exponential-exception estimate would require paying for **all** the launch intervals reaching the last position, against that previous exception exponent. One cannot simply take unboundedly many blocks with fixed positive $\delta$. Also the conclusion here uses only current low branches and does not assign finite pressure to the surviving angular law by itself.
