# Rigidity of a rapidly decaying change on one exposed sheet

**Question.** For the original smooth three-dimensional sound-soft obstacles with connected material, connected complete compact embedded one-sided boundary and connected own exterior, can one prescribed coefficient-one plane wave at a fixed positive frequency give identical full complex far fields for two different obstacles? We prove an obstruction at an exposed crossing. It is local in the geometry. It needs no circular orbit, angular mode restriction, pressure lower bound, unmodified buffer of positive width, or analyticity of the other sheet. The half-turn constructions form one application. This is an author argument, not a terminal decision.

## 1. Statement

Let \(A,B\) be legal, \(k>0,\ p=e^{ikd\cdot X}\) fixed, and \(U_A,U_B\) the two true total fields. Let \(E\) denote the unbounded common fluid component. Take an open transverse seam arc on which the local fluid wedge is in \(E\). Use \(s\) on the arc and \(t\ge0\) transverse to it into the exposed side of \(\partial B\). Compare that side to a reference sheet
\[
      X=\gamma(s,t),\qquad \gamma(s,0)\in\partial A\cap\partial B,
      \qquad e(s)=\partial_t\gamma(s,0),\quad |e(s)|=1,\quad
      e(s)\cdot\nu_A(s)>0.
\]
The reference is a smooth regular embedded sheet up to the seam, with a smooth transverse vector field \(N(s,t)\). For each fixed \(s\) its transverse curve is real analytic in \(t\) throughout \(0\le t<t_0\), including at zero. No analyticity in \(s\) is required. Use a smooth graph
\[
                X_B(s,t)=\gamma(s,t)+a(s,t) N(s,t)
\]
for the actual exposed sheet, on the marked side in \(G_A\) and adjacent to \(E\). We take \(a(s,0)=0\) and smoothness up to the edge. Shrinking to a relatively compact subarc and smaller \(t_0\) when necessary we require \(\gamma(s,t)\in G_A\) for \(0<t<t_0\); this is automatic locally by strict transversality. Define
\[
 \alpha(s)=\arccos(e(s)\cdot\nu_A(s))\in[0,\pi/2),
 \qquad q(s)=\frac{\pi}{\pi-2\alpha(s)} .
\]
Sufficient decay is, separately for each \(s\),
\[
        \lim_{t\downarrow0} t^{q(s)}
                   \log\frac1{|a(s,t)|}=+\infty,                           \tag{1}
\]
with the value \(+\infty\) at zeros. For instance \(|a(s,t)|\le C_s\exp(-c_s/t^{p_s})\), \(p_s>q(s)\), suffices. At an orthogonal crossing one may take the transverse direction \(e=\nu_A\) and \(q=1\); then \(\exp[-\log(1/t)/t]\) suffices. The proof does not include the borderline bound \(C\exp(-c/t^q)\) alone.

**Conclusion.** If the far fields agree for the prescribed plane, then around **each** point of this seam arc, on the exposed side, \(a\) vanishes identically in a relative neighborhood. In particular if the graph differs arbitrarily close to even one point of the arc under (1) on the arc, the full complex far fields are different. The arc can be as short as desired. An assumption on just **one** isolated transverse curve would give vanishing of the field on that curve in the argument below, and not the full sheet conclusion.

If the transverse speed is not normalized, a positive rescaling in \(t\) separately for each \(s\) gives the statement with the unit tangent direction. The theorem only needs the displayed reference chart and estimate for the exposed side. It says nothing by itself about a change supported exclusively on the hidden side.

## 2. Complex continuation along one transverse curve

Fix \(s\) temporarily and suppress it. Translate the seam point to zero. Let \(n=\nu_A(0)\), \(q=q(s)\), and \(\beta=\pi/(2q)=\pi/2-\alpha\). The curve has a holomorphic extension
\[
                \gamma(z)=e z+O(z^2).
\]
The following argument also applies to any Helmholtz field smooth up to the \(A\) wall from the fluid side, with arbitrary smooth Dirichlet data. The assertion concerns a single fixed field; no uniform control in a varying family is assumed.

For a complex point \(Z=u+i v\), the real \(Y\) for which \((Z-Y)\cdot(Z-Y)=0\) form the circle
\[
           \mathcal C(Z)=\{u+w:w\cdot v=0,\ |w|=|v|\}
\]
or the singleton \(\{u\}\) at \(v=0\). For \(Z=\gamma(z)\) the minimum signed height of this circle above the tangent plane to \(A\) is
\[
      n\cdot u-|v\times n|
          =(\Re z)\cos\alpha-|\Im z|\sin\alpha+O(|z|^2).                  \tag{2}
\]
All points on it have size \(O(|z|)\), so the true signed distance to the wall differs from tangent height by \(O(|z|^2)\). These assertions are uniform in the argument of small \(z\).

