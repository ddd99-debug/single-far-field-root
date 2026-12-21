# One real return trace near a common support

MT author result. Fix the original prescribed \(k,d,p(X)=e^{ikd\cdot X}\), with its coefficient equal to one. Use the true outgoing Dirichlet exteriors of legal connected-boundary materials. For any pair let \(E\) denote the unbounded component of their common exterior, and use a single constant \(|\eta|=1\). Write
\[
 V_D=\Re(\eta U_D),\qquad V=V_A-V_B,\qquad
 \epsilon=\sup_{\partial E}|V|.
\]
The individual fields extend continuously to the relevant sides. Only the traces from \(E\) enter \(\epsilon\). No assumption is made on the return from the other parts of the material.

## Result

Consider a fixed compact smooth family \(\mathcal K\) of legal bodies. More explicitly one may use a finite collection of compact parameter sets of smooth embeddings, compact in \(C^\infty\), with legal limits in the same class. Its members thus have uniform smooth charts, a positive tubular radius and bounded size. Constants in this result are allowed to depend on the family and the experiment. The phase can even range over the compact unit circle, while remaining fixed in every experiment.

1. On the wall of \(A\in\mathcal K\), let \(D_r\) be a sufficiently small coordinate disk of radius \(r\). The set of base points \(Y\in D_r\) whose open *outward* normal segment of length \(\delta\le r\) contains a zero of \(V_A\) has surface area at most
\[
                                    C r\delta .                     \tag{A1}
\]
The same bound applies to the normal projection of any outer wall of a matching material in this layer, wherever the outer wall is in \(\partial E\). No smoothness bounds or whole-wall ordering of the other material are used in this assertion. The zero test concerns the real total field itself. It is stronger than requiring the full complex field to vanish at a selected point.

2. For \(A,B\in\mathcal K\) there are fixed positive thresholds \(d_*,s_*,\epsilon_*\) with the following property. Suppose that at one \(X\in\partial A\), a point \(Y=X+h\nu_A(X)\in\partial B\) satisfies
\[
              |h|<d_*,\qquad |\nu_B(Y)-\nu_A(X)|<s_* .              \tag{A2}
\]
Require that the fluid immediately above the outer of these two nearby sheets, along the same normal, belongs to \(E\). If \(\epsilon<\epsilon_*\) then \(\partial B\) is a global normal graph over \(\partial A\). Its signed height \(h\) satisfies for every fixed integer \(j\ge0\) and \(0<\theta<1\)
\[
                           \|h\|_{C^j}\le C_{j,\theta}\epsilon^\theta .
                                                                         \tag{A3}
\]
There is no sign restriction on the displacement, so the result includes repeated crossings and arbitrary changes of sign near a contact. The estimate has a common threshold for getting the global graph, with higher constants allowed in (A3). In particular if a positive lower bound on \(|A\triangle B|\) or a transverse wall intersection with a fixed positive angle is retained, then the presence of even one point as in (A2) forces a uniform positive lower bound for the single real return trace \(\epsilon\).

The older **R8** exposed-tangency report proves that exact matching with an exposed common open patch propagates over a whole boundary component. Here connected boundaries make the two bodies identical in that case. The point of (A1)–(A3) is quantitative control of *nonzero* gaps, including footprints shrinking to a point, and the use of the real return alone for (A3). Section 5 gives an independent pressure estimate on the actual nearly paired pieces that includes all multiple scattering. A separate note explains how to replace the boundary observation by interior measurements with uniform access.

## 1. Uniform finite type of the actual real pressure

Local smooth norms of the pulled-back fields on a fixed collar are bounded on \(\mathcal K\), with continuous dependence on the embedding. Indeed near each reference body use a smooth tubular extension of the wall change supported in a fixed ball and pull back the problem with the exact outgoing Dirichlet-to-Neumann condition on the enclosing sphere. The fixed inverse is bounded by the coercive form with compact mass perturbation and outgoing uniqueness. The form and uniqueness argument are given in **sp-screen.md**, §6. Operator perturbation gives convergence in \(H^1\) and local smooth estimates in the boundary charts give higher convergence. A finite subcover suffices.

