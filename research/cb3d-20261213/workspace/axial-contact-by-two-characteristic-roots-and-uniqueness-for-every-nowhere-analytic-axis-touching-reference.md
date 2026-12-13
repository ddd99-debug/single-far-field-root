# Two characteristic roots force an analytic arc of an axial obstacle

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0\) and an arbitrary unit \(d\). Suppose \(H\) is a body of revolution around a line parallel to \(d\), and the body meets the line. Write \(R\) for its greatest distance from the axis (on its closure).

1. If the true total field has a real analytic zero arc in a meridian beyond radius \(R\), with nonconstant radius, the physical wall contains a nonempty real analytic open patch. More precisely the argument produces an analytic meridian subarc by continuation of the two physical quadratures to a simultaneous characteristic contact.
2. If the physical wall contains **no** nonempty real analytic open patch, the original one-plane datum determines \(H\) against every original competitor. This holds at every frequency and for either axial incidence.

No convexity, restriction on the horizontal slices, regularity of the complex zero locus or separate assumption about the conormal phase is imposed. The theorem does not decide arbitrary smooth obstacles.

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

### 3. Reaching a whole boundary arc

Fix \(c>0\) so a portion of the hypothesized real arc, still with varying radius, lies beyond \(R+2c\). Work over the strip
\[
       \mathcal D=\{r:\Re r>R+c,\ |\Im r|<1\}.
\]
Every common zero on either sheet in this strip has \(\alpha,\beta\) bounded by one fixed constant. In fact, if both moduli are sufficiently large then \(|Q|\) is uniformly comparable to \(|\alpha\beta|\) on the real angular contour, by the displayed endpoint formulas. This contour computes the two values up to the common sign. For the latter assertion connect to a large positive real pair staying in the product of the two large-modulus regions and avoiding \(\alpha+\beta=0\); \(Q/(\alpha\beta)\) stays close to 1 there. For a real source the absolute imaginary part of any complex distance root is at most the length of the imaginary target vector, here at most \(1+|\Im z|\), as follows by squaring. Thus both potential contributions together in each component are bounded by \(C e^{k|\Im z|}/\sqrt{|\alpha\beta|}\). One plane has modulus \(e^{k|\Im z|}\), precluding simultaneous vanishing. If one coordinate is bounded while the other escapes, the latter has bounded imaginary part since \(2r=\alpha+\beta\), and its real part must tend to \(+\infty\) along any escaping subsequence. Section 2 or its interchanged version excludes this case. This proves boundedness by contradiction.

On the finite cover of the indicated product over the strip, take the union of all one-dimensional irreducible components of the simultaneous holomorphic zero set on which \(r\) is nonconstant. This is relatively closed by local finiteness of analytic components. There are no two-dimensional zero germs, by continuation and the end estimates. Its projection \(\mathcal O\) to \(\mathcal D\) is open by the open mapping theorem on analytic curves, using the local parametrization of each branch. It is nonempty by complexifying the given real analytic arc on the physical sheet. It misses a whole right-hand end of the strip. Thus \(\partial\mathcal O\cap\mathcal D\) has positive one-dimensional Hausdorff measure: each horizontal line through a small disk in \(\mathcal O\) meets this relative boundary to the right.

At every such boundary point take a limiting pair above nearby points in \(\mathcal O\). By boundedness and closedness in the finite cover, one coordinate has to reach its physical boundary. Both cannot, since \(\Re(\alpha+\beta)>2R+2c\). If necessary interchange and conjugate coordinates, reflecting \(r\) as well. On a set of positive length of projected contacts we thus have
\[
                   \alpha=a\in\partial K,\qquad \Re\beta>R+2c ,
\]
with both field values zero by Section 2. These assertions about positive length also hold with outer measure. The second component has finite order \(m\ge1\) as a function of \(\beta\) there. At every such point the \((m-1)\)-st \(\beta\) derivative of that component has a simple root. The smooth one-sided implicit function theorem gives a graph \(\beta=D(\alpha)\), holomorphic on the fluid side, smooth to the edge. One can use a smooth local extension for the real implicit theorem and holomorphic uniqueness on the open side. Take countably many such charts for each order, with bounded graph derivatives after shrinking. On contacts of the same order in a chart the projected coordinate \((a+D(a))/2\) is locally Lipschitz along the smooth edge. The two poles contribute at most countably many images. Therefore on some chart off the axis a set of positive arclength on the physical edge gives simultaneous zeros on this graph. It follows that
\[
                         \mathcal U(\alpha,D(\alpha))=0             \tag{1}
\]
on a whole one-sided neighborhood, on the selected determination. Indeed the two compositions are holomorphic there and smooth to the edge. For boundary uniqueness one can map a half-disk smoothly and conformally to such a chart. A local flattening is supplied by a positive harmonic function with zero values on the arc and positive data away on a smooth local subdomain, using its harmonic conjugate, boundary regularity and the Hopf lemma. A bounded holomorphic function on the half-disk vanishing continuously on a boundary subset of positive length vanishes identically, by mapping to a disk away from the two corners and applying Jensen's inequality to its logarithm (the negative part would have unbounded integral by Fatou if the function were nonzero). This proves (1). The same argument can be applied to the derivative equations, though we will not need simplicity of the original root.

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
If \(J\ne0\) somewhere, a nonzero coordinate of \(N\) gives \(\dot A\). Finally if \(J\equiv0\), then \(D\ne B\) by the real-part gap, so differentiate \((A+B)(A+D)=-1/k^2\). The coefficient \(2A+B+D\) of \(\dot A\) either is nonzero somewhere or vanishes on the interval. In the latter case simply differentiate \(2A+B+D=0\). Both give \(\dot A\). This covers negative as well as positive signed radii.

