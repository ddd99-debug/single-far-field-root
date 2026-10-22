# stage11r2a — controlled round04 report

Report written 2026-10-14 11:52:38 UTC. Execution backend: PHAROS.
Current assignment: real/imaginary full DtN source coupling.
This is a natural author return for bounded round04, not whole-stage closure.
Original activation T0=2026-10-14T07:54:49.309805UTC and
ALLSTOP=17:54:49.309805UTC are unchanged. No next round is started.

## Work completed and status

A complete continuous author manuscript is saved at
`stages/20261014T075449Z/authors/A/round04/WHOLE_PAIRED_SPECTRAL_COMPARISON.md`,
with the entire original source interface included as Appendix A.
The current frozen copy is v5, SHA256
`9d74492a274d95de946e43c06338cea02562bc4a7484ace08a48659d469a6d05`.
STATEMENT_AND_CONSUMER.md gives the precise scope and consumer.

All new mathematics is AUTHOR_UNVERIFIED. There were zero fact_submit
calls and no independent checker. No new fact or original-pair exclusion
is claimed. General P-zero, N/X/CB/SC remain OPEN.

The exact requested paired test was carried through, and its dependency
was computed before switching to a different quantitative spectral test
on the SAME physical densities. The result is a precise limitation and
a complete further comparison, not an independent relation on the
remaining source rows.

## Main mathematical results at author scope

For each complete original own-exterior DtN map, outgoing transpose
symmetry gives Lambda_i=H_i+iJ_i with H_i,J_i real symmetric and
J_i the FULL positive radiation Gram. With
C_R,i rho=grad_Gamma rho-Hcurv_i nu_i rho-H_i(nu_i rho) and
K_i rho=k d rho+J_i(nu_i rho), the actual phases satisfy

    C_R,i a_i=-K_i b_i,       C_R,i b_i=K_i a_i.

The complete weighted equations retain both [H_i,h] and [J_i,h].
The manuscript gives the 12-column Green matrix on each own wall and
the full 24-column joint radiation matrix, including cross-wall blocks.
Curvature, incidence, Cartesian cross terms, complete outgoing
compensation for the conjugate incident column, and the lambda=-1
SUM source all remain.

In the selected antisymmetric trace, the local hg terms cancel,
the same-phase J Gram is symmetric, and the [J,h] skew vanishes.
The remaining [H,h] skew expands to precisely the original left side.
The second real equation supplies its transpose. This implementation
is exactly dependent; no strict positive absorption term survives.

For the COMPLETE original cross-wall skew B_epsilon, the real layer
factorization gives

    B_epsilon=E_H(epsilon)+R_J(epsilon),
    |R_J(epsilon)|<=C epsilon^(n+m+2).

Every term is specified in whole Section 5.5. Section 6.5 pays R_J by
an explicit full positive-J Gram bound, rather than a principal symbol.
E_H retains the entire own responses and real commutators. Full common,
material-filled and hidden-fluid source work is kept in Sections 5.6-5.8.
No estimate of the displayed finite scale for E_H has been proved.

The different quantitative test keeps k and every physical density
fixed and uses the mathematical kernel

    K_T(x)=arctan(T|x|)/(2pi^2 |x|),
    Fourier multiplier exp(-|xi|/T)/|xi|^2.

For N=n+m and the same two weighted source slots, write B_epsilon^(T)
for the resulting skew. The complete actual-source estimate is

    |B_epsilon^(T)-epsilon^(N+2)L_AB log T|
    <=C epsilon^(N+2)+C epsilon^(N+4)T^2+C epsilon^(N+6)T^4,

for T>=1 and epsilon T<=c_*, with fixed C,c_*>0. The full original
resolvent has

    B_epsilon=epsilon^(N+2)L_AB log(1/epsilon)+O(epsilon^(N+2)).

The real-frequency principal value is kept; its exact difference from
Newton, (cos(k|x|)-1)/(4pi|x|), is bounded at the finite scale.
Consequently EVERY fixed 0<eta<1 and T=epsilon^(-eta) give eta and
1-eta fractions of the original logarithmic coefficient in B^(T) and
B-B^(T). At T=c_*/epsilon, the entire complementary skew is finite-scale.
The radial Fourier variable is a mathematical kernel variable, not new
physical frequency data.

This improves the first whole version's conservative 0<eta<2/5 window.
The improvement uses exact midpoint parity of the common-cutoff weight
skew and the actual transverse source fibers, with all finite-width
remainders. Both estimates and their versions are preserved.

