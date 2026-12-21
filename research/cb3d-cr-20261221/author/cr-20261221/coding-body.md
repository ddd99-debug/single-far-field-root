### Encoding the full traces on a pair of arcs

The rest of the proof concerns a new fixed operator from the start of the experiment. It uses the same $Z,g$ throughout. Denote $t_j=\gamma v_j$, $t=(t_1,t_2)^t$ (column notation), and write $\tau=\sqrt{\Phi_*}$. The construction is independent of $\tau$. Constants in uniform bounds below refer to a fixed compact smooth family in the sense used for (R9).

Here is a convenient countable list of real tests. At each dyadic integer $n\ge n_0$ choose at most $C n^2$ centers in the closed subset of $\Sigma$ at distance at least $4/n$ from $\Gamma$, using a maximal $1/n$-separated set for intrinsic distance. Take nonnegative $\phi_{nl}\in C_c^\infty(\Sigma)$, $l$ indexing the centers at that scale, supported within $1/n$ of the respective center, with $L^2$ norm one, integral at least $c/n$ and $C^j$ norm at most $C_j n^{1+j}$. Fixed smooth radial bumps in small normal coordinate disks suffice. We use $n_0$ large. For a scalar or vector $w\in H^1(\Sigma)$ of zero boundary trace,
$$
 \|w\|_2^2\le C\sum_l \left|\int\phi_{nl}w\right|^2
                        +C n^{-2}\|w\|_{H^1}^2 .
 \tag{C2}
$$
Indeed the collar of width $4/n$ is controlled by the second term by normal integration. The disks cover the remainder and have bounded overlap by disjoint half-radius disks and area comparison. On each disk subtract the average and apply scaled Poincaré. The average times the square root of area is controlled by $C|\int\phi_{nl}w|$ plus a constant times the $L^2$ norm of the deviation, by the integral lower bound. This proves (C2).

Choose two disjoint small arcs such that every matrix whose two rows are separate probability averages of $G^t$, one on each arc, has least singular value at least $\sigma>0$. This choice follows by continuity and the two-point bound above. Inside each arc put mutually disjoint intervals of length $a n^{-3}$, one interval for each $(n,l)$, with $a>0$ fixed small. The dyadic sum of their lengths converges. Use smooth cutoffs $\xi_{nl}$ on the circle, one on the middle half of each of the two corresponding intervals and supported in them, real with $\|\xi_{nl}\|_{C^j}\le C_j n^{3j}$. Fix also two nonnegative smooth probability densities $L_{nl,1},L_{nl,2}$ in the respective middle halves, with $\|L_{nl,i}\|_{C^m}\le C_m n^{3(m+1)}$.

Take $128\alpha_5=52$, $128\alpha_6=57$, $\zeta_5=1,\ \zeta_6=i$, and write
$$
 A_{p,nl}=\chi(s)s^{\alpha_p}\xi_{nl}(\theta),\qquad
 C_*=C_4+\epsilon\sum_{p=5,6}\sum_{n,l}\zeta_p n^{-P}
       (A_{p,nl}\otimes\phi_{nl}+\phi_{nl}\otimes A_{p,nl}).
 \tag{C3}
$$
Here $C_4$ is the four-power operator above using the same $\epsilon$, and $P$ is a sufficiently large fixed integer specified by finite regularity below. The sums converge absolutely in operator norm already for $P>2$. Use
$$
 \epsilon=1/(4(1+\mathcal B)),\quad
 \mathcal B=\sum_{p=1}^4\|a_p\|_2\|g_{i(p)}\|_2+
      \sum_{p=5,6}\sum_{n,l} n^{-P}\|A_{p,nl}\|_2\|\phi_{nl}\|_2.
$$
Then $H_*=\Im C_*\ge\mathrm{Id}/2$. As in (R1) we have $\|t\|_2\asymp\tau$. The inverse, physical equivalence, graph budgets and bilinear derivative remain valid word for word with this one operator.

### Finite regularity for the perturbation, unlimited regularity for a fixed local problem

Write $\mathcal R$ for solution with only $i\,\mathrm{Id}$ in the Robin problem on the same chamber, and $J=C_*-i\,\mathrm{Id}$. The exact splitting on the current geometry is
$$
 v=v^0+v^a,\qquad v^0=\mathcal R g,\qquad v^a=-\mathcal R Jt .
 \tag{C4}
