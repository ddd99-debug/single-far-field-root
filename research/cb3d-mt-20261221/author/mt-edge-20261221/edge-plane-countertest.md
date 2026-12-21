# A flat mirror pair on the full local fluid union

This is an author countertest derived from the sector mechanism in R621, *A nonremovable smooth transverse crossing along a complete closed circle for the three-dimensional Helmholtz equation*. Here the geometry has a straight rim, mirror exchange, exactly planar wall jets and a scalar slope one. It tests the local argument. It is not a legal scattering counterexample.

In the coordinates of **edge-plane-order.md**, put
$$
     z=(a+u+i(a-u))/\sqrt2,\qquad
     B(a,u)=au+\Re\exp(-z^{-\mu}),\qquad 0<\mu<2/3 .
$$
Define the power on the sector $|\arg z|<3\pi/4+\delta$ with sufficiently small $\delta>0$ so that $\mu(3\pi/4+\delta)<\pi/2$. The sector contains the angular closure of $\{a>0\text{ or }u>0\}$. The exponential and each fixed derivative decay faster than every power of $|z|$ uniformly there, since $\cos(\mu\arg z)$ stays strictly positive. The map $(a,u)\mapsto(\Re z,\Im z)$ is orthogonal and the exponential holomorphic on the sector. Consequently $B$ is harmonic there, and real and invariant under exchanging $a,u$, which conjugates $z$. In three dimensions
$$
                            U=e^{iks}B
$$
solves the exact Helmholtz equation and is mirror even. Its two real quadratures are linearly independent on every open fluid set, since the phase varies with $s$.

For locating the zero curves only, extend the flat term smoothly across the missing sector by an even angular cutoff supported within the displayed sector and equal to one on a smaller closed sector still strictly containing the angular closure of the two limiting half-planes. Smoothness at zero follows from all-order decay of the derivatives. The extended function has leading term $au$. In the cone near $a=0$ put $a=t u$ and divide by $u^2$. The result is $t$ plus a smooth flat correction, so its zero set is a smooth graph $a=H(u)$ flat at $u=0$. The other graph is $u=H(a)$ by exchange. Outside these two cones the quadratic term stays away from zero after division by $a^2+u^2$. Thus these are exactly the two zero curves near the vertex. Both complete graph patches and their open local fluid union $\{a>H(u)\text{ or }u>H(a)\}$ remain where the cutoff is one by flatness. Taking the product with a neighborhood in $s$ gives the two smooth wall patches. The solution has the genuine zero traces on them, with no equation asserted where the cutoff is active. Its fixed real projection at $s=0$ has pressure first term $u$ on the first wall. The formal series of $U$ is $e^{iks}au$, so both quadratures give a formally odd second reflection. The first mirror normal reading vanishes on the entire local mirror patch by actual evenness.

To compute the order reversals, on $a=0$ and $u>0$ the argument of $z$ is $-\pi/4$ and on $a=0,-u<0$ it is $3\pi/4$. Thus, for $\theta=\pi/4,3\pi/4$, write
$$
    E_\theta(u)=e^{-u^{-\mu}\cos(\mu\theta)}
                         \cos(u^{-\mu}\sin(\mu\theta)).
$$
For the upper graph at $u$ and $-u$, the implicit equation and the mean value theorem in $a$ yield
$$
 H(u)=-\frac{E_{\pi/4}(u)}{u+O_N(u^N)},\qquad
 H(-u)=-\frac{E_{3\pi/4}(u)}{-u+O_N(u^N)} .
$$
The derivative errors hold for every fixed $N$ by the sector bounds and flatness of the graphs. Since $\cos(3\pi\mu/4)<\cos(\pi\mu/4)$, along sequences where $\cos(u^{-\mu}\sin(3\pi\mu/4))$ equals $+1$ or $-1$ the second numerator strictly dominates the first. The difference $H(u)-H(-u)$ therefore changes sign in every neighborhood of zero. This agrees with the mandatory reversal theorem and shows the local hypotheses alone can accommodate exactly that alternative.

Finally this separated example cannot itself agree on any open set with a true single-plane total in a connected exterior. The identity $(\partial_s-ik)U=0$ would continue throughout that exterior by analyticity and commutation with Helmholtz. At infinity the outgoing derivative decays, so the unit incident direction must be the positive $s$ direction. The outgoing remainder then satisfies the same first-order identity, and decay along each infinite positive $s$ half-line outside an enclosing ball makes it zero on an open set. It vanishes throughout the exterior by continuation, contradicting the true wall trace of a unit plane. This last argument uses a special identity of this countertest, not a consequence of the general flat jet hypothesis.
