# NPR47-06. Recovering the derivative at orders four through six by a loop of actual tests

Use the remaining collinear cases of NPR47-05 with $m=4,5,6$, the chosen member and its actual finite supporting diagram. Then almost surely along that motion
\[
       |R_m|\le e^{C D(N)},\qquad
           R_m\,dc=\sum_{i=0}^{b} b_i\,da_i,\qquad
           |b_i|\le e^{C D(N)} .                                   \tag{1}
\]
Only the earlier lows of that *single* chosen member occur on the right. Its supporting second history supplies the estimates but is not an additional velocity in (1). The proof needs a cubic cancellation of the change of direction. A Cauchy estimate on arbitrary bounded profiles would cost powers of $1/S$ instead.

Write $l=m-1$ and $j_0=\max(2,m-3)$. We have by NPR47-05 on relative projected disks, and hence at every terminal point of the path,
\[
                     |G^{(j)}|\le S^{-(j-j_0)_+}e^{C D(N)}
                              \quad (1\le j\le l).                  \tag{2}
\]
Throughout this proof a bound $O_*(S^d)$ means at most $S^d e^{C D(N)}$ with enlarged fixed constants, allowing a fixed finite number of additions, products or estimates. Work on buffered charts. $\lambda$ and $G'$ are regular state evaluations, and the true equations include $dA=\lambda dc$.

## 1. The scalar graph and the potentially large terms

The marked profile in the ordinary test variable can be written locally as the graph of its second entry over the first. Let $h_j$ be the $j$th derivative of that graph at the point in question. In particular
\[
                  h_1=p^2/p^1,\qquad
                  h_2=\det(p,p_2)/(p^1)^3 .
\]
All these are bounded analytic functions of the marked profile jets on the buffered chart. In the derivative of order $l$ of the scalar residual the highest terms are
\[
          P_l^2-h_1P_l^1-l h_2 P_1^1 P_{l-1}^1
                             +\mathcal B_l ,                       \tag{3}
\]
where $\mathcal B_l$ uses $P_1,\ldots,P_{l-2}$ and the marked graph derivatives. Here $l\ge3$. This is repeated scalar differentiation; among terms with a factor of order $l-1$ only its product with a first derivative occurs.

At the actual centers, $P_j=O_*(1)$ through $l-2$ by (2), $P_{l-1}=O_*(S^{-1})$, and $P_l=O_*(S^{-2})$. Also
\[
                   P_{l-1}^2-h_1P_{l-1}^1=O_*(1)                   \tag{4}
\]
because $R_{l-1}=0$ and the lower terms through $l-2$ are bounded as stated. The same bound holds with $G^{(l-1)}$ in place of $P_{l-1}$ by NPR47-04 (2).

For the velocity identity in (1) use (5) in NPR47-04. At fixed $A$ the $a$ derivatives of $h_1$ and $h_2$ vanish at a zero by (6) there, since the derivatives of $p,p_2$ are $0,Vp$ respectively. At fixed $c$ the $u$ derivative of $P_1$ vanishes as well. Therefore opposite variation in the second high term of (3) costs only $O_*(1)$ per unit differential by (6) of NPR47-04. The opposite variation in the top pair of (3) uses (4) for the sole possible high term $V(P_{l-1}^2-h_1P_{l-1}^1)$. All lower terms are already controlled. Since $dA-\lambda dc=0$, the stated bounds on the coefficients in (1) follow.

## 2. An ordinary loop and a comparison with frozen data

