# R000 Root Adjudication

```text
PACKET_INTEGRITY = PASS
RAW_EXTRACTION_FIDELITY = VERIFIED_AFTER_DOCUMENTED_DEESCAPING_AND_FENCE_REPAIR
ACCOUNT_B_AUDIT_STATUS = HASH_VALID_REPAIR_BASE_WITH_ROOT_CORRECTIONS
ROOT_FINAL_VERDICT = ACCEPT_B_AUDIT_WITH_ROOT_CORRECTIONS
TERMINAL_STATUS = THEORY_CHECKPOINT_NOT_GOAL_COMPLETE
LATEST_SUPPLIED_EVIDENCE_ROUND = ROUND027
CANONICAL_ROUND = NOT_ESTABLISHED_BY_SUPPLIED_BYTES
FIRST_EVIDENCE_BREAK = G-001 / RELLICH_PLUS_UCP_AUTHORITY_PACKET_MISSING
FIRST_PROJECT_WIDE_UNPROVED_MATHEMATICAL_ARROW = UA-GLOBAL-001 / ROUND009 (12.2)
FIRST_ACTIVE_ROUTE_LOCAL_OPEN_ARROW = OPEN-18.2 / ROUND013 (18.2-UNDECIDED)
NEXT_ALLOWED_ACTION = HASH_BIND_P0_RELLICH_UCP_AUTHORITY_AND_RERUN_FRESH_NONAUTHOR_AUDIT
```

This is a root-adjudicated repair proposal only. It does not write `control/`, create `ROUND028`, advance new mathematics, or promote any candidate state.

## 1. Packet and byte gates

| Gate | Exact result |
|---|---|
| Outer ZIP sidecar | `PASS`; computed SHA-256 `b33dadc6022abb170f711b72e530344cbead1dc17968e711cb326d2d414f7fbb` |
| ZIP path/CRC safety | `PASS`; no absolute/traversal path; every compressed member tested |
| `CHECKSUMS.sha256` | `PASS`, 47/47 entries |
| `PACKET_METADATA.json` | `PASS`; schema `r000-root-adjudication-packet-v1`; 46 payload records; all path/hash/size triples match; 48 total files = 46 payload + metadata + checksum manifest |
| Raw takeover response | `PASS`; `7818c3b3ef301ecc52401d8a0f801c5ead1468ef7fe8e1b5332ce88d22887bc7` |
| Account-B hostile audit | `PASS`; `a011b417f36d40a6c3bced8752098445733b67650f6b18db1b27706b741bdeb1` |
| Candidate manifest | `PASS`, 8/8 |
| Evidence import `SHA256SUMS.txt` | `PASS`, 25/25 |
| PDF | 13 pages, unencrypted; text extracted and proof-bearing pages rendered and inspected |

No load-bearing byte failed; therefore `INPUT_INVALID` is rejected.

## 2. Raw extraction fidelity

The current packet, unlike the earlier packet audited by account B, contains the raw takeover bytes, `HUMAN_CONTROL_PANEL.md`, and `TAKEOVER_AUDIT.md`. Account B's `NOT_SUPPLIED` findings for those three objects were true only for its earlier 38-file input and are stale for this 48-file root packet.

Deterministic replay of the raw CRLF text used:

1. `CRLF -> LF`;
2. outer-fence removal and trailing-blank normalization;
3. `&#x20; -> U+0020`;
4. format-specific reversal of UI escapes (`\#`, `\_`, `\.`, and where appropriate `\[`).

This reproduces the hashes of `PROJECT_CHARTER.md`, `CANONICAL_STATE.md`, the historical `workflow.json.pre_escape_fix`, current strict `workflow.json`, `DEPENDENCY_GRAPH.mmd`, `HUMAN_CONTROL_PANEL.md`, and `TAKEOVER_AUDIT.md`. The only content-extraction defect is the ledger: raw line 2667 has four backticks, which legally close the three-backtick fence opened at line 2519, but the extractor retained it as a 73rd one-field CSV row. The repair deletes that fence row and retains exactly the 72 semantic records. `workflow.json.pre_escape_fix` is historical only and is not emitted.

```text
RAW_EXTRACTION_FIDELITY = VERIFIED_AFTER_DOCUMENTED_DEESCAPING_AND_FENCE_REPAIR
```

## 3. Terminal charter adjudication

The authoritative terminal charter is only `control/PROJECT_CHARTER.md`. The repaired candidate copy is byte-identical to it.

Candidate additions fall into three classes:

- Harmless/equivalent commentary: section numbering, expanded obstacle-class prose, an equivalent total-field PDE, explicit route-neutral reminders. These are still removed because byte identity is mandatory.
- Material scope drift: candidate `(T-U)` inserted outer `forall k,d`; candidate `(T-C)` inserted `exists k,d`. The control bytes first fix the same `k,d` and then quantify/construct the obstacle pair. The repaired rows restore that literal order.
- Unauthorized route freezes/self-authorization: PRE-N2, collision-N2, Schur/atomic/feature notation, width gates, route-specific firewalls, a weakened evidence policy, removal of the five promotion gates and novelty policy, and an authority order without the `control/` paths. These are deleted from the charter; their mathematical truth is adjudicated separately in the ledger.

## 4. Account-B report: item-by-item root adjudication

