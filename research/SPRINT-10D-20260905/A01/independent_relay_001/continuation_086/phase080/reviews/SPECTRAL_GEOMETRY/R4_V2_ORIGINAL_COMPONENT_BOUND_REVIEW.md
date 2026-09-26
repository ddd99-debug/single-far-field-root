# Independent exact-bound review of R4 V2

Terminal verdict: CHECKPOINT.
RH_MODE=RETHLAS_ONLY. SPECTRAL_GEOMETRY_NONAUTHOR, history-aware separate reviewer.
Requested model gpt-6-astra/ultra; effective backend UNVERIFIED.
Original target UNRESOLVED.

## Frozen inputs and finding

Fully read both exact files from phase_080/tasks/R4:

- STATEMENT_V2.md, SHA256 b9cab86162edb26139a7d1ea9a587a660cbd60244ad33126efb8a64d6eb387c3.
- PROOF_V2.md, SHA256 db4e7b98d7edc2addff381602feee5ebf4f4d2916bc7c765bcf2a88c5e3973bb.

No unsupported implication was found in selected A–C. This report independently reconstructs the direct ORIGINAL-component argument and its strengthened 2M_j character bound; it does not inherit the v1 acceptance.

The exact carrying topology source is C085_PROOF.md at SHA256 7b29df9d480b0ab4736fe3cb0275c6b8a517ab0ea8d4c5a18a5d62150c1f027a, Module0a Lemmas1–3. These were read completely in this review batch. V2 also reproduces the necessary topology and rough-defect proof, so no symmetry-preservation claim is imported from recombination. The ordinary smooth-wall regularity, actual scattering uniqueness, outgoing expansion and analytic continuation dependencies retain their stated original-domain scope.

## 1. Original finite filled geometry, without a new pair

A bounded one-sided smooth obstacle has compact smooth boundary, whose connected manifold components form an open cover and hence are finite in number. Its material half-chart belongs to one material component and this assignment is locally constant on each boundary component. Every nonempty bounded material component has a boundary point. Distinct material closures cannot meet, since the connected interior half-chart at a meeting point would meet and join both components. Thus there are finitely many mutually disjoint compact material closures.

For F=closure(D_1) union closure(D_2), the unbounded common exterior contains the exterior of a sufficiently large ball, making K compact. Every bounded common-fluid component H has its complete boundary in F and its connected closure in K meeting F. Each point in K either lies in F or is connected through such a closure to F. Thus each K-component contains at least one complete original material closure. A connected original material closure cannot lie in two components, so there are finitely many K_alpha. They are compact and pairwise positively separated.

This does not assume finitely many bounded H, finitely many crossings, transversality, local connectedness of a rough K boundary, or finite perimeter. All original hidden-fluid components remain present.

If x lies in boundary K_alpha but outside F, its open common-fluid component is bounded and contained in K_alpha, making x an interior point, a contradiction. Therefore boundary K_alpha is in F. Positive separation from other K-components means that arbitrarily close points outside K_alpha near x are outside all K, hence in E. Thus every such boundary point is also in closure E. These are exactly the boundary properties required later.

No recombination, label replacement, background deletion, or geometry perturbation is made. In particular V2 avoids the v1 assembly risk that a one-active selection might destroy the original group action.

## 2. Whole-boundary membership on every original defect

For each matched direction e, actual field equality is obtained on E only. Fix a nonempty Omega_(j,alpha).

At any defect-boundary point on the own physical wall, the actual trace is zero. Any other boundary point is on boundary K_alpha and lies in the true open G_j. Since it is in F but outside the own solid, it lies on the other physical wall: if it were strictly inside that material, it would be interior to K_alpha. Approaching it from E transfers the other field's zero physical trace to U_(j,e), which is smooth through that point in its own true exterior.

