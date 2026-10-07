# M54 same-session resumed receipt review

Reviewer: finite_span_attack, GPT-6 Astra / ultra.
Review type: receipt, source binding, evidence-scope and preservation audit.
This is not another independent native mathematical audit, an HTTP result,
a certificate replay, or a new proof verdict.

## 1. Result and exact identity

The inspected receipt is the completed original native audit
20260909T001930Z_7cfee0c8559e, resumed in session
01a08388-b9bc-7353-856d-c7fe9a76ac6d after its first process ended
with a quota error. Its native verification.json says correct,
with no critical errors and no gaps. This report confirms the receipt
and its stated scope; it does not replace the native proof checking
with a new independent review of the 790 KB mathematical packet.

The public candidate is
continuation_009/verification/M54_actual_curvature_and_entire_countertests.

Exact binding anchors:

| Artifact | SHA-256 |
|---|---|
| Original request.json | ed8597765e404c1756de02e841683869a57450856a85a423752d58f2a6ca3172 |
| Original native prompt.md | 02f27a98d24409788e0d12fef2f38c507d6f56b082af533b3ae289ce2d1633ed |
| Original private log.md | d1bb38197789cdf913a7bb854ab4043aaba8cb04af09a48d1ba73e405fde0db0 |
| Native verification.json | a9ca2dc9cce3d9b84114fc09440822702de71e6b9a63110980519b383480415d |
| Native complete RESULT.md | c63ea1168fa38eba0e1cc70c67ed453b481aeea6c524fe81809ab5c770b9c153 |
| Resumed native log | e8a92719cc18821eb8708f7f1502d5c1b953c5b0b33b6a7df2a6a368815bc4f6 |

The observed model banner is gpt-6-astra with ultra effort.
NATIVE_RUN_BINDING.json explicitly leaves effective_backend
UNVERIFIED; this receipt review does not upgrade a banner to
independent verification of a backend.

The new check_receipt.py ran once with the installed Python interpreter
and exited zero. It read, hashed and compared artifacts; it did not
import flint, execute any mathematical certificate, call a verifier,
modify an old source, use Git, or control the native process.
Its full output is receipt_check_output.txt.

## 2. Request, prompt, public copies and original failure

The native prompt is 799,071 bytes. The verifier protocol wraps the
request as a run identifier, Statement, a protocol period, Proof and
the closing instruction to use AGENTS.md. The checker removed only
that explicit wrapper and normalized CRLF/CR to LF and outer whitespace.
The complete remaining Statement and Proof equal the corresponding
request.json strings. The public statement.md and proof.md have the
same complete normalized contents. This is a full text comparison,
not a title/hash-prefix or excerpt match.

The author source and three appended complete proof files have their
recorded exact source hashes and occur in full in the request proof:

- actual_curvature_synthesis/PROOF.md;
- entire_countertests_packet/PROOF.md;
- the complete public M50 proof packet;
- the complete public M51 proof packet.

These bindings show what the native process received. They do not
claim that this receipt review freshly reread and re-proved every
line of all appended historical carrying texts.

The original TRANSPORT.json is preserved with
state TRANSPORT_UNCERTAIN and HTTP Error 500, observed at
2026-09-09T00:28:48.130092Z after a start at 00:19:30.352590Z.
The end of the original native log contains two usage-limit errors
and no successful final verification write. It is still exactly
1,034,826 bytes with its original hash. Keeping that transport file
unchanged preserves the failure; the later completion is recorded
separately rather than silently rewriting the earlier result.

RESUMED_TRANSPORT.json records the same-audit CLI resume, start
2026-09-09T01:34:01.597669Z, finish 01:37:58.735186Z and exit zero.
Its explicit flag is http_response_available=false. The original
and resumed native banners contain the same session identifier.
The resume prompt supplies operational continuation and preservation
instructions, no required correctness outcome and no new author proof.

The resumed native log records completed
validate_verification_output and write_verification_output calls.
The appended native event records report output validation, successful
write and the exact final JSON hash. The final public
verification.json and resumed_result.raw.json are byte-identical
to the native file. The latter is an exported native output, despite
the word “raw” in its filename; it is not an HTTP response body.
The resume final.md parses to the same JSON.

## 3. Preservation and manifests

The saved pre-resume BASELINE.json has 33 entries. Every current
original file matches its baseline byte count and SHA-256.
This includes the original prompt/log and all then-existing
subaudit outputs and code, including the incomplete initial
certificate extraction.

The consolidated native CHECKSUMS has 36 entries. Every listed
hash matches the actual file. Its path set is exactly all actual
files under the run directory except log.md and CHECKSUMS.sha256,
the two explicitly excluded files. The two preserved local
manifests also match: 13 physical entries and seven countertest
entries. Their earlier CHECKPOINT decisions were preserved and
were not changed to fabricate three independent full verdicts.