| B report opinion group | Root ruling |
|---|---|
| Historical packet integrity | `ACCEPT_AS_HISTORICAL`, but replace its 38-file statistics with the current 48-file byte audit above. |
| Raw/HCP/Takeover-audit missing | `OVERRULE_FOR_CURRENT_PACKET`; all three are now supplied and hash verified. |
| Control charter authority | `ACCEPT`; candidate charter must be fully replaced by control bytes. |
| Latest round vs canonical round | `ACCEPT`; ROUND027 is latest supplied evidence only; canonical round is not established. |
| 72 claim classifications | `ACCEPT 69`; `CORRECT 3`: R26-001, R26-005, R27-015 are downgraded to evidence-blocked while remaining mathematically acceptable in their exact scopes. |
| Stray fence row | `ACCEPT_WITH_EXACT_CAUSE`; it is a legal longer CommonMark closing fence, not a semantic claim. Delete only that row. |
| General/strict-nested/PRE-N2/outer-sphere branch separation | `ACCEPT`. |
| OPEN-18.2 | `ACCEPT_ROUTE_LOCAL`; reject any terminal or project-global label and set theorem dependencies to `NONE`. |
| Collision-N2-before-membership circularity | `ACCEPT`; legal order is PRE-N2 -> membership -> collision -> collision-N2 -> rank. |
| Missing evidence inventory | `ACCEPT_EXCEPT_STALE_RAW_HCP_AUDIT_ITEMS`; current replay has zero PAIR019 payloads, while “41/46” remains historical assimilation prose only. |
| Strongest legal state | `ACCEPT_AS_REPAIR_BASE_WITH_STRICTER_UNIFORM_EVIDENCE_POLICY`; only four positive scoped/conditional rows are registrable in this repaired candidate. |
| First exact unproved arrow | `SPLIT`: G-001 is the first evidence break, UA-GLOBAL-001 is the first project-wide unproved mathematical arrow, and OPEN-18.2 is the first active route-local open arrow. |
| Frozen failed routes | `ACCEPT`, with `REVOKED`, `FALSE`, `ILL_TYPED`, and `UNPROVED_TRANSFER` separated. |
| Next allowed action | `ACCEPT_AND_PRIORITIZE_P0`: hash-bind exact Rellich/UCP authority/instantiation and rerun a fresh nonauthor audit. |
| B final verdict `REPAIRABLE_WITH_EXACT_GAP` | `ACCEPT_AS_BASE`; root verdict is `ACCEPT_B_AUDIT_WITH_ROOT_CORRECTIONS`. |

## 5. Evidence policy for named standard theorems

| Theorem/tool | Mathematical ruling | Project evidence ruling | Affected claims |
|---|---|---|---|
| Rellich exterior uniqueness | Standard and correctly scoped when restricted to the unbounded connected exterior | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | G-001, N/N2 feature and collision chains, F25-006/007, R26-003, R27-009/012 |
| Interior/exterior UCP | Standard for the stated smooth connected Helmholtz domains | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING`; Lipschitz-coefficient SUCP needs its own exact packet | G-001--G-003, G-006, N/N2 chains |
| Boundary Cauchy uniqueness | Standard under the smooth/component hypotheses | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING`; F25-006 and R27-005 also need the explicit component condition | N2-005, F25-004/006, R26-002/003, R27-005 |
| Exterior Dirichlet well-posedness and local regularity | Standard for the frozen smooth connected-exterior setting | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | N-001, R27-001--003, R27-006/009 |
| Herglotz Runge approximation | Standard in an appropriately instantiated connected-complement topology | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING`; summary citation is not hash-bound authority | F25-006 second proof |
| DtN spectral meromorphy/residue | Standard spectral theory under the smooth bounded-shell setup | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | F25-004/005 |
| Pseudodifferential/Fredholm calculus | Standard in the appropriate smooth elliptic boundary calculus | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | R26-004, R27-004/005 |
| Optical theorem | Standard with the frozen normalization | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING`; direct radiation algebra does not replace the physical normalization gate | R27-012 |
| Spectral/shape regularity | Plausible in a correctly fixed pullback topology | `UNSUPPORTED`; R27-014 supplies only a one-line assertion, not an exact theorem/derivation | R27-014 |

No listed nontrivial standard theorem reaches `PRIMARY_AUTHORITY_SUFFICIENTLY_INSTANTIATED` in the current hash-bound packet. Elementary Green/Fubini/sphere-integral and finite-dimensional algebra steps that are explicitly written are classified separately as `SELF_CONTAINED_DERIVATION_PRESENT`.

## 6. Claim-by-claim adjudication

The table covers all 72 semantic claims. Mathematical status and project evidence status are deliberately separate. `MISSING` never means `FALSE`.

