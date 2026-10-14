# N01 formula-level progress

Updated 2026-10-14T08:41 UTC. AUTHOR_UNVERIFIED; no native submission.

The whole current derivation is DERIVATION.md, with an immutable first
whole version DERIVATION_v01.md. FIRST_FORMULA.md was saved at 08:23 UTC,
within the first 30 minutes of this author's assignment.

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
This does NOT show its pairing with the actual t is nonzero.

Constant translations have a transparent dependence:

    Lambda_+[(b.nu)r]-div_Gamma(r b_T)=-ik(d.b)r.

The independent variable-vector test Y=(b.x)b retains

 F((b.x)partial_b U)=2 integral partial_b v partial_b conjugate(U)
   +integral_Gamma- (b.x)(b.nu_-)q_v conjugate(q)
   -integral_Gamma+ (b.x)conjugate(r)
                  [(b.nu_+)Lambda_+t+b_T.grad_Gamma t].

The first unpaid arrow is control of these real mixed terms or of the
actual pairings with the complementary conormal orbit. Radiation power
only controls -Im F(v). In the nonradiating branch the original-plane
return remains delta^2>0 and r_T=|r|eta(arg(-r)) remains in the phase
complement. No implication to an opposite return bound has been obtained.

Next work: sign/conjugation and weak-trace audit; inspect the direct
plane-return stress for exact dependence, then preserve the precise
remaining same-source condition. General N/X/CB/SC independently OPEN.
