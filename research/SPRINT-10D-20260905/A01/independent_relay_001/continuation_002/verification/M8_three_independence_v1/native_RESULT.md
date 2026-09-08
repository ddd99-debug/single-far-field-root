# Verification result

Terminal verdict: PROVED

Run_id: 20260908T134321Z_d2d065b9904a

RH_MODE=AUDIT_RH

This is an independent scoped audit of the submitted proof. The native JSON verdict is `correct`. It certifies only the stated three-extension theorem and its two corollaries; it makes no canonical project-state change.

Allowed history visibility: the current user task packet, local verifier instructions and tool configuration, and independently checked standard references. The two bounded review helpers used separate task packets and were explicitly configured as gpt-6-astra / ultra. The verifier's local configuration specifies the same model and effort. No author history or other workspace was read.

## Theorem statement and hypotheses

# No three distinct physical zero extensions are linearly dependent

Fix a real k>0, a direction d in S^2, and the coefficient-one incident plane wave p_d(x)=exp(ik x dot d) in R^3. Let D_0,D_1,D_2 be three pairwise distinct bounded open obstacles with C-infinity one-sided boundaries and connected individual exteriors G_i=R^3 minus closure(D_i). Neither the obstacles nor their boundaries are required to be connected. The empty obstacle is permitted if it is included in the admissible convention.

Let U_i=p_d+u_i^s be their physical sound-soft Helmholtz total fields, where u_i^s is outgoing in the Sommerfeld sense. Assume the full complex far fields agree at this k,d in the same normalization. Let W_i be the continuous zero extension: W_i=U_i on G_i and W_i=0 on closure(D_i).

Then W_0,W_1,W_2 are linearly independent over C as functions on R^3. Equivalently, an identity a_0 W_0+a_1 W_1+a_2 W_2=0 with complex constant coefficients implies a_0=a_1=a_2=0. In particular no complex affine line contains three distinct physical zero extensions from this equal-data class. If such a class has complex linear span of dimension two, it contains at most two obstacles.

This is a scoped structural theorem. It does not establish linear independence for four or more members, finite-dimensional span for the unrestricted family, global obstacle uniqueness, or a physical counterexample. No common-exterior connectivity between different obstacles, analytic obstacle boundary, nonzero normal derivative at every boundary point, or finite-cell arrangement is assumed.

## Verification and dependencies

All 48 numbered checks below pass. No critical error or gap was detected. This conclusion rests on the reconstructed deductions, not model consensus. The complete supplied statement and proof remain in the unchanged [run packet](prompt.md). No numerical or formal proof is claimed.

### Statement: extracted hypotheses

- k is real and positive; d in S^2; p_d=exp(ik x dot d) has coefficient one and modulus one.
- Three pairwise distinct bounded open obstacles D_i; smooth one-sided local graph boundary; obstacles and boundaries need not be connected; empty obstacle allowed by convention.
- Each G_i=R^3 minus closure(D_i) is connected and open, and contains the complement of a sufficiently large ball.
- Physical sound-soft total field U_i=p_d+u_i^s solves (Delta+k^2)U_i=0 on G_i, with zero Dirichlet trace and outgoing scattered field.
- Equal full complex far fields at the same k,d, in one normalization.
- W_i is U_i on G_i and zero on closure(D_i), continuously.

### Definitions and dependency boundary

**D1. D=int(closure D).** For any boundary point, the local exterior side is open and avoids closure D; thus every neighborhood of that boundary point contains points outside closure D. No boundary point is interior to closure D. Since D is open, D subset int(closure D); and closure D=D union boundary D. The empty case also satisfies equality.

**D2. Physical field and zero-extension regularity.** The stated continuous sound-soft zero trace is consistent with smooth boundary exterior regularity and gives continuity across the boundary. Interior analyticity, not boundary analyticity, is used. The stated local H^1 property is not needed.

**D3. H(x,s)=exp(ks)U(x) is harmonic.** On G cross R, (Delta_x+partial_s^2)H=exp(ks)((Delta_x+k^2)U)=0. Complex-valued H is handled by its real and imaginary parts. Interior Poisson representation of a harmonic function gives real analyticity; restriction s=0 gives real analyticity of U.