For clarity, the finite-order argument underlying **R8** and HT/author/edge.md §1 can be reproduced directly here. The function \(V_A\) is nontrivial by the unit sinusoid at infinity. If its real pressure \(q=\partial_{\nu_A}V_A\) were flat at a point of the wall then all one-sided derivatives of \(V_A\) would vanish there. In normal coordinates the equation solves for the second normal derivative in terms of tangential derivatives and derivatives of normal order at most one. Repeated differentiation gives the claim, since both initial traces are flat.

To see that this is impossible, lift \(V_A\) to a harmonic function \(e^{k t}V_A\) with one additional real coordinate. In smooth normal coordinates about the lifted wall its equation is in divergence form with vanishing mixed normal-tangential blocks. Extend the coefficients evenly and the solution oddly across the boundary. The reflected function \(f\) is \(C^1\), piecewise smooth and solves \(\operatorname{div}(G\nabla f)=0\) weakly by flux cancellation. In orthonormal coordinates at the point \(G(0)=I\), with \(G\) symmetric, Lipschitz and uniformly positive nearby. In dimension \(n=4\) set
\[
 \mu=\nu^T G\nu,\quad \nu=X/|X|,\quad Z=GX/\mu,\quad
 H(r)=\int_{\partial B_r}\mu f^2,\quad
 D(r)=\int_{B_r}\nabla f\cdot G\nabla f .
\]
Both \(H,D\) are positive at sufficiently small radii by the energy identity, odd reflection and nontriviality on the fluid side. For almost every radius,
\[
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 D'&=((n-2)/r+O(1))D+
          2\int_{\partial B_r}(\nu\cdot G\nabla f)^2/\mu .
 \end{split}
\]
For the first identity differentiate on the sphere and use \(D=\int_{\partial B_r} f\,\nu\cdot G\nabla f\). The difference vector \(\mu\nu-G\nu\) is tangential, \(O(r)\), with bounded derivative, so its term is \(O(H)\) by tangential integration by parts. For the second, integrate the divergence of
\((\nabla f\cdot G\nabla f) Z-2(Z\cdot\nabla f)G\nabla f\).
Its volume integral is \((n-2)D+O(rD)\) since \(\nabla Z=I+O(r)\). On the sphere \(Z\cdot\nu=r\) and \(Z\cdot\nabla f=r\nu\cdot G\nabla f/\mu\). The reflected interface terms cancel by continuity. Cauchy–Schwarz now gives \((\log(rD/H))'\ge-C\). Hence \(rD/H\) is bounded from above towards zero and the first identity gives \(H(r)\ge c r^{C'}\) for some positive constants. This contradicts flatness.

More generally use any uniform smooth transverse chart \((y,t)\), \(y\in\mathbb R^2\), \(t\ge0\), with boundary \(t=0\) and \(\partial_t\) pointing into the fluid at a uniformly positive angle. The derivative
\(f_1(y)=\partial_t V_A(y,0)\) is a smooth nonvanishing factor times \(q\), so has the same pointwise order of vanishing. We use only compact collections of such charts. In particular this permits the normal fibers of one body as coordinates for a second body with close normals, after translation by its variable graph height.

At any chart center choose an integer \(k_0\) with a nonzero derivative of \(f_1\) of order \(k_0\); this local integer is unrelated to the wavenumber \(k\). If \(k_0>0\), choose \(k_0+1\) nonparallel unit directions in the coordinate plane on which the order-\(k_0\) homogeneous polynomial is nonzero. Their directional derivatives span the derivatives of each order \(j\le k_0\) by polynomial interpolation on distinct slopes. By continuity one obtains on a larger chart disk, for each chosen direction \(e\),
\[
                  0<m_0\le|\partial_e^{k_0} f_1|\le M_0.
\]
For \(k_0=0\) use \(|f_1|\ge m_0\). Compactness allows finitely many such charts and direction lists, a common positive margin and upper bounds. In particular the integers are at most a fixed \(N\ge1\). We may take all sufficiently small disks inside smaller members of this cover. All smooth norms used below are uniformly controlled.

## 2. Loss of only a linearly small area

