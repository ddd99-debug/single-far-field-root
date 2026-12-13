# A single sound-soft obstacle with reverse local current under one plane wave

Fix \(k>0\), a unit vector \(d\), and the incident field \(p(x)=e^{ikd\cdot x}\) of coefficient one. For a bounded sound-soft material \(D\) with smooth boundary and connected exterior, let \(U_D=p+w_D\) be its actual total field, with \(w_D\) outgoing. Denote its current by \(J_D=\operatorname{Im}(\overline{U_D}\nabla U_D)\).

**Theorem.** There exists a bounded material \(D\) with one connected real analytic boundary diffeomorphic to a sphere and a nonempty fluid open set on which \(J_D\cdot d<0\). More locally, given a connected smooth background \(B\) with connected exterior, a point of its boundary, and any neighborhood of that point, a connected smooth material of the same topology can be obtained by adding material inside the neighborhood. Its exterior is connected and its pure-plane current has strictly negative \(d\)-component somewhere in that neighborhood. In particular the perturbations can converge in Hausdorff distance to any such \(B\), with the corresponding pure-plane far fields converging to the far field of \(B\). The local statement concerns smooth additions; real analytic approximation of an embedded sphere can also perturb its boundary outside the specified neighborhood.

This gives an exact physical counterexample to a proposed universal pointwise sign for this current. The proof uses the three-dimensional exterior Dirichlet problem for the prescribed plane and uses no two-wall existence result. It does not construct a distinct obstacle with equal far field.

## The transverse current of the background

The vector \(J_B\) is real analytic in the connected fluid, divergence free, and vanishes continuously at the wall. Its transverse component \(J_B-(J_B\cdot d)d\) cannot vanish identically. If it did, \(J_B=j d\) would satisfy \(\partial_d j=0\). On any line in a half-space downstream of a plane enclosing \(B\), \(U_B=p+O(|x|^{-1})\) and \(\nabla U_B=ikd\,p+O(|x|^{-1})\) at the downstream end. This gives \(j=k\) throughout that half-space. Real analytic continuation would give \(J_B=kd\) everywhere in the exterior, contradicting its boundary value. It follows also that every open fluid set contains a point \(z\) with \(J_B(z)\) nonparallel to \(d\). Choose such \(z\) in a small exterior boundary chart within the prescribed neighborhood, and put \(v=U_B(z)\), \(b=\nabla U_B(z)\), \(J=\operatorname{Im}(\bar v b)\).

## Field on the scale of a new sound-soft sphere

Place a ball of radius \(\epsilon<\operatorname{dist}(z,\overline B)/2\) at \(z\), and put \(D_\epsilon=B\cup B_\epsilon(z)\). On each fixed compact subset of \(\{|y|>1\}\), its total field admits the expansion
\[
 U_{D_\epsilon}(z+\epsilon y)
 = v F(r)+\epsilon\{(b\cdot y)G(r)+C F(r)\}
       +O_{C^1_y}(\epsilon^2),\qquad r=|y|,
 \quad F(r)=1-r^{-1},\quad G(r)=1-r^{-3}.                         \tag{1}
\]
The constant \(C\) includes the outgoing self-interaction and the response from \(B\).

