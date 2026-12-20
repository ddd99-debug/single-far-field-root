# Conditional edge calculation for two real controls

**Question.** In the original smooth three-dimensional sound-soft obstacle class with connected material, complete connected boundary and connected own exterior, does a single prescribed unit plane at a fixed positive frequency determine the obstacle by its full complex far field? We normalize to \(k=1,\ p=e^{iz}\). This calculation addresses the transverse half-turn construction \(B=RA\) and is conditional. It determines a limiting transfer, including the weaker of the two real rows. It gives no candidate with all the assumed pressure jets and no nonlinear existence result.

## Real shape rows on the physical solution

Use the torus geometry and normals of the task. The true total field \(U_A\) vanishes on \(\partial A\). Write \(q_A=\partial_{\nu_A}U_A,\ q_\Sigma=\partial_{\nu_B}U_A|_\Sigma\), the latter evaluated from the smooth field within \(G_A\). To first order the defect \(U_A|_\Sigma\) under real shape velocity \(v\) on \(A\) and the induced velocity \(b=v\circ R\) on \(B\), using normal parametrizations, changes by
\[
          b q_\Sigma + V|_\Sigma,\qquad
 (\Delta+1)V=0\ \text{in }G_A,\quad V|_{\partial A}=-v q_A,\qquad
 V\ \text{outgoing}.
\]
Use smooth inputs supported off the edges at every positive scale. This formula follows by differentiating the exterior problem on a fixed truncation with exact outgoing DtN, pulling back by a smooth extension of the velocity, and subtracting the material transport. The operator inverse is stable for small deformations by norm continuity and invertibility of the fixed problem. Evaluation is on compact interior sets at each fixed scale. We divide the **variation** by the unvaried \(q_\Sigma\) on the tested patch and take its real and imaginary parts. When using complex oscillations below we complexify these two real operators separately, so taking the imaginary part never acts on the input oscillation.

Suppose there are corresponding open arcs on the paired perpendicular seams on which the transverse jets of \(U_A\) satisfy the two-wall zero conditions through all orders. This is necessary at a match since \(U_A|_\Sigma=0\) there and \(U_A\) is smooth up to its own wall. We do not need extension through \(A\). Use arclength \(s\) on the seam, identified by \(R\), and orthonormal normal-plane coordinates \((x,y)\) in the moving frame \(e_x=-\nu_B,\ e_y=\nu_A\). Thus \(H\) leads along \(+x\), the exposed part \(R\Sigma\) of \(\partial A\) along \(-x\), and \(\Sigma\) along \(+y\). Use signed geodesic distance on \(\partial A\) and on \(\partial B\) normal to the seam for the exact surface charts. In particular \(R\) identifies the positive chart on \(\Sigma_i\) with the negative chart on \(\partial A\) at its partner \(j\).

Pass to a smaller arc with first nontrivial homogeneous transverse term
\[
     A(s)\,\Im (x+iy)^m/m,\qquad A(s)\ne0,\qquad m\ge2\text{ even}.
\]
Here and below \(A(s)\) is an amplitude. Indeed the first degree nonzero somewhere on the arc is harmonic in \(x,y\) since the lower coefficients vanish identically there. The two rays force the displayed form. Finite order follows also from boundary strong unique continuation by smooth flattening in normal coordinates and odd reflection, which gives a uniformly elliptic divergence equation with Lipschitz leading coefficients and bounded potential. A field with zero jet at a point would vanish identically, contradicting the incident plane plus \(O(1/r)\). For a real projection of \(U_A\), the same contradiction holds by taking a sequence along the axis where the corresponding sinusoid is maximal. The calculation can equivalently be read under the stated finite-order hypothesis. The orders and types can be considered separately on the two arcs.

