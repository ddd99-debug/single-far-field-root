# M50 receipt, input binding and coverage review

Reviewer: azimuthal_audit (Peirce), GPT-6 Astra/ultra.
Receipt check performed 2026-09-09, with the saved mechanical observation at
2026-09-09T00:06:10.908235+00:00.

**Conclusion.** The saved complete native M50 verdict is `correct`, with zero
critical errors and zero gaps. The public complete request is bound to the
native prompt and returned verdict, and the requested detailed reports cover
both combined statements and their carrying proofs. This review identifies no
remaining substantive correction to the scoped M50 statement. The original
fixed coefficient-one plane-wave obstacle-uniqueness problem remains unresolved.

## 1. Reviewer role and actual work

I authored the new Stokes-ray proof and several older carrying interfaces. This
is an author-side receipt and coverage review, **not another fresh independent
verification of my proof**. The independent fresh verification being reported is
the native session in
`.runtime/verification/results/20260908T235243Z_4008c11eb22a/`.

I read the complete native `RESULT.md`, all 18 records in
`root_statement_checks.json`, the full `two_saddle_audit.md` and
`herglotz_audit.md`, all 42 entries of `source_bindings_checked.json`, and the
complete `replay_comparison.json`. I additionally inspected the replay manifests,
the comparison program without executing it, native verdict/state files, the
public combined statement and transport/request records, the pre-request freeze,
the complete-source coverage manifests, and relevant exact log records.

The only program executed for this review was the new standard-library
`check_receipt_bindings.py`. It reads saved bytes/JSON and writes this review's
mechanical record. It makes no network requests and executes no mathematical
certificate, solver or verifier. No existing source or native artifact was
modified. I neither consumed the handle nor controlled any process.

## 2. Exact input-to-verdict chain

The public package is
`continuation_009/verification/M50_actual_ray_and_distribution_Herglotz_obstruction/`.

| Artifact | SHA-256 |
| --- | --- |
| Public `request.json` | `bffd8853ad7006021bf5f33daa469eaed552d11464fe811b48b5ee1963bb6a53` |
| Native `prompt.md` | `64c77c645f74a5902ec5a02085a5ea58623dbc536e53a56299d409be9447c9e7` |
| Native `verification.json` | `b77dd04e44448486ae6f4f09ec0cde4b8b0d1806ffc86abcc11ab69b77a1bb88` |
| Public `response.raw.json` | `2ff628a076bbf54db95281b051d6cbe636b21548d0547e0fd077f21e8a22a8e4` |

The request contains the two string fields `statement` and `proof`. Reading
UTF-8 with universal newlines, the entire public `statement.md` equals the
statement value (9,442 characters), and the entire public `proof.md` equals the
proof value (562,424 characters). Each complete value occurs exactly once in the
native prompt, at decoded offsets 50 and 9,501 respectively. This is complete
text containment, not title matching or a partial excerpt check. Exact original
file bytes are hashed separately; newline normalization is not passed off as
byte identity.

The complete combined author statement equals the request statement. The full
actual-Herglotz corollary is present in the request proof, followed by the whole
Herglotz mapping proof, the whole new Stokes-ray proof, and the complete 518,893-byte
M46 carrying proof packet. All seven files in the pre-request source freeze and
the exact request spec still match their recorded hashes and lengths. The
pre-request freeze's historical wording “no verdict yet” remains unchanged and
is not a current status claim.

The native verdict and public response have identical parsed JSON content. Their
different byte hashes reflect their separate serializations; byte equality is
not asserted. The public request and response hashes agree with `TRANSPORT.json`.
The native prompt/verdict hashes also match the saved root observation for this
exact run. Thus the `correct` verdict is bound to this complete input.

## 3. Complete-source and computational coverage

All 42 native source-binding entries still match the actual files, both their
expected and native-observed hashes. These are **42 manifest entries covering
25 distinct source paths**, not 42 distinct mathematical dependencies. All
59 files named by the native checksum list also match at this observation.