$$
The correction has $H^1$ norm at most $C\tau$. For $p=5,6$ put
$$
 m_{nl}=\int_\Sigma\phi_{nl}t,\qquad
 W_p(\theta)=\epsilon\zeta_p\sum_{n,l} n^{-P}\xi_{nl}(\theta)m_{nl}.
$$
These enter (R5) exactly as the first four powers. Their transpose contributions to the datum are sums of $-\epsilon\zeta_p n^{-P}\phi_{nl}\int A_{p,nl}t$. We explain why no new order at or below $1+\max\alpha_p$ is produced by these contributions.

Only finitely many derivatives are needed from the proof through (R7) to obtain the undifferentiated pointwise remainder there and the trace remainder of (R6) with one scaled spatial and one edge derivative. Indeed a strip improvement for a fixed number of derivatives uses finitely many derivatives on the right by the lift, angular $L^2$ argument and ordinary elliptic estimates in two variables. Producing those right sides uses at most two more differentiations and a Taylor expansion of smooth coefficients. The starting annular estimates at each requested finite order likewise require finitely many differentiated data by the finite induction after (R2). Fix a common sufficiently large integer $k_0$ for these finitely many bounds, including ordinary face estimates off the seam. It is independent of the geometry, of $m$ in (C1), and of any exponent requested there. Choose any integer $P>4k_0+20$. The angular coefficients $W_p$ are bounded by $C\tau$ in $C^{k_0}$. The new transpose sum is bounded by $C\tau$ in $C^{k_0+4}$ and vanishes at the seam with all those derivatives, since the individual $\phi_{nl}$ are compactly supported in the interior and $\sum_n n^{2+1+k_0+4-P}$ converges. Hence it is $O_*(\tau s^3)$ through the required finite orders. This argument needs no infinite smoothness of the summed kernel. The old transpose terms remain exactly as in (R5). The proof through (R7) applies to $v^a$ with all bounds of size $C\tau$ by linearity and the local inverse. In particular its trace has zero boundary value and $H^1(\Sigma)$ norm $O(\tau)$, using (R6) on the collar and local estimates elsewhere. Formula (R7) holds for $v$ with six powers and the same $D$ from (R5) using the first four transpose terms.

The zero-order stationarity test is unaffected. Besides the old ten sums, the new sums in units of $1/128$ are
$$86,87,90,96,91,92,95,101,104,109,114.$$
They have no collisions with each other or with the old list or single degrees. Thus (R8) still works with the original four rows. We also have $1+114/128<2-\delta$. Every radial moment used below can remove the full list in this range.

The local field $v^0$ and its trace have the arbitrary-order expansions used for (R13), here with integral degrees and possible logarithms. The bounds are uniform on compact smooth families. We have
$$
 \|\gamma v^0\|_2\le C\tau,\qquad
 \|\Im v^0\|_{H^1(Q)}\le C\tau .
$$
Indeed the first follows from (C4) and the trace theorem. The imaginary part has $i\,\mathrm{Id}$ Robin datum $-\overline{\gamma v^0}$ by the reality of $g$. The high orders in the next argument are required solely of this smooth-data local problem.

We detail the small-norm interpolation at the edge. Suppose a field $u$ in a collar has $L^2$ norm at most $C\tau$ ($0<\tau<1$), for measure equivalent to $r^{d-1}dr$ times the compact other variables, $d=1$ on a face and $2$ in the volume. Suppose it has uniformly bounded differentiated expansions at every positive integer minus $\delta$, in nonnegative integer powers with finite log polynomials, as for $\gamma v^0$ or $\Im v^0$. Fix a positive nonintegral cutoff $D$ of this type and a finite order of scaled differentiation. For any $\kappa>0$, all coefficients of degrees below $D$, with the fixed number of angular derivatives, and the differentiated remainder divided by $r^D$, are bounded in supremum norm by
$$
 C_\kappa\tau^{1-\kappa}.
 \tag{C5}
$$

