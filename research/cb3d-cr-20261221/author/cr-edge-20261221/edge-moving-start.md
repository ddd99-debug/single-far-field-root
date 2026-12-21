# The first paid grade below the reciprocal signed radius

## HX1. The refinement

There is a useful improvement of HD when $\sigma$ is chosen near one. In HD the first grade $J$ is greater than the angular frequency cutoff. We now take $J$ much smaller and obtain
$$
                         JR\longrightarrow 0,\qquad
                         KR\longrightarrow\infty .
                                                               \tag{HX.1}
$$
In particular this enlarged block starts below the reciprocal signed radius of the final construction.

**Theorem HX.** On the same fixed signed analytic member as HD, there are constants $7/8<\sigma_*<1$ and $C_0>0$ with the following property. Fix $\sigma_*<\sigma<1$. For $M$ even going to infinity take any sequence $l_M\to\infty$ with $l_M=o(\log M)$. Use
$$
   \delta=M^{-\sigma},\qquad
   K=\lceil M^\sigma l_M\rceil,\qquad
   J=2\left\lceil\frac{C_0 K}{2\log M}\right\rceil .
                                                               \tag{HX.2}
$$
Conclusions (i)–(iv) of HD hold with these choices and (HX.1), with the following strengthening. The movement bound (HD.2) and the real movement estimates in (iii) hold with $e^{-3K}$ in place of $e^{-cJ}$. The same analytic margins and physical conditions hold.

There are two changes to the proof. Start at an upper grade of order $K$, paying its whole inverse with the unusually small initial high coefficients on the fixed signed member. For the next steps the preceding achieved upper grade supplies the cost again. Separate the angular estimate on the contour from the angular estimate for real interpolation. The latter needs a fixed strip, while the former can be computed on a strip of width comparable to $J/K$. This is how to avoid an $e^{C K}$ loss in estimating a contour tail beginning at grade comparable to $J$.

## HX2. Uniformity with the smaller $J$

For now allow $\sigma\ge 7/8$, $\sigma<1$, $C_0\ge1$, $M^{7/8}\le K\le M$, $2K\le N\le M$, $M^{3/4}\le J<K$, $K/J\le\log M$ and $K\le2M^\sigma\log M$. These hold eventually in (HX.2). Use (HD.3)–(HD.4) with fixed sufficiently small $\epsilon_0$, say $1/64$. Replace (HD.5) by the uniform bounds
$$
 h\sqrt M\,\log^5 M+h K\log^5 M/\sqrt J\le M^{-\gamma},
       \qquad h^{-1}\le M,\qquad K\le N/2
                                                               \tag{HX.3}
$$
with an absolute $\gamma>0$. They follow immediately from $h\le M^{-\sigma+2\epsilon_0}$, $K\le2M^\sigma\log M$ and $J\ge M^{3/4}$. As in HD2 suppose the previous movements have left the stipulated jets fixed, and now require the smallness bounds relative to the initial member there with rate $e^{-20K}$. These stronger priors will be preserved. All constants in the step estimates below can be taken independently of $\sigma,C_0,l_M$ in these ranges.

On a fixed strip all estimates (HD.6)–(HD.7) and the regular difference estimate in HD3 still hold by their proofs, using the new bounds (HX.3). Large shifts $j>J$ still absorb every fixed polynomial in $M$ in $C^j$. For regular differences we can take the additional factor $e^{-10K}$ by allowing fixed polynomial losses relative to the priors, or $e^{-L K}$ for a larger fixed $L$ on imposing the corresponding stronger priors. The proof of (HD.8) up to and including the relative error bound still holds on $0\le a\le a_0$. Indeed counting the factors $e^{K a}$ separately, the excess strip width on a path of total drop $D$ costs at most $e^{C D}$ exactly as in HD4.
 In particular for $n<J/2$ the estimate on the omitted portion there becomes
$$
              \|\{\psi_n\}_{n<J/2}\|_{\ell^2\|\cdot\|_a}
                              \le C e^{K a-c_2 J}.
                                                               \tag{HX.4}
$$
This is small at the real angle, but need not be small on a fixed strip.

## HX3. Narrow-strip calculation on the contour

Use the same cylinders, including their **global** corrections, on a strip of width
$$
                         a_s=\epsilon\,J/K
$$
with a sufficiently small fixed $\epsilon>0$. Use fixed fractions of this width in the successive subcalculations. The analogues of (HD.6)–(HD.7) for an individual input bounded by $B$ in analytic angular $L^2$ norm at that width have $M^{C} B$ in place of $e^{C K}$. Here $C$ is a fixed power. In particular
$$
        \|A_{n,i}\|\le M^C B\,C_6^{i+1} h^{-i}
                        \quad(0\le i\le 2N)
                                                               \tag{HX.5}
$$
at real angles. The inputs already include the conversion (HD.8).

To check this refinement, passing to a supremum on a smaller fraction of the strip costs $C/a_s\le C\log M$. At a target increment $i$ the angular cost per derivative in the recurrences of HD3 is now at most $C(1+n+i)\log M$. In the singular construction take $i\le n+2$, with the same bound. Thus each small step of size $j\le J$ in the scaled Mellin estimate costs at most
$$
                  C^j h^j\log^2 M\, (1+n+i)^2/(1+|x|).
