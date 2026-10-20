# R014 P — progressive first-stage record

RH_MODE=RETHLAS_ONLY. Visibility: history-aware author, only this supplied packet
and supplied references; no C first draft received or read. This is a fresh P
author context, not the original main or an independent final auditor.
MODE=TERMINAL_DUAL_TRACK. Requested model policy: gpt-6-astra/ultra;
actual backend weights UNKNOWN. No nested model or service call.

Activation: CB2D-R014-20261020T150352Z-e3558c10.
Hard end: 2026-10-20T21:03:52Z. First local clock read:
2026-10-20T15:14:52.2493985Z. This is a finite first stage.

## Fixed actual object

Keep the original fixed k,d, p=exp(ik d.x), complete complex far field,
all smooth Jordan materials, and all actual normal densities.
For a hypothetical different same-data pair use only:

* nested: A=D_out\cl(D_in), U=U_in|A;
* nonnested: each complete actual cell V, a component of
  Q_j=G_j\cl(E), with its own U_j, including hidden fluid.

In either case U is a nonzero complex Dirichlet eigenfield. Its real and
imaginary parts are independent over R: a constant-phase identity on an open
set would continue in the original connected exterior and contradict the
unit plane wave plus outgoing decay.

## First chosen mechanism: phase periods, not source moments

Set R=|U| and J=Im(conj(U) grad U). On {U != 0},
omega=J/R^2=Im(dU/U), d omega=0 and div J=0.
Every closed-loop period of omega is 2 pi times an integer.

Target being checked: a bounded complete Dirichlet cell with nonconstant
phase cannot have all phase periods zero. If omega=d(phi) globally on a
nonzero component, a weighted energy test ought to force J=0 there.
The substantive issue is the actual zero set and boundary cutoff: no division
by q or U at their zeros, and no unproved boundedness of a phase lift.

A useful test is bounded monotone f(phi), e.g. arctan(phi), so that
f'>0 and J.grad f(phi)=f'(phi) R^2 |grad phi|^2.
Cutoffs must be estimated at all nodal and physical boundary pieces.
This avoids assuming a positive lower bound on q or deleting resonance modes.

## Explicit obstruction already identified

An annular eigenfield f(r) exp(i m theta), m != 0, has nonzero phase period.
It defeats any proposed phase-lift argument based only on annular topology
and the homogeneous PDE. It is a mathematical diagnostic, NOT the original
unit-plane scattering field. Need full radial ODE construction and exact
current budget before using this diagnostic.

## Genuinely different local calculation queued

For an arbitrary real constant vector a, V_a=(a.grad-ik a.d)U is outgoing
in the original exterior. On a complete zero wall,
V_a=(a.nu)q. Its radiation flux contains the phase slope
rho=Im(conj(q) partial_s q), without dividing by q.

With tau the positively oriented unit tangent and outward material normal nu,
the candidate identity to recheck is

    integral (a.nu)(a.tau) rho
      = k^2/(8 pi) integral [(a.theta)^2-(a.d)^2] |F(theta)|^2 dtheta.

This is not yet a new exclusion. Subtracting the two original walls may
merely produce a conserved annular flux; signs and that compensation must
be calculated explicitly before any status claim.

## Reading and persistence boundaries

Read initial current input packet, original problem, R013 report/review scope,
R013 MAIN002 (central and end sections re-read in untruncated slices),
R001 geometry, boundary-order, errata, full-source, and active-cells text.
Exact final scopes and hashes will be listed separately.
R009/R012 raw proofs are not supplied here; only the explicit formulas and
scope descriptions in the supplied R013 documents have been read.

Used local immediate-conclusions and counterexample skills; user file-only
override suppresses their memory tools. Read search-math-results skill for a
limited built-in web search. No memory/search MCP retries and no claim that
the former missing persistence has been repaired.

One built-in web query pair returned broad literature pointers. No external
theorem is being imported. Search snippets are not proof reading; no novelty
claim follows. All carrying calculations here are to be proved locally.

Current status: work in progress, no U/B/N candidate, no full verifier call.

## Phase-period proof closed at author level

For a nonzero component C of a bounded complete comparison cell, assume all
periods vanish and write omega=d(phi). Choose chi=0 below 1, chi=1 above 2,
eta_epsilon=chi(R/epsilon), and f(phi)=arctan(phi). The compact support of
eta_epsilon in C follows from continuity of U and zero trace on the whole
cell boundary. Test div J=0 with eta_epsilon^2 f(phi):

    integral_C eta_epsilon^2 f'(phi) R^2 |grad phi|^2
      = -2 integral_C eta_epsilon f(phi) J.grad eta_epsilon.

Its absolute right side is at most a fixed constant times
integral_{epsilon<R<2epsilon} |grad U|^2, which tends to zero.
The left side tends to the nonnegative uncut integral, since
R^2 |grad phi|^2 <= |grad U|^2. Hence grad phi=0.
Actual original incidence excludes constant phase by exterior UCP and
testing x=c d+t Jd as t tends to infinity. Contradiction.

This handles all zeros by cutoff and does not assume finite zero sets,
bounded phase lifts, analytic physical boundaries, or nonzero normal data.

Consequences:
1. Every nonzero component contains a closed loop of nonzero integer degree.
2. A nonnested simply connected complete cell must contain an interior
   complex zero.
3. A nested shell with no interior complex zero and degree zero around its
   hole cannot occur. Normal zeros on either physical wall remain allowed.
4. No conclusion excludes a shell with nonzero circulation, or cells with
   vortices/complex zero sets. Those are the precise surviving cases.

## Second calculation closed at author level

Let gamma=1/(8 pi), Q=integral_Gamma nu |q|^2 and
rho=Im(conj(q) partial_s q), tau=J nu. For real constant a,

    integral_Gamma [(a.nu)(a.tau)rho-k(a.d)(a.nu)|q|^2]
      = gamma k^2 integral_S1 [a.(theta-d)]^2 |F|^2.

Using the independently recomputed momentum identity
Q=-2 gamma k integral(d-theta)|F|^2 gives the candidate identity recorded
above. In particular its transverse value is strictly positive, because
the actual F is nonzero and continuous.

For a hypothetical nested pair, the same outgoing derivative field exists
through the entire annulus. Its imaginary Green flux across the two
boundaries is equal. The two boundary phase tensors are therefore equal;
their common strictly positive transverse value does not contradict the
annular eigenfield. This is an explicit compensated failure, not a new
zero condition.

## End of progressive notes

The complete first-stage derivation and precise final scope are now in
`PERSONAL_DERIVATION_001.md` and `RESULT_001.md`. The earlier work-in-progress
labels above are preserved as an actual reasoning record. The frozen result
is CHECKPOINT, with a proposed author-level topological refinement and an
explicitly compensated second calculation, not a full uniqueness proof.
No C draft was received or read before this freeze.
