# B30 recovery comparison with the weighted normal test

Worker max, controlled recovery round31, Stage07. AUTHOR / UNVERIFIED.
This is an annex to the SAME B30 noncommuting/source manuscript, not a new
route or a second candidate. No fact submission, helper, or mathematical
computation is authorized or performed. The original 649-line
NONCOMMUTING_SOURCE_COMPARISON.md is preserved byte for byte, SHA256
0a03d204dbd8b050b77af61f1855e36d24f7359dc581eda5bc37288a15e2d5e3.
Only accepted fact edce6d1507222d53 is a mathematical predecessor here.
The exposed operator note and MAIN01 Sections11--12 are unverified advice.

## 1. Precise comparison input and what is not asserted

All symbols of B30 Sections1--9 retain their definitions. In particular
the coefficient-one physical fields U_j, complete walls Gamma_j,
centered far field F, angular derivative H=L F, and the quantity

    I_w = integral_S2 (1-d.omega)|H(omega)|^2 d omega

are fixed. Under every exact-collar hypothesis of edce6d1507222d53,
that accepted fact implies H is nonzero; consequently I_w>0. The point
where 1-d.omega vanishes cannot support a nonzero continuous H.
The angular adjoint test Psi and its original-wall response V_1=Psi+t_1
are the complete fields defined internally in B30 Section7. Their
definitions and the derived source identity

    I_w = H_21-C_21

are part of this single unverified author manuscript; they are not
being promoted to accepted premises for another theorem.

The exposed note control/OPS_MATH_1927_WEIGHTED_NORMAL_TEST.md and
MAIN_01_COMPACT_RELATIVE_SOURCE.md Sections11--12 were read. They use
an auxiliary 0<e<1/2, different from the physical wall amplitude, and
the compact tubular test with wall value

    h_0=chi(rho/s)(V.nu_2), delta=d.nu_2,
    lambda_delta=1+e(1-delta^2),
    Z=h_0[nu_2-lambda_delta delta d].

The three projections, obtained by taking its normal, tangential and
d components, are

    h=Z.nu_2=h_0(1-delta^2)(1-e delta^2),
    Z_T=-lambda_delta h_0 delta d_T,
    c_Z=Z.d=-e h_0 delta(1-delta^2).                 (R1)

The gauge component c_Z is therefore retained. The proposed full
forcing comparison is I(s)=Im integral_G2 conjugate(v+w_2) f_2,
where v=(d.grad-ik)U_2, w_j=Z.grad U_j-ik c_Z U_j, and
f_j=(Delta+k^2)w_j. It asserts

    P_e(s)=integral_Gamma2 h|q_2|^2
           =p_* s^(2n_*+3)+O(s^(2n_*+4)), p_*>0,
    I(s)/(kP_e(s)) -> theta_loc=1-e g_0/p_0<1.      (R2)

Here n_* is the actual least transverse order, Q its actual leading
normal coefficient, n_d=sin(alpha)d.e_r+cos(alpha)d.a, and

    p_0=integral_Theta (1-n_d^2)(1-e n_d^2)|Q|^2,
    g_0=integral_Theta n_d^2(1-n_d^2)|Q|^2.

MAIN01 further proposes theta_loc<=1-e/20 and eventually
I(s)<=(1-e/40)kP_e(s), using the actual leading ODE. This recovery does
not independently certify that local jet/Fourier analysis or duplicate
A30's finite-form derivation. The comparison below explicitly GRANTS
(R2) conditionally. Thus it does not use unverified advice as a fact.
In particular coefficient one is not asserted to be a universal local
obstruction. The claimed strict local gain is compatible with B30's
complete source formulas.

## 2. Direct projection onto B30's actual angular test

This calculation requires no inequality from (R2). For each fixed small
s>0, the selected full-circle annulus in Gamma_2 is disjoint from
Gamma_1 and contained in the actual G_1. Take a smooth tube T_s whose
closure is contained in G_1, meeting only this Gamma_2 patch and with
T_s intersect G_2 contained in E. Such a tube exists from the actual
side/no-other-wall collar hypotheses: the annulus is compact and has
positive separation from Gamma_1. Its opposite side is in D_2 intersect
G_1. Choose a smooth compactly supported real Z in this tube with the
wall value in (R1). Every normal and tangential cutoff derivative is
included in

    f_1=2(partial_i Z^l)partial_i partial_l U_1
         +(Delta Z^l)partial_l U_1
         -2ik partial_i c_Z partial_i U_1
         -ik(Delta c_Z)U_1.                          (R3)

The repeated indices are summed. This is obtained by differentiating
w_1=Z.grad U_1-ik c_Z U_1 and using (Delta+k^2)U_1=0.
Since D_Z p=0 for the SAME plane, it introduces no physical incident
measurement. The complete function w_1 is smooth and compactly
supported inside G_1, whereas w_2 has the nonzero wall trace hq_2.

Let Y be either Psi or V_1 from B30 Section7. Both solve
(Delta+k^2)Y=0 throughout G_1. Compact integration by parts twice gives

    integral_G1 Y f_1 = integral_G1 w_1(Delta+k^2)Y=0.  (R4)

This is a bilinear Green pairing, with no conjugation convention left
implicit. The same assertion holds with conjugate(Y). It does not
require Y to be outgoing and has no boundary term at Gamma_1 because
the support is strictly inside G_1.

