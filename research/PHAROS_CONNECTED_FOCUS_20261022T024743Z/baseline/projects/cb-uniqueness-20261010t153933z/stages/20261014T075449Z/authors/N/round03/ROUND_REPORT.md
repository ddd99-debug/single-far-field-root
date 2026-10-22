# stage11r2n — controlled round03 report

Report stamp: 2026-10-14 10:55:24 UTC, from the native UTC clock.
Project cb-uniqueness-20261010t153933z; activation 20261014T075449Z.
Mandatory report: worker_report/stage11r2n/20261014T105524Z.md.
The current-stage authors/N/round03/ROUND_REPORT.md copy is identical.

Status: AUTHOR_UNVERIFIED. General N/X/CB/SC remain independently OPEN.
Zero fact_submit calls, zero new accepted fact IDs, and no independent
or native review in this author round. This is a bounded author return,
not completion, pause, reset or closure of the whole activation. No
automatic next round is started; main retains any further allocation.

## Work completed

The complete carrying body is DERIVATION.md=DERIVATION_v02.md: 1004
lines, 45590 bytes. STATEMENT.md is the whole mathematical statement;
SOURCE_CONSUMER.md gives its actual physical use and first unpaid
inequality. Both complete manuscript versions and both spatial-adjoint
versions are preserved. FIRST_FORMULA.md was saved before 10:22:49 UTC,
within 30 minutes of the first recorded continuation clock 10:16:48.

1. Reconstructed the UNCHANGED original a-source, its full-E minimizer,
   literal H^-1 functional and actual outgoing response. The accepted
   amplitude measure's r^2 ball bound makes the PARTICULAR Green
   moment T_a(z)=int G_-(z,y)a(y)psi_a(y)dy continuous on the COMPLETE
   outer wall, with O(h(1+|log h|)) modulus. This is not global C1
   regularity. It pays the critical-zero implication: if
   int|r||T_a|^2 were zero, continuity and dense r!=0 would give full
   outer nonradiation without an extra a.e.-nonvanishing premise.

2. Inserted lambda=|r|t_a in the complete REAL boundary-control adjoint.
   Computed the shell row, BOTH-wall terms, outer normal jump and
   bilinear outgoing far-sphere row. They factor exactly as
   int|r||t_a|^2=Re int f_a Z_lambda. Both real phase components were
   retained. Only the perpendicular component automatically kills the
   second adjoint component; its inner -Im(q partial_nu W_s) remains.
   No actual multiplier was silently put in ker B*.

3. After that dependence was identified, completed a different spatial
   adjoint test on the SAME outer collar. U=nQ, Q|wall=-r, gives
   mu<=n^2|grad Q|^2 throughout the WHOLE collar, including critical r
   zeros. A thin-collar extension H_delta therefore has direct actual
   source work int H_delta f_a conjugate(U)=O(delta^3). However its
   COMPLETE commutator is
   c_delta=L(H_delta conjugate(U)_ext)+h conjugate(r)delta_Gamma+.
   It converges strongly in H^-1 to the entire surface density, not
   zero. Its outgoing correction has exactly the same outer trace,
   far field and inner q-weighted adjoint for every delta. The full
   Fermi formula retains curvature, tangential and cutoff derivatives.

4. Tested the original rho-weighted spatial control form separately,
   using a logarithmic collar cutoff. Both
   int a|H|^2+int rho|grad H|^2 and the rho^2-weighted gradient energy
   tend to zero, but the whole same boundary return remains. This
   gives an exact source-specific equivalence: continuity of
   int H f_a conjugate(U)+int grad H.[v_a grad conjugate(U)
   -conjugate(U)grad v_a] in that weighted norm is equivalent to actual
   outer nonradiation. It cannot be taken as an inexpensive new
   hypothesis. On noncritical outer patches the full current cost
   has logarithmic coefficient int|r||t_a|^2, with both real components.
   This does NOT assert that the actual coefficient is nonzero.

5. Completed the independent finite amplitude multiplier test:
   C_out+2 int_R |a_R||Tr_R v_a|^2
   =int[2rho|grad v_a|^2-(k^2rho+a)|v_a|^2]
     -2 Re int rho f_a conjugate(v_a).
   No quotient form-domain entrance is assumed. The inner measure term
   is evaluated as zero by the actual inner trace, while q_v remains
   in the original-plane work and q remains in the real adjoint.
   All regular-sheet and other-stratum volume contributions remain.

6. Computed the ENTIRE conditional-phase expansion of the FORCED
   response, h=P_a v_a, eta=v_a-h(theta). Its source, mass-radial and
   gradient-radial terms survive with their exact coefficients.
   The full circle equation has the actual outer measure |r|t_a,
   both sheet phases, both first Fourier modes and the forcing
   theta_*(rho f_a). The BV second derivative is paid by an explicit
   mollifier estimate. The inner residual is -h(arg q), not zero.
   The conditional variance formula retains all transverse energy.
   No zero covariance, regular global fibration or fiber spectral gap
   is assumed.