There are three evidence directories:
audit_physical, audit_countertests and audit_asymptotic.
The first two contain complete scoped RESULT reports.
audit_countertests also contains a separate complete secondary
physical-ray assembly review. audit_asymptotic contains three
exact-arithmetic source/output/log triples; it has no separate
RESULT.md. Its written infinite-tail/asymptotic coverage is in
the original verifier's sequential records and final root report.
Thus “three evidence lanes” must not be misreported as three
standalone independent theorem approvals.

All 41 checked public copies agree byte-for-byte with their actual
native source files. Short .log files exported with the additional
.txt suffix retain their original bytes; the name mapping is
recorded in REQUEST_AND_PRESERVATION_CHECK.json.
Full private logs and raw memory are not copied into this review.

## 4. The 49 sequential checks and four references

The complete 49 statement-check records, all four reference-check
records and the final native RESULT were read. Their timestamps
range from 00:23:47.941155Z to 00:28:46.885339Z, before the resume.
The failed-check file is empty. Initial conditional records remain
present; the final sequential record explicitly closes their
carrying dependencies. In particular the dependency resolution
was already recorded immediately before the quota interruption.

On resume, events record 49 existing statement checks and four
references, preservation, integrity verification, final report
synthesis and the native output write. They do not constitute
49 new checks or a second independent fresh audit.
CHECK_SCOPE_INDEX.json supplies ordinal, location, timestamp and
status locators without publishing raw memory contents.

The carrying scope of those records is:

- Exact M47 full load, current/degree-one correction, global entire
  regular field, outgoing companion and actual moving-boundary
  estimates, with the interpolation shift and cubic incident
  remainder retained.
- The actual infinite first-order inverse: its finite 64+64 block
  computation is combined with the separate written all-tail
  argument and Neumann bound.
- The same canonical defect N, positive central basis, full actual
  radiation decomposition, real localized Bessel symbols, complete
  angular conversions, completed-product transfer and the additive
  two-root physical-ray calculation.
- The genuine necessary incident-to-defect equations and the
  finite-order real-sphere distribution upper envelope.
- Fourier characterization including elimination of normal
  derivatives, dyadic local-field interpolation and the exact
  distribution-topology boundary.
- Countertest A's joint entire field curve and escaping second
  jet, and countertest B's local germ, supported distribution
  coefficients and zero common analytic radius.

The four references were checked by the native audit with these
specific boundaries, which this receipt confirms against its records:

1. Kirsch Theorem 2.1 concerns the first derivative for a fixed
   incident, sound-soft C2 boundary and real C2 deformation.
   Higher-order, variable-incident and smooth-observation estimates
   are supplied by the manuscript's own fixed-domain proof.
2. DLMF spherical Bessel/Hankel identities use h=j+i y; the positive
   sum-of-squares is a Hermitian modulus statement on real radii.
   Radial derivative and full normalized-series conventions match.
3. The Ferrers convention includes (-1)^m; the actual positive
   central basis is minus the m=1 Condon–Shortley polar factor.
   It is not silently exchanged with a complex branch convention.
4. arXiv:2004.01508 is related context for spherical distribution
   extensions. Its k=1 minus-sign convention is distinguished
   from the manuscript's k>0 plus-sign convention, and its
   existential weighted exponent is not promoted to a fixed
   Sobolev-exponent converse. The supplied elementary Fourier
   proof, not that quantitative characterization, carries the result.

This review did not perform new reference searches or claim a new
independent full reading of these primary works; it checked the
actual native reference receipt and exact applicability limits.

## 5. Actual computation evidence, without replay

All five complete mathematical code sources were read and verified
as complete normalized blocks of the original submitted prompt.
Their actual files and outputs were hashed. The structural output
checks below are receipt checks, not recomputation of ball arithmetic
or exact identities.

| Existing computation | Actual source SHA-256 | Recorded output scope |
|---|---|---|
| First-order certificate | 3ddec383ae315f4c1bc6947cd475b2991f23155f8eb1efee809194b95f5a00a1 | 768-bit Arb/Acb, two 64-by-64 blocks, 128 row enclosures, root boxes, scalar tail bound |
| Actual N intervals v3 | 39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b | 2048-bit, cutoff 129, 48 selected coefficients enlarged by analytic tail errors |
| Exact angular identities | 532b47bac3fb66b684af1dad74a02ed0e0acc4e2f4013570418ee1311b93f997 | 3981 finite identities |
| Exact Watson identities | 4a9885624e82bbfdb74b0645a38dbd83984f4ec50779abd58c3a90c171e3d573 | 277 finite identities |
| Exact completed-kernel identities | 755821ba9d2c91a5e657316061e45ebe29fe5a325e6c38aa84084e94585b0a6d | 121 finite identities |

