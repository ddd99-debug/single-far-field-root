# Coprimality throughout the complex meridian product and the full hard core

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and any unit direction \(d\). Let \(H\) be a smooth body of revolution about a line parallel to \(d\), meeting that line. Write \(K\) for the **closed signed** meridian section, \(E=\mathbb C\setminus K\), in the coordinate \(\alpha=r+iz\) with \(z\) along \(d\). Let \(\beta=r-iz\) be independent of \(\alpha\). Use \(\bar E\) for the complex conjugate of the open planar set \(E\).

1. The pair formed from the true total and its conjugate has holomorphic continuation to the two-sheeted square-root cover described below over the entire product \(E\times\bar E\), including \(\alpha+\beta=0\). If the two germs at even one point of this cover have a common nonunit holomorphic divisor, the actual physical wall contains a nonempty real analytic open patch.
2. In particular, if the wall contains no such patch, the complex simultaneous zeros are locally discrete on the entire cover. On the real physical exterior the zero set is a locally finite collection of circular orbits and points. Its complement in the fluid is path connected. The original one-plane datum determines the material against **all** original competitors, and the set accessible by real analytic continuation of the total from infinity through real neighborhoods is precisely the own exterior. These conclusions apply without any restriction on horizontal sections, also inside meridional indentations.
3. Under the same no-patch hypothesis, even among compact sound-soft sets \(L\) with connected open complement and a physical hard Dirichlet solution the exact realizers satisfy precisely
\[
           \overline H\subset L,\qquad
          \operatorname{cap}_{N}(L\setminus\overline H)=0
\]
for Newtonian capacity. Here the total extended by zero belongs locally, after multiplication by compactly supported smooth cutoffs, to \(H^1_0(\mathbb R^3\setminus L)\) with zero extension. It satisfies the homogeneous Helmholtz equation in the open complement with the same incident and outgoing conditions. This last comparison is a mathematical enlargement of the competitors only.

The proof incorporates the characteristic-root argument for an axial wall. The new separation argument works for any complex germ, without starting at a real zero or assuming it lies outside an enclosing cylinder. The general unrestricted inverse problem remains open.

## Proof

Choose coordinates \((x_1,x_2,z)\) with the axis the \(z\)-axis and \(d=e_3\). The total is axisymmetric by uniqueness. We use signed meridian radius \(r\), so the meridian field is even in real \(r\). Write
\[
      \alpha=r+iz,\qquad \beta=r-iz
\]
as independent variables on complexification. Denote by \(K\) the closed section of the material in the signed meridian, using the \(\alpha\)-plane. This is a smooth closed disk in the topological sense. Indeed the quotient of the compact connected wall by rotations is a compact connected one-manifold, with boundary exactly the poles, since at a pole the invariant tangent plane is horizontal and the wall is a smooth rotational graph. The quotient is an interval since the material meets the axis. Reflection of the positive arc gives the smooth Jordan curve in the signed plane. The closed bounded side is \(K\), with \(-\bar K=K\) (here bar on a planar set denotes conjugation). Put \(E=\mathbb C\setminus K\). The fluid pairs of variables used below have \(\alpha\in E,\ \bar\beta\in E\).

We first establish continuation and estimates. We include details because a loop around only one of two separated meridian components could change the angular integration cycle, and an argument using just a fixed real angular contour need not work over a horizontal indentation.

### 1. A two-valued pair on the product

Write \(U=p+s\), with \(p=e^{ikz}\). Extend \(s\) smoothly into the material, invariantly (by smooth extension in boundary charts and averaging rotations). There is a smooth compact volume density supported in \(\bar H\), flat at the wall, whose outgoing potential gives that extension. In fact use \(-(\Delta+k^2)s\) for the extended function and whole-space outgoing uniqueness. In the signed source section its restriction is flat on \(\partial K\). Split the outgoing kernel into the cosine part \( \cos(k\sqrt Q)/(4\pi\sqrt Q)\) and the entire part \(i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). For the reflected field \(\bar U\) use the conjugated density, opposite plane and opposite sign in the entire part, with the same cosine kernel. Denote the two-component field by \(\mathcal U\), and its entire part including the planes by \(\mathcal P\). All continuations are for this pair together. The two possible values will be \(\mathcal P+\mathcal C\) and \(\mathcal P-\mathcal C\), where \(\mathcal C\) comprises the two cosine potentials on a local determination.

