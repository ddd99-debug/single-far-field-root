# Actual translation sign and the second center acceleration

AUTHOR_RESEARCH sign check. Read in full the lead's
ACTUAL_SECOND_VARIATION_001.md and CENTER_ACCELERATION_SCOPE_002.md.
The gauge-only interpretation is correct. With the full wall operator
used in (V1), the sign in the second note needs correction.

## Frozen conventions and direct proof

Use precisely H=q_z=e^(-iz)q0(x+ze3), D=partial_3-i,
g=epsilon H+t p, Dp=0, and material-outward normals on BOTH walls.
Let a=partial_nuA U, b=partial_nuB U, tau_i=e3 dot nu_i and

    L(h_A,h_B)=-E(a h_A)+b h_B.

This is the operator in the lead's complete second-zero equation (V1).
Since U=0 on both complete walls, tangential derivatives of its value
vanish, so DU|A=a tau_A and DU|B=b tau_B. Its incident is
Dg=epsilon H_z and its remaining part Dw is outgoing. Whole exterior
Dirichlet uniqueness therefore gives the complete field identity

    DU=epsilon [H_z+P_A(-H_z|A)]+P_A(a tau_A).

Every field is evaluated in A's true exterior. Taking the actual B trace:

    b tau_B=epsilon M H_z+E(a tau_A),
    L tau=+epsilon M H_z.                         (S1)

An independent sign check uses positive material translation:
A_s=A+s e3, B_s=B+s e3, U_s(x)=e^(is)U(x-s e3).
Its source center is z-s, hence its incident derivative is
-epsilon H_z. Differentiating both full zero walls gives
L tau-epsilon M H_z=0, again (S1).

Applying the positive-inner scalar phase projection to (S1) gives
A_scalar tau_A=-e(epsilon H_z). This is exactly the C102 center identity;
the minus sign there belongs to the POSITIVE-INNER projected operator,
not to the full L=-E+b.

## Second-order recovery

The physical constraint is unchanged:

    ell(k_A)=-B_h,
    B_h=|A|^-1 integral_Awall (nu_A,3+H_A y3)h_A² dS,
    ell(tau_A)=1.

Write k=k^0-B_h tau with ell(k_A^0)=0. Then (S1) gives

    L k+epsilon M H_z z_ss
        =L k^0+epsilon M H_z (z_ss-B_h).           (S2)

Equivalently, first solve the uncentered acceleration equation with the
z_ss term omitted, obtaining y. Its full high-row solution with z_ss
included is k=y-tau z_ss. The physical center constraint recovers

    z_ss=ell(y_A)+B_h.                            (S3)

Equations (S2) and (S3) are consistent: the centered first-stage source
coordinate is z_ss-B_h=ell(y_A). The plus sign in (S3) should not be
confused with the sign of the combined source coefficient in (S2).

If one defines the REVERSED full wall operator E(a h_A)-b h_B instead,
its translation identity has a minus sign, but the incident term in the
complete second-wall equation must also be reversed. Mixing that identity
with the (V1) incident sign gives the discrepancy above.

## Scope

The center correction adds no independent two-row condition. The complete
source-center column is annihilated by the true post-high-solve quotient.
All quadratic source terms involving z_s, the actual W normal derivatives,
wall motion, conformal pullback, area and modulus feedback remain required.
No rank gain, fold sign, attained positive-t state or endpoint follows.
No epsilon division is used; at epsilon=0 this source column disappears.
