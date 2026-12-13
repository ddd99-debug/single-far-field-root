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

