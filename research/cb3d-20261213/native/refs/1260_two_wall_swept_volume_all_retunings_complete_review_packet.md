# A swept-volume lower bound for independent unknown local changes on both complete walls

## Statement

Let \(A\ne B\) be fixed original sound-soft CB solids in three dimensions. Each material, complete smooth one-sided wall and own exterior is connected, with arbitrary topology. Fix a compact interval \(I\Subset(0,\infty)\), any nonempty open receiver aperture \(P\subset S^2\), and \(0<\alpha<1\). Each measured far field uses \(p=e^{i\kappa d\cdot x}\) with coefficient one and the \(e^{i\kappa r}/(4\pi r)\) convention.

Assign each of finitely many nonempty prescribed open wall patches to either true body \(A\) or true body \(B\). There is no bound on their number \(p\ge1\). Patches may be buried, may be on hidden common-fluid boundaries and may be on different walls near an intersection. There is a dense open set of choices of one center in each assigned patch with the following property. About these centers one can take small open wall disks \(V_j\) in their assigned patches, disjoint among disks on each individual body. There are finitely many ordinary receivers \(\theta_a\in P\) and \(c,\eta>0\) such that the following holds.

Independently on each disk, choose *any* real smooth normal-graph displacement \(h_j\) supported there, of constant weak sign on its own disk. The sign can differ between disks and either sign can be chosen for every experiment. The profiles can be zero, arbitrarily concentrated or of different orders of magnitude. Let \(A',B'\) be the resulting normal graphs over the two complete walls, and require that the sum of the \(C^{2,\alpha}\) norms of the displacements is less than \(\eta\). Then
\[
 \inf_{\kappa\in I,\ d\in S^2}\ 
 \max_a |F_{B'}(\theta_a;\kappa,d)-F_{A'}(\theta_a;\kappa,d)|
      \ \ge\ c\left(|A'\mathbin{\triangle} A|+|B'\mathbin{\triangle} B|\right).     \tag{1}
\]
Volume is Lebesgue measure. The receivers and lower constant do not depend on the profiles. Each almost-best frequency and direction can be reselected after the modifications. If \((\kappa_*,d_*)\) is any actual base match, at this unchanged incidence the full angular difference also satisfies the upper bound \(C(|A'\triangle A|+|B'\triangle B|)\), so the swept-volume order is sharp at that match. All four solids are legal in their own right. The result concerns prescribed localized changes of two candidate geometries; the undeformed CB uniqueness problem is open.

## Proof

**Baseline rows.** The attached comparison-chamber proof gives a finite list of base matching inputs in \(I\times S^2\) for the distinct pair \(A,B\). A fixed nonempty comparison component has compact Dirichlet resolvent, and restrictions of the true totals of distinct matching pure planes at one frequency are independent in its eigenspace. This argument includes arbitrary hidden common fluid. If the list is empty, compactness and continuity already give a uniform positive lower bound on finitely many receiver samples in the aperture for all sufficiently small deformations. The asserted volume bound follows at once in that case.

At a matching input \(b\), use real frequency and angular coordinates \(y\) near \(b\), and their complexification, with \(y=0\) at \(b\). Write \(D^0_\theta(y)=F_B(\theta;y)-F_A(\theta;y)\). In the local holomorphic ring finitely many ordinary aperture rows \(D^0_{\eta_a}\) minimally generate the ideal of all the rows. Hence for each \(\theta\in P\) there are holomorphic germs such that
\[
 D^0_\theta(y)=\sum_a c_{\theta a}(y)D^0_{\eta_a}(y).
\]
Use the coordinate representation for the chosen generators themselves. The values \(c_{\theta a}(0)\) are uniquely determined by reduction modulo the maximal ideal times the observation ideal. Define on functions \(f:P\to\mathbb C\)
\[
  (\mathcal R_b f)(\theta)=f(\theta)-\sum_a c_{\theta a}(0)f(\eta_a).
\]
Its kernel is finite-dimensional. Only finitely many of the coefficient germs will ultimately be used, so they have a common neighborhood after the receiver choices. Analyticity in \(y\), all the original chamber facts, and the finite-generator argument are established in the appended proofs.

