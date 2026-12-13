# Continuing the actual one-plane field along expanding noncircular Dirichlet curves

## Statement

Fix the original \(k,d,p=e^{ikd\cdot x}\) and a real plane \(d\cdot x=z_0\). Use polar coordinates \(X=r e_\theta\) in this transverse plane about a point fixed for the comparison. Let an original obstacle have outer planar rim \(r=g(0,\theta)>0\): the entire region \(r>g(0,\theta)\) on this real plane is in its true exterior and every rim point is on its wall. Near the rim assume its wall is real analytic and has equation \(r=\gamma(\theta,z)\). Assume that \(\gamma(\theta,z_0-iy)\) for small \(y\) extends to a positive real function \(g(y,\theta)\) jointly real analytic in a neighborhood of \([0,\infty)\times S^1\) with \(|g_y|<1\). These geometric conditions concern just this rim; other wall portions and the body's topology obey the original conditions.

On \(y\ge0,\ r>g(y,\theta)\) take the classical exterior Dirichlet solution of
\[
 u_{yy}-\Delta_X u-k^2u=0,\qquad
 (u,u_y)|_{y=0}=(U(X,z_0),-i\partial_z U(X,z_0)),
\]
where \(U\) is the original physical total in its fluid. The solution exists on every finite time interval and agrees near zero with the continuation \(U(X,z_0-iy)\). For **every** real analytic observation curve \(r=h(y,\theta)>g(y,\theta)\) with \(|h_y|<1\), the trace \(y\mapsto u(h(y,\theta)e_\theta,y)\) is real analytic as an \(L^2(S^1)\)-valued function on each finite interval. It suffices for each \(g,h\) to have the stipulated regularity and strict bounds on the interval in question and slightly beyond its ends.

For two such original obstacles with the *same plane, polar origin and original measured column*, their two continued solutions agree everywhere at \(r\ge\max(g_1,g_2)\), for all \(y\ge0\). In particular, wherever \(g_1<g_2\), the first solution vanishes exactly on the second curve in the sense of the Dirichlet trace (no simplicity or exclusivity of its zeros is asserted). Curves need not be circular, concentric level sets of one meridian coordinate, or ordered at earlier times.

## Proof

Use the actual elliptic analytic regularity for homogeneous Dirichlet data on the analytic rim, and analytic continuation through that rim by its Cauchy data. Near any compact part of the real exterior slice including the rim we can take a common complex neighborhood after shrinking: overlapping local germs agree on the original fluid side, and the real slice has a single embedded outer graph. For large transverse radius the physical scattered layer on an enclosing real sphere has a uniform fixed-width complex neighborhood, with bounded first derivatives (and Cauchy bounds on smaller widths). The outgoing square-root branch there is fixed by its positive real distance; for large real radius bounded complex perturbations change that distance by a bounded amount. The incident plane has these uniform bounds too. Thus for sufficiently small \(y\) the stated continuation in the slightly moving real transverse exterior is genuine and satisfies the hyperbolic equation by substitution. It vanishes on the moving rim by holomorphic continuation of the wall graph. This gives all initial Dirichlet compatibility conditions. Any needed finite number of spatial derivatives has the same uniform bounds after shrinking the complex width.

We show time analyticity of the trace without assuming an analytic wave theorem at glancing rays. Work up to any finite \(T\). Introduce a fixed exterior reference disk using \(x=(1+\eta)e_\theta,\ \eta\ge0\). Fix \(0<e<\min_{[0,T]\times S^1}(h-g)\), retaining a margin beyond endpoints. Let \(\psi\) be smooth nondecreasing, zero at 0, equal to 1 on \([1,\infty)\), \(0\le\psi\le1\). The radial coordinate map \(\Phi(y,x)=r(y,\eta,\theta)e_\theta\) with
\[
 r=e\eta+g(y,\theta)+\psi(\eta)\,[h(y,\theta)-e-g(y,\theta)]
\]
maps the fixed exterior smoothly and bijectively onto the moving exterior; the radial derivative is at least \(e\). The boundaries \(\eta=0,1\) map exactly to \(g,h\). Its physical velocity is the convex combination of \(g_y,h_y\) in the radial direction, so its modulus stays strictly less than one on the compact time interval, uniformly in space. In Cartesian reference coordinates the spatial differential, its inverse and their required derivatives are uniformly bounded: \(r\) is bounded below near the circle and is \(e\eta+h-e\) for \(\eta\ge1\). They are analytic in time with uniform derivative bounds in every fixed finite spatial coefficient norm. This follows directly from the compact joint analytic functions \(g,h\), the explicit mapping, uniform invertibility and Cauchy estimates in time. The function \(\psi\) need not be analytic in space.

Multiply the pulled-back solution by \(w(x)=(1+|x|^2)^{-1}\) to put all actual initial jets in finite energy on this unbounded fixed domain. Write \(b=w(u\circ\Phi)\) with the time variable retained. Its equation has the form
\[
 b_{yy}+B(y)b_y+A(y)b=0,\qquad b|_{\eta=0}=0 ,
\]
where \(B\) is first order, \(A\) second order with real uniformly elliptic negative-Laplacian principal part. Indeed the physical time derivative is \(\partial_y-(D\Phi)^{-1}\Phi_y\cdot\nabla_x\), and the positive matrix for the spatial energy is \((D\Phi)^{-1}(I-\Phi_y\Phi_y^{\,t})(D\Phi)^{-t}\). The lower coefficients introduced by \(w\) are bounded since its logarithmic derivatives are bounded. For some \(C>1\) and every \(j\ge0\), the \(j\)-th time derivatives of \(B,A\) have norms at most \(C^{j+1}j!\) as maps \(H^1\to L^2,\ H^2\to L^2\), respectively. The principal space derivatives and first time derivatives needed in uncommuted energy are bounded as well.