| # | Claim | B classification | Root decision | Mathematical status | Evidence status | Exact root note |
|---:|---|---|---|---|---|---|
| 1 | `T-001` | `PROMOTABLE_AFTER_SCOPE_NARROWING` | `ACCEPT_B_CLASSIFICATION` / `CHARTER_DEFINED_AFTER_SCOPE_REPAIR` | `OPEN_TERMINAL_UNIQUENESS_TARGET` | `CHARTER_DEFINED` | Control fixes k,d before quantifying obstacle pairs; the candidate outer forall k,d is not the authoritative literal scope and is not a proved theorem. |
| 2 | `T-002` | `PROMOTABLE_AFTER_SCOPE_NARROWING` | `ACCEPT_B_CLASSIFICATION` / `CHARTER_DEFINED_AFTER_SCOPE_REPAIR` | `OPEN_TERMINAL_COUNTEREXAMPLE_TARGET` | `CHARTER_DEFINED` | The witness must use the already fixed same k,d; the candidate may not introduce a fresh existential choice of parameters. |
| 3 | `G-001` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `STANDARD_VALID` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | ROUND009 invokes Rellich and UCP; ROUND025 gives only bibliographic synopsis, not hash-bound primary authority or a complete derivation. |
| 4 | `G-002` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_PHYSICAL_DISCREPANCY_THEOREM` | `UNSUPPORTED; CAPACITY_H0_1_AND_UCP_AUTHORITY_MISSING` | The zero-extension argument is conditional, but capacity H0^1 characterization, UCP, and G-001 evidence remain unclosed. |
| 5 | `G-003` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_INDEPENDENCE_THEOREM` | `UNSUPPORTED; UCP_AUTHORITY_AND_UPSTREAM_CHAIN_MISSING` | The asymptotic independence calculation is written, but propagation through the connected exterior uses unmaterialized UCP and G-002 is unclosed. |
| 6 | `G-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONSEQUENCE_OF_G-003` | `UNSUPPORTED_DUE_TO_UPSTREAM_CHAIN` | The dimension count is elementary once G-003 holds, but the upstream evidence chain is open. |
| 7 | `G-005` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `NOT_REFUTED_BUT_NOT_ESTABLISHED` | `UNSUPPORTED; COMPLETE_ACTIVE_PRODUCT_PROOF_AND_AUDIT_MISSING` | ROUND012 asserts the active-domain iff; the complete capacity/active-face/reverse-gluing proof and standalone hostile audit bytes are absent. |
| 8 | `G-006` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_ON_LIPSCHITZ_SUCP` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The finite-order branch is derived; the infinite-order branch uses Lipschitz-coefficient SUCP whose authority packet is absent. |
| 9 | `G-007` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `NOT_REFUTED; SUPPLIED_PROOF_CHAIN_INCOMPLETE` | `UNSUPPORTED; INTERNAL_TOPOLOGY_GAP_AND_UPSTREAM_AUTHORITIES_MISSING` | The PDF jumps from wall pieces adjacent to G_infinity to all boundary strata; ROUND009 offers another route but still depends on unmaterialized authorities. |
| 10 | `N-001` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `STANDARD_VALID_STRICT_NESTED_CRITERION` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The gluing criterion is mathematically standard, but forward and reverse directions use G-001 and exterior direct-problem uniqueness without admissible authority bytes. |
| 11 | `N-002` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_FIXED_PAIR_CONDITIONAL_THEOREM` | `UNSUPPORTED; MULTIPLE_STANDARD_AUTHORITIES_AND_UPSTREAM_CHAIN_MISSING` | The finite-dimensional count additionally needs trace injectivity, Cauchy-UCP, Rellich/incoming-outgoing uniqueness, and finite plane-wave independence. |
| 12 | `N-003` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_THEOREM` | `UNSUPPORTED_DUE_TO_UPSTREAM_CHAIN` | Membership alone does not imply m>=2; N-002 or an independent physical Re/Im independence lemma is required. |
| 13 | `N-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_FOUR_STATE_THEOREM` | `UNSUPPORTED; FOUR_STATE_UNIQUENESS_AUTHORITIES_MISSING` | N-002 alone gives only m>=3; m>=4 uses the separate four-state independence argument and its missing uniqueness authorities. |
| 14 | `N-005` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_HKS_CONSEQUENCE` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The strict volume bound uses the HKS theorem and equality classification, neither supplied as hash-bound primary authority. |
| 15 | `N2-001` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_ON_COLLISION_AND_m_EQ_2` | `UNSUPPORTED; UCP_AUTHORITY_MISSING` | Under collision and m=2 the component count is correct, but the per-component independence proof uses UCP. |
| 16 | `N2-002` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_REAL_BASIS_THEOREM` | `UNSUPPORTED_DUE_TO_INDEPENDENCE_CHAIN` | Dimension two plus physical Re/Im independence gives the real basis; the independence authority chain is open. |
| 17 | `N2-003` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_COMPLEXIFICATION` | `UNSUPPORTED_DUE_TO_UPSTREAM_CHAIN` | The complexification algebra is correct, but N2-002 is evidence-unclosed. |
| 18 | `N2-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_FIXED_PAIR_THEOREM` | `UNSUPPORTED; UCP_RELLICH_INCOMING_OUTGOING_AUTHORITIES_MISSING` | The fixed-pair argument uses UCP, Rellich, and incoming/outgoing uniqueness without admissible authority bytes. |
| 19 | `N2-005` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_TRACE_INJECTIVITY` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Zero Dirichlet and Neumann traces imply zero only through boundary Cauchy uniqueness/UCP, whose authority packet is absent. |
| 20 | `N2-006` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_CONDITIONAL_DISTRIBUTIONAL_NORMAL_FORM` | `UNSUPPORTED; DISTRIBUTIONAL_COLLISION_MAP_AND_TIME_REVERSAL_CHAIN_MISSING` | The atom-plus-tail formula is written, but exact full-kernel equality needs the distributional collision map, time reversal, exterior well-posedness, Rellich, and UCP. |
| 21 | `N2-007` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `VALID_ONLY_IN_ENUMERATED_SYMMETRY_PROTECTED_SCOPES` | `UNSUPPORTED; COVARIANCE_AND_EXTERIOR_UNIQUENESS_CHAIN_MISSING` | Only enumerated symmetry-protected doublets are treated; the proof uses covariance and exterior uniqueness and does not cover symmetry-neutral doublets. |
| 22 | `OPEN-18.2` | `CHECKPOINT_ONLY` | `ACCEPT_B_CLASSIFICATION` / `CHECKPOINT_ONLY` | `GENUINELY_OPEN_ROUTE_LOCAL_EXISTENCE_QUESTION` | `CHECKPOINT_ONLY` | ROUND013 marks the exact PDE existence problem undecided; depending on collision-N2 would be circular. |
| 23 | `F25-001` | `PROMOTABLE_AS_STATED` | `ACCEPT_B_CLASSIFICATION` / `REGISTER_SCOPED_CANDIDATE_RESULT` | `PROVED_SCOPED` | `SELF_CONTAINED_DERIVATION_PRESENT` | Green's second identity with the frozen normal signs directly yields equality of the two Herglotz features. |
| 24 | `F25-002` | `PROMOTABLE_AS_STATED` | `ACCEPT_B_CLASSIFICATION` / `REGISTER_SCOPED_CANDIDATE_RESULT` | `PROVED_SCOPED` | `SELF_CONTAINED_DERIVATION_PRESENT` | The common feature identity, exact sphere integral, and Fubini give the nonlocal j0 Gram formula. |
| 25 | `F25-003` | `PROMOTABLE_AFTER_SCOPE_NARROWING` | `ACCEPT_B_CLASSIFICATION` / `REGISTER_SCOPED_CANDIDATE_RESULT` | `TRUE_AFTER_SCOPE_REPAIR` | `SELF_CONTAINED_DERIVATION_PRESENT_AFTER_SCOPE_REPAIR` | The proof covers one-base finite-jet natural densities; the original row overreached to two-point kernels and is repaired accordingly. |
| 26 | `F25-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_UNDER_STANDARD_SPECTRAL_DTN_THEORY` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | DtN meromorphy and rank equality use spectral theory and boundary Cauchy uniqueness not supplied as admissible authority. |
| 27 | `F25-005` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_CONDITIONAL_ON_DTN_RESIDUE_FORMULA` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The finite-rank formula is conditional on F25-004 and smooth spectral/psiDO regularity whose authority is not materialized. |
| 28 | `F25-006` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_AFTER_COMPONENT_SCOPE_REPAIR` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Both proofs use Rellich, Cauchy uniqueness, UCP or Runge/Fredholm; the component condition must also be explicit. |
| 29 | `F25-007` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_CONDITIONAL_COLLISION_N2_STATEMENT` | `UNSUPPORTED_DUE_TO_UPSTREAM_AND_RELLICH_AUTHORITY` | The rank bound is correct after exact collision-N2 and common-feature equality. Excluding rank zero additionally uses a non-ledgered Rellich/nontriviality authority step, which is not supplied. |
| 30 | `F25-008` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_CONDITIONAL_LINEAR_ALGEBRA` | `CONDITIONAL_ALGEBRA_PRESENT; UPSTREAM_CHAIN_UNCLOSED` | The two-column rank-one algebra is correct; the collision-N2 basis and nonzero-feature chain are not evidence-closed. |
| 31 | `F25-009` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_CONDITIONAL_GRAM_IDENTITY` | `SELF_CONTAINED_ALGEBRA_PRESENT; UPSTREAM_CHAIN_UNCLOSED` | The Gram determinant algebra is exact; its collision-N2 premises are not evidence-closed. |
| 32 | `R26-001` | `PROMOTABLE_AS_STATED` | `ROOT_CORRECTION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_STANDARD_PHYSICAL_REPRESENTATION_IDENTITY` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The -4pi constant is computed, but u^s=-S_Gamma q is introduced only by invoking exterior Green representation; no admissible authority packet is supplied. |
| 33 | `R26-002` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_STANDARD_PIECEWISE_IDENTITY` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The boundary and piecewise identities use Green representation, jump relations, and boundary Cauchy uniqueness without a complete authority packet. |
| 34 | `R26-003` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_AFTER_SCOPE_COMPLETION` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Both proofs invoke Rellich/exterior uniqueness or Cauchy/Fredholm kernel theory, and the literal hypotheses need completion. |
| 35 | `R26-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_STANDARD_BOUNDARY_OPERATOR_STATEMENT` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The psiDO symbol, ellipticity, Fredholm property and index use only summary citations, not materialized primary authority. |
| 36 | `R26-005` | `PROMOTABLE_AS_STATED` | `ROOT_CORRECTION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_EXACT_CONSTANT_IDENTITY` | `UNSUPPORTED_DUE_TO_R26_001_EVIDENCE_BREAK` | The radiation and determinant algebra is complete, but the physical X/Y columns depend on R26-001, whose Green-representation evidence is open. |
| 37 | `R26-006` | `PROMOTABLE_AS_STATED` | `ACCEPT_B_CLASSIFICATION` / `REGISTER_SCOPED_CANDIDATE_RESULT` | `CORRECT_CONDITIONAL_DEFINITIONAL_IDENTITY` | `SELF_CONTAINED_DERIVATION_PRESENT` | The factor two follows directly from the definitions of Phi_R and b_j and is a conditional identity, not a collision existence claim. |
| 38 | `R27-001` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_STANDARD_POISSON_SMOOTHING_MAP` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Exterior Dirichlet well-posedness, local elliptic regularity, and trace mapping are invoked without admissible authority bytes. |
| 39 | `R27-002` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_CONDITIONAL_POISSON_FACTORIZATION` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The quotient repair is correct, but the proofs use exterior uniqueness/Calderon reproduction without materialized authority. |
| 40 | `R27-003` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_WITHOUT_INTERIOR_NONRESONANCE` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The kernel inclusion is correct by R27-002 or direct exterior uniqueness; the authority is missing and R27-001 alone is not the implication. |
| 41 | `R27-004` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_STANDARD_ELLIPTIC_FREDHOLM_STATEMENT` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Principal symbol, elliptic Fredholm calculus, Laplace index zero, and homotopy invariance are not supported by hash-bound authority. |
| 42 | `R27-005` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_AFTER_COMPONENT_SCOPE_REPAIR` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Forward/reverse and injectivity use R27-002, exterior uniqueness, and boundary Cauchy uniqueness; every shell component must meet Gamma_+. |
| 43 | `R27-006` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_PHYSICAL_RESIDUAL_IDENTITY` | `UNSUPPORTED_DUE_TO_UPSTREAM_STANDARD_AUTHORITIES` | The signs and algebra are correct, but the identity needs the unsupported physical interior single-layer and Poisson factorization chains. |
| 44 | `R27-007` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_WITH_FROZEN_SIGN_CONVENTIONS` | `UNSUPPORTED_DUE_TO_UPSTREAM_CHAIN` | The far-field difference follows conditionally from R27-006 with the frozen sign convention; R27-006 is unclosed. |
| 45 | `R27-008` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_FINITE_DIMENSIONAL_FORMULA_CONDITIONAL_ON_TRACE_ISOMORPHISM` | `ALGEBRA_PRESENT; TRACE_ISOMORPHISM_AUTHORITY_MISSING` | The Gram formula is elementary, but identifying a two-dimensional kernel requires the unsupported trace isomorphism. |
| 46 | `R27-009` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_NONCIRCULAR_FIXED_PAIR_EQUIVALENCE` | `UNSUPPORTED_DUE_TO_UPSTREAM_AND_UNIQUENESS_AUTHORITIES` | The PRE-N2 order is noncircular, but trace isomorphism, physical residual, and reverse uniqueness evidence are open. |
| 47 | `R27-010` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_TYPED_TRANSPORT_IDENTITY` | `CONDITIONAL_IDENTITY_PRESENT; TRACE_ISOMORPHISM_UNSUPPORTED` | The repaired map is well typed, but existence of the inverse trace depends on unsupported R27-005. |
| 48 | `R27-011` | `CHECKPOINT_ONLY` | `ACCEPT_B_CLASSIFICATION` / `CHECKPOINT_ONLY` | `RANK_ZERO_NOT_EXCLUDED; EXISTENCE_NOT_PROVED` | `CHECKPOINT_ONLY` | The argument gives rank in {0,1,2} before membership; it neither excludes nor constructs rank zero. |
| 49 | `R27-012` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_IN_LITERAL_SO2_SCOPE` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | Sector annihilation is explicit; strict nonzero physical value uses the optical theorem and Rellich without authority bytes. |
| 50 | `R27-013` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `REPAIRED_M_EQ_1_DELTA0_BENCHMARK_CONDITIONALLY_CORRECT_NOT_ESTABLISHED` | `UNSUPPORTED; MODAL_DERIVATION_INCOMPLETE` | The root exact statement repairs the candidate's PRE-N2 delta_CO1 scope error. The repaired m=1 benchmark is conditionally correct, but the modal spectrum and physical trace series remain incompletely derived. |
| 51 | `R27-014` | `UNSUPPORTED_BY_SUPPLIED_BYTES` | `ACCEPT_B_CLASSIFICATION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CONDITIONALLY_CORRECT_NOT_REFUTED` | `UNSUPPORTED; CONTINUITY_THEOREMS_NOT_SUPPLIED` | The projection estimate is written, but norm-resolvent, spectral-cluster Neumann-trace, and exterior physical-trace shape continuity are asserted in one unsupported line. |
| 52 | `R27-015` | `PROMOTABLE_AS_STATED` | `ROOT_CORRECTION` / `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` | `CORRECT_COSET_ALGEBRA_CONDITIONAL_ON_PHYSICAL_TRACE_IDENTITY` | `STANDARD_THEOREM_ACCEPTABLE_BUT_AUTHORITY_PACKET_MISSING` | The coset algebra is exact once Vq=p is known, but that physical trace identity rests on the same unmaterialized Green representation as R26-002. |
| 53 | `OS-017` | `INPUT_MISSING` | `ACCEPT_B_CLASSIFICATION` / `INPUT_MISSING_NOT_FALSE` | `UNDETERMINED_FROM_PACKET_NOT_FALSE` | `INPUT_MISSING` | The master reports code, leaves, and audits, but none of the executable/raw/certificate bytes is supplied. |
| 54 | `OS-018` | `INPUT_MISSING` | `ACCEPT_B_CLASSIFICATION` / `INPUT_MISSING_NOT_FALSE` | `UNDETERMINED_FROM_PACKET_NOT_FALSE` | `INPUT_MISSING` | The master reports the P0 core and 123509+86 leaves, but the core, source, raw output, and leaves are absent. |
| 55 | `OS-019` | `INPUT_MISSING` | `ACCEPT_B_CLASSIFICATION` / `INPUT_MISSING_NOT_FALSE` | `UNDETERMINED_FROM_PACKET_NOT_FALSE` | `INPUT_MISSING` | The 256-fibre Arb result is prose only; source, evaluator, raw output, leaves, and environment are absent. |
| 56 | `OS-PAIR019` | `CHECKPOINT_ONLY` | `ACCEPT_B_CLASSIFICATION` / `CHECKPOINT_ONLY` | `VALID_ROUTE_LOCAL_OPEN_CHECKPOINT_NOT_PROVED_THEOREM` | `CHECKPOINT_WITH_LOAD_BEARING_BYTES_MISSING` | The assimilation explicitly keeps Stokes doubling unproved; the final master and current replay manifest/payload set are absent. |
| 57 | `X-001` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_AS_COEFFICIENT_ONE_TERMINAL_CLAIM` | `SELF_CONTAINED_SCOPE_REVOCATION` | The supplied construction uses a Herglotz incidence, not the fixed coefficient-one plane wave. |
| 58 | `X-002` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_TRACE_IDENTIFICATION` | `FALSE_OR_MISAPPLIED; JUMP_AUTHORITY_NOT_SEPARATELY_HASH_BOUND` | The interior trace of the same exterior CFIE potential has the wrong jump/trace and regularity for the punctured continuation. |
| 59 | `X-003` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_FINITE_JET_TO_ANALYTIC_CAP_INFERENCE` | `EXPLICIT_COUNTERMODELS_PRESENT; ANALYTIC_BRANCH_AUTHORITY_MISSING` | Explicit analytic Helmholtz germs show finite real jets or J_axis=0 do not certify a real analytic cap. |
| 60 | `X-004` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_IN_ABSTRACT_AXIOM_SCOPE` | `SELF_CONTAINED_COUNTERMODEL` | A self-contained C^2 model satisfies the abstract symmetries while Delta_A>0. |
| 61 | `X-005` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `ROUTE_TRANSFER_INVALID; PHYSICAL_NONEXISTENCE_UNDECIDED` | `SELF_CONTAINED_ROUTE_TRANSFER_REVOCATION` | The W3 bad directions are not actual tangent/acceleration data; this revokes the transfer rule but does not decide physical nonexistence. |
| 62 | `X-006` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_LITERAL_FORMULA_SUPERSEDED` | `SELF_CONTAINED_DERIVATION_PRESENT` | Direct differentiation gives partial_nu Phi_R=2b_j, so the old factor-one formula is false. |
| 63 | `X-007` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `REVOKED_UNPROVED_IMPLICATION_NOT_CERTIFIED_FALSE` | `UNSUPPORTED_CROSS_WALL_ARROW` | A diagonal real-range equation does not supply the separate off-diagonal cross-wall condition; no physical counterexample is supplied. |
| 64 | `X-008` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_OR_UNDEFINED_AT_RESONANCE` | `SELF_CONTAINED_TYPE_AND_KERNEL_CHECK` | At resonance V_(--) has kernel, so an unconditional inverse is undefined; only the quotient-on-range formula is valid. |
| 65 | `X-009` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `ILL_TYPED_SUPERSEDED` | `SELF_CONTAINED_TYPE_CHECK` | The original pairing reverses H^(1/2) and H^(-1/2) slots and is literally ill typed. |
| 66 | `X-010` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_STABILITY_CLAIM` | `EXPLICIT_RADIAL_COUNTERMECHANISM_PRESENT` | A radial shell mode leaves fixed k under wall perturbation, showing Fredholm index stability does not imply kernel-dimension stability. |
| 67 | `X-011` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `INVALID_CIRCULAR_WORKFLOW_ORDER_NOT_A_THEOREM` | `SELF_CONTAINED_LOGICAL_AUDIT` | Full collision-N2 already includes membership, so using zero distance afterward to detect collision is circular. |
| 68 | `X-012` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `ILL_TYPED_SUPERSEDED` | `SELF_CONTAINED_TYPE_CHECK` | J o T_+ has mismatched domain/codomain; the inverse trace is required. |
| 69 | `X-013` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `SCOPE_REVOKED_UNPROVED_NOT_CERTIFIED_FALSE` | `INSUFFICIENT_FOR_NECESSARY_RANK_1_OR_2` | PRE-N2 gives only rank at most two; rank zero is not excluded, but no rank-zero geometry is established. |
| 70 | `X-014` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_AS_FORMAL_LINEAR_ALGEBRA_IMPLICATION` | `SELF_CONTAINED_NONIMPLICATION` | Radiation positivity controls vectors inside K, while atomic distance measures the orthogonal component; the asserted implication is false. |
| 71 | `X-015` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_DENSITY_IDENTIFICATION` | `SELF_CONTAINED_COSET_ALGEBRA` | At resonance a density coset shares the Dirichlet datum, so an arbitrary representative is not the physical trace. |
| 72 | `X-016` | `REVOKED_OR_FALSE` | `ACCEPT_B_CLASSIFICATION` / `REVOKED_FALSE_MISAPPLIED_OR_SUPERSEDED` | `FALSE_AS_COEFFICIENT_ONE_PHYSICAL_CLAIM` | `SELF_CONTAINED_DATUM_MISMATCH` | The t_* datum is proportional to Y_10 rather than p_d, so it is not a coefficient-one physical counterexample. |