**The actual profile kernels.** For a single body \(C\), denote by \(q_{C,\kappa,d}\) its material-outward fluid-side conormal for the true unit plane. At a fixed shape the far-field derivative under a real normal wall velocity \(h\) is
\[
  \int_{\Gamma_C} h(x) K_C(\theta,x;\kappa,d)\,dS_x,\qquad
  K_C(\theta,x;\kappa,d)=-q_{C,\kappa,d}(x)\,q_{C,\kappa,-\theta}(x).             \tag{2}
\]
To obtain the formula, differentiate the true Dirichlet trace: the outgoing Eulerian derivative has boundary value \(-h q_{C,\kappa,d}\). The far field of the outgoing solution with any smooth boundary value \(g\) is \(\int_{\Gamma_C}g\,q_{C,\kappa,-\theta}\,dS\), by Green's second identity with the total for incidence \(-\theta\) (equivalently the outgoing Dirichlet Green representation and its far-field coefficient). In the normalization here the free outgoing kernel is \(e^{i\kappa r}/(4\pi r)\), giving exactly (2). The appearances of \(-\theta\) inside a derivative formula are auxiliary forward solutions, not measured additional illuminations.

The map \(h\mapsto\int h K_C\) on complex smooth velocities supported in *any* nonempty open portion of \(\Gamma_C\) is injective on restriction to \(P\). A zero observable field there extends as zero to the full observation sphere. Its outgoing solution then vanishes in the full own exterior, giving \(h q_{C,\kappa,d}=0\) on its wall. The conormal is nonzero on a dense subset by Cauchy uniqueness for the total and its nontrivial incident asymptotics. Thus \(h=0\).

Consequently for either label \(C\) the functions \(K_C(\cdot,x;b)\), as \(x\) traverses any nonempty subpatch, span an infinite-dimensional space even after applying \(\mathcal R_b\). If their original span were finite modulo the kernel, it would be contained in a finite-dimensional space of functions on \(P\). Integrating against any smooth \(h\) in the subpatch would keep it in this space: choose finitely many point evaluations determining coefficients in a basis, which makes the coefficients continuous in \(x\). This contradicts the preceding injection. This argument avoids point-source boundary distributions.

**Centers working at every base match.** Include the label sign \(+\) for \(B\) and \(-\) for \(A\) in \(K_C\). Pick the centers \(x_1,\ldots,x_p\) successively so that for every base match \(b\) the \(p\) residual functions \(\mathcal R_b K_{C_j}(\cdot,x_j;b)\) are independent over \(\mathbb C\). At each choice and each \(b\), the current span is finite and no nonempty subpatch can have all its kernels in that span. Avoidance is open because, together with a basis of the current span, any additional independent function is recognized by a nonzero determinant of finitely many evaluations; these are continuous in the wall point. The finite list of base matches allows all avoidances at once. Centers on one body can be taken distinct even if their assigned patches overlap. The construction works in every prescribed smaller product of patches, and determinants also give openness in all coordinates. This proves the asserted dense open choice.

For each \(b\), select \(p\) ordinary receiver evaluations that distinguish the residual columns at the chosen centers and invert that constant \(p\times p\) matrix. For \(y\) near zero replace \(c_{\theta a}(0)\) in these finitely many rows by \(c_{\theta a}(y)\). The resulting linear map \(L_b(y)\) from the finite vector of actual samples (including \(\eta_a\)) to \(\mathbb C^p\) is bounded near the base and satisfies
\[
   L_b(y)D^0(y)=0,\qquad
   L_b(0) K_{C_j}(\cdot,x_j;b)=e_j
\]
with label signs included. Only the unperturbed difference and individual true shape-derivative kernels have been used to select this map.

**Uniformly integrating the wall variation.** Interpolate each true normal graph by \(x_s=x+s h(x)\nu_C(x)\), \(0\le s\le1\), using on each body \(h=\sum_{C_j=C}h_j\). Its normal velocity at \(x_s\) is \(h(x)\nu_C(x)\cdot\nu_{C_s}(x_s)\). Pulling its surface integral (2) back to the base wall multiplies by the real Jacobian \(J_s(x)\). Thus the actual change in the difference equals exactly the sum over \(j\) of
\[
      \int_0^1\int_{V_j} h_j(x)\,\widetilde K_{j,s,h}(\cdot,x;y)\,dS_x\,ds ,
\]
where \(\widetilde K\) is the signed kernel for \(C_s\) evaluated at \(x_s\), times \(J_s(x)\nu_C(x)\cdot\nu_{C_s}(x_s)\). This formula needs no common moving region for the two true bodies.