To prove (1), write \(\mathcal G_B(x,x')\) for the outgoing Dirichlet Green function in the exterior of \(B\), with free singularity \(e^{ik|x-x'|}/(4\pi|x-x'|)\). The reflected part is smooth jointly in both variables near \((z,z)\), since its smooth boundary data and their source derivatives stay away from the diagonal there. The same exterior Green function is treated in [P. A. Martin, *Acoustic scattering and the exact Green function*](https://people.mines.edu/pamartin/wp-content/uploads/sites/254/2024/06/R162_JASA.pdf). On the new unit-scale sphere set
\[
 S_\epsilon f(\theta)=\epsilon\int_{S^2}
  \mathcal G_B(z+\epsilon\theta,z+\epsilon\eta)f(\eta)\,d\sigma(\eta),\qquad
 S_0 f(\theta)=\int_{S^2}\frac{f(\eta)}{4\pi|\theta-\eta|}\,d\sigma(\eta).
\]
Here \(S_\epsilon=S_0+\epsilon R_0\int_{S^2}(\,\cdot\,)\,d\sigma+O(\epsilon^2)\) as operators \(L^2(S^2)\to H^1(S^2)\). The constant \(R_0\) is \(ik/(4\pi)\) plus the reflected Green part at \((z,z)\). In the free part this follows by expanding \(e^{ik\epsilon|\theta-\eta|}\). After subtracting the static kernel and the constant term, the kernel and its first weak tangential derivatives in \(\theta\) are bounded by \(C\epsilon^2\) on the entire product sphere. The first derivative of \(|\theta-\eta|\) is bounded almost everywhere. The smooth reflected remainder has the same bounds. Cauchy–Schwarz gives the stated operator estimate. The Laplace addition theorem diagonalizes \(S_0\) in orthonormal spherical harmonics with eigenvalues \(1/(2\ell+1)\) and thus makes it an isomorphism \(L^2\to H^1\). For small \(\epsilon\) so is \(S_\epsilon\), by norm perturbation.

The true exterior solution is
\[
 U_{D_\epsilon}(x)=U_B(x)-
     \epsilon\int_{S^2}\mathcal G_B(x,z+\epsilon\eta)
                         \sigma_\epsilon(\eta)\,d\sigma(\eta),\qquad
 S_\epsilon\sigma_\epsilon=U_B(z+\epsilon\theta).
\]
It vanishes on both boundaries and has the specified plane and an outgoing scattered field, so exterior uniqueness identifies it with the physical solution. Expanding the boundary equation in \(H^1\) gives
\[
 \sigma_\epsilon(\eta)=v+\epsilon(3b\cdot\eta-4\pi R_0v)
                            +O_{L^2}(\epsilon^2).
\]
On a compact subset of the scaled exterior, the expansion of \(\epsilon\mathcal G_B\) and its first \(y\)-derivatives is uniform. The exterior static layers of densities \(1\) and \(3b\cdot\eta\) are respectively \(1/r\) and \(b\cdot y/r^3\). Substituting in the actual field formula proves (1) with \(C=-4\pi R_0v\).

## Reversing the longitudinal component

At \(y=r n\) with \(r>1\) fixed and \(|n|=1\), substitute (1) into the current, using \(\nabla_x=\epsilon^{-1}\nabla_y\). The order \(\epsilon^{-1}\) contribution is real before taking the imaginary part. The terms involving \(C\) also pair to a real number because their common radial profiles are \(F,\nabla F\). The limit is
\[
 \begin{aligned}
 \lim_{\epsilon\to0}J_{D_\epsilon}(z+\epsilon rn)
    &=FGJ+r(FG'-GF')(J\cdot n)n\\
    &=FG\{J-(1-\kappa)(J\cdot n)n\},
       &\kappa=\frac{r^2-1}{r^2+r+1}.
 \end{aligned}                                                     \tag{2}
\]
Indeed \(\kappa=1+3/(r^3-1)-1/(r-1)\). With \(\widehat J=J/|J|\), take
\(n=(d+\widehat J)/|d+\widehat J|\), which is defined since \(J\) is nonparallel to \(d\). Then
\[
 \frac{d\cdot\lim J_{D_\epsilon}(z+\epsilon rn)}{FG}
   =\frac{d\cdot J-|J|+\kappa(|J|+d\cdot J)}{2}.
\]
The numerator is strictly negative for some fixed \(r>1\) sufficiently close to one. For this \(r\), choose \(\epsilon\) small enough that the actual current is negative at the fluid point \(x_\epsilon=z+\epsilon rn\). Continuity gives an open fluid ball where it remains negative. The order of these choices only calls for the \(C^1_y\) remainder on compacts strictly outside the scaled sphere.

## A connected real obstacle

For the local construction join the new sphere to the original body by a smooth embedded arc, within the boundary chart and avoiding a closed observation ball on which the sign is strict. Take a thin smooth tube of radius comparable to \(\tau>0\) around it, with smooth collars on the two attaching disks. The resulting solid \(D_{\epsilon,\tau}\) contains \(D_\epsilon\) and agrees with it outside a shrinking neighborhood of the joining arc. This construction attaches a ball by one neck inside a coordinate neighborhood of the old wall. A local boundary collar identifies it with a smooth outward modification of one disk; it has the original topology and its exterior remains connected. In particular, choosing \(B\) to be a ball gives one embedded boundary sphere.

At fixed \(\epsilon\) the plane-wave solution for these connected solids converges to \(U_{D_\epsilon}\) in \(C^1\) on a smaller observation ball as \(\tau\downarrow0\). Here is a variational verification that includes real-frequency stability. Truncate by a large sphere and impose its exact outgoing Dirichlet-to-Neumann operator \(\Lambda\), using the common incident forcing \(\partial_\nu p-\Lambda p\). Extend the total fields by zero inside the materials. If the extended functions in the varying form spaces converge weakly in \(H^1\), the limit vanishes inside the two fixed solids. Conversely, approximate any member of the two-solid form space in \(H^1\) by smooth functions vanishing near those solids, with free outer trace. Such approximants can be made to vanish near the whole tube at \(o(1)\) \(H^1\) cost: multiply by cutoffs that rise from zero to one logarithmically between tube distances \(C\tau\) and \(\sqrt{\tau}\). In interior tubular coordinates their squared gradient integral is \(O(1/|\log\tau|)\) times the fixed arc length, and their exceptional support has vanishing volume. Near the arc endpoints the approximant already vanishes. This proves strong recovery for the complete two-solid form space.

For clarity, the real energy estimate on every extended form space bounds the squared gradient by \(k^2\) times the volume \(L^2\) norm squared, \(C\) times the outer trace \(L^2\) norm squared, and the absolute forcing pairing. The uniform upper bound on \(\operatorname{Re}\langle\Lambda f,f\rangle\) by \(C\|f\|_{L^2}^2\) follows from the spherical harmonic multipliers of \(\Lambda\), whose real parts tend to \(-\infty\). If the \(H^1\) norms were unbounded, normalized fields would have weakly convergent subsequences with strongly convergent volume and outer-trace \(L^2\) norms. Strong test-function recovery gives the homogeneous limiting exterior Dirichlet equation, whose solution is zero by radiation and uniqueness. The energy estimate now contradicts the unit normalization. Boundedness and the same test-function limit give weak \(H^1\) and strong \(L^2\) convergence of the actual solutions to the unique two-solid solution. Interior elliptic estimates on a fixed fluid neighborhood of the observation ball give the \(C^1\) convergence asserted above. Consequently at a sufficiently small positive neck radius the one-body current has the same strict negative sign.

For a sequence of localized additions in balls shrinking to the prescribed boundary point, the additional material is contained in that shrinking ball. The preceding form-space proof applies again with background \(B\) as the limit (each smooth approximant vanishing near \(\overline B\) already vanishes on every sufficiently small addition). Interior estimates near a fixed enclosing sphere give convergence of the far fields, via its exterior Cauchy representation. The observation points carrying the negative currents can approach the given boundary point. When \(B\) is a ball, each fixed smooth modified boundary admits a smooth parametrization \(S^2\to\mathbb R^3\). Finite vector-valued spherical harmonic approximations converge to it in \(C^2\), and eventually are real analytic embeddings by stability of compact smooth embeddings in \(C^1\). Their orientation specifies the bounded solid and the exterior remains connected. A \(C^2\)-small boundary perturbation fixing the observation ball in pullback coordinates perturbs the truncated variational problem continuously in operator norm under a tubular change of variables. The physical outgoing inverse is bounded at the fixed smooth obstacle. Interior estimates keep \(J_D\cdot d<0\) on a smaller observation ball for an analytic approximant. This proves the asserted analytic single-obstacle example.

The shell identity \(\int_\Omega J_D\cdot d=0\) still holds whenever the total field happens to have complete Dirichlet traces on the boundary of a bounded fluid shell \(\Omega\). The theorem shows that such an identity cannot be contradicted by claiming a universal pointwise sign from the prescribed plane and the radiation condition. The original full two-obstacle uniqueness statement remains **OPEN / NOT_LEAN_FORMALIZED**.
