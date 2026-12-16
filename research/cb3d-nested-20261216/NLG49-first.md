# NLG49-4. A first-moment equivalence between the actual short pressure and ordinary survivors

Keep NLG49-3, with the finite expanding alternative of the genuine one-sheet continuum. The following are equivalent, for every finite active degree.

* $\int_M |b(\xi)|^{-1}d\ell(\xi)<\infty$, using the actual survivor from NLG49-1.
* On a full marginal disk Brownian motion up to its own circle exit, from an ordinary fixed start,
\[
               {\bf E}\sup_{\rm trajectory} f(\psi(X))<\infty .    \tag{1}
\]
Here $f=\max_i a_i$ uses the logarithms of both genuine short tests of N287. Finiteness is independent of the start.

In particular in the first case the positive logarithmic parts of all the short profiles have a uniformly integrable harmonic majorant near the outer circle. This is a Smirnov-class estimate on their actual determinations, a stronger bound than the pointwise polynomial pressure. The converse uses the genuine pure longitudinal plane at a high line.

## 1. Uniform integrability on the joint motion

Assume the first survivor moment finite and set $D(\xi)=\exp(1_M t(b))$. This function is integrable. The harmonic height sum $U(X)=\sum_j t(Y_j(X))$ has only the ordinary outer density by NLG49-1. Hence $U\le P_X[1_M t(b)]+C$ on a smaller collar, bounding the inner-circle correction there. Jensen gives $|Y|^{-1}\le C P_X D$ for each active output. By symmetry and compactness of the remaining positive superlevel of $m$, on the whole true motion
\[
                   |X|^{-1}+|Y|^{-1}\le C(1+P_X D+P_Y D).
\]
The right-hand terms are uniformly integrable martingales by ordinary marginal completion. Thus the left side is of class D at all stops. For either slot $W=X,Y$ the subharmonic half power $|W|^{-1/2}$ gives a nonnegative submartingale of class D by localization. Its terminal square is integrable. Doob's squared maximal inequality therefore gives
\[
               {\bf E}\sup_{\rm paired}(|X|^{-1}+|Y|^{-1})<\infty. \tag{2}
\]
A first absolute moment of a general martingale alone would not suffice. The estimates are uniform from compact sets of ordinary starts and apply up to any collar return. By (2) and NLG49-3 one has $\sum_n\Pr(E_n)<\infty$ for each fixed $0<\varepsilon<1/2$ and each ordinary active start.

## 2. Summing short histories before the actual death

Let $p_u(z)$ be the probability of reaching short maximum $u$ before marginal disk exit. These functions are nonincreasing in $u$ and harmonic on each fixed compact disk region for large $u$ by NLG49-3 (3), including at the pole with the short test extended by zero. Suppose $A_L=\sum_{n=1}^L p_n(0)\to\infty$. The normalized sums $A_L^{-1}\sum_{n=1}^L p_n$ converge on a subsequence locally uniformly to a positive harmonic function $H=P\mu$ on the disk with $H(0)=1$. Indeed discard the finitely many terms meeting a given compact set at cost $o(1)$ there, then use Harnack and diagonal selection. There is no pole term since the tests are short only. Pointwise on the same subsequence the lower limit of $A_L^{-1}\sum_{n\le L}p_{(1-\varepsilon)n}$ is at least $H$, and its upper limit at most $H/(1-\varepsilon)$ by comparison with the integral of the decreasing function over $[0,L]$.

From any ordinary active lift use NLG49-3's collar exit $\tau$, writing $I$ for return at the inner circle. The probability of an $X$ hit before $\tau$ is at least $p_n(X)-{\bf E}[1_I p_n(X_\tau)]$. By NLG49-3 it costs at most $\Pr(E_n)$ plus the probability that $Y$ hits $(1-\varepsilon)n$ strictly before $\tau$. For the latter the contribution **after** the stop must be removed. The bound is
\[
 p_{(1-\varepsilon)n}(Y)
 -{\bf E}\big[1_{\{|Y_\tau|<1\}}\,
        1_{\{\text{no earlier $Y$ hit}\}}\,
                          p_{(1-\varepsilon)n}(Y_\tau)\big].
\]
At an interior stop with no earlier hit, a threshold attained exactly then counts as an immediate hit by the completion. On the interior event the previous $Y$ motion stays in a compact disk subset through its endpoint, so the indicator of no earlier hit is eventually one along each such trajectory.

Sum over $n\le L$, divide by $A_L$, use Fatou on the subtraction and compact convergence at the inner circle. Send $\varepsilon$ to zero. This gives
\[
 H(X)-{\bf E}[1_I H(X_\tau)]
       \ \le\ H(Y)-{\bf E}[1_{\{|Y_\tau|<1\}} H(Y_\tau)] .          \tag{3}
\]
Only ordinary marginal continuation has been used to compare probabilities.