The 21 complete-source containment checks in the Herglotz `MINIMAL_PACKET.json`
were rechecked directly against the complete M46 body. The new Stokes proof is
separately appended. The broader Stokes coverage record correctly marks two
items absent from the old M46 body: an old source-mapping JSON and c009
`INITIAL_JUDGMENT.md`. These are mapping/scope records, not omitted carrying
mathematical proofs. Their actual hashes and their recorded absence also match.

The native replay records contain nine successful script runs, each with exit
code zero and empty saved stderr. The current author script and native copied
script hashes match in all nine cases. This review compared saved results and
did not rerun those scripts:

- The entire saved 768-bit first-order Arb JSON equals the supplied certificate;
  both finite inverse blocks have dimension 64.
- All 48 saved actual-N interval rows equal the supplied v3 rows.
- The exact rational checks concern the range/angular, output coefficient,
  localized, shifted, angular closure, Watson and completed-kernel identities.

The initial replay manifest records an unsuccessful **path lookup**, using
`actual_defect_countertest` instead of `actual_defect_attack`. The separate
`replay_actual_N_manifest.json` preserves that history, identifies the correct
author source, and records its actual successful run. The initial missing path
is not counted as a successful execution and is not concealed.

The native reports explicitly separate the finite inverse bounds from the
written all-index tail estimate and Neumann argument. Likewise, the interval
table is not used to infer asymptotic growth or a nonrange theorem. The infinite
claims are addressed by the written mathematical audits. The nine replay runs
are evidence from the native session; this receipt check adds no new numerical
or mathematical verification run.

## 4. Coverage of the new mathematics

The root's 18 sequential records are all marked checked, with no errors or gaps.
They address the following carrying interfaces substantively, rather than
adopting earlier verdicts as premises.

**Direct physical-ray asymptotic.** The two-saddle audit reads the compact beta
representation on the ray itself, retains both tying cubic roots, and checks
their constants and phases. It does not take an unproved limit of the earlier
open-sector theorem. It checks the all-tail localized symbols, the angular
corrections, and the actual standing, radiation, D and Q contributions. It keeps
the completed output multiplier after multiplication. The outer leading
plane/Q-G cancellation and its next coefficient, the inner compressed exponent,
the two-radius constants and the even-part factor are all addressed.

**Zeros and completed transfer.** The report verifies the additive short/long
resolvent envelope and the full Borel action, using a larger angular region and
global sublinear-order bounds. The argument does not divide by a field that can
vanish on this ray. This supports the uniform additive formula

    Ev N(iT) = C_* r^5 exp(bT+3r/2)
               [cos(3 sqrt(3) r/2+2 pi/3) + O(1/r)],
    r=(b^3 T/4)^(1/3),

with its stated nonzero constant, explicit phase-selected subsequence, and
infinitely many zeros. A positive lower bound is asserted on that subsequence,
not at every sufficiently large T.

**Exact Herglotz-to-defect map.** The Herglotz audit checks the complete central
equations, including degrees zero and one, all nonresonant degrees, and finite
low-degree zeros of y_l(a). It verifies the exact identity

    Re(tau_l) j_l(a) - j_l(b) = y_l(a) sigma_l,

and hence the modified defect

    N_H = N + Re(tau)[I_a] - I_b.

No division by a possibly zero low-degree y_l(a) is made. The distribution
harmonic normalization, complex-sphere rotation bound, use of coefficient
conjugation rather than numerical real parts at complex arguments, and the
completed inner type c=(3/2)a^2/b<b are all addressed. The isolated central-block
criterion is checked with its finite-exception convention; it is not promoted
to a criterion for every other azimuthal equation.

**All first velocities and physical jets.** The audit uses the whole homogeneous
first-order classification and verifies that the relevant nonresonant central
defect is unchanged by its real freedom. The physical argument retains the
nonzero second incident coefficient F2 in the fixed-domain equation. It checks
the strong Taylor/collar argument and the passage from o(epsilon^2) far-field
agreement to common first and second outgoing jets via exterior uniqueness.
It does not infer actual families merely from formal boundary equations.

