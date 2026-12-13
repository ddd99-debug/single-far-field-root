# Return maps and ordinary endpoints along analytic characteristic arcs

## Statement

Use two copies \(E_1,E_2\) of plane exterior domains of smooth closed disks, in coordinates \(a,b\) respectively, and fix \(k>0\). We state the local result by specifying exactly the hypotheses on the continued field. Use a two-component holomorphic field with local determinations \(\mathcal U\) on \(E_1\times E_2\) off \(a+b=0\), smooth up to the closed sides and their corners off that locus. We use the following properties.

* At fixed first boundary point, in the other open variable, one can continue the determinations along paths avoiding the exceptional sum, with smooth limits in the first coordinate from its open side. More precisely use small product charts up to the side along any compact such path. The analogous property holds on interchanging coordinates. Alternative determinations on an overlap differ by multiplication by a constant sign and addition of a pair holomorphic through the edge, with the same property at corners.
* On any chart with fixed square root,
\[
       Z=\sqrt{(a+b)/2}\,\mathcal U,\qquad
       Z_{ab}= V(a,b)Z,\qquad V(a,b)=-\tfrac14(k^2+(a+b)^{-2}).
\]
* The boundary points used are natural in this precise sense: no trace of the pair in one coordinate with the opposite coordinate fixed in its open exterior has a holomorphic extension across the boundary point. Require this throughout the small arcs under consideration. All statements about extension are joint for the two components.

An edge is a germ of biholomorphic correspondence \(y=h(x)\) between neighborhoods of two boundary points on opposite copies, taking boundary to boundary and open side to open side. The sum of the two coordinates is nonzero at the edge. On the open side both fields vanish on this graph on a specified determination. We allow either direction of travel. Such analytic edges arise in particular at persistent regular contacts between real analytic boundary arcs: in local holomorphic flattenings the boundary graph is real and extends by Schwarz reflection, with nonzero derivative by regularity. The requirement of an analytic edge between neighborhoods in the physical complex coordinates is explicit; analyticity in exterior conformal angles alone on general smooth boundaries is not being used for this inference.

Take a finite closed path of edges, returning to its initial point, with the corresponding local composition \(H\). Then
\[
                        H'=1\quad\text{at that point}.              \tag{1}
\]
If \(H\) is the identity germ, write the successive coordinates as \(x_j(t)\), \(0\le j<m\), in cyclic order, \(x_0(t)=x_0(0)+t\), \(x_m=x_0\). Then identically as a holomorphic germ
\[
  \sum_{j=0}^{m-1} x_j'(t)\left[
    k^2(x_{j+1}(t)-x_{j-1}(t))
     +\frac1{x_j(t)+x_{j-1}(t)}-\frac1{x_j(t)+x_{j+1}(t)}
                            \right]=0.                              \tag{2}
\]
In fact the total linear Volterra operator on a characteristic trace, defined in the proof, must be exactly the identity, to all kernel orders.

There is a further test for any finite path between boundary points, whether closed or not. At either endpoint suppose there is an ordinary common zero graph \(y=D(x)\) in the other **open** exterior, off the exceptional sum, holomorphic on the open side, smooth to the boundary, with nonzero vector \(\partial_y\mathcal U(x,D(x))\) at the endpoint. Here \(x\) is the local coordinate at that end and \(y\) the opposite coordinate. Then the two endpoint vectors must be proportional over \(\mathbb C\), and likewise along the corresponding nearby arcs. For a path of length zero this is the usual independent two-root obstruction. The path can transport it between different boundary points and different copies.

The endpoint test uses the additional hypothesis that the two entries on each chart of the field have no nontrivial constant linear relation as germs. Under this hypothesis the conclusion is stronger. With the left moving vertex coordinate \(x\) and opposite ordinary root \(y\), the right vertex and root coordinates are respectively
\[
                         c x+C,\qquad c y-C,\qquad c\in\{1,-1\},
\]
with a constant \(C\), as germs. The fields weighted by the square root agree under this change up to constant sign on the chosen determinations near the roots.

For the natural axial continuation setting specified in Appendix A these hypotheses hold. In that setting a path with ordinary common graphs at both ends has **even** length, the vertex correspondence is the identity, and the ordinary roots have the same coordinate and sheet. In particular a single persistent analytic edge cannot join two ordinary outlets.

