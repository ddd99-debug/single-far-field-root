# A volume test from one fixed physical field and its failure on identifiable obstacles with arbitrarily large trapped volume

Let \(A\) be any bounded connected sound-soft material in \(\mathbb R^3\) with a smooth complete connected wall and connected exterior \(G=\mathbb R^3\setminus\bar A\). Fix \(k>0\) and \(d\in S^2\). Write \(p=e^{ikd\cdot x}\), \(U=p+s\) for its physical total field, and \(J=\operatorname{Im}(\bar U\nabla U)\). All the tests below use this particular incident plane. Knowledge of the reference and its exact column determines \(U\) throughout \(G\) by the exterior problem or by outgoing uniqueness and continuation. The formulas concern exact fields.

## Fixed-reference test

Set \(w=\bar pU\) in \(G\) and extend \(w\) by zero on the material. For each \(\epsilon>0\) define on \(\mathbb R^3\)
\[
 a_\epsilon=\frac{\operatorname{Im}(\bar w\nabla w)}{|w|^2+\epsilon^2},
 \qquad
 z_\epsilon=\frac{2\epsilon^2\,\nabla\Re w\times\nabla\Im w}
                     {(|w|^2+\epsilon^2)^2},
 \qquad
 b_\epsilon(x)=\frac1{4\pi}\int_{\mathbb R^3}
   \frac{z_\epsilon(y)\times(x-y)}{|x-y|^3}\,dy .
\]
The first two quantities vanish inside \(A\). Put
\[
 K_\epsilon=J\cdot(kd+a_\epsilon-b_\epsilon),\qquad
 m_k=2|B_{\pi/k}|=\frac{8\pi^4}{3k^3}.
\]
For every bounded connected component \(V\) of \(\{x\in G:U(x)\ne0\}\),
\[
 \int_V K_\epsilon=0,\qquad
 \lim_{\epsilon\downarrow0}\int_V J\cdot b_\epsilon
       =\int_V\frac{|J|^2}{|U|^2}>0,\qquad |V|\ge m_k.                 \tag{1}
\]
Each \(K_\epsilon\) takes both signs in \(V\) and tends uniformly to \(k^2\) at infinity. These assertions allow zeros of the conormal on the original wall, singular or multiple nodal sheets in the exterior, and arbitrary material genus.

Suppose an admissible \(C\) gives the same complete complex far-field column and has a material point outside \(\bar A\). For every \(\epsilon>0\) and \(0<t<k^2\),
\[
                \int_G (t-K_\epsilon)_+\,dx\ \ge\ t\,m_k.              \tag{2}
\]
The integrand has bounded support relative to \(\bar G\). One strict inequality in the opposite direction excludes every competitor extending beyond \(\bar A\), including an enclosing one. The left side may be restricted to \(G\setminus E_0\) for any independently identified subset \(E_0\) of the unbounded nonzero component. Alternatively, if for one \(\epsilon\) every point of \(\{K_\epsilon<0\}\) belongs to that unbounded component, no protruding competitor exists. A competitor lying wholly inside \(A\) requires a further argument. In particular, one can combine the test with the known exclusion of strictly interior matches for a reference wall that is nonanalytic at some point and the exclusion of distinct nested contact. [Nonanalytic-wall comparison](./two-trapped-states-for-nonanalytic-wall-imitation.md)

### The phase correction and the exact identities

The zero extension of \(w\) is locally Lipschitz. Interior and exterior expressions for \(a_\epsilon\) have the same zero trace on \(\partial A\), so its distributional curl has no wall term. Differentiating in the fluid gives \(\nabla\times a_\epsilon=z_\epsilon\). The compact-source outgoing expansion gives \(w=1+O(r^{-1})\), \(\nabla w=O(r^{-1})\) and \(J=kd+O(r^{-1})\), uniformly in the observation angle. Thus \(z_\epsilon=O((1+r)^{-2})\) for each fixed \(\epsilon\), including a bounded interior part. Its Biot–Savart integral is absolutely convergent, continuous, and \(O((1+r)^{-1})\). For the decay bound split the convolution of \((1+|y|)^{-2}\) and \(|x-y|^{-2}\) into \(|y|<|x|/2\), \(|x-y|<|x|/2\), and the remainder, scaling the last integral.

