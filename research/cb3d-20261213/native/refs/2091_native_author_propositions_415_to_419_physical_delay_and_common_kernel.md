# Proposition 415. The measured analytic continuation of the axial delay can miss the physical stop

## statement

For the prescribed plane take one sufficiently small genuine hard ball of radius \(a\) at the origin. For some arbitrarily small complex \(c\ne0\), use \(p+cU\) and its lifted phase \(\phi\) in the fluid, with the zero-extended \(U\) for the record in material. Set
\[
   L(b)=\int_{\mathbb R}\frac{(\phi_t-k)^2}{k\phi_t}\,dt,\qquad x=b+td .
\]
For \(|b|>a\) this is given by the free exterior of the measured wave. Near any one tangent base \(b_0=a n,\ n\perp d\) its outside germ has a real analytic continuation \(L_*\) to both sides. Along \(b=(a-\eta)n,\ \eta>0\) small,
\[
                    L_*(b)-L(b)=C\eta^{3/2}+O(\eta^2),\qquad C>0 .
\]
Thus even the actual pure plane and the whole exterior analytic germ do not justify equating analytic continuation of this integral with its physically stopped version.

## proof

The total on the ball has an analytic free continuation through an annular neighborhood of the sphere. Its radial derivative \(q\) at \(a n\) is nonzero for all sufficiently small \(ka\). Here are elementary checks. The spherical series for the total has degree \(l\) term
\[
 (2l+1)i^l P_l(\widehat x\cdot d)
       \big[j_l(kr)-j_l(ka)h_l^{(1)}(kr)/h_l^{(1)}(ka)\big].
\]
This is separation of variables with the plane coefficients and the outgoing radial solution, as in Proposition 107. For a complex neighborhood of the wall the scattered terms converge normally. Indeed \(j_l(z)=O(|z|^l/(2l+1)!!)\) at fixed bounded \(z\) by the regular power series. On compact annuli \(h_l^{(1)}(z)\) is asymptotic uniformly as \(l\to\infty\) to \(-i(2l-1)!!/z^{l+1}\). To see this use the finite formula
\[
 h_l^{(1)}(z)=(-i)^{l+1} e^{iz}z^{-1}
   \sum_{m=0}^l\frac{i^m(l+m)!}{m!(l-m)!(2z)^m}.
\]
After dividing the sum by its \(m=l\) term, the \(m=l-j\) term is bounded by \((2|z|)^j/j!\) and tends to \((-iz)^j/j!\). The normalized sum tends to \(e^{-iz}\), proving the estimate. Legendre polynomials grow at most geometrically on fixed bounded arguments by their recurrence. The same finite formula gives \(|h_l^{(1)}(ka)|\ge (2l-1)!!/(2(ka)^{l+1})\) for all \(l\) if \(ka\) is sufficiently small, by bounding the tail by \(e^{2ka}-1\). By the radial Wronskian the pressure coefficients are \(-ik(2l+1)i^l/((ka)^2h_l^{(1)}(ka))\). The degree zero term is \(e^{-ika}/a\) and the higher terms sum to \(O(k)\) on the real sphere. This proves the assertions.

Use that continuation on the short chords through the ball near \(b_0\). Take \(c\) sufficiently small so \(\phi_t>k/2\) on the entire resulting family of lines, and \(\Im(c q)\ne0\) at \(b_0\). The uncut integral \(L_*\) is real analytic in the base. On a bounded interval this follows by the analytic integrand on a uniform complex neighborhood, complexifying conjugates by reflection. On either distant end the convergent expansions of Proposition 410 and the same expansions of the reflected germs give \(\phi_t-k=O(1/|t|)\) uniformly for the complex base there, so the integrals converge normally. In material the true zero extension gives \(\phi_t=k\) almost everywhere. Thus precisely the uncut integral over the interior chord has been lost.

On that chord \(|t|\le T=(2a\eta-\eta^2)^{1/2}\). The analytically continued total equals \((r-a)(q+O(\sqrt\eta))\) with smooth factor, and
\[
            \phi_t-k=(\Im(c q)/a)t+O(\eta)
\]
uniformly, by differentiating the logarithm and using \(r_t=t/r\). The omitted integral is \(2(\Im(cq))^2 T^3/(3k^2 a^2)+O(\eta^2)\). This proves the formula. This is a one-obstacle test, with no second legal hard wall.