For a source of radius \(u\ge0\) and height \(h\), and azimuth \(\phi\),
\[
 \begin{split}
 Q&=r^2+(z-h)^2+u^2-2ru\cos\phi=(1-t)A+tB,\quad t=(1-\cos\phi)/2,\\
 A&=(\alpha-u-ih)(\beta-u+ih),\qquad
 B=(\alpha+u-ih)(\beta+u+ih).
 \end{split}
\]
On the product with \(\alpha+\beta\ne0\), for \(u>0\) neither endpoint vanishes and \(A-B=-2u(\alpha+\beta)\ne0\). In the variable \(\zeta=e^{i\phi}\) the two roots of \(Q=0\) are distinct and in \(\mathbb C^*\). Along a compact path in this product transport the unit circle by deformations avoiding the roots and zero, carrying the square root along it. Subdivision and disk isotopies of two moving distinct points suffice. Locally one may fix the resulting contour to vary the target holomorphically. The same deformations work in an open source neighborhood by compactness along the path, and give continuation of the integral by a finite partition of unity in the source. At \(u=0\) the kernel has no angular dependence and the real contour works along any such fixed path for all small \(u\). These continuations agree on overlaps by uniqueness of continuation of the initial germ.

For a closed target loop based at a real exterior point, the terminal contour with its chosen square root is homotopic to the original one with possibly reversed square-root sign, uniformly as to sign over the sources. Indeed at that endpoint compare the transported lifted loop with the original lift and with its negative. Each homotopy class comparison is locally constant for \(u>0\), by local trivialization moving the two punctures, and the original real circle there always avoids the roots. For small \(u\) the claim holds with one sign by the preceding real-contour observation. The positive-radius source section is connected and reaches the axis in its closure. The comparisons thus hold throughout it. This proves the claimed sign monodromy, without assuming that a contour stays real along the loop. The product minus \(\alpha+\beta=0\) is path connected. One may work on the finite cover given by the physical square root for a single fixed axis source, which records this sign, or with the two local choices. The reflected pair at conjugate interchanged coordinates is obtained by conjugation and interchange of the components with the compatible sign.


We explain why the missing complex axis belongs to the same continuation. At \(\alpha+\beta=0\) one has \(Q=A=B\ne0\) at every source, uniformly for the fixed target. In a small ball about this target the real contour therefore works with a continuous choice of sign, holomorphically in the two target coordinates. To compare it with a determination reached off the axis, stop at a nearby point off the axis in the ball. There the transported loop is homotopic to this real loop on the root surface up to sign: just as for a loop based at a physical point, the comparison is locally constant in positive-radius sources, and for sources close enough to the axis the unchanged real contour works on the compact arrival path and at its endpoint. The argument is about that one path, so it does not require a uniform small-source neighborhood for all paths. The comparison sign is recorded by continuation for an axis source. More explicitly fix a point \((0,h_0)\) of the source section on the axis and take the cover
\[
                      \xi^2=(\alpha-ih_0)(\beta+ih_0)
\]
with positive root on the physical real diagonal. On a small ball the consistent real-contour square roots are specified by this sign because the source section is connected and at the central axis target the nonvanishing \(Q\) has a continuous root on the disk of sources (and then nearby uniformly on the real contour). The construction extends the pair holomorphically over the claimed product cover. This is an assertion about the original field, before any multiplication by \(\sqrt r\).

### 2. Boundary regularity, including near polar sources

Both branches are smooth up to a single characteristic boundary \(\alpha\in\partial K,\ \bar\beta\in E,\ \alpha+\beta\ne0\), with one-sided holomorphic jets. The analogous statement holds with coordinates interchanged. The estimates below also give growth bounds. For \(u>0\) let
\[
                  M_j=\langle Q^{j-1/2}\rangle
\]
denote the transported angular average with normalized \(d\phi\). The identities
\[
 M_{-1}=M_1/(AB),\qquad
 (2j+1)M_{j+1}=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1)
\]
follow by integrating the derivative of \(\sin\phi\, Q^{j-1/2}\), with \(j=0\) giving the first. They hold by continuation from positive distances. Along a target path the pair \((M_0,M_1/A)\) satisfies a linear system with coefficient norm bounded by an absolute constant times
\[
          |dA/A|+|dB/B|+|d(A-B)/(A-B)|.
\]
Indeed writing \(D=A-B\), differentiation gives
\[
 2dM_1=M_1\,dD/D+M_0(dA-A\,dD/D),
 \qquad 2dM_0=-M_0\,dD/D+(M_1/A)(dD/D-dB/B).
\]
This bound has no negative power of the source radius.

