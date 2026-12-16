# NFV42-6a. Positive terminal measure version of the constant-difference countertest

The density obstruction in NFV42-6 is not a consequence of choosing an isolated pole as terminal. In the **same nonphysical constant-radius model** one may require genuine natural-boundary loss at every point of an open interval, positive Brownian terminal mass, and finite input limits almost everywhere. The global physical hypothesis of continuation to a complete wall is still absent. In particular no local example below is a counterexample to N.

Use the shifted coordinates and exact Volterra maps of NFV42-6, on the upper half of a small ordinary disk, with ordinary base $s_0$ there and the same full-disk regular kernels. Take two disjoint countable dense sets on a smaller open interval of the diameter, enumerating their union as $r_j$. Choose positive weights $c_j$ with $\sum\sqrt{c_j}<\infty$ and use as the two entries at the root the sums
\[
                      F_b(s)=\sum_{r_j\text{ in set }b}
                                             \frac{c_j}{s-r_j}.
\]
The sums converge locally uniformly. At any one of these atoms $iy F_b(r_j+iy)$ tends to its own mass or to zero in the other component by dominated convergence. Corrections by any of the finitely many analytic Volterra kernels are $O(1+|\log y|)$ on such a vertical approach, since $|F_b(u+iv)|\le\sum c_j/v$. Thus after all tree transfers every fixed nonzero constant linear combination remains singular on a dense subset of the interval. In particular it has no analytic through-extension at any point of that interval. The common shifted upper halves, the graph zeros and the nonconstant projective derivative conclusions of NFV42-6 §3 follow in exactly the same mixed equation. For the independence argument there hold the other slot at its interior base and use the same vertical pole limits at dense atoms.

Here are terminal estimates. The positive harmonic function
\[
     H(s)=\sqrt2\sum_j\sqrt{c_j}\,
          \Re\!\left(e^{i\pi/4}(s-r_j)^{-1/2}\right)
\]
with arguments between zero and $\pi$ majorizes $\sum_j\sqrt{c_j}|s-r_j|^{-1/2}$ and hence each $|F_b(s)|^{1/2}$. On a small rectangle above a closed subinterval any of the regular Volterra corrections is bounded by $C(1+H(s))$. For a path first at fixed height and then vertically to $s=u+iv$, each pole contributes at most
\[
 C c_j\!\left(1+\log^+\frac{C}{|u-r_j|+v}\right),
\]
by integrating $((u-r_j)^2+t^2)^{-1/2}$ in $t$. The stated bound follows by the elementary logarithm bound by a multiple of the inverse square root on a bounded interval and boundedness of $\sqrt{c_j}$. Choose the rectangle and the connecting paths inside the analytic kernel disk.

Brownian motion in the upper half-disk from an ordinary point has strictly positive probability of exiting in the inner diameter interval, for example by ordinary harmonic measure on a half-disk. The positive harmonic process $H$ has almost surely bounded supremum up to exit by optional stopping at a high level and letting that level tend to infinity. On a final rectangle at an interior diameter exit, every transferred holomorphic entry is therefore bounded along the Brownian path. Its conformal clock is almost surely finite there, since a planar Brownian motion cannot remain bounded for infinite time. It has a finite limit. The actual coordinate clocks in the local model are identical translations of the starting clock. Countably many inner rectangles cover the interval. Thus finite limits and genuine failure of through-extension coexist with all exact cycle identities and with arbitrary finite girth and density.

Only the homogeneous local analytic structure has been tested. The planes, compact physical boundaries, unique exterior and global marked physical product are not supplied by these shifted local fields. In particular the extra condition excluding $x_i-x_j$ constant on a true edge remains essential to attempts using this local structure alone.