# Proposition 416. A simultaneous kernel on the actual omitted regions and a finite-index alternative

## statement

For a distinct matched pair let \(W\) be any nonempty component as in Proposition 414 on either side. On \(H^1(W)\) define, linear in the first variable,
\[
 Q(v,h)=\int_W(\nabla v\cdot\nabla\bar h-k^2v\bar h),\qquad
 G_e(v,h)=\int_W\partial_e(v\bar h)
              =\int_{\partial W}(e\cdot n_W)v\bar h.
\]
For the true outgoing \(s=U-p\),
\[
           Q(s,h)=ik G_d(s,h)\quad
                   \text{for every Helmholtz } h\in H^1(W).
                                                                    \tag{416.1}
\]
In particular \(Q(s,s)=G_e(s,s)=0\) for **all** real \(e\), the latter even without the Helmholtz test. For \(h\) smooth and homogeneous on this region,
\[
                G_d(s,h)=-\int_{\partial W}(d\cdot n_W)p\bar h.
                                                                    \tag{416.2}
\]
In (416.1) the tests can include either radiation sign or neither one.

Take any finite collection of the actual regions with arbitrary positive weights. Use the resulting sum forms on any closed complex subspace \(\mathcal X\) of the direct sum of their \(H^1\) spaces consisting of Helmholtz fields and containing the restrictions of the actual scattered pair. In particular one may take the closure of the restrictions of smooth outgoing pairs agreeing on the unbounded joint exterior. Let \(r\) be the nonpositive index of \(Q\) on \(\mathcal X\) (maximum dimension on which \(Q\le0\)). Then \(r\) is finite and positive. With \(k\) fixed, consider on \(\mathcal X\) the kernels of
\[
                        Q-itG_d,\qquad \Re t>0 .
\]
Their entire linear span is totally isotropic for both forms, of dimension at most \(r\). Either the sum of the dimensions of nonzero kernels over all these parameters is at most \(r\), or there is a nonzero polynomial solution in \(t\) of degree at most \(r-1\), valid for **all** \(t\). Its constant coefficient can be taken nonzero and belongs to the radical of \(Q\), and its leading coefficient belongs to that of \(G_d\). In particular an invertible \(Q\) leaves only the finite alternative. At the actual \(t=k\), if (416.2) on the scattered pair is nonzero as a functional of the tests in \(\mathcal X\) after summation, then \(Q\) has a strictly negative direction.

## proof

The comparison solution \(w=U|_W\) belongs to \(H^1_0(W)\). Consequently \(Q(w,h)=0\) by the weak equation for \(h\), and \(G_d(w,h)=0\). Integration by parts on the plane gives \(Q(p,h)=ikG_d(p,h)\). Subtracting proves (416.1) and the trace formula. Since \(s=-p\) on the whole boundary, the last equality in the definition gives \(G_e(s,s)=\int_{\partial W}e\cdot n_W=0\). The required piecewise smooth boundaries, including at exposed seams, were specified in Proposition 414. This calculation strengthens the repeated-level quadratic identity of Proposition 34 by retaining the whole opposite-gradient test. In fact
\[
            Q(v,h)-ikG_d(v,h)=\int_W
                   (\nabla-ikd)v\cdot\overline{(\nabla+ikd)h}.
\]

The embedding into the finite sum of \(L^2\) spaces is compact by bounded Lipschitz charts and the compact Sobolev embedding. Thus in the \(H^1\) inner product with the same weights the first form is the identity minus a compact self-adjoint operator. It is nonpositive on the line of the actual scattered pair, nonzero by analytic continuation in its own exterior. This proves finiteness and positivity of \(r\). If the cross term against this line does not vanish, adding a small test with the appropriate phase to the line makes \(Q\) negative.

For vectors from parameters \(t,t'\) the cross pairings satisfy \(itG_d=-i\bar t' G_d\), so both pairings vanish. Restrict the first argument of the pencil to their finite-dimensional span of dimension \(l\le r\) and retain the full tests. Its range as linear functionals is contained in a space of dimension at most \(2l\), so it is an affine rectangular matrix after fixed basis choices. If some full column minor is nonzero as a polynomial, its degree is at most \(l\); each parameter where the kernel has dimension \(j\) contributes a zero of order at least \(j\) by taking \(j\) adapted constant columns there. Otherwise choose a nonzero minor of maximal generic rank \(m<l\), take its \(m\) columns and one further column, and use the signed minors on those rows to obtain a nonzero polynomial kernel vector of degree at most \(m\). It kills every row by maximal rank. For \(m=0\) take a constant column vector. Divide out any initial power of \(t\) and compare first and last coefficients to obtain the stated radicals. No absence of a singular matrix pencil is assumed.

