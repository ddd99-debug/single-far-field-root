# Scoped proof verification

Run: 20260917T115638Z_72b951246f50

Terminal verdict: PROVED (submitted scoped statements only). Native proof verdict: correct.

RH_MODE = AUDIT_RH. All mathematical roles used gpt-6-astra / ultra. History visibility was limited to the submitted statement/proof, current-run audit records, and the explicitly cited primary sources. No prior verdict, author derivation, control state, or WEB object was a premise.

## Theorem and hypotheses

The main result is conditional compactness of actual nested whole-wall same-data pairs for fixed k, d and coefficient-one plane incidence in the limit. Its premises include entire axisymmetric incident convergence on complex compact sets; holomorphic real-symmetric meridian collars; injective regular finite-n annuli; positive orientation and endpoint signs; normalized location; uniform first/second derivative upper bounds; and an inner-circle-only lower chord bound. The additional result concerns actual one-wall plane scattering by the explicit Psi_s solids, its weak cusped limit, and failure of analytic continuation through the off-axis cusp ring.

## Dependency audit and ordered checks

All supplied mathematical sections were read in order. The following records condense the checked deductions; the separately bounded geometry audit supplies 34 expanded deductions. Section 1 was checked by the root and was not accepted merely on the bounded reviewer's conditional assessment.

### Statement and section 0: dependency boundary and conventions

- Extracted fixed k>0, d, coefficient-one p, entire axisymmetric q_n, actual nested whole-wall same-data scattering, uniform complex collar and two upper derivative bounds, inner-only chord bound, orientation and normalization.
- Kept the conditional compactness conclusion separate from construction of a sequence, original uniqueness/nonuniqueness, and the additional one-wall cusp test.
- No historical verdict, WEB object, author claim of retrieval, or finite diagnostic is accepted as mathematical evidence.

Critical errors: none. Gaps: none.

### Section 1: actual scattering continuity and scaled small-obstacle estimate

- Surface-chart O(1/r) kernels yield compact boundary operators on C; subtraction and Hölder regularity justify the trace/energy argument.
- Double-layer value and single-layer normal jumps give V^-=-mu and partial_nu V^-=-i mu=i V^- for an exterior null solution; the interior imaginary energy forces mu=0.
- Outgoing spherical expansion and connected-exterior unique continuation supply exterior uniqueness; compact perturbation of one-half identity yields invertibility.
- C2 convergence of smooth embeddings yields integrably dominated kernel differences and norm convergence, then inverse and exterior derivative convergence.
- At scaled wavenumber k epsilon, the Laplace sphere operator remains invertible. The exact Green-kernel factors epsilon and epsilon^2 give the stated O(epsilon) field estimate away from the shrinking center; physical coupling is correctly 1/epsilon.

Critical errors: none. Gaps: none.

### Section 2: location, shell energy, endpoint exclusions and regular inner limit

- The derivative path bound and Phi_n(1)=0 bound all walls and interiors; whole-wall actual fields give a nonzero H0^1 shell eigenfield.
- Fourier low/high frequency decomposition gives exactly 3 pi^2/(2 sqrt(2) k^3); revolution-volume bound is pi^2 R0 M^2(1-Q_n^2), excluding Q_n->1.
- For Q_n->0 the inner chord derivative and orientation bound lambda_n in [m_I,M]. Twice integrating Phi_n'' gives the O(Q_n^2) relative-annulus expansion; exponentially decaying Laurent coefficients control polar smoothness and sphere scaling.
- The physical small-source estimate at an outer point a fixed distance from the small inner center contradicts |p|=1, excluding Q_n->0.
- Normal convergence on the limiting collar, the inner chord inequality, and conjugation symmetry give the regular embedded inner wall. Interior univalence and nonvanishing derivative follow by local zero multiplicity/Rouche arguments.

Critical errors: none. Gaps: none.

### Section 3: separation and actual limiting field

