# Independent ANALYSIS review of the frozen hidden-fluid construction

Terminal verdict: CHECKPOINT.

This is a nonauthor mathematical review of the exact scoped construction below. The reviewer did not author the f± geometry or hidden-pocket construction. The reviewer previously derived separate concentric and disjoint trace tests, disclosed in JOINT_TRACE_HOSTILE_DERIVATION.md; those tests are not substituted for this review. No independent verifier service or formalization is claimed.

## Exact bound inputs

- `tasks/R2/HIDDEN_DEFECT.md`: SHA256 `5c292a8ca4f0ae973a22eecdae541ee68b9122dab87bf1c8c663e0243f88b5ae`, read in full after the author's freeze message.
- `reviews/GEOMETRY/GEOMETRY_PACKET.md`: SHA256 `db941a89720b7b7abbc8eb14da4462b22c810bab11079a235635568b8fe1f6cd`, read in full after its author's freeze message.
- `tasks/R2/PROOF.md`: SHA256 `cca6a33e09dafe6bddbe5253c9d8611499cd84d286e34a31ac708bc44fb14083`; its complete source/adjoint derivation was read and reconstructed. The hidden result also has its own direct Green proof, so no unproved general range characterization is needed for the scoped conclusion.
- Original input and full staged C087 REQ3 proof, including Appendix A, were read earlier in this same reviewer context. They provide the exact original target and classical smooth-obstacle exterior foundations.

The hashes were measured locally, not copied without checking. This review applies only to those bytes. The author files were not modified.

## What has and has not been established

The proof constructs, for each fixed k>0, actual admissible smooth obstacle geometries with a resonant hidden common-fluid pocket H and nonresonant complete D2, together with a nonzero L² full-wall density g supported on the hidden Γ2 cap that annihilates every actual D1 test trace. It also proves that this hidden-only source subspace cannot contain the complete physical q2 for the coefficient-one plane.

No unsupported implication was found in that exact scoped statement. It defeats the extension of the disjoint-wall rule “D2 nonresonant implies no (0,g) defect” to arbitrary intersecting geometry. It is not a same-data pair and is not a proof that general actual paired data avoid the entire joint annihilator.

## 1. Geometry reconstruction

For F−=(|x|²−1)²−2z, a critical point must lie on the z-axis. Setting s=z²−1 gives the critical equation 2zs=1. At the proposed level F−=1/2 this implies both 4s³+4s²−1=0 and 2s³−s−2=0. The first minus twice the second is 4s²+2s+3=0, whose discriminant is −44. Thus the complete boundary has no critical point. Reflection treats F+; polynomial properness supplies compactness. These are genuine one-sided analytic material boundaries, not rough union boundaries.

The material paths rotate at fixed radius toward the appropriate axis and then move within a single sublevel interval of (r²−1)²−2r. The exterior paths in R2 rotate toward the opposite axis and then move outward along (r²−1)²+2r. The latter derivative has positive minimum 2−8/(3√3). This proves both required connected exteriors and also the connected materials needed in the later spectral argument.

The central common exterior is confined to r²<c0=1−1/√2 and has the stated two faces. The enclosing sphere r=1 is completely covered by the union of materials, so the central component is hidden. The Hessian maximum 12r²−4 is negative in B_(1/√3); the central component is the intersection there of two concave superlevel sets. Since c0<1/3, this proves bounded convexity without mistaking the complete obstacles for convex sets. The two nonparallel gradients at z=0,r²=c0 establish a Lipschitz edge. Neither smoothness of H nor connectedness of the whole common exterior is asserted.

The outer positive-axis patch of D2 lies away from D1 and H and has an exterior corridor to infinity. A sufficiently small supported outward normal graph gives a nested enlargement with nonempty open increment, realized by an ambient diffeomorphism. Thus each larger D2(t) remains connected and has connected exterior. The deformation is the identity near H, so the exact hidden domain and its eigenvalue remain unchanged. Enlarging material cannot create an escape route from H. These facts are enough for the construction; no general shape deformation of an arbitrary same-data pair is claimed.

## 2. All indexed eigenvalues and multiplicity

The strict monotonicity step is correct for every index, not only the first eigenvalue. Let Ω⊂Ωt, with Ωt connected and Ωt\closure(Ω) containing an open set, and suppose λj(Ω)=λj(Ωt)=λ. The j-dimensional old low-mode span, extended by zero, contains a nonzero vector orthogonal to the first j−1 new eigenvectors. Its energy is at most λ times its norm from the old expansion and at least that quantity from the new expansion. Equality forces every surviving new spectral coefficient to have eigenvalue exactly λ. Hence this zero-extended vector is an actual Ωt eigenfunction. It vanishes on the added open set, contradicting unique continuation. Multiplicities do not change the dimension count or the equality conclusion.

Smooth diffeomorphism pullback gives two-sided Rayleigh quotient bounds tending to one, which establishes continuity of every fixed indexed eigenvalue. If k² is initially a multiple eigenvalue, all indices in that finite cluster move strictly below k² for t>0. Continuity keeps the immediately higher eigenvalue above k² for sufficiently small t; all still higher indices remain above it by ordering. The lower ones stay below. If there is initially a gap, the neighboring eigenvalues retain it. Thus the complete D2 eigenspace at k² is eliminated for a whole sufficiently small positive interval, rather than by assuming simple spectra or selecting only one branch.

