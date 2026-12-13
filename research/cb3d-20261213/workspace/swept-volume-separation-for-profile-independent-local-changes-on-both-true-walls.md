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