The actual zero extension through the OWN smooth wall is Lipschitz on a bounded neighborhood of K. This is only a regularity extension; its normal-wall source is not erased. The vanishing on the entire defect boundary gives the distance bound. Cutoffs in that distance have bounded error gradients supported in shrinking interior boundary layers, whose measure tends to zero since each point of an open set has positive boundary distance. Mollification then proves membership in H_0^1 for the complete rough defect. The true-domain PDE and its conjugate give the weak eigenfunction equation.

No hidden common-fluid fields are identified. An individual Omega_(j,alpha) may itself have multiple or infinitely many open components; none is dropped by the cutoff argument. The eigenspace is the entire weak Dirichlet eigenspace, whose finite dimension follows by H_0^1 zero extension to a cube and compactness. Its complex dimension equals the real dimension of the real eigenspace.

## 3. Direct sum and valid localization

There are finitely many K_alpha, separated by positive distances. Thus int(K) is the disjoint union of int(K_alpha), and Omega_j^tot is the indicated disjoint union of all original defects.

Smooth cutoffs equal to one near K_alpha and zero near the other filled components split any compactly supported smooth approximant in the total open domain. Conversely a compactly supported smooth approximant in one defect extends by zero to a compactly supported smooth function in the total open domain. Passing in H^1 proves the finite direct sum of H_0^1 spaces.

The equation splits as well. A test supported in one defect gives the component equation; a general test decomposes with those cutoffs, giving the converse. Therefore the COMPLETE eigenspace is the direct sum of the complete component eigenspaces. This remains true if an individual defect has internal disconnected parts or rough boundaries.

This is the precise justification for F_(alpha,l). Its zero values on other defects define an eigenspace element. They do not define a globally homogeneous physical field through material, and no new incident field is inferred from that localization.

## 4. Reconstructed exact rank, not inherited

On every nonempty open subset of the original connected G_D, a relation among U_e and conjugate(U_e) extends throughout G_D. The scattered remainder is O(1/r). Spatial means of finite distinct plane exponentials separate every incident coefficient, giving a_e=b_e=0 off I and b_e=-a_(-e) on I.

The residual outgoing and incoming amplitudes separate along the two exact radial subsequences used in the proof. Rellich kills the outgoing combination and the conjugate of the incoming combination. The complete boundary condition gives P_a=0 on EVERY original physical wall.

Conversely, a whole-wall-zero P_a has zero actual scattered field. Its conjugate polynomial, supported on the same antipodally symmetric I, also has zero actual scattered field. Conjugating the second zero combination yields precisely the required incoming relation. The complex relation kernel therefore has dimension r_D(I), with no factor of two, proving 2N-r_D(I).

If I is affine-planar, its entire polynomial has a nonzero exponential translation factor along a fixed line. Following that line from a material interior point where the polynomial is nonzero to its finite first exit contradicts the whole zero wall. This test involves only the entire polynomial inside material, not a continuation of an actual total field through its own solid.

For an actual pair matching all columns on S, the two N_D(I) are equal because each is exactly the kernel of the corresponding full far-field column map. Every component restriction lies in its genuine eigenspace, and any relation on a nonempty component continues through the own original connected exterior. This proves A separately on every nonempty Omega_(j,alpha), without any component invariance premise.

## 5. Actual covariance and the unordered pair

For g(x)=Qx+b, the incident part of
exp(ik(Qe) dot b)U_(D,e)(g^-1x)
is exactly exp(ik(Qe) dot x). The transformed complete wall and outgoing condition hold, so physical uniqueness identifies the actual field. Its far-field phase is exp(ik(Qe-theta) dot b), including the observation-dependent translation factor.

Both original obstacles acquire the same nonzero phase factor, whether g preserves or exchanges their labels. Thus equality at the one supplied d propagates to every actual direction Q_gd in the finite orbit. This is a consequence of the COMPLETE original geometry, not additional measured data or an independently changed physical experiment.

The symmetry preserves F, E and K and may permute K_alpha. A uses the original actual responses on each original component and therefore is unaffected by that permutation. For a two-direction reflection/inversion orbit, affine-planarity gives r=0 and the per-component bound four. If Qd=d, only the inherited two-phase bound follows. This proves B at its full direct original-pair scope.

