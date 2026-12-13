# Identification by one plane for an open class of algebraic solids in every degree at least three

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any prescribed \(k>0,d\in S^2\). We consider real homogeneous polynomials \(P(X,T)\), \(X\in\mathbb C^3\), of degree \(r\ge2\) with the following conditions.

1. The material \(D\) is a nonempty bounded component of \(\{x:P(x,1)\ne0\}\) and \(P\) is hyperbolic with respect to \((o,1)\) for some \(o\in D\). This means \(P(o,1)\ne0\) and every polynomial \(t\mapsto P(Z+t(o,1))\) for real \(Z\in\mathbb R^4\) has only real zeros.
2. The complex projective surface \(P=0\) is smooth. At infinity \(P(X,0)=0\) is a smooth plane curve transverse to \(X\cdot X=0\). All complex dot products are bilinear.

Let \(A,B\) be two original solids of this type. Only for \(A\) require degree \(r\ge3\) and the following further condition, writing \(N=P_X\) for the three spatial partials of the polynomial of \(A\).
\[
           C_P=\{P=0,\quad N\cdot N=0\}\subset\mathbb P^3
     \quad\text{is a smooth complete intersection of the two equations}.      \tag{1}
\]
In particular smoothness here includes the Jacobian rank two condition. There is no requirement that \(B\) have the same degree, that (1) hold for \(B\), or that the two bodies be nested.

**If the complete complex far fields of these two solids agree for the one prescribed plane, the two polynomials are proportional and the solids agree.** The coefficient restrictions on the complex geometry, including (1), hold on a nonempty Zariski open set in every degree \(r\ge3\), and the hypotheses with the real solid hold on nonempty Euclidean open sets in all those degrees. This is a uniqueness result within the stated class, not against arbitrary smooth rivals.

The mechanism is that any common scattered field forces the two projective surfaces to have an entire common curve of tangent planes with null spatial normal. The parameter dependence of the planes recovers the poles of the points of contact. In higher degree this precludes motion of the point along a null ruling even when the map to the curve of planes is many to one.

## Proof

### Real geometry and the exterior determined by the data

