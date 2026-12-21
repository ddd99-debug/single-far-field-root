# A local angular character forces symmetry of the entire true material

This observation removes the path clearance requirement for several line exceptions. It also upgrades a symmetry of the field in (T3) of **sp6-tworoots.md** to one of the material when the initial ring is a genuine complete rotational wall collar. It uses the contact mechanism of R8, in particular the lemma on separated tangent zero patches in **data/cb3d/mt-20261221.refs/R8.md**. We spell out the needed local version because images of the physical exterior need not have connected intersection.

## 1. From a shared wall patch to a global identity

Let \(A\) be a legal material, \(G\) its true exterior, \(U\) its physical total. Write \(F=U\) or \(F=\Re(e^{-i\gamma}U)\) for a fixed real \(\gamma\). Suppose a Euclidean isometry \(S\) preserves a local wall germ with its fluid orientation, in the sense that \(A\) and \(S^{-1}A\) have a common relatively open oriented wall patch. Assume on a nonempty adjacent fluid open set
\[
                             F(SX)=c F(X),\qquad c\ne0 .          \tag{R1}
\]
More precisely, use a wall chart with common local fluid side and assume equality on an open subset of that side. In the real case \(c\) must be real since the field cannot vanish identically there. No equality on the unbounded component of \(G\cap S^{-1}G\) is assumed.

Then \(S A=A\), and (R1) holds on the whole of \(G\).

To prove this, let \(\mathcal P\) be the set of points in \(\partial A\) where the oriented walls agree locally and (R1) holds locally on the fluid side. It is nonempty by unique continuation on the initial common fluid side, and open in \(\partial A\). At a limit point the two smooth walls have the same outward normal and common tangent plane. In a small graph box the two exteriors are \(z>f(Y),z>g(Y)\) with \(f(0)=g(0)=0,\ \nabla f(0)=\nabla g(0)=0\). The intersection above \(\max(f,g)\) is connected by a top slice and meets the agreement region from a nearby point of \(\mathcal P\). Hence (R1) holds there.

If \(g>f\) on an open set accumulating at zero, the physical field on the \(f\)-side vanishes also on \(z=g(Y)\) over that set, by the equality and continuity. Denote that field by \(V\). Its first nonzero one-sided Taylor term \(P_m\) is homogeneous harmonic, by the boundary finite-order lemma of **../mt-edge-20261221/edge-orders.md** §1 and the equation. Nontriviality follows from the incident plane and decay in the connected true exterior. Divide a smooth local extension by the graph factor, \(V=(z-f(Y))H\), using integration of the vertical derivative from the graph. Thus \(H(Y,g(Y))\) vanishes on the accumulating open set and all its derivatives vanish at zero. The leading term of \(H\) is \(Q_{m-1}\), with \(P_m=zQ_{m-1}\), and the degree \(m-1\) part after composition is \(Q_{m-1}(Y,0)\). Its vanishing makes \(P_m\) divisible by \(z^2\), impossible for a nonzero harmonic polynomial by the Taylor recursion in \(z\). The same proof with the two fields interchanged excludes \(f>g\) accumulating at zero. This is precisely the local contact argument of R8. Hence the graphs agree locally, proving closedness.

Connectedness now gives \(\mathcal P=\partial A\). Its image in \(\partial(S^{-1}A)\) is both open and closed, so the entire oriented boundaries coincide. The open bounded interiors agree as well. For example, paths inside either material from a common interior point near the oriented wall cannot leave the other without crossing the common boundary. By connectedness of the true exterior, (R1) holds globally. This argument uses only the common fluid over the two local graphs at each limiting step. It does not assume equality in arbitrary hidden fluid components.

## 2. Incident restrictions, including a fixed real projection

For \(S X=QX+b_0\), with \(Q\) orthogonal, (R1) implies
\[
                      Q^t d=d,\qquad c=e^{iK d\cdot b_0}.         \tag{R2}
\]
For the complex field, apply the far decay to (R1). The difference of the two incident exponentials tends to zero at infinity and is therefore identically zero. One can see this by averaging its squared modulus on expanding balls, since distinct plane frequencies have cross average tending to zero. The same calculation applies to any finite sum of plane waves after collecting like frequencies.

For a real projection it first gives equality of the projected incident waves. Thus the outgoing complex scattered difference \(e^{-i\gamma}(v(SX)-c v(X))\), where \(v=U-p\), has identically zero real part on \(G\). Isometries preserve outgoing solutions in the far exterior, as follows directly from the outgoing far expansion and its first radial derivative, or by transforming an exterior layer representation. A purely imaginary outgoing solution has zero outgoing flux and hence zero far field, so vanishes by Rellich and continuation. Since \(S A=A\), the two Dirichlet conditions now give
\[
                              p(SX)=c p(X)\quad(X\in\partial A).
\]
If \(Q^t d\ne d\), this would confine the connected wall to one plane: the nonconstant linear form \((Q^t d-d)\cdot X\) is restricted to a discrete set there. A compact smooth embedded boundary cannot be contained in a plane, since its inclusion in that plane would be open by the inverse function theorem. This proves (R2) also in the real case. In particular even when a half-turn preserves the real incident projection by reversing the direction, it cannot satisfy (R1) on a genuine rotated wall patch with that reversed direction.