For the two pieces of T_s, let h_Gamma=div_Gamma2 nu_2 and
eta_Z=(partial_nu2 Z).nu_2. Because U_1=U_2 and both traces vanish on
this patch, direct differentiation gives

    w_1|Gamma2=h q_2,
    g_Z=partial_nu2 w_1
       =Z_T.grad_Gamma2 q_2
          +(eta_Z-h_Gamma h-ik c_Z)q_2.             (R5)

Indeed the tangential gradient of U vanishes there,
Hess U(nu_2,Z_T)=Z_T.grad_Gamma2 q_2, and
partial_nu2^2 U=-h_Gamma q_2. This also pays the normal derivative of
the cutoff. No division by q_2 or removal of its zeros occurs.

Write O_1=G_1 minus closure(E). Only its smooth part inside T_s enters
the following formula; no smoothness of its entire boundary is assumed.
Its outward normal on this Gamma_2 patch is nu_2. Green's formula in
the two smooth sides of the tube, with all outer tube terms zero from
compact support, gives

    integral_(O_1 intersect T_s) Y f_1
       =integral_Gamma2 [Y g_Z-hq_2 partial_nu2 Y],
    integral_(E intersect T_s) Y f_1
       =-integral_Gamma2 [Y g_Z-hq_2 partial_nu2 Y].  (R6)

These equations carry the weighted normal test directly through B30's
actual angular adjoint and its full original-wall response. Neither
side of (R6) is individually set to zero. They sum to (R4); retaining
just one side would lose an equal and opposite source term. This is
consistent with the exposed filled-resonance/opposite-interface costs,
without invoking their unverified finite-dimensional derivation.
The wall integrals in (R6) are supported in Gamma_2 intersect T_s;
only the own-fluid restriction of V_1 there is used. Equivalently its
global zero extension may be used for the undifferentiated trace;
no derivative in the material of obstacle 1 is requested.

The tube avoids bounded common-fluid components, so there is no new
local integral there in (R6). This does NOT erase the actual hidden
field U_1-U_2 from W, from H_21, or from the complete norms in B30(8.3)
and (8.4). Those are unchanged global quantities. The physical fields
and geometry have not been altered by choosing Z.

## 3. Conditional local gain versus the fixed complete-wall source

Conditionally on (R2), the positive local gain satisfies

    Delta_loc(s)=kP_e(s)-I(s)
       =k(1-theta_loc)p_* s^(2n_*+3)
                         +o(s^(2n_*+3)),
    Delta_loc(s)/I_w -> 0.                           (R7)

The second line uses only the fixed positive I_w. It rules out paying
a fixed positive fraction of I_w solely by shrinking this unamplified
local gain. It does not rule out a different global estimate, an
estimate exploiting a vanishing complete remainder, or a new test
whose full costs are separately paid. No source-independent uniform
radius or constant is asserted.

In B30(5.5) the remaining angular wall form is

    B_rest=-beta k I_w-B_patch,
    B_patch=O(s^(2n_*-1)).                            (R8)

The fixed negative term in (R8) remains when the local gain in (R7)
is granted. The actual costs already retained in B30 are

    |H_21|<=alpha_1 sqrt(I_w) T_1(W),
    |C_21|<=alpha_1 sqrt(I_w) M_21 ||q_2||_L2,
    sqrt(I_w)<=alpha_1[T_1(W)+M_21||q_2||_L2].        (R9)

The definitions of alpha_1, T_1, M_21 and the full partition of W are
in B30 Sections7--8. In particular T_1(W) contains the relative field
U_1-U_2 on EVERY bounded common-fluid piece. The new local test changes
none of these quantities. Neither (R4) nor (R7) supplies a strict
comparison of the right-hand cost in (R9) with sqrt(I_w).

The first unpaid step therefore remains an independent, genuinely
two-wall estimate on the SAME complete source, sufficient to contradict
I_w=H_21-C_21, or an estimate yielding
L_j(s)>=-C(s)-E_D/k. The local ratio below one is useful new advice for
that question, but is not by itself such a transfer. B30 has not
bounded J or E_Kw by the accepted positive forward loss with the
required coefficient.

## 4. Readback clarifications and route assessment

The displayed equations in preserved B30 Section3 use the sign

    Re[-ik m conjugate(z0)]=-k m Im z0.

It cancels the positive beta k m||F||^2/2 part of the transverse-force
moment by Im z0=gamma||F||^2. The prose reference there to an
"apparent positive term" should be read only after moving that term
to the opposite side; the source in (3.2) itself has the negative real
part just written. Equation (3.3) is unchanged.

In B30(6.7), the radius moment is exactly
R_2^2=integral_Gamma2 |X|^2 dS. With this notation its bound is

    |kW_K,rest-J|<=k M s P_s
      +sqrt[(k^4/(6pi))Fwd R_2^2||q_2||_L2^2-Q_b^2/4].

This resolves the extraneous parenthesis next to dS in that display;
no estimate or normalization changes.

Route assessment: NO for another iteration of the same fixed
source-returning commutator or a larger same-field Gram matrix as the
missing inequality; their exact collapse is exposed in B30 Sections3--6.
UNCERTAIN for a new source-sensitive global transfer using the actual
distinct two-wall geometry. Recommended next step for main is to test
the unmodified complete negative/source budget, retaining the angular
response in (R6) and the hidden term in (R9), before promoting the local
weighted gain to a full-L or Fwd estimate. No new worker allocation,
submission, or automatic round32 is requested or started.
