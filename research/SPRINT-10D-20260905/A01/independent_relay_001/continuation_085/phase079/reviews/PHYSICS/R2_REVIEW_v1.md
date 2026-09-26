# C085 R2 frozen-proof independent physics review

RH_MODE=RETHLAS_ONLY. Role=NONAUTHOR PHYSICS REVIEWER. Exposure=HISTORY_AWARE. Required gpt-6-astra/ultra; effective backend identity UNVERIFIED. No descendants or independent-verifier service calls were made.

## Exact binding

The following entire files were read and their SHA-256 hashes matched the lead's freeze:

- `phase_079/tasks/R2/STATEMENT_v1.md`: `26ad16c330f27768e7cb226c07fcf1aa4cdc16c075bd805cc566454e07f55891`.
- `phase_079/tasks/R2/PROOF_v1.md`: `b898c879f791f664efa824ae431c38400daefc1d3a6a6d83cbe806796016be72`.

The carrying proof actually inspected was `staged_continuation/terminal_stage_20260926e/carrying_inputs/C084_PROOF.md`, SHA-256 `370428f00c154a295a1dec410c5f60f766768982c1e081c28d5fff967daae93b`. Its complete fixed-obstacle foundation F and complete B4 foundations were read separately without output truncation. Other C084 modules are not necessary for R2's selected implication. No C084 verdict or structured return was used as evidence. The Martin primary-source text, particularly Section II definitions, was read; it is contextual and contributes no black-box premise to this review.

Before receiving this proof, I had independently derived the exact interior-resonance density-gauge test in INITIAL_JUDGMENT.md. Root and R4 clarified the distinction between actual-field realization and physical-density identification. I had not read R2's derivation at that stage. This review is independent of R2's authorship, not pristine blind or statistical independence.

## Assessment

The selected scoped theorem is supported by the frozen proof and its explicit fixed-domain foundation. I found no unsupported mathematical implication within its stated conclusions. No substantive proof repair is required before a separately authorized independent-verifier submission.

The original inverse-obstacle problem is still unresolved. The theorem states that a hypothetical equal-data pair loses equality after a suitably placed common small ball is added. It makes no deduction that equality was impossible before the addition. That distinction is essential and is explicit in both frozen files.

## Reconstructed dependency chain

### 1. Complete original-domain Green functions

For each complete original D_j the source z is in its actual connected exterior. The boundary loading -Phi(.-z) is smooth on every physical wall. The fixed-domain inverse in C084 foundation F is an invertible Fredholm perturbation with the exact outgoing sphere DtN. It does not assume absence of interior eigenvalues of D_j. Subtracting a smooth collar extension of arbitrary Dirichlet data converts the problem to that same inverse with a bounded right-hand side. This justifies the continuity invoked by R2 for point-source loadings, including differentiated source parameters and smooth far fields.

This carries every original component. There is no Green kernel for only C substituted for the full D_j kernel, and there is no attempt to solve a moving-domain family through the old foundation. The only moving object is the new sphere, controlled separately by an explicit operator inverse.

Smoothness of H_j across x=z is legitimate: H_j solves a source-free problem whose wall data depend smoothly on z, whereas the diagonal singularity was removed exactly as Phi. On any compact source set a positive wall clearance controls the source derivatives. For joint analyticity, these bounds combined with interior analytic estimates for x give factorial bounds for mixed derivatives on smaller product balls, so the product Taylor expansion cited in Section 1 is justified. The smoothness of the wall need not be analyticity of the wall. Analyticity is asserted only at interior source/evaluation points.

### 2. Reciprocity and its normalization

The bilinear Green identity uses two outgoing point-source Green functions. Both values vanish on every old wall, so there is no omitted old-wall term. The leading outgoing terms cancel in the unconjugated outer Wronskian. Small spheres recover the source evaluations and yield G_j(x,z)=G_j(z,x), with no complex conjugation.

For a remote source r theta, the leading incident field is exp(ikr) exp(-ik theta.x)/(4pi r). The fixed boundary-to-solution map applies to this expansion in the appropriate smooth trace norm. Comparing the resulting response using reciprocity gives

    b_j(theta,z)=U_j(z,-theta)/(4pi).

This b_j is the far field of the FULL point-source Green function, including its free-space part. Using only the scattered Green far field here would change both the flux relation and the perturbation constant; the frozen proof does not make that error. Auxiliary directions in this kernel identity do not become extra measured incidences in the constructed physical experiment.

### 3. Punctured flux and strict positivity

