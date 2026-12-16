# NLS45-02. Both real tails at an actual ordinary exit fail even weak first moment

Keep NDT44-07,08 and the fixed finite chain. If the common nonlattice event has positive charge, take an ordinary restart with a positive part of that event on a surviving buffered chart. Use a **fixed** ordinary stopping time $\zeta$: first return of either high mark to the fixed inner exterior circle $|q|=R$, first loss of the chosen low physical neighborhoods or collars, or first actual low terminal, whichever occurs first. No upper high cutoff is imposed in defining $\zeta$. There is no assumed continuation through the ordinary exit. In particular this includes a return of just one of the two high arguments when the other is still large. Then for the ordinary exit variable $D=\Re(A-C)_\zeta$, both signs separately satisfy
\[
    {\bf E}_{\rm ord}\log(2+|D|)<\infty,\qquad
    \lim_{U\to\infty}\frac{{\bf E}_{\rm ord}\big[(\pm D)_+\wedge U\big]}
                           {\log U}=\infty.                         \tag{1}
\]
Each one-sided tail therefore fails weak $L^1$. This is an assertion about a fixed probability distribution from a fixed ordinary starting point, not a family of trial laws with growing initial height.

## 1. First loss placements

Use $T_j$, $S_j=M^j$, $B_j=b_m(T_j)$ of NDT44-07. Keep the same fixed stopped chart until $\zeta$, and the additional upper radial cuts of NDT44-07 in the separate trials beginning at $T_j$ only. Terminal values exist a.s. in ordinary law: each high projection stopped above the inner radius is a planar Brownian motion in its own clock, extendible to the eventual return to that radius for the marginal test. That return is a.s. finite. The low projections likewise have limits on the stopped chart, with properness on ordinary compacta as before. The positive exterior heights $\log(|A|/R)$ and $\log(|C|/R)$ are nonnegative stopped ordinary local martingales, so Fatou gives the log integrability in (1). This argument gives no first-moment bound for the physical positions.

At an eligible $T_j$ the first absolute gap bound NDT44-08 can be taken *one-sided for each sign*, with a reduced constant:
\[
 {\bf E}_{\rm ord}[1_{L_j}(\pm\Re(A-C)_{\rm stop})_+
                                      \mid\mathcal F_{T_j}]\ge c B_j. \tag{2}
\]
In fact the signed real difference is an ordinary bounded martingale on this trial, with initial value $O(j)$ by the preceding successful passage. On successes it has modulus $O(j)$. The other errors outside $L_j$ in §1 of NDT44-08 cost $o(1)$ in first absolute moment. Thus the signed expectation on $L_j$ is $O(j)$, negligible relative to its absolute expectation by $B_j/j\to\infty$. This proves (2). One may restrict $L_j$ to the first ordinary return or genuine low terminal, before the subsequent real race and before the extra upper radial loss. Ties with the real race are charged to the race if they satisfy the successful estimates, and otherwise one may use the stopped terminal. To avoid any ambiguity use half-open disjoint passages for the actual stopping: $T_j<\zeta\le T_{j+1}$, with unreached times infinite. The event $L_j$ in (2) takes place in this interval and its ordinary variable is exactly the corresponding exit value $D$. No value at an earlier artificially stopped profile test is being counted.

## 2. Transfer to a fixed exit law

There is a fixed positive common event and an index $j_0$ such that the actual $T_j$ starts are eligible for (2) on that event for all $j\ge j_0$, the finite marks there have moduli $\le S_j^{1+\varepsilon}$ and $T_j<\zeta$. Indeed all these properties hold eventually by NDT44-07,08. For an ordinary measurable test of eligibility one can use (2) itself, which concerns the conditional future probability at the observed state. There is then a fixed positive reference $G=g(A)+g(C)$ transform probability $p$ of histories on which $B_j/j\to\infty$ and where eligibility eventually persists, by domination. For any fixed $K$ and all sufficiently large $j$ the probability under $G$ of eligible starts with $B_j\ge K j$ is at least $p/2$. On such starts the density relative to the ordinary path law at the passage is at most $Cj$ by the modulus bound. This change of measure at reached ordinary points follows by compact exhaustion, and does not involve absolute continuity at the nonordinary lifetime. Thus the ordinary probability of these observed starts is at least $p/(2Cj)$.

Apply (2) at them, using the ordinary first restart and ordinary future throughout. It follows for each sign that
\[
     {\bf E}_{\rm ord}\!\left[1_{\{T_j<\zeta\le T_{j+1}\}}
                             (\pm D)_+\right]\longrightarrow\infty ,
\]
since the lower bound is $cpK/(2C)$ for arbitrary fixed $K$ eventually. All the contributing values are at most $2 S_{j+1}$ in absolute value. Summing the disjoint contributions up to $2S_{j+1}\le U$ proves (1) by Cesàro averaging. In particular an exit tail satisfying $\sup_{u>0}u\,\Pr\{(\pm D)_+>u\}<\infty$ even for one sign would refute a positive common nonlattice charge in that chart.

This still leaves an actual polar contribution or low-terminal gap with only logarithmic integrability. The statement does not force $D$ to be a difference of two terminal values *on* the missing continuum: $\zeta$ can stop at the return of one ordinary mark.