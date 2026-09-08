# Verification of M10_exposed_cluster_v1

Run_id: 20260908T142310Z_0f9f7ec5d89e

Terminal verdict: PROVED.

Native verification verdict: correct.

RH_MODE = AUDIT_RH. This is a scoped independent audit of the supplied markdown theorem and proof. Allowed history was limited to the supplied statement/proof, this workspace's verification instructions, the required skills, and explicitly retrieved standard-theorem sources. The proof's author-history declaration was preserved in input_proof.md but was not adopted. No continuation_002 or author-side prior verification was consulted. The independent geometry reviewer received a fresh bounded packet and ran with gpt-6-astra / ultra. The local verifier configuration specifies the same pair.

## Theorem statement and hypotheses

The frozen target is reproduced in input_statement.md. It concerns a finite family of pairwise distinct bounded open obstacles in R^3 with smooth one-sided boundaries and connected individual exteriors, their coefficient-one fixed-plane-wave exterior Helmholtz fields, outgoing scattered parts, and their physical zero extensions. From a global linear relation with every supported complex coefficient nonzero, the claimed conclusion is a nonempty proper coefficient zero-sum subset whose complement also has zero sum. Both parts have at least two members.

The three claimed consequences are linear independence of any two or three members, the two-pair form of any fully supported four-member relation, and extremality in the real convex hull. No equal-data assumption is used in the main proof.

## Dependencies and proof assessment

The geometric proof constructs a local coincident exposed group while remaining inside one deliberately omitted obstacle's exterior. The finite-frontier perturbation is valid for arbitrary smooth coincidence sets and needs neither analytic boundaries nor finitely many global arrangement cells. The final sufficiently small ball has two connected sides; geometry_audit.md gives a direct Hessian estimate proving each side is star-shaped. The root independently checked that estimate.

On the group's common interior side, the complementary exterior fields sum to zero. Those fields are analytic across the whole ball, so their sum vanishes on the exterior side and then throughout the unbounded common exterior component. Two applications of the fixed-plane-wave normalization at infinity prove the two coefficient sums. This is a complete argument under the supplied hypotheses.

No computational or numerical evidence was used. No formal proof or Lean axiom audit is claimed. Acceptance rests on the reconstructed deductions and applicable standard PDE facts, not author-side verification or reviewer agreement.

## Sequential deductions

### 1. 1. Exact statement / hypothesis extraction

- Finite positive integer m; k>0 real; real unit d; fixed p(x)=exp(ik d dot x), hence |p|=1.
- D_j pairwise distinct bounded open sets with smooth one-sided embedded boundaries; each G_j=R^3\closure(D_j) connected.
- U_j=p+u_j^s solves Helmholtz on G_j with Dirichlet data zero and outgoing scattered field.
- W_j=U_j on G_j and zero on closure(D_j); global supported relation with all c_j nonzero complex.

1. The exact statement matches the supplied target.
2. Conclusion is a proper coefficient zero-sum partition, with no equality-of-far-fields assumption.
3. The explicitly open four-term arrow is outside this target and cannot be promoted by this audit.

Critical errors: none. Gaps: none.

### 2. 2. Dependencies

1. Connected open subsets of Euclidean space are locally path connected, so connectedness implies path connectedness.
2. One-sided smooth charts place each boundary point next to nonempty interior and exterior open sides; no boundary point is interior to closure(D), giving D=int closure(D). Closed embedded boundary follows the stated smooth-boundary hypothesis.
3. Constant-coefficient Helmholtz is elliptic with analytic coefficients; real and imaginary parts of its solutions are real analytic. The identity theorem gives continuation of zero along any connected open domain.
4. For outgoing exterior Helmholtz fields in three dimensions the exterior radiation expansion gives uniform O(r^-1). With real k,d the plane wave has modulus one, so no nonzero multiple has this decay.

Critical errors: none. Gaps: none.

### 3. 3. Geometric exposed-patch lemma / definition of G_infinity

1. The finite union of bounded obstacle closures is compact. Outside a sufficiently large ball, all G_j coincide with the full exterior region, which is connected in R^3.
2. The open intersection therefore has exactly one unbounded component G_infinity, containing the full exterior of that ball. Components of an open subset of R^3 are open.

