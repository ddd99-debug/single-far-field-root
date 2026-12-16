# NLS45-04. A trace comparison at unequal depths

This note and NLS45-05 concern the genuine finite low chain of N297 with endpoint poles $A,C$ and nonlattice endpoint displacement as in NCY43-19. Write $x=x_1,\ldots,x_m$ for the disk arguments and $a_i=\psi(x_i)$, $a=a_1$, $c=a_m$. Let
\[
          b_i=\max(1,\sup\log^+(1/t(x_i))),\quad b=b_1,\quad d=b_m
\]
with the suprema over the earlier path. Use the running real width $W$ of $A$ with zero included. Here $d$ denotes a depth, not the degree. **Assume** $b\le W^{K_0}$ eventually on the event being tested, for a fixed finite $K_0$. This restriction will be automatic downstream of any earlier nonlattice chain. In particular $d/\log W\to\infty$ by N321 and the equal logarithmic pole heights, whereas $d/W\to0$ by NDT44-07. Keep all the retained paths with the given terminal low angle tuple of NCY43-19. On the simultaneous diagram choose the operators $u_\pm$ of (2) there with the pole $A$ single over the first input by NCY43-17. To recall, for each choice of terminal pole $C$ put
\[
 D=(A-a)-(C-c),\quad
 T_{\sigma,p}=\operatorname{Tr}\left[
 D^p\left(A'+a'-C'-c'
            +\frac1{\sigma k}\left(\frac{A'-a'}{A-a}
                               -\frac{C'-c'}{C-c}\right)\right)\right],
 \quad u_\sigma=\log^+\max_{0\le p\le l}|T_{\sigma,p}|,
\]
where $l$ is the list degree, primes use $x$, and $\sigma=\pm1$. The trace is holomorphic on the buffered region, including ramifications. We do not require a single-valued low inverse at any step.

On an auxiliary product space choose $L_j$ independently uniformly in $[M^j,2M^j]$, with $M\ge32$ fixed. Write $T_j$ now for first $|\Re A|=L_j$, **not** for a race of both tags. Use $b_j^*=b(T_j)$, $d_j^*=d(T_j)$, $\sigma_j$ the winning sign, $n=j\log M$. This schedule observes the actual path without changing either incident wave. We claim almost surely eventually on the proposed event
\[
 \begin{split}
 u_{\sigma_j}(T_j)&\le b_j^*-\alpha d_{j-1}^*,\\
 u_{-\sigma_j}(T_j)&\ge b_j^*-K n                                  \tag{1}
 \end{split}
\]
for fixed $\alpha>0$, $K<\infty$ on countable localizations. The saving is on the **slower** depth, not a fixed percentage of the faster one. The loss in the opposite inequality is only on the log height scale.

## 1. Unilateral gates and signed budget

As in NDT44-04 §3, the terminal depths on all retained paths differ by $O(\log(2+b))=O(n)$ at these gates and at preceding ones. Indeed their common-end-angle path law disintegrated just by that angle is dominated by the two corresponding single-angle laws on the diagram, and the positive likelihood ratio and the Cayley cone estimates give this bound. No inverse atom is needed. All low depths are at least the respective terminal depth by expansion. The first depth $b$ differs from its current negative log depth by $O(n)$.

Up to $T_j$ the pole moduli of the whole list are at most $S^{1+o(1)}$, $S=M^j$, by the strip estimate for $A$ and the log ratios of NCY43-08. At $T_{j-1}$ the log prices of both exterior derivatives on the whole enlarged annulus up to $4 S^{1+\varepsilon}$, and of all low memories, are at most $h L_{j-1}+o(S)$, $h=k/2$. This uses the separate cutoff on *each* input in NDT44-02 §1, with budget from the first tag $A$: up to its own first low depth $K'n$ each pole has modulus $e^{o(n)}$ by N321. Use NCY43-05 on this part with $\varepsilon$ sufficiently small. Beyond the cutoff at the first vertex its own primitive at $A$ supplies the prescribed budget. Transfer that anchor through the bounded kernels of the finite low chain by NCY43-18 §1, then use the resulting final anchor to bound the exterior derivative beyond the final vertex's **own** cutoff. All of these estimates use the budgets $h L_{j-1}$ even if the terminal tag has a different earlier running maximum. At the final end its fixed primitive, not the moving pole, can be used to propagate its derivative estimate. This is the reverse of the order in NDT44-02 when $C$ was the tag.