At a late ordinary start freeze $u,a$ and their memories at the initial values. Use the same intrinsic $c$-chart for the last test as in N376 (3). In all first-slot derivatives with respect to $t$, use the frozen base, writing hats over the resulting $P_j$. Let $\widehat A(t)$ be the implicit marked test on this frozen base, chosen by the first entry, and $\widehat h_j$ its graph derivatives. Initially $\widehat A=A$ and the jets coincide. These objects are holomorphic for the independent variable $t=\psi(Y')$ on a fixed small relative $Y$ disk about the start. In fact (2) in that disk bounds the physical derivative of $G$ by $O_*(1)$, and the physical image diameter is $O_*(S)$ by Koebe. Thus the intrinsic anchor and the actual terminal-slot evaluations stay within the inverse chart by integration along these short segments, retaining a fixed buffer. Use a small fixed disk fraction and the first inverse pivot. These assertions hold at all late starts along the designated event.

Run the simultaneous ordinary motion up to exit of this disk or the actual chart/lifetime stops. At the starts considered below there is a fixed positive conditional chance of a $Y$ loop enclosing a smaller concentric disk before disk exit, on which the following estimates hold at all its points:
\[
 \begin{split}
         &|\widehat h_1-h_1|=O_*(S^3),\qquad
           |\widehat h_2-h_2|+|\widehat P_1-P_1|=O_*(S^2),\\
         &|\widehat h_j-h_j|=O_*(S)\quad(3\le j\le l),\qquad
                |\widehat P_j-P_j|=O_*(S)\quad(2\le j\le l-1),\\
         &|(\widehat P_l-P_l)^2-h_1(\widehat P_l-P_l)^1|=O_*(S).
                                                                         \tag{5}
 \end{split}
\]
We give the stochastic and cancellation details.

First take the actual state with the two marked histories and the added $\widehat A$ and frozen memory parameters. The initial profile evaluations at the common argument $c$ on both bases use the *same* movable intrinsic data. All regular states, including the added $\widehat A$, have analytic bounded velocity formulas in the finite low differentials; for the added variable differentiate the scalar inverse, using the regular state representation of $G'$ on the actual motion. At the start
\[
                  d\widehat A=\frac{\widehat P_1^1}{\widehat p^1} dc
                                  =\lambda dc=dA .
\]
For the difference $\widehat P_1-P_1$, the intrinsic $G'$ cancels, so its value is a regular state test. Its initial differential along the true motion is zero: changing the opposite $u$ in $P_1$ contributes the mixed derivative at the true zero. More explicitly, the coefficients of the intrinsic $dc$ variations cancel at the start, and the opposite-slot coefficient is zero by (6) of NPR47-04. This also follows by differentiating the independent memory formula; the derivative at fixed first argument of the intrinsic anchor is supplied by $G'\,dc$. For $\widehat h_2-h_2$ the first differential vanishes by the $a$ derivative calculation of §1 and $d\widehat A=dA$ at the start. All of these first differential cancellations are identities modulo the actual equations; for the latter two one can explicitly substitute the vanishing mixed derivatives at the current zeros and use the displayed $dc$ rule. The differences then have bounded analytic differential coefficients vanishing at the initial coincidence.

In the combined clock of the finitely many lows stop at $S^2 e^{C_0D(N)}$, using a fixed large $C_0$. The usual stopped isometry and maximum estimate for the bounded analytic state give $O_*(S)$ sup increments except with arbitrarily small conditional probability for large $N$. For a difference starting at zero with zero initial differential coefficients as above, stop also at those first sup thresholds. The bounded Lipschitz coefficients now cost at most $O_*(S)$, so the difference has sup $O_*(S^2)$ by the same isometry, again outside arbitrarily small conditional probability. One chooses the successive exponential constants strictly larger than needed for the second moments. There is no Itô drift by holomorphy on the actual simultaneous motion. These estimates apply also in the buffered evaluation Hilbert spaces as in N365. In particular $\widehat P_1-P_1$ and $\widehat h_2-h_2$ have the second-order bound. Finally on the entire motion
\[
        d(\widehat h_1-h_1)
           =(\widehat h_2\widehat P_1^1-h_2P_1^1)\,dc .
\]
Indeed the marked slope has zero opposite partial at each true zero, and $dA=\lambda dc$, while on the frozen test one differentiates only the scalar graph. A third use of the isometry gives the cubic bound in (5). This third power is essential at $l=5$.

The other $h_j$ increments are first-order bounds. For the $\widehat P_j-P_j$ differences use (2) of NPR47-04: the intrinsic $G^{(j)}$ cancels, and each scalar coefficient difference or regular remainder difference costs $O_*(S)$. For $j\le l-1$ all the remaining intrinsic jets are through order $l-2$ and are $O_*(1)$. For the last line of (5) the only larger intrinsic term is the common $G^{(l-1)}$, multiplied by a *scalar* coefficient difference of size $O_*(S)$ and paired with the row of (4). This proves the claimed estimates.

## 3. Conditional use and the derivative bound

For clarity, use countable ordinary restarts and fix an event of simultaneous termination in the indicated buffers on which (2) and the support clock estimates hold with fixed constants throughout the late tail. The latter follow from (2) of NPR47-02 since all support depths are at most $S$ at each late start. Use a fixed threshold for starting the tail and increase $C_0$ above the resulting clock bound. At rational times sufficiently near termination on this event its conditional probability in the restarted Brownian filtration tends to one. The stopped history is determined at the terminal time, and localization and conditioning can be done on the usual continuous Brownian filtration on ordinary charts. After any earlier stops the projected disk motion may be completed.

From the current $Y$ point ordinary motion has a fixed positive chance, independent of the scale, to enclose a concentric disk of radius a fixed fraction of $S$ before leaving the chosen relative disk. This is the annular loop estimate in N374, for example via a transverse crossing and one buffered turn. On the designated event no loss before such a loop inside the disk is possible on that future, since the projections there run to joint circle death. There is no claim that an independent trial without this conditioning always avoids early loss. The small conditional exceptions in §2, chosen below a quarter of the loop probability, and the complementary event of conditional probability tending to zero imply the asserted positive chance of (5) on an actual loop. The argument is used at rational times on the final portion, then extended to all times by continuity (enlarging constants). All such statements use intrinsic or ordinary current data as the initial condition, never a frozen future endpoint in a stochastic integral.

Since the actual $R_l$ vanishes, formula (3) and (5) give $|\widehat R_l|\le O_*(S)$ on the loop. In detail the cubic change multiplies at worst $O_*(S^{-2})$ in the leading term and the quadratic changes multiply at worst $O_*(S^{-1})$ in the next term. The lower polynomial terms cost $O_*(S)$. The holomorphic frozen function $\widehat R_l$ was determined **at the start** on the whole disk. Hence the maximum principle and Cauchy on the enclosed disk give an angular derivative bounded by $O_*(1)$ at the start. Its physical derivative is exactly $R_m$ at that point. The change of variable costs at most $e^{C D(N)}$ by (2) of NPR47-02 and the derivative comparison there. This proves (1).

This loop argument is conditional only in the ordinary almost-sure sense set out in §3. It supplies an intrinsic estimate on the current test, not a continuation of the inverse projection as a graph over the enclosed disk.
