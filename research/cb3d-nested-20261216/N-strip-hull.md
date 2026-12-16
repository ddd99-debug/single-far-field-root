# N178. Two simultaneous convex constraints on a common physical wall arc

Use both real components of the *same* actual total $U$. Put $p=e^{ikz}$ and work on positive-radius meridians, with the true even extension at a regular axis. The axial coordinate of the origin can be fixed once, with the plane written as above. In the case of a genuine match the field of the inner obstacle restricts to the exterior field of the outer obstacle. We use it also throughout the open shell. The spatial radial primitive of NIT-06 and NVP-1 is denoted here by $\Psi$:
\[
 \Psi_\rho=\rho U,\qquad \Psi_{zz}+k^2\Psi=-\rho U_\rho .
\]
Locally integrate the first equation and choose the axial addition by the second, which is compatible by the three-dimensional Helmholtz equation. Globally on the simply connected cover the two choices of axial initial constants correspond to addition of $a e^{ikz}+b e^{-ikz}$. This also describes the exact change under any loop. Equivalently one can use the two closed polar forms of NVP-1. In the following take actual determinations on each region as specified. Set
\[
 W=e^{-ikz}\Psi,\quad L=\pi/k,\quad
 P_t=\frac{e^{-ikt}}{k}\{\eta'\Psi-\eta\Psi_z\}
     =W+\frac{i}{2k}\big(e^{2ik(z-t)}-1\big)W_z,
 \qquad \eta=\sin k(z-t).
\]
A change of constants in $\Psi$ adds $a+b e^{-2ikt}$ to $P_t$. On $z=t+jL$, $P_t=W$. In particular both of the bounding faces in a single strip use the *same* translation of the value plane.

## Compact components

Let $D$ be a connected part of the open meridian shell cut out by $t<z<t+L$, using a component, with no artificial sides. Assume a continuous single determination of $P_t$ up to the component boundary. Use ordinary face heights transverse to the walls and away from their endpoints. Then
\[
 P_t(\overline D)\subset
 \operatorname{conv}\{W(x):x\in\overline D,\ z(x)\in\{t,t+L\}\}. \tag{1}
\]
Only the branch of $P_t$ on the faces is needed to define these values of $W$. Every value in $D$ or on an open physical side of positive radius in this strip belongs to the **ordinary interior** of that convex hull for the true matching problem. The same conclusion applies if extra straight horizontal sections are used strictly inside the strip, using their $P_t$ values. For an arbitrary passage about a hole one can instead apply (1) to the real projection perpendicular to the period of $P_t$, including both real projections if it vanishes. In a cut component with chosen branches, include both cut traces in the compact generating set. These variants give no permission to omit a period. A single-valued determination is automatic, for instance, in a simply connected component. When the only hole is a whole off-axis meridian of $A$, restricting to a strip that cannot contain it prevents loops winding about it.

In fact
\[
 \nabla P_t=\frac{\rho e^{-ikt}}k
      (\eta' U-\eta U_z,\ \eta U_\rho),\qquad
 \operatorname{div}\left(\frac{\nabla P_t}{\rho\eta^2}\right)=0,\qquad
 \partial_\nu P_t=0\quad\text{on either true wall}.               \tag{2}
\]
For the divergence use $\nabla P_t/(\rho\eta^2)=
 e^{-ikt} (-(U/\eta)_z,(U/\eta)_\rho)/k$. The conormal assertion follows from the full zero trace, not from any pressure phase convention. The use of $\rho$ is essential. Any real projection is given by replacing $e^{-ikt}U$ by a real quadrature $f$ in the first formula. No nonzero projection is constant on a fluid open set, for (2) would give $f=c\eta$ there, hence everywhere in the connected exterior of $A$. This would force $c=0$ at the complete wall, since its height range contains an interval. The remote plane part of $f$ excludes identical vanishing. The same argument holds with a smooth extra incident density. The interior strong maximum principle and the boundary point lemma apply locally away from the axis and the two faces. Thus no such projection can reach an extremum there.

A free-axis segment in this strip carries a constant value of $P_t$. If it meets a horizontal section at an end this value is already included. Otherwise suppose a real projection attains a maximum there. From the regular radial expansion its value minus that on the axis is
\[
 \frac{\rho^2}{2k}(\eta'f-\eta f_z)(0,z)+O(\rho^4).
\]
Thus $(f(0,z)/\eta)'$ is nonnegative throughout this axis interval. At both ends the quotient is zero by the true walls, so $f=0$ along the entire axis interval. This is impossible. The even axis expansion obeys $4(j+1)^2 f_{j+1}=-(\partial_z^2+k^2)f_j$ in powers of $\rho^2$ and the interior solution is analytic. A minimum is handled by negating the real projection. The same reasoning treats an axis endpoint on the wall by first taking the constant value on the adjacent open interval. These arguments establish (1) by real separation, including the asserted strictness. In particular a compact component with none of the listed faces cannot support this field. For projected or cut variants only make the strict assertion at genuine sides or points outside the extra boundary.

On a compact shell with a single-valued $\Psi$ it follows that, at every point,
\[
 \overline{\mathbb D}\left(W-\frac{i W_z}{2k},
                                \frac{|W_z|}{2k}\right)
                  \subset \operatorname{conv} W(\overline\Omega_{\rm mer}).
                                                               \tag{3}
\]
Indeed varying $t$ gives all points of the circumference by the formula for $P_t$. The regular parameters are dense by Sard's theorem on the two smooth walls. Boundary values follow by continuity and the right side is compact. For example $|W_z|\le k\,\mathrm{osc}(\Im W)$ throughout that shell. Changing the two axial constants generally changes the right side of (3), whereas (1) is covariant with a constant translation for each fixed strip.

## The unbounded component and the actual spherical normalization

Take $\Psi=\rho^2p/2+\Psi_s$ on the remote sheet, with $\Psi_s$ normalized as the outgoing radial antiderivative of $s=U-p$. The statements here concern the pure problem. Uniformly on any bounded $z$ interval,
\[
 \Psi_s=\frac{e^{ikr}}{ik}(a_+(0)+O(r^{-1})),\qquad
 (\Psi_s)_z=O(r^{-1}),\qquad r=(\rho^2+z^2)^{1/2},
\]
where $a_+(\mu)=F/(4\pi)$, $\mu=z/r$. One can integrate the analytic large-distance amplitude at fixed $z$ using $r$ as integration variable and $\rho\,d\rho=r\,dr$. Integrate from infinity with a minus sign and an Abel limit, or after removing the constant amplitude by its explicit primitive integrate the remainder by parts. For a compact layer source the kernel expansion at bounded $z$ is differentiable, each radial differentiation of the remaining symbol gains a power of $r^{-1}$, and one $z$ derivative of its constant term vanishes. These estimates give the displayed formulas. The defect $\Psi_{s,zz}+k^2\Psi_s+\rho s_\rho$ is independent of $\rho$ by the PDE and tends to zero by the same expansion through two derivatives. Thus this is an actual choice of primitive. In the strip
\[
 P_t=\frac{\rho^2}{2}+
 \frac{e^{-ikt}\cos k(z-t)}{ik}\,a_+(0)e^{ikr}+O(1/\rho).            \tag{4}
\]
Use a single-valued determination which agrees with this one remotely. For a component of the exterior of $B$ that reaches infinity in the strip, (1) holds with **closed** convex hull of the two full faces. Indeed a real projection with positive coefficient on the real ray has unbounded supremum on either face. With a negative coefficient it tends uniformly to minus infinity on the artificial outer vertical cut. With zero coefficient, the limiting upper bound is $|a_+(0)|/k$, reached as a limit along either horizontal face. A finite additive translation shifts all these bounds. Apply the compact argument on truncations. Strictness at interior and regular wall points follows from the local maximum principle as before. This also proves the assertion for real projections annihilating a nonzero period. The convex hull in the two-dimensional single-valued case contains the positive real ray from each of its points by closedness and the limiting direction on the faces.

On a shared open arc of the outer wall in the strip take the shell and exterior determinations to agree locally. Then every $P_t$ value on that arc lies **in both interiors**, each formed from its own sections. In particular there is no separating line, even allowing the two closed hulls to touch along such a line. Moreover neither side's set of two face traces can be confined to one line. These are simultaneous constraints on one actual matching field. They use the shell, the true Neumann side condition and the unbounded side in the same physical normalization. If only one projection is globally available the comparison is for that projection with its actual period correction.

## Limit of this argument

For a smooth additional incident density the same meridian primitive calculation in the remote strip adds the incoming term with $e^{-ikr}a_-(0)/(-ik)$ and uses the actual outgoing coefficient. Oscillating combinations still have their largest projected far bound on the faces because the common cosine factor has modulus at most one, and reflection by a half oscillation changes the sign. Constant axial terms only translate the two faces. In particular (1) and the two-interior constraint do not force the pure case. The applicability of this comparison is consistent with the R998 physical double wall. A global incompatibility of the two sets of sections in the pure problem is not established here.
