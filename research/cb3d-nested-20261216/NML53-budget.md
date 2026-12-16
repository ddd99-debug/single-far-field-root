# NML53-4. Hyperbolic depth excludes the N412 common inverse-sinh model for unbounded multiplicity

In N412 the simultaneous exponential accuracy of any fixed finite list has a probability bounded below independently of its length. That assertion remains correct. We now show that it cannot have this property with a common linear disk depth ceiling. The proof also permits a ramified passage through a critical value of the sinh, if the inverse-sinh functions themselves are holomorphic.

Let $X$ be the disk input, with ordinary Brownian clock stopped earlier if necessary. Put $B=\log(1/(1-|X|^2))$. Suppose on the observed analytic continuation
\[
                 \sinh(W_j/2)=c_j T,\qquad 1\le j\le m,
                      \qquad T(X_0)=1 .                           \tag{1}
\]
Use the $c_j$ of N412, with distinct nonzero squares. Assume $B\le C n$, $|W_j'|\le e^{B+o(n)}$ until an earlier stop, where $'$ is differentiation with respect to $X$. The functions may be given by analytic continuation along a path with ordinary killing. All $o(n)$ bounds can depend on the fixed $m$, and are uniform through the stopped tests. Fixed values of the $c_j$ are allowed, as are earlier-measurable lists with $|c_j|,|c_j|^{-1},|c_j^2-c_l^2|^{-1}\le e^{o(n)}$ for $j\ne l$. Then for $m>2$,
\[
 \limsup_{n\to\infty}\Pr\left(\hbox{reach }|T|\le e^{-\gamma n}
                         \hbox{ before cutoff}\right)
                          \le \frac{2 C}{\gamma(m-2)}.              \tag{2}
\]
The same holds from a point in a fixed compact subset of $0<|T|<\infty$. In particular bounds on different derivative ceilings of size $e^{Cn}$ suffice, by using the corresponding $C$.

## 1. The curvature and its budget

