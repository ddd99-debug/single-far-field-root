# X1 checkpoint: complete switching geometry and actual-source compatibility

Verdict: CHECKPOINT

Round R002. Role X1, fresh author. RH_MODE=RETHLAS_ONLY. Parent RUN_ID: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. This is a live checkpoint, not a terminal success report.

The original nonnested X2 exclusion is not proved. The work retains both actual original-wall sources, every hidden-fluid contribution, and the complete cell kernels. No physical counterexample is claimed.

## Results available for independent review

1. **Exact full-source identities.** For the actual compact difference h=W_1-W_2,

       (Delta+k^2)h=q_1 delta_Gamma1-q_2 delta_Gamma2,
       integral(|grad h|^2-k^2|h|^2)=A+B=2 Re A,
       A=integral_Gamma1 q_1 overline(W_2), B=overline(A).

   The entire Helmholtz moment identity and the unconjugated cross reciprocity are also derived. Original-curve H^(-1/2),H^(1/2) pairings retain arbitrary hidden intersections. Neither conjugacy nor compact nonradiation supplies a sign. See GLOBAL_SOURCE_DRAFT_002.md and CROSS_SOURCE_RECIPROCITY_005.md.

2. **Positive-k flat linearized rigidity.** For a straight two-line Bessel reference pair with distinct orders m<n and m alpha,n alpha in pi Z, the simultaneous common-zero displacement condition on all four rays has no nonzero smooth flat Helmholtz variation. The proof gives two exact Volterra equations and the leading operator

       delta f-integral_0^1(1-t^(n-m)) f(tz)dt,
       delta=(n-m)/[(m+1)(n+1)].

   Its weighted order-N norm has a strict gap for N>m. The nonzero factor (1-exp(-2i alpha))k^2/4 is essential. Full inverse-transform, reflection, and remainder estimates appear in LINEARIZED_FOUR_RAY_RIGIDITY_006.md and GENERAL_ANGLE_LINEARIZED_RIGIDITY_007.md. These are author proofs awaiting independent review, not a whole-target verification.

3. **Analytic reference coefficient.** Assuming an analytic two-curve/two-phase reference germ, its normal-derivative quotient has the same universal leading positive-k term. Analytic curvature enters at a higher order. ANALYTIC_REFERENCE_OPERATOR_008.md proves the resulting conditional operator lemma and explicitly leaves legal curved-domain representation and applicability to actual smooth walls unpaid.

## First open arrow

Actual smooth two-wall/two-phase germs at every exposed switch -> legal nonlinear coupled compatibility equations with sufficient control to establish analytic continuation through the omitted sector.

The linearized lemmas do not supply this arrow. In particular, they do not construct an analytic germ with the actual infinite jets or prove convergence of those jets. Even after local continuation, propagation around both whole original walls and all remaining hidden singularities would need proof before X2 could be concluded.

## Failed drafts retained

FAILED_CONTINUATION_DRAFT_001.md gives the complete failed jet-to-continuation argument and a positive-k sector-flat test that deliberately does not retain both zero walls. COMMON_FACTOR_DRAFT_003.md derives the regular quotient equation and shows by an exact Taylor coefficient that the direct Helmholtz transmutation of a harmonic common-factor pair loses its second zero curve. FAILED_TWO_ARC_CONSTRUCTION_004.md explains why two positive half-arcs, curved reflection, conformal transplantation, or independently solved quotient sectors do not establish all four original half-arcs.

The exact transmutation-defect computation has rational-arithmetic JavaScript source and raw output. The Python attempt did not run and is not evidence. Literature requests and actual returns are saved; the downloaded regular-zero quotient theorem and complete bearing proof were read, and its failed applicability is recorded. No external theorem is silently imported.

## Reproducibility and provenance

READING_LOG.json records exact required reading ranges and hashes. Each mathematical draft separates hypotheses, proof, limitations, and first unpaid step. Native append-only memory retains round=R002 and role=X1. Dispatch texts, hashes, and actual tool returns are saved and registered in runtime/DISPATCH_LEDGER.jsonl. The timestamp correction is preserved in LIVE.md. CHECKSUMS.sha256 records the current lane artifact snapshot.

No Goal, Git, services, Horizon, child model, or whole-problem verifier was used. No control state or R001 file was edited.
