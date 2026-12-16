# NRV-3. A strict failure of adding two terminal price bounds

This is a potential-theoretic countertest to one proposed inference in N165, N167 and the reverse coupling. The model has no Helmholtz field or compact zero walls. It does not disprove any original physics assertion.

First observe a restriction on a direct reverse proof in the true Green setting. Fix an even lift $e$ over $a$ which differs from the odd lift $x(z)$ at the current state. Suppose the marked state survives in reverse projection until a designated real charge is reached. The odd lift survives to the hit. The chosen inverse element $e$ **cannot** survive to that hit as a point of $X$. Indeed the charged $a$ then has only one lift. Equality of the two inverse elements there would give their equality at the starting point by reversing the common path. This applies even if the identity of the active price label changes in the meantime. In particular the event requiring a correction at a prior loss in the harmonic-label version of NOL-2 is necessary for every contributing path of this kind.

## Test of a weaker purely local proposal

The following conditions alone do not imply that a common terminal label of two coincident projected germs pays their sum in N165.

* Both histories use a common conformal projected Brownian clock and common positive harmonic odd heights. Their minimum $m$ has the true tie charge $2|\partial_n g|\,ds$. At any ordinary point of designated charge only one history is charged.
* Each history has an individual positive superharmonic price bounded by $m$, equal to $m$ near its own charge, dominating the minimal potential of that charge. Even the sum of potentials is bounded by $m$ on the common chart.
* In a terminal neighborhood a single positive harmonic height $g_e$ dominates both prices. Both histories and this label die at exactly the same time on the accepted terminal paths.

Here the endpoint is a smooth projected boundary and the inequalities are strict on a neighborhood at ordinary positive harmonic measure. Failure occurs also with compactly restricted source arcs.

Write $z=x+iy$ and take the strip $0<y<2$, with the same projected germs in both copies. For example the second local projection can be $2i-z$, giving $c=-\bar z$ at $y=1$. Take odd heights $y,2-y$ and $m=\min(y,2-y)$. Delete the closed half-line $y=1,\ x\ge0$ from copy one, and delete $y=1,\ x\le0$ from copy two. In each copy charge its surviving open half-line at density $2\,dx$. The two projected charge sets are disjoint. Near $y=0$ use $g_e=(11/20)y$ on a common open half-disk with center $0$ on the boundary. On tails staying there until exit across the real axis all lifetimes coincide, and the common harmonic height dies. The tails may be chosen in an arbitrarily small such half-disk.

On $0<y<1$ let $h_1$ be the harmonic measure of $y=1,\ x<0$, and $h_2$ that of its complement on the upper line. Extend each by reflection in $y=1$ to the corresponding slit strip, giving it value $1$ on its surviving open half-line. Define
\[
                          \lambda_i=\min(m,1.04 h_i).
\]
These are positive superharmonic on the respective domains. On a neighborhood of each interior point of the surviving half-line $\lambda_i=m$ since $1.04 h_i>1$ there, so there is no gluing issue for the half-strip definitions. The price dominates the minimal potential by comparison on exhaustions. Since $h_1+h_2=y$ on the lower strip, reflection in $x=0$ gives $h_i(iy)=y/2$ there. Odd harmonic reflection across the lower boundary shows the ratios $h_i/y$ extend continuously near $0$ with value $1/2$. Thus both $\lambda_i$ are strictly below $g_e$ in a small half-disk.

On the lower strip the minimal potential in copy one is
\[
           v_1(z)=\operatorname{Im}
                  \left[z-\frac2\pi\operatorname{arsinh}(e^{\pi z/2})\right].
\]
Choose the analytic branch from positive real arguments. Use its reflection about $y=1$ above, and reflect left-right for $v_2$. To check this, the complex derivative inside the imaginary part is
\[
                    1-e^{\pi z/2}/\sqrt{1+e^{\pi z}} .
\]
Along $y=1,\ x<0$ its real part is one, giving the normal derivative jump $-2$ upon reflection. On $y=1,\ x\ge0$ the imaginary part of the inverse hyperbolic sine is $\pi/2$ on approach from below, giving zero trace there, including the tip. At $y=0$ the trace is zero as well. On the left the potential tends to $y$ in the lower strip and on the right to zero. This bounded solution is nonnegative by the lower-strip boundary values and is the minimal potential. Indeed the difference from the minimal potential is bounded harmonic, with zero limit on the finite boundary by domination, and the horizontal sides of the full strip already force a finite Brownian lifetime almost surely. In particular $v_i\le\lambda_i$.

On the common lower strip $v_1+v_2\le y$ by the bounded harmonic comparison with the boundary data. The bottom trace is zero, while on the top only one potential can be positive and it is at most one. Reflection gives the common bound $v_1+v_2\le m$ on both strips. But the two inward derivatives at $0$ add to
\[
                       2(1-1/\sqrt 2)=2-\sqrt2>11/20 .
\]
It follows by smooth boundary reflection that $v_1+v_2>g_e$ throughout a sufficiently small lower half-disk adjacent to $0$ (in $y>0$).

Finally restrict the two charge intervals to $[-N,-1/N]$ and $[1/N,N]$. The prices still dominate the new minimal potentials, which increase to the displayed ones. Their lower-strip harmonic restrictions extend by odd reflection to every small disk at $0$. The extended functions converge in $C^1$ on smaller disks by boundedness, harmonic compactness and pointwise convergence in the upper half. The strict inequality therefore holds for the compact charges as well, for some large fixed $N$ on a small open terminal neighborhood. The projected cut tips and compact charge endpoints have zero hitting probability and need no additional term.

The model captures the local price and tie inequalities only. Its heights are harmonic charts, not the global physical Green function, and the charts are not relative homology classes of the actual Riemann integrals. Additional information of that kind could matter. In particular there is no implication that this countertest is realized by the pure incidence, by a mixed incidence or by any obstacle. It rules out proving the combined even-label estimate merely by adding the local N167 bounds and using the common odd price.