Critical errors: none. Gaps: none.

### 4. 3. Geometric exposed-patch lemma / distinctness and path

1. If both D_l\closure(D_i) and D_i\closure(D_l) are empty, openness yields D_l subset int closure(D_i)=D_i and conversely, contradicting distinctness.
2. After swapping indices as needed, D_l intersect G_i is a nonempty open set. Its point q lies outside closure(G_infinity) because it is in the open interior D_l.
3. The connected open G_i is path connected, and contains a sufficiently distant point x in G_infinity. A continuous path from q to x therefore meets boundary(G_infinity); every point on the path, including the meeting point p, remains in G_i.

Critical errors: none. Gaps: none.

### 5. 3. Geometric exposed-patch lemma / boundary coverage

1. A point of closure(G_infinity) cannot be in any D_j, since each D_j is open and disjoint from G_infinity.
2. A boundary point off every boundary(D_j) would consequently lie in every G_j. A small ball about it lies in their intersection.
3. That ball meets G_infinity and is connected, so belongs to the same component, contradicting that its center is a boundary point of the open G_infinity. Hence at least one original boundary passes through p.

Critical errors: none. Gaps: none.

### 6. 3. Geometric exposed-patch lemma / common graph cylinder

1. Because p belongs to G_i, the initial neighborhood and a smaller cylinder may be chosen with closure inside G_i.
2. Every boundary not containing p is closed and can be excluded by one common shrink, since there are finitely many obstacles; those obstacles are exterior near p, not interior, by p in closure(G_infinity).
3. A vector outside the finite union of planes perpendicular to the remaining normals is transverse to all sheets.
4. The implicit function theorem supplies a common sufficiently small cylinder in which every remaining boundary is one graph t=f_j(y); one-sidedness fixes its interior side.
5. Continuity and f_j(0)=0 permit the horizontal shrink making |f_j|<h/4. A nearby G_infinity point has |t_0|<h/2. For any selected graph, one endpoint +/-3h/4 is strictly on its interior side over the whole disk.

Critical errors: none. Gaps: none.

### 7. 3. Geometric exposed-patch lemma / graph-coincidence frontier avoidance

1. Each equality set Z_jl is relatively closed because f_j-f_l is continuous.
2. The relative frontier of a closed set equals that set minus its relative interior; it is closed with empty interior and therefore nowhere dense.
3. A finite union of such closed nowhere dense sets has open dense complement. The horizontal section of G_infinity at t_0 contains a neighborhood of y_0, so y_* can be selected in that section and in the dense complement.
4. If y_* is in Z_jl, avoidance of the frontier places it in the interior of Z_jl and the pair agrees on a neighborhood. If y_* is outside Z_jl, continuity gives a strict fixed ordering on a neighborhood.
5. There are finitely many pairs, allowing a common neighborhood on which all these coincidence and separation statements hold. This does not presume any global finite-cell structure or analyticity of the boundaries.

Critical errors: none. Gaps: none.

### 8. 3. Geometric exposed-patch lemma / first exit and exposed group

1. The vertical segment remains inside the chosen cylinder and G_i; its initial point is in G_infinity and endpoint is in an obstacle interior.
2. The first parameter outside the open G_infinity exists, is strictly after the start, and lies on boundary(G_infinity). All preceding segment points lie in G_infinity.
3. Boundary coverage places the exit at a graph height, and the finite pairwise dichotomy makes all graphs at this height identical near y_*; all remaining graphs are separated from it.
4. A sufficiently small ball about the exit lies inside the cylinder and meets only that coincident group. A smooth embedded hypersurface has such small local balls with two connected sides.
5. For each member of the group the preceding segment is exterior, forcing every group's interior to be the same opposite side. For every other obstacle, absence of boundary in connected B and an exterior point force all of B into that obstacle's exterior.
6. The preceding side B_out is contained in the open intersection, is connected and meets G_infinity, hence is contained in G_infinity.
7. The group is nonempty. Index i is excluded because the whole cylinder is in G_i, proving the group is proper. The lemma's properties all follow.

Critical errors: none. Gaps: none.

### 9. 4. Coefficient theorem / total coefficient sum

