# N-AD. Strict ordering of the complex transfer slopes

In the notation of NAD-3 normalize $F_{n,m,\tau}=|g|^2$ by the unit outgoing coefficient at infinity. Put $z=\lambda-ink/2$, $\tau=\lambda/k$ and $r=kx$. The following inequalities hold for all $x>0$.

1. At fixed $\tau$, increasing $n\ge0$ or $m\ge0$ strictly decreases $\Re M_{x,m}(z)$ and strictly decreases $F(r_2)/F(r_1)$ for every $r_2>r_1>0$.
2. At fixed $\tau,n$, increasing the angular order $m$ strictly decreases $\Im M_{x,m}(z)$.
3. At each fixed angular order and absorption depth, including zero, $\partial_\lambda\Im M_{x,m}(\lambda-ink/2)<0$ everywhere on the real separation line.

For $m=0$ the positive density of NAD-1, divided by the squared gamma normalization, has factor
\[
 P=\frac{s^n}{\Gamma(n+1)}(1+s^2)^{-(n+1)/2}
 {}_2F_1\left(a,\bar a;n+1;\frac{s^2}{1+s^2}\right).
\]
It satisfies (2) of NAD-3 as well. Indeed substitute $P=s^n(1+s^2)^{-(n+1)/2}V(t)$ with $t=s^2/(1+s^2)$ into that equation. On cancelling the nonzero prefactors the equation is
$t(1-t)V''+[n+1-(n+2)t]V'-((n+1)^2/4+\tau^2)V=0$, which is the coefficient recurrence of the displayed series.

Let $p(s)=s(1+s^2)$ and compare the two positive $P$ functions for ordered $(m,n)$, increasing at least one coordinate strictly and keeping $\tau$ fixed. Then
\[
 [p(P_2'P_1-P_1'P_2)]'
     =[(m_2^2-m_1^2)s+(n_2^2-n_1^2)/s]P_1P_2 .
\]
The bracket tends to zero at zero by the expansions there. Hence $K_2/K_1=P_2/P_1$ increases strictly. The normalized Laplace measure of the second density therefore has strictly larger mean $s$ at any fixed $r$. This is the strict positive covariance of $s$ and the increasing ratio for the first normalized measure, as seen by integrating the product of differences against two independent copies. Thus $\partial_r\log F_2<\partial_r\log F_1$, proving the first assertion since $\Re M=(r/2)\partial_r\log F$.

For $n>0$ the imaginary slope is $(n/2)\int_r^\infty F(t)/F(r)\,dt$, proving the second assertion. At $n=0$ it is $1/(2F(r))$. In that case increasing $m$ strictly increases $P$ pointwise since its ratio starts at one and increases, completing the proof of the second assertion.

To see the strict derivative in the third assertion, differentiate (2) in $n$ and write $\dot P=\partial_nP$. Then
\[
 [p(\dot P'P-P'\dot P)]'=2nP^2/s .
\]
At the lower endpoint the bracket tends to zero when $n>0$ and to one at $n=0$, from the derivative of the leading $s^n$. Hence $\partial_n\log K=\partial_n\log P$ increases strictly with $s$ for every $n\ge0$. The differentiated expansions near zero follow by the local recurrence in NAD-3, with at most a logarithmic factor. At infinity the first-order system for $(P,sP')$ and its $n$ derivative has bounded coefficients in $\log s$ on compact parameter sets, giving polynomial bounds sufficient for Laplace differentiation. The same covariance argument gives $\partial_n\Re M<0$. By the Cauchy–Riemann equations for the single holomorphic slope, $\partial_n\Re M=(k/2)\partial_\lambda\Im M$, including by continuity at zero absorption. This proves the claim.

The spectral order is scalar. A decreasing scalar multiplier is not by itself an operator monotonicity theorem for two different cut realizations, nor does ordering two transfer ratios order the physical amplitudes that multiply them.

## Failure of a full-line Loewner localization

In fact $f(\lambda)=-\Im M_{x,m}(\lambda-ink/2)$ fails even the two-point positive Loewner test somewhere on the full real line, at every fixed $x,m,n$. It is smooth with $f'>0$ and is bounded above by zero. If every two-point matrix of divided differences with diagonal $f'$ were positive semidefinite, we would have
\[
 f'(a) f'(a+h) \ge \left(\frac{f(a+h)-f(a)}h\right)^2 .
\]
At second order this gives $2f'f'''\ge3(f'')^2$, hence $(1/\sqrt{f'})''\le0$. A positive concave function on the whole real line is constant, by its tangent-line bounds. Thus $f$ would be affine, impossible for a strictly increasing function bounded above. This is a different kernel from NAD-2, which uses complex spectral parameters on the lower half-plane and includes the full complex logarithmic derivative.
