# Narrow V2 repair of the three-center first-jet barrier

The complete repaired file is
THREE_CENTER_FIRST_JET_BARRIER_FROZEN_V2.md.

V1 remains frozen at ../three_center_attack/THREE_CENTER_FIRST_JET_BARRIER.md,
SHA-256 775a7c8fc39f23b5fd76458e12467e7a8a14c3cd3e1753e8c5a6f888fd1a93d8.
Its actual native response remains unchanged at
../verification/M26_three_center_first_jet_v1/response.raw.json,
SHA-256 1947c420c389bf86228895cce2cecffb9b4e1569697bc761c884f53c40556d91.
That response is wrong, with zero listed critical errors and one gap.
It must not be overwritten, deleted, or relabeled as a pre-native edit.

## The actual gap and the exact correction

The final paragraph of V1 Section 6 asserted a general equivalence
between tangentially differentiated rank conditions and phase transport.
The actual native response identified the missing injectivity assumption.

V2 now makes phase transport a separate necessary condition on a proposed
actual zero surface. It also gives the precise conditional statement for
the local three-equation system. For a differentiable feasible phase lift
tau, J=D_t F, and the prescribed Cayley velocity

    (p_T)_j=(1+tau_j^2)(D_T R_j-D_T z)/2,

the chain rule gives

    D_T^phys F=J(p_T-D_T tau).

The full vector F includes both zero equations and the rank equation.
Vanishing of all its prescribed tangential derivatives implies only that
the velocity discrepancy belongs to ker J. It forces equality of the
velocities when J is injective. Equality of the velocities implies
vanishing of the full derivative vector directly. The exhibited branch
has injective J by its nonzero exact determinant. No new claim is made
for singular phase-Jacobian branches.

This is an algebraic chain-rule correction, not a change to the exact
three-center field, its certificate, or the Nash-surface proposition.

## Explicit hypotheses and preserved bytes

The main scope, the explicit field construction, and the independent
Section 7 proposition now state k>0 and d in S2 explicitly.
The V2 header records the historical wrong response and its own pending
verification status.

Exactly five literal blocks were replaced in the source bytes:
the V2 status insertion, the main-scope direction, the construction's
direction, Section 6's final paragraph, and the proposition's direction.
All other bytes, including every displayed certificate constant and
every remaining proof step, are unchanged. The unified diff is
V1_TO_V2.diff. REPAIR_MANIFEST.json records the original and repaired
hashes and verifies that the original proof and raw response were not
modified.

The unchanged certificate source and raw output remain in
../three_center_attack/. They were not rerun for this textual logical
repair. The repair does not claim a new numerical certificate or reuse
the V1 wrong result as acceptance of V2.

V2 SHA-256:
c2aa886ce0ea19eff21bf41292b75b386abb94e8706cc4d9b3e2839ac5fe8fc3.

## Scope and actual status

The repaired packet still proves the open algebraic phase projection,
the exact local circle test, the transport mismatch at the exhibited
point, and the conditional Nash-surface exclusion for finite real
monopoles. It does not exclude every C1 zero surface for arbitrary
three-center configurations or settle the original obstacle problem.

This repair worker made no native submission, no recursive call, no B
operation and no publication. The complete frozen V2 is ready for the
controller's separate fresh submission. No V2 native verdict is asserted.