Apply N293 §§3–4 with this $H$ and pole coefficient zero. Specifically (3) dominates the $P_\xi\circ X$ path mixture from $\mu$ reaching the outer edge by the $P_\eta\circ Y$ path mixture reaching the circle, after removal of interior ends. Thus almost every conditioned outer input has every active output on the circle. Let $K_\xi$ be the uniform $1/d$ transition on those conditioned outputs. It has mass one. For the analytic stationary density $w$ of N283, N293 (4) gives
\[
 (w\mu)K\le(w-k_o)\mu,\qquad
 k_o(\eta)=\int_M {w(\xi)\over d} P_\eta(b(\xi))\,d\ell(\xi).
\]
The proof there uses the contour bound for the trace of Poisson kernels, ordinary stop subtraction and precisely path domination (3), without any other condition on the construction of $H$. It does not evaluate the ordinary angular profiles on a singular input measure. Here $k_o$ has strictly positive lower bound by N291, restricting to a positive-length ordinary set with outputs in a compact disk and using $w>0$ a.e. Integrating contradicts the mass-one property. Hence $A_\infty<\infty$, proving (1) by the layer formula, with compact Harnack comparisons of starts.

In particular on the full marginal motion the short positive logarithms at first concentric-circle hits from the pole are dominated up to a constant by an integrable trajectory maximum. Their angular profiles are uniformly integrable under length. Subharmonic comparison on smaller annuli and weak compactness in $L^1$ give a harmonic majorant with absolutely continuous outer measure. The same maximum covers both radial determinations.

## 3. The converse from the exact growing plane

Assume (1). Launch all $d$ active lifts from one fixed ordinary intermediate point of the collar. Fix one lift until $\tau$. We first show that the running maximum of $|\Im y|$ has finite expectation. Stop at first contact with $|\Im y|=n$ before $\tau$. The probability of reaching $|y|>n^{1+\delta}$ before that line has summable bound for any fixed $\delta>0$, by completing its ordinary planar clock to exit the strip and using successive longitudinal blocks of width comparable to $n$.

Suppose that up to this contact the $x$ short maximum stayed below $\eta n$, with $\eta>0$ fixed small. Then $x$ lies in $\Omega_{\eta n}$ since there was no hit and the initial point is exterior. A radial physical leg of this domain to $x$ from modulus 2 has length at most $n^{3/4}$ off a summable event. Indeed complete the stopped $x$ disk parameter to its boundary as in NLG49-3 §2. The angular density is bounded from the fixed ordinary start, and the conditional chance of an angle within the stopped depth is bounded below. Comparison to the completed radius by distortion and the area bound on the outer collar give uniformly bounded squared length in expectation. Earlier radii of the physical leg are bounded away from zero by the small fixed physical range of the $x$ collar and the uniform lower capacity. Markov gives an exceptional bound $O(n^{-3/2})$.

Use the actual weighted scattered term $G_i(x,y)$ of N287 on both turns. On the first leg with fixed exterior opposite anchor, the log modulus costs at most $\eta n+O(1)$. Along the initial remote first coordinate the log modulus on the $y$ leg costs $O(1+\sqrt{|y|}+\log(2+|y|))$ by N287. Choose the opposite test at modulus 1 with uniform clearance from the $x$ leg. Indeed by the small fixed spatial normalization and the expansion at the pole, the portion of the radial leg of physical modulus at least $1/2$ lies in a fixed small angular sector. Choose the opposite ray, go to modulus 4, then to $y$ in the exterior of that circle, allowing a further turn. This gives a bounded multiplier on the rectangle and genuine starting values for either determination.

The ordered integral series with a factorial for each variable as in N353 gives
\[
 \log(2+|G_i(x,y)|)\le
   \eta n+ O(1+n^{(1+\delta)/2}+n^{(3/4+1+\delta)/2}+\log n)
                =\eta n+o(n)
\]
for $\delta<1/4$. For one of the two actual signs the unit plane at this true zero has weighted log modulus at least $kn/2-O(1)$ since $x$ is bounded. Its negative equals $G_i$. Taking $\eta<k/4$ is impossible. The compact-source exterior bound at a fixed ordinary low argument would fail for the R998 genuine additional belt, as checked in NRY47-6 §2.

Consequently (1) and the summable exceptions give finite expectation for $\sup_{t<\tau}|\Im y_t|$. The maximum of $|y|$ is integrable as well. In the physical conformal clock let $A=\sup_{t<\tau}|y_t-y_0|$ and $B=\sup_{t<\tau}|\Im(y_t-y_0)|$. On $A>2u,\ B\le\delta' u$, after the first exit of radius $u$ the motion travels at least $u$ within a strip of width $4\delta' u$ about its new start. The ordinary strip bound gives
\[
       \Pr(A>2u)\le\Pr(B>\delta'u)+C e^{-c/\delta'}\Pr(A\ge u).
\]
Integrate up to a finite cutoff and choose $\delta'$ sufficiently small to absorb the truncated last term.

Sum these estimates over the $d$ initial lift choices on the common $X$ motion. At an outer arrival of $X$ its multiset of terminal $Y$ values is the actual active list a.e., by N281 and NLT43-1. The outer exit distribution from the intermediate point killed on the inner circle has a strictly positive continuous density bounded below on the whole circle by annular harmonic measure. Every ordinary output is active. Since $|b|^{-1}\le C(1+|\psi(b)|)$, this proves the survivor first moment.

The equivalence does not assert finiteness on the physical pair. Both joint finiteness and joint divergence remain possible at this step.
