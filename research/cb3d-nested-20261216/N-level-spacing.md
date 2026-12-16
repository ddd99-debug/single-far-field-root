# N139. Time between first exits of nested planar sets in a small disk

This lemma does not require smooth level curves, simple connectivity or estimates on their length. It is used with the actual scattered profiles as functions of the common opposite variable in the one-puncture case.

Let \(D_0\subset D_1\subset\cdots\subset D_N\) be bounded open sets in a disk of radius \(\delta\) about 0. They need not be connected. Suppose every component of the complement on the sphere contains 0 or infinity. Start ordinary planar Brownian motion at \(x\in D_0\); let \(\tau_j\) be its first exit from \(D_j\). For \(l>0\), some absolute \(C,\gamma>0\) give
\[
 \frac1N \sum_{j=1}^N {\bf P}\{\tau_j-\tau_{j-1}\ge l^2\}
  \le C\left[\left(\frac{\delta}{Nl}\right)^\gamma
            +\frac{1+\log^+(\delta/l)}N\right].                       \tag{1}
\]
In particular for \(N\) comparable to \(s\to\infty\) and \(\delta=o(1)\), the time between successive exits is \(o_{\Pr}(s^{-2})\) at a uniform random index. The scaling is stronger than dividing the expected total exit time by \(N\).

## A local Green bound summed over all the layers

Write \(G_j\) for the Brownian occupation Green kernel of \(D_j\), zero off the domain, and \(\omega_j^x\) for the law of the exit point from \(x\). For \(R\le 2\delta\) put \(A_R=\{R\le |w-x|<2R\}\). Then
\[
   \sum_{j=1}^N\int_{A_R}G_j(w,x)\,d\omega_{j-1}^x(w)
                    \le C(1+\log^+(\delta/R)).                       \tag{2}
\]
Indeed stop first at a circle centered at \(x\) of radius between \(R/4,R/2\), or at the earlier exit. On \(A_R\) the latter exit contributes nothing. The law at the circle on surviving paths is bounded by uniform measure there. Averaging the radius with area weight over that annulus \(B\) bounds the exit law on \(A_R\) above by
\[
          C R^{-2} \int_{B\cap D_{j-1}}\omega_{j-1}^z\,dA(z).
\]
The same argument for occupation at \(w\in A_R\), by the Green representation in the starting variable, bounds \(G_j(w,x)\) by \(C R^{-2}\int_{B\cap D_j}G_j(w,y)dA(y)\). It is valid also on internal exit sets since the Green kernel is harmonic in the starting disk off its pole, or by the killed Brownian decomposition for \(G_j\). Combining the two bounds gives an integral against the differences
\[
 \int G_j(w,y)\,d\omega_{j-1}^z(w)
                     =G_j(z,y)-G_{j-1}(z,y)
\]
for almost every \(y\) and \(z\in D_{j-1}\), by the occupation identity at the earlier exit. Extend the integration over both copies of \(B\) by nonnegativity of the differences. They telescope. The resulting double average of \(G_N(z,y)\) is bounded by the right side of (2) by the disk Green bound \(C\log(4\delta/|z-y|)\) on the containing disk. Thus arbitrarily small initial conformal radii impose no logarithmic cost at a distant annulus.

## Exits with room to move

At each \(j\) consider exit points \(w\) of \(D_{j-1}\) with
\[
                  \operatorname{dist}(w,D_j^c)\ge r .
\]
For any \(0<r\le \delta\),
\[
      \sum_{j=1}^N {\bf P}\{\operatorname{dist}(B_{\tau_{j-1}},D_j^c)
                                      \ge r\}\le C\delta/r .           \tag{3}
\]
Here \(B_u\) denotes the planar Brownian motion. To see this, partition each dyadic annulus \(A_R\), \(r\lesssim R\le 2\delta\), into at most \(C(R/r)^2\) sets of diameter at most \(r/4\). A cell has such good points at at most one step, since every later exit lies outside the earlier enlarged set \(D_j\). Let \(m\) be their \(\omega_{j-1}^x\)-mass in one cell. For any good point \(w\) there, \(G_j(w,x)\ge c m\). In fact the nonnegative Green function with pole at \(w\) is excessive for killed motion, so its value at \(x\) is at least its expectation at the earlier exit, and on this cell it dominates the disk Green kernel with center \(w\) and radius \(r\). This last kernel has a uniform positive lower bound on the indicated near points. The supermartingale inequality follows by stopping on inner exhaustions and Fatou, also for nonsmooth domains. Thus (2) bounds the sum of \(m^2\) on this annulus by \(C(1+\log^+(\delta/R))\). By Cauchy–Schwarz its contribution to (3) is at most \(C(R/r)\sqrt{1+\log^+(\delta/R)}\). Summing the dyadic annuli gives (3); the remaining inner disk of radius \(O(r)\) is covered by a fixed number of cells with total cost at most that number. For \(r>\delta\) the mass is zero.

