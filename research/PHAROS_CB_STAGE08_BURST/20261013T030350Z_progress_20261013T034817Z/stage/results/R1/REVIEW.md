# Targeted source-resonance reconstruction (live review)

## Priority follow-up: C1 axial-end and complete connection check

Main's 03:16/03:17 FOLLOWUP read at 03:18 UTC. C1 full live proof
C1.1--C1.10 was then read. This is disclosed author exposure.

**Provisional mathematical assessment:** C1.1--C1.10 pass the targeted
algebra/limit reconstruction below, conditional on the stated lawful
collar entrance. No original-source upper bound has been proved.

Update 03:25 UTC: C1.11--C1.14 were also reconstructed. Their numerical
coarse bound 12 is sufficient, the central eigenvalue has the stated
second-order sign, and the actual-field error is O(T^-2) after the
refined plane energy O(T^-1). The principal derivation now appears in
PROOF.md R1.16--R1.27, including the invariant coefficient R1.21.

One scope precision: the exact-collar C1.8 is correct because its
boundary has volume zero. If the status statement is generalized to
EVERY bounded open Omega, replace its removed collar integral by an
integral over closure(Omega) intersect G_j, or explicitly require a
volume-null boundary. C1.7 itself does not require this extra condition.

1. For fixed tau,y with chi(tau)>0 and r(y)>0, rotate 2chi S to
diag(a,-a), a=2chi r>0, and put b=chi' V/T. For |b|<a/2 the matrix
[[diag(a,-a),b],[b^T,0]] has two eigenvalues away from zero and one
near zero. A far eigenvector's longitudinal coordinate obeys
lambda v_d=b.v_perp, so its contribution to d A_- d is O(|b|^2/a).
For the central eigenvalue, the Schur equation
lambda=-b^T(diag(a,-a)-lambda I)^(-1)b gives |lambda|<=2|b|^2/a.
Thus d A_- d=O(T^-2) at every such fixed point. If chi=0, nonnegativity
and smoothness force chi'=0. If S=0, the exact value is |b|/2.

2. The universal positive-square-root estimate gives
T d A_- d<=|chi'| |V|/2. It is an integrable majorant on the fixed
(tau,y) transition set. Therefore dominated convergence yields
C1.6 including the FULL zero-strain set, even if that set has positive
measure. No uniform lower bound on r or chi is needed.

3. On the actual fields grad U=ik d p+e_T, |e_T|<=C/T on the fixed
width ends. Their volume is O(T), and ||A_-|| is bounded, so the
integrated error energy is O(T^-1). The plane energy is uniformly
bounded by step 2. Positive-form Cauchy--Schwarz bounds the integrated
cross term by O(T^-1/2), hence o(1). This validates the actual-field
replacement only AFTER retaining the full A_-.

4. div(chi(t/T)V)=0 exactly, because V is transverse and div_y V=0.
Thus no scalar potential is lost at the ends. Compact C,a are absent
there. The core coefficients equal M_infty,W_C, and the removed
infinite-cylinder tail is O(T^-3) because grad_y s=O(|t|^-2).
Every original wall lies in the unchanged core. These facts prove C1.7.

5. The baseline solenoidal-cylinder stress identity has sign
2 int S:(grad_y s tensor grad_y bar s)=-int(V.nu)|q|^2:
the fluid inner normal is -nu, while the axial cap flux is O(T^-2).
Using (2S)_-=r Id-S on the transverse plane then gives exactly
Fwd/2 + int r|grad_y s|^2 + A_d+V/2. Subtracting the collar and adding
the full compact coefficient/potential/wall corrections reproduces
C1.8--C1.9. The Fwd/2 term is essential.

6. The displayed smooth swirl has r_V=rho|f'|/2>0 for 0<rho<R,
and V=0 on the remaining positive-measure zero-strain set. Its end
fee is zero; this is a conditional multiplier lemma, not a physical
geometry construction or a removal of K_j.

Consumer precision: from N_infty,j<=E_s/2+E_D/k and zero end fee,
C1.7 yields N_j[X_T,a]<E_s/2+Fwd for all sufficiently large T because
Fgap=Fwd-E_D/k>0. It need not yield the SAME non-strict E_D/k bound
at finite T. The weaker strict inequality already contradicts the
accepted necessary lower bound. This pays the limit-to-legal-multiplier
step if the missing compact estimate is independently proved.

No gap found in this fixed-geometry axial limit. The unpaid step is
the actual-source upper bound on E_V, Y_V,j, A_d+V,j and especially
the signed complete correction K_j; finiteness and a zero end fee do
not supply that bound. A fully frozen C1 version is still needed for
any native submission by the authorized worker.

## Initial A/D review

03:30 continuation: checked C1.15--C1.26. The generic epsilon swirl
perturbation has zero degeneracy fee by Fubini (at most one exceptional
epsilon per noncentral y); continuity and a diagonal choice of T_n
legalize BOTH budgets simultaneously. The full compact longitudinal
source cancellation C1.19--C1.23 also has the stated signs.

For C1's shrinking-collar remainder, PROOF R1.28--R1.29 gives an additional
exact check: N_base,j=Fwd+P_base,j with P_base,j>0, already on each
individual obstacle. Thus the complete target gap tends to
Fgap+P_base,j>0 as s goes to zero. The O(s^(2q-1)) residual cannot by
itself pay the desired upper bound. This is a precise limitation of
the fixed-cylinder/shrinking-collar step, not a global impossibility.

Timing record: the full C1 principal reconstruction was saved at
03:23:34, before the original 22-minute gate. Expanded review/status
bookkeeping landed at 03:27:36 after a rejected atomic patch attempt;
the first C1 review had already landed at 03:20:17.

