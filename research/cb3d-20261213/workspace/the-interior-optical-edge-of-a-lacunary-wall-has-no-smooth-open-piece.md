# A nonsmooth physical edge of an analytic-wall optical collar

## Statement

On a small real Cartesian coordinate rectangle let a real analytic wall bounding a three-dimensional solid on one side have the graph
\[
 Y(\lambda,\eta)=(\lambda,\eta,g(\lambda,\eta)+\epsilon H_\tau(\lambda)),\qquad
 H_\tau(z)=\sum_{j\ge1}2^{-Lj}e^{-\tau 2^j}\cos(2^jz),
\]
where \(L\ge10\) is an integer, \(\epsilon\ne0\) is real and small, and \(g\) extends regularly well past the closed complex parameter box. Choose axes with graph slopes small, and choose the positive \(\tau\) sufficiently small relative to the regular chart and its margins. Use the null-ray optical coordinates of this graph, with \(X_s(\theta,\zeta)\) the real point given by intersecting the two conjugate characteristic surfaces at labels \(\lambda_\pm=\theta\mp is\), and with second physical coordinate \(x_2=\zeta\). Choose the inward sign of the rays. Then the inner face \(X_\tau(\theta,\zeta)\) has **no nonempty open subset** lying on a smooth embedded surface. This holds on each smaller rectangle, independently of \(k,d\).

Consequently, whenever an entire protected subdisk of the open optical collar \(0<s<\tau\) is disjoint from a putative strictly nested single-plane realizer \(C\), and the real characteristic circles for that subdisk stay in the same cleared collar or the true exterior until the inner edge as specified below, the terminal obstruction cannot be evaded by allowing contact confined to the edge. If the full protected hat is free in the open collar, there is a point of \(\partial C\) strictly in that open hat or no such match exists, provided the circles based on a smaller disk stay within the hat. The assertion uses just one true incident column for the contact argument, and the smoothness conclusion itself is geometric.

## Proof

We include the actual ray calculation to distinguish a singular physical edge from a merely nonsmooth choice of its surface parameters. Consider the complex generating point \(Y=Y(\lambda,\eta)\) on the \(+\) wall, where \(\lambda=\theta-i\tau\), and the real point \(X=(x_1,\zeta,x_3)\) on the corresponding terminal leaf. Its ray is null and annihilates \(Y_\eta\). Conversely these two conditions with the selected nonzero ray direction give the required characteristic surface at that fixed \(\lambda\), since its vector normalized by \(l\cdot Y_\lambda=1\) is precisely the optical generator. Thus
\[
 (X-Y)\cdot(X-Y)=0,\qquad (X-Y)\cdot Y_\eta=0 .
\]
No \(\lambda\)-derivative of \(H_\tau\) occurs in these two projective conditions. Set \(v=\epsilon H_\tau(\lambda)\) and \(w=x_3-g(\lambda,\eta)-v\). They become
\[
 \eta=\zeta+w\,g_\eta(\lambda,\eta),\qquad
 x_1-\lambda=\sigma i\,w\,\sqrt{1+g_\eta(\lambda,\eta)^2},\qquad
 x_3=g(\lambda,\eta)+v+w, \tag{1}
\]
with the branch \(\sigma\in\{1,-1\}\) fixed throughout the patch. For prescribed nearby \(\lambda,\zeta,w\) first solve the first equation analytically for \(\eta\). The factors are regular near a real wall point for small \(\tau,\epsilon\), and the branch of the square root is positive there before multiplying by \(\sigma i\). The imaginary parts of the resultant \(x_1,x_3\) vanish in two equations for \(\Re w,\Im w\). At a real base with \(v\) real, \(\lambda=\theta\), \(w=0\), the derivatives in \(w\) of these two coordinates are \(\sigma i\sqrt{1+g_\eta^2}\) and \(1+g_\eta^2\); hence these two real equations have nonsingular real Jacobian. Uniform shrinking and the real analytic implicit function theorem give
\[
 (x_1,x_3)=P(\theta,\zeta,\Re v,\Im v)
\]
with \(P\) real analytic in all four arguments (at the fixed \(\tau\)). This describes the inner edge with the prescribed real second coordinate; it agrees with its characteristic definition by the locally unique conjugate construction. The same argument with \(\tau\) replaced by \(s\) covers \(0\le s\le\tau\).

