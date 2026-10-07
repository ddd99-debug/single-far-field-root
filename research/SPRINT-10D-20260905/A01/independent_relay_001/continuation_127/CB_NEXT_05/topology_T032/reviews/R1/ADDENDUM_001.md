# R1 Addendum 001: candidate002 scope and byte-equivalence check

Terminal verdict: PROVED

This is a separate native review of T032/candidate002. It does not overwrite or extend the byte binding of INITIAL_REPORT.md. The conclusion below follows from a complete reread of the new statement and proof, an independent check of the four changes, and reuse of the previously reconstructed mathematics only where unchanged bytes were independently verified.

FIRST unsupported implication: NONE in candidate002's explicit scope.

The new packet states the same scoped actual-wall response theorem previously reviewed under the COMPLETE declared connected-own-exterior/CB dependency boundary. It resolves the standalone connectivity wording and the overloaded operator notation. It neither establishes nor claims a matching result, service acceptance or original CB/SC completion.

## 1. Actual reads, comparisons and immutable records

I read candidate002 STATEMENT.md lines 1–45, PROOF.md lines 1–167, DIFF_AND_SCOPE.md lines 1–14, and FROZEN_BINDING.json lines 1–51 in full. PROOF.md was returned in two bounded chunks, 1–90 and 91–167. No necessary read was truncated.

I independently compared all five claimed copies byte-for-byte, as well as checking their SHA256:

- DEPENDENCIES.md;
- PRIOR_SOURCE_BINDING.json;
- priors/C067_SECOND_JET_MATHEMATICS.md;
- priors/C067_SIGN_MATHEMATICS.md;
- priors/C099_CORRUGATION_MODEL.md.

All five are identical to the candidate001 files read completely for the initial review. Their mathematical content was reused, not claimed as a fresh full reread. The new read-scope record gives both the current direct-read intervals and the old complete intervals being reused.

All eight file hashes and byte lengths listed in candidate002/FROZEN_BINDING.json match. That manifest's own independently computed hash is also recorded. Hash equality establishes identity, not mathematical truth.

A separate literal-substitution test reproduced the exact new STATEMENT.md bytes from the old file with three replacements, and the exact new PROOF.md bytes with one replacement. No whitespace, line-ending or other normalization was used for this test. The only changed statement lines are 5, 22 and 39; the only changed proof line is 68. Complete old/new lines and replacement strings are preserved in ADDENDUM_001_DIFF_CHECK.json.

DIFF_AND_SCOPE.md is new explanatory material, and FROZEN_BINDING.json necessarily has new paths, hashes and metadata. Thus “four substitutions” describes the mathematical statement/proof changes, not an assertion that every file in the two directories differs only by four substrings.

The unchanged source-binding copy still names candidate001 extraction paths. This is not a new extraction or a read of the historical originals: candidate002's separate manifest independently binds the identical copies. Original-source hashes remain declared provenance, as in the initial review.

## 2. Independent examination of the four substitutions

### 2.1 Entire material, boundary and whole exterior

STATEMENT.md line 5 now requires D, Gamma = partial D and G = R3 minus closure(D) EACH to be connected.

This is equivalent to the complete connected-own-exterior/CB scope actually audited initially. Candidate001's dependency boundary already required a connected own exterior for the complete outgoing Dirichlet problem, and its proof used that requirement for uniqueness, continuation, source-phase nonvanishing and injectivity. Its topology clause referred to preservation of all three connectedness conditions. The initial review expressly excluded a broader interpretation based only on connected material or on selecting an unbounded fluid component and ignoring other walls.

There is a real distinction between that complete scope and the old isolated sentence. Connected material alone does not ensure connected whole fluid. Candidate002 is not equivalent to an unrestricted standalone reading that admits a shell material with an isolated cavity; such a reading was never validated.

The explicit connected-boundary clause is consistent with this geometric class. For bounded smooth one-sided domains in R3, each separate closed boundary component separates space; an additional component would separate either a material component or a fluid cavity. Connected material together with connected whole complement rules those out. This is the elementary scope check for the clarified wording, not a new analytic response lemma or a carrying repair. Candidate002 in any event assumes boundary connectedness explicitly.

The clarification does not demand simple connectedness, genus zero or ball-like topology where these were not already present. It still preserves SC if present at the base. Most importantly, it does not discard any fluid component: the declared WHOLE exterior itself must be connected.

### 2.2 Superalgebraic decay, without monotonicity

Line 22 replaces the old wording “decreases faster ... in the sense m_N=O(N^-L)” by the explicit estimate for every fixed L and says there is no monotonicity assertion.

These have the same asymptotic quantifiers under the old sentence's stated “in the sense” definition. Constants may depend on fixed L. Neither the previous reconstruction nor the proof used an inequality m_(N+1) <= m_N.

Strict positivity for every positive integer N, t_N = sqrt(N m_N), epsilon_N = m_N, and all limits are unchanged. In particular superalgebraic decay is sufficient for t_N N^j -> 0 for every fixed j regardless of fluctuations of m_N. No subsequence, larger admissible scale or new quantitative rate has been inserted.

### 2.3 The same hypotheses for both A and B

Line 39 now explicitly applies the material, whole-boundary and whole-exterior hypotheses to BOTH A and B before retaining strict nesting, a positive gap, a connected shell and a fixed B.