**D4. Analytic continuation on connected open domains.** An analytic function vanishing on a nonempty open set vanishes identically on a connected domain. This follows by the open/closed property of points with a zero analytic germ or continuation along chains of balls, and applies to each real component of complex U.

**D5. U_i is nontrivial and cannot vanish on an exterior open set.** The outgoing physical expansion gives |u_i^s(x)|<=C_i/|x| uniformly for sufficiently large |x|. For |x|>2C_i, |U_i|>=1-C_i/|x|>1/2. If U_i vanished on an exterior open set, D4 and connected G_i would contradict this bound.

**D6. Historical and paper-specific dependency boundary.** SOURCE_AUDIT.md and author search history are not premises of the symbolic proof. Earlier phase, eigenspace and volume observations are expressly excluded as dependencies. No paper-specific theorem is invoked in this section.

### lemma lem:zero-interior

**Z1. D_i subset int{W_i=0}.** D_i is open and W_i=0 there by the zero-extension definition.

**Z2. Any open O subset {W_i=0} is disjoint from G_i.** If O intersect G_i were nonempty, it would be a nonempty open subset of G_i where U_i=0, contrary to connected-domain continuation and nontriviality.

**Z3. O subset D_i.** R^3 minus G_i=closure(D_i), so O subset closure(D_i). As O is open, O subset int closure(D_i)=D_i by regular openness.

**Z4. int{W_i=0}=D_i and W_i is nonzero.** Z1 and Z3 give equality. Independent nontriviality at infinity already proves W_i is nonzero, including for D_i empty.

**Z5. Proportional nonzero extensions have the same obstacle.** W_j=c W_i with both functions nonzero implies c nonzero. Their pointwise zero sets coincide; taking interiors and applying Z4 yields D_j=D_i.

### lemma lem:boundary-matching-in-third-exterior

**B1. A ball B about x lies in G_1 and avoids boundary(D_2).** x belongs to the open G_1 and lies outside the closed boundary(D_2), so a positive-radius ball exists in their open intersection.

**B2. B lies entirely in D_2 or entirely in G_2.** For open D_2, R^3 minus boundary(D_2)=D_2 disjoint union G_2; these are open. Intersections with connected B cannot both be nonempty, since that would separate B.

**B3. W_1 and W_2 are analytic on B.** W_1=U_1 since B subset G_1; W_2=0 if B subset D_2, and W_2=U_2 if B subset G_2. Each case is analytic throughout B.

**B4. The identity makes W_0 analytic on B.** The coefficients are complex constants and a_0 nonzero, so W_0=-(a_1/a_0)U_1-(a_2/a_0)W_2 pointwise on all B. This does not assume that zero extensions are otherwise analytic across a boundary.

**B5. W_0 vanishes identically on B.** A ball about x in boundary(D_0) meets the open D_0 in a nonempty open set. W_0=0 there, and analytic continuation in connected B applies to B4.

**B6. This contradicts nontriviality on connected G_0.** One-sidedness provides exterior points arbitrarily near x, so B intersect G_0 is a nonempty open set. B5 says U_0=0 on that set; continuation in G_0 contradicts nontriviality.

**B7. Exact boundary equality and permutations.** The contradiction rules out every x in boundary(D_0) intersect G_1 outside boundary(D_2). Repeating with 0 and 2 interchanged proves the reverse inclusion. All coefficients and each exterior satisfy the same hypotheses, so all index permutations are permitted.

### lemma lem:opposite-sides

**O1. Choose one common local graph chart Q inside G_1.** At x in both boundaries, intersect one-sided chart neighborhoods and G_1, then use a smaller coordinate box for the D_0 graph. The boundary-matching lemma gives literal equality of the two boundary subsets throughout Q. The common graph separates Q into exactly two connected open sides.

**O2. Each obstacle occupies exactly one whole side in Q.** For D_0 this is its chart property. For D_2, either use its one-sided chart after shrinking or note that on each connected side, absence of boundary(D_2) makes D_2 membership constant; its one-sided property selects exactly one side.

