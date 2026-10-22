# N01 formula-level progress

Updated 2026-10-14T09:18 UTC. AUTHOR_UNVERIFIED; no native submission.

The whole current derivation is DERIVATION.md; preserved complete versions
record its successive extensions. FIRST_FORMULA.md was saved at 08:23 UTC,
within the first 30 minutes of this author's assignment. STATEMENT.md is
the standalone author proposition and SOURCE_CONSUMER.md prints the exact
same-source arrows, including their unpaid steps.

The actual source f=a[p-e_*-phi(theta)] has outgoing zero-inner-wall
response v, outer trace t, and far field A. Exact all-direction pairing:

    A(-eta)=integral_Omega f u_eta=integral_Gamma+ t r_eta^+.

The original complete eigenspace gives integral t r_e=0 for every e,
hence A(-d)=0. It does not give all-angle nonradiation.

For b perpendicular d and X=(b d^T-d b^T)x, the first concrete spatial
defect is

    dotA_b=integral_Gamma+ t D_Xr,
    D_Xr=Lambda_+[(X.nu_+)r]-div_Gamma(rX_T).

It includes the whole original r, its tangential and curvature terms,
and the full outgoing exterior response. The same calculation constructs
the inner test from the original q. The recurrence r_n=D_X^n r is
explicit; r_0,...,r_N are linearly independent for every finite N.
Thus for m=dim E some 1<=n<=m lies outside the complete conormal space.
The full two-direction orbit has (N+1)(N+2)/2 independent conormals
through order N. This does NOT show a pairing with the actual t is nonzero.
Vanishing of EVERY mixed angular pairing is equivalent to nonradiation;
the finite conormal-rank bound does not bound A's vanishing order.

The canonical source side is also computed, rather than left as a named
operator. Formula (5.10) retains the bulk (2 grad rho.grad g-k^2 rho g),
the BV measure mu_phi=D_t^2 phi, both nodal phases, and the full outer
mismatch of the test constructed from the original inner q. No term
has a proved common sign and the outer mismatch is not set to zero.

Constant translations have a transparent dependence:

    Lambda_+[(b.nu)r]-div_Gamma(r b_T)=-ik(d.b)r.

The independent variable-vector test Y=(b.x)b retains

 F((b.x)partial_b U)=2 integral partial_b v partial_b conjugate(U)
   +integral_Gamma- (b.x)(b.nu_-)q_v conjugate(q)
   -integral_Gamma+ (b.x)conjugate(r)
                  [(b.nu_+)Lambda_+t+b_T.grad_Gamma t].

The constant g=p-e_* test is exactly dependent too: its e_* conormal
term cancels F(partial_b e_*), leaving the existing delta^2 row. A
variable plane component retains the scalar commutator in (8.9).

In the NONRADIATING branch alone, the actual original inner work is
delta^2>0 and r_T=-r_H=|r|eta(arg(-r)). Set

    Z=int_Gamma+ G_- r_H, B=far field of Z.

The two ACTUAL outgoing phase responses are (w_H)_ext-Z and (w_T)_ext+Z,
with far fields -B and B. Their radiation matrix is
E_Z[[1,-1],[-1,1]], E_Z=k||B||^2/(16pi^2). Their complete source/response
matrix is [[C-J_H,J_H],[J_H,D-J_H]], where C=Q(w_H,w_H)>=0,
D=Q(w_T,w_T) is real and Im J_H=E_Z. The exact extra condition for
J_H=0 is B=0, equivalently r_H in the ENTIRE conormal space R_E.
That condition is neither proved nor refuted for the canonical source.
The two inner-plane works sum exactly to delta^2, including the B(d)
and outer phase-return contributions. No opposite bound follows.

The author audit has checked signs, conjugations, all wall terms,
distributional source pairings, angular order, and resonance scope.
The first unpaid arrow remains control of the full complementary
angular moments or a real source-work estimate opposing delta^2.
Higher conormal rank and a positive radiation/phase Gram matrix alone
do not pay it. General N/X/CB/SC independently OPEN; no pair excluded.
