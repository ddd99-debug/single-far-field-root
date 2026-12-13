# Real characteristic circles and analytic propagation at a deformed torus

Let \(M\subset\mathbb R^3\) be a compact embedded real analytic torus. Use real analytic angular coordinates \((\theta,\varphi)\) on \(M\), and take the normal \(\nu\) pointing out of its material. An analytic parametrization by \(\mathbb T^2\) supplies such coordinates. Equivalently a smooth parametrization of an analytic embedded torus can be approximated in \(C^1\) by an analytic one by trigonometric approximation in the ambient space followed by the analytic nearest-point projection. A sufficiently close map is a diffeomorphism. This note gives three details of the natural-boundary construction for these arbitrary tori. None of the arguments uses Euclidean rotational covariance. The scattering problem has homogeneous Dirichlet trace, outgoing scattered field, and the prescribed coefficient-one incident plane.

## A characteristic circle tangent to one fiber

In a fixed real collar solve the analytic eikonal Cauchy problem
\[
 \nabla\alpha\cdot\nabla\alpha=0,\qquad
 \alpha|_M=e^{i\theta},\qquad
 \partial_\nu\alpha|_M=e^{i\theta}|\nabla_M\theta|.
 \tag{1}
\]
Here and throughout complex dot products are bilinear. The tangential derivative is \(i e^{i\theta}\nabla_M\theta\), so the normal derivative chosen in (1) satisfies the equation and is nonzero. The complex analytic implicit function theorem solves the equation for the normal derivative locally, and analytic Cauchy uniqueness glues the local solutions into one collar. Let \(\beta(Z)=\overline{\alpha(\bar Z)}\) on its complexification. For real points \(\Re\nabla\alpha,\Im\nabla\alpha\) are perpendicular of equal nonzero lengths. In a fixed thinner collar \(d\alpha\wedge d\beta\ne0\) and \(\nabla\alpha\cdot\nabla\beta\) stays away from zero. Extend the real fiber angle \(\varphi\) by analytic normal projection from \(M\). The real coordinates \((\Re\alpha,\Im\alpha,\varphi)\), interpreted in overlapping angular windows, have nonsingular Jacobian on \(M\) by (1), hence on a smaller collar. They give the inverse complex charts \(Y(v,b,\zeta)\) with \((\alpha,\beta,\varphi)(Y)=(v,b,\zeta)\). The circle-valued third coordinate can be lifted locally to real intervals with overlapping translations by \(2\pi\).

Let \(f\) be an injective holomorphic perturbation of \(w\) on an annulus \(e^{-\tau}<|w|<R\), \(R>e^\tau\). Suppose \(f\) is uniformly \(C^m\)-close to \(w\) up to the inner edge, with \(m\ge 2\) here. The image stays in the coordinate annulus. The smooth physical wall is \(\alpha^{-1}(f(S^1))\) in the collar, and the compact filled inner material \(K\) has collar boundary \(\alpha^{-1}(f(e^{-\tau}S^1))\). Material lies on the side of smaller \(\omega=\log|f^{-1}(\alpha)|\). The core includes the previously existing part of the material beyond the collar. In applying the estimate below, extend the real coordinate \(\omega\) a short way on either side with uniformly bounded first and second derivatives, using the \(C^2\)-small inverse charts, equivalently a bounded collar extension. Smallness and injectivity keep its sign relative to the inner edge a defining coordinate on both sides. The spectral parameter does not enter this construction.