For any nonidentity rotation about the \(x\)-axis and a plane with a nonzero transverse wave vector, (R2) is impossible. This holds for axes translated off the origin. The same proof permits conjugate identities for the complex field to be excluded: if \(U(SX)=c\overline{U(X)}\), the contact argument is unchanged. At infinity the incident terms must first coincide. The remaining identity equates an outgoing and an incoming scattered wave, forcing both zero by the signs of the outgoing and incoming fluxes. That is incompatible with the nowhere-zero incident field on the true wall.

## 3. Consequences for full collars and arbitrarily positioned short arcs

For the following applications suppose the rotation axis has a nonzero transverse component of the incident wave vector, in the sense \(d_\perp\ne0\). Let \(R_t\) denote azimuthal rotation through \(t\).

* On a genuine complete rotational wall collar, the angular Fourier support of \(F\) on its true fluid side cannot be contained in any single residue class \(j_0+p\mathbb Z\) with integer \(p\ge2\). Otherwise \(F(R_{2\pi/p}X)=e^{2\pi i j_0/p}F(X)\) on the collar by Fourier reconstruction, contradicting (R2). No path of full fluid circles to infinity is required.
* In the smooth short-arc setting of **sp6-filter.md**, let \(\Lambda\) be (F1), with no zero polynomial row. Suppose the multiset is simple, and there exist \(T>0\), \(T\notin2\pi\mathbb Z\), and \(c\ne0\) such that \(e^{iT\xi}=c\) for every \(\xi\in\Lambda\). A genuine arc of angular length greater than \(T\) is impossible. Indeed (F4) shows each meridian Taylor coefficient of \(\sqrt{\rho}F\) is a sum of pure exponentials from that set on the interval. Simplicity across the full multiset rules out powers of \(y\). Thus \(F(R_T X)-cF(X)\) has zero meridian jet along the open overlap where both angles lie in the interval. It has zero spatial jet there by angular differentiation and satisfies the Dirichlet condition on a genuine common oriented wall patch. Boundary finite order applied to each real component gives the local identity (R1). Now use §§1–2. If \(\Lambda\) is empty, the finite-order argument already rules out the initial jets.

For the oblique line of (B14) at \(q=4\), write \(h=4a>0\), so the even orders give precisely \(\xi=\pm h l,\ l\ge1\). The line here means the whole polynomial is proportional to \(D+a^2X-1/4\), with \(a>0\), and no vertical row is present. The preceding statements give the following improvements.

1. If \(h>1\), a smooth true arc of length greater than \(2\pi/h\) is excluded without a path clearance assumption. The spacing gives \(c=1,\ T=2\pi/h\).
2. On a smooth true complete collar, nonzero Fourier support requires at least one integer in this set, by finite meridian order in **sp6-arc.md** §4. Consequently \(h=p/r\) must be rational in lowest terms. Every allowed integer is a multiple of \(p\). If \(p\ge2\) the residue obstruction applies. Hence
\[
                            4a=1/r,\qquad r\in\mathbb N.         \tag{R3}
\]
The same necessity holds starting with an analytic short arc and a genuine oriented wall with an analytic zero germ, by §§1–3 of **sp6-arc.md**. Its hypothesis on the highest \(D\)-coefficient holds for the oblique line. No antilinear reinterpretation of a fixed projection is needed.
3. Case (R3) leaves all nonzero integers available, so mere absence of a residue class cannot complete the argument. The zero index is absent. With an unbounded full-circle fluid connection the true complex plane cannot have this missing index, by the limit in **sp6-tworoots.md** §1. Without that connection (R3) is left as a necessary condition, not a physical realization.

## 4. When the two-root argument forces a true material symmetry

Suppose the complete collar is genuine and the hypotheses for (T3) in **sp6-tworoots.md** hold for **every** \(j>0\), with \(d_x=0\). This includes the two distinct vertical roots of (T2) at \(q=6\), under the complex plane and the unbounded full-circle fluid connection of that result. Let \(S\) be reflection in the plane through the rotation axis parallel to \(d\). In coordinates centered on this axis, it sends angle \(y\) to \(2y_0-y\), where \(y_0\) is the angle of the incident vector. Equation (T3) and Fourier reconstruction give \(U(SX)=U(X)\) on the true side of the collar. The reflection preserves the oriented wall patch there by full rotational geometry. Section 1 gives \(S A=A\).

In particular for a mirror pair with mirror \(x=0\), if the rotation axis meets that plane at the transverse origin, the mirror image is also the half-turn image about the line in direction \(d\) through that origin. This follows by composing the mirror with \(S\), since the planes are perpendicular. It gives a material constraint, even when an outer field symmetry alone would not by itself establish obstacle symmetry. It does not assume that every half-turn configuration has already been excluded.