### 6.1 Exact classification corrections to account B

```text
CLAIM_ID = R26-001
B_CLASSIFICATION = PROMOTABLE_AS_STATED
ROOT_CLASSIFICATION = BLOCKED_BY_PROJECT_EVIDENCE_POLICY
EXACT_REASON = The -4pi constant is computed, but u^s=-S_Gamma q is introduced only by invoking exterior Green representation; the authority packet is absent.
EXACT_SCOPE = Smooth physical sound-soft obstacle; connected exterior; coefficient-one incidence; outgoing kernel; obstacle normal; FF1 normalization.
DEPENDENCIES = NONE
EVIDENCE = ROUND026, section 2 and section 13.1
```

```text
CLAIM_ID = R26-005
B_CLASSIFICATION = PROMOTABLE_AS_STATED
ROOT_CLASSIFICATION = BLOCKED_BY_PROJECT_EVIDENCE_POLICY
EXACT_REASON = The radiation and determinant algebra is complete, but the physical X/Y columns depend on R26-001, whose Green-representation evidence is open.
EXACT_SCOPE = Physical q=q_R+iq_I; first-slot-linear pairing; antiunitary C; FF1; frozen Delta_A.
DEPENDENCIES = R26-001
EVIDENCE = ROUND026, sections 5.1--5.2
```