To see this take $r_0=\tau^a$ with $a>0$ small and first work on $[r_0,2r_0]$. In the variables $s=r/r_0$ and the other coordinates, any prescribed finite $C^l$ norm is bounded by $C(\tau r_0^{-d/2})^{1-\kappa'}$ for arbitrarily small fixed $\kappa'>0$, by interpolation between $L^2$ and a sufficiently high uniformly bounded Sobolev norm, followed by ordinary Sobolev embedding on the fixed product. Here in both applications degrees start at one, so all scaled norms are bounded, even in the presence of higher logarithms. More generally this argument allows an extra fixed power of $|\log r_0|$ for a degree-zero logarithm. On this annulus expand to a fixed cutoff $N-\delta$ with $a(N-\delta)>2$. Extract the coefficients of $s^j(\log s)^i$ at that scale by finite-dimensional duality in $s$, with the other variables as parameters. The coefficient bounds with the requested angular derivatives are
$$
 C_N\big((\tau r_0^{-d/2})^{1-\kappa'}+r_0^{N-\delta}\big)
$$
up to logarithmic factors. Returning to $r$ for each $j<D$ costs at most $C r_0^{-D}$ and powers of the logarithm. For $0<r<r_0$, the terms with $j>D$ divided by $r^D$ cost at most $C_N r_0^{-D}$ times the same scale-coefficient bounds, since $(r/r_0)^{j-D}$ absorbs every log of this ratio. The final remainder costs $C_N r_0^{N-\delta-D}$. For $r\ge r_0$ use the same interpolation on each dyadic annulus and subtract the already controlled low terms, noting $r^{j-D}\le r_0^{j-D}$ for $j<D$ and using the individual coefficient cost $r_0^{-j}$ before division. The argument is unchanged for a fixed number of scaled derivatives. Choosing $a(D+d/2)<\kappa/4$, $\kappa'<\kappa/4$ and absorbing the fixed log factors proves (C5). Away from the seam ordinary interpolation suffices.

Apply (C5) at $D=2-\delta$ to $\gamma v^0$ and at $D=3-\delta$ to $\Im v^0$. The first has only a linear term below the cutoff, the second has only linear and quadratic terms, with no logarithms there. Thus for every $0<\kappa<1$,
$$
 t\in H^1_0(\Sigma),\quad \|t\|_{H^1}\le C_\kappa\tau^{1-\kappa},
 \qquad
 \Im b\text{ has all bounds of (R7) of size }C_\kappa\tau^{1-\kappa}.
 \tag{C6}
$$
For the latter, differentiate the local volume expansion with the true upper normal (one degree loss) and add the finite-order result for $v^a$. In the trace estimate, division by distance for an ordinary first derivative is harmless for the linear term and the remainder. These estimates do not assert very high smoothness of the full $t$. Since $\Im(b^t b)=2\Re b^t\Im b$, the undifferentiated error in the full product expansion below $D_0=2-\delta$ is bounded by $C_\kappa\tau^{1-\kappa}y^{D_0}$. This improvement is essential for (C1).

### Truncation, direction and gain

For small positive $\tau$ choose the first dyadic $n\ge\tau^{-2\kappa}$. Then (C2), (C6) and $\|t\|_2\asymp\tau$ give an index $l$ with
$$
 |m_{nl}|\ge c\tau/n.
$$
On the supports of both $L_{nl,i}$ the row $W_p$ for $p=5,6$ is exactly $\epsilon\zeta_p n^{-P} m_{nl}$. The only products contributing to $1+\alpha_p$ are the two in (R11). We have $b_0=o(1)$ uniformly, since $B$ is bounded with one angular derivative, and the proof after (R10) applies (or use (C5) for the linear trace coefficient). Thus $b_1=G+o(1)$ uniformly. Taking the two arc averages for each of the two phases, at least one of the four moments of the coefficient at $1+\alpha_p$ has absolute value at least
$$
 c\epsilon\sigma n^{-P}|m_{nl}|\ \ge\ c'\tau n^{-P-1}.
 \tag{C7}
$$
The uniform $o(1)$ errors here multiply the very same $n^{-P}m_{nl}$, since the supports are disjoint. This is why taking both readings for each individual test is useful.

Set $E_*=1+57/128$. For one successful pair $p,i$ form the real velocity on the **current** buried face
$$
 h=\pm\psi_{1+\alpha_p}(y/r)L_{nl,i}(\theta)/J_I(y,\theta),
$$
with the moment conditions for the six-power list below $D_0$ and the favorable sign. Then
$$
 \|h\|_{C^m}\le C_m r^{-m}n^{3(m+1)},\qquad
 -D\Phi_*[h]\ge r^{2+\alpha_p}
 \left(c'\tau n^{-P-1}-C_\kappa\tau^{1-\kappa} r^{D_0-E_*}\right).
 \tag{C8}
$$
There is no loss in the remainder from the angular density, whose $L^1$ norm is one. Take $r=\tau^\beta$ where
$$
 \beta>0,\qquad
 \beta(D_0-E_*)>(2P+3)\kappa>0 .
$$
The second term is then at most half the first for sufficiently small $\tau$. After normalization this gives
$$
 \sup_{\|h\|_{C^m}\le1}-D\Phi_*[h]\ \ge\
 c_m\tau^{1+\beta(m+1+E_*)+2\kappa(P+1+3(m+1))}.
 \tag{C9}
$$
Choose $\beta$ small and then $\kappa$ still smaller to make the extra exponent below $2\lambda$. On any remaining positive-error range bounded away from zero use the old ten moments and the uniform estimate (R9) with the enlarged list. The error is bounded above on the family. This proves (C1).

### A single direction per update and the remaining geometric issue

For any given compact smooth family we can use a common slow sequence of choices. For each positive integer $j$ choose $\beta,\kappa$ in (C8) small enough that before normalization the lower bound is at least $\tau^{1+1/j}$ and the norms for $0\le m\le j$ are at most $\tau^{-1/j}$ for all sufficiently small $\tau$. These statements follow by making each exponent loss strictly less than $1/j$ and then absorbing the finitely many constants. Choose nested thresholds decreasing to zero where these bounds hold, and use choice $j$ between successive thresholds. This gives a single direction at each such state with lower bound $\tau^{1+o(1)}$ and every fixed speed norm at most $\tau^{-o(1)}$ as $\tau\downarrow0$. The choice of operator has not changed. The directions can be transferred to any fixed reference graph chart with the uniform bounds described following (R13), and rescaled by $1/\max(1,\|h\|_{C^1})$ in that chart, retaining these assertions.

Here is a precise cost implication. Suppose current states are in such a family with a positive margin inside a safe chart as above. For a normalized reference increment put $u=-D\Phi_*[h]$. Uniformly $u\le C\tau$, since (R1) expresses $\Phi_*$ as a squared norm and the trace map of the solutions has bounded derivative from the reference $C^1$ norm by differentiation of the pulled-back inverse. Hence for small levels a segment of length parameter $t=c u$ with a fixed sufficiently small $c>0$ stays in the chart and satisfies
$$
 \tfrac12\Phi_*\le\Phi_*^{\rm new}\le\Phi_*-\tfrac12 c u^2 .
$$
Indeed the upper estimate follows from the same $L_2$ remainder, and the maximum loss is at most $(c+L_2c^2/2)C^2\Phi_*$. This is valid for the exact nonlinear solve after the motion.

In a dyadic level $x/2<\Phi_*\le x$ the gain per step is at least $x^{1+o(1)}$ up to fixed factors, and each step costs at most $x^{1/2-o(1)}$ in any fixed reference norm. Thus if the successive states continue to lie in the given family with margin, a level costs at most $x^{1/2-o(1)}$ in every fixed norm, including its last step, since the step count is at most $x^{-o(1)}$ up to fixed factors. Positive levels bounded away from zero use the finite step bounds with uniform margins. The small-level estimates are summable. A sequence with this control, tending to zero error inside the chart with positive limiting margin, gives a smooth graph flat to all orders at the edge by summability and the compact supports. Its extension $Y_w$ is smooth there by flatness and the formula for the shrinking support. The chart retains the diffeomorphism, topology and positive volume, while the variational inverse is continuous, so the physical conclusion at zero would apply.

The constants and thresholds above use higher smooth norms of the **current** solutions and geometries. In particular (C5) pays for a small loss in a low norm by first assuming bounds through a much higher order. The proof does not give a forward invariant family with these bounds, nor does it control the low-order travel from a prescribed finite starting error relative to a safe radius. It does not raise the conditional cost implication to the existence of a matching pair.
