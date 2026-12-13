# Proposition 347. Direct inversion on oblique complex plane sections with no end term

## statement

Allow any invertible complex affine coordinates \((a,t,\lambda)\) on the target space, with transverse base \(b=(a,t)\). Require
\[
             w=\partial_\lambda Z,\qquad w^2\ne0,\qquad
        q^2=0,\ dt(q)=0,\ q\ne0\quad\Longrightarrow\quad d\cdot q\ne0 .
                                                                    \tag{347.1}
\]
Use the physical pair, the marking \(r_c\), the partial derivatives in \(\lambda\), the ambient physical gradient squares, the weight \(P\), and the projected two-component measure \(\sigma\) as in Proposition 344, in these coordinates. Write \(\sigma_a\) for its component corresponding to \(\bar\partial_a\). Let \(J\) be holomorphic in the free marked charts with continuous values up to finite terminals, and bounded there and in the free region by \(C\exp(C(1+|Z|)^\gamma)\) for some \(\gamma<2\). Examples are fixed polynomials in target coordinates, \(r_c\), its reciprocal and any fixed field jets. For any \(\eta>0\) put
\[
             h=J\exp[-\eta(d\cdot Z)^2].
\]
Let \(K(z)=1/(\pi z)\), the locally integrable kernel in one complex variable. Then as distributions in the base
\[
 \boxed{\displaystyle
       \sum_{\mathcal D_{a,t}}P^{20}h
           =K *_a \pi_*(h\,\sigma_a).}                               \tag{347.2}
\]
The left is an ordinary locally bounded function up to null sets. The convolution only in \(a\) is well-defined with all polynomial moments absolutely integrable at infinity on each bounded \(t\)-set. There is no term from a large auxiliary contour. This gives direct recovery as in Proposition 345 by using the indicated damping in the moments. In particular the **same** measure \(\sigma_a\) works for all the tests in these coordinates.

## proof

