# Arbitrarily many local wall changes are detectable on any part of one true wall despite frequency and direction retuning

## Statement

Fix any distinct original smooth three-dimensional CB bodies \(A,B\), a compact interval \(I\Subset(0,\infty)\) and a nonempty open receiver aperture \(P\subset S^2\). The input at each experiment is one prescribed coefficient-one plane \(e^{i\kappa d\cdot x}\), with full complex far-field normalization \(e^{i\kappa r}/(4\pi r)\). There is \(\sigma>0\) depending only on \(A,B,I,P\) such that the following holds on the *whole* wall \(\Gamma_B\). Let \(h_1,\ldots,h_p\) be any finite linearly independent family of real \(C^\infty\) normal velocities whose combined support has wall area less than \(\sigma\). Their number \(p\) has no upper bound. They may be supported entirely in a buried patch, along a hidden contact, or on several disconnected small patches. Set \(B_\tau\) to be the small smooth normal graph with normal displacement \(\sum_i\tau_i h_i\) from \(\Gamma_B\), keeping \(A\) fixed.

There are \(\eta,c>0\) and finitely many ordinary receivers \(\theta_a\in P\) such that
\[
   \inf_{\kappa\in I,\ d\in S^2}\ \max_a
    |F_{B_\tau}(\theta_a;\kappa,d)-F_A(\theta_a;\kappa,d)|
                      \ \ge c\,|\tau|,\qquad |\tau|<\eta .                      \tag{1}
\]
Here \(c,\eta\) and the receivers may depend on the chosen profiles. Real and complex linear independence of real functions are equivalent. For any one base matching input \((\kappa_*,d_*)\), in local holomorphic coordinates the actual measured ideal is precisely
\[
               (\tau_1,\ldots,\tau_p,\kappa-\kappa_*,J_{\rm ang}),               \tag{2}
\]
where \(J_{\rm ang}\) is the original pair's fixed-frequency angular observation ideal. In particular the lower bound near that input also controls \(|\kappa-\kappa_*|\). Near any hypothetical match, the upper bound \(O(|\tau|)\) at the unchanged input holds in every fixed observation \(C^m\) norm.

There is also a formulation without a support restriction. A single finite-dimensional subspace \({\cal B}\subset C^\infty(\Gamma_B;\mathbb C)\) suffices: (1) and (2) hold for any finite family whose complex span has dimension \(p\) and meets \({\cal B}\) only at zero. Its dimension is at most the sum over the finitely many real base collisions of the minimal numbers of generators of their undeformed joint frequency–angle ideals. This is a statement about all sufficiently small members of each chosen deformation family; no uniform lower bound for all normalized smooth profiles is asserted.

## Proof

