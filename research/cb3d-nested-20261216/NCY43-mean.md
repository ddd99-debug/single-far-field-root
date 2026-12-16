# NCY43-15. The width-minus-depth process at alternating contacts

Use NCY43-14. Let $X_j=\log(W_{j+1}/W_j)$, $Y_j=\log(b_{j+1}/b_j)$ on completed switches. At a failed switch put both increments zero and go to the cemetery state. All conditional probabilities below refer to the reference tagged law at the start of a switch, **before** the current independent randomizations, and conditional expectation is denoted by $\mathbb E_j$. Let $I_j=0$ when the current contact has the fixed separation of (7) there and
\[
             u_{\rm next}(T_j)\ge (1-e^{-L_j/2}) b_j ,
\]
where the sign tested is the opposite sign at the next target. Otherwise put $I_j=1$. Use $I=0$ at the cemetery. On $E$ all sufficiently late starts have (1), (2) of NCY43-14, and the fixed buffered chart properties. Statements with deterministic constants below use these observable initial ranges at large $j$; the constants in $O(\log n)$ can be taken fixed from the strip proof, for instance by first imposing eventual polynomial bounds with slightly enlarged exponents. We write $p_j\ge0$ for finite sums of conditional losses summable on $E$ by NCY43-14. Such $p_j$ are adapted and may increase by adding further summable conditional losses.

With $L=L_j,n=n_j$ put
\[
       Z_j=X_j-\min(Y_j,L)+2(I_{j+1}-I_j),\qquad
       D_j=d_j+2 I_j .
\]
Then $D_{j+1}\le D_j+Z_j$ on surviving paths. Almost surely on $E$ eventually
\[
 \begin{split}
 \mathbb E_j Z_j&\le -\tfrac12 I_j+C(e^{-L/4}+(\log n)^2/n)+(1+L)p_j,    \tag{1}\\
 \mathbb E_j Z_j^2&\le C(1+(\log n)^2),                            \tag{2}\\
                  n_j&\asymp j .
 \end{split}
\]
In particular the margin in (1) is small even when there is no signed information at the preceding switch. We give the details since a uniform first-order asymptotic for mean log growth alone would allow the critical regime of NCY43-13.

## 1. Width and ordinary probabilities

The upper bound on $\mathbb E_j X_j$ is
\[
                      1+C(e^{-4L}+(\log n)/n)
\]
and the second moment is uniformly bounded. Use the interval formula in §1 of NCY43-13. The same tail integration works here with initial log modulus $n+O(\log n)$ by (2) of NCY43-14, and $\theta\in[e^{-4L},2e^{-4L}]$. Earlier killing only lowers the extension probability. The second moment bound gives (2) since $L\le3\log n$.

Here and in the next note the following cutoffs may be used. Stop when the tagged modulus exceeds $W_j n^{20}$, or the tag height drops below $n/2$. Before the planned opposite real line the first event has probability $O(n^{-5})$ in both laws: for ordinary motion from the initial tag, travel to this radius before a line at distance $O(W_j)$ costs $O(n^{-20})$ by the half-disk estimate centered at the near point on the line, since the initial modulus is $\le W_j n^{10}$ eventually by the strip argument. At that radius the density ratio is bounded. The second event costs $O(\log n/n)$ by harmonic stopping of $g(Q)$ between the indicated barriers; again the density ratio is bounded up to these stops. The test $|q_i|\le W_j n^{20}$ for the *other* labels may be imposed up to the next switch also, with a small adjustment of the powers if necessary. Here is the verification of the pathwise loss. The same width extension argument at the start of the switch gives $X_j\le 8\log n$ eventually on $E$, by the deterministic band argument of NCY43-14. The real coordinates of every label up to width $e^{m+1}$ are $O(e^{m+1})$ by NCY43-13. Under its own tagged law a label cannot reach radius $e^{m+1}m^3$ before exiting this fixed-multiple strip for arbitrarily large $m$, by the summable strip barrier. Apply this implication on $E$ for every label. Thus $W_j n^{20}$ suffices and violations by the other labels have summable predicted losses there. The same applies to the eventual separated high versus bounded groups or a fixed buffered upper collar condition. In these assertions one may count as a loss any killing of the chart before the scheduled switch, since the terminal event has all these switches.

For any stopped test up to these cutoffs, ordinary probability of an event and its tagged probability differ by at most $C\log n/n$. In fact on every compact stopping test with $g(Q)\le n+C\log n$ the upper density is $1+C\log n/n$. If both laws have full mass including all stopped states, this one-sided bound also controls the reverse difference by complements. Use compact stops inside the low collar with a finite depth bound to ensure this. If in estimating width probabilities no depth cutoff is imposed, one may either exhaust or count earlier killing. The tagged failure to reach any finite real test before the chart dies has summable prediction on $E$ when the test precedes the next contact on the actual surviving paths. More explicitly impose the radial cutoffs, use ordinary motion in the tagged projection up to its lifetime, and complete it after earlier killing. Every fixed compact test of the lifted process has the density bound, so the mass identity holds also up to the radial cutoffs or its earlier death by bounded convergence (the bounded stopped harmonic density has a limit). Therefore a loss with small tagged probability costs no more than that loss plus $O(\log n/n)$ in ordinary probability. This use of projection does not glue physical fields.

