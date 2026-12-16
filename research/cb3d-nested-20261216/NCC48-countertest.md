# NCC48-07. A stochastic countertest to the remaining two-term estimate

This is a countertest **only to a route using filtered scalar identities**. It is not a holomorphic correspondence, not a physical construction and not a counterexample to N.

One can impose two true half-plane Brownian projection clocks, the pathwise identity $dw=(q_1+q_2)\,dz$ with nowhere-zero complex conformal martingale slopes, bounded hyperbolic bracket rates for their logarithms, the Schwarz speed bound $\rho\le1$, both sides of the scalar cancellation estimate up to constants, and still have $S/r\to\infty$ almost surely with sublinear logarithm. Both imaginary heights tend to zero and the expansion holds eventually for every fixed factor. In particular martingale recurrence, even strengthened by the local-time condition NCC48-06 and the actual angular drift and quadratic-variation identities, cannot directly remove the two-term cancellation.

## 1. Construction in the input hyperbolic clock

Let $B$ be complex Brownian motion with unit real coordinate brackets $dT$. Define complex processes $M_1,M_2$, started at finite constants, and
\[
 \xi=M_2-M_1=x+i y,\qquad q_i=e^{M_i},\qquad
 h=\Re M_1+2\log(1+e^{x/2}),\qquad
 p=\frac{e^{x/2}}{1+e^{x/2}},\qquad t=p(1-p).
\]
Write $\theta_i=\Im M_i$. Put
\[
 j=(q_1+q_2)e^{-h}=(1-p)^2 e^{i\theta_1}+p^2 e^{i\theta_2},
 \qquad a=\sqrt{8-4(1+\cos y)t}.
\]
Direct expansion gives
\[
  |j|\le1-2t,\qquad 1-|j|^2=4t-2(1+\cos y)t^2,\qquad
 3t\le1-|j|^2\le4t,\qquad 6\le a^2\le8 .
\]
Use the Itô equations
\[
      dM_1=(j-1-pa)dB,\qquad dM_2=(j-1+(1-p)a)dB.                   \tag{1}
\]
These are globally Lipschitz bounded coefficients on the four real variables. The logs and their exponentials are conformal local martingales. Both log bracket rates are bounded. The ratio logarithm has $d\xi=a\,dB$ and is planar Brownian in a clock increasing between $6T$ and $8T$. Start with $q_1+q_2\ne0$. The sum stays nonzero almost surely since $\xi$ avoids the discrete cancellation lattice by point polarity.

The derivatives of $2\log(1+e^{x/2})$ are $p,t/2$. Itô gives
\[
             dh=\Re((j-1)dB)+\tfrac12(1-|j|^2)dT .                  \tag{2}
\]
Choose positive heights by $\log r=\log r_0+\Re B-T/2$, $S=r e^h$. Choose the real parts of $z,w$ by the real components in
\[
             dz=i r\,dB,\qquad dw=i S j\,dB .
\]
Initial imaginary parts are $r_0,S_0$. By (2), $dS=S\Re(j\, dB)$, so the imaginary parts are exactly $r,S$ throughout. In particular $z,w$ are ordinary planar Brownian motions in their respective clocks, satisfying
\[
   dw=(q_1+q_2)dz,\qquad dT'=|j|^2dT,\qquad
   \rho=|j|,\qquad
   \rho=\frac{|q_1+q_2|}{(\sqrt{|q_1|}+\sqrt{|q_2|})^2}.             \tag{3}
\]
The last expression lies between one half and one times the usual two-term cancellation ratio.

## 2. The angular defect and the phase cost

Write $A=\int_0^T(1-|j|^2)\,ds$, $D=\int_0^T|j-1|^2\,ds$ with both integrands evaluated at the current time. Then $A\to\infty$ and $A=o(T)$ almost surely. Indeed $t$ is an integrable positive function of $x$, with $x$ a real Brownian motion in the stated comparable clock. Occupation in any fixed interval is infinite by recurrence. Sublinearity follows, for instance, from $E\int_0^L t(\beta_u)du=O(\sqrt L+1)$ for real Brownian motion $\beta$ by its Gaussian density and then dyadic Markov and Borel–Cantelli. One can also bound $A=O(\sqrt{T\log\log(100+T)})$ by applying Itô to the same real function $2\log(1+e^{x/2})$, with bounded slope and second derivative $t/2$.

