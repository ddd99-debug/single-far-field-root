# N462. A stopping choice at fixed fractions with exponentially small exceptional probability

Assume the actual finite expanding one-sheet configuration of N442, using the true two signs (NNT42). Continue all notation of N446. For a root started at the pole let $S_l$ be the first short hit of level $l$. There are fixed
\[
      0<\delta<1/4,\quad M>10,\quad 0<\sigma<\Delta/8,\quad
                  a,c,C>0
\]
with the following property. At $S=S_{\delta n}$ make a choice by the then current finite lists, up to generation $j+1$, $j=\lfloor\sigma n\rfloor$. Except for events of probability $\le C e^{-cn}$, on a hit of $n$ one of the two choices below is made and its stated conclusion holds.

* **First choice.** Select a prefix of length $\le j$ from the root to a vertex $V$ with $B(V)\le M n$ and $B\ge an$ on the entire prefix.
* **Second choice.** Select three specified high children attached to different low parents of one low word of length $j$, all its low inputs having $B>Mn$. The three children at $S$ lie in a fixed compact subdisk. The low word continues without cut loss and **at least one of the three children is low at $S_n$** with short value $\ge n-1$ and $B\ge a n$.

Here $B(X)=\log(1/(1-|X|^2))$. It is irrelevant which of the three children is the one which becomes low. The conclusion uses their actual continuations. No branch of a list is extrapolated after a loss. One can choose by any fixed Borel ordering subject to the conditions below. Failure is defined by these instantaneous tests, lack of continuation in the second choice, or failure of its asserted terminal low test. In particular failure on a hit only depends on the path beginning at $S$. Events used to bound its probability need not have that property.

## 1. Lists and estimates with fixed parameters

We give the parameter argument to avoid demanding logarithmic control at every displacement. Use a series of **fixed** choices indexed by $m\to\infty$, with $\delta=\delta_m\downarrow0$, $M=M_m\to\infty$. In the estimates below take $n$ sufficiently large for each fixed choice. All exceptional costs for a fixed choice will be $C_m e^{-c_m n}$, $c_m>0$. We show that for some fixed choice all the remaining requirements force the conclusion for large $n$. If not we may use a diagonal sequence of retained paths with $m\to\infty$ and $n$ arbitrarily large at each step. All little-oh estimates in the argument on such paths can be required for that selection. Nothing requires a uniform rate $c_m$.

At $S$ take the N446 tree through $j+1$ levels with $\sigma$ sufficiently small in comparison with $\Delta\delta$. Also take N446 at $S_n$. All low positions at $S$ have $B\ge an$ by polynomial pressure and their current short logarithm, on decreasing $a>0$. If the first choice is available take it. Otherwise use N446 part 2 with $j$ to select a high-rich low word. Divide the compact set of low physical arguments into finitely many sets of diameter sufficiently small that, for either sign $\kappa=2h$, $|e^{2\kappa(a_1-a_2)}-1|$ is comparable to $|a_1-a_2|$ there and $|e^{2\kappa(a_1-a_2)}+1|$ is bounded below. Select three high children with parents in one such set. This is possible for large $n$ because $c_1 j$ parents have a high child off the exponential exception. High means physical modulus greater than one, ensuring compact disk positions including the possible pole. Use ordered continuations on the actual paths. Branch values for the finite diagrams are polar as in N446. One can discard hits of the pole by any of the output positions, also polar.

In the second choice the whole selected low word and all its low siblings at $S$ persist through $S_n$, with displacements and physical clock square roots at most $e^{-(M-1)n}$ from $S$, off exponential cost. Indeed every low on the tree through generation $j$ was deeper than $Mn$, including these siblings when taking high parents at levels below $j$. Use N416 §1 at the first disk depth $Mn$ from each compact launch (the same estimate is used at depth $4n$ in N450); the derivative loss and annular escape are exponentially unlikely for fixed $M$. In particular each of these inputs starts near $L$ in physical distance $\le C e^{-(M-1)n}$ and cannot reach a fixed inner cut, which is separated from $L$. The estimates apply until earlier cut loss, ruling out a first such loss by the same bounds. Only continuation of the low word and the low siblings of the three selected high children is needed. At $S_n$ each chosen high child becoming low has the pressure and depth stated by N446. To bound failures it remains to exclude **all three still high** there.

