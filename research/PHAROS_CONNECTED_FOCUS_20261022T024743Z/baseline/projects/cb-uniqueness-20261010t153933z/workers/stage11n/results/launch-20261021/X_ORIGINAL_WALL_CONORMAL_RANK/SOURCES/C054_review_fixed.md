# Independent verification result

Terminal verdict: PROVED
Run_id: 20260917T234708Z_4fd6c40cb31f
RH_MODE: AUDIT_RH
History visibility: submitted statement and complete proof, supplied agent contract, and the required verification skills. No earlier author verdict is a premise.
Mathematical helpers: gpt-6-astra with ultra reasoning, explicitly selected.

## Theorem and hypotheses

The audited theorem is exactly the submitted (A)–(C): unrestricted-competitor uniqueness of nowhere-analytic regular-zero references; actual small-ball construction of stable divided-field transversality from centers in any nonzero exterior open set; and density of such unique references in Hausdorff obstacle distance and each prescribed far-field C^m norm.

- k>0; d a real unit vector; incident plane exp(ik d·x) has coefficient exactly one.
- Admissible obstacles are bounded, open, smooth, one-sided, with connected exterior, allowing any permitted finite component count; competitors also include the empty obstacle.
- (A) The reference boundary has no nonempty relatively open real-analytic patch and the real differential of its actual total field has rank two at every exterior complex zero; competitors have no additional restrictions.
- (B) D nonempty; V any nonempty exterior open set with U_D nonzero. The centers must be fixed before a sequence of positive radii tends to zero; all fields must be actual outgoing fields satisfying every boundary condition.
- (B) Requires divided-field transversality separately on interior and boundary and openness under a finite C^r ambient topology.
- (C) Only density of unique references in Hausdorff obstacle and specified C^m far-field norms is asserted; no fixed-topology density or full-class uniqueness is asserted.

## Verdict and evidence

The complete submitted proof passes this mathematical audit. There are zero critical errors and zero gaps. The record contains 13 sequential records, including the hypothesis extraction, with 76 explicitly recorded local deductions, plus the external reference check.
The evidence is the analytic proof and the reconstructed implications below. No numerical residual, model consensus, hidden formal axiom, or old verifier verdict is used to establish the mathematical claims.
First unproved or false line within (A)–(C): none identified.

## Sequential audit

### 1. Fixed-domain foundation, Green kernel and source maps

- The fixed invertible Dirichlet variational problem plus trace lifting produces the claimed boundary/source solution maps; higher-order local estimates are deferred to the supplied Appendix F and use a fixed smooth domain.
- The Green correction solves exactly the whole-boundary trace problem. Analytic source dependence holds on neighborhoods separated from the boundary.
- Green reciprocity has no conjugation; outgoing leading flux terms cancel, and (Δ+k²)G=-δ yields the minus sign in the source representation.
- Expanding the source at Rω and applying the bounded correction gives coefficient U_D(x;−ω)/(4π), including fixed old-wall normal derivatives.
- Zero value and zero normal derivative remove both distributional interface terms; local analytic continuation then forces a nonzero plane total field to vanish, a contradiction.

### 2. Nonzero Poisson kernel at every wall point

- The normal Taylor recursion cancels source coefficients through order q while preserving zero trace and prescribed nonzero first normal jet.
- A collar cutoff of a source vanishing to order q+1 converges in H^q: its order-j layer terms scale as δ^(q+1−j), with vanishing layer volume.
- The fixed-domain source estimate implies convergence in H^(q+2), hence C^1, and contradicts identically zero Poisson kernel through the exact source representation.
- Rellich and connectedness give nonzero far-field coefficients for the Poisson kernel. For an interior Green pole, removing one point leaves the three-dimensional exterior connected, so identically zero far field contradicts the pole.
- Continuity permits choosing a nonzero coefficient at a direction ω≠−d.

### 3. Actual real rank-two control from centers in any exterior open set

- A real span of dimension at most one implies Im(cK)=0 with c≠0.
- This real-analytic identity continues through the connected source domain (punctured at the observation point when needed).
- The product expansion has leading phase exp(ikR(1+d·ω)) and O(R^−2) error, since the scattered part of U_D is O(R^−1).
- k>0 and ω≠−d make the radial phase rate positive. Choosing a sequence with a nonzero imaginary leading coefficient contradicts Im(cK)=0.
- The argument changes only a kernel's source variable and supplies real radius-control directions for the original fixed plane.