**O3. The obstacles cannot occupy the same side.** If they did, that entire nonempty open side would lie in D_0 intersect D_2 intersect G_1. The global identity reduces there to a_1 U_1=0. Since a_1 nonzero, this violates continuation/nontriviality on connected G_1.

**O4. Opposite sides imply Q subset closure(D_0) union closure(D_2).** The two open sides are filled by the two obstacles and every graph point is on both boundaries, hence lies in both closures. This covers every point of Q; no derivative, transversality, or finite arrangement assumption is used.

### lemma lem:three-term-domain-rigidity

**R1. A=G_1 intersect (closure(D_0) union closure(D_2)) is relatively closed in G_1.** A is the intersection of G_1 with a finite union of closed subsets of R^3.

**R2. Points of A in D_0 union D_2 are relative interior points.** The containing obstacle and G_1 are open, so their intersection supplies a neighborhood in G_1 contained in A.

**R3. Every other point of A is a relative interior point.** If the point is not in either obstacle, membership in their union of closures implies membership in at least one boundary. Boundary matching inside G_1 places it on both. O4 supplies a neighborhood inside G_1 contained in A.

**R4. A is relatively open and not all G_1.** R2-R3 exhaust A. Choose a ball containing all three bounded obstacles and their closures; any sufficiently distant point is in G_1 and outside closure(D_0) union closure(D_2). Thus G_1 minus A is nonempty.

**R5. A is empty.** Connected G_1 has no nonempty proper subset both relatively open and relatively closed; R1 and R4 give the claim.

**R6. closure(D_0) and closure(D_2) are contained in closure(D_1).** R5 makes each disjoint from G_1, whose complement in R^3 is exactly closure(D_1).

**R7. All closures, then all obstacles, are equal.** Permuting the argument in G_0 gives closure(D_1) subset closure(D_0), and in G_2 gives closure(D_1) subset closure(D_2). Together with R6 all closures agree. Taking interiors and using D_i=int closure(D_i) yields equality of obstacles.

**R8. Empty obstacles are covered.** If D_1 empty, G_1=R^3 remains connected and unbounded; the same argument forces the union of other closures to be empty. No claim requiring a boundary point is invoked unless that point exists; boundary lemmas remain valid vacuously in empty cases.

### Normalization and the proportional-branch attempt

**N1. Equal far fields imply common total field outside a large ball.** For a ball containing all obstacles, u_i^s-u_j^s solves the same Helmholtz equation outside that ball, is outgoing, and has zero full complex far field by the common normalization. Rellich uniqueness applied on the exterior of the ball gives zero difference. Adding the same p_d gives equality of total fields. No connectedness of the full pairwise intersection is assumed.

**N2. A linear relation has a_0+a_1+a_2=0.** On the ball exterior all extensions equal a common field U. That field is nonzero for all sufficiently large radius by the previous |U| lower bound. Evaluating the relation there gives (sum a_i)U=0 and hence sum a_i=0.

**N3. An affine third physical member for distinct D_0,D_1 would force a proportional bounded component of G_0 intersect G_1.** This contextual implication is not needed by any lemma. It can also be checked independently: put E=D_2 intersect G_0 intersect G_1. If E were empty, on the open D_2 intersect G_0 one has W_1=W_2=0 and (1-t)U_0=0, so that open set is empty by continuation. Similarly D_2 intersect G_1 is empty. Thus closure(D_2) subset closure(D_0) intersect closure(D_1), and G_0,G_1 subset G_2. Equality near infinity then propagates U_2=U_0 on connected G_0 and U_2=U_1 on connected G_1. The affine identity gives W_1=U_0 on G_0 and W_0=U_1 on G_1. Nontriviality forces D_1 intersect G_0 and D_0 intersect G_1 empty, hence both closures and both obstacles equal, contradiction. Therefore E is nonempty. On E, U_1=((t-1)/t)U_0; continuation extends this to a component H of G_0 intersect G_1 meeting E. Since (t-1)/t is not 1, H cannot meet the exterior of a sufficiently large ball where U_1=U_0 is nonzero. Any unbounded component would meet and contain that connected ball exterior. Thus H is bounded.