- Interior images cannot enter the limiting inner disk, and open mapping excludes its boundary.
- The inverse at a regular inner boundary point maps the exterior side to the inner annular collar. A hypothetical outer-inner contact then creates two interior preimages, a contradiction.
- Positive separation permits actual inner-obstacle field convergence on a neighborhood of the entire outer image, including whole limiting zero traces.
- Axisymmetry is inherited by scattering uniqueness. Real-part nontriviality follows from Re(p+s_*)=1+O(1/N) on the stated axial sequence; scattering cannot vanish identically.

Critical errors: none. Gaps: none.

### Section 4: off-axis nodal arcs and axis obstruction

- Lowest Taylor degree off-axis is a nonzero two-dimensional homogeneous harmonic polynomial with simple angular roots.
- The polar analytic implicit-function argument gives all regular analytic nodal arcs and distinct tangent lines, not just leading jets; an analytic zero parametrization cannot switch to another tangent branch.
- On-axis rotational invariance and the displayed harmonic coefficient recurrence force a nonzero axial leading coefficient, excluding any zero arc with axial leading tangent even at a critical parametrization.

Critical errors: none. Gaps: none.

### Section 5: outer axis contacts

- Upper-annulus positivity and the sign on a half-neighborhood force first map degree 1 at any proposed extra real image; its boundary tangent would be axial and forbidden.
- Interior-side univalence bounds the first boundary map degree by 2 via the two-root sector argument.
- Real symmetry turns a quadratic map term at +/-1 into an axial leading vector; thus these derivatives are nonzero.
- Derivative signs on the real annular intervals, together with the inner Jordan curve's positive orientation, order the four axial images. Exactly two distinct regular outer poles remain.

Critical errors: none. Gaps: none.

### Section 6: global outer boundary

- Finite preimages and straightened nodal arcs yield exactly regular half-neighborhoods or a single degree-2 slit neighborhood.
- Interior univalence excludes overlapping sectors, distinct tangent branches at the same image, and an additional preimage next to a quadratic fold.
- The image is a compact connected embedded one-manifold with possible boundary. Winding 1 about an inner-disk point excludes the arc alternative, hence all folds.
- The resulting circle local diffeomorphism has constant orientation and covering degree 1, excluding double traversal and self-contact.

Critical errors: none. Gaps: none.

### Section 7: full-annulus compactness and conditional physical endpoint

- Boundary-interior coincidence contradicts interior injectivity by overlapping a regular boundary half-neighborhood with an open interior image.
- Compact injectivity and nonzero derivatives, combined with a fixed collar and the second-derivative bound, give a uniform local difference quotient; separated pairs are handled by compactness.
- Symmetry and regular poles produce two distinct separated analytic embedded sphere obstacles with connected exteriors.
- The actual limiting inner-obstacle solution has both whole zero walls; restrictions give identical full far fields for coefficient-one p, with nonzero scattering. This remains conditional on the hypothesized sequence.

Critical errors: none. Gaps: none.

### Section 8: auxiliary incidence and axial drift

- The zonal plane-wave identity yields smooth Herglotz densities for the degree 0 and 3 regular modes and their entire continuation.
- Derivative bound k^|beta| C0 exp(k|Im x|) is invariant under arbitrary real translations and real phase.
- Dividing by t_n, translating by Phi_n(1), and multiplying by exp(-ik z_n) gives exactly p plus a uniformly vanishing auxiliary term.
- The far-field multiplier t_n^-1 exp(ik z_n(hat x dot d-1)) has the correct translation sign and preserves equality. No root-selection or degree argument is used.

Critical errors: none. Gaps: none.

### Section 9: outer cusp diagnostic and physical exclusion

- Positive real derivative divided differences imply disk injectivity for s<1; the exact imaginary-part formula gives upper-half positivity and regular poles.
- The inner quotient bound is L(1-s Q^2)>=3L/4 and collar derivative upper bounds are uniform.
- At s=1 the displayed quadratic and cubic directions have determinant 4/3 and form a non-retracing off-axis cusp.
- Actual pairs tending to p would contradict outer regularity; equivalently the two first harmonic-jet constraints at a cusp are incompatible. The finite Taylor check is not used to assert physical existence.

Critical errors: none. Gaps: none.

### Section 10 and repeated scoped statement

