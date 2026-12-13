# The width of a closed reflecting wall and a restriction on integrable comparison chambers

## Statement

Let \(S\) be the complete compact \(C^2\) boundary of a bounded smooth solid with nonempty interior in \(\mathbb R^N\), \(N\ge2\). For unit velocities \(v\) consider a real even first integral of straight rays of the form
\[
                     I(x,v)=x\cdot\Phi(v)+a(v),\qquad v\cdot\Phi(v)=0,
\]
with \(\Phi,a\) of class \(C^2\) on the sphere. Suppose \(I(x,v)\) is invariant under specular reflection of \(v\) at every \(x\in S\). Then \(\Phi=0\) and \(a\) is constant. Convexity of the solid and polynomial dependence on velocity are unnecessary.

Return to three dimensions, a preassigned \(k>0,\ |d|=1\), the unit plane \(p=e^{ikd\cdot x}\), complete complex far field, and the original smooth connected CB materials, walls and individual exteriors. Let \(W\) be a bounded true zero room of one such actual total as in the attached proof. Suppose its smooth faces contain a complete compact embedded \(C^2\) wall \(S\) (it suffices that the reflection laws on the faces extend to the entire \(S\)). For each real quadratic expression
\[
 Q(x,v)=(x\times v)^\top B(x\times v)+2(x\times v)^\top C v+v^\top A v,
 \qquad A=A^\top,\quad B=B^\top,
\]
which is specularly invariant at all room faces, call the energy the expression \(|v|^2\). The vector space of these expressions modulo multiples of the energy has dimension at most one. Thus **two linearly independent quadratic integrals modulo energy on the common faces forbid an exact original strict nested match at every frequency and direction**. The statement also applies to rooms with additional nonsmooth faces when the tested smooth closed wall exists.

If \(S\) is centrally symmetric about \(o\) and any such nontrivial integral exists at a true zero room, then in coordinates centered at \(o\) it has the form
\[
               Q(x,v)=c|v|^2+b\big((x\times v)\cdot d\big)^2,\qquad b\ne0 .
\]
Every complete smooth wall where this same integral is preserved is a surface of revolution about \(o+\mathbb R d\). In particular, for an original strict nested pair with a centrally symmetric member, a common nontrivial quadratic integral requires **both complete obstacles** to have this same axis of revolution parallel to the prescribed incidence. Each result concerns geometries carrying the specified integral; general smooth rooms are allowed in the original conjecture.

## Proof

**Width along a flow of unit velocities.** Denote the closure of the solid bounded by \(S\) by \(D_0\). For unit \(n\) choose any support points \(x_+,x_-\) of \(D_0\) in the directions \(n,-n\), respectively. Their outward normals are \(n,-n\). The two reflecting tangent planes have the same linear reflection on velocities. Near \(v=n\) the map \(v\mapsto-r_n(v)\), where \(r_n(v)=v-2(v\cdot n)n\), fixes \(n\) and differentiates as minus the identity on its tangent plane. Reflection invariance and evenness of \(I\) therefore give \(D_v I(x_\pm,n)[\xi]=0\) for every \(\xi\perp n\). On subtracting, with \(y=x_+-x_-\), this becomes
\[
                        y\cdot D\Phi(n)[\xi]=0.                       \tag{1}
\]
Here \(D\Phi\) is the ordinary ambient differential of the sphere map, retaining its normal component.

Let \(H(n)=y\cdot n\) be the width of \(D_0\) in direction \(n\). There is a fixed \(r>0\) such that an interior tangent ball of radius \(r\) exists at every boundary point, by compactness and the \(C^2\) tubular neighborhood. The balls at \(x_+\) and \(x_-\) have centers \(x_+-rn\) and \(x_-+rn\). Testing them in any unit direction \(m\) gives
\[
                        H(m)\ \ge\ (y-2rn)\cdot m+2r .               \tag{2}
\]
Equality holds at \(m=n\), with no uniqueness assumption on the support points.