```text
CLAIM_ID = R27-015
B_CLASSIFICATION = PROMOTABLE_AS_STATED
ROOT_CLASSIFICATION = BLOCKED_BY_PROJECT_EVIDENCE_POLICY
EXACT_REASON = The coset algebra is exact once Vq=p is known, but that physical trace identity rests on the same unmaterialized Green representation as R26-002.
EXACT_SCOPE = K=ker S_Omega; distinguished physical q; outer-resonant density coset only.
DEPENDENCIES = R26-002
EVIDENCE = ROUND027, equations (2.6) and (8.5)
```

### 6.2 Dependency-edge repairs

The table below records every candidate dependency field changed by the root. Unlisted dependencies remain candidate fields but do not override the evidence status.

| Claim | Candidate edge | Root-repaired edge | Exact reason |
|---|---|---|---|
| `T-001` | `PROJECT_CHARTER` | `NONE` | Control fixes k,d before quantifying obstacle pairs; the candidate outer forall k,d is not the authoritative literal scope and is not a proved theorem. |
| `T-002` | `PROJECT_CHARTER` | `NONE` | The witness must use the already fixed same k,d; the candidate may not introduce a fresh existential choice of parameters. |
| `G-001` | `T-001` | `NONE` | ROUND009 invokes Rellich and UCP; ROUND025 gives only bibliographic synopsis, not hash-bound primary authority or a complete derivation. |
| `G-006` | `G-001` | `NONE` | The finite-order branch is derived; the infinite-order branch uses Lipschitz-coefficient SUCP whose authority packet is absent. |
| `N-003` | `N-001` | `N-001;N-002` | Membership alone does not imply m>=2; N-002 or an independent physical Re/Im independence lemma is required. |
| `N-004` | `N-002` | `N-001` | N-002 alone gives only m>=3; m>=4 uses the separate four-state independence argument and its missing uniqueness authorities. |
| `N2-001` | `N-001;N-003` | `NONE` | Under collision and m=2 the component count is correct, but the per-component independence proof uses UCP. |
| `N2-002` | `N2-001` | `N2-001;G-003` | Dimension two plus physical Re/Im independence gives the real basis; the independence authority chain is open. |
| `N2-003` | `N2-001;N2-002` | `N2-002` | The complexification algebra is correct, but N2-002 is evidence-unclosed. |
| `N2-007` | `N2-006` | `N2-004` | Only enumerated symmetry-protected doublets are treated; the proof uses covariance and exterior uniqueness and does not cover symmetry-neutral doublets. |
| `OPEN-18.2` | `N2-001` | `NONE` | ROUND013 marks the exact PDE existence problem undecided; depending on collision-N2 would be circular. |
| `F25-001` | `N-001` | `NONE` | Green's second identity with the frozen normal signs directly yields equality of the two Herglotz features. |
| `F25-004` | `N-001` | `NONE` | DtN meromorphy and rank equality use spectral theory and boundary Cauchy uniqueness not supplied as admissible authority. |
| `F25-007` | `N2-001;F25-006` | `N2-001;F25-001` | F25-001 supplies common-feature equality only. Excluding rank zero also requires a separate non-ledgered Rellich/nontriviality authority step; that evidence remains open. |
| `F25-008` | `F25-007` | `N2-003;F25-001;F25-007` | The two-column rank-one algebra is correct; the collision-N2 basis and nonzero-feature chain are not evidence-closed. |
| `F25-009` | `F25-007` | `F25-008` | The Gram determinant algebra is exact; its collision-N2 premises are not evidence-closed. |
| `R26-001` | `T-001` | `NONE` | The -4pi constant is computed, but u^s=-S_Gamma q is introduced only by invoking exterior Green representation; no admissible authority packet is supplied. |
| `R26-002` | `R26-001` | `NONE` | The boundary and piecewise identities use Green representation, jump relations, and boundary Cauchy uniqueness without a complete authority packet. |
| `R26-005` | `R26-001;R26-004` | `R26-001` | The radiation and determinant algebra is complete, but the physical X/Y columns depend on R26-001, whose Green-representation evidence is open. |
| `R26-006` | `F25-008` | `NONE` | The factor two follows directly from the definitions of Phi_R and b_j and is a conditional identity, not a collision existence claim. |
| `R27-003` | `R27-001` | `R27-002` | The kernel inclusion is correct by R27-002 or direct exterior uniqueness; the authority is missing and R27-001 alone is not the implication. |
| `R27-004` | `R27-001;R27-002` | `R27-001` | Principal symbol, elliptic Fredholm calculus, Laplace index zero, and homotopy invariance are not supported by hash-bound authority. |
| `R27-005` | `R27-004` | `R27-002;R27-004` | Forward/reverse and injectivity use R27-002, exterior uniqueness, and boundary Cauchy uniqueness; every shell component must meet Gamma_+. |
| `R27-006` | `R27-002;R27-004` | `R26-002;R27-002;R27-004` | The signs and algebra are correct, but the identity needs the unsupported physical interior single-layer and Poisson factorization chains. |
| `R27-012` | `R27-005` | `R26-001` | Sector annihilation is explicit; strict nonzero physical value uses the optical theorem and Rellich without authority bytes. |
| `R27-013` | `R27-008` | `NONE` | The original row incorrectly uses PRE-N2 delta_CO1 although the reference eigenspace is one-dimensional; the modal spectrum and physical trace series remain incompletely derived. |
| `R27-015` | `R27-005` | `R26-002` | The coset algebra is exact once Vq=p is known, but that physical trace identity rests on the same unmaterialized Green representation as R26-002. |
| `OS-018` | `OS-017` | `NONE` | The master reports the P0 core and 123509+86 leaves, but the core, source, raw output, and leaves are absent. |
| `OS-019` | `OS-018` | `NONE` | The 256-fibre Arb result is prose only; source, evaluator, raw output, leaves, and environment are absent. |

