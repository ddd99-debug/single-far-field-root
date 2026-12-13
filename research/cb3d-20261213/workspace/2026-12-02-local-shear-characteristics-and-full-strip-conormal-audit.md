# A local graph with a natural boundary: uniform Cauchy data and the two characteristic coordinates

This note verifies the local steps for a compact set of positive frequencies and unit plane directions. Let an analytic reference wall contain a graph \(Y_*(u,v)=(u,v,g(u,v))\) over a rectangle. Fix successively smaller open rectangles with positive margins. On the perturbed wall put
\[
 Y(u,v)=(u,v,G(u,v)),\qquad G=g+\epsilon H_\tau(u).
\]
The original global deformation may be the real shear in the third coordinate by \(\epsilon H_\tau(x_1)\). The following arguments use only the displayed local graph once the ordinary physical forward estimates are known. Assume \(g\) holomorphic on a fixed wider complex neighborhood, and \(H_\tau\) holomorphic for \(|\operatorname{Im}u|<\tau\), real on the real axis, with uniform \(C^m\) bounds up to the two edges on the larger graph rectangle, for instance \(m\ge8\). No continuation of \(H_\tau\) across either edge is supposed. Constants are uniform as \(\tau\) is reduced under these derivative bounds. The amplitude \(\epsilon>0\) is small in the corresponding real boundary norms.

## 1. Cauchy data on the whole open normal strip, with a uniform first derivative

Write \(q(u,v)\) for the actual exterior unit-normal derivative evaluated at \(Y(u,v)\). For a compact frequency and direction set, the forward solutions of the perturbed walls and their boundary traces through fixed finite smooth order are uniformly bounded when the walls are sufficiently close to the base wall. This follows by a collar pullback into a fixed enclosing ball with the exact outgoing Dirichlet-to-Neumann map, uniform bounded inversion on the compact real parameter set and local elliptic regularity with zero Dirichlet data. A cutoff of the *ambient change of variables* near the enclosing sphere keeps that sphere fixed, irrespective of the global shear at infinity.

Choose one real smooth \(\chi(u,v)\in[0,1]\), supported in the large graph rectangle and identically one on a neighborhood of the smaller working rectangle. Reparametrize by
\[
      (u,v)\mapsto(u+\chi b_1,v+\chi b_2).
\]
For real small \((b_1,b_2)\) this is a wall diffeomorphism. Extend it to a collar diffeomorphism equal to the identity near the enclosing sphere. For example, in fixed real coordinates \(Y(u,v)+t\nu(u,v)\) add
\[
   \chi_0(t)\,[Y(u+\chi b_1,v+\chi b_2)-Y(u,v)]
\]
with \(\chi_0\) equal to one at zero, smoothly cut off inside the tube. For complex parameters the same formula gives the coefficient extension on the *fixed real* domain. The spatial cutoff need only be smooth. Its values are real and \(0\le\chi\le1\), so \(|\operatorname{Im}b_1|<\tau\) uses \(H_\tau\) only inside its stipulated strip. Each finite spatial derivative is bounded up to the parameter edge from the corresponding derivatives of \(G,\chi,\chi_0\). In particular the \(C^3\) size of the change from the identity is \(O(|b_1|+|b_2|)\) uniformly, by integrating its parameter derivative along the segment from zero and using the extra derivative available in \(m\). Fixed real margins let the real parts of both parameters vary around zero. Choose a small fixed \(B>0\), and then take \(\tau\ll B\), to retain uniform invertibility for \(|\operatorname{Im}b_1|<\tau,\ |\operatorname{Im}b_2|<B\), with suitably small real parts. For a compact frequency set this is an ordinary small bounded-operator perturbation on the variational space. One can alternatively impose a fixed dissipative Robin condition on the enclosing sphere with the physical Cauchy combination as a fixed inhomogeneous forcing, since the reparametrization is identity there.