We detail the energy and regularity argument. For \(b_j=\partial_y^j b\) use the square-root energy \(E_j\) with terms \(\|(b_j)_y\|_2,\|b_j\|_2\) and the gradient norm given by the positive spatial matrix. Uniformly in \(j\) the inhomogeneous Dirichlet estimate is \(E_j'\le C(E_j+\|F_j\|_2)\) when the equation for \(b_j\) has right side \(F_j\). Multiply by the conjugate time derivative and take real parts; the mixed first-order \(B\) term on the velocity introduces only its spatial divergence because that velocity has zero boundary trace. Integration by parts in the uniformly positive space part gives the derivative of the gradient energy plus bounded coefficient errors. These estimates use no sign favorable to the zeroth-order potential. Also the standard \(H^2\) Dirichlet elliptic estimate gives
\[
 \|b_j\|_{H^2}\le C\big(E_{j+1}+E_j+\|F_j\|_2\big).
\]
Indeed \(A b_j=F_j-(b_j)_{yy}-B(b_j)_y\). The fixed disk exterior admits the uniform \(H^2\) estimate with the extra \(L^2\) norm: flatten its compact smooth boundary on finitely many charts and use uniformly interior charts off the boundary, with bounded overlap, uniform ellipticity and bounded Lipschitz principal coefficients. The same uncommuted energy gives existence and uniqueness of the smooth compatible Cauchy solution on finite intervals. More explicitly, the fixed-domain inhomogeneous wave problem uses Dirichlet Galerkin approximation (or smooth finite-domain exhaustion and finite propagation); its energy bound passes to the weak solution. For higher regularity, time difference quotients with the differentiated compatible initial data give the successively commuted energy bounds, using the preceding elliptic estimate for lower spatial derivatives. At order \(m\) the only top-order feedback from commuting is bounded by \(C_m E_m\), as in the estimate below, and is absorbed by Grönwall. Spatial elliptic regularity then bootstraps smooth data and coefficients to each finite order. One can first work on truncated domains with smooth compactly cut off compatible data away from the artificial wall, and pass on finite cones for this smooth existence step. The weighted actual data themselves and their compatible jets have all the required finite spatial norms. This proves existence for each \(T\); choice of observer \(h\) in the parametrization does not change the physical exterior solution, by the fixed-domain energy uniqueness (or local uniqueness on cones). The original smooth solution near zero constructed above agrees with it.

For completeness, the bounds in derivative order giving actual analyticity are as follows. Put \(L_j=\|F_j\|_2,\ L_0=0\). Leibniz' rule and the elliptic estimate give
\[
 L_m\le\sum_{j=1}^m {m\choose j} C^{j+1}j!
       (E_{m-j+1}+E_{m-j}+L_{m-j}) .
\]
At time zero \(\sum E_j(0)s^j/j!\) converges for some \(s>0\). Indeed use the actual local holomorphic field near the real plane, the map \(\Phi\) analytic in time uniformly with its spatial differential, and the factor \(w\) for \(L^2\) integrability. This gives a single complex time width at \(y=0\) for the weighted \(H^1\)-valued germ, and its first time derivative has a possibly smaller such width. Apply Cauchy estimates. Define \(E^{[n]}(y,s)=\sum_{j=0}^n E_j(y)s^j/j!\) and \(L^{[n]}\) similarly. For all sufficiently small positive \(s\) the last inequality summed up to \(n\) gives
\[
 L^{[n]}\le C' s(\partial_s E^{[n]}+E^{[n]}+L^{[n]}).
\]
Here the leading \(s\) comes from at least one derivative hitting a coefficient and no energy above order \(n\) enters the truncated sum. Shrink \(s\) to absorb the last term. The energy differential inequality now implies
\[
 \partial_y E^{[n]}\le C_1 E^{[n]}+C_1s\,\partial_s E^{[n]} .
\]
Along \(s=s_0e^{-C_1y}\) all finite sums stay bounded independently of \(n\) up to \(T\). Square-root energies at zero can be understood by the integrated inequality or their upper Dini derivatives. This proves \(\|b_j(y)\|_{H^1}\le M_T j!s(T)^{-j}\) uniformly, hence time analyticity in \(H^1\) by Taylor's formula. The trace \(H^1\to L^2\) on the fixed interior circle \(\eta=1\) is bounded. On that circle \(w\) is a fixed positive constant. This proves the trace assertion.

For two obstacles put
\[
 h_\epsilon=\tfrac12\big(g_1+g_2+\sqrt{(g_1-g_2)^2+\epsilon^2}\big)+\epsilon,\qquad \epsilon>0 .
\]
This is strictly outside both graphs, and its time derivative is a convex combination of their two time derivatives, hence subluminal on each finite interval. The same holds for \(h_\epsilon+l,\ l\ge0\). At \(y=0\) the real points on any such observation curve lie in the common fluid reachable radially from infinity along the plane. Equality of the physical columns gives equality throughout that component by Rellich and unique continuation. Compactness of the curve and its positive margins imply equality of the corresponding complexified germs and hence equality of the moving-curve traces for sufficiently small \(y\). The two analytic \(L^2(S^1)\) traces must coincide on the whole time interval. The solutions are smooth, so these equalities are also pointwise in angle. Letting \(\epsilon\downarrow0\) proves equality at \(\max(g_1,g_2)+l\) for every \(l\ge0\), including the appropriate one-sided boundary values. This yields all the conclusions.

