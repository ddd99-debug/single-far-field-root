# N321. Finite alternation rules out the positive-order records

Assume the one-sheet exterior and no arbitrarily low additional ties. Use the actual finite correspondence of NNT42. First work in degree two. Then there is **no sequence** of ordinary pairs satisfying, with fixed constants,
\[
 S\longrightarrow\infty,\quad cS\le |q_1|,|q_2|\le CS,\quad
 |q_1-q_2|=o(S),\qquad
 \log(2+{\cal N}_{S^{-1/4}})\le C_0 S .                               \tag{1}
\]
Here the area norm is that of N313. The conclusion also rules out the positive physical order alternative of NNT42 **in every degree**, using the separate reduction N303–305. This argument does not assert that (1) is always attained or that the one-sheet geometry is necessary.

## 1. A bound independent of fixed enlargement factors

There exists $K<\infty$, for the given correspondence, such that for every fixed $j\ge 2$, at all sufficiently large $S$ depending on $j$,
\[
 \left.
 \begin{array}{c}S/j\le |q_1|,|q_2|\le jS\\
       \log(2+{\cal N}_{S^{-1/4}})\le j S
 \end{array}\right\}\quad\Longrightarrow\quad b\le K\log S .           \tag{2}
\]
In fact if this fails choose, for $n\to\infty$, a fixed $j_n$ with arbitrarily large violations for coefficient $n$, taking $S$ so large that $\log j_n=o(\log S)$. Put $R=(1+1/h)j_n S\log S$ with $h=k/2>0$. Both moduli are $o(R)$ and at least $R^{1-o(1)}$, the norm log is at most $hR$, $\eta=S^{-1/4}\ge 1/R$ and $b/\log R\to\infty$. We explain the short transfer to N315, which was stated only for fixed radial ratios.

Run the ordinary ordered lift to the first of the four signed lines $\pm\Re q_j=2R$, with auxiliary radial limits $R^{1/2},C R$. For each fixed $C>4$ the proof of N313 (2),(3) works with $R$ in place of its scale. The two slots remain outside every fixed test circle and the low projection stays in a shrinking collar. The finite-band no-loss and clock assertions apply for each such stopped motion. In (3) the boundary tests are on the fixed inner circle and an outer circle of radius $(C+2)R$, the join lengths are $O_C(R)$ also for these smaller moduli, and the initial derivative slack is unchanged. The proof of N313 (5) at the first real line again gives real difference $O_C(1)$ off negligible events: the winning value is of order $\sqrt R\exp(2hR)$ and the plane at the other point must have comparable magnitude. This itself puts both moduli above $R$ there.

The probability of reaching the lower circle in either clock before the upper circle is at most the sum of the two planar logarithmic annulus probabilities, which tends to zero for each fixed $C$ since the two initial logarithmic ratios tend to one. The probability of exiting the upper circle before the real lines has upper limit tending to zero as $C\to\infty$ by the strip exit test in each clock. Therefore the terminal second moment of $\Re(q_1-q_2)/R$, bounded by $16$, has upper limit tending to zero in that order. As in N311 §3 the imaginary **increments** have the same second moment as the centered real increments. The initial imaginary offset divided by $R$ tends to zero. To keep a fixed upper ratio at selection, consider also the first stop with a fixed $C_*$ large enough for probability of real success at least $1/2$ in lower limit. The larger $C$ stops dominate this time in the sense of stopping times. The second moments of increments at the earlier stop are no greater, hence tend to zero there. Choose successful ordinary points at that earlier time with gap $o(R)$, depth at least $.98 b$, real parts at most $2R$ in modulus and norm log at most $3hR$, using N313 (2),(3). They contradict N315 at scale $3R$. This proves (2) with no small-gap assumption, without using a variable-band constant in N315.

## 2. Increasing one of two subharmonic functions