In distributions \(\nabla\times b_\epsilon=z_\epsilon\). Indeed truncate \(a_\epsilon\) with a smooth cutoff equal to one on \(B_R\) and zero off \(B_{2R}\), with gradient \(O(R^{-1})\). The curls of the compactly supported truncations equal \(z_\epsilon\) on \(B_R\), and are \(O(R^{-2})\) on the outer annulus. Their Biot–Savart fields converge to \(b_\epsilon\) on compacts with error \(O(R^{-1})\). For each compact truncation the curl identity follows from \(-\Delta(4\pi |x|)^{-1}=\delta_0\), or the Fourier transform and the divergence-free identity for a curl. Passing to the limit proves the claim. The construction also gives \(\operatorname{div}b_\epsilon=0\), and hence \(-\Delta b_\epsilon=\nabla\times z_\epsilon\). The source in this last equation is real analytic on \(G\). Interior analytic elliptic regularity gives real analyticity of \(b_\epsilon\) and of \(K_\epsilon\) on all of \(G\), through the zeros of \(U\).

The continuous field \(kd+a_\epsilon-b_\epsilon\) is a gradient on \(\mathbb R^3\). This follows from its vanishing distributional curl on a simply connected space, equivalently by mollification and locally uniform passage to the limit in path integrals. Write it as \(\nabla\Phi_\epsilon\), with \(\Phi_\epsilon\) locally \(C^1\). In the physical exterior \(\operatorname{div}J=0\). The boundary of \(V\) consists of zeros of the continuous physical field, allowing points of \(\partial A\). If \(\chi_\delta(|U|)\) equals zero at amplitudes at most \(\delta\) and one at amplitudes at least \(2\delta\), integrating \(\operatorname{div}J=0\) against \(\chi_\delta(|U|)\Phi_\epsilon\) in \(V\) gives \(\int_V J\cdot\nabla\Phi_\epsilon=0\) as \(\delta\downarrow0\). The test is compactly supported in \(V\). The cutoff error has magnitude bounded by a constant times the measure of \(\{x\in V:\delta<|U|<2\delta\}\), since \(|J|\le |U||\nabla U|\) and \(\nabla U\) is bounded on \(\bar V\) from the fluid side. This proof does not use regularity of \(\partial V\).

The pointwise formula in \(G\) is
\[
 J\cdot(kd+a_\epsilon)
       =\frac{|J|^2+\epsilon^2 k d\cdot J}{|U|^2+\epsilon^2}.
\]
It is bounded on \(V\), uniformly for \(0<\epsilon\le1\), by \(|\nabla U|^2+k|J|\). Dominated convergence gives the limit in (1). Its right side is strictly positive because \(J\) is real analytic on connected \(G\), and tends uniformly to \(kd\). Likewise \(K_\epsilon\to k^2\) at infinity. The identity theorem and \(\int_V K_\epsilon=0\) force both signs in each \(V\).

### Why (2) excludes a protruding exact match

The two real quadratures of \(U\) give independent Dirichlet eigenfunctions of \(V\) with eigenvalue \(k^2\). Their membership in \(H^1_0(V)\) follows by multiplying each by \(\chi_\delta(|U|)\). The derivative of the cutoff times the quadrature is bounded on the shrinking layer, and the gradients converge in \(L^2(V)\). A real linear relation on \(V\) would extend throughout \(G\) and contradict the varying asymptotic phase of the unit plane at infinity. On connected bounded \(V\) the first Dirichlet eigenvalue is simple. Each nonzero real quadrature therefore changes sign, and testing with its two sign parts gives Rayleigh quotient \(k^2\) on each of their disjoint open supports \(\{u>0\}\) and \(\{u<0\}\) in \(V\). The sign parts belong to their respective Dirichlet spaces by truncating at strictly positive amplitude. Faber–Krahn gives volume at least \(|B_{\pi/k}|\) on each support.

