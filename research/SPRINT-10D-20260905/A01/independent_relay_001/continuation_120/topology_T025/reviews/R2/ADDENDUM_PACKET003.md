# ADDENDUM_PACKET003 — same independent NONAUTHOR R2

Task: C120 / c018_topology/T025, complete review_packet003.
Context: continuation of the same R2 nonauthor context; no descendants.
Requested model/effort: gpt-6-astra / ultra. Hidden backend and global queue: UNKNOWN.
Terminal verdict: CHECKPOINT.
Service status: NOT_SUBMITTED.
Formalization status: NOT_FORMALIZED.

## 1. New-object findings

I read the entire new object, including all nine mathematical files, BINDING.json and SOURCE_BINDINGS.json. I assessed the statements and complete proofs together, not just the correction list. FIRST_REPORT.md remains frozen at SHA-256:

38ff9ffed91f07af354c9e052610ffe14407dbed87fba7d59dca58fdd72933a7

**A: correct at the declared same-axis prolate original-plane scope.** No unsupported carrying implication was identified in packet003. The physical plane, full farfield, focal L2 realization, all-order bounds, both endpoints, support identification and confocal contradiction still form a complete argument.

**B: correct at the declared exact shell-sign compatibility scope.** No unsupported carrying implication was identified in packet003. The new explicit energy/mass pullback and Eulerian gauge are mathematically consistent with the rank calculation, the actual normal derivatives and the strict tensor sign. The exact eigenfields belong to the full spatial eigenspace even though they are constructed within its invariant axial sector.

**My packet002 corrections and interpretation qualifications are resolved by the new authored text.** I found no new carrying gap, counterexample, widened target, weakened physical premise, or additional unproved conclusion introduced by these changes. No further R2 mathematical repair is requested for this frozen packet.

These are independently reassessed findings on the NEW byte-bound object. My first report's conclusion is not a premise for them. This is not service acceptance, formal verification, root adjudication or a general SC/CB result.

The R2 review assignment is complete. First open arrow: **this byte-bound packet003 review -> lead's normal closeout/adjudication**. This is an operational handoff, not a missing step in either scoped proof, and does not request a retry of a denied service.

## 2. Exact input binding and change audit

The new BINDING.json SHA-256 equals the value supplied in the dispatch:

5b592c2d3c77cc7aee8f1c65eb3c270d68e29092ca4a12b64ac122f10fd312ac

All ten file entries in that binding match both byte length and SHA-256. The whole eleven-file packet is recorded in PACKET003_BINDINGS_INITIAL.json and checked again at freeze. In particular the statement and complete proof bindings are:

| File | SHA-256 |
| --- | --- |
| STATEMENT.md | 1d8874572caa717a5800e5010ed0b95e8f4709ba53cb440ac40b947eb03635ab |
| STATEMENT_A.md | 1cc062d8efbe6f3f72f1cd5cf49e41b106f60a6cf95d59b5135b6dcd46870d11 |
| PROOF_A.md | 218a9cba90f23869177a7a1613830a4234b6acb015c0e6783c618244838d3c23 |
| PROOF_B.md | a628fcfe84af17e93de851b42f7277e456fc699db0250b1759dff2536c7b6247 |
| DEFINITIONS_AND_INTERFACES_B.md | 46ff4e53f56ee4e87f8825a8d41c9af30e6bcd0bf6d7f34a0828f80b3611f57c |
| EXACT_SEED_B.md | adfd9706e727664e2042ade03ee0ab16bb17f0fccf0a927cce03baf689068e9d |
| ENDPOINT_DETAIL_A.md | f07918748753b080aaaea42f993fb55ac706d01ff5d4bb236a89c106c6fc1650 |
| DEPENDENCIES_AND_DELTA_A.md | 34dbe3881a0a653b64a999412dfa4debbd5ddb09f672351839d6c2a557e68547 |
| DEPENDENCY_SCOPE.md | cc289d50af5fee1c24653ec998f165e57c72eb69f666c701fdc318ecc5fc49ca |

