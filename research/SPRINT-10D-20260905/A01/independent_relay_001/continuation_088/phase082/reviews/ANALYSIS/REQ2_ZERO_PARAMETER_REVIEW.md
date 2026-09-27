# C088 ANALYSIS independent zero-parameter and sequence-quantifier review

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware independent nonauthor review, 2026-09-27. This is the bounded quantifier follow-through assigned by the root. No author or frozen submission file was changed; no verifier or model session was dispatched. This report is not service acceptance of REQ2.

## Exact inputs and reading scope

- Complete merged statement read: `phase_082/prepared_drafts/S_REQ2_PRE_REVIEW_V3.md`, SHA256 `42401f33c334048371473e6bf0bf8d1f32072e6b5bd40169bf2a5dd66bd19100`.
- Root's author-side diagnostic read: `phase_082/ROOT_REQ2_QUANTIFIER_CHECK.md`, SHA256 `bdb246945c06c4946e5c6349a97e5755bd7ab99954f9fa6d87e4886a4a4eb625`. Its conclusion is independently reconstructed below, not treated as mathematical authority.
- Complete carrying R4 proof read, including Sections 1-6 and its final theorem: `phase_082/tasks/R4/NODAL_MOVING_CUTOFF_RETURN_PROOF.md`, SHA256 `da26baa5e0289963fb6394a28496fcc5b8642602b2118d38f949fdc6c9282747`.

The exact reference dimension-eight argument was independently reconstructed in this reviewer's earlier Schur review, bound to `tasks/R3/RESONANT_SCHUR_ADDENDUM.md`, SHA256 `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a`. This task does not re-audit J's proof, its second-order calculation, or a new complete merged proof.

## Definite counterexample to the literal clause I

The frozen clause says: 'any sequence epsilon -> 0, N >= 6 with eta K2^(2N) D_N² -> 0' has complete real shell eigenspace dimension one eventually and unequal complete I_epsilon far fields.

Take epsilon_n=0 and N_n=6 for every n. Then eta_n=0, epsilon_n tends to zero, and every displayed smallness product is exactly zero. The unique small nodal graphs from H are f_a=f_b=0, so the shell is the unchanged reference shell a<r<b. Its complete real Dirichlet eigenspace at k² has dimension eight: one degree-zero mode and seven degree-three modes. Furthermore I_epsilon=I0, and the two reference balls have equal actual scattered fields by the displayed seed identity. Thus both conclusions of literal I fail for this admissible sequence.

The same issue occurs for any sequence with infinitely many zero terms. Merely requiring some nonzero terms would not justify an eventual conclusion. This is a definite false quantifier in the merged statement, not absence of evidence for the intended theorem.

## Proposed repair exactly matches the carrying proof

Replace the general sequence premise by: 'any sequence of nonzero real epsilon with 0<|epsilon| -> 0, and integers N >= 6'. Equivalently, epsilon_n belongs to R minus {0}, epsilon_n tends to zero, and N_n is an integer at least six. Retain the same smallness condition and the eventual conclusion.

This is exactly the hypothesis in R4 Section 4 ('a sequence of nonzero real epsilon tending to 0') and its final theorem ('epsilon_n in R minus {0} tending to 0 and integers N_n >= 6'). It introduces neither a new geometric assumption nor an unproved extension. It also preserves both signs of epsilon and allows fixed, jumping or diverging N, provided the stated smallness condition holds; N -> infinity is not needed for this general clause.

The proof uses positivity of eta at two substantive points. First its full rank-eight spectral reduction gives

    L_f = k² Id + epsilon H_* + R,
    ||R|| <= C eta² K2^(2N) D_N²,

where H_* has one zero and seven fixed nonzero eigenvalues, whose absolute values have positive minimum mu_*. For nonzero epsilon the hypothesis gives ||R||/eta -> 0, so seven eigenvalues are separated from k² by at least eta mu_*/2 eventually. The exact actual nodal field retains one eigenvalue at k²; the complete Riesz projection excludes any outside mode entering the window. The graph smallness required earlier follows because

    eta K2^N D_N = sqrt(eta) sqrt(eta K2^(2N) D_N²) -> 0.

Second, the physical return contradiction uses a nondecaying plane component with amplitude eta>0 after constant-phase normalization; the radial incident part and outgoing scattered field are O(1/r). At epsilon=0 that contradiction disappears, consistently with the seed pair. Thus the repair retains precisely the regime actually proved.

The particular factorial regime has fixed 0<q<1/2. It yields eta K2^(2N) D_N² = eta^(1-2q-o(1)) -> 0. This does not add the endpoint q=1/2 to I, and the repair should not change that range.

## Other zero and sequence boundaries in F-J

F explicitly has 0<eta<eta_tau and small nonzero epsilon in its infimum claim; its logarithmic exponents and maximal cutoff are interpreted on that punctured neighborhood. G explicitly has 0<|epsilon|<eta0. Neither includes zero, and no additional zero-parameter correction is needed there.

H's nodal construction can validly include epsilon=0. At zero the graphs are the reference walls, the auxiliary and full illuminations both equal I0, and the full residual and the stated upper bound both vanish. Its critical-cutoff consequence separately assumes epsilon>0. Therefore excluding zero from all of H would unnecessarily narrow a valid construction.

J already requires positive epsilon. Along N -> infinity, its condition epsilon D_N K_*^N -> 0 implies epsilon -> 0, because D_N K_*^N tends to infinity. No extra epsilon -> 0 hypothesis or nonzero restriction is missing there. Positivity does not extend to signed activation by this wording check.

There is a separate **asymptotic wording clarification** in J: its conclusion should read 'eventually along that sequence, that subspace has exactly one real k² eigenfunction', and the ensuing full-field inequality is correspondingly eventual. An asymptotic premise cannot constrain arbitrary initial sequence terms. The root has stated its intention to insert that phrase. Unlike I's explicit zero counterexample, this is a clarification of how the already asymptotic sentence is scoped; no counterexample to J's intended eventual theorem or audit finding about its carrying calculation is asserted.

No other zero-parameter or sequence-boundary correction was identified in F-J. This limited statement check makes no new claim about the correctness of J's proof or the complete merged REQ2 proof.

## Binding limit, reproduction and remaining arrow

This report binds the V3 bytes above and the proposed exact repairs. No corrected successor statement was supplied and hash-checked before this report was saved; a future submission must be compared with the actual repaired bytes. The historical V3 and any frozen request/response remain preserved. REQ2 service acceptance is not asserted.

Reproduce the issue by substituting epsilon_n=0,N_n=6 into V3 clause I, then compare R4 Section 4 and its final theorem. Reproduce the valid repaired scope by following the spectral estimate divided by positive eta and the nondecaying-plane contradiction. For J, check only that positive epsilon and its sequence condition imply a punctured approach to zero and qualify its conclusion as eventual.

Within the intended nonzero-parameter I theorem, no new unsupported implication was found in this quantifier check. The first open original arrow remains a complete admissible physical result for the original coefficient-one plane, beyond the specified auxiliary family. Original status: UNRESOLVED.