Write \(\sigma_j=(-1)^{j/2}\) for even \(j\). At surface distances \(\pm\epsilon r,\epsilon u\), with \(r,u\) in compact subintervals of \((0,\infty)\),
\[
 q_A(s,\pm\epsilon r)=\pm A(s)(\epsilon r)^{m-1}+O(\epsilon^m),\qquad
 q_\Sigma(s,\epsilon u)=\sigma_m A(s)(\epsilon u)^{m-1}+O(\epsilon^m).
\]
Moreover each next coefficient, of degree \(m\) in these two pressure expansions, is real after division by \(A(s)\). To see this at \(s_0\), apply \(\Im(\,\cdot\,/A(s_0))\) to the total field. The degree \(m\) field at \(s_0\) vanishes under this projection. The degree \(m+1\) projected term at \(s_0\) is harmonic. In the degree \(m-1\) equation, curvature terms use only this vanished degree \(m\) coefficient. Mixed transverse and longitudinal derivatives have principal coefficients vanishing at \(x=y=0\), so longitudinal derivatives of the degree \(m\) term do not enter. The same order argument on both walls gives zero projected traces for the degree \(m+1\) polynomial on both rays. As \(m+1\) is odd the polynomial is zero. Surface coordinate changes and the normal variation in the first correction use only real multiples of the degree \(m\) term, proving the assertion.