SOURCE_BINDINGS.json has SHA-256 2695381ea99e9fa7d8b0f68d739874120d19974cf86e705881341c29881791a8.

The supplied exact changed-text record has SHA-256:

1ee21d994f6a11eae0ef24643373c461e5a552a4bcc8e2ea640978dc640f2694

I checked all nine old/new source transformations against the actual packet files and my original packet002 input hashes. Exactly seven mathematical files changed; STATEMENT_A.md and ENDPOINT_DETAIL_A.md are byte-identical. Every old_lines/new_lines array in the supplied change record equals the corresponding complete decoded file text, and its old/new hashes match the actual bytes. All change hunks were returned without truncation after the initial oversized raw-record return. The script and actual output are retained as PACKET003_INPUT_AUDIT.py and PACKET003_INPUT_AUDIT.actual.txt; PACKET003_TEXT_COMPARISON.json records the checks.

The byte differences are evidence of what changed, not mathematical proof. Conversely, all earlier review artifacts listed in the original CHECKSUMS.sha256 still match their hashes. The original checksum manifest itself is also separately bound and unchanged.

## 3. Resolution of each previous finding

| Previous R2 finding | New exact location | Independent decision |
| --- | --- | --- |
| Wall symmetry alone does not imply tensor/data symmetry | DEFINITIONS_AND_INTERFACES_B.md:11; PROOF_B.md:98 | Resolved. Both wall and q must now be invariant about e3; the round one-variable formulas expressly assume axial q. |
| “Round shells fail” exceeded the demonstrated seed | PROOF_B.md:138 | Resolved. The claim is restricted to the supplied degree-0/3 seed and includes a complete parity/orthogonality proof. |
| H_l undefined and unused M0 display unspecified | EXACT_SEED_B.md:31,37 | Resolved. H_l=j_l+i y_l is explicit; the unused M0 claim is removed rather than used as an unstated physical interface. |
| Actual mass/energy operator should be explicit | PROOF_B.md:49-54 | Resolved. Both pulled forms and the unitary fixed-L2 conjugation are displayed with the correct Jacobian powers. |
| Eulerian versus transported derivative/gauge needed a precise boundary | PROOF_B.md:72 | Resolved. Physical L2 normalization, zero-boundary Reynolds term, skew kernel projection, analytic rotation and fixed seed rescaling are explicit. |
| Stale file count and statement/proof navigation | DEPENDENCY_SCOPE.md:3; DEPENDENCIES_AND_DELTA_A.md:3; PROOF_A.md:216; STATEMENT.md:5 | Resolved. Nine files and the exact A statement/proof/endpoint paths are identified. The old all-files-byte-identical wording is corrected. |
| Positivity prose must not become an impossibility theorem for all future identities | PROOF_B.md:140 | Resolved. It now limits the assertion to the particular M-sign test and expressly disclaims that broader inference. |

The old counterexample q=1+omega_1 on a sphere no longer contradicts the corrected tensor assertion: it fails the newly explicit hypothesis that q be invariant about e3. That qualification does not restrict the actual B construction further; its domain AND selected eigenfields were already axial.

For the new round-seed explanation, an arbitrary field in the complete seed space has boundary normal equal to a degree-0 constant plus a degree-3 spherical harmonic, with arbitrary complex coefficients. The square terms are even under omega -> -omega. Their product with each coordinate integrates to zero. The cross term is degree 3 and is orthogonal to degree 1. Thus F=0 for the entire eight-dimensional seed, not merely its axial two-dimensional slice. Tangentiality gives trace C=0, so trace M=-F_z=0 and positive definiteness is impossible at this seed. The newly supplied proof establishes exactly the revised claim; it says nothing about every other concentric shell.

These corrections were present in the frozen authored packet before my review. I made no edit to the packet and supplied no carrying replacement patch.

## 4. Reassessment of A's complete proof

A's statement still fixes k>0, d, coefficient-one p, f>0 and a>1, and compares each material's own sound-soft exterior response. No hypotheses or quantifiers were changed. The last-line navigation change does not substitute the B statement for A.

