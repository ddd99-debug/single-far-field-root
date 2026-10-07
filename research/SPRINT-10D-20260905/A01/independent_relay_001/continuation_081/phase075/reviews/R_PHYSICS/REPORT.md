# C081 nonauthor physics review of B4

Terminal verdict: **CHECKPOINT**.

This is a bounded nonauthor mathematical review, not a native verifier response. The selected B4 necessary-condition theorem has no critical error or genuine proof gap identified in this review. The original fixed-incidence obstacle problem remains unresolved. One scope gap was identified in supporting B3 Lemma 4; it does not affect B4 or B3's main theorem.

RH_MODE=RETHLAS_ONLY. Role: fresh-context nonauthor physics reviewer. Configured model: gpt-6-astra/ultra; effective backend identity UNVERIFIED. Unified stage start: 2026-09-26T02:08:36Z. Review source manifest captured at 2026-09-26T02:41:43Z. Exact completion UTC is in REVIEW_STATUS.json.

## Scope and actual exposure

I read the common review brief, the complete B4 STATEMENT.md, PROOF.md and CARRYING_FOUNDATIONS.md; then phase013 S.md and only Section 6 of phase013 P.md; then the complete original input and B4's two computational sources and outputs. I subsequently read the complete supporting B3 PROOF.md. This order is disclosed; I do not claim pristine blindness or that the original input was my first exposure. No author result, author check, verifier verdict, B4 historical search narrative, or other prior proof was used as a premise. The author references to phase010 are not a substitute for my reading of the complete supplied carrying foundations.

READ_MANIFEST.json records every source file, its SHA-256, and the exposed portion. For phase013/P.md its full-file hash binds the source, while only Section 6 was displayed/read. B4 source hashes are:

- STATEMENT.md: `8efdb59604763d60518923a32153459b732c249a47658f7914bdf3f20e60aa05`.
- PROOF.md: `02ec90eaff48476561aaffd66c6f04d53fd749f7970d771a8af9fa6fa2514389`.
- CARRYING_FOUNDATIONS.md: `a628f01cab6efeddb9d38bc2a651ab164d36bc1b0f923dc4f3ab0a423a2b04fa`.
- Supporting B3/PROOF.md: `7946dd88a1fe8b9a79c459fbefb04dad7d885fa5b1d7337e45104c1f75327a80`.

Process disclosure: I made one actual native memory_init call at the start under the inherited memory requirement, targeting the existing supplied problem_id. That is a write outside the assigned review directory and was promptly disclosed to the lead; no further native memory writes were made. All review artifacts and rerun outputs are inside this R_PHYSICS directory. No author/canonical file, Git state, Goal, service, environment or installation was changed. No nested agent, model session, mathematical search service or verifier was launched by this reviewer.

## Reconstructed carrying argument

### 1. Arbitrary distinct obstacles give a nonempty bounded open defect

One-sided smoothness makes each obstacle regular open. If D1 were contained in closure(D2) and D2 in closure(D1), their closures and then their interiors would coincide. After a possible swap there is therefore an actual ball in D1 minus closure(D2). Such a ball lies in G2 and cannot meet closure(E), where E is the unbounded component of G1 intersect G2. Hence Omega=G2 minus closure(E) is nonempty. Both obstacles are bounded, so the outside of one sufficiently large ball is contained in E. Thus Omega is bounded.

This uses neither connectedness of the solids nor a nesting relation, generic intersection, transverse contact, nor a regular artificial boundary.

### 2. Every part of boundary(Omega) has zero U2 trace

The set-theoretic inclusion boundary(Omega) subset boundary(G2) union boundary(E) is correct. A point away from both physical walls cannot belong to boundary(E): locally it either lies in a solid or lies in a connected ball in G1 intersect G2; in the latter case any intersection with E puts the whole ball in E.

At a point of boundary(G2), the original physical zero trace applies. At a point of boundary(E) lying in G2, that point must lie on boundary(D1). A sequence from E approaches it; Rellich gives U1=U2 on E, and U1's continuous own-wall zero trace gives U2=0 at the point. At common physical-wall points the own-wall trace of U2 suffices.