7. Checked the complete spectral form with EVERY lambda<k^2, the whole
   E, the actual nonzero outer lift and all resonant conormals. The
   amplitude matrix is not diagonal in a Dirichlet eigenbasis.
   F_a(E)=0 is never used as F_a(rho E)=0. No favorable sign is assigned
   to a complementary resolvent sum.

8. Retained the exact bounded-source conversion, if used downstream:
   f_mu=rho f_a+mu[(e_a-e_mu)+(phi_a-phi_mu)(theta)].
   Its multiplication alternative includes the full |r|t_a outer
   surface term and every regular-sheet contribution. No bounded-source
   trace was substituted for the original requested moment.

## Published evidence and checks

- adbb47643cd5cbaa — selected adjoint and spatial-test plan.
- 8c76cb3e08f6fd33 — exact COMPLETE v01 proof attempt.
- adbf63af1415e20f — exact COMPLETE final v02 proof attempt.
- 9829ac5f60bbe4b7 — narrowly scoped failed localization/control estimates.

Both complete-body GM readbacks matched the local evidence exactly;
the final entry is unverified with fact_id null. No GM item is a fact.
The final mathematical SHA256 identities are:

 DERIVATION.md = DERIVATION_v02.md
 306f0c8d2b4c9f4b1275a0510e77e81e63c64bf3c78349bb3a2897b8463df8f2

 STATEMENT.md
 b537cee8deab9da61d302964924d794c1fb0129caa7e6deb4e260a54b2a02cc4

 SOURCE_CONSUMER.md
 ca6cfadd94573345577d845c0479fac5495fc5192ea199d5a234af65ba488def

FORMULA_AUDIT.md records twelve manual sign/domain/source checks.
It is an author audit, not an independent review. The only accepted
dependencies are ccec61f8b1a236b2, a47c11bc04d476f2 and
2abf707933a28273; their raw hashes are unchanged. The precise fresh
reading scopes and all author-advice exposures are in
SOURCE_READING_AND_DEPENDENCIES.md. The old N06 homogeneous-g energy
was checked for overlap and was not promoted to a premise.

A targeted primary-paper comparison was read for the fiber covariance
estimate. Its uniform fiber and coupling hypotheses are not established
here; no external theorem was imported. One exact PDF and one text
extraction are preserved. The main/checker's regulator and resonance-
minimization audit was not duplicated or treated as accepted.

All 17 entries in the round01 output manifest and all 17 entries in the
round02 output manifest passed preservation checks. The three fixed
stage task-packet checksums also passed. The new source and output
manifests bind the final local objects and this report, excluding
self-referential checksum files.

## Route worth continuing: uncertain

The thin-collar and logarithmic localization implementations are now
fully evaluated and are NOT worth repeating as a source-smallness
argument: the correction has exactly the same surface source and
outgoing response. Their failure does not refute the particular
nonradiation claim or a different physical estimate.

The global amplitude/fiber route remains uncertain. It has an explicit
remaining signed comparison, not a paid reverse bound. The first unpaid
inequality is

 S_rho(v_a,v_a)-2 Re F_a(rho v_a)
                 <=2 int_R |a_R||Tr_R v_a|^2,

whose exact missing excess is C_out. The complete residual source term
int mu psi_a conjugate(eta), weak radial covariance
int rho beta.[grad R_-(a psi_a)-h'(theta)beta]conjugate(h'),
and mass covariance int rho eta conjugate(h) have all been computed
and retained. Normal equations do not evaluate them.

A useful next N allocation must use an additional global consequence
of the original joint q/r relation to control this PARTICULAR signed
combination or the two actual full inner adjoint defects. A boundary
extension with small weighted energy cannot do that; its supposed
continuity premise is already equivalent to nonradiation. A concrete
next test should keep the ordinary outgoing lift and all lower modes
while evaluating the source/covariance combination, rather than
repeating a projected scalar row or invoking an arbitrary fiber gap.

Even after a future nonradiation proof, the same original inner-plane
return would remain delta_a^2>0 by the complete far-field row. Its
opposite physical estimate would still be owed for N exclusion.
No new original pair has been excluded in this round.

## Workflow and bounded return

No helper/child, native verifier, mathematical computation, physical
counterpair/root/donor/radius search, altered geometry, extra measured
illumination, material PDE continuation, Git write, account/model/backend
change, new Goal or new activation occurred. The fixed activation
ALLSTOP remains 2026-10-14T17:54:49.309805 UTC. This round returns
within its 5400-second backstop and before the requested report window;
local completion does not close the activation.

Workflow exception: the opening generic recall inadvertently read short
tails of THIS worker's own private notes/events before reconciling the
narrower TASK prohibition. No other worker's private memory was read.
Those files were not used as correctness premises and no private memory
was written. All subsequent records are public. This exception is
disclosed rather than claiming zero private reads.

All new public work is in stages/20261014T075449Z/authors/N/round03,
apart from this separately required project-level timestamped report.
No remote archival/readback claim is made by this worker; ops owns
publication. No automatic further round or native submission is started.

