# A002 — joint source/field cancellation on the short actual test

AUTHOR_RESEARCH, not independent acceptance. This is a local derivative calculation at the unchanged S_b. It never integrates an unpaid full chord. Lead001 and the original root analytic test were read; lead002's correction is binding: t_b^2 F=-R'_ch(1)+L(h_ch-h_rho). The opposite sign in the preserved lead001 is not used.

## Hypotheses, objects, and differentiability boundary

Use the full objects in A001. Write x_i=(R_i^0+t z_i(omega))omega, Z_i=z_i omega, t=t_b. On a sufficiently short real radial segment x_i(s)=x_i+s Z_i, use I_s=q0+(t+s)V with V=p-q0+d_b.Q fixed. Both real walls remain analytic, strictly nested, and ball-like by the actual positive radius/gap/C2 chart margins. A small local complex parameter disk uses a cutoff pullback and the existing full outgoing variational inverse. This supplies ordinary local differentiability; a critical analytic-width estimate is NOT inferred from real legitimacy. There is no assertion about the whole seed-to-S_b chord.

Set D_s=(U_s-U0)/(t+s), j_i(s)=int_0^1 theta Hess U0(x_i^0+theta(t+s)Z_i)[Z_i,Z_i]dtheta and r_i(s)=Z_i.grad D_s(x_i(s))+j_i(s). Define F_s=E_s r_A(s)-r_B(s). At s=0 these are exactly Dcal,Rhat_i,F. At off-zero s, r_i is still this explicitly defined expression; no matched-family formula for the outer normal is imported.

Use only the physical own-domain Euler derivatives of U_s. On A_s, its material trace is zero. All evaluations of the unknown fields and their one-sided boundary derivatives are in their own actual exteriors. Only the explicit U0 is evaluated on radial seed segments.

## Complete joint substitution before projections

Let P=P_A and q=P[Rhat_A] (q here is an outgoing field, NOT q0). A001 gives W=U'_0=Dcal-t q. As the actual embedding is affine Cartesian radial, its acceleration is zero in this chart. The complete second Euler derivative has zero incident and inner trace minus

    C_A=2 Z_A.grad W+Hess U[Z_A,Z_A].

Consequently R''_0=C_B-E C_A, with the SAME expression C_B on the actual outer surface. In a normal-graph chart this same formula includes normal acceleration, tangential and curvature terms; none has been deleted.

Let

    K_i=Hess Dcal[Z_i,Z_i]-2 Z_i.grad q
          +int_0^1 theta^2 D^3 U0(x_i^0+theta t Z_i)[Z_i,Z_i,Z_i]dtheta.

Integration by parts in theta gives the exact EXPLICIT-seed cancellation

    Hess U0(x_i)[Z_i,Z_i]-2 j_i
      =t int_0^1 theta^2 D^3 U0(x_i^0+theta t Z_i)[Z_i,Z_i,Z_i]dtheta.

Substitute U=U0+t Dcal and W=Dcal-t q into C_i, before any norm:

    C_i=2 Rhat_i+t K_i,
    R''_0=-2 F+t(K_B-E K_A).                            (A3)

Both Q terms remain in Dcal through the actual V; q includes the complete inner remainder and every angular degree. This is not a finite-field or pure-source-column replacement.

There is also a direct derivative check. The inner zero implies D'_0=-P[Rhat_A]=-q. The material derivative of r_i is

    r'_i=Hess Dcal[Z_i,Z_i]-Z_i.grad q+j'_i.

For material-fixed inner data, E'=A_B E-E A_A, where A_i=H_i Lambda_i+T_i.grad. On the actual outgoing q, Z_i.grad q=A_i(q|i); therefore

    F'_0=E K_A-K_B.                                    (A4)

Equivalently, on the short ray the exact off-zero algebra is R_s=(t+s)R'_s+(t+s)^2 F_s. At R_0=0 this reproduces (A3)-(A4). It supplies no freely matched intermediate family and no full-chord integral claim.

## Explicit U0, not an unspecified Hessian

C095 an:seed-data/an:seed gives

    U0=e^(i chi)[phi0(r)+zeta phi3(r)P3(mu)],
    phi_l=j_l(r)y_l(a0)-y_l(r)j_l(a0),
    phi_l''+2 phi_l'/r+[1-l(l+1)/r^2]phi_l=0.

