# Exponential necessity for high frequency collisions in every smooth compact family

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A_j\to A,\ B_j\to B\) smoothly as \(C^\infty\) normal graphs of original solids. Assume \(A_j\ne B_j\), with exactly the same full complex far fields at the individual experiments \(k_j\to\infty,\ d_j\in S^2\). Then for any fixed ball \(H\) enclosing the two limits with positive clearance, for some \(c>0\) and all sufficiently large \(j\),
\[
           \max_{D=A_j,B_j}\|U_D(k_j,d_j)\|_{L^2(H\cap G_D)}
                         \ \ge\ \exp(c k_j).                           \tag{1}
\]
The two limits may coincide. Neither wall needs to be convex, strictly curved or real analytic, even on its outline. Hence on every compact family of original smooth solids there is a uniform high frequency threshold for uniqueness within the family if the true local total norms on a common housing with clearance have a uniform subexponential upper bound (logarithm of two plus the norm is \(o(k)\), uniformly also in direction). This includes any compact family whose members are weakly star-shaped about their own centers in their closed materials. The theorem does not exclude individual collisions in the original problem.

## Proof

Suppose (1) fails. Pass to a subsequence with both norms subexponential and \(d_j\to d\). Put \(h=1/k_j\), and extend all totals by zero in their materials. All ray and support choices for the limiting bodies below are fixed before passing to high frequency. A tilted normal may be chosen arbitrarily close to grazing without a uniform asymptotic expansion at grazing.

### An outer ring and a transverse band

We verify a uniform volume bound in sufficiently distant fixed annuli. Use coordinates centered on \(H\). The cutoff of the outgoing scattered field to zero near the bodies, transitioning inside a free annulus in \(H\), is an outgoing free potential of a source \(f\) supported in \(|x|\le R\) with subexponential \(L^1\) norm. This follows by commuting the cutoff through Helmholtz, using the elementary interior gradient estimate there. Take the sign of \(f\) to use the outgoing kernel \(e^{ik|x-y|}/(4\pi|x-y|)\). Here \(k=k_j\). We have \(F(\omega)=\int e^{-ik\omega\cdot y}f(y)\,dy\).

The orthogonal projections onto spherical harmonics of degrees \(\le M k\) and higher degrees split both \(F\) and \(s(r\omega)\) for all \(r\ge 10R+1\). For fixed sufficiently large \(M\) the high parts are exponentially small in \(L^2(S^2)\) and for \(F\) also in supremum norm. Indeed in the complex variable \(z=\omega\cdot y/|y|\) both kernels are analytic for \(|z|\le2\) with bound \(C e^{C_R k}\), uniformly in such \(r\): use the positive branch at zero of \(\sqrt{r^2+|y|^2-2r|y|z}\) which differs from \(r\) by \(O(R)\). Taylor truncation gives uniform error \(C e^{C_R k}2^{-\lfloor Mk\rfloor}\) before integration. Projection onto low degrees costs \(O(1+Mk)\) from \(L^2\) to supremum norm by the addition theorem. This proves the claims.

