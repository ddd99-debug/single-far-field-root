# Stage11 N controlled round02 — natural report

Timestamp UTC: 2026-10-13T18:45:50Z
Worker: stage11n. Project: cb-uniqueness-20261010t153933z.
Execution backend: PHAROS. Native status: AUTHOR_UNVERIFIED / NOT_SUBMITTED.
Route worth continuing: **uncertain**.

This is the natural return of the assigned bounded author round, not Stage11
closure. The inherited stage stop remains 2026-10-14T05:01:03.796838Z.
No Goal, model, account, stage clock, or process-control state was changed.

## Work completed

The complete source-aware adjoint calculation is saved at
[DERIVATION.md](DERIVATION.md).
It keeps the original fixed unit plane, both actual complete walls, the
outgoing inner Green function, all shell modes and all critical zeros.

The main carrying increment is the full-shell regularization. With
W_f=int G f conjugate(r), rho=|U|^2, J=Im(conjugate(U)grad U), and
H_epsilon=UW_f/(rho+epsilon^2), its exact source is

    R_epsilon=2epsilon^2 div(W_f grad U/(rho+epsilon^2)).

For any fixed smooth real extension Phi of the complete outer multiplier f,

    lim integral_Omega Phi Im R_epsilon
      =2 Im integral_Gamma+ f r W_f
      =2 k||F_Wf||^2/(16pi^2).

The proof uses an undivided bounded current and dominated convergence on
the WHOLE shell. It excises no interior or wall-critical zero. Thus
deleting the regularized source would delete twice the desired radiation,
not establish its vanishing. The exact energy completion also retains a
negative phase-current potential.

Under BOTH real-adjoint equations, eta=Im(UW)=Re(UZ) is C3 through both
walls. Its first fourth-normal defects are

    inner: 8 Im(grad_Gamma q.grad_Gamma s), s=partial_nu- W;
    outer scalar family: -8 j_r.grad_Gamma f.

Every lower curvature coefficient and both outer conormals are displayed.
The product's fourth-order equation retains
4 Im(Hess U:Hess W) as a volume source. Boundary phase is not propagated
into a real quotient without proving control of these terms.

The symmetric radiation kernel and negative near-diagonal difference
weight agree with the main's exposed 18:05UTC MAIN05 advice. That overlap
is acknowledged and is not claimed as an independent new theorem.
A second direct adjoint test uses the ACTUAL common translations. It
retains the exact phase-square conormal relation

    2c_k k int_S2(d-theta)F_W conjugate(F)
      =int_Gamma+ f nu_+ conjugate(r)^2
                    -int_Gamma- nu_- conjugate(q)s.

The inner condition controls q s, not the conjugated expression on this
right side. No opposite sign or zero radiation follows from the test.

## Direct original-source follow-up

In response to the main's 18:33UTC direction, the separate
[ORIGINAL_SOURCE_PROBE.md](ORIGINAL_SOURCE_PROBE.md)
executes a test beyond the adjoint range endpoint. Let Pi_E retain the
ENTIRE shell eigenspace, g=(I-Pi_E)p, and solve Lv=g with zero traces and
the full signed reduced resolvent. Then

    D_p=||g||^2>0,
    A_g(-d)=D_p

for the mathematical free volume potential V_g=int Phi_k conjugate(g).
The complete inhomogeneous representation is

    conjugate(v)_0=S_+conjugate(r_v)-S_-conjugate(q_v)-V_g.

Its two-wall pairing gives int_Gamma+ r V_g=D_p exactly. The volume term
is therefore essential. This executed test yields a forced nonzero
angular coefficient, but its complete response returns the same positive
gap. It has no independently controlled sign producing a contradiction.
The full cosine-kernel and cross-radiation split is saved. This is a
negative result for that automatic projection-gap consumer, not a new
original-pair exclusion.

The main's 18:40UTC finite-plane/rank advice was read as UNVERIFIED
direction. Its stated nonsymmetric one-plane limit m>=2 does not control
this source response; no symmetry or additional incidence was inferred.

## Published evidence and verified inputs

- Whole adjoint proof attempt: **d6accce46561dd9d**.
- Explicit sign/source obstacle: **c0f60451e75b020c**.
- Minimal logical source-deletion check: **109a569c333b092a**. This uses
  a proper-support mathematical multiplier and does NOT assert K=0 or
  construct a physical counterpair.
- Executed direct source probe: **4df0994950c254f7**.

All listed items are findings, not new facts. Carrying accepted inputs are
ccec61f8b1a236b2, 9777c4cd61c4e2fd and a47c11bc04d476f2; accepted
0432438feecbf0d8 is the quotient/zero-stratum overlap guard.
Current ccec/9777 full result objects match this worker's completed
round01 reading. Current 0432/a47 results match the exact authorized
baseline after extracting its MCP result wrapper. Source14/N37 and
source15/16 remain unverified and are not premises.

## Exact remaining gap and recommendation

The first unpaid smooth-scalar implication is still

    Im(q partial_nu- W_f)=0 on ALL Gamma_-
       ==> Im integral_Gamma+ f r W_f=0.

The work has made two concrete implementations fail honestly: the
squared-difference kernel is not a nonnegative jump weight, and the
regularized source carries twice the radiation rather than tending to
zero. The fourth-order product does not solve a homogeneous scalar PDE.
Do not allocate another iteration simply to rederive those cancellations.

The adjoint route remains worth pursuing only if a new mechanism uses
the complete inner equation to control the retained current/source.
Even a positive smooth-scalar result requires a separate extension to
the actual L2/distributional adjoint class. A full control-range theorem
would still not exclude an isolated original equal-data pair.

The executed complement probe is a concrete alternative source test,
but its automatic consumer also fails: an independent bound below D_p
for Re int r V_g would be required, and no mechanism for it was obtained.
General N, X, CB and SC remain OPEN. Main should use these precise
source debts when selecting the next protected N question; this report
does not certify a new viable global bridge.

## Artifacts and operational boundary

The matching author directory also contains FIRST_FORMULA.md,
DEPENDENCIES.md, READ_LOG.md, NEXT_GAP.md and STATUS.json.
The first formula was saved at 18:06:50UTC, within six minutes of the
first actual clock reading. Full source versions/read depth and honest
overlap status are in READ_LOG.

Zero fact_submit calls, zero helpers/subagents, zero mathematical
computations, zero Git publication or expert contact. The report and
all mathematical bodies were written in the authorized project paths.
No independent review or new accepted fact is claimed.

## Closing source-advice check at 18:50:03UTC

The main's later 18:44:56UTC follow-up was read before the final return.
MAIN09 and MAIN10 were then both read completely and their nested-source
count reconstructed in [ADVICE_CHECK.md](ADVICE_CHECK.md).
Finding **d551a1dc1a875ed9** records that bounded AUTHOR_UNVERIFIED check.
The full conjugate-response kernel was retained; for at most five
actually matched directions its antipodal intersection has at most two
frequency pairs, so the bounded-wall translation argument kills that
kernel and gives m>=2s. No gap was found in this reconstruction.

This is an in-session check of exposed advice, not an allocated
independent review or verifier acceptance. The separate A finite-jet
consumer was checked only conditional on its stated dimension theorem;
its full dependency cone was not reconstructed. The nonsymmetric
one-plane N case still gives only m>=2, so the round's general-source
and adjoint gaps are unchanged. No native call was made.
