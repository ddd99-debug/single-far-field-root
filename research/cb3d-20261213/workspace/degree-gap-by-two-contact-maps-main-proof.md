# A degree gap for arbitrary hyperbolic competitors and a forced double curve

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the reference \(A\) of the appended regular case, with real homogeneous hyperbolic polynomial \(P\) of degree \(r\ge3\), smooth projective surface, smooth top plane curve transverse to the isotropic conic and smooth complete intersection \(C_P\) of \(P=0\) with \(P_X\cdot P_X=0\). Let \(B\) be any original solid which is a bounded nonvanishing component of a real homogeneous polynomial hyperbolic with respect to a lifted interior point, of arbitrary degree. Use a reduced irreducible real equation \(Q\) for its complete wall as justified below and set \(s=\deg Q\). Fix any prescribed \(k>0\) and \(d\in S^2\). If the one complex column agrees, put \(N=r(r-1)^2\). We have the following consequences.

* Whenever \(s(s-1)<N\), either \(A=B\) or \(s\ge 4r-4\) and the restriction of \(Q\) to \(P=0\) contains twice the entire curve \(C_P\). In fact for distinct bodies
\[
                Q=H P+J(P_X\cdot P_X)^2                              \tag{I}
\]
with homogeneous polynomials of the corresponding degrees and \(J\ne0\). These conclusions also hold **without this numerical test** if the top plane curve of \(Q\) is smooth and transverse to the isotropic conic, even with finite singularities of its projective surface.
* Thus in every degree \(r\ge3\) competitors of degree at most \(r\) are determined without complex regularity on that side. The range is strictly larger than this for \(r\ge4\). In general for distinct bodies at least one of \(s(s-1)\ge N\) or \(s\ge4r-4\) is necessary.

Only \(Q\)'s own real wall is assumed smooth on the rival side of the numerical test. No general uniqueness for arbitrary pairs is claimed.

## Proof

### Preliminary reductions, including the rational inverse for the reference



Use the appended results and notation, with the appended proofs of Propositions 386–389. For \(A\), the projective tangent map on \(C_P\) is birational onto its image \(L\). To verify this extra assertion, the spatial normal direction \([P_X]\) varies since it defines a morphism by the three partials without a base point on the curve and pulls back \(\mathcal O(1)\) to the positive-degree \(\mathcal O(r-1)\). If the plane map had degree greater than one, a component of \(C_P\times_L C_P\) off the diagonal would dominate \(L\) (over a general point in characteristic zero there would be distinct points in the fiber). On the normalization of its closure, the identical argument (6)–(8) of the appended proof, using this reference surface for both factors, forces identical point maps. This is impossible. Thus birationality holds. In particular the degree of the projection of \(L\) onto the conic of spatial directions, counted over a general direction, is
\[
                 N=r(r-1)^2.                                        \tag{9}
\]
In fact the direction hyperplane bundle has degree \(2r(r-1)^2\) on \(C_P\), and degree two on the spatial conic. The degree of \(L\) in dual projective space is \(2N\) by the same calculation for the four partials. Over a general direction the \(N\) plane offsets are distinct.

### Access when the real equation has multiple factors or nonreal singularities

The cone argument in the appendix makes \(B\) convex and gives the real-root property (2) at every point of \(B\). Its smooth wall is real analytic even in the presence of polynomial multiplicities. We give details. Near each point take it as a smooth graph in the normal coordinate \(w\) over the real tangent plane. The restriction of \(Q\) to the normal line is a nonzero polynomial, since this line enters \(B\). On a sufficiently small base disk a fixed coefficient of the polynomial in \(w\) is nonzero. Along every real line in the base disk the smooth graph is therefore analytic. Indeed at an arbitrary point on the line the bounded roots have convergent one-variable Puiseux expansions on either side, by the plane curve Puiseux theorem after discarding repetitions. A continuous selection chooses one such expansion on a sufficiently short one-sided interval since distinct branches cannot keep crossing there. Smoothness removes all nonintegral powers and fixes the same Taylor expansion on both sides. To see joint analyticity, the homogeneous Taylor polynomials \(H_j\) of the graph at the origin have \(|H_j(e)|\le M^{j+1}\) for all \(j\) in each real direction \(e\), with some direction-dependent integer \(M\). By Baire there is an open arc with one bound. After a linear rotation, homogeneity gives such an exponential bound for the one-variable polynomials \(H_j(1,t)\) on a fixed nonempty real interval. The Chebyshev expansion on that interval bounds their coefficients exponentially (the Chebyshev polynomials obey a fixed three-term recurrence after rescaling). Thus the Taylor series converges in a disk, and equals the graph there by analytic identity on each radial segment.

