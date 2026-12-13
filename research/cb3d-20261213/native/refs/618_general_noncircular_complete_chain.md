# One axial plane distinguishes noncircular analytic outer rims with arbitrary analytic limiting profiles

## Statement

Fix the physical \(k>0\), unit direction \(d\), and the coefficient-one plane \(p=e^{ikd\cdot x}\). Use the original complete complex far field. Fix one transverse plane \(z=z_0\), \(z=d\cdot x\), and polar coordinates \(X=r e_\theta\) in it. Consider the original sound-soft CB materials with the following local rim geometry.

* The complete outer rim in this plane is a positive graph \(r=g(0,\theta)\) on the physical wall; every \(r>g(0,\theta)\) in the plane lies in the true fluid. Near this rim the complete wall has a real analytic radial graph \(r=\gamma(\theta,z)\). Its germ \(g(y,\theta)=\gamma(\theta,z_0-iy)\) has a real positive, real analytic extension on a neighborhood of \([0,\infty)\times S^1\), with \(|g_y|<1\).
* At infinity \(g(y,\theta)=y H(1/y,\theta)\), where \(H(s,\theta)\) is real analytic near \(\{0\}\times S^1\) and \(0<H(0,\theta)<1\) at every angle.

Every two members giving the same original column are the same obstacle. Their functions, their limiting speeds, and all the other portions of their smooth walls are unknown. There is no assumption that the two continued rims are ordered, transverse to each other, circular, or distinct to leading order. An admissible example of local rim data is
\[
 \gamma(\theta,z)=R(\theta)+a(\theta)
        \sqrt{1-(z-z_0)^2/b(\theta)^2},
 \qquad R(\theta)>0,\quad 0<a(\theta)<b(\theta),
\]
for arbitrary positive real analytic periodic functions as indicated. The rest of an actual body may be smooth and nonanalytic and of any compatible topology. This theorem is a comparison within the stated geometric class.

## Proof

We use two auxiliary results with their exact input hypotheses. By time-analytic-observation-on-moving-noncircular-dirichlet-curves.md, each true field gives a smooth wave \(u_j\) on \(r>g_j(y,\theta)\) with zero Dirichlet trace, time data \(U_j,-i\partial_z U_j\) at zero, and equation \(u_{yy}-\Delta_Xu-k^2u=0\). Equal original columns imply \(u_1=u_2\) for \(r\ge\max(g_1,g_2)\). The argument uses analytic moving observation traces in fixed exterior coordinates and applies to curves that cross. Also expanding-dirichlet-rim-conormal-cost-in-every-angular-sector.md proves, for each open angular arc \(I\) of either exterior wave, that
\[
 \liminf_{T\to\infty}T^{-2}\int_0^T e^{-ky}
   \int_{\partial H_{j,y},\theta\in I}(1-v_j^2)|\partial_nu_j|\,d\ell\,dy
       \ge k\int_I H_j(0,\theta)^2d\theta>0 .                       \tag{1}
\]
Here \(H_{j,y}\) denotes the enclosed planar set and \(v_j\) its outward normal speed. Its hypotheses follow on a compact time interval from the positive analytic graphs with \(|g_{j,y}|<1\), and at infinity by differentiating \(yH_j(1/y,\theta)\), with \(H_j(0,\theta)\) uniformly in \((0,1)\). The original far Cauchy data have the required decay relative to the fixed single plane. The proof of (1) uses only the whole-space positive retarded kernel and moving Dirichlet energy.

For large \(y\) both graphs have \(0<r<y\). Use hyperbolic coordinates \(y=e^q\cosh P,\ r=e^q\sinh P\), with transverse angle \(\theta\). In each time slice of \(q\) the spatial metric is \(h=dP^2+\sinh^2 P\, d\theta^2\). Each curve becomes \(P=p_j(s,\theta)\) for \(s=e^{-q}\). These are analytic near \(\{0\}\times S^1\): the equation is
\[
 \tanh P=H_j(s/\cosh P,\theta),
\]
whose \(P\)-derivative at \(s=0\), after moving the right side to the left, is strictly positive. The graphs and the chamber between them are contained in a fixed compact annulus \(0<p_*<P<p^*<\infty\); positive lower and finite upper bounds follow from compactness and the strict bounds on \(H_j(0,\theta)\). Their \(q\)-derivatives and the first fixed number of angle derivatives of those derivatives are \(O(e^{-q})\). At fixed angle and \(q\), the sign of \(r-g_j(y,\theta)\) near these curves agrees with the sign of \(P-p_j\); the derivative at fixed \(q\) is \(e^q(\cosh P-g_{j,y}\sinh P)>0\), also throughout the interval between them. Put \(w=p_2-p_1\).