**N4. Historical files and local scalar constructions are not proof dependencies.** Claims about what the parent/helper searched or placed in SOURCE_AUDIT.md or HOSTILE_TESTS.md are author-history and illustrative context, not premises. Those external local artifacts were not supplied or read. Their contents and provenance are not certified by this audit, and no step of the scoped proof depends on them. No proportional-pair impossibility or physical realization is inferred from a local scalar test.

### Scope, first open arrow, and reproducibility

**S1. The proof is symbolic and uses no numerical evidence.** Every operative step uses algebra, analyticity/continuation, one-sided boundary topology, or connectedness; no residual, graph, numerical certificate or computational claim is a premise.

**S2. No hidden normal derivative or finite stratification assumptions.** Boundary matching is obtained pointwise throughout G_i from analytic continuation. Relative openness is established independently at every point. Neither step requires a finite partition, transversality or a nonzero normal derivative.

**S3. First open arrow lies beyond the scoped theorem.** The proof only eliminates relations supported on one, two, or three distinct extensions. It makes no deduction controlling four or more extensions or the dimension of the unrestricted span. Thus unrestricted-family control remains exactly an out-of-scope open arrow, not an internal missing step.

**S4. No unsupported implication identified inside the scoped derivation.** The full chain examined so far is justified. Statements about separate future native verification/root adjudication concern workflow, and the unprovided four-term illustration is not mathematical evidence used for the present claim.

### theorem thm:three-physical-extensions-independent

**T0. The theorem statement preserves the target.** The displayed theorem repeats the supplied k,d,incidence, obstacle geometry, individual-exterior connectedness, equal far fields, definition of W_i, pairwise distinctness, all conclusions and explicit scope exclusions. No target object or quantifier is changed.

**T1. Exactly one nonzero coefficient is impossible.** Dividing the identity by that coefficient would make W_i identically zero, contrary to nontriviality.

**T2. Exactly two nonzero coefficients are impossible.** Solving for one W_i produces a nonzero scalar multiple of the other. lem:zero-interior then identifies the two obstacles, contrary to pairwise distinctness.

**T3. Three nonzero coefficients are impossible.** All hypotheses of lem:three-term-domain-rigidity hold, so all obstacles coincide, contrary to pairwise distinctness.

**T4. Linear independence follows.** A nonzero coefficient vector of length three has support of cardinality 1, 2 or 3. T1-T3 exclude all possibilities. Therefore every relation has all coefficients zero.

**T5. No complex affine line contains three distinct physical extensions.** Distinct obstacles have distinct extensions by the zero-set-interior result. If W_0,W_1,W_2 are three distinct points on a complex affine line, W_1-W_0 is nonzero and W_2=W_0+t(W_1-W_0) for a finite complex t neither 0 nor 1. This gives a nontrivial linear relation, contradicting T4.

**T6. Span dimension two permits at most two obstacles.** Three vectors in a complex vector space of dimension two are linearly dependent. If the class contained three distinct obstacles, the corresponding extensions would violate T4. Thus the number of obstacles is at most two.

### End-of-proof hypothesis and dependency audit

**H1. Every necessary hypothesis is accounted for.** Boundedness supplies points outside the union of closures. Individual-exterior connectedness supplies analytic continuation and the clopen dichotomy. One-sided local graph geometry supplies regular openness, a nonempty exterior side, and complementary sides for matching boundaries. The field equation gives interior analyticity. Plane-wave incidence and the outgoing asymptotic ensure nontriviality. Pairwise distinctness is used in the coefficient contradiction and in the contextual hidden-component check.

**H2. Unused hypotheses do not conceal a gap.** Equal far fields are used in the optional normalization and contextual hidden-component discussion, but not in the core three-term argument. Smoothness beyond that needed for one-sided graph neighborhoods and standard field regularity is stronger than the core uses. Continuity and H^1 regularity are compatible with the physical setup; no cross-boundary derivative claim is made. This valid redundancy strengthens the abstract lemma without changing the submitted theorem.