On this connected analytic wall at least one complex irreducible homogeneous factor vanishes identically by analytic identity. Its conjugate must be proportional to it, since otherwise two different surfaces contain the same complexified open wall patch. Take a real scaling and now denote this factor by \(Q\), with degree \(s\). Hyperbolicity is inherited by factors and the component is unchanged, since the original wall is contained in its zero set and \(B\) remains connected and disjoint from the zero set. Necessarily \(s\ge2\). A bounded convex body with an analytic wall contains no straight open wall segment, by continuation along the line and compactness. The singular locus of the complex surface has dimension at most one. Avoid, in choosing the common centers \(c\) of the appendix, the finitely many real affine planes which contain a nonlinear affine curve component of that singular locus. Each nonlinear curve lies in at most one plane. The limiting compact set is strictly interior to both bodies by the same wall continuation argument as in the appendix.

For almost every common \(c\) use a failure \(y=c+Rn\) with a forbidden direction \(m=n+i v\) as in (3) of the appendix. Exclude also finitely many projective null directions as needed below. The argument for \(A\) is unchanged and gives
\[
                           [m:-m\cdot y]\in L.                         \tag{10}
\]
These values range over infinitely many directions even after the exclusions.

We explain why the leading coefficient for a line parallel to \(m\) on the second surface cannot prevent reaching the line. For a general null \(m\), expand \(Q(Z+b m,1)\) in \(b\). Its highest generically nonzero coefficient has the form
\[
                              B(m,m\cdot Z)
\]
where \(B(m,t)\) is polynomial of degree at most \(s\) in \(t\) and is not identically zero for general \(m\). To see this decompose the affine polynomial into a finite sum of \((Z^2)^l H_j(Z)\) with \(H_j\) homogeneous harmonic of degree \(j\), by homogeneous harmonic decomposition. Combine like terms. A term has highest coefficient \((2m\cdot Z)^l H_j(m)\) at \(b^{l+j}\). For the largest \(l+j\) occurring, different terms have different \(l\), and a nonzero harmonic homogeneous polynomial does not vanish identically on the null cone (it would be divisible by \(Z^2\), contrary to the direct harmonic decomposition). This proves the claim, including its covariance under rescaling \(m\). For a general \(m\) at most \(s\) offsets are lost, whereas \(N>s\) in (9) under the numerical hypothesis \(s(s-1)<N\). Under the alternative smooth transverse top-curve hypothesis (with no degree bound), the leading coefficient in the original expansion is simply \(Q(m,0)\ne0\) off finitely many directions, so the offset count is not needed. Consequently the exceptional values on the irreducible curve \(L\) are finite: the vanishing equation is homogeneous in the plane coordinates with the sign of the offset reversed, and cannot hold identically. Thus we may and do assume the coefficient is nonzero at (10).

Use \(a,b\) of the planar continuation in the appendix on side \(B\). The leading coefficient in \(b\) is now possibly variable, but is nonzero at \(a=R\), by the preceding paragraph with the constant scaling of \(b\) taken into account. Along the inward ray near \(a=b=h\) the real analytic wall germ itself has a simple implicit graph in \(b\), by the same real normal calculation as before. This holds for the analytic graph equation of the wall regardless of the multiplicity of \(Q\) there. The graph is a zero trace of the reached total. Along the graph the spatial gradient of \(Q\) cannot vanish identically in this plane. Otherwise the real arc of the planar wall section would be in the singular locus, forcing a nonlinear singular curve in the chosen real plane, which was excluded. At neighboring ordinary points the gradient of \(Q\) is proportional to the local wall conormal, since the analytic wall complexification is contained in its surface. Hence on the planar graph the \(b\)-root is simple for \(Q\) except possibly at isolated parameters near the starting point. Start slightly inside with such a simple root. Avoid also the finitely many zeros of the leading coefficient on the remaining path. Real-rootedness gives the same modulus barrier (4) in the appendix. The continuation has a finite limit, since the leading coefficient is nonzero at \(R\). Just as in the appendix this gives a nontransverse contact in (3). Proposition 389 applies to the reduced irreducible surface \(Q=0\), which has a regular real wall patch. Thus the contact point \(Z\) either is regular with spatial normal proportional to \(m\), or belongs to a singular curve whose tangent there is perpendicular to \(m\). In the latter alternative one may take the curve at an ordinary point: the finite point strata are excluded as in the incidence argument of Proposition 389. In either case \(m\cdot Z=m\cdot y\).



### A second contact map on the same plane curve

