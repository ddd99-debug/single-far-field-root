# N-PS. Wall counting and the synchronized convex hull

Research consequences of N38 and NPS-1. The count below uses explicit transversality hypotheses. No genericity assertion for all physical shells is made.

## Count in a meridian shell avoiding the axis

Suppose the shell section $D$ is compactly contained in $\rho>0$ up to its smooth boundary. Use outward normals of the **shell**, $\tau=(-\nu_z,\nu_\rho)$ and $\partial_\tau\nu=\kappa\tau$. Fix $\beta,t$ as in NPS-1. Let $b>0$ be such that $(b,0)$ is a regular interior value of $(X,P)$ on the open strips and no boundary image on the strips equals $(b,0)$. Assume the following finite regular configuration.

* Every face $z=t+j\pi/k$ meets the walls transversely and $\nu_z\ne0$ at its wall intersections. All zeros of $f$ on its closed radial fluid slices are simple in $\rho$, including at those intersections.
* The radial turns $\nu_z=0$ on the walls are nondegenerate, so $\kappa\ne0$ there. No such turn is on a face.

Then the number of preimages of $(b,0)$ on all the strips is
\[
 \sum_j \#\{\text{open radial zeros of } f \text{ on face } j\}
 +\sum_j\#\{\text{wall intersections on face } j:
                     \nu_z g_\rho<0\}
 -\sum_{\partial D:\ \nu_z=0,\ X>b}\operatorname{sgn}\kappa .    \tag{6}
\]
It is in particular nonnegative. In the synchronized problem the normalized face function is $g=\Im(e^{-i\beta}u/p)$ and $f=(-1)^j g$ there. The expression retains the actual trace rather than replacing it by zero.

To prove (6), trim an $\epsilon$ neighborhood of each face and count oriented crossings of the ray $X>b,P=0$ on the boundary. Each preimage has positive Jacobian by N38. On the wall $P=-s\nu_z q_f/k$. Its zeros with $X>b$ require $\nu_z=0$. At such points the sign of $\partial_\tau P$ is $-\operatorname{sgn}\kappa$, since $\partial_\tau\nu_z=\kappa\nu_\rho$ and $X>0$. These contribute the last sum.

On a face $z=z_j$, $P=g$ and $P_z=0$. Near any zero $\rho_*$ there the continued root of $P=0$ is $\rho_*+O(\delta^2)$ on $z=z_j+\delta$. For a wall endpoint the one-sided statement follows using any smooth extension of the data; the implicit root is inside precisely for $\delta\nu_z<0$. Simplicity implies that $X$ tends in modulus to infinity on these roots with sign $\operatorname{sgn}(g_\rho/\delta)$. The cut on $\delta>0$ has positive radial orientation and the one on $\delta<0$ has negative radial orientation. Thus an interior face zero contributes one positive crossing, from exactly one side. At a wall intersection this crossing survives if and only if $\nu_z g_\rho<0$. Compactness and simplicity exclude other crossings near the faces and ensure no accumulation of target preimages there. At a cut corner the ordinary wall formula for $P$ is nonzero under the stated assumptions. This proves (6).

The count does not cover tangential wall contacts with the faces, an axis boundary, or nonsimple face zeros. In those cases (1) in NPS-1 retains a weighted identity without this point count.

## A comparison on all bounded meridian regions

Let $D$ be any bounded smooth subregion away from the axis with continuous limiting data through its boundary, allowing one-sided smooth wall data. For each $x=(\rho,z)$ define a closed disk
\[
 \mathcal C(x)=
 \{\,w(x)-i w_z(x)/(2k)+\xi:\ |\xi|\le |w_z(x)|/(2k)\,\}.
\]
Then
\[
 \bigcup_{x\in\bar D}\mathcal C(x)
 \subset\operatorname{conv}
   \left(w(\bar D)\ \cup\ \bigcup_{x\in\partial D}\mathcal C(x)\right).
\]
Indeed the support function in direction $\Im(e^{-i\beta}\cdot)$ of each disk is the maximum over $t$ of $P$, because
\[
 P=\Im\!\left[e^{-i\beta}
              \left(w-\frac{e^{i\alpha}\sin\alpha}{k}w_z\right)\right].
\]
In each open strip $P$ satisfies $\operatorname{div}((k\rho/s^2)\nabla P)=0$, by the $X$ equations. The interior maximum principle implies that the maximum in each component of the strip portion occurs on its boundary, including the case when $P$ is constant there. On a face $P=\Im(e^{-i\beta}w)$. This proves the support bound and hence the inclusion. On a true wall the disk passes through zero, with $w_z=\nu_z q/p$. The unknown bulk $w(\bar D)$ cannot be deleted by this argument. Subtracting a constant from $w$, including the pure incident contribution, translates both sides without changing the proof.
