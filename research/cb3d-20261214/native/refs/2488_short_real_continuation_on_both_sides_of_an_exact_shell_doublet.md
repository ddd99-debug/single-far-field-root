# A real continuation obstruction for the entire incidence space at a prescribed double eigenvalue

## Statement

Use \(k>0\), a real unit \(d\), \(p(x)=e^{ikd\cdot x}\) with coefficient one, and the outgoing convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). A solid is a bounded, nonempty, connected open subset of \(\mathbb R^3\) with connected compact embedded one-sided smooth complete boundary and connected own exterior. Its sound-soft total solves \((\Delta+k^2)U=0\) in its own exterior and has zero trace. Write \(G_D=\mathbb R^3\setminus\bar D\).

Let \(A\Subset B\) be any such pair. Assume that \(k^2\) is a Dirichlet eigenvalue of multiplicity exactly two in \(W=B\setminus\bar A\). Fix \(K\ge k\), a number \(r>0\), and any smooth neighborhood of the outer wall. Keep \(A\) fixed. There is a real analytic outer wall of a solid \(D\) in this neighborhood, isotopic to the original one with strict nesting preserved, satisfying all the following conclusions.

1. The full Dirichlet multiplicity in \(D\setminus\bar A\) at the **same** \(k^2\) is exactly two. Write \(E\) for this complex eigenspace.
2. At **every** \(x\in\partial D\) no nonzero member of \(E\) can be continued from the inner side to a Helmholtz solution in the real ball \(B_r(x)\). The same conclusion holds from the outer side for **every** nonzero Helmholtz field at any wave number \(0<k'\le K\) on \(G_D\) with zero Dirichlet trace, in particular the true total for the prescribed experiment. Continuation only requires agreement near \(x\) on the given side.
3. Form the bounded-domain incidence space used to test exact equality,
\[
 \mathcal I_D E=\left\{ I_w(z)=\int_{\partial D}
      \frac{e^{ik|z-y|}}{4\pi|z-y|}\,\partial_{\nu_D}w(y)\,dS_y
                     \ :\ w\in E\right\},\qquad z\in D ,
\]
with material-outward normal. It has dimension two. At every \(x\in\partial D\), **each** nonzero member fails the same continuation test from inside \(D\) to \(B_r(x)\). In particular, on any one open ball in \(A\) the space meets the restrictions of entire Helmholtz fields only in zero. No nonzero entire illumination can give the two solids \(A,D\) equal full complex far fields with outgoing scattered parts.
4. Against any solid \(C\) at the prescribed plane giving the same complete far field as \(D\), one necessarily has
\[
 x\in\partial D\cap\partial E_\infty
   \quad\Longrightarrow\quad
                    {\rm dist}(x,\bar C)\le r ,
\]
where \(E_\infty\) is the unbounded component of \(G_C\cap G_D\). This implication holds with arbitrary hidden fluid. It makes no assertion of a positive separation in the opposite direction.

In these assertions \(r\) can be taken arbitrarily small as the walls approach the original wall. The construction can preserve additional finitely many smooth real equalities if their differentials together with the three entries of the symmetric two-mode matrix below are onto under variations of the outer wall. More precisely, for this option assume the additional observables are continuously differentiable on a \(C^l\) normal-graph neighborhood for some sufficiently large finite \(l\), increasing \(l\) if needed. Their prescribed values are those at \(B\). Assertions 2 for the exterior and 4 alone, with the same arbitrarily small \(r\), do not require a spectral hypothesis.

This concerns the stability of exact incidence at resonance. It does not assert that a given physical pair with equality can be perturbed while preserving equality, or that every admissible wall has the obstruction.

## Proof

**A local consequence of a complex connection.** Consider three real analytic connected normal graphs \(\Gamma_- ,\Gamma_0,\Gamma_+\), strictly ordered in a small fixed two-sided collar of a connected reference surface, all with small first derivatives. Use the following property for some \(0<\delta\le r\). At each \(x\in\Gamma_0\), in the complex Euclidean ball of radius \(\delta/32\) around \(x\), the complex surface germ of \(\Gamma_0\) connects by regular holomorphic continuation to a real open piece of each other graph. It suffices that there is a path in a smooth complex surface starting on the complexification of a real patch of \(\Gamma_0\) near \(x\), ending on that of the corresponding graph, and carrying these germs. The surfaces along the two paths can be different.

Take \(\delta\) sufficiently small below a uniform real graph radius. In particular in a cylinder about \(x\) inside \(B_{\delta/2}(x)\) with tangential and normal radii \(\delta/4\), each side of \(\Gamma_0\) is connected, the graph has small slope over its tangent plane and the intervening thin layers are in the given collar. Only the cylinder's intersection with the thin layers is needed. The same radius works for sufficiently small smooth perturbations. We take the graph separations uniformly much smaller than \(\delta\).

Let a nonzero solution on one side, defined on a connected open set including the whole adjacent layer and across the neighboring graph, vanish on \(\Gamma_0\). Suppose it continues to a Helmholtz solution on \(B_\delta(x)\) agreeing near \(x\). We use this argument when the chosen side in the cylinder belongs to the open set. By real uniqueness of continuation the solution on the ball agrees throughout that side in the cylinder. It vanishes on the intervening patch of \(\Gamma_0\) by the trace condition. The solution in the ball extends holomorphically to the complex ball of radius \(\delta/32\). Indeed use the interior Green formula on the sphere of radius \(\delta/2\). At these complex targets each squared distance in the kernel differs from \(\delta^2/4\) by at most \(\delta^2(1/32+1/32^2)\), so kernel and source normal derivative are holomorphic there using the positive root at the center.

Vanishing on the real patch gives vanishing on its complexification by real analytic parametrization. Identity along the path gives vanishing on a patch of the neighboring graph on the chosen side. The field thus vanishes everywhere on that graph by its connectedness and real analyticity. In the entire layer it now has homogeneous Dirichlet data on both complete walls. In fixed real normal coordinates, if the maximum separation in normal parameter is \(h\), the one-dimensional Dirichlet inequality and uniform upper and positive lower Jacobian bounds give
\[
               \int |u|^2\le C h^2\int |\nabla u|^2.
\]
The original trace on the central wall is taken in the usual local \(H^1\) sense up to the wall. The identity \(\int|\nabla u|^2=(k')^2\int |u|^2\) on the layer forces zero as soon as \(Ch^2 K^2<1\). Unique continuation contradicts the original nonzero field. This argument is independent of its global growth or its phase. In particular it rules out extension from the side in question to the larger ball \(B_r(x)\).

**Holding the double eigenvalue fixed.** Take real orthonormal modes \(w_1,w_2\) in the initial shell. This shell is connected. For example, from each point of it a path in the connected exterior of \(A\) to infinity runs in the shell up to its first contact with the outer boundary and meets its connected inner collar. This argument persists under strict nesting. In a small smooth perturbation use the symmetric two by two matrix of the Dirichlet energy on the continuing spectral cluster, in a continuously differentiable real orthonormal frame. It equals \(k^2 I\) at the base point. The cluster stays isolated from the rest of the spectrum in a fixed interval about \(k^2\).

Here are details of this usage of spectral perturbation. A small normal displacement can be cut off into a collar diffeomorphism equal to the identity near \(A\). The pulled-back stiffness and mass forms on \(H^1_0(W)\) are continuously differentiable in the \(C^l\) parameters by their integral formulas, with coercive stiffness and positive mass. Their operator product (inverse stiffness applied to mass) is compact on \(H^1_0(W)\) by compact embedding and is self-adjoint in the varying stiffness metric. Inversion and the contour projection surrounding the isolated reciprocal eigenvalue give a continuously differentiable rank-two projection. Project the old frame and orthonormalize for the varying mass form. The energy matrix in it has exactly the two cluster eigenvalues for its eigenvalues. Thus imposing all three entries of the symmetric matrix at their original values suffices.

For an outer normal speed \(g\), its derivative has entries
\[
                   -\int_{\partial B} g q_iq_j\,dS,\qquad
             q_i=\partial_{\nu_B}w_i .
\]
Indeed differentiating the stiffness minus \(k^2\) times the mass form, variations of the basis drop out by the eigenfunction equation. For a deformation vector field \(V\) supported near the outer wall the remaining integrand is the divergence of
\[
 V(\nabla w_i\cdot\nabla w_j-k^2 w_iw_j)
     -(V\cdot\nabla w_i)\nabla w_j-(V\cdot\nabla w_j)\nabla w_i .
\]
The outer normal flux gives the formula. A real symmetric quadratic relation on \((q_1,q_2)\) would force \(q_2/q_1\) constant on a connected open patch with \(q_1\ne0\), unless the quadratic form is zero. Such a patch exists, and the constant ratio is impossible by boundary Cauchy uniqueness. In this use of uniqueness one can extend a field with both zero traces by zero through the patch, obtaining a distributional Helmholtz solution there. This proves surjectivity of the three constraints.

Include any additional observables as in the statement and let the total number of real constraints be \(m\). Choose \(m\) smooth speeds with nonsingular derivative matrix. They can be taken to be restrictions of polynomials in the ambient coordinates, since these are dense for any finite order on a smooth compact surface. One proof is to extend the speeds smoothly with compact support, convolve with a narrow Gaussian and approximate each entire convolution by its Taylor polynomials on a compact collar with derivatives. We can start the construction below at a real analytic reference \(M\) satisfying all the equalities in the desired neighborhood. To see this, approximate the initial wall smoothly by real analytic walls, for instance by regular zero levels in a collar of Gaussian smoothings of a cutoff signed distance. Use the normal displacements given by the chosen polynomials on each such approximating wall. In the initial real normal coordinates these finite-parameter families converge together with their first parameter derivatives in \(C^l\), by smooth convergence and the implicit function theorem in the collar. Consequently the constraint maps converge in \(C^1\) on a sufficiently small closed parameter ball and their derivatives at the center approach the nonsingular matrix just obtained. The finite-dimensional inverse function theorem with this stability gives parameters tending to zero attaining the original values. Explicitly, subtract from the parameter the constraint error multiplied by the inverse of the original derivative. On a small fixed ball the resulting map has Lipschitz constant below \(1/2\) and a displacement at zero tending to zero. The corrected graphs are analytic, and the normal speeds given by the same polynomials on a sufficiently close corrected wall still give an invertible derivative. This proves the claim about \(M\). If there are no constraints, simply use an analytic approximation.

**Realization of the two complex connections.** Fix this analytic \(M\) and its outward normal \(\nu_M\). All graphs will use
\[
                    T(y,t)=y+t\nu_M(y),\qquad y\in M .
\]
These coordinates are real analytic with local holomorphic extensions and invertible derivative near each real base point at \(t=0\). Denote the correcting polynomials restricted to \(M\) by \(g_j\). Choose one real linear function \(f(y)=e\cdot y\), \(|e|=1\). Its regular points on \(M\) are dense by real analyticity and connectedness, since a compact embedded boundary cannot lie in a plane.

For integers \(N\) increasing to infinity take
\[
 \epsilon_N=N^{-2},\qquad
 h_N(y)=e^{-\sqrt N}\cos(N f(y)),\qquad
 P(s)=\frac{s^3-3s}{2}.
\]
Let \(s_-(h)<s_0(h)<s_+(h)\) be the three real inverse branches of \(P\) for \(-1<h<1\). They are analytic near zero with values \(-\sqrt3,0,\sqrt3\), respectively. Define the three graphs by
\[
             t_\alpha(y)=\sum_{j=1}^m u_j g_j(y)
                      +\epsilon_N s_\alpha(h_N(y)),
                 \qquad \alpha=-,0,+ .                          \tag{1}
\]
For real \(y\) the last terms tend to zero in every fixed smooth norm. Indeed derivatives of \(h_N\) of each fixed order \(j\) are bounded by \(C_j(1+N)^j e^{-\sqrt N}\). For the middle graph the finite-parameter constraints therefore converge in \(C^1\) to those of the correcting family at \(M\), on a small fixed parameter ball. By the same contraction argument there are parameters \(u=u(N)\to0\) attaining all the constraints exactly. All three surfaces are real analytic. They converge smoothly to \(M\), have the indicated ordering and gaps \(O(N^{-2})\), and remain separated from \(\bar A\). They bound original solids by the collar isotopy. Use the middle one for \(\partial D\).

We verify the local connection property with a fixed sufficiently small \(\delta\le r\) as in the first step, also chosen away from \(\bar A\). It suffices to use finitely many regular points of \(f\) on \(M\) forming a \(\delta/1000\)-net in Euclidean distance. At each take real analytic coordinates \((z,\eta)\) with \(z=f(y)\), the point having coordinates \((z_*,\eta_*)\). Their holomorphic extensions, including \(T\), are available in some fixed neighborhood with invertible differential. Within it consider the complex surface parametrized in these coordinates by
\[
      P(s)=e^{-\sqrt N}\cos(Nz),\qquad
       t=\sum u_jg_j(y(z,\eta))+\epsilon_N s.                     \tag{2}
\]
The change from \((z,\eta,s)\) to ambient complex position is locally invertible for bounded \(s\) near this point at large \(N\), since \(\epsilon_N\ne0\).

Choose an integer \(j\) of either specified parity with \(z_j=j\pi/N\) within \(2\pi/N\) of \(z_*\). At fixed \(\eta_*\), travel from \(z_j\) to
\[
                 z_j+i\,{\rm arcosh}(e^{\sqrt N})/N
\]
along the vertical segment. The right side of (2) runs from \((-1)^j e^{-\sqrt N}\) to \((-1)^j\), monotonically along the real axis. At \(+1\) the middle and lower branches meet in a double root at \(-1\), at \(-1\) the middle and upper meet in a double root at \(+1\). The \(z\) derivative of the right side is nonzero at either meeting. Thus the complex **surface** is smooth there, by solving for \(z\) in terms of \(s,\eta\), and one may return on the specified other branch. Along the path all \(s\) stay bounded and \(z-z_*=O(N^{-1/2})\). The ambient points therefore tend uniformly to the chosen net point, including along both passages through the folds. This argument only uses local analytic continuation on the regular surface, with no choice of a single-valued inverse through a branch value.

For each \(x\) on the middle graph, use a net point near its real foot on \(M\). By the finite net, smooth real convergence and the uniform path bounds, both paths and small neighborhoods of them are inside the complex ball of radius \(\delta/32\) around \(x\) for all sufficiently large \(N\). Each starts on the middle graph in the real cylinder from the first step, and reaches the required real patch. The first step proves assertion 2 in the inner shell and the entire outer fluid, respectively. Connectedness gives the contradiction on the full domain on either side. The choice of a small neighborhood of the original wall and large \(N\) ensures the claimed approximation and isotopy, and the constraints prove assertion 1.

**The incidence space and the original measurement.** Write \(S^+q\) for the outgoing layer in the statement, now on either side of \(\partial D\), with \(q=\partial_{\nu_D}w\). If \(I_w\) continues across a ball as asserted impossible in part 3, call its continuation \(I\). On a smaller ball of radius \(\delta\) or less where defined on the full inner portion, glue the inner field \(w\) to the exterior field \(I-S^+q\). More precisely, choose \(\delta\) in the first step so small that \(B_\delta(x)\cap D\) is connected and disjoint from \(\bar A\) for each middle-wall point \(x\). This uniform choice is possible from the smooth graph and tubular bounds. For example, the normal-coordinate graph through \(x\) over its tangent plane has bounded second derivatives and vanishing first derivative there, so the squared distance to \(x\) is strictly increasing on short radial graph curves and the two sides in a small ball are connected. Continuation to \(B_r(x)\) gives \(I=I_w\) on this inner portion. The exterior difference has zero trace, and its exterior normal derivative in the material-outward direction equals \(q\) by the jump
\[
                 \partial_{\nu_D}^+ S^+q-\partial_{\nu_D}^- S^+q=-q ,
\]
with \(+\) denoting the exterior limit. Equivalently this jump follows from continuity of the single layer and \((\Delta+k^2)S^+q=-q\,\delta_{\partial D}\) with surface measure. Hence the glued function solves Helmholtz distributionally in \(B_\delta(x)\), and is real analytic there. The first step forces \(w=0\). This also proves injectivity by taking a zero continuation. Equality to an entire Helmholtz germ on any open ball in \(A\) gives continuation by uniqueness on the connected \(D\).

To see directly why the incidence test is necessary, suppose an entire incident wave \(I\) gives an exact match for \(A,D\). By Rellich's lemma the two totals agree in \(G_D\). The inner total is defined across \(\partial D\), so in the shell it is a Dirichlet eigenfield \(w\) or zero, with outer conormal that of the physical total for \(D\). Extending that latter total by zero inside \(D\), it equals \(I-S^+q\) everywhere by the source identity and uniqueness of entire outgoing waves. Thus \(I=I_w\) inside \(D\) and \(I=0\). This proves assertion 3, including the specified unit plane.

Finally suppose \(x\) in assertion 4 is at distance greater than \(r\) from \(\bar C\). The true total for \(C\) is defined throughout \(B_r(x)\). Rellich's lemma identifies it with the total for \(D\) on \(E_\infty\). In a sufficiently small real graph cylinder about \(x\) the connected outer side meets \(E_\infty\), and hence lies in that component. This gives the prohibited continuation of a nonzero exterior field in assertion 2. Nonvanishing as a field follows also from the unit incident plane and outgoing decay. The argument makes no identification of the two totals in a bounded joint-fluid component.