For a lower width bound, ordinary real Brownian motion has probability bounded below by a fixed positive constant of extending the current side to give width at least $2W_j$ before hitting the opposite line. The preceding comparison loses $O(\log n/n)+p_j$ for the buffers, termination and change of density. On surviving paths the width at the next contact is then at least $2W_j$. Thus along $E$, $\mathbb E_j X_j$ is bounded below by a positive constant eventually. Since $n_j\to\infty$, the bounded second moments on observable starting bounds and the martingale difference strong law give $n_j\asymp j$. For this pathwise use one can set the increments to zero in the martingale calculation whenever the observable starting bounds fail; they hold eventually on $E$.

## 2. Depth tail from a current differential

Suppose $I_j=0$. From the start of the switch test $u_{\rm next}$ at the next opposite real contact or earlier depth cutoff $b_{\rm current}=r b_j$ for any $1<r\le e^L$. Use the other cutoffs above and the finite depth cutoff, with the first attainment of the running bound. The ordinary subharmonic upper bound (4) of NCY43-14 gives $r b_j+C n$ throughout. At the scheduled opposite contact reached before the depth cutoff the upper bound is $e^{-2L} b_j$ except for the adverse test of (6) there or an eventually absent violation of (7). One may classify the stop as a success just by this observable upper bound and the attained line; no prediction of a terminal value is required. The constant in (7) is absorbed since $L\to\infty$ on $E$. Consequently ordinary subharmonic comparison gives
\[
 p_{\rm fail}\ge
          \frac{1-e^{-L/2}-e^{-2L}}{r+C n/b_j}.
\]
All tests are bounded in the indicated compact region, including at internal ramification. Transfer the failure probability to tagged law with the preceding comparison. If the failure is not followed by $Y_j\ge\log r$ on a completed switch, it is due to one of the buffers, killing, an adverse choice of level or an upper differential failure. One must count earlier killing also if the depth cutoff has already been attained. The adverse choice costs at most $e^{-2L}$ by (6) of NCY43-14. All the eventually absent tests may be chosen the same for all $r$ because the announced upper estimate applies at the full scheduled contact whenever $Y_j\le L$. We have thus proved the conditional tail lower bound
\[
 \Pr_j\{Y_j\ge\log r\}
   \ge \frac{1-e^{-L/2}-e^{-2L}}{r+C n/b_j}
                     -C(e^{-2L}+\log n/n)-p_j^0,\quad 1<r\le e^L,   \tag{3}
\]
where $\sum p_j^0<\infty$ on $E$. In integrating (3), simply multiplying $p_j^0$ by the growing $L$ would not in general be summable. The next paragraph handles this.

For $0<p<1/2$ the integral over $s>0$ of $\min(p,e^{-s})$ is at most $p(1+\log(1/p))$. Hence over $1<r<e^L$ with measure $dr/r$, the loss due to $p_j^0$ is at most
\[
        C\min(L p_j^0,p_j^0(1+\log^+(1/p_j^0))).
\]
There is a simpler sufficient accounting using the universal bound $L\le 3\log n$: keep $(1+\log n)p_j^0$ as a predictable error instead of assuming it is summable. In the final logarithmic argument it will be divided by $D_j\ge d_j\ge32 L$ for large $j$, which absorbs the factor $L$. We therefore record the form of (1) used below,
\[
 \boxed{\quad
 \mathbb E_j Z_j\le -\tfrac12 I_j
                   +C(e^{-L/4}+(\log n)^2/n)+(1+L)p_j ,
                   \qquad \sum_j p_j<\infty\ \text{on }E .
          \quad}                                                     \tag{4}
\]
There is no unweighted summability claim for the product.

## 3. Payment for the next missing lower test

If $Y_j\le L$ and $X_j\le L$, then $L_{j+1}\le2L$ for large starts in the stated ranges: when the first defining term for $L$ is active use $d_{j+1}\le d_j+L$; when the second is active use $n_{j+1}\le n_j+L$. Thus the lower estimate in (7) of NCY43-14 implies $I_{j+1}=0$ except for (6) there or an eventually absent violation. For $X_j>L$ the interval tail bound costs $O(e^{-L/2})$ by the same integration bounds as in §1. Therefore
\[
 \Pr_j\{I_{j+1}=1,\ Y_j<L\}\le C e^{-L/2}+p_j^1,
 \qquad \sum p_j^1<\infty\ \text{on }E .
\]
One can consequently replace $\min(Y_j,L)-2I_{j+1}$ from below in conditional mean by $\min(Y_j,L-2)-C e^{-L/2}-2p_j^1$ for $L>2$. When $I_j=0$, integrate (3) to $e^{L-2}$, use $b_j=e^{(1+o(1))n}$ and combine with §1 to obtain (4). When $I_j=1$, the upper width bound and the same payment rule already give $-1+o(1)+2p_j^1$ since the term $-2I_j$ is present. This proves (4) in all cases.