# No rotationally invariant exposed patch about any line on the two-seam torus

**Author theorem for the original three-dimensional single-plane CB problem.** At the fixed frequency and prescribed pure incident plane, can a legal $A\ne RA$ have $F_A=F_{RA}$? The following exclusion is for the toroidal half-turn template. It does not decide general half-turn matching or CB.

## 1. Result and inputs

In the [toroidal template](core.md), if any nonempty open subset of either exposed face is tangent to the rotation field of **any affine line**, the two complete complex far fields differ. There is no hypothesis on the crossing angle beyond transversality, nor a requirement of a complete circle on the prescribed patch.

Use its coordinates $d=e_z$, $R(x,y,z)=(-x,-y,z)$. The two seam components $\Gamma_+,\Gamma_-$ lie in $\Pi=\{y=0\}$, with $\Gamma_+\subset\{x>0\}$ and $\Gamma_-=R\Gamma_+$. Each exposed face is connected, lies entirely in one open half-space of $\Pi$, and has these two curves as its whole boundary. Indeed the graph order is strict and fixed on each of the two open half-periods, the tube has positive horizontal radius and the seams are the two endpoints of either half-period.

If the same FF4 column is measured then the patch propagation in [one-patch.md](one-patch.md), §1, applies. The face is a smooth zero graph of the actual analytic Helmholtz solution in the other own fluid. Therefore the rotational tangency propagates to its entire open face. We also use the same argument's constancy of angle and exclusion of a zero Gaussian curvature patch. We complete the proof using two prior geometrical calculations in the author manuscripts.

* An axis parallel to the incident axis is covered by [one-patch.md](one-patch.md), §§2 and 4. The positive closed planar seam has exactly the required location.
* A horizontal axis is covered by [spectrum-skew.md](spectrum-skew.md), §5. That part is independent of the right angle in the first four sections. It uses the positive planar seam, its height extremum and the constant-angle identity (SK11).

Here is a short reduction of **all remaining lines**, including tilted skew lines, to those two directions. It also explains why the placement of the two closed curves in a single plane matters.

## 2. The whole orbit interval on the exposed side

Let $l$ be a line whose direction has nonzero projection into $\Pi$. Let $P$ be the plane containing $l$ and the normal direction of $\Pi$, and $M$ the orthogonal reflection in $P$. Thus $M$ fixes $l$ pointwise and preserves the $y$ coordinate. Put $S$ for the exposed face carrying the propagated tangency and assume for notation that it lies in $y<0$. The argument is the same for the other side.

For every $p\in S$, $Mp$ is on the same rotation circle about $l$ as $p$, including the degenerate case of an axis point. The part of that circle in $y<0$ is connected when nonempty. In fact on the orbit, $y$ is a constant plus a single sinusoid, and a strict one-sided condition selects a single open arc, a full circle less a point, or a whole circle. The face contains that whole connected part. Local invariance follows by tangency and uniqueness of the rotation flow. The intersection is relatively closed in the indicated part since $\bar S\setminus S$ lies in $y=0$. Equivalently, a continued orbit in the open half-space cannot reach any boundary point of the face there. Thus $Mp\in S$, and by involution $MS=S$.

It follows that $M$ permutes the two boundary components. Its restriction to $\Pi$ is reflection about the line obtained by projecting $l$ orthogonally into $\Pi$. Let $p_\pm$ be the arclength centroids of $\Gamma_\pm$. Isometry and the relation by $R$ give
\[
                   p_+=(\alpha,0,\beta),\qquad
                   p_-=(-\alpha,0,\beta),\qquad \alpha>0 .
\]
Their unordered pair is preserved by the reflection in $\Pi$. If the centroids are fixed, the reflecting line contains both and is horizontal. If they are interchanged, the line is their perpendicular bisector $x=0$ in $\Pi$. Therefore the direction of $l$ has either zero vertical component or zero $x$ component.

## 3. The remaining vertical projection

If the projection is horizontal, $l$ itself is horizontal and the cited calculation applies. If the projection is a point, $l$ is parallel to $e_y$, again horizontal. In the vertical-projection case the preceding argument also gives the **actual projected line** $x=0$. Thus $l$ lies in the plane $x=0$. It may be tilted in that plane, and this last case still needs a calculation.

Write its unit direction as $(0,b,c)$ with $bc\ne0$. Its line meets the incident axis. Translate height so that the meeting is at $Z=0$. Along the positive seam in coordinates $(x,0,Z)$, the two rotation vectors are
\[
                 (b Z,c x,-b x),\qquad(-b Z,c x,b x)
\]
using the directions $(0,b,c)$ and $(0,-b,c)$ respectively. At any extremum of $x^2+Z^2$ on that closed seam, the tangent is perpendicular to $(x,0,Z)$. Its normal plane is spanned by $(x,0,Z)$ and $e_y$. Each displayed vector has zero dot product with $(x,0,Z)$ and nonzero $e_y$ component $cx$ because $x>0$. A wall normal is perpendicular both to the seam tangent and to the respective rotation vector. Both normals must therefore be parallel to $(x,0,Z)$, a contradiction to transversality.

This covers every affine line. In particular it does not require locating a path of complete fluid circles, extending a wall into a hidden component, or making an angular expansion of a chamber mode. The [separate angular argument](spectrum-torus-axis.md) provides an independent geometry calculation for tilted axes meeting the incident line.