For clarity, in a small target product chart ending at the boundary, take an interior base point on a normal collar at fixed small positive distance and use smooth short tangential paths there, then a straight inward approach to the boundary along the exterior normal coordinate at distance \(s>0\). Keep \(\beta\) in a compact chart disjoint from \(\bar K\) and \(\alpha+\beta=0\). Write \(\delta=\operatorname{dist}(u+ih,\partial K)\), also the distance for \(-u+ih\). Each factor \(|\alpha\mp u-ih|\) is at least \(s+\delta\), since any segment to the source crosses the wall. Other logarithmic derivatives are bounded on the path except for the same type if a second boundary is approached. On initial compact subsets uniform bounds follow from the contour construction. Gronwall's inequality gives bounds by a fixed power of \(1+1/\delta\) uniformly to the boundary. Each fixed number of target derivatives obeys such bounds by the rational differential system, which uses only logarithmic derivatives as above. The recurrence bounds \(M_j\) by
\[
 C (1+1/\delta)^N \,[C(1+|A|+|B|)]^j
\]
on compact charts, with fixed derivatives allowed after adjusting constants and powers (or differentiate the recurrence, increasing the geometric constant). The factorial series for the cosine and the entire sine quotient converge with these bounds. For each interior source the integrands continue locally to the edge, and flatness of the smooth density permits differentiation and passage to the boundary to every order. The same proof works at the simultaneous real corner \(\alpha=a,\ \beta=\bar a,\ a\in\partial K,\ \Re a\ne0\): use successive normal paths in both variables near that corner, keeping \(\alpha+\beta\ne0\). For the physical determination these corner values and derivatives are the physical ones on the real diagonal, by passage from the true fluid. This proves the asserted regularity and the needed corner version.

With \(\alpha\) bounded in the exterior or on its boundary, as \(\Re\beta\to+\infty\) with bounded imaginary part the two potential parts on either sheet are \(O(\exp(C\sqrt{1+|\beta|}))\), with \(C\) depending on the compact range for \(\alpha\). To see this, start at a fixed real \(\alpha_0>R+1\). Whenever both real parts exceed \(R\) the real angular contour has no zeros, since
\[
 Q=(\alpha-ih-u\cos\phi)(\beta+ih-u\cos\phi)+u^2\sin^2\phi
\]
and a product of two numbers with positive real parts cannot be nonpositive real. At the start for large \(\Re\beta\) as above, \(|Q|\) is uniformly comparable to \(|\beta|\), giving bounded \(M_0,M_1/A\). Continue \(\alpha\) on bounded paths from this base using a finite cover of the compact range and the preceding normal estimates. The integrated bounds for the differential system are unchanged up to constants and \(|A|+|B|=O(1+|\beta|)\). Summing the factorial series proves the estimate, also for the other sign. Hence the second component with plane \(e^{-k(\alpha-\beta)/2}\) is nonzero there for large \(\Re\beta\). In particular at any fixed boundary \(\alpha=a\) it is not identically zero as a holomorphic function of \(\beta\) in the half-plane \(\Re\beta>R\). This half-plane is connected, avoids \(-a\), and the branches extend along it by the same estimates.

### 3. A projection separating any chosen germ

In the fixed-boundary-coordinate conclusion of Section 2, nonidentity of the second component in \(\beta\) holds locally **everywhere** in \(\bar E\) for either determination. Indeed for fixed \(\alpha\in\partial K\) one can continue the smooth edge values holomorphically along any path of the second coordinate in \(\bar E\), by the compact-chart estimates and uniqueness on overlaps from the fluid side. One never hits \(-\alpha\) because \(-\bar K=K\). Continue to large positive \(\beta\), where both signs obey the plane estimate. The interchanged version uses the other plane.

The following two bounds concern all simultaneous zeros over \(E\times\bar E\), on either sheet.

* Both moduli cannot tend to infinity with bounded ratio of larger to smaller. Indeed for both moduli sufficiently large, \(|Q|\) is uniformly comparable to \(|\alpha\beta|\) on the real angular contour. This contour supplies both determinations by the product of the two large-modulus regions, where \(Q/(\alpha\beta)\) stays close to 1. Merely bounding each potential by a common absolute exponential can lose the relevant cancellation. Instead the same root is used for the outgoing exponential in the first component and the incoming exponential in the second. Write \(q^2=\alpha\beta\), choosing sign to match that determination, and \(m=\min(|\alpha|,|\beta|)\). Then \(\sqrt Q=q+O(|q|/m)\) uniformly in the source. If the moduli are comparable, the product of the two potential bounds is \(O(1/|q|^2)\), contradicting the unit product of the opposite planes.
* We must also control disparate large moduli. In this case the product bound just given would allow an exponential of order \(\sqrt{\max(|\alpha|,|\beta|)/m}\). What we need, and what we will use in place of the first bound in this case, is decay of a separating weight. With \(M=\max(|\alpha|,|\beta|)\) one has at a simultaneous zero
\[
               |\Re(\alpha-\beta)|\le C\sqrt{Mm}+C                         \tag{6}
\]
for \(m\) sufficiently large, since both plane magnitudes are bounded by \(C\exp(C\sqrt{Mm})\) using the real contour. When \(m\) stays bounded the corresponding bound is \(C\sqrt{1+M}\). For this last assertion the estimate in Section 2 works for arbitrary complex arguments of the large coordinate. Start with \(\alpha_0\) fixed positive and sufficiently large compared with all sources, if \(\beta\) is large. The real contour there has \(|Q|\asymp|\beta|\) uniformly and both signs are accounted for by the large-modulus chart just used. The continuation along bounded \(\alpha\)-paths and the normal estimates use only \(|\beta|\) large. Interchange variables for large \(\alpha\).

Thus along **any** escaping sequence of simultaneous zeros, \(m/M\to0\), since otherwise a comparable subsequence contradicts the first argument. The larger coordinate has real part \(o(M)\) by (6) and the bounded-\(m\) version. In particular
\[
                    \Re(\alpha^2+\beta^2)=-M^2+o(M^2).                      \tag{7}
\]
Only this last estimate is needed at infinity.

Suppose there is a common divisor germ at a point above \((\alpha_0,\beta_0)\). The simultaneous zero set has dimension at most one, since the fields cannot vanish on an open set by the plane estimates and continuation. For the cover's connectivity one can also loop just \(\alpha\) around \(K\), changing the square-root sign. The common germ thus contains a curve branch. Choose polynomials \(P,Q_0\) of one variable with \(P(\alpha_0)=Q_0(\beta_0)=1\) and both arbitrarily small on \(K,\bar K\) respectively. This is the one-variable Runge polynomial approximation theorem on the union of a closed Jordan disk and one exterior point, whose complement is connected, followed by normalization. Hence a holomorphic weight
\[
                 W=e^{\alpha^2+\beta^2} P(\alpha)Q_0(\beta)
\]
can be made strictly larger in modulus at the germ than throughout \(K\times\bar K\), and nonconstant along the curve branch. For the latter, if necessary multiply by \(1+\epsilon(\alpha-\alpha_0)\) or its second-coordinate counterpart for a nonconstant coordinate, with small nonzero \(\epsilon\). Choose \(c>0\) strictly between the two modulus bounds. By (7), all simultaneous zeros with \(|W|\ge c\) have bounded coordinates.

On the finite cover take all one-dimensional irreducible components of the simultaneous zero set on which \(W\) is nonconstant. The union is relatively closed by local finiteness of analytic components. Its projection by \(W\), intersected with \(\{|w|>c\}\), is nonempty, bounded, and relatively open by the open mapping theorem on analytic curves (local parametrization suffices). The relative boundary in \(\{|w|>c\}\) has positive one-dimensional Hausdorff measure: a small disk in the projection supplies a positive interval of arguments, and rays in those directions meet the relative boundary farther out. At every such boundary point take a converging sequence of projected values. Boundedness and closedness on the finite cover imply, after extraction, that one coordinate reaches its physical boundary. Both cannot, by the choice of \(c\). Up to interchange and conjugation, a set of images of positive length comes from \(\alpha=a\in\partial K,\ \beta\in\bar E\), with both limiting values zero by Section 2. When using reflected contacts the projecting function becomes \(\overline{W(\bar\beta,\bar\alpha)}\), which has the same local smoothness. Positive length here can be read as positive outer measure.