The normalized operator and radial equation retain their matching signs. The regular angular domain is complete in the actual axial symmetry sector. Its min-max estimate supplies every high degree, while the regular endpoint equation and Wronskian show S_n(+/-1) is nonzero. Projection of exp(if xi eta) therefore retains both endpoint phases and a nonzero incoming coefficient for every n. The outgoing branch has conserved positive flux f, so neither its real-axis value nor its logarithmic coefficient B_n can vanish.

The focal-density estimate still chooses X for a desired exponential rate before sending n beyond its X-dependent threshold. Positive Volterra comparison gives the growing Legendre lower bound, with no illicit uniformity over X. The ordinary fixed-body DtN estimate controls H_n'/H_n through the physical metric and Sobolev norms; it is not a moving-domain inverse. Together with the radial Wronskian it gives arbitrary-exponential decay of d_n.

I rechecked the role of the separately bound endpoint supplement: zero regular endpoint flux bounds the eta derivative by a polynomial in n, giving a uniformly Lipschitz summed density. The exact Newton potential log((xi+1)/(xi-1)) supplies a common majorant at BOTH poles. The logarithmic limit can therefore be projected by dominated convergence for each fixed n. It yields every boundary coefficient, and completeness plus fixed exterior uniqueness identifies the explicit line-source field with the physical scattered field on the entire own exterior.

The compact-interior complex ODE estimate and coefficient decay imply analyticity of h on the open segment. Nonzero h then has full closed essential support. Translation carries the forced factor exp(i z0). Its complete farfield is the stated Fourier transform under the packet's exp(ir)/r convention; equality on real observation directions suffices for entire-function and moment uniqueness. The support endpoints recover z,f without entering an opponent's solid.

For the remaining common-focus pair, a high angular degree has lambda_n>f^2 b^2. The positive radial energy identity forces its double-zero-wall projection to vanish, contradicting the original plane's incoming part. Thus size also agrees. No numerical bound, finite modal truncation, shared-wall construction or general radial conclusion enters this chain.

First unsupported carrying implication in A: none identified on this new complete object.

## 5. Reassessment of B's complete proof and changed interfaces

### Actual operator and gauge

The new forms are the correct pullbacks of physical Dirichlet energy and mass: with v=u composed with Phi_theta, energy is a_theta(v,v) and physical L2 mass is m_theta(v,v)=integral J_theta |v|^2. Setting w=J_theta^(1/2)v makes that mass the fixed L2 norm. Substituting J_theta^-1/2 w into the energy gives exactly the form now printed. The multiplier is uniformly positive; the energy's principal matrix is uniformly elliptic. Smooth small diffeomorphisms and analytic parameter dependence preserve the fixed H01 domain and compact resolvent. The displayed construction consequently concerns the actual Laplacian on the changed shell.

The complete seed exclusion is still supplied: the finite exact recurrence covers degrees through 6 and the radial energy excludes EVERY degree >=7. The resonant degrees are 0 and 3, with full dimension eight and axial dimension two. Restricting to the invariant axial operator gives an isolated rank-two contour, while permitting the other spatial modes. There is no claim that the full eigenspace stays two-dimensional.

At the seed K is scalar, so differentiating a frame rotation cannot change the first derivative of its restriction matrix. The sigma derivative of the diagonal difference is nonzero because the l=0 interval branch is constant and the l=3 branch has strictly negative centrifugal-potential derivative. The eta off-diagonal derivative is nonzero, and the diagonal eta terms vanish. All epsilon projected derivatives vanish by angular orthogonality/parity. Thus the printed Jacobian rank gives a genuine real analytic solution sigma(epsilon), eta(epsilon), not a small residual. Dilation by sqrt(lambda(epsilon)) gives exact eigenvalue 1 and is stationary to first order.

