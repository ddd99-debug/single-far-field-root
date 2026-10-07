# R2 initial independent nonauthor review — T030 candidate002

All four submitted conclusions are justified by the frozen proof and its supplied complete C033 dependency. I found no carrying mathematical error or missing implication in this bounded reconstruction. This is an independent informal correctness assessment of the conditional theorem, not service acceptance, formal verification, a claim promotion, or a solution of CB/SC.

The initial review was completed in isolation from other T030 reviews, author working files, root opinions, the main RESULT, and verifier verdicts. The supplied frozen candidate and historical source copies were read. Historical author/status labels in those copies are disclosed in EXPOSURE.md and were never used as premises. No repair or replacement theorem is supplied.

## 1. Exact object, hypotheses, and evidence boundary

The reviewed object is `results/c018_topology/T030/candidate002/`, specifically STATEMENT.md conclusions 1–4 under all its printed hypotheses. Its statement SHA256 is `a28018696e7da1ae6df100d48ce8cfb863ac122b6d2e72f76a23157c09f8bf6b`; its proof SHA256 is `61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738`. Both match the assignment. Every one of the twelve entries in FROZEN_BINDING.json matches its actual byte length and SHA256; that binding file itself was also hashed. Hash agreement is separate from reading and correctness.

The hypotheses retain real k>0, one fixed direction d, and the coefficient-one incident plane p(x)=exp(ik d·x). Each D_j is a nonempty bounded connected one-sided smooth open material, its entire boundary Gamma_j is connected, and its own complete exterior G_j=R^3 minus closure(D_j) is connected. U_j=p+s_j is the actual sound-soft field in G_j, zero on its complete own wall; only s_j is outgoing. The materials are distinct and their full complex far fields for this same p agree. Handles, contact geometry, nesting, and bounded components of the common fluid are unrestricted within these hypotheses.

W_j is the mathematical extension of U_j by zero into its own material, V=W_1-W_2, and S is the closed distributional support of V. q_j is the actual material-to-fluid normal derivative of U_j. These definitions are essential; they cannot be replaced by free densities, independently selected Cauchy data, or physical continuation through the other material.

All thirteen files in the validation packet were read in full, including all six supplied prior files and C033_COMPLETE.md. A truncated first display of C088_R2_PROOF.md was repaired by reading lines 81–151 explicitly. HASH_AND_READ_BINDING.json records the precise ranges, display references, byte checks, and their different meanings. The original source paths listed by SOURCE_BINDING.json were not separately opened or hashed: its provenance claims were checked against the supplied copies' actual hashes, not independently against those upstream paths.

Requested runtime: gpt-6-astra, reasoning_effort=max, fork_context=false. Effective model/reasoning/backend identity is UNKNOWN; no runtime model test or configuration inspection was performed. RH_MODE=AUDIT_RH, with the restricted history visibility above. No children, theorem-search requests, external retrievals, proof-service requests, or Lean requests were issued.

## 2. Conclusion-by-conclusion assessment

| Submitted conclusion | Assessment | Carrying portions of frozen PROOF.md |
|---|---|---|
| 1. Both complete original walls lie in S | Supported under the printed hypotheses | Lines 7–21, 25–50, 56–62 |
| 2. S is nonempty, compact, and connected | Supported, including arbitrary allowed contacts and boundary-disjoint cases | Lines 13, 62, 76–96 |
| 3. No relatively open silence of q_1-q_2 on a same-side common patch, including a hidden patch | Supported; equality in hidden fluid is locally derived, never inferred from far fields | Lines 44–52, 66–72 |
| 4. An exact zero-commutator REAL compact smooth scalar is one constant on S | Supported; the real energy and complete-source steps are both needed in the printed argument | Lines 100–116 |

These are qualitative necessary restrictions on a hypothetical actual pair. None asserts a pair exists, identifies supp(LV) with both walls, proves connected interior, gives positive bridge width, or provides a quantitative correction estimate.

## 3. Independent reconstruction of the carrying argument

### Actual fields, signed sources, and all modes

Local smooth Dirichlet regularity is used only for a fixed smooth own-wall chart. A zero value trace gives an H1_loc zero extension without a value-jump source. In Green's identity the exterior domain's inner normal is -nu_j. Its boundary term is therefore +q_j times the test, so L W_j=q_j delta_Gamma_j and L V=q_1 delta_Gamma_1-q_2 delta_Gamma_2. The signs in lines 8–10 are correct.

