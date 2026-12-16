# NDT44-05. Physical slope recurrence, moving targets and failure of bounded characteristic

Use NDT44-04. The same two unbounded upper limits occur for the physical velocity
\[
                      r=\frac{dc}{da}
\]
along a nonlattice event. Moreover the following is necessary there.

1. For every fixed meromorphic function $f$ of the lifted data with $\log^+|f|=O(g(C))$ along the event, and each fixed $K>0$, $|r-f|<|C|^{-K}$ at arbitrarily late times almost surely. The assertion is simultaneous over any fixed countable such family of tests. The same holds for $1/r$. For instance one may use Laurent polynomials of the two highs with bounded holomorphic coefficients in the two lows.
2. In any final chart domain where the nonlattice event has positive transformed probability of surviving to the end, $r$ cannot have a positive harmonic majorant for $\log^+|r|$. In particular, if $r$ is holomorphic there, it cannot be of bounded characteristic in the sense of admitting such a majorant. For meromorphic $r$, even a representation as a quotient of bounded holomorphic functions rules out that surviving event.
3. On the path, each fixed compact nonpolar subset of the complex slope plane is met at arbitrarily late times a.s. The same holds for its reciprocal slope, or the difference from any one test in assertion 1. It is not asserted that the path hits a prescribed point.

## Physical test

Use the argument of §1 of NDT44-04 with $r$ now physical. Failure of either unbounded upper limit implies $|\log|r||\le K g(C)$ eventually on a positive subevent if needed. In the clock argument of §2 of that note use physical positions, beginning at input disk depth logarithm $j$. The physical input drift variation and square root of clock are $\le\exp(-j+O(j^{3/4}))$ under the conditioned input motion by the same Cayley and cone estimates. The target $c$ must move at least $\exp(-B_m-O(B_m^{3/4}))$ before its disk position leaves the fixed fractional-depth disk there. This follows from the two-sided bound for $|\psi'|$ of NCY43-14 at the center and Koebe distortion, or the quarter theorem on the disk. As in NDT44-04, until that exit $g(C)\le K_0(1+n_0)$ in terms of the initial $n_0=g(C)$. Stopped isometry and the drift estimate give $j-B_m\le K_1(1+n_0)+O(j^{3/4})$ using $B_m\le j+O(1)$ by expansion. Thus the analogue of (4) there is
\[
                        b-b_m=O(n+b^{3/4}),\qquad n=\log W .
\]
It passes to the siblings exactly as there. It is $o(b)$ initially, so the fixed-parameter stage gives $\log b\sim n$ as in §4 of that note. After this it is within NCY43-22 (1). This proves the physical unbounded upper limits without silently comparing physical to disk derivatives by a polynomial in the heights.

## Recurrence

In general, on an actual surviving tail suppose $u$ is a nonzero meromorphic scalar and $\log^+|u|/g(C)$ has infinite upper limit. Then the same is true of $\log^-|u|/g(C)$. Indeed otherwise $K g(C)+\log|u|$ is eventually positive, and its ratio to $g(C)$ has finite limit by the positive harmonic likelihood argument in NDT44-04 §1 on the corresponding open domain avoiding zeros and poles. All tests use countable restarts. Applying this to $r-f$ proves assertion 1 by the triangle inequality and $g(C)=\log|C|+O(1)$. The proof for $1/r$ is identical. The zero-germ exception to applying the likelihood argument cannot carry the event since $f$ has the stipulated growth.

For assertion 2 a positive harmonic majorant gives precisely a forbidden bounded upper limit by the same ratio argument. If $r=u/v$ with $u,v$ bounded holomorphic and $v$ not identically zero, use $-\log(|v|/M)$ for fixed $M$ larger than both bounds, on the domain with the zeros removed. They are polar and are avoided on compact motion portions. More generally the argument permits a majorant off an arbitrary removed discrete exceptional set when the path stays in the remaining region.

For assertion 3 let $K_0$ be a compact set of positive logarithmic capacity in the finite plane. Use a probability $\tau$ supported there with
\[
          H(w)=C_0+\int\log|w-z|\,d\tau(z)>0
                             \quad(w\notin K_0)
\]
for a fixed large $C_0$. Here is one construction without any regularity assumption on the compact set. Take a probability on it with finite logarithmic energy. Its potential with kernel $\log^+(1/|w-z|)$ is finite almost everywhere for that probability. Restrict and renormalize to a compact subset of positive mass where this potential is bounded. At other points the renormalized potential is bounded by its uniform bound on that subset plus $\log 2$, by choosing a nearest support point and the triangle inequality. This gives the stated function, harmonic off $K_0$, and $H(w)=\log|w|+O(1)$ at infinity. If the scalar $r$, $1/r$ or $r-f$ avoids $K_0$ on a final tail, its composition with $H$ on the open avoidance region, with poles removed, is a positive harmonic function there. Its likelihood ratio would bound the positive log divided by $g(C)$, impossible. This proves the assertion.

For a single edge of NDT44-02 these are statements about the actual meromorphic ratio $J/D$ of the continuous two-entry equation and its differentiated mark at the two ends. Thus any estimate that bounds this ratio after a Möbius change, or controls one inverse disk with a polynomial loss in physical height for every late point, would suffice. A bound on $J,D$ separately of exponential size, such as NDT44-03, still permits the above recurrence. No exclusion of that recurrent alternative is claimed.