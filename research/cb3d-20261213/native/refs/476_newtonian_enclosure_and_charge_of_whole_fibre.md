# A Newtonian enclosure and a charge bound for the whole one-plane fibre

## Statement

Fix \(k>0,d\in S^2\), the unit plane \(p=e^{ikd\cdot x}\), and the complete complex far field \(F\) in the convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). All admissible realizers have the original smooth connected three-dimensional CB material, one-sided compact connected wall, connected own exterior and unrestricted topology.

Consider a purely data-side representation
\[
 F(\theta)=\int e^{-ik\theta\cdot y}\,d\mu(y)
\]
with an arbitrary finite complex compactly supported Borel measure. Let \(\lambda\) be any nonnegative finite compactly supported measure dominating \(|\mu|\) and satisfying \(P_\lambda\ge1\) pointwise on \(\operatorname{supp}\mu\), where \(P_\lambda(x)=\int(4\pi|x-y|)^{-1}d\lambda(y)\). Infinite potential values are permitted. For every finite family of original realizers of \(F\), the set \(K\) obtained by filling all bounded complementary components of the union of their closed materials and \(\operatorname{supp}\mu\) satisfies
\[
 K\subset\{P_\lambda\ge1\},\qquad
 \operatorname{cap}_N K\le\lambda(\mathbb R^3),\qquad
 |K|\le{\lambda(\mathbb R^3)^3\over48\pi^2}.                         \tag{1}
\]
A feasible \(\lambda\) is \(|\mu|\) plus the Newtonian equilibrium measure of any smooth compact solid containing the support in its interior. For the actual physical representation on the complete wall of any one realizer \(A\), \(\mu=-\partial_{\nu_A}U_A\,dS\), one may use \(\lambda=|\mu|\) without supplementation.

Let \(T(F)\) be the infimum of the masses of all such certificates. If \(m\ge2\) distinct realizers exist, then
\[
              T(F)\ \ge\ \left(48\pi^2\min_{1\le j\le m}|A_j|
                       +{128\pi^6\over k^3}(m-1)\right)^{1/3}.
                                                                    \tag{2}
\]
In particular \(kT(F)\le 4\pi^2\,2^{1/3}\) implies at most one original realizer, without diameter or location hypotheses for any realizer or the trial sources. The same conclusion holds if the total variation of a given realizer's complete physical conormal satisfies \(k\int_{\partial A}|\partial_\nu U_A|\,dS\le4\pi^2 2^{1/3}\). Statement (1) additionally yields geometric exclusion even when this scalar sufficient test fails. No smallness of an ordinary norm of the angular far field is assumed.

## Proof

Put \(L=\operatorname{supp}\mu\), let \(E\) be the unbounded component of the complement of \(L\cup\bigcup_j\bar A_j\), and take \(K=\mathbb R^3\setminus E\). The outgoing potential \(s_\mu=\int e^{ik|x-y|}/(4\pi|x-y|)\,d\mu(y)\) on \(\mathbb R^3\setminus L\) has exactly the prescribed far field. Rellich and unique continuation give \(s_\mu=s_{A_j}\) on \(E\) for every \(j\). Every point of \(\partial E\) outside \(L\) is on the boundary of at least one realizer, because the complement of the original finite closed union is open and locally connected. There \(s_\mu\) is continuous and the original zero trace, approached from \(E\), gives \(|s_\mu|=|p|=1\). Thus \(P_\lambda\ge|s_\mu|=1\) at these points; at points in \(L\) this is the certificate requirement. The Newtonian potential is lower semicontinuous and superharmonic everywhere (possibly \(+\infty\)). The minimum principle on every component of the bounded open \(\operatorname{int}K\), using the lower semicontinuity at the boundary, gives \(P_\lambda\ge1\) there. All other points of \(K\) are on \(\partial E\). For the physical surface charge the single layer is continuous at the smooth wall and equals the physical scattered trace \(-p\); hence all points of its support meet the test with \(\lambda=|\mu|\). The sign of the charge uses solid-to-fluid normal and the outgoing fundamental solution for \(-\Delta-k^2\).

