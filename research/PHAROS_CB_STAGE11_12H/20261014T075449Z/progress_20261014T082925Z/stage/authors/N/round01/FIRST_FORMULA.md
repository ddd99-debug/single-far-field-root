# N round01: first spatial formula and the unpaid arrow

2026-10-14T08:23 UTC. AUTHOR_UNVERIFIED. No fact submission is authorized.
This is a live calculation, to be reconstructed and checked in DERIVATION.md.
Original fixed k,d, coefficient-one p, strictly nested CB walls, and the
complete canonical shell eigenspace E are retained. New stage only.

Put f=a psi, F(z)=integral_Omega f conjugate(z), where
g=p-e_*, phi=P_T g, psi=g-phi(theta), and F(E)=0,
F(p)=F(g)=delta^2>0. Let v be the actual outgoing inner-obstacle response

    Lv=-f in G_-, v=0 on Gamma_-,
    v=Phi_k*f_tilde-K_-(trace_- (Phi_k*f_tilde)).

Write A for its FF4 far field, t=trace_+ v, q_v=partial_nu- v,
r_v=partial_nu+ v=Lambda_+ t. All normal functionals are defined using
the SAME literal volume functional F; no shell solution is freely chosen.
Let u_eta be the mathematical inner-obstacle total field for
exp(ik eta.x), not an additional observed incident column. Then

    A(-eta)=integral_Omega f u_eta,
    integral_Gamma+ t r_e=0 for every e in E,
    A(-d)=0.

The complete free-plane row is, for every omega in S^2,

 integral_Omega f exp(-ik omega.x)
   = integral_Gamma- q_v exp(-ik omega.x)
     +integral_Gamma+ exp(-ik omega.x)
                     [-ik(omega.nu_+)t-r_v].

Choose b perpendicular to d, K=b d^T-d b^T, X(x)=Kx, and
d_s=exp(sK)d. Holding this canonical f FIXED, define
dotA_b=(d/ds) A(-d_s)|0. The full spatial test is

    dotu_b=-X.grad U+K_-[(X.nu_-)q].

Its incident part is ik(b.x)p; its trace on the inner wall is zero.
It gives the computed two-wall defect

 dotA_b=integral_Gamma- (X.nu_-)q q_v
               -integral_Omega f X.grad U
        =integral_Gamma+ r[(X.nu_+)r_v+X_T.grad_Gamma t]
        =integral_Gamma+ t D_X r,

 D_X r=Lambda_+[(X.nu_+)r]
             -X_T.grad_Gamma r+H_+(X.nu_+)r,
 H_+=div_Gamma nu_+.

The last formula includes the WHOLE original r and the full exterior
Lambda_+; the tangential derivative is interpreted by surface duality.
It is the derivative of the OUTER mathematical total-field conormal
under the same incident rotation. It is not forced to vanish by knowing
only the original measured column. The shell condition pays pairings
with every r_e, not with D_X r unless that additional inclusion is proved.

For an independent real variable-vector test Y, the bilinear mixed
stress S(v,U)=grad v tensor grad U+grad U tensor grad v
             -(grad v.grad U-k^2 v U)I gives

 integral_Omega f Y.grad U
   =integral_Omega S(v,U):DY
      +integral_Gamma- (Y.nu_-)q q_v
      -integral_Gamma+ r[(Y.nu_+)r_v+Y_T.grad_Gamma t].

For a unit transverse b, Y=(b.x)b, the bulk term is exactly
2 integral partial_b v partial_b U
 -integral(grad v.grad U-k^2 v U). It is a full spatial mixed term,
not the earlier phase/level Wronskian projection. Conjugating U gives
the corresponding sesquilinear formula, with its real correlation kept.

Paid in this draft: actual outgoing source construction; all-direction
adjoint kernel; explicit first cross-direction conormal defect; both
whole-wall and volume terms of a transverse variable-vector test.
Unpaid: this canonical f has zero radiation at all angles, or an
independent opposite bound on its original-plane return. In the
nonradiating branch alone, t=r_v=0 and <q_v,p>=delta^2; the old
phase split still has r_T=|r|eta(arg(-r)), not zero.

Next: reconstruct the canonical regularity from accepted inputs,
audit every sign and weak trace, and test whether the stress defect
can be controlled using the same source, including all E coefficients.
