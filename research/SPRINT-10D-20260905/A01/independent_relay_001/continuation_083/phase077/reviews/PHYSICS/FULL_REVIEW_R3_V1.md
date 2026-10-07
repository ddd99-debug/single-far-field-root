# Independent nonauthor physical review of frozen R3 v1

Terminal verdict: CHECKPOINT.

**Scoped finding:** no gap found in the assigned frozen statement/proof. The capped repair, source ambiguity and nonphysical-germ conclusions are correct within their stated diagnostic scope. No correction is required for the reviewed bytes. This finding is not verification-service acceptance, is separate from R1's classification, and does not cover the later RAY_REPAIR author work.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Requested gpt-6-astra/ultra, backend identity UNVERIFIED. No verifier, model session, descendants or new reviewer-author calls were used. The original inverse problem remains UNRESOLVED.

## Exact scope and read binding

The two assigned files were read completely and matched the lead's hashes:

| File | SHA256 |
|---|---|
| R3/STATEMENT_V1.md | e5691a835f886dbe7e332ed2edef9c2bc6b972564eff33694ea4b15dbade49f5 |
| R3/PROOF_V1.md | 33ba835e14fcb17319758b93c05313e3242b1d32a56d65d3682ae1e6e53c455b |
| R3/shell_exact_test.py | 3e0f6c127661102e823176141a9832affa3fddc9f032c781602ce2d8f35d7554 |
| R3/shell_exact_test.log | 17cb3b8ca3e9a676f09b9eb9aa6e6195357fa2a64dadb63a300b7e34132ab1da |
| R3/FAILED_ATTEMPTS.md | 601696ec0ed59eebd7c7798521185dc37e97a57e37db6cb82bf7fb41a8dd9e61 |

The last three were also fully read. Machine-readable bindings are in R3_INPUT_BINDING.json. PROOF.md, FOLLOWTHROUGH_RAY_REPAIR.md and ray-localization tests were not read; their existence in a file listing is not mathematical exposure or review.

The audited result concerns an interior finite material segment M with two true material-face portions and an artificial cap. For physical use, both original fields must be defined through a neighborhood of closure(M), as expressly assumed in Section 2. Merely knowing M lies in a hidden pocket without checking its boundary would not establish that hypothesis. The cap carries the actual two Cauchy traces of the original fields; it is not automatically another sound-soft wall. These restrictions are kept throughout.

## 1. Complete Cauchy relation and Green conditions

The first branch has value zero on Gamma1, value g=U1-U2 on Gamma2, and value a on Sigma. Its normal derivative is q on Gamma1, q+h on Gamma2 and b on Sigma. Thus (t,r) in the explicitly defined Cauchy relation is precisely the stated interior realization condition. Conversely any realizing v gives U1=v and U2=v-delta with exactly those two-branch traces. This equivalence is interior only and correctly contains no exterior physical-response claim.

The outward normal of M is consistently used. Green's identity with a homogeneous phi vanishing on the true faces removes the value-of-phi terms on those faces but not its normal trace there. Applying it to U1 yields (3.4); applying it to U2, whose Gamma1 value is -g, yields (3.5). Both cap value and cap normal terms remain. At an interior resonance the same calculation still holds; no single-valued interior DtN is introduced.

If Sigma is empty and phi vanishes on all of partial M, the two individual face moments vanish. Their sum alone is weaker. This step is correctly restricted to the cap-free geometry; it is not carried over to the half-shell. Standard piecewise-smooth Green integration applies to the finite smooth faces and their edge sets; no integral over an edge is required for these C2 fields.

## 2. Cap-free common eigenfunction ambiguity

Two cap-free realizations with identical delta have the same increment in both branches. The increment solves Helmholtz, vanishes on Gamma1 because the first branches do, and vanishes on Gamma2 because the second branches do. Hence it belongs exactly to E_k(M). Conversely every such common increment retains the difference and both zero-face conditions. This permits no independent choice of the two face-normal changes.

