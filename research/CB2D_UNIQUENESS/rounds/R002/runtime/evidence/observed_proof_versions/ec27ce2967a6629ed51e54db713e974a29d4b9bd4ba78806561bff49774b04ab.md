# Exact intrinsic equations on a fixed straight sector

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This is a nonlinear reformulation of the actual pair using draft 014. It retains the metric integrability constraint and does not assume its coefficients are freely assignable.

## Definitions

Let zeta be the actual gradient-ratio coordinate from draft 014, and let Z be its inverse. On a sufficiently small straight reentrant sector in the zeta plane put

    U=u composed with Z,  V=v composed with Z,
    D(zeta)=b_0 zeta^h,  D'=b_0 h zeta^(h-1),
    w=Z_zeta,  eta=Z_bar_zeta/Z_zeta,
    rho=(1-|eta|^2)|w|^2=det(DZ)>0,
    P=(u_z composed with Z)w.

All divisions by w and P are legal away from the vertex after shrinking: w=1+O(r), P=(m/(2i))zeta^(m-1)+O(r^m). The two COMPLETE actual walls are now two complete straight lines. U=V=0 on both. Their angle remains the original alpha.

## Exact system

The following equations all hold on the SAME fixed sector:

    U_zeta = P+bar eta bar P,                             (16.1)
    V_zeta = D P+bar D bar eta bar P,                    (16.2)
    P_bar_zeta-(eta P)_zeta = -c rho U,                  (16.3)
    w_bar_zeta-(eta w)_zeta = 0,                         (16.4)
    eta P = c rho (V-DU)/D'.                            (16.5)

Conjugates of (16.1)--(16.2) are included because U,V are real. Equation (16.4) is precisely the integrability of the physical coordinate: w=Z_zeta and Z_bar_zeta=eta w. It must not be dropped.

### Derivation

The chain rule gives U_zeta=a w+bar a overline(Z_bar_zeta)=P+bar eta bar P, and the analogous identity for V uses v_z=D a. Thus (16.1)--(16.2) follow.

Since P=a w and eta P=a Z_bar_zeta, mixed differentiation gives

    P_bar_zeta-(eta P)_zeta
       =a_bar_z [overline(Z_zeta) w
                    -overline(Z_bar_zeta) Z_bar_zeta]

with both conjugations taken after differentiation. In unambiguous notation, the determinant factor is

    overline(Z_zeta) Z_zeta
       -overline(Z_bar_zeta) Z_bar_zeta
       =rho.

Hence the difference is a_bar_z rho=-c rho U, proving (16.3). Equivalently verify it by expanding:
P_bar=a_z Z_bar w+a_bar overline(Z_zeta)w+a w_bar,
(eta P)_zeta=a_z w Z_bar+a_bar overline(Z_bar)Z_bar+a (Z_bar)_zeta.
The first and last terms cancel.

Equation (16.4) is equality of the mixed derivatives of Z. For (16.5), inverse differentiation gives zeta_bar_z=-Z_bar_zeta/rho=-eta w/rho. Therefore D_bar_z=-D'eta w/rho. Substitute into D_bar_z a=c(Du-v) to obtain the stated sign.

## Algebraic elimination of eta

Set

    T=c |w|^2 (V-DU)/(D'P).

Then (16.5) and the formula for rho imply

    eta/(1-|eta|^2)=T,
    eta=2T/[1+sqrt(1+4|T|^2)].                           (16.6)

This is the unique root with |eta|<1 and eta=0 at T=0. Thus eta is NOT an independent coefficient: it is an explicit real-analytic algebraic function of the actual fields, their derivative P, and the metric derivative w. The finite orders give T=O(r^2).

Put E=V-DU. Further exact consequences are

    E_bar_zeta=(bar D-D)bar P,                          (16.7)
    E_zeta=(bar D-D)bar eta bar P-D'U.                  (16.8)

Consequently E and its full gradient vanish on both complete straight walls. This clamped vanishing uses both phases and the exact gradient-ratio normalization.

For reference, eliminating P from (16.1) yields

    V_zeta-DU_zeta
       =c rho (bar D-D)(V-bar D U)/overline(D'),         (16.9)

and

    Delta U+4c rho U
       =8 Re partial_zeta[c rho (V-DU)/D'].             (16.10)

These are identities, not replacements for the missing metric equation (16.4).

## Principal-structure diagnostic

The quantities eta and T are O(r^2), but their derivatives with respect to unnormalized P can contain powers r^(3-m). Thus simply calling (16.3)--(16.4) a uniformly small perturbation in all unknowns is unjustified. A useful normalization is P=zeta^(m-1)A, with A bounded away from zero. Then the coefficients multiplying derivatives of A and w through eta are O(r^2) when the other fields are normalized by their actual orders. However the normalized field equations acquire regular-singular couplings. They require an actual estimate; smallness of eta alone is insufficient.

The boundary conditions U=V=0 imply only one direct phase condition on P along each line, because D is real there. The physical coordinate derivative w has no prescribed real trace. This is where an attempted independent Schwarz reflection of w would insert an extra condition.

## First unpaid analytic line

Prove analytic regularity, or first prove uniqueness of a flat difference, for (16.1)--(16.6) with both complete line conditions and the actual finite-order asymptotics. The formal freedom in draft 015 and the failed boundary norm estimate in draft 013 remain relevant. This fixed-domain system removes geometric path ambiguity but does not itself supply that estimate.

All equations are checked by chain rule and the original constant-coefficient PDE. No external theorem or computation is used. No case of X2 is declared excluded by this reformulation.