# Proposition 417. One common outgoing perturbation strictly decreases the energy in every crossing region

## statement

Suppose a distinct original match has an exposed transverse crossing. Use **all** nonempty components \(W\) of \(G_A\setminus\bar E\) and \(G_B\setminus\bar E\), with their own physical field restrictions \(s_W\) and the forms of Proposition 416. There are finitely many. For any such pair there are outgoing fields \(H_\epsilon\) common to both complete open exteriors, smooth up to both walls, consisting only of dipoles with poles strictly inside \(A\cap B\), such that
\[
    F_{H_\epsilon}\longrightarrow0
       \ \text{in }C^\infty(S^2),\qquad
    \lim_{\epsilon\downarrow0} Q_W(s_W,H_\epsilon)=-m_W
                              \quad\text{with }m_W\ge1             \tag{417.1}
\]
simultaneously. The convergence of FF4 holds even on compact subsets of the complex quadric, with derivatives. For small enough \(\epsilon\), a single positive step \(\tau_\epsilon\) gives
\[
                Q_W(s_W+\tau_\epsilon H_\epsilon,
                    s_W+\tau_\epsilon H_\epsilon)<0
                            \qquad\text{in every }W .              \tag{417.2}
\]
Consequently the strictly negative alternative in Proposition 416 holds on the common outgoing space for every positive choice of weights and every nonempty subcollection. In particular there is no need to use independent outgoing tests on the two sides to produce this index.

## proof

We use the crossing conclusions of reference 27 (fact e069ec44db95bf21). For equal prescribed-plane columns on distinct original intersecting exposed walls the exposed intersection consists of finitely many smooth circles, the contact is transverse, and local defining coordinates may be chosen with the two own exteriors given by \(a>0,\ b>0\), respectively. The entire local quadrant \(a,b>0\) is in \(E\). Each circle has on the \(A\) side a connected incident wedge \(a>0,b<0\), and on the \(B\) side the opposite wedge. Local wedges continue along the circle by overlapping boxes. Each component \(W\) meets such a wedge. Indeed follow a path in its own exterior to the remote fluid. A first encounter with \(\bar E\) is on a smooth exposed face of the opposite wall in the own exterior. On that wall the connected open exposed patch cut out by the own exterior propagates with the same local \(W\), since the liquid side stays in \(E\) by local connectivity. Its relative frontier is on the exposed intersection. This frontier is nonempty since the opposite wall is connected and has an exposed crossing. Hence one of the wedges is incident to \(W\). This proves the finite covering assertion, treating the two sides separately.

Choose one point \(o\) on each circle with \(d\) not parallel to the tangent there, for example at a height maximum along \(d\). Denote the outward material normals there by \(n_A,n_B\), and write \(\beta=n_A\cdot n_B,\ \gamma=(1-\beta^2)^{1/2}\). Set
\[
        C_o=\frac{(d\cdot n_A)(n_B-\beta n_A)
                     +(d\cdot n_B)(n_A-\beta n_B)}{2\pi\gamma}.
\]
This is nonzero since the two numerator directions are independent and at least one coefficient is nonzero. Take the pole \(y=o-\epsilon(n_A+n_B)\) in both materials, a distance at least \(c_o\epsilon\) from both walls for small \(\epsilon\) by transversality. For a fixed real vector \(v\) let
\[
               h_{o,\epsilon}(x)=\partial_{y,v}
                  \frac{e^{ik|x-y|}}{4\pi |x-y|}.
\]
For each incident \(W\),
\[
       \int_{\partial W}(d\cdot n_W)p\,\overline{h_{o,\epsilon}}\,dS
          =p(o)(v\cdot C_o)\log(1/\epsilon)+O(1).                 \tag{417.3}
\]
All nonincident regions contribute only bounded terms.