### 4. Exact many-ball family and its full derivative

- Disjoint exterior balls preserve exterior path connectedness by detours in disjoint annuli.
- The scaled trace equation is correct on every sphere, and background Green layers have exactly zero old-wall trace.
- The Newton single-layer eigenvalues 1/(2l+1) give an isomorphism L²(S²)→H¹(S²) on all degrees.
- Subtracting the singular Newton kernel leaves an O(a) constant plus a remainder with O(a²) first tangential derivative; this controls the full operator norm. Off-diagonal and regular kernels are smooth.
- The operator-valued smooth extension across zero parameters and Neumann inverse give μ_j(0)=−U_D(z_j). Differentiating the full field yields −4πU_D(z_j)G_D(x,z_j).
- Division by old distance uses the exact normal integral formula. Far-field convergence follows from smooth source-parameter kernels and their outgoing expansions.
- For positive radii, uniqueness identifies the layer solution with the exact physical field; no independent source strengths or auxiliary illumination are substituted.

### 5. No new complex zeros in the complete collars of the added balls

- The local incident field v_j includes all other Green layers and the self regular correction, is homogeneous throughout a fixed center neighborhood, and is uniformly smooth.
- Splitting v_j into v_0 j_0(kr)+g gives g(0)=0 with O(r) size; its scaled trace and solved free density are O(a).
- Direct substitution verifies the exact radial identity v_0 exp(−ika) sin(k(r−a))/(kr).
- On r=δ, the residual g response is O(δ)+O(a²/δ)=O(δ); it vanishes exactly at r=a.
- The radial barrier is positive and solves Helmholtz. kδ<π/4 implies k²<λ_1(B_δ)≤λ_1(annulus), validating real/imaginary comparison despite the positive zeroth-order coefficient.
- The comparison yields |e|/(1−a/r)≤Cδ. Choose δ using uniform bounds on an initial fixed larger neighborhood and then choose all radii small; the main quotient stays away from zero.
- Boundary smoothness extends this positive modulus bound to r=a, proving nonzero normal derivative on every new wall.

### 6. Finite-dimensional transversality, including the old boundary

- The divided-field zero set is compact because the actual total field is uniformly nonzero at infinity. A compactly contained control set V_0 can be chosen disjoint from that zero set.
- At every old zero, Section 3 and the exact derivative furnish two independent real parameter directions; openness and compactness supply finitely many distinct fixed centers.
- Uniform convergence excludes new zeros away from the old zero neighborhood, except center collars, which Section 5 separately excludes. Parameter rank two persists near every remaining possible zero.
- For f(x,a)=0, the tangent equation shows the parameter projection on the zero manifold is surjective exactly when D_x f is onto, assuming the joint derivative is onto.
- The supplied smooth Sard proof covers n<m, nonzero first derivative via slicing, derivative-vanishing strata via hypersurfaces, and the final flat stratum by Taylor cube covers.
- Applying Sard separately to the interior and old boundary gives a full-measure intersection meeting every sufficiently small positive parameter cube.
- A new boundary defining function changes the quotient only by a smooth nonvanishing factor at relevant zeros; new walls have no quotient zeros. The conclusion is a sequence of radius vectors, not all small vectors.

### 7. Stability under actual smooth ambient changes

- On a compact manifold with boundary, surjectivity at interior zeros together with tangential surjectivity at boundary zeros gives finite neighborhoods with positive singular-value bounds. Nonvanishing on the remaining compact set is open.
- For T close to identity and equal to identity near the outer sphere, change of variables gives exactly A_T=det(DT)DT^−1DT^−T and n_T=det(DT); the fixed DtN and the coefficient-one plane forcing do not change.
- The coefficient perturbation is small H¹→(H¹)' and preserves uniform ellipticity; the fixed inverse thus persists and gives H¹ convergence.
- Fixed-chart boundary estimates applied to the difference equation, and the unchanged outgoing extension across the artificial outer sphere, give C² convergence for a sufficiently large finite r; r≥8 is sufficient.
- Zero trace and the normal integral identity turn C² convergence of total fields into C¹ convergence of divided fields, including their boundary restrictions.
- Replacing a pulled-back defining function by physical distance multiplies by a positive smooth factor. Fixed outer-sphere outgoing maps control far fields and exclude zeros at infinity.

