# R2 addendum 001 — bounded equivalence check of candidate002

**Terminal verdict: PROVED — limited to candidate002's scoped response theorem.**

**FIRST unsupported implication: NONE within that explicit scope.** The four substitutions preserve the mathematical scope reconstructed in my initial review. No carrying conclusion, source, response normalization, observation norm, or control assertion changes. This finding follows from a complete reread of the new statement and proof and a semantic check of each substitution, not from hash equality or the author's description alone. It is native review, not service acceptance or a CB/SC terminal conclusion.

The initial report and every initial binding, tool log, and checksum remain immutable. This addendum is a separate assessment of new bytes. No new proof, carrying repair, discovery, descendant, service request, or outside source was introduced.

## 1. Actual reads and exact-byte comparison

I read the following candidate002 files completely in this continuation:

| File | Actual content intervals | SHA256 |
|---|---|---|
| STATEMENT.md | 1–45 | a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7 |
| PROOF.md | 1–58, 59–111, 112–167 | d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074 |
| DIFF_AND_SCOPE.md | 1–14 | b36d5c5ea90be37b398c2119a99fc4aa4fc97a4033a34267402ad47fbe19a907 |
| FROZEN_BINDING.json | 1–51 | 64fd8d45dca1e561be548cb6d55bb69e24eeeae1dbff94e3fc952937c29762bc |

For each of the following five files, I independently compared the full byte arrays between candidate001 and candidate002, recomputed SHA256, and checked the candidate002 manifest. All five are byte-identical:

| Copied file | Bytes | Prior complete mathematical/content read reused |
|---|---:|---:|
| DEPENDENCIES.md | 5810 | candidate001 lines 1–31 |
| PRIOR_SOURCE_BINDING.json | 1727 | candidate001 lines 1–32 |
| priors/C067_SECOND_JET_MATHEMATICS.md | 11487 | candidate001 lines 1–189 |
| priors/C067_SIGN_MATHEMATICS.md | 11398 | candidate001 lines 1–268 |
| priors/C099_CORRUGATION_MODEL.md | 3418 | candidate001 lines 1–37 |

These five bodies were not reread as mathematical text in this continuation. The earlier FULL reads are reused only after independent direct-byte and hash equality checks. Programmatically reading byte arrays for comparison is not reported as a new mathematical reread.

I also verified that all eight candidate001 input files still match the immutable initial INPUT_BINDING.json. Applying the three literal statement substitutions and the one proof substitution to the original UTF-8 contents reconstructs the candidate002 files **byte for byte**, including all otherwise unchanged whitespace and line endings. Changed lines are exactly STATEMENT.md lines 5, 22, 39 and PROOF.md line 68. Each old substitution string occurs exactly once. There are no other statement/proof byte changes.

DIFF_AND_SCOPE.md is new explanatory metadata. FROZEN_BINDING.json is a new manifest for candidate002 and includes that scope note. Neither is used as a mathematical premise or accepted verdict. The unchanged PRIOR_SOURCE_BINDING.json still names the candidate001 extraction locations; candidate002's manifest separately binds the identical copies. Original historical source hashes remain supplied provenance assertions, not original-file hashes independently checked by me.

ADDENDUM_001_BYTE_COMPARISON.json contains the exact old/new changed lines, literal substitutions, direct-byte comparisons, current manifest checks, and the pre-addendum hash snapshot of all seven initial review artifacts.

## 2. Independent semantic judgment of each substitution

### 2.1 Whole material, boundary, and exterior connectivity

STATEMENT.md line 5 replaces

> with connected material, entire boundary Gamma and own exterior G.

with

> such that D, its ENTIRE boundary Gamma=partial D, and its WHOLE own exterior G=R3\closure(D) are EACH connected.

This is equivalent to the **complete declared scope actually reconstructed in the initial report**. The unchanged dependency boundary explicitly uses a connected own exterior; the old proof repeatedly uses continuation in connected G; and the old statement refers to preservation of all three connectedness conditions. The initial review expressly restricted its finding to this reading.

The replacement is more precise than the isolated old wording. It is not a proof of equivalence to a broader reading in which only D is connected or “exterior” selects only the unbounded fluid component. Relative to either of those broader readings, the new statement explicitly restricts the allowed geometry. The old report did not validate those broader readings, and this addendum does not do so.