Let \(E\) be the unbounded common exterior. Rellich identifies \(U\) and the physical field of \(C\) on \(E\). On the boundary of \(E\) relative to \(G\), their limit is zero because this boundary is contained in \(\partial C\). Choose \(x\in C\setminus\bar A\) with \(U(x)\ne0\); there is such a point by analyticity. Its nonzero component cannot reach \(E\) and is bounded. The same component avoids every \(E_0\) in the statement. For this \(V\),
\[
 t|V|=\int_V(t-K_\epsilon)\le\int_{G\setminus E_0}(t-K_\epsilon)_+ .
\]
This proves (2) for outer and crossing competitors, including cases with hidden shared fluid.

## No universal bound on physically trapped volume

For every \(k>0,d\in S^2\), and every \(M>0\), there is one admissible real-analytic ball-type body of revolution \(A\) whose true axial experiment \(k,d\) has finitely many disjoint smooth invariant solid tori of total volume greater than \(M\). Every torus is contained in the true exterior. Its boundary is tangent to \(J\) and has nonzero total field. The same \(A\) may be chosen to be identifiable against every smooth admissible competitor, at every individual positive frequency and direction. In particular, for this fixed \(A,k,d\), every \(C^1\) scalar \(\Phi\) on the exterior and every \(t>0\) satisfy
\[
          \int_G (t-J\cdot\nabla\Phi)_+\,dx > Mt .                     \tag{3}
\]
An infinite left side is allowed for a general \(\Phi\). This lower bound holds simultaneously for every phase correction, even one chosen after viewing the full field. It exhibits a physical obstruction to deducing an unconditional sign or small whole-exterior deficit from one unit incoming plane. The punctured tori can all lie in the unbounded nonzero component.

**Persistence of a fixed positive volume.** Rotate so \(d=e_3\). Take the ball-type body of revolution with a transverse meridional zero of its actual axial field at the prescribed \(k\), supplied by the single-window construction. In a positive-radius meridian disk about the zero, the stream function defined by \(\psi_\rho=\rho J_z,\ \psi_z=-\rho J_\rho\) has definite Hessian at its critical point. Shrinking the disk, and replacing \(\psi\) by \(-\psi\) if needed, makes the function strictly convex there. Choose two concentric smaller disks and a level strictly above the maximum of \(\psi\) on the inner disk and below the minimum on the boundary of the outer disk. Such a choice follows by first fixing the outer disk, then shrinking the inner one. Normalize the stream function at the disk center. The level continues to bound a smooth strictly convex sublevel disk under sufficiently small \(C^2\) perturbations of the physical field in the meridian that preserve axial symmetry. The perturbed sublevel contains the inner disk, so its rotation encloses a fixed volume \(c>0\). Its boundary avoids field zeros because its stream gradient is nonzero. For sufficiently small perturbations, the simple zero persists uniquely in the disk, by the inverse function theorem and the positive lower bound of \(|U|\) off its neighborhood. The core and periodic stream curves follow from strict convexity. Multiplication of \(U\) by a unit complex constant preserves the construction. [Single-window physical experiment](./2026-12-02-three-physical-phase-current-tori-one-polar-window.md) and [independent verification](./single-aperture-three-physical-vortices-genus-zero-review-02/verification.json)