To keep the full angular exponent in (1), bend the sector slightly inward by
\[
              z=\eta-D\eta^2,\quad |\arg\eta|<\beta .
\]
Choose the constant \(D>0\) large first and then the radius sufficiently small. The quantity \((\Re z)\cos\alpha-|\Im z|\sin\alpha\) is
\[
    |\eta|\cos(|\arg\eta|+\alpha)
       -D|\eta|^2\cos(2|\arg\eta|+\alpha).
\]
Indeed \(\Im z\) has the same sign as \(\Im\eta\) for these small radii. At the boundary angle \(\beta\), the cosine in the second term equals \(-\sin\beta<0\). In a fixed angular neighborhood of it the second term dominates all quadratic distance errors if \(D\) is sufficiently large. Away from that neighborhood the first term supplies a positive linear margin. Therefore the entire characteristic circle stays in \(G_A\) with distance at least \(c|\eta|^2\) from the wall. The radius can be reduced so that \(z(\eta)\) is injective and \(|z|\asymp|\eta|\).

Here is a direct proof of the corresponding holomorphic assertion with the growth bound. Intersect a small fixed ball about the origin with \(G_A\) so that the only nearby wall is the given graph and the bounding sphere meets it transversely. Use the real interior Green representation in this local domain for \(U_A\), with the free outgoing kernel \(\exp(ik r)/(4\pi r)\) and \(r^2=(Z-Y)\cdot(Z-Y)\). The characteristic circle stays away from the outer sphere as well as the wall. Moreover
\[
       |(Z-Y)\cdot(Z-Y)|\ \ge\ \operatorname{dist}(Y,\mathcal C(Z))^2.
\]
Indeed for \(v\ne0\), if \(\xi,\rho\) are axial and transverse coordinates of \(Y-u\) with axis \(v\), the left side is the product
\[
  \sqrt{\xi^2+(\rho-|v|)^2}\sqrt{\xi^2+(\rho+|v|)^2};
\]
the case \(v=0\) is immediate. Choose the square root positive on the positive real ray and continue on the simply connected open sector in \(\eta\). For each integration point this choice is consistent, locally continuous also in \(Y\), by continuation along a path from the ray and absence of zeros. The kernel and its first derivatives in \(Y\) have at most fixed polynomial growth in \(1/|\eta|\) there since \(|r|\ge c|\eta|^2\), \(|r|\le C\). The true Cauchy data on the fixed local boundary are bounded. Consequently the Green integral gives a holomorphic function
\[
             F(\eta)=U_A(\gamma(\eta-D\eta^2))
\]
on this sector of small radius, with \(|F|\le C|\eta|^{-m}\) for some finite \(m\). The equality with the real field is required only for positive real \(\eta\). This construction has not continued the solution through an arbitrary obstacle wall.

## 3. A radial uniqueness estimate

For real small \(t>0\), the true \(U_A\) vanishes at \(X_B(s,t)\) if the far fields agree: by Rellich and continuation it equals \(U_B\) on \(E\), then use the wall trace. The straight short segment from \(\gamma(s,t)\) to \(X_B(s,t)\) is inside \(G_A\) for small \(t\) by transversality and \(a=o(t)\). Hence smoothness up to \(\partial A\) gives
\[
                  |U_A(\gamma(s,t))|\le C_s|a(s,t)|.
\]
In particular for every \(L>0\) we have \(|F(\eta)|\le\exp(-L/\eta^q)\) along the positive real ray sufficiently near zero, since \(\eta-D\eta^2\sim\eta\).

Use the holomorphic branch \(\eta=\zeta^{-1/q}\) on \(\Re\zeta>0\). For large fixed \(K\) the half-plane \(\Re\zeta>K\) maps into the sector just constructed. Divide \(F(\zeta^{-1/q})\) by a sufficiently large fixed power of \(1+\zeta\), scale by a constant and translate \(\zeta=K+w\). This gives a holomorphic function \(G\) with \(|G|\le1\) on \(\Re w>0\) and, for every \(L>0\),
\[
                    |G(x)|\le e^{-Lx}
            \quad\text{for all sufficiently large real }x.                \tag{3}
\]
Such a function is identically zero. For a proof, let
\[
           b(w)=\int_1^2\log\left|\frac{w+s}{w-s}\right|\,ds .
\]
This is positive harmonic on the right half-plane cut along \([1,2]\), continuous and bounded up to the slit by integrability of the logarithm, zero on the imaginary axis, and tending to zero at infinity. Let \(B_0\ge1\) bound it. For large \(N\) the subharmonic function
\[
           \log|G(w)|+\frac{LN}{B_0} b(w/N)
\]
has nonpositive upper boundary limits on the axis and both sides of \([N,2N]\) by (3), and nonpositive upper limit at infinity. The maximum principle, or truncation by large semicircles, gives the same bound in the slit domain. At every fixed \(x_0>0\) and \(N>2x_0\) we have
\[
            b(x_0/N)\ge 2(x_0/N)\log 2.
\]
Letting \(L\) tend to infinity, and taking \(N\) large enough for each \(L\), proves \(G(x_0)=0\). This proves the claim and the vanishing of \(F\).