The distinction matters mathematically: the weak inverse, far-field injectivity, Cauchy-zero continuation, nonconstant-phase argument, and nonzero limiting boundary response all use the connected whole fluid. The new definition accounts for the entire complement rather than discarding a hidden component. It also makes the entire boundary on which the zero condition and normal q are imposed unambiguous. No cavity theorem, nonresonance hypothesis, or substitute boundary has been added.

### 2.2 Superalgebraic decay does not require monotonicity

STATEMENT.md line 22 replaces

> is positive and decreases faster than every fixed negative power in the sense m_N=O(N^-L) for every L.

with

> is positive and satisfies m_N=O(N^-L) for every fixed L, with no monotonicity assertion.

This preserves the precise estimate already defined by the old sentence. Positivity for each positive integer N and the amplitude formulas t_N=sqrt(Nm_N), epsilon_N=m_N are unchanged. The proof uses only the bounds for each fixed power; it never compares m_(N+1) with m_N. Consequently t_N is still superalgebraically small, the normalized first response is at most t_N, and the normalized nonlinear error is at most C t_N N^6. Every fixed geometry seminorm still tends to zero. No subsequence or new rate assumption is introduced.

### 2.3 The same hypotheses for both A and B

STATEMENT.md line 39 replaces

> Let closure(A) be strictly inside another lawful material B, with positive gap and connected shell, and apply the construction to D=A while keeping the entire B fixed.

with

> Let A and B each satisfy these material, whole-boundary and whole-exterior hypotheses, and let closure(A) be strictly inside B, with positive gap and connected shell. Apply the construction to D=A while keeping the entire B fixed.

This is equivalent to the lawful-material interpretation used in the initial reconstruction. It makes explicit that the physical sound-soft fields and complete outgoing maps for both A and B have the same stated domain hypotheses. It does not assert a result for a less regular B, a B with unaccounted-for fluid cavities, or a disconnected material that the earlier review had somehow validated.

The remaining nested hypotheses are unchanged: strict containment, positive gap, and connected shell. B stays fixed. The entire B-wall collar remains in A's actual fluid for sufficiently small graphs. The observation X still includes both Y_sigma and a fixed complex neighborhood of that whole real collar. Crucially, the fixed-B construction still uses its **own** m_N=||W_N||_X, not the far-field-only norm. The actual relation partial_nuB U_A=q_B+Lambda_B f and both components of the fixed-B mismatch therefore retain their original meaning.

No independent complex source, matched state, motion of B, or new Cauchy range appears. The topology/gap preservation remains the same ambient-diffeomorphism argument, now with the base hypotheses listed explicitly for both materials.

### 2.4 Helmholtz operator versus real DtN part

PROOF.md line 68 replaces

> L Phi+=-delta

with

> (Delta+k^2) Phi+=-delta

while retaining Phi+=exp(ik|x-y|)/(4pi|x-y|) and Lambda=L+iK.

This corrects a notation error in the old text. If the old L were read literally as the immediately defined real part of the boundary DtN, its application to the ambient fundamental solution would be ill-typed; there is no identity equating that boundary operator to Delta+k^2. Thus the two strings are not interchangeable as literal operator identities.

The replacement does, however, state the Helmholtz fundamental-solution identity already required by the explicit outgoing kernel and used in the complete layer-potential argument reconstructed in the initial report. It has the correct negative delta sign for exp(ikr)/(4pi r). The material-outward convention, S^+ Lambda^+=-I/2+K0^+, principal symbol -|xi|, incoming/outgoing smoothing argument, and subsequent commutators are unchanged. L continues to mean Re Lambda in C=M_u L M_v-M_v L M_u. The imaginary part K is still retained.

My initial report did not separately flag this overloaded-L phrase; it reconstructed the layer calculation with the Helmholtz fundamental solution. This addendum records the textual correction explicitly, rather than retroactively rewriting the initial report or pretending that the old literal boundary-operator identity was valid. No carrying proof step changes under the original complete Helmholtz interpretation.

## 3. Carrying-chain check after the full reread

