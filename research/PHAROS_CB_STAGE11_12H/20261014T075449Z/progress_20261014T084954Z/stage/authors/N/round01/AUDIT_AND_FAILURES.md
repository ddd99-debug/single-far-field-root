# N01 direct checks and precise failed inferences

Started 2026-10-14T08:44 UTC. AUTHOR_UNVERIFIED. This is an author audit,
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
any bound on the actual radiation's vanishing order. No old-stage
source has been modified. No native
fact submission, helper, mathematical computation, or review occurred.