From $T_{j-1}$ the remaining physical drifts and square roots of clocks in the entire list are bounded by $e^{-d_{j-1}^*/2}$ eventually by NCY43-18 and the preceding comparison. Up to $T_j$ impose $S^{1+\varepsilon}$ buffers and use $h L_j$ for both signed budgets. The derivative at the first end is controlled by integrating the mixed equation from the true moving high value as in NDT44-07. This controls the fixed first anchor, then the low memories and the endpoint anchor on every retained path, and finally the derivative at $c$ as above. Thus at $T_j$, simultaneously for all:
\[
 \begin{split}
 \sup |Z^0_{i,t}|,\ \sup\|\text{low memory}\|
          &\le \exp(h L_j-\beta d_{j-1}^*),\\
 \max|\text{low anchors}|&\le \exp(h L_j+O(n)) .                   \tag{2}
 \end{split}
\]
Here the derivative refers to the weighted cosine, both signs and both ends, on the buffered exterior tests. For explicit losses use caps with $\beta=1/8$ and a little slack on intermediate norms. At their first prospective violations every integrand is bounded by a fixed polynomial in $S$ times $e^{hL_j}$ since the first tag stays between its two real lines. The low square and drift estimates lose at most $S^K e^{-c d_{j-1}^*}$ as in NDT44-07, summable by $d_{j-1}^*/n\to\infty$ with a fixed large lower cutoff. Round the costs down to integer depths, and reveal each independent real gate in advance or round that budget up to a unit. Initial prices fit the caps since $d_{j-1}^*=o(S)$ and $L_j-L_{j-1}\ge S/2$. The exact signed transfer of NCY43-18 now applies from $A$ to every $C$ in the list. Each has signed real part $L_j+O(n)$ and
\[
 \left|\frac{A-a}{(-1)^{m-1}(C-c)}
               e^{\sigma_j k(A+a-C-c)}-1\right|
                        \le e^{-\beta' d_{j-1}^*}.                  \tag{3}
\]
The subexponential sine corrections are included. Nonlattice displacement gives $\min |D|\ge c_0>0$ at these contacts, by the argument following (7) of NCY43-19.

## 2. The trace estimate in the first coordinate

Use the first normalized disk coordinate $z=(x'-x)/t(x)$ at a current center $x$; the notation $x'$ inside this definition denotes the variable input. Formula (3) persists on the proper lift of $|z|\le r$, $r=e^{-\epsilon_1 d_{j-1}^*}$ for sufficiently small fixed $\epsilon_1>0$, with a smaller $\beta'$. Here is the adjustment to NCY43-19 §4. The low positions lie on fixed multiple-depth disks of their respective centers by the finite cluster comparisons there. Physical low displacement and the corresponding selected path lengths are at most $\exp(-d_{j-1}^*/2)$ for large $j$: at a center of its **own** depth $B$ the disk estimate is $e^{-B+O(B^{3/4}+n)}$ by the cone and the running-depth estimate, and $B\ge d_{j-1}^*-O(n)$. One does not charge the $3/4$ power of the first depth to the last one. For the path lengths use the dyadic energy estimate of NCY43-19 §4 on $|z|\le4r$: a connected cluster on radius $s$ has diameter bounded by the preceding physical estimate times $O(s^\eta)$ by the finite Blaschke comparison, with fixed $\eta>0$. Subtract a center constant and integrate the squared derivatives on dyadic annuli to obtain a choice of ray and intermediate circle with the same length bound up to fixed factors, taking the finite sum. The high positions vary by at most $S^{K}r^\eta=o(1)$. Continue (2) on these paths using the exact mixed derivative and memory differential with the given small length. The resulting estimates still have an exponential saving on $d_{j-1}^*$, because all remaining costs are polynomial in $S$. The actual signed comparisons therefore hold on the chosen circle, and inside by the maximum principle. Take the small logarithm there as in NCY43-19. The traced differential in $z$ is bounded by $e^{-\alpha_0 d_{j-1}^*}$, including the derivative of the multiplying power of $D$ by the bounded high lengths on the circle. The factor $r^{-1}$ in Cauchy is absorbed by taking $\epsilon_1$ small. This proves the first bound of (1) upon undoing the first normalization.

## 3. Only a polynomial loss for the tagged derivative

At these gates one has eventually
\[
                         |dA/dz|\ge e^{-K_1 n} .                    \tag{4}
\]
We give a proof using the single high branch. Use the online normalized input disks of NCY43-07 §2, chosen independent of the random gate, up to first depth $S^{K_0+2}$. There are at most $S^{K_2}$ disks for a fixed $K_2$ eventually, by the polynomial count in the Cayley subdivision. The centers can be chosen successively until the given depth cutoff with no reference to the particular threshold. Make recentering distances sufficiently small fixed fractions of depth. At every qualifying contact the high output is separated from the others, whose moduli remain bounded in the physical plane. The current online disk thus has a slightly larger buffered disk carrying a single holomorphic high argument with bound $e^{C n}$: apply the fixed finite Blaschke comparison and Harnack to the positive full sum of heights, as in NDT44-02 §2. Changing the normalizations costs only a bounded factor. Keep all online disks satisfying these buffered properties with a fixed upper constant. Their selection does not use the chosen level.

On each such disk a Taylor polynomial $P$ of degree $O(n)$ approximates the tag and its derivative to $e^{-2K_1 n}$ on an intermediate disk after fixing $K_1$. The real levels attained in its inner disk where the normalized derivative is $<e^{-K_1 n}$ lie within $e^{-2K_1 n}$ of the real image by $P$ of $|P'|\le 2e^{-K_1 n}$ there. This latter image has length $O(n^C e^{-K_1 n})$ in at most $O(n^C)$ intervals. For a direct justification use the open sublevel with threshold between $2e^{-K_1 n}$ and $3e^{-K_1 n}$ and an intermediate circular boundary. Choose a regular threshold for the polynomial derivative and for its restriction to the circle, or shift the circle slightly. The boundary components are circular arcs and regular arcs of the real algebraic level of degree $O(n)$. Their total length inside the fixed disk is $O(n)$ by counting intersections with horizontal and vertical lines and integrating absolute coordinate variation. Their number is at most polynomial: each closed sublevel component strictly inside contains a derivative zero by the minimum principle, there are no interior superlevel holes by the maximum principle, and endpoints on the circle are counted by the trigonometric polynomial there. Constants and a derivative of constant modulus are immediate separately. The real image of the sublevel is covered by the real images of those arcs: for a nonconstant $P$ a level of $\Re P$ through an interior point exits the sublevel or reaches its circular boundary, since no compact component of a harmonic level can be wholly inside (equivalently use the finitely branched inverse along an imaginary line of $P$). On the arcs the derivative is at most $3e^{-K_1 n}$. This proves the count and length bound including thickening. Condition on the complete paths, using only the disks just listed. The uniform level $L_j$ avoids all these exceptional intervals for both signs eventually by summability once $K_1>K_2+5$. This proves (4) without assuming normal inverse disks in the tag.

Finally apply (9) of NCY43-19 with derivative in $z$. The first low derivative and all traced low terms are $\le e^{-d_{j-1}^*/2}$ up to harmless polynomial factors by §2 on a fixed normalized disk. The Newton power-sum bound there, with $\max |D|\ge c_0$, and (4) show that one signed traced differential has modulus at least $e^{-K_3 n}$. Since the winning one is exponentially small in $d_{j-1}^*\gg n$, the opposite one has this lower bound. The original coordinate adds $b_j^*+O(n)$ in log. This proves (1).