# NMT27. The synchronized two-end test excludes the explicit NMA26 model

This is a test of the scope of NMA26-model, not an assertion of the physical existence of the model. Keep $x,y$ on its marked curve, $h(x)=xe^{1/x}$, $Y(x)=c^2/h(x)$, $A(x)=\sqrt{x}e^{1/(2x)}$ and $E(x)=\sqrt{x}(e^{\beta/x}-1)^2$, $0<\beta<1/4$. The contact level there is
\[
      \log J(x)=\max\{|\Im Y(x)|,|\Im h(x)^p|\},\qquad
                          p=1\ \text{or}\ 1/2.
\]
The following conclusion of N185 for a single edge fails in this model. With the common motion of the two marked coordinates from any fixed regular pair, when either first contacts $K_n$, the probability that **both** endpoints satisfy $\log J\ge n-1$ tends to zero. Here the conclusion is understood on the small-coordinate region used to define $J$, and a stop outside it for the other endpoint is not counted. The physical theory predicts probability tending to one on the synchronized event. No closeness exclusion or phase comparison is needed for this countertest.

For an individual coordinate from its fixed nonzero start, continue its own projected Brownian motion up to its first contact. In $w=1/x$ scaled by $\log n$ this is a planar Brownian motion starting at a point tending to zero up to the first level contact. The argument in NMA26-model gives convergence of its contact time to strip exit under a common Brownian coupling. In fact the modulus of the imaginary part of each exponential entry is exponentially too small in fixed inner substrips on bounded scaled sets, and immediately after strip exit the phase on an outer subinterval runs through a full turn. The unscaled fixed start makes only a bounded initial translation in $w$. This argument bounds the maximum scaled path modulus in probability up to contact, not just its endpoint. It follows that with probability at least $1-\epsilon$ on the common motion up to its earlier stop, both reciprocal moduli are at most $C_\epsilon\log n$. The continuation to that stop uses bounded-height escape on compact projected sets, finite clocks before first contact and polarity, exactly as in N183. Alternatively, only the domination by each extended projected motion is needed for these estimates.

We also have, except for probability at most $\epsilon$ after increasing $C_\epsilon$,
\[
                   |Y(x)|,\ |h(x)|^p\le C_\epsilon n
\]
at the stop whenever $|x|<1/8$, and similarly for $y$. For $Y$ this follows from the strip harmonic test in NMA26-model, since it is regular at infinity. For $h^p$ one must account for excursions of the $x$ motion to infinity. Stop also if $|x|$ reaches $n^{1/4}$ before $K_n$. The chance of this tends to zero by the Green test of N183 since $\ell_n\asymp 1/\log n$. Until this additional stop $|\Im h^p|\le n$ both inside the testing region and outside it, using $|h(x)|\le e^4 n^{1/4}$ on $1/4\le|x|\le n^{1/4}$. Apply the nonnegative harmonic test
\[
   \cosh(\pi\Re h^p/(4n))\cos(\pi\Im h^p/(4n))
\]
to the continuously lifted motion, stopping also when the real part reaches either prescribed real level. The test is unchanged under sign change of the half-power. The resulting exponential tail proves the bound. All errors refer to the individual projected laws, with a union bound on the common motion.

On the event of simultaneous high readings, $|1/x|,|1/y|\gtrsim \log n$ by the elementary size tests defining the level. Thus, up to the arbitrarily small exceptional probability above, each modulus is comparable to $1/\log n$, and for each variable $z=x,y$ either
\[
           |h(z)|\asymp n^{-1}\quad\text{or}\quad |h(z)|\asymp n^{1/p}.
\]
In the first case $e^{\Re(1/z)}\asymp (\log n)/n$ and $|E(z)|\asymp(\log n)^{-1/2}$. In the second,
\[
             |E(z)|\asymp n^{2\beta/p}(\log n)^{2\beta-1/2}.
\]
If both variables are of the first kind then both products in
$A(x)A(y)+\lambda E(x)E(y)=c$ tend to zero. If both are of the second kind the first product diverges and dominates the second. In the remaining case the two magnitudes are comparable respectively to
\[
              n^{(1/p-1)/2},\qquad
                   n^{2\beta/p}(\log n)^{2\beta-1}.
\]
The second diverges. If the powers agree the negative logarithmic exponent still makes the first dominate strictly. Otherwise one power dominates strictly. All cases contradict the fixed equation on its actual mark. Taking $\epsilon\downarrow0$ proves the claim.

In this particular model the term used to produce a second real wall destroys synchronization. The test does not say that every analytic two-wall correspondence must have a term of this form, or that a physical high graph always has a second high neighbor.