Unverified nonauthor helper check, not independent native acceptance.
R1.1--R1.9 were saved before author PROOF exposure. Subsequently read
the initial A1/A2/D1/D2 PROOF drafts at the first post-frontier read.
The mathematical derivation and full residuals are in the single
principal body PROOF.md, rather than duplicated here.

| Draft carrying line | Reconstructed check | Assessment of exposed version |
|---|---|---|
| A1 (1)--(2), shell plane/eigenfunction Green formula | R1.1 and full resonant coordinates R1.3 | Signs correct; automatic compatibility, explicitly not exclusion. |
| A2 A2.2 and A2.3, complete two-wall phase defect | R1.12; insert Z(x)=integral P(x,y)g(y) to get A2.3 by transposition | Sign and retained volume term correct. A2.3 must initially be a distributional transpose on the inner wall; no arbitrary pointwise boundary singular-kernel claim follows. |
| A2 A2.4, e=c+h Cauchy split | R1.2, R1.5, R1.14 | Both conormals required. Their individual vanishing is not proved. |
| D1 D1.1--D1.2, forced adjoint test | R1.10--R1.11 | Correct negative mass residual. Individual original-plane terms cancel exactly; no source annihilation has been proved. |
| D2 D2.1--D2.2, all spherical DtN modes | Independently derived R1.7--R1.8 before exposure | Wronskian, sign, coefficient and retained j_l zeros agree. No uniform coercivity inferred. |
| D2 D2.3--D2.6, phase mixed Green | R1.6, 4cd proof §6, R1.12--R1.13 | Signs correct, including +Fwd in D2.6. Complex square is not a norm. |

No error in the displayed carrying algebra has yet been found. The
first unpaid implication shared by these exposed drafts is an additional
actual-source restriction on the retained mixed response. This is a
local review of the displayed formulas, not a conclusion that every
possible source-separation method must fail.

## Expanded A/D source check at the 22-minute collection

Final extension: A2.19--A2.31 checked in PROOF R1.30--R1.33. The
phase commutator retains the symmetric sine/current product; its local
disk coefficient k epsilon^3/6 and surviving cubic wall moment have
the printed signs. This does not give a sign for the full real Green
functional. No further author versions beyond the recorded ranges
are implicitly covered.

- **A1 through (18):** the Qp test has the correct positive C_p and
  full-multiplicity elimination. Its free-space backward amplitude C_p
  is exactly consumed by the complete inner-wall Dirichlet correction.
  Equations (16)--(18) have the correct two conormal signs. R1.10 and
  R1.5 reconstruct this, and the accepted mixed reciprocity fixes the
  far-field normalization. No source separation remains.
- **A2 through (18):** the outer jump in A2.5 is -kappa_+, with no inner
  delta in the open ambient G_-. Therefore e_tilde=W-V, not V-W.
  Green yields (V,f)-(W,f)=4k^2||u||^2 and equal NEGATIVE imaginary
  parts -gamma||F_aux||^2. This checks A2.10 and A2.13--A2.17 including
  the entire conormal and both spectral signs. A2.18 is
  F(d)-conjugate(F(d))=2i Im F(d); the two wall moments are equal,
  so this nonzero individual moment disappears in their difference.
- **D1 through (19):** the full-layer rows retain all resonances by
  enforcing the material-side volume identity, not only a trace.
  The explicit normal-trace lifting matches value and normal data and
  inserts no sheet source. Transposition gives exactly
  integral p(f1+f2)=integral g(W1-W2). If g is supported in E the plane
  vanishes; choosing g=conjugate(V) retains +||V||^2 AND its compensating
  relative volume row. The no-common-homogeneous-repair obstruction is
  the same nonzero mass, with no spectrum deletion.
- **D2 through D2.18:** the skew source is a_R=partial_r p-T_R^*p.
  Its pairing with an outgoing test is conjugate(Z(d)); the finite
  spherical coefficient calculation confirms this and the exact
  4pi(N+1)^2/k divergence of its B_R^(-1/2) norm. The incoming test
  conjugate(v_a) gives integral (a.nu)q^2=-2ik(a.d)F(-d), with the
  stated sign. For two outgoing derivative tests the real divergence
  term integrates to zero and the remaining phase-current tensor is
  c k^2 integral(omega tensor omega-d tensor d)|F|^2. No sign or
  domain mistake found in these displayed source identities; neither
  is an original-pair contradiction.

Updated near-read hashes (live, not an atomic author freeze):
C1 fe3a762e6075fb0152817cb4adb1f43cb826a6f8c50247a0f3939223a9055be6;
A1 4154e78d2e8d249fa29d5250ad3c18c64166887c0d7da18c0499997efb5cef07;
A2 003eac6951d4fd64ae3c339d19dd4cca0cf7998adbf7ca5ca5aa62504c0ca770;
D1 5e814c082fc414a5bf33cd6691d27cdb380f13034c0a68f044127f29effddeaa;
D2 a0026a6dd4ec521a0174a1aa5226c06084bb9ce846ff72723399e9190095a1ee.

Near-read SHA256 values (live files, not an atomic author freeze):

- A1: eb7bfb7c0676021898481205ef196af0f6968f99736b4175d1c16a55405a9c4d
- A2: 15f1cc65a5347e8e9ce36b6fefb6bba8dc6a933eef25030c8307d3f52c13e1b3
- D1: 7c2a7c94e9318ead42837382b0285944e4250fc5aec868bdf91f15836babd97d
- D2: 49d88b8034dc28aa7e99f86405249c326464f566bbff9ed6eecebb58d1b6a85a