The hypotheses concern local analytic continuation and actual common zeros. No additional incident waves are used. We explain the naturality condition for the physical signed meridian setting at the end.

## Proof

### 1. Characteristic traces

Use the common parameter \(t\) starting in an open one-sided neighborhood of zero, with zero at the chosen boundary point. All coordinates \(x_j(t)\) are holomorphic through zero with nonzero derivatives and carry this one-sided neighborhood to their respective open sides. For an edge \(j,j+1\), let the two vertex traces be values of the same weighted pair \(Z\) on the edge chart with the neighbor fixed at its center value, the moving coordinate being \(x_j(t)\) or \(x_{j+1}(t)\). Both traces vanish at zero. We will also change the fixed neighbor at a vertex, possibly changing determination and square root.

We use operators on these trace germs of the form
\[
           f(t)\mapsto \sigma\left(f(t)+\int_0^t K(t,s) f(s)\,ds\right)+A(t),
           \qquad \sigma=\pm1,                                     \tag{3}
\]
where \(K\) is scalar holomorphic through \((0,0)\), and \(A\) is a holomorphic vector through zero. Integrate on the open side up to the initial endpoint, using smooth one-sided limits. One can use a small simply connected smooth half-chart with paths from zero of length \(O(|t|)\) staying within \(O(|t|)\) of zero, by flattening the smooth boundary in real coordinates. All formulas are independent of paths within a sufficiently small such domain by primitives and continuity. An integral of an analytic input extends through zero. The normalized linear parts \(I+K\) (writing the kernel for its integral operator) multiply by adding the two kernels and the convolution \(\int_s^t K_1(t,u)K_2(u,s)\,du\). Hence their **diagonal kernels add**. The inverse is of the same kind with negative diagonal kernel: the \(n\)-fold kernel product on a small complex disk is bounded by \(C^n|t-s|^{n-1}/(n-1)!\) by straight-segment integration. These formulas hold on the one-sided domain as well by using an ordered path and analytic continuation of the inner kernel integrals. Signs multiply separately.

### 2. Two transport formulas

On an edge use independent parameters \(t,u\) at \(x_i,x_j\), in that order. The mixed equation becomes \(Z_{tu}=W(t,u)Z\), with
\[
       W(t,u)=x_i'(t)x_j'(u)V(x_i(t),x_j(u)).
\]
Write \(f(t)=Z(t,0),\ g(u)=Z(0,u)\) in this notation. Then
\[
              Z(t,u)=f(t)+g(u)+\int_0^t\int_0^u W(v,w)Z(v,w)\,dw\,dv .
\]
On the diagonal \(t=u\) the left side vanishes. The right side there is
\[
                        (I+K_i)f+(I+K_j)g ,
\]
with analytic kernels of diagonals
\[
 K_i(t,t)=\int_0^t W(t,w)\,dw,\qquad
 K_j(t,t)=\int_0^t W(v,t)\,dv .
\]
Indeed iterate the double primitive. In the part acting on \(f\), the innermost first variable is \(s\), the other \(n-1\) first variables are ordered from \(s\) to \(t\), and the \(n\) second variables are ordered from zero to \(u\). After integrating over these latter variables and the \(n-1\) former ones we have a kernel holomorphic across the corner bounded on complex segments by \(C^n |t-s|^{n-1}|u|^n/((n-1)!n!)\). Only \(n=1\) contributes to the diagonal. The computation with \(g\) interchanges the roles. Iteration indeed represents the given solution by the identical factorial remainder bound using lengths of the one-sided paths and boundedness of the solution. Thus passing across the edge has form (3) with sign \(-1\) and diagonal \(K_i(t,t)-K_j(t,t)\).

