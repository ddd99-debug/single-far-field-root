# Exact reciprocity of the two hidden cross traces

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Partial source-system identity; no X2 exclusion.

## Statement and hypotheses

Use exactly the original same-data pair and actual zero extensions W_j from GLOBAL_SOURCE_DRAFT_002.md. Put h=W_1-W_2 and w=(W_1+W_2)/2. With all integrals over the complete original walls, define

    A=integral_Gamma1 q_1 overline(W_2),
    B=integral_Gamma2 q_2 overline(W_1).

Then

    B=overline(A),
    integral_R2 (|grad h|^2-k^2|h|^2)=2 Re A.

The unconjugated cross pair also satisfies

    integral_Gamma1 q_1 W_2=integral_Gamma2 q_2 W_1.

These are identities for the actual traces. No equality of U_1 and U_2 in a hidden fluid component is used.

## Dependencies and weak pairing

Both W_j are H^1_local, their original-wall traces are H^(1/2), and q_j are smooth (or interpreted in H^(-1/2)). The difference h has compact support in the filled envelope. Thus every pairing below may use a smooth compact cutoff equal to one on a neighborhood of supp(h). All derivatives of the cutoff are separated from h and its distributional derivatives. This avoids integrals of the nondecaying plane wave at infinity and works without any finite hidden-intersection assumption.

## Proof

The source equations give

    Lh=q_1 delta_Gamma1-q_2 delta_Gamma2,
    Lw=(q_1 delta_Gamma1+q_2 delta_Gamma2)/2.

For the Hermitian form E(f,g)=integral(grad f dot grad overline(g)-k^2 f overline(g)), one entry being compactly supported suffices. The wall traces are

    h|Gamma1=-W_2, h|Gamma2=W_1,
    w|Gamma1=W_2/2, w|Gamma2=W_1/2.

Therefore

    E(h,w)=-(A-B)/2,
    E(w,h)=(A-B)/2.

Hermitian symmetry implies A-B is purely imaginary. Separately, the compact-difference identity gives E(h,h)=A+B, which is real. Hence Re A=Re B and Im A=-Im B, proving B=overline(A) and the displayed energy equality.

Repeat the same calculation with the symmetric bilinear form without complex conjugation. Symmetry then gives A_0-B_0=0, where A_0 and B_0 are the unconjugated cross integrals.

## Scope and first unproved inference

This sharpens the bookkeeping of the hidden cross terms but supplies no sign for Re A. In particular, conjugacy is not positivity and does not identify the two physical hidden fields. The first unproved inference would be that the shared unit plane wave forces Re A, or the resulting compact Helmholtz form, to have an excluding sign. The identities themselves do not do this. If all hidden cross traces vanish, the equality still reduces to a resonant zero-energy identity.

## Reproducibility

Insert the four wall traces into the two weak source pairings; compare them under Hermitian symmetry. No local smoothness of a hidden cell boundary is needed.
