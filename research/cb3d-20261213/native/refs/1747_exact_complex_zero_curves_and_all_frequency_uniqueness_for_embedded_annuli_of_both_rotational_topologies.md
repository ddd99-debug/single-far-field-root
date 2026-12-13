# Exact complex zero curves for embedded meridian annuli with a natural inner edge

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and either unit axial plane. Take \(z\) along its direction and \(r\) the signed radius in a meridian. Identify the signed plane with \(\alpha=r+iz\). Consider the following geometric class of references \(H\). Let \(0<q<1\). On \(q\le |w|\le q^{-1}\) let \(f\) be an orientation-preserving embedding, holomorphic for \(q<|w|<q^{-1}+\epsilon\), regular and smooth up to the inner circle, with no holomorphic continuation across any open arc of that circle. Require the image circles oriented by increasing argument to be counterclockwise. Use either of the following constructions.

* The annulus is in the right half-plane. Rotate the filled unit-parameter Jordan section, bounded by \(f(|w|=1)\), to form the toroidal reference.
* The embedding satisfies \(f(-\bar w)=-\overline{f(w)}\), with right half-annulus mapped into the right half-plane. Rotate the right half of the analogous filled section, including the interior axis interval. This gives the axis-touching reference.

Use interiors for materials. Write \(K\) for the closed signed section at the inner circle, filled in and including also its negative-radius reflection in the toroidal case. Its rotation is the closed core. The references and core boundaries are smooth at the poles by evenness in signed radius and transversality to the axis. The construction gives smooth embedded connected walls, connected materials and connected own exteriors by the Jordan curves and rotation. The references have analytic walls.