Crucially, this does **not** assert equality inside a bounded common-fluid pocket. A hidden branch of boundary(D1) lying strictly inside Omega is not designated a zero wall; U2 is simply its own smooth physical solution through that branch when the branch lies in G2. Hidden pockets and such internal branches remain part of the defect. The proof needs zero only on the actual boundary of Omega. Crossing and tangent original walls cause no omission.

### 3. The trapped component is global

The zero extension W of U2 into closure(D2) is Lipschitz on every fixed enclosing ball: only first weak derivatives are extended, the trace jump is zero, and the original smooth wall has a finite chart cover. Original normal-derivative surface sources in second derivatives have not been deleted.

For a connected component V of Omega intersect {U2 != 0}, every boundary point either lies on boundary(Omega) or is an interior zero of U2. Thus W vanishes on its whole boundary. An open connected nonzero component is path connected. Any path in the global physical nonzero set from V to outside Omega would cross its zero boundary within G2. Therefore V is itself a GLOBAL component of {x in G2: U2(x) != 0}. Unique continuation and the unit plane at infinity prevent U2 from vanishing on the nonempty open Omega, so there is at least one such V.

### 4. Rough cutoff and H_0^1 are valid without a collar estimate

Lipschitz W and its whole-boundary zero values give |U2(x)| <= C dist(x,boundary(V)); the physical gradient is bounded on the enclosing ball. For the cutoff chi_epsilon, supported where the distance is at least epsilon, the collar E_epsilon={dist<2epsilon} has volume tending to zero for every bounded open V. This uses only continuity of measure and the fact that every interior point has positive distance from the complement.

On the cutoff layer, |U2 grad chi_epsilon| <= 2C and |J| <= 2C^2 epsilon. Consequently the extra squared gradient error is at most 4C^2 |E_epsilon|. The other H^1 errors vanish by dominated convergence. Compactly supported H^1 approximants can be mollified inside V. This proves U2|V in H_0^1(V) on arbitrary such V. The weak Dirichlet identity follows by density.

No smoothness, finite perimeter, finite number of components, normal derivative trace on an artificial boundary, or O(epsilon) collar-volume estimate enters. In particular, the proof does not treat a zero extension as a homogeneous Helmholtz solution across its zero wall.

### 5. Current, phase and the actual plane at infinity

The compact test chi_epsilon x_l in div J=0 gives the claimed mean-current identity because the cutoff error is O(|E_epsilon|), not a surface integral. The real-analytic scalar J dot d cannot vanish on an open V: in connected G2 that would propagate everywhere, contrary to J dot d=k+O(1/r). The uniform first-derivative outgoing estimate supplied in F3 is sufficient, and k is positive. Continuity plus zero mean then forces both signs in V.

For a hypothetical global phase phi on V, the compact test chi_epsilon atan(phi) is legitimate. On each compact support U2 is bounded away from zero and phi is smooth. The right side tends to zero by bounded atan and the same layer estimate. The left side is dominated by |grad U2|^2 and has nonnegative limit |U2|^2|grad phi|^2/(1+phi^2). Thus phi is constant. Continuing Im(exp(-i alpha)U2)=0 through G2 contradicts the original traveling plane along x=c d+R e, e perpendicular to d: the limit would require sin(kc-alpha)=0 for every real c.

This uses the exact coefficient-one incident plane and the decay of only the scattered part. It is not an argument for standing-wave incidence. The local argument one-form has integral 2pi times an integer around every closed loop. Vanishing of all these periods would construct a smooth single-valued phase by path integration; therefore some period is nonzero. Critical zeros and arbitrary topology are allowed. The conclusion does not exclude the physical existence of vortices.

### 6. Multiplicity, overshoot and finite count

Real dependence of Re U2 and Im U2 on V would give a constant complex phase, already contradicted. They therefore span two real Dirichlet eigenfunctions at k^2. The overshoot follows exactly: |s2|<=1 would give q=U2/p_d with |q-1|<=1 and q!=0; hence Re q >= |q|^2/2 >0. Its principal argument provides the forbidden phase lift.

