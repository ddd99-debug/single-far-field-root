# N01 direct checks and precise failed inferences

Started 2026-10-14T08:44 UTC; updated 2026-10-14T09:18 UTC.
AUTHOR_UNVERIFIED. This is an author audit,
not independent checking or native acceptance.

## Source and sign checks

1. The source sign is Lv=-f and L Phi_k=-delta. Its global inner-wall
   zero extension has source -f+q_v delta_Gamma-, hence
   v=Phi_k*f-S_-q_v. The FF4 free-plane row is consequently
   F(p)=A(d)+<q_v,p>, not A(d)-<q_v,p>.
2. The shell inner normal is -nu_-. Green's inner term for a homogeneous
   test h is +h q_v when v=0. This fixes the signs in (4.6),(5.3),(8.2).
3. Outgoing/outgoing bilinear sphere flux is zero; outgoing/incoming
   flux is -ik/(8pi^2) times the far-field cross pairing for the ordering
   v partial_n(conjugate z)-conjugate z partial_n v. This fixes (4.9)
   and (7.5); the radiation norm is -Im F(v), not +Im F(v).
4. For a constant b, div_Gamma b_T=-H(b.nu). For X=Kx with K skew,
   div_Gamma X_T=-H(X.nu) and nu.Knu=0. Both curvature terms appear
   in D_X and in the exactly dependent translation formula.
5. The mixed stress divergence is -f grad H, for H=U or conjugate U.
   Its normal flux at a zero H wall is (partial_nu H)Y.grad v. This
   yields both complete wall terms without multiplying rough traces.
6. Weak conormals are defined by the SAME literal F on full H^1. Their
   source-free exterior equality at Gamma_+ follows from the absence
   of a surface delta in f, not from a hidden choice of extension.
7. D_X^n r are normal derivatives of the actual outgoing solutions for
   the mathematical incidents (-X.grad)^n p. Polynomial independence
   proves the finite-orbit noncontainment; it does not prove a nonzero
   canonical pairing with t.
8. Mixed rotations are ordered D_1^aD_2^b, matching the chart
   exp(sK_1)exp(tK_2)d. Their independence counts conormals only;
   it does not imply a lower bound for any actual-source moment.
9. The source-side BV term is the finite measure mu_phi=D_t^2 phi
   paired with the continuous density n_h. No pointwise pullback of
   this measure is assumed. Both regular-sheet phases and complete
   physical-wall terms survive in (4.12)--(5.10).
10. The surface correction has LZ=-r_H delta_Gamma+ and
    r_Z^out-r_Z^in=-r_H. Accordingly the actual response to f_H is
    (w_H)_ext-Z, not (w_H)_ext or (w_H)_ext+Z. This gives
    A_H=-B and, in the nonradiating branch, A_T=B.
11. The source cross work is F_H(Z)=-int r_H conjugate(z), with
    positive imaginary part E_Z. The full response matrix (9.12)
    has Hermitian imaginary part minus the radiation matrix. The
    real complement D and Re J_H have no asserted sign.
12. No shell inverse is taken at resonance. The explicit lift correction
    ell-R_D H_ell-Pi_E ell, complete e_v and all canonical Gram
    coefficients remain. B=0 iff r_H in the whole R_E retains every
    possible resonant cancellation; no positive B norm is asserted.

## Direct attempts and outcomes

* All-angle adjoint route: complete formula and explicit derivative
  defect obtained. Shell compatibility controls R_E only. The remaining
  term is integral t(I-Pi_R)D_Xr, and its higher mixed angular versions.
  No implication A=0 has been proved.
* Constant translation route: its ENTIRE boundary defect is
  -ik(d.b) integral t r=0. This is a dependence proof, not a new estimate.
* Finite-shell invariant-orbit shortcut: impossible for a transverse
  rotation. The first m+1 conormals are independent whereas dim R_E=m.
  This refutes that shortcut, not canonical nonradiation or uniqueness.
* Transverse variable-vector stress: formula (8.4) is genuinely spatial
  and retains both walls and a real mixed derivative integral. No sign
  for the actual source/response pair is proved. The full resonant part
  e_v remains in the derivative integral even in the nonradiating branch.
* Direct g=p-e_* return test: for constant Y its canonical e_* conormal
  term cancels exactly with F(partial_Y e_*), leaving the known delta^2
  identity. This stronger dependence calculation was added after v01.
* General plane component of a variable-vector test: it is exactly the
  scalar weighted Green row (8.9), with commutator Delta(Y.d)-2ik
  partial_d(Y.d). A transverse Y has no plane-return term; a nonconstant
  longitudinal part has the explicit unbounded-sign commutator.
* Transferring shell form orthogonality to the outgoing phase responses:
  (9.7)--(9.12) compute the exact missing layer field Z. Its response
  cross work J_H vanishes iff B=0 iff r_H in the ENTIRE R_E. These
  equivalent conditions are unproved and unrefuted for this canonical
  source. This is a missing condition, not a physical counterexample.
* Using phase-sector or radiation positivity alone: C>=0 and E_Z>=0
  leave D and Re J_H uncontrolled, and the two outgoing inner-plane
  works sum to delta^2 after B(d) and both phase-wall terms are retained.
  No contradiction follows from either nonnegative quantity alone.

## Counterexample discipline

No physical counterpair, changed source, root/radius search, or donor
construction was attempted. The user prohibits those directions.
The proposed angular inference "a zero at -d implies zero radiation"
is already refuted by the accepted SAME-field mathematical probe in
a47c11bc04d476f2 part 4: A_E(-d)=0 and A_E is nonzero. Its different
source is not substituted for canonical f. This is only an inference
check. The claim that this particular canonical f is nonradiating is
NOT refuted, and neither is a source-specific reverse estimate.

The positivity of -Im F(v) supplies no sign for Re of a mixed stress
or original-plane work. No actual-source counterexample to a proposed
new inequality has been constructed; its status remains unproved.

## Versions

DERIVATION_v01.md preserves the first whole manuscript through the
complete spatial and nonradiating source consumer. The current body
adds the exact constant-g cancellation and the full weighted-plane
commutator (8.9); DERIVATION_v02.md preserves that version. The later
body adds the complete two-direction jet criterion and its triangular
finite-dimensional noncontainment bound, distinguishing both from
any bound on the actual radiation's vanishing order, together with the
full BV/nodal source-side expansion; DERIVATION_v03.md preserves this
stage. The final body adds the actual outgoing phase correction,
complete source/response matrix, and explicit analytical regularity
clarifications. DERIVATION_v04.md preserves the completed author draft.
SOURCE_READING_AND_DEPENDENCIES.md identifies the exact source scope.
No old-stage source has been modified. No native fact submission,
helper, mathematical computation, or assigned checker/native review
occurred in this author session. Main's exposed MAIN02 advice was read
in full at the final memory check and is recorded in the source ledger.

## Failure synthesis and next consumer

The three tested shortcuts fail for different explicit reasons:
translations reproduce the old row; finite-dimensional conormal
absorption is impossible; shell orthogonality needs the unpaid Z
correction. None is an impossibility proof for all spatial methods.

The route is uncertain beyond these calculations. A useful next step
must control the complete SAME-source expression (5.10), including
its outer mismatch and BV/nodal terms, or obtain a real estimate
from the fully paid stress/response matrix opposing (9.1). Establishing
another conormal rank or positive Gram matrix without that consumer
would not advance the original-pair exclusion. Even nonradiation
alone would still require an opposite return bound before N closes.
