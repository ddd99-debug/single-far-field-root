# A finite matrix obstruction for arbitrary configurations of physical meridian zeros

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0\) and \(d\in S^2\). Choose coordinates with \(d=e_3\), writing \(r\) for signed meridian radius and \(z\) for axial height. Consider one attainable full complex column whose end total is invariant under rotations about the \(z\)-axis. Suppose its total has a single real Helmholtz continuation \(U\) to the exterior of a smooth rotational core \(C\), smooth up to the core from outside. The core has the topology and regularity assumptions of an original solid, meets the axis, and no real analytic Helmholtz germ through any point of its boundary agrees with this continued total nearby on the exterior side. No Dirichlet condition is required on the core.

Let \(K\) be its closed disk section in the signed meridian \(\alpha=r+iz\), \(E=\mathbb C\setminus K\). Using independent \(\alpha,\beta=r-iz\), take the two-component analytic continuation of \((U,\bar U)\) from the physical diagonal on the two-sheeted cover of \(E\times\bar E\) specified below. Here a bar on a plane set means complex conjugation.

Consider any finite connected bipartite graph with at least one edge, a distinguished vertex \(o\), and vertices indexed by \(i\). A local holomorphic family attaches one coordinate \(z_i\) to each vertex, in \(E\) on the first part and \(\bar E\) on the second, depending on one common complex parameter \(t\) with all \(z_i'\ne0\). Each edge \(e=(i,j)\), ordered with the first part first, satisfies
\[
           \mathcal U(z_i,z_j)=0
\]
as an identity in \(t\), on its own choice of sheet. Here \(\mathcal U\) is the two-component field above. At the point of testing assume \(z_i+z_j\ne0\) on every edge, and that both coordinate derivatives of the first field component are nonzero on it. Choose either square root on each edge and put
\[
 p_e=\sqrt{(z_i+z_j)/2}\,\mathcal U_\alpha(z_i,z_j)z_i'
     =-\sqrt{(z_i+z_j)/2}\,\mathcal U_\beta(z_i,z_j)z_j'
                        \ \in\mathbb C^2 .                           \tag{1}
\]
The following **necessary condition at the interior testing point** involves no unknown terminal slopes or limiting coordinates.

Give each vertex a scalar \(u_i\in\mathbb C\) and a vector \(X_i\in\mathbb C^2\), with \(u_o=0,\ X_o=0\). For some choice of signs at each incidence (two per edge), the homogeneous system
\[
       \epsilon_{ie}X_i+\epsilon_{je}X_j+p_e(u_i-u_j)=0
                         \qquad(e=(i,j)),\qquad \epsilon_{ie}=\pm1     \tag{2}
\]
has a nonzero solution. Equivalently at least one of these finitely many matrices has rank strictly below \(3(\#\text{vertices}-1)\). This applies for **each** choice of \(o\). The test is invariant under changing any of the square roots and reparametrizing the germ with nonzero speed. It does not require a real analytic core or physical analyticity of the maps corresponding boundary arcs.

For example, consider two first coordinates \(z_0,z_1\) with \(N\ge3\) shared second coordinates on joint graphs, the complete bipartite configuration. Write \(p_j,q_j\) for (1) at the edges from \(0,1\) to the \(j\)-th shared coordinate. Unless some \(p_j=\pm q_j\), it is possible to choose, for each \(j\), one of the four affine complex lines through the two points \(\pm p_j,\pm q_j\) (independent signs) so that **all chosen lines have a common point in the projective plane**, including the possibility of a common point at infinity. On a connected regular germ with no such equality holding identically, a single list of sign choices works for the concurrency identities throughout the germ, wherever the two points on each line are distinct.

The condition concerns a specified continuation of an actual single column. It does not assert that all data have such a core or that a second real wall would necessarily supply this finite graph.

## Proof

### 1. An interior anchor and a partial exit of full rank

Appendix A gives the product, the two signs, the estimates through finite corners and the following separation at infinity on either marking. On every sequence of edge zeros escaping to infinity,
\[
 \Re(z_i^2+z_j^2)=-\max(|z_i|,|z_j|)^2+
                           o\big(\max(|z_i|,|z_j|)^2\big).           \tag{3}
\]
We work on the product of all vertex planes restricted to the open sides, with a separate marking of the physical field for each edge and a separate square-root choice in (1), omitting every zero sum. This is a finite cover, whether connected or not.

Suppose all matrices are injective at the given point \(z^*\), for a fixed anchor \(o\). Choose a spanning tree directed out from \(o\). At each edge let \(A_{ie}\) denote the coordinate derivative in the \(i\) slot of the first component of the marked field. Use the tree equations to form a tangent with initial component \(1\), passing from parent \(i\) to child \(j\) by multiplying by \(-A_{ie}/A_{je}\) in the relevant order. Clear all denominators by a common product to get a polynomial vector \((d_i)\) in the first derivatives. Wherever all derivatives are nonzero all \(d_i\) are nonzero. Use \(d_i\) in place of \(z_i'\) in the first expression (1) to build the matrices on this product. Along an actual solution curve this only scales all \(p_e\) by the same nonzero factor. Hence at \(z^*\) choose a nonzero maximal minor for each sign assignment.

Let \(D\) be the product of all these chosen minors, all the \(A_{ie}\) for all incidences, and a sufficiently large fixed positive power of the product of the edge sums. This holomorphic function on the finite cover is bounded on bounded configurations and tends to zero there at any vanishing edge sum, by the polynomial bounds in Appendix A. Indeed the minors before the sum factors are polynomial in derivatives and square roots, so each possible singular factor at an edge is bounded by a fixed power of one plus the inverse modulus of its own sum on a bounded set. The exponents can be chosen uniformly on any fixed bounded region, and we may choose them after the bounding step below. Other finite limits have continuous marked values. On \(D\ne0\) the tree's first scalar equations solve locally for the other variables in terms of any vertex by simple implicit roots. The full set of solutions there is locally either isolated or one smooth curve, by holomorphic identity on that parametrization. Its one-dimensional part is relatively closed on this locus.

Put
\[
    W(z)=\exp\Big(\sum_{e=(i,j)}(z_i^2+z_j^2)\Big)P(z_o) .
\]
The sum of real parts in the exponent is bounded above on all solutions, and by (3) at an escape is at most a constant minus a positive constant times the squared largest modulus, since every vertex is incident. Use polynomial approximation on the closed Jordan disk on the anchor side together with the single exterior point \(z_o^*\), whose union has connected complement. Choose \(P(z_o^*)=1\) and \(P\) uniformly so small on the disk that for some \(0<c<|W(z^*)|\), every limiting solution with anchor on its boundary satisfies \(|W|<c\). This is possible with the same upper bound for the exponential by passage to limits. The region of solutions \(|W|\ge c\) is bounded. We now fix the exponents in \(D\) there.

Take \(L=DW^m\) for a positive integer \(m\) so large that
\[
                 |L(z^*)|>d_0>c^m\sup_{|W|\ge c}|D|
\]
on that solution region. We can multiply \(L\) by \(1+\delta(z_o-z_o^*)\) for small \(\delta\), to ensure nonconstancy on the given germ, keeping the strict bound at \(|W|=c\). Consider the image by \(L\) of the nonconstant solution curves on \(D\ne0,\ |W|>c\) restricted to \(|L|>d_0\). It is open, bounded and nonempty. Its relative boundary in \(|L|>d_0\) contains points with arguments covering a nontrivial interval, by exiting radially outwards from a small open disk in the image. Approach each such point with configurations giving these values. After passing to subsequences they converge with all markings, since \(D\) stays away from zero, in particular excluding zero sums. The limits retain \(|W|>c,\ D\ne0\) and **the anchor is interior**. At least one vertex must have reached its boundary: otherwise the local curve description would give a nonconstant continuation of the image through that value. More explicitly, on a local graph near an interior limit the remaining equations vanish identically by accumulation, and \(L\) cannot be constant there since the approaching nonconstant curve germs lie on that same graph.

We record why one can use a whole incoming half-neighborhood at some such configuration. Take the closure of the above configurations and restrict to \(|W|>c,\ |L|>d_0,\ D\ne0\) with a fixed nonempty set \(S\) of boundary vertices, all others interior. These strata cover the limits just obtained, and are countable unions of compact pieces by the local closed and open conditions. At any point use a tree rooted at one \(s\in S\) and smooth real extensions of the first equations to solve locally for the other coordinates in terms of \(z_s\). The nonzero holomorphic partials give invertible real derivatives also at the limiting points. In each such chart all limits are over subsets of a smooth boundary arc in \(z_s\). Use countably many compact pieces within charts and branches of the argument of \(L\).

If all compact projected pieces on their arcs had empty interior, each image by the smooth argument function would be meager. The compact critical subset has compact image of length zero by Sard's theorem, and the regular subset is covered by countably many compact intervals of local diffeomorphism, preserving nowhere density on the compact pieces. This contradicts the interval of arguments. Thus some chart gives a boundary interval of limiting configurations with the same set \(S\).

On this interval the implicit coordinate functions have nonzero complex-linear differential by the first equations along the tree. For each vertex in \(S\) the side must be carried to its open exterior side: the derivative transverse to the arc is nonzero, and the opposite orientation would forbid approximation by the interior solutions. Shrink about an interior point of the interval. The functions on an open half-neighborhood then have values in all the open sides, and are holomorphic there by the tree equations. The remaining equations hold there by zero boundary values on the interval and holomorphic boundary uniqueness (extend by zero and apply Morera). In particular the anchor is now a local holomorphic parameter up to the edge with smooth inverse by its nonsingular differential. We have obtained a one-sided holomorphic curve, smooth up to the interval, still with **all** matrices injective there and on the interval, using actual tangent vectors because the tree derivatives are nonzero. We may translate the anchor parameter to zero at our chosen point.

### 2. The independent unknowns at a partial exit

Use the actual arriving local determination of \(Z_e=\sqrt{(\alpha+\beta)/2}\,\mathcal U\) at each edge. It satisfies
\[
             Z_{\alpha\beta}=V Z,\qquad
                 V=-\tfrac14(k^2+(\alpha+\beta)^{-2})
\]
by the cylindrical equation. For a boundary vertex \(i\in S\) choose a single reference trace \(f_i(x)\) of the weighted field at a fixed opposite interior coordinate avoiding the exceptional sum, with some determination. Write \(a_i=z_i(0)\). At every incident edge one can use this same trace, up to an individual sign, a holomorphic term and a scalar Volterra integral. More precisely, in the two coordinate variables of the edge, writing \(x_i,x_j\) for them, the field has form
\[
 Z_e=A_e(x_i,x_j)+
 \sum_{\ell\in\{i,j\}\cap S}
   \left[\epsilon_{\ell e} f_\ell(x_\ell)
       +\int_{a_\ell}^{x_\ell}
             K_{\ell e}(x_i,x_j,s) f_\ell(s)\,ds\right] .           \tag{4}
\]
All \(A_e,K_{\ell e}\) are holomorphic through the indicated centers. If an edge endpoint is interior, its analogous local trace is holomorphic and has been included in \(A_e\).

To justify (4), change the fixed opposite coordinate from its reference to the other edge center by a finite path, interior except possibly for its endpoint and avoiding the exceptional sum at the boundary vertex. This is possible in the connected opposite exterior, with a regular terminal approach. Use the smooth limits from Appendix A. Propagating a trace \(f(x)=Z(x,b_0)\) from \(b_0\) along that fixed path uses
\[
 Z(x,b)= f(x)+Z(a,b)-Z(a,b_0)
               +\int_a^x\int_{b_0}^{b} V(s,q) Z(s,q)\,dq\,ds ,
\]
where \(a\) is the center, reversing variables for a second-coordinate vertex. Iteration gives the trace itself plus an analytic term and a Volterra integral in \(x\) of that trace with analytic kernel. Indeed the path-only input contributes an analytic function for \(x\) in a full small disk about \(a\). In the \(n\)-th iterate on \(f\) keep the innermost moving variable \(s\) and use the ordered remaining \(n-1\) integrations from \(s\) to \(x\), with \(n\) integrations on the fixed path. The kernel term has bound
\[
              \frac{C^n |x-s|^{n-1}L^n}{(n-1)!\,n!}
\]
for path length \(L\), using segments for the analytic kernel factors on the disk. On the original side the same ordered integrations with paths on the side give convergence to the actual function by the factorial remainder bound. If the propagated determination needs changing, the two unweighted branches add to the entire pair \(2\mathcal P\) from Appendix A. Multiplication by a local square root therefore permits just a sign and a holomorphic correction. This applies to the trace with opposite coordinate fixed at the edge center as well. At the corner repeat the integral equation with both coordinates moving from the two centers. Its two inputs are the two axis traces minus a constant. The same factorial estimate with \(L\) now a short variable length gives analytic kernels in all the variables. Ordered single integrals compose by interchanging integrations. This gives (4) with a sign for each incidence. The trace at an interior vertex with a boundary neighbor is holomorphic in that interior coordinate by the smooth one-sided bounds and the holomorphic equation in that coordinate.

Use \(t=z_o-a_o\) and write \(x_i(t)=z_i(t)\) for the unknown coordinates other than \(x_o=a_o+t\). In addition use the two-vector unknowns
\[
                 B_i(t)=f_i(x_i(t)),\qquad i\in S.
\]
Their initial values and those of the coordinates are fixed at the given exit. On the curve the integrals in (4) become
\[
  \int_0^t K_{\ell e}(x_i(t),x_j(t),x_\ell(v))
                                   B_\ell(v) x_\ell'(v)\,dv .       \tag{5}
\]
For the known solution on the open side these formulas hold, in particular, on the short inward normal ray. We now treat them as equations for independent functions \(x_i,B_i\).

Differentiate the zero equations (4) along (5). At \(t=0\) consider the coefficient matrix on the current derivatives \(x_i',B_i'\) with the anchor derivative fixed. In its homogeneous system denote variations by \(\delta x_i,\delta B_i\). For \(i\in S\) set
\[
                 X_i=\delta B_i-f_i'(a_i)\delta x_i ,
\]
and put \(X_i=0\) at every interior vertex. At the center the derivative of (5) gives only the endpoint contribution \(K_{\ell e}(a_i,a_j,a_\ell) B_\ell(0)\delta x_\ell\). Consequently the homogeneous rows become precisely
\[
     \epsilon_{ie}X_i+\epsilon_{je}X_j+
              Z_{e,\alpha}\delta x_i+ Z_{e,\beta}\delta x_j=0 .
\]
The derivatives of the square root times the field itself contribute zero. Dividing each coordinate variation by the **known** nonzero speed \(x_i'(0)\), that is setting \(u_i=\delta x_i/x_i'(0)\), gives (2) with \(X_i\) restricted to vanish outside \(S\). The anchor is outside \(S\), so the full-rank assumption for all signs forces every variation to vanish. Thus a square subsystem of the differentiated equations has invertible matrix at zero.

### 3. Holomorphic extension from the differentiated system

For clarity solve this subsystem for the derivatives as bounded holomorphic functions on a full parameter disk. The coordinates and trace values are their initial values plus their primitives, with the anchor prescribed. In the derivative of (5) there is the endpoint term and there are terms with \(x_i'(t)\) or \(x_j'(t)\) multiplying integrals with the first or second kernel derivative. The latter integrals are of size \(O(\rho)\) on the disk of radius \(\rho\) for derivatives in any fixed sup norm ball. Thus the subsystem has the form
\[
                       M(t) w(t)=b(t)
\]
with \(w\) the list of unknown derivatives. Here \(M,b\) depend on the primitives and the stated past integrals of the derivatives, together with the anchor. Their dependence on candidate \(w\)'s in a fixed ball is Lipschitz with constant \(O(\rho)\): the primitives have this bound, and each integral has bounded analytic coefficients and length at most \(\rho\) on segments. Their values differ by \(O(\rho)\) from their fixed initial matrices and vectors. The term from the known anchor derivative has been put on the right. In particular \(M^{-1}b\) maps a closed sup norm ball of radius one about the constant initial derivative into itself and contracts for sufficiently small \(\rho\). This constructs a holomorphic solution. The same estimates on a short inward normal segment give uniqueness among continuous derivatives there in that ball, which include the actual smooth incoming derivatives. Thus the incoming functions agree with the holomorphic ones by identity. Each \(x_i\) has nonzero derivative at zero, so \(B_i\) gives a holomorphic extension of \(f_i\) in the physical coordinate for every \(i\in S\). This contradicts naturality of these traces as proved in Appendix B since \(S\) is nonempty. The contradiction proves (2).

### 4. The complete bipartite example

Use vertex \(0\) as anchor. Denote the scalars and vectors on the second side by \(v_j,Y_j\). Its edges from \(0\) give \(Y_j=\pm p_j v_j\). Substitution in the other equations gives independent signs for which
\[
             X_1 = u_1 Q_j + v_j(P_j-Q_j),
                 \quad P_j=\pm p_j,\quad Q_j=\pm q_j .
\]
If \(u_1\ne0\), then \(X_1/u_1\) is the common affine point. If \(u_1=0\), then \(X_1\ne0\) since all the \(P_j-Q_j\) are nonzero and the solution is nonzero. This is the common direction at infinity. In a parameter neighborhood with fixed local markings and square roots, each list of choices gives holomorphic equations of concurrency by vanishing of all three-row minors of the projective line coefficients. A finite union of proper analytic subsets cannot contain an open parameter disk. Thus some one list gives identities as germs, and the identities persist by analytic continuation with those choices transported. This proves the example.


### Appendix A. Physical continuation, growth and regularity

The signed section for \(C\) is a smooth closed Jordan disk. In fact the quotient wall by rotations is a connected compact one-manifold, with boundary at the poles by the invariant horizontal tangent plane and smooth local graph there. Since the material meets the axis there are poles and the quotient is an interval. Its positive arc and its signed reflection give the smooth Jordan curve. In particular \(-\bar K=K\). Set \(R=\max_K|\Re\alpha|\).

Write \(U=p+s\), with \(p=e^{ikz}\). Extend \(s\) smoothly into the core, invariantly (by smooth extension in boundary charts and averaging rotations). There is a smooth compact volume density supported in \(\overline C\), flat at the wall, whose outgoing potential gives that extension. In fact use \(-(\Delta+k^2)s\) for the extended function and whole-space outgoing uniqueness. In the signed source section its restriction is flat on \(\partial K\). Split the outgoing kernel into the cosine part \( \cos(k\sqrt Q)/(4\pi\sqrt Q)\) and the entire part \(i\sin(k\sqrt Q)/(4\pi\sqrt Q)\). For the reflected field \(\bar U\) use the conjugated density, opposite plane and opposite sign in the entire part, with the same cosine kernel. Denote the two-component field by \(\mathcal U\), and its entire part including the planes by \(\mathcal P\). All continuations are for this pair together. The two possible values will be \(\mathcal P+\mathcal C\) and \(\mathcal P-\mathcal C\), where \(\mathcal C\) comprises the two cosine potentials on a local determination.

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

#### Boundary regularity, including near polar sources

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

#### Estimates at infinity

In the preceding fixed-boundary-coordinate conclusion, nonidentity of the second component in \(\beta\) holds locally **everywhere** in \(\bar E\) for either determination. Indeed for fixed \(\alpha\in\partial K\) one can continue the smooth edge values holomorphically along any path of the second coordinate in \(\bar E\), by the compact-chart estimates and uniqueness on overlaps from the fluid side. One never hits \(-\alpha\) because \(-\bar K=K\). Continue to large positive \(\beta\), where both signs obey the plane estimate. The interchanged version uses the other plane.

The following two bounds concern all simultaneous zeros over \(E\times\bar E\), on either sheet.

* Both moduli cannot tend to infinity with bounded ratio of larger to smaller. Indeed for both moduli sufficiently large, \(|Q|\) is uniformly comparable to \(|\alpha\beta|\) on the real angular contour. This contour supplies both determinations by the product of the two large-modulus regions, where \(Q/(\alpha\beta)\) stays close to 1. Merely bounding each potential by a common absolute exponential can lose the relevant cancellation. Instead the same root is used for the outgoing exponential in the first component and the incoming exponential in the second. Write \(q^2=\alpha\beta\), choosing sign to match that determination, and \(m=\min(|\alpha|,|\beta|)\). Then \(\sqrt Q=q+O(|q|/m)\) uniformly in the source. If the moduli are comparable, the product of the two potential bounds is \(O(1/|q|^2)\), contradicting the unit product of the opposite planes.
* We must also control disparate large moduli. In this case the product bound just given would allow an exponential of order \(\sqrt{\max(|\alpha|,|\beta|)/m}\). What we need, and what we will use in place of the first bound in this case, is decay of a separating weight. With \(M=\max(|\alpha|,|\beta|)\) one has at a simultaneous zero
\[
               |\Re(\alpha-\beta)|\le C\sqrt{Mm}+C                         \tag{6}
\]
for \(m\) sufficiently large, since both plane magnitudes are bounded by \(C\exp(C\sqrt{Mm})\) using the real contour. When \(m\) stays bounded the corresponding bound is \(C\sqrt{1+M}\). For this last assertion the estimate in the preceding paragraph works for arbitrary complex arguments of the large coordinate. Start with \(\alpha_0\) fixed positive and sufficiently large compared with all sources, if \(\beta\) is large. The real contour there has \(|Q|\asymp|\beta|\) uniformly and both signs are accounted for by the large-modulus chart just used. The continuation along bounded \(\alpha\)-paths and the normal estimates use only \(|\beta|\) large. Interchange variables for large \(\alpha\).

Thus along **any** escaping sequence of simultaneous zeros, \(m/M\to0\), since otherwise a comparable subsequence contradicts the first argument. The larger coordinate has real part \(o(M)\) by (6) and the bounded-\(m\) version. In particular
\[
                    \Re(\alpha^2+\beta^2)=-M^2+o(M^2).                      \tag{7}
\]
Only this last estimate is needed at infinity.

We first strengthen the preceding smooth edge estimates. At two simultaneous boundary coordinates with \(\alpha+\beta\ne0\), the same normal paths in succession give smooth one-sided jets, whether or not \(\beta=\bar\alpha\). Near a boundary point of the complex axis \(\alpha+\beta=0\), we need only bounds on the two first derivatives on bounded target sets by some fixed power of \(1+1/|\alpha+\beta|\). We give details to avoid a uniformity assumption at overlapping corners.

Write \(a=\alpha,\ w=-\beta\), so \(a,w\in E\) by the signed symmetry. When both are near one boundary point and \(a\ne w\), flow both by the unit exterior normal in real planar collar coordinates for a common fixed short time. This increases each normal distance by the flow time \(s\), and keeps them distinct. The flow and its inverse have uniformly bounded derivatives there. The magnitude of \(d(a-w)/(a-w)\) per unit time is bounded by the Lipschitz constant of the normal velocity. The logarithmic derivatives of all endpoint factors in \(A,B\) of the kernel calculation are bounded by \(C/(s+\delta)\) with source depth \(\delta\) as in Appendix A. Thus the differential system for the angular moments along this simultaneous flow costs only a fixed power of \(1+1/\delta\). At the displaced end both coordinates lie on a compact part of the open product, possibly close to its diagonal \(a=w\). There the real-contour determination up to sign is available near the diagonal with uniform bounds, as shown in Appendix A (at the diagonal the distances are separated from zero uniformly for the sources). The \(M_1/A\) term there is bounded as well. On compact sets away from the diagonal use the usual finite-chart bounds. This argument is uniform for positive source radius arbitrarily small: the logarithmic derivative of \(A-B\) uses \(d(a-w)/(a-w)\) without a factor inverse in source radius. Differentiating the rational moment formulas in target coordinates at the undisplaced end may now cost powers of \(1/|a-w|\) and \(1/\delta\), which suffice. The recurrence, factorial series and flatness of the compact density as in Appendix A give the claimed bound after integration. Finitely many such collar charts cover the diagonal boundary. On the interior diagonal itself the functions are holomorphic.

Thus for a fixed sufficiently large integer \(q\) the holomorphic test
\[
              D=(\alpha+\beta)^q\mathcal U_{1,\alpha}
                                            \mathcal U_{1,\beta}
\]
is bounded on bounded regions of the closed marked product and tends to zero at the diagonal \(\alpha+\beta=0\), including boundary approaches. Boundary regularity away from that locus uses smooth collar charts; all smooth implicit-function arguments there may use smooth local extensions in the real variables (or fixed finite-order extensions in quadrant coordinates).

The exterior Green function \(g=\log|\Phi|\) is smooth to the boundary, with positive normal derivative into \(E\), by smooth boundary regularity and Hopf's lemma. Locally its harmonic conjugate gives the angular coordinate, so the log charts are conformal with nonzero derivatives also at the edge. These coordinates give the same properties on the second side for \(\log\widehat\Phi\).

### Appendix B. Naturality of the traces

A weighted trace with nonvanishing square root extends exactly when the unweighted one does. Suppose the pair at a fixed interior second coordinate extends through a first boundary point. Choose a nearby nonpolar point \(a\) of that boundary arc where it also extends. Transport this fact along any fixed second-coordinate path in the open fluid to a point \(\beta_1\) close to \(\bar a\), avoiding \(-a\). For a short step with starting value at \(b_*\), choose a fixed \(\alpha_1\) close to \(a\) on the fluid side, and solve
\[
 Z(\alpha,b)=Z(\alpha,b_*)+Z(\alpha_1,b)-Z(\alpha_1,b_*)
            +\int_{\alpha_1}^\alpha\int_{b_*}^b V(s,t)Z(s,t)\,dt\,ds .
\]
Take a small first disk through \(a\) containing \(\alpha_1\), and a second disk about the step. The first trace is extended, the second available from the open fluid. The bounded integral is a contraction after shrinking the first disk, and uniqueness on the overlap follows from the same Goursat equation as germs at the base point. Finitely many steps along a compact path suffice, choosing the first base anew. Near the real corner choose the physical determination, allowed since the alternative differs by sign and a holomorphic correction. By the same argument one may extend in the first coordinate on a disk about \(a\) for all second coordinates in the nearby open exterior half-chart: take the second domain a small smooth-sided half-neighborhood containing \(\beta_1\), using uniformly bounded integration paths there and a base first coordinate in the fluid. The second trace is bounded to its edge by Appendix A and \(\alpha+\beta\) stays nonzero. By reflection and interchange one now has both extended traces for a crossing of interior base points arbitrarily near \((a,\bar a)\). The same integral equation on full small disks gives a joint extension. Restriction to the real diagonal contradicts the stipulated noncontinuability. 
