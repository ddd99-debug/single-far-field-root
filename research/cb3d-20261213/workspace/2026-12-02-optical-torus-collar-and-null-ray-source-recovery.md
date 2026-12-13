# Null coordinates, the positive-width Cauchy problem, and a real-source test for a general analytic torus

## Geometric statement

Let \(\Gamma\) be a compact real-analytic embedded torus in \(\mathbb R^3\); its embedding and either complementary topology may be knotted. Give it the normal towards the unbounded component. There are real-analytic collar coordinates \((\alpha,\phi)\), \(\alpha\) complex-valued and \(\phi\in\mathbb R/2\pi\mathbb Z\), whose image contains a product of an annulus about the unit circle and the full \(\phi\)-circle, with the following properties:
\[
 |\alpha|=1\text{ on }\Gamma,\qquad
 \nabla\alpha\cdot\nabla\alpha=0,\qquad
 \partial_\nu|\alpha|>0\text{ on }\Gamma.                           \tag{1}
\]
The dot denotes the Euclidean bilinear product after complexification. Write \(\beta=\alpha^\#\) for the holomorphic complexification of its real-ambient conjugate. The inverse real coordinate map has holomorphic local inverses \(X(\alpha,\beta,\phi)\) on a uniform neighborhood of the compact real parameter torus, with periodic matching of charts.

Consider in these coordinates a wall \(\Gamma_f\) given by \(\alpha=f(e^{i\theta})\), with all \(\phi\), and the nested leaves \(S_l\) given by \(\alpha=f(e^{-l+i\theta})\), \(0\le l\le\tau\). Here \(f\) is holomorphic and regular univalent on \(e^{-\tau}<|w|<R\), \(R>e^\tau\), extends as a regular \(C^2\) embedding on the inner edge and preserves the outward side. Work in sufficiently thin collars with uniform \(C^2\) bounds, a positive lower bound on \(|wf'(w)|\), and uniformly embedded leaves in a small \(C^1\) neighborhood of \(\Gamma\). In particular the leaves have a common tubular radius and bounded curvature. These conditions hold in a sufficiently small fixed \(C^2\) annular chart about the identity \(f(w)=w\), including on the inner edge. Let \(K\) be the bounded closed side of \(S_\tau\).

Suppose a true single-plane Helmholtz field vanishes on \(\Gamma_f\) and has complexified transverse Cauchy data holomorphic on \(|\operatorname{Im}\theta|<\tau\), \(|\operatorname{Im}\phi|<B\), with the usual bounds on smaller closed substrips. Take \(B>0\) smaller than the fixed holomorphic angular width of the coordinates and take \(\tau\) sufficiently small compared with \(B\) and the uniform geometry. Then the physical field admits a single-valued real Helmholtz continuation to \(\mathbb R^3\setminus K\). The width condition for this step is independent of the frequency; the Cauchy-data norms can depend on it. If \(f\) has no holomorphic continuation on any open subarc of \(|w|=e^{-\tau}\), the continued physical branch has no local extension across **any individual real point** of \(\partial K\). The set of points reached by continuing measured real Helmholtz germs from infinity is exactly \(\mathbb R^3\setminus K\). Every original smooth body with connected own exterior giving these same data contains \(K\) in its material closure. The argument below concerns core recovery. Additional complex zero surfaces in the recovered open region require a separate argument to decide complete obstacle uniqueness.

## Construction of the optical collar

Choose global real-analytic angular coordinates \((\theta,\phi)\) on \(\Gamma\). For the existence of an analytic choice, begin with a smooth diffeomorphism to the standard torus. Extend the two pairs of its real circle components smoothly to a compact ambient neighborhood and approximate them in \(C^1(\Gamma)\) by real analytic functions, for instance by Gaussian convolution of smooth compact ambient extensions. Normalize each pair to unit length. The resulting analytic map remains a local diffeomorphism and is homotopic to the original map through close maps, so it is a one-sheeted covering. Extend \(\phi\) to the collar by analytic normal projection. Only local angle lifts are needed and they differ by integral multiples of \(2\pi\).

Solve the complex Euclidean eikonal equation with boundary data
\[
 \alpha|_\Gamma=e^{i\theta},\qquad
 \partial_\nu\alpha=e^{i\theta}|d_\Gamma\theta|.
\]
The tangential bilinear squared length of \(\nabla_\Gamma e^{i\theta}\) is \(-e^{2i\theta}|d_\Gamma\theta|^2\), and \(d_\Gamma\theta\) never vanishes. In normal coordinates the derivative of the eikonal equation with respect to the unknown normal derivative is \(2\partial_\nu\alpha\ne0\). The analytic implicit function theorem and first-order Cauchy–Kowalevski give a unique local analytic solution on the specified branch. Cauchy uniqueness glues the solutions on a uniform collar by compactness. At the wall, \((\log|\alpha|,\arg\alpha,\phi)\) has invertible real derivative with the prescribed sides. Shrinking the collar gives a global tubular coordinate diffeomorphism through both sides. This follows also by lifting small intervals in the logarithmic radial coordinate while keeping the two angles fixed, using the smooth inverse derivative and compactness. Analytic inverse charts extend holomorphically with uniform margins after another shrinking, and agree by analytic uniqueness. Equation (1) implies that \(a=\operatorname{Re}\nabla\alpha\), \(b=\operatorname{Im}\nabla\alpha\) are perpendicular and of the same positive length in this real collar. Consequently \(g^{\alpha\beta}=\nabla\alpha\cdot\nabla\beta=2|a|^2>0\) there and is bounded away from zero on a sufficiently thin complex neighborhood.

## Characteristics and the two angular variables

In \((\alpha,\beta,\phi)\) the principal part of the Euclidean Laplacian is
\[
 2g^{\alpha\beta}\partial_{\alpha\beta}
 +2g^{\alpha\phi}\partial_{\alpha\phi}
 +2g^{\beta\phi}\partial_{\beta\phi}
 +g^{\phi\phi}\partial_{\phi\phi}.
\]
The pure characteristic second derivatives are absent by (1) and its conjugate. The first-order coefficients are analytic as well. Fix real \(\theta\) and substitute
\[
 \alpha=f(e^{i\theta+x}),\qquad
 \beta=f^\#(e^{-i\theta+y}),\qquad
 T=-(x+y)/2,\quad S=(x-y)/2 .
\]
The \(xy\) coefficient stays nonzero. After division the equation has the form
\[
 P_{TT}-P_{SS}
 =a_+\partial_\phi V_+ +a_-\partial_\phi V_-+
   a_0\partial_\phi W+b_+V_++b_-V_-+b_0W+c_k P,                  \tag{2}
\]
where \(V_\pm=P_T\pm P_S,\ W=P_\phi\). The \(a\)'s and the \(b\)'s depend on the coordinate geometry. The \(k^2\) term belongs only to the zeroth-order coefficient \(c_k\). The initial data at \(T=0\) are \(P=W=0,\ V_\pm=h(\theta-iS,\phi)\). The transverse derivative \(h\) of a zero Dirichlet field is the genuine normal derivative times the normal component of the coordinate velocity. For a small deformation of the base wall this component is real nonzero and its analytic coordinate expression has a uniform nonzero branch on thin enough strips.

With \(Y=(P,V_+,V_-,W)\) turn (2) into a first-order system with constant characteristic velocities \(0,-1,1,0\) in \(S\). Its \(V_\pm\) equations are \((\partial_T\mp\partial_S)V_\pm=\operatorname{RHS}(2)\); its other equations are \(P_T=(V_++V_-)/2\) and \(W_T=\partial_\phi(V_++V_-)/2\). Thus the right hand side is \(A\partial_\phi Y+D_kY\), where a row-sum bound \(M_1\) for \(A\) uses only the geometry. The identities defining \(W\) and \(V_\pm\) follow from this system: \(W-P_\phi\) and \(P_S-(V_+-V_-)/2\) have zero \(T\)-derivative and zero initial data.

For the backward characteristic simplex from \((T,S)=(l,0)\) every point satisfies \(0\le T\le l,\ |S|\le l-T\). Hence \(|x|,|y|\le l\) on the real simplex. For \(l<\tau\) small complex neighborhoods of this entire integration set stay in the allowed meridian domain. Uniform positive complex \(\phi\)-width follows from the compact analytic collar and the smallness of \(\tau\), since \(f\) has no \(\phi\)-dependence. One may first choose a fixed smaller \(B\) for these coefficients and then reduce \(\tau\). All complex arclength derivatives of the rough inner edge are unnecessary; the coefficients stay bounded through it by the specified finite derivative bounds on \(f\).

Iterate the characteristic integral for the first-order system. Each word of \(m\) angular derivative factors and \(p\) multiplication factors has integration volume \(|T|^{m+p}/(m+p)!\), including for complex affine time segments. Translations of \(S\) are taken along one of the four constant characteristic speeds. They stay in the same cone. Across the \(m\) derivative factors spend angular width \(\delta/m\) per factor. Cauchy's estimate acts on the entire prior product, including previous coefficients. The binomial number of words then gives the majorant
\[
 \|Y_0\|
  \left(\sum_{m\ge0}\frac{(M_1m|T|/\delta)^m}{m!}\right)
     \exp(M_0(k)|T|),                                                 \tag{3}
\]
where \(M_0(k)\) is a row-sum bound on \(D_k\) on a slightly larger input strip. Thus \(\delta>e M_1|T|\) suffices. Small enlargements for complex \(T,S,\theta\) are possible at every \(l<\tau\) when \(B>eM_1\tau\) with strict margin. Normal convergence gives holomorphic solutions, and shrinking the strips once more justifies differentiation in the integral equations. The zero-wall Cauchy data identify the local solution with the genuine physical germ by analytic Cauchy uniqueness. It glues all along the real collar: the base angle and \(S\) enter through \(\theta-iS\), and all coefficients and data have the prescribed angle periodicities. Gluing to the genuine exterior gives the first claim.

## The physical null line through a specified real inner point

Proof of noncontinuation needs a complex continuation of the genuine scattered field to a mixed pair of meridian coordinates. Keeping an arbitrary third coordinate fixed need not trace a Euclidean null straight line. Allowing that coordinate to vary yields a direct test with the three-dimensional outgoing Green kernel.

Fix an inner-edge parameter \((\theta,\phi_0)\). Put \(w_l=e^{-l+i\theta}\), \(d_l=w_l f'(w_l)\), and let \(p_l\) be the real point of \(S_l\) with \(\alpha(p_l)=f(w_l)\) and \(\phi(p_l)=\phi_0\), \(0\le l\le\tau\). Write \(N_l=\nabla\alpha(p_l)=a_l+i b_l\) and \(L_l=|a_l|=|b_l|>0\). In the fixed complexified ambient geometry use the straight line
\[
                         X=p_l+sN_l .
\]
On this line \(\alpha(X)=\alpha(p_l)\) exactly. Indeed the complex integral curve of \(\nabla\alpha\) has second derivative
\((\operatorname{Hess}\alpha)\nabla\alpha=\nabla(\nabla\alpha\cdot\nabla\alpha)/2=0\). At \(s=0\),
\(\partial_s\beta=2L_l^2>0\). The analytic inverse theorem uniformly in the compact real collar therefore gives a unique small \(s_l\) satisfying
\[
                 \beta(p_l+s_l N_l)=\overline{f(e^{l+i\theta})}
                                      = f^\#(1/w_l).
\]
No inverse of \(f\) across its inner edge is used. Since
\(f(e^{l+i\theta})-f(e^{-l+i\theta})=2l d_l+O(l^2)\),
\[
                   s_l=\frac{l\overline{d_l}}{L_l^2}+O(l^2).
                                                                    \tag{4}
\]
The constants are uniform in the closed parameter family with the geometric bounds above. The endpoint at \(l=\tau\) uses the \(C^2\) inner values of \(f\) and the original analytic optical chart.

Write \(s_l N_l=E_l+i V_l\) with real vectors. Then \(E_l\perp V_l\) and \(|E_l|=|V_l|=O(l)\). For \(l>0\) both are nonzero at sufficiently small \(\tau\) by (4). The real points \(y\) satisfying \((X_l-y)\cdot(X_l-y)=0\), \(X_l=p_l+s_lN_l\), form the circle
\[
             y=p_l+u E_l\ \pm\sqrt{u(2-u)}\,|E_l|\,e_l,
                 \qquad 0\le u\le2 ,
                                                                    \tag{5}
\]
where \(e_l\) is a unit vector perpendicular to \(a_l,b_l\); the circle at \(l=0\) is the singleton \(p_0\). The outward normal covector for the real leaf \(S_l\) at \(p_l\), before normalization, is
\[
                 n_l=\operatorname{Re}(N_l/d_l).
\]
For the inner endpoint this is defined by its one-sided regular derivative. It annihilates \(e_l\), is uniformly bounded above and below in length, and (4) gives \(n_l\cdot E_l=l+O(l^2)\). Indeed \(\operatorname{Re}(sN_l)\cdot\operatorname{Re}(tN_l)=L_l^2\operatorname{Re}(s\bar t)\). Use the outward signed distance to the individual real leaf \(S_l\), which has a uniform bounded Hessian on a common thin tube. For every \(y\) in (5), \(|y-p_l|^2=2u|E_l|^2\). Taylor's estimate gives
\[
 \operatorname{sdist}_{S_l}(y)
      =u\,\frac{l+O(l^2)}{|n_l|}+O(u l^2)>0
                       \qquad(0<u\le2,\ 0<l\le\tau).                \tag{6}
\]
The constants are uniform, so a single sufficiently small \(\tau\) works. The uniform tube required here follows from the compact base embedded surface and uniform \(C^2\) bounds and small \(C^1\) graph displacements of the leaves. In a fixed finite graph atlas the local normal map has a uniform tube from the curvature bound and local graph estimates; compact separation controls pairs away from these local charts.

In particular the union of the real characteristic circles for \(0\le l\le\tau\) is compact, lies in \(\mathbb R^3\setminus K\) except at \(p_\tau\), and is disjoint from every other point of \(K\). This conclusion uses the sign in (6) also at the inner endpoint. The vanishing first-order contribution in the \(e_l\) direction is needed arbitrarily close to \(u=0\).

## The outgoing kernel at the mixed endpoint

Suppose the physical branch had a real Helmholtz extension at the one point \(p_\tau\). It glues to the branch on the complement of \(K\), since the outside half-neighborhood of this \(C^2\) surface is connected. The compact set not covered by the enlarged open domain is disjoint from the entire compact family (5). Multiply the continued scattered field by a smooth cutoff equal to zero near the former compact set, equal to one near every circle (5), and equal to one outside the original wall and on a neighborhood of it. The cutoff field, extended by zero, is a global outgoing function. Its negative Helmholtz residual is a smooth compact source missing all the real circles and the original wall. The free outgoing potential of that source equals the cutoff field by uniqueness.

Continue this representation along the path \(X_l\), starting from its physical germ at the real wall point \(p_0\). For real source points \(y\) the squared distances \((X_l-y)\cdot(X_l-y)\) never vanish by (5)–(6). Compactness supplies finite subdivisions along which square roots can be continued smoothly in \(y\) near the compact source support and holomorphically in \(X\) near the current target. The genuine \(e^{ik\sqrt{(X-y)^2}}/(4\pi\sqrt{(X-y)^2})\) integral therefore supplies analytic germs all the way to the endpoint, with arbitrary source density and no angular symmetry. There is no need to return a transported square root to its principal branch at the end. Add the true entire incident plane. The endpoint germ \(\Psi(\alpha,\beta,\phi)\) is nonzero, since the nontrivial initial germ was continued along a chain of connected overlapping domains.

Put \(w_*=e^{-\tau+i\theta}\), \(h(w)=f^\#(1/w)\). This \(h\) is holomorphic through \(w_*\), with nonzero derivative, by the margin \(R>e^\tau\). The zero wall initially gives \(\Psi(f(w),h(w),\phi)=0\) as a holomorphic identity in both \(w,\phi\), by uniqueness from its real two-parameter trace. Transport this identity along the path \((w_l,\phi(X_l))\) for \(l<\tau\). The azimuthal parameter may be complex along the path. At each point one has an open parameter neighborhood; adjacent neighborhoods transport the identity by holomorphic uniqueness. At the final coordinate polydisk, continuity of \(f\) up to the circle and of \(\phi(X_l)\) puts a product of a one-sided \(w\)-cap and an open \(\phi\)-disk in its preimage. The identity persists there. Choose a fixed \(\phi_c\) in this latter disk for which \(G(w,v)=\Psi(v,h(w),\phi_c)\) is a nonidentically-zero two-variable germ at \((w_*,f(w_*))\). Such a choice exists since \(\Psi\) is a nonzero three-variable germ and \(h\) is locally invertible. A preassigned azimuthal slice need not have this property.

Divide out the maximal common power of \(w-w_*\) to make \(G(w_*,\cdot)\) a nonzero germ. Its zero at \(f(w_*)\) follows by continuity from the one-sided graph. Weierstrass preparation yields a monic polynomial in \(v\) with holomorphic coefficients in \(w\) vanishing on that graph. Its square-free part over meromorphic one-variable germs has finitely many exceptional poles and discriminant zeros in a sufficiently small neighborhood. At a nearby nonexceptional point of the inner parameter circle the continuous value of \(f\) selects a simple root, furnishing a holomorphic extension of \(f\) through an open subarc. This contradicts the specified natural boundary and proves that no physical branch extension exists at \(p_\tau\).

Before the first contact with \(K\), every path of real Helmholtz germs from the far zone agrees with the already constructed single-valued solution. An extension at first contact would give exactly the excluded local physical extension. Conversely the complement of the bounded closed side of the inner embedded torus is connected. Hence the reachable set is the stated complement. If a second original smooth obstacle gives the same far field, its entire connected own exterior supplies real paths of analytic germs from infinity by Rellich and unique continuation. Thus its material closure contains \(K\).

The complexified Cauchy-data strip for the actual physical problem is a separate input. The continuation estimates (2)–(3) and the real-source obstruction (4)–(6) do not use a bound on the frequency, a symmetry of the material, a symmetry of the incident field, or a formal pointwise Schwarz reflection law.