Use the two cubic expressions $T_g^a$ in N319 (1) with $g=\pm h$ and set $u_g=\log^+|T_g^a|$. By N319 (8) and (2) there is a single finite $K_*>2$ such that
\[
                 \max_g u_g\le K_*\log S                             \tag{3}
\]
on *every* fixed scaled radial band, at sufficiently large $S$ depending on the band, up to the additional depth barrier $b=(K+1)\log S$. Here (3) follows from the depth cutoff alone on the band, even when the norm is uncontrolled. The single $K_*$ suffices by the fixed coefficient of $\log S$ in N319 (8). For every start sequence (1), N317 and (2) imply that this additional cutoff is reached with probability $o(1)$ before radial exit.

Given such a sequence, enlarge $C_0$ to dominate the initial signed real prices. Select a sign $g=\sigma h$. Choose $J$ as in N319, larger also than the initial upper ratio, and first hit by the first tag of $\sigma\Re q_1=L$, with $L$ independent uniform on $[JS,(J+1)S]$. Use a fixed enlarged radial band and the depth cutoff. For any fixed $\delta>0$ we can choose the band so the line is reached with probability at least $1-\delta$ for all large $S$. For the first tag alone this follows from almost sure planar hitting of a straight line, the upper disk bound by scaling (uniform on the starting compact set and the specified levels), and the logarithmic lower disk bound. Choose margins in these bounds, then the wider band works for both tags by N311 (2), since an earlier departure by the second tag while the first stays in the smaller band requires a macroscopic discrepancy. N317 controls depth up to that stop. No hitting of an infinite height is needed.

On successful line hits, outside further events of probability tending to zero, the two final moduli remain in a fixed scaled band, the gap is $o(S)$, the log norm is bounded by $C_1 S$ for a fixed new constant, and by N319 (2),
\[
                      u_{-g}\ge u_g+.7\log S .                       \tag{4}
\]
Indeed $|D|\ge c$ and $b\to\infty$ there. The $o(S)$ tolerance can be fixed deterministically along the sequence. The subharmonic functions are bounded on the stopped domain by (3), so ordinary optional sampling, first at compact prefixes, gives initial $u_g$ at most the terminal expectation of $u_g$. This remains true after averaging over the independent level. Choose $\delta<.01/K_*$. By (3) the discarded events including radial failures contribute less than $.04\log S$ in that expectation. Thus a good ordinary point can be selected with
\[
             u_g^{\rm end}\ge u_g^{\rm start}-.1\log S,\qquad
             u_{-g}^{\rm end}\ge u_g^{\rm start}+.6\log S .
\]
The argument applies along a sequence, with the fixed parameter $S$ for each member retained. Critical or coinciding points have zero hitting probability. All signs are those of the original two tests.

Repeat with the opposite sign, each time using the new fixed constants and (1), after dropping any necessary finite prefixes. The same $K_*$ works each time. A **fixed finite** number greater than $2K_*$ of steps contradicts (3). In particular the argument does not require uniformity of N319 in an unbounded set of band constants, or a positive measure set following an infinite alternating itinerary. This proves the first claim.

## 3. Application

If the physical exponent in NNT42 is positive, the growing windows of NNT42 and N303 exist. The same-determination obstruction N305 forces degree two, by applying the two-mark test to a repeated determination if the degree is larger. On the initial window N303 (4) gives (1): the same Volterra estimate used there runs from the fixed test circle out to any radius, including the interior gap down to $t_0$ by taking $t_0$ large. In the exterior norm one absorbs $C\sqrt{(1+\log S)|t|}$ into $\tfrac12 S^{-1/4}|t|+O(S^{1/4}(1+\log S))$. Polynomial factors in the area integral are harmless. The two roots have the common nonzero scaled limit on the smaller window. This contradicts §§1–2.

Logical status: a proposed exclusion within one analytic alternative. This does not eliminate subpower growth, bounded heights, accumulations of low ties, or more general continuation surfaces. The price comparison at two signed gates uses the true plane in both signs, the weighted potential $V$, the true sine error, and the common determination of the two cosine entries. A general mixture cannot be substituted into N313 (5) or N319 (7).