**Many cavities with one incident wave.** With this fixed \(c\), first choose \(N\) with \(Nc>M\). Place \(N\) translated copies of the reference on the same axis at spacing \(L\). In coordinates centered at copy \(j\), the incident plane differs by a unit constant. The physical exterior solution for the union, on the meridional target disk of each copy, approaches its translated single-body solution in \(C^2\) as \(L\to\infty\) for this fixed \(N\). To see this, use the invertible outgoing combined single- and double-layer Dirichlet integral equation on each separate smooth wall with coupling \(-i\eta\), \(\eta>0\). Off-diagonal kernels and any fixed finite number of their local derivatives are \(O(L^{-1})\) between distinct copies, since \(k\) is fixed and all the copy diameters are fixed. The simultaneous operator is an \(O_N(L^{-1})\) perturbation of the invertible diagonal system on the product of continuous boundary spaces. A Neumann series gives convergence of the densities after including the actual incident phases. Evaluating at positive wall distance on the fixed disks gives convergence of the fields and their derivatives. Choose \(L\) so the strict inequalities giving the \(N\) volume bounds have a common margin.

Join consecutive copies by thin circular tubes along the symmetry axis, smoothing the attachments while preserving axial symmetry. A ball-type body of revolution in this construction has a meridian boundary arc with two transverse smooth pole caps on the axis, and its material meets the axis in the interval between these caps. Join successive polar caps across their intervening axial gaps. A finite tree of such connections produces a single smooth ball-type body with connected exterior. More explicitly one may round outward in vanishing neighborhoods of the tube and cap joins so that the solid contains the original copies and all added points approach the adjoining closed axial segments. The target disks stay a positive distance from these segments.

For fixed \(N,L\), the physical fields of the joined bodies converge in \(C^2\) on all the target disks to the field of the unjoined union as tube radius goes to zero. In a fixed enclosing ball impose the exact outgoing boundary operator. The Dirichlet spaces, zero extended into each solid, converge in the sense of Mosco to the space for the unjoined union. Weak limits vanish in the original smooth solids because these solids are contained at every stage. For recovery it is enough to approximate smooth tests already vanishing near the original solids. A finite union of bounded axial segments has zero three-dimensional \(H^1\)-capacity, by logarithmic radial cutoffs and small endpoint balls. The tests can thus first be made zero in a neighborhood of these finite segments, then used unchanged for all sufficiently thin joins. The fixed outer variational form has a Gårding bound. An unbounded sequence of physical norms, normalized to one, would have a weak \(H^1\) and strong \(L^2\) subsequence solving the homogeneous limiting exterior problem by the recovery argument. Outgoing uniqueness gives zero, contradicting the norm bound by Gårding's inequality. This also yields convergence in \(L^2\) for the actual solutions and interior \(C^2\) convergence on the disks. Choose the joins thin enough to preserve the margins. This argument is at a single prescribed frequency with possibly very long but fixed joins.

The \(N\) target inequalities remain open under small smooth axisymmetric shape variations by the same outgoing inverse on a fixed domain and interior estimates away from the wall. The density theorem for axis-touching spherical-type analytic profiles supplies a single identifiable analytic body in this neighborhood. It can simultaneously be chosen from the set whose meridional physical zero set has no arcs for every axial experiment. In that case the positive-radius meridian zeros are locally discrete. Their rotated circles together with the axis cannot separate the connected exterior into different nonzero components, as in the physical wall-access proof. [Analytic profile theorem](./axis-touching-analytic-profiles-interior-sector-controls-all-single-planes-v2.md), [independent verification](./axis-touching-analytic-profiles-all-single-planes-review-02/verification.json), and [nonzero-component argument](./2026-12-02-periodic-phase-flow-and-complete-wall-access.md)

Finally, for each smooth solid torus \(T_j\), \(\operatorname{div}J=0\) and \(J\cdot\nu=0\) on \(\partial T_j\) imply \(\int_{T_j}J\cdot\nabla\Phi=0\). Integrating the positive part over their union proves (3). Choosing \(M>m_k\) defeats the unlocalized test (2) even on these universally identifiable single bodies. Equations (1) and (2) and the construction constitute an author proof. The two linked input theorems have independent native verdicts. The general fixed-wall conjecture remains open.