The second component has finite order \(m_0\ge1\) as a function of \(\beta\) there. At every such point the \((m_0-1)\)-st \(\beta\) derivative of that component has a simple root. The smooth one-sided implicit function theorem gives a graph \(\beta=D(\alpha)\), holomorphic on the fluid side, smooth to the edge. One may use a smooth local extension for the real implicit theorem and holomorphic uniqueness on the open side. Take countably many such charts for each order, with bounded graph derivatives after shrinking. On contacts of the same order in a chart the projected value \(W(a,D(a))\) (or its reflected counterpart) is locally Lipschitz along the smooth edge. The two poles contribute at most countably many images. Therefore on some chart off the axis a set of positive arclength on the physical edge gives simultaneous zeros on this graph. It follows that
\[
                        \mathcal U(\alpha,D(\alpha))=0                      \tag{1}
\]
on a whole one-sided neighborhood on the selected determination. Indeed the two compositions are holomorphic there and smooth to the edge. For boundary uniqueness one can map a half-disk smoothly and conformally to such a chart. A local flattening is supplied by a positive harmonic function with zero values on the arc and positive data away on a smooth local subdomain, using its harmonic conjugate, boundary regularity and the Hopf lemma. A bounded holomorphic function on the half-disk vanishing continuously on a boundary subset of positive length vanishes identically, by mapping to a disk away from the two corners and applying Jensen's inequality to its logarithm (the negative part would have unbounded integral by Fatou if the function were nonzero). This proves (1).

### 4. Coupling the two roots at the real corner

In a neighborhood of a fixed point \(a\) of this arc start at the real corner \((a,\bar a)\) with the physical pair. Connect \(\bar a\) in the \(\beta\)-plane to \(D(a)\) by a simple smooth path entering \(\bar E\) (the conjugated fluid), meeting the boundary only at its start, and avoiding \(-a\). This is possible since \(\Re a\ne0\). Use a narrow simply connected bounded tube \(T\) about the path, having a short smooth initial boundary arc on \(\partial\bar K\), containing a disk about \(D(a)\) and with closure avoiding \(-a\). It may be chosen smooth, with uniformly bounded lengths of interior paths from a fixed point and standard smooth collar charts. Shrink the first-coordinate neighborhood as needed. Sections 1 and 2 give the continuation from the physical corner on the product of the one-sided neighborhood with \(T\), smooth to its relevant edges, with no singularity from \(\alpha+\beta=0\).

For the meridian equation \(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) put \(\psi=\sqrt r\,\mathcal U\) on this product, with either fixed determination of the square root. Thus
\[
 \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
                 V(\alpha,\beta)=-\frac14\left(k^2+\frac1{(\alpha+\beta)^2}\right).
\]
The real zero is \(\psi(a,\bar a)=0\) along the real edge. Equation (1) says the second zero on the product belongs either to \(\psi\) or to \(\psi-H\) where \(H=2\sqrt r\,\mathcal P\). Indeed switching the sign of the cosine part sends \(\mathcal U\) to \(2\mathcal P-\mathcal U\). In either case write \(H\) for the correction required, taking \(H=0\) in the first case. It is holomorphic on a full neighborhood and satisfies \(H_{\alpha\beta}=VH\). All sign choices are fixed on a smaller chart.