$$
The corresponding step for singular coefficients uses the same estimate with $1+n$ in place of $1+n+i$. Since $j\ge2$, (HX.3) pays the extra factor $\log^2 M$ and leaves the unchanged factorial ratios.
 Larger steps again absorb a fixed polynomial. The new proof of (HD.7) uses the same bounded physical inverse with small complex angular shifts, since this auxiliary inversion does not require a positive lower bound on the shift. Leaving a smaller fraction of the narrowed width for the fixed angular derivatives in the annular estimates costs only fixed powers of $\log M$. The constants in the geometric excess tail of (HS.12) depend on coefficient bounds on the original strip. This proves (HX.5) and the indicated input dependence, by taking $M$ sufficiently large for the chosen $\epsilon$. In (HX.5) the cost $C_6^n$ of the regular correction to the test still only enters when $i>n$.

Choose $\epsilon<c_2/4$ in (HX.4), using $c_2$ for the largest initially admissible $\lambda$. Reducing $\lambda$ later retains this choice. By (HX.4)–(HX.5) the small grades discarded in HI1 now cost $O(e^{-cJ})$ on the fixed turns. For the part $i\ge J/4$ use $B\le C e^{\epsilon J}$ from (HD.8) and choose $C_6\lambda$ small so the geometric tail gives the same conclusion. At $i<J/4,\ n\ge J/2$ replace the current regular factor by the original one as before. The estimate for this replacement uses the regular difference factor $e^{-10K}$ and $B\le C e^{\epsilon J}$ on the singular side. Thus the total error is exponentially small. For (HI.2) one can now directly use (HD.8) on the width $c(i+1)/(K+n)$, available for every indicated $i,n$. Its proof gives exactly the same bound and (HX.3) supplies the decay on the tail $i>I$.

The estimates for the fixed low indices of the contour computation use (HJ.2), which holds with the same $K$ by the original **fixed-strip** version of (HD.8). In particular we do not shorten the strip when discarding the Fourier tail in that estimate. The coercive identity in HI2 and its proof of (HI.1) apply verbatim, with all retained $n\ge J/2$ going to infinity.

For real interpolation and nonlinear estimates use the **fixed** strips of (HD.6)–(HD.8). The costs $e^{CK}$ fit into $e^{C' N}$ because $2K\le N$. All constants in HI3–HI4 are therefore uniform. In particular the exact density error $C^N e^{C K}(C d/h)^{2N}$ is at most $e^{-C' N}$ at an arbitrarily large fixed $C'$ by decreasing $\lambda$. The polynomial controls and exterior angular algebra still have $N d^2=o(1)$ by (HX.3). The full exterior retesting, spectral retuning and joint nonlinear system of (HI.4) still apply, with the same support and analytic assertions.

## HX4. Paying the first block

Choose the rate $L_*$ of physical changes in HI4 large enough for the priors of HX2, say larger than $40$ after the analytic costs and the fixed derivative losses have been paid. Fix the resulting constants $C_*',c_4,C_5$ as in HV1. Choose $A$ by the same rule as (HV.2), independently of $\sigma$ and $C_0$. Finally take
$$
           7/8<\sigma_*<1,\qquad A(1-\sigma_*)<\epsilon_0/2.
$$
The initial member is independent of this choice.

Replace only the list of upper grades and the count in (HV.3) by
$$
                 L=\lceil\log_2(M/(2K))\rceil,\qquad
                 N_i=\min(2^{i+1}K,M).
$$
Thus $d_i=\delta 2^{A(L-i)}$ and $h_i=c_4 2^A d_i$. The required scale bounds follow from $2^L\le M/K$ and the choice of $\sigma_*$. As $K=o(M)$ the number of enlargements still tends to infinity.

At the first step prescribe every grade $J\le n\le N_0=2K$ on the indicated lists. The bound (HV.1) alone is insufficient here since $J=o(N_0)$. Use the fixed initial signed member instead, for which the regular coefficient estimate at the end of HE8 gives on its **unscaled** readings
$$
                   \|d_n\|_2+\|e_n\|_2
                                 \le C^n n^{n/2+C}
                                     \qquad(n\ge J).
$$
This follows from (HS.16) at index zero with the same analytic pressure and variable changes as in HE8 and the fixed four-grade offset for a log. Since $d_0\sqrt M\le M^{-1/4}$ for the scales above, the norm of the entire normalized target is bounded for sufficiently large $M$ by
$$
                       M^C M^{-J/5}.
$$
Choose the fixed $C_0$ in (HX.2) so large that this is at most $e^{-2 C_*' K}$. This is permissible because all preceding constants were uniform in the ranges of HX2. It supplies (HI.4) with $N=N_0$.

From the next step onward every newly requested index satisfies $n\ge N_i/2$. All the earlier achieved readings use exact zero increments. Thus (HV.1)–(HV.2) again give the entire right side of (HI.4) at each step. The sums of changes are at most $C e^{-2L_* K}$ in the asserted norms, enough for the inductive priors. The signed radius of the final step is a fixed multiple of $\delta$ and the comparison on the earlier grades in HV2 uses the regular difference estimate of HX2, hence (HD.2) with $e^{-3K}$. All these steps use the actual prior material and its two current fields. This proves HX.

The lower bound on $C_0$ comes from the whole inverse cost at the first enlargement. Nothing here supplies the tests at $n<J$ if they were absent on the initial geometry. For a fixed nonmatching signed member this restriction is essential.