Additional unledgered prerequisites are printed in each row's `exact_scope` and `root_reason`; a short claim-ID edge never substitutes for missing theorem authority.

## 7. Dependency and open-problem adjudication

```mermaid
flowchart TD
    FF["Exact same far field"] --> G1["G-001: common exterior field"]
    G1 --> DG["General discrepancy domains"]
    DG --> AP["G-005 active-product representation; evidence blocked"]
    AP -. "required exclusions" .-> ALL["AND: all admissible branches excluded"]
    ALL --> UNI["Terminal uniqueness"]
    AP -. "construct one exact product candidate" .-> ONE["One exact product candidate"]
    ONE -. "verify every gate" .-> ADM["All charter admissibility gates"]
    ADM --> CE["Terminal counterexample"]
    AP -. "extra assumption: strict nesting; any m" .-> SN["Strict-nested branch"]
    SN -. "extra assumptions: symmetry-neutral and m=2" .-> PRE["PRE-N2"]
    PRE -. "OPEN-18.2 route-local question" .-> MEM["Coefficient-one membership"]
    MEM --> COL["Exact collision"]
    COL --> N2["Collision-N2 and rank classification"]
    SN -. "auxiliary construction slice" .-> OS["Outer-sphere search"]
    OS -. "certificate/checkpoint lineage" .-> OSP["OS-017/018/019 missing; OS-PAIR019 checkpoint"]
    OSP -. "route-local open" .-> ST["PAIR019 Stokes doubling"]
```

