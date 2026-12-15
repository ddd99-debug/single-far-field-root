### 3. Reduction to a crossing and choice of normalization

Suppose (1) fails for a sequence \(\eta_n\downarrow0\) and distinct matching pairs. In the central half of the height range there is a point of \(K_n\) at radius \(\le\eta_n L_n\). Moving out at that height to the last point of \(K_n\) before the clear annulus gives a point on \(\partial E_n\), hence on at least one wall. There is an open material point at positive radius \(\le\eta_n L_n\) with height within \(0.55 L_n\) of the center.

The material union cannot be confined to \(\rho\le\eta_n L_n,\ |z-z_{0,n}|\le 0.9 L_n\) for infinitely many indices. Otherwise \(K_n\) is in the same closed cylinder by connectedness of its outside. For distinct solids one of the open sets \(G_j\setminus\bar E_n\) is nonempty, where \(G_j\) denotes the own exterior. Indeed one material has a point outside the other closure by one-sidedness. The real part of that other body's total is nontrivial on this bounded open set by continuation and vanishes continuously on its boundary, by the own trace or agreement from \(E_n\). Comparison on a sign component with the Newton potential of \(k^2\) times its supremum times the component indicator gives a fixed positive lower volume as in the appendix. The proposed cylinder volume tends to zero.

Connect the initial material point in the open union to a point outside that smaller cylinder by a path missing the axis, possible by small polygonal perturbation. Before reaching either end it cannot exit radially through the free annulus. It therefore crosses one of the height intervals with offsets \([0.6,0.8] L_n\) or \([-0.8,-0.6] L_n\) while \(0<\rho\le\eta_n L_n\). Take the subpath between the appropriate last and first hits. By subdivision and recentering we obtain windows with center height \(Z_n\), scale \(s_n=\tau L_n\) for some fixed sufficiently small \(\tau>0\), and coordinates
\[
        r=\rho/s_n,\qquad t=(z-Z_n)/s_n .
\]
The centers are uniformly bounded. We can take \(s_n\le s_{\max}\) as small as needed in terms of \(k,R\), with
\[
  e_n<r<2,\quad |t|<2\quad\text{in } E_n,\qquad e_n=\eta_n/\tau\to0,       \tag{3}
\]
and a continuous crossing in \(K_n\) between \(t=-1\) and \(1\) in \(0<r\le e_n\). Crossings persist on any shorter closed subinterval. Enlarge the box margins in Section 2 beforehand to contain all these windows.

Pass to \(s_n\to s_*\ge0\). Multiply the real part of both actual totals by the same \(a_n>0\) so the maximum absolute value on one fixed closed meridian disk compactly contained in \(0<r<2,\ |t|<2\) is one for the common field. Normalization is possible by unique continuation. Write \(u_j=a_n\Re U_j\), with common value \(u\) in \(E_n\), suppressing \(n\). This is solely a real test on the given experiment. By (2) in a finite chain of free disks on each compact set, the rescaled common fields are locally bounded on this punctured cylinder. One can start with any sufficiently small disk interior to the normalization disk, then step by less than a quarter of each available radius. Interior estimates for the rotationally invariant three-dimensional equation with wave number \(ks_n\) give, by diagonal extraction, a smooth local limit \(v\) on the punctured cylinder, nonzero by normalization, with wave number \(ks_*\), possibly zero. Nothing so far allows continuation to the axis.

### 4. A short line potential

In physical variables put \({\cal L}=\Delta_3+k^2\). Choose a smooth cutoff \(0\le\chi\le1\) of distance, equal to one up to \(b\), zero beyond \(2b\), where \(2kb<\pi/3\). Let \(H(x)\) be smooth about the center \((0,0,Z_n)\), equal to \(\cos(k(z-Z_n))\) within distance \(b\) and one outside \(2b\), using a smooth convex interpolation. With \(s=s_n,\ Z=Z_n\) use
\[
 h(x)=s H(x)+\tfrac12\int_{Z-3s}^{Z+3s}
          \chi(|x-y_\zeta|)\frac{\cos(k|x-y_\zeta|)}{|x-y_\zeta|}\,d\zeta,
 \qquad y_\zeta=(0,0,\zeta).
\]
Take \(s_{\max}<b/10\). Off the closed axial segment \(h\ge c s\), \(|{\cal L}h|\le C s\); in the window (3) and all the way to the punctured axis there, \({\cal L}h=0\). The singularity is logarithmic and \(h\to+\infty\) on approach to any point of the closed segment, including the endpoints by a one-sided integral. Outside a fixed compact set \(h=s\). On every fixed housing
\[
             \int h\,dx\le C s,                                        \tag{4}
\]
by integrating the locally integrable kernel first. In scaled variables, writing \(h_n(r,t)\) for the same function,
\[
 h_n=\log(1/r)+O(1),\qquad r\partial_r h_n\longrightarrow-1
             \quad(r\downarrow0)
\]
uniformly for \(|t|\le 3/2\) and all \(n\). Indeed the singular integral with cosine replaced by one is half the sum of \(\operatorname{arsinh}((3\pm t)/r)\). The difference kernel in scaled distance \(d'\) is \(O((ks)^2 d')\) with bounded first derivative. The potentials converge smoothly off the axis in this window as \(s\to s_*\), with the same logarithm in the limit. In particular for \(A_n=r h_n^2\) and \(0<q<1/2\),
\[
 \sup_{|t|\le 3/2}\int_0^q A_n^{-1}\,dr\le C/\log(1/q),\qquad
 \sup_{|t|\le 3/2}\int_0^q A_n\,dr\le C q^2(1+\log^2 q).                \tag{5}
\]
For either label set \(f_j=u_j/h\) in its own fluid and \(f=u/h\) in the common end. In scaled coordinates in the narrow window
\[
                    \operatorname{div}(A_n\nabla f_j)=0.              \tag{6}
\]
Here divergence, gradient and area are planar. Each individual \(f_j\) vanishes continuously on its own wall and tends to zero on the axis of this window by smooth boundedness for that individual experiment.