Let \(A(t)\) parametrize the real edge by the inverse of the conformal flattening used in Section 3, with the upper half-disk mapping to \(E\), so \(A'(t)\ne0\). From now on \(A,B,D\) denote functions of this parameter, with \(B(t)=\overline{A(\bar t)}\) holomorphic in the lower half-disk and smooth up to the interval, and \(D(t)\) denoting \(D(A(t))\) holomorphic on the upper side. On the interval put
\[
 Y(t,\beta)=\psi(A(t),\beta),\qquad
       P=Y_\beta(t,B),\quad Q_*=(Y-H(A,\cdot))_\beta(t,D).
\]
We have \(Y(t,B)=0,\ Y(t,D)=H(A,D)\). In all profiles \(\beta\in T\). Differentiation and the differential equation give, on the real interval,
\[
 \begin{split}
 \dot Y(t,\beta)&=-\dot B P+\dot A\int_B^\beta V(A,b)Y(t,b)\,db,       \tag{2}\\
       L\dot A+Q_*\dot D &=P\dot B,\\
              L&=\int_B^D V(A,b)Y(t,b)\,db-H_\alpha(A,D).              \tag{3}
 \end{split}
\]
A dot means derivative in \(t\). In particular (2) is an equation for the **whole** analytic profile, with a known lower-side input \(B(t)\). Neither \(Y\) nor \(A\) is assumed extendible across the real edge.

Shrink to an interval where \(P\ne0\) and \(\det(P,\dot P)\ne0\), the determinant being over the two components. This can always be done inside any open interval. The vector \(P\) on the real edge is a common nonzero scalar times the two conormals \(q,\bar q\), because the tangential derivatives vanish and the coordinate derivatives are complex linear combinations of the real derivatives. The actual conormal cannot vanish on an open arc by zero extension and Cauchy uniqueness. Nor can its phase modulo \(\pi\) be constant there, since that would give zero Cauchy data for a fixed real quadrature of the true field, impossible from the axial plane at infinity. The derivative of the projective ratio therefore does not vanish identically on any regular interval.

We now solve for \(\dot A,\dot D\) by formulas involving only \(A,D,Y\) and the known \(B,\dot B\). All formulas used will have nonvanishing denominators after shrinking to an open subinterval.

* If \(\det(L,Q_*)\ne0\) somewhere, use (3) directly.
* Otherwise \(P,L,Q_*\) are collinear by (3) and \(\dot B\ne0\). If \(Q_*\) is not identically zero, choose an interval on which it is nonzero. Write \(\pi\) for a common affine projective coordinate for \(P,Q_*\), a quotient of components with nonzero denominator. By (2), (3) and vanishing of the fields at the two roots,
\[
             \dot P=Y_{\beta\beta}(B)\dot B,\qquad
             \dot Q_*=(Y-H)_{\beta\beta}(D)\dot D.
\]
For the second identity the mixed derivative at \(D\) is \(V(A,D)(Y(D)-H(A,D))=0\). Differentiating \(\pi(P)=\pi(Q_*)\) gives
\[
       \dot D=
       \frac{d\pi_P(Y_{\beta\beta}(B))\dot B}
            {d\pi_{Q_*}((Y-H)_{\beta\beta}(D))}.                     \tag{4}
\]
The numerator is nonzero by the projective variation, hence so is the denominator. If instead \(Q_*\equiv0\) on the interval, take the least order \(j\ge2\) of the second component of \(Y-H\) in \(\beta\) along these roots, shrinking so that its \(j\)-th derivative is nonzero. The finite order follows from Section 2 since \(Y-H\) equals the selected pair times a nonvanishing scalar and possibly a minus sign. All lower derivatives of that component vanish along the interval. Differentiating its \((j-1)\)-st derivative gives \(\dot D=0\), because \(\partial_\alpha\partial_\beta^{j-1}(\psi-H)=\partial_\beta^{j-2}(V(\psi-H))\) has zero second component there.
* With \(\dot D\) now known in the collinear case, if \(L\ne0\) somewhere use a nonzero coordinate of (3). Otherwise \(L=0\) on the interval. Differentiate this identity by (2). The endpoint terms at \(D\) cancel against \(H_{\alpha\beta}(A,D)\dot D\), and the one at \(B\) vanishes. The result is
\[
 \begin{split}
      N\dot A &= P\dot B\,J,\\
      N &=\int_B^D\left[V_\alpha(A,b)Y(b)
                +V(A,b)\int_B^b V(A,c)Y(c)\,dc\right]db-H_{\alpha\alpha}(A,D),\\
      J &=\int_B^D V(A,b)\,db
            =-\frac{D-B}{4}\left(k^2+\frac1{(A+B)(A+D)}\right).
 \end{split}                                                        \tag{5}
\]
If \(J\ne0\) somewhere, a nonzero coordinate of \(N\) gives \(\dot A\). Finally if \(J\equiv0\), then \(D\ne B\) since one is in the fluid and one on its boundary, so differentiate \((A+B)(A+D)=-1/k^2\). The coefficient \(2A+B+D\) of \(\dot A\) either is nonzero somewhere or vanishes on the interval. In the latter case simply differentiate \(2A+B+D=0\). Both give \(\dot A\). This covers negative as well as positive signed radii.

### 5. Actual continuation from the profile equation

On the chosen interval use the specific formulas just obtained, retaining only the selected scalar equations needed to solve for the two velocities. Together with (2) they give an ordinary differential equation for \((A,D,Y)\) in
\[
       \mathbb C^2\times\{Y\in C^4(\overline T;\mathbb C^2):
                                      Y\text{ holomorphic in }T\}.
\]
This is a complex Banach space in the usual norm. The real-edge solution is smooth in \(t\) with values in this space. Every operation on the right is holomorphic in the unknowns near the selected data, including evaluation of the profile jets at the moving **interior** \(D\) by Cauchy's formula. Integration in the tube is bounded as a primitive with fixed interior base point in the indicated norm, by bounded path lengths and differentiation of the primitive. Subtracting its value at \(B\) supplies a moving lower endpoint. The evaluations at \(B\) up to order two are bounded linear functionals, continuous in operator norm to the edge by the spare derivatives and the smooth chart. Their dependence on \(t\) is holomorphic on the open lower half-disk, since \(B(t)\) is then interior to the tube after shrinking. The same holds for the known \(\dot B\). Hence the right-hand side is continuous up to the interval, holomorphic in the lower half-disk and uniformly bounded and Lipschitz in a small ball of the unknowns there, by the explicit operations and nonzero denominators.

Center the parameter at a chosen interior point of the interval. With the actual initial values there, successive integral iteration along straight segments from zero in the closed lower half-disk is a contraction on a sufficiently small disk in the space of continuous functions holomorphic inside, in a small closed ball about the constant initial vector. Integration preserves that space, by primitives in the interior and continuity to the edge. On the real interval uniqueness of the ordinary integral equation gives exactly the original solution. Thus \(A(t)\), already holomorphic above, has a matching holomorphic extension below and is holomorphic across by Morera. Its derivative is nonzero. This gives a real analytic arc on the actual meridian and therefore an open real analytic physical wall patch. This completes the proof of assertion 1.

### 6. Consequences for real continuations and hard sets

Absence of a common divisor implies local discreteness by the local structure of analytic sets in a complex surface (equivalently by Weierstrass preparation and the resultant). Thus on the signed real fluid there are locally only finitely many zeros. Rotating them gives the claimed description, including at the axis. These zeros \(Z\) are a countable union of circles and points by second countability, hence polar for Newtonian capacity in three dimensions. For example a logarithmic cutoff on a thin tubular annulus about a compact smooth circle has Dirichlet integral \(O(1/|\log\epsilon|)\) between radii \(\epsilon^2\) and \(\epsilon\), and points use ordinary radial cutoffs. Use countable subadditivity. The fluid minus \(Z\) is path connected, since any compact path in the fluid can be perturbed off the locally finite smooth curves and points. No real analytic continuation along a real path can first pass the physical boundary: a germ at this first contact agrees on the open fluid side, hence vanishes on the smooth wall patch. Some point of that patch has nonzero gradient by Cauchy uniqueness, and a regular real component would give an analytic subpatch by the implicit function theorem. Conversely the entire own exterior is available by interior analyticity and connectivity.

We include the hard-set comparison argument used in the earlier generic shape theorem. Write \(G=G_H\), \(O\) for the unbounded component of \(G\setminus L\), and \(U_L\) for the hard total, extended by zero. Rellich and continuation give \(U_L=U\) on \(O\). In \(G\), the product \(\mathbf 1_O U_L\) is locally \(H^1\), zero quasi-everywhere on \(L\) (outside a set of capacity zero). Indeed localize by a smooth cutoff supported in \(G\), approximate the cut-off total by smooth functions compactly supported in \(G\setminus L\), and restrict those to the component \(O\), extending by zero. The localized approximation follows from the hard condition by a second cutoff equal to one on the first support. The restrictions preserve convergence by the componentwise \(H^1\) bound, and convergence in \(H^1\) gives a subsequence converging quasi-everywhere. On \(G\setminus Z\), division by the smooth nonzero \(U\) makes \(\mathbf 1_O\) locally \(H^1\). It is constant almost everywhere by the chain rule applied to its square and connectedness, hence one from the behavior at infinity. Quasi-continuous representatives then give that \(L\cap G\) is polar. A point of the wall missing from \(L\) would admit an analytic total on a ball, agreeing with \(U\) on its fluid side, excluded above. Thus \(L\) contains the entire wall and, by connectedness of its open complement, all of \(\overline H\). Conversely adding a polar set leaves the hard Dirichlet space unchanged by the defining capacity cutoffs, so the same physical total with zero extension realizes the data. For a smooth original competitor any protrusion has positive capacity, and regular openness then forces the same solid. This proves the remaining claims.