With the normalization in the statement, the equilibrium measure \(e_K\) of a compact set has mass \(\operatorname{cap}_N K\), and potential at most one everywhere. If \(K\) is polar the capacitance inequality is immediate. Otherwise Tonelli's theorem gives
\[
 \operatorname{cap}_N K\le\int P_\lambda\,de_K
    =\int P_{e_K}\,d\lambda\le\lambda(\mathbb R^3).
\]
The isocapacitary inequality gives \(|K|\le(\operatorname{cap}_N K)^3/(48\pi^2)\): a ball of radius \(r\) has capacity \(4\pi r\), and spherical decreasing rearrangement reduces Dirichlet energy in the capacitary variational problem at given volume. Equilibrium potential is one on and in a smooth solid; adding its equilibrium measure to the variation gives the claimed general construction. Equations (1) apply to every finite family separately, allowing candidate positions and the size and location of \(L\) to vary freely.

For clarity we reproduce the geometric-volume input and specify its external contact dependency. For two distinct original equal-data bodies the exposed-contact theorem rules out a common exposed contact with equal outward normals. Its full proof, including the boundary finite-order lemma, the tangent second sheet, and propagation, is preserved in C033, archived at [verified C033](https://github.com/ddd99-debug/single-far-field-root/blob/b745d6a2764287594f39b27269f88a81f9a5359c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md). Apply this only to physical pairs at the specified experiment.

For almost every unit direction \(n\), each finite-family support function \(h_j(n)=\max_{\bar A_j}x\cdot n\) is differentiable and picks a unique point. If \(h_i=h_j\) on a set of positive spherical measure, then at a common differentiability and density point the differentials agree (a Lipschitz function has zero differential almost everywhere on a level set). The support points \(h_j n+\nabla_S h_j\) then coincide, with same normal \(n\) and with an exposed outer ray. The theorem excludes this. Choose \(n\) giving distinct support heights for the family and order them increasingly. Let \(E_j\) be the unbounded complement component of the first \(j\) closed materials, without including \(L\). These are decreasing. The field of the first body \(U_1\) agrees with the respective fields on \(E_j\), and vanishes on \(\partial E_j\): each such boundary point belongs to a wall of the first \(j\), and the physical field on that wall is continuous from the fluid. For \(j\ge2\), the new body contains an open cap above every previous support height; this cap lies in \(E_{j-1}\) and outside \(\bar E_j\). A nonempty connected component \(W_j\) of \(E_{j-1}\setminus\bar E_j\) meeting it is bounded; the \(W_j\)'s are disjoint, outside \(\bar A_1\), and contained in \(K\), since \(E\subset E_j\). Both real quadratures of \(U_1\) vanish on \(\partial W_j\) and lie in \(H^1_0(W_j)\). Indeed any boundary point is on \(\partial E_j\) or on \(\partial E_{j-1}\), the continuous zero extends from the fluid up to the first original wall, and signed level truncations have compact support in \(W_j\) and converge in \(H^1\). The two real quadratures solve the Dirichlet Helmholtz equation there and are linearly independent, by continuation to the connected own exterior and the unit plane at infinity. The ground Dirichlet eigenfunction on bounded connected \(W_j\) is simple. There is a sign-changing real eigenfunction of eigenvalue \(k^2\) (indeed both are orthogonal to the positive ground state). Its positive and negative parts have Rayleigh quotient \(k^2\); each nonempty sign set therefore has volume at least \(4\pi^4/(3k^3)\) by Faber-Krahn applied to its test function. This remains valid for irregular open sign sets by truncation. It follows that
\[
 |K|\ge|A_1|+\sum_{j=2}^m |W_j|
       \ge\min_j|A_j|+(m-1){8\pi^4\over3k^3}.
\]
Together with (1) and the infimum over representations, this is (2). The positive material volume gives the non-strict singleton threshold as stated. For \(m=2\) the estimate and singleton conclusion can be obtained without any contact theorem by choosing the labels so that \(A_2\setminus\bar A_1\ne\varnothing\) and using the component of \(G_{A_1}\setminus\bar E_2\) containing one of these points.