The new explicit hypotheses support exactly the applications previously reconstructed:

- **Actual source and forward estimate:** the pulled weak equation retains the fixed coefficient-one p and the complete outer condition (partial_r-Lambda_R)U=(partial_r-Lambda_R)p. The analytic inverse is a fixed physical forward inverse. Its metric, mass, and third-order C1 remainder are unchanged.
- **True jets and outgoing operator:** the supported real acceleration cancels only the q-parallel part of the exact second trace. The real/imaginary DtN decomposition, full radiative contribution, surface geometry, and two cosine phases remain present. The weak coefficient is still 1/4, and the Taylor factor yields the same final i/4 output coefficient.
- **All outputs and amplitude:** smooth complete observation kernels still transfer the weak wall limit to Y_sigma and separately to X. The polynomial g_N bound and normalized error C t_N N^6 still hold with fixed-domain constants. No angular or spatial tail, near-field requirement, or fixed C^m condition has been weakened.
- **Physical nonvanishing and geometry:** the same-p nonconstant-phase contradiction now has an explicitly connected whole exterior in the statement. The supported real graph remains an ambient image preserving material/boundary/fluid topology and, in the nested case, the gap and shell.
- **Exact-image distinction:** multiplication by bar(q) still distinguishes the purely imaginary nonzero r term from a real first-order normal control. Nothing is asserted about the closure of that image or a two-wall inverse.
- **Fixed-B complete observation:** both traces follow from X and the unchanged own-fluid identity. A zero limiting B value would still imply zero outgoing field outside B and then, by continuation in G_A, contradict the nonzero A trace. The moving-B term h_B(q_B+Lambda_B f) and its exclusion remain unchanged.

These are checks of the reread existing proof. They introduce no new lemma or reviewer-authored carrying repair.

## 4. Separate assessment axes and scope of equivalence

| Axis | Addendum finding |
|---|---|
| Correctness | No carrying gap in candidate002's explicit scope. The connectivity wording is now unambiguous, and the fundamental-solution operator notation is corrected. |
| Increment relative to candidate001 | No additional mathematical result. The scoped nonlinear response estimate is unchanged; this revision clarifies its scope and notation. The initial comparison with the three byte-identical prior proofs remains applicable, rather than being reclassified as a new increment. |
| Matching/state/range delta | None. The same local response limit and fixed-B Cauchy expansion remain; no matched state, residual decrease, closure theorem, or new matching range is obtained. |
| Original CB terminal contribution | Unchanged: an admissible response ingredient, with no original two-wall existence/exclusion theorem or CB/SC completion. |

**Equivalence conclusion:** yes for the original complete connected-material/whole-boundary/whole-exterior validation scope expressly reconstructed by R2; no claim of equivalence to an arbitrarily broader reading of the old standalone sentence, or to the ill-typed literal equation with L=Re Lambda. That qualification is essential to an accurate equivalence statement, not a newly imposed proof repair.

The same single open arrow toward the original target remains: turn this specific generated Cauchy response into a target-aligned correction of the actual complete two-wall mismatch with controlled nonlinear error. None of the four substitutions attempts or establishes that arrow.

## 5. Records, immutability, and pending status

New input, read-scope, exposure, report-binding, byte-comparison, tool-error, and checksum records use the ADDENDUM_001 prefix. The read record distinguishes four fully reread candidate002 files from five files covered by hash-equal and direct-byte-equal reuse of the earlier full reads. The report binding identifies the new packet and this addendum; the initial report's acceptance is not automatically transferred by a hash.

The comparison method was direct byte-array equality for copies and exact unique literal replacements followed by UTF-8 byte equality for the statement/proof. All eight entries of candidate002's frozen manifest were independently checked. This is sufficient to reproduce the finite text comparison without Git or any external service.

No other reviewer report or verdict was exposed. There was no outside source/opinion retrieval and no service, denied-tool retry, Goal, Git, configuration, database, account, or publication action. The requested role/model settings remain those of this existing R2 context; backend identity remains untested. No descendant was created, and no self-close or reviewer contact was attempted.

**Pending requests: NONE.** This bounded equivalence check is complete. M retains responsibility for observing completed status and closing the role; this report is not such a closure action.