For the nonconstant case put
\[
 U=\log\left|\frac{T'}{\prod_j\cosh(W_j/2)}\right|
                         +\frac{m-2}{2}\log(1+|T|^2).
\]
The quotient is holomorphic on the used charts. At any point at most one denominator factor vanishes and $T'=\cosh(W_j/2)W_j'/(2c_j)$ there and throughout the chart. Thus there is no negative atomic term in $\Delta U$. We have
\[
 U-\frac{m-2}{2}\log(1+|T|^2)\ \text{subharmonic},\qquad
                              U\le Cn+o(n).                         \tag{3}
\]
Indeed at $|T|\ge2\max_j |1/c_j|$ each hyperbolic cosine has size comparable to $|c_jT|$; the uncancelled factors in the denominator absorb the power of $|T|$ in (3), using the derivative formula for any $j$. In this estimate if $|T|<1$ on the indicated set, then $\log(1/|T|)=o(n)$ already. Everywhere else $|T|\le e^{o(n)}$, at most one of the quantities $|1+c_j^2T^2|$ can be smaller than $e^{-o(n)}$ with suitably chosen deterministic rates. This follows by separating their roots or subtracting the two equations when $|T|$ is bounded below subexponentially. Cancel a smallest factor.

We can begin the sampling with $U\ge-\epsilon n-o(n)$ while $1/2<|T|<2$, except on a negligible part of all inner successes. Indeed wait until $|T'|\ge e^{-\epsilon n}$ before the first exit from this region. Before that observed time, $T$ has expected squared displacement at most $C'e^{-2\epsilon n}$ in the maximal inequality, since the expected disk clock until exit is bounded. Thus the indicated exit without the test has negligible probability. At a tested point the upper bound on the product gives the desired lower bound on $U$. The constant $T$ case gives no inner success. For another compact starting set use a larger fixed annulus.

## 2. Required energy

From the observed derivative test until the first inner hit or a cutoff, stop first on compact charts. Write
\[
         E=\int\frac{2|T'|^2}{(1+|T|^2)^2}\,d[\Re X].
\]
This is the drift integral of $\log(1+|T|^2)$ in the Brownian clock. By (3) and the observed start we have
\[
               \frac{m-2}{2}\,{\bf E}E\le(C+\epsilon)n+o(n).
\]
The assertion follows by localization from the subharmonic drift inequality with the upper bound, or by rounding $\log|\cdot|$ from below with smooth subharmonic approximants on compact charts. On the same localization the function $\log(1+|T|^2)-\log|T|$ is nonnegative, starts bounded and has the identical drift $E$. It is at least $\gamma n$ on every inner success. Thus
\[
               \gamma n\,\Pr(\text{inner success})
                              \le O(1)+{\bf E}E .
\]
Use nonnegativity or monotone convergence of the accumulated drift to remove localizations. In particular the argument needs no lower bound on the probability of either exit beyond the genuine continuation. Send $\epsilon$ down to zero. This proves (2).

For the universal disk in N412 one may use the larger punctured annulus $e^{-(\gamma+1)n}<|T|<e^{(d+1)n}$ for uniformization. Each $\Re W_j$ is then bounded by $O_m(n)$ on the whole disk by (1), so its analytic derivative has the indicated bound by the interior harmonic gradient estimate. Alternatively use the entire punctured plane of that example: $\log |T|$ need not be globally bounded there, but for fixed $m>2$ one can use the compact-cover bound below. The depth ceiling is a test on the lifted paths, not an automatic property of conformal time change.

## 3. Direct bound on the universal punctured-plane model

For fixed distinct $c_j$ and $m>2$ it is possible to bound $U$ itself on the full disk without bounding the strip. This argument uses only the elementary maximum principle. Let
\[
 \rho(t)=\frac{(1+|t|^2)^{(m-2)/2}}
                   {\prod_j |1+c_j^2t^2|^{1/2}} .
\]
Away from its simple cone singularities this has positive logarithmic curvature density but the ratio $(\Delta\log\rho)/\rho^2$ decreases to zero at a singularity. For each of the finitely many distinct roots $r$ of $1+c_j^2t^2$ multiply $\rho$ by $\exp(\eta\chi_r(t)|t-r|)$ where $\chi_r$ is a smooth cutoff equal to one near $r$ and supported in a small disk disjoint from the other disks. Use a small positive constant $\eta$ after the cutoffs are fixed. The new metric $\rho_1$ is comparable to $\rho$ with fixed constants. Near a root the added logarithmic Laplacian is $\eta/|t-r|$, comparable to $\rho_1^2$. On the compact transition regions the original logarithmic Laplacian is strictly positive, so taking $\eta$ small gives
\[
                         \Delta\log\rho_1\ge c_m \rho_1^2
\]
for a positive constant $c_m$ there and away from the roots. At infinity this follows directly from $\rho_1\asymp |t|^{-2}$ and $\Delta\log\rho_1=2(m-2)/(1+|t|^2)^2$.

On the disk let $D(X)=\rho_1(T)|T'|$. It is smooth where positive, including at a critical lift of any marked value: $T-r$ is an even power times a holomorphic unit by (1), so the factor $|T-r|$ in the correction is smooth and the quotient cancellation in §1 applies. Hence $\Delta\log D\ge c_m D^2$ where positive by the chain rule and continuity. Compare with $D_R=2R/(\sqrt{c_m}(R^2-|X|^2))$ on $|X|<R<1$. A positive interior maximum of $\log(D/D_R)$ would have strictly positive Laplacian, since $\Delta\log D_R=c_m D_R^2$. The boundary and zeros give no such maximum. Let $R\uparrow1$ to get $U\le B+O_m(1)$. This proves (2) directly for the original disk uniformization, including the full punctured plane. The constant in this last metric comparison need not be uniform for varying marks.

This proof charges the number of **different critical values in one common parameter**. A list of unrelated holomorphic functions need not have such a parameter. It would be invalid to insert a product of denominators into (3) for those functions without proving the required divisibility.