Thus for each \(s\), the field vanishes on the reference curve for all sufficiently small positive \(t\). By real analyticity of that curve and of the field along the open fluid interval, the identity holds throughout \(0<t<t_0\) on the reduced chart. This last step permits pointwise-in-\(s\) constants and radii in the complex argument.

## 4. From the reference zero sheet to identity of the walls

Use smooth coordinates \(\gamma(s,t)+rN(s,t)\) and write \(u\) for the composed \(U_A\). Now \(u(s,t,0)=0\) on an actual open sheet with \(t>0\). For points with \(a\ne0\) close to the seam, Taylor's formula gives
\[
     \partial_r u(s,t,0)
          =-a(s,t)\int_0^1(1-\lambda)
                      \partial_r^2u(s,t,\lambda a(s,t))\,d\lambda.         \tag{4}
\]
All jets of \(a\) at \(t=0\) vanish, since each pure \(t\) derivative there vanishes identically as a function of \(s\). Smoothness on the closed chart also gives uniform \(a=o(t)\) on compact subarcs, so the segments in (4) remain in \(G_A\) and all their differentiated integrals remain bounded up to the edge.

If points with \(a\ne0\) approach a seam point in this chart, differentiate (4) in \(s,t\) on that open set and pass to the point. Every tangential derivative of \(\partial_r u(s,t,0)\) is then zero there. The trace has all the same vanishing derivatives already. The pulled-back Helmholtz operator has strictly positive coefficient of \(\partial_r^2\), so differentiating its equation recursively gives vanishing of the entire one-sided jet of \(U_A\) at that seam point. All operations can be made as limits of ordinary fluid derivatives because the chart and the true wall data are smooth.