**Observation rows and a finite nuisance space.** Work first at one base matching input. Denote by \(y\) the finite complexified parameter \((\kappa-\kappa_*,\) two local angular coordinates\()\), centered at zero. Write \(H_\theta(\tau,y)=F_{B_\tau}(\theta;y)-F_A(\theta;y)\) and \(h^0_\theta(y)=H_\theta(0,y)\). Both are holomorphic germs. This follows by analytic inversion in a fixed housing after changing variables for \(B\) alone. The independent forward problem for \(A\) is fixed in shape. There is no need for a common change of variables carrying hidden intersections. Equivalently use the joint shape, wavenumber and boundary-data result for the smooth exterior Dirichlet problem in [Dalla Riva, Luzzini and Musolino](https://arxiv.org/abs/2110.05393).

Let \(J^0\) be the ideal of the undeformed rows \(h^0_\theta\) for \(\theta\in P\) in the holomorphic local ring \({\cal O}_y\). Noetherianity and Nakayama's lemma give ordinary receivers \(\eta_1,\ldots,\eta_g\) in \(P\) whose rows form a minimal generating system. Indeed the original rows span \(J^0/{\mathfrak m}_yJ^0\), so a subset gives a basis there. For each \(\theta\) write the exact germ identity
\[
             h^0_\theta=\sum_{a=1}^g c_{\theta a}(y)h^0_{\eta_a}.
\]
The constants \(c_{\theta a}(0)\) are unique coordinates in that basis; for the selected receivers they form the identity. Regard the \(g\) functions \(\theta\mapsto c_{\theta a}(0)\) simply as complex-valued functions on \(P\), and denote their span by \(N\). No simultaneous analytic choice of the higher germs \(c_{\theta a}(y)\) in \(\theta\) is needed.

**The physical single-wall derivative.** At the chosen real base let \(L:C^\infty(\Gamma_B;\mathbb C)\to\mathbb C^P\) assign to a normal velocity \(h\) the far field of the outgoing solution with Dirichlet boundary datum \(-h\partial_{\nu_B}U_B\). This is the Eulerian derivative for real normal wall motions, extended complex linearly. Indeed differentiating the pulled-back boundary trace of \(U_B\) gives the stated datum, and on every compact exterior subset differentiation of its constant Helmholtz equation and outgoing representation gives the homogeneous outgoing equation for the Eulerian derivative at fixed incidence. The exterior problem has a unique solution. This also gives the derivative for each chosen parameter of \(B_\tau\).

The map \(L\) is injective even after restriction to \(P\). A zero pattern there vanishes on the sphere by real analyticity; Rellich and unique continuation give zero in the connected full own exterior. Hence \(h\partial_{\nu_B}U_B=0\) on the whole wall. That conormal cannot be identically zero on an open patch: with the homogeneous Dirichlet trace, Cauchy uniqueness would force \(U_B=0\) throughout the fluid, contradicting the prescribed incident and outgoing asymptotics. Its nonzero set is dense, and continuity gives \(h=0\). Therefore \(L^{-1}(N)\) is a finite-dimensional complex space of dimension at most \(g\).

**Eliminating all shape coordinates.** Suppose \(W=\operatorname{span}_{\mathbb C}(h_1,\ldots,h_p)\) has dimension \(p\) and \(W\cap L^{-1}(N)=0\). In the full local ring set
\[
 R_\theta(\tau,y)=H_\theta(\tau,y)-\sum_a c_{\theta a}(y)H_{\eta_a}(\tau,y).
\]
It is in the measured ideal and is identically zero at \(\tau=0\) as a germ in \(y\). It thus factors exactly as \(\sum_i\tau_i B_{\theta i}(\tau,y)\), with
\[
 B_{\theta i}(0,0)=(Lh_i)(\theta)-\sum_a c_{\theta a}(0)(Lh_i)(\eta_a).
\]
The \(p\) columns of these values, as functions of \(\theta\in P\), are independent. A vanishing linear combination would put the image under \(L\) of that combination of the \(h_i\) in \(N\), hence make all its coefficients zero. Select \(p\) actual angles in \(P\) giving an invertible \(p\)-row minor. The associated holomorphic matrix is invertible as germs, so its finitely many measurable row combinations express every \(\tau_i\) in the full measured ideal. Each \(H_\theta-h^0_\theta\) is in \((\tau)\). It follows that this ideal is exactly \((\tau,J^0)\). For the original CB experiment \(J^0=(\kappa-\kappa_*,J_{\rm ang})\); the selfadjoint comparison-chamber argument giving this equality is included below in the review packet. This proves (2). The shape-coordinate part of this reasoning uses only finitely many nuisance parameters and the injectivity of the one-wall shape derivative, even at a high-order angular contact. It does not assume that first angular derivatives span the full base ideal.

**Uniformity over retuned physical inputs.** There are only finitely many real base matching inputs in \(I\times S^2\). At any such input choose a fixed nonempty comparison component of either own fluid outside the unbounded common fluid; its geometry depends only on \(A,B\). The true matching total restricts to a nonzero Dirichlet eigenfunction there. This gives finitely many possible frequencies in \(I\). At each one distinct matching real plane directions give linearly independent restricted totals: a linear combination zero on the open component vanishes through the connected own fluid, making a nonzero finite plane sum decay at infinity. The latter is impossible by its mean square on a ray with distinct projected frequencies. The geometric entrance, zero trace and finite-dimensional Dirichlet eigenspace are justified in the appendix, including for hidden joint fluid.

Take \({\cal B}\) to be the sum of the finitely many subspaces \(L^{-1}(N)\) just constructed, each for its own base input. If there are no matches this is the zero space. Every \(W\) as in the statement is transverse to each of them in the explicit sense \(W\cap L^{-1}(N)=0\). At each match, membership of \(\tau_i\) and \(\kappa-\kappa_*\) in the ideal yields bounded-coefficient expressions through a finite list of receivers on a neighborhood. At each nonmatch at least one receiver in \(P\) detects a nonzero difference, persisting on a neighborhood. By a finite subcover of \(I\times S^2\) these yield (1). The upper bound follows from differentiability on the chosen finite-dimensional shape family at any one base match.

Finally, if \({\cal B}\ne0\), finite dimensionality gives a constant \(C<\infty\) with \(\|h\|_{L^\infty(\Gamma_B)}\le C\|h\|_{L^2(\Gamma_B)}\) on \({\cal B}\). For \(h\ne0\) in that space this implies \(|\operatorname{supp}h|\ge C^{-2}\). Any \(W\) supported on a set of smaller area therefore intersects \({\cal B}\) trivially. If \({\cal B}=0\), any positive area threshold is permissible. The argument applies to completely hidden physical wall parts because \(L\) uses the single body's own full exterior and never transfers perturbed fields across a hidden joint-fluid boundary.

## Relation to the original question

The chamber splitting argument on one exposed face yields a construction with up to \(m-1\) chosen profiles by a spectral matrix of order \(m\). The present result allows arbitrarily many independent profiles on any small-area portion of one complete wall, without exposure, using the physical response to deformation and the full undeformed local observation ideal. The strict separation concerns the perturbed body and all retuned inputs; it gives no proof that the undeformed matching pair exists or is impossible.