By the optical theorem with this normalization, \(\|F\|_2^2=(16\pi^2/k)\Im F(d_j)\). This is the usual flux identity obtained by integrating \(\Im(\bar U\partial_r U)\) on a sphere, taking the radius to infinity with the two plane stationary points (the backwards term cancels). Thus the same addition bound on the low part implies \(\|F\|_2=O(1)\). For each outgoing radial coefficient of \(r s(r\omega)\) of degree \(m\le Mk\), write \(g(t)\) for that coefficient with \(t=kr\). Then
\[
 \big(|g'|^2+(1-m(m+1)/t^2)|g|^2\big)'=2m(m+1)|g|^2/t^3 .
\]
The quantity in parentheses tends to twice the squared modulus of the corresponding coefficient of \(F/(4\pi)\). For \(r> 2M+10R+3\) the coefficient of \(|g|^2\) is at least \(1/2\) for large \(j\). Summation and the high part bound prove the asserted uniform annular bound. Fixed separated exterior derivatives cost only powers of \(k\) by local elliptic estimates. In particular the scattering part has no incoming semiclassical wavefront in a still further ring, by the free outgoing representation with a cutoff in this bounded annulus.

Fix any unit \(n_0\perp d\). For a body \(C\) put \(H_C(n)=\max_{\bar C} n\cdot x\). On the whole wall of \(C_j=A_j,B_j\) lying sufficiently close in height to its own support in direction \(n_0\), the normal has dot product at least \(1/2\) with \(n_0\), uniformly in \(j\). Otherwise compactness gives a limiting supporting point with the wrong normal. Use the local estimate (E3) proved in Appendix I with this direction, separately on each body. Subexponential bounds extend from \(H\) to every fixed ball by the cutoff representation. In (E3) take the effective housing to be a sufficiently large ball so all the outer annular bounds just proved hold. There is an \(\eta>0\) such that on every fixed ball we have uniform volume bounds for each total and its scaled gradient in
\[
                        n_0\cdot x>H_C(n_0)-\eta,\qquad C=A,B.          \tag{2}
\]
Indeed choose the levels within the fixed normal margin and then \(\eta\) smaller than the final depth, using convergence of the supports. Polynomial estimates in all fixed Sobolev norms on closed subregions of (2) up to the corresponding smooth wall follow by local boundary elliptic regularity in the converging charts.

### Two local facts used in these bands

We recall the specific propagation and flux arguments needed here. Wavefront statements mean semiclassical wavefront at finite spatial momenta. We use ordinary free propagation of microlocal \(O(h^\infty)\) along straight lines for the real principal type equation, in compact tubes with polynomial bounds. For outgoing waves in an incoming direction in the distant ring, the assertion above also follows directly by nonstationary phase after a local momentum cutoff. The smooth localization of any test oscillating with unit phase gradient in a small fixed momentum neighborhood there consequently pairs to \(O(h^\infty)\) with the scattered wave, provided its phase gradient selects the incoming direction. The same conclusion holds along the free incoming segment. Parameters converging smoothly in the test phases with uniformly bounded amplitude derivatives are allowed, by nonstationary phase away from that momentum neighborhood.

**Exposed support.** At a unique supporting point \(x\) of \(C\) with positive principal curvatures, outward normal \(N\) sufficiently close to \(n_0\) and \(a=-d\cdot N>0\), consider the local exterior of \(C_j\). Here and below choose such points close in \(n_0\)-height to \(H_C(n_0)\), automatic as \(N\to n_0\). There is an open receiving patch up to the wall where its total is the incident wave plus a smooth reflected WKB branch, modulo \(O(h^\infty)\) in all fixed smooth norms. The reflected phase on the wall is \(d_j\cdot z\); rays have velocity \(d_j-2(d_j\cdot\nu)\nu\). The leading wall amplitude is \(-1\). At distance \(t\) along a ray its modulus is
\[
       \det(I+2t a_j P_j^{-1/2}\mathrm{II}_j P_j^{-1/2})^{-1/2},
       \quad a_j=-d_j\cdot\nu,\qquad P_j=I-d_{j,T}\otimes d_{j,T},      \tag{3}
\]
where \(\mathrm{II}_j=D\nu\) on the tangent plane, with positive sign for convex walls. Indeed projection onto the original tangent plane along the reflected velocity sends its derivative to \(2a_j P_j^{-1}\mathrm{II}_j\), so this is just the transport Jacobian. In particular the scattered modulus strictly decreases from one for a uniform short interval along each of these rays. The amplitude error after removal of phase is \(O(h)\) in \(C^1\), and the wall value of the actual modulus is exactly one. Thus the true total is nonzero throughout a smaller exterior neighborhood strictly off the wall. The reflected momentum occurs at all nearby points of these rays at positive distance from the wall.

We justify applicability carefully. A small fixed patch of good normals has smoothly convergent support charts for \(C_j\), by the inverse Gauss theorem and the strict gap outside the chart. Form smooth positively curved convex enclosures \(K_j\) converging smoothly, agreeing with these bodies on a smaller such patch. Average each support over rotations by the same narrow smooth kernel, add a small positive constant exceeding the uniform approximation errors and interpolate by a fixed cutoff to the exact support on the patch, transitioning inside the original chart. The smoothed homogeneous support is convex, the constant gives positive spherical curvature-radius matrix and the perturbation in the transition is small in \(C^2\) there by smooth convergence. These majorants give the required enclosures, all within a fixed larger ball independent of the size of the chosen chart (use constants \(\le1\)). Take a distant incoming ring once for all, also beyond these enclosures.

Compare the physical wave to the convex one outside \(K_j\). At \(x\) every backwards exterior ray for the limiting enclosure leaves with \(N\)-component nonnegative, including tangency, with no further contact. Up to the distant ring it stays strictly inside (2), since the length is uniformly bounded and \(|N-n_0|\) can be made arbitrarily small. This persists on a small receiving neighborhood avoiding all remote wall contacts, with positive margin. Indeed a first hit from points tending to \(x\) must tend to \(x\), since an exterior segment cannot join distinct points of a strictly convex wall. The limiting departing direction after a hit has nonnegative \(N\)-component, as also happens on a segment without a hit. Thus compactness suffices. In the receiving region the difference of the two waves is rapidly decreasing by the propagation argument of Appendix II, with the following localization for moving walls.

In the pulled-back charts of Appendix II use its fast subsequence, plateaus, lacunary sum and operator with no parameter derivatives. For the difference use only the actual \(j\)-th pulled-back function on its plateau multiplied by a smooth parameter bump supported strictly in that plateau and equal to one on its middle half, zero elsewhere. Use a fixed spatial cutoff supported in the polynomially bounded region and one near the compact backward paths, through their incoming ends. Derivatives of the bumps of fixed order cost \(h_j^{-o(1)}\). The wave equation with homogeneous Dirichlet data holds on the required tubes because the operator has no parameter derivatives and the metric is exactly the sampled one throughout the bump. The incoming wavefront vanishes there by the annular representation for both outgoing parts. No equation is required at a spatial cutoff error away from these tubes, and no bound on remote boundary data is used. The propagation, time isolation and low parameter frequency averaging in Appendix II now apply verbatim with the averaging support in the middle half. For the convex field itself the ordinary argument of that appendix gives the reflected expansion: the incoming and transversely reflected rays are isolated on this patch by the supporting inequalities, and other backward rays have no incident wavefront. In detail an arbitrary such ray limiting to the central point is either a straight free escape, a diffractive tangent or a transverse reflection at that point. The only incoming plane direction is \(d\); its tangent case is excluded by \(a>0\). Smooth transverse ray coordinates give the two branches throughout a smaller neighborhood. This proves the stated exposed-support facts.

**A single unobstructed reflection.** We also need a weaker fact at an arbitrary, possibly concave, point \(y\) of the other limiting body. Suppose an incoming segment in direction \(d\) from the ring hits \(y\) transversely with no earlier contact, and a segment with direction \(w=d-2(d\cdot\nu(y))\nu(y)\) from there to an interior fluid receiver is clear. Require that these compact paths stay in the open band (2) of this body with margin. Then the physical total has wavefront at the receiver with momentum \(w\), even if the ray family has a focal point. Indeed the incoming wave microlocally is the plane by free propagation from the ring. The incoming momentum is present on a free section just before reflection. The transverse Dirichlet propagation theorem in both directions implies the reflected momentum is present just after reflection. Free propagation carries it to the receiver. For clarity, the implication used is that microlocal rapid decrease on an open outgoing phase neighborhood would imply it on an incoming one, contrary to the plane. One can use directly the fixed-operator proof of Appendix II: pull back by smooth boundary charts of the actual converging solids, use the plateau bumps just described and a spatial cutoff one on the paths. Only local real principal type and a simple hyperbolic Dirichlet reflection occur. Smoothness of the lacunary sum at the putatively absent outgoing covector over \(s=\sigma=0\) follows by the same time-window localization as for the incoming end in that proof. Propagate it backwards through the transverse hit, isolate the time modes and average in the middle half to contradict the nonzero incoming plane. This works along any subsequence with the purported microlocal absence. There is no glancing claim here for general smooth walls.

When the reflecting patch at \(y\) has positive principal curvatures, the local reflected wave is given **microlocally** along the clear outgoing segment by the same WKB formula (3), on a sufficiently small neighborhood in phase space. Indeed (3) gives a nonsingular ray chart all along that finite segment. The incoming solution is the plane microlocally. Subtract its local transverse reflected construction with zero combined wall data to arbitrarily high orders. Propagate absence of the residual wavefront across the transverse hit and then freely, using precisely the same plateau proof. The construction is smooth in the moving charts and may be asymptotically summed there, as in Appendix II. This assertion concerns just the selected outgoing covector, irrespective of waves in other directions. The leading modulus along the limiting ray is consequently determined by (3). One rigorous way to compare two such microlocal formulae at an interior point is to use a smooth momentum cutoff equal to one near the common limiting velocity with support in the microlocal comparison neighborhood, and a spatial cutoff one on a smaller ball. On that ball each selected smooth branch is retained to \(O(h^\infty)\) by nonstationary phase off its phase gradient, after shrinking and using convergence. The moduli of the leading amplitudes must therefore agree in the limit if the physical waves agree.

### Tilting a transverse support

Call a normal good for a body if it has a unique supporting point there with positive principal curvatures. This is an open full-measure condition: differentiability of the support gives uniqueness almost everywhere and Sard's theorem for the Gauss map gives nondegeneracy almost everywhere; at a support both curvatures are nonnegative. Choose normals \(N_i\to n_0\) good for both limits, with \(a_i=-d\cdot N_i>0\). We can and do require that either the limiting supports are strictly ordered in height there or the two support functions coincide on a neighborhood. Indeed the boundary of the closed equality set has empty interior. In the latter case both inverse Gauss maps coincide on that neighborhood, since \(x=H_C N+\nabla_{S^2}H_C\).

Such a common patch is impossible for any sufficiently large fixed \(i\). Near its center both moving walls are upper graphs in the direction \(N_i\), converging smoothly to the same strictly curved graph. The vertical half-lines strictly above the higher graph reach the unbounded joint exterior: shrink the chart so the rays first pass through its upper fluid, then above the global support heights, by the strict gap away from the chart. At unequal heights the upper point would be a zero of the lower body's total by the physical trace and equality from the end. This contradicts its exposed-support nonvanishing in the common neighborhood. Equal heights throughout a disk would give an exposed common patch and equality of the two original solids by Appendix III, also impossible.

After passage in \(i\) name the higher limit \(X\), the other \(Y\), consistently, with corresponding moving bodies \(X_j,Y_j\). Write
\[
         x_i=x_X(N_i),\qquad e_i=d+2a_i N_i,\qquad
         N_i\cdot x_i>H_Y(N_i).
\]
Take \(x_i\to x_0\). Then \(n_0\cdot x_0=H_X(n_0)\ge H_Y(n_0)\). For each sufficiently large fixed \(i\), the reflected momentum \(e_i\) at \(x_i+t e_i\) for small fixed \(t>0\) is present also for \(Y_j\). Indeed these points are in the unbounded joint exterior for large \(j\), with a free neighborhood, by strict support at positive distance and \(N_i\cdot e_i=a_i>0\). Equality from the end applies, and the exposed-support expansion holds there.

The backward ray \(x_0-[0,\infty)d\) must meet \(\bar Y\). Otherwise by compact separation, for large \(i\) the ray from \(x_i+t e_i\) backwards with velocity \(-e_i\) is clear of \(\bar Y\) up to the distant ring. It stays inside (2) for \(Y\) by \(e_i\to d\) and the height inequality. Free propagation from the ring excludes that momentum for its scattered field and it is not the incident momentum for fixed \(i\). This contradiction proves the meeting assertion. In particular \(H_X(n_0)=H_Y(n_0)\).

### Shortest reflected paths force a positively curved lower patch

Minimize
\[
                 m(x)=\min_{z\in\bar Y}\{d\cdot z+|x-z|\}
\]
at receivers \(x=x_i\). By the meeting assertion \(m(x_i)-d\cdot x_i\to0\). Every cluster point of minimizers lies on the just established backward ray, by equality in the elementary length inequality. Thus all minimizing feet have \(n_0\)-height tending to \(H_Y(n_0)\). The straight segments from the ring along \(d\) to such feet and from the feet to \(x_i\) are within (2) for \(Y\), with a common margin for large \(i\). Fix one such large \(i\). These height margins persist for all minimizers at all \(x=x_X(N)\) for \(N\) in a small connected neighborhood of \(N_i\), by compactness. Keep strict support separation, \(a=-d\cdot N>0\), and the exposed patch throughout.

For any such \(x\) and any minimizer \(y\), put \(t=|x-y|>0,\ w=(x-y)/t\). We have \(N\cdot w>0\) and \(w\ne d\). The first derivative condition on the closed material gives \(y\in\partial Y\) and \(w-d\) a strictly positive multiple of \(\nu_Y(y)\), hence a genuine transverse reflection. Any earlier contact on the incoming half-line would give a strictly smaller value by the strict triangle inequality since \(w\ne d\). Any contact on the open outgoing segment would also improve the value by the positive factor \(1-d\cdot w\). These statements include grazing contacts. Continue the outgoing ray slightly beyond \(x\) to \(x+\rho w\). This short extension stays in the band and it is in the unbounded joint exterior of the moving pair for large \(j\), by the strict supporting half-space. By the single-reflection fact its momentum \(w\) is present there for \(Y_j\). By equality it occurs for \(X_j\), whose exposed patch expansion allows only \(d\) and the smooth local reflected velocity. Letting \(\rho\downarrow0\) gives
\[
                            w=e=d+2aN .
\]
All minimizers are therefore on this same line, and \(d\cdot(x-te)+t=d\cdot x+2a^2t\) is strictly increasing in \(t\). The minimizer is unique.

The minimum is differentiable along the patch with differential \(e\cdot dx\) there: squeeze the two difference quotients using the minimizers at either endpoint, which converge by uniqueness and compactness. Since \(N\cdot dx=0\), we get \(m(x)-d\cdot x=2c\) constant with \(c>0\). Thus
\[
                y=x-\frac{c}{a^2}e,\qquad \nu_Y(y)=N .
\]
In particular \(y\) is smooth and its differential has full rank because the Gauss map composed with it is the identity. On common tangent spaces write \(R_X=dx,\ R_Y=dy\) in normal coordinates. The normal height \(N\cdot y=H_X-c/a\) gives
\[
 R_X=R_Y+2atP^{-1},\qquad
 t=c/a^2,\qquad P=I-d_T\otimes d_T,\quad d_T=d+aN .
\]
Indeed \(\nabla^2 a=-aI\) on the sphere and \(P^{-1}=I+d_T\otimes d_T/a^2\). Both matrices \(R_X,R_Y\) are symmetric and \(R_X>0\).

At the constrained minimum on \(\partial Y\) the Hessian is nonnegative:
\[
                  P/t+2a\,R_Y^{-1}\ \ge\ 0 .
\]
Here the ambient Hessian of the distance restricted to tangent pairs is \(P/t\), the ambient gradient of the objective is \(-2aN\), and the normal second derivative of the surface is minus its second fundamental form. Put \(S=P^{1/2}R_Y P^{1/2}\). We have \(S+2atI>0\), \(S\) invertible and \(I+2atS^{-1}\ge0\). A negative eigenvalue is impossible. Hence \(Y\) too is positively curved at the minimizing foot, even though no convexity was assumed there.

Compare now along \(x+\rho e\) for any sufficiently small fixed \(\rho>0\). Both selected reflected branches have limiting velocity \(e\), and their leading moduli must agree by the local facts and equality in the joint exterior. For \(X\) the modulus tends to one as \(\rho\downarrow0\). For \(Y\) it tends by (3) to
\[
             \det(I+2t a P^{-1/2} R_Y^{-1} P^{-1/2})^{-1/2}<1 .
\]
This is impossible. The limits here are taken first at fixed positive \(\rho\) as \(j\to\infty\), then as \(\rho\downarrow0\). This proves (1).

Compactness gives the indicated uniform separation under a subexponential bound. For weakly star-shaped solids the local bound follows from the elementary radial multiplier in Appendix IV, whose sign uses only nonnegative dot product with the radius about the chosen center, and whose bulk constants require only a common enclosing radius. This completes the proof.

