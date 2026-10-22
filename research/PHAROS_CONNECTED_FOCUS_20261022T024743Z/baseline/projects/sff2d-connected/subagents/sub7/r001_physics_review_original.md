# Independent physics, topology, and quantifier audit — first report

Role: new nonauthor physics reviewer. RH_MODE=AUDIT_RH. Status: AUDIT_FINDING_ONLY. Requested model policy: gpt-6-astra / ultra. No children, other reviewer reports, main-memory queries, live author files, whole-problem verifier calls, or formalization were used.

This report assesses only S1–S7 as scoped in the frozen `ROOT_SCOPED_PACKAGE.md`. It finds no substantive mathematical error in those scoped conclusions. It identifies a small missing dependency edge for the all-exposed-intersections formulation of S2 and one wording clarification about rescaling its reference coefficient. Neither is an absent proof dependency in this packet. The original fixed-source uniqueness implication remains unproved; this audit cannot promote it.

## 1. Byte integrity and exact reading scope

All 21 entries in `packet/FROZEN_MANIFEST.json` were checked before mathematical review. Every SHA256 and byte count agrees. The manifest SHA256 is

`57a232bce0522c6910bd846c6271537bf2cf5fb16200439c013b685927bd2ee7`.

The complete original problem has SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`; its copied `refs/PROBLEM.md` is byte-identical. The check is recorded in `INTEGRITY.json`, with actual UTC and per-file results. The complete dispatch is preserved in `PROMPT.md`.

The following ranges were read, including every load-bearing candidate proof in full. Paths are relative to `packet/`. In the table, `R/` means `results/cb2d/CB2D-R001-20261016/` and `D/` means `data/cb2d/CB2D-R001-20261016.refs/`.

| File | Exact lines read | Use |
|---|---:|---|
| `data/cb2d/CB2D-R001-20261016.md` | 1–60, complete | Authoritative target, read before reasoning |
| `D/PLANAR_STARTING_IDENTITIES.md` | 1–86, complete | Original normalization and cautions |
| `R/math/ROOT_SCOPED_PACKAGE.md` | 1–70, complete | Scope only; not substituted for proofs |
| `R/math/B/BOUNDARY_JET_PROOF_001.md` | 1–151, complete | S1, S2, exposed geometry |
| `R/math/ROOT_TWO_PHASE_CONTACT_001.md` | 1–54, complete | S2 |
| `R/math/C/BOUNDARY_ORDER_AND_TRANSFER.md` | 1–91, complete | Independent finite-order route |
| `R/math/C/EXPOSED_GEOMETRY_DRAFT.md` | 1–97, complete | S3 local contact and exterior graph |
| `R/math/C/ACTIVE_FILLED_CELLS.md` | 1–120, complete | S3 complete cells, kernels, source |
| `R/math/C/STREAM_VORTEX_PROPOSITION.md` | 1–133, complete | S4 local and global arguments |
| `R/math/B/RADIAL_MONODROMY_BOUNDARY_001.md` | 1–87, complete | S5 |
| `R/math/B/MONODROMY_SOURCE_PAIRING_001.md` | 1–71, complete | S6 |
| `R/math/FAILED_RADIAL_CLOSURE_BRIDGE_001.md` | 1–41, complete | Exact limit on S6 consumption |
| `R/math/A/PROOF_DRAFT_001.md` | 1–379, complete | S7 A0–A3 |
| `R/math/A/ANGULAR_COMMUTATOR.md` | 1–62, complete | S7 A4 |
| `D/sources/T030/dependencies/C033_COMPLETE.md` | 1–150, complete | Reconstruct harmonic finite-order proof; delimit 3D statements |
| `D/sources/T030/PROOF.md` | 1–125, complete | Check local dependency and transfer boundaries |
| `R/QUANTIFIER_AND_LITERATURE.md` | 1–23, complete | Fixed-source quantifiers and nonpromotion of literature |
| `R/TRANSFER_LEDGER.md` | 1–49, complete | Dependency identification only; historical labels not premises |
| `downloads/B/math0610975.txt` | 355–665 | Complete §2 with surrounding text, not complete paper |

The A draft's tail and the commutator were reread in a smaller call after an aggregated display was truncated. `READING_RANGES.json` records the ranges; `raw/packet_readback.log` is a subsequently generated line-numbered readback, not a claim to be the original console transcript. No mathematical use was made of the copied TASK file. HHT's entire paper and the absent complete LLO/Savina sources were not independently audited.

## 2. Frozen hypotheses and independently checked physical foundation

The target remains: for every k>0 and d in S¹ selected before the obstacles, the same exactly unit-amplitude p(x)=exp(ik d·x), one complete complex far field on S¹, and every pair of the original smooth connected one-sided Jordan materials. There is no added analyticity, convexity, finite-intersection, nonresonance, simple-spectrum, or small-size condition. All original wall traces vanish; only s=U−p is outgoing.

The material topology is not an inference about field zero sets. A connected compact embedded one-dimensional manifold without boundary is a circle; its planar image is Jordan. A nonempty bounded connected open material with that entire boundary must be the bounded Jordan component. This identifies each material with its Jordan interior, while its ordinary planar exterior still has a nontrivial loop around the material.

I checked the source sign directly. The inner normal of the fluid is −ν_D, so Green's formula for the zero extension W gives `(Δ+k²)W=q δ_Γ`, with q=∂ν_D U. Since `(Δ+k²)Φ=−δ`, the global outgoing difference yields W=p−Sq. The far-field expansion of `(i/4)H₀^(1)` has coefficient `exp(iπ/4)/sqrt(8πkr)`, giving exactly `F(θ)=−∫Γ exp(−ikθ·y)q(y)ds`. These are actual traces of the same physical solution, not freely loaded densities.

Likewise, with average Fourier coefficients on C_R(o), the original complete source is

`b_m=−2i exp(ik d·o) i^m exp(−im arg d)/(πR H_m^(1)(kR))`.

The sign follows from `J_m H_m'−J_m' H_m=2i/(πkR)`. All integer modes are present and correlated. Nonvanishing of b₀, or of all b_m separately, is strictly less information.

Rellich and interior continuation identify U₁ and U₂ only in E. Every nonzero real linear projection of an actual U_j remains nontrivial: choose real points tending to infinity along a fixed incident phase, where that projection of p has a fixed nonzero value while s_j decays. Interior analyticity then excludes an open zero set anywhere in the connected own exterior. This supplies the two-phase independence used later without changing the incident field.

## 3. Per-candidate conclusions and dependency reconstruction

### S1 — finite boundary order and finite actual normal zeros

Finding: no substantive error found. The statement concerns each fixed solution and phase; it supplies no uniform order or positive lower bound over the obstacle class.

The B proof is self-contained at the nonanalytic wall. A positive local harmonic coordinate with nonzero inward derivative constructs a smooth conformal half-chart. The physical field becomes a Dirichlet solution with bounded potential; odd reflection gives an H¹ solution, hence H² locally, of a reflected bounded-potential equation. This is an auxiliary equation, not physical Helmholtz continuation into material.

For the half-integer Carleman estimate, the logarithmic-radial Fourier multiplier has squared modulus

`(τ²−m²)²+2(τ²+m²)ξ²+ξ⁴ ≥ τ²/4`.

The inner cutoff errors vanish at fixed τ under infinite-order flatness; the potential is absorbed by τ/4 after fixing the disk. The outer cutoff estimate then forces the unweighted norm on B_(R/4) to vanish as τ→∞. This proves the required finite order, rather than assuming boundary analyticity or a nonzero first normal derivative.

I also recomputed the C/C033 frequency identities. For H=∫v²w and I=∫|∇v|²w², the boundary sign is indeed positive in `sI'=(n+2)I+8J+B`; the outward fluid normal and the shifted center y=Ar²e_n give B≥0 in the stated range. The center-weight comparisons yield the dyadic factors 1+O(r), whose product is finite. The planar Helmholtz lift uses dimension n=3, not the n=4 of the original 3D application.

