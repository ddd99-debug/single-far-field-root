# NML53-7. Polynomial predictions for the full terminal high tuple

Take the common actual event from NML53-1. At $S_0$ one may prescribe **any** polynomial $P$ of fixed bounded degree with complex coefficients of sup norm one, depending measurably on the earlier history and on $n$. Let $J$ be the terminal integer vector of NML53-3, and use continued logarithms. For any fixed $\tau>0$, either of the following predictions at $T$ has vanishing normalized mass:
\[
 \begin{split}
  &|P(V_1/n,\ldots,V_M/n,\log V_M/n)|\le e^{-\tau n},              \tag{1}\\
  &|P(J_1/n,\ldots,J_{M-1}/n,V_M/n,\log V_M/n)|\le e^{-\tau n}.    \tag{2}
 \end{split}
\]
The same holds for a fixed finite list and for lower-dimensional projections. The physical highs $A_i/n$ can replace the $V_i/n$ by translating the polynomial. Determination of the predictor at $S_0$, before the observed weak band, is essential. If for integer-only coordinates one uses a primitive nonzero integer polynomial whose height is $\exp(o(n))$, an exact relation is of course covered. Arbitrary bounded-degree complex predictors are covered independently of coefficient arithmetic after normalization.

## 1. The weak band is a test for every normalized polynomial

Use NML53-2, reversing the reference label if needed so $W=V_M+\lambda\log V_M$ with $\lambda=-1/\kappa$. On the whole weak band $V_i=U_i+O(e^{-cn})$ with
\[
                   U_i+\lambda\log U_i=W+l_i,\qquad l_M=0 .
\]
Here the shifts $l_i$ are known at $S_0$ within the true lock tests. The solutions are distinct by the low separation and the quantitative shift comparison there, with $\min_{i\ne j}|U_i-U_j|\ge e^{-o(n)}$. The weak half-plane logarithms have bounded arguments. Consider (1) first. Substituting $U_i$ and $(W-U_M)/\lambda$ for the values $V_i,\log V_M$ in its test gives a polynomial in the $M+1$ variables $U_1,\ldots,U_M,W$. Its norm is at least an inverse power of $n$ with constants for the fixed tests, because this affine change including the factors $1/n$ has a polynomially bounded inverse and the degree is bounded.

For (2) use the actual analytic quantities
\[
 K_i=\frac{\kappa(V_i-V_M+2a_i-2a_M)+\log V_i-\log V_M-i\pi(m_i-m_M)}
                 {2\pi i}, \qquad 1\le i<M .
\]
They are exponentially close to $J_i$ at $T$. On the weak band,
\[
        2\pi i K_i=2\kappa(U_i-U_M)
                   + 2\kappa(a_i-a_M)+ l_i/\lambda
                   -i\pi(m_i-m_M)+O(e^{-cn}).
\]
This again gives an invertible affine change when combined with $U_M$ and $(W-U_M)/\lambda$, all scaled by $1/n$. The shifts cost $O_M(n)$ or a constant depending on the fixed word depth. Hence the transformed polynomial lies between inverse and positive powers of $n$ in coefficient norm. On the weak band the error from the exponentially accurate substitutions is exponentially small, by fixed degree.

The polynomial jet bound NML53-6 applies uniformly on the fixed weak rectangle in $z=V_M/n$ of NML53-2. Indeed all the variables are $O_M(n)$, the cleared-product lower bound on $|\Delta|$ is $e^{-o(n)}$, and $dU_i/dW=U_i/(U_i+\lambda)$. The conversion from $W$ to $z$ uses $dW/dz=n+\lambda/z$, with polynomially bounded triangular matrices and inverses through any fixed order. Thus at each point of that rectangle one of the derivatives of order $0$ through $L$ of the transformed test has absolute value $\ge e^{-o(n)}$. An upper bound by a fixed power of $n$ holds throughout a fixed enlargement.

The observed weak band in this rectangle contains a connected compact path of diameter at least $c_M$. It follows that the true test, with $K_i$ in place of $J_i$ in (2), attains modulus $\ge e^{-\epsilon n}$ somewhere on this band for each fixed sufficiently small $\epsilon>0$. For detail, if it stays smaller, the transformed polynomial on the $z$-path is bounded by $2e^{-\epsilon n}$. Use a disk of fixed small radius centered at the starting point, inside the enlargement and of radius less than $c_M/4$. The path includes a compact continuum from the center to its rim. By subharmonic comparison and the Beurling estimate on this slit disk, the value on a sufficiently small fixed concentric disk has modulus $\le e^{-\epsilon n/3}$. Indeed the outer-circle probability before the continuum is less than $1/2$ there, and the outer-circle log upper bound is $O_M(\log n)$. Cauchy at the center contradicts the jet lower bound. This argument works for coefficients chosen on the earlier history, without a net over the space of polynomials.

## 2. Sampling from the observed test

Wait from $S_0$ until the true analytic test reaches $e^{-\epsilon n}$ in modulus, or is already larger. On retained events this occurs by $S$. The tests use the actual high coordinates and continuous logs; as analytic elements they are conformal local martingales on the real continued motion, including earlier chart loss. Until $T$ stop them also on exceeding twice a fixed large power of $n$. This stops no required path off negligible costs. In detail each high modulus stays in $[\epsilon_M n,K_M n]$ and each continued log increment has bounded real part until this cutoff. Its imaginary motion has a strip tail by Brownian completion, so an additional cutoff $n$ on each log increment costs $o(1)$ conditionally from $S_0$. There are only finitely many fixed labels. The absolute word lengths and the degree of $P$ are fixed as $n$ increases.

At $T$ the log modulus of the analytic test under the indicated prediction is at most $-\tau' n$ for a fixed $\tau'>0$, using the terminal exponential comparison for the $K_i$ and the polynomial upper bounds. From the observed test, sampling the nonnegative difference of the log upper cap and the log modulus gives conditional probability at most
\[
                    \frac{\epsilon n+O_M(\log n)}
                         {\tau'n+O_M(\log n)} .
\]
One can first stop on reaching the smaller target rather than at $T$. The earlier integrated cost is at most the uniform bound for reaching $S_0$. Letting $\epsilon\downarrow0$ proves the claim. No log-value prediction or Brownian independence across slots was used.

One may also test a polynomial involving more of the continued variables at once, provided its substitution on the weak equations has coefficient norm at least $\exp(-o(n))$ after normalization. This qualification cannot be dropped: the simultaneous list containing **all** $V_i$ and $K_i$ satisfies affine relations to exponential precision already on that weak band, by (2) of NML53-2. The statement does not assert that no algebraic relation can be chosen after the final branch vector has been revealed. It gives no contradiction when the set of candidate hypersurfaces needed grows uncontrolled or when a relation uses new coefficients learned after the switch.
