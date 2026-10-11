# Round20 recovery audit of the interrupted round19 support-plane probe

Recorded 2026-10-11T18:06:34Z. Worker max; execution_backend: PHAROS.
This is an author reading/scope audit, not a verifier verdict. The manuscript
remains UNVERIFIED. Recovery round20 closes interrupted round19; it does not
turn that interrupted execution into a natural completion.

The fixed body is [SUPPORT_PLANE_PROBE.md](SUPPORT_PLANE_PROBE.md):
618 lines, 31,540 bytes, SHA256
`309663c0915a170e09cde3d763bce447f417be1d590bf502b58b5fedbfc4e943`.
Every line of this body was read in recovery. Its bytes are preserved.

The current TASK.md, the complete stage control/MAX_N19_TASK.md, current
expert_guidance/GUIDANCE.md, original PROBLEM.md, original READING_ACK.md,
relevant own local memory, and main's complete
math-main/MAIN_05_CAP_SOURCE_INTERFACE.md were read. Main's note and the
operator advice described in TASK are exposed advice, not verification or
new premises. No separate fresh reading of the operator relay is claimed.

## Mathematical audit and exact limits

The checks below describe consistency of the author derivation. None promotes
its new conclusions into the fact graph.

| Body | Checked content | Limit retained |
| --- | --- | --- |
| Sections 1–2 | Actual regular support slice; all cap components; coefficient-one plane; complete original inner and outer sources; normal and Green-kernel signs | No convexity, graph wall, selected source, or layer inverse |
| Sections 3–4 | Source Weyl limit; delta plus L1 Fourier density; possible grazing L2 divergence; propagating and evanescent branches; compact self-flux and finite scattered flux | No square of the incident delta and no finite unweighted total-plane flux |
| Section 5 | Zero flux on the actual bottom; H1 cutoff limit; full complement pairing, plane term and evanescent mixed term | Whole-plane positivity does not sign the restricted current |
| Sections 6–7 | The source `-r delta_Sigma`; positive-sign half-space layer representation; L2 bottom derivative limit; all-mode cap source identities | The original outer conormal source and its rim limit remain |
| Sections 8–9 | Exact `M_E=-Q(u)<0`; disjoint-support real operator test with its evanescent part retained | The test is not a physical pair and does not refute SP or TW |
| Section 10 | Demodulated cap bottom term; separate whole-component phase-period consumer | A cap need not contain the loop or negative part supplied on a whole nodal component |
| Sections 11–12 | Literature scope, unverified status, first missing estimate | No novelty claim, new acceptance, or uniqueness conclusion |

Native fact statements ccec61f8b1a236b2 and e1a550f65eb9c368 were freshly
retrieved and read in full. The former supplies the actual matching-field
setting. The latter expressly makes its component-period conclusion independent
of its extra local divisor assumptions; those assumptions are not imported here.
Their full proofs were not freshly reread in this recovery. The round19 reading
ledger records the earlier carrying-proof reads. Fact184062570f94c998 remains
compact-interior only and contributes no cap sign estimate.

No substantive mathematical correction was identified in this recovery audit.
This is not an assertion of verified correctness. The original body and its
status line have not been edited. The incomplete reading ledger is completed
by an explicitly dated append-only recovery entry.

## Original-source reading completed

The existing local extraction downloads/Arens_Hohage_2005.txt was freshly read
in full, all 520 lines covering published pages 839–847, including the proofs
and references. No new fetch or external theorem search was made in recovery.

Arens–Hohage, *On radiation conditions for rough surface scattering problems*,
IMA J. Appl. Math. 70 (2005), 839–847, DOI10.1093/imamat/hxh065:
Lemma2 supplies the bounded-data Fourier H^-sigma statement for sigma>m/2;
Lemma4 supplies the one-dimensional kernel H^sigma statement for sigma<1;
Proposition5 consequently concerns a line trace in TWO spatial dimensions,
with 1/2<sigma<1. Theorem3 retains the exceptional linear-height grazing
solutions until its additional growth bound; Theorem6 gives the UPRC/pole
comparison under its stated growth hypothesis. Their proofs and definitions
were checked. This does not supply a three-dimensional bounded-plane theorem:
the displayed sigma interval disappears for a two-dimensional trace plane.
Section3 of the author manuscript instead derives its actual compact-source
Weyl formula internally. No source positivity theorem has been imported.

Preserved source SHA256 values:

- PDF: `09df65e36b9cdba1e5cae19d8851e7b3fdd88dc54062c2c8b512602565e2d7be`.
- Extracted text: `8a8c0ee749e1c209589e27efb11046620dd31496bfe5aab1b12671fac2b4b68b`.

Chandler-Wilde–Monk remains unread and unused. Section11 records three earlier
failed author-host fetches; these were not retried here. The earlier Matlas
searches provide no novelty certificate. Withdrawn Liu1610.03237 is not used.

## Concrete next ingredient for main to assess

The additional ingredient worth testing is a restriction on cancellation in
the evanescent cap integrals that uses the SAME actual inner source and the
fixed plane in the outer conormal density. A concrete entry point is to insert
the differentiated Section2 representation

    r(Z) = ik (d.nu_+(Z)) p(Z)
           - integral_Gamma- partial_nu+(Z) Phi_k(Z-Z') q(Z') dS_Z'

into the whole-cap sine moment S_Sigma of (7.1), and examine its large
evanescent-frequency behavior together with the positive source gap t0-h_-.
Here q is the physical inner normal derivative, Z is on the original outer
cap, and Phi_k is the outgoing fundamental solution. The proposed test keeps
the incident term, every cap piece, and all critical support points.

For a horizontal unit vector e and real tau>k, the existing identity is
S_Sigma(tau e)=-hat u(tau e). Its right side is bounded because the actual
u is compactly supported and integrable. A new estimate forcing growth of
the LEFT side after the physical formula for r is inserted would provide a
different concrete incompatibility. Such an estimate has NOT been derived.
The individual sinh factors grow, but their oscillatory surface integral may
cancel; no lower bound follows from their pointwise size, from arbitrary
conormal data, or from a selected favorable wall patch. Merely restating the
moment identity would add nothing. The test must determine whether actual
source separation restricts those cancellations; it may reveal another
obstruction. It is a proposed next assignment, not work started in recovery.

Route worth continuing: **no** for automatic localization of whole-plane
positivity or source-free propagation of the cutoff; **uncertain** for the
specified additional actual-source test. SP, whole-component TW, and general
N/X/CB/SC remain open. Zero fact_submit calls, no helper, no mathematical
computation, and no automatic continuation were made or authorized here.