To verify (417.3) use the two half-plane tangent faces at the chosen point. On an annulus \(M\epsilon<r=|x-o|<r_0\) the leading differentiated kernel is \(v\cdot(x-o)/(4\pi r^3)\), the pole displacement error is \(O(\epsilon/r^3)\), and curvature and smooth-factor errors in the integrand relative to its tangent-plane expression are \(O(1/r)\) using smooth coordinates straightening the edge with identity first derivative. These errors have bounded surface integrals. The inner disk costs \(O(1)\) by the pole clearance. On a half-plane the integral of the radial unit vector over the semicircle is twice the unit vector \(\eta\) perpendicular to the edge pointing into that face. On the wedge \(a>0,b<0\), the two pairs \((n_W,\eta)\) are
\[
 \left(-n_A,-\frac{n_B-\beta n_A}{\gamma}\right),\qquad
 \left(n_B,\frac{n_A-\beta n_B}{\gamma}\right).
\]
On the other wedge both entries of each pair reverse, so the logarithmic coefficients have exactly the **same** sign. The part away from the point is bounded. This proves (417.3) with no omission of any hidden chamber.

Take \(v=C_o/|C_o|^2\) in each term and put
\[
          H_\epsilon=\sum_o
                 \frac{i p(o)}{k\log(1/\epsilon)}h_{o,\epsilon}.
\]
Equations (416.1)–(416.2) give (417.1) with \(m_W\) the number of incident chosen circles. Indeed the scalar in the second entry is conjugated and \((-i)(-i)=-1\). The unscaled FF4 of each dipole is \(-ik(\theta\cdot v)e^{-ik\theta\cdot y}\), uniformly bounded with all derivatives on each indicated compact set. This proves the angular assertions. Since each original quadratic energy is zero, for each sufficiently small fixed \(\epsilon\) the linear terms in the common positive real step are strictly negative. There are just finitely many quadratic terms, so one step works for all. These tests are mathematical fields on the two own exteriors. Their added Dirichlet traces are generally nonzero.

# Proposition 418. The possible radical on a nested pair has an interior volume constraint

## statement

Suppose \(\bar A\subset B\) in a strict match, \(W=B\setminus\bar A\), and use \(s=s_A\). If \(Q\) of Proposition 416 is nonnegative on the restrictions of outgoing fields in the exterior of \(A\) smooth up to the wall, then
\[
 Y(y)=\int_{\partial W}\frac{e^{-ik|x-y|}}{4\pi|x-y|}
                (d\cdot n_W(x))p(x)\,dS_x
             =0\qquad (y\in A).
\]
Equivalently the incoming volume potential
\[
          Z(y)=\int_W \frac{e^{-ik|x-y|}}{4\pi|x-y|}p(x)\,dx
\]
satisfies \(\partial_d Z=ik Z\) in \(A\). Thus \(Z/p\) is locally a transverse harmonic function there. The additional constraint is necessary and sufficient for \(s\) to belong to the radical of \(Q\) on that outgoing space, given an actual match. The incoming field \(Y\) is never zero on the unbounded exterior. In particular if the inner wall has any open patch tangent to \(d\) throughout, strict negativity of \(Q\) on some outgoing restriction is necessary.

## proof

If the form is nonnegative, its zero vector in quadratic value \(s\) is orthogonal in the form to the whole space. By (416.1) this kills (416.2), and using point-source tests in \(A\) gives \(Y=0\) there. Conversely for any outgoing test \(h\) smooth up to the wall, represent \(\bar h\) by incoming single and double layers on \(\partial A\) in its exterior by Green's formula. To avoid any boundary interchange, apply Green's formula instead to \(Y,\bar h\) on \(W\) and on the exterior of \(B\). The incoming Wronskian at infinity is zero, and the value of \(Y\) is continuous. Its normal derivative has the single-layer jump of minus the given density from the \(W\) side to the other side with direction \(n_W\), since \((\Delta+k^2)Y=-(d\cdot n_W)p\,dS_{\partial W}\). As \(Y\) and its inner derivative are zero in \(A\), the only surviving term is \(\int_{\partial W}(d\cdot n_W)p\bar h\), necessarily zero. This proves sufficiency for the radical.