The first nonzero jet is harmonic and vanishes on the tangent, hence `c Im(x+iy)^m`. Smooth division by the normal graph coordinate yields `q_h(s)=cm s^(m−1)+o(|s|^(m−1))`. Thus each zero of the real-phase normal trace is isolated; its compact closed zero set is finite. The complex q zero set is a subset of one such finite set. The same division controls a narrow true-fluid tangential cone even when the graph separation is arbitrarily flat. No false inference from smoothness alone is being made.

Dependencies: local smooth Dirichlet regularity, elementary harmonic-coordinate construction and Fourier theory for the B route; alternatively the fully reproduced weighted harmonic argument and lift. HHT is a cross-check, not a black box. Its printed W¹,²₀ global assumption has not been imposed on the scattering exterior.

### S2 — two-phase gcd angle restriction

Finding: no substantive error found in the local gcd lemma or its correctly justified exposed-contact application.

For the fixed leading coefficient a in `q(s)=a s^r+...`, the two actual real projections have normal orders r and t>r, with t finite by S1 and actual phase independence. Their field orders are m=r+1 and n=t+1. Substitution of a regular transverse common-zero arc into the one-sided jets gives `sin(mθ)=sin(nθ)=0`; Bezout gives `θ=ℓπ/gcd(m,n)`. There is no extra illumination and no claim that the gcd must be one.