If \(w\) is identically zero for all sufficiently large \(q\) and all angles, analyticity implies \(g_1=g_2\) for all real \(y\ge0\), and then the actual wall graphs at the rim coincide as germs. They are exposed to the unbounded common fluid along the exterior radial rays and have the same material side. The complete exposed-contact theorem, historical C033 carrying proof ea6128eca8aca5a3e794922fabfc5f129869ebbc, assertions 1–3, states that equal outward first contacts with parallel cooriented tangent planes for an actual matched pair force the entire containing wall components to coincide. The original connected complete walls and one-sided bounded materials consequently agree. This argument also allows any other topology away from the rim.

Otherwise, on the compact angular circle \(w(s,\theta)=s^m W(s,\theta)\) for some integer \(m\ge0\), with \(W\) analytic and \(W(0,\cdot)\not\equiv0\). That last analytic periodic function has only finitely many zeros. To treat crossings of any order and gaps tending to zero, we construct a bounded, uniformly Lipschitz time-dependent spatial vector field \(\beta\) near the chambers which transports both graphs and becomes small as \(q\to\infty\).

Here are the details of that construction. Around each zero of \(W(0,\theta)\) use a real angular coordinate. By Weierstrass preparation and the convergent Newton–Puiseux theorem for plane analytic curves, \(W\) there is an analytic unit times a finite product \(\prod_l(\theta-\zeta_l(s^{1/N}))\). Roots are counted with multiplicities, including complex conjugate pairs for positive real \(s\). These theorems apply to a polynomial in the one angular variable with convergent one-variable coefficients; a common positive integer \(N\) and the positive real ramified parameter suffice for all the finitely many charts. Write \(x_l(q)=\Re\zeta_l(e^{-q/N})\). The imaginary parts, all differences of real parts, and each individual real part relative to its limit are convergent real power series in \(e^{-q/N}\). Any one of these series \(h\) which is not identically zero satisfies \(|h'|\le C|h|\) for large \(q\), with prime denoting \(\partial_q\), by its first nonzero power. Distinct real parts therefore have a fixed ordering there; identify identical ones.

At their ordered angular positions prescribe velocities \(x_l'(q)\). Include two fixed chart endpoints of velocity zero and interpolate velocities linearly in angle on successive intervals. Take \(\beta^\theta=0\) outside the chosen disjoint charts. The resulting real field \(B=\beta^\theta\) tends uniformly to zero. Its angular slopes \((x_j'-x_i')/(x_j-x_i)\) are uniformly bounded by the series observation, also for endpoint neighbors. Its \(q\)-derivative at fixed angle is bounded: in a strip between adjacent positions the value is \((1-\lambda)x_i'+\lambda x_j'\), \(\lambda=(\theta-x_i)/(x_j-x_i)\); differentiating produces the interpolated accelerations minus that velocity times the bounded slope. The functions match continuously on all intervening curves. Thus \(B\) is jointly Lipschitz with uniform first derivative bounds. For each of the complex roots
\[
 |B-\partial_q\zeta_l|\le C\big(|\theta-x_l|+|\Im\zeta_l|\big)
                       \le 2C|\theta-\zeta_l|.
\]
Consequently \(D=\partial_q+B\partial_\theta\) satisfies \(|D w|\le C|w|\) everywhere, first by logarithmic differentiation off the real roots, then by continuity. Include the factor \(s^m\) and the analytic unit in this estimate; away from the zero neighborhoods \(W\) stays bounded away from zero.

In each open chamber set
\[
 \eta=(P-p_1)/w,\qquad
 \beta^P=Dp_1+\eta\,Dw,\qquad 0<\eta<1 .
\]
On the two rims this gives \(Dp_j\). In particular \(\partial_q+\beta^P\partial_P+B\partial_\theta\) is tangent to their space-time surfaces. In the chamber \(\partial_P\beta^P=Dw/w\) is bounded. At fixed \(P\), an angle or time derivative introduces terms bounded by the first derivatives of \(Dp_i,Dw\), plus terms \(-(\partial p_1+\eta\partial w) Dw/w\); these too are uniformly bounded almost everywhere, since \(p_i\) are uniformly smooth in these variables and \(B\) is uniformly Lipschitz. Extend by clamping \(\eta\) to \([0,1]\) outside each intergraph interval and by \(Dp_1\) at coincidences. This is continuous since \(|Dw|\le C|w|\), has the same uniform first derivative bounds piecewise, and is Lipschitz there. For example on any finite \(q\)-slab the strips are cut out by finitely many real analytic root graphs and interpolation pieces; one may work piecewise on them and glue weak derivatives, with no interface measures because of continuity. Thus \(\beta\), its first derivatives, and its covariant derivatives for \(h\) have the required bounds on the compact annulus. Both components tend uniformly to zero: \(Dp_i=\partial_q p_i+B\partial_\theta p_i\to0\). Take \(q_0\) so large that \(|\beta|_h\le1/2\).

Let \(\Omega_q=\{\,\min(p_1,p_2)<P<\max(p_1,p_2)\,\}\) in the hyperbolic plane. On each component use the solution belonging to the smaller radial graph, which is defined across the larger graph and vanishes there by equality of the exterior solutions. It has zero Dirichlet values on both chamber boundaries. Denote this piecewise chamber solution by \(u\). Under the change of variables its PDE is
\[
   u_{qq}+u_q-\Delta_h u-M(q)^2u=0,\qquad M=k e^q .
\]
Indeed the flat Lorentz metric pulls back to \(e^{2q}(dq^2-h)\) in two spatial dimensions. For \(A=u_q,\ C=\nabla_hu\), use the positive energy on \(\Omega_q\)
\[
 E(q)=\int_{\Omega_q}\{\tfrac12(|A|^2+|C|_h^2+M^2|u|^2)
                         +\Re(\bar A\,\beta\cdot C)\}\,d\mathrm{vol}_h .
\]
We claim \(E'\le(2M+C_0)E\). The local energy identity follows by the product rule with spatial divergence for \(h\). Its flux is
\[
 Z=\Re[(\bar A+\beta\cdot\bar C) C]
                   +\tfrac12\beta(|A|^2-|C|_h^2+M^2|u|^2).
\]
The nondifferentiated leading volume term is \(2M^2\Re(\bar u A)\). First derivatives of \(\beta\) are bounded, the term \(-u_q\) in the PDE is bounded in the identity by a constant times the energy density, and \(M'/M=1\) similarly bounds the differentiated mass coefficient. On a smooth chamber boundary with outward unit normal \(n\) and normal velocity \(v\), tangency gives \(\beta\cdot n=v\) and \(A=-v\partial_n u\). Hence \(Z\cdot n+v e=0\), where \(e\) is the energy density. The cross term in \(2ME-2M^2\Re\int\bar u A\) is controlled exactly as follows. Subtract \(2M^2\Re\int\bar u\,\beta\cdot C\), leaving the nonnegative integral of \(M(|A-Mu|^2+|C|^2+2\Re[(\bar A-M\bar u)\beta\cdot C])\). The subtracted term itself is \(-M^2\int(\mathrm{div}_h\beta)|u|^2\) by the zero trace, so the claimed energy inequality follows.

These integrations also hold at tangential and multiple contacts: for fixed finite \(q_1>q_0\) remove shrinking angular strips around the finitely many real collision trajectories. Their locations are analytic in \(e^{-q/N}\), their velocities are bounded, and the chamber widths tend uniformly to zero on their two artificial sides as those sides approach the trajectories. The fields and their first derivatives from their respective smooth physical wave exteriors are bounded on this fixed compact slab up to the graphs. The artificial side fluxes therefore vanish in the limit; time caps converge by bounded convergence. Split also across the finitely many interpolation interfaces if needed, where the continuous multiplier's fluxes agree. Any identical real root factors were already counted with multiplicity. The same integrations on the full annulus hold if there are no real collision trajectories. This proves
\[
                     E(q)\le C\exp(2k e^q+Cq),\qquad q\ge q_0.       \tag{2}
\]

Choose a compact angular interval lying in \(\{W(0,\theta)\ne0\}\) with nonempty interior. On a neighborhood the sign of \(w\) is fixed for all large \(q\) and \(|w|\ge c e^{-m q}\). The identities of the inner and outer graph are fixed there. Choose a nonnegative angular cutoff \(\chi\) supported in that neighborhood, equal to one on a smaller open arc \(I\), and the spatial multiplier
\[
 N=\chi(\theta)\frac{P-p_{\rm in}}{p_{\rm out}-p_{\rm in}}\,\partial_P
\]
in the chamber. It is bounded, with first derivatives \(O(e^{m q}+1)\), vanishes on the inner boundary and points out through the outer boundary, with \(N\cdot n\ge c>0\) over \(I\). For the last bound use the uniform angular derivatives of \(p_{\rm out}\) and the fixed compact \(P\)-annulus. The squared normal derivative on the outer graph obeys
\[
 \int_{q_0}^{Q}\!\int_{I}|\partial_{n_h}u|^2\,d\ell_h\,dq
                  \le C\exp(2k e^Q+C Q) .                           \tag{3}
\]
To see this use the mixed density \(\Re(\bar A N\cdot C)\) and flux
\(\Re[(N\cdot\bar C)C]+\frac12N(|A|^2-|C|^2+M^2|u|^2)\). The volume identity has error bounded by \(C(1+e^{m q})e\) including the damping term. Its unsigned moving-boundary flux density on the outer boundary is \(\frac12(1-v^2)(N\cdot n)|\partial_{n_h}u|^2\), and on the inner boundary it is zero. The normal velocity has modulus at most \(1/2\) here. Bound the endpoint mixed densities by \(C E\), integrate the volume errors and use (2), absorbing the polynomial factor in \(e^Q\) into \(CQ\). This proves (3).

At a point of this outer curve the exterior field of the outer body and the smooth field of the inner body have equal first derivatives up to the curve, by their agreement on its exterior. In physical wave coordinates \(|\nabla_X u_{\rm out}|\le C e^{-q}|\partial_{n_h}u|\) there. Indeed all spatial \(h\) derivatives on the zero boundary are normal, \(u_q=-v\partial_{n_h}u\), and the inverse derivative from \((X,y)\) to \((P,\theta,q)\) has size \(O(e^{-q})\) on the fixed compact annulus. Along that graph \(y=e^q\cosh p_{\rm out}\), \(dy/dq\asymp e^q\) for each fixed angle; \(d\ell_X/d\theta\le C e^q\) at fixed \(y\), whereas \(d\ell_h/d\theta\) at fixed \(q\) is bounded above and below. Consequently (3) and Cauchy–Schwarz imply, with \(J_{\rm un}(T)\) denoting the **unweighted** time integral of \((1-v_{\rm phys}^2)|\partial_n u_{\rm out}|\) on the arc \(I\),
\[
 J_{\rm un}(T)\le C(1+T)^C\exp(k T/\cosh p_*).
\]
In detail the points with \(y\le T\) have \(q\le\log(T/\cosh p_*)\); all conversion factors in the two integrals are bounded by fixed powers of \(1+T\), and the bounded initial time portion contributes a finite constant. Since \(\cosh p_*>1\), integrating against \(e^{-ky}\) by parts shows \(\sup_T J_I(T)<\infty\). This contradicts (1) on this very arc. Thus the alternative \(w\not\equiv0\) is impossible, completing the proof.

For the sample graphs the positive continuation is \(R(\theta)+a(\theta)\sqrt{1+y^2/b(\theta)^2}\) with radial speed strictly smaller than \(\max a/b<1\). Its rescaled function is \(sR(\theta)+(a(\theta)/b(\theta))\sqrt{1+b(\theta)^2s^2}\) near \(s=0^+\), analytic across zero with positive subunit limiting value. This verifies the advertised geometric example.



### Full auxiliary proof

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



### Full auxiliary proof

# Every angular sector of an expanding outer zero curve must carry exponential physical conormal

## Statement

Use the fixed original unit plane \(p=e^{ikd\cdot x}\), \(k>0\), and coordinates \((X,z)\) with \(z=d\cdot x\). On a real transverse plane \(z=z_0\) take the exterior time data \(f=U(X,z_0),\, g_0=-iU_z(X,z_0)\) of an original obstacle outside a sufficiently large disk. Consider in \(2+1\) real variables a smooth exterior Dirichlet evolution \(u_{tt}-\Delta_Xu-k^2u=0\) in \(r>G(t,\theta)\), \(r=|X|\), with these far initial data. Require bounded compatible initial data with bounded first spatial derivative of the displacement on its exterior and trace zero on the initial rim; in its full initial exterior the data can in particular be those of the actual continued rim theorem. Write \(H_t=\{r<G(t,\theta)\}\), let \(n\) point out of \(H_t\), and \(v\) denote its normal velocity. Assume
\[
 a(1+t)\le G(t,\theta)\le b(1+t),\quad |G_t|\le1-\delta,\quad
 |G_\theta|\le C(1+t),\quad |G_{t\theta}|+(1+t)|G_{tt}|\le C ,
\]
with \(a,\delta>0\), and \(G(t,\theta)/t\to V(\theta)>0\) uniformly as \(t\to\infty\). For an open arc \(I\subset S^1\), define the positive measure
\[
 J_I(T)=\int_0^T e^{-kt}\int_{\partial H_t,\,\theta\in I}
                  (1-v^2)|\partial_n u|\,d\ell\,dt .
\]
Its full angular mass grows at most polynomially in \(T\), and every individual arc satisfies the quantitative lower bound
\[
              \liminf_{T\to\infty}T^{-2}J_I(T)
                          \ \ge\ k\int_I V(\theta)^2\,d\theta .
\]
In particular an exponentially subcritical conormal on a single open angular arc is impossible. The result includes genuine, noncircular analytic rims accessible under the continuation theorem, with all original three-dimensional conditions on the rest of the physical material. No convexity, monotone radial velocity, or sign of the complex pressure is required.

## Proof

We first derive the global polynomial upper bound after normalization. In a finite time interval up to \(T\) we can cut off both initial data at radius \(C_0(1+T)\), with cutoff identically one in a ball containing the unit-speed backward cones of all moving rim points up to \(T\). For example choose the radius on which it equals one larger than \(T+\sup_{t\le T,\theta}G(t,\theta)+2\); take support inside twice this radius and bounded first cutoff derivative. Finite propagation and uniqueness for the timelike Dirichlet boundary preserve the rim solution and conormal up to \(T\). This follows also from the local wave energy on past cones since boundary-following energy flux cancels on the moving wall. The compactly truncated data have unweighted positive energy \(O((1+T)^2)\) at zero from the uniform initial bounds. They are unchanged near the rim. We use this finite-energy solution for the estimates through \(T\).

Choose a smooth cutoff \(0\le\chi\le1\) supported in a compact subinterval of \((0,\infty)\), identically one on \([a,b]\). With \(e_r=X/|X|\) set \(b_0=\chi(r/(1+t))G_t(t,\theta)e_r\). Extend by zero near the origin. Then \(b_0\cdot n=v\) on the rim, \(|b_0|\le1-\delta\), and
\[
 |\nabla_X b_0|+|\partial_t b_0|\le C/(1+t).
\]
For \(A=u_t,\ B=\nabla_Xu\), define the real energy density
\[
 e=\tfrac12(|A|^2+|B|^2+k^2|u|^2)+\Re(\bar A\, b_0\cdot B),\qquad
 E(t)=\int_{\mathbb R^2\setminus\overline H_t}e .
\]
This energy is uniformly equivalent to the positive square norms. The flux for its time derivative is
\[
 Z=\Re\{(\bar A+b_0\cdot\bar B)B\}
           +\tfrac12 b_0(|A|^2-|B|^2+k^2|u|^2).
\]
Direct differentiation, using the PDE, yields \(\partial_t e-\operatorname{div}Z=2k^2\Re(\bar u A)+R\), with \(|R|\le C(|\partial_t b_0|+|\nabla b_0|)e\). In particular the undifferentiated \(k^2\Re(\bar u b_0\cdot B)\) in differentiating the mixed energy is included in the spatial divergence. On the rim \(u=0,\ B=n\partial_nu,\ A=-v\partial_nu\); consequently \(Z\cdot n=-v e\). The flux and the moving-volume term cancel for the exterior. Also
\[
 2kE-2k^2\Re\int \bar u A
 =k\int\big(|A-ku|^2+|B|^2+
                    2\Re[(\bar A-k\bar u)b_0\cdot B]\big)
       +2k^2\Re\int\bar u\,b_0\cdot B .
\]
The first integral is nonnegative since \(|b_0|<1\). The last integral is \(-k^2\int(\operatorname{div}b_0)|u|^2\) by the zero trace. Thus
\[
 E(t)\le C(1+T)^2(1+t)^C e^{2kt},\qquad 0\le t\le T .
\]
The sharp exponential coefficient here is independent of the size of the subluminal speed.

For control of the true boundary derivative take \(N=\chi(r/(1+t))e_r\). Its time and space derivatives are bounded, and \(N\cdot n\ge c>0\) on the whole rim by the slope assumptions. For the pure mixed density \(e_N=\Re(\bar A N\cdot B)\) the flux is \(Z_N=\Re[(N\cdot\bar B) B]+\tfrac12 N(|A|^2-|B|^2+k^2|u|^2)\). The absolute value of its volume error \(\partial_t e_N-\operatorname{div} Z_N\) is bounded by \(C e\). At the moving boundary,
\[
 Z_N\cdot n+v e_N=\tfrac12(1-v^2)(N\cdot n)|\partial_n u|^2 .
\]
Integrating the identity on the moving exterior bounds the time integral of this positive quantity by \(C(E(0)+E(T)+\int_0^T E(t)\,dt)\). There are no terms at infinity for the truncated solution, and the conormal equals the true one on the rim. In particular the integrated squared conormal through \(T\) is at most \(C(1+T)^C e^{2kT}\). Each full rim length is \(O(1+t)\). On a unit time slab \([n,n+1]\) Cauchy–Schwarz and \(e^{-kt}\le e^{-kn}\), with the preceding bound at \(T=n+1\), give \(J_{S^1}(n+1)-J_{S^1}(n)\le C(1+n)^C\). Summation proves the polynomial bound.

Now use the original, uncut data. Extend \(u\) by zero on \(H_t\). Its inhomogeneous source has density \((v^2-1)\partial_nu\) on the moving rim. The free initial extensions are bounded, with Lipschitz displacement because its rim trace is zero. In particular the free solution \(u^0\) has \(e^{-kT}u^0(X,T)\to e^{ikz_0}\) uniformly. The retarded kernel is
\[
 K_l(X)=\mathbf1_{|X|<l}\frac{\cosh(k\sqrt{l^2-|X|^2})}
                                      {2\pi\sqrt{l^2-|X|^2}},
 \qquad e^{-kl}\int K_l\le(2k)^{-1}.
\]
For clarity, these facts follow by projecting the three-dimensional Kirchhoff velocity formula with auxiliary data \(e^{ks}h(X)\) to \(s=0\). The resulting kernel is as displayed. In the velocity and differentiated displacement formulas use \(X'=X-T\omega,\ |\omega|<1\), with weight involving \(\cosh(kT\sqrt{1-|\omega|^2})\). After normalization the weight, and the weights for the data gradient in the displacement derivative, have bounded total mass. They have \(O(1/T)\) planar density in \(T\omega\) on \(|\omega|<1/2\) and exponentially small mass off that set. Data errors \(f-e^{ikz_0},g_0-k e^{ikz_0},\nabla f\) vanish at transverse infinity, hence their normalized averages vanish uniformly, whereas constant data give the asserted plane. The complete formulas and weak-data proof appear in regular-plane-imaginary-translates-and-physical-conormal-growth.md. Differentiating the exterior indicator in the distributional equation gives precisely the stated source density. With the present smooth moving curves the retarded representation holds distributionally and for a.e. time; inequalities for all large \(T\) follow by one-sided limiting times and continuity of \(J_I\).

Fix a compact angular subarc \(I'\) strictly within \(I\). Choose \(\alpha,\epsilon>0\) small enough that \(V(\theta)-\epsilon>\alpha\) there. Consider the portion \(K(T)\) of the zero extension inside \(H_T\) with angles in \(I'\) and radii from \(\alpha T\) to \(T(V(\theta)-\epsilon)\). Uniform convergence of the radial graphs puts this entire set in \(H_T\) for large \(T\). Its distance from every ray of angle outside \(I\) is at least \(c T\) for a fixed \(c>0\). For a source point on such a ray and \(0<l=T-t\le T\), its kernel normalized by \(e^{-kl}\) has integral on \(K(T)\) at most \(T e^{-k c^2T/2}\). Indeed the integral is zero if \(l<cT\); otherwise the exponential factor costs at least \(k(l-\sqrt{l^2-c^2T^2})\ge k c^2T/2\) and the unweighted denominator divided by \(2\pi\) integrates to \(l\) over the wave disk. Total contributions from outside \(I\) to the normalized absolute integral are therefore \(o(1)\), by the polynomial mass bound already proved. Contributions from sources in \(I\) are bounded by \(J_I(T)/(2k)\) using the full normalized mass. Since the zero extension cancels \(u^0\) on \(K(T)\),
\[
 (1-o(1))|K(T)|\le J_I(T)/(2k)+o(1).
\]
Divide by \(T^2\), then let \(\alpha,\epsilon\downarrow0\) and exhaust \(I\) by compact subarcs. This proves the stated sharp-normalization lower bound.



### Full auxiliary proof

# A zero-free imaginary translate of every regular plane and a necessary conormal growth bound

## Statement

Fix the original coefficient-one incident wave at the preassigned \(k>0,d\in S^2\). Use coordinates \(x=(X,z)\) with \(X\in d^\perp=\mathbb R^2\), \(z=d\cdot x\), and fix any real \(z_0\). Write \(c=e^{ikz_0}\). Consider the Cauchy data \(f,g\) obtained from the measured exterior total \(U=p+s\) on the plane outside a disk, with \(f=U,\ g=-i\partial_z U\) there. Extend them across the disk by **any** bounded data with \(f\in W^{1,\infty}(\mathbb R^2),\ g\in L^\infty(\mathbb R^2)\). Let \(V\) solve
\[
 V_{yy}-\Delta_X V-k^2 V=0,\qquad (V,V_y)|_{y=0}=(f,g).
\]
Then \(e^{-ky}V(\cdot,y)\to c\) uniformly on the entire transverse plane as \(y\to+\infty\) (in essential supremum for weak data). If the measured germ extends as a single Helmholtz solution to a neighborhood of the whole real plane matching its far exterior there, take its actual data. This \(V\) is real analytic globally for real \((X,y)\), agrees as a germ with \(U(X,z_0-iy)\), and has no real-transverse zeros at all once \(y\) is large.

A geometric consequence holds without any rotational symmetry. Suppose an original obstacle has a real-analytic wall germ at \(b=(X_b,z_0)\) reachable from infinity along the plane through its own fluid, with that component accumulating at \(b\). Suppose a real-analytic path \(X:[0,\infty)\to\mathbb R^2\) starts at \(X_b\) and the complex path \((X(y),z_0-iy)\) belongs to the complexification of that wall for all sufficiently small \(y\). Then **every** compactly supported distribution generating this physical scattered far field has support meeting the plane \(z=z_0\). In particular every matching original wall intersects that plane. One can use any known accessible analytic subarc of a wall with this property; no analytic continuation assumption on the rest of that wall is required.

There is a quantitative version when the plane extension requires sources. Let \(W\) solve the same hyperbolic equation with a complex space-time Radon measure on the right, written \(L W=\mu\), and the Cauchy data just specified. Assume finite total variation in each finite time strip and no initial time atom (or absorb its finite velocity contribution separately when the data still have the stated regularity). Set
\[
  J(T)=\int_{\mathbb R^2\times(0,T]}e^{-k\tau}\,d|\mu|(\xi,\tau).
\]
If for every sufficiently large \(y\) the field vanishes on a disk of fixed radius \(b>0\), whose center can move arbitrarily, then \(J(T)\ge C T/\log(2+T)\) for all sufficiently large \(T\). It suffices to have such a disk at almost every time, with zero understood almost everywhere. At any sufficiently large regular time \(T\), vanishing on a measurable set of finite area \(M(T)\) gives \(J(T)\ge C M(T)\). For weak measure data the latter holds at almost every time, or at a specified time where the retarded trace formula holds. Constants can depend on the data, \(k\) and the fixed disk radius.

In particular if a one-sided regular continuation from the physical plane is zero on a smooth moving closed curve \(\partial H_y\) and is extended by zero in \(H_y\), these statements bound the absolute conormal of the continuation whenever its initial extensions have the stated regularity. If \(n\) points from \(H_y\) to its exterior, \(v\) is the normal velocity in that direction, and the continued exterior field is \(u\), the measure is \((v^2-1)\partial_n u\,d\ell\,dy\). These conclusions apply to any original obstacle under the corresponding explicit continuation hypotheses.

## Proof

On the plane at infinity \(f-c,\ g-kc,\ \nabla_X f\) tend uniformly to zero. This follows from the actual incident plane and the outgoing compact-obstacle potential representation: on large spheres the scattered field and its first derivatives are \(O(|x|^{-1})\). The outgoing layer can equivalently be taken on an artificial enclosing sphere. The full measured far field determines that exterior germ by Rellich. No second illumination is involved.

The retarded velocity kernel in two transverse dimensions is the nonnegative function
\[
 K_y(H)=\frac{\mathbf 1_{\{|H|<y\}}}{2\pi}
 \frac{\cosh(k\sqrt{y^2-|H|^2})}{\sqrt{y^2-|H|^2}},\qquad
 \int K_y=\frac{\sinh(ky)}{k}.
\]
Indeed apply the three-space-dimensional wave Kirchhoff formula to velocity data \(e^{kt}h(X)\) at the auxiliary spatial coordinate \(t=0\), with displacement zero. Factoring \(e^{kt}\) out of the solution yields precisely \(L=\partial_y^2-\Delta_X-k^2\); projection of the two hemispheres gives the displayed kernel. Differentiating in \(y\) gives the displacement propagator. Convolution with this retarded fundamental solution likewise gives the source term, by approximation or distributional Duhamel and uniqueness of the whole-space wave Cauchy problem. All operations are local on finite cones.

Here are details of the uniform free asymptotic, including the displacement derivative. Write \(s=(1-|\omega|^2)^{1/2}\) in the unit transverse disk. The velocity solution is
\[
 (K_y*h)(X)=\frac{y}{2\pi}\int_{|\omega|<1}\frac{\cosh(kys)}s\,h(X-y\omega)\,d\omega .
\]
The derivative has integrands \(\cosh(kys)/(2\pi s)\) and \(ky\sinh(kys)/(2\pi)\) times \(h(X-y\omega)\), and minus \(y\cosh(kys)/(2\pi s)\) times \(\omega\cdot\nabla h(X-y\omega)\). These formulas hold weakly for bounded Lipschitz data. The first two nonnegative weight masses sum to \(\cosh(ky)\); the last weight without \(\omega\) has mass \(\sinh(ky)/k\). All normalized masses after multiplication by \(e^{-ky}\) are bounded. On \(|\omega|\ge1/2\) the normalized masses tend to zero exponentially, up to polynomial factors, since \(s\le\sqrt3/2\) and \(1/s\) is integrable. On \(|\omega|\le1/2\) use \(H=y\omega\). For \(y\ge1\) each of the normalized weights has planar density bounded by \(C_k/y\) in \(H\); this includes the velocity and derivative weights. Hence for every fixed disk of radius \(R\) *anywhere*, its normalized mass there is at most \(C_k\pi R^2/y+o(1)\). For bounded data tending to zero at infinity, split its absolute value into a bounded function on a fixed disk and an arbitrarily small bound off that disk. This proves uniform decay after normalization for each of the three error functions \(f-c,\nabla_X f,g-kc\). The constant data \((c,kc)\) give exactly \(c e^{ky}\).

For true analytic Cauchy data on the entire plane, the same unit-disk formula and its differentiated version are real analytic near any finite \((X_*,y_*)\). The real arguments swept out in the integrals stay in a compact planar set, so the initial analytic functions have compatible holomorphic extensions in a common complex neighborhood of that compact set. The elementary integrands there have an integrable \(1/s\) majorant locally uniformly in the complexified parameters. Near \(y=0\), substitution into the original complexified spatial Helmholtz solution gives the same PDE and Cauchy data and thus the same germ. This proves the analytic continuation conclusion.

If a compact source for the data were disjoint from the plane, its outgoing potential would give just such a globally regular planar germ after adding \(p\). It agrees with the true physical solution near the planar infinity. In the exterior planar component of the hypothesis agreement propagates to \(b\) by real analytic uniqueness along paths, locally thickening each compact path in the source-free three-dimensional fluid. The actual analytic Dirichlet wall permits analytic extension across it locally (analytic boundary regularity and the noncharacteristic Cauchy problem). Hence the germ of the potential total vanishes on the local complexification of that wall. Equivalently use identity on a real-analytic graph followed by holomorphic graph parametrization. The scalar function \(V(X(y),y)\) vanishes initially, hence on the whole connected analytic path, against the proved uniform limit of modulus one. The zero-extended physical total minus \(p\) is an outgoing distribution with a compact source on the complete wall. Applying the source result to each matching realization proves the wall assertion.

For the inhomogeneous estimates write \(W=V+K*\mu\) with the retarded kernel in space-time. At large \(y\), \(|V|\ge e^{ky}/2\) uniformly (essentially for weak data). Write \(d\nu(\tau)=\int_{\mathbb R^2}e^{-k\tau}d|\mu|(\xi,\tau)\) for the projected positive measure; thus \(\nu((0,T])=J(T)\). For each spatial disk \(B\) of the fixed radius \(b\), any center \(\xi\), and \(l>0\),
\[
 e^{-kl}\int_B K_l(X-\xi)\,dX\ \le\ C_{k,b}/(1+l).
\]
For \(l\le1\) use total mass. For \(l\ge1\), on the disk \(|X-\xi|<l/2\) the normalized density is bounded by \(C/l\); on its complement the normalized mass is at most \(l\exp[-kl(1-\sqrt3/2)]\) by integrating the denominator over the full wave cone. If \(W=0\) on a disk at time \(y\), integrate the pointwise triangle inequality on that disk and use Tonelli to obtain
\[
 \pi b^2/2\le C_{k,b}\int_{(0,y]}\frac{d\nu(\tau)}{1+y-\tau}.
\]
This estimate is independent of the center, so no measurable choice of centers is needed. Integrating over all sufficiently large \(y\le T\) gives the logarithmic bound, since the inner time integral is at most \(\log(1+T)\). For a zero set of finite area \(M(T)\), use instead the total normalized kernel mass \(e^{-kl}\sinh(kl)/k\le1/(2k)\); it gives \(M(T)/2\le J(T)/(2k)\). Singular sources are admissible since the positive kernel is locally integrable in space-time and the inequalities hold for its a.e. slices.

Finally the zero-extension formula follows by differentiating the indicator of the exterior once after each first derivative of \(u\); the first derivatives themselves carry no boundary measure since the trace is zero. The spatial divergence contributes \(-\partial_n u\) and the time derivative contributes \(-v u_y\). Differentiation of the zero trace along the moving wall yields \(u_y=-v\partial_n u\). This gives the stated source density, including its sign.



### Full historical exposed-contact dependency

# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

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


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.