When full cap Cauchy data are fixed, the common increment also has zero value and normal trace on the cap. The stated local continuation conclusion is justified on any open smooth cap patch under the given extension/connected-domain assumptions. It is a fluid-data condition on a cut through material bookkeeping, not an imposed Neumann condition on a true sound-soft wall.

For the smooth closed source calculation, L_y Phi_k(x,y)=-delta_x(y). Green's identity gives

    -phi(x) = -integral_partialM Phi_k(x,y) partial_n phi(y) dS_y

for an interior evaluation point, and zero for an exterior point. Thus S_k(partial_n phi)=phi inside and zero outside, with the signs in (4.2) correct. In a representation W=p-S_k q, adding this density changes W by -phi inside M and zero outside. For nonzero phi, the resulting represented field violates zero material extension, and the unchanged exterior field retains its old physical normal derivative. The altered density therefore cannot be interpreted as an independently changed physical wall response. This conclusion explicitly keeps all other sources fixed and does not exclude coordinated geometry/source changes.

## 3. Full-shell obstruction and radial checks

For w/r, direct differentiation gives L(w/r)=(w''+k^2 w)/r. On the inner sphere the outward normal of the shell is -e_r; on the outer sphere it is +e_r. The frozen difference traces

    g(a)=1/a, h(a)=1/a^2,
    g(b)=-1/b, h(b)=1/b^2

and eigenfunction normals -k/a,-k/b are correct. Multiplying by the respective areas produces the exact face moments -4pi k,+4pi k. Their sum vanishes but either separately fails. Consequently no interior pair, including a nonradial pair, can realize the prescribed difference with the opposite zero spheres: the single radial test already contradicts the necessary Green condition.

The resonant feasible radial family and relation a q_a-b q_b=-kD are correct. In the nonresonant formula, U1 has numerator A sin, U2 has numerator -C cos+(A-D)sin, and the outer zero condition gives A=D+C cot(theta). Differentiating at the zero faces yields exactly (5.6). These checks do not assert a complete classification of nonradial eigenspaces.

The shell is explicitly not an admissible original construction; retaining both complementary regions would give disconnected exterior. The incompatibility is an auxiliary interior countertest, not an obstacle-uniqueness theorem.

## 4. Volterra half-shell repair

The integral I is strictly positive for a>0 and b-a=pi/k, so c=k/I is finite and nonzero. Differentiating the Volterra convolution gives w(a)=w'(a)=0 and

    w''+k^2w=-c sin(k(r-a))/r^2.

For Y=-log(1+z), Y'=-1/(1+z), Y''=1/(1+z)^2, and

    (1-z^2)Y''-2zY'=1.

The radial contribution of A=w/r is therefore exactly canceled by the angular contribution of c phi Y. Both constructed branches solve Helmholtz. At b, the kernel sine equals sin(k(t-a)), and w(b)=-(c/k)I=-1. This proves the inner zero condition for U1 and outer zero condition for U2.

The face-normal formulas (6.6) are correct. On the inner face the derivative is -ckY/a. On the outer face A'(b)=w'(b)/b+1/b^2 and delta'(b)=1/b^2; those terms cancel when differentiating U2=U1-delta, leaving w'(b)/b-ckY/b. Keeping this cancellation is necessary to get the actual selected outer normal source.

The fields are smooth on a neighborhood of the entire closed northern half-shell, including the circular edges, since a>0 and that neighborhood stays away from z=-1. The piecewise boundary is a deliberate truncation and is not promoted to a complete smooth obstacle wall.

## 5. Every cap trace and its sign

On the equatorial cap the outward normal is -e3. There partial_n r=0, partial_n z=-1/r and Y'(0)=-1, so partial_n Y=+1/r. Thus the values A and A-delta and the two equal normals c phi/r in (6.7) are correct; g=delta and h=0 there. The radial test phi has zero normal derivative on the cap but generally nonzero value.

The cap area element is r dr dvarphi. Each cap Green term is consequently

    -2pi c integral_a^b phi(r)^2 dr = -2pi cI = -2pi k.

