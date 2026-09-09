# Independent smooth Helmholtz patch lemma and candidate quantifiers

This is an independent derivation for the original smooth sound-soft setting. It does not assert that the uninspected 2013 journal final contains these exact statements, and it is not a reconstruction algorithm or an unrestricted uniqueness proof.

Fix k > 0 and d in S². Let an admissible D be a nonempty bounded C∞ open subset of R³ whose exterior G_D = R³ \ closure(D) is connected. No connectedness assumption on D or its boundary is added. Its total field is U_D = exp(ik x·d) + u_D^s, with the scattered part outgoing and U_D zero on the boundary. Standard exterior Dirichlet well-posedness, smooth boundary regularity, Rellich uniqueness and interior unique continuation are used in the comparison below.

## 1. Analytic extension forces a dense open regular analytic part

Let M be a relatively open C∞ embedded hypersurface patch in a connected open set B. Suppose V is a complex-valued analytic Helmholtz solution throughout B, V is not identically zero there, and V|_M = 0. Then the points of M where ∂ν V is nonzero form a relatively open dense subset. At each such point M is a regular real analytic hypersurface near that point.

Proof of density. If ∂ν V vanished throughout a nonempty relatively open subpatch, choose a small ball meeting only that subpatch, which divides the ball into two smooth sides. Define w to equal V on one side and zero on the other. Both the Dirichlet trace and the normal-derivative trace are zero. Integration by parts against compactly supported smooth test functions therefore proves (Δ + k²)w = 0 as a distribution throughout the ball; there are neither surface-delta nor differentiated-delta terms. The bounded piecewise smooth w is locally integrable. Interior elliptic regularity and analytic regularity make w an analytic solution. It vanishes on one open side, so the identity theorem gives w = 0 in the ball, hence V = 0 on an open set. Analytic continuation in B contradicts the hypothesis. The continuous function ∂ν V thus has a zero set with no relative interior. Its nonzero set is open and dense.

Proof of analyticity at a regular point p. Tangential derivatives of both Re V and Im V vanish on M. At p at least one of the real gradients ∇Re V and ∇Im V is nonzero. Let h be the corresponding real component. The analytic implicit function theorem makes {h = 0} a regular analytic graph near p. M is already a smooth graph over the same tangent coordinates after shrinking the neighborhood. Since h vanishes on that graph, uniqueness in the implicit function theorem makes the two graphs coincide. No assumption that both real components are independent is required.

Consequently a hypersurface with **no nonempty relatively open analytic patch** cannot support such an extension. A statement that the hypersurface fails to be globally analytic is insufficient: its exposed patch might still be analytic.

## 2. A simple smooth distinction between the two boundary hypotheses

Choose a nonzero C∞ function ψ on S² supported in a proper spherical cap, and choose ε > 0 sufficiently small. The radial domain

    D = { rθ : θ in S², 0 ≤ r < 1 + ε ψ(θ) }

is bounded, smooth and star-shaped, and its exterior is connected. Outside the support cap its boundary has an open spherical, hence analytic, patch. Its whole boundary is not a real analytic hypersurface: if it were, transversality to radial lines and the analytic implicit function theorem would make its radius function real analytic on the connected sphere. That radius equals 1 on an open subset, so analytic continuation would force it to equal 1 everywhere, contradicting ψ ≠ 0. This example only separates regularity assumptions; it is not a scattering counterexample.

## 3. Exposed-patch topology without connected-obstacle assumptions

Let D1 and D2 be admissible. Write E for the unbounded connected component of G_D1 ∩ G_D2. If D1 is not a subset of D2, there exists a nonempty relatively open patch Γ of ∂D1 contained in G_D2 and having one adjacent exterior side in E.

Proof. A point of D1 outside D2 either already belongs to G_D2 or lies on ∂D2. In the latter case the local smooth boundary chart for D2, and the openness of D1, provide a nearby point x in D1 ∩ G_D2. Since G_D2 is connected and open, it is path connected. Join x to a point y outside a ball containing both obstacles by a piecewise smooth path in G_D2. Perturb and smooth the compact path in G_D2, fixing its endpoints, to be transverse to ∂D1. This standard perturbation can be justified by covering the path with finitely many balls compactly contained in G_D2 and applying the regular-value theorem to small smooth perturbations; smoothness of ∂D1 is sufficient. Its preimage of ∂D1 is then a compact discrete subset of the path parameter interval, hence finite. The last crossing, starting from x in D1 and ending at y outside closure(D1), is a transverse exit. The path after it lies in G_D1 ∩ G_D2 and reaches y, and y connects to infinity outside the containing ball. In a sufficiently small ball around the crossing, G_D2 contains the ball and the exterior side of ∂D1 is connected to that post-crossing segment. Shrinking the boundary patch gives Γ as claimed. This argument permits any number of components of the two obstacles and their boundaries.

## 4. Comparison theorem with the exact one-sided residual case

Suppose D1 and D2 have the same full complex far field for the fixed unit plane. Rellich and unique continuation give U_D1 = U_D2 in E. Suppose ∂D1 contains no nonempty relatively open analytic patch. Then D1 is a subset of D2.

Indeed, otherwise Section 3 gives Γ. In a small ball about Γ the field U_D2 is analytic on both sides because the ball lies in G_D2. On its side contained in E it equals U_D1, so the smooth exterior Dirichlet trace of U_D1 gives U_D2|_Γ = 0. The field U_D2 is not zero throughout that ball: if it were, unique continuation in connected G_D2 would imply U_D2 ≡ 0 in G_D2. That would make its scattered part equal to −exp(ik x·d) outside a large ball, contradicting the outgoing far-field decay. Section 1 now supplies a nonempty analytic subpatch of Γ, the desired contradiction.

If both ∂D1 and ∂D2 have no nonempty analytic patch, exchange the indices to obtain both inclusions, hence D1 = D2. If only ∂D1 has this property, the proof gives only D1 ⊆ D2. A strictly enclosing arbitrary D2 is not eliminated by the patch lemma: its exposed boundary would be ∂D2, which is allowed to have analytic patches. No equal-data enclosing competitor is constructed here, and none is asserted to exist. The missing exclusion is precisely why the local lemma must not be reported as unrestricted uniqueness for one non-analytic obstacle against every smooth competitor.

The nowhere-analytic hypothesis in the inspected 2008 definition implies the no-analytic-patch condition used here, since a regular analytic patch has a local analytic defining function. This implication suffices; equivalence of that source's analytic-set convention with every possible smooth-manifold convention is not assumed.