Outside a containing sphere, every harmonic coefficient of the outgoing difference is a_lm h_l^(1)(kr). With the printed far-field normalization its far-field coefficient is 4 pi (-i)^(l+1)a_lm/k. Equality of the entire complex far field eliminates every mode. Continuation then gives equality on the unbounded common-fluid component E and makes V compactly supported. This supplies no equality on any other component.

The separate whole-space uniqueness statement in line 17 is also valid. A global homogeneous H1_loc solution becomes smooth; in each spherical mode regularity at the origin selects j_l, whereas outgoingness selects h_l^(1) outside. Their value/derivative Wronskian is nonzero for real k>0 and positive radius. Each mode is zero and completeness finishes the argument. No finite-mode truncation, eigenvalue restriction, or layer inverse enters.

Nontriviality of Re U_j on every own-fluid open set follows by interior continuation and the sequence x=(2 pi N/k)d, where Re U_j=1+O(1/N). If an actual q_j were zero on an open own-wall patch, the zero extension would be homogeneous across that patch and zero on its material half. Local continuation and connectedness of G_j would contradict this nontriviality. Exposure to E is unnecessary for this individual-source assertion.

### C033 finite boundary order: checked rather than assumed

The exact imported statement is: a nonzero real Helmholtz solution on a connected one-sided smooth graph neighborhood, smooth to and zero on that graph, has a nonzero finite-order derivative at every boundary point. No uniform order, analytic boundary, or nonzero first normal derivative is assumed. The complete source is C033_COMPLETE.md lines 31–106, SHA256 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`.

I reconstructed its weighted harmonic argument. Write X=x-y, w=s^2-|X|^2, H=integral v^2 w, I=integral |grad v|^2 w^2, and J=integral (X·grad v)^2 w, over the one-sided ball. Integration of div(v grad v w^2) gives I=4 integral v(X·grad v)w. Integration of div(Xv^2w) then gives sH'=(n+2)H+I/2.

For the Rellich vector R=|grad v|^2 X-2(X·grad v)grad v, the graph flux is -(X·nu)|grad v|^2 because the zero trace makes grad v normal to the graph. Integrating div(Rw^2), using |X|^2=s^2-w, yields exactly sI'=(n+2)I+8J+B with B=integral_graph (X·nu)|grad v|^2w^2. Thus the printed plus sign is correct. Cauchy–Schwarz I^2<=16HJ proves (I/H)' >=0 when B>=0.

For Omega={x_n>f(x')}, outward nu is (Df,-1)/sqrt(1+|Df|^2). The inward shifted center y=Ar^2 e_n, A>M+1, gives X·nu=(x'·Df-f+Ar^2)/sqrt(1+|Df|^2)>=0 on the relevant graph portion. The estimate |x'·Df-f|<=M|x'|^2/2 and the restriction s<=r-Ar^2 supply the sign for each fixed center. The argument does not assume one center works unchanged at every scale.

The pointwise positive-part weight comparisons with displacement a=Ar^2 give H_y(r/4-a)<=G(r/4), H_y(r/2+a)>=G(r/2), and H_y(r-a)<=G(r). Convexity of log H in log s therefore gives the stated dyadic ratio estimate, with factor L(Ar)=1+O(r). If F_j=log(G(r_j)/G(r_(j+1))), it reads F_(j+1)<=L(Ar_j)F_j. The factors have a finite product because sum r_j is finite. Hence G has a fixed finite-power lower bound, contradicting the bound of every order that would follow from an infinite boundary jet. The harmonic lift exp(kt)u in four dimensions preserves the smooth graph, zero trace, and hypothetical infinite-order zero. This verifies the entire finite-order dependency.

The tangent-sheet argument in C033 lines 109–119 and current lines 36–40 also closes. Its averaged vertical derivative F is smooth through the wall only as a jet device. On the open sign set g>f the intervening segment is in the genuine fluid, so the two zero values imply F=0. Every derivative of F vanishes at the accumulation point. The first nonzero homogeneous boundary jet P_m is harmonic and has P_m(s,0)=0. Since both graphs are O(|s|^2), the degree m-1 term of F is partial_z P_m(s,0), which also vanishes. The displayed harmonic-polynomial recurrence then forces P_m=0, a contradiction. No thickness or cone condition on the sign set is missing.

### The known component J and whole-wall support

Current lines 44–50 correctly use ANY one common-fluid component J where equality has first been established. At a limit of same-side coincident points with collars in J, continuity gives equal normals. The fixed common top above both graphs makes the upper common-fluid region connected; it meets one of those collars, so it belongs to this same J, even if J is bounded.

On f_2>f_1, only U_1 is evaluated at the secondary graph, where that point belongs to its own fluid. Equality from the common top and U_2's zero trace supply the zero value. The tangent-sheet lemma rules out accumulation of this sign. Exchanging indices handles f_1>f_2 using U_2 in its own fluid. Thus the coincident-patch set is closed as well as open. Connected complete boundaries give equality of both walls with the same sides, and connected materials sharing an inward collar are the same complement component. This establishes the printed J implication without extending far-field equality into hidden fluid.

For conclusion 1, if V vanished in a ball about a wall point, its source would vanish there. Any nearby point of Gamma_1 off Gamma_2 has a smaller open wall patch disjoint from Gamma_2; the source identity would make q_1 zero on that patch. The individual-source argument excludes it. Local inclusion of two smooth embedded surfaces of the same dimension gives local coincidence. On opposite material sides, one half-ball has V=U_1 in its true exterior, contradicting nontriviality. On the same sides, equality of U_1 and U_2 holds on the fluid half-ball and propagates within its component J, after which the preceding implication contradicts distinctness. The index-reversed argument covers Gamma_2.

For conclusion 3, same-side coincidence leaves an open common material half on which V=0. Local cancellation q_1-q_2=0 would make V homogeneous throughout the ball and force V=0 there, contradicting conclusion 1. On an opposite-side coincident patch, there is no common material half: V is U_1 on one side and -U_2 on the other. Even if the derivative jump q_1-q_2 cancelled, the zero-open-set premise would be absent. The proof and statement correctly distinguish these cases.

### Clopen compact separation and complete actual sources

A disconnected compact S has a binary clopen separation into two nonempty compact sets of positive distance. This is stronger than selecting an arbitrary individual component of an accumulating family. A smooth cutoff constant near each side has all derivatives zero near S. The two resulting nonzero compact H1 fields therefore have exactly the localized original wall sources and no volume or artificial-interface source.

Conclusion 1 and connectedness of each entire Gamma_j allocate the WHOLE wall to one side of the separation. If both walls are on one side, the other compact field is homogeneous and must vanish. If they are on different sides, one field has the complete single source q_1 delta_Gamma_1. There is no need to assume supp(LV)=Gamma_1 union Gamma_2; any intersecting walls necessarily occupy the same clopen side.

The correct global comparison field is sigma_1=W_1-p. It is mathematical H1_loc, outgoing outside a ball, and has precisely that single source. It equals the physical s_1 only in G_1 and equals -p inside D_1. Subtracting it from the compact localized field permits whole-space outgoing uniqueness. Compactness then makes the actual s_1 zero far away, continuation in its own connected G_1 makes it zero throughout, and its actual wall trace would force the nowhere-zero p to vanish. This proves connectedness without assigning physical scattered values through solid or replacing q_1 by an arbitrary source.

### REAL scalar localization: product, energy, and one constant

For real chi, the commutator C_chi=2 grad chi·grad V+(Delta chi)V lies in L2 and vanishes as a distribution, hence almost everywhere. The Sobolev product rule gives rho=|V|^2 in W^{1,1} and

    div(rho grad chi)=Re(conjugate(V) C_chi).

The right side is a legitimate L1 product. This identity does not multiply the singular wall distribution LV by V. Testing it with the real compact smooth chi gives integral |V|^2|grad chi|^2=0. Each zero extension is continuous, so V is continuous; consequently grad chi=0 where V is nonzero, and continuity extends this to S. Realness is used essentially in this printed identity and nonnegative energy step.

The proof next uses paths only on the connected SMOOTH original walls, not on a potentially wild support. Thus chi has one constant b_j on each Gamma_j. The exact source equation for Z=(chi-b_1)V is LZ=(b_1-b_2)q_2 delta_Gamma_2; its sign is correct. Unequal b_j would give a compact realization of one complete actual source after division. Comparing with sigma_2 produces the same contradiction as above. With b_1=b_2=b, Z is homogeneous and compact, hence zero. Continuity gives chi=b on all S. This verifies the last implication without assuming S is path connected or its interior is connected.

## 4. Exact targeted prior relation

| Supplied prior | What is already present there | Difference justified by the frozen candidate |
|---|---|---|
| C033_COMPLETE.md, lines 31–119 and 123–133 | Complete finite boundary order, tangent-secondary-sheet exclusion, two graph signs, and clopen propagation for exposed common components | Current section 4 uses the same local mechanism after equality is independently known in a selected J. The hidden case is a scope extension of that application, not a new finite-order method. |
| C097_E_STATEMENT.md lines 3–7; C097_E_PROOF.md sections 2–6 | Exposed same-side common patch rigidity for CB, with the common-height argument, both actual-fluid signs, a nearest-ball flat-jet argument, and a GL86 boundary-continuation import | Its printed statement explicitly omits a merely hidden patch. Current conclusions 1 and 3 use locally derived equality in hidden J and the supplied C033 jet module instead. GL86 is not imported into the current proof. |
| C084_R3_STATEMENT.md conclusions 1–5; C084_R3_PROOF.md lines 43–67 and 91–125 | Filled-K component allocation, a cutoff with zero commutator on the equality region, complete actual source retention, physical gluing, and the nonempty-hybrid contradiction | For connected original materials, its whole-component allocation and nonempty-hybrid assertion already imply connected filled K: two distinct filled components would allocate the two connected materials separately and permit an empty hybrid. Current conclusion 2 concerns the smaller exact support S, with whole-wall inclusion providing the new allocation premise. It neither constructs a physical recombination inside K nor changes the old method into a range theorem. |
| C088_R2_PROOF.md sections 2, 5, and 6; C088_HIDDEN_DEFECT.md sections 3–4 | Actual-source/free-annihilator distinction, global mathematical zero-extension identities, hidden-fluid sources, and rejection of hidden-only densities as complete actual normals using an open patch | Current individual-wall non-silence and complete-source contradictions preserve this distinction. The hidden common SAME-SIDE relative-source assertion concerns q_1-q_2 and uses J rigidity; it is not obtained by discarding hidden sources or declaring a free annihilator actual. |

The real weighted-energy identity and the precise conclusion that every exact real scalar localization is constant on S are not expressly stated in these supplied prior texts. Its last physical contradiction is the old complete-source mechanism. This supports the packet's restrained description as a scoped whole-wall/support refinement with an elementary real-localization addition. It does not establish worldwide or whole-corpus novelty.

S and the filled K are different definitions. For example, under the conditional pair hypothesis an open overlap of the two materials is a zero region of V and lies in K. The packet's phrase that S “can be a proper subset” must be understood as this structural distinction, not evidence that an actual distinct matching pair with such an overlap has been constructed. The explicit no-existence scope already supplies that qualification.

## 5. Errors, scope cautions, and bounded diagnostics

Mathematical errors found: none in the carrying chain for conclusions 1–4. Missing carrying dependencies found: none in that chain. No candidate bytes or hypotheses need repair on this review's findings. The calculations above expand and check the printed argument; they introduce no replacement lemma that would require treating R2 as its author.

Scope/wording cautions are separate from mathematical errors. A full read of historical prior proofs is not a certification of every unrelated statement inside them. Upstream provenance equality, historical labels, and old service status were not adopted. The real-localization clause does not cover complex multipliers, small nonzero commutators, or geometry changes. The statements make no source-support equality, uniform lower bound, positive-width bridge, or physical reachability claim.

The natural attempted extension to original uniqueness still fails at the inference that these necessary support/localization restrictions force V=0 or forbid every actual pair. The energy controls |V| times grad chi; a cutoff constant near S has zero commutator regardless of the size of V. Thus that identity by itself supplies no coercive estimate for V or for the missing original-plane matching problem. This is a bounded diagnostic of an out-of-scope extension, not a counterexample to the submitted conclusions and not a newly repaired theorem.

## 6. State/range gain, terminal use, and reproducibility

Actual physical state gain: none. Protected physical range gain: none. The result does rule out a disconnected exact support and a nonconstant exact REAL scalar localization on the support of an actual hypothetical CB difference. It does not produce a first pair or exclude a newly specified geometric class, and it supplies no nonlinear, tail, geometry, or quantitative correction bound.

First open mathematical arrow: exclude or realize an actual distinct same-fixed-unit-plane CB pair with its complete original walls, actual source normals, and all exposed and hidden fluids retained, beyond these necessary support/localization restrictions.

To reproduce this review, run BINDING_AUDIT.ps1 in this R2 directory for read-only byte checks, read the full ranges recorded in HASH_AND_READ_BINDING.json, and check the signed-source, C033 frequency/jet, J propagation, clopen allocation, and real-energy computations above against the cited frozen lines. Byte checks cannot reproduce semantic reading. No floating computation, numerical scan, model-backed search, proof service, or formal proof contributes evidence here.

R2's bounded initial review is complete. No owned child or service request is pending, and no self-close action was performed. M retains adjudication, any later exact-object service submission, and role closure. The saved initial report and its binding precede any cross-review exposure; R2 has had none.

Terminal verdict: CHECKPOINT. This is the lane/stage verdict: the scoped mathematics is supported by this review, while service acceptance, root adjudication, and the original CB/SC target are not being claimed.
