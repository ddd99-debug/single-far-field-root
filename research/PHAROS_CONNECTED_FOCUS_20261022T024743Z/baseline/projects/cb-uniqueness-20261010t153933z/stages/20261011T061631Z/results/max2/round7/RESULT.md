# Round 7 result

Worker max2; 2026-10-11 07:30:24 UTC. Execution backend PHAROS.
Status: CANDIDATE_READY_UNVERIFIED / CONTROLLED_ROUND_COMPLETE.
General N, X, CB and SC remain OPEN. No fact_submit was authorized or made.

The assigned first-coupling question has a complete author derivation.
The fifth wall coefficient first enters the degree n+4 field trace,
after the unchanged degree n+3 first resonance. At degree n+6 it forces
the previously free coefficient B of degree n+3. Both zero-wall values,
the entire rotational background F_0, the g'' and g'A' terms, every
zero Fourier divisor, the homogeneous B kernel, and the new degree n+6
free amplitude are explicit in STATEMENT.md and PROOF.md.

For n=3, b=3/80, g_1=0 and g_2=epsilon cos(theta), the exact forced term is

    B_(+/-2)=35epsilon[9+4(k/kappa)^2] A_(+/-1)
                                    /[66kappa eta sin(alpha)].

At least one is nonzero for every k>0 and epsilon!=0, whereas +/-2
are absent from the old S_b. This is a robust obstruction to keeping
the ORIGINAL angular support. It is conditional on the jet existing,
and is not an existence claim or a counterexample to physical uniqueness.

The controlled-replacement test has a qualified outcome:

- Finite shifts S+E still give injective, bounded-below short-arc
  restriction and analytic reconstruction. Their weighted block-Gram
  bound is proved in RESTRICTION_TEST.md, not assumed.
- A precise sufficient analytic Hilbert--Schmidt column bound is proved
  there. The raw shifted jet map violates boundedness on the full
  unweighted arithmetic channel space, with order-n columns. This alone
  does not refute a resummed or differently parameterized replacement.
- If ACTUAL compatible germs realize infinitely many leading orders,
  a fixed compact perturbation of H_(S_b) cannot contain all their slices:
  it would have infinite-dimensional intersection with H_(S_b)^perp.
  The existence hypothesis is not inferred from formal freedom.
- The full recurrence does provide a uniform reduced inverse bound:
  b=P/Q rational is forced by any leading periodic mode, and every
  nonzero multiplier of T_j has modulus >=kappa^2/(4Q). All zero modes
  and their forced compatibility conditions remain. The remaining loss
  lies in forcing growth, increasing angular shifts and free resonance
  control, not arbitrarily small nonzero divisors in this diagnostic.

The first unpaid arrow is a geometry-defined, degree-uniform correlation
or synthesis estimate putting ACTUAL open-fluid slices into a SINGLE
proper controlled space. Formal normal recursion does not prove that
membership or normal convergence, especially at C-infinity walls. The
first finite shifted space also admits the mean, so the old zero-mean
source test cannot simply be reused. Main's newer conditional nonaxial
consumer was read at handoff, but no actual producer follows from it.

Canonical reviewable candidate: STATEMENT.md + PROOF.md;
CANDIDATE_PAYLOAD.json contains their exact text, proposed predecessors=[]
and external_refs=[] because the local/formal proof is self-contained.
The separate restriction analysis is not silently included as a verified
predecessor. Native candidate-ready finding: 2d0b025826d2e050.

Computation: all 36 finite symbolic residual checks passed for n=3,6,9
and both angles through pharos compute DEFAULT. The proof covers all n
in writing. Two earlier output-path failures were corrected and are
disclosed in BASELINE_USE.md. No active computation or verifier remains.

Route worth continuing: UNCERTAIN for a general controlled angular
producer; NO for unchanged support or the raw compact jet map. A concrete
within-stage follow-up is the exact analytic fifth-jet model's full
reduced resonant system: prove a weighted analytic majorant while testing
every kernel projection, or find the first nonzero forced kernel
coefficient. This uses the paid uniform reduced inverse bound and does
not reopen physical construction. Main decides whether to assign it.

Native report: worker_report/max2/20261011T073024Z.md.
This completes one bounded round; no automatic next round/stage is begun.