For the count, two orthonormal real eigenfunctions on each V extend by zero into H_0^1(Q). Distinct supports give vanishing cross gradient products even if their boundaries are irregular. Only their quadratic-form energies are used; they are never asserted to be eigenfunctions on Q. Orthogonality to all cube modes with energy <=k^2 forces a strictly higher Rayleigh energy, proving 2N <= the stated count including multiplicity. The argument applies to every finite collection before concluding finiteness, so it is not circular.

For any individual bounded global component of a single field, the same whole-boundary and cutoff reasoning applies directly. If the final sentence is read as asserting finiteness of *all* bounded global components of that one field, add the short observation that |s|<1 sufficiently far away, so all such components lie in a common large ball. This is a useful explicit extension, not an obstruction to the stated componentwise theorem.

## Checks against the old scope and actual computations

Phase013 S.md part 3 and P.md Section 6 require a smooth bounded whole-zero chamber. Their current and arctangent-phase mechanism is prior material. B4's substantive new carrying step is obtaining the canonical defect from an arbitrary pair and using a Lipschitz zero extension plus distance cutoffs directly on its global nonzero components. It removes the old chamber-boundary regularity premise; it does not newly establish the original scattering uniqueness alternative.

I copied both exact-arithmetic scripts to this review directory, ran them with the permitted installed interpreter, and retained stdout and generated JSON here. Both completed without assertion failure. The reproduced JSON hashes equal the supplied author JSON hashes byte for byte:

- rough_cutoff_test.json: `cb6ab8843b2196ee4517ff84d6317258dbe39de1baf12121ad701856c633e32c`.
- cusp_geometry_test.json: `9122017b834fd1dec0c6dac48b0f875038ed40db4c92cc7eb31022e1d453ab13`.

The rough-domain script proves exact finite inequalities for an auxiliary geometric family. Its collar is {dist<epsilon}, while the proof cutoff uses {dist<2epsilon}. These are compatible after rescaling, but naming that convention would avoid a minor ambiguity. Neither script supplies a scattering pair or any numerical evidence for original equality. The cusp example uses actual individually admissible ball geometries but expressly does not assert same data. Its rational square differences support the displayed cusp inequalities; the analytic no-inward-ray argument correctly shows failure of a Lipschitz defect boundary.

Reproduction, from the generation workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/reviews/R_PHYSICS/rough_cutoff_test.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_075/reviews/R_PHYSICS/cusp_geometry_test.py'
```

## Supporting B3: one genuine scope gap and repair

B3 Lemma 4 is stated for a "true common-fluid center z". Taken literally, this includes a point in a bounded component of G1 intersect G2. Its proof first gets Green equality only for x in E minus {z}, then says "Let x tend to z through actual common fluid". The last implication is unsupported unless z lies in E; an interior point of a hidden pocket is not a limit point of E.

**Required repair:** replace the statement's center hypothesis by `z in E`, with E explicitly the unbounded common exterior. This is a missing-hypothesis/proof-scope finding, not a proof that the broader diagonal-equality claim is false. No hidden-pocket Green equality was inferred here. B3's main common-ball theorem already restricts all good centers to E, so that theorem's stated scope and its first-order splitting argument are unaffected. B3 is supporting author material, not the selected B4 submission, and its earlier carrying appendices were not independently read in this bounded review.

## First original unproved arrow and disposition

The first original open arrow is:

> Exclude the bounded global nonzero-component configuration forced above for an actual coefficient-one-plane sound-soft field, or physically realize it together with a second whole admissible wall giving an exact distinct equal-data pair.

The reduction is one-way. A phase-period loop, spectral multiplicity, backward current or even a bounded component by itself is not an admissible counterpair. Conversely, none of the proved necessary conditions contradicts the unrestricted allowed obstacle size and topology. Moving its period loop to the far exterior may cross the zero separator or a solid. The far-field plane behavior therefore cannot simply trivialize the interior period.

B4 is suitable, on this review, to be considered by the lead for a precisely scoped independent verifier submission with its carrying foundations. This review supplies no service verdict and no promotion of original alternative A or B. No critical B4 error or genuine B4 proof gap was found. The original result remains **CHECKPOINT**.