Dependency precision: the local lemma uses S1. To state the consequence for **every** x in X without an explicit transverse qualifier also requires the exposed tangency exclusion and E-sector ownership proved in `C/EXPOSED_GEOMETRY_DRAFT.md` §§4–5, lines 47–63. The synopsis at lines 17–19 of `ROOT_SCOPED_PACKAGE.md` mentions only S1. Add the edge from that exposed-contact classification to the all-X corollary. This is an omitted dependency label, not missing evidence: the full proof is in the packet, and S3's rational-angle argument uses only a single phase and S1, so no circular dependency arises.

Wording precision: `ROOT_TWO_PHASE_CONTACT_001.md` line 17 says that taking a “constant multiple” of a only rescales the chosen phase. If read as allowing an arbitrary complex multiple of a while holding U fixed, that sentence is false: it can rotate the r-th coefficient back into the imaginary phase and destroy t>r. Say “nonzero real multiple,” consistent with the preceding clause, or delete the unnecessary sentence. The actual construction fixes a as the leading coefficient and does not use the stronger invariance.

### S3 — full geometry and complete comparison spaces

Finding: no substantive error found. The asserted full-case coverage is conditional on an original different equal-data pair, not a claim about arbitrary unrelated curves.

The complete reconstructed chain is as follows.

1. Finite boundary order excludes a second tangent zero graph on any accumulating open set. The proof divides by the strictly positive geometric gap only at actual-fluid points; it never divides by q. Thus arbitrarily flat gaps and infinitely many small accessible gap intervals are covered.
2. At a same-normal exposed contact, the region above both local graphs is connected and belongs to E because it meets E. The two possible graph inequalities would create forbidden tangent zero graphs. Hence the walls coincide locally. The exposed common-arc set is open and closed in the connected original wall, so this would force the two complete Jordan walls, and then the two materials, to coincide.
3. At an opposite-normal exposed contact, only gap intervals whose actual strip meets E are used. They form an open set accumulating at the contact. Their other wall is a true zero of the first field, giving the same contradiction. Hidden strips are not assigned to E.
4. Consequently all points of X are transverse. X is closed in a compact set, and each transverse point has a neighborhood containing no other intersection. Thus X is finite. No finiteness of the entire hidden intersection set has been inferred.
5. Away from X, exposure is open and closed on each original-wall arc. At each X point exactly two exposed half-arcs bound the common fluid sector. The resulting finite embedded degree-two graph consists of disjoint Jordan curves and has no local crossing or pinch.
6. Disjoint closed materials have connected common exterior. Their actual fields would glue on G₁∪G₂=R² to an entire Helmholtz field U with U−p outgoing. The all-mode J/H Wronskian forces U−p=0, contradicting a zero original wall. The closed materials therefore meet. Adding every bounded complementary component to their connected union leaves the filled K connected: each closure of such a component meets the union. Jordan separation then leaves exactly one exposed Jordan boundary. No hidden field equality enters this step.
7. If X is empty, this boundary is one entire original wall; Jordan separation gives containment. Contact with the inner wall would be an excluded exposed tangency, so nesting is strict. The active domain for the inner material is the full connected smooth annulus; that for the outer material is empty.
8. If X is nonempty, both materials have exposed arcs and neither contains the other. In Q_j the boundary uses the own wall inside Ω and the exposed part of the other wall. At x in X, the E angle is α in (0,π), and the Q_j angle is π−α in (0,π). Smooth local straightening preserves this nondegeneracy. Thus ∂Q_j is a finite degree-two curve graph with one sector at each vertex, without cracks or pinches. Hidden crossings with the other wall do not alter this boundary definition.
9. The complement `(R²\Ω)∪cl(D_j)` is connected because the own material meets the envelope along an exposed arc. Any Jordan polygon in a component V of Q_j therefore contains no point of that complement; its interior lies in V. Polygonal approximation of a loop within its positive distance from the complement proves simple connectivity. Finite boundary graph plus this no-hole property gives one Lipschitz Jordan boundary per component and finitely many components.
10. For every hidden common-fluid component H, each of its points has a ball wholly in H, so H is disjoint from cl(E) and lies in Q₁∩Q₂. Its connectedness places it wholly in one component of each Q_j. The other hidden wall is an ordinary internal curve for U_j, not an additional imposed zero boundary.

