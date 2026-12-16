# NML53-3. The angular law must have high real covariance rank

At the observed $S$ of NML53-1 condition on an earlier history with probability at least $p_0>0$ of successful continuation. We can make this restriction without losing a fixed positive mass. Write $J_i$ for the nearest integer at $T$ to
\[
 \frac{1}{2\pi i}\left[
       \kappa(V_i-V_M+2a_i-2a_M)+\log V_i-\log V_M
                              -i\pi(m_i-m_M)\right],
              \qquad 1\le i\le m=M-1,
\]
with the logarithms continued from $S$. This notation uses nearest integer in complex distance. On the successes the distances are $\le e^{-cn}$ by the terminal comparison in NML53-1. The integer offsets and initial logarithm branches may depend on the observed history. Set $Z=J/n$ and let $\Sigma$ be its real covariance matrix conditional on this history **and** success.

For each $m$ one can arrange in advance a finite list of the tests of NML53-2 such that on these histories, for sufficiently large $n$,
\[
 \operatorname{trace}\Sigma\le C m,\qquad
 \lambda_{\lceil m/2\rceil}(\Sigma)
                     \ \ge\ c\,m^{-8}(1+\log(2m))^{-2}.            \tag{1}
\]
The eigenvalues are in decreasing order. Constants are independent of the fixed requested $m$; sufficiently large $n$ may depend on it. For every fixed $m$ even $\lambda_m$ has a positive lower bound depending on $m$. These facts refer to positive normalized mass of actual successful contacts before the final selection, not an a priori bound on the distribution of hypothetical terminal labels. In particular a rank uniformly bounded in $m$ for the scaled angular displacements, even with an arbitrary $o(1)$ residual in mean square and an earlier affine shift, would contradict this branch of the problem.

## 1. Uniform one-dimensional estimate

For $b\in\mathbb Z^m\setminus\{0\}$ put $p=(b,-\sum b_i)$, $Q=1+\|b\|_1$. Until $T$ or a real strip cutoff, $H_p$ of NML53-2 is a conformal local martingale. On success it stays in $|\Re H_p|<D=C Q n$, with $C$ absolute for the present setting, independent of $M$. Indeed all real high positions cost this much by NML53-1 and each $\log |V_i|$ costs $O_M(\log n)$ there. The bounded low positions have been frozen. At $S$ the starting value has distance $\ge e^{-o(n)}$ from the whole lattice by NML53-2, for the finite choices used. At $T$ on success the final value is within $e^{-cn}$ of $2\pi i b\cdot J$.

For a proposed integer $l$ use the positive Green potential in this infinite strip with its logarithmic pole at $2\pi i l$. In the variable $w=H_p-2\pi i l$ it is
\[
       G(w)=\log\left|\frac{\exp(i\pi w/(2D))+1}
                                {\exp(i\pi w/(2D))-1}\right|.
\]
The formula maps the strip to the right half-plane and then uses the pole at 1. It dominates $cn/2$ on the prescribed tiny disk for large $n$ and is bounded above by $\log(1+C D/|w|)$. To verify the last estimate use that near zero the ratio is $O(D/|w|)$, on a fixed compact strip segment away from zero it is bounded, and for $|\Im w|\ge 2D$ the log is $O(e^{-\pi|\Im w|/(2D)})$. Nonnegative sampling up to first hit, strip loss or earlier killing bounds the probability of success at this integer by the initial potential divided by $cn/2$. No absolute bound on imaginary displacements beforehand is required.

Order any list of $L\le n$ integers by distance to the initial value. The nearest costs $o(1)$ in probability and the remaining sum costs at most $C(L/n)\log(C Q n/L)$. It follows for fixed $0<\epsilon<1/4$ and any real predictor $v$ known at $S$ that
\[
       \Pr\{|b\cdot Z-v|\le\epsilon\mid S,\ \mathrm{success}\}
                   \le C_0\epsilon\log(C_0 Q/\epsilon)+o(1).       \tag{2}
\]
The conditional notation includes all observations up to $S$. One first estimates the joint event with success in the earlier law and divides by at least $p_0$. The $o(1)$ is uniform on the selected histories with deterministic separation thresholds and fixed finite lists. The interval is chosen before conditioning on a particular continuation. This argument handles an interval with a large unwrapped center and its constants do not contain the compact modulus cut $K_M$.

For $b$ a coordinate vector, the law before conditioning must also keep $H_p$ inside $|\Re H_p|<C n$ on success. The ordinary strip exit estimate yields an exponential tail for the displacement of its imaginary part divided by $n$, after division by $p_0$ on success. For instance crossing successive horizontal blocks of width $4 C n$ before hitting the sides costs a fixed factor less than one in each block. The current imaginary part is a known shift. This proves the trace upper bound. Taking $v$ equal to the conditional mean in (2), and choosing $\epsilon=c_0/(1+\log Q)$ with $c_0>0$ sufficiently small, gives
\[
              b^{\mathsf T}\Sigma b\ge c_1(1+\log Q)^{-2}.          \tag{3}
\]

## 2. A finite packing test

Let $r=\lceil m/2\rceil-1$, and let $\Pi$ project onto any $r$-dimensional subspace of $\mathbb R^m$. For $m\ge2$ take $L=\lceil C_* m^3\rceil$ for a sufficiently large fixed constant. Project all $(L+1)^m$ points of $\{0,\ldots,L\}^m$. Their coordinates in an orthonormal basis of the range lie in $[-\sqrt m L,\sqrt m L]$. Divide each such interval into $N$ equal parts with $N=\lfloor L^2\rfloor$. Since $2r<m$, two points are in the same box. Taking their difference gives a nonzero $b$ with
\[
                    \|b\|_2\le\sqrt m L,\qquad
                    \|\Pi b\|_2\le 2m/L .
\]
This includes the zero-dimensional case. Use all nonzero integer vectors of sup norm at most $L$ in NML53-2 before imposing the conditional law. Hence this $b$ may be chosen after computing the covariance, using only the initial observations. With $\Pi$ the projection onto its top $r$ eigenvectors,
\[
  c_1(1+\log(1+mL))^{-2}
          \ \le\ C m (2m/L)^2 + mL^2\,\lambda_{r+1}.
\]
Increase $C_*$ so the first term on the right is below half the left uniformly for $m\ge2$. This proves (1), with a harmless weakening of the power. For full rank with $m$ fixed, repeat with $r=m-1$, taking $N=\lfloor L^{1+1/(2m)}\rfloor$ and $L$ sufficiently large depending on $m$. The projection error is $O_m(L^{-1/(2m)})$, so (3) gives the stated positive lower bound. For $m=1$ use (3) directly.

The rank here is that of a law, not the rank of an instantaneous velocity. One common complex input can have arbitrarily many uncorrelated observables, including under a common real strip cutoff. Thus neither a common filtration nor the two real Brownian coordinates suffice to contradict (1).