- The first unresolved original arrow is constructing an actual coefficient-free t_n->1 sequence with the required uniform inner and collar geometry.
- No claim of original Goal completion, uninspected WEB result, or historical verdict enters the proof.
- The Stefanov-Uhlmann citation is a comparison, not a carrying theorem; its statement will be checked independently in reference_checks.
- The repeated scoped statement agrees with sections 0--9 and does not add an unproved unconditional conclusion.

Critical errors: none. Gaps: none.

### B1: exact inner-degeneration geometry

- The exterior divided-difference correction is bounded by s, and at s=1 is strictly less than 1 for distinct exterior points. The limiting inner curve remains set-injective despite three critical points.
- The inner upper-half factor sin(theta)(1-s cos(theta)) is positive for s<1, and the outer quotient lower bound is 7L/8.
- The exact cusp jet has independent directions with determinant -3/4; its revolution has a single exceptional cusp circle and one axis tip, connected exterior and nonempty interior.
- Uniform parametrized curve convergence and stable winding give compact inclusion and filled Hausdorff convergence, preserved under rotation.

Critical errors: none. Gaps: none.

### B2: zero-extension spaces and Mosco conditions

- Weak limits vanish on every compact subset of the limiting interior and hence belong to V_*.
- The logarithmic tube cutoff has gradient energy O(1/log(1/epsilon)) for the codimension-two cusp circle; the point cutoff has energy O(epsilon).
- Truncation followed by these cutoffs controls arbitrary H1 vectors and removes the exceptional set with vanishing H1 cost.
- Away from that set, the zero interior extension has zero exterior trace on smooth patches. Flattening, outward support translation, and mollification yield functions vanishing near the closed obstacle.
- Hausdorff convergence admits each fixed approximant into V_sn eventually, and diagonalization supplies strong recovery sequences.

Critical errors: none. Gaps: none.

### B3: every outgoing radial mode and sphere DtN

- The finite inverse-power formula for h_l and its reversed polynomial B_l agree coefficient by coefficient, including the l=0 and l=1 cases.
- Wronskian j_l y_l'-j_l' y_l=z^-2 gives no positive-real zeros of h_l and Im T_l=1/(k R^2 |h_l(kR)|^2)>0.
- Each product deficit is bounded by m(m-1)/(2l); the same bound controls omitted exponential coefficients. The uniform disk and derivative estimates yield T_l=-(l+1)/R+O(1/l).
- This proves T bounded H^(1/2)->H^(-1/2) and T+N_R compact, with all finite low modes retained exactly.
- Trace and volume compactness are on the fixed smooth ball only and do not assume uniform cusp-domain Lipschitz constants.

Critical errors: none. Gaps: none.

### B4: actual weak scattering and strong convergence

- The fixed-ball variational form uses total fields with zero interior extension; its outer forcing makes U_s-p, rather than U_s, outgoing.
- The positive form b is coercive; both the volume term and the DtN remainder form a compact perturbation on H1 of the ball.
- Positive imaginary DtN multipliers annihilate all outer trace modes for a kernel vector. Its homogeneous normal trace and connected-exterior continuation force the vector to vanish, also for the cusp domain.
- The two Mosco conditions and compactness give uniform inverse bounds by the normalized approximate-null-vector contradiction.
- Recovery vectors w_n and r_n=U_sn-w_n prove strong H1 convergence through coercivity. Interior elliptic estimates give all exterior derivative convergence; the full Hankel expansion gives smooth far-field convergence.
- The cited abstract Mosco lemma is not used for a screen-to-solid substitution; its mechanism is reconstructed for these exact solid Dirichlet spaces.

Critical errors: none. Gaps: none.

### B5: nonzero field and non-removable cusp

- Vanishing scattering would force p to have zero trace on a regular open boundary patch, contradicting |p|=1.
- Uniqueness supplies axisymmetry; plane asymptotics supply real-part nontriviality.
- Any hypothetical real analytic extension inherits both Helmholtz and rotational invariance by analytic continuation. Its ordinary values on the regular cusp branches vanish by the known weak trace.
- The first two cusp-substitution coefficients are P_m(v)=0 and grad P_m(v) dot w=0. Euler homogeneity and simple harmonic angular roots make these incompatible when v,w are independent.
- The scattered field cannot extend either because p is entire.

