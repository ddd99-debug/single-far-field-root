# Stage11N: complete two-wall coefficient transfer

Execution backend: PHAROS. Author derivation, UNVERIFIED, no submission.
First formula saved 2026-10-13, within the first controlled round.

Fix the original strict pair and k,d,p as in TASK.md. Put
Omega=D_plus minus closure(D_minus), and let E be its WHOLE complex
k^2 Dirichlet eigenspace. For e in E, q_e and r_e are its material-outward
inner and outer derivatives. Let S_minus and S_plus use
Phi_k(x)=exp(ik|x|)/(4pi|x|). Choose a in D_minus, and a real orthonormal
basis Y_lm on the unit sphere. Write rho_y=|y-a| and eta_y=(y-a)/rho_y.

The regular and outgoing coefficients of each complete layer are

    A_lm^j = ik integral_Gamma_j h_l^(1)(k rho_y) Y_lm(eta_y) sigma_j(y)dS_y,
    B_lm^j = ik integral_Gamma_j j_l(k rho_y) Y_lm(eta_y) sigma_j(y)dS_y,
    sigma_minus=q_e, sigma_plus=r_e.

Green's identity gives e=S_plus r_e-S_minus q_e in Omega and equality
of the two layers throughout D_minus and G_plus. Therefore, for EVERY
l>=0 and -l<=m<=l,

    A_lm^plus=A_lm^minus=:A_lm,
    B_lm^plus=B_lm^minus=:B_lm.

If the interior germ S_plus r_e continues to the fixed plane p, then

    A_lm=4pi i^l exp(ik d.a)Y_lm(d),
    (2l+1)^(-1) sum_m |A_lm|^2=4pi.                    (F1)

For an entire continuation f_e, write U_e=f_e-S_minus q_e outside the
inner obstacle. On an enclosing sphere |x-a|=R set

    beta_lm=(partial_R U_e)_lm
               -k h_l'(kR)/h_l(kR) (U_e)_lm.

The exact Wronskian gives

    beta_lm=-i A_lm/[k R^2 h_l(kR)],
    [k^2 R^4 |h_l(kR)|^2/(2l+1)] sum_m|beta_lm|^2
                    =(2l+1)^(-1)sum_m|A_lm|^2.         (F2)

Thus smoothness, or even analyticity, of beta on this fixed sphere
does not give the normalized incoming estimate. The factorial weight
in (F2) must remain.

The first exact cross-wall cancellation is also explicit. Let G_minus
be the full outgoing inner-exterior Dirichlet Green kernel, and
P(x,y)=partial_nu_y G_minus(x,y). Then

    q_e(y)=integral_Gamma_plus P(x,y)r_e(x)dS_x,
    integral_Gamma_minus P(x,y)
          h_l(k|y-a|)Y_lm((y-a)/|y-a|)dS_y
         =h_l(k|x-a|)Y_lm((x-a)/|x-a|), x in G_minus.   (F3)

This retains the correlated full integral. It improves the available
geometric radius but leaves the Hankel factor after normalization.
The failed target is a decay conclusion such as the left side of (F2)
tending to zero for the actual E_ent state. No such decay is proved.

The prescribed second implementation is underway: for zeta.zeta=k^2,
h_zeta=exp(i zeta.x), the complete bilinear sphere pairing is

    integral_Gamma_plus r_e h_zeta
      =integral_Gamma_minus q_e h_zeta
      =integral_S_R [h_zeta partial_R s-s partial_R h_zeta]. (F4)

Here the last equality is for an original matching pair, s its actual
outgoing field. The plane term has zero bilinear Wronskian because both
p and h_zeta are entire; the outgoing sphere term generally survives.
DERIVATION.md now retains this term and the inhomogeneous source test
in Sections 5--8. In particular its (8.4) has the explicit positive
right side |Omega| and a full signed source expression on the left;
no independent opposing bound has been obtained.

Chain: original pair -> (F1)--(F4) -> needed strict normalized-tail or
independent source restriction. The final arrow remains OPEN. No claim
of a scoped pair exclusion or general N proof is made.