There are two cases after restriction.
* On a drift arc, \(\kappa=\Im(A'/A)\ne0\).
* On a constant-phase arc multiply the field by a constant unit scalar, making \(A\) real. The imaginary part has first degree \(n>m\), necessarily even, with real nonzero leading amplitude \(B(s)\), after further restriction. This uses the same finite-order argument applied to that single projection. Set \(d=n-m=2l\).

These alternatives describe a subarc test and impose no constant order on an entire seam.

## The true propagator at the separation scale

Take inputs on seam \(i\) and partner \(j\)
\[
 v(s,+\epsilon r)=e^{i\tau s/\epsilon}h_i(s,r),\qquad
 v(s,-\epsilon r)=e^{i\tau s/\epsilon}b_j(s,r),\qquad
 a_i=h_i-b_j ,
\]
where \(\tau\) is fixed, real and nonzero, and the smooth profiles have fixed compact support in the open arclength and positive distance intervals. Then the output at \(\Sigma_i\) has the common carrier \(e^{i\tau s/\epsilon}\). After removing it, the parallel row is, to \(o(1)\),
\[
 b_i(s,u)-\sigma_m \int K_\tau(u,r)a_i(s,r)\,dr,\quad
 K_\tau(u,r)=\frac{u^{2-m}r^{m-1}}{\pi}
                \int_0^\infty e^{-(u^2+r^2)t-\tau^2/(4t)}\,dt .
\]
The perpendicular row, divided by \(\epsilon\) in the drift case or by \(\epsilon^d\) in the constant-phase case, is, to \(o(1)\), respectively
\[
 i\sigma_m\kappa(s)\int \partial_\tau K_\tau(u,r)a_i(s,r)\,dr ,
\qquad
 -\sigma_m\frac{B(s)}{A(s)}
 \int (r^{2l}-(-u^2)^l)K_\tau(u,r)a_i(s,r)\,dr .
\]

Here are details of the propagation and the orders of the errors. Let \(G(X,Y)\) be the outgoing Dirichlet Green function for \(-\Delta-1\) in \(G_A\) and \(P(X,Y)=\partial_{\nu_A(Y)}G(X,Y)\) on its boundary, so \(V=-\int P v q_A\). In a fixed collar the Green function is the sum of a bounded smooth-domain Laplace Dirichlet Green function (meaning the domain is bounded) and a uniformly bounded correction in value. For this, truncate far out with a sphere and take the Laplace Green function on the truncation with zero data on both boundaries. It is bounded by \(1/(4\pi|X-Y|)\), uniformly in \(L^2\) for a pole in the collar, and all its outer normal data are bounded by local elliptic estimates. The correction solves the outgoing truncated problem with that \(L^2\) load and smooth bounded outer data, hence has bounded \(H^2\) norm near the collar, yielding the asserted value bound. Away from the diagonal, local interior and boundary derivative estimates on disjoint balls of scale comparable with \(|X-Y|\) applied successively in each variable give
\[
 |P(X,Y)|\le C |X-Y|^{-2},\qquad
 |P(X,Y)|\le C\,\operatorname{dist}(X,\partial A)|X-Y|^{-3}.
\]
For the second bound when the distance is small compared with the separation, integrate the mixed derivative from the nearest boundary point. The symmetric Green equation in both variables follows from the outgoing Green identity. The imaginary part of \(G\) is smooth jointly up to the boundary in a collar: Green's identity with the conjugate kernel expresses it as an integral of a product of the two far fields over the sphere of directions. These far fields depend smoothly up to the wall on the pole by the same identity against incoming plane waves, giving the smooth Dirichlet total fields in the pole variable. Smooth dependence on direction follows from the fixed exterior inverse. Equivalently one can use the symmetric equations, since the real point source cancels in the imaginary part. Thus contributions from \(\Im P\) or separated patches decay faster than any fixed power of \(\epsilon\), by repeated arclength integration by parts, even after dividing by the pressure powers. The profiles are fixed and \(q_A\) has uniformly bounded arclength derivatives.

At \(s'=s+\epsilon v_0\), the rescaled kernel \(\epsilon^2\Re P\) converges to
\[
  \frac{u}{2\pi (u^2+r^2+v_0^2)^{3/2}} .
\]
Indeed \(\epsilon G\) on the rescaled domains is bounded by the fundamental solution plus \(O(\epsilon)\), has zero trace, limiting unit Laplace pole by distributional convergence and uniform local integrability, and converges away from the pole in local derivative norms by boundary estimates. The decaying half-space limit is unique by reflection. Taking its normal derivative gives this kernel independent of the sign of the boundary ray. The bounds above supply an integrable majorant \(C(1+|v_0|)^{-3}\) in a sufficiently short chart; the area Jacobian tends to one after rescaling. Its Fourier transform in \(v_0\) times \(r^{m-1}/u^{m-1}\) gives \(K_\tau\), by the Gaussian integral.

For the drift row the imaginary part of the ratio \(q_A(s',\pm\epsilon r)/q_\Sigma(s,\epsilon u)\) divided by \(\epsilon\) tends to
\(\pm\sigma_m(r/u)^{m-1}\kappa(s)v_0\), with bound \(C(1+|v_0|)\) by the real first-correction property. For constant phase the ratio's imaginary part divided by \(\epsilon^d\) is uniformly bounded and tends to
\(\pm\sigma_m(r/u)^{m-1}(B/A)(r^{2l}-\sigma_m\sigma_n u^{2l})\).
This avoids estimating an unknown geometric error of size \(O(\epsilon)\) by \(o(\epsilon^d)\). Dominated convergence and \(v_0 e^{i\tau v_0}=-i\partial_\tau e^{i\tau v_0}\) now give both formulas. The limits are uniform on compact subarcs and compact positive output intervals, by the same argument along converging sequences. There is no uniformity claimed for diverging \(\tau\), vanishing \(u\), or varying profiles.

If a smooth doublet on the touching arcs additionally has three independently compensable first variation rows on separated patches, these supported variations cost \(O(\epsilon^N)\) in those rows for every fixed \(N\), by the same integration by parts. Fixed compensators there have negligible effect on both displayed limits. Without such smoothness this assertion about spectral rows is not needed.

## What exactly can be corrected in the limiting second row?

Fix \(s\). With \(x=u^2,\ y=r^2,\ q=\tau^2/4>0\), absorb the nonzero output prefactors above and \(r^{m-1}dr=\tfrac12 y^{(m-2)/2}dy\) into the input \(f(y)\) on \(J=[a,b]\Subset(0,\infty)\). Define
\[
 B_0(z)=\int_0^\infty t^{-1}e^{-zt-q/t}\,dt,\qquad I(z)=\sum_{j\ge0}\frac{(qz)^j}{(j!)^2}.
\]
The two kernels to invert on a positive output interval are
\[
 B_0(x+y)\quad\hbox{or}\quad (y^l-(-x)^l)(-B_0'(x+y)).
\]
In the drift case a nonzero factor \(-\tau/2\) has been absorbed. Integration by parts gives \(zB_0''+B_0'-qB_0=0\).
On the positive axis \(B_0(z)=-\log z+O(1)\) as \(z\downarrow0\), by splitting at \(1,1/z\) and bounding the integral of \((zt+q/t)/t\) between those points. In fact
\[
 B_0(z)=-I(z)\log z+H(z)
\]
on the cut plane, with \(H\) entire. Direct substitution gives the coefficient of \(z^j\) in \(H\) as \((c+2\sum_{k=1}^j 1/k) q^j/(j!)^2\), the two independent solutions being given by varying \(c\) and the log coefficient. The asymptotic fixes the latter.

Given a target profile \(g(x)\), it must first continue to the plane cut along \((-\infty,-a]\). Its jump at \(x=-v,\ a<v<b\) (upper minus lower, divided by \(2\pi i\)) must equal
\[
 -\int_a^v I(y-v)f(y)\,dy
 \quad\hbox{or}\quad
 \int_a^v (y^l-v^l)I'(y-v)f(y)\,dy .
\]
The potential pole \(I(x+y)/(x+y)\) in the second formula has been canceled by the polynomial. For smooth inputs the logarithm is locally integrable and gives precisely these jumps. The formulas also hold for \(L^2(J)\) inputs by local \(L^2\) convergence of the logarithm on approach to the cut. In the first case differentiate once; in the second differentiate twice. The diagonal factors are \(-1\) and \(-lv^{l-1}q\), respectively, bounded away from zero on \(J\). The remaining equations are Volterra equations of the second kind, uniquely solved by successive substitution since iterated bounded triangular kernels carry the factorial denominator. This gives an explicit unique candidate. To verify that it is in the allowed class one still checks its prescribed regularity and support and that reintegration against the original kernel equals the target, for example by equality of every derivative at one interior point. A jump on \((-b,-a)\) alone does not test the analytic remainder.

Both limiting maps are injective and have dense range on \(L^2\) of any compact positive output interval with nonempty interior. For injectivity continue a zero output and use the jump inversion. For density apply that proof to the transpose, since \(y^l-(-x)^l\) changes by a nonzero constant factor upon interchanging \(x,y\). The weights previously removed are harmless on these intervals. Inversion is unbounded since the operators are compact. Neither map produces a nonzero polynomial in \(x\) on an open output interval, by analytic continuation and exponential decay as \(x\to+\infty\). In particular dense range cannot be substituted for exact control. The proof excludes \(\tau=0\), at which the drift multiplier vanishes and the formal constant-phase kernel after cancellation becomes polynomial. The neglected smooth radiation term is also no longer negligible by the argument used here at zero tangential frequency.

For compatible perpendicular profiles on the two arcs, obtained from smooth \(a_i\) with compact support, the leading parallel rows can then be assigned on smaller compact output intervals by setting \(b_i\) there equal to the desired parallel profile plus the computed \(\sigma_m K_\tau a_i\), extending by smooth cutoffs to a larger positive interval, and setting \(h_i=a_i+b_j\) on the whole input domain. This describes the real motions by taking the two quadratures. Smooth dependence of the reconstructed inputs on \(s\) and common support are needed when assigning whole profiles. No unknown real velocity on a second independent obstacle has been used.

## Missing step

The allowed second profiles here concern a **limiting derivative at compatible physical jets**. None of the calculations proves that a prescribed-plane defect at a nonsymmetric double room satisfies the jump equations, the analytic remainder check, the low-frequency equations, or a summable nonlinear correction bound. Even a solvable leading row on every separated radial interval need not give a smooth deformation up to the edge. Thus this identifies an additional real degree and its exact range in one scaling, but gives neither a center satisfying (T) nor an exclusion of all such centers.
