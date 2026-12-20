# At most one nodal projective rival at any prescribed plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the hyperbolic reference \(A\) and comparison class of the coincident contact theorem (A) proved in the appendix. Explicitly \(A\) is a bounded nonvanishing component of a real homogeneous hyperbolic equation \(P(X,T)\) of degree \(r\ge3\) in the affine chart \(T=1\), with hyperbolicity direction a lifted interior point. The complex projective surface is smooth. Its top plane curve is smooth and transverse to the isotropic conic, and
\[
          C=\{P=R=0\},\qquad M=P_X,\quad R=M\cdot M
\]
is a smooth complete intersection. A competitor is likewise an original bounded hyperbolic component. Its irreducible real wall factor \(Q\), of degree \(s\), has at worst isolated ordinary double points on its complex projective surface. Require either smoothness and transversality to the isotropic conic of its top plane curve, or \(s(s-1)<r(r-1)^2\).

At any one prescribed \(k,d\) there is **at most one** such competitor different from \(A\) with the same complete complex far field. Thus the total number including \(A\) is at most two in this class, with no dependence on wavelength or size. Any such different competitor has every Euclidean symmetry of \(A\) whose linear part fixes \(d\). This does not exclude a lone competitor of the residual degree \(4r-4\) in (A) or settle unrestricted CB.

## Proof

### 1. Putting the three traces on one cover

Suppose there are two different competitors, each different from \(A\). By the appendix their normalized real equations have the form
\[
    Q_j=R^2-4P D+P R L_j+P^2 J_j,\quad
    D=M^tP_{XX}M,\quad
    \deg L_j=r-2,\quad \deg J_j=2r-4,\qquad j=1,2 .                  \tag{1}
\]
The data-determined intersection of the closed limiting balls is nonempty and strictly inside **all three** bodies by the proof in the appendix. Thus we may take centers in a common open set. Use one general center and the same forbidden direction of the reference for both comparisons, avoiding the union of the two exceptional sets in that proof. The reference trace is selected by the same planar path in each comparison. The contacts are at the same general affine point of \(C\) on the same null ruling. Opposite determinations of the field there are impossible by the entire-function argument in the appendix. This is needed since it is one holomorphic solution that will supply all three zero identities.