At fixed \(\theta,\zeta\), \(D_vP:\mathbb R^2\to\mathbb R^2\) is invertible. In fact if \(\delta x_1=\delta x_3=0\), the second and first equations in (1) together, for small \(w\), imply \(\delta w=0\) and \(\delta\eta=0\): the derivative in \(w\) of \(w\sqrt{1+g_\eta(\lambda,\eta(w))^2}\) is nonzero. The third equation then implies \(\delta v=0\). Also \(x_1(\theta,\zeta)\) has nonzero positive \(\theta\)-derivative after shrinking. This follows from its value \(x_1=\theta\) on the \(s=0\) wall, smooth uniform bounds from (1) for \(s\le\tau\), and the uniform bounds on \(H_\tau,H'_\tau,H''_\tau\) up to its edge. The face is a regular \(C^{L-1}\) graph in the actual \(x_1,x_2\) coordinates.

If an open face piece were contained in a smooth embedded surface, the latter would have the same tangent plane there and would itself be a smooth graph \(x_3=h(x_1,x_2)\) on a smaller rectangle. Fix an interior \(\zeta\). The real smooth function \(Q=P_2-h(P_1,\zeta)\) (indices here label the two entries of \(P\)) then satisfies \(Q(\theta,\zeta,\Re v(\theta),\Im v(\theta))=0\) on a real interval. The real covector \(Q_v\) is nowhere zero there because \(D_vP\) is an isomorphism. Differentiating the identity \(L\) times as distributions, all terms except the derivative of highest order of \(v\) are locally bounded functions; their expressions involve only derivatives of \(v\) through \(L-1\). Thus
\[
          \Re\{A(\theta)\,\partial_\theta^L H_\tau(\theta-i\tau)\}
                         \ \in L^1_{\rm loc}
\]
on that interval for a nowhere zero complex coefficient \(A=\epsilon(Q_{\Re v}-iQ_{\Im v})\) of class at least \(C^2\). This chain rule also follows by smooth mollification, or by differentiating the classical \(L-1\) derivative once using the product rule for a continuous function times a smooth-enough coefficient.

At the lower edge,
\[
 \partial_\theta^L H_\tau(\theta-i\tau)=
      (i^L/2)\sum_{j\ge1}e^{i2^j\theta}+G(\theta)
\]
as periodic distributions, with \(G\) real analytic as a complex-valued function of the real variable (its negative frequency coefficients decay exponentially). Choose a compactly supported smooth real test \(\phi\) in the interval such that \(\int\phi A\ne0\). The Fourier coefficients at \(2^m\) of \(\phi\Re\{A\partial_\theta^L H_\tau\}\) tend to the nonzero multiple \(i^L\int\phi A/4\), up to the chosen Fourier normalization. Indeed the matching term \(j=m\) remains. For \(j<m\) the other coefficients are \(O(m\,2^{-2m})\) altogether, and those for \(j>m\) are \(O(\sum_{j>m}2^{-2j})\), by two real integrations by parts on \(\phi A\). The negative conjugate frequencies have the same vanishing sum with denominators \(2^j+2^m\). The smooth remainder tends to zero. This contradicts Riemann–Lebesgue for the compactly supported \(L^1\) function. On the opposite edge interchange positive and negative frequencies. The result is insensitive to the choice of tangential parametrization of a proposed smooth surface.

For the final conditional assertion suppose a full open protected collar above a large disk is free of \(\bar C\), with base disks compactly nested and the stated circle property. If a smaller edge disk belonged wholly to \(\bar C\), every one of its points would lie on \(\partial C\), by approach from the open free side. This contradicts the geometric result just proved. Pick a point of this smaller disk outside \(\bar C\). The compact family of real characteristic circles for its generating complex wall path then avoids \(\bar C\), since at the terminal time only the chosen point can hit the edge, and all other points are in the cleared collar, on the reference wall or outside the reference. For clarity this is the circle property used here: for the real optical depth coordinate \(\omega\), positive outward, the circle based at \(X_s\) has \(\omega\ge-s+(s-O(s^2))(1-\cos\gamma)\), with \(\gamma=0\) at \(X_s\), and all its real projections stay in the larger protected disk. Thus the compact physical layer source of \(C\) and the entire incident plane give a holomorphic spatial germ of its total field along the complex generating path, all the way to its endpoint (continue the positive square roots of bilinear squared distances from the physical wall). By matching at the given plane it vanishes along the complexified outer wall on the interior portion. Its terminal germ is nonzero by unique continuation backwards. Substituting \(x_1=\lambda,x_2=\eta,x_3=g(\lambda,\eta)+v\) gives a nonzero holomorphic germ vanishing on \(v=\epsilon H_\tau(\lambda)\) on a one-sided edge disk times an \(\eta\) disk. Specialize \(\eta\) where the germ is nonzero, remove any purely vertical factor \((\lambda-\lambda_*)^j\), and prepare in \(v\) at the terminal value. Away from the isolated discriminant and pole points of the square-free polynomial over meromorphic \(\lambda\)-germs, the continuous branch would extend across a subarc. This contradicts the natural boundary, which also follows from the fixed nondecaying localized Fourier coefficients above (or from divergence of the \(L\)-th derivative at dyadic points). Thus the whole protected open collar cannot be free of the inner material in an exact match. Strict nesting starts each depth line in the inner fluid; its first contact in the open collar is on the smooth inner wall.