At a single vertex with coordinate \(x(t)\), change the fixed opposite coordinate from \(b_0\) to \(b_1\). These may be the neighbor centers on two different edges, or one may be an interior reference coordinate. Join them by a fixed finite-length path with interior in the open side avoiding \(-x(0)\); one can take short normal pieces at boundary ends and a compact interior path. Use a continuation along it and shrink the \(t\) chart. For the weighted pair continued along this path write \(f(t)=Z(x(t),b_0)\). The same double primitive uses the inputs \(f(t)\) and \(Z(x(0),b)-Z(x(0),b_0)\), and mixed coefficient \(x'(t)V(x(t),b)\). At fixed \(b_1\) the latter input contributes a function analytic in \(t\) through zero: the second-coordinate paths are fixed, and the analytic coefficient is bounded on a full \(t\)-disk uniformly along them. Iteration as above with the fixed length in place of \(|u|\) proves (3), with diagonal
\[
                       x'(t)\int_{b_0}^{b_1}V(x(t),b)\,db .           \tag{4}
\]
The formula is valid along a path of charts by integration of the mixed derivative along the path, with the one-sided endpoints obtained by limits. The integral in (4) is path independent since the potential has a rational primitive in \(b\). Changing determination or square root afterward only changes the overall sign and analytic additive term. If \(b_1\) is interior the kernels and analytic terms may also be taken holomorphic in \(b_1\) near its selected value, by appending a short variable complex segment to a fixed path. This argument works on either copy by symmetry of \(V\).

In particular a trace with a boundary neighbor is nonextendible through any nearby vertex under the naturality hypothesis: otherwise changing to a fixed interior neighbor gives an extension by (3), also at nearby vertices by rebasing the integral there. Rebasing adds a holomorphic term from integration up to the new base. Multiplication by the nonzero analytic square root and the local coordinate change preserve this conclusion.

### 3. Closed paths

For a closed path start with a trace at the first vertex with a fixed interior opposite coordinate. Change neighbor to enter the first edge, use the two transports successively, and change back to the original opposite coordinate, determination and square root at the end. Write \(h(t)=H(x_0(0)+t)-x_0(0)\). For the original trace \(f\) this gives
\[
                 f(h(t))=\sigma(I+K)f(t)+A(t),                       \tag{5}
\]
in the notation (3), with \(\sigma=\pm1\). The derivative of \(h\) at zero is positive real since it preserves the boundary tangent line and its open side. If different from one, reverse the path if necessary to have \(0<h'(0)<1\).

We justify analytic extension in this case even though the side is only smooth. Rewrite (5) as
\[
                f(t)=\sigma f(h(t))- \int_0^t K(t,s)f(s)\,ds-\sigma A(t).
\]
It has a holomorphic solution on a small full disk taking the prescribed value \(f(0)\), by contraction in the norm of the difference divided by \(t\). The value equation at zero holds by continuity. Choose \(q<1\) with \(|h(t)|\le q|t|\); the integral costs \(O(r)\) in this norm on a disk of radius \(r\). Use bounded holomorphic differences divided by \(t\), with the max norm on vector entries. This solution equals the actual trace. Rotate the parameter so the inward normal is positive real. A narrow sector around this ray is preserved by iterations starting in a still narrower one, in the sense that the iterates all stay in the former sector. Indeed the successive angular changes are bounded by \(C|h^j(t)|\), summable with sum at most \(C|t|/(1-q)\). Include all radial segments from zero as well: along any sequence of radial shortenings and applications of \(h\), the same sum bound holds counting only the applications of \(h\). Thus the set obtained from a small initial open sector by all such operations lies in the open side except for zero. The difference divided by \(t\) is bounded there by one-sided smoothness. Taking the supremum in the difference equation gives a factor at most \(q+O(r)<1\), hence equality of the two solutions there. Holomorphic identity on the open side contradicts naturality. This proves (1).

Suppose \(h(t)=t\). If \(\sigma=-1\), (5) is a Volterra equation with invertible constant leading coefficient and analytic data. The inverse series in Section 1 would give extension. For \(\sigma=1\), the equation says the integral with kernel \(K\) is analytic. If that kernel is not identically zero, write it as \((t-s)^l L(t,s)\) with \(L(t,t)\) not identically zero, by the convergent expansion along the diagonal. Choose a nearby boundary point where this last value is nonzero. Differentiate the integral \(l+1\) times to obtain the term \(l!L(t,t)f(t)\) plus an integral with holomorphic kernel. Rebase at that boundary point, divide by the nonzero coefficient, and invert as in Section 1. This contradicts naturality there. Consequently the normalized return kernel vanishes identically.

Now add all diagonal contributions. At a vertex \(j\) the arriving edge contributes the negative integral from the previous neighbor center to its moving value, times \(x_j'\); the change of neighbor contributes (4) from the previous center to the next center; and the outgoing edge adds the integral from the next center to its moving value. At the initial vertex the two changes through the interior reference add to the same expression because \(x_m=x_0\). Hence
\[
                 0=\sum_j x_j'(t)\int_{x_{j-1}(t)}^{x_{j+1}(t)}
                                  V(x_j(t),b)\,db .
\]
Evaluating the primitive gives (2).

### 4. Endpoint rigidity

For an open or closed path choose a reference trace \(f(t)\) at the left vertex with an interior neighbor. Use (3) and the variable endpoint of (4) to represent the two endpoint fields at a neighbor \(y\) near the respective ordinary zero. After multiplying each weighted pair by its own constant sign, denote the results by \(Z_i(t,y)\), \(i=L,R\), writing \(x_L(t),x_R(t)\) for the first and last vertex coordinates, respectively. We have
\[
 Z_i(t,y)= f(t)+A_i(t,y)+\int_0^t K_i(t,s,y)f(s)\,ds,\qquad
       \partial_y K_i(t,t,y)=x_i'(t)V(x_i(t),y).                     \tag{6}
\]
In the derivative formula only the last change of neighbor varies with \(y\). Here \(A_i,K_i\) are analytic through the edge. In these coordinates write the two ordinary roots as \(y=d_i(t)\). The equations
\[
                         Z_i(t,d_i(t))=0                              \tag{7}
\]
hold on the open side. Put \(P_i=Z_{i,y}(t,d_i(t))\ne0\).

We record an implicit argument used several times. Treat \(f(t),d_L(t),d_R(t)\) as four scalar current unknowns; the integral terms depending on the past function \(f\) in (6) are varied separately. Equations analytic in the current unknowns and in finitely many such integral terms, also with differentiated analytic kernels, force extension of the unknowns if the current Jacobian has rank four at a boundary point. Indeed rebase at that point and absorb the fixed initial integral into the analytic terms, preserving the current Jacobian (include the dependence on the current \(y\) in the Jacobian). Select four equations. On a small full disk solve by iteration subtracting the inverse fixed center Jacobian times the residual from the four functions, starting at the constant center values. In a sufficiently small sup norm ball the current derivative of this iteration has norm below \(1/3\) by continuity, and the additional integral dependence on \(f\) has norm \(O(r)\) by integration on segments of length at most the radius \(r\). All analytic functions and first derivatives needed are bounded on smaller neighborhoods. The residual on the initial constant vector tends uniformly to zero. This gives a holomorphic solution through the edge. Agreement with the actual solution follows on a small inward normal segment, using the same sup norm uniqueness on that segment, and then by holomorphic identity. Full rank is therefore impossible by naturality. Similarly neither \(d_i\) alone can extend analytically at any such point, since (6), (7) with that \(d_i\) prescribed give a second-kind Volterra equation for \(f\) with analytic coefficients.

The current linearization of (7) is
\[
                          \delta f+P_i\,\delta d_i=0 .
\]
It has rank four for independent \(P_L,P_R\), so they are proportional on the boundary. This proves the stated proportionality since multiplying by the square root at a zero only scales the derivative. The proportionality holds as an identity on the open side too by boundary uniqueness for the determinant. We use here the elementary fact that a holomorphic function continuous to a smooth boundary arc and zero there vanishes on the adjacent side, by zero extension and Morera's theorem (or by the distributional Cauchy-Riemann equation with zero jump).

Choose a common affine projective coordinate \(\pi\) on the two nonzero vectors, thus a ratio of components. Write \(P_L=h_* P_R\) with \(h_*\ne0\). Augment (7) by the identity \(\pi(P_L)=\pi(P_R)\). Its current differential must vanish on the kernel of the previous linearization; otherwise the combined equations have full rank. Since \(P_i\) has no current \(f\)-term by (6), we obtain, first on the boundary then on the open side,
\[
      p_L=h_*p_R,\qquad
      p_i=d\pi_{P_i}(Z_{i,yy}(t,d_i)).
\]
But differentiating the projective equality along the parameter gives \(p_L d_L'=p_R d_R'\), by \(Z_{i,ty}=x_i' V Z_i=0\) at the roots. The common projective ratio cannot be constant on a subarc. Otherwise it is constant on the open side and a nonzero scalar combination has zero Cauchy data on a noncharacteristic complex arc of zeros. Such an arc exists since \(d_i\) is nonconstant. Analytic Cauchy uniqueness would violate the assumed independence of the field entries. Thus \(p_R\) is not identically zero, and
\[
                   d_R'=h_* d_L',\qquad P_L d_L'=P_R d_R'.
\]
Differentiate (7) to get \(Z_{L,t}(t,d_L)=Z_{R,t}(t,d_R)\) with partial derivatives at fixed \(y\). By (6) the \(f'\) terms cancel, leaving an equation of the permitted implicit type with current \(f\) coefficient
\[
               S(t,d_L,d_R)=K_L(t,t,d_L)-K_R(t,t,d_R).
\]
The current derivatives of this new equation in the \(d_i\) are zero by the mixed equation at the roots. Therefore \(S=0\), since otherwise the new equations and (7) have full rank. Again this holds throughout the boundary interval and hence on the open side.

We can also append \(S(t,d_L,d_R)=0\) itself. Rank deficiency requires
\[
                    S_{y_L}+h_* S_{y_R}=0 .
\]
Taking the total derivative and using \(d_R'=h_* d_L'\) yields \(S_t(t,d_L,d_R)=0\) with both last arguments held fixed. The factor \(S_{y_R}=-x_R' V(x_R,d_R)\) is nonzero on some smaller boundary arc: otherwise continuity and the explicit formula for \(V\) give \(d_R=-x_R\pm i/k\) there with locally fixed sign, implying the forbidden analytic extension by boundary uniqueness.

Thus locally \(S(t,y_L,y_R)=0\) is \(y_R=\rho(t,y_L)\) with \(\rho\) analytic through the boundary. The analytic function \(\partial_t\rho\) vanishes at \((t,d_L(t))\). It must vanish identically. Indeed for a nonidentically zero analytic function with such vanishing, choose the least positive order of a \(y_L\)-derivative not identically zero along the boundary graph, in a small polydisk. Some derivative exists by one-variable identity in \(t\) and Taylor expansion in the other variable. The preceding derivative then vanishes along the graph and has a simple root at some boundary point. Holomorphic implicit solution and boundary uniqueness extend \(d_L\), impossible. Therefore \(\rho=\rho(y)\) and \(\rho'(d_L)=h_*\).

Using (6) and differentiating the identity \(S(t,y,\rho(y))=0\) gives, with \(x=x_L(t)\) and \(x_R(t)=\varphi(x)\),
\[
                V(x,y)=\varphi'(x)\rho'(y)V(\varphi(x),\rho(y)) .      \tag{8}
\]
The expression \(\partial_x\partial_y\log V\,/V\) is invariant under (8), by direct differentiation away from zeros. As a function of \(s=x+y\) it is a nonconstant rational function: it tends to zero at infinity and to \(-8\) at zero. Differentiate the resulting equality at generic points by \(\partial_x-\partial_y\). It gives \(\varphi'(x)=\rho'(y)\), hence a common nonzero constant \(c\). Substitution in (8), comparing the constant at infinity and the unique double pole, gives
\[
                \varphi(x)=c x+C,\qquad \rho(y)=c y-C,\qquad c=\pm1 .
\]
On this neighborhood \(Z_R(t,\rho(y))=Z_L(t,y)\). Indeed they solve the same mixed equation by (8), vanish on the same graph, and their \(y\)-derivatives there agree by \(P_L=h_*P_R\). Analytic Cauchy uniqueness at a point with \(d_L'\ne0\) gives the identity. The affine relation for the vertex coordinates extends throughout the original connected germ by analytic identity, and the relation for the ordinary roots by one-sided identity. This proves the strengthened endpoint assertion.

### 5. Physical implication

In the physical application of Appendix A the two copies are \(E,\bar E=-E\), with \(E\) the exterior of the signed meridian disk. The kernel continuation in that appendix supplies all the determinations and the chart regularity, including both signs at the regular corners. The change of sign of the cosine potential changes the pair to twice the entire part minus the original pair. The mixed equation follows by multiplying
\(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) by \(\sqrt r\) and using \(a=r+iz,b=r-iz\). Independence follows by continuation back to the physical real end, where the two opposite unit planes cannot satisfy a constant linear relation modulo an \(O(1/|x|)\) remainder. The two signs are connected by continuation around one meridian disk. Naturality follows by the last argument of Appendix A; an extension even at a pole of a trace with interior neighbor would also give such an extension at nearby nonpoles. The same arguments apply after interchanging \(a,b\).

Suppose ordinary endpoints have been obtained as in Section 4. The affine first-coordinate map must carry the entire left vertex exterior onto the right vertex exterior. Indeed compare the two weighted germs in Section 4 with the neighbor fixed in a small open disk near the ordinary root. In the first plane the two domains are the source exterior and the inverse image of the target exterior. They overlap near the germ. If unequal, there is a path from the overlap to a point outside the closure of one in the other open domain, by regularity of the disks and connectivity. The path can avoid the single point where the sum vanishes, the same obstruction on both sides by the affine relation. At the first exit from the smaller common region, one germ continues through the other boundary. More precisely the path until first contact is in the common open set, and the continuing germ agrees with the chosen trace determination in a connected half-neighborhood of the exit point by continuation along the path. This contradicts naturality. Thus the two domains agree in the comparison coordinate. The other coordinate domains agree as well since they are the negatives of the first domains on both sides and \(\rho(y)=-\varphi(-y)\).

The affine image of the centroid of the bounded disk must be the corresponding centroid. Each is purely imaginary by signed symmetry, so \(C\) is purely imaginary. After restoring the original coordinate order the affine change sends the signed real meridian to itself with
\[
                  r'=c r,\qquad z'=(-1)^m c z+z_0,\quad z_0\in\mathbb R ,
\]
where \(m\) is the number of edges. Both products now agree under this transformation; one may continue the weighted identity to real infinity along matched paths off the zero-sum locus. Such paths exist since deleting a complex hyperplane from the connected product leaves it path connected. On the unweighted pair the two sides differ by a constant multiplier with square \(c\), including the possible choices of signs. At the real end either determination of the first field is its prescribed plane plus \(O(1/|x|)\), since the other determination is twice the entire part minus the first, with the spherical Fourier term decaying there. Taking \(|r|\) large at arbitrary fixed real \(z\) therefore forces \((-1)^m c=1\). For even \(m\) this gives \(c=1\) and \(C=0\) by preservation of the bounded disk. For odd \(m\) it gives \(c=-1\), so again \(C=0\) since the two exteriors are negatives. But then \(z'=z\) and the multiplier must equal one, incompatible with its square \(-1\). This excludes odd paths. In the even case both roots coincide in the common coordinates. They cannot occupy opposite sheets by the common-curve exclusion at the end of the growth argument in Appendix A. This proves the physical conclusion.

### Appendix A. Physical setting, determinations and natural boundary


For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0\) and \(d\in S^2\). Choose coordinates with \(d=e_3\), writing \(r\) for signed meridian radius and \(z\) for axial height. Consider one attainable full complex column whose end total is invariant under rotations about the \(z\)-axis. Suppose its total has a single real Helmholtz continuation \(U\) to the exterior of a smooth rotational core \(C\), smooth up to the core from outside. The core has the topology and regularity assumptions of an original solid, meets the axis, and no real analytic Helmholtz germ through any point of its boundary agrees with this continued total nearby on the exterior side. No Dirichlet condition is required on the core.

Let \(K\) be its closed disk section in the signed meridian \(\alpha=r+iz\), \(E=\mathbb C\setminus K\). Using independent \(\alpha,\beta=r-iz\), take the two-component analytic continuation of \((U,\bar U)\) from the physical diagonal on the two-sheeted cover of \(E\times\bar E\) specified below. Here a bar on a plane set means complex conjugation.

#### A1. The physical geometry

Any realizer has zero angular derivative on its whole fluid by continuation from the end. At a wall point where the rotational generator were transverse, the Cauchy data on a patch would vanish, impossible by zero extension across the patch and unique continuation. Hence the generator is tangent everywhere, its flow preserves the wall and the material is rotational. Every realizer contains \(C\). Otherwise regular openness gives a point of \(C\) outside the closed realizer, and a path from there to infinity in that realizer's fluid. The last contact with the closed core gives a continuation through the core wall: the realizer field agrees with the core continuation on the exterior side there by continuation along the tail and local connectedness of the exterior half-chart. This contradicts the hypothesis. Thus for every realizer the given continuation is the total on its whole fluid, including the one-sided limits. In particular the signed wall oval is a zero wherever off the core. At core contacts the continued total has zero boundary value by approach from the actual fluid.

The signed sections for \(C\) and all realizers are smooth closed Jordan disks. In fact the quotient wall by rotations is a connected compact one-manifold, with boundary at the poles by the invariant horizontal tangent plane and smooth local graph there. Since the material meets the axis there are poles and the quotient is an interval. Its positive arc and its signed reflection give the smooth Jordan curve. In particular \(-\bar K=K\). Set \(R=\max_K|\Re\alpha|\).

#### A2. The continuation used and its growth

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


Two facts about simultaneous zeros are needed. First no one-dimensional component is vertical or horizontal. A fixed coordinate would give an identity in the other, contradicted by continuation along that plane to the large positive ray, where the growing plane dominates as just proved. For an interior fixed coordinate the possible missing point from the squared-radius division is bypassed, or use directly the regular complex axis. Secondly, a common curve cannot be present on both signs above the same base curve. Otherwise the entire part \(\mathcal P\) would vanish on this curve. The entire part is the pair of opposite planes plus spherical Fourier integrals of smooth densities by the spherical integral for \(\sin(k|x|)/|x|\). Its common zero set projects properly and with finite fibers onto its image in the complex \(r\)-plane. For bounded imaginary part of \(r\), if \(|\Im z|\to\infty\), divide the component with the growing plane by its modulus. Its integral tends to zero uniformly in real parts by dominated convergence, since only one angular point has full growth rate. With bounded imaginary parts both integrals decay uniformly at real infinity by spherical Fourier decay for smooth densities, uniform on the compact set of weights from bounded imaginary translations. The plane moduli stay bounded below. Thus the common zeros over bounded imaginary parts of \(r\) are bounded in both variables; the fibers are discrete by the growing-plane argument. Any complex curve of zeros would project onto the entire \(r\)-plane by properness and openness on curve branches, contrary to the bound for real \(r\).


#### A3. Corner regularity and naturality of the traces

We first strengthen the smooth edge estimates in Section A2. At two simultaneous boundary coordinates with \(\alpha+\beta\ne0\), the same normal paths in succession give smooth one-sided jets, whether or not \(\beta=\bar\alpha\). 

Suppose the pair at a fixed interior second coordinate extends through a first boundary point. Choose a nearby nonpolar point \(a\) of that boundary arc where it also extends. Transport this fact along any fixed second-coordinate path in the open fluid to a point \(\beta_1\) close to \(\bar a\), avoiding \(-a\). For a short step with starting value at \(b_*\), choose a fixed \(\alpha_1\) close to \(a\) on the fluid side, and solve
\[
 Z(\alpha,b)=Z(\alpha,b_*)+Z(\alpha_1,b)-Z(\alpha_1,b_*)
            +\int_{\alpha_1}^\alpha\int_{b_*}^b V(s,t)Z(s,t)\,dt\,ds .
\]
Take a small first disk through \(a\) containing \(\alpha_1\), and a second disk about the step. The first trace is extended, the second available from the open fluid. The bounded integral is a contraction after shrinking the first disk, and uniqueness on the overlap follows from the same Goursat equation as germs at the base point. Finitely many steps along a compact path suffice, choosing the first base anew. Near the real corner choose the physical determination, allowed since the alternative differs by sign and a holomorphic correction. By the same argument one may extend in the first coordinate on a disk about \(a\) for all second coordinates in the nearby open exterior half-chart: take the second domain a small smooth-sided half-neighborhood containing \(\beta_1\), using uniformly bounded integration paths there and a base first coordinate in the fluid. The second trace is bounded to its edge by Section A2 and \(\alpha+\beta\) stays nonzero. By reflection and interchange one now has both extended traces for a crossing of interior base points arbitrarily near \((a,\bar a)\). The same integral equation on full small disks gives a joint extension. Restriction to the real diagonal contradicts the stipulated noncontinuability. 