Critical errors: none. Gaps: none.

### B6, final complete statement, and finite diagnostic scope

- The test supplies actual one-wall plane scattering with a singular inadmissible limit and a regular trial outer curve; it never asserts an outer zero wall or same-data pair.
- The first unsupported proposed extension would be analyticity through a degenerate inner cusp from retained one-wall data. The proof explicitly refrains from a two-wall conclusion.
- The final complete statement matches the verified conditional compactness theorem and actual one-wall test; neither supplies the unresolved original sequence or original Goal completion.
- Both displayed diagnostic programs use exact rational Taylor coefficients and claim only finite algebraic checks; independent execution is scheduled in this audit.

Critical errors: none. Gaps: none.

## External references

Both prescribed theorem-search queries were attempted before web fallback. One returned an SSL transport error and the other returned five nonmatching results. Neither outcome was treated as evidence against the statements. Primary-source inspection resolved both references.

### Section 10: Stefanov-Uhlmann comparison

Obstacles are compact with C2 boundary and connected complement. Theorem 1 fixes frequency/direction, bounds both obstacles between O_- and O_+, and requires small intervening volume. Proposition 1 uses the complement of the unbounded common exterior, including bounded components; Lemma 1 is a Dirichlet volume bound.

Matches the stated historical comparison. The present proof independently supplies its stronger three-dimensional Fourier volume constant and does not infer global geometric compactness from this reference.



Source: [primary text](https://www.math.purdue.edu/~stefanop/publications/obst.pdf). Locations: PDF pp. 1--3, obstacle definition p.1 and Theorem 1/Proposition 1/Lemma 1 p.2.

### B4: Chandler-Wilde-Hewett-Moiola-Besson Lemma 2.5

The complex Hilbert dual consists of continuous anti-linear functionals; coercivity is |a(u,u)|>=alpha||u||^2. A compact form is induced by a compact operator. Mosco convergence requires strong recovery for each limit vector and weak-limit membership along every subsequence.

For H=H1(B_R;C), the submitted positive form b satisfies the source's coercivity definition. Compact c, both Mosco conditions for zero-extension spaces, fixed forcing, and limit invertibility are verified directly. Thus the abstract lemma applies without importing any planar-screen scattering conclusion.

The cited volume 148 is a bibliographic typo: the publisher gives Numerische Mathematik 147 (2021), 785--837. Title, authors, DOI, lemma number, statement and applicability match, so this is not a wrong mathematical theorem or a proof gap.

Source: [primary text](https://link.springer.com/article/10.1007/s00211-021-01182-y). Locations: Sections 2.1--2.3, Definition 2.2 and Lemma 2.5 with proof.

## Finite diagnostic reproduction

The installed interpreter executed reproduce_diagnostics.py successfully. It checked every displayed rational coefficient in both finite expansions (9 outer and 8 inner), and the determinants 4/3 and -3/4. The exact outputs and raw execution log are retained. This computation is not a field approximation, a physical pair certificate, or a substitute for any analytic argument.

## Scope and first open arrow

No unsupported implication was found inside the submitted scoped proofs. Exactly one first open arrow toward the original objective remains: construction of an actual coefficient-free two-wall sequence with t_n tending to 1 and the stated uniform inner-circle/collar geometry. Neither the conditional theorem nor the one-wall cusp example supplies that arrow.

The cusp limit is explicitly inadmissible for the original obstacle class. Its trial outer curve is not a zero wall. The report does not claim an original counterpair, global uniqueness, a Lean formalization, original Goal completion, or repository promotion. Canonical control files and branches were not changed.

## Reproducibility

Read the submitted proof in order and compare the deductions above with memory/20260917T115638Z_72b951246f50/statement_checks.jsonl and reference_checks.jsonl. Inspect each linked primary statement with its contextual definitions.

From the current verification workspace run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T115638Z_72b951246f50/reproduce_diagnostics.py'
```

Verify CHECKSUMS.sha256 against the retained local artifacts. verification.json is the schema-validated native result; STATE_DELTA.json is a scoped proposal only and edits no canonical project state.