1. Outside a ball containing all obstacles, every W_j=U_j=p+u_j^s, so the stated relation equals (sum c_j)p+sum c_j u_j^s=0.
2. Finiteness gives |sum c_j u_j^s|<=C/r for large r. Since |p|=1, |sum c_j|<=C/r, and r tending to infinity gives sum c_j=0.
3. For m=1 this contradicts the supported nonzero coefficient, so the theorem is vacuous there. For m>=2 pairwise distinctness supplies the geometric lemma.

Critical errors: none. Gaps: none.

### 10. 4. Coefficient theorem / continuation of V_J

1. On B_in every W_j for j in I is zero by its definition; for j in J all of B lies in G_j, so W_j=U_j on B.
2. Consequently V_J=sum_{j in J}c_j U_j vanishes on the nonempty open B_in and is an analytic Helmholtz solution on all of the connected ball B.
3. The identity theorem gives V_J=0 on B, hence on B_out.
4. The same formula defines an analytic solution on G_infinity, since that domain lies in every G_j. It vanishes on the nonempty open B_out subset G_infinity, so it vanishes on this entire connected domain.
5. G_infinity contains the full exterior of a large ball. The previous modulus-and-decay argument gives sum_J c_j=0; subtracting from the total gives sum_I c_j=0.
6. Both index sets are nonempty by the lemma. A singleton cannot have zero coefficient sum because every supported c_j is nonzero; each set therefore has at least two members.

Critical errors: none. Gaps: none.

### 11. 4. Optional equal-far-field shortcut

1. Under the explicitly additional hypothesis of equal full complex far fields, U_j-U_l equals the outgoing scattered-field difference and has zero far field.
2. Rellich uniqueness gives zero outside a large ball, and unique continuation gives equality on G_infinity; disconnected other components of the common exterior are not invoked.
3. For j,l in J both fields are analytic on B and agree on B_out, so their germs agree throughout B.
4. A representative field from J cannot vanish on a nonempty open subset of B: continuation first on B and then on G_infinity would contradict its incident-wave normalization.
5. Thus V_J=(sum_J c_j)U_* vanishing on B_in forces sum_J c_j=0. This paragraph is conditional and supplies no premise to the preceding proof.

Critical errors: none. Gaps: none.

### 12. 5. Consequences / support sizes two, three and four

1. A relation supported on one coefficient is impossible by the total-sum argument. Remove zero coefficients before applying the theorem to any larger support.
2. For support two or three, two nonempty zero-sum parts each of size at least two are impossible, proving linear independence.
3. For four supported coefficients the two part sizes must be two and two. Relabeling yields c_2=-c_1 and c_4=-c_3 and the displayed a,b representation.
4. The argument imposes no restriction on the nonzero complex ratio a/b, as the proof correctly states.

Critical errors: none. Gaps: none.

### 13. 5. Consequences / convex extremality

1. After removing zero weights, a proposed convex representation has supported real coefficients -1,theta_1,...,theta_r with theta_j>0 and total positive weight one.
2. A nonempty subset excluding -1 has strictly positive sum. A subset including -1 has zero sum only if its selected positive weights sum to one; positivity forces selection of every remaining weight.
3. Thus no nonempty proper coefficient zero-sum subset exists, contradicting the theorem.
4. For the real convex hull (finite convex combinations), failure to be extreme would yield a nontrivial finite convex representation by other family members after collecting the weight on W_0 and dividing by its positive complement. This justifies the stated equivalence.

Critical errors: none. Gaps: none.

### 14. 6. Actual obstruction remaining after this attack

1. For an equal-data pair, Rellich uniqueness makes its field difference vanish outside a sufficiently large ball.
2. A Dirichlet solution extended by zero generally has a boundary-supported distributional Helmholtz source, so the resulting difference is not supplied as a global homogeneous analytic solution.
3. Therefore the manuscript does not claim a unique-continuation argument for the global zero extensions, nor deduce pair equality from the four-term formula.
4. The displayed four-term-to-pair-equality arrow is explicitly left open and is not a gap in the scoped coefficient-partition theorem. Larger proper zero-sum partitions do not themselves give shorter global extension relations.

Critical errors: none. Gaps: none.

### 15. 7. Reproducibility and hypothesis-use audit

