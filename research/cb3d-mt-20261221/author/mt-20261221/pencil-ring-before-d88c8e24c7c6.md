# Physical consequences of the periodic equations

## 1. A generic obstruction allowing sign changes

Hold every graph coefficient except $\gamma,h_5$ fixed, add a small constant to $\gamma$, and then add a small constant to $h_5$. Except for a measure-zero set of first choices, and **at most countably many** second choices for each good first choice, no nonzero real phase can have symmetric full jets on the seam. This statement is local in smooth wall topology. The changes can use any fixed cutoff equal to one around the circle, with support in a tube where the graph is valid. Arbitrarily small such changes preserve legality by a smooth ambient diffeomorphism, preserve the crossing and keep a fixed path out from the open diagonal beyond the cutoff. For good first choices, $E$ has either no zeros or only finitely many simple zeros, by the regular value theorem and Sard's theorem on a circle.

Write the second change as $\xi$. It adds exactly $4b^2\lambda_j\xi$ to the braces in (PC2), changing nothing else in that equation. When $E$ has no zeros, (PC4) immediately gives the countability for each $j$. Functions for different parameters are orthogonal with positive weight $1/|E|$ by periodic integration by parts, and the weighted space is separable.

Suppose $E(\theta_0)=0$ and $E'(\theta_0)=e\ne0$. Write $p_l$ for Taylor coefficients in $s=\theta-\theta_0$. For each $1\le l\le j+2$, at order $l-1$ the multiplier on $p_l$ is
$$
                   2 e l(j+2-l).
$$
All remaining terms involve earlier coefficients. Only the term $4b^2\lambda_j\xi p_{l-1}$ depends explicitly on $\xi$. Thus for $l\le j+1$, $p_l$ is $p_0$ times a polynomial of degree exactly $l$ with nonzero leading coefficient. At $l=j+2$ the necessary consistency relation is $p_0$ times a polynomial of exact degree $j+2$ equal to zero. Except at finitely many parameter values the smooth solution vanishes to order at least $j+2$ there. Exclude these finitely many values at each of the finitely many zeros. Then $z=p/|E|^{(j+1)/2}$ and $z'$ are $O(|s|^{(j+3)/2})$ and $O(|s|^{(j+1)/2})$, respectively. On each component of $E\ne0$ the same orthogonality argument as above applies in $L^2(d\theta/|E|)$ since the boundary Wronskian vanishes. Any nonzero smooth solution is nonzero on at least one such interval. Taking the countable union proves the claim.

There is a more targeted restriction when one symmetric phase with $j=2$ has coefficient $p$ nowhere zero. Assume $E$ has no zeros or only simple zeros. A second independent leading coefficient at the same degree must satisfy
$$
             \int_0^{2\pi} E^3 p^{-2}\,d\theta=0.                \tag{PC9}
$$
Indeed on each nonsingular interval the Wronskian is a constant times $E^3$ by (PC2). Smoothness through a simple zero identifies both constants by the third derivative. The derivative of the ratio of the two coefficients is therefore a single constant times $E^3/p^2$. This constant must be nonzero for independence. Periodicity gives (PC9). Thus in particular a phase with positive leading coefficient and $E$ of strict sign forces any further independent symmetric quadrature, after real subtraction, to first appear at degree at least six. Its equation at that degree must still be tested.

## 2. Strict separation for the actual all-order real constructions

One can choose the radius $b$ of the sharp-budget constructions above with $b^2>23/4$. To see this, in the initial receiver with unit circle take $h=-0.95$ except for a sufficiently small interval around zero, where one switches smoothly in the logarithm to the required $r=(1-v)^{-1}$. Off the interval,
$$
          \log\rho=v-0.95 v^2+\tfrac12\log(1-v^2)
                                  \le v-1.45v^2<\log(1.2)
$$
and near zero the same strict bound holds by smallness. It also holds for the reflected material, hence the room, and persists for the small pole bump separating the full cluster before scaling. In the meridian form in azimuth one, put $s=\rho^2/(1.2)^2$ and $\phi=\rho(1-s)(1-s/3)$. On $0<\rho<1.2$,
$$
 -\frac{(\partial_\rho^2+\rho^{-1}\partial_\rho-\rho^{-2})\phi}{\phi}
     =\frac{32/3-8s}{(1.2)^2(1-s)(1-s/3)}
                                    \ge\frac{32}{3(1.2)^2}>\frac{23}{4}.
$$
For compactly supported meridian tests away from the axis, divide the test by $\phi$ and integrate by parts with measure $\rho\,d\rho\,dx$. The remaining weighted gradient form is nonnegative. The azimuth-one core in **receiver** proves the same lower bound for the level used in scaling. The square of $b$ is precisely that level. Later corrections keep this chosen radius.

For (RG10) write $\nu_0=1+1/(4b^2)$. The terms through degree four of $T/\sqrt b$ are
$$
        (t^2-x^2)/2-\nu_0 x^2t^2/4+\nu_0 x^4/12.
$$
At $x=t=u/\sqrt2$ the quartic term is $-\nu_0 u^4/24$. Thus (RG9),(RG15) give
$$
     \alpha=0,\qquad d=\gamma=\nu_0/24,\qquad
               E=(1-23/(4b^2))/24>0.
$$
The real symmetric jet has constant $p=\sqrt b/2$ at $j=2$. Consequently (PC4) forces $15 W=V$ pointwise, with $V=1/4+b^2d/E>0$ constant. The $j=2$ operator is $-\partial_\theta^2$, and the $j\ge6$ operators are strictly positive. Therefore **the space of actual phases having full symmetric jets at every point of the circle is precisely the line of the real phase**. This proof ignores the distant exposed test, the topology of the room, all incident-to-plate estimates, all regularity budgets beyond smoothness, and even the higher wall coefficients. A second actual phase fails at a finite transverse degree somewhere on the circle.

In fact the following open condition on the local coefficients alone suffices:
$$
  E\ne0,\quad \inf W>0,\quad
  \inf(63W-V)>0,\quad \inf(15W-V)>-1.                             \tag{PC10}
$$
Here $E$ is nowhere zero. The mean-zero subspace has positive first form by the periodic Poincaré inequality. For all $j\ge6$ the whole form is positive. Hence (PC3) fails. This applies in a relative $C^5$ neighborhood of the actual examples, including walls there with nonconstant angular coefficients and without any symmetric phase prescribed. Actual legal nonrotational strips are obtained for example by adding a small $\cos(\theta)u^5$ term with cutoff, or a smooth nonanalytic angular coefficient of small norm times that same cutoff power. One can keep the **full doublet** by solving the three spectral equations through the same independent controls, by regularity of the full spectral matrix at the central configuration and persistence under small motions and finite realization. The controls are separated from this tube. For such last perturbations preservation of the observation equations is not asserted.

A $C^\infty$ compact family of legal configurations satisfying (PC10), with the exposed opening as above, has a positive minimum of the far-field difference norm. This is ordinary exterior Dirichlet continuity and compactness. In particular (TC11), on the part having a real symmetric jet, forces the cumulative critical sum to be bounded uniformly there even if the far point test is removed. Without any compactness, an individual such configuration cannot have the infinite critical sum and real symmetric jet together. It also cannot satisfy (10) of the task at one exposed point together with all real symmetric jets there, by the one-point criterion when invoked separately. The latter statement can instead be read with the full-circle averaged condition of the present proof, which independently suffices.

