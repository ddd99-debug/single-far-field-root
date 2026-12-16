# N135. Growth of both full scattered profiles under macroscopic changes of the first height

Use the unresolved physical single-puncture case of R2243, N119 and NDS-root. Here \(a=z+i\rho,\ b=z-i\rho,\ X=1/b\), as in NDS. The parameter \(t\) is a variable first height. On a lift of the reduced simultaneous curve \(D\) set
\[
 G(t,b)=\sqrt{t-b}\,s_\sigma(t,b),\quad H=G_t,\quad
 P(t,b)=\sqrt{t-b}\exp(\sigma ik(t+b)/2),\quad \sigma=\pm1.
\]
In each formula \(\sigma\) is fixed. We retain the two determinations by continuation in \(t\). The actual marked point has \(G(a,b)=-P(a,b)\). Put \(p(a)=-\sigma k\Im a/2\).

This estimate uses projected planar Brownian paths in \(a\) with displacements of the order of the first height. Thus it allows changes of argument of order one, with neither bounded length nor a thin tube imposed. It applies above arbitrary starting points with the initial cost charged explicitly.

Fix \(0<d<L<\infty\). Take scale \(s\to\infty\) and start over \(ds<|a|<Ls\) at a regular point of the projection. Stop the motion at departure from that band, or earlier. Fix \(C>L\) and \(C_*>2C+2\). Use \(\mathcal V=\{R<|t|<C_*s\}\) on the double cover of the punctured plane, \(R>4\), and \(\mathcal V'=\{R+1<|t|\le Cs\}\) there. For the moving parameter \(b\) choose a continuous square root along its path. Then \(\sqrt{tb}\) and \(\sqrt{t-b}=\sqrt{t}\sqrt{1-b/t}\) are well defined on the two-turn cone. This realizes both radial determinations, and \(a\) in this cone is transported on the actual root. Define
\[
  \delta_s=\sup_{D,\ |a|\ge ds}|b|,\qquad
  \eta_s=\sqrt{\max(\delta_s,s^{-1/2})/s}.
\]
By R2243, \(\delta_s\to0\); if needed take \(s\) so large that it is below \(1/2\). For this truncated cone, write \(D_{\mathcal V}(x,t)\) for intrinsic Euclidean distance. Use the smoothed weight below and set
\[
  E_0=\int_{\mathcal V}|H(t,b_0)|^4
     \exp(-4\eta_s \mathscr D(a_0,t))\,dA(t),\qquad
  M_0=\tfrac14\log(1+E_0).
\]
Uniformly up to the stopping time, in probability,
\[
 \log^+\!\sup_{t\in\mathcal V',\ |t|\le C s}
          ( |H(t,b(u))|+|G(t,b(u))| )
 \le \max\{M_0,0,\sup_{v\le u}p(a(v))\}+o(s).                         \tag{1}
\]
Here \(C>L\) is arbitrary and fixed. The estimate is simultaneous for both signs. Uniformly means that the positive part of the supremum of the excess divided by \(s\) tends to zero in probability, with estimates independent of the initial lift. At starts chosen from the NDS-04 tilted paths at scale \(s\), one has \(M_0\le \max(p(a_0),0)+o(s)\). Indeed the fixed exponential weight estimates there apply on both determinations up to \(C_*s\), choosing \(R\) here larger than the inner cutoff there. The fourth norm costs at most a polynomial area factor times \(\exp(\epsilon C_*s)\) relative to the fixed weight supremum, and \(\epsilon\) can be taken arbitrarily small after passing to the limit. In particular from the NDS horizontal starts the running barriers in (1) have zero initial cost at scale \(s\). Use regular starting points, available by that path construction.

## Proof

As in NDS-04, planar Brownian motion \(a\) lifts almost surely in this band to its stopping time. A death before exit would give a finite limit of \(a\), and a limit of the bounded time-changed planar Brownian motion \(b\), almost surely nonzero. The compact two-sheet cover of compact sets away from the missing coordinates and local normalization then permit continuation outside countably many polar exceptional values. Write \([a]\) and \([b]\) for the quadratic variations of the respective real parts in these conformal coordinates. The second may be computed in the \(a\) clock using \(|db/da|^2\). With \(\tau\) the stopping time,
\[
           {\bf E}[a]_\tau\le C_L s^2,\qquad
           {\bf E}[b]_\tau\le 4\delta_s^2.                             \tag{2}
\]
Both follow by optional stopping of the bounded real coordinates and their squares. No control of pointwise inverse derivatives has been presumed.

Use a nonnegative smooth planar convolution kernel of unit integral and radius 1 and smooth \(D_{\mathcal V}(x,t)\) in its center \(x\) at scale \(r_s=\eta_s^{-1}\). Since \(r_s\le s^{3/4}\), there is room at every center in the band. The local convolution is on an ordinary lifted planar disk contained in \(\mathcal V\). The resulting \(\mathscr D(x,t)\) differs from \(D_{\mathcal V}(x,t)\) by at most \(r_s\), its first \(x\)-derivatives are bounded, and its second derivatives are \(O(\eta_s)\) by the Lipschitz bound and differentiating the smoothing kernel. Thus for \(w=\exp(-4\eta_s\mathscr D)\), the ratios of first and second derivatives to \(w\) are respectively \(O(\eta_s),O(\eta_s^2)\).

Write \(\eta=\eta_s\), \(\|f\|=(\int_{\mathcal V}|f|^4 w\,dA)^{1/4}\) at the current center. For any single-valued holomorphic primitive \(Q\) on that cone,
\[
 \|1\|\le C\eta^{-1/2},\qquad
 \|Q-Q(a)\|\le C\eta^{-1}\|Q'\|.                                     \tag{3}
\]
The real cone distance balls have area bounded by twice the plane disk area by projection. Use the intrinsic unsmoothed exponential \(e^{-\eta D_{\mathcal V}}\) for fourth roots of the weight, changing norms only by a constant factor. To prove the second estimate take a path from \(a\) to each \(t\) at most 1 longer than the intrinsic distance. If \(x\) lies on the path, the weighted integral costs
\[
 e^\eta \int e^{-\eta D_{\mathcal V}(x,t)}\,|Q'(x)|e^{-\eta D_{\mathcal V}(a,x)}\,|dx|.
\]
One may use the straight segment if allowed, or replace the part through the circular hole by two tangent segments and a circular arc at radius \(R+1\) with radial connection to the endpoint if needed. It suffices that the excess length be bounded by a constant depending on \(R\), with the corresponding harmless change of \(e^\eta\). More explicitly, if the straight segment misses the enlarged hole and gives the required turn, use it. Otherwise use radial segments to \(R+1\) and a connecting arc of length at most \(4\pi(R+1)\). In the latter case any path either has argument change at least \(\pi\), giving length at least \(|a|+|t|\) by a crossing of the negative ray from \(a\), or has those endpoints connected by the usual chord passing within \(R+1\) of zero, so their plane distance is at least \(|a|+|t|-2(R+1)\). The same latter bound holds if the final point is in that circle.

Set \(f(x)=|Q'(x)|e^{-\eta D_{\mathcal V}(a,x)}\). For the part \(|x|\le 3/\eta\), area mean on a disk of radius comparable to \(\min(|x|-R,1/\eta)\) gives the bound
\[
          f(x)\le C\min(|x|-R,1/\eta)^{-1/2}\|f\|_4.
\]
Its path integral costs at most \(C\eta^{-1/2}\|f\|_4\). For a straight chord when it is used, distance to the origin at arclength \(l\) from its nearest point on the extended line is at least \(|l|\), and \(|x|-R\ge1\) on the chord. The other paths have only radial segments and a bounded arc. The output retains the factor \(C e^{-\eta|t|}\) from that inner part, giving the desired fourth norm. On the rest of the path first consider the points with \(C_*s-|x|<2/\eta\). The length from such a point to \(t\) is bounded by \(C'(C_*s-|x|)\), and this distance to the outer circle decreases with speed at least a positive constant along this last part. Indeed the optional radial route has this property, and on a chord from \(|a|\le Ls\) the outward radial derivative at \(x\) is \((|x|-\Re(a\bar x)/|x|)/|x-a|\), bounded below there. Area mean now gives
\[
 f(x)\le C'(C_*s-|x|)^{-1/2}
        \left(\int_{D_{\mathcal V}(t,y)\le C''/\eta} f(y)^4dA(y)\right)^{1/4}.
\]
After path integration the prefactor becomes \(O(\eta^{-1/2})\). Taking the fourth norm in \(t\) and using the ball area estimate yields \(C\eta^{-1}\|f\|_4\). On the remaining part area mean gives
\[
       f(x)\le C\eta^2\int_{D_{\mathcal V}(x,y)<1/\eta} f(y)\,dA(y).
\]
The path length spent in each such ball is \(O(1/\eta)\) by the bounded excess. The resulting output kernel is bounded by \(C\eta e^{-\eta D_{\mathcal V}(y,t)}\), with both integrals bounded by \(C/\eta\) by the area estimate. Hölder and integration prove (3).

For every fixed \(t\) the system on the actual curve has the differential
\[
        dH(t,b)=V(t,b)G(t,b)\,db,\qquad V=-k^2/4+1/(4(t-b)^2).
\]
There is no \(da\) term since \(t\) is fixed. No extra Itô term occurs on a holomorphic chart. The bound on \(V\), the value \(G(a,b)=-P(a,b)\), and (3) yield
\[
       \|VG\|\le C\eta^{-1} \|H\|+
                 C\eta^{-1/2}\sqrt{s}\,e^{p(a)}.                     \tag{4}
\]
All norms are finite by the subexponential strip estimates of NDS-03 on a finite angular range. They are locally bounded with all needed parameter derivatives on compact path pieces by the same estimates and Cauchy's inequalities.

Let \(D_0(u)=(1+C\eta^{-1/2}\sqrt s)^4 \exp(4\max(M_0,\sup_{v\le u}p(a(v))))\). This positive continuous process is nondecreasing. With \(E=\int |H|^4 w\,dA\), Itô's formula gives
\[
 d\log(E+D_0)
 \le d\log D_0+C(\eta^2\,d[a]+\eta^{-2}\,d[b])+dN,\qquad
 d\langle N\rangle\le C(\eta^2\,d[a]+\eta^{-2}\,d[b]).                \tag{5}
\]
Indeed the weight terms for \(E\) have drift bounded by \(C\eta^2 E\,d[a]\) and martingale size bounded by \(C\eta E\) against \(a\). The \(H\) terms have drift bounded by \(C E^{1/2}\|VG\|^2d[b]\) and martingale size \(C E^{3/4}\|VG\|\) against \(b\). The cross term is bounded by the sum of these drift bounds by the quadratic variation inequality. Use (4), the negative sign of the log correction, and \(dD_0/(E+D_0)\le d\log D_0\). The computation can be localized to compact lifting charts with bounded norms and integrated first in \(t\) on compact sets, then passed by the exponential weights and the local bounds.

By (2) the expected total clock on the right of (5) is bounded by
\[
            C(\eta^2s^2+\eta^{-2}\delta_s^2)=o(s).
\]
Maximal inequality for \(N\) and Markov's inequality for the increasing terms give the required uniform error. Since \(E(0)\le D_0(0)\), using (3) for \(G\) as well gives (1) by area mean on interior disks of fixed radius. The weight removal for \(|t|\le Cs\) costs \(O(\eta s+1)=o(s)\) in logarithm. This proves (1) without an assumption on the number of turns of either coordinate.

In particular at each visited \(b(u)\), all joint first heights \(t\) with \(R+1<|t|\le Cs\) obey \(p(t)\le\max(M_0,0,\sup_{v\le u}p(a(v)))+o(s)\), simultaneously. This compares imaginary parts with a *running* bound. At an earlier large crest the initial price may also be large. The estimate does not ensure a nonempty joint fiber of moderate size at a null-series maximum or prohibit a second physical wall. An arbitrary smooth supplement to the incidence would enter (4) at its actual growing value and would also alter the lower test of \(G\) on the whole fiber. The plane-only form of these two steps is essential.