Take a small $\eta_m\downarrow0$ for the low physical separation threshold $e^{-\eta_m n}$. N444 §1 and the bracket argument of N450 §2 at $S$ give this separation for all pairs in strict ancestor order on the word, off exponential cost for fixed $\eta_m$. Indeed prior to a fixed $D n$ depth cap the bracket costs $O_D(n)$, and beyond it the remaining physical clocks are exponentially small at rate arbitrarily larger than $\eta_m$ by N416. Use the exponential martingale bound with the threshold $\eta_m n$. No sibling separation is asserted. The word remains separated thereafter. We may take $D$ larger than $M$.

Use the uniform bounded-output comparisons of N450 §1 on the band $(1-\rho)n\le f(\text{root})\le n$ with a small **fixed** $\rho>0$ independent of $m$ and its two-sign global ceiling $(1+\eta)n$ for a fixed sufficiently small $\eta$. Keep also the global ceiling $(1+\eta)\delta n$ through $S$. For the high outputs up to $S_n$ use the bound
\[
                  |A|\le R_m=\epsilon_m n^2,\qquad \epsilon_m\downarrow0.
\]
Take $\epsilon_m$ sufficiently small for the estimates below, in particular $m\epsilon_m\to0$. The cost for each high motion to reach $R_m$ before either line $|\Re(h A)|=2n$ from a compact launch is $C e^{-c\epsilon_m n}$ by the strip bound. At a first line before this, use N454 as in N456 §2. The added log over the global ceiling is $O(1+\sqrt{R_m}+\log n)$, strictly within the line margin. The same bound over the smaller initial log used for the last short leg in N450 §1 gives (2)–(4) there on the band, with the same fixed positive margin for all large $m$. This uses $R_m e^{-\gamma n/4}=o(1)$ in the terminal absorption for a fixed small $\gamma>0$. The radial lengths before exponential cutoffs and their terminal controls are those of N444. Thus each high on the final connected band has a common growing sign $h$ and
\[
                   \Re(h A)=f(\mathrm{root})+O(\log n).           \tag{1}
\]
The low and high membership persists on this connected band by the no-crossing test of N446 and N450. In particular the three high children under consideration at $S_n$, if all still high, can be followed backwards throughout that band. The earlier frozen low parents remain their actual parents.

For clarity, through $j+1$ the expected number of launches with all ancestor comparisons is bounded by $C(j+2)^2 C_2^{j+2}$ as in N456. Each of the preceding costs, including the missing count $C e^{-c j}$ charged once for the whole tree, is exponentially small for fixed $m$ after taking $\sigma=\sigma_m>0$ small enough. In making the union for the per-launch costs one first fixes the tolerances in the following estimates as well, then takes $\sigma$ sufficiently small, also $\sigma<\Delta\delta/8$. No bound uniform as $\sigma\downarrow0$ is needed.

## 2. Two accurately frozen equations

Write $x_i$ for the low physical positions and $a_i=x_i(S)$. Use a short anchor $F_i$ in the weighted cosine for either sign. The following comparisons hold throughout the retained period from $S$ to $S_n$, for **each** sign. On a low edge, the changes of the two anchors satisfy
\[
             s_i\Delta F_i+s_{i+1}\Delta F_{i+1}
                              =O(e^{-M n/3}),\qquad (s_i/s_{i+1})^2=-1.     \tag{2}
\]
On the exterior tests $2\le |q|\le m R_m$,
\[
       Z(x_i,q)=Z(a_i,q)+\Delta F_i+O(e^{-M n/3}),\qquad
       \log^+ |Z(a_i,q)|\le C\big(\delta n+\sqrt{mR_m}+\log n\big).        \tag{3}
\]
Here $Z$ denotes the weighted cosine for the indicated sign in the rotated coordinates, and increments begin at $S$.

We specify the use of N408 and N450 since the accuracy in (2),(3) is essential. For (2) use the two-low subtracted derivative estimate N408 §1 with the common ceiling $(1+\eta)n$, cutoff constants $b_1,b_2$ sufficiently small and $\eta_m\ll b_1$. During this period the only band requirements for those derivatives are the physical proximity to $L$, separation, history ceiling and permissibility of the short legs. Proximity and clearance follow from the depth and motion bounds at $S$ regardless of a later dip of the log. The terminal lengths in the higher exterior are tested up to first violation as in N450 §3, with fixed exponential cutoffs. The two cutoff distances are much larger than the motion disks, so the same winding argument keeps the incidence factors fixed. The regular half-sum first derivatives on the separated low edge cost at most $e^{o(n)}$ along the diagonal (for fixed $m$ use $C e^{C\eta_m n}$). All subtracted derivatives used in the two-low estimate can thus be bounded by $e^{2n}$. For (3) the exterior version follows by N454 and integration in the high argument with the full mixed equation. The bound is again $e^{2n}$ on a larger buffer. At $S$ use the earlier ceiling $(1+\eta)\delta n$ in its own higher exterior in N454 to give the stated bound for the **whole** initial cosine. There is no later record in that estimate.

