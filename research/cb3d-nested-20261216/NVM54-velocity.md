# NVM54-04. Height-ratio martingale gives simultaneous self-normalized displacement up to first death

Consider any finite ordinary diagram as in NVM54-01. Use a log-angle clock $y$ with $H=\Im y$, initial $S>0$, and the stopped tilt by $H/S$. Stop by the actual trial rules before leaving the charts. In particular the upper height is bounded throughout each trial. Use any earlier log angle $x$ and denote
\[
      Q=\frac{\Im x}{H},\qquad q=Q(0),\qquad \gamma=\partial_y x,
       \qquad L_t=S+\sup_{s\le t}|y_s-y_0|+\sqrt{t}.
\]
For each fixed finite list, up to the **same** first stopping time, under the tilted law,
\[
 \begin{split}
    \sup Q &= O_{\mathbb P^+}(q),\\
    \int |\gamma-Q|^2\,dt/H^2&=O_{\mathbb P^+}(q^2),\\
    \sup_t |x_t-x_0|/L_t &= O_{\mathbb P^+}(q).                    \tag{1}
 \end{split}
\]
The constants of tightness in each single-slot assertion are absolute and independent of the initial ratio or number of height doublings. The angular expansion or regular pressure charts are only needed to supply the trial, not for these estimates. In particular along the simultaneous rise all earlier angular motions have the small factor of their own initial ratio with no logarithmic loss, even at a random first death height. The denominator includes the whole elapsed clock and running spatial excursion. It cannot simply be replaced by the instantaneous height.

## Proof

Until the stop, under the tilted measure the complex Brownian motion $B$ with unit coordinate clocks gives $dy=dB+i\,dt/H$. Since $x$ is holomorphic on the lift,
\[
       dx=\gamma\,dy,\qquad
       dQ=\Im[(\gamma-Q)dB]/H,\qquad
       [Q]_t=\int_0^t|\gamma-Q|^2\,dt'/H^2.
\]
These follow from Itô's formula, since each mixed drift in $Q$ from the quotient is cancelled by the tilt drift. Work first on compact localizations and then exhaust. Nonnegativity gives the first assertion by the maximal inequality. Stopping at $Aq$ and using the isometry gives $\mathbb E^+[Q]_{\rm stopped}\le A^2q^2$. Sending $A$ large and applying Markov gives the second. All formulas hold up to finite terminal limits by localization, since the $y$ clock has finite lifetime almost surely for each bounded trial and $H=0$ at the stop has zero tilted mass.

Write $Z=y-y_0$. Integrating by parts,
\[
 x_t-x_0=Q_t Z_t-\int_0^t Z\,dQ-[Q,y]_t
                +\int_0^t(\gamma-Q)dB+i\int_0^t(\gamma-Q)\,dt'/H.
\]
The two finite-variation remainder terms are bounded by $C\sqrt{t[Q]_t}$. To bound each stochastic integral $M$, $\int L^{-1}dM$ has bracket at most $2[Q]$ since $|Z|\le L$ and $H\le L$. By localization at a multiple of $q^2$ for $[Q]$ and the $L^2$ maximal inequality, its supremum is $O_{\mathbb P^+}(q)$. As $L$ is continuous positive and nondecreasing, integration by parts now bounds $|M_t|/L_t$ by twice that supremum uniformly in $t$. This proves (1).

For example, with $K>1$ fixed, the projected motion under the tilt before first reaching $KS$ has the usual upper-half-plane $H$-transform law up to additional stops. The height is the three-dimensional Bessel process and the real part independent Brownian motion, both stopped by any earlier trial stop. The unrestricted hitting clock has expectation $((KS)^2-S^2)/3$ by Itô's formula for the squared height and bounded stopping. Thus before hitting $KS$ the running $L_t$ is $O_{\mathbb P^+}(KS)$ uniformly also for deterministic $K=K(S)>1$. Combined with (1) this gives a simultaneous earlier displacement $O_{\mathbb P^+}(qKS)$ until that crossing or earlier death. This last argument does not condition on the crossing or assume that choosing $K$ retrospectively preserves the bound.