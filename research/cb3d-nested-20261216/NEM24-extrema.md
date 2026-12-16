# NEM24-1. A signed count of genuine interior minima indexed by the pressure primitive

Use the notation of N176a with corrected sign at the radiation end. The first identity below is for the meridian shell of an actual match. There is also an exterior version for either body. Keep $w=U/p$, $K=k\rho^2$, $M=-iC$ and $S$ as there. Write $P_M$ for the value of $M$ on the upper external axis when its lower external value is zero. On an off-axis body this is also the oriented period, up to orientation. In a true pure experiment
\[
 P_M=-2i a_+(1),\qquad
 \Re P_M= k\int_{-1}^1 |a_+|^2\,d\mu>0.
\]
Indeed $P_M=-iF(d)/(2\pi)$ by N78, while $S_1=S-\Re M+K/2$ has upper-axis value $-\Re P_M$ and lower-axis value zero. On positive large semicircles from bottom to top,
$\partial_\mu S_1=-r^2\Im(\overline{U-p}\,\partial_r(U-p))$
by the definitions, giving the stated sign. The strict inequality uses nontransparency. These formulas use the single prescribed incident plane, not a pair of adjustable incoming data.

Define $e_0=iP_M/|P_M|$. For a unit complex $e$ write
\[
 u+i v=\bar e\,w,\qquad E=e\cdot M,\qquad F=K u-E,\qquad
 J=\det D(u,v)=\det Dw.
\]
Here $F$ in these formulas denotes a real scalar on the meridian. The far-field expression $F(d)$ above uses the normalization of N78. At $e=e_0$, the scalar $E$ is genuinely single valued and vanishes on the free axis, including in the shell. To see this directly, continue the primitive from the exterior of $A$ through the shell. The circulation of $dM$ is zero if $A$ meets the axis, and otherwise equals $\pm P_M$ on a generator by N78 and the shell Green identity. The axis values are either zero or $P_M$ modulo period. The corresponding statement holds for each single-body exterior. Also $\Im e_0>0$ and $v$ tends uniformly to $-\Im e_0<0$ at infinity.

## 1. Parameter choices retaining every period and all critical sets

For $e=e_0$ work in the shell first. If the meridian has a hole, choose a smooth simple slit from its inner to its outer boundary, in the fluid except at its endpoints. Use the two traces on this slit for $M$. With no hole no slit is needed. The boundary may include a free-axis segment. In a single-body exterior make the analogous slit as in N78 and truncate by a sufficiently large semicircle, where $v$ is strictly negative. The slit can be chosen so that its points with $v=0$ have a null set of $F$-values for $e=e_0$. Here are details to avoid a hidden finiteness assumption. On the open fluid $v$ is real analytic and is not identically zero by the limit at infinity and continuation from the shell. One can take the interior of the slit piecewise linear with generic segments on which $v$ is not identically zero. Its intersections with $v=0$ are then countable, allowing accumulation at the boundary. For example choose intermediate vertices in the open dense set where $v\ne0$, and use inner traversing segments at endpoints transverse to the smooth boundary. Piecewise smooth corners suffice throughout. The two scalar traces for $e_0$ agree, and the image with $v=0$ is compact by continuity on the closed slit.

Choose a nonzero $m_0$ outside these slit values and regular for the restriction of $-E$ to the genuine walls, all at $e=e_0$. The exceptional set is null. One can take $m_0$ in the interior of the range of any nonconstant wall restriction. We do not require nonconstancy in the statements below, and make the nonconstant case explicit.

Take sufficiently small neighborhoods of $e_0$ on the unit circle and of $m_0$ on the real line, so that the following properties persist.

* No cut point maps to $(m,0)$ under $(F,v)$ on either trace. The two traces are kept even though for $e\ne e_0$ they may differ.
* All the wall points $-E=m$ have positive radius, are regular on the wall, and move continuously in their respective smooth neighborhoods. Axis portions are kept away from the relevant values of $F$ since there $K=0$ and $E=O(|e-e_0|)$ on the chosen branches.
* In a single-body exterior the large semicircle still has $v<0$.

These are compactness assertions for the chosen branches. At wall points $-E=m$, $v=0$ automatically. Let $n$ denote the inward normal to the **studied fluid**, so $n=\nu_A$ on $A$ and $n=-\nu_B$ on $B$ for the shell. Differentiating the primitive gives
\[
 \nabla E=\rho(v_z,-v_\rho)+u\nabla K,\quad
 \nabla F=K\nabla u-\rho(v_z,-v_\rho),\quad
 D:=\det D(F,v)=KJ-\rho|\nabla v|^2 .                               \tag{1}
\]
Thus on these wall points $\partial_n v\ne0$, and $D=-\rho|\nabla v|^2<0$ because both quadratures vanish on the wall.

The following result holds for almost every direction $e$ in the specified neighborhood and, for each such $e$, almost every $m$ in its interval. In the open fluid, at $w\ne0$, Sard's theorem applied to the argument $w/|w|$ shows that $v=0$ is a regular level locally at every such point, for almost every direction. Where $w=0$ and $\nabla v=0$, (1) implies $\nabla E=0$ and $F=-E$, so the corresponding $m$ form a null set by the scalar critical-value theorem. On the remaining one-manifold $v=0,\nabla v\ne0$ take regular values of the restriction of $F$. Countable compact exhaustions justify all these uses of Sard. Consequently every interior solution of $F=m,v=0$ is transverse. There are finitely many by compactness, the cut and axis exclusions and local invertibility up to the regular wall traces. At critical directions no replacement of the actual zero set by a regular nodal graph is asserted. Varying $e$ only rotates the coordinates on the value plane.

## 2. The count and the Morse minima

With the choices just made,
\[
 \boxed{\displaystyle
  \sum_{\mathrm{fluid},\ F=m,\ v=0}\operatorname{sgn} D
      =\#\{\text{genuine wall points }-E=m,\ \partial_n v>0\}
      =\#\{\text{genuine wall points }-E=m,\ \partial_n v<0\}.}      \tag{2}
\]
The counts include every genuine wall of the chosen domain.

Indeed at target $(m,\epsilon)$ for either sign of sufficiently small nonzero $\epsilon$, the degree of the planar map on the cut-open domain is zero. For positive $\epsilon$, the ray to larger second coordinate avoids the genuine walls, axis and large semicircle. For a slit it need not avoid both cut traces. Compute the degree instead by homotopy from $e_0$ to $e$: during this homotopy the two cut traces avoid a fixed neighborhood of $(m,0)$ by choice, and at $e_0$ their boundary winding contributions cancel exactly. At $e_0$ the boundary indeed avoids the upper ray after the cut contributions are removed. For the lower ray in the exterior use the upper ray through second coordinate zero only after accounting for any wall crossings. Equivalently the degree below the line may be read by shrinking the target ray to a negative ordinate sufficiently close to zero, then moving $m$ far away in the horizontal direction. On that horizontal path the true walls and the outer semicircle are avoided but the axis may have $F=0$. Choose the direction of increasing $|m|$ to avoid it. At $e_0$ the cut traces still cancel. This proves degree zero for both signs.

Interior solutions persist with their signs at the perturbed value. Every nearby wall inverse contributes $-1$ to degree for $\epsilon$ of the sign of $\partial_n v$, and contributes nothing for the opposite sign, by (1) and the local inverse theorem applied up to the smooth wall. There are no other inverses for sufficiently small perturbation by compactness. This proves (2).

Set
\[
 H_m=S-\frac{(E+m)^2}{2K}
             =\min_{t\in\mathbb R}\bigl(S_{te}-tm\bigr).
\]
This is used only on the positive-radius branches where it is defined. Each positive $D$ solution counted in (2) is a strict nondegenerate interior minimum in the two spatial variables of $H_m$. At the point, the minimizing $t$ equals $u$ and the physical difference field $U-te p$ vanishes. Its ordinary stream Hessian is $\rho J I$ by N176a. Completing the square in this scalar parameter gives the Hessian of $H_m$ as
\[
        \rho J I-\frac{\rho^2}{K}
            (v_z,-v_\rho)^t(v_z,-v_\rho)
\]
with the vector in this display taken as a row. Its eigenvalues are $\rho J,\rho D/K$, proving the claim. A negative $D$ point is not a minimum. No statement that these are all the critical points of $H_m$ is needed. If an interior inverse varies regularly with $m$, its selected value is
\[
 L(m)=S-\tfrac12 K u^2,\qquad
 L'(m)=-u,\qquad
 L''(m)=-J/D .
\]
For the last identity use (1) along the curve $v=0$ with moving $F=m$. In particular the positive branches satisfy $L''<-1/K$, since $D=KJ-\rho|\nabla v|^2$ with $\nabla v\ne0$. This is a local curvature identity. The births and deaths of branches cannot be discarded when taking a maximum over them.

If a wall has nonconstant $E$ at the orthogonal direction, then for regular nonzero levels in its range the closed wall or its arc with both endpoint values zero supplies both signs of normal derivative. This follows from $\partial_\tau E=\rho\partial_\nu v$ and the crossing rule on an interval or circle. Thus these genuine interior minima cannot all be excluded in a putative matching shell with such a wall. The scalar argument does not require real pressure phase to be defined at its zeros.

In particular if **both walls meet the axis**, the nonconstant case necessarily holds for at least one of them. Otherwise $\partial_\nu v=0$ on both full generating arcs of positive radius, so each $\bar p q$ is parallel to $e_0$ wherever nonzero. In N76 the wall pressure measure $\mu_0$ is then supported on two antipodal directions. Its angular area is zero, contradicting $k\int_W \rho|U|^2\le {\cal A}(\mu_0)$ for the nonzero real shell. With a toroidal inner wall the translated cut contribution in N76 cannot be dropped, and this last inference is not made.

The pure end fixes the sign and the choice of $e_0$, but the degree count itself uses much less than the full absence of smooth incoming amplitudes. Whenever a mixed field has a compatible period and analogous end signs, the same count applies. Accordingly the count is an obstruction to a proof by simply ruling out the interior minima. It does not exclude physical matching.