### 5. Actual continuation from the profile equation

On the chosen interval use the specific formulas just obtained, retaining only the selected scalar equations needed to solve for the two velocities. Together with (2) they give an ordinary differential equation for \((A,D,Y)\) in
\[
       \mathbb C^2\times\{Y\in C^4(\overline T;\mathbb C^2):
                                      Y\text{ holomorphic in }T\}.
\]
This is a complex Banach space in the usual norm. The real-edge solution is smooth in \(t\) with values in this space. Every operation on the right is holomorphic in the unknowns near the selected data, including evaluation of the profile jets at the moving **interior** \(D\) by Cauchy's formula. Integration in the tube is bounded as a primitive with fixed interior base point in the indicated norm, by bounded path lengths and differentiation of the primitive. Subtracting its value at \(B\) supplies a moving lower endpoint. The evaluations at \(B\) up to order two are bounded linear functionals, continuous in operator norm to the edge by the spare derivatives and the smooth chart. Their dependence on \(t\) is holomorphic on the open lower half-disk, since \(B(t)\) is then interior to the tube after shrinking. The same holds for the known \(\dot B\). Hence the right-hand side is continuous up to the interval, holomorphic in the lower half-disk and uniformly bounded and Lipschitz in a small ball of the unknowns there, by the explicit operations and nonzero denominators.

Center the parameter at a chosen interior point of the interval. With the actual initial values there, successive integral iteration along straight segments from zero in the closed lower half-disk is a contraction on a sufficiently small disk in the space of continuous functions holomorphic inside, in a small closed ball about the constant initial vector. Integration preserves that space, by primitives in the interior and continuity to the edge. On the real interval uniqueness of the ordinary integral equation gives exactly the original solution. Thus \(A(t)\), already holomorphic above, has a matching holomorphic extension below and is holomorphic across by Morera. Its derivative is nonzero. This gives a real analytic arc on the actual meridian and therefore an open real analytic physical wall patch. This completes the proof of assertion 1.

### 6. Comparison with every original competitor

Suppose the reference wall contains no such patch. If \(B_0\) realizes the same complete column, Rellich and continuation identify its total with the reference total in the unbounded common exterior. Its angular derivative about the given axis is zero on the end and therefore throughout its own exterior. The rotation generator is tangent to the whole wall of \(B_0\). Otherwise it would be transverse on a patch, so the zero Dirichlet trace and zero angular derivative would imply a zero Neumann trace on that patch, contradicting Cauchy uniqueness. Its flow preserves the wall and hence the material. Thus any competitor is axisymmetric.

We must have \(H\subset B_0\). Otherwise there is a point of \(H\) outside \(\bar B_0\) by regular openness, and a path to infinity in the own exterior of \(B_0\). Its last contact with \(\bar H\) gives an exposed reference patch away from \(\bar B_0\), where the other total is analytic across the reference wall and zero on it. It has some nonzero gradient there by Cauchy uniqueness, so a real component with nonzero gradient makes the wall analytic locally, impossible. This last-contact argument requires no connectivity of the entire common fluid.

In the nested situation the entire exterior of \(B_0\) lies in the reference exterior. The reference total vanishes on the entire competitor wall, with one-sided values at contacts. We record why the two walls must be disjoint unless identical. At any contact the inclusion forces identical normals. The reference total has a nonzero finite Taylor term there by the finite boundary order lemma below, applied to a nontrivial real component. In coordinates \((y,s)\) flattening the reference wall with unit orthonormal linear part, the leading homogeneous term \(P_m\) of that component is harmonic with zero trace on \(s=0\). Thus \(\partial_s P_m(y,0)\) is not identically zero by the harmonic Cauchy equation. The component is \(s W(y,s)\) with smooth \(W\) having leading term \(P_m/s\). In these coordinates the competitor wall is \(s=h(y)\ge0,\ h(0)=0,\ dh(0)=0\). If positive points approach zero, all derivatives of \(W(y,h(y))\) vanish at zero by continuity from the open positive set where it vanishes identically. Yet its leading term is \(\partial_s P_m(y,0)\), a contradiction. Thus the walls agree locally at every contact. Compactness and connectedness then give identical walls and identical materials if there is any contact.

For a distinct competitor we have \(\bar H\subset B_0\), and it reaches strictly beyond \(R\). On a positive-radius meridian arc there with nonconstant radius its wall is a zero of the reference field in the true fluid. One may take a subarc with nonzero radial derivative along the curve by following the wall from its largest radius toward the axis. The conormal is not identically zero on this arc by Cauchy uniqueness, so on a smaller subarc the analytic implicit function theorem for a real component gives a real analytic zero arc of the complex field. Assertion 1 contradicts the hypothesis on the reference. This proves assertion 2.

### Appendix. Finite boundary order

The following elementary proof is reproduced from the archived exposed-contact argument (C033, Lemma 1). No classification of contacts or prior review verdict is needed.

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.