The pulled-back conormals are continuous in \(C^0\) in the graph's \(C^{2,\alpha}\) topology and in \(\kappa,d\), locally uniformly for the background inputs used here. For example the local exterior solution and its normal derivative depend real analytically in the smooth Hölder shape chart; see [Dalla Riva, Luzzini and Musolino, Theorem 4.3](https://arxiv.org/abs/2110.05393). The graph Jacobian and normal factor tend uniformly to one. Therefore, by shrinking the disks, the allowed norm \(\eta\), and the neighborhood of each matching parameter, we can ensure simultaneously for all admissible profiles and \(s\in[0,1]\) that
\[
   \big\|L_b(y)\widetilde K_{j,s,h}(\cdot,x;y)-e_j\big\|_{\ell^1}
           <1/2\qquad (x\in V_j).
\]
There are only finitely many \(b\)'s and receiver samples involved. This uses continuity at the fixed base shapes; a compact set of profile shapes is not needed.

Let \(m_j=\int_{V_j}h_j\,dS\). The sign condition gives \(\sum|m_j|=\sum\int |h_j|\,dS\). Since \(L_b(y)\) cancels the entire unperturbed difference exactly, integration gives
\[
 \|L_b(y)(F_{B'}-F_{A'})(y)-(m_1,\ldots,m_p)\|_{\ell^1}
                        \le\tfrac12\sum_j |m_j|.
\]
This proves the desired lower bound on actual receiver samples near each base match, uniformly in the profiles and signs. Away from those neighborhoods the base inputs form a compact set without a collision. Finitely many actual receivers detect the positive gap there, uniformly also after sufficiently small deformations by continuity. The sum of the absolute masses is bounded when the allowed shape norm is bounded, yielding (1) throughout the band.

For small graph norms the normal tubular coordinate Jacobian stays between two strictly positive constants. Integrating it from zero to each normal displacement shows that \(|A'\triangle A|+|B'\triangle B|\) is comparable from both sides to \(\sum|m_j|\). For the upper bound at an undeformed matching input use the same exact graph interpolation and (2) without the residual map. Compactness of the full observation sphere and continuity of the conormal family bound the kernel uniformly for every receiver, proving the full-pattern upper estimate. This completes the proof.

## Consequence for the search for an exact pair

Localized inward and outward modifications of both shapes, including hidden ones, cannot hide their total swept volume by changing their shapes' individual bump profiles or by retuning the real physical input in the band, when their centers meet the stated generic condition and their graph norms are small. This is stronger than a family-dependent estimate for finitely many fixed shape profiles. It does not treat unrestricted global shape changes or regions where the normal displacement changes sign arbitrarily often within each disk.



# Appendix. Baseline observations, one-body derivatives on hidden patches, and the complete geometric chain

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



# Appendix A. Original fixed-body frequency and angular ideal

# Proposition 65. The frequency difference in the analytic ideal of the measured differences

## statement

Fix two distinct original bodies with a full match at \(k,d\), and any nonempty open observation aperture \(O\). Near this match vary both the frequency \(k+s\) and the pure incident direction \(a(w)\), with two analytic coordinates \(w\) centered at \(d\). Let \(D(s,w,\theta)\) be the full FF4 difference and \(I_k\) its fixed-frequency angular coincidence ideal in \(w\). In the joint local ring of holomorphic germs the ideal generated by the actual observations in \(O\) is
\[
                         (s,\ I_k).
\]
If the local angular algebra has length \(\ell\), there are finitely many observation angles \(\theta_j\in O\) and a constant \(c>0\) such that
\[
      \max_j |D(s,w,\theta_j)|\ge c\bigl(|s|+|w|^\ell\bigr)
\]
for all sufficiently small \(s,w\).

More generally, for any finite-dimensional holomorphic parameter \(y\), let \(\kappa(y)\) be the frequency with \(\kappa(0)=k\), and let \(H_y\) be any holomorphically varying entire incident at that frequency, with nonzero \(H_0\) giving a match. There are finitely many fixed angles in \(O\) and holomorphic scalar germs \(b_j\) such that
\[
                 \kappa(y)-k=\sum_j b_j(y)D(y,\theta_j).
\]
This last formula also holds for analytic motions of both true walls supported away from a neighborhood of the closure of one fixed bounded comparison component \(Q\). Source variations outside \(\overline Q\) can be included when the exterior forcing is the same in both experiments throughout the common fluid at the base in Eulerian jets and the base total is nonzero in \(Q\).

## proof

Use a true component \(Q\) of either own fluid minus the closure of the unbounded common fluid \(E\). The analytic dependence near a positive real frequency follows by inversion of the outgoing boundary problem on a fixed housing with the sphere radiation map, which is holomorphic near that frequency and invertible for the real exterior Dirichlet problem. For analytic motions take Eulerian derivatives on each compact subset of the base fluids. Local changes of variables near the moving walls yield the parameter regularity of the boundary value problem. The normalizations do not change the outgoing condition for the difference.