For clarity the boundary finite-order input is as follows. A real component with full zero jet on the smooth Dirichlet wall would vanish identically. Lift by \(e^{ks'}\) to a harmonic function in one extra dimension and flatten in smooth normal coordinates. Odd reflection of the zero-trace function with even reflection of the block diagonal metric density yields a Lipschitz uniformly elliptic divergence equation, because the mixed normal and tangential entries are zero and the normal fluxes agree. The reflected function vanishes to every order in the integral sense. Strong unique continuation for Lipschitz leading coefficients applies. One may instead use the local frequency proof recorded in §1 of edge.md: for the metric matrix \(G\) normalized at the point, \(\mu=X\cdot GX/|X|^2\), the weighted boundary integral \(H=\int_{\partial B_r}\mu u^2\) and energy \(D=\int_{B_r}\nabla u\cdot G\nabla u\) satisfy \(H'=((n-1)/r+O(1))H+2D\) and \(D'=((n-2)/r+O(1))D+2\int_{\partial B_r}(G\nabla u\cdot\nu)^2/\mu\). The divergence identities follow by integrating the vector fields \(uG\nabla u\) and the stress tensor against \(GX/\mu=X+O(|X|^2)\), using its derivative \(I+O(|X|)\). In the boundary differentiation of \(H\), tangential integration by parts for the vector \(G\nu-\mu\nu=O(r)\) costs \(O(H)\). Cauchy–Schwarz gives \((rD/H)'\ge-CrD/H\) for a nontrivial germ, so \(rD/H\) is bounded above at small radii and \(H\) has a power lower bound. This excludes the zero jet. Connected own exterior and the incident plane plus decaying outgoing correction exclude an identically zero total. We obtain the asserted identity on a one-sided neighborhood of each point of the arc.

## 5. Scope and application to actual controls

1. For the toroidal construction with orthogonal seams, take the analytically prescribed local graph on either exposed seam, over a meridian variable at fixed seam parameter. The transverse tangent of a chart at fixed parameter can be chosen normal to the seam within that wall, hence parallel to \(\nu_A\) when pointing into \(G_A\). In the usual toroidal coordinates at a circular seam with \(f(\theta,0)=a\), one has \(\partial_\theta f=0\) there, so the fixed-\(\theta\) transverse graph direction is already perpendicular to the seam. Its nonzero length can be normalized. A heat-time adjustment changing an analytic exposed model by \(O(\exp[-c/\sin^2\phi])\) near \(\phi=0\) or \(\pi\) therefore either leaves an exposed collar unchanged or forbids matching. In particular this applies whenever the analytic-on-the-open-face construction in spectrum.md satisfies that bound and differs arbitrarily near the seam. This conclusion uses only one exposed side, with no condition on the rest of the variation, its amplitude elsewhere or the number of surviving angular modes. It is distinct from an obstruction requiring a sparse global angular spectrum.

2. For the fixed exterior ball test, suppose the initial exposed \(\Sigma\) is analytic through such an edge in the stated transverse charts and analytic on its connected interior. Let smooth real shape speeds on the original \(A\) be arbitrary elsewhere, but let the induced speed \(b\) on this exposed \(B\) sheet obey (1) on the arc. Form \(T_A=U_A+V,\ T_B=T_A\circ R\) as in pressure-ball.md. If the full affine ball residual is zero then \(T_A=T_B\) on \(E\) by ball uniqueness and continuation. On \(\Sigma\) we have \(T_A=-b q_B\). The true \(q_B\) is bounded up to the seam. The proof through §3, applied to \(T_A\) with these small values, forces \(T_A|_\Sigma=0\) near the seam. Analyticity on the connected open face then forces the same identity throughout it. Consequently \(b=0\) on this entire face by continuity and nonvanishing of \(q_B\) on a dense open subset, the latter by boundary Cauchy uniqueness. This conclusion needs no open untouched buffer and does not apply the Dirichlet finite-order argument to a field with inhomogeneous trace. On a toroidal template with just \(\Sigma,R\Sigma\) forming the full outer envelope, the remaining affine field on \(E\) is therefore the actual exterior total of that envelope. A hidden correction would still have to realize that actual continuation.

3. For a nonlinear update of the exposed sheet with the rapid decay above, the proof gives equality with the old reference near the seam even if the rest of the shape, including the other wall, is changed, as long as all hypotheses of §1 for the new pair are retained. When both old and new open exposed graphs are analytic on the same connected parameter domain, equality of the graphs propagates throughout it. Analyticity of a smooth exposed graph at a match in analytic graph coordinates follows from being a zero graph of the other true interior-fluid solution, as proved in §3 of pressure-ball.md. This does not force an unchanged hidden sheet outside an available continuation region.

The critical bounded exponential rate, slower changes and unrestricted jets are not excluded. The argument does not imply uniqueness for all half-turn pairs or for the original CB class.

### Exact substitution for the heated parabolic seam

For the specific construction of spectrum.md §6 this exclusion is unconditional on the spectral argument. Before any constant scaling let \(L=2a\) and take \(s=f_+(\theta,\phi)\) to be the analytic positive parabolic branch near \(\phi=0\), with \(\rho=L+s\cos\theta\) and
\[
 s^2+2L\rho(1-\cos\phi)-\rho^2\sin^2\phi-a^2=2a\rho\sin\phi .
\]
In this paragraph \(s\) is the tube radius, and the seam parameter of §1 is \(\theta\). The derivative in \(s\) at the seam is \(2a\). The two graph slopes in the \(\phi\) direction are \(\pm(L+a\cos\theta)\). The normalized transverse direction into the upper graph is the outward normal of the lower graph, since the physical tangents in the normal plane are proportional to \(e_y\pm e_r\) with \(e_r=(\cos\theta,0,\sin\theta)\). Thus \(q=1\). The graph change in physical coordinates is exactly the change in the radial function times the transverse-to-sheet vector \((\cos\theta\cos\phi,\cos\theta\sin\phi,\sin\theta)\).

Use the smooth full torus profile \(F\) agreeing with \(f_+\) on this side and the actual shifted heat-time adjustment
\[
       \Delta f_+=(e^{\tau\Delta_{\theta,\phi}}F-F)(\theta,\phi),
       \qquad \tau=\epsilon e^{-1/\sin^2\phi},\quad \epsilon>0.
\]
The heat operator commutes with the angular half-period shift. The estimate \(\|\exp(t\Delta)F-F\|_\infty\le t\|\Delta F\|_\infty\) follows by integration in time and the maximum principle. Also \((\exp(t\Delta)F-F)/t\to\Delta F\) uniformly by the smooth Fourier series. Hence (1) holds for the change over the whole seam arc. It is genuinely nonzero: at \(\theta=\pi/2\) the displayed geometric equation becomes
\[
            s^2+L^2(1-\cos\phi)^2-a^2=2aL\sin\phi,
\]
so \(\partial_\phi^2 f_+(\pi/2,0)=-L^2/a=-2L\), whereas the \(\theta\) contribution is zero since \(f_+(\theta,0)=a\). Thus \(\Delta f_+/\tau\to-2L\) along \(\theta=\pi/2,\phi\downarrow0\). Any positive \(\epsilon\) for which the marked geometry is legal is excluded. Changes supported off this seam neighborhood, including the hidden spectral retunings, do not affect the proof. A common dilation only changes the parameter normalization by a positive factor. No large-scale limit, sparsity assertion, or direct continuation of the heated graph along an escaping arc is used.