1. The proof is analytic and geometric, with no numerical or formal certificate claimed. Its local graph construction and two infinity estimates are reproducible directly from the stated hypotheses.
2. Regular openness ensures an exterior/interior difference; one-sided smoothness gives graph charts and side control; connected individual exterior supplies the path avoiding one chosen obstacle; boundedness supplies the common far region.
3. Fixed coefficient-one incident wave and outgoing decay determine coefficient sums. Nonzero supported coefficients yield the minimum part sizes. Pairwise distinctness ensures the needed unequal obstacles for any support.
4. Homogeneous Dirichlet data is not needed by the central coefficient argument once the defined zero extensions and analytic exterior normalized fields exist; this is a redundant restriction for this scoped proof, not a missing inference. Unit norm of d is compatible with the plane-wave Helmholtz field.
5. The historical M8_three path is expressly excluded as a premise and was not consulted.

Critical errors: none. Gaps: none.

## External reference checks

No external paper was explicitly cited by the proof; nevertheless its standard PDE dependencies and the named optional Rellich step were searched through search_arxiv_theorems first, then checked using the built-in web search and primary mathematical source texts. Missing or irrelevant retrieval results were treated as retrieval failures, not as evidence of false mathematics.

### R1. 2. Dependencies; 4. continuation of V_J

Lemma 9 treats -div(a grad u)-(omega^2 epsilon+i omega sigma)u=0 on a smooth bounded domain, with a real symmetric uniformly positive definite, epsilon positive bounded, sigma nonnegative bounded, analytic coefficients, frequency away from the Dirichlet spectrum, and real H^(1/2) boundary trace. Here use a=Id, epsilon=1, sigma=0, omega=k, on any sufficiently small interior ball with first Dirichlet eigenvalue exceeding k^2; apply to real and imaginary parts separately. This local application makes an arbitrary-domain Helmholtz solution analytic. Theorem 4.6 concerns connected open domains and H^2_loc solutions of uniformly elliptic operators with real C^1 symmetric principal coefficients and bounded complex lower coefficients; a_ij=delta_ij, b_i=0, c=k^2 fit exactly. No boundary smoothness of G_infinity is required.

Alternatively e^(kt)u(x) is harmonic on the four-dimensional local product because Delta_x u+k^2u=0. Harmonic real analyticity and restriction at t=0 give the stated local analyticity directly. Identity continuation on connected domains applies to complex-valued functions componentwise.