The first branch's outer-hemisphere contribution is +2pi k. The second branch's leading negative inner-hemisphere contribution is also +2pi k. Each is exactly canceled. No cap normal or value was deleted: the value terms happen to vanish for this radial test because partial_n phi=0, while the full cap values themselves are still explicitly supplied.

This repairs the interior decomposition on a different, capped domain. It does not repair the impossible full-shell decomposition. The full-shell radial test is not a zero-trace eigenfunction of the capped domain, and the author expressly avoids claiming an inherited Dirichlet resonance there.

## 6. Local germ cannot be a physical bounded-obstacle field

The Volterra formula extends analytically for every r>0. Together with the angular factor it defines each branch on R3 minus the closed negative axis (including the origin), with a logarithmic singularity as z approaches -1 whenever sin(k(r-a)) is nonzero. Subtracting the smooth radial delta does not remove that coefficient in U2.

The continuation argument is valid for an arbitrary connected open exterior G_D. Removing a ray cannot disconnect such an open set in R3: begin with a compact polygonal path inside G_D; perturb any ray-collinear segments within its positive-distance tubular neighborhood and detour the finitely many resulting ray intersections inside small balls contained in G_D. A ball minus a line or ray is path connected. This gives a path in G_D with the ray removed between any two points there. No simple connectivity of the obstacle exterior is assumed.

If a physical field agreed with either formula on a nonempty exterior open set, analytic continuation on this connected ray-deleted exterior would give equality in a far ball near a negative-axis point. Choose that point beyond the bounded obstacle with sin(k(r-a)) nonzero. The physical field is smooth and bounded in a smaller ball around it, whereas the explicit formula diverges along approaches off the axis. This is a contradiction. The proof therefore excludes even local agreement with a physical total-field germ, without relying on a far-field decay estimate or an assumed incoming-wave change.

This strengthens the rejection of physical promotion of this particular explicit example. It is not a no-separator theorem for actual hypothetical pairs: their fields need not have this formula or singular ray.

## Diagnostic replay and preserved failures

The permitted installed interpreter replayed shell_exact_test.py with exit code 0. Parsed output agrees with the frozen author log. The replay checks the polynomial angular identity, the explicitly supplied trace coefficients, cap-moment signs and 16 exact rational radial cases. Several signs enter the script as constants from the proof; the script alone does not derive them. The independent differentiation and Green calculations above provide that missing analytic check. The Volterra integral identities and ray-continuation argument are likewise checked as proofs, not inferred from the replay.

Raw replay and the exact command/exit/equality record are in R3_INDEPENDENT_REPLAY.stdout.json and R3_REPLAY_STATUS.json. The author's failed SymPy import is preserved in its bound FAILED_ATTEMPTS.md; this reviewer did not rerun that failed import or install anything.

The four mathematical failed extensions in Section 7 are justified: deleting caps gives a false general obstruction; common eigenfields do not alter the incompatible cosine boundary data; nonradiating source ambiguity is not a physical loading freedom; and the half-shell germ cannot be promoted to the original physical problem. No genuine error in v1 was found, so no rejected reviewer version or artificial repair is invented.

## Evidence level and first original open arrow

The capped Cauchy relation is a necessary complete-data test and an interior-only sufficiency statement. The exact half-shell demonstrates why dropping cap terms fails. Both are complementary route diagnostics, outside the planned R1 main fresh scope unless separately selected and verified. This audit must not be reported as a Rethlas service verdict, nor inherited by later R3 work.

Exactly one first original arrow remains:

    an arbitrary hypothetical actual same-data pair
      -> realization or exclusion of a complete attached separator
         with its actual cap Cauchy response, complete zero wall,
         smooth one-sided material and connected exterior.

No nonendpoint admissible obstacle or original-pair contradiction follows yet. Original status remains UNRESOLVED. No reviewer-authored new carrying theorem is added.

## Reproducibility

Check R3_INPUT_BINDING.json, read both frozen v1 documents completely, repeat the radial, angular and Green differentiations above, and run the recorded installed-interpreter command. Use R3_STATUS.json and R3_CHECKSUMS.sha256 for exact scope and output hashes. The later RAY_REPAIR materials require their own review and are excluded here.