### 8. Dense nowhere-analytic boundaries inside that physical neighborhood

- A compact smooth embedded boundary admits a common small normal-graph neighborhood and finitely many fixed Euclidean projection charts covering all its sufficiently small perturbations.
- Every analytic patch contains a rational closed disk on which all Euclidean graph derivatives satisfy one integer-indexed factorial bound M L^|α| |α|!.
- For each fixed chart, disk, M, L, the derivative-bound set is relatively closed in the smooth normal-graph topology.
- At a member, a localized high-frequency vertical graph perturbation tends to zero in each of the finitely many controlled low-order norms, while an unbounded higher derivative breaks its factorial bound. Passing back to the normal-graph chart preserves the required finite-order smallness.
- Thus each bound set is nowhere dense. Completeness of the smooth-function Frechet metric and the supplied nested-ball argument give a dense complement of their countable union.
- Such perturbations can be ambiently realized in tubular collars, simultaneously on all components and inside the stability neighborhood from Section 7; no topology change is used at this stage.

### 9. Actual two-obstacle uniqueness criterion

- Rellich gives equality only on the unbounded component of the common exterior; the proof retains this precise restriction.
- If D is not contained in closure(E), a point in D∩G_E admits a path to infinity in connected G_E. Its last intersection with closure(D) exposes a smooth D patch disjoint from E with exterior half-chart in the unbounded common exterior.
- U_E is analytic on both sides of that patch and vanishes there. Its normal derivative cannot vanish on the entire patch, by the earlier zero-Cauchy-data implication and nonzero plane behavior at infinity.
- At a point with nonzero derivative, one real phase component has nonzero gradient. Its analytic implicit zero surface must locally coincide with the smooth wall graph, contradicting absence of any analytic boundary patch.
- Regular openness of smooth one-sided obstacles turns D⊂closure(E) into D⊂E. If E≠D, regular openness also gives a point of E outside closure(D).
- Reversing the last-exit construction exposes an E patch in G_D. The actual U_D vanishes there, contradicting a rank-two real differential whose zero kernel has dimension one.
- The empty competitor and the empty-reference case satisfy the same argument or directly contradict the nowhere-zero plane trace. No nesting, spectral, size or component-connectivity restriction was added to E.

### 10. Approximation near an arbitrary original obstacle and exact scope

- A nonzero normal derivative occurs somewhere on the original boundary, because identically zero normal data together with Dirichlet data would force the nonzero plane total field to vanish.
- A small exterior neighborhood of such a point contains a relatively compact nonempty V where the field is nonzero and whose points are within eta/4 of the original closure.
- Apply the fixed-center sequence from B, then choose its radii small enough simultaneously for the eta/2 Hausdorff and C^m far-field margins.
- Choose the nowhere-analytic deformation inside the physical stability neighborhood and with displacement and far-field change below the remaining strict margins.
- The deformed obstacle remains nonempty, smooth, one-sided, bounded and with connected exterior; triangle inequalities give the stated approximation and A gives its unrestricted-competitor uniqueness.
- The construction does not preserve the original far field exactly and does not prove arbitrary-obstacle or full-class uniqueness. This scope is explicitly respected.

### 11. Dependencies, antecedents and reproduction

- The proof relies on the supplied Sections 1–10 and the actual appended fixed-domain proof; no prior verdict is used as a mathematical premise.
- Honda–Nakamura–Sini is explicitly contextual: its critical-set stratification and reconstruction theorem are not imported. Its citation and local nonextension antecedent are to be checked separately through the required reference workflow.
- The phase043 and byte-identity statements are provenance assertions, not carrying mathematical dependencies, and no inaccessible earlier argument is needed for the submitted reasoning.
- No numerical computation or unreported certificate supports a theorem step; this is an analytic existence proof.

### Appendix F: complete fixed-domain carrying proof

