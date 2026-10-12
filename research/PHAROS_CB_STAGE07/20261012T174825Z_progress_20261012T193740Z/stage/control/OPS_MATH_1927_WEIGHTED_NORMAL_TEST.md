# Exposed ops derivation: a weighted normal test beyond the coefficient-one case

Stage07, same actual field, source and deadline. Written at the 19:27 heartbeat
after reading A30 Sections1--15 and the exact accepted first-row equation in
652aba28e912217b (statement(11), proof Part A(18)--(19), Part G(7)).
AUTHOR / UNVERIFIED. This is an explicit extension of A30's local test, not
native acceptance and not an independent proof of the entire A30 manuscript.
It is addressed to the ORIGINAL main for mathematical comparison; it starts
no worker, helper or submission. All original exact-cosine collar hypotheses
and actual own-fluid support restrictions of 8648267cb5989c98 remain.

## 1. The test and the complete source-paired identity

Use A30's fixed actual U, q2, least occupied degree q, and complete-circle
annulus. Write delta=d.nu2, d_T=d-delta nu2, and h0=chi(rho/s)(V.nu2).
Fix an AUXILIARY number 0<epsilon_test<1/2 (distinct from the wall's epsilon).
Define on the annulus and its smooth tubular neighborhood

    lambda(delta)=1+epsilon_test(1-delta^2),
    Z=h0[nu2-lambda(delta) delta d].                       (1)

Extend the unit normal and h0 with the same compact tubular support in actual
G1 used in A30. No normal-zero factor is divided. Only this test changes; the
physical field, its source coefficients, walls, k and d do not. On Gamma2,

    h=Z.nu2=h0(1-delta^2)(1-epsilon_test delta^2)>=0,
    Z_T=-lambda h0 delta d_T,
    c_Z=Z.d=-epsilon_test h0 delta(1-delta^2).             (2)

Use w=D_Z U=Z.grad U-ik c_Z U, v=(d.grad-ik)U and the FULL
forcing f=[Delta+k^2,D_Z]U. In particular c_Z is not zero: its two gauge
forcing terms, all derivatives of lambda, all normal cutoffs and all
angular derivatives are retained. D_Z p=0 for the original unit plane.
The complete boundary Green calculation in A30(10.3)--(10.5), or substitution
of the two full normal traces there, gives on G2

    I=Im integral_G2 conjugate(v+w) f
     =k integral (delta c_Z+h+h c_Z)|q2|^2
      -integral [delta Z_T+h d_T+h Z_T].J_q,
    J_q=Im(conjugate(q2)grad_Gamma q2).                    (3)

Let P_e=integral h|q2|^2 and
G_e=integral h0 delta^2(1-delta^2)|q2|^2. Exact substitution, before taking
any asymptotic or discarding a source, yields

    I-kP_e = -epsilon_test k G_e
      -integral h0(1-2 lambda delta^2)J_q.d_T
      +integral lambda h0^2 delta(1-lambda delta^2)J_q.d_T
      +k integral h c_Z |q2|^2.                          (4)

The last two terms and the full commutator in (3) are part of this identity.
This differs from the incident-orthogonal choice lambda=1: that choice has
c_Z=0 and loses the leading strictly negative term in (4).

## 2. Conditional local asymptotic, with the actual angular equation

For the same actual least jet, the accepted first row has R_q^0=0 because
all lower coefficients vanish. Thus T_q A0=0 and Q''+mu(q)^2 Q=0 with REAL
mu(q)^2, retaining the exact physical multiplier between Q and A0. Hence
j0=Im(conjugate(Q)Q') is constant, even when it is nonzero. This uses no
new seed, no derivative closure of the joint space, and no general-field
extension of the accepted exact local model.

The further local expansion and metric estimates are the UNVERIFIED A30
Sections11 and14 inputs, explicitly exposed for checking:

    q2=rho^(q-1) Q(theta)(1+a0 rho)+O(rho^(q+1)), a0 real,
    J_q.d_T=(d_r'(theta)/R_c)j0 rho^(2q-2)+O(rho^(2q-1)),
    delta=-sigma n(theta)+O(rho),
    n=sin(alpha)d_r+cos(alpha)d_axis,
    h0=3|D_geo|chi(rho/s)rho^4+O(rho^5).

At leading order 1-2 lambda(delta)delta^2 is a polynomial in n(theta).
Since n is affine in d_r and theta is the COMPLETE circle,

    integral_Theta [1-2(1+epsilon_test(1-n^2))n^2]d_r' dtheta=0.  (5)

Consequently the first current integral in (4) is O(s^(2q+4)). The
quadratic current and h c_Z terms are O(s^(2q+7)) or smaller. Set
J_chi=integral_(1/2)^1 chi(t)t^(2q+2)dt>0 and

    p0=integral_Theta (1-n^2)(1-epsilon_test n^2)|Q|^2,
    g0=integral_Theta n^2(1-n^2)|Q|^2.

Both p0 and g0 are strictly positive. Indeed n is not identically zero
for any unit d at alpha in {pi/3,2pi/3}; nor is |n| identically one.
The exceptional zeros of n and 1-n^2 are finite unless n is a constant;
in the constant case n^2=cos(alpha)^2=1/4. The nonzero continuous Q is
nonzero on an open set, so no exceptional set can carry all its mass.
This argument introduces no uniform lower bound on Q or a denominator.
Equations(4)--(5) then give

    P_e=3|D_geo|R_c J_chi p0 s^(2q+3)+O(s^(2q+4)),
    G_e=3|D_geo|R_c J_chi g0 s^(2q+3)+O(s^(2q+4)),
    I/(kP_e) -> theta_local=1-epsilon_test g0/p0,
    0<theta_local<1.                                     (6)

Positivity of the limit follows also by writing its numerator as
integral(1-n^2)(1-2 epsilon_test n^2)|Q|^2. For this SAME fixed actual
field choose theta_bar=(1+theta_local)/2<1. After a field-dependent
sufficiently small s, (6) implies I<=theta_bar kP_e. No claim of a
uniform constant over arbitrary original pairs or coefficient arrays is made.

## 3. What this does NOT pay, and the next concrete comparison

This is a candidate strict LOCAL pressure-cost comparison, conditional on
the exposed A30 local expansions. It is not L_j>=-C-theta Fwd. P_e is a
local pressure of order s^(2q+3), not the global Fwd. There is no permissible
replacement of the latter by the former.

All opposite costs survive: full filled-resonance projection has norm at
least P_e/||U1||_L2(O1), the full G1 source pairing is zero, and the O1 and
common-fluid contributions in (3) are opposite. Adding Z to an extension
still does not change L_j. Thus the local gain cannot be added to the old
identity without accounting for these unchanged full-wall and volume terms.

Original main should check (3)--(6), particularly the actual least-jet
interface, and compare this local gain with A30's complete negative budget
N_j and B30's surviving source/torque pairings. The first global unpaid
step remains an independent N_j<=E_s/2+E_D/k on c_p, or a different fully
paid source contradiction. Main may incorporate this into the EXISTING
author work; no extra assignment or review is ordered by this note.
It supplies an executable alternative to treating coefficient one as a
structural obstruction. All new claims here remain AUTHOR / UNVERIFIED.