Fix any point \(x_\tau\in\partial K\). In its inverse chart let \(x_s\) be the real point with the same real fiber coordinate and
\[
 w=e^{-s+i\theta},\qquad \alpha(x_s)=f(w),\qquad 0\le s\le\tau.
\]
All points of this short arc stay in one coordinate tube. Define \(A=\nabla\alpha(x_s)\) and \(N=|A|^2=A\cdot\bar A\). The complex integral curve of \(\nabla\alpha\) starting at \(x_s\) is the straight line \(x_s+tA\). Indeed differentiating (1) gives \(\nabla^2\alpha\,\nabla\alpha=0\), so the velocity is constant on the integral curve. In particular \(\alpha(x_s+tA)=f(w)\). On this line the derivative of \(\beta\) at zero is \(N>0\). By the implicit function theorem there is a unique small \(t_s\) with
\[
 \beta(x_s+t_s A)=\overline{f(e^{s+i\theta})}=h(w),\qquad
 h(w)=f^\#(1/w),\quad f^\#(\xi)=\overline{f(\bar \xi)}.
 \tag{2}
\]
The lower bound on \(N\), the fixed analytic coordinate collar, and the uniform \(C^2\) bounds on \(f\) give, uniformly in the base point,
\[
 t_s=2s\,\overline{w f'(w)}/N+O(s^2).
 \tag{3}
\]
This follows by expanding \(f(e^{2s}w)-f(w)\) on the radial segment, then inverting the scalar map \(t\mapsto\beta(x_s+tA)\). The \(C^2\) one-sided bounds suffice at \(s=\tau\).

Put \(a=\Re(t_sA), b=\Im(t_sA)\). They are mutually perpendicular, with \(|a|=|b|\), and \(|a|=O(s)\). For \(s>0\), \(a,b\) are nonzero by univalence. The real characteristic circle of \(Z_s=x_s+t_sA\), that is the set of \(y\in\mathbb R^3\) with \((Z_s-y)^2=0\), has the exact parametrization
\[
 y=x_s+(1-\cos\gamma)a+|a|\sin\gamma\,E,\qquad
 E=(a\times b)/|a\times b|.
 \tag{4}
\]
The tangent \(E\) belongs to the kernel of both real differentials of \(\alpha\). Thus \(\nabla\omega\cdot E=0\) exactly. Since \(\nabla\omega=\Re(A/(wf'(w)))\), the null relation gives
\[
 \nabla\omega\cdot a=\tfrac12N\Re\!\left(\frac{\overline{t_s}}{wf'(w)}\right)=s+O(s^2).
 \tag{5}
\]
Moreover \(|y-x_s|^2=2|a|^2(1-\cos\gamma)\). Taylor's inequality for the extended \(\omega\) now yields
\[
 \omega(y)\ge -s+(s-Cs^2)(1-\cos\gamma).
 \tag{6}
\]
Compactness chooses a single \(C\) and a sufficiently small \(\tau\). The circle is outside the filled \(K\) for every \(s<\tau\). At \(s=\tau\) its only contact with \(K\) is \(x_\tau\). For \(s=0\) the circle is the singleton \(x_0\) on the physical wall.

## Continuation of the zero trace with an unrestricted third coordinate

Assume for this section that the actual exterior field already has a single-valued continuation on \(\mathbb R^3\setminus K\). If it extends across \(x_\tau\), shrink the ball of extension until its exterior side is connected; uniqueness glues the field there. The compact complement of this union is disjoint from the whole compact swept family (4). The original wall and the complement of the original enclosed material are also disjoint from the compact excluded set. A real smooth cutoff can therefore vanish near the excluded set and equal one near the swept family, near the wall and off the material. Multiply the actual continued scattered field by this cutoff and extend by zero. Its Helmholtz source is smooth, compactly supported in the material, and disjoint from all the circles in (4). The original plane plus the outgoing potential of this source is exactly the total near the original wall, by uniqueness of the global outgoing inhomogeneous problem.

For each source point the physical positive distance square root continues along \(Z_s\) through the endpoint. Compact separation of the squared-distance zeros from the compact source gives uniform continuation on finitely many overlapping complex target neighborhoods, by successively taking the roots near their preceding determinations. Integration then yields one holomorphic total germ in **three** complex variables all the way to the endpoint. It is nonzero there by inverse continuation to the nonzero physical field.

For \(s<\tau\) the whole complex wall in the inverse coordinates is locally the hypersurface
\[
 (v,b,\zeta)=(f(\xi),h(\xi),\zeta),\qquad |\xi|>e^{-\tau}.
 \tag{7}
\]
Initially the physical real wall is a maximally totally real open part of this hypersurface, using \(\xi=e^{i\theta'}\) and real \(\zeta\). Its zero trace therefore vanishes as a germ on the whole local complex wall. At every point of the continued path (2) we remain on (7). On each compact subpath short of the endpoint a finite chain of coordinate boxes and relative-open wall overlaps transports that **two-complex-dimensional** zero identity. This uses only continuity of \(s\mapsto Z_s\). In particular it requires no holomorphic continuation of \(\varphi(Z_s)\) as a function of the marking variable \(\xi\).

At the endpoint \(h\) is holomorphic with nonzero derivative, since the reciprocal of the inner edge lies strictly inside the outer analytic region. For the terminal three-dimensional germ \({\cal U}\) put
\[
 J(v,\xi,\zeta)={\cal U}(Y(v,h(\xi),\zeta)).
 \tag{8}
\]
It is a nonzero holomorphic germ because this coordinate substitution is locally invertible. Choose a fixed small product neighborhood. A one-sided connected cap about \(\xi_*=e^{-\tau+i\theta}\), times a fixed open disk of \(\zeta\)'s about \(\varphi(Z_\tau)\), maps to this product by continuity of \(f\) on its edge. For \(s_1<\tau\) sufficiently close to \(\tau\), the transported zero identity at \(Z_{s_1}\) supplies an open subset of this cap times disk where \(J(f(\xi),\xi,\zeta)=0\); take \(s_1\) close enough that its \(\zeta\)-coordinate lies in the chosen disk. Holomorphic identity gives zero on the entire product. Some fixed complex \(\zeta_0\) in this disk makes \(J(v,\xi,\zeta_0)\) nonzero as a germ at \((f(\xi_*),\xi_*)\); vanishing for all such slices would make (8) the zero germ. The field at \(\zeta_0\) need never be a separate physical experiment.

Divide this slice by the largest common power of \(\xi-\xi_*\) so its terminal fiber is not identically zero. Continuity preserves the selected root at the endpoint. Weierstrass preparation gives a monic polynomial in \(v-f(\xi_*)\) with holomorphic \(\xi\) coefficients and one-sided root \(f(\xi)\). Take its square-free part over meromorphic germs in \(\xi\). At a nearby edge point avoiding the isolated poles and discriminant zeros, continuity selects a unique simple root and the analytic implicit function theorem extends \(f\) through an open subarc. A profile with a natural boundary on the inner edge forbids this. Every putative further real-path continuation must first cross \(\partial K\); uniqueness along that first portion gives the excluded physical germ. This proves the conditional singular-core assertion and, in particular, handles every terminal fiber, even if an initially chosen fixed slice happens to vanish identically.

## Real continuation up to the edge with mixed fiber derivatives

Here take \(m\ge 9\), with \(f(w)-w\) as small as needed in this norm on the chosen closed annulus. Fix a meridian marking \(\theta\). In the inverse coordinates put
\[
 v=f(e^{i\theta+x}),\quad b=f^\#(e^{-i\theta+y}),\quad
 T=(x+y)/2,\quad S=(x-y)/2,\quad P(T,S,\zeta)=U(Y(v,b,\zeta)).
 \tag{9}
\]
Analytic germs of the physical solution initially exist on the real wall by elliptic boundary regularity. Because both \(v=\alpha\) and \(b=\beta\) are null, the Euclidean Laplacian on a function \(U=G(v,b,\zeta)\) is
\[
2(\nabla v\cdot\nabla b)G_{vb}
+2(\nabla v\cdot\nabla\zeta)G_{v\zeta}
+2(\nabla b\cdot\nabla\zeta)G_{b\zeta}
+(\nabla\zeta)^2G_{\zeta\zeta}
+(\Delta v)G_v+(\Delta b)G_b+(\Delta\zeta)G_\zeta .
\]
Since \(2\nabla v\cdot\nabla b\) is bounded away from zero, Helmholtz in (9) becomes, on a fixed-width local \(\zeta\)-strip and the diamonds \(|T|+|S|<\tau\),
\[
 P_{TT}-P_{SS}
   =\partial_T(L_T P)+\partial_S(L_S P)+{\cal M}_kP,\qquad
 P(0,S,\zeta)=0,\quad P_T(0,S,\zeta)=H(S,\zeta).
 \tag{10}
\]
The operators \(L_T,L_S\) have at most one \(\zeta\) derivative. The operator \({\cal M}_k\) has at most two. To get (10), move each first derivative \(aP_T\) or \(aP_{T\zeta}\) into a \(T\) derivative, and likewise in \(S\), retaining the derivatives of \(a\) in \({\cal M}_k\). Only \(f'\) and \(f''\), and fixed analytic coordinate derivatives, occur in these coefficients. All derivative-term coefficients have uniform geometric bounds as the meridian width shrinks. The only frequency-dependent term is a multiplication by \(k^2\) times a bounded geometric coefficient. Finite angular windows with smaller real centers give a uniform complex buffer. No integrability of the plane field spanned by the two characteristic gradients is assumed.

The needed initial condition is one holomorphic \(H\) for all \(-\tau<\Re S<\tau\) near the real interval and for \(\zeta\) in those fixed windows, bounded on smaller compact products for each experiment. The data are the actual conormal on the **single** wall multiplied by analytic geometric factors. In fact on \(T=0\) real wall values correspond first to imaginary \(S\) and real \(\zeta\); the tangential derivatives of \(P\) there vanish. Both the conormal and these factors extend to the complex wall coordinates by the following fixed-annulus argument.

The physical wall parametrization \(W(\theta',\varphi)=Y(f(e^{i\theta'}),f^\#(e^{-i\theta'}),\varphi)\) is analytic for the prescribed meridian shifts and a fixed independent fiber strip. The shifted embeddings \(W(\theta'+b_1,\varphi+b_2)\) are \(C^5\)-small displacements of the wall for \(|\Re b_j|\) small, \(|\Im b_1|<\tau,\ |\Im b_2|<B\). Choose the independent \(B>0\) small first from the undeformed real analytic reference, then \(\tau\) and the perturbation small. For real \(b\) this is just reparametrization of the same torus. A smooth fixed collar cutoff extends the displacement into the annulus between the wall and a housing sphere, keeping the map \(F_b\) equal to identity near the outer sphere. For real \(b\) this diffeomorphism preserves the annulus. For complex \(b\) it gives a small elliptic perturbation via the complex Jacobian formula. No holomorphicity in the collar's spatial coordinates is required for this fixed-domain step.

For clarity, with zero inner Dirichlet and homogeneous outer \(\partial_\nu-i\) on the fixed \(H^2\) domain, denote the pulled-back negative Laplacian by \(L_b\). For a fixed sufficiently large \(L>0\), elliptic coercivity and boundary regularity invert \(L_0+L:L^2\leftarrow H^2\). Uniform smallness of the \(C^2\) displacement preserves this inverse for all the complex shifts above. The operators \(T_b=(L_b+L)^{-1}\) on \(L^2\) are holomorphic in Hilbert–Schmidt norm, by \(H^2\hookrightarrow L^2\) in three dimensions on this bounded smooth annulus (use an extension to a larger torus and its Fourier basis). For real \(b\), \(T_b\) is boundedly similar to \(T_0\), by composition with \(F_b\), preserving the domain and boundary operators. The regularized determinants \(\det_2(1-zT_b)\) are therefore constant in \(b\) for real \(b\), and for each \(z\) holomorphic uniqueness gives the same equality for these complex shifts. The real \(L_0\) has no positive real eigenvalue: the imaginary part of integration by parts forces zero outer trace, the Robin condition gives zero conormal, and continuation from the outer sphere gives zero everywhere. Consequently \(L_b-k^2\) is invertible on this same shift domain for every real \(k>0\), even though the norm of its inverse may depend on \(k\). To continue the true field use its own physical Robin data on the housing sphere, unchanged by \(F_b\); a fixed smooth lift handles inhomogeneity. For real \(b\) the solution is the composition of the physical total with \(F_b\), proving that its continued conormal after undoing the local Jacobian is the physical conormal on the shifted wall. Higher-order elliptic bounds in smaller parameter sets, or inversion at each point in the corresponding higher Sobolev orders, permit pointwise conormal evaluation. The needed smallness in \(C^2\) and the enlarged \(H^2\) inverse can be chosen in a fixed real \(C^5\) neighborhood of the reference, via the same compactly supported graph transport; no lower bound for a physical resolvent at unbounded \(k\) is involved. This obtains the required initial \(H\) and the actual local branch at \(T=S=0\). This reparametrization argument is also written in [the off-axis inversion construction](./asymmetric-mobius-toroids-exact-all-plane-core-and-band-identification.md).

Define the free wave integral
\[
 (WQ)(T,S)=\tfrac12\int_0^T\int_{S-(T-t)}^{S+(T-t)}Q(t,s)\,ds\,dt .
\]
Integration by parts gives
\[
\begin{aligned}
 W(\partial_SQ)&=\tfrac12\int_0^T
  [Q(t,S+T-t)-Q(t,S-T+t)]\,dt,\\
 W(\partial_TQ)&=\tfrac12\int_0^T
  [Q(t,S+T-t)+Q(t,S-T+t)]\,dt
  -\tfrac12\int_{S-T}^{S+T}Q(0,s)\,ds .
\end{aligned}
\tag{11}
\]
Higher complex evaluations use the same straight segments and their affine parametrizations. For \(Q=L_TP\) its last term is zero since the complex initial wall trace is identically zero. In the integral fixed-point construction this is imposed by working with functions with zero initial trace; both the free term and every integral operator preserve it. Thus the Volterra equation has free term \(\tfrac12\int_{S-T}^{S+T}H(s,\zeta)\,ds\), two single time integrals along the edges involving operators of order at most one in \(\zeta\), and the double integral \(W{\cal M}_k\).

For a word with \(n_1\) edge operators and \(n_2\) double operators, put \(n=n_1+n_2,\ m=n_1+2n_2\). With the factors \(1/2\) in \(W\), the absolute integration measure is bounded by \(|T|^m/m!\). Indeed a single edge applies the convolution kernel \(1\), and a double cone applies \(t\mapsto t\) to the preceding time envelope. This remains true for complex \(T,S\) close to each compact real diamond using real unit parameters; every subpath time equals a nonnegative real multiple of \(T\). Subcone positions remain in a small complex neighborhood of that diamond because their characteristic coordinates are real convex combinations of the initial end coordinates; take each \(l<\tau\) and retain room before the edge.

Fix a total angular strip loss \(\eta>0\) strictly within the width of \(H\) and the coefficients. Give a step of nominal time order \(q\in\{1,2\}\) the strip loss \(q\eta/m\). Cauchy estimates bound each operator by \(C(m/\eta)^q\) as \(m\to\infty\). The same geometric \(C\) works for every fixed \(k\) once \(m\) exceeds a number depending on \(k\), since the \(k^2\)-term has order zero inside a nominal \(q=2\) step. This estimate differentiates each entire intermediate product, including earlier coefficients. A word is therefore bounded by the free-term supremum times
\[
 C^n (m/\eta)^m |T|^m/m!
 \ \le\ C^n(e|T|/\eta)^m .
 \tag{12}
\]
There are at most \(3^n\) words. Choose \(\tau/\eta\) sufficiently small using only the geometric \(C\). Then all iterates converge normally on the required smaller angular windows near every \(l<\tau\). Differentiation on slightly smaller neighborhoods verifies (10) by (11) and the Duhamel formula. The inverse transformations in (9) are local analytic isomorphisms, and analytic Cauchy uniqueness identifies the new solution with the actual near-wall total. For \(x=y=-l\) one has \(T=-l,S=0\) and \(b=\bar v\), yielding the real continuation on the actual collar for each real fiber label.

To glue, a small change of \(\theta\) amounts to opposite imaginary translations of \(x,y\), hence the same imaginary translation of \(S\). Small overlaps of radial sectors connect to the starting physical collar; on any compact \(l<\tau\) the local sectors may be chosen uniformly in \(\theta\) and their width kept positive throughout that radial interval. The two continuations agree by uniqueness there. Angular windows overlap on entire radial strips by the same argument, with the real \(2\pi\) periodic identifications of the unchanged fiber coordinate. Exhaustion in \(l\) recovers the genuine single-valued exterior solution on \(\mathbb R^3\setminus K\) used above. Together with (6)–(8), this proves that the actual core of every single experiment is exactly \(K\) for this thin-parameter construction at positive frequency. It implies core containment for every matching original competitor, since its own connected exterior would otherwise reach a core point by real analytic continuation of precisely this measured germ. The separate stability and shell estimates for deriving uniqueness throughout a compact band depend on the choice of a nearby reference with connected exterior nonzero set on that band.