With Phi=e^(ikr)/(4pi r), the local constant term is c_j=ik/(4pi)+R_j. The punctured-domain outward normal on the inner sphere is -partial_r. Direct multiplication gives

    integral_(r=epsilon) conjugate(G_j) partial_n G_j
        = 1/(4pi epsilon)+conjugate(c_j)+O(epsilon).

Thus its imaginary limit is -k/(4pi)-Im R_j. The outer limit is +k||b_j||_2^2, and the zero-wall contribution vanishes. The identity

    Im R_j+k/(4pi)=k||b_j||_2^2

has the correct sign and normalization. As a calibration, for empty D_j one has R_j=0 and b_j(theta,z)=exp(-ik theta.z)/(4pi), whose squared L2 norm is 1/(4pi); both sides agree exactly.

Strict positivity is not an unsupported energy assertion about the two-wall source difference. If b_j were zero, Rellich and continuation in G_j minus {z} would annihilate the full Green field despite its 1/(4pi r) singularity. Removing an interior point in dimension three preserves connectedness by local spherical detours. This also applies when z is a wall point of the other obstacle but is strictly inside G_j.

### 4. Exposed patch for arbitrary original geometry

The geometric proof is sound without assumptions on the filled union. Distinct one-sided regular open obstacles have a nonempty strict material difference in one direction; otherwise equality of their closures and one-sided regularity would give equality of the open sets. After the permitted label swap, D_2 intersect G_1 is nonempty. Consequently E is a proper nonempty relatively open subset of connected G_1, so its relative boundary contains a point x*. A component of the complement of the closed union cannot have a boundary point in an open ball missing that union. Since x* lies in G_1, it must therefore lie on the physical wall of D_2. It cannot be in the interior of D_2 because it lies in closure E.

An original wall half-chart small enough to lie in G_1 has a connected fluid half. That half meets E and is contained in the open common fluid, hence lies entirely in the same component E. This gives the strictly exposed physical patch needed for the one-sided limit, including nonnested pairs, many components, and arbitrary permitted topology.

The wall trace and mixed reciprocity give b_2(.,z)->0 in L2 as z approaches x* through this half-chart. The other b_1 tends smoothly to its nonzero source response at x*. Subtracting the flux formulas gives precisely the positive limit in Part 1 of the statement. Only the imaginary part of R_1-R_2 is assigned a finite boundary limit; the proof does not require either real diagonal regular part to remain bounded near its own wall.

The resulting nonzero analytic function R_2-R_1 cannot vanish on an open part of connected E. The common physical U also cannot vanish on an open part because its coefficient-one incident term remains at infinity. Choosing a center where both factors are nonzero is valid in every prescribed open O. No claim that either factor is pointwise nonzero everywhere is made.

### 5. The exact new-sphere operator and all-mode control

With q(z+a eta)=sigma(eta)/a, the sphere layer has the exact scaling a integral G_j sigma. The boundary equation V_(j,a)sigma=U_j(z+a xi) therefore has the stated factor a, not a^2 or a^-1.

The proof explicitly obtains

    V_(j,a)=V0+a c_j P+E_(j,a),
    ||E_(j,a)||_(L2->H1)<=M_Z a^2.

The singular-kernel remainder is Lipschitz in |xi-eta| with size and first radial derivative O(a^2). The chord distance is Lipschitz and has bounded tangential weak derivative off a null diagonal. Hence the resulting integral kernel and its weak xi derivatives give bounded L2-to-L2 maps by direct Cauchy-Schwarz, with the required norm. The smooth H_j contribution has the same estimate uniformly on compact source sets.

The full spectral formula V0 Y_lm=(2l+1)^-1 Y_lm proves the L2-to-H1 isomorphism. The Neumann argument is then on the complete L2 space; it is not a finite harmonic truncation. The first two displayed density coefficients use only degrees zero and one because those are the first Taylor coefficients, while the remainder controls every remaining degree in L2.

Substituting the trial expansion into the exact equation leaves an H1 residual O(a^2). Applying the uniformly bounded H1-to-L2 inverse gives the L2 error O(a^2) in sigma. This is sufficient for the later O(a^3) far-field bound; no unproved stronger pointwise density remainder is needed.

Uniformity is only over a fixed compact Z contained in E. The constants and permitted radius may deteriorate as Z approaches a wall. The proof first uses a wall limit to establish nonidentity, then chooses an interior z, then selects a small radius. It does not interchange those limits or require a uniform radius at the wall.

