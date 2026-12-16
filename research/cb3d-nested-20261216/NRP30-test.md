# NRP30. Countertest to an angular-only overlap argument

This example concerns only the conditional terminal variables on $D$. It implements neither a conditional Brownian filtration between thresholds nor the actual physical joint incidence. It tests whether signed angular moments, exact limiting bank orientation, separated low anchors and a large total replacement rate force an overlap on that basis alone.

Take the disk contact $\zeta$ uniform conditional on $D$, independently of the earlier history. Use the other low endpoint $-\zeta$ with $\Phi(z)=\ell/z$, $\ell=1/\log(m+3)$, and the genuine holomorphic angular relation $x=-y$ in this auxiliary model. Write $E=\{\Re z>0,\ |z|=1\}$. Declare high markers only on $E$, so the $Y$ contact has a high on $\zeta\in E$ and the $X$ endpoint has a replacement exactly when $\zeta\in-E$. There is never an overlap, even though the conditional replacement rate is $1/2$. If needed, divide the winner among $N_m\to\infty$ initially eligible labels with an independent uniform index. This gives each a vanishing fraction and respects earlier sublists of winners.

## Real holomorphic anchors and prescribed signs

Use $F_m$ of NHF29-test, the real normalized conformal map onto
$\{a:k|\Im a|+\log|a|<2m\}\cup\{0\}$.
It is continuous on the closed disk. Let $\pi_N$ be a real even-in-angle Fejér approximation of $\operatorname{sgn}(\Re z)$ on the circle, viewed also as a Laurent polynomial. Its coefficients are real, $|\pi_N|\le1$ on the circle, and $\pi_N(-z)=-\pi_N(z)$. For this $m$ choose $N$ arbitrarily large as needed, then an integer $Q=3\bmod4$ with $Q>10N+m^{10}$. Put
\[
       w=z^Q\pi_N(z),\qquad
       f_\sigma(z)=z^{(Q-1)/2}\sqrt{F_m(w)/w}
                          \exp(\sigma ik F_m(w)/2-m).
\]
Here $w$ is holomorphic, even, disk-valued and has a zero of order at least $Q-N$. The square root is regular with a positive determination at zero. The disk function $a\mapsto F_m(a)\exp(\sigma ik F_m(a)-2m)$ vanishes at zero and has norm at most one. Schwarz's lemma gives the same norm bound for its quotient by $a$. Thus $f_\sigma$ is holomorphic of norm at most one, odd, coefficient-reflected across signs, and exponentially small on $|z|\le C\ell$ for fixed $C$. The NOR26 half-turn low-edge equation holds exactly.

On $E$ prescribe the high height $a=F_m(z^Q)$, without extending the declaration to the opposite semicircle. Outside arcs of total length $O(m^{-10})$ about the two endpoints of $E$, take $N$ so large that $w$ is as close as desired to $z^Q$ on $E$ and to $-z^Q$ on $-E$. This is possible uniformly **before** selecting $Q$, since $|z^Q|=1$ there. Uniform continuity at this fixed $m$ gives
\[
 \begin{split}
    P_\sigma(z)=z f_\sigma(z)^2
             &=a\exp(\sigma ik a-2m)+O(m^{-10})\qquad (z\in E),\\
    P_\sigma(-z)&=-P_\sigma(z).
 \end{split}
\]
In particular the short-anchor maximizing sign agrees exactly between the two low vertices and agrees asymptotically with the growing bank sign. For the declared height $\frac k2|\Im a|=m-\frac12\log|a|$. The additional small factors from the physical-style expression $(a-\Phi(z))e^{\sigma ik(a+\Phi(z))-2m}$ cost $o(1)$ uniformly at these contacts, since $|a|\gtrsim m$ and $|\Phi(z)|=\ell$. The high angular law on either semicircle has the strip limit by NHF29-test: $z^Q$ becomes uniform there and $\Omega_m/m$ exhausts the strip from inside in the sense used in that proof.

## Signed tests

For every fixed positive integer $q$, the replacement disk moment on $-E$ is
\[
                   B\!\left(F_m((-\zeta)^Q)/m\right)^q .
\]
It is the restriction of a bounded analytic disk function of zero order at least $qQ$, since the scaled domain lies in the physical strip for large $m$. Approximate the indicator of $-E$ by its Fejér mean of degree $\lfloor Q/2\rfloor$, at $L^1$ cost $O(\log Q/Q)$. The angular test against $\zeta^{-p}H(\zeta)$ with $\|H\|_\infty\le1$ vanishes for that polynomial whenever $p<Q/2$, by the Fourier gap. Even with a different test for each earlier label the summed absolute errors stay bounded by the same cost, since each carries the independent factor $1/N_m$. This satisfies all of NRP30-tests at the level of conditional exit equations, even at the critical negative order and well beyond it. On the $Y$ high event the same argument applies to $B(F_m(\zeta^Q)/m)^q$. For the pure phase multiplied by fixed horizontal Fourier tests one uses the holomorphic function
\[
        F_m(z^Q)\exp(\sigma ik F_m(z^Q)-2m)H_0(F_m(z^Q)/m)
\]
with $H_0(Y)=e^{it(Y+\sigma i a_0)}$. It is bounded and vanishes to order at least $Q$. Replace the horizontal factors on the limiting bank as in NHF29-test. This gives its full unscaled phase window as well. The mixed moment assertions on simultaneous winners are empty.

The height assignment deliberately uses a semicircle mask. It is not analytic incidence of an actual label through both semicircles, and no terminal displacement or intermediate Green-martingale price has been established by this model. Thus the countertest rules out an inference from the angular equations alone. It does not disprove the original strict nesting conjecture or any of the true inter-level consequences.