The rational-angle conclusion uses the finite-order planar harmonic jet, and no material perturbation or analytic approximation is used. In particular the finite graph concerns ∂E and ∂Q_j, not the entire two-wall intersection set.

For the functional-analytic conclusion, each actual U_j has bounded value and gradient on the relevant compact part of its own closed exterior. On ∂V its own-wall trace is zero, the exposed other-wall trace is zero by a limit from E, and vertex values follow by continuity. The proved Lipschitz geometry therefore gives U_j∈H¹₀(V), and density of compact tests gives the stated weak eigenvalue identity for every H¹₀ test. A real dependence of Re U_j and Im U_j on V would continue throughout the connected own exterior and contradict the fixed plane wave at infinity. The real eigenspace at k² consequently has dimension at least two. All of that eigenspace remains available; no kernel projection or nonresonance assumption occurs. The same reasoning applies to the strict annulus.

The auxiliary filled envelope uses the same p and outgoing s. Its conormal density agrees with the appropriate actual q_j on each exposed arc and tends to zero at each vertex. Bounded gradients and finite boundary length make it L², hence an admissible H^(−1/2) source. Zero trace and the weak Green formula introduce no point source at a corner. This is a legitimate Lipschitz auxiliary scatterer, but it is generally not a smooth material in the original target. The proof explicitly avoids that promotion.

### S4 — stream extrema and required vortices

Finding: no substantive error found. The nonnested conclusion and the conditional nested conclusion have the necessary different scopes.

Locally where U≠0, write j=|U|²∇φ. Then `div(|U|^(−2)∇Ψ)=0`. Its positive analytic coefficient and the first nonconstant Taylor term make that term harmonic, hence sign-changing, excluding a local extremum there. If every nonconstant jet vanished, analyticity would make Ψ constant locally and U constant-phase, contradicting the assumed phase independence.

At U=0, a determinant-one real change of phase coordinates can remove collinear leading terms. If the resulting orders differ, m<n, the first stream term is `r^(m+n)H(θ)` with

`H=−(P Q'−Q P')/(m+n)`.

It is nonzero because H'= (n−m)PQ, and has zero angular mean by unequal-frequency orthogonality. Hence it changes sign and cannot give an extremum. In the remaining equal-order independent case, `P Q'−Q P'=mδ`, and direct radial integration gives `Ψ−Ψ(a)=−δ r^(2m)/2+O(r^(2m+1))`. The invertible leading coefficient matrix bounds |U| below by a multiple of r^m, so the zero is isolated, and its phase degree is m sign(δ). The assertion about the original two phases follows because the only excluded cases were unequal order or collinear leading terms.

Globally, extending j by zero through the own material preserves distributional divergence zero: the entire boundary current, hence its normal flux, is zero. The rotated closed one-form on R² has a global C¹ potential. This establishes a stream function, not a global argument of U. Normalize the two streams on E. In the nonnested geometry each stream is constant along the single exposed envelope, and each own material meets that envelope. Both own-material constants therefore equal the envelope constant c. Every boundary component of each complete V has that same c. The stream is not constant in V, since that would force a constant phase on an open subset and then contradict the actual field. Compactness supplies an interior extremum; the local classification supplies the required nonzero-index isolated vortex.

For a nested annulus the two constants need not agree. An independent check using the packet's nonphysical A2 shell makes the limitation exact. Between a and the first subsequent zero b of B, U=iB(r)e^(imθ)/H_m^(1)(ka) has no interior zero, while

`Ψ(r)−Ψ(a)=−m/|H_m^(1)(ka)|² ∫_a^r B(t)²/t dt`.

Thus Ψ(b)<Ψ(a), with zero current on both walls. This tests only a stronger weak annulus lemma; its incident field is the Bessel field h, not p. It confirms why S4 correctly retains the equal-constants premise in the annulus case.

The square example was checked by differentiation: its sole common interior zero has determinant −4a², index −1, and stream `−(4/3)sin³X sin³Y`. The displayed Laplacian is positive at the center and negative near a corner. No sign of ΔΨ, zero phase periods, or simple connectivity of the nonzero set is available or used.

### S5 — obstruction to a single-valued outer radial product

Finding: no substantive error found in the stated obstruction. It does not exclude logarithmic covers or cuts extending to infinity.