The pulled-back solution depends holomorphically on the two complex parameters on these open domains. Local boundary regularity in a wall chart gives a uniform \(H^4\) bound there, after restriction to a slightly smaller chart, using the uniform coefficient derivatives and the uniform physical \(H^1\) bound. The resulting conormal, transformed back with the inverse derivative matrix and the analytic unit normal to \(G\), has a uniform \(C^1\) bound at real base points of the smaller rectangle, also when \(b\) approaches the parameter edges. The graph normal denominator has an analytic nonvanishing square root since the complex gradient stays close to its real values. For real \(b\) this scalar is exactly \(q(u+b_1,v+b_2)\) on the rectangle where \(\chi=1\), so the holomorphic parameter extension supplies the desired actual complex conormal. Its first complex derivatives are bounded **on the original strip**, since spatial differentiation in the real base variables at \(\chi=1\) gives the very same derivatives: first for real \(b\), then for their holomorphic continuations. The complex derivatives can also be obtained by differentiating the pulled-back boundary problem, using uniform derivatives of \(G\) at the same strip width. A Cauchy derivative estimate in \(b_1\) at distance \(\tau-|\operatorname{Im}b_1|\) would lose the required uniformity. Pure \(H^2\) regularity would not control the pointwise wall derivative. The stated fixed finite-order regularity suffices.

On any preassigned real inner disk of the patch the true \(q\) cannot be identically zero at an experiment, by Cauchy uniqueness and the incident plane at infinity. Continuity in a compact real experiment set gives \(\inf_{k,d}\max_{\bar D_0}|q_*(u,v;k,d)|>0\) for the base wall and an interior closed disk \(D_0\) of positive radius. Small real perturbations preserve a fixed positive fraction of this bound. A slightly larger working disk and the uniform real \(C^1\) bound provide, for each experiment, a subdisk of uniform radius with a complex modulus lower bound. The center and the constant phase used to take a positive real quadrature may depend on the experiment.

## 2. The independent characteristic variables, with no loss at the \(u\)-edges

For real wall data put \(Q=\nabla_\Gamma u\), \(h=(Q\cdot Q)^{1/2}\), and choose the wall normal \(\nu\) so that depth in its direction enters the reference material. The two vectors \(L_\pm=Q\pm i h\nu\) satisfy
\[
  L_\pm\cdot Y_u=1,\qquad L_\pm\cdot Y_v=0,\qquad L_\pm^2=0 .
\]
The graph formulas using the inverse first fundamental form and its real nonzero determinant extend \(Q,h,\nu,L_\pm\) holomorphically at the complex wall parameters. Their denominators remain clear on the full thin \(u\)-strip and a fixed small \(v\)-strip by compact real margins and uniform finite derivative bounds. In particular the two \(L\)'s are distinct and \(Y_v,L_+,L_-\) form a uniformly invertible frame near the diagonal.

For independently prescribed \(\lambda_+,\lambda_-\) and \(\zeta=X_2\), solve
\[
 Y(\lambda_+,\eta_+)+t_+L_+(\lambda_+,\eta_+)
 =Y(\lambda_-,\eta_-)+t_-L_-(\lambda_-,\eta_-)=X,\qquad X_2=\zeta . \tag{1}
\]
There are four equations and four unknowns \((\eta_+,\eta_-,t_+,t_-)\). At the diagonal the solution is \(\eta_\pm=\zeta,\ t_\pm=0\). In the linearized homogeneous equations the first three give
\(Y_v(\dot\eta_+-\dot\eta_-)+L_+\dot t_+-L_-\dot t_-=0\), hence \(\dot t_\pm=0,\ \dot\eta_+=\dot\eta_-\). The last equation gives \(\dot\eta_+=0\) since \(Y_{v,2}=1\). This verifies the uniform noncharacteristic condition in this specific transverse coordinate.

Uniform solvability at almost separated strip edges does not require the inverse function theorem to consume any \(\lambda_\pm\)-width. Freeze both \(\lambda\)'s and use the iteration in the four unknowns only. At \((\zeta,\zeta,0,0)\) the discrepancy is \(O(|\lambda_+-\lambda_-|)\). Use the inverse of the diagonal matrix just computed at \((\lambda_++\lambda_-)/2,\zeta\); the midpoint stays in the same convex strip. On a fixed ball in the unknowns the derivative differs from that matrix by \(O(|\lambda_+-\lambda_-|+\text{ball radius})\). All evaluations in \(\eta_\pm\) use only a fixed additional part of the wider \(v\)-strip. For \(|\lambda_+-\lambda_-|=O(\tau)\) sufficiently small, contraction on a ball of size \(C|\lambda_+-\lambda_-|\) yields
\[
 |\eta_+-\zeta|+|\eta_--\zeta|+|t_+|+|t_-|
                          \le C|\lambda_+-\lambda_-|.
\]
The solution is holomorphic on the open parameter domain. Differentiation of the equations, with the same uniformly invertible derivative matrix, gives uniform bounds for any fixed order supported by the \(C^m\) input, in particular through second order on the closed parameter triangles by one-sided limits. This defines \(X=\Xi(\lambda_+,\lambda_-,\zeta)\). When \(\lambda_-=\bar\lambda_+\) and \(\zeta\) is real, uniqueness and conjugation show \(X\) real.