The full four-column positive N_T Gram matrix has a T^2 leading cost.
After normalizing the actual phase-n and phase-m source columns by
epsilon^(n+1) and epsilon^(m+1), its limit divided by T^2 is
(1/(2pi))diag(G_n,G_m), where
G_j=int c_j^2 [[A^2,AB],[AB,B^2]] and
c_n=alpha n M_n h_n, c_m=beta m M_m h_m.
For independent A,B this matrix is positive definite and has no hidden
null direction to remove the leading cost; for dependent A,B the skew
is identically zero. Thus ordinary positivity does not pay the desired
log-scale defect in this implementation.

## Exact original-source consumer

For A=c I_R, B=c J_nm, c=(h_n h_m |tau|)^(-1/2),

    L_AB=-(2 alpha beta n m M_n M_m sigma_n sign(tau)/pi) p_nm,
    p_nm=int rho_1 R J_nm.

This is the same fully defined p_nm as A03 SOURCE_INTERFACE.
All lower-source extractions and periodic kernels are retained. The
unchanged author interface remains D9 C1+D1 C9=R_nm+p_nm.
Only conditional on the still-unaccepted WHOLE A07 two-pole collapse
do the two origins give R_nm+p_nm=0 and D9 C0-8C9=0.

No new constraint on R_nm+p_nm or the second row was obtained. Even a
future proof p_nm=0 would leave R_nm, the eighth/ninth-wall row and
C0=C1=C9=0 to handle. Zero/proportional selected primitives remain valid
blind cases. No source amplitude, primitive, Vstar or critical zero
was divided out.

## Published evidence and complete objects

- ec0b6c818ce47db0: first complete paired formula, published
  2026-10-14T11:17:14.660526UTC, within seven minutes of the first clock
  read at 11:10:25UTC.
- 2cb08ff1062abb47: full v2 manuscript with the conservative spectral
  window and complete joint radiation compensation.
- 7651047f573d05c8: complete strengthened v4 author manuscript, including
  every 0<eta<1 window and the natural endpoint.
- f775aa1c5588bf60: implementation-level failure synthesis, explicitly
  not a refutation of the actual physical bound.

The current/v5 manuscript differs from the v4 whole finding by exactly
one restored terminal LF. The first appendix byte comparison exposed
patch normalization removing that LF; v5 restores exact identity with
the unchanged source interface. No mathematics changed in this repair.
All v1-v5 bytes, the first formula, current full body, source interface,
statement/consumer, failed-test ledger, reading/dependency ledger,
TASK snapshot and downloaded background are indexed.

A03's wrong-sign v1 and missing-conjugate-phase v2 are untouched.
Its complete final source SHA256
7118cd22fad4188fdaffffea714d56735588ae1cef231251fd6d2951fe3ba435
was read in full. Exact accepted scopes and proof-reading ranges are
recorded in SOURCE_READING_AND_DEPENDENCIES.md; no unaccepted source
was used as a fact-graph predecessor.

## Route decision and next step

Route worth continuing: **uncertain**.

The selected paired trace and ordinary positive N_T Cauchy estimate
should not be repeated as new restrictions. Their exact failures are
now recorded. The overall source-specific bound is NOT REFUTED: no
physical pair with p_nm nonzero was constructed or assumed to exist.

The new comparison gives a concrete check for any next actual two-wall
source argument: at eta=1/2 it must pay both halves of the SAME p_nm
logarithm, and at T=c_*/epsilon it must control the complete smoothed
source skew, while the fixed-k radiation term remains finite-scale.
A new mechanism must use an additional correlation of the original
sources and their full real responses to control/cancel that off-shell
term and connect it with R_nm and the other simultaneous rows. Merely
reusing the unweighted physical row, discarding C_i(hq_i), or subtracting
the positive leading energy would repeat an already exposed gap.

This is a mathematically completed bounded comparison at the assignment's
permitted limitation outcome. It is not general uniqueness or a reason
to stop the overall ten-hour A/B/N stage; main retains all further
dispatch decisions.

## Execution and integrity

No numerical or symbolic computation was needed; zero pharos compute,
bare Python, mathematical script or calculator use. Fourier integrals
and estimates were derived in writing. File copies, text extraction and
SHA256 checks are archival only. Native fact retrieval and shared-memory
tools were used; 'zero calls' here means zero verifier submissions,
not absence of those read tools.

No helper, child, independent checker, native verifier, Git,
model/account/backend/Goal change, added measurement or physical
counterpair/root/donor/radius work. No private worker memory was read.
Current TASK hash remains
0dc5184501bd094c19752be8b45e94e8f31471924b279f77207a73a8198eda74.
The whole current/frozen body and the standalone/embedded original
source interface compare equal after the disclosed LF repair.
Final output hashes and report copies are bound by OUTPUT_INDEX.json
and OUTPUT_SHA256SUMS; no manifest includes its own hash.