This makes explicit the lawful-material interpretation used by the old complete packet and by the initial reconstruction. Its unchanged proof needs A's connected whole exterior for the actual A response and continuation, and B's complete actual outgoing problem for the identity

    partial_nuB U_A = q_B + Lambda_B(U_A|Gamma_B).

The new sentence prevents “lawful B” from being read as an arbitrary object with unspecified fluid or boundary. It does not newly validate such objects retrospectively.

The complete B wall is still fixed. Its actual q_B still uses the same original unit plane. No field is evaluated outside its own fluid. The X norm, containing far field and the separated complex observation collar, is unchanged, and m_N for this clause is still the X norm of W_N. It is not the far-field-only m_N reused for near-field control.

The clarification therefore introduces no new hypothesis into the previously reviewed complete lawful/CB scope and no new conclusion. It does make previously compressed standalone requirements explicit. No unqualified theorem about more general A or B is asserted here.

### 2.4 The Helmholtz fundamental solution and L = Re Lambda

PROOF.md line 68 changes the literal text

    L Phi+=-delta

to

    (Delta+k^2) Phi+=-delta.

With Phi+ = exp(ik|x-y|)/(4 pi |x-y|), the latter is the correct ambient distributional fundamental-solution identity. The minus sign is correct. L remains the real part of the boundary DtN in Lambda = L + iK. It cannot literally be the ambient differential operator acting on that fundamental solution.

This is a correction of overloaded/ill-typed notation, not a change of the Helmholtz problem or its sign. The old complete proof and the old prior layer derivation already specified this same outgoing fundamental solution. The initial reconstruction used the Helmholtz interpretation, not an assertion that Re Lambda applied to an ambient kernel equals a point mass.

Strictly, DIFF_AND_SCOPE.md's phrase “No equation ... is changed” should be understood as “no intended analytic identity, sign or argument changes.” The displayed formula's operator notation has plainly changed. This is a noncarrying description issue, not a remaining mathematical gap.

The representation S+ Lambda+ = -I/2 + K0+, principal exterior symbol -|xi|, incoming/outgoing subtraction and smoothing imaginary part remain exactly the same. No new parametrix, resonance exclusion or real-operator approximation is introduced.

## 3. Carrying-chain check after the complete reread

The following were checked in the new text, rather than accepted merely because most bytes were unchanged:

1. The total-field RHS remains (partial_r-Lambda_R)p with the fixed coefficient-one p. Metric, mass and the complete outgoing sphere operator remain present. The connected whole exterior is now an explicit statement hypothesis at each use of uniqueness and continuation.
2. The real compensation still gives Z|Gamma = 2i h Im(conjugate(q)Lambda(qh))/conjugate(q), using the complete imaginary DtN. The commutator has the same negative order-minus-one symbol. The transposition half and real-cosine half give the weak coefficient 1/4; the factor 2i in Z and the separate Taylor half give the final i/4.
3. The full holomorphic observation kernels, C1 analytic forward inverse and every fixed smooth output seminorm are unchanged. There is no finite-mode replacement or deduction of near-field smallness from far-field smallness.
4. The polynomial remainder is still bounded by C t^3 N^5 under the printed smallness condition. With the observation's own m_N, the normalized linear term is bounded by t_N and the normalized remainder by C t_N N^6. The same sequence converges in every fixed geometry C^m seminorm.
5. The exact-image contradiction still equates -|q|^2 h to i r/4. It remains an EXACT smooth real single-wall image statement, not a closure, two-wall range or controllability statement.
6. The fixed-B value/normal expansion still uses its own X-based amplitude and the actual original-plane q_B. Nonzero limiting B value follows from B exterior uniqueness and continuation in connected G_A. The joint moving-wall term h_B(q_B + Lambda_B f) remains expressly outside the claimed fixed-B conclusion.

Thus none of the changes alters a carrying estimate, coefficient, source, domain of physical evaluation, output norm or conclusion. The response construction and its limitations remain as reconstructed initially; the new bytes have been separately checked and bound.

## 4. Separate axes and disposition

| Axis | Finding for candidate002 |
|---|---|
| Correctness | The response theorem is valid on its now-explicit connected material/entire-boundary/whole-exterior class. No unsupported implication was found. |
| Increment relative to candidate001 | Clarified hypotheses, nonmonotonic decay wording, and corrected operator notation. No additional mathematical response result. Relative to the old C067/C099 extracts, the same substantive scoped complete-response/nonlinear-amplitude estimate remains. |
| Actual matching/state/range delta | None from this revision. No matched state, residual reduction, new matching range, target-aligned cone or closure-surjectivity is established. |
| Original CB terminal contribution | Unchanged: no original CB/SC terminal theorem or equal-data pair. |

The initial report and every initial binding, log and checksum remain immutable. This addendum does not claim they originally bound candidate002. The exact new input, read-scope, exposure, literal-diff and report bindings accompany this file; a new checksum file is separate from CHECKSUMS.sha256.

No new carrying proof or repair is supplied. The short scope and notation checks above are verification of the authorized substitutions. No external source, other reviewer report or verdict, service call, denied-tool retry, descendant, Git/Goal/configuration/database/account or publication action was used. Backend identity remains UNKNOWN; the requested gpt-6-astra/max pair is unchanged and was not probed.

Actual new local tool errors: none. Pending request: NONE.
