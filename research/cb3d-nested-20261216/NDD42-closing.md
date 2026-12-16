# NDD42-04. A hyperbolic access from compact exponential paths, without finite trace limits

Take the one-sheet through system of NBC41-01. Restrict first to compactly buffered physical coordinate charts, step and inverse together, with terminal centers in a compact subset of $L\cap K^\circ$, uniform upper and lower derivative and upper second-derivative bounds, and uniformly analytic scalar transfer kernels on separated disks. The ordinary-anchor regular additions of the equations need only exist individually, with no bound at the boundary. Their radii must cover the indicated disks; this is supplied by the finite chart restrictions with ordinary interior anchors. Moving an anchor on a component changes the regular term by a full analytic addition.

## 1. Closing by terminal component rather than by limiting position

For fixed $\delta>0$ choose a small physical radius $R>0$ depending on the buffers and derivative bounds and on $\delta$. Choose finitely many disks $B(b,R)$ whose central disks $B(b,R/16)$ cover the centers. A vertex can be labeled by such a disk and the component of $D\cap B(b,R)$ containing its final path. This is a countable label, tested by containment of a final segment, not by the bare plane point. Suppose paths under consideration use only finitely many labels.

If words of arbitrarily large length $n$ have log derivative at most $-2\delta n$, a hyperbolic access as in NDD42-01 exists. More precisely it is obtained in a labeling disk by a subword of one of these words. Inversion allows the same conclusion from positive growth on the symmetric system.

Indeed, for log derivative prefix sums $S_j$ from such a word, scan $S_j+\delta j$ from the right and keep all strict new minima including the rightmost index. There are linearly many because the increments are bounded and the drop in scanning to zero is at least $\delta n$. At each retained index the products on all prefixes starting there are at most $e^{-\delta l}$ for prefix length $l$. Take two retained indices with the same label and order separation arbitrarily large. The subword $h$ between them is univalent on the whole closed labeling disk with open buffer and has Lipschitz constant at most $2e^{-\delta l}$ there. This follows from the distortion induction of NBC41-03 (3) on a radius $2R$ about the first terminal center. Each intermediate image disk stays in the full chart for that step. In particular $h$ maps the entire closed labeling disk strictly into itself for large $l$.

Let $P$ be the indicated component at the common label. Successive component continuation NBC41-01 gives
\[
                 h(P)\text{ a component of }D\cap h(B(b,R)),
                                \qquad h(P)\subset P .
\]
This holds even though the observed paths need only agree on some final segment. It implies $h$ carries $\partial P$ inside the labeling disk to the missing set: the image of such a boundary point is in the interior of the image disk, lies in the closure of $h(P)$ and cannot belong to the open set $D$ by the component equality and injectivity. It is also a boundary point of $P$, since it lies in the closure of $h(P)\subset P$. In particular the fixed point $p$ of the strict contraction belongs to $L$, by iterating the original terminal point. The product derivative at this fixed point has modulus strictly between zero and one.

Use a sufficiently small Koenigs disk about $p$ and write $h(z)=\lambda z$ there. All sufficiently late $h^l(P)$ lie in this disk and are nested and nonempty. They select one component $W$ of the intersection with $D$. Applying the full component rule inside the chart gives $\lambda W$ a component of $D\cap\Delta_{|\lambda|R'}$ if $R'$ denotes the new radius. It meets $W$ by the nested images, so $\lambda W\subset W$. The same holds on all smaller copies. The graph equations on this component are genuine continuations from the original word: $W\subset P$, all intermediate images stay in the chosen charts and the component continuation can be applied to every smaller disk. Centering at ordinary interior anchors supplies (1) of NDD42-01. The fixed point need not have been a charged angular vertex. The proof gives an **analytic** return relation at that access, with the actual two-entry input.

## 2. Consequence on systems without any such access

Suppose there is no such analytic return, including at an uncharged fixed point reached as in §1. This is more restrictive than absence on almost every vertex. For any fixed $\delta>0$ one may retain as much of the finite incidence charge as desired while restricting to finitely many labels at the radius needed for $\delta$. Use the countable component test and increasing restrictions at both ends of every edge. On that restriction
\[
             C_\delta^{-1} e^{-2\delta n}\le |T'|
                         \le C_\delta e^{2\delta n}                  \tag{1}
\]
at the start of any length-$n$ word. Otherwise §1 applies; the finitely many small lengths use the uniform derivative bounds.

Consequently in this alternative the geometric part of NBC41-05, including exponentially many near-identity maps on a common component if the integrated bound fails despite its finite hypotheses, needs **no finite trace limits**. More explicitly, for any desired small $\epsilon>0$ apply (1) with $\delta=\epsilon/2$, keeping charge above $(1+e^h)|\beta|$ for a fixed $h>0$ smaller than the original excess allows. Use the uniform data and positive-price cutoffs of NBC41-05 as regards geometric charts, kernels and finiteness of the incidence lists. Its §1 counting argument gives a typical vertex with exponentially many distinct words. NBC41-02 for the zero test function gives the required thick portions there. The box argument and component calculation of NBC41-05 §3 apply unchanged.

The resulting local returns still have, in the scaled coordinates of NBC41-05, the form
\[
                    G(p(u))=G(u)+A(u)+\int_{u_0}^u K(u,t)G(t)\,dt,
                            \quad \|K\|\le e^{-\epsilon n}.           \tag{2}
\]
Here $G$ denotes the scaled original trace as in that note, not the transformed input of NDD42-01. Keep the common phase when grouping the words. In the proof by composing the Volterra equations, the analytic kernel bounds use only the derivative factors and the original kernels. Changing anchors to the common **interior** ball and matching the images gives analytic regular terms on the whole smaller disk by actual compact path continuation for each finite word. The bound on $K$ is unchanged. Inverting the self-kernel uses a uniformly convergent series on the full disk. Without trace limits this proof gives no common bound on the regular additions $A$, a distinction needed in the next note.

When hyperbolic accesses do exist the two alternatives above do not eliminate their measured basins. A strictly contracting map agreeing with an ordinary interior germ on one part of the disk was not presumed to act on the entire singular set.