The first certificate's actual fresh JSON equals its supplied
JSON after parsing, and its full stdout is the expected summary
of that same object. The initial extraction omitted exactly the
last print statement; its code and written initial JSON were
preserved. The completed source was copied and run again in the
original audit. Initial and complete output JSONs are byte-identical.
This is a preserved extraction deficiency, not a false mathematical
failure or an invented successful stdout log.

The actual-N JSON binds its own executed code hash. All 48 raw
stdout JSON rows equal the corresponding final JSON rows.
The result explicitly remains conditional on the complete M33
inverse/tail proof. It includes all-positive degree-75 input signs
and the normalized degree-77/79 sign change, so it does not claim
one sign for the entire sequence. Large finite forced coefficients
do not themselves prove nonrapid decrease or the physical-ray law.

The angular/kernel logs equal their complete JSON objects.
The Watson log equals the JSON summary with the 277 individual
check records omitted; all those records say passed, and its
embedded source hash matches the actual file.

The finite calculation and infinite reasoning are distinct:
the first computation verifies the finite inverse and numerical
constants, while the written all-tail proof supplies the infinite
operator conclusion. The second encloses selected coefficients
of the actual infinite object only using its separately proved
error bounds. The physical-ray lower bound instead uses the full
symbol/radiation/angular/transfer chain and a two-root subsequence.
None is derived from a long but finite list of coefficient values.

## 6. Main physical implication and density normalization

The complete actual_curvature_synthesis/PROOF.md was read for
this receipt, together with the actual statement and relevant
full M51 Fourier/dyadic/topology sections of the submitted prompt.

The exact M47 field v2_star is constructed by whole-sphere radial
interpolation, not defined by a finite truncation. It is entire
and has a complete outgoing companion. On the actual polynomial
graphs the incident
(1-epsilon)U0+epsilon p+epsilon^2 v2_star
gives true O(epsilon^3) far-field agreement. The quadratic
coefficient is v2_star, whereas the second derivative is
2v2_star; the M50 application preserves that convention.

If this particular v2_star were a finite-order real-sphere
distribution extension, its same positive-basis central equations
would give a polynomial(T) exp(bT) upper bound for Ev N(iT).
The separately audited additive two-root formula for that same
canonical N gives, on its explicit sequence,
a nonzero multiple of r_n^5 exp(bT_n+3r_n/2), with T_n proportional
to r_n^3. This contradicts the upper bound. The argument uses
a subsequence; it does not assume a zero-free function or a
lower bound at every large T. The complex angular test is not
a claimed particular real spatial growth ray for v2_star.

The Fourier defining-function proof makes a tempered global
Helmholtz solution exactly a real-sphere distribution extension,
including exclusion of normal derivatives. Thus actual
nonmembership implies non-temperedness, and consequently absence
of a global polynomial pointwise bound. It does not specify
a growth rate or a fixed real ray.

M51's dyadic path has individual Herglotz-valued fields but the
same local quadratic jet v2_star. Its density path therefore
cannot be twice differentiable at zero in strong D'.
The second obstruction is precisely to a common finite-order
bound for the densities of

    [I_epsilon-(1-epsilon)U0-epsilon p]/epsilon^2.

It is not an assertion of unnormalized density blowup or weak
discontinuity for the actual M47/M51 incident path. Countertest A
separately proves those stronger unnormalized assertions for its
explicit exp(sqrt(l)-l t^2) coefficient family by one fixed smooth
test. These two distinct results must not be merged.

Countertest B supplies entire distribution-Herglotz coefficients
supported at d, each of order at most 2n, but no common global
analytic parameter radius. It does not exclude a smooth Borel
curve or flat modifications and does not establish divergence
of the actual canonical shell recursion.

## 7. Receipt conclusion and exclusions

All inspected binding and preservation checks succeeded. The
native correct/0/0 verdict is a completed receipt from the same
original independent audit; its original HTTP failure remains
visible and no HTTP response is claimed. This report is only an
independent receipt/scope review, not a new independent native
audit or a mathematical re-verification of all carrying proofs.

No original fixed-plane uniqueness result, nonzero-parameter
exact physical equal-data pair, obstacle continuation to epsilon=1,
M53 premise, arbitrary all-mode extension, proof-assistant result,
or publication/state promotion is certified by this receipt.
The raw private logs and run memory remain in place and are not
exported here. No certificate was rerun.