We use the hyperbolicity cone theorem of Gårding (for example Bauschke, Güler, Lewis and Sendov, *Hyperbolic Polynomials and Convex Analysis*, Fact 2.7, https://people.orie.cornell.edu/aslewis/publications/01-hyperbolic.pdf). The cone containing \((o,1)\) is convex and every point of it is a hyperbolicity direction. This is the component of nonvanishing there, since all characteristic roots stay strictly positive along paths starting there in that component. Its affine slice is exactly \(D\) by convexity and the component definition. Hence \(D\) is convex and for every \(c\in D\) and every real direction \(w\ne0\), every finite root of
\[
                              P(c+t w,1)=0                            \tag{2}
\]
is real. Indeed a nonzero root gives the reciprocal root along \((c,1)\) from \((w,0)\). We do not need strict hyperbolicity. Smoothness in condition 2 gives a real analytic wall since the affine spatial gradient never vanishes there, by Euler's identity.

The common scattered wave at infinity is fixed by Rellich. It is nonzero since the incident plane is nowhere zero. We use Propositions 386–389, included with their proofs below. For a real center \(c\) let \(R=\mathcal R(c)\) be the limiting exterior radius defined there. All real failures of continuation at this sphere lie in the intersection \(K\) of the closed limiting balls over all centers, by Proposition 388. At positive radius a failure exists, and at most one center has zero radius. Thus \(K\ne\varnothing\).

In fact \(K\) is strictly inside each solid. To see this, analytic boundary regularity for the homogeneous Dirichlet problem continues the true solution through the wall locally, for example by the analytic boundary shift theorem, Theorem 2.7.1 in https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf . Its hypotheses hold locally on the analytic wall for the constant-coefficient elliptic scalar Helmholtz equation with zero Dirichlet data. Local analytic extensions agree in a small collar, by uniqueness of the germs along the wall and compactness, using tubular charts over overlapping wall patches. The scattered solution thus exists on the exterior of a strictly inward parallel compact body. Every ball containing that smaller body gives a radius bound at its center. The intersection of all enclosing closed balls is its convex hull, since a strictly separating plane can be approximated on a bounded set by boundaries of enclosing balls. This hull is compact inside \(D\) by convexity. Apply the argument separately to both materials. In particular \(A\cap B\) is open and nonempty.

Use \(c\) in this intersection, with \(R>0\). By the appended results, for a real failure \(y=c+Rn\), \(|n|=1\), there is a real unit \(v\perp n\) such that on
\[
                     Z=y+\lambda m,\qquad m=n+i v,\qquad
                     |R+2\lambda|>R                                  \tag{3}
\]
no point on either determination admits the holomorphic transverse trace of Proposition 387. Take the total field, adding the known entire incident plane. We can work at almost every such center as in Proposition 389 for the two projective surfaces in their affine charts. These surfaces are irreducible, since two factors of positive degree must meet projectively and would cause a singularity. Neither is identically characteristic since the spatial gradient at a real wall point is nonzero and real.

We may discard any fixed finite set of projective null directions \([m]\). Indeed a fixed direction allows \(n\) only on one real great circle, and the Lipschitz parametrization \(c=Y(n)-Rn\) on bounded radius sets in Proposition 389 excludes these centers at zero volume cost, even for existential choices of \(v\). In particular we discard the finite set at which either top form \(P(m,0)\) vanishes, using transversality at infinity. As the centers vary outside the exceptional sets the chosen directions must take infinitely many projective values.

### Reaching a tangency by a planar algebraic continuation

For either body write its polynomial as \(P\) in this step. Take complex coordinates in the plane through \(c\) with axes \(n,v\),
\[
          a=(Z-c)\cdot(n+i v),\qquad b=(Z-c)\cdot(n-i v),\qquad
          Z=c+\tfrac12(a\bar m+b m).
\]
The exterior used in Proposition 387 here is precisely \(\min(|a|,|b|)>R\), since the squared minimum in its formula equals \(\min(|a|^2,|b|^2)\). For real plane points \(b=\bar a\). Denote the open real plane section of the solid by \(\Omega\) in the \(a\)-plane. We claim
\[
    a\in\Omega,\quad P(Z,1)=0\quad\Longrightarrow\quad |a|\ne|b|.       \tag{4}
\]
Indeed when the moduli are equal and nonzero \(Z-c\) is a complex scalar times a real vector in the plane. By (2) the point would be real, hence \(b=\bar a\) and that interior point would lie on \(P=0\). The zero-modulus case is also impossible.

The ray from \(c\) along \(n\) hits the boundary at \(a=b=h>R\) since \(y\) is in the open solid. The polynomial has a simple root in \(b\) there. In fact the real outward normal has strictly positive dot product with \(n\), by the supporting plane of the convex solid and the interior position of \(c\). If \(g=P_X(c+hn,1)\cdot m\), then \(\Re g\ne0\) and
\[
                        b'(h)=-\bar g/g,\qquad \Re b'(h)<1.
\]
Thus just to the left of \(h\) on the real \(a\)-axis the root has \(|b|>|a|\). The physical wall gives zero trace on its complex surface germ at the starting point. Indeed that point is reachable from infinity outside the radius-\(R\) ball in the true fluid up to the wall by the same ray. The local analytic Dirichlet continuation therefore agrees with the ball determination by the identity theorem, and the real analytic patch is maximally totally real in the surface.

Continue this root, starting just below \(h\), along a path arbitrarily close to the interval down to \(R\), with \(a\in\Omega,\ |a|>R\) and ending in a straight real approach \(a\downarrow R\). This is possible as follows. The planar polynomial in \(b\) has constant nonzero leading coefficient \(2^{-r}P(m,0)\) for degree \(r\). Its factor containing the simple starting root occurs once, and one need avoid only finitely many base points from its discriminant and its intersections with other factors. One may take the factor monic since the whole polynomial has constant leading coefficient. The open segment \(R<a<h\) is inside \(\Omega\), so finite detours are available. A possible exceptional point at \(R\) is approached without crossing it. By (4) the root always has \(|b|>|a|\). Thus the path stays on the lifted exterior, and the full two-complex-dimensional zero trace propagates on the smooth surface germs, by using successive implicit charts with nonzero \(b\) derivative. Only the determination reached along this path is asserted to vanish.

At \(a=R\) the root has a finite limit \(b_0\), by boundedness and the finite limiting root set (the cluster set of a continuous bounded branch at the end of an interval is connected). Here \(R\in\Omega\), so (4) gives \(|b_0|>R\). We have reached (3). If the line intersection were transverse the implicit graph, now also with the third coordinate free, would give a holomorphic zero trace on the exterior side. More explicitly, in the centered-at-\(y\) coordinates of Proposition 387 the side (386.1) for a sufficiently large constant lies in this exterior uniformly near \(b_0\). The connected side of the graph contains the terminating real approach in its base. The continued zero holds there by holomorphic identity, and is a trace of exactly the prohibited kind. This proves tangency. The argument works simultaneously for both bodies, possibly with different \(b_0\)'s and sheet determinations.

By Proposition 389 the reached tangency belongs to a family \(C(s),m(s)\) with \(m\cdot C'=0,\ C'\notin\mathbb C m\) and \(C(s)\) on the surface. Since the tangent plane at the point contains the independent vectors \(m,C'\), it is precisely \(m^\perp\) in spatial tangent coordinates. Thus its projective tangent covector is
\[
                       [m:-m\cdot y].                                \tag{5}
\]
In particular **the entire tangent plane**, including its offset, agrees for the two bodies whatever the two values of \(\lambda\).

### The common plane curve

For either polynomial write \(S_P\) for its projective surface, \(C_P\) for the locus in (1) even when not assumed smooth, and
\[
                 g_P=[P_X:P_T]\colon S_P\longrightarrow(\mathbb P^3)^*
\]
for its Gauss map. It has no base points. On \(C_P\) the spatial part \(P_X\) is nowhere zero, by Euler's identity at finite points and smoothness of the top plane curve at infinity. Also \(C_P\) is a projective curve, since the second equation is nonzero at the real wall and the surface is irreducible. For \(A\) the curve is irreducible. Indeed a smooth projective complete intersection curve is connected. Here the usual Koszul resolution
\[
  0\to\mathcal O(-r-2r+2)\to\mathcal O(-r)\oplus\mathcal O(-2r+2)
       \to\mathcal I_{C_P}\to0
\]
and vanishing of the intermediate cohomologies of line bundles on \(\mathbb P^3\) give \(H^0(C_P,\mathcal O)=\mathbb C\), whence connectedness, and smooth components would be disjoint. For the vanishing see https://stacks.math.columbia.edu/tag/01XS . Its degree is \(2r(r-1)\) by Bézout.

There are infinitely many common values (5) with infinitely many directions. Projective images are closed, so there are irreducible curve components on the two sides with a common image curve \(L\) under the respective Gauss maps, on which the spatial direction is nonconstant. Indeed distinct irreducible projective curves intersect in only finitely many points, and there are only finitely many components. Use the reduced curves for this step. The component on side \(A\) is all of \(C_P\) there.

Take a smooth connected projective curve \(H\) mapping finitely and surjectively onto both chosen components with the same plane map. For instance normalize a component dominating \(L\) of their fiber product over \(L\). Nonconstant maps of projective integral curves are finite, and a dominating component exists by surjectivity and finiteness of the number of components. Denote the two point maps by \([X_i:T_i]\) on \(H\), and their common tangent plane by \([m:p]\), with direction map \([m]\) to the spatial conic. The \(X_i,T_i\) are the coordinate sections of the respective pulled-back hyperplane bundles. The following calculation uses holomorphic local lifts with one nonzero component of \(m\) normalized to one.

### Recovering the points from the tangent planes

With prime denoting a local derivative on \(H\), incidence and tangency give
\[
                  m\cdot X_i+p T_i=0,\qquad
                  m'\cdot X_i+p' T_i=0.                              \tag{6}
\]
The second identity follows by differentiation since the point derivative lies in the projective tangent plane. Write \(\alpha\) for the minimum order of the entries of \(m'\) in this normalization at the point of \(H\). It is finite by nonconstancy. The leading derivative vector \(e\) is perpendicular to \(m\), by \(m^2=0\), and independent of \(m\) since the normalized entry has zero derivative. Hence the orthogonal complement of \(m,e\) is exactly \(\mathbb C m\).

Neither \(T_i\) vanishes identically. Indeed at an infinity point \(X_i\) cannot be proportional to \(m\), since that would put \(X_i\) on the isotropic conic with the same tangent as the corresponding top form, contrary to transversality. If the component were entirely at infinity (6) at an ordinary point would force that proportionality. At a zero of \(T_i\) the first identity in (6) gives \(m\cdot X_i=0\), so \(e\cdot X_i\ne0\). Therefore \(\operatorname{ord}(m'\cdot X_i)=\alpha\) there. At every finite point the second identity gives \(\operatorname{ord}p'\ge\alpha\). Consequently
\[
           \operatorname{ord} T_i=\max(0,\alpha-\operatorname{ord}p') .      \tag{7}
\]
Use order \(+\infty\) for an identically zero derivative. This formula compares the two point maps using the same local lifts of the plane and works also at ramification points of either map. Let \(D_\infty\) denote the common effective divisor of the two \(T_i\)'s and \(h=\deg D_\infty>0\), positive by nonconstancy of the point maps and projectivity.

Let \(M\) be the hyperplane bundle pulled back by the common direction map \([m]\) into \(\mathbb P^2\). For each side of degree \(r_i\) the spatial partial derivatives of degree \(r_i-1\) define this map without a base point on the corresponding component. Therefore
\[
                       \deg M=(r_i-1)h .                              \tag{8}
\]
In particular the two degrees are equal, hence both are \(r\ge3\).

The difference \(X_1/T_1-X_2/T_2\) has poles bounded by \(D_\infty\). It is perpendicular to \(m,m'\) by (6) at generic points, so is a vector along the null direction \(m\). Thus it is a holomorphic section of \(M^{-1}\otimes\mathcal O(D_\infty)\): the tautological direction line is \(M^{-1}\) in the trivial rank-three bundle, and the containment extends after pole removal by closedness. The degree of that bundle is \((2-r)h<0\), so the section is zero. This proves equality of the point maps, without assuming an injective Gauss map.

The polynomial of \(B\) now vanishes on the whole curve \(C_P\) of \(A\). Two distinct irreducible degree \(r\) surfaces could not contain this irreducible curve of degree \(2r(r-1)>r^2\), by Bézout. Thus the polynomials are proportional. The real components have common interior and must coincide.

### Nonempty families

For clarity we verify genericity of the complex conditions. In the space of homogeneous forms of degree \(r\ge3\), singular projective surfaces, singular top plane curves and failures of transversality to the fixed smooth conic at infinity are avoided on a nonempty Zariski open set. At a fixed projective point the value and the three first derivatives in a chart impose four independent linear conditions for singularity. For the top form this count is three on a plane. For nontransversality, value and derivative along the conic impose two conditions at a point of the one-dimensional conic. These counts suffice by incidence dimension and projectivity.

For (1) at a fixed affine point the value is zero and the nonzero spatial gradient is null, two conditions on the first jet. With this fixed gradient \(N\), failure of independence requires the spatial Hessian times \(N\) to be proportional to \(N\), two more independent conditions since symmetric matrices applied to a fixed nonzero vector span the vector space. The affine two-jet is free, giving total codimension four over a three-dimensional base. At infinity write \(P_0(X)=P(X,0)\). At a point with \(P_0=0\) and nonzero null gradient \(N\), transversality already ensures \(N\notin\mathbb C X\). The value-zero and null-gradient constraints impose at least two conditions. In fact after fixing value zero the gradient ranges over \(X^\perp\), whose quadratic form is not identically zero. The vector \(N\) gives a nonzero projective tangent to the top curve because \(N^2=0\). Failure of rank two for the two full equations requires
\[
                         N^t P_0''(X)N=0 .
\]
This is another independent condition by varying the second jet in the indicated nonzero projective direction with the first jet fixed. Thus there are at least three conditions over a plane. The bad incidences have smaller dimension than the parameter space, so their algebraic closures can be avoided. All these tests are defined over the reals.

Finally take a product of the homogeneous quadrics \(R_j^2 T^2-X^2\) for distinct positive radii, times \(T\) if the prescribed degree is odd. It is hyperbolic with respect to \((0,1)\). For each real unit \(w\) the polynomial in \(t\) at \((w,t)\) has all roots simple, real and uniformly separated, including the extra root zero in odd degree. This persists under small real coefficient perturbations by compactness and preserves hyperbolicity by shifting and scaling. The innermost wall persists as a smooth radial graph enclosing a bounded component at the origin, by the simple radial root and uniform nonvanishing inside away from that wall. This gives original solids, and the complex open conditions hold for a dense open subset of this real neighborhood since a proper algebraic subset has empty real interior. This finishes the proof.

### Included proofs of the exterior continuation and incidence results

The following proof components retain their local notation and numbering. The minimum-distance symbol in the exterior argument is unrelated to the later projective direction coordinate.