### 6. Actual density, all walls, and legal geometry

The correction vanishes on every original wall because the full Green function does. Equation (4) imposes zero trace on the entire added sphere. Its scattered remainder is outgoing and the plane coefficient is unchanged. Exterior uniqueness therefore already identifies the constructed field as the actual physical field on D_j union B_a(z).

The separate claim that q is the actual sphere normal derivative is also valid here. The newly added ball is deliberately chosen nonresonant. The interior expression U_j-S_jq has zero Dirichlet trace and solves homogeneous Helmholtz, so it is zero. The explicitly offered cube Poincare restriction ka<pi/2 is sufficient even without importing the exact first ball eigenvalue. With the ball-to-fluid normal, the zero-extension distribution is +q dS, consistent with the physical normal source. Thus the gauge counterexample in INITIAL_JUDGMENT does not apply: the only sphere whose density is identified has a controlled small radius, while no inverse of an original-obstacle first-kind operator is assumed.

A compactly contained ball has a slightly larger spherical collar inside each connected exterior, so paths can be detoured around it. The new exterior remains connected. The new boundary is a disjoint smooth sphere plus every old smooth wall. Adding a ball disjoint from both old obstacles cannot erase their original material difference. Both admissibility and distinctness are preserved.

Hidden common-fluid components are not used as equality domains. The kernels and physical solves are defined on each full individual exterior; only the chosen center and ball are required to lie in E. All changed responses on retained old material are automatically included in G_j and its regular return R_j.

### 7. Second order and finite-radius conclusion

At theta=-d the full Green far field is U_j/(4pi), so the exact response is the bilinear integral -a/(4pi) integral U_j sigma. No conjugation belongs in this expression. The order-a density correction has mean -16pi^2 c_j U_0, whereas its degree-one part integrates to zero. Multiplying by the incident-field Taylor series yields

    f_(j,a,z)(-d)-f_j(-d)
       =-a U_0^2+4pi a^2 c_j U_0^2+O_Z(a^3).

The Cauchy-Schwarz bound on the controlled L2 errors makes the remainder a uniform scalar inequality, not merely a formal expansion. Equality of the original fields in E cancels the leading -a U^2 and the universal ik a^2 U^2 terms. The remaining coefficient is 4pi U^2(R_2-R_1), as stated.

At the selected center this coefficient A is nonzero. Choosing a small enough that M a<=|A|/2 proves separation for every sufficiently small positive finite radius. It is stronger than a nonzero derivative at an unphysical limiting object, while remaining a statement about a changed background.

## Hostile outcomes and repair assessment

- Interior resonance of either original obstacle does not break the fixed-domain solver or the small-sphere inverse.
- An arbitrary freely prescribed layer density is not silently treated as physical; the controlled new sphere has an exact equation and a justified normal-response identification.
- No finite-mode equality, artificial homogeneous enclosure, missing cap, hidden-fluid equality, or deleted common background enters the argument.
- The point-source flux positivity is for a single actual Green field; it is not applied to a signed compact source.
- The proof's constants survive the free-space Green and small-sphere scaling checks.
- No mathematical repair is required. The last proof line refers to a companion calibration script that was not yet present in R2's directory at this review's first read. That script is expressly noncarrying. This is a minor artifact-reference issue, not a proof gap; its eventual exact path should be recorded if it is delivered.

## First unsupported implication and terminal effect

Within the selected frozen scoped statement: no unsupported implication found after this reconstruction.

The first unsupported implication toward the original problem is exactly the one rejected in PROOF_v1.md line 167: failure of equality after a common background addition would imply failure before that addition. Neither the frozen statement nor its proof asserts this implication. Additional information connecting the modified-background experiment to the unchanged original one would be needed for a terminal uniqueness proof.

Review recommendation: the exact frozen scoped statement and proof may proceed to the separate independent verification gate. This recommendation is not itself a verifier result or acceptance of the original theorem.

## Reproducibility and evidence

Recompute the two frozen hashes; read the entire statement and proof; reconstruct equations (1), (2), (4), (5), (8)--(10) using the normalizations above; check the complete fixed-domain foundation from the bound C084 proof. No numerical residual, script output, or prior favorable verdict is used. The native theorem search for the Green/second-order claim returned no directly applicable theorem; its raw output is saved in R2_SEARCH_RAW.json and native memory. The proof therefore stands on its explicit derivation and carrying fixed-domain PDE foundations.

Terminal verdict: CHECKPOINT
