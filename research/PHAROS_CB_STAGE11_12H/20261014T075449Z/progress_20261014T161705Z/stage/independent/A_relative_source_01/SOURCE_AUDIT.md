# A08 source audit — completion of the existing sub54 check

This closes the source-record portion of the check already reported in REPORT.md and GAPS.md. It adds no mathematical conclusion, repair, or acceptance. The author object remains the saved 80,179-byte inputs/A08/WHOLE.md, SHA256 e9fa6bd3c8ff6caa07a589007c885ea62bc1fcfe74aea7895cc635b7072f6780. The two required corrections remain exactly those in GAPS.md.

## Evidence and reading convention

The earlier checker session's own public tool observations were recovered from subagents/sub54/.codex-home/sessions/2026/10/14/rollout-2026-10-14T23-31-12-01a13b09-fa4b-7f41-833a-50a191dd37c2.jsonl. RECOVERED_PUBLIC_READ_COMMANDS.jsonl preserves the original tool requests; RECOVERED_PUBLIC_SOURCE_OBSERVATIONS.jsonl preserves selected exact public results, source excerpts, hash receipts, failed native reads and terminal error. Their `ordinal` fields refer to that original session. No worker-private memory, another checker's private record, or another project's evidence was consulted. Recovery of a tool result is identified as recovery, not represented as a new original-source fetch.

The author ledger inputs/A08/SOURCE_READINGS.md was itself read, but its reading claims are not assigned to this checker. The checker's actual exposures are in READING_EXPOSURE.md. A file copied or extracted in full is an acquisition; only displayed passages receive reading credit. No complete ancestral literature or raw finite-algebra re-verification is claimed.

## 1. Direct analytic input: compact Riesz representation

Primary source: Terence Tao, *245B, Notes 12: Continuous functions on locally compact Hausdorff spaces*, 2 March 2009, Definition 8, Theorem 24, Section 2 compact-case proof. Original URL: https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/ . These are dated lecture notes, with no arXiv identifier assigned here.

Precise used statement: a positive real linear functional on C(K), for compact metric K, is integration against a unique finite positive Radon measure. Definition 8 specifies local finiteness and inner/outer Borel regularity. Theorem 24 is stated more generally for sigma-compact locally compact Hausdorff spaces; only its compact case is used.

Actual checker reading: web opens/finds at 15:41:38–15:42:59 UTC. The initial `find` landed in comments, so it was followed by opens at displayed lines 140, 176, 234 and 211. The returned text contains Definition 8 at lines 69–73, Theorem 24 at line 167, uniqueness at 169–175, and the compact-case existence proof at 176–233. The final relevant returned block is original ordinal 238; ordinals 203, 211, 219 and 228 preserve the preceding observations. This is reading of the theorem and its compact proof, not a claim to have read all comments or all notes in the series.

Application already checked in REPORT §1 and author PROOF §1: K is a fixed compact Euclidean ball containing the supports. The uniform mass bound makes the limiting positive functional bounded on continuous tests by uniform approximation. Positivity, linearity and compactness supply exactly the theorem's hypotheses; uniqueness identifies the whole distributional/continuous-test limit. No monotonicity of the regularized densities is asserted. The phase-positive-part construction uses the same input. No Kato, coarea, finite-perimeter or BV-chain theorem is substituted for the explicit regularizations and normal-strip arguments.

The arXiv theorem-search hits 1910.00191 and 1409.2662 occur in the AUTHOR's ledger. This checker did not acquire/read those papers and does not cite them as checked dependencies.

## 2. Inherited exterior PDE and representation input

Primary source: S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305, DOI 10.1017/S0962492912000037.

The attempted repository URLs https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf and https://people.bath.ac.uk/eas25/acta_numerica_final.pdf returned Internal Error in the earlier session. Successful reading instead used the project's existing original-paper text at literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt. The PDF was byte-bound, not newly visually read. Recorded SHA256 at 15:50:24 UTC, original ordinal 325:

* PDF: bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32.
* Text: d58b630a3207385f4d410eb1a54a3f120129f0f87747b531ec128b1ca7d7d1c8.

Actual portions displayed: title/author opening; text lines 150–215, 730–860, 980–1070, 1078–1097, 1295–1345, 1742–1804 and 8998–9026, together with locating searches. These cover the used normalization/orientation, radiation and far-field statements, exterior solvability, Green representations, relevant layer mapping statements, the displayed combined-field existence argument and the connected-domain convention. The exact requests and results are preserved; no full 217-page-paper reading is claimed.

The carrying roles are:

