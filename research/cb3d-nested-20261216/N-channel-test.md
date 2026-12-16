# N374. A Brownian crossing of a very small holomorphic sublevel

In a half plane let $w=R\exp(v)$, $0<\Im v<\pi$. Fix $0<\delta\ll1$, and let $f$ be holomorphic with $|f|\le1$ in
\[
        -1<\Re v<2,\qquad \delta/100<\Im v<\pi-\delta/100.
\]
Suppose $\log(1/|f|)\le D$ at some point of a fixed compact disk in the middle of this rectangle, independent of $\delta$. For $D/T$ sufficiently small, ordinary Brownian motion started at $|w|\le R$ reaches $|w|=2R$ before real axis exit with
\[
       |f(v)|\le e^{-T}
\]
whenever $0<\Re v<\log2$ and $\min(\Im v,\pi-\Im v)>\delta/50$ on this crossing, with probability at most $C\exp(-c/\delta)$. Constants are absolute for the chosen compact disk. A motion stopped earlier may be completed.

## Proof

Use the $v$ clock. From the test point the probability of hitting any compact subset of the specified sublevel in the rectangle before rectangle exit is at most $D/T$ by the nonnegative superharmonic function $\log(1/|f|)$.

Fix one successful continuous crossing, and a grid of real parts between $1/5$ and $1/2$ of spacing $L\delta$ for large fixed $L$. Call a first hit of a grid line high if its distance $h$ from the nearer edge of the full strip is at least $\delta$. Retain the piece of path from each high hit to its first displacement $h/32$. This is a compact connected set in the sublevel, since the path must continue to the outer rim. From the test point its hitting probability before rectangle exit is at least $ch$. Indeed one can reach the disk of radius $h/128$ at that hit with probability at least $ch$. For small $h$, the rectangle Green function with pole at the test point is bounded below by $ch$ at the center by comparison in a fixed half-disk on the flat side with harmonic data on a central part of the semicircle. Constants are uniform by an interior Harnack chain and the flat-side derivative bound for these fixed data. On the small disk boundary the Green function with pole at its center is bounded above by a constant by half-plane comparison, so Green symmetry and stopping give the lower bound. A loop enclosing the hit between radii $h/96$ and $h/32$ then hits the piece with fixed positive probability by Brownian scaling, e.g. following a narrow circular tube more than one turn with an initial crosscut and a transverse final crossing. If already inside the small disk, use this loop directly. Heights bounded below use only compact interior estimates. For $D/T$ small no high hit above $1/100$ is thus possible.

On each side of the strip select high hits in decreasing order of $h$, keeping disjoint horizontal intervals of radii $h$ about their real parts $b$. From the test point the chance of hitting the union of their pieces is at least $c\sum_i h_i$. Indeed from any point $z$ at distance $y$ from that side the chance of hitting piece $i$ is at most
\[
         C\,\frac{yh_i}{(y+h_i)^2+(\Re z-b_i)^2}.
\]
Outside the disk of radius $h_i/32$ use the half-plane Green function at the center, bounded below on the disk boundary. Its formula is a constant times $-\log(1-u)$ for $u$ equal to four times this fraction, bounded away from one outside the disk. For an inside start increase $C$. Each fraction is bounded by a constant times the integral of the Poisson kernel from $z$ over the corresponding disjoint interval. Thus the expected number of different pieces visited is bounded by a constant times the probability of any visit, by strong Markov at first hit. The separate lower bounds give the claim. The pieces are fixed for this test motion.

Consequently $\sum_i h_i\le C D/T$ on the two sides together. Each high line has its real part within twice a selected interval radius of that center. Since $h_i\ge\delta$, at most $C D/(T\delta)$ lines are high. For $D/T$ sufficiently small relative to the fixed $L$ at least half are shallow. From a shallow first hit reaching the next line before strip exit costs at most $C/L$ by comparison with a half-disk on the nearer edge. Strong Markov at successive first hits of lines in the completed motion, and a union bound over at most $2^J$ choices of a shallow subset of $J$ lines, give $2^J(C/L)^{J/2-1}$. Fix $L$ sufficiently large. This proves the assertion with arbitrary backtracking.