Let \(n(t)\) be any complete orbit of the tangent vector field \(\Phi\) on the unit sphere. Then \(n''=D\Phi(n)[\Phi(n)]\), so \(y\cdot n''=0\) by (1), whereas \(n\cdot n''=-|\Phi(n)|^2\). Consequently the bounded continuous function \(h(t)=H(n(t))\) satisfies
\[
                              h''\ \ge\ 2r|\Phi(n(t))|^2
\]
in the distributional sense on \(\mathbb R\). Indeed apply (2) at time \(t\) to \(n(t+s)\) and \(n(t-s)\), subtract \(2h(t)\), and divide by \(s^2\). The remainder in the Taylor expansion is uniform on compact time intervals because the support differences \(y\) are uniformly bounded and \(n''\) is continuous. Integrating against any nonnegative smooth compactly supported test and passing to the limit proves the inequality. A bounded convex function on the entire real line is constant, so \(\Phi\) vanishes along every orbit and therefore everywhere. With \(I=a(v)\) alone, every hyperplane reflection preserves \(a\), since every normal direction is attained at a support point. The orthogonal group acts transitively, proving constancy.

**Number of independent quadratic integrals.** If \(B=0\), the displayed \(Q\) on the unit sphere has precisely the above form with \(\Phi(v)=2v\times Cv\). Hence, in the presence of one complete reflecting \(S\), the only such quadratic expression is the energy times a constant (equality for all velocities follows by homogeneity). In particular if the \(x\)-linear term alone is reflection invariant it vanishes identically, and its coefficient matrix \(C\) is scalar because \(v\times Cv=0\) for every \(v\). For a general expression the angular matrix \(B\) is uniquely determined by the quadratic-in-\(x\) part, since \(x\times v\) can be any vector. The attached physical proof establishes \(B=b\,dd^\top\) for every candidate integral of a genuine zero room, including all real indefinite forms. Taking \(B\) thus embeds the vector space of integrals modulo energy into a one-dimensional line. In a strict nesting with matched complete data the true total for the inner obstacle vanishes on both complete walls of \(W=B_{\rm out}\setminus\bar D_{\rm in}\), by exterior uniqueness. The shell is connected: any point in it can reach an inner collar of \(\partial B_{\rm out}\) along the inner body's connected exterior before first leaving \(B_{\rm out}\); this whole inner collar is connected and disjoint from the smaller body. Hence the proved room test applies. More generally the argument only needs the specified room and one full reflecting wall.

**A central symmetry.** Use the center of symmetry of \(S\) as origin. Its reflection sends \((x,v)\) to \((-x,-v)\). It gives another integral on the entire \(S\); taking the difference eliminates both the constant and quadratic spatial terms. The first part on \(S\) forces the mixed term to vanish, even when other room faces lack the symmetry. With the physical condition \(B=bdd^\top\) this leaves the tensor
\[
                             T_x=A+b X(x)X(x)^\top,\qquad X(x)=d\times x.
\]
If \(b=0\) the integral is trivial. At an extremum of the height in direction \(d\) the reflecting normal is \(d\); since \(X\perp d\), the principal-normal reflection law gives \(Ad=c d\). At all wall points with \(0<|n\cdot d|<1\), the same law yields
\[
          \det(A_\perp-cI+b X_\perp X_\perp^\top)=0,
\]
where \(A_\perp\) is the transverse \(2\)-by-\(2\) block. Such an open patch exists because the normals at maxima of arbitrary height functions exhaust the sphere. Since the normal has nonzero \(d\) component, orthogonal projection of the patch along \(d\) onto the transverse plane contains an open set. The variable \(X_\perp\) is a fixed quarter turn of that projected coordinate. The displayed polynomial therefore vanishes for every \(X_\perp\in\mathbb R^2\). For \(M=A_\perp-cI\) it reads \(\det M+bX_\perp^\top\operatorname{adj}(M)X_\perp=0\), so the symmetric \(2\)-by-\(2\) matrix \(M\) vanishes. This gives the asserted expression for \(Q\).

On any other complete smooth reflecting wall the principal-normal condition for \(XX^\top\) says that \(X\) is tangent or normal. Off the axis these two alternatives are disjoint and constant in type on each connected component. A normal-type component would have the nonzero constant vector \(d\) tangent everywhere on it. Its straight integral curve through a point on that component remains a fixed positive distance from the axis and cannot end in finite time on another component, by closedness of the wall and openness of the normal type off the axis. The whole straight line would lie on a compact wall. Thus \(X\) is tangent everywhere, and its rotation flow preserves the wall, hence its bounded material side. This finishes the proof.