We use the infinite set of values in (10). Either at infinitely many of them the contact on \(Q=0\) is regular, or infinitely many come from one irreducible singular curve, since the polynomial surface has only finitely many such components. Repeated critical points over a few isolated offsets are irrelevant as the directions in (10) are infinite in number.

In the regular case there is an irreducible component \(J_0\) of
\[
                         Q=Q_X\cdot Q_X=0
\]
with a dense open set of regular affine points of the surface, mapping dominantly to \(L\) under its rational Gauss map. Indeed this is a curve by a real regular wall patch and irreducibility of the surface, and its finitely many rational image closures are curves or points. Distinct irreducible curves have finite intersection. Use the normalization \(H_0\) of this component with its extended map of curves to \(L\). Its projective point map \(z_B=[X_B:T_B]\) has pulled-back hyperplane degree
\[
                           h_B\le 2s(s-1)                             \tag{II}
\]
by Bézout.

For the singular case choose the projective closure \(J_0\) of the singular curve through the contacts. Its degree is at most \(s(s-1)\) by intersecting \(Q\) with one nonzero first partial not divisible by \(Q\). On its smooth affine part consider the incidence with projective spatial null directions annihilating the tangent. There are at most two such directions at each point, by the conic equation in a projective line. Hence the incidence has dimension at most one and we may choose a curve component whose image \([m:-m\cdot Z]\) is dense in \(L\), by the same finite intersection argument. Use the normalization \(H_0\) of the projective closure of that incidence component, with point map \(z_B\) to \(J_0\). The projection to \(J_0\) has degree at most two and is nonconstant since the directions are infinite in number with finite choices at a smooth point. Thus (II) holds in this case too. In each case the plane map extends on \(H_0\), since a rational map of a nonsingular complete curve to a projective variety extends.

The birational inverse for the reference gives a point map \(z_A=[X_A:T_A]\) on \(H_0\) onto its whole \(C_P\). For both maps, with \([m:p]\) the common plane, the two identities (6) in the appendix hold. For \(B\) in the singular case they follow on the generic affine locus from incidence and annihilation of the tangent, followed by continuation. The same identities hold even at points where the original Gauss map had a base point.

### The degree comparison

Let \(e\ge1\) be the degree of \(H_0\to L\). The direction line bundle \(M\) of the appendix, meaning the pullback of \(\mathcal O(1)\) from the plane of spatial directions, has degree \(2Ne\) by (9). Write \(D_A,D_B\) for the divisors of the terminal coordinates \(T_A,T_B\). Formula (7) in the appendix gives
\[
              \operatorname{ord}D_A=\max(0,\alpha-\operatorname{ord}p'),
              \qquad D_B\ge D_A .
\]
The second conclusion requires no regularity at all for the rival at infinity. It follows from \(p'T_B=-m'\cdot X_B\), whose right side has order at least \(\alpha\) in the specified normalization. Since the position difference is orthogonal to \(m,m'\), it is a holomorphic section of
\[
                              M^{-1}\otimes\mathcal O(D_B).
\]
Under the numerical hypothesis the degree is at most \(2s(s-1)-2Ne<0\). Thus \(z_A=z_B\). This also works without the numerical hypothesis for a smooth transverse top curve of \(Q\). In that case there are no singular curves of the surface, since each would meet infinity where the surface is smooth. At infinity the spatial gradient is nonzero and its projective direction agrees with \(m\) by continuity of the Gauss map there. The calculation (7) gives equality \(D_B=D_A\), and the degree in question is then \((2-r)\deg D_A<0\).

Consequently \(Q\) vanishes along \(C_P\), and its differential in projective tangent directions to \(P=0\) is zero at a general point of that curve, by equality of the projective tangent planes or by singularity of \(Q\) itself. On the smooth surface \(P=0\) the equation \(R=P_X\cdot P_X\) cuts out \(C_P\) simply as a smooth irreducible divisor. If \(Q\) does not vanish identically on that surface its section there must then vanish at order at least two on \(C_P\), as seen in the local parameter \(R\) after dehomogenization. Therefore \(Q/R^2\) on that surface is a regular section of \(\mathcal O(s-4r+4)\). One can also see regularity by taking the division at the generic point and using absence of any divisorial poles on the smooth surface. A negative power has no nonzero section, by restriction to general plane sections. For nonnegative exponent this section is the restriction of a homogeneous polynomial \(J\), by the hypersurface ideal sequence and vanishing of first cohomology of line bundles on projective three-space. This gives (I). If \(Q\) vanishes identically on \(P=0\), irreducibility gives proportionality, and the open intersection of the real components gives their equality. Finally \(r(r-1)<N\) for \(r\ge3\) and \(r(r+1)<N\) for \(r\ge4\), as asserted.

### Appended regular case and exterior arguments