We prove
\[
                            D=O(1+A)                                \tag{4}
\]
almost surely. The issue is that (2) has bracket $D$, not $A$. For $x\le-1$ use the angle $\theta_1$ of the larger term and the smoothing length $\eta=p$. For $x\ge1$ use $\theta_2$ and $\eta=1-p$. In either region $\eta\asymp t$, $|\eta'|+|\eta''|\le C\eta$, and the coefficient $\sigma$ of the chosen $M_i$ in (1) satisfies
\[
                |\sigma-(j-1)|\le C\eta,\qquad
                |\sigma-(e^{i\theta_i}-1)|\le C\eta.
\]

On the circle let $f(\theta)=\theta(2\pi-\theta)$ for $0\le\theta\le2\pi$, periodically extended. Smooth by convolution at radius $\eta$ with a fixed nonnegative smooth even kernel of mass one supported in $[-1,1]$, writing $F(\theta,\eta)$. The function and its first partials are bounded by absolute constants by the Lipschitz bound. Its angle second derivative is $-2+4\pi$ times the scaled kernel in the sense
\[
                    F_{\theta\theta}=-2+4\pi K_\eta(\theta).
\]
The mixed and scale second derivatives are $O(1/\eta)$; the mixed derivative vanishes away from the $\eta$ neighborhood of the cusp, since there the convolution of the quadratic changes it by a constant in $\theta$. These estimates also follow by integrating the distributional derivative $f''=-2+4\pi\delta_0$.

Use $F(\theta_i,\eta(x))$ on the two outer regions and interpolate by a smooth cutoff on $|x|\le1$, where all coefficients and derivatives are bounded and $t$ bounded below. Call the resulting bounded process $\Phi$. In the outer regions Its Itô drift is at most
\[
                   -c|j-1|^2+C t .
\]
Indeed the angle second derivative contributes $-|\sigma|^2$ away from the cusp. On the cusp $|\sigma|\le C\eta$, so the extra kernel contribution is $O(\eta)$. The mixed derivative after the $x$ chain rule is bounded and supported on that same cusp, so its covariance term is $O(\eta)$ by $a\le\sqrt8$. The pure $x$ second derivative is $O(\eta)$ everywhere. The drift estimate follows from the first comparison for $\sigma$; increase $C$ on the middle region. The martingale part $N$ has bracket at most $C(D+A)$ by the bounded angular gradient and the $O(\eta)$ outer $x$ gradient. Integration gives
\[
                     cD\le C(1+A)+N .
\]
By Brownian time change $N=o(1+A+D)$ almost surely since $A\to\infty$. This proves (4).

Consequently the martingale in (2) is $o(A)$, and
\[
                    \log(S/r)=h\sim A/2\longrightarrow\infty,
                    \qquad T'=T-A\sim T .
\]
Both logarithmic heights are $-T/2+o(T)$, so both angular projections reach finite real exits at their finite Euclidean lifetimes. Both speeds are near one except on a set of input clock density zero. All these claims hold while the log-ratio process repeatedly visits all open sets in its complex plane.

## 3. Scope

The construction uses adapted coefficients involving real parts and phases. They are not claimed to be holomorphic functions on ordinary input disks. It supplies neither the inverse Riemann chart common to the low positions nor the two-entry mixed PDE with genuine pressure, signs and outgoing normalization. In particular it cannot be inserted as a wall pair. It shows why a deduction from (3), martingale bracket bounds and the local-time accounting alone fails, even with the exact correlation of the two angular height clocks. A continuing proof would need to use more of the holomorphic or physical information, such as the independent-test form of NCC48-05 (3).