**H3. Scope of audit.** Acceptance is confined to the supplied three-member theorem and its two stated corollaries. No global obstacle uniqueness, family-size bound without a span assumption, four-or-more-member independence, counterexample, Lean proof, or canonical claim promotion follows.

## Reference checks

The proof imports no paper-specific theorem, so the conditional arXiv-first cited-paper search has no target. Standard background was additionally checked against the primary sources below. SOURCE_AUDIT.md and HOSTILE_TESTS.md are ancillary author-history or illustrative files, not premises; this audit does not certify their contents or provenance.

- [Harmonic Function Theory, second edition](https://www.axler.net/HFT.pdf), Theorem 1.27, Theorem 1.28. Harmonic functions on an open subset of R^n are real analytic. On a connected open domain, a real-analytic function vanishing on a nonempty open subset is identically zero. These are interior results with no boundary analyticity assumption. Apply harmonic analyticity on G_i cross R to the real and imaginary parts of exp(ks)U_i; restrict to s=0. Apply analytic continuation separately on connected G_i or the connected local ball.

- [Inverse Acoustic and Electromagnetic Scattering Theory](https://library.slmath.org/books/Book47/files/colton.pdf), Exterior Dirichlet equations (2-3), Radiating representation (2-5), Far-field expansion (2-7). For the three-dimensional outgoing Helmholtz scattered field, u^s(x)=exp(ikr)u_infinity(xhat)/r+O(r^-2) at infinity. The equation, sign of the Sommerfeld condition, sound-soft trace, real positive k and incident exp(ik x dot d) match. A representation on an enclosing smooth sphere also supplies uniform O(1/r) without restrictions on obstacle components. Combining with |p_d|=1 proves nontriviality.

- [Inverse Acoustic and Electromagnetic Scattering Theory](https://library.slmath.org/books/Book47/files/colton.pdf), Theorem 3.1 (Rellich's lemma). An outgoing Helmholtz solution outside an enclosing ball, with zero full far-field pattern, vanishes outside that ball. Apply to u_i^s-u_j^s at the same k. The ball exterior is connected, each difference is C^2 there and satisfies the same Sommerfeld condition, and equal full complex far fields imply zero difference pattern. The same incidence then gives equality of total fields there. Nothing asserts equality in bounded pairwise common-exterior components.

## Scope limitations and first unproved line

First unproved or false line within the scoped theorem: none identified.

Exactly one first open arrow beyond this scope: **The original equal-data physical structure excludes configurations involving four or more extensions, or otherwise controls the unrestricted family.**

This audit establishes no global obstacle uniqueness, unrestricted span dimension, independence of four or more extensions, or physical counterexample. No Lean build or axiom audit was attempted; the task is a mathematical proof verification, and the supplied proof is symbolic.

## Reproducibility and artifact integrity

1. Read the unchanged [prompt.md](prompt.md) and the [verification.json](verification.json).
2. Reconstruct the proof in its displayed order using checks D1–H3 above. In particular verify B1–B7, O1–O4 and R1–R8; these contain the critical geometric argument.
3. Inspect [statement_checks.json](statement_checks.json) and [reference_checks.json](reference_checks.json) for structured records. Timestamped raw records are in `../../memory/20260908T134321Z_d2d065b9904a/`.
4. Inspect [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd). Rellich/equal-far-field normalization is a separate contextual branch and is not needed for the core rigidity theorem.
5. Recompute each entry in CHECKSUMS.sha256 with PowerShell Get-FileHash -Algorithm SHA256 or an installed standard SHA-256 tool. Paths in that manifest are relative to this run directory. The active runtime log.md is excluded because its wrapper may append after this audit. The manifest excludes itself.

Only artifacts in the isolated verification workspace were created. Frozen sources, other workspaces, branches, control files, project claim ledgers and Goal status were not changed. No runtime, package or environment was installed or upgraded. There are no computational mathematical claims needing numerical source code or numerical raw logs; the raw evidence is the timestamped symbolic audit record.