For \(y\in A\) ordinary divergence in \(x\) gives \(Y=(ik-\partial_{y,d})Z\). Since \(Z\) solves Helmholtz there, the stated local harmonic description follows. Outside \(B\) the incoming coefficient in observation direction \(\theta\) equals
\[
                 ik(1+\theta\cdot d)\int_W e^{ik(\theta+d)\cdot x}\,dx .
\]
It is nonzero in a punctured neighborhood of \(-d\) by positive volume. Hence \(Y\) cannot vanish on any open part of \(W\) when it vanishes in \(A\): vanishing in \(W\) gives zero trace on \(\partial B\) and incoming exterior uniqueness. Here \(W\) is connected, since the connected inner boundary has a connected exterior collar in \(B\) and every component reaches it by a path inside \(B\) towards \(A\). On a patch with \(d\cdot n_W=0\) the layer has no source and zero in \(A\) would propagate into \(W\). This proves the last assertion. In general the harmonic function in \(A\) is not known to vanish.

# Proposition 419. The common negative index can be arbitrarily large in arbitrarily small true housings

## statement

Fix the prescribed \(k,d\), any integer \(N\ge1\), and any positive housing radius. There are pairs of genuine smooth original bodies in that housing, of either of the following types.

* One is strictly enclosed by the other.
* They meet transversely along a single circle with constant angle \(\pi/m\), \(m\ge2\) an integer, and both have exposed caps.

In both types there is an \(N\)-dimensional space of single outgoing fields in the two complete exteriors, with poles strictly inside their common material, strictly negative for the forms \(Q_W\) on **all** the nonempty omitted regions simultaneously. In both cases the original plane columns are different.

## proof

Choose a sphere of radius \(a\) so small that \(2a\) fits in the housing and \(4ka<\pi\). Select \(N\) distinct points of the sphere in each of two open hemispheres. Obtain \(N\) outgoing fields \(h_j\), smooth outside the ball of radius \(a/2\), with the following jets on both lists:
\[
            h_j(x_i^\pm)=\delta_{ij},\qquad \nabla h_j(x_i^\pm)=0 .
\]
Indeed outgoing monopoles with arbitrary pole in the smaller ball span all these complex values and gradients. A complex linear functional annihilating their jets would give a sum of monopoles and dipoles at the selected points vanishing as a function of the pole on a ball. Continuation in the connected complement of the finite point set and examination of the order-two and order-one singularities at each point force all coefficients to be zero. Finite linear combinations suffice.

Write \(h_\zeta=\sum\zeta_j h_j\), \(e_\zeta=|\nabla h_\zeta|^2-k^2|h_\zeta|^2\). At the centers of either list the sum of these densities is \(-k^2|\zeta|^2\). Choose disjoint small angular disks and a small symmetric radial band about \(a\) so that any choice of one point per center in the corresponding product neighborhoods of a list has sum at most \(-k^2|\zeta|^2/2\). This uses uniform continuity on the unit coefficient sphere. Use identical smooth nonnegative radial-height bumps of small positive height in rotated copies of these disks, all supported away from the equator. Integrating over congruent radial intervals at the bumps, with common radial Jacobian, gives a strictly negative bound \(-c|\zeta|^2\) on each list's union of layers. This works for intervals from the sphere out to the bumped graph, or from the inward to the outward graph.

For nesting take the sphere as the inner wall, use the positive list's outward bumps on the outer wall, and add a small strictly positive constant displacement to its entire radial graph. The strict estimate persists by uniform bounds and convergence in volume. For crossing take signed bumps \(f\), positive on one list and negative on the other, and use radii
\[
        a\pm(f(\omega)+\epsilon\,\omega\cdot e)
\]
where \(e\) is the pole of the positive hemisphere. Choose \(\epsilon=a\tan(\pi/(2m))\) for a sufficiently large integer \(m\). Then equality of radii occurs exactly on the equator and the two unit normals there have angle \(2\arctan(\epsilon/a)\). The two omitted regions are the radial gaps over the open hemispheres. Each is connected and preserves its strict negative bound by the same convergence. All radial graphs are positive, stay between radii \(a/2\) and \(2a\), and bound star-shaped materials with complete smooth connected walls and connected own exteriors. The union's exterior is the radial exterior of the maximum and has no hidden component.

If the prescribed columns agreed, a nonempty omitted region would have the genuine nonzero Dirichlet mode from the corresponding own field. Extend that mode by zero to the ball of radius \(2a\). One-dimensional Dirichlet Poincaré on lines in a slab of width \(4a\) gives energy at least \((\pi/(4a))^2\) times mass, strictly exceeding \(k^2\) times mass. This excludes the match. Thus even high simultaneous negative index does not by itself test the required kernel in (416.1).