Fix a disk of radius \(r\) in such a smaller chart. Let \(0<\sigma\le r\), with \(r\) sufficiently small. For \(k_0\ge1\), intersect a line in a chosen direction with the larger chart disk. On that interval the restrictions \(g=f_1\) and \(g'\) have at most \(k_0\) and \(k_0-1\) distinct zeros by Rolle's theorem. Remove the portions of the line within distance \(\sigma\) of any such zero. Integrating over the transverse line parameter and taking the finite union over directions costs at most \(Cr\sigma\) of area in the small disk. One can use closed subintervals inside the larger disk for the zero sets, since the smaller disk has a fixed margin.

At each remaining point \(s\) of the line there is a one-sided interval of length \(\sigma\) ending at \(s\) on which \(|g|\le|g(s)|\). Indeed \(g\) and \(g'\) have constant signs on the centered interval, so take the side where the modulus decreases. Interpolating at \(k_0+1\) equally spaced points and using the bound below on the \(k_0\)-th derivative gives
\[
                        m_0\sigma^{k_0}\le C|g(s)|.
\]
For example the forward difference of order \(k_0\) has absolute value at least \(m_0(\sigma/k_0)^{k_0}\) by repeated integration with fixed sign. Taylor expansion through order \(k_0-1\) evaluated at \(k_0\) distinct equally scaled points of the same interval gives
\[
 \sigma^j |g^{(j)}(s)|\le C\big(|g(s)|+M_0\sigma^{k_0}\big)
                     \le C'|g(s)|,\quad 1\le j\le k_0 .
\]
For the last derivative the upper bound itself suffices. Thus on the complement of the exceptional set
\[
 |f_1|\ge c\sigma^{k_0},\qquad
 |D_y^j f_1|\le C\sigma^{-j}|f_1|\quad(0\le j\le k_0).               \tag{A4}
\]
For \(k_0=0\) these conclusions hold without removing anything.

Let \(f_l=\partial_t^l V_A(y,0)\). In the chart, the coefficient of \(\partial_t^2\) is bounded away from zero. Solving for this derivative and differentiating repeatedly shows that \(f_l\) is a linear combination of tangential derivatives of \(f_1\) of orders at most \(l-1\), with smooth bounded coefficients, for \(1\le l\le k_0+1\). At the recursion step the term of mixed type adds one tangential derivative to \(f_{l-1}\) and a purely tangential second derivative adds two to \(f_{l-2}\). The initial trace \(f_0\) is zero. Consequently
\[
 \left|\frac{V_A(y,t)}{t}-f_1(y)\right|
     \le C |f_1(y)|\sum_{j=1}^{k_0}(t/\sigma)^j+C t^{k_0+1},
             \qquad 0<t\le\sigma .
\]
By (A4) one can choose a fixed small \(a_0>0\) so that for \(0<t\le a_0\sigma\) the right side is at most \(|f_1|/2\). We have proved the useful stronger form
\[
 |V_A(y,t)|\ \ge\ \tfrac12 t|f_1(y)|
             \ \ge\ c t\sigma^N,\qquad 0<t\le a_0\sigma             \tag{A5}
\]
off a set of area at most \(Cr\sigma\), simultaneously on the entire indicated segment. For \(\delta\le a_0r\) use \(\sigma=\delta/a_0\) for (A1); otherwise the trivial area bound suffices. Chart surface measure changes only the constants. For a projected outer wall in \(\partial E\), equality of the true far fields implies equality in \(E\) and hence zero trace of \(V_A\) on that wall wherever the projection is taken. This uses no continuation through a hidden common fluid.

## 3. The graph estimate on a small double chart

At a point satisfying (A2), uniform reach and the implicit function theorem give a chart in the normal tube of \(A\) in which
\[
       X(y,t)=Y_A(y)+t\nu_A(y),\quad
       \partial A:\ t=0,\qquad \partial B:\ t=h(y).
\]
For sufficiently small fixed thresholds the two fluids point towards increasing \(t\). The chart radius and height can be chosen uniformly small but positive. The graph has uniformly bounded smooth norms, and by shrinking the thresholds on gap and normal angle and the chart radius we can prescribe an arbitrarily small fixed slope bound \(\|\nabla h\|_\infty\le L\). There is no additional wall in this local box. Indeed positive reach and compactness give uniform individual embedded graph charts with a smaller surrounding box in which no other sheets occur. A near normal line intersection is unique within the chosen small tubular interval. The sub-box \(t>\max(0,h(y))\) up to a common roof is connected and lies in \(E\) by the exposure at the initial point. Thus throughout this smaller chart the higher of the two sheets belongs to \(\partial E\), even at sign changes.

The same transverse coordinate \(t\), after subtraction of \(h(y)\), is a valid outward coordinate for \(B\). The finite chart constants in (A5) may be chosen *before* the small slope \(L\), by working first with both normals making an angle well below \(\pi/2\) and the graphs on the larger fixed charts. This gives a compact collection of transverse systems, by the uniform implicit graph construction and smooth compactness. Subsequent restrictions of the disks do not change those constants.

Take a point in a smaller concentric disk, and write \(H=|h(y)|>0\). First suppose \(H\) is below a fixed small threshold. Choose a fixed \(\Gamma\) so large that in the disk of radius \(r=\Gamma H\), (A5) with \(\sigma=2H/a_0\) has an exceptional area strictly less than the disk area. Require \(L\Gamma<1/2\). Then \(h\) has constant sign on this disk with
\[
                         H/2\le |h|\le3H/2 .
\]
We require \(r\) smaller than the chart margin, which can be arranged for *all* such points of the smaller disk by taking the center gap threshold small and \(L\) sufficiently small after choosing \(\Gamma\). For example choose \(L<1/(100\Gamma)\), then a chart radius \(R\) realizing that slope, and require a center gap \(<R/(100\Gamma)\). For positive sign apply (A5) to \(V_A\) and use \(V_B=0\) on the higher sheet. For negative sign use \(V_B\) and \(V_A=0\) on the higher sheet. In either case a point outside the exceptional set gives
\[
                  \epsilon\ge c H^{N+1}.
\]
Zero displacement needs no estimate. Therefore the entire smaller chart has
\[
         \|h\|_\infty\le C\epsilon^{1/(N+1)},\qquad
         \|\nabla h\|_\infty\le C\epsilon^{1/(2N+2)}              \tag{A6}
\]
on a further fixed interior disk, by one-dimensional interpolation with the bounded second derivatives. The estimates also hold with a local supremum on the outer boundary of this chart in place of \(\epsilon\). In particular (A6) improves the gap and normal angle at the center to less than half of the thresholds for all sufficiently small \(\epsilon\).

## 4. Propagation and the near-Lipschitz exponent

In the proof of (A2)–(A3) take the thresholds strictly smaller than the preliminary ones that guarantee the charts. Form the subset of \(\partial A\) where a normal intersection with \(\partial B\) meets (A2) and the local upper side is in \(E\). It is open by the implicit function theorem and local connectedness of the upper side. For small \(\epsilon\), (A6) gives the uniform improvement at each center. If centers converge to a point of \(\partial A\), the corresponding normal intersections have a subsequence converging with both strict thresholds. The new double chart again has upper side in \(E\), since its common roof is connected to the upper side of a nearby old chart by the overlapping graph descriptions. Thus the set is also closed. Connectedness of \(\partial A\) gives all of \(\partial A\). The locally unique normal intersections make one smooth graph. Its image is relatively open in \(\partial B\) by the transverse graph charts and closed by compactness. The connected boundary assumption gives all of \(\partial B\). This argument rules out additional unexamined branches elsewhere in either boundary.

The preliminary bound can now be sharpened. Write \(H=\|h\|_\infty>0\). The compact geometry gives for each fixed integer \(m\ge2\)
\[
                     \|\nabla h\|_\infty\le C_m H^{1-1/m} .
\]
For completeness this follows in the uniform chart cover by Taylor interpolation at step \(H^{1/m}\) in each coordinate direction, using the uniform \(m\)-th derivative bound. Around a maximum of \(|h|\) a disk of radius \(r=c_m H^{1/m}\) therefore has constant sign and thickness between \(H/2\) and \(H\). In (A5) use \(\sigma=c' r\), with \(c'>0\) so small the exceptional set does not occupy the disk. For sufficiently small \(H\) we have \(H\le a_0\sigma\). This gives \(\epsilon\ge c_m H^{1+N/m}\). For larger \(H\) the preliminary bound suffices after adjusting constants. We obtain
\[
                    \|h\|_\infty\le C_m\epsilon^{m/(m+N)} .
\]
Interpolating again with the \(m\)-th derivative yields \(\|h\|_{C^j}\le C_{j,m}\epsilon^{(m-j)/(m+N)}\) for \(j<m\). Taking \(m\) large proves (A3). The volume estimate follows by integration in the fixed tube, since the two bodies are on the same side and their entire boundaries are these graphs. For example interpolate the graph height from zero to \(h\) by a normal diffeomorphism supported inside the tube. At any wall intersection the angle between the two normals is bounded by \(C\|h\|_{C^1}\), which proves the claim about a retained transverse angle.

For an isolated exact equal-data pair the finite family containing just its two bodies is compact. Hence the same proof at a contact with identical normals and locally common exterior side gives \(h=0\) globally. This recovers the relevant connected-boundary case of **R8**. It does not supply a universal contact threshold independent of all geometric and pressure bounds.

## 5. Contribution of thin ordered pieces to the actual return

For this paragraph assume a true match. In a fixed finite set of uniform graph charts take pairs of wall portions with inner point \(Y\) on one wall and outer point \(Y'=Y+h\nu(Y)\) on the other, with \(0<h\le\delta\). Require \(Y'\in\partial E\) and a lower bound \(|\nu(Y)\cdot\nu'(Y')|\ge c_0>0\). Use one-to-one pairings in each chart, with the outer wall given by a bounded-slope normal graph over the inner wall. The selected sets can have arbitrary small components and need not fill the charts. The roles of the two bodies may be interchanged on different pieces. Let \(\mathcal S_\delta\) denote the union of all resulting inner and outer portions on one of the two bodies.

For **both** complex physical pressures one has
\[
        |q_{\rm in}(Y)|+|q_{\rm out}(Y')|\le C\delta^2,\qquad
        |\mathcal S_\delta\cap B_r(Z)|\le C\min(r^2,\delta r)       \tag{A7}
\]
for \(0<r\) up to a fixed enclosing diameter, with area on the left. Indeed \(U_{\rm in}(Y')=0\) by exterior equality. The true zero wall at \(Y\) gives \(\partial_\nu^2 U_{\rm in}(Y)=-H(Y) q_{\rm in}(Y)\), where \(H=\operatorname{div}\nu\). This follows from the boundary Laplacian decomposition with zero trace. The one-sided normal Taylor formula gives
\[
                 0=h(1-hH/2)q_{\rm in}(Y)+O(h^3).
\]
Uniform third derivative bounds prove the first pressure estimate. Differentiating the normal Taylor expansion gives \(|\partial_{\nu(Y)}U_{\rm in}(Y')|\le C h^2\). On the outer wall the gradient is the outer normal times \(q_{\rm out}\), using the limit of the common gradient from \(E\). The angle bound gives the other estimate. For \(r\ge\delta\), (A1) controls the inner footprint in a disk of size \(O(r)\) and the graph Jacobian bounds the outer footprint; all partners of a point in \(B_r(Z)\) lie in \(B_{2r}(Z)\). For \(r<\delta\) use the uniform individual wall area bound. Finitely many charts absorb larger radii. No assertion of an outer-pressure bound is made when the projection degenerates at a right angle.

For \(\Phi_k=e^{ik|\cdot|}/(4\pi|\cdot|)\), extend the total by zero into its body. Its distributional Helmholtz source is \(q\,dS\), hence
\[
               U=p-\int_{\partial D}\Phi_k(\,\cdot-Y)q(Y)\,dS_Y .
\]
All returns, including scattering from every other piece back onto this one, are already in \(q\). It follows from (A7) that the term from \(\mathcal S_\delta\) alone has the bounds
\[
 \begin{split}
 \sup_X\left|\int_{\mathcal S_\delta}\Phi_k(X-Y)q(Y)\,dS_Y\right|
    &\le C\delta^3(1+|\log\delta|),\\
 \sup_{\operatorname{dist}(X,\mathcal S_\delta)\ge d_0}
  \left|\partial_X^\beta\int_{\mathcal S_\delta}\Phi_k(X-Y)q(Y)\,dS_Y\right|
    &\le C_{\beta,d_0}\delta^3
 \end{split}                                                       \tag{A8}
\]
for each fixed \(d_0>0\). For the first bound, on dyadic distance shells up to \(\delta\) the integral of the absolute kernel costs \(O(\delta)\) in total. On the subsequent shells to a fixed diameter it costs \(O(\delta)\) per shell by the second bound of (A7). Multiply by the pressure bound. The FF4 contribution is likewise \(O(\delta^3)\) uniformly on the observation sphere by the integral against \(e^{-ik\omega\cdot Y}\).

These are estimates on the actual layer density in a hypothesized exact match. They do not estimate the change in the entire solution when the material is removed, since that operation can alter the pressure on the complementary wall. Exactly shared exposed pieces are covered directly by §4. Pieces intersecting the mirror plane at a transverse angle and failing the same-side hypotheses require a different test.

## 6. Oppositely facing pieces

There is also a uniform obstruction on the other side of a tangency. With possibly smaller fixed thresholds, suppose
\[
  X\in\partial A,\quad Y=X+h\nu_A(X)\in\partial B,\quad
  0<h<d_*,\quad|\nu_B(Y)+\nu_A(X)|<s_*,\quad (X,Y)\subset E.        \tag{A9}
\]
Here \((X,Y)\) denotes the open straight segment. Then \(\epsilon\) is bounded below by a positive constant. A similar conclusion holds at an exposed intersection with the opposite-normal inequality in (A9), even if the segment there has zero length.

To prove this take the same small normal graph charts as in §3, except now the exterior of \(B\) is below its graph. For each positive height in the connected open base component of \(\{h>0\}\) containing the initial point, the vertical gap \(0<t<h(y)\) belongs to \(E\). Indeed the union of these intervals over that component is connected. For any point in that component in the smaller disk, (A5) applied to the inner wall \(A\) as in §3 still gives \(h(y)\le C\epsilon^{1/(N+1)}\). The test disk lies in the same positive component by the slope bound and the positive height at its center. No assertion is made on disconnected base components.

The gradient at the center is now bounded by \(C\epsilon^{1/(2N+2)}\). In fact if \(p_0=|\nabla h(0)|>0\), proceed from the center in the direction of the gradient for a length \(c p_0\). The uniform second derivative bound and the slope bound allow a fixed \(c>0\) such that the segment stays in the smaller disk with directional derivative at least \(p_0/2\). It remains in the positive component. The resulting height is at least \(c p_0^2/2\), which proves the estimate. As in §4 both inequalities in (A9) improve strictly at sufficiently small \(\epsilon\).

Take the subset of \(E\) consisting of all points belonging to open segments as in (A9). This subset is open by the graph description and normal coordinates. For small enough \(\epsilon\) the improvements just proved make it relatively closed in \(E\). In detail, if \(Z_i=X_i+t_i\nu_A(X_i)\to Z\in E\) with \(0<t_i<h_i\), pass to a convergent subsequence of the endpoints and the distances. In the limit \(t>0\) and \(t<h\) since \(Z\) belongs to neither wall. The limiting normal segment is inside the same type of double chart, its whole interior is in the common fluid, and it contains \(Z\), so belongs to \(E\). The improved thresholds ensure the strict bounds in (A9). Thus a nonempty such subset would fill \(E\), yet all these segments lie in a bounded tube and \(E\) is unbounded. This proves the obstruction. For an exposed intersection with nearly opposite normals, take points of \(E\) approaching the intersection in its local chart. They lie in positive vertical gaps satisfying (A9) at their projections. This proves the asserted zero-length case.

In particular a distinct exact match in the connected-boundary problem cannot have **any** exposed tangential coincidence. Same and opposite normals are both covered. This conclusion uses no assumptions on hidden components and recovers the needed older contact result from the present estimates.