The newly printed Eulerian gauge is valid after this construction. The derivative of a physical inner product has the Reynolds boundary term integral h u_i u_j, which vanishes because both traces are zero. Kernel components of the Eulerian derivatives therefore form a skew matrix. A real analytic orthogonal change of basis removes it at zero; fixed positive seed-norm scalings preserve the zero projections. This operation alters no physical plane amplitude and remains inside the exact common eigenspace.

### Cauchy response, remainder, and sign

The unchanged first-derivative loads follow from actual inner boundary motion, with the correct shell/material-normal sign: -gamma P1 and -gamma P1 P3, and zero outer loads. P1 P3=(3/7)P2+(4/7)P4; all three forced degrees are nonresonant. The gauge removes the only possible added axial kernel components. Constancy of the radial Wronskian gives t_l=1/(b^2 phi_l(b)), including its sign.

The outer wall, its normal, area and the final dilation are stationary to first order. Hence the written q_u and q_v expansions are actual normal derivatives. The uniform finite-order elliptic estimates for the analytic family provide the asserted boundary C1 Taylor remainder; the full nonlinear fields have not been replaced by their finite first derivatives.

For the axial real fields, substitution in the corrected tensor formula gives c' for q_u+i q_v equal to -K<0, while F_z'(q_u)=-P<0. The signs use t1,t2>0, the exact ratio t1/t2 and beta/|alpha|, without numerical estimates. Fixing tau>0 with 2tau K+tau^2|R|<P, before choosing small positive epsilon, makes c>0 and -2c-F_z>0 for u_epsilon-i tau v_epsilon. The C1 remainder justifies this strict conclusion for exact surfaces and fields.

The full shell stress and derivative Green identities remain unchanged and retain the reversed inner shell normal. They transfer F and C, hence M, between the two actual material walls of the SAME eigenfield. The physical exterior flux formula is likewise unchanged: it gives the necessary radiation sign for q_i[p], not a converse.

### Scope of the resulting object

The construction is an actual nonspherical radial shell with strict nesting, positive graphs, connected complete walls and connected exteriors. It imposes axial symmetry, not a common equatorial reflection. It constructs selected genuine eigenfields within the complete eigenspace, not a claim describing every eigenspace vector. It does not require proof that both individual walls are separately nonspherical.

Removing the unused M0 display does not remove a needed hypothesis from B: B never claimed the original-plane outer Cauchy equality. That physical equality is still explicitly unproved. The free tau remains an eigenfield choice for the existential sign countertest, not a freely controlled physical q_B[p]. Therefore the construction defeats the stated universal sign-only incompatibility, without producing an original-plane matched pair.

First unsupported carrying implication in B: none identified on this new complete object.

## 6. Computation, dependency and exposure limits

No new mathematical computation or replay of the exact rational tests was performed. The deterministic input audit only reads text/bytes, hashes them and prints their diffs. The seed polynomial expressions and angular integrals previously checked exactly are unchanged; those existing algebra outputs can support only those unchanged identities, not acceptance of the new operator/gauge prose. I checked the latter directly as above.

No new external theorem, paper, numerical scattering result, continuation, optimization, or sweep was used. The standard smooth elliptic/trace, compact spectral perturbation and real analytic implicit-function dependencies remain the same, now with the actual mass convention explicit. Historical provenance and worldwide novelty remain separate from correctness; no historical corpus or worldwide priority audit was made.

I saw no peer report, root note, external author-result label file or service verdict. Permitted packet text still contains historical source/author attributions, which are not acceptance premises. No optional historical source was opened. No memory/search/service denial was retried. No Goal/Git/GitHub/account/database/install/model-test action or child-context dispatch occurred.

PACKET003_READ_EXPOSURE.md records the complete read boundary and the recovery from the initial truncated combined display. PACKET003_REQUEST_LOG.json records actual tool activity. ADDENDUM_PACKET003_FREEZE.json binds this new report, its evidence and the complete packet003 input set; CHECKSUMS_PACKET003.sha256 binds only the new addendum artifacts. The original FIRST_REPORT, original freeze and original checksum manifest are preserved.

No requests or descendants remain pending for R2.