Let \(\mathfrak m\) be the maximal ideal of holomorphic germs in \(y\) and \(I=(D(y,\theta):\theta\in O)\). Take a linear functional \(\Lambda\) on the jets through degree \(r\) annihilating \(I+\mathfrak m^{r+1}\). Multiplication by any scalar germ preserves this annihilator. For every such multiplier \(a\), \(\Lambda(aD)\) vanishes on \(O\) and hence on the whole observation sphere by real analyticity. On a sphere of any sufficiently large radius \(R\), each spherical harmonic coefficient of the outgoing physical difference is its FF4 coefficient times an analytic scalar proportional to \(\kappa h_l^{(1)}(\kappa R)\). This proves equality of the two differentiated totals outside the housing for every such functional. Set \(\rho=\kappa^2-k^2\). Throughout the base common exterior the jet difference satisfies the hierarchy given by
\[
      (\Delta+k^2)\Lambda U_j=-(\rho\Lambda)U_j
\]
for source-free incidence, with common forcing canceled in the difference otherwise. Since \(\rho^{r+1}\Lambda=0\), descending homogeneous unique continuation proves equality on all of \(E\).

On \(Q\) the same hierarchy is homogeneous in the sense displayed. Every member has variational zero Dirichlet trace on \(\partial Q\), using the own wall and equality from \(E\) at the other exposed wall. The signed truncations of the real and imaginary parts justify this on rough \(Q\). When other wall parts move, the faces that supply this trace stay fixed by hypothesis. The cyclic span of \(u_t=(\rho^t\Lambda)U_j|_Q\) is therefore a finite-dimensional invariant subspace of the Dirichlet Laplacian on \(Q\), and its real shift by \(k^2\) acts nilpotently there. A selfadjoint operator has no nonzero vector in both its range and its kernel. Applied at the last nonzero member of a putative chain, this gives \(u_1=0\). Choose \(x_0\in Q\) with \(U_j(0,x_0)\ne0\), which exists for the original wave by continuation in its own fluid. Apply the conclusion to \(\Lambda/U_j(y,x_0)\), then evaluate at \(x_0\). This proves \(\Lambda(\rho)=0\). Duality in each finite jet space gives \(\rho\in I+\mathfrak m^{r+1}\) for every \(r\).

The holomorphic germ ring at a point of \(\mathbb C^n\) is Noetherian, meaning that every ideal is finitely generated. This is Jiří Lebl, *Tasty Bits of Several Complex Variables*, paper_id Lebl-SCV, theorem_id 6.4.1. Its proof uses Weierstrass division in one coordinate and induction over the remaining coordinates. For a Noetherian local ring \(R\), proper ideal \(\mathfrak a\) and finite \(R\)-module \(M\), \(\bigcap_n\mathfrak a^n M=0\), by the Artin–Rees and Nakayama lemmas. This is the Stacks Project, paper_id Stacks-Project, theorem_id 10.51.4, tag 00IP. Here \(M=R/I\) is cyclic and \(\mathfrak a=\mathfrak m\). Thus \(\rho\in I\), and \(\kappa+k\) is a unit. Membership gives the finite analytic combination asserted. [Lebl, Theorem 6.4.1](https://jirilebl.github.io/scv/scv.pdf) [Stacks Project, Lemma 10.51.4](https://stacks.math.columbia.edu/tag/00IP)

For the pure-plane variables, \(D(s,w,\theta)-D(0,w,\theta)\) is divisible by \(s\), now known to belong to the ideal. This gives the claimed equality of ideals. At fixed frequency the dual finite jets of the angular coincidence algebra inject into the Dirichlet eigenspace on \(Q\) by restricting their true matched totals. Distinct angular jet functionals give independent entire waves by injectivity of the Fourier transform on sphere-supported distributions. A zero restriction would give an entire outgoing incident by continuation and hence a zero incident. The truncated quotient dimensions are consequently bounded and stabilize. Nakayama applied to the stabilized maximal-ideal power gives finite local length \(\ell\), with \(\mathfrak m_w^\ell=0\) in that algebra. Each \(w_i^\ell\) and \(s\) thus has an expression through finitely many actual observations with bounded analytic coefficients near the base. Their union gives the lower estimate.



# Appendix B. Original-pair exposed geometry and full proof

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