Then the original single far field determines \(H\) against **all original competitors**, for every such embedding and every \(k>0\). Moreover the measured total has a single real continuation throughout the exterior of the closed core, smooth up to the core, with no real Helmholtz continuation through any core boundary point. In the complex meridian product, let
\[
 E=\mathbb C\setminus K,\qquad
 \Omega=\{(\alpha,\beta)\in E\times\bar E:\alpha+\beta\ne0\},
 \qquad \beta=r-iz ,
\]
where the bar on a plane set means conjugation. Continue the total and its conjugate together from the real fluid to the universal cover of \(\Omega\). The projection of the union of their common complex zero curves there is **exactly the part in \(\Omega\) of**
\[
     \mathcal A_f=\{(f(w),f^\#(1/w)):q<|w|<1/q\},\qquad
                        f^\#(w)=\overline{f(\bar w)},                 \tag{A}
\]
with the corresponding reflected annulus included in the toroidal case (use the chart \(f_-(w)=-f^\#(w)\)). No assertion is made that every lift of these curves is a zero. On the physical exterior of the core off the axis, every real zero arc in a meridian is part of the stated reference wall. This theorem has no assumption about simultaneous accumulation on both characteristic boundaries. The embedding and natural edge hypotheses are additional geometric assumptions on the reference, not known for general original obstacles.

## Proof

We use the orientation-preserving reflected chart \(f_-(w)=-f^\#(w)\), whose unit-circle image is the signed reflection of the positive wall. Its parametrization of (A) gives \((-f^\#(w),-f(1/w))\). In the axis-touching case this signed symmetry already preserves (A). The only omitted points in (A) over the complex axis are as follows. For the torus the two real parts have the same strict sign, and in the symmetric case \(\alpha+\beta=f(w)-f(-1/w)\); equality would require \(w=\pm i\). **In the symmetric case remove just these two points** whenever working over \(\Omega\); the conclusion about the projection is understood intersected with \(\Omega\). Removing them leaves the annulus connected.

### I. Real continuation off the axis

Rotational invariance of the actual total follows by uniqueness. The real analytic Dirichlet wall gives an analytic collar across it by elliptic analytic boundary regularity, also at its poles. We first extend into the collar prescribed by \(f\) away from the axis. We detail the continuation since the required full depth and smoothness up to the inner edge do not follow from a small physical collar alone.

Fix \(\theta\) with \(\Re f(e^{i\theta})>0\), set \(L=-\log q\), and use variables
\[
       \alpha=f(e^{i\theta+x}),\qquad
       \beta=f^\#(e^{-i\theta+y}).
\]
For complex \(x,y\) near \([-L,L]\) on the side \(\Re x,\Re y\ge-L\), the real parts of both meridian coordinates are positive, by the strict half-plane condition and compactness for this \(\theta\). Thus \(P=\sqrt r\,U\), \(r=(\alpha+\beta)/2\), satisfies
\[
  P_{xy}=W(x,y)P,\qquad
  W=-\tfrac14\big(k^2+(\alpha+\beta)^{-2}\big)\alpha_x\beta_y .
\]
Take a rectangle about the interval truncated on the left at \(-L\), with right endpoint slightly beyond \(L\), with smooth one-sided coefficients. Initially \(P\) is holomorphic on a product with both real parts greater than \(-c\) for some small \(c>0\), and \(P(x,-x)=0\) near zero.

Here is the justification of that initial product. Make a smooth rotational extension of the scattered field with source supported inside the true material, away from its boundary, using the analytic collar and a cutoff. One can support the source inside a slightly smaller parameter circle. Its outgoing volume potential represents the extension by uniqueness. Along any compact path avoiding the signed source sections in \(\alpha,\bar\beta\) and with \(r\ne0\), each azimuthally averaged kernel continues by transporting its angular contour. Indeed for a source of radius \(u>0\) and height \(h\) the squared distance
\[
        Q=r^2+(z-h)^2+u^2-ru(\zeta+\zeta^{-1}),\qquad \zeta=e^{i\phi},
\]
has two distinct roots in the punctured plane, since the distances at \(\zeta=\pm1\) do not vanish. Transport the circle and its chosen square root by isotopies moving these two points in disjoint small disks on successive subpaths. Locally the transported contour can be fixed to vary the target holomorphically. The same deformation works in a source neighborhood by compactness, and a finite partition of unity suffices. For sources approaching the axis the original circle works along the whole path since \(Q\to(\alpha-ih)(\beta+ih)\ne0\) uniformly there. This proves continuation. The indicated initial product is simply connected and avoids all these obstructions by the embedding and nesting. The germ on it is the physical one near the true wall. The wall zero identity follows from the imaginary \(x\) interval.

For \(u\) on a thin rectangle over \([0,L]\) use the equation
\[
 T(v,s)=P(vu,0)-P(su,0)
   -u^2\int_s^v\int_0^s W(au,-bu)T(a,b)\,db\,da,\qquad 0\le v,s\le1 .
\]
For small \(u\) this is integration of the mixed derivative with the known diagonal zero, so \(T(v,s)=P(vu,-su)\). The integral operator has \(n\)-th power bounded by \(C^n/n!\) since the successive second parameters decrease and all first intervals have length at most one. Thus \(P(0,-u)=T(0,1)\) continues throughout the indicated rectangle, smoothly to its end including the vertical boundary \(\Re u=L\). The latter follows by differentiating the series, with at most a polynomial in \(n\) additional factor times \(C_j^n\) at any fixed order \(j\), by smoothness of \(f\). Interchange the two variables for \(P(-u,0)\). The ordinary Goursat equation with these traces and integral \(\int_0^x\int_0^y WP\) now gives the solution on the full product by the bound \(C^n/(n!)^2\) for its iterates along segments, again smoothly to the edges. Uniqueness on the initial product follows by the same equation. Real \(x=y\) gives the physical continuation down to the core. Nearby angles give opposite imaginary shifts of \(x,y\), so their overlapping radial strips agree by analytic identity from the outer collar. This glues the continuation at all positive radii including all angles of the toroidal annulus. The toroidal axis is already in the true exterior.

### II. Recovering the full polar segments by Abel inversion

In the symmetric case take \(w_0=i\) or \(-i\), put \(p=-i f(w_0)\), \(a(x)=-i f(w_0 e^x)\), and use \(\zeta=-i\alpha=z-ir,\ \eta=i\beta=z+ir\). Then \(\zeta=a(x),\eta=a(y)\), since \(a\) is real on the real axis, and \(r=i(\zeta-\eta)/2\). The map \(a\) is real strictly monotone on the segment, with nonvanishing derivative. Although \(W\) in the preceding construction now has a pole on \(x=y\), we will only need it on a separated rectangle.

For \(x\) negative we need the single trace \(U(a(x),p)\) in these \(\zeta,\eta\) coordinates. Take \(0<c<L/3\) sufficiently small that the real polar bidisk of analytic continuation covers the product \(|x|,|y|\le 3c\). First the data \(P(-c,y)\) for \(0\le y\le L\) are known holomorphically near that interval. Indeed take the true cutoff source of Part I supported inside a parameter circle smaller than \(e^{-2c}\), reducing \(c\) first. Along this interval the endpoints avoid the signed source section and \(r\ne0\), so the same continuation applies from \(y=0\). Pick a square root of \(r\) there and continue it. Next solve on \(-L\le x\le-c,\ 0\le y\le L\) by
\[
 P(x,y)=P(-c,y)-P(-c,-x)
                   +\int_{-c}^x\int_{-x}^y W(s,t)P(s,t)\,dt\,ds .     \tag{B}
\]
This holds initially near \((-c,c)\) by \(P(x,-x)=0\), using the analytic wall at the pole. The two ranges stay separated by injectivity, so the branch and coefficient are regular throughout a thin product neighborhood, one-sided at \(x=-L\). Use convex thin rectangles with \(-x\) included in the second range (enlarge that range slightly at both ends). Successive first integrations are ordered along the segment from \(-c\), and the second integration lengths are bounded, giving \(C^n/n!\). This again gives holomorphic solution and all one-sided derivatives by the series. Thus division at \(y=0\) recovers the desired holomorphic trace smoothly up to the inner end, with agreement back to the pole disk by analytic identity.

Write \(h(t)=U(0,t)\) in physical radius and height coordinates near \(t=p\). The regular axisymmetric Helmholtz germ with axis trace \(h\) has the formula
\[
 U(\zeta,\eta)=\frac1\pi\int_\eta^\zeta
 \frac{h(t)\cosh(k\sqrt{(\zeta-t)(t-\eta)})}
                    {\sqrt{(\zeta-t)(t-\eta)}}\,dt .                 \tag{C}
\]
Here the branch uses \(t=\eta+s(\zeta-\eta)\), \(dt/\sqrt{(\zeta-t)(t-\eta)}=ds/\sqrt{s(1-s)}\). Indeed for \(h(t)=e^{\nu t}\) this is the circular average of
\(e^{\nu z+(\zeta-\eta)(\nu\cos\theta+k\sin\theta)/2}\),
equal to \(e^{\nu z}J_0(r\sqrt{\nu^2+k^2})\) by the power series of the average. This verifies the equation and trace, hence also for polynomials by differentiation and arbitrary analytic \(h\) by convergent Taylor approximation on smaller neighborhoods. Uniqueness follows by the even power series recurrence in \(r\).

For precision, orient the real segment from \(p\) towards \(a(-L)\) by a sign \(\sigma\in\{1,-1\}\). Put \(T=\sigma(a(-L)-p)>0\), \(A(x)=U(p+\sigma x,p)\) in characteristic coordinates, and \(H(x)=h(p+\sigma x)\). The trace just found is holomorphic on a neighborhood of \([0,T)\), smooth on a one-sided complex neighborhood at \(T\), by the smooth conformal inverse of \(a\). This domain can be narrowed to one star shaped from 0: near \(T\) the boundary is a smooth graph \(\Re x=b(\Im x)\), \(b(0)=T,\ b'(0)=0\), with inner side \(\Re x<b(\Im x)\), and all segments to nearby points on that side stay inside after narrowing, by transversality and compactness of the rest of the segment. By (C) for small real \(x>0\)
\[
 A(x)=\frac1\pi\int_0^x
   \frac{H(t)\cosh(k\sqrt{t(x-t)})}{\sqrt{t(x-t)}}\,dt .
\]
Integrate in \(x\) from 0 to \(s\) against \(1/\sqrt{s-x}\). Interchange integrals and use \(x=t+v(s-t)\) to obtain
\[
 \int_0^s\frac{A(x)}{\sqrt{s-x}}\,dx
     =\int_0^s\frac{H(t)}{\sqrt t}\,\Phi(t(s-t))\,dt,\quad
 \Phi(w)=\frac1\pi\int_0^1\frac{\cosh(k\sqrt{vw})}{\sqrt{v(1-v)}}\,dv .
\]
The function \(\Phi\) is entire and \(\Phi(0)=1\). Differentiate and multiply by \(\sqrt s\). This gives the second-kind equation
\[
 H(s)=\left(\tfrac12+s\partial_s\right)
        \int_0^1\frac{A(sv)}{\sqrt{1-v}}\,dv
       -s^2\int_0^1\sqrt v\,H(sv)\Phi'(s^2v(1-v))\,dv .              \tag{D}
\]
Its integral operator is Volterra along radii and the iterates on the bounded star domain have norm at most \(C^n/n!\), since the factor \(|s|^2dv\) is at most a fixed constant times arclength. This also gives smoothness to the end. In detail one can iterate in the \(v\) variables, with successive arguments \(s,sv_1,sv_1v_2,\ldots\). The \(n\) factors of squared arguments contribute \(s^{2n}\prod_{j=1}^n v_j^{2(n-j)}\); any fixed number of derivatives in \(s\) preserves those \(v_j\) powers and introduces at most polynomial factors in \(n\) times a geometric bound. This proves the continuation of \(h\), agreeing with its original analytic germ.

Formula (C) now continues the field across the real axis all along the segment. We justify smoothness right up to the inner pole even when the straight integration chord would enter the core. In the oriented plane of \(H\) the endpoints of the physical chord are \(u\pm i v\) with \(u=\sigma(z-p)\), \(v=\sigma r\), and the fluid condition near the endpoint is \(u<b(v)\), \(b\) even by symmetry. With orientation from \(u+iv\) to \(u-iv\) use
\[
             t(s)=u+b((1-2s)v)-b(v)+i(1-2s)v,\qquad 0\le s\le1 ,
\]
in that oriented plane. These arcs remain in the open domain and smoothly reach its edge. The two endpoint differences factor respectively as \(sv\) and \((1-s)v\) times smooth nonvanishing complex functions, and the differential has a factor \(v\). The normalized quotient after cancellation is smooth through \(v=0\) times \(1/\sqrt{s(1-s)}\), choosing the sign by continuity from the straight chord. To see this directly, \(b'=O(v)\) on the relevant interval, so the smooth divided differences are small perturbations of the constant imaginary factors. The cosine hyperbolic factor is entire in the product. In the open domain for \(v\ne0\) the integral varies analytically in the endpoints by local contour deformation, fixing a middle portion and using small endpoint disks with square-root coordinates on the end pieces. It agrees with the straight formula where the latter is available close to the axis away from the edge, by deforming the above graph to the chord there. Thus it agrees also with Part I on the connected overlapping physical half-collar by continuation along the segment from the true pole, using overlapping tubes. The integral bounds give every smooth real derivative up to the inner edge. It is even in \(v\) by reversal. This is smooth also in Cartesian variables at the pole: use the boundary coordinate \(b(v)-u\) and expand in even Taylor powers of \(v\) with smooth remainder estimates through any prescribed finite order, uniformly in that boundary coordinate. The substitution \(v^2=x_1^2+x_2^2\) preserves smoothness by taking the order sufficiently large. This finishes the polar continuation.

### III. Natural core and the known zeros on its product

Consequently the continued scattered field is a smooth outgoing field up to the core. It has a smooth rotational extension giving a compact volume source flat on the core boundary by taking \(-(\Delta+k^2)\) of the extension. The product continuation of the two components \((U,\overline U)\) from the diagonal is therefore available on the stated cover by the contour argument, starting at real positive radius. Signed negative-radius germs are reached by real exterior paths and a small detour around the regular axis. The physical total gives exactly the zero identity on each wall, hence on (A) by continuation along the annulus, lifting paths. This supplies a zero curve above each point of (A) over \(\Omega\).

Suppose the physical continuation extends across any point of the core boundary. Then it extends across an open arc at positive radius by rotation invariance and analytic identity, even if the first point is a pole. Fix an angle there at the inner edge. Use a smooth rotational cutoff of the continued scattered field equal to one near the full closed radial arc from the unit circle to that inner point and its rotations, and outside the material, vanishing near the unextended part of the closed core. Such a cutoff exists since the closed arc lies in the extended domain, separated from its closed complement, the latter compact in the material. The resulting compact volume source lies strictly inside the true material and avoids the arc. Transport its angular contour along (A) with \(w=t e^{i\theta},\ 1\ge t\ge q\). The other coordinate corresponds to the reciprocal exterior arc, so the path avoids all signed sources and the complex axis. This gives a nonzero scalar holomorphic total germ \(\Psi(\alpha,\beta)\) on a neighborhood of the terminal pair. Nonidentity is inherited from the physical end. It satisfies
\(\Psi(f(w),f^\#(1/w))=0\) in a one-sided neighborhood by propagation of the wall identity. This is impossible by the following elementary observation which we will also use below.

If at an inner circle point \(w_*\) a nonzero holomorphic equation in \((w,v)\) holds on \(v=f(w)\) from the open annulus, then \(f\) continues through some inner subarc. Divide out any common power of \(w-w_*\) so the fiber is nonidentically zero, and use continuity and Weierstrass preparation in \(v\). Form the square-free part of the polynomial over the field of meromorphic coefficient germs. Away from isolated poles and discriminant zeros the root sets agree and are simple for the new polynomial. A nearby nonexceptional edge point and continuity select a simple root extending \(f\). This contradicts the hypothesis. Here the equation is nonzero since the known second entry has nonzero derivative in \(w\). Reflection handles the other signed chart. Hence the continued total has the asserted natural boundary. The signed inner curve itself has no analytic open subarc: if it did, straighten that arc by an invertible analytic chart and apply Schwarz reflection to the parameter map from a straightened source circle, again contradicting the hypothesis.

### IV. Every common curve reaches a one-coordinate edge

For clarity the analytic and probability estimates used here are proved in the appendices. In both situations the following facts hold for the continuation over \(\Omega\) with the core as source support. None requires a zero trace at the core.

1. No curve has constant first or second coordinate. At an edge \((a,b)\), \(a\in\partial K,\ \bar b\in E\), every fixed local determination is smooth from the open side, with the second scalar entry nonidentically zero in the variable \(b\). Given any two determinations on such a one-sided product, one is a nonzero constant multiple of the other plus a vector holomorphic through the first edge there. There are corresponding conjugate and interchanged statements. Indeed in the toroidal case use Appendix T, §§1–2, comparing both with the same physical corner by (5) there, which uses an odd nonzero integer. In the axis-touching case use the two signs of Appendix S, differing after sign adjustment by the entire terms. In either case a tube in the open second plane can be used to transport a determination between two interior second coordinates avoiding \(-a\) and the excluded section.
2. On the normalization of any irreducible common curve component on the cover, Brownian motion in its covering disk has **positive probability** of reaching a one-coordinate edge with the other coordinate interior. Its limiting first coordinate on the event of reaching the first edge has law absolutely continuous with respect to arclength, and likewise on the other side. This follows in the toroidal case from Appendix T, §§4–6, including the turn estimates and escape calculation there. In the axis-touching case the covering disk, finite limits, exclusion of the complex axis as terminal value and absolute continuity are exactly the initial arguments of Appendix T, §§4 and 6, using an interior point of the single disk for \(\eta\). To verify the required escape estimate independently in that case, Appendix S, (7), shows that
\[
                       C-\Re(\alpha^2+\beta^2)
\]
is positive harmonic on the disk for large enough \(C\) and dominates \(cM^2\) for all sufficiently large \(M=\max(|\alpha|,|\beta|)\) there. Hence the probability of ever reaching \(M>N\) is \(O(N^{-2})\) by stopping this nonnegative martingale on compact exhaustions. For \(G=g(\alpha)+g(\bar\beta)\) with \(g\) the exterior Green function of the section with pole at infinity, this makes the expected contribution of the first stop at \(M=N\) at most \(O((1+\log N)/N^2)\). As in Appendix T, §5, \(G\) has strictly positive expectation at exit and at least one coordinate hits the boundary. Both cannot hit almost surely. This proves the asserted positive probability.

Choose any such component. As (A) together with its signed counterpart is a closed analytic subset **relative to** \(\Omega\), it suffices to put an open curve element of the component there. Indeed it is a graph over an embedded annulus, with each end escaping to one of the two coordinate boundaries. Work after conjugate interchange if needed, preserving these graphs and the physical continuation pair up to interchange. We may take first-edge limits with positive probability, excluding the poles by absolute continuity. As detailed in the first two paragraphs of Appendix T, §6, one finds a one-sided graph \(b=D(\alpha)\) of simultaneous zeros with smooth edge trace. We record why we may take a graph actually reached by the selected component. Stratify the positive-probability event by countably many one-sided charts and sheets, the finite order \(m'\) in the second variable of the second component at the limit, and implicit graph neighborhoods for its \((m'-1)\)-st derivative. The vanishing identities on a set of positive arclength imply all orders below \(m'\) vanish on that graph from the open side, using the boundary uniqueness argument of Appendix T. If \(m'>1\), zero Cauchy data on a nonconstant graph would force that scalar entry identically zero by analytic Cauchy uniqueness at a point with nonzero slope. This uses the mixed meridian equation away from the axis. Fixed-coordinate identities are excluded by fact 1, and the scalar cannot vanish identically by its plane. Thus \(m'=1\) on a positive-probability subevent. Shrinking a chart, the second scalar has just this graph of zeros near the terminal pair, by simplicity and one-sided smoothness. The arriving paths on our chosen component eventually lie on the graph in that chart. This supplies an open element of that component.

At any first-coordinate edge off the poles there is already a holomorphic common zero graph from (A),
\[
             B(f(w))=f^\#(1/w),                                      \tag{E}
\]
using the corresponding signed chart. It is smooth to that edge and its values stay in the open second fluid, with \(B'\ne0\). Its lift can be fixed on a one-sided chart by continuation of the real wall zeros. If \(D=B\) identically there, our claim about this component follows. Otherwise one can take a smaller edge subarc with separated values, since equality on an edge interval implies holomorphic equality. We now show this last alternative impossible.

### V. An interior pair of roots forces continuation of the parametrization

Take a thin bounded simply connected smooth tube in the open second fluid joining the two values, with compact closure avoiding \(-a\) for a chosen edge point \(a\). Shrink the first-coordinate chart. Use the determination from (E) to form \(\psi=\sqrt r\,(U,\bar U)^{\mathsf T}\) throughout this product (the bar in this expression refers to continuation of the conjugate). The second root is a zero of \(\psi-H_0\) near its value, where \(H_0\) is holomorphic on a full neighborhood of the terminal pair by fact 1, absorbing a nonzero constant multiple. The two pairs each have linearly independent scalar entries, by continuation to the independent opposite planes at infinity on the real fluid. They and the correction satisfy
\[
              \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
            V=-\tfrac14\big(k^2+(\alpha+\beta)^{-2}\big)
\]
on their respective charts, by the meridian equation. The following argument handles even persistent collinearity of the derivative vectors at the two roots.

We give the needed two-root continuation calculation. Write \(Y(b)=\psi(\alpha,b)\) with a dot for differentiation in \(\alpha\), and
\[
 P=Y_b(B),\quad Q=(Y-H_0)_b(D),\quad
 L=\int_B^D V(\alpha,b)Y(b)\,db-H_{0,\alpha}(\alpha,D).
\]
Then
\[
 \begin{split}
 \dot Y(b)&=-P\dot B+\int_B^b V(\alpha,c)Y(c)\,dc,\qquad P\dot B-Q\dot D=L,\\
 \dot P&=Y_{bb}(B)\dot B,\qquad \dot Q=(Y-H_0)_{bb}(D)\dot D .
 \end{split}                                                        \tag{8}
\]
The last two equations use the vanishing mixed derivatives at the roots. Neither \(P\) nor \(Q\) has constant projective direction since a scalar combination would otherwise have zero Cauchy data there. We solve for the two velocities by formulas holomorphic in the unknowns away from finitely many nonidentically zero denominators.

If \(P,Q\) are generically independent, use (8). Otherwise their component ratios in a common projective chart \(\pi\) agree. Differentiating gives \(\dot D=h\dot B\) where
\[
               h=\frac{d\pi_P(Y_{bb}(B))}
                       {d\pi_Q((Y-H_0)_{bb}(D))}.
\]
Both numerator and denominator are nonidentically zero by projective variation. If \(P-hQ\) does not vanish identically, use one coordinate of (8). Otherwise \(L=0\) identically. Differentiate this using (8) to obtain
\[
 \begin{split}
 P\dot B\,J_0&=\int_B^D\left[V_\alpha Y+
                 V(\alpha,b)\int_B^b V(\alpha,c)Y(c)\,dc\right]db
                      -H_{0,\alpha\alpha}(\alpha,D),\\
 J_0&=-\frac{D-B}{4}\left(k^2+\frac1{(\alpha+B)(\alpha+D)}\right).
 \end{split}
\]
The moving endpoint at \(D\) cancels with \(H_{0,\alpha\beta}\dot D\). Unless \(J_0\equiv0\) this suffices. In that last case \(D=-\alpha-1/[k^2(\alpha+B)]\). Hence \((h-q)\dot B=q-1\), where \(q=1/[k^2(\alpha+B)^2]\). Either divide by a nonidentically zero function or \(q\equiv1\), forcing \(\dot B=-1\). This covers every case.

All denominators after clearing are holomorphic in the open side and smooth to the edge. By the same boundary uniqueness they are simultaneously nonzero at some edge point on the subarc. In a smaller tube with compact closure in the chosen tube and containing both roots, the formulas give a holomorphic ordinary differential equation in \((B,D,Y)\), with \(Y\) in the Banach space of continuous vector profiles holomorphic inside the closed smooth tube. Indeed primitives are bounded by uniform path lengths from a base point, and evaluations of all required derivatives at moving interior points are holomorphic by Cauchy's formula. The incoming solution has continuous limits there by Section 2. The holomorphic solution at the limiting state exists by local integral contraction and equals the incoming one by uniqueness along an inward normal interval and then holomorphic uniqueness. Thus the field extends across the first-coordinate boundary on that tube.


In particular \(\psi\) is holomorphic across the first edge for second coordinates near \(B(a)\), possibly replacing \(a\) by a nearby regular point. Substituting \(\alpha=f(w)\), \(\beta=f^\#(1/w)\) into a scalar entry gives precisely the nonzero equation of Part III, since the second entry of this parametrization is regular at the inner edge. The same observation applies in the reflected chart. This contradiction proves that the common curves project exactly as asserted. Any nontrivial real analytic meridian arc of zeros in the core exterior, off the axis, produces a complex curve of simultaneous zeros by complexifying a regular subarc. Any real diagonal point of (A) has \(|w|=1\) by injectivity. Thus these arcs lie on the reference wall.

### VI. Comparison with an arbitrary original body

Any other realizer has rotationally invariant end field by Rellich, so its angular derivative is zero throughout its connected own exterior by analyticity. Transversality of the generator to its wall at one point would give zero Cauchy data on a patch by the Dirichlet condition. Extension by zero and unique continuation contradict the plane at infinity. Thus the generator is tangent everywhere, and the body is rotational.

Every realizer contains the interior of the core. Otherwise regular openness gives a point of the core interior outside its closure. Follow a path from that point to infinity in its own fluid. At the last contact with the closed core the realizer field gives real continuation through the core wall, since it agrees with the continued field on the exterior tail by continuation from the end and then throughout the local exterior half-chart. This contradicts Part III. Accordingly the continued total agrees with the realizer field throughout that realizer's fluid. On any positive-radius open meridian wall arc in the open core exterior it vanishes. Such an arc lies on the reference wall: every subarc contains a point of nonzero gradient by Cauchy uniqueness, giving an analytic subarc by the implicit function theorem on a real component, and use closure and Part V.

If the realizer wall meets the open core exterior, it thus agrees there with the reference locally, also at poles by continuity and equality of the embedded surfaces of the same dimension. More explicitly the open portion in that exterior is contained in the reference by density of positive-radius arcs; it is both open in the realizer wall and closed in it since the reference wall is compactly inside the core exterior. Connectedness gives equality of the complete walls and hence of the materials.

The remaining possibility is the whole core as realizer, since its boundary is connected and any realizer wall contained in the core boundary is relatively open and closed there. In that case the core is a physical Dirichlet wall without any analytic open patch, while (E) is a second graph of zeros with second coordinate in the open fluid. This is impossible by the boundary argument in Appendix T, §§6–7. Precisely, start in §6 at “In a neighborhood of a fixed point” with \(D=B\) of (E) and use the zero trace at the real edge as the first root there. For the symmetric case choose a nonpolar point and use the same proof with the two-sign correction from Appendix S. The tube avoids the complex axis and no part of that calculation uses the number of section disks. It yields an analytic open arc on the core, contradicting Part III. This proves the original comparison.

### Appendices and conventions

The following calculations include the continuation, escape and local boundary arguments used above. They are included to give their full hypotheses and proofs. In them the source body, section and edge refer to the **core**. The continued total is used on its exterior, so a smooth scattered extension supported by a volume source flat on the core wall is available. Only the real Dirichlet argument in Appendix T from the third paragraph of §6 through §7 presupposes zero core trace, used solely in the last case of Part VI. In each appendix numbering and local variables are independent. The potential \(g\) in the probability argument is the usual planar exterior Green function. We use the classical conformal invariance of Brownian motion in the form described below.

## Appendix S. The single signed disk, the two determinations and the escape bound

Use \(K=-\bar K\) and \(R=\max_K|\Re\alpha|\) in this appendix.

### 2. The continuation used and its growth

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


No one-dimensional component is vertical or horizontal. A fixed coordinate would give an identity in the other, contradicted by continuation along that plane to the large positive ray, where the growing plane dominates as just proved. For an interior fixed coordinate the possible missing point from the squared-radius division is bypassed, or use directly the regular complex axis. 

## Appendix T. Two signed disks, transport and escape on the marked cover, and the Dirichlet edge argument

We use classical conformal invariance of planar Brownian motion under a nonconstant holomorphic map, allowing the random change of clock and stopping. For clarity, real and imaginary parts are continuous local martingales with zero cross variation and equal clocks \(\int |f'|^2dt\) by Itô's formula. The inverse clock gives planar Brownian motion up to its lifetime by the Brownian martingale characterization, and can be continued by an independent Brownian motion if the clock is finite. This also applies to multivalued maps made single valued on a covering disk. See R. Lyons, Stochastic Calculus, §7.5, https://rdlyons.pages.iu.edu/pdf/StochCalc.pdf . Other stochastic estimates used below are given directly.

### 1. Continuations and their markings

In signed coordinates the closed section consists of two disjoint closed Jordan disks \(K_+,K_-=-\overline{K_+}\), with \(K_+\) in the open right half-plane. Indeed the quotient of the connected smooth invariant wall by the free circle action is an embedded circle in the open meridian half-plane, and the bounded inside gives precisely the positive section. Bars on planar sets denote conjugation. Write \(R=\max_{K}|\Re\alpha|\). Take the base point at \(r>R+1,z=0\). As usual the smooth extension of the scattered field into the body, averaged over rotations, is the outgoing potential of the smooth compact density \(-(\Delta+k^2)s\), flat on the wall, by whole-space uniqueness. For the reflected field use the conjugate density and incoming kernel. Denote the resulting two meridional measures, including \(2\pi u\,du\,dh/(4\pi)\), by \(d\mu_j(u,h)\), \(j=+,-\), for source radius \(u>0\) and height \(h\). Their support lies in \(K_+\), a positive distance from the axis. Set
\[
 \begin{split}
 A_y&=(\alpha-u-ih)(\beta-u+ih),\qquad
 B_y=(\alpha+u-ih)(\beta+u+ih),\\
 Q&=(1-t)A_y+tB_y,\qquad t=(1-\cos\phi)/2,\qquad
 B_y-A_y=2u(\alpha+\beta),
 \end{split}
\]
where \(\phi\) is source azimuth and \(y=(u,h)\). Use \(\langle\cdot\rangle\) for normalized angular average. The two entire parts (the planes and the signed sine parts) are
\[
    \mathcal P_j=\exp(jk(\alpha-\beta)/2)
          +ji\int\left\langle\sin(k\sqrt Q)/\sqrt Q\right\rangle\,d\mu_j,
 \qquad j=\pm1 .
\]
The rest of each field is the integral against its own density of the **same** transported cosine period
\[
 C_y=\left\langle\frac{\cos(k\sqrt Q)}{\sqrt Q}\right\rangle
 =\frac1\pi\int_A^B\frac{\cos(k\sqrt v)\,dv}
                              {\sqrt{v(v-A)(B-v)}}                         \tag{1}
\]
on the physical determination, writing \(A=A_y,B=B_y\). At the base \(0<A<B\). A second period is
\[
 D_y=\frac{2}{\pi i}\int_0^{\sqrt A}
       \frac{\cos(kt)\,dt}{\sqrt{(A-t^2)(B-t^2)}}.                        \tag{2}
\]
The letter \(t\) in (2) is a new integration variable. Both integrals are half closed-cycle periods with the same normalization on the double cover of the \(v\)-sphere branched at \(0,A,B,\infty\). To see this, double the arcs by returning on the other sheet and in (2) use \(v=t^2\). The sign of the second cycle is immaterial. The compact surface has genus one by the branch count and the doubled arcs have intersection number \(\pm1\) since they meet only at the shared endpoint and are transverse in a square-root coordinate. Thus they give an integral basis. The only possible essential singularity of the differential is at the single point over infinity. Removing one point does not change first homology, so these homology computations apply to its periods.

Throughout \(\Omega\) the four marked points stay distinct. Compact path continuation is obtained by local isotopies of disjoint disks about the branch points, fixing infinity, and transporting the cycles, including their sheets. Locally one can fix a projected contour away from the punctures and vary the integrand holomorphically. Compactness and a partition of unity in the source give holomorphic continuation under the integrals. When using local endpoint bases of the same two arc types, chosen continuously in \(y\), the arriving cosine period is
\[
                              m C_y+n D_y,                             \tag{3}
\]
with integers independent of \(y\) by connectedness. Here \(m\) is odd, \(n\) even. In fact the mod-two class of a doubled arc depends only on its two labeled endpoints: the difference over two paths with these endpoints is modulo two the full lift of a closed contour, null homologous since a simple contour bounds a disk whose full preimage has that lifted boundary. One can separate the arcs at the endpoints in small branch disks and resolve intersections modulo two for this argument. Sheet reversal does not affect parity. Thus transporting the labeled \(A,B\) arc keeps its mod-two class. We use in particular that \(m\ne0\).

Fix an interior anchor \(y_0=(u_0,h_0)\in K_+\). The markings (3) are controlled by the path of
\[
                           s=A_{y_0}/B_{y_0}.
\]
Indeed scaling \(v\) by \(B_{y_0}\) leaves just \(0,s,1,\infty\), with at most an overall sheet sign from scaling. There are constants \(0<c_0<C_0<\infty\) with \(c_0\le|s|\le C_0\) throughout \(\Omega\), since each ratio of the two linear factors has its zero and pole strictly inside the excluded disks. A turn about \(s=1\) fixes the shrinking doubled arc between \(s,1\) up to sign, because it stays in a disk apart from the other marks. On the other generator it acts by adding a fixed integer multiple of the first, up to the same sign by intersection preservation. Thus \(N\) turns cost at most \(C(1+|N|)\) in matrix norm. Away from 1 a finite set of small disk charts suffices, and transitions for fixed short paths have bounded integer matrices. Near 1 use the shrinking arc and a companion arc from zero to \(s\), without repeated turns (a finite set of angular sectors suffices). The estimates here apply equally to choices differing by uniformly bounded changes of basis.

### 2. Smooth one-sided data and a regular companion at a characteristic contact

Suppose \(\alpha\) reaches \(a\in\partial K\) and \(\bar\beta\) stays in \(E\), at a finite point. Then \(\alpha+\beta\ne0\). We explain the properties of each fixed local determination, including those reached after nontrivial loops.

Start with the real corner \((a,\bar a)\), using the physical determination supplied near that corner by the real fluid (also for negative signed radius). For a negative signed radius this determination is accessible from the base by real exterior paths allowing \(r=0\) and small complex detours around that regular real axis, where the original angular integrals are holomorphic. At the real corner exactly one labeled endpoint for the touching source vanishes, say \(A\); when \(a\) is in the negative half-plane interchange \(A,B\). All other sources outside a small source neighborhood give holomorphic terms for the corner. In the neighborhood of the touching source choose the companion cycle joining 0 to the vanishing endpoint. It gives a holomorphic function even at \(A=0\) when \(B\) stays nonzero, by \(t=\sqrt A\,v\) in (2). Its integral over nearby sources extends on a full product neighborhood. The actual physical contribution (1) has smooth one-sided holomorphic jets up to the real corner.

Here are details of the last regularity assertion and its propagation. With \(M_j=\langle Q^{j-1/2}\rangle\) on any transported cycle, put \(\Delta_0=A-B\). Direct differentiation and integration by parts, first on the physical arc or directly on a closed cycle using the derivative of a single-valued primitive there, give
\[
 \begin{split}
 M_{-1}&=M_1/(AB),\\
 (2j+1)M_{j+1}&=2j(A+B)M_j-(2j-1)AB M_{j-1}\quad(j\ge1),\\
 2dM_1&=M_1\,d\Delta_0/\Delta_0+
                  M_0(dA-A\,d\Delta_0/\Delta_0),\\
 2dM_0&=-M_0\,d\Delta_0/\Delta_0+
                  (M_1/A)(d\Delta_0/\Delta_0-dB/B).
 \end{split}                                                       \tag{4}
\]
For the recurrence differentiate \(\sin\phi\,Q^{j-1/2}\) in the angular parameter, including \(j=0\) (in the fixed \(t=(1-\cos\phi)/2\) coordinate this is, up to a constant, the exact differential of \(\sqrt{t(1-t)}Q^{j-1/2}\)). The system for \((M_0,M_1/A)\) has coefficient norm at most a constant times the sum of the absolute logarithmic differentials of \(A,B,\Delta_0\). Along an exterior normal approach in either coordinate at distance \(l\) from its section, the distance to the corresponding source factor's zero is at least \(l+\delta\) with \(\delta=\operatorname{dist}(u+ih,\partial K)\). In small smooth collar charts approach first along fixed-distance curves and then along the normals, in succession for the two variables. Since \(\Delta_0\) stays away from zero here, Gronwall bounds the two initial moments by \(C(1+\delta^{-1})^N\); each fixed number of derivatives has the same kind of bound by the differential system. The recurrence gives for subsequent moments an additional geometric factor \([C(1+|A|+|B|)]^j\), increasing \(C,N\) as necessary for fixed derivatives. The cosine series divides by \((2j)!\), and the density is flat. This proves the claim by dominated convergence. Near the physical corner the one-sided jets on the diagonal are the true ones.

Connect \(\bar a\) to any desired fluid endpoint in the second plane by a simple path in the conjugated exterior apart from its start, avoiding \(-a\). Use a narrow simply connected tube about this path, with initial boundary arc on the section, as in Section 6 below. On the resulting one-sided product, the continuation of the physical pair from the corner is smooth to the relevant edges by (4). For any other determination near the terminal pair, the field vector has the form
\[
                      m_0\,\mathcal U_{\rm corner} + H_0,             \tag{5}
\]
with an odd integer \(m_0\) and \(H_0\) holomorphic **through** the first-coordinate boundary near the terminal pair. Indeed the two determinations are compared by transporting back down the tube and using the local cycle basis for sources near the touching point. The companion remains holomorphic through that boundary along the path and up to the terminal chart: for sufficiently close sources and \(\alpha\) close to \(a\), its vanishing endpoint is uniformly small relative to the other throughout the tube, by the common first-coordinate factor and separation of the other endpoint. For remaining sources use a cutoff outside a smaller touching neighborhood, where all marked points stay separate along the path including the initial corner. The integer comparison for the touching neighborhood is constant and has the parity proved above. The entire plane and sine terms cause only holomorphic corrections. The correction satisfies the same meridian equation by analytic continuation. The assertions also hold after interchange and conjugation.

Finally, neither component on the edge whose plane grows along \(\beta\to+\infty\) (for the displayed orientation, the minus component) can vanish identically in \(\beta\) on a chart. For fixed \(a\) continue the edge values to large positive \(\beta\) on any fixed connecting path followed by the positive ray. This is possible by the preceding estimates and overlap from the fluid side. At a sufficiently large initial positive \(\beta\) the moments have the polynomial bound in \(\delta^{-1}\) just proved. The system (4) along the remaining ray costs at most an additional polynomial in \(\beta\) since its logarithmic differentials have size \(O(1/\beta)\). Now \(|A|+|B|=O(\beta)\), so the cosine potential is at most a polynomial times \(\exp(C\sqrt\beta)\). The same bound for the entire sine potential follows directly. This is smaller than the growing plane. The analogous assertion holds in the other orientation.

### 3. Estimates on distant sheets

Use an anchor marking as in Section 1 at each endpoint, with local sectors chosen without extra turns. Put
\[
       N_*=(2+|m|+|n|)(2+|\log|1-s||),\qquad
           M=\max(|\alpha|,|\beta|),\quad l=\min(|\alpha|,|\beta|).
\]
Changes among the finite choices of anchor markings cost bounded factors. Two estimates, with constants allowed to depend on the fixed obstacle and experiment, will be used for large \(M\).

(a) The nonplane parts in both fields are bounded by
\[
                  C N_*\exp(C\sqrt{M(1+l)}).                        \tag{6}
\]
(b) When the moduli are comparable, meaning a fixed bound on the larger divided by the smaller, put \(S^2=\alpha\beta\). The bound improves to
\[
                          C N_* e^{k|\Im S|}/M .                    \tag{7}
\]
Here and below either sign of the square root can be used in absolute values.

To prove these, first take \(l\) larger than a sufficiently large fixed constant. All \(A,B\) equal \(S^2(1+O(1/l))\). The physical type cosine arc is the short straight arc in (1), with the root close to \(S\), and the companion goes from 0 to \(A\) in the \(v\)-plane. A bounded choice of detour when \(B\) obstructs that segment suffices. More explicitly, scale \(v=A x\), set \(\delta'=B/A-1\). The integrand in absolute value, omitting the cosine and constants, becomes
\[
       |A|^{-1/2}\frac{|dx|}{\sqrt{|x|\,|1-x|\,|1+\delta'-x|}} .
\]
Follow \([0,1-2|\delta'|]\), and finish within distance \(3|\delta'|\) of 1 on an arc to 1 avoiding \(1+\delta'\), with bounded scaled length and bounded scaled integral. After rescaling about 1, the third puncture is on the unit circle, and a finite cover of that circle by small sectors gives such choices, avoiding the short arc to the third puncture except at the common endpoint. Thus the bound without the cosine is \(C(1+|\log|\delta'||)/|S|\). For all sources \(\delta'=2u(\alpha+\beta)/A\) has modulus comparable with \(|1-s|\) and arguments in an arbitrarily short common arc by making the lower threshold for \(l\) large. Choices are continuous in \(y\) and are precisely bounded-sector choices at the anchor. Along the path \(|\sqrt v|\le C|S|\). In the comparable case \(|\Im\sqrt v|\le|\Im S|+C\): this is direct on the straight segment and follows from \(|S|\,|\delta'|=O(1)\) in the detour. The short arc and the entire sine term have the same estimates without the logarithm. These bounds give (6) and (7).

If one coordinate stays bounded and the other is large, say \(\beta\) large, connect a fixed sufficiently large positive \(\alpha_0\) to \(\alpha\) by bounded paths in the fluid with terminal normal approaches. Use finitely many interior and boundary charts in the bounded range. At the initial point the preceding short and companion arc estimates, also for the two low moments in (4) with the cosine removed, give polynomial bounds in \(M\). The initial \(1-s\) is bounded away from zero for large \(M\) at fixed \(\alpha_0\). On the whole connecting path the anchor \(s\) stays uniformly away from \(0,1,\infty\) by interiority of the anchor and the formula for \(B-A\); the paths have bounded length and uniformly bounded anchor derivative. Comparison of markings thus costs a bounded factor. Apply (4) as in Section 2, with \(O(M)\) in the geometric factor and flat density. This yields (6) also here after absorbing polynomial factors. Interchange the variables for the remaining case.

We need a restriction on the ratio in a fixed transition region. For large comparable moduli write
\[
     \xi=\alpha/S,\qquad
     w=\tfrac12(\xi+\xi^{-1}),\qquad c=(\xi-\xi^{-1})/(2i).
\]
Thus \(r=Sw,z=Sc,w^2+c^2=1\). Work on any fixed compact annulus of the ratio \(\alpha/\beta=\xi^2\) separated from the unit circle, so \(w\ne0\). We claim that for simultaneous zeros on this annulus with \(N_*\le M^{1/8}\), the ratio is restricted, in a finite family of local charts, by
\[
                        |g(\alpha/\beta)|\le C M^{-b}                 \tag{8}
\]
for some \(b>0\), with at least one of finitely many nontrivial real analytic functions \(g\) on those charts. More precisely one may use finitely many compact subcharts in their analytic neighborhoods, with one such inequality per alternative.

If \(|\Im S|\le M^{2/3}\), (7) and the two opposite planes force \(|\Re(\alpha-\beta)|\le C M^{2/3}\). Thus \(|\Re(\xi-\xi^{-1})|\le C M^{-1/3}\), giving (8) since \(|\xi|\) is bounded away from 1. Otherwise choose \(\Im S>M^{2/3}\). For the real angular contour with root close to \(S\),
\[
 \int\langle e^{-ik\sqrt Q}/\sqrt Q\rangle\,d\mu_j
        ={e^{-ikS}\over S}\big(F_j(w,c)+O(M^{-1})\big),
 \qquad
 F_j=\int e^{ikhc}J_0(kuw)\,d\mu_j.                                \tag{9}
\]
This uses \(\sqrt Q=S-hc-uw\cos\phi+O(M^{-1})\), with \(J_0\) defined by angular averaging. The opposite exponential is \(O(e^{-k\Im S}/M)\). Both \(F_j\) are holomorphic functions of \(\xi\in\mathbb C^*\) and not identically zero, by nonzero physical radiation and conjugation. In particular the real axial forward value of the appropriate sign is nonzero by the physical optical theorem, although nonidentity suffices here.

For a local marking of the companion (2) there is likewise
\[
 \int D_y\,d\mu_j
   ={e^{-ikS}\over S}\big(G_j(w,c)+O(M^{-1/3})\big),\qquad
 G_j=\gamma\int e^{ik(hc+uw)}
       \int_{0}^{\infty e^{i\theta}}
           {e^{ik\lambda}\over\sqrt{\lambda(\lambda+2uw)}}\,d\lambda\,d\mu_j ,
                                                                         \tag{10}
\]
where \(\gamma\ne0\) is a fixed numerical factor on the chart (up to orientation \(1/(2\pi i)\)). The ray is in the open upper half-plane and avoids the direction of \(-w\). Here are details on the uniformity and marking. Take \(a=\sqrt A=S-hc-uw+O(M^{-1})\), \(b_1=\sqrt B=S-hc+uw+O(M^{-1})\). In (2), start at \(a\) going back by \(\lambda=a-t\) on the indicated ray for length \(M^{1/3}\), and join to zero by the straight segment in \(t\). Choose the ray also with \(\Re(e^{i\theta}\overline S)\ge c_1|S|\) and \(\sin\theta\ge c_1>0\). Such choices with positive margins and separation from \(-w\) exist on finitely many smaller charts of the compact parameters \(\arg S\in[0,\pi]\) and \(\xi\). The join has modulus smaller than \(|a|,|b_1|\) by at least \(c_2 M^{1/3}\) for large \(M\), and imaginary part between 0 and \(\Im S-c_3M^{1/3}\). Thus the straight segment contributes exponentially little relative to \(e^{k\Im S}/M\), even with polynomial factors. On the ray segment the decreasing exponential in the cosine dominates in the sense that \(e^{-ikt}\) has large modulus and \(e^{ikt}\) is negligible. Use
\[
    (A-t^2)(B-t^2)=\lambda(2a-\lambda)
                       (b_1-a+\lambda)(b_1+a-\lambda).
\]
The last and second factors are \(2S(1+O(M^{-2/3}))\); \(b_1-a=2uw+O(M^{-1})\) and the ray stays angularly separated from \(-w\). The resulting integrable bound with \(e^{-k\lambda_{\rm abs}\sin\theta}\), where \(\lambda_{\rm abs}=|\lambda|\), permits extension to the infinite ray with the stated error. These arcs, squared in the \(v\)-plane, give bounded-sector markings: the terminal departure from \(A\) makes a separated angle with the direction to \(B\), and the straight return lies strictly inside both moduli, with no extra turns. In particular the short arc and this companion give a basis (their intersection at the endpoint is simple), with bounded changes from the choices for (7). The same choices work for all \(u,h\) on a chart. Signs in the leading square root are continuous and common by connectedness.

The ratio \(G_j/F_j\) is not constant on any chart. Indeed write \(q=2uw\) and consider
\[
 I(q)=\int_{0}^{\infty e^{i\theta}}
                    e^{ik\lambda}[\lambda(\lambda+q)]^{-1/2}d\lambda .
\]
To find its differential equation, first rotate to the positive imaginary ray for \(q\) on that ray, substitute \(\lambda=q x\), and integrate the derivative of \(\sqrt{x(1+x)} e^{ik qx}\) (with the sign as determined by this substitution); equivalently use the equation \(s f''+(1-s)f'-f/2=0\) in \(s=-ikq\) for \(f(s)=\int_0^\infty e^{-sx}/\sqrt{x(1+x)}\,dx\). Near \(q=0\) the coefficient of the logarithm is a nonzero constant times \(e^{-ikq/2}J_0(kq/2)\). To make the sign convention explicit, the equation in the \(q\) variable obtained from \(s=-ikq\) is
\[
                        q I''+(1+ikq)I'+(ik/2)I=0 .
\]
Its analytic solution normalized at zero is \(e^{-ikq/2}J_0(kq/2)\) by the Bessel equation, unique by the power recurrence. A second solution obtained by reduction of order has this solution times a logarithm plus an analytic germ. The integral grows logarithmically along the imaginary ray, by integration on \(1\le x\le1/s\) as \(s\downarrow0\), so has a nonzero logarithmic coefficient. For any of the ray choices the same claim follows by varying \(q\) into the direction of that ray and rotating ray and \(q\) together in the upper half-plane, with a common choice of sign. The equation allows continuation along paths off \(q=0\), uniformly on the compact interval of positive \(u\) under consideration. Consequently near a simple zero of \(w\) in the \(\xi\)-plane the logarithmic coefficient in \(G_j\) is a nonzero constant times \(F_j\), by (10). One can approach such a point by continuing off the zeros of \(w\); the analytic coefficient continues single-valuedly, and extra turns add only analytic terms. This excludes constant ratio by nonidentity of \(F_j\).

Multiplying the fields by \(S e^{ikS}\), the leading nonplane coefficients for (3) are
\[
                      \frac{m-j}{2}F_j+nG_j,\qquad j=\pm1 ,
\]
since the entire signed sine term contributes \(-jF_j/2\), with error \(O((1+|m|+|n|)M^{-1/3})\). At least one plane has modulus at most one. If \(n=0\), primitivity gives \(m=\pm1\), so the two nonplane terms are pure opposite exponentials on the short arc (with common sign up to overall reversal). Their product is \(O(M^{-2})\), impossible. If \(n\ne0\), both coefficient pairs \(((m-j)/2,n)\) have norm comparable to \(1+|m|+|n|\). For the component with small plane, divide by that norm. A real unit linear combination of \(F_j,G_j\) then has modulus \(O(M^{-1/3})\). Boundedness on the compact subcharts implies
\(\big|\Im(\overline{F_j}G_j)\big|\le C M^{-1/3}\).
This real analytic function is nontrivial by the nonconstant-ratio assertion and the open mapping theorem. This proves (8).

### 4. Brownian motion on the zero curve and the cost of turns

Suppose a common zero curve exists. Use the connected normalization of an irreducible one-dimensional component in the universal cover of \(\Omega\). The two holomorphic functions cannot vanish identically on any open set by continuation to the physical end. Neither coordinate can be constant on the curve: at fixed fluid coordinate a one-variable identity continues to the other coordinate large positive on a path in its allowed plane avoiding the axis singularity, contradicting the growing-plane argument of Section 2 (which works also with the first coordinate fixed in the open fluid). The universal cover of the normalization is the disk by uniformization, since composition with \(1/(\alpha-\eta)\) for \(\eta=u_0+ih_0\) is a nonconstant bounded holomorphic function. Start planar Brownian motion in this disk and run to its exit time \(\tau\). The coordinates, their logarithms below and the marking are followed continuously along this path. A starting point may be fixed on any regular chart. The initial marking may include any fixed finite continuation from the base.

Both coordinates have finite Brownian clocks almost surely up to exit: each planar Brownian image avoids an entire disk and planar Brownian motion hits that disk almost surely in finite time. Thus both coordinates have finite limits in the closed fluids. The holomorphic sum \(\alpha+\beta\) also has finite clock by the derivative bound in terms of the two clocks; its limit is almost surely nonzero since a point is polar for planar Brownian motion (a constant sum is already nonzero). If the limiting pair were interior to \(\Omega\), the path would converge in its cover since its tail stays in an evenly covered neighborhood. The zero component is closed there. By local finiteness and properness of normalization over a small compact neighborhood, its lifted path would converge in the normalization: the cluster set is connected and contained in a finite fiber. The tail in a small disk in the normalization then converges also in its covering disk, impossible for a path exiting that disk. Hence at least one coordinate reaches its section boundary almost surely.

We claim
\[
               \mathbb E\left[\sup_{t<\tau}\log N_*(t)\right]<\infty .     \tag{11}
\]
Here the anchor markings refer to the fixed finite charts off the puncture 1 and bounded angular sectors near it, with the harmless bounded choices of Section 3. To check this, the process \(s\) is itself a time-changed planar Brownian motion in the compact annulus of Section 1 with the point 1 deleted, or is constant. Any overall sign from scaling is immaterial. In the nonconstant case extend the planar Brownian motion to exit a slightly larger bounded annulus. Its expected lifetime is finite by comparison with a disk. Use a small fixed disk about 1 well inside, and split its visits starting at half its radius and ending at its radius. The expected number of these visits is finite. For instance after exiting at full radius there is a uniform positive probability of exiting the larger annulus before returning to half radius, by the harmonic hitting probability on a bounded smooth domain. During the outside pieces away from 1 subdivide also at moves of a small fixed distance chosen inside the chart scale. The expected number of complete such moves is finite by the Brownian squared displacement identity and the finite expected time (sum the expected squared displacements of successive stopped increments). The remaining incomplete pieces contribute at most a fixed cost per visit. Thus the expected total logarithmic matrix cost outside is finite.

On each inside visit the logarithm of \(s-1\) maps Brownian motion, after time change, into a left half-plane up to the vertical exit line. Starting at fixed distance \(\log 2\) from this line, the maximum displacement \(L\) in the logarithm has tail \(\Pr(L>t)\le C/t\) for \(t\ge2\). Indeed hitting distance \(t\) requires either horizontal approach to depth of order \(t\) before exit (the interval gambler's probability), or vertical travel of order \(t\) before exit. For the latter, conditional on that first vertical travel before exit the final vertical position has probability at least \(1/2\) to be at least as far in the same direction, by symmetry and strong Markov. The half-plane exit law is Cauchy by the Poisson kernel. A first partial visit with fixed starting point obeys the same bound with altered constant. This controls the expectation of \(\log(2+L)\) uniformly on visits. The single-turn powers from Section 1 have at most linear cost in the number of turns, and the factor involving \(\log|1-s|\) has the same bound in \(1+L\). Summing logarithmic costs by strong Markov proves (11). It follows that for each fixed \(\epsilon>0\),
\[
       \Pr\{\sup\log N_*>\epsilon T\}=o(1/T).                           \tag{12}
\]

### 5. No loss of harmonic mass at infinity

Choose \(a_0>0\) small enough that the following logarithms have real parts at least 1. On the disk set
\[
 X=\log((\alpha-\eta)/a_0),\qquad Y=\log((\beta-\bar\eta)/a_0),\qquad
 U_0=\Re(X+Y),\quad Z=X-Y .
\]
We prove
\[
                       \Pr\{\sup_{t<\tau} U_0(t)>T\}=o(1/T).           \tag{13}
\]
Stop at first reaching \(T\) or exit. The expected clocks of \(X,Y,X+Y,Z\) up to this stop are \(O(T^2)\) by the real martingale squared increment identity, since the real parts of \(X,Y\) stay bounded by \(T\); one can first stop inside compact disks. Constant maps use zero clock. The probability any clock exceeds \(T^5\) is \(O(T^{-3})\). For a planar Brownian motion up to clock \(T^5\), the probability that **some** subpath confined to a horizontal strip of fixed width has real displacement at least \(cT\), for fixed \(c>0\), is \(o(1/T)\), even allowing any vertical translate of the strip. Indeed on each interval of length \(2T+2\) starting at integer times a displacement of this size has probability exponentially small by the one-dimensional reflection principle. Any longer subpath in such a strip includes an interval of length \(T\) starting at an integer on which the imaginary part stays within fixed distance of its starting value, also exponentially unlikely by independent increments. Sum over polynomially many intervals. The same bound holds for each of our holomorphic images by the change of clock.

Except on the event in (12), take \(\epsilon>0\) sufficiently small, for example \(1/1000\). On the portion with \(T/4\le U_0\le T\) we have \(M\ge c_4 e^{T/8}\) and \(N_*\le M^{1/8}\) for large \(T\). Fix a sufficiently large constant \(C_1\). We show that on this high portion a traversal from \(\Re Z=C_1\) to \(\Re Z=C_1+1\), or in reverse, has probability \(o(1/T)\), and the same holds for the negative band. A traversal here is a continuous subpath staying in the band between its endpoints. While in one of these bands both moduli are comparable and large. The ratio \(\alpha/\beta\) differs from \(e^Z\) by \(O(e^{-T/8})\), with constants depending on the fixed band, and stays in a compact annulus away from the unit circle. Estimate (8) confines \(Z\) there to a \(2\pi i\)-periodic family of real analytic sublevel sets of area at most \(C e^{-b_1 T}\) per period for some \(b_1>0\). In detail, use slightly enlarged compact subcharts in (8) and bounded derivatives to replace the argument by \(e^Z\). On each compact subchart a nontrivial real analytic function has sublevel area \(O(\delta^\gamma)\) for \(|g|\le\delta\) with \(\gamma>0\). Cover by finitely many smaller charts with some directional derivative of a finite order bounded away from zero, and slice in this direction. The one-dimensional bound at order \(j\ge1\) follows by taking \(j+1\) separated sublevel points and using divided differences; order zero needs no estimate. Exponentiation is a local diffeomorphism on these bounded-real-part charts.

For the Brownian image \(Z\) to traverse in clock less than \(T^{-2}\) requires an order-one displacement in some such short time interval, of probability \(o(1/T)\) by the same Gaussian estimate with a mesh \(T^{-2}\). Otherwise it spends at least \(T^{-2}\) in those sets. Up to time \(T^5\) the Brownian path stays within imaginary coordinates of absolute value \(T^4\) except with exponentially small probability by reflection. For clock \(t\) between \(T^{-2}/2\) and \(T^5\) its planar density is at most \(C T^2\). The expected occupation of the sets in that rectangle during those times is exponentially small times a polynomial, so Markov's inequality excludes the required duration (at least \(T^{-2}/2\) in that time range) with probability \(o(1/T)\). If \(Z\) is constant there is no traversal.

Now suppose the top level is reached and take the last segment from \(T/4\) to \(T\) lying entirely between those levels. Without a traversal it falls into at least one of the following alternatives.

* On the entire segment \(|\Re Z|\le C_1+1\). Then the moduli are comparable and \(\exp(X+Y)\) cannot be positive real. Otherwise \((\alpha-\eta)(\beta-\bar\eta)\) is positive real, so \(|\Im S|=O(1)\) since \(\alpha\beta\) differs from this product by \(O(M)\) and its modulus is comparable to \(M^2\). By (7) the potential parts both have modulus less than one, incompatible with the two planes having unit product. Thus \(X+Y\) stays in a horizontal strip of width \(2\pi\), despite its real displacement \(3T/4\).
* Throughout the segment \(\Re Z\ge C_1\) or throughout \(\Re Z\le-C_1\). In the former case the larger coordinate is \(\alpha\), with \(|\beta|\le C e^{-C_1}|\alpha|+C\) with absolute fixed constants independent of \(C_1\). The plane magnitudes and (6) force
\[
          k|\Re(\alpha-\beta)|/2
                \le C+\log N_*+C\sqrt{M(1+l)} .
\]
For \(C_1\) sufficiently large and then \(T\) large this gives \(|\Re(\alpha-\eta)|<|\alpha-\eta|/2\). Hence \(X\) remains in a horizontal strip of bounded width, while \(\Re X\) starts at most \(T/4\) and ends at least \(T/2\). In the other case use \(Y\).

The strip estimates and the preceding exceptional probabilities prove (13).

Let \(g\) be the exterior Green function with pole at infinity for the complement of \(K\), normalized by \(g(\alpha)=\log|\alpha|+O(1)\) at infinity. It is positive harmonic with zero continuous boundary values. For instance invert about a point inside the excluded disks and take the ordinary Green function at the image of infinity in the bounded smooth domain. Then
\[
                   G=g(\alpha)+g(\bar\beta)
\]
is positive harmonic on the covering disk and \(G-U_0\) is bounded. Optional stopping at the preceding level or exit gives the starting value as its expectation, since the stopped process is bounded and has almost sure limits. By (13) the contribution of the paths stopped at the top tends to zero. Monotone convergence on the increasing events of exit without reaching the top shows that the expected terminal value of \(G\) equals its strictly positive initial value. Accordingly one coordinate reaches its section boundary with the other still in the open fluid with positive probability.

### 6. Obtaining and resolving a second root

The distribution of the hitting coordinate on its section boundary on this event is absolutely continuous with respect to arclength. Indeed its planar Brownian image reaches the boundary at the first hit, possibly in a restricted event. The unrestricted first-hit law is harmonic measure, absolutely continuous on these smooth curves by the Green function representation (or invert into a bounded smooth domain; a single point is polar). Up to interchange and conjugation assume the hitting coordinate is \(\alpha\). At each such terminal pair one can use a small simply connected product of a one-sided collar chart and an interior disk, avoiding \(\alpha+\beta=0\). The path eventually stays there. There are countably many local determinations on a countable cover by these charts, by second countability or countability of the fundamental group. The limits are simultaneous zeros of a smooth one-sided determination by Section 2.

The second component has finite order \(m'\ge1\) as a function of \(\beta\) at each such contact by the edge nonidentity in Section 2. At a point of order \(m'\) its \((m'-1)\)-st \(\beta\) derivative has a simple zero. The smooth implicit function theorem gives a graph \(\beta=D(\alpha)\) smooth to the boundary and holomorphic inside (use a smooth local extension for the real implicit theorem). Every nearby contact of this same order and determination lies on that graph. Countable charts for each order suffice. Thus there is a chart in which simultaneous vanishing on this graph holds on a set of positive edge arclength. It follows that the two compositions vanish on a one-sided neighborhood. Indeed one can map a half-disk conformally to a local chart, smoothly up to the edge with nonzero derivative. Use a positive harmonic function with zero values on the arc and smooth positive data away from it on a smooth local subdomain, the Hopf lemma and its harmonic conjugate. A bounded holomorphic function continuous to the edge with zero values on a subset of positive length vanishes identically by Jensen's inequality on mapping to a disk: the negative part of its log modulus would otherwise have unbounded integral by Fatou. Use a smaller edge portion away from the corners.

In a neighborhood of a fixed point \(a\) of this arc start at the real corner \((a,\bar a)\) with the physical pair. Connect \(\bar a\) in the \(\beta\)-plane to \(D(a)\) by a simple smooth path entering \(\bar E\) (the conjugated fluid), meeting the boundary only at its start, and avoiding \(-a\). This is possible since \(\Re a\ne0\). Use a narrow simply connected bounded tube \(T\) about the path, having a short smooth initial boundary arc on \(\partial\bar K\), containing a disk about \(D(a)\) and with closure avoiding \(-a\). It may be chosen smooth, with uniformly bounded lengths of interior paths from a fixed point and standard smooth collar charts. Shrink the first-coordinate neighborhood as needed. Sections 1 and 2 give the continuation from the physical corner on the product of the one-sided neighborhood with \(T\), smooth to its relevant edges, with no singularity from \(\alpha+\beta=0\).

For the meridian equation \(U_{rr}+r^{-1}U_r+U_{zz}+k^2U=0\) put \(\psi=\sqrt r\,\mathcal U_{\rm corner}\) on this product, with either fixed determination of the square root. Thus
\[
 \psi_{\alpha\beta}=V(\alpha,\beta)\psi,\qquad
                 V(\alpha,\beta)=-\frac14\left(k^2+\frac1{(\alpha+\beta)^2}\right).
\]
The real zero is \(\psi(a,\bar a)=0\) along the real edge. By (5), the simultaneous zero on the graph is a zero of \(\psi-H\) with \(H=-\sqrt r\,H_0/m_0\) holomorphic on a full neighborhood of the terminal pair and satisfying \(H_{\alpha\beta}=VH\). Only its germ at that end is needed. The letter \(H\) in these local equations denotes this correction. All choices are fixed on a smaller chart.

Let \(A(t)\) parametrize the real edge by the inverse of the conformal flattening used in this section, with the upper half-disk mapping to \(E\), so \(A'(t)\ne0\). From now on \(A,B,D\) denote functions of this parameter, with \(B(t)=\overline{A(\bar t)}\) holomorphic in the lower half-disk and smooth up to the interval, and \(D(t)\) denoting \(D(A(t))\) holomorphic on the upper side. On the interval put
\[
 Y(t,\beta)=\psi(A(t),\beta),\qquad
       P=Y_\beta(t,B),\quad Q_*=(Y-H(A,\cdot))_\beta(t,D).
\]
We have \(Y(t,B)=0,\ Y(t,D)=H(A,D)\). In all profiles \(\beta\in T\). Differentiation and the differential equation give, on the real interval,
\[
 \begin{split}
 \dot Y(t,\beta)&=-\dot B P+\dot A\int_B^\beta V(A,b)Y(t,b)\,db,       \tag{14}\\
       L\dot A+Q_*\dot D &=P\dot B,\\
              L&=\int_B^D V(A,b)Y(t,b)\,db-H_\alpha(A,D).              \tag{15}
 \end{split}
\]
A dot means derivative in \(t\). In particular (14) is an equation for the **whole** analytic profile, with a known lower-side input \(B(t)\). Neither \(Y\) nor \(A\) is assumed extendible across the real edge.

Shrink to an interval where \(P\ne0\) and \(\det(P,\dot P)\ne0\), the determinant being over the two components. This can always be done inside any open interval. The vector \(P\) on the real edge is a common nonzero scalar times the two conormals \(q,\bar q\), because the tangential derivatives vanish and the coordinate derivatives are complex linear combinations of the real derivatives. The actual conormal cannot vanish on an open arc by zero extension and Cauchy uniqueness. Nor can its phase modulo \(\pi\) be constant there, since that would give zero Cauchy data for a fixed real quadrature of the true field, impossible from the axial plane at infinity. The derivative of the projective ratio therefore does not vanish identically on any regular interval.

We now solve for \(\dot A,\dot D\) by formulas involving only \(A,D,Y\) and the known \(B,\dot B\). All formulas used will have nonvanishing denominators after shrinking to an open subinterval.

* If \(\det(L,Q_*)\ne0\) somewhere, use (15) directly.
* Otherwise \(P,L,Q_*\) are collinear by (15) and \(\dot B\ne0\). If \(Q_*\) is not identically zero, choose an interval on which it is nonzero. Write \(\pi\) for a common affine projective coordinate for \(P,Q_*\), a quotient of components with nonzero denominator. By (14), (15) and vanishing of the fields at the two roots,
\[
             \dot P=Y_{\beta\beta}(B)\dot B,\qquad
             \dot Q_*=(Y-H)_{\beta\beta}(D)\dot D.
\]
For the second identity the mixed derivative at \(D\) is \(V(A,D)(Y(D)-H(A,D))=0\). Differentiating \(\pi(P)=\pi(Q_*)\) gives
\[
       \dot D=
       \frac{d\pi_P(Y_{\beta\beta}(B))\dot B}
            {d\pi_{Q_*}((Y-H)_{\beta\beta}(D))}.                     \tag{16}
\]
The numerator is nonzero by the projective variation, hence so is the denominator. If instead \(Q_*\equiv0\) on the interval, take the least order \(j\ge2\) of the second component of \(Y-H\) in \(\beta\) along these roots, shrinking so that its \(j\)-th derivative is nonzero. The finite order follows from Section 2 since \(Y-H\) equals the selected pair times a nonvanishing scalar. All lower derivatives of that component vanish along the interval. Differentiating its \((j-1)\)-st derivative gives \(\dot D=0\), because \(\partial_\alpha\partial_\beta^{j-1}(\psi-H)=\partial_\beta^{j-2}(V(\psi-H))\) has zero second component there.
* With \(\dot D\) now known in the collinear case, if \(L\ne0\) somewhere use a nonzero coordinate of (15). Otherwise \(L=0\) on the interval. Differentiate this identity by (14). The endpoint terms at \(D\) cancel against \(H_{\alpha\beta}(A,D)\dot D\), and the one at \(B\) vanishes. The result is
\[
 \begin{split}
      N\dot A &= P\dot B\,J,\\
      N &=\int_B^D\left[V_\alpha(A,b)Y(b)
                +V(A,b)\int_B^b V(A,c)Y(c)\,dc\right]db-H_{\alpha\alpha}(A,D),\\
      J &=\int_B^D V(A,b)\,db
            =-\frac{D-B}{4}\left(k^2+\frac1{(A+B)(A+D)}\right).
 \end{split}                                                        \tag{17}
\]
If \(J\ne0\) somewhere, a nonzero coordinate of \(N\) gives \(\dot A\). Finally if \(J\equiv0\), then \(D\ne B\) because one is in the fluid and one on its boundary, so differentiate \((A+B)(A+D)=-1/k^2\). The coefficient \(2A+B+D\) of \(\dot A\) either is nonzero somewhere or vanishes on the interval. In the latter case simply differentiate \(2A+B+D=0\). Both give \(\dot A\). This covers negative as well as positive signed radii.

### 7. Actual continuation from the profile equation

On the chosen interval use the specific formulas just obtained, retaining only the selected scalar equations needed to solve for the two velocities. Together with (14) they give an ordinary differential equation for \((A,D,Y)\) in
\[
       \mathbb C^2\times\{Y\in C^4(\overline T;\mathbb C^2):
                                      Y\text{ holomorphic in }T\}.
\]
This is a complex Banach space in the usual norm. The real-edge solution is smooth in \(t\) with values in this space. Every operation on the right is holomorphic in the unknowns near the selected data, including evaluation of the profile jets at the moving **interior** \(D\) by Cauchy's formula. Integration in the tube is bounded as a primitive with fixed interior base point in the indicated norm, by bounded path lengths and differentiation of the primitive. Subtracting its value at \(B\) supplies a moving lower endpoint. The evaluations at \(B\) up to order two are bounded linear functionals, continuous in operator norm to the edge by the spare derivatives and the smooth chart. Their dependence on \(t\) is holomorphic on the open lower half-disk, since \(B(t)\) is then interior to the tube after shrinking. The same holds for the known \(\dot B\). Hence the right-hand side is continuous up to the interval, holomorphic in the lower half-disk and uniformly bounded and Lipschitz in a small ball of the unknowns there, by the explicit operations and nonzero denominators.

Center the parameter at a chosen interior point of the interval. With the actual initial values there, successive integral iteration along straight segments from zero in the closed lower half-disk is a contraction on a sufficiently small disk in the space of continuous functions holomorphic inside, in a small closed ball about the constant initial vector. Integration preserves that space, by primitives in the interior and continuity to the edge. On the real interval uniqueness of the ordinary integral equation gives exactly the original solution. Thus \(A(t)\), already holomorphic above, has a matching holomorphic extension below and is holomorphic across by Morera. Its derivative is nonzero. This gives a real analytic arc on the actual meridian and therefore an open real analytic physical wall patch. This proves the assertion about a common zero curve.