**Sharpness and dependency closure.** The noncanonical prescribed-load example
is treated as such: its Q* is not claimed to be the actual product f W'. The
old all-index first-order inverse, D-symbol recurrence, full angular closures,
localized Mellin cutoffs, ideal cubic estimates and complete second-jet PDE
supplements are checked in the native root records. The two helper-lane
checkpoint limitations are explicitly discharged by the native root's completed
review and replay/reference checks. A helper checkpoint is not itself the final
combined verdict.

## 5. Source and topology limits that must remain visible

The native source record limits Kirsch's cited theorem to its first-derivative
scope. The stronger two-jet and topology steps are proved in the submitted
packet, rather than attributed to that theorem. It records unsuccessful or
irrelevant search hits without using them as references, and checks the stated
DLMF identities. I inspected the native source-check records for this receipt;
I did not repeat an external literature search or claim a new primary-source
verification. No third-party full text is copied into this review directory.

The correct verdict has the following substantive scope limits, which are
consistent across the full statement, detailed audits and response:

1. The base is the specified auxiliary two-sphere j1/Herglotz configuration and
   the plane first tangent. It is not a solution of the unrestricted fixed-plane
   obstacle problem.
2. The exclusion concerns a distribution-Herglotz second field coefficient,
   including a strong D-prime density jet. It does not exclude arbitrary entire
   second curvature, or a field-locally-C2 path that is merely pointwise Herglotz
   for every nonzero parameter but has a non-Herglotz second coefficient.
3. The isolated central-block equivalence does not claim all-block solvability
   or characterize finite measures. The prescribed-load sharpness example is
   not an actual common-scattering construction.
4. The Stokes lower bound is subsequential. The same theorem gives infinitely
   many even-defect zeros, so an eventual everywhere lower bound would be false.
5. No continuation to parameter one, exact equality for nonzero parameter,
   full obstacle counterexample, Lean formalization or original-goal completion
   is certified here.

These are retained hypotheses and boundaries, not newly discovered unresolved
gaps in the submitted scoped theorem.

## 6. Main success versus the notification-hook failure

The native log contains these three warnings:

| UTC | Log line | Recorded event |
| --- | --- | --- |
| 2026-09-08T23:56:00.135480Z | 14416 | after_agent `legacy_notify` failed, os error 206; continuing |
| 2026-09-08T23:58:03.834013Z | 18713 | after_agent `legacy_notify` failed, os error 206; continuing |
| 2026-09-09T00:00:51.385963Z | 32630 | after_agent `legacy_notify` failed, os error 206; continuing |

The final warning is followed in the saved log by the completed JSON verdict.
These warnings report a Windows filename/extension-too-long failure in the
notification hook. They are not mathematical errors or HTTP verification
failures. The native artifact says `PROVED` for the scoped statement; the public
transport is `FINISHED` and contains the successfully returned, hash-bound JSON
response, finishing at 2026-09-09T00:00:54.468561+00:00.

The root's separately saved `CONSUMED_M50_M51_RECEIPTS.json` records that it
consumed handle 91211 and observed process exit code zero. This review checked
that receipt against the transport and response; it did not independently
consume the handle. Successful HTTP completion is evidenced by that finished
transport and returned response, not by an invented raw HTTP status line. The
notification warning remains preserved and does not change the scoped result.

## 7. Mechanical result and publication boundary

`MECHANICAL_BINDING_CHECK.json` records 214 successful checks, zero failed
checks, the exact log excerpts, the retained initial replay lookup failure,
and hashes of every receipt/source record relied on here. The native checksum
list's 59 entries were all checked. This includes only saved-file integrity and
receipt consistency; it is not a new proof-verification score.

No correction to frozen mathematical files is requested. This review does not
certify Git preservation, staging, a commit, remote CI, publication, or account
state. Those are outside the assigned receipt review and require their own
actual checks.
