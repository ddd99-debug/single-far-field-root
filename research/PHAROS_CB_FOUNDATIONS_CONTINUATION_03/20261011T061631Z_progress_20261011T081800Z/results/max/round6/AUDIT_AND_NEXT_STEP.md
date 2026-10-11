# Round 6 audit and exact continuation point

Author: max. Execution backend: PHAROS. This round has zero new accepted
facts and has made no fact_submit call. STATEMENT.md and PROOF.md are
complete author candidates, not correctness sources. The current TASK
does not allocate a verifier turn; main decides any later submission.

## What was actually obtained

The genuinely source-sensitive part is the real surjectivity of
h->F_(v_h)(-d) on every original open wall patch. It follows from the
actual unit-plane response and the actual outgoing Green asymptotic,
through the identity F_(v_h)(-d)=-integral h q^2. It is stronger than
just rewriting the rank-one condition, and applies to a single original
obstacle without assuming an equal-data pair. Two controls give an
open dense rank-two target set in the real fluid, with a proper real
analytic exceptional set. No claim that this set intersects the
original complete outer zero wall has been proved.

The complete cross-wall calculation retains a physical constant
annihilator A*1=0 and B*(i r)=0. Its flux expression is the linearized
optical constraint, not a contradiction. Common translations are in
ker B and change the common datum by the correct plane/observation
phase. For all smooth real controls, B=0 is exactly equality of the
complete derivative far fields. At critical zeros it requires smooth
division; the real adjoint is stated both in L2 and distributionally
for the smooth topology. Transverse complex zeros admit a complete
local division argument; degenerate zeros have not been removed.

The full nonradiating adjoint sector has an exact description in the
entire shell eigenspace E_C. In L2 it is first quotiented by the actual
zero-density space {f: f conjugate(r)=0}; its remaining real dimension
is at most m-1, where m is the full real shell multiplicity. No finite mode, low
eigenvalue, radial or simple-spectrum reduction is present.

For B* the candidate additionally gives the undivided version: its
nonradiating L2 kernel is isomorphic to
{e in E_C: Re(q q_e)=0 on Gamma_-, Re(r r_e)=0 on Gamma_+}, with
lambda=conjugate(r_e) and real dimension at most m-1.
There is no zero-density quotient in this full version. The final
domain audit explicitly retains an L2 lambda whose local quotient
lambda/(i r) may not be L2; it is not replaced by an A* multiplier.

The strict deficit is source sensitive. Dimension m would make a real
basis of either sector a complex basis of E_C. A fixed conjugation
matrix would then have the continuously varying r/conjugate(r), up to
a fixed sign, as an eigenvalue at every nonzero wall point. Its finite
spectrum would force locally constant phase of r, contradicting the
actual unit-plane response. This uses conjugation of the FULL real
shell eigenspace, not an assumed conjugation closure of its incident
image. At the additional hypothesis m=2, the nonradiating B* kernel
is exactly R(i r). The general result imposes no such hypothesis.

## Direct proof screen and the first unpaid arrow

Plan N_real_boundary_round6 had three concrete steps.

1. Exact real adjoint, full matching domain, translations and source
   zero mode: complete author derivation, including all original walls.
2. Transfer C054's rank-two mechanism to boundary control: the blanket
   all-point transfer is not established. A narrower actual-source
   backscatter theorem and generic-fluid rank theorem are complete.
3. Classify the cross-wall annihilator beyond its forced mode: the
   nonradiating part is classified. The radiating part is unresolved.

Two distinct attempted cancellations of that radiating part were
worked through:

- Complete-shell Green/reciprocity gives
  integral r W_f=integral conjugate(r)W_f=0 and F_(W_f)(-d)=0.
  The radiation norm instead is
  J(f)=Im integral f r W_f=k||F_(W_f)||^2/(16pi^2).
  The variable f is not cancelled. Setting f=1 only recovers the
  known compact conjugate shell field.
- Normal collar reconstruction from A*f=0 gives the first possible
  imaginary defect t^4 j_q dot grad(mu)/3 on q!=0, where
  partial_nu W_f=mu conjugate(q) and mu is real locally. If mu extends
  smoothly over the full wall, its integral is
  -integral mu div(j_q)/3. The full phase-current conservation law
  retains the normal-current term that cancels this tangential
  divergence; it does not give div(j_q)=0 or a sign. No global mu is
  assumed at zeros of q.

The strongest next precise question, stated on the FULL L2 domain,
is therefore:

    For the ORIGINAL hypothetical pair and complex lambda in ker B*,
    does Im integral_(Gamma_+) lambda Z_lambda vanish?