Sources: [Alberti and Capdeboscq, On local non-zero constraints in PDE with analytic coefficients](https://arxiv.org/pdf/1501.01449) (Section 2, Lemma 9; equations (1)-(3),(11)); [Pohjola, An Inverse Boundary Value Problem for the Magnetic Schrodinger Operator on a Half Space](https://arxiv.org/pdf/1209.0982) (Section 4.3, Theorem 4.6).

Rejected retrieval candidates:

- 2307.00744 Lemma 3.2 concerns fractional polyharmonic operators, not Helmholtz analyticity.
- 1705.00815 Lemma 3.8 is a boundary Cauchy uniqueness lemma with Lipschitz-domain and trace assumptions, not the claimed interior analyticity statement.
- 2007.10251 Theorem I.2 concerns a different tensor equation and boundary Cauchy data.
- Cakoni-Colton Theorem 3.2 is stated in a two-dimensional chapter; it was corroboration only, not silently applied as a three-dimensional theorem.

### R2. 2. Dependencies; 4. normalization at infinity

Outgoing means r(partial_r u-iku) tends to zero (Sommerfeld sign matching exp(ikr)). Proposition 2.8 treats H^2_loc(R^3) fields solving (-Delta-k^2)u=0 outside a ball; multiplication by -1 gives the submitted operator. An exterior field may first be smoothly cut off to zero inside a larger ball, so its H^2_loc whole-space extension changes nothing near infinity and need not solve Helmholtz inside that ball. The proposition gives u=e^(ikr)a(direction)/r+O(r^-2) uniformly. Its sphere integral expression has smooth bounded directional amplitude a, yielding uniform O(r^-1).

Finite complex linear combinations retain O(r^-1). Since p has modulus one, Ap+O(r^-1)=0 implies |A|<=C/r and hence A=0. This applies separately to the total set and J.

Sources: [Pohjola, An Inverse Boundary Value Problem for the Magnetic Schrodinger Operator on a Half Space](https://arxiv.org/pdf/1209.0982) (Equation (1.4), Proposition 2.8 and its sphere representation proof).

Rejected retrieval candidates:

- 1605.06626 Corollary 2.22 is a lower decay obstruction for vector Beltrami fields, not the required upper bound.
- 2111.12288 Theorem 5.2 concerns elastic scattering and a lower bound, with additional corner hypotheses.
- 1510.04981 Lemma A.1 concerns finite-energy scalar functions and Stokes/Brinkman spaces, not scalar radiating Helmholtz fields.

### R3. 4. Optional equal-far-field shortcut; 6. scope limitation

The retrieved Proposition 4.8 assumes k>0, a distribution on R^3 solving (-Delta-k^2)u=0 outside a ball, and surface L^2 norm squared tending to zero; it concludes zero outside the ball. It does not directly assume only equal far fields. For an outgoing difference with zero full complex far field, Proposition 2.8 gives O(r^-2), so its squared surface integral is O(r^-2) and tends to zero. A smooth cutoff supplies a whole-space distribution if needed. Theorem 4.6 then continues zero only within the connected open G_infinity.

On B, fields from J extend analytically and agree on B_out, so they agree on B. Their common germ cannot vanish on an open subset without contradicting normalization at infinity. The optional shortcut is correct and is not used in the no-equal-data proof.

Sources: [Pohjola, An Inverse Boundary Value Problem for the Magnetic Schrodinger Operator on a Half Space](https://arxiv.org/pdf/1209.0982) (Proposition 4.8, Proposition 2.8, Theorem 4.6).

Rejected retrieval candidates:

- 1901.08703 Lemma 10 uses a two-dimensional upper-half-plane rough-surface Neumann problem; it is not the present domain or dimension.
- 1807.08151 Theorem 2.3 concerns vector Beltrami flows and star-shapedness assumptions, not the scalar Rellich theorem.

All accepted references were checked for operator sign, dimension, complex-valued solutions, connectedness, regularity, radiation convention, and localization. In particular, the common exterior need not have a globally smooth boundary, and the interior analyticity step never treats a zero extension as a global homogeneous Helmholtz solution.

## Findings

Critical errors: none.

Gaps: none.

First unproved or false line within the scoped theorem and its consequences: none.

The Dirichlet boundary condition is unused by the central coefficient proof once the stated exterior fields and zero extensions exist. This makes it a redundant restriction for this scoped argument; no missing boundary-uniqueness step is required.

## Scope limitations

The audit does not promote the original inverse problem or eliminate four-member circuits. Exactly one first open arrow remains in the broader route described by the submission:

    a(W_1-W_2)+b(W_3-W_4)=0 for four physical members
        => one pair is equal.

The manuscript explicitly leaves this arrow unproved. It is outside the theorem being verified, so its presence is not a proof gap in M10. The coefficient partition alone does not imply a shorter global extension relation.

No canonical control state, frozen source, Git branch, other workspace, Device B state, publication, or Goal status was modified. STATE_DELTA.json records the isolated audit result and zero canonical mutations.

## Reproducibility

1. Read input_statement.md and input_proof.md in their given order.
2. Compare each deduction with statement_checks.json and the sequential reconstruction above.
3. Check the independent local geometry, especially graph frontiers, first exit, side orientation, and the small-ball estimate, in geometry_audit.md.
4. Consult reference_checks.json for precise source assumptions and specializations. reference_search_raw.json preserves the actual theorem-search and web results, including rejected matches.
5. Check the native memory channels in ../../memory/20260908T142310Z_0f9f7ec5d89e/. statement_checks and reference_checks contain all checks; failed_checks distinguishes retrieval mismatches from mathematical failures.
6. Validate verification.json against ../../schemas/verification_output.schema.json using the native validation tool. Its strict rule accepts exactly when both issue lists are empty and repair_hints is empty.
7. CHECKSUMS.sha256 lists SHA-256 digests for this run's produced files and the final memory-channel files. Paths in that manifest are relative to the current verification workspace; recompute them with PowerShell Get-FileHash -Algorithm SHA256.

The manuscript text was transcribed from the user message with normalized line endings. Its historical relative path remains a historical pointer in the source text and was not accessed.