Taking one angular Laurent coefficient of a hypothetical product-domain holomorphic continuation gives a single-valued holomorphic h_n(r). Its incident coefficient is entire. On the physical far interval their difference is `a_n H_|n|^(1)(kr)`. The integer-order continuation formula gives the germ change `−4 a_n J_|n|(kr)` on a counterclockwise loop. Single-valuedness makes this entire germ zero, so a_n=0 for every integer n. Fourier completeness and connected-exterior continuation force s=0, impossible with |p|=1 and a full zero wall. This coefficient argument needs no complex convergence assertion for an infinite Hankel series.

The constants follow either from the printed nonintegral-order defining formula followed by the integer limit, or from the logarithmic J_n term of Y_n. Reflection changes the Hankel jump sign but does not remove it. The two independent complex coordinates and physical slice are correctly distinguished.

### S6 — actual-source pairing of the monodromy defect

Finding: no substantive error found in the calculation or its stated conditional use.

For every source point and ζ in a compact angular annulus, at large |r| the distance is represented by `r sqrt(1−2ω·(y−c)/r+|y−c|²/r²)`. The factor near one has a uniform, single-valued, nonzero branch with winding zero, so the distance has winding one. This supplies a legal far-exterior layer continuation along the radial loop. The kernel jump is −iJ₀, and U=p−Sq therefore has jump `i∫J₀q=−iH_F`. The Bessel average is entire in the Cartesian variables through its even power series; no field value inside material is being asserted.

On the real original wall, Fubini gives exactly

`∫Γ q overline(H_F) ds=−||F||²_(L²(S¹))/(2π)`.

F is nonzero by Rellich, connected-exterior continuation, and the unit plane-wave wall contradiction. The pairing is strictly negative real, while the pairing with M itself is `−i||F||²/(2π)`. The signs and conjugations agree with the original source convention.

To use this to exclude a second wall one would still need the entire original wall's zero germ to return to zero under the specified radial deck transformation. No such return is proved. The frozen failed-bridge note correctly shows why physical Jordan closure does not imply it: on a physical loop the z and w windings are opposite, whereas radial continuation winds them in the same direction. The circle zw=R² already distinguishes these loops. This false proposed shortcut is explicitly rejected, not used by S6.

### S7 — exact conformal and source-method boundaries

Finding: no substantive error found in A0–A4 as scoped. A1 and A2 test weakened lemmas; neither is an original fixed-plane-wave counterexample.

A0 retains the same physical object and h=d·f. The transformed incident field is exp(ikh), the Helmholtz coefficient is n=|f'|², and the transformed physical measurement curve is f^(−1)(C_R(o)), generally not a parameter circle. The factor |f'| multiplies the transformed normal trace and the transported source, while flux times arclength is invariant. The conjugated physical DtN has the stated factor and no independent coordinate-circle outgoing operator is substituted. The gauge coefficient exp(2ikh) is complex and supplies no positive energy argument.

A1's exterior map is injective by the explicit `(1−(M−1)ε)|w−z|` bound and has nonzero derivative. The character subspace is nonzero, closed, and compatible with the rotationally invariant weight. Compactness supplies a minimizer, and character orthogonality extends its Euler equation to all test functions. Scaling by L=sqrt(λ)/k keeps k fixed while selecting a test geometry; it does not make arbitrary original objects small. The character is nonreal for M≥3, forcing independent real phases. Zero extension of a vanishing Cauchy phase on an open arc proves the claimed absence of a constant normal phase there. Most importantly, a hypothetical original plane-wave continuation would inherit the character identity by UCP, contradicting its incident term along a ray on which the two plane-wave phases agree. This explicitly excludes the interpretation as the original physical field.

A2 preserves the physical measurement circle but changes the incident field to a declared entire Bessel h. I checked the addition coefficients directly from its plane-wave integral: `a_n=J_(n−m)(kσ) exp(−i(n−m)β)`. For 0<kσ<1 the alternating series makes every such coefficient nonzero. The Wronskian then makes every source channel nonzero. Their factorial decay is incompatible with the unit-modulus plane-wave coefficient sequence, so this construction cannot supply q_D for the original p. Its artificial source is consistently labelled.

A3's radial energy identity excludes |n|≥kb on a circular annulus, including the equality case because the derivative term and zero traces force zero. Radial ODE continuation conflicts with every high nonzero plane-wave source channel. This argument uses circular separability and is not asserted for arbitrary annuli.