Solid arrows are established implications only at the stated conditional level. Dashed edges mark branch assumptions, open constructions, or closure obligations; they are not proved implications. The independent graph file separately shows the strict-nested arbitrary-m layer, OPEN-18.2 node, required exclusion conjuncts, unresolved higher-multiplicity/non-strict/nonnested branches, outer-sphere checkpoints, and the independent UA-GLOBAL-001 route.

```text
TERMINAL_OPEN_PROBLEM = control/PROJECT_CHARTER.md alternatives A/B
PROJECT_GLOBAL_SUFFICIENT_ROUTE_ARROW = UA-GLOBAL-001 / ROUND009 (12.2)
ACTIVE_ROUTE_LOCAL_OPEN_ARROW = OPEN-18.2 / ROUND013 (18.2-UNDECIDED)
OUTER_SPHERE_ROUTE_OPEN = PAIR019_STOKES_DOUBLING; auxiliary only
```

`OPEN-18.2` is neither terminal nor project-global. A positive construction satisfying every charter gate would yield a terminal counterexample, but a nonexistence proof would close only the strict-nested symmetry-neutral exact-m=2 branch.

The candidate edge `N2-001 -> OPEN-18.2` is circular because N2-001 already assumes the collision whose existence OPEN-18.2 asks to decide. Its repaired dependency is `NONE`. The legal order is:

