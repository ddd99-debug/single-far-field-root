# NST29. Unwrapped angular displacement and critical-path rigidity

Use the same conditional experiment, notation and selected levels as in NST29-moments. The "replacement" event is loss of the same chosen high label while some high label is present at the later contact. Put $v=\log m$, $\rho=vH_m(X_n)$, $\Theta=v(T_m(X_m)-T_m(X_n))$, and $R_*=v\,\mathbb P_*(\text{replacement}\mid\mathcal F)$. Let $G$ have the same bounded initial cutoff as in N213. We have $G-\rho-R_*=o_{L^1}(1)$.

Choose a slightly larger horizontal strip $|\Im W|<a+2\epsilon<2a$. There $B(W)/W$ is nonvanishing holomorphic with a holomorphic logarithm chosen real at zero. On the whole marked continuation lift a continuous argument of $Y/m$ from its initial determination. At the two terminally scaled points $Y_n/m,Y_m/m$ add the imaginary part of this fixed logarithm of $B(W)/W$. Let $\Delta$ be the resulting final minus initial angle, **without taking it modulo $2\pi$**. It may be set to zero if an endpoint is outside the smaller enlargement $|\Im W|<a+\epsilon$, an event of probability tending to zero. In particular the branch convention does not require analyticity of $B$ through the more distant poles should a path make an excursion away from these strips.

For fixed $p>0$ and every real $s\le0$,
\[
 \mathbb E_*\big[e^{ip(\Delta+\Theta)+is\Theta}\mid\mathcal F\big]
                     =\exp(-p R_*+s\rho)+o_{L^1}(1).                 \tag{1}
\]
The conjugate identity gives the opposite quadrant. In particular $\Delta+\Theta$ has asymptotically the centered Cauchy law of scale $R_*$, in the conditional sense of tests by every bounded continuous function, with point mass at zero if the scale is zero. The corresponding marginal scales of $\Theta,\Delta$ are $\rho,G$ respectively. Formula (1) alone does not assert conditional independence.

### Real powers

In the proof of (1) in NST29-moments take $p$ to be any fixed positive real number. Replace $B(W)^p$ by the continuous holomorphic determination
\[
   \exp\big\{p\log W+p\log(B(W)/W)\big\}
\]
inside the enlarged strip, with the same smooth cutoff. Here $\log W$ follows the actual nonzero marked path. Equivalently the test is defined on its logarithmic cover, and set equal to zero outside the support of the cutoff. Its modulus and bounds for the nonholomorphic derivatives on the cutoff bands are independent of the lifted argument. Although derivatives at the omitted point zero are not uniformly bounded, the uncut expression is holomorphic on the cover and has bounded modulus near zero. Localization on compact path pieces and extension to the terminal time are justified since $Y$ never meets zero almost surely, the tests are bounded at each fixed $m$, and all contributions to the drift occur away from zero. In particular all expected positive error estimates by the area change remain unchanged, without summing over artificial logarithmic determinations.

For $r=p+s$ remove the initial phase of $B(Y_n/m)^p$ in the resulting moment identity. The final modulus of $B$ tends to one in probability and stays bounded by the cutoff. The initial modulus factor becomes $\exp(r\rho-pG)$ on the safe event. The complement can be discarded in $L^1$ since the left side is bounded uniformly and the moment error is $o_{L^1}(1)$. The nonnegative scale variables and $G-\rho-R_*=o_{L^1}(1)$ then give (1), for instance by projecting the exponential onto the unit disk before taking the limit. The limiting characteristic functions on the indicated rays give the three marginal assertions. For the conditional test formulation, the scales are tight by N213 and (3) of NST29-moments. For a marginal, unconditional tightness of the variable follows by the ordinary characteristic function continuity theorem along subsequences where the scale converges in law. On compact intervals approximate continuous bounded tests by trigonometric polynomials with a uniform bound on the line, for example by extending periodically on a larger interval and taking Fejér means. The conditional characteristic function identities then give the $L^1$ conclusion.

### Uniformity along a nearly saturated continuation

Suppose $\mathbb E_* R_*\to0$. Then with probability tending to one the full lifted path on $[\tau_n,\tau_m]$ stays in the slightly enlarged strip and away from the vertical cutoff in NST29-moments. In its actual continuous determination,
\[
 \sup_{\tau_n\le t\le\tau_m}
 \left|\,v\{h_m(X_t)-h_m(X_n)\}
          +\log B(Y_t/m)-\log B(Y_n/m)\,\right|=o_{\Pr}(1).          \tag{2}
\]
The time subscripts inside the supremum denote the continuous process. Thus the cancellation in the imaginary part is on the unwrapped path. This includes the lift through the square-root sign and makes no assumption of an inverse graph across the strip.

To justify the confinement statement, choose an auxiliary smooth nonnegative cutoff equal to zero on the interior of the smaller horizontal and vertical rectangle and one outside a slightly larger one, with transitions in regions where (5) and its rectangular extension in NST29-moments hold. One can arrange the transitions before those of the analytic test by slightly reducing the margins. The initial value tends to zero in probability and in mean. Itô's formula stopped on first reaching the larger boundary, with the same area estimate for the absolute drift, proves the assertion. This argument does not require the saturation assumption.

For (2) take $p=r=1$ in (6) of NST29-moments, using the whole stopped process with the cutoff and denote its bounded terminal value by $Z$. At each $m$ this is a semimartingale whose total expected absolute drift is exponentially small, including after normalization. The terminal values are uniformly bounded in $m$, since on the no-survival event $e^{vH_m}\le m$ and $B(Y_m/m)=O(1/m)$, while on survival $H_m=0$. The conditional mean of $Z$ is within $o_{L^1}(1)$ of the initial value of the tested process. Its modulus tends to one in probability by (3) of NST29-moments and $\mathbb E_*R_*\to0$. Also $\mathbb E_* |Z|^2\to1$ by the terminal bank law and negligible loss. The conditional expectation martingale of $Z$ therefore has vanishing expected bracket and, by its maximal inequality, stays uniformly close to its initial value in probability. The actual process differs from that martingale at any time by at most the conditional expectation of the remaining absolute drift. The nonnegative martingale maximal bound applied to the full drift variation proves uniform closeness. On the event of confinement the uncut ratio to the initial value now remains uniformly close to one. Its unique continuous logarithm starting at zero is uniformly close to zero and equals the expression in (2).

Conversely (2) implies (4) of NST29-moments and hence $\mathbb E_*R_*\to0$. This is a conditional rigidity alternative. No positive probability of replacement, or impossibility of this uniform angular cancellation on the genuine incidence, has been proved.
