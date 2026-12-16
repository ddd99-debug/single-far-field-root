# NHQ46-07. Why the angular and large-price gaps are distinct from label growth alone

Here is a countertest on **analytic labels and scalar prices only**, not on the Helmholtz identities or the whole meridian curves. In particular it is not a physical counterexample. It shows that even alongside several restrictions on the actual collar the physical inequality of N359 cannot be substituted for the angular premise of NHQ46-04. It also illustrates quadratic escape in the absence of a singular measure.

Use the full continuum $[-i,i]$ and the univalent chart
\[
             \psi(X)=i(X+1/X)/2
\]
from the punctured disk onto its exterior. For nonnegative integrable boundary data $g$ let $P_g$ be the holomorphic disk Poisson integral with kernel $(\zeta+X)/(\zeta-X)$ and normalized circle measure. We will use two labels
\[
        Y_j=X^{-1}\exp(-P_{g_j}(X)),\qquad j=l,h .
\]
All data are even in angle, hence the required conjugation symmetry holds. Choose $g_l$ smooth even, $\pi$-periodic, supported in small arcs about $1,-1$, with sufficiently large mean. In particular $P_{g_l}$ extends across $i$ and has value zero there by reality at imaginary arguments and vanishing of the real boundary value.

Take
\[
          P_0(X)=2\log\log\big(A/(1+X^2)\big)
\]
with fixed $A>2e^2$ and real determinations at zero. Its real part has nonnegative integrable boundary values $g_0$. There is no singular Poisson term: on circles tending to the boundary use dominated convergence with an integrable majorant $C+C\log(2+|\log\operatorname{dist}(\theta,\{\pm\pi/2\})|)$ near the two exceptional angles, from $|1+r^2e^{2i\theta}|\gtrsim\operatorname{dist}(\theta,\{\pm\pi/2\})$ there. The imaginary additive constant is zero at the origin. Let $\chi$ be a smooth even $\pi$-periodic nonnegative cutoff supported near $\pm i$, equal to one on smaller arcs. Start with $g_h=\chi g_0+C_0\chi$, $C_0$ large, and add a smooth nonnegative even bump supported in small arcs about angles $\pm\pi/4$, scaled so its Poisson integral has imaginary part $\pi/2$ at $i$. This is possible since $\Im((e^{i\theta}+i)/(e^{i\theta}-i))=\cos\theta/(1-\sin\theta)>0$ there. The supports of $g_h$ and $g_l$ are disjoint. Thus
\[
     P_{g_h}=P_0+S,\qquad S\ \text{holomorphic near }i,\qquad
                           S(i)=C_0+i\pi/2
\]
because the cut-off difference is zero near $i$ and the unperturbed terms are even and $\pi$-periodic. There is the corresponding conjugate formula at $-i$.

On an outer collar both labels have $t(Y_j)\ge\lambda t(X)$ for any prescribed fixed $\lambda>1$ if the means are sufficiently large: the disk Poisson kernel is at least $(1-|X|)/(1+|X|)$. They are nonzero simple graphs individually, each of winding $-1$, and have disjoint positive ordinary height supports up to null sets, with no singular height measure. The two labels may be taken with multiplicity at coincidences. We do not assert the global Schwarz gluing, flux tests or physical contacts of N301 for these two graphs.

Near $i$ the high physical coordinate $\psi(Y_h)$ has leading factor
\[
              \frac i2 X e^{S(X)}\log^2\big(A/(1+X^2)\big)
\]
plus a bounded term. The coefficient at $i$ is nonzero purely imaginary, with deviation $O(|X-i|)$ nearby, and the imaginary part of the inner logarithm is bounded. The conjugate calculation applies near $-i$. Hence the bounds $|\psi(Y_h)|\lesssim(1+s)^2$, $|\Re\psi(Y_h)|\lesssim1+s$ of NHQ46-01 hold on the entire collar. On $X=i e^{-t}$, $s=-\log t\to\infty$, its modulus is comparable to $s^2$. The low label is bounded in physical coordinates and
\[
  Y_l=-i\exp[-\ell t+O(t^2)],\qquad \ell\ge\lambda,\qquad
    |\psi(X)-\psi(Y_l)|=O(t),\qquad
       \operatorname{dist}(\psi(X),[-i,i])\asymp t .
\]
In fact $P_{g_l}(i e^{-t})$ is real analytic at $t=0$ and the expansion follows from the label formula. This is physical coalescence at the correct scale while $|X-Y_l|\to2$. Even a scalar analytic price with positive power maxima at the indicated angular rays is easy to supply, for example $(1+X^2)^{-\beta}$ for $\beta>0$.

The failure of a deduction from these ingredients is specific. No mixed equation, prescribed half-sum, genuine normalization through the walls or physical matching is supplied by this test. Additional hard input from those equations could still rule out this type of contact in the real problem.