The following two estimates are in physical space.

* For any \(T>0\), either label and either sign \(\sigma\), the number of components of \(\{\sigma f_j>T\}\) in its positive-radius meridian fluid cut by the box of Section 2, which contain a point with \(\sigma f_j\ge2T\), is bounded independently of \(n,a_n,T\). Use the indicated choice of ends for that sign, with \(h=s\) on the cuts. Components incident to a positive cut interval of \(\sigma u_j-Th\) are counted there. Otherwise on the solid of rotation of the component \(w=\sigma u_j-Th\) is positive with zero boundary values, filling regular free axis points with positive values. The singular segment is avoided for each individual problem. If \(M=\sup w\), then \(M\ge cTs\) and
\[
    -\Delta_3 w=k^2w+T{\cal L}h\le k^2M+CTs.
\]
Newton comparison gives \(M\le C'(k^2 M+CTs)\mathrm{vol}^{2/3}\), a uniform lower volume. Filling axis points makes sense because a strictly positive neighborhood there is connected in the open meridian.
* Let \(D\) be any bounded meridian face with compact closure in the positive-radius own fluid and sufficiently small volume \(V\) of its solid of rotation. If \(\sigma f_j\le M_0\) on its boundary with \(M_0>0\), then \(\sigma f_j\le C M_0\) throughout it. Indeed apply the same comparison to the positive part of \(\sigma u_j-M_0h\) to obtain
\[
 \sup(\sigma u_j-M_0 h)_+
 \le C V^{2/3}(k^2\sup(\sigma u_j-M_0 h)_++C M_0s).
\]
Absorb the first term and divide by \(h\ge c s\). No estimate of the other sign is required.

### 5. Planar faces and a local energy bound

We spell out a planar device used three times. From ordered points on a vertical segment in a fixed box draw disjoint simple arms going left into the open half-plane of positive radius. They meet the segment only at their starts. Suppose their other ends are joined by an embedded finite tree disjoint from the segment and the arm interiors. Trim all unnecessary branches. In applications to an open component one may first join the endpoints by a polygonal tree in it. Truncate each arm at its first contact with this compact tree, subdivide there and trim. The arms then attach at distinct points, even if some original endpoints have been lost. A tree in a closed smooth material can also be made by taking short disjoint inward segments and joining their inner ends in its open connected positive-radius section, then extracting a finite tree. This section is connected by paths avoiding the axis.

For consecutive retained starts the two arms, intervening vertical interval and tree path give a Jordan curve. The sides adjacent to their intervals from the left are pairwise disjoint on the sphere. In fact all other starts are on the opposite side of each curve by a detour just to the right of the segment. A remaining branch of the tree with arms cannot enter the selected side since it would have to end at a further start or form a cycle. The selected sides are faces of the graph and distinct intervals have their left neighborhoods on opposite sides of the first curve. Discard at most one unbounded side. The others lie in the box and at positive radius since the graph is compact there. In applications with the whole graph in an own fluid, the projection of the closed own material is connected and misses the graph, so it can meet at most one selected face. Discard that face. By starting with enough arms we get a remaining face of arbitrarily small fixed upper volume of rotation, since the total available physical volume is bounded. Its closure then lies in the own fluid. When the tree is in the material we instead allow material inside a face, and use the zero wall value.

Here is the estimate on a small fluid face used below. In scaled variables let the vertical starts lie at \(r=q\le1/2\), \(|t|<1\), with the two selected starts separated by at least a fixed \(\delta>0\). Suppose both selected arms stay within \(o(1)\) in height of their respective starts (or are horizontal). Let \(g=\pm f_j/T\), \(T>0\), satisfy
\[
 |g|\le 1/2,\quad |A_n\partial_r g|\le C\quad\text{on the vertical interval},\qquad
 g>1\quad\text{on the tree},\qquad g\ge-C\quad\text{on both arms}.   \tag{7}
\]
Constants can be uniform along a subsequence. The second face estimate gives \(g\ge-C'\) throughout. In the central portion of the interval, take the part of the face immediately left of the segment up to radius zero, meaning its intersection with \(0<r<q\) and those central heights. Set \(w=(1-g)_+\) on this intersection and zero elsewhere in that strip. Its only internal face boundary there is tree where \(w\) vanishes. For each individual index the face stays off the axis. With a height cutoff \(\psi\) supported in the middle two thirds and one in the middle third, \(|\psi'|\le C/\delta\), integration of (6) against \(\psi^2 w\) gives
\[
 \int \psi^2 A_n|\nabla w|^2\,dr\,dt
 \ \le\ 2\int_{r=q}\psi^2 w |A_n\partial_r g|\,dt+
         4\int A_n w^2|\psi'|^2\,dr\,dt\le C_\delta .              \tag{8}
\]
The test is supported away from the arms and vanishes near the tree, so the vertical line is the only boundary term. This also follows by the Sobolev chain rule and exhaustion. The last estimate uses (5) and the lower bound for \(g\). On every middle-third ray \(w(q,t)\ge1/2\). Consequently \(q\to0\) is impossible by radial Cauchy–Schwarz from zero and (5). Even for fixed \(q\), it is impossible that for each fixed sufficiently small \(0<l<q\) one eventually has \(w(l,t)\ge1/2\) on all those rays. Indeed (8) would be bounded below by a fixed positive multiple of \(\delta\log(1/l)\), by integrating from zero to \(l\). This local estimate does not require control along a return arc of a level in the remote parts of the face.

