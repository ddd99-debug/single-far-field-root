# max controlled round11 — divisor-sensitive physical energy

2026-10-11T11:51:21Z. Execution backend PHAROS. Same project, Goal and
stage20261011T061631Z. No automatic next round or stage.

Previously delivered fixed source links:
[ccec accepted statement](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_STATEMENT.md),
[accepted proof](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/ACCEPTED_PROOF.md),
[dependency scope](https://github.com/ddd99-debug/single-far-field-root/blob/1bbab43fdde5399998db2e784903b730a7a69aa9/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083901Z/DEPENDENCIES.md).
These are unchanged prior packet links, not a new worker upload.
9777's actual acceptance/readback remains in the stage's
results/max/round9_verify/. Main/ops owns new remote publication.
This worker claims no newly checked remote URL for round11.

## Outcome and exact status

Completed the finite producer probe at its requested concrete-identity
endpoint. Derived the complete differentiated Green and Rellich
identities, computed their first singular actual-source term, and
tested the remaining point/normal-jet Green kernels directly.

The desired uniform transverse derivative estimate on ALL actual
smooth ker A is NOT proved. Source divisibility is not refuted.
General N/X/CB/SC remain OPEN.

The complete new author derivation is
[DIVISOR_ENERGY_AND_SOURCE_JETS.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/results/max/round11/DIVISOR_ENERGY_AND_SOURCE_JETS.md),
version2, AUTHOR / UNVERIFIED. Its only accepted mathematical
dependencies are9777c4cd61c4e2fd andccec61f8b1a236b2.
Native fact_submit calls:0. New accepted facts:0.
No verifier turn is held and no helper or call is in flight.
The previous round10 and accepted bodies remain unchanged.

## Complete source norm and differentiated physical identity

For the SAME h in H=ker A, keep the actual regular chart
r=rho r0, rho=e t^m, with e,r0 nonzero, and w_h=r0 c_h.
The actual matching error is

  E_epsilon=f_epsilon w_h,
  f_epsilon=epsilon²/(epsilon²+|r|²).

Equations(2.2)--(2.8) retain every denominator, rho, inverse-unit,
chart and surface-Jacobian derivative, the full inner qP quadratic
form, and both terms of the real Green transpose. The energy
multiplier is not silently made a joint B* multiplier.

Write

  M_j(s,y)=(1/j!)partial_t^j Re[q(y)P(x(s,t),y)/r0(s,t)]_(t=0).

The actual primitive coefficient is c_j(s)=-integral h M_j.
For actual sources whose lower c_j vanish, the complete source-layer
limit is

  delta^(2m-2l-1)||chi partial_t^m E_epsilon||_2²
   ->integral chi(s,0)²J(s,0)|r0(s,0)|² I_(m,l)(A_*(s))
                              [integral h M_l(s,.)]² ds,

where delta=epsilon^(1/m), A_*=|e(s,0)r0(s,0)|², and
I_(m,l)(A)=integral_R |partial_u^m[u^l/(1+A u^(2m))]|²du>0.
All tails are justified, uniformly on the indicated actual-source
unit ball. MAIN18's exponents and criterion survive the audit.
A uniform bound already suffices; even growth
o(epsilon^(-1/(2m))) would suffice. This remains a consumer until
proved on the actual phase kernel.

The physical test is
phi_epsilon=eta(n)chi(s,t)partial_t^(m-1)(f_epsilon v_h)
in a Fermi collar of the ORIGINAL outer wall. The integration
domain is the COMPLETE shell. Equations(4.3)--(4.6) give its exact
PDE forcing, including all metric commutators and the ENTIRE
original inner qP integral. Its full outer normal trace is
chi partial_t^(m-1)(f_epsilon zeta_h), with
zeta_h=-integral h q partial_nu_x P; this term is retained.

The exact real Rellich identity is

  integral_Gamma+ (|partial_n phi|²-|grad_Gamma phi|²+k²|phi|²)
                         =integral_Omega R_epsilon.

All outer terms and all cutoff/metric/source terms in R_epsilon
are displayed. The inner flux is zero because the TEST vanishes
near the inner wall, not because the source or wall is deleted.

Its principal layer is

  delta^(2m-1)integral_t R_epsilon J_n dt
   ->-C_m(s)partial_n[
        J_n(s,0)gamma(n)g^{tt}(s,0,n)
                    |eta(n)chi(s,0)v_h(X(s,0,n))|²].

Here C_m>0 is the integral of |partial_u^m(1+A_*u^(2m))^(-1)|².
After normal integration this reproduces exactly the boundary
source quadratic in c_0. It does not force it to vanish.
This is the first explicit uncontrolled physical term.

## Actual controls rule out two tempting proof steps

A common translation h_b=b.nu_- is an ACTUAL element of the
smooth phase kernel and has zero divisor remainder. Its error
satisfies ||E_epsilon||_H^m=O(epsilon^(1/(2m))).

The finite leading harmonic jet of the SAME U shows that some
such translation is nonzero on the normal cylinder t=0,n<0.
For that fixed normalized h_b, the normal total derivative above
has zero signed integral but positive absolute integral. Therefore

  integral_Omega |R_epsilon[v_b]| >=
                            c epsilon^((1-2m)/m).

This diverges. Even taking the absolute value of the complete
Rellich density loses essential cancellation on an exactly
liftable original-source control. This rules out that particular
absolute energy estimate, not a sharper signed estimate or
source divisibility. The construction is conditional on the
original hypothetical pair having the regular chart; no pair
or nonliftable source was manufactured.

The direct Green-kernel check also gives an actual normal-jet
identity. Let
Y_j=T_j[partial_nu_x G/r0] at the curve, T_j=(1/j!)partial_t^j.
For a constant translation vector b,

  -integral_Gamma- (b.nu_-)q partial_nu- Y_(m-1)
                 =-m e(s,0)b_T.grad_Gamma t.

This real normal moment is nonzero for a suitable b at a curve
point. It cannot be replaced by a zero source, although every
target BOUNDARY remainder moment for that same translation is zero.

Moreover
Im(zeta_b/r0)=rho[k d.b-b_T.grad_Gamma(arg r0)].
Analyticity and compactness of the actual outer wall provide a
nearby noncritical point and a constant translation with this
quantity nonzero. Thus real boundary phase does not propagate
through an open collar even for actual matching controls. This
does not assert a nonzero imaginary normal jet of order j<m on
the critical curve.

## First unpaid source arrow and distinct global consumer

For Z_j=T_j[G/r0], the two source quadratures are

  M_j=Re(q partial_nu- Z_j),
  N_j=Im(q partial_nu- Z_j).

The ENTIRE phase equation gives integral h N_j=0. The wanted
boundary remainders are -integral h M_j. For the real divisor
point probe, C_lambda=Re(r bar(lambda))=0 but K_lambda=M_j
is still a separate full transpose condition. Neither equation
is discarded, and M_j perpendicular to H0 is not replaced by
the stronger demand M_j=0 on every inner control.

The normalized actual PDE also retains the physical normal
pairing
Im(zeta_h/r0)=-integral h Im(q partial_nu_x P/r0).
Its complete real and imaginary recurrences are in Section7.
They do not eliminate the real M_j moments.

Still unproved:

  h in H0 ==> integral h M_j(s,.)=0
                      for every j<m and the ENTIRE s interval.

The full arbitrary-factor double-contour kernels, isolated and
singular real zeros, all prime multiplicities and full analytic
coefficient functions remain in Section8. No finite fixed
Sobolev order is claimed to handle every such factor. H0 remains
distinct from the full L2 kernel H. Both q²/r² and |q|²/|r|²
complete-shell pairings and every shell mode are retained.

[GLOBAL_CONSUMER.md](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/stages/20261011T061631Z/results/max/round11/GLOBAL_CONSUMER.md)
keeps the original-pair gap separate. Even local lifting would
not produce an equal-data path or exclude an isolated pair.

Route worth continuing: uncertain for the actual-source N
problem; no for this absolute bulk-energy estimate or boundary
phase implying phase in an open collar.

Recommended next step: a genuinely signed source identity
controlling the real M_j moments on H0, retaining their normal
source terms and all coefficient functions, or a separate
original-pair necessary condition with an exclusion argument.
Another norm equivalence or abstract range condition is not
that producer. This recommendation initiates no new round.

## Published evidence, source reads and preservation

Global memory findings:

* 8cbe5d29c5798e7e — finite producer plan.
* 3d545a5f969ec327 — ENTIRE35513-character v2 derivation.
* c51345f50e6f5dfe — concrete method failures and remaining arrow.

gm_get readback of3d545a5f969ec327 matches the complete v2 body
exactly. The source/reading ledger records the actual complete
9777 read, complete ccec statement and carrying Sections2--7,
inherited earlier foundation/source readings, full MAIN18,
round10 body/consumer/report/ledger, current controls and
main's uniform-boundedness sharpening c696a32a25dddd2c.
The new heartbeat1122 exposed note was read in full as advice.

v1 is preserved separately; AUTHOR_DIFF_v1_to_v2.patch records
notation cleanup, explicit harmonic-polynomial wording, and
the new actual normal-kernel checks(7.10)--(7.12). The earlier
WORKING_DERIVATION is retained as the timely partial version
actually seen by main/ops. No round10 correction or external
theorem import was needed.

No mathematical computation, helper, new actor, account/model
change, Git/outward message, new measurement, counterpair/root/
donor search, new Goal/project/stage, or physical shell truncation
was used. Native submission calls:0; no slot requested or held.

This controlled finite assignment is complete at the requested
partial mathematical endpoint. General uniqueness remains open.
Original reserve14:18:05.888300Z and stop14:21:05.888300Z remain
unchanged. No automatic further round/stage is initiated.