In the local single-ray chart \(X=Y(\lambda,\eta)+tL_\pm(\lambda,\eta)\), the gradient of \(\lambda(X)\) is exactly \(L_\pm(\lambda,\eta)\). Indeed it has scalar product one with \(Y_u+t\,\partial_uL_\pm\), and zero with \(Y_v+t\,\partial_vL_\pm\) and \(L_\pm\), by differentiation of \(L_\pm^2=0\). The three ray-coordinate derivatives remain independent at small \(t\). Thus \(\lambda_\pm\) in (1) are null coordinates for the Euclidean metric. Their cross derivative coefficient stays nonzero because on the real diagonal \(L_+\cdot L_-=2h^2>0\). Uniform local real inverses for \((\theta,s,\zeta)\mapsto\Xi(\theta+is,\theta-is,\zeta)\) follow from (1) and compactness. At \(s=0\), \(\nabla s=h\nu\) and the first nonzero normal component of \(\partial_s\Xi\) is \(1/h\). Smaller real disks with fixed margins give one-sided product coordinates to the whole real depths \(|s|\le\tau\). One may use inverse-derivative closeness to the central compact wall chart or a small uniform graph box. No coordinate extension through \(|s|=\tau\) is required.

## 3. Uniform lower bound for the continuation along the real columns

To obtain real unit characteristic speeds from the complex meridian coordinates, set
\[
                \lambda_+=\theta+i(T+S),\qquad
                \lambda_-=\theta+i(S-T).
\]
At real \(S=0,T=s\) this is the real column. On \(T=0\) both initial parameters equal \(\theta+iS\). The mixed \(\partial_{\lambda_+\lambda_-}\) term becomes a nonzero scalar multiple of \(\partial_T^2-\partial_S^2\), with only first derivatives and \(\partial_{\zeta}^2,\partial_{T\zeta},\partial_{S\zeta}\) as other terms. The backward characteristic simplex has \(|S|\le l-T\), so neither \(\lambda_\pm\) goes beyond its original strip at a final depth \(l<\tau\).

Precisely as for a global optical torus, introduce \(P,V_\pm=P_T\pm P_S,W=P_\zeta\). The true input is \(P=W=0\), \(V_\pm=h_1(\theta+iS,\zeta)\), where \(h_1=q/h\) on the real wall for the indicated normal choice. This identity has an analytic extension with uniform \(C^1\) bounds by the preceding two sections. The resulting first-order system has speeds \(0,\pm1\) and right side \(A\partial_\zeta Y+D_kY\) for \(Y=(P,V_+,V_-,W)\). All coefficients are bounded in slightly smaller fixed \(\zeta\)-widths. The Duhamel iteration on a time simplex gives the majorant
\[
 \|Y_0\|\left(\sum_{m\ge0}(M_1m|T|/\delta)^m/m!\right)e^{M_0(k)|T|}
\]
after spending width \(\delta\) on the differentiations in \(\zeta\) only. The proof groups words according to the number of differentiations, bounds each by Cauchy on nested \(\zeta\)-strips and uses the simplex volume \(|T|^n/n!\). It applies on rectangles localized in the real \(\zeta\)-direction as well, by starting with a positive complex margin to its vertical sides. Take a fixed fraction of the \(\zeta\) margin and \(eM_1\tau<\delta/2\). On the compact experiment band the sum of the positive-order terms is \(O(T)\), uniformly up to the limiting depth, and the values of the initial two characteristic translates differ from \(h_1(\theta,\zeta)\) by \(O(T)\) by its uniform first meridian derivative. Integrating \(P_T=(V_++V_-)/2\) along \(S=0\) consequently gives
\[
                P(s,0,\zeta)=s h_1(\theta,\zeta)+O(s^2)            \tag{2}
\]
with a constant independent of \(\tau\), provided the fixed finite geometry and physical data bounds above hold. Analytic Cauchy uniqueness identifies the series with the physical continuation. A single experiment-dependent disk with \(|h_1|\ge c>0\) now has \(|P|\ge cs/2\) along all its inward columns \(0<s<\tau\), by further reducing \(\tau\) uniformly over the compact experiment set.