| Original location | Statement used | Hypotheses at the A08 interface |
|---|---|---|
| (1.2), (2.9), printed pp. 90 and 104–105; Lemmas 2.5–2.6, p. 105 | Outgoing fundamental solution, Sommerfeld condition, smooth far field and limiting flux | Dimension three, fixed k>0 and original outgoing fields; the paper's far-field coefficient is F/(4pi) in FF4. |
| Exterior problem (2.12), Theorem 2.10, pp. 105–106; Theorem 2.27 and Corollary 2.28(i), pp. 126–127 | Unique outgoing exterior solution for complete-boundary H^(1/2) Dirichlet data | Each original material is bounded with smooth, hence Lipschitz, complete boundary and connected own exterior. This is not an interior real-frequency inverse. |
| Theorems 2.20–2.21, pp. 116–117, equations (2.47)–(2.48) | Interior S(partial_n u)-D(trace u) and exterior D(trace u)-S(partial_n u), zero on the opposite side | Same normal from material into its own fluid and kernel exp(ik|x-y|)/(4pi|x-y|). Actual complete traces are used. |
| Appendix A definition/convention, text 8998–9026 | A domain is connected; a Lipschitz open set need not be | The assumed connected own fluid is retained. No connectedness or regularity of the entire common-fluid boundary is invented. |

The accepted edce6d1507222d53 proof §§0–2 supplies the already checked application: regularity of actual own-wall traces, p-Q_i as the zero extension, and the signed surface source. Its direct analyticity/zero-far-field argument uses an outer sphere and continuation only in the unbounded common fluid. A08's compact W does not extend a PDE solution through material or equate fields on hidden components. The 4cd51a75ed22d09d part-6/proof-§7 interface retains the complete hidden decomposition.

The displayed CWGLS proofs refer onward to other literature. Those ancestral books/papers were not newly acquired/read by this checker. The scoped audit checks the primary paper's relevant statements and displayed arguments against the accepted carrying use; it does not claim a new proof of every result in that bibliography. The incidental Liu (1995) citation in the layer-potential discussion is not the withdrawn uniqueness manuscript identified below.

## 3. Inherited boundary smoothness input

Primary source: John K. Hunter, *Notes on Partial Differential Equations*, author PDF https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf . The title page actually returned at 15:42:24 UTC says revised 6/18/2014. No local PDF acquisition/hash or whole-book reading is claimed.

Used locations: (4.34)–(4.35), printed pp. 110–111, and Theorems 4.30–4.31 with the boundary-flattening/normal-derivative argument, printed pp. 114–116. The web parser's zero-based PDF pages are P119–P121 for printed pp. 114–116. The theorem statements are at returned lines 10587–10601 and 10709–10721. The title-page observation is in original ordinal 228; boundary/equation observations are in ordinals 211, 219 and 328. A `find` for the word June failed; the explicit title-page revision was obtained afterward.

Precise used assertion: for a bounded C^(j+2) open set, uniformly elliptic divergence-form leading coefficients of class C^(j+1), right-hand side in H^j, and a weak solution in H_0^1, one has H^(j+2) regularity with the stated right-hand-side plus L^2 solution estimate, for integers j>=0. Here the actual operator has leading matrix Id. Real and imaginary parts are treated separately.

The application in accepted edce proof §0 was actually read: multiply the actual own-exterior solution by a smooth cutoff equal to one at the original walls and zero near an enclosing sphere. The bounded truncation has smooth complete boundary, zero Dirichlet trace, and right-hand side k^2 times the cut-off field plus interior smooth commutators. The regularity estimate bootstraps; the carrying proof supplies the local Sobolev embedding argument. Thus no nonresonance, real-frequency invertibility, analytic-wall assumption or regularity of a fictitious common-fluid wall is imported. Reading credit is for the displayed theorem, equation and boundary-proof passages, not for all earlier functional-analytic arguments cited in the book.

## 4. Accepted interfaces and unverified overlap

The native fact_get(edce, with_proof=true) and fact_search each returned `Error executing tool` once in the original session; neither was retried. Current continuation makes no native call. The authorized fallback was the complete local baseline/native records and known main bindings. inputs/BASELINE_BINDINGS_SELECTED.json records main's 08:00:30 UTC baseline binding; inputs/MAIN_FACT_BINDING_19B530.json records its 14:32:09 UTC accepted-successor binding. These are preserved provenance, not a fresh live graph query by this checker.

The actually used/read scopes are specified in READING_EXPOSURE.md: edce own-fluid §§0–2; 4cd part 6/proof §7; e134 lawful jets and actual-phase entrance; ca96 actual two-phase conormal/source companion and accounting; 19b complete carried statement and complete accepted source consumer; a47 nested positive-part/modulus METHOD only. The 323,193-byte 19b proof extraction was acquired, not rereviewed as raw algebra. Separate aa913 algebra, other ancestors and their full proofs are not claimed as new reads. Empty direct external-reference metadata in a saved accepted interface does not erase its inherited dependencies.

The A05 comparison and old nested post-review cosine note were read only after the freeze, for overlap. They remain unverified awareness in this check. MAIN28/29 were named in the task/author ledger; no separate full-body reading of either is claimed. The author ledger's MAIN29 reading is not this checker's reading.

The standing warning is retained: Liu arXiv:1610.03237v8 is withdrawn; v7 is not used as a valid general uniqueness dependency. No claim in this audit relies on that manuscript.

## Audit disposition

The recovered sources support the limited analytic roles already discussed in REPORT.md. This file changes neither its scoped pass nor its two required qualifications. G1 does not establish nonvanishing; G2 allows the logarithmic coefficient to be zero. No new opposite source sign, source nullity, P-zero exclusion or CB/SC uniqueness conclusion is supplied. This remains advice, with zero native submissions.