## Small distances and the possible inner hole

Take \(0<\lambda<1/16\) and \(r=\lambda l\). Except for (3), there is a complementary point within \(r\) of \(w=B_{\tau_{j-1}}\). If \(w\notin D_j\) the time increment is zero. If the complementary continuum through the nearby point has a point at distance at least \(l/2\) from \(w\), the conditional probability of remaining in \(D_j\) for time \(l^2\) from \(w\) is at most \(C\lambda^\beta\) for some absolute \(\beta>0\).

Here is an elementary justification. On reaching radius \(q\) about \(w\), planar Brownian motion has probability at least \(p>0\), independent of the first angle and scale, to form a closed subloop winding around \(w\) inside \(q/2<|z-w|<4q\) before hitting radius \(4q\). One can prescribe a narrow tube about a radial outward start, one positive turn and a transverse crossing back through the initial radial segment. In a small rectangle the first portion crosses between its radial ends and the last between its transverse ends, forcing intersection by planar separation. Take the tubes small enough to give a full turn to the closed subpath. The event of uniform approximation to this piecewise smooth path has positive probability by Gaussian increments and the Brownian small-ball probability on a fixed time interval. The continuum must meet any such loop. Applying the strong Markov property at successive radii in ratio 8 from \(4r\) up to \(\sqrt\lambda l/8\) gives a power bound for reaching \(\sqrt\lambda l\) without hitting the continuum. Staying inside that last radius for time \(l^2\) has probability \(O(\lambda)\) by the disk exit expectation. Adjust constants for bounded ratios of the radii.

In the remaining case the continuum must contain 0 and lie inside distance \(l/2\) of \(w\), so \(|w|\le l\). For any such start,
\[
 l^2\,{\bf P}_w\{\tau(D_j)\ge l^2\}
       \le C\,{\bf E}_w\int_0^{\tau(D_j)}
                                {\bf1}_{|B_u|\le4l}\,du .
\]
Indeed stop at the earliest of time \(l^2\), exit from \(D_j\), and exit from the disk \(4l\). If the disk exit comes first the displacement is at least \(3l\), so its probability times \(l^2\) is bounded by a constant times the expected stopped time by the martingale isometry. If time \(l^2\) comes first use that time itself. The occupation intervals between consecutive exits do not overlap. Thus the sum of all these probabilities is at most \(C(1+\log^+(\delta/l))\), by integration of the containing disk Green function over \(|z|\le4l\), uniformly in the initial point.

Combining and dividing by \(N\) gives (1) by choosing \(\lambda\) of order \((\delta/(Nl))^{1/(1+\beta)}\) when this ratio is small and using the trivial probability bound otherwise.

## Sublevel sets

For a continuous subharmonic function \(u\) on the punctured disk, the open sets \(\{0<|b|<\delta,\ u(b)<h\}\) satisfy the complementary hypothesis. From any complementary point in the open annulus, each connected component of \(\{u>h-\epsilon\}\) containing that point approaches the outer circle or 0 by the maximum principle. Its closure on the compact disk is connected. Decreasing \(\epsilon\) gives nested closures, whose intersection connects the point to at least one of the two excluded pieces and is complementary by continuity. This also handles irregular levels. A continuous norm of a locally holomorphic vector of functions, with norm invariant under sheet permutations, is one such \(u\) by the triangle inequality and the local mean property.