\[
\mathrm{PRE\!\!-N2}
\longrightarrow \mathrm{membership}
\longrightarrow \mathrm{collision}
\longrightarrow \mathrm{collision\!\!-N2}
\longrightarrow \operatorname{rank}J.
\]

## 8. Missing evidence versus false claims

| Category | Exact meaning | Examples |
|---|---|---|
| `AUTHORITY_PACKET_MISSING` | The mathematical theorem is standard/acceptable, but the charter-required hash-bound authority or complete proof is absent. | G-001; exterior Dirichlet/Cauchy/psiDO uses |
| `INTERNAL_PROOF_GAP` | The supplied artifact has a load-bearing unstated implication. This does not prove the theorem false. | half-wavelength PDF boundary-stratum step; R27-014 one-line continuity assertion |
| `INPUT_MISSING` | A claimed executable/raw/certificate object is absent, so the truth is not adjudicable from this packet. | OS-017/018/019; PAIR019 replay |
| `FALSE_OR_MISAPPLIED` | A supplied countermodel, type check, factor correction, datum mismatch, or circularity defeats the literal statement/inference. | X-001--X-004, X-006, X-008--X-012, X-014--X-016 |
| `REVOKED_UNPROVED_TRANSFER` | The proposed implication was never established; no physical counterexample is claimed. | X-005, X-007, X-013 |
| `OPEN_MATHEMATICS` | The object is genuinely unknown, not an absent artifact. | UA-GLOBAL-001, OPEN-18.2, symmetry-neutral atomic membership, PAIR019 Stokes doubling |

At minimum, the following remain missing: `PAIR019_FINAL_MASTER.md`; the current PAIR019 replay manifest and all 46 listed payloads; `ROUND025_STATE.json`; OS-017/018/019 code/raw/certificates; ROUND027 standalone agent/audit artifacts; R27-013 modal derivation; R27-014 continuity packet; and closure of the half-wavelength manuscript proof. The evidence repair queue gives acceptable payloads and forbidden substitutions.

## 9. Strongest legal repaired candidate state

```text
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
LATEST_SUPPLIED_EVIDENCE_ROUND = ROUND027
CANONICAL_ROUND = NOT_ESTABLISHED_BY_SUPPLIED_BYTES
REGISTER_SCOPED_CANDIDATE_RESULT = F25-001,F25-002,F25-003_REPAIRED,R26-006_CONDITIONAL
CHECKPOINT_ONLY = OPEN-18.2,R27-011,OS-PAIR019
INPUT_MISSING_NOT_FALSE = OS-017,OS-018,OS-019
```

All 44 rows marked `BLOCKED_BY_PROJECT_EVIDENCE_POLICY` are excluded from the strongest registered set even when their mathematical content is standard or conditionally correct. X-001--X-016 remain a separate revoked/false/misapplied ledger, with the nuanced distinctions above.

## 10. First objects and next action

```text
FIRST_EVIDENCE_BREAK =
  Equal exact full far fields -> equal fields in the common unbounded exterior.
  Mathematical status: standard valid.
  Evidence status: exact Rellich plus connected-domain UCP authority/instantiation missing.

FIRST_PROJECT_WIDE_UNPROVED_MATHEMATICAL_ARROW =
  UA-GLOBAL-001: P_{k,d}(D,G) -> u_D|_G identically zero for every D,G.
  This is a sufficient global route and is stronger than terminal uniqueness.

FIRST_ACTIVE_ROUTE_LOCAL_OPEN_ARROW =
  OPEN-18.2: decide a symmetry-neutral strict-nested coefficient-one collision
  with classical outgoing field and exact complex shell multiplicity two.
```

```text
NEXT_ALLOWED_ACTION =
  Supply and hash-bind an exact P0 Rellich/UCP authority packet with hypotheses
  and common-exterior instantiation, then run a fresh nonauthor audit.
```

Only after that audit may the queue proceed to G-005 and then the strict-nested R27 authority chain. No new mathematics, ROUND028, or canonical write is authorized by this adjudication.