Here Z_lambda=integral G conjugate(lambda). The exact right side is
k||F_(Z_lambda)||^2/(16pi^2). Its restriction lambda=i r f is the
displayed scalar question Im integral f r W_f=0 for real f in ker A*.

This is a source-sensitive statement about the actual Green inverse
with its complete adjoint constraints, not arbitrary densities. It
has not been proved or refuted
for the original pair. Even proving it would supply finite-dimensional
control information, not exclusion of an isolated matching pair. A
separate fixed-pair consumer would still be needed.

## Minimal logical tests, without a physical construction project

The claim that *all* annihilators should vanish fails under the exact
hypothetical matching assumptions: f=1 is explicit and nonzero.

The claim that a phase-locked boundary product extends as a real
product through a collar fails for the explicit two local homogeneous
Helmholtz fields in PROOF.md Section 7. Their boundary product is real
and their exact fourth-order imaginary coefficient is nonzero. This
test preserves the local PDE and zero wall only; it is deliberately
not asserted to satisfy the global plane/outgoing/closed-wall setting.

The scalar smooth-division inference is tested by r=t^2, v=t. That
example is scalar algebra, not a proposed physical trace. No actual
pair, new radius, new mode, donor, torus, or numerical root was sought.

## Source and memory ledger

- Read current TASK.md, PROBLEM.md, LIVE_STAGE.json, OPERATOR.md and
  expert_guidance/GUIDANCE.md. Read the current stage TASK and all four
  ordered companion documents; the earlier round5 result was recalled
  from private notes, not repeated as new work.
- Queried global memory for C054/boundary-control/phase-locking/adjoint
  overlap and verification/dead-end traces. Read the fixed native
  helper report TRANSFER_MECHANISMS.md as unverified advice.
- fact_search found no accepted matching boundary-control theorem.
  fact_get(with_proof=true) fetched 2abf707933a28273. The current read
  covered its main proof Sections 1–9 and the displayed analytic
  foundation addendum; no new reference-history audit is claimed.
  Its actual source zero-mode warning is retained. It is comparison
  background here, not a discarded exception or a new transfer theorem.
- Read the exact fixed C054 P.md, all Sections 1–11 and Appendix F,
  including the open-fluid source rank proof, complete small-ball
  reaction, fixed inverse, full outgoing harmonic foundation and scope.
  No new balls are used in this candidate. Read its catalog entry and
  the relevant C029/C054/C055 history passages for scope.
- Read C051 phase041/native_phase_041/S.md as the specifically assigned
  source-jet caution. The history flags the corrected S2/P2 version;
  neither uncorrected nor corrected quantitative theorem is imported.
  Only the prescribed incident source is used in (15), and no higher
  incident jets are inferred from the given data.
- Used query-memory and direct-proving procedures. A construct-
  counterexamples check was limited to the two local logical
  implications above, respecting the uniqueness-only constraint.

The primary arXiv theorem search returned shape-derivative analogues in
two-layer two-dimensional scattering and elasticity, and unrelated
kernel theorems. None supplies the requested real cross-wall range.
The targeted web search found Hettlich's 1995 Robin/transmission paper
and its 1998 erratum, which were not imported. It also located the
following exact primary survey, downloaded and extracted once:

Rainer Kress, *Integral equation methods in inverse obstacle scattering*,
ANZIAM J. 42 (2000), 65–78,
[publisher original](https://doi.org/10.1017/S1446181100011603).
Local copy: workers/max/downloads/Kress_2000_integral_equation_methods.pdf
and adjacent .txt. Read its setting, Section 3 Theorems 2–5 and surrounding
discussion, and the cited references. The printed setting is two
dimensions with a radial parametrization; Theorem 5's range assertion
is not imported as a real-control theorem for A. Its cited proofs were
not read in this round, so no claim of reconstructing that density
result is made. The limited differentiability actually used here is
proved directly with the fixed outgoing inverse in PROOF.md Section 1.

No external result from these searches is a carrying premise of the
candidate. The C054 derivations are reconstructed in the candidate,
not treated as an accepted historical fact. No external_refs payload
or verifier outcome is fabricated.

## Consumer and continuation boundary

The proposition is a control diagnostic at a hypothetical fixed pair.
It supplies necessary infinitesimal structure but does not exclude
the original pair. Dense singleton references, generic fluid rank,
the ability to break equality, finite fibers, and common translations
are not same-data paths and do not fill that gap.

Route worth continuing: **uncertain** for the weighted physical pairing
after quotienting the forced mode; **no** for another direct invocation
of C054 open-fluid rank or for trying to eliminate every annihilator.
Main may review the complete candidate as an intermediate result. There
is no need to wait for a general bridge before considering it, but this
worker holds no submission slot. General N/X/CB/SC remain OPEN.