At R_i^0=a0,b0, phi0=phi3=0. Thus

    j_i=e^(i chi) z_i^2 int_0^1 theta
       [phi0''(R_i^0+theta t z_i)
        +zeta phi3''(R_i^0+theta t z_i)P3(mu)]dtheta,

and the last term of K_i is exactly

    e^(i chi) z_i^3 int_0^1 theta^2
       [phi0'''(R_i^0+theta t z_i)
        +zeta phi3'''(R_i^0+theta t z_i)P3(mu)]dtheta.

No radial normal approximation is used: Z_i is the actual radial vector; its normal and tangential parts are both retained in dot products. The seed formula's finite degree does not imply finite degree of z_i, Dcal, q, K_i, or F.

## Substantive alternative within the derivative calculation: eliminate the unknown radial Hessian

On a current radial graph R=R_i^0+t z, put g=grad_S R=t grad_S z, d=Dcal(R omega)=-U0(R omega)/t and v=partial_r Dcal(R omega). Here grad_S is on the unit sphere, and v is a scalar trace on the graph. Applying the chain rule and the ACTUAL Helmholtz equation gives

    Delta_S d=(Delta_S Dcal)|r=R+2 g.grad_S v
                  -|g|^2 partial_rr Dcal+v Delta_S R,

    (1+|g|^2/R^2)partial_rr Dcal
      =-(2/R-Delta_S R/R^2)v+(2/R^2)g.grad_S v
                         -d-Delta_S d/R^2.             (A5)

On complex charts the squares are bilinear and the reciprocal requires a paid nonzero denominator. Formula (A5) trades an unknown second spatial derivative for the explicit trace d, a first conormal response v, and a tangential derivative with the actual coefficient g=t grad_S z. The radial v itself is recovered with the actual normal/tangent decomposition from N_i V-Lambda_i(U0|i/t) and -grad_Gamma(U0|i/t). The full outgoing imaginary DtN remains.

For any stated analytic multiplier space where all products and one derivative at a spare width delta are bounded, (A5) gives the conditional estimate

    ||partial_rr Dcal||_out
       <=C_R[||v||_in+||d||_(two derivatives)
                    +|t| ||z||_(two derivatives)||v||_(one derivative)].

The constants include the real/complex radial conversion and the displayed reciprocal. This is an identity-based regularity option, not a demonstrated better bound in the critical spaces. Replacing the last term by a same-space small bounded perturbation would repeat C118 lead005's false inference. At a spare width it costs |t|/delta and the appropriate product factors. Neither that cost nor a norm for q disappears.

## Precise failed gain and scope

The explicit seed Hessian and the secant derivative combine to remove the potential t^-1 singularity in F'_0. But K_i still contains -2 Z_i.grad P_A[Rhat_A], with the ACTUAL correlated inner datum. Bounding the terms separately uses exactly the old conormal/forward constants and extra derivative/width payment. At schematic fixed paid stronger widths, with Z bounding actual z and V_* bounding the full source, the scale is C[Z^3+Z^2 V_*], not an additional t factor in F or its complete response. This schematic scale is NOT a claimed critical-width theorem or a new constant.

The first unsupported substitution in this route is a source-specific bound on E K_A-K_B (and then on the complete response) that beats these old products after the q term, actual projectors, both Q returns and strong geometry recovery are included. Algebra (A3) alone does not imply it. No new range, state, or obstruction is claimed.

## Reproduction and dependencies

Differentiate the actual inner zero twice, substitute A001, integrate the explicit theta derivative, and apply the polar Laplacian chain rule for (A5). Used exact sources: C118 A003; C117 A009/lead001/002/004; C112 OFF_ZERO_FULL_PDE_DERIVATION_002 in full; C095 analytic_foundations an:variational and an:leibniz (complete proofs); C095 infinite_inverse an:seed-data/an:seed (complete proof through its closing boundary, with numerical enclosures unused). The full original plane, both controls and complete exteriors are never replaced. These sources are AUTHOR_RESEARCH or scoped local foundations, with no acceptance inheritance.