Apply the stopped stochastic argument of N450 (6),(7) to both signs with the new physical clock cap $C e^{-2(M-1)n}$ and coefficient cap $e^{2n}$, with slack. The squared maximal bound, including a polynomial area factor on the enlarged annuli in (3), gives exponentially small probability of error above $e^{-Mn/3}$ for each sufficiently large fixed $M$. Use stopped coefficient tests on a common larger annulus for the submean estimate as there. All estimates are made on the tracked incidences with the finitely many possible factors, before selection. In particular (2) estimates changes along the whole interval even when no large high value is being tested. No smallness of individual $\Delta F_i$ is required.

## 3. All three children cannot remain high

Suppose the contrary on retained paths along a diagonal sequence. Take the last connected band from level $(1-\rho)n$ through $S_n$ for analysis only. At the three high arguments $A_i$ over the frozen parents use $v_i=A_i-a_i$. At $S_n$ pass to a subsequence on which two ratios $|v_i|/n$ are bounded, or two tend to infinity. Number these two positions 1 and 2 just for this comparison. From the final point go backwards on the band until one of $v_1,v_2$ first moves a small fixed multiple of $n$. Such an interval exists by (1).

On it use the actual zero equations NNT42 (1) after weighting, with continuous square roots in this signed half-plane. Replacing the low argument in the plane and weighted sine by its value at $S$ costs at most $e^{-(M-4)n}$ for large $M$ by (1), displacement and the compact-source derivative estimate for the entire sine. Use (3) with $q=A_i$, hence without changing the high argument of the cosine. Eliminate the two anchor increments by summing (2) on the intervening word. The loss is at most a factor $O(j+1)$ since all coefficients have modulus one. Thus, writing $v=v_1,w=v_2$, the resulting relations have precisely form (1) of N460 with errors $O(e^{-Mn/4})$:
\[
 \begin{array}{ll}
       P(v)=\sqrt v\,e^{h(v+2a_1)},&
       Q(w)=\theta\sqrt w\,e^{h(w+2a_2)},\\
       \ell=\theta\beta,\qquad &\theta^2=\beta^2=(-1)^{j_2-j_1},
 \end{array}
\]
where $j_i$ are the original positions. Indeed the two weighted signs at one endpoint give a product $v_i$ up to the fixed factors. Ratios across the word from (2) are fourth roots of unity, including the possible physical determination signs. They are constant on this interval by continuation. The four nonplane functions are signed sums of the frozen single-valued weighted cosines and corresponding weighted entire sines. Their log upper bounds are $o(n)$ on all fixed multiples of the centered $n$ disks in the escaping case. They also have those bounds on every required fixed multiple annulus of scale $n$ in the bounded case, using continuous square roots on turns for the sines. This follows from (3), $m\epsilon_m\to0$ and the sine estimate. In the bounded case $mR_m/n$ tends to infinity by the choice of arbitrarily late $n$.

The growing relation implies
\[
       \log P(v)-\log Q(w)=O(e^{-c n})\pmod {2\pi i}
\]
with constant label on the interval. Changes of the square-root logarithms are bounded since both arguments stay at distance $\ge c n$ from the origin in the signed half-plane. Thus both displacements have diameter bounded below by a fixed multiple of $n$.

If both centers stay at scale $O(n)$ discard the decaying planes here only. This gives the comparisons of N404 with exponential saving and initial cosine upper log $o(n)$. NHI50-3 §1 forces $|a_1-a_2|\le e^{-c' n}$ on this subsequence, contrary to $|a_1-a_2|\ge e^{-\eta_m n}$. If both escape, the full additive accuracies give N460 with $b=1$ by (1) at $S_n$. For $\ell\ne1$ its conclusion is impossible. For $\ell=1$ it requires
\[
                   |\theta^{-2}e^{4h(a_1-a_2)}-1|\le e^{-c' n},
\]
again excluded by the chosen cell and separation. This proves the asserted alternative with some fixed parameters and exponential cost.

Only an earlier stopped word was selected. In particular, on the second choice the loss event is **not** bounded by counting all words whose high status changes. One of three already identified compact outputs must itself pay the later large pressure. The two actual planes and the square-root order of the nonplane parts are both used, and mixed physical incidence cannot be substituted in the estimates of §2 or §3. No conclusion for missing expansion or multiple sheets follows.