Suppose a second matching body is already known to lie strictly inside the reference. At each selected column the two physical fields agree down to its first possible contact with that body, by continuation along the column from the common exterior across the reference wall using the local continued field. Such contact before depth \(\tau\) contradicts (2) and the second body's zero trace. A contact *at* depth \(\tau\) is also impossible: the continuous field of the second body would tend to zero along the approaching fluid points, whereas (2) bounds its modulus below there by a positive multiple of \(\tau\). Thus **every closed point in the final disk at depth \(\tau\)** is outside the second closed material as well. This endpoint step is needed before transporting the other body's Green kernel to the strip edge.

## 4. The wall target must move in its second parameter

Fix one real base point \((\theta,\zeta)\) well inside the disk of (2). At depth \(l\) put \(p_l=\Xi(\theta+il,\theta-il,\zeta)\). Use its solution of (1) and take
\[
 Z_l=Y(\theta+il,\eta_+(l))
       =p_l+\sigma_l N_l,\qquad
 N_l=L_+(\theta+il,\eta_+(l)),\quad \sigma_l=-t_+(l).
\]
For real \(p_l\), \(N_l\) is its genuine complex null gradient, with perpendicular real and imaginary parts of equal length \(h_l>0\). At zero, \(\sigma'_0=i/h_0^2\): the change of the minus characteristic coordinate from its value at \(p_l\) to its value at \(Z_l\) is \(2il\), while its derivative on the plus null ray at \(l=0\) equals \(L_-\cdot L_+=2h_0^2\). Apply the uniform two-derivative estimates from (1) to the *real parameter \(l\)* to obtain
\[
                 \sigma_l=i l/h_l^2+O(l^2)
\]
on \(0\le l\le\tau\). This avoids demanding any \(\lambda_-\) definition beyond its edge in a Taylor estimate along the intervening Euclidean complex segment.

Write \(\sigma_l N_l=E_l+iV_l\). Since \(\nabla s(p_l)=\operatorname{Im} N_l\), \(\nabla s(p_l)\cdot E_l=-l+O(l^2)\). A unit vector \(e_l\) perpendicular to \(\operatorname{Re} N_l,\operatorname{Im}N_l\) is exactly tangent to the \(s=l\) leaf. The real characteristic circle of \(Z_l\) consists of
\[
           y=p_l+u E_l\ \pm\sqrt{u(2-u)}\,|E_l|e_l,\qquad 0\le u\le2.
\]
Here \(|y-p_l|^2=2u|E_l|^2=O(u l^2)\). Taylor's estimate for the signed distance to the individual \(C^2\) leaf at \(p_l\) therefore places the whole circle, except \(p_l\), on the smaller-depth side of \(s=l\), with signed displacement \(-ul/|\nabla s(p_l)|+O(ul^2)<0\). The local leaves have uniform tubular estimates on smaller real boxes from (1). The circles are \(O(\tau)\) in diameter, so a fixed interior margin ensures all their points on the material side of the wall lie in the cleared column disk. Points on the exterior side are already fluid for the strictly inner competitor. At \(l=\tau\) the one point with maximal depth is \(p_\tau\), cleared by the preceding endpoint argument.

Thus the compact union of all these circles is disjoint from the closed competing material. The genuine physical outgoing layer of the competitor can be continued to every \(Z_l\), including \(l=\tau\), by transporting the distance square roots away from zero on its compact wall. The resulting nonzero holomorphic three-variable germ at \(Z_\tau\) vanishes along the complexified wall graph from the one-sided strip, since it vanished on the open real physical reference wall and the holomorphic graph identity transports along \((\theta+il,\eta_+(l))\). Choose a complex \(v_c\) near \(\eta_+(\tau)\) for which this germ restricted to \((u,v_c,g(u,v_c)+\epsilon z)\) is not identically zero in \((u,z)\). Such a slice exists by invertibility of the full three-variable change and \(\epsilon\ne0\). Weierstrass preparation and square-free reduction then imply that the continuous one-sided graph \(z=H_\tau(u)\) continues through an open subarc of the edge near \(\theta+i\tau\), contradicting a natural boundary there. A preassigned wall \(v\)-value or an IFT across the natural edge is unnecessary.
