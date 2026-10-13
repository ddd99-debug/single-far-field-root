# F1 author result 001

Terminal verdict: CHECKPOINT

Independent AUTHOR F1; no descendants; RH_MODE=RETHLAS_ONLY.
Scope: J-U001, nonlocal reciprocity/unitarity/time-reversal route.
Contribution level: D — exact method limitation plus actual-source identities.
Acceptance: FRESH_NOT_SUBMITTED. Formalization: NOT_FORMALIZED.
N/X/CB/SC: OPEN. This is not whole-run closeout.

## Concrete outcome

For c=k/(8 pi^2), the common original FF4 column v produces one exact
auxiliary incident field

    p_h=conjugate(p)-i c integral exp(i k beta.x)conjugate(v(-beta))dS(beta).

Its own-fluid total field is conjugate(U_j), with full farfield Tv and
normal source conjugate(q_j). This is derived using the exact incoming/
outgoing layer difference, not from a plane-wave-as-L2 shortcut.

Writing A_j for the full farfield operators and B=A_1-A_2 gives

    B Delta_d=0,
    B^*(Delta_d+i c v)=0,
    B Delta_{-d}=i c B(Tv).

The antiunitary T(I+i c A_j) is an involution, so the common-input
time-reversal orbit closes on the original and this conjugate field.
The common zero set is unchanged.

Two exact full angular operator tests show:
- reciprocity, unitarity, analytic kernels, injectivity and dense range do
  not turn one complete common incident column into full-operator equality;
- they do not even imply equality of the opposite PLANE-WAVE column.
  Both terms in B Delta_{-d}=i c B(Tv) can be nonzero.

These are logical tests only; no obstacle realization or physical
counterexample is asserted or sought.

Putting the nonlocal form back on the actual sources gives

    Q(mu_i,mu_j)=Im v(d)>0  for every i,j,
    Q(mu_1-mu_2,mu_1-mu_2)=0,

and exact signed cross-energy identities, with hidden-fluid traces and
full source layers retained. The positive two-source Gram form is rank one;
discarding its mixed terms would manufacture a false positive difference.

## First open arrow — exactly one

Obtain from ACTUAL whole-boundary connectedness and own-fluid Dirichlet
realization an additional restriction incompatible with a nontrivial
common-column completion; the operator laws and source identities above
do not supply that restriction.

This is an unproved physical arrow, distinct from the two FALSE abstract
operator implications documented by the logical tests.

## Carrying files

1. FIRST_DERIVATION_001.md: exact entire time-reversal incident field and
   source calculation; original first gap.
2. DERIVATION_002_FULL_SCATTERING.md: complete reciprocity/flux proof,
   constants, distributional plane inputs and closed time-reversal orbit.
3. DERIVATION_003_OPERATOR_COUNTERTEST.md: infinite-mode analytic,
   injective reciprocal unitary operators with a common original column.
4. DERIVATION_004_ACTUAL_SOURCE_PAIRINGS.md: actual mixed radiation Gram,
   real compact-field energy, hidden-fluid and nesting checks.
5. DERIVATION_005_OPPOSITE_COLUMN_COUNTERTEST.md: stronger exact test with
   unequal opposite plane columns.

## Physical scope and dependencies

Only current TASK, RUN_CONTRACT and J-U001 are mathematical/task inputs.
No foreign accepted fact or old manuscript route was imported.
The own-domain outgoing layer representation and uniqueness are the
forward-scattering dependencies. Reciprocity, optical constants and every
countertest are derived in full. No interior inverse, chosen shell
eigenvector, angular truncation or physical-field extension into solid is
used. Connectedness of the complete material wall has NOT been converted
to a new nonlocal constraint; this is a stated scope limitation.

## Verification and runtime

The exact algebra and sign checks are written in the derivations.
No numerical claim, floating-point evidence or computer certification is
made. No final independent audit occurred. Known memory/search/fresh
refusals were not retried; no verifier request or descendants were opened.
Only the authorized F1 directory was written.

Requested model: gpt-6-astra; requested effort: ultra.
Requested priority tier: inherited only. Effective model/effort/tier and
backend: UNKNOWN, not established by this role's tools.
Quota was OPEN at the latest recorded read. No stop threshold is claimed.
The role returns at a researched mechanism boundary for main synthesis.