First the conclusions on bounded base sets of Proposition 344 persist. On any escape of simultaneous zeros, the product estimate in that proof gives \(Z^2=o(|Z|^2)\) and then the bound on the incident phases gives \(d\cdot\Im Z=o(|Z|)\). A bounded base on escape would force the normalized direction to be a nonzero multiple of \(w\), impossible. All the local implicit and Taylor arguments use only a fixed linear change of coordinates. For the small-\(r\) counting in (344.2), if the base coordinates are not real, replace the bound using \(|\Im b|\le2r\) as follows. On a graph in a small target box with \(|F_\lambda|\ge c\tau\), at least one of the three ordinary physical coordinate derivatives of \(F\) is bounded below by \(c'\tau\) at each point. Split by the choice of such coordinate and use (344.3) also for projection along that real coordinate, writing the other two complex coordinates as \(b'\). Use boxes of side \(\rho'=c r\tau^6\) in \(b'\), of which \(O(r^2/(\rho')^4)\) are needed. The image of the roots of each such box in \(b\) has diameter at most \(C\rho'/\tau\le c_8 r\tau^5\). Apply the directional thickness bound of (344.4) in the actual \(b\) coordinates on this set. The resulting bound in (344.2) is \(C r h\,\tau^{-16}\) instead of \(C r h\,\tau^{-12}\), from
\[
            C\tau^{-6}r^2(\rho')^{-4}(\rho'/\tau)^3 h/\tau .
\]
The power twenty still gives summability after the graph derivative. The nonvanishing of the real differential of contact on the graph follows as before: the complex-linear covector \(m-(m\cdot w)\nabla F/F_\lambda\) vanishes on \(w\), and its norm is controlled by a fixed multiple of the norm in the other two coordinate directions. Proposition 346 consequently holds also in these coordinates.

We give growth details because boundedness on a fixed base alone would not justify the integral. On target balls \(|Z|\le T,\ T\ge2\), all the local bounds needed to estimate the total variation of \(\sigma\) and the graph integral of \(|P|^{20}\) cost at most \(\exp(C T)\). Here and below the estimate applies to their restrictions to such target balls, whether or not the full projection over their bases stays in the ball. Indeed the modulus of the exponential kernels is at most \(\exp(k|V|)\) at free targets by \(|\Im\sqrt{(Z-y)^2}|\le |V|\), or just \(\exp(C T)\) by the bound on the squared distance. Each fixed derivative costs a polynomial in \(T\) times a fixed inverse power of the depth. For the two-point Taylor proof use a depth threshold \(B\sqrt{(1+T)l}\), and sign charts of diameter at most \(c_0/(1+T)\) using the positive depth of \(c\). The remainder constants are still at most \(\exp(C T)\), by integrating the flat bounds; the segment roots on the deep sources have size \(O(1+T)\). In (344.2) the number of covering boxes, the packing constants, the inverse chart sizes and all derivative and slope factors use only fixed powers and products of these bounds and \(1+T\). More explicitly one can normalize \(P\) in the dyadic partition by an upper bound \(E_T=\exp(C_1 T)\) for it and the first two field derivatives. At \(|P|/E_T\asymp\tau\) each factor is bounded below by \(E_T^{-C_2}\tau\). Take target diameters \(E_T^{-C_3}\tau\), the small cube sides \(E_T^{-C_4} r\tau^5\) or \(E_T^{-C_5} r\tau^6\) above, decreasing the prefactors in this order to satisfy (344.3)–(344.4). The displayed counts then cost the same powers of \(r,\tau\) times \(E_T^{C_6}\). Large radius shells \(r\ge1\) can use unit scale with polynomial cost in \(T\). These are fixed constants in the exponents. The resulting bounds pass to the measures by local testing inside a slightly larger target ball.

Now keep \(|t|\le M\). On any escaping sequence a limiting normalized direction \(q\) has unit Hermitian norm, \(q^2=dt(q)=0\), and \(d\cdot\Im q=0\). Thus (347.1) gives, by compactness,
\[
           \Re((d\cdot Z)^2)\ge c_M |Z|^2-C_M
\]
on these graphs and their finite limits, with \(c_M>0\). This also covers a bounded set of targets by adjustment of \(C_M\). In particular Gaussian damping beats the preceding costs for each fixed \(\eta>0\). Both the left side in (347.2) and the measure on its right before convolution have finite absolute moments of every polynomial order on these slabs.

The cutoff proof of (345.3) gives the \(\bar a\) derivative of the left side equal to \(\pi_*(h\,\sigma_a)\). Only the base cutoff and the marker and clearance cutoffs need to be differentiated, since \(h\) is holomorphic on the free graphs and continuous on their marked closures. To invert this equation, test in \(t\) with any compactly supported smooth function. This gives an integrable function of \(a\) whose \(\bar a\) derivative is a finite measure. For a compactly supported function with that property, convolution with \(K\) inverts this derivative by \(\partial_{\bar z}(1/(\pi z))=\delta_0\), which follows by integration around a small disk. For the present function first multiply by a radial cutoff equal to one on \(|a|<L\), zero beyond \(2L\), with derivative \(O(1/L)\). On compact sets the error after convolution from the derivative of the cutoff is at most \(O(L^{-2})\) times the full \(L^1\) norm. Convolution of the cut-off measures converges on compact tests by local integrability of \(K\) and finite mass. This proves (347.2) for product tests, hence as distributions. Taking \(J=P^j\lambda^m r_c^l\) gives the same pole reconstruction as in (345.4) with the extra nonzero factor \(\exp[-\eta(d\cdot Z)^2]\) at each target. To avoid cancellation between distinct \(\lambda\)'s at the same marker, use **all** longitudinal powers at each possible marker pole: the distinct longitudinal values have independent finite moment sequences, and both markings at the same \(\lambda\) have the same nonzero damping. Thus no marker pole can be absent in every longitudinal moment, and the finite longitudinal partial fractions remove the known damping.

# Proposition 348. Positive contact measure above each strict threshold on exact oblique sections

## statement

Use the coordinates and notation of Proposition 347. Write \(D=F+\widetilde F,\ D^\sharp=G+\widetilde G\), where the tilde reverses the signs of **all** source roots in the same integral expression, whether the reversed marking is reached or not. The sums are entire. Consider any finite sum of observables
\[
        H=P D D^\sharp \sum_j J_j\exp[-\eta_j(d\cdot Z)^2],
                        \qquad \eta_j>0,                              \tag{348.1}
\]
with \(J_j\) as in Proposition 347. Let \(Z_0\in\mathcal D\) be marked, let \(t_0=t(Z_0)\), and suppose \(0<\rho<|H(Z_0)|\).

There are a disk \(V\) about \(t_0\), a compact set \(L\) of **nonreal** marked terminals in \(\operatorname{supp}|\sigma_a|\) where \(|H|\ge\rho\), and a constant \(c_*>0\) such that for every Borel \(E\subset V\)
\[
             |\sigma_a|(L\cap\{t\in E\})\ \ge\ c_*\,|E|_2 .          \tag{348.2}
\]
In particular \(L\) meets every exact plane \(t=t_1\), \(t_1\in V\). These meetings can be limits of the contributing first-jet configurations in Proposition 346. No assertion of regularity of a particular fiber is needed.

For any tuple of observables (348.1), its value at \(Z_0\) lies in the polynomial hull of the image of \(\operatorname{supp}|\sigma_a|\cap\{t=t_0\}\) with the origin adjoined. If any observable is nonzero at \(Z_0\), one may use just the closure of the image of the **nonreal** support on that plane. The polynomial hull of a compact set here consists of the points satisfying every polynomial maximum inequality on that set.

## proof

**Excluding real limits.** With \(q\) the physical conormal on \(\Gamma=\partial A\), the formula of Proposition 256 gives
\[
       D=2e^{ikd\cdot Z}-\int_\Gamma
                  \frac{2i\sin(kr_y)}{4\pi r_y}q(y)\,dS_y,
            \qquad D^\sharp(Z)=\overline{D(\bar Z)} .
\]
The sine quotient is entire in the squared distance. At a real terminal on the reversed marking, the physical sign has both fields zero by the wall condition, and the limiting reversed fields also vanish. Hence \(D=D^\sharp=0\). Indeed the two-point estimates of Proposition 344 identify the positive limiting jets with the real exterior jets by approach along exterior real normals, and the sum formulas pass to the limit.

On the physical marking there cannot be free zeros tending to a real wall point with \(q\ne0\). To see this let \(Z=X+iV\) tend there, \(h\) the signed distance of \(X\) to the wall, \(y\) its closest point and \(n\) the outer normal there. The two-point estimate gives
\[
     F(Z)=q(y)(h+i n\cdot V)+O((|h|+|V|)^2).
\]
A zero would require \(|h|+|n\cdot V|\le C(|h|+|V|)^2\). The circle consists of \(X+u\) with \(u\perp V,\ |u|=|V|\) for \(V\ne0\). Minimizing the linearized signed distance on this circle gives
\[
           h\ \ge\ |V-(n\cdot V)n|-C|V|^2
\]
by freeness, also valid at \(V=0\). Together these inequalities are impossible for a sufficiently small nonzero \(|h|+|V|\). At \(q=0\) the physical marker vanishes. This proves \(H=0\) on all real limits of the terminal support.

**A bounded cutoff.** Choose
\[
        \rho<\rho_1<\beta<h_0<|H(Z_0)|
\]
and a smooth nondecreasing \(f\) equal to zero up to \(\rho\) and one from \(\rho_1\) onwards. Choose disks \(U,V\) with compact closures in an implicit base neighborhood of \(Z_0\), containing the base point and such that its graph has \(|H|\ge h_0\) throughout their product. Work on a slightly larger bounded \(t\)-disk, without restricting \(a\). The graph and boundary portions with \(|H|\ge\rho\) remain in a fixed compact marked set on closed subdisks, by the Gaussian estimate of Proposition 347. There \(P\) is bounded away from zero. In particular the graph counts over any base are uniformly bounded on that portion.

For \(n\ge20\) set
\[
 T_n=\sum_{\mathcal D_{a,t}} f(|H|)H^n .
\]
On the slab, as distributions,
\[
 \partial_{\bar a}T_n=\pi_*\big[f(|H|)H^n P^{-20}\sigma_a\big]+R_n,
 \qquad R_n=\sum_{\mathcal D_{a,t}} H^n\partial_{\bar a}^{\,\rm graph} f(|H|).
                                                                    \tag{348.3}
\]
All quotients are used only where the cutoff can contribute. For this calculation first take \(J_j\) with continuous first derivatives bounded on the compact portion of the marked closure in question. Equation (348.3) follows by the integration by parts in (344.1) with this additional cutoff. Here \(|R_n|\le C\rho_1^n\) uniformly, with support over a fixed bounded \(a\)-set. In fact the same calculation requires only a bounded graph derivative of the cutoff. Below we remove even this requirement.

**Uniform detection of a large root.** For all bases in \(U\times V\) the lists of values with \(|H|\ge\rho\) have bounded length and bounded entries and include one entry of modulus at least \(h_0\). Pad by zeros to the common length bound. For every fixed \(N\ge20\) there is a finite \(N'\ge N\) such that
\[
                  \sum_{n=N}^{N'}\beta^{-n}|T_n|\ge1                \tag{348.4}
\]
on this whole product. Indeed consider the compact set of all such bounded lists with maximum at least \(h_0\). On each list \((u_j)\) the generating function of the sums starting at \(N\) is
\[
                 \sum_j f(|u_j|)u_j^N/(1-zu_j).
\]
There is a pole of modulus at most \(1/h_0\), since equal values of maximum modulus carry the same strictly positive multiplicity factor. Thus some \(n\ge N\) has \(\beta^{-n}|\sum_j f(|u_j|)u_j^n|>1\). Continuity for each fixed \(n\) and compactness give the finite upper index.

Convolve (348.3) in \(a\) with \(1/(\pi a)\) as in Proposition 347, now with compact \(a\)-support locally in \(t\). Its absolute kernel integrates over \(U\) to a bound uniform in the position of the pole. Consequently
\[
        \int_{U\times E}|T_n|
          \le C_n|\sigma_a|(L\cap\{t\in E\})+C\rho_1^n |E|_2 ,
\]
where \(L\) is the terminal support over \(\bar V\) with \(|H|\ge\rho\). The constant in the second term is independent of \(n\). This follows as a measure inequality even if the projection of the variation has a singular part, by testing the convolution and applying Fubini to its absolute kernel. Choose \(N\) so large that \(C\sum_{n\ge N}(\rho_1/\beta)^n<|U|_2/2\), then \(N'\) by (348.4). Integration of (348.4) proves (348.2).

**Continuous boundary observables.** In the preceding calculation one may replace the cutoff by a smooth function \(\psi\) of the ambient marked variables between zero and one, equal to one on \(|H|\ge\rho_1\) and zero on \(|H|\le\rho\) on the relevant marked closed set, compactly supported over the bounded \(t\)-range under consideration. For example separate these disjoint closed sets on a slightly larger closed slab by finitely many smooth bumps covering the compact first set, inside a bounded region disjoint from the second set. Work on the closure of the common graphs, so the decay at infinity applies. Then (348.3) with \(\psi\) in place of \(f\) uses only holomorphy of \(H\) on the graphs and continuity up to their marked limits. The derivative bound follows from (344.3) and compactness where \(\psi\) varies on the graphs, and still costs \(C\rho_1^n\). In (348.4) use lists \((u_j,\psi_j)\) with \(0\le\psi_j\le1\), requiring a term of modulus at least \(h_0\) with \(\psi_j=1\). This condition is closed and that term still supplies a pole regardless of the other nonnegative weights. Thus the estimates apply to the entire stated class.

The set \(L\) is compact by the bounds above and contains no real point. Its projection is closed and contains \(V\) by (348.2). Letting \(\rho\) increase gives the scalar maximum inequality on the exact plane, with attainment at a nonreal terminal for a positive value. Finally if \(H_*\) is nonzero at the starting point, apply this inequality to \(H_* Q(H_1,\ldots,H_m)^j\) for every positive integer \(j\) and every polynomial \(Q\). These are finite sums of the same form by expansion. Take \(j\)-th roots and let \(j\) tend to infinity, using boundedness of \(H_*\) on the plane's terminal support. This proves the hull assertion, including constant terms. If all observables vanish there is only the origin to test. The images have no additional limit at infinity except possibly zero.

At a regular real rival patch in the fluid of \(A\) the starting hypothesis is effective. Choose a transverse \(w\) and the physical mark. The marker is nonzero there. The sine formula expresses \(D\) as a nonzero atom plus an \(L^1\) angular integral by spherical integration of the exponential. Thus \(D\) cannot vanish on any open subpatch by Proposition 29. Where \(D\ne0\), taking \(J=1\) supplies the required nonzero test. No condition on the geometry elsewhere or on the other joint-fluid components was used.