Use the coordinates of Proposition 390 of the appendix, with a convenient change of transverse vector described below. The chosen determination on a square-root cover \(a=t^2\) is holomorphic in \((t,b,s')\) near the contact, including the curve parameter \(s'\). It has a zero graph from each wall. These are identities of holomorphic germs by continuation of the open traces. We work with germs at general \(s'\), occasionally shrinking or moving along this small open part of the curve to avoid zeros of nonidentically vanishing coefficients. The conormal \(M\) is null and nonzero, \(D\ne0\), and the tangent to \(C\) is orthogonal to \(M\) and independent of \(M\).

### 2. Coordinates defined over the reals

It is important to distinguish real rational functions on \(C\) (defined over \(\mathbb R\)) from their generally nonreal values at a point. We make both the wall coefficients and a coefficient of the wave equation real rational. Work affinely. Choose a constant **real** vector \(p\) with \(M\cdot p\ne0\) locally and set \(m=M/(2M\cdot p)\). Parametrize \(C\) by a real linear coordinate \(s'\) that is locally unramified, writing \(Z_0(s')\) for the position. Derivatives of real rational functions in this coordinate are again real rational by implicit differentiation. Use
\[
                    Z=Z_0(s')+b m(s')+a p .
\]
These are regular holomorphic coordinates since \(Z_0'\) and \(m\) span \(m^\perp\). The locus \(a=0\) is the very same ruled surface as in Proposition 390. Its two local defining coordinates differ by a nonzero holomorphic unit. Thus the two square-root charts are related by a local holomorphic coordinate change with a choice of square root of that unit. Take the same choice for all three traces. Their tangent slope ratios in \(b/t\) are unchanged: \(b\) changes by a nonzero scaling on the ruling (and an \(O(a)\) error), while \(t\) changes by a common unit. The trace germs are graphs in the new coordinates by the inverse function theorem.

Write \(Z_0'+b m'=\kappa m+E\), with \(E\) perpendicular to \(p,m\), and \(\lambda=E\cdot E\ne0\) near the contact. The complex bilinear metric in coordinates \(a,b,s'\) has matrix
\[
 \begin{pmatrix}p^2&1/2&\kappa/2\\ 1/2&0&0\\ \kappa/2&0&\lambda\end{pmatrix}.
\]
Indeed \(m\cdot m'=0\) and \(p\cdot m'=0\). Its volume factor is proportional to \(\sqrt{\lambda}\), and its inverse has first row \((0,2,0)\). All coefficients are independent of \(a\). Thus conjugating the total by multiplication by \(\lambda^{1/4}\) cancels the first-order \(\partial_a\) term as in Proposition 390. The resulting germ \(Y\) on the cover has equation
\[
             4Y_{tb}=2t\,{\cal D}(b,s',\partial_b,\partial_{s'})Y,    \tag{2}
\]
of order at most two on the right apart from the factor \(2t\), with the coefficient \(g(s')\) of \(\partial_b^2\) at \(b=0\) real rational on \(C\). In fact it is minus the \(bb\) entry of the inverse metric there. The fourth root does not affect the principal part.

### 3. The first odd term is forced to vanish

Write \(l\) for the first total degree in \((t,b)\) of \(Y\), with coefficients holomorphic in \(s'\). It is positive and finite by the vanishing traces and nonzero incident end. As in the appendix, the leading homogeneous polynomial is
\[
                 Y_l=A(b^l-\alpha^l t^l),\qquad A\ne0 ,
\]
where \(b=\alpha t+O(t^2)\) is the reference root and \(\alpha\ne0\). Its squared slope \(\alpha^2=-2P_a/P_{bb}\) is real rational. The two rival slopes must each be \(i\alpha\) or \(-i\alpha\), and \(4\mid l\) by (A) and its proof. The slopes cannot agree with each other: after putting \(b=t w\) and dividing by \(t^l\), each root in \(w\) is simple at zero. A shared branch would identify the two irreducible surfaces, hence the two bodies by their common interior point and the component property. Label the rivals by the signs \(+,-\), and use \(u=1,i,-i\) for the three slopes relative to \(\alpha\). Write the respective roots as
\[
                      b=u\alpha t+\delta_u t^2+O(t^3).
\]
All three \(\delta_u\) are real rational functions on \(C\): for the appropriate equation \(S=P,Q_+,Q_-\) the cubic coefficient after substitution gives
\[
        \delta_u=-\frac{S_{ab}+(S_{bbb}/6)u^2\alpha^2}{S_{bb}} .
\]
All derivatives here are at \(a=b=0\) and \(u^2\) is real.

Equation (2) at degree \(l-1\) gives
\[
                Y_{l+1}=B b^{l+1}+C_1 t^{l+1}
                                  +\frac{l g A}{4}t^2 b^{l-1}.
\]
Indeed the only contributing term on the right is \(2t g\,\partial_b^2Y_l\). The three vanishing traces give, after division by \(lA(u\alpha)^{l-1}\),
\[
            \delta_u+g/4 + b_1 u^2+c_1 u=0,\quad
            b_1=\frac{B\alpha^2}{lA},\quad
            c_1=\frac{C_1}{lA\alpha^{l-1}} .
\]
Averaging the two rival equations then using the reference equation shows \(b_1,c_1\) are real rational functions on \(C\), even though the separate wave coefficients need not be. Subtracting the two rival equations gives \(\delta_i-\delta_{-i}=-2i c_1\). The smooth complete intersection is irreducible and conjugation invariant by the appendix. An identity of rational functions on an open complex germ holds on that curve. Applying the real structure, which fixes each of the rational functions just identified and sends \(i\) to \(-i\), yields
\[
                   c_1=0,\qquad \delta_i=\delta_{-i}.               \tag{3}
\]
This argument would not follow from comparison at a single complex point.

### 4. Parity forbids two different branches

Write \(f_+(t),f_-(t)\) for the two rival roots, with the curve variable suppressed. On the graph \(b=f_+(t)\), the orders of \(P,R\) are exactly two and one: the squared slope is \(-\alpha^2\) and \(R_b\) is a nonzero multiple of \(D\). Also \(Q_{-,b}\) has order one there, since \(Q_{-,bb}\ne0\). Equation (3) implies
\[
                  f_+(t)-f_-(-t)=O(t^3).
\]
Hence \(Q_-(t^2,f_+(t),s')\) has order at least four by Taylor expansion from \(f_-(-t)\). In (1) this forces \((L_--L_+)|_C=0\), since otherwise the \(P R\) term has exact order three. The degree \(r-2\) is below both generator degrees of the homogeneous ideal \((P,R)\) of the smooth complete intersection. Thus \(L_-=L_+\) as polynomials.

If \(J_--J_+\) is nonzero, its degree \(2r-4\) is below \(\deg R\). If it vanishes identically on \(C\), it equals \(P H_0\) for a nonzero form of degree \(r-4\) which cannot vanish identically on \(C\). So the order of \(Q_-(t^2,f_+(t),s')\) is exactly four or six. Regard orders over the meromorphic germs of \(s'\). Taylor expansion again, with first derivative at \(f_-(-t)\) of order one and graph difference of order at least three, gives
\[
                    \operatorname{ord}_t(f_+(t)-f_-(-t))
                                  \in\{3,5\}.                        \tag{4}
\]

But \(Y(t,f_+(t),s')=Y(-t,f_-(-t),s')=0\). At \(b=f_-(-t)\) the derivative \(Y_b(t,b,s')\) has order \(l-1\) by its leading homogeneous term. Thus \(Y(t,f_-(-t),s')\) has order \(l-1\) plus the order in (4), an **even** integer. Higher Taylor terms in the difference have strictly higher order by homogeneity of the initial polynomial and (4). On the other hand this same value is obtained by substituting \(b=f_-(-t)\) into \(Y(t,b,s')-Y(-t,b,s')\). If nonzero, the first odd power of \(t\) in \(Y(t,b,s')\) has coefficient independent of \(b\) by (2), since differentiation in \(b\) of that coefficient uses only the coefficient two indices earlier. The order after substitution is therefore **odd**. Identical vanishing of the odd part is likewise impossible by the finite even order just found. This contradiction proves \(J_-=J_+\). The two equations then coincide, impossible for distinct bodies in view of the common open intersection.

Finally an affine Euclidean symmetry of \(A\) whose linear part fixes \(d\) takes a matching body to another matching body by covariance of the plane experiment, with the incident constant phase corrected. It preserves all the polynomial hypotheses for rivals, including the null conic at infinity. The just proved bound forces invariance of the sole different rival when one exists.

## Appendix. Coincident characteristic contacts and their full supporting proofs



# Coincident contact points, the incident atom, and one possible degree for nodal projective rivals

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the regular reference \(A\) of the appended degree comparison. Thus \(P(X,T)\) is a real homogeneous polynomial of degree \(r\ge3\), hyperbolic with respect to a lifted interior point, with \(A\) the bounded nonvanishing component there. Its complex projective surface and its plane curve at infinity are smooth, the latter transverse to the isotropic conic. Write
\[
  M=P_X,\qquad R_P=M\cdot M,\qquad
  D_P=M^t P_{XX} M,\qquad C=\{P=R_P=0\}.
\]
Here \(X\) comprises the three spatial coordinates only. Assume \(C\) is a smooth complete intersection with the indicated two equations.

Let an original solid \(B\) also be a bounded nonvanishing component of a hyperbolic polynomial with respect to a lifted interior point. Use the irreducible real wall factor \(Q\) justified in the appendix, of degree \(s\). For this result assume the complex projective surface of \(Q\) has at worst isolated ordinary double points, meaning that at every singularity the quadratic part in three local affine coordinates is nonsingular. Suppose either

* the top plane curve of \(Q\) is smooth and transverse to the isotropic conic, with **no restriction on degree**, or
* \(s(s-1)<r(r-1)^2\), with no additional requirement at infinity.

If the single full complex columns agree at any prescribed \(k,d\) and \(B\ne A\), necessarily
\[
  s=4r-4,\qquad
  Q=c_0\big[R_P^2-4P D_P\big]+P R_P L+P^2 J_0,\qquad
       c_0\in\mathbb R\setminus\{0\},                                \tag{A}
\]
for real homogeneous polynomials of the required degrees. Every point of \(C\) with \(D_P=0\) must be an ordinary double point of \(Q\). The zero divisor of \(D_P|_C\) must be simple, so this requires **at least \(2r(r-1)(3r-4)\) distinct nodes**. The result rules out all the other degrees under these hypotheses and gives explicit exclusions also at that degree. The residual case is necessary only. Nothing here assumes complex regularity in the original CB problem or resolves it.

## Proof

### Contact positions for the two physical traces

Use the appended degree comparison and its included exterior and incidence proofs. In particular we have equal holomorphic germs at the end, the same limiting-ball radii and common centers in the open intersection. For almost every center there is a real failure \(y\) and a direction \(m=n+iv\) giving a forbidden transverse trace, as in (3) of the appended regular case. A finite or countable set of projective directions may be discarded at zero cost in centers by the proof there. For both polynomials the planar continuation gives zero on a full open piece of the complex surface reaching the corresponding marked contact point on this ruling. These traces are for the **same** total continued from the free end, with determinations fixed separately by the two paths. Their tangent planes agree at general contacts. Isolated singularities of \(Q\) can be discarded as in Proposition 389.

We specify the point coincidence needed below, since equality of plane curves of normals alone would be insufficient. In the notation of the appended degree comparison the possible regular contact curves on \(Q\) are components of \(Q=Q_X\cdot Q_X=0\). There are finitely many. Discard the finitely many plane values from nondominating components and intersections with other plane-image curves, and any exceptional values of the birational inverse for \(C\). On **each** remaining component dominating the plane curve of \(C\), the negative-degree argument in (II) and the following paragraphs forces equality of the position maps. This works in either hypothesis of the present statement. Hence at our general contacts the two positions coincide, say at \(Z_0\in C\). We also have the identity from that proof
\[
               Q=P H+R_P^2 J,\qquad J\ne0,                           \tag{B}
\]
where the degrees of \(H,J\) are \(s-r,s-4r+4\) respectively. The polynomials can be chosen real by taking real parts. \(C\) is smooth and irreducible, \(s\ge4r-4\), and \(H|_C\) is not identically zero, since the rival has only isolated singularities.

On \(C\), \(D_P\) is not identically zero. Otherwise at a general affine contact \(M\) would be tangent to \(C\), since \(dP(M)=R_P=0\), \(dR_P(M)=2D_P\) in the affine chart. This contradicts the independent tangent in (389.2) for the reference. Equivalently that independent tangent follows by discarding the exceptional null lines of Proposition 389. Thus we can assume \(H D_P\ne0\) at the indicated points, as the lost points are finite. In particular the intersection with the ruling on the reference side has multiplicity exactly two.

### Opposite determinations are impossible at these contacts

First, at most finitely many points at infinity of \(C\) need be considered and at least one exists by positive degree. None is isotropic in its spatial coordinates. Indeed at \([X:0]\in C\), smoothness of the top curve gives \(M\ne0\), and \(X\cdot M=0\). If \(X\) were null, the two null vectors perpendicular to one another would be proportional, contradicting transversality to the conic.

At exterior complex points of the limiting ball the sum of the two determinations of the total is the restriction of **one and the same entire spatial function**
\[
                           E(Z)=2e^{ikd\cdot Z}+V(Z) .               \tag{C}
\]
Indeed use Green's formula on any larger concentric sphere still avoiding the real characteristic circle as in Proposition 387. The two values of the scattered kernel sum to a constant times
\(\sin(k\sqrt{(Z-x)^2})/\sqrt{(Z-x)^2}\), entire, and the corresponding normal derivatives sum to its derivatives. Here and below \(Z^2=Z\cdot Z\). This entire expression for the scattered part is independent even of the center and sphere. Enclose the chosen sphere by a large sphere centered at the origin. The exterior determinations of the scattered wave agree near infinity and the larger sphere can be taken so large that all the common end data there are the physical ones. Green's identity in the intervening region with the entire kernel permits this replacement. Two such large spheres give the same result. Thus the entire function \(V\) is a fixed compact-surface integral with smooth densities and that kernel and its first source derivatives.

We show \(E\) is not identically zero on \(C\) in the affine chart. Approach an infinity point on the smooth curve. If the denominator coordinate has order \(h\ge1\), nonisotropy there gives a holomorphic local parameter \(u\) with
\[
                      Z^2=u^{-2h},\qquad Z=O(u^{-h}).
\]
This uses the nonvanishing holomorphic unit in the Laurent expansion. For all \(2h\) values \(u=\epsilon e^{\pi i j/h}\), \(0\le j<2h\), the square root \(u^{-h}\) is real. Uniformly on the compact integration surface one can evaluate the entire kernel with distance \(u^{-h}+O(1)\) by the expansion about \(Z^2\). Its first source derivatives are also \(O(\epsilon^h)\), since the distance derivatives are bounded and both trigonometric functions are bounded there. Thus \(V(Z)=O(\epsilon^h)\). On the other hand the average of \(d\cdot Z(u)\) over these parameters stays bounded, since all negative Laurent powers have orders at most \(h\). Some value therefore has imaginary part bounded above independently of \(\epsilon\), so the plane has modulus bounded below along such choices. This proves the assertion. By the identity theorem the zeros of \(E|_C\) on the affine curve are at most countable.

Discard these countably many points by their directions. At each of our remaining contacts the two zero traces must be on the **same** determination. To justify taking limits use Proposition 390, whose proof is appended. The contact chart is taken from the reference tangent curve. Near a general contact write the coordinates there as
\[
        Z=C(s')+b\,m(s')+a\,p,\qquad 2m\cdot p=1 ,
\]
with \(C(s')\) a local parametrization of the affine curve and \(m(s')\) its normalized spatial null normal. We write \(s'\) for this local variable to distinguish it from the degree. Use the reference curve also as the marked curve for \(Q\). Its tangent is independent of \(m\), and the contact with \(Q\) is proper at the chosen ruling by the appendices. Both traces are on graphs on a small common open side. In detail, the monic polynomial of each local cluster of \(b\)-roots has discriminant \(a^j\) times a unit after omitting locally discrete values on \(C\), exactly as in Proposition 390. At \(a=0\) the cluster is at \(b=0\) throughout a neighborhood on \(C\), by choosing generic order of intersection with the line there. The graphs are holomorphic after finite ramification in \(a\). The ending zero trace of the planar continuation belongs to one such graph on the side \(\Re a>C_1((\Im a)^2+|s'-s'_0|^2)\) after centering the parameter at the chosen point. Indeed we may take the final planar approach along \(a>0\) with \(s'=s'_0\) in these coordinates, by the choice \(p=\overline{m(s'_0)}/4\) of Proposition 390 and the real segment in the planar proof. Open trace identities hold by continuation of the surface germs, not just on that segment. The two determinations here are marked on this common side with a small \(b\)-disk.

On the determination for the reference, the total extends holomorphically in \((t,b,s')\) with \(a=t^2\), by Proposition 390, using the reference fold (the two \(b\)-roots split linearly in \(t\) since \(P_a P_{bb}\ne0\) there). On the opposite determination the same conclusion follows by subtraction from (C). Each zero trace consequently gives a zero limiting value at its center. Opposite determinations would give \(E(Z_0)=0\), already excluded.

### Root separation at the coincident point

Use the reference determination on the square-root cover, with the nonzero analytic metric factor of Proposition 390 included, and write its transformed solution as \(Y(t,b,s')\). It is not the zero germ by continuation to the incident end. It satisfies
\[
          4Y_{tb}=2t\,\mathcal D(b,s',\partial_b,\partial_{s'})Y,    \tag{D}
\]
with holomorphic coefficients and differential order at most two. The reference zero is
\[
                        b=f(t,s')=\alpha(s')t+O(t^2),
                             \qquad \alpha\ne0 .
\]
Throughout this local analysis coefficients in \(s'\) are treated as holomorphic germs, and we use a general point in their common neighborhood whenever a nonzero leading coefficient as a germ must be nonzero in value.

Grade power series by *total* degree in \(t,b\), and let \(Y_l\) be the first nonzero homogeneous part. Here \(l\ge1\) by the reference trace. Terms of degree \(l-2\) in (D) give \(\partial_t\partial_b Y_l=0\) since the right side has degree at least \(l-1\); this conclusion also holds for \(l=1\). Substitution of the trace gives
\[
              Y_l=A(s')\big[b^l-\alpha(s')^l t^l\big],
                                  \qquad A\not\equiv0 .               \tag{E}
\]
Near a point with \(A\ne0\), every branch of the zero set approaching this point has one of the \(l\) distinct slopes
\[
                       b/t=\zeta\alpha(s')+O(t),\qquad \zeta^l=1 .
\]
Indeed divide \(Y(t,t w,s')\) by \(t^l\) and use the implicit function theorem at each simple root, and Weierstrass preparation in \(b\) at \(t=0\) for exhaustion. The selected rival trace on a possibly further ramified cover must therefore be one of these same analytic branches. It cannot be the branch with \(\zeta=1\), since that branch is unique and would put an open piece of the reference surface on the rival, contradicting irreducibility and distinctness. This argument can be used on the open set in \(s'\) from just one contact: the two trace identities on the open side extend on their covers by the identity theorem. No further assumption on the real set of contact parameters is necessary.

In particular the rival too has a quadratic contact with the line at general points of this local curve. Indeed \(Q_a=H P_a\ne0\) there and \(Q_b=0\), and along its root graph the coefficient of \(t^2\) gives
\[
            P_a+\tfrac12P_{bb}\alpha^2=0,\qquad
            Q_a+\tfrac12Q_{bb}\zeta^2\alpha^2=0 .
\]
As \(m\) is a scalar multiple of \(M\), differentiation of (B) at fixed \(a,s'\) gives
\[
       \zeta^{-2}=\frac{Q_{bb}}{H P_{bb}}=1+\frac{8J D_P}{H}
                                      \quad\text{on }C.               \tag{F}
\]
For example, with \(m=\sigma M\), \(P_{bb}=\sigma^2 D_P\) and \((R_P)_b=2\sigma D_P\). The identity extends from an open set to the whole irreducible curve as one of rational functions. The quotient is homogeneous of degree zero. Since all data on the right are real and the curve is conjugation invariant, the constant on the left is real, hence \(1\) or \(-1\).

### The singularities forced on the rival

If the constant is \(1\), \(J|_C=0\). At any zero of \(H|_C\), necessarily a singularity of \(Q\), the quadratic part of (B) has rank at most two since it is the product of the linear parts of \(P,H\). Such a zero exists because \(s-r>0\) and the restriction is a nonzero section on the complete positive-degree curve. This contradicts the node assumption.

Thus \(\zeta=\pm i\), so in particular \(4\mid l\), and \(H=-4J D_P\) along the curve. If \(s>4r-4\), \(J\) has a zero there by the same degree argument (it cannot vanish identically). At that zero again \(H=J=0\) and the quadratic rank is at most two. Hence \(s=4r-4\) and \(J=c_0\) is a nonzero real constant. Since the complete intersection has its reduced homogeneous ideal generated by \(P,R_P\), the identity for \(H\) on \(C\) gives (A). Here one may also use the Koszul ideal sequence and vanishing of the intermediate cohomology of line bundles on projective three-space as in the appendix.

At every zero of \(D_P|_C\) take \(P,R_P\) as two local coordinates in a dehomogenization and an additional coordinate along \(C\). The quadratic form of \(Q\) is \(P\,dH+c_0 R_P^2\) in these linear coordinates. It is nonsingular only if \(dH\) has a nonzero component in the third coordinate. The restriction of \(D_P\) must therefore have a simple zero. Its degree as a form is \(3r-4\), and \(\deg C=2r(r-1)\). This proves the asserted count, including any points at infinity. The result is for the actual prescribed plane and full complex far field. In particular the use of its atom in (C) cannot be dropped from this proof.

### Appended finite-branch and degree arguments


# Proposition 390. Finite branching of the actual field at a persistent analytic contact

## statement

Use the family (389.2) near a contact (389.1), moving its parameter origin to that contact. Outside locally discrete parameter exceptions, suppose \(U\) of Proposition 387 on one exterior determination vanishes on a local branch of \(S\) reaching the line contact. More precisely, use the side (386.1) in the coordinates below and require vanishing on one of the root graphs there, or on a nonempty open part of that graph. No regularity of \(U\) is required at the contact. Then \(U\) continues to the contact as a holomorphic function on a finite branched cover with branch surface the characteristic ruled surface of (389.2). If the trace vanishes on **all** local determinations of this same root, the ambient field extends holomorphically without branching. Consequently the latter case is impossible on a singular line of Proposition 388.

## proof

Write \(m_0=n+i v\), take \(p=\overline{m_0}/4\), and use the local holomorphic representative \(m(s)\) with \(2m(s)\cdot p=1\). Use coordinates
\[
            \Psi(a,b,s)=C(s)+b m(s)+a p .
\]
Then \(\Psi(0,0,0)=Z\). Choose a local holomorphic \(E(s)\) perpendicular to \(m(s),p\), with \(E^2=1\). By (389.2),
\[
              C'(s)+b m'(s)=\kappa(s)m(s)+\eta(b,s) E(s),
                   \qquad \eta(0,0)\ne0 .
\]
Indeed \(m'\) is perpendicular to both \(m,p\). This proves local invertibility. The function \(m(Z)\) denoting minimum distance in Proposition 387, here calculated about \(c\), has differential \(\Re(m_0\cdot dZ)\) at each point of the nearby original line, by the strict gap \(|R+2\lambda|>R\). Thus on \(a=s=0\) the differential in these new coordinates is \(\Re(da)/2\), with zero transverse \(s\)-term, uniformly on a small \(b\)-disk. Taylor expansion gives a side (386.1) with \(s\) replacing \(z\).

The metric in these coordinates is
\[
                 da\,db+\kappa\,da\,ds+\eta^2 ds^2 .
\]
In the Laplacian the terms with an \(a\)-derivative are exactly \(4\partial_a\partial_b+2\eta_b\partial_a/\eta\), by inversion of the metric and the volume factor proportional to \(\eta\). Thus
\[
        Y=\sqrt{\eta}\,(U\circ\Psi),\qquad
        4Y_{ab}={\cal D}(b,s,\partial_b,\partial_s)Y                 \tag{390.1}
\]
with a linear differential operator of order at most two, with holomorphic coefficients. This conjugation removes the first \(a\)-derivative and requires only a fixed local square root.

The line intersection is isolated by Proposition 389. Use a monic Weierstrass polynomial in \(b\) for the reduced surface. Its discriminant is not identically zero by reducedness in characteristic zero. Locally factor it as \(a^j D_0(a,s)\) with \(D_0(0,s)\) not identically zero. At parameters with \(D_0(0,s)\ne0\), shrinking about that contact gives simple roots off \(a=0\). One may apply the argument on countably many charts along the family, separating the cluster at \(b=0\) if necessary. The discarded parameters are locally discrete in each such chart. On a cover \(a=t^q\) all these roots are holomorphic \(b=\beta(t,s)\): continuation off \(a=0\) only permutes finitely many roots around the puncture, and boundedness gives removal at \(t=0\) by the Laurent expansion in \(t\). Take a root carrying the assumed vanishing, with the determination chosen for \(t>0\) at small real positive \(a\). The old side can be chosen connected and simply connected, so the graph identity propagates on it.

We prove that \(Y(t^q,b,s)\) is holomorphic through \(t=0\), rather than just a formal solution in fractional powers. Use
\[
   t=\tau T,\qquad s=l\tau^{q/2}S_1,\qquad b=\beta(t,s)+h X ,
\]
where \(\tau,l,h\) are positive. Use \(W\) for the pullback of \(Y\), \(w=W_X\), and \(I_X w=\int_0^X w(T,\xi,S_1)\,d\xi\). The zero trace gives \(W=I_X w\). At \(T=1\) the old solution exists for \(|S_1|,|X|\le 2\) if \(l\) is chosen small for the side inequality, \(h\) small for the \(b\)-disk, then \(\tau\) sufficiently small. It is holomorphic also near these initial data.

After the substitution (390.1) becomes
\[
 w_T=\frac{\tau\beta_t}{h}w_X
      +\frac{q\tau^q T^{q-1} h}{4}
       {\cal D}\left(b,s,h^{-1}\partial_X,
          (l\tau^{q/2})^{-1}\partial_{S_1}
                      -h^{-1}\beta_s\partial_X\right) I_X w .       \tag{390.2}
\]
The differential substitutions include differentiation of coefficients, in particular the term containing \(\beta_{ss}\). All coefficient functions after expanding are holomorphic on \(|T-1|\le 4,\ |X|,|S_1|\le2\), and can be made uniformly as small as desired there. In fact for fixed \(l\) they are bounded by a constant times
\[
              \tau/h+\tau^q/h+\tau^{q/2}/l+h/l^2 .
\]
For the last term choose \(h\) small first, then choose \(\tau\) small. Derivatives of \(\beta\) in its original coordinates are bounded on a fixed smaller bidisk. The only second derivative not canceled by \(I_X\) is \(I_X w_{S_1 S_1}\).

Here is a convergent majorant for this longer time interval. In the variable \(t'=T-1\), use
\[
          V=M_0/(1-H),\qquad H=t'/2+2(X+S_1),
\]
with \(M_0\) chosen for the initial data, of unrestricted size. As in Proposition 386, \(I_X\partial_{S_1}^2 w\) is bounded coefficientwise by \(V_X\) under this majorization. All other terms before coefficient multiplication are bounded by a fixed multiple of \(V_X\), by integration of positive series and \(V_{S_1}=V_X\). Each coefficient with polydisk bound \(\epsilon\) is majorized by
\(\epsilon/(1-t'/4-(X+S_1)/2)\), dominated by \(\epsilon/(1-H/2)\). This last multiplier costs at most \(2\epsilon\) times \(V_X\) on \(V_X\). Since \(V_{t'}=V_X/4\), choosing \(\epsilon\) sufficiently small proves convergence by induction on time powers. In particular the solution crosses \(T=0\) at small \(X,S_1\). Recovering \(W\) by integration gives continuation of the old solution along the positive segment by uniqueness of its Taylor recurrence and then by identity. Undoing the changes yields the asserted holomorphic germ in \(t,b,s\).

Write it as \(\sum_{j\ge0}t^j Y_j(b,s)\). If \(j\) is the least index not divisible by \(q\) with \(Y_j\ne0\), then \(\partial_bY_j=0\) by (390.1) in the variable \(t\), since the right side of \(4Y_{tb}=q t^{q-1}{\cal D}Y\) uses only index \(j-q\). If all conjugate root graphs carry zero trace on the original determination, then
\[
       \frac1q\sum_{\omega^q=1}Y(t^q,\beta(\omega t,s),s)=0
\]
where \(Y(t^q,\cdot,\cdot)\) denotes the same continued germ on the chosen \(t\)-sheet throughout the sum. Terms of index less than \(j\) have only powers divisible by \(q\) after averaging. The coefficient at \(j\) is exactly \(Y_j(s)\), a contradiction. Consequently only integral powers of \(a\) occur and the ambient solution extends. This last step explicitly requires the other root traces on the same field determination.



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



# Proposition 386. One holomorphic trace across a complex null ruling suffices for ambient continuation

## statement

In complex Cartesian coordinates \(a=x_1+i x_2,\ b=x_1-i x_2,\ z=x_3\) allow arbitrary translations. Suppose \(U\) satisfies
\[
                      4U_{ab}+U_{zz}+k^2U=0
\]
holomorphically near \(a=z=0,\ b=b_0\) on the side
\[
                  \Re a>C\big((\Im a)^2+|z|^2\big),                  \tag{386.1}
\]
with a fixed open \(b\)-disk and fixed small coordinate bounds. There are **no bounds** assumed towards the edge. If \(\beta(a,z)\) and \(f(a,z)\) are holomorphic germs at zero with \(\beta(0,0)=b_0\) and
\[
                    U(a,\beta(a,z),z)=f(a,z)
\]
on the indicated side, then \(U\) extends holomorphically across \((0,b_0,0)\). In particular the trace can be identically zero. Neither a transverse conormal derivative of \(U\) nor a second independent zero is required. The transversality here is of the prescribed analytic graph to the null line.

## proof

Write \(\xi=b-\beta(a,z)\), \(W(a,\xi,z)=U(a,\xi+\beta(a,z),z)\), \(v=W_\xi\). Write \(I v=\int_0^\xi v(a,\eta,z)\,d\eta\), so \(W=f+I v\). The equation becomes
\[
 v_a=(\beta_a-\beta_z^2/4)v_\xi
       +\tfrac12\beta_z v_z+\tfrac14\beta_{zz}v
       -\tfrac14(\partial_z^2+k^2)I v
       -\tfrac14(f_{zz}+k^2 f).                                    \tag{386.2}
\]
This is an evolution in \(a\) with all coefficients analytic on a fixed polydisk, including the prescribed term.

Center at \(a=\delta>0\), sufficiently small, and put \(t=a-\delta\). There is a fixed \(c>0\) such that the initial data \(v(\delta,\xi,z)\) are holomorphic on \(|\xi|,|z|\le2r,\ r=c\sqrt\delta\), by (386.1). Their bounds may depend arbitrarily on \(\delta\). We show the time radius of the Taylor solution is at least \(r/K\) at \(\xi=z=0\) with a fixed \(K\).

Use coefficientwise majorants, replacing each coefficient by its modulus. With \(s=\xi+z\), the initial data are majorized by \(M/(1-s/r)\) for some \(M=M(\delta)\ge1\) by Cauchy estimates. For a positive-coefficient series \(V(t,s)\) majorizing \(v\), the two first derivatives in \(\xi,z\) are majorized by \(V_s\). Crucially, \(I\partial_z^2 v\) is majorized by \(V_s\) as well, since
\[
          \int_0^\xi V_{ss}(t,\eta+z)\,d\eta
                           =V_s(t,\xi+z)-V_s(t,z).
\]
The series \(I V\) is bounded coefficientwise by \(sV\). Thus a majorant for the right side of (386.2) is
\[
                \frac{C_1}{1-(t+s)/r_0}(1+V+V_s)
\]
for fixed \(C_1,r_0>0\), by shrinking the fixed coefficient polydisk and enlarging \(C_1\) for the factor \(s\).

Take \(V=M/(1-(K t+s)/r)\) with \(K\ge1\) and \(r<\min(1,r_0/2)\). Then \(1,V\) are each bounded coefficientwise by \(V_s\). Multiplying \(V_s\) by the displayed geometric factor without \(C_1\) costs a factor at most two: replace \(t+s\) by \(K t+s\) and use \(\sum_{j\ge0}(r/r_0)^j\le2\) in the single variable. Choosing \(K\ge6 C_1\) gives \(V_t=K V_s\) dominating the full right side. Induction on the powers of \(t\) in (386.2) proves convergence for \(K|t|+|\xi|+|z|<r\). This radius does not depend on \(M\).

The convergent Taylor solution is the old one near the initial point by the differential recurrence. For small \(\delta\), \(K\delta<r/2\). The new region contains the endpoint and a neighborhood, and agrees with the old solution along the intervening positive real \(a\)-segment. In the shifted coordinates the overlap with (386.1) in sufficiently small coordinate bounds is connected, by convexity after using a uniform small \(\xi\)-disk. Recover \(W=f+Iv\) and undo the change. This proves the assertion.

# Proposition 387. Exact recovery of real continuation from traces on the complex rulings of a sphere

## statement

Let \(s\) be an outgoing Helmholtz germ at infinity, continued as a single-valued solution on \(|x-c|>R\), \(R>0\). One can add any entire Helmholtz field, in particular the prescribed plane, and denote the result by \(U\). Fix \(y=c+Rn\), \(n\) real unit. For \(v\) any real unit vector perpendicular to \(n\), consider the full portion of a complex line
\[
                  Z=y+\tfrac b2(n+i v),\qquad |R+b|>R.                \tag{387.1}
\]
Write \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), and \(z\) for the third orthogonal coordinate relative to \(y\). The two determinations on the adjoining outside are marked by \(\rho^2=(Z-c)^2\), as specified in the proof.

The following are equivalent.

1. \(U\) continues analytically as a real-space Helmholtz solution through \(y\).
2. For each \(v\), at some point of (387.1) on at least one determination, there is a graph \(b=\beta(a,z)\) holomorphic across \((a,z)=(0,0)\) on which the trace of \(U\) from the adjoining outside is holomorphic through zero.
3. \(U\) on **both** determinations continues as an ambient holomorphic field through **every** point of (387.1), for every \(v\).

Thus at a real obstruction there is a direction \(v\) where even one analytic Dirichlet trace transverse to this line, anywhere on its entire indicated part, is impossible.

## proof

Translate to \(c=0\). Let \(m(Z)\) be the minimum distance to the origin on the real characteristic circle
\(\{x\in\mathbb R^3:(Z-x)^2=0\}\), using the singleton for real \(Z\). Direct minimization in the plane perpendicular to \(\Im Z\) gives
\[
           m(Z)^2=|Z|^2-\sqrt{|Z|^4-|Z^2|^2}.
\]
For \(m(Z)>R\) use any concentric sphere of radius \(R'\) strictly between these numbers to represent the outgoing part by the real exterior Green formula. Each kernel distance root is specified by its value \(\rho\) at the origin and continuation in the whole real ball of radius \(R'\), which is simply connected and free of zeros. This gives a holomorphic germ in \(Z\) because the ball is compact, and the integral is independent of the chosen intermediate sphere by Green's identity in the intervening annulus. At a real exterior point the positive choice gives the original \(U\). No growth or boundary values at the radius \(R\) are needed.

On \(z=0\), \(m=\min(|R+a|,|R+b|)\). Along any compact path of (387.1), the smaller value at \(a=0\) is strictly separated. The formula for \(m^2\) then gives \(m\ge |R+a|-C_0|z|^2\) nearby, since the two squared quantities in it have no linear term in the third coordinate. This gives a common neighborhood of the form (386.1) for the exterior determinations. Proposition 386 gives local ambient continuation at the point supplied in condition 2.

We give the propagation along (387.1) explicitly, following the characteristic integration argument in the earlier native record 39-postcut. On a compact lifted path of \(b\)'s there is a fixed disk size in \(b\) and \(h>0\) such that the old fields at \(a=\delta>0\) are holomorphic in those disks for \(|z|\le2h\sqrt\delta\) for all sufficiently small \(\delta\). If continuation is known at \(b_0\), choose \(\delta\) so small that the data there extend to \(|a-\delta|\le2\delta,\ |z|\le 2h\sqrt\delta\). Write
\[
 G=U(\delta,b,z)+U(a,b_0,z)-U(\delta,b_0,z),\qquad
 {\cal T}=-(\partial_z^2+k^2)/4 .
\]
With \(I_a,I_b\) integrations from \(\delta,b_0\), respectively, the series
\[
               \sum_{j\ge0}{\cal T}^j I_a^j I_b^j G
\]
solves the equation with these data. In fact, for \(r=h\sqrt\delta\) and \(|z|\le r\), Cauchy estimates for \({\cal T}^j\) on the \(2r\)-disk cost at most
\(4^{-j}(2j)!\, r^{-2j}(1+k^2r^2)^j\).
Integration contributes \((|a-\delta||b-b_0|)^j/(j!)^2\). Hence the series converges on \(|a-\delta|<2\delta\) for a fixed sufficiently small step in \(b\) independent of \(\delta\). Uniqueness by the integrated Taylor recurrence gives agreement near the initial data and then on the old side. A finite chain of these steps, allowing smaller \(\delta\) at each one, transports continuation along the path. The lifted \(b\)-region is connected: \(\rho^2=R(R+b)\) and \(|\rho|>R\) parametrize it. Thus continuation at one point on one determination suffices for this \(v\) on both determinations.

If condition 1 holds, all directions have ambient continuation near \(b=0\) at small positive \(b\) on the original determination by complexification at \(y\), with agreement from the outside by identity. This gives condition 2, and the preceding argument proves 2 implies 3.

To prove the converse use coordinates \((x_1,x')\) along and perpendicular to \(n\), with \(y=(R,0)\). Fix \(\lambda>0\). For \(|\omega'|\le1\), the complex points
\[
                      (R+\lambda,i\lambda\omega')
\]
have \(m=R+\lambda-\lambda|\omega'|\). The interior of the disk is on the known exterior determination and the rim is covered by condition 3 with \(b=2\lambda\). The extension germs agree with the disk from that side. They give uniform neighborhoods of evaluation for values and first derivatives over the closed disk by compactness. Equivalently one may take finitely many small charts and a partition on the parameter disk, choosing the branches reached from the interior. At every chart the determination agrees for a sufficiently small positive outward displacement of the disk.

For real \(x=(x_1,x')\) close to \(y\) with \(x_1>R\), consider in three real auxiliary variables \(p=(p',p_3)\) the wave
\[
               W(t,p)=e^{ikp_3}U(x_1+\lambda-t,x'+i p').
\]
It satisfies \(W_{tt}=\Delta_p W\) on the backward cone of \((\lambda,0)\) from \(t=0\), since \(|p'|\le\lambda-t\) there and every corresponding characteristic circle has first coordinate at least \(x_1\). The determination is obtained by increasing the imaginary part continuously from zero. If \({\rm Av}\) denotes normalized sphere average, the spherical mean formula gives
\[
 \begin{split}
 U(x)={\rm Av}_{|\omega|=1}\, e^{ik\lambda\omega_3}
 \big[&(1+ik\lambda\omega_3)U
            +i\lambda\omega'\cdot\nabla' U-\lambda\partial_1 U\big]
                      (x_1+\lambda,x'+i\lambda\omega').             \tag{387.2}
 \end{split}
\]
Indeed the radius times the spherical average solves the one-dimensional wave equation by the divergence theorem and has odd extension in radius. The one-dimensional formula differentiated at radius zero gives the average of \(W(0,\lambda\omega)+\lambda\omega\cdot\nabla_pW(0,\lambda\omega)+\lambda W_t(0,\lambda\omega)\), as displayed. The right side is holomorphic in \(x\) near \(y\) by the uniform neighborhoods just established, and equals the real field on an exterior open set. This proves 1.

# Proposition 388. A data-determined family of forbidden traces for all original realizers, with a converse test

## statement

For the one prescribed FF4 let \(\mathcal R(c)\) be the infimum over \(r>0\) such that the measured outgoing germ has a single-valued Helmholtz continuation on the entire real exterior of \(\bar B(c,r)\). The following assertions hold without compact-source assumptions beyond the original experiment.

* The infimum gives a solution on the strict exterior of the limiting ball. The function is 1-Lipschitz, positive except possibly at one center, and
\[
           \mathcal R(c)\le\max_{x\in\partial D}|x-c|
\]
for every realizer \(D\). If \(\mathcal R(c)>0\), the sphere has at least one real failure of continuation.
* At **each** such real failure \(y=c+\mathcal R(c)n\), the entire lifted portion (387.1) for some \(v\) admits no single holomorphic transverse trace of the measured total. For the reflected conjugate the conclusion holds with \(-v\). This excludes a transverse analytic extension of any zero sheet along which the measured total on the specified side vanishes. It also excludes traces of nonzero holomorphic functions. Conversely if at each point on the sphere and for every \(v\) any one such trace is available, the measured field continues to an exterior with strictly smaller radius.
* For almost every center there is exactly one real failure \(y\), and its location is given by
\[
                    y=c-\mathcal R(c)\nabla\mathcal R(c).
\]
In fact this formula holds at every point of differentiability with \(\mathcal R(c)>0\).

Only equations on the actual exterior determination or its specified continuation are being tested. At a real point outside the ball, a realizer gives this determination whenever the point is accessible from infinity through its own fluid outside that ball. No access is inferred in a hidden joint component.

## proof

The outgoing germ is fixed by the FF4 by Rellich. Solutions on concentric strict exteriors agree by continuation on their overlap. This glues them on the strict exterior of the limiting ball. Enclosing a realizing body gives the upper bound. Ball inclusion gives \(\mathcal R(c')\le\mathcal R(c)+|c'-c|\), and then the Lipschitz assertion by symmetry.

In fact the intersection of the exteriors of any two closed balls in three dimensions is connected. From any of its points take a ray perpendicular to both center displacements, increasing both squared distances, to join a large exterior. Thus the two measured solutions for these balls agree everywhere in the intersection. The same argument holds for radius zero. If two distinct centers have radius zero, the solutions on the respective punctured spaces glue to a global outgoing solution. The latter vanishes by whole-space uniqueness, impossible since the original incident wave is nowhere zero on the nonempty hard wall.

If the sphere of positive limiting radius admitted real continuation at all points, compactness would give a full collar of continuation. To see the gluing explicitly, take small real balls at the spherical points, retaining on each the exterior germ. By a finite subcover and shrinking, there is a uniform radius \(r_0>0\) for which every point on the sphere has a continuation in a ball of radius \(4r_0\) centered there, agreeing with the germ on nearby points immediately outside. Such agreement holds on the entire exterior part of this small ball by connectivity. When balls of radius \(r_0\) overlap the larger balls have a connected convex intersection containing an exterior open set near one center, so their solutions agree. The resulting collar contradicts minimality. Apply Proposition 387 to each failure, adding the prescribed plane, which is entire, and conjugate the coordinates for the other sign. The collar argument gives the converse as well.

Finally, fix a real failure \(y\). Every closed limiting ball at another center \(c'\) contains \(y\), since otherwise agreement on the joint ball exterior supplies continuation through \(y\). Hence \(\mathcal R(c')\ge |c'-y|\), with equality at \(c\). At a differentiability point the two gradients there are identical, giving the formula. The almost-everywhere assertion follows from the almost-everywhere differentiability of Lipschitz functions on Euclidean space.


# Proposition 389. Tangencies that can persist as the center varies

## statement

Take any **countable** family of reduced complex analytic surface charts \(S\) in three-space with no identically characteristic component. Thus on each component some regular point has a conormal with nonzero bilinear square. Use the real failures of Proposition 388, for the actual one-column data. For almost every center \(c\) with \(R=\mathcal R(c)>0\), simultaneously for every failure \(y=c+Rn\), every \(v\perp n\) real unit, and every
\[
            Z=y+\lambda m\in S,\qquad m=n+i v,\qquad |R+2\lambda|>R,
                                                                        \tag{389.1}
\]
the line meets \(S\) properly at \(Z\). Moreover either it meets the regular locus transversely, or the marked point and line are in a holomorphic family
\[
               Z=C(s),\qquad [m]=[m(s)],\quad m(s)^2=0,\qquad
      m(s)\cdot C'(s)=0,\qquad C'(s)\notin\mathbb C m(s).            \tag{389.2}
\]
Here \(C(s)\in S\) throughout and \(s\) is one complex parameter. Within the latter families any locally discrete exceptional parameters can be discarded, for any countable collection of such exceptional sets specified on a countable chart cover. The family of tangencies in (389.2) can be taken from countably many charts depending only on the given surfaces.

In particular the assertion controls the direction of Proposition 388 even if that direction is the only one at a real failure. It does not assert that the unknown wall has an analytic continuation to the point in (389.1).

## proof

Let \(K\) be the intersection of the closed limiting balls at all centers. Each real failure belongs to \(K\) by Proposition 388. For a fixed normal \(n\) there is only one possible contact \(y=Y(n)\) since the ball of radius \(R\) gives
\[
                n\cdot(x-y)\le -|x-y|^2/(2R),\qquad x\in K .        \tag{389.3}
\]
For a positive integer \(M\) restrict first to normals with such contact for \(R\le M\). One may enlarge their set to the compact set of normals with a point \(Y(n)\in K\) satisfying (389.3) with \(M\) in place of \(R\). Interchanging two such points gives
\[
 (n'-n)\cdot (Y(n')-Y(n))\ge |Y(n')-Y(n)|^2/M .
\]
In particular \(Y\) is Lipschitz there. Work in sphere charts, extending Lipschitzly in the chart, for instance by extending each scalar coordinate by the infimum of its Lipschitz cones. At almost every normal in this set we have a density point and a derivative \(D\) of the extension, by Lebesgue differentiation and the differentiability theorem for Lipschitz maps. For **each actual** \(R\) at such a normal,
\[
          D u\perp n,\qquad u\cdot D u\ \ge\ |D u|^2/R
                                   \quad(u\perp n).                \tag{389.4}
\]
For the second inequality it is useful to make the density-point choices simultaneously for the compact sets just defined with **all positive rational bounds** in place of \(M\), using the same extension on the subsets with smaller bound. Approach every tangent direction within each such subset containing \(n\), apply the last two-point estimate there, then decrease the rational bound to \(R\). Use the next larger integer for the initial extension if necessary. The first assertion follows also from (389.3) in the two directions, which bound the normal displacement by \(O(|n-n'|^2)\). A null set of normals loses only a null set of centers by the Lipschitz formula \(c=Y(n)-Rn\) on bounded radii times these charts. Thus we can work with normals.

The complex manifold of affine null lines has dimension three: locally choose a projective null direction and a position modulo that direction. Consider first any incidence chart of pairs \((Z,[m])\) whose map to this line space has constant rank and locally a smooth complex image \(J\). Suppose at an incidence there is a complex covector, written as a vector \(N\) by the bilinear dot product, annihilating the \(Z\)-derivatives of the chart and \(m\), with
\[
                N=A m+B e,\qquad e=n\times v,\qquad B\ne0.
\]
For a line based at \(y\) the functional on its variation given by \(N\cdot(\delta y+\lambda\delta m)\) annihilates \(T J\). Indeed the additional displacement from varying the line parameter is a multiple of \(m\), killed by \(N\). This expression is well defined at the indicated line in any local choice of representative and base point. A complex linear combination of local defining functions of \(J\) has this differential there.

Vary \(n,v\) by
\[
       \delta n=\alpha v+\beta e,\quad
       \delta v=-\alpha n+\gamma e,\quad
       \delta m=-i\alpha m+(\beta+i\gamma)e .
\]
The rotation \(\gamma\) is free at fixed \(n\). If \(D\delta n=P v+Q e\), the differential in question becomes
\[
                     iA P+B\big(Q+\lambda(\beta+i\gamma)\big).      \tag{389.5}
\]
It has real rank two. One may choose \(\beta=1\) and \(P=0\) by varying \(\alpha\). If the coefficient of \(\alpha\) in \(P\) is zero, (389.4) first gives \(Dv=0\) and then \(v\cdot De=0\) by considering \(v+t e\) for both signs of small \(t\), so the choice still exists. With \(P=0,\ \beta=1\) we have \(0\le Q\le R\) by (389.4). Now \(Q+\lambda\) and \(i\lambda\) are real independent, because
\(1+Q\Re(1/\lambda)>0\) by (389.1).

For precision on the projection in \(v\), take countable local defining systems for the images \(J\). Some scalar equation in a system has real rank two after this pullback, with nonzero derivative in the circle variable, by (389.5) and complex linearity. Indeed if each individual complex coordinate equation does not have that rank, use a countable dense set of complex linear combinations, since both rank conditions are open on the differential. Eliminate the circle variable by one real component using the smooth implicit function theorem with \(y,n\) treated independently. After substituting \(y=Y(n)\), the remaining real component is Lipschitz with nonzero differential at the point under consideration. Its zero set at such points has area zero by the density theorem: a differentiable function with nonzero derivative cannot vanish on a set of density one there. All local implicit charts can be chosen in a countable cover, so these incidences cost only a null set of normals. This argument eliminates an existentially chosen \(v\), not just almost every \(v\).

Here is the enumeration of the required incidence charts. On the regular noncharacteristic part of \(S\) a tangent null direction has the preceding \(B\ne0\) with \(N\) the conormal. The singular locus together with the regular characteristic locus is contained in an analytic set of complex dimension at most one by reducedness and the noncharacteristic hypothesis. Use its smooth curve pieces and points. At a point stratum choose \(N=e\). For a curve with tangent \(T\), if \(T\cdot m\ne0\), take \(N=e-(e\cdot T)m/(m\cdot T)\). If \(T\) is parallel to \(m\), take \(N=e\), working on the incidence chart over this curve. The only cases left have \(T\cdot m=0,\ T\notin\mathbb C m\). Then \(T\) is non-null since the radical of \(m^\perp\) is \(\mathbb C m\) and the quotient is one-dimensional nondegenerate. There are just two local holomorphic choices of projective null direction perpendicular to \(T\), giving (389.2).

The chart operations above require only countably many smooth pieces of analytic sets, each with constant rank for the indicated maps. For example one can first separate the regular part and its lower dimensional singular set, then on each smooth piece take the maximal-rank open sets for the line map and repeat on the lower dimensional locus of vanishing minors, working locally on irreducible components. Local finiteness of components and second countability give countable covers. In the curve case the map can first be taken on the whole product of the curve and the directions, since only annihilation of its position derivatives is needed when such an \(N\) exists.

A line locally contained in the surface and having any regular noncharacteristic point in the indicated open portion has already been excluded by tangency there. A line locally contained entirely in the exceptional analytic curve set is one of countably many lines, by its curve components. Each fixed projective null direction allows \(n\) only on one real great circle, the real plane of its real and imaginary parts. Thus these lines, and likewise locally discrete special parameters in the countably many remaining families, are removed at null cost. This proves the assertions.