Scaling by a=√λ1(H0)/k is exact: λ1(aH0)=λ1(H0)/a²=k². It is a spectral definition of the diagnostic geometry, not a numerical certificate and not a scaling assertion about any unproved far-field equality.

## 3. Convex-edge regularity and the source space

The proof correctly separates two extension operations. On each smooth convex outer approximant Ωε it has the estimate ||D²uε||L²≤||Δuε||L². It extends uε by zero only in H¹, and takes H² bounds only on the fixed inner domain H. This avoids the false assertion that a zero-Dirichlet H² function generally has an H² zero extension.

The explicit approximation function dist(·,closure(H))²*ηε+ε|x|² is smooth and strongly convex. Its level 2ε(R²+1) is above its minimum and contains closure(H) for small ε. The distance lower bound gives Hausdorff convergence and a common containing ball. Uniform H¹ estimates follow from Poincare in that fixed ball. Uniform Hessian estimates on H give weak H² compactness there. The global H¹ limit vanishes off closure(H), and the Lipschitz zero-extension characterization gives H¹_0(H). Interior test functions identify the limit as the weak Poisson solution. Applying this to k²φ gives φ∈H²(H) without a smooth-edge assumption.

Consequently ∇φ has an L² boundary trace. Its scalar product with the bounded face normal is L² on each face. Extending that face density by zero across the edge onto the complete smooth Γ2 is legal in L² and therefore in H^(-1/2)(Γ2). No characteristic-function multiplier theorem for arbitrary H^(-1/2) sources is being presumed.

The global weak identity is

    (Δ+k²)Φ=−(∂n_Hφ) δ∂H,

where Φ is the H¹ zero extension of the Dirichlet eigenfunction. The boundary-value trace is zero, so there is no derivative of surface delta. The Lipschitz divergence theorem represents the full boundary distribution by the L² face conormal; there is no additional edge line source. This is stronger than merely observing that the edge has surface measure zero: the weak identity first identifies all of the distribution, and only then the face densities are split.

On the upper cap, n_H=−ν2. Therefore g=−∂n_Hφ=∂ν2φ, exactly the sign used in R2. The lower Γ1 source remains in the global equation; restriction to the open G1 turns it into a boundary contribution. It is not declared absent globally. The value trace on Γ1 is zero. Hence V=Φ|G1 has the claimed compact source representation.

## 4. Direct annihilation and actual physical return

The direct Green proof is sufficient and was independently reconstructed. Both φ and the actual U1^h solve Helmholtz in H. The complete φ value trace is zero. The remaining Green boundary expression is ∫∂H ∂n_Hφ conjugate(U1^h)=0. On the lower Γ1 face U1^h has its actual zero physical trace, so only the upper face remains. Its value is −∫Γ2 g conjugate(W1^h)=0. The field is evaluated only in genuine fluid H, and all normals agree with the global source computation.

The positive ground state has a nonzero upper conormal by Hopf on the smooth face interior, or by Cauchy uniqueness if that conormal were identically zero. Thus the annihilator is nonzero. This is an exact PDE defect at the unchanged geometry and frequency.

Every density in this particular hidden-only subspace vanishes on a nonempty exposed open Γ2 patch. Equality to the entire actual q2^d would give zero value and normal derivative of U2^d on that patch. Local zero extension across the original smooth wall then solves homogeneous Helmholtz; unique continuation in connected G2 gives U2^d=0. This would make the scattered field −p_d, which fails Sommerfeld because (∂r−ik)p_d=ik(θ·d−1)p_d. The conclusion excludes all scalar multiples and linear combinations of these cap-supported eigenmode sources. It does not exclude a general coupled annihilator with other exposed-wall densities and a nonzero first component.

## 5. Computational and literature checks

The standard-library source `tasks/R2/exact_tests.py` was read before execution, then replayed. All exact rational assertions passed. The raw output is `R2_EXACT_REPLAY.log`. These assertions check the polynomial critical-level elimination, convex-radius inequality, radial monotonicity, radial pairing and angular determinant. They do not test the infinite-dimensional PDE conclusions numerically.

Native theorem search for strict eigenvalue monotonicity and convex H² regularity was executed and persisted; its returned statements were not applicable and were not imported. A public primary paper by Gao–Lai was downloaded and its relevant proof read in the reviewer-owned `literature/` directory. Its approximation discussion contains an unjustified H² zero-extension step. That external proof is not used. The frozen author packet's outer-approximation proof specifically avoids this issue, so it creates no missing dependency in the result under review. The author's Oliver Tse citation is explicitly only corroboration; the carrying argument is given in full above.

## First unsupported original implication

There is no unsupported line identified inside the frozen scoped construction. The first still-unproved original arrow is the extension from exclusion of the pure hidden-only source subspace to exclusion or realization of a general actual coupled compactly supported difference V=W2^d−U1^d with every exposed, material and hidden wall source retained.

The original fixed-plane-wave problem therefore remains unresolved. This review supports the stated countertest and its stated physical limitation only.