## 6. Every total character has at least 2M_j dimensions

Under INDIVIDUAL obstacle invariance, centered pullback T preserves the original G_j, total defect, H_0^1 space and weak equation. It maps Omega_(j,alpha) to Omega_(j,pi(alpha)), preserving the set of nonempty defects. For rotation order N, the nonaxial direction orbit has N distinct directions and lies in an affine plane, so on EVERY nonempty original defect the 2N actual normalized restrictions W_l, conjugate(W_l) are independent.

The centered amplitude is essential:
W_l(y)=exp(-ik d_l dot o)U_(j,d_l)(o+y).
Since the affine rotation has translation b=o-R^l o, actual covariance gives
W_l(y)=exp(-ik d dot o)U_(j,d)(o+R^-l y),
hence T W_l=W_(l+1) with no residual phase.

Localize W_l to the alpha defect inside the direct-sum eigenspace. Restricting any relation among the 2NM_j resulting functions to each alpha, and using physical independence on that component, kills every coefficient. Thus the unbarred and barred families together form an independent set.

The pullback orientation is correct:
support(TF_(alpha,l))=Omega_(j,pi(alpha)),
and its value there is W_(l+1).
Hence T acts on the unbarred basis indices as
(alpha,l) -> (pi(alpha),l+1 modulo N).
It acts identically on the labels of the barred block because T commutes with complex conjugation.

Even if the geometric component orbit has length L<N, an index can return after h powers only when l+h=l modulo N. Thus h must be divisible by N. Since T^N is identity, every index orbit has EXACT length N. The MN unbarred indices form M_j independent regular cycles; the barred indices form another M_j cycles. There is no stabilizer correction missing from this argument.

On each cycle, the DFT vectors with coefficients omega^(-qh) have eigenvalue omega^q. Invertibility of the DFT and independence of disjoint original basis blocks show that the 2M_j vectors obtained at any fixed q are independent. This holds for every q, including self-conjugate q=0 and q=N/2 when N is even. The barred block is Fourier transformed in its own right; no erroneous assumption that conjugation preserves a nonreal character is used.

Therefore every complete sector contains at least 2M_j dimensions. On an invariant union of a component orbit of length L the same count yields 2L. Empty defects contribute zero, and if M_j=0 the bound is correctly vacuous. The assertion is not assigned to a single component moved elsewhere or to a symmetry only exchanging D_1 and D_2.

## 7. Scope, provenance and first open arrow

A is a conditional finite-input restriction; B obtains those inputs from an actual complete-pair symmetry and the original single equality; C uses stronger individual invariance to obtain lawful sectors and localized regular representations. None of these hypotheses is supplied automatically by the original unrestricted obstacle class.

The original fixed k,d, unit amplitude, complete walls, arbitrary retained common material and all hidden fluid regions remain unchanged. No formal shape derivative, ball insertion, finite angular truncation or freely assigned source is involved. The eigenspace localization is a mathematical linear-algebra operation, not an asserted physical response.

The methods overlap Schiffer counting, prior actual two-phase independence, and finite-group projectors. This review certifies no literature novelty. The exact local-collar C077 comparison recorded in the v1 report remains a provenance distinction, not a premise or an inherited correctness verdict.

First open original arrow: obtain an additional restrictive actual static property for an arbitrary unchanged one-plane matched pair without assuming useful symmetry, a spectral dimension upper bound, or a character deficiency. V2 does not exclude all such pairs or construct one.

## Reproducibility

Recompute the two frozen digests; read V2 sections2–6 in full; check original component finiteness and outer-boundary accessibility, the distance-cutoff H_0^1 proof, the direct-sum localization, the exact complex relation kernel, the affine covariance phase, and the free paired index action. No numerical or model test is needed for the new finite algebra. No verifier service, descendant, Git, Goal or model/configuration change was performed.

Terminal verdict: CHECKPOINT.