- Smooth-chart H¹ extension and Fourier truncation establish compactness; gradient plus the positive outer harmonic trace norm controls constants and is equivalent to H¹ on the connected truncated exterior.
- The explicit outgoing Hankel sum solves the radial equation. Factoring its coefficient at j=l−m gives exactly the displayed B_l product.
- For l≥1, the product error is bounded by m(m−1)/(2l), and missing tail coefficients by m²/l. Summing against M^m/m! yields B_l=e^(−iz)+O_M(1/l), with all fixed derivatives by Cauchy estimates.
- The real-axis Wronskian prevents simultaneous zeros of j_l,y_l. Finitely many low modes and uniform high-mode B_l bounds give one complex parameter neighborhood with nonzero denominators.
- T_lambda,l=−(l+1)/R+lambda[i+B_l'/B_l] has O(1/l) correction to the Laplace diagonal. Weighted trace norms make its correction compact H^(1/2)→H^(−1/2), with tail O(l^−2).
- The form is an analytic compact perturbation of the coercive reference form. Fredholm index zero follows from finite-rank approximation.
- The exact Wronskian flux is Im T_k,l=1/(kR²|h_l(kR)|²)>0. The imaginary Green identity forces every outer trace coefficient to vanish. The outgoing extension and analytic unique continuation then give trivial kernel and invertibility.
- The right-hand side enforces the original plane's exact outgoing difference condition. A local Neumann inverse provides parameter analyticity without any global resolvent assumption.
- Fixed-domain elliptic boundary estimates give the Sobolev source and derivative controls used earlier. Multiplication by exp(kt) proves interior Helmholtz analyticity via harmonicity in one more dimension.
- Factorial decay of 1/h_l(lambda R), or fixed-sphere Green representation, gives smooth far fields with all angular derivatives. Zero far field forces all outgoing harmonic coefficients to vanish, establishing Rellich.
- The optional reference to an amplitude identity in an unappended section 5 is not used: the supplied Wronskian alternative proves the required nonvanishing.

## External reference check

The prescribed arXiv theorem search did not return the cited result. The named primary report was then found and inspected; a retrieval non-match was not treated as a false-reference finding.
Definition 2.1 allows an analytic-set defining function without regular-gradient assumptions. The submitted smooth-patch argument is proved directly and does not silently equate that definition with a regular analytic graph.
The contextual critical-set and nonextension results occur at the stated locations in the [RICAM report](https://ricamwww.ricam.oeaw.ac.at/files/reports/08/rep08-05.pdf). Bibliographic metadata agrees with the [publisher record](https://link.springer.com/article/10.1007/s00208-012-0786-0). These sources are contextual; the report's stronger reconstruction theorem is not imported.

## Scope limitations

Acceptance establishes only the submitted (A)–(C). It does not establish uniqueness for an arbitrary given original obstacle, preserve a hypothetical equal-data pair through perturbations, or resolve full-class uniqueness. The unchanged broader open arrow is elimination or realization of exceptional equal-data pairs of original admissible obstacles.
This is an independent mathematical audit, not a Lean/formal certificate or a numerical certificate. No formalization was run and no computational mathematical claim was made.
Historical provenance assertions about phase043 and prior byte identity were not used as proof premises. Only the actual appended text was checked.
No canonical control file, branch, other workspace, device-B state, or goal status was changed.

## Reproduction

Use the statement and full proof in the runtime-provided `prompt.md` for this Run_id, keeping its written order (Sections 1–11 followed by Appendix F). Read AUDIT_RECORDS.json or the run's memory channels for the checked deductions. Reconstruct Appendix F's Hankel/DtN calculations, Sections 4–5's exact layer and collar formulas, Section 6's Sard argument, and Section 9's two exposed-patch contradictions.
Repeat the reference search with the query recorded in the tool trace, then inspect the primary report at Definition 2.1, Theorem 2.2, and Corollaries 2.3–2.4. No runtime installation, numerical replay, paid API, or auxiliary illumination is required.
`verification.json` is the schema-validated machine verdict. `STATE_DELTA.json` describes only this isolated audit. `DEPENDENCY_GRAPH.mmd` records the mathematical dependencies. `CHECKSUMS.sha256` contains SHA-256 values for immutable output files, the input `prompt.md`, and the final run-memory snapshot; its paths are relative to the verification workspace. The runtime-owned `log.md` is still being written and is deliberately excluded from the checksum snapshot.