A4 correctly computes `(-Δ−k²n)∂θv=k²n_θv`; ∂θv has zero trace because both parameter boundaries are circles. Green pairing with the complete Dirichlet kernel gives its orthogonality identity without any sign. If ∂θv is itself in the kernel, n_θv=0, so analyticity/UCP and continuity give n_θ=0. Harmonic log n is then A log|w|+B, and the complete normalized exterior map forces A=0 at infinity. Constant |f'| and the open mapping theorem imply f is affine. This conclusion depends on the complete normalized map, not just an arbitrary annular coordinate chart.

## 4. Separate audit findings and minimal repairs

| Category | Finding |
|---|---|
| Byte integrity | All 21 file hashes and sizes agree with the exact reviewed manifest. |
| Hypotheses | S1–S6 retain original physical hypotheses where invoked; S7's changed-field tests state their different scope. No analytic-wall approximation or source substitution is hidden in the mature conclusions. |
| Dependencies | Complete carrying proofs are present and reconstructed. Add the exposed-contact-classification edge to S2's all-X corollary. Historical acceptance labels are not proof. |
| Physical source | Actual q, full F, signs, two-dimensional constants, and complete circle source are retained. A1/A2 shell sources and H_F tests are correctly separated from the original incident problem. |
| Full-case coverage | S3 covers the remaining equal-data geometries, including arbitrary hidden intersections; S4 distinguishes nonnested cells from annuli with possibly unequal stream constants. |
| Actual proof | No substantive error found in S1–S7's scoped mathematical chains. No proof of the original uniqueness implication is present. |

Minimal editorial repairs are limited to the S2 dependency edge and making the reference-coefficient rescaling clause explicitly real. The old “BO missing” remarks in the preserved draft are stale historical wording, not current missing evidence: the scoped-package notice points to the supplied complete B/C proofs. Keeping those remarks marked as historical is sufficient.

There is no unsupported promotion in the mature package. The first unsupported promotion **would be** treating finite rational-angle cells, spectral multiplicity, vortices, or nonzero monodromy as already inconsistent with the exact original source. The full fixed-source exclusion has not been demonstrated. This is missing evidence, not a proved false original claim.

## 5. Literature and audit limits

The copied LLO note explicitly records pair-dependent selectable input and its nonresonance hypothesis. It explicitly refuses to identify that input with the preselected unit plane-wave trace. The Savina note explicitly retains analytic/algebraic curve hypotheses and the integral part of the reflection formula; it does not supply general C∞ point reflection. Neither note claims to solve this target. Their complete primary sources are absent from this packet and were not imported into this audit; this report certifies the absence of promotion in the supplied note, not an independent full review of those papers.

The HHT text was read through complete §2. Its local flattening/reflection idea is compatible with B, but the printed global H¹₀ hypothesis and the identified indexing/wording defects are not used as premises. The directly supplied B proof and independently reconstructed C frequency proof carry S1.

A native theorem search was performed for the key boundary/current/comparison claims. Its real return is saved in `raw/search_arxiv_audit_001.json`. A related compact-surface eigenfunction result has extra global spectral hypotheses; the other returns concern different geometries or equations. No returned theorem was imported, no absent hit was treated as a falsehood, and no paper claim substitutes for the elementary calculations above.

This is a scoped informal nonauthor audit, not a whole-problem service verdict or a proof-assistant certificate. The foundational tools used in reconstructing it are the stated smooth local elliptic regularity and interior analyticity, full outgoing Fourier–Bessel uniqueness, standard Sobolev trace/density and compactness facts on the proved smooth/Lipschitz domains, elementary Jordan separation, and the explicitly checked special-function identities. No numerical residual, model consensus, hidden axiom, or finite-mode truncation is evidence for the target.

## 6. Reproduction and first open arrow

Recompute the manifest hashes and byte sizes; read the exact ranges in `READING_RANGES.json`; then replay the Carleman multiplier or shifted-center frequency proof, the exposed same/opposite-normal cases, the Q_j sector/complement arguments, the stream leading terms, the Hankel loop sign, the source Fubini pairing, and the A2/A4 algebra. The packet proofs and this report give the necessary formulas. `INTEGRITY.json`, the line-numbered readback, native search raw return, append-only memory entries, and the frozen report hash provide the audit trail. There are no numerical computational claims requiring executable numerical certification.

Exactly one first open target arrow remains:

**The complete source condition for the preselected unit plane wave ⇒ no surviving complete filled comparison cell or strict nested annulus can carry the actual second zero wall.**

CHECKPOINT
