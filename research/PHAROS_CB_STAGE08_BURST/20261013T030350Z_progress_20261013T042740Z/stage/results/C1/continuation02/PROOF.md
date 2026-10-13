# C1 continuation02 — full angular current connection (working author derivation)

Status: AUTHOR-UNVERIFIED; no native submission, descendants or review of the pending max2/34 packet. Same Stage08 T0/main/Goal/account/model. LIVE_STAGE.json and USER_QUOTA_CONTINUATION_OVERRIDE.md were read; the old wallclock stop is cancelled and no new one is introduced. The complete continuation01 body remains unchanged.

## First actual formula: the full leading angular functional

Use the ENTIRE conditional collar entrance of accepted 8648267cb5989c98 and the complete original-source identity of f8b1ea68664329c2. Write the least ACTUAL transverse jet as U_j=A(theta) rho^m sin(m phi)+O(rho^(m+1)), m>=3. Each original own fluid has a full tangent half-plane H_j={t>0, phi in I_j}, |I_j|=pi; the common selected sector is K={0<t<1, phi in I_0}, |I_0|=ell_0. Equality of the actual fields is used only in E, and the common polynomial follows from their smooth own-side jets agreeing on that open sector.

For a smooth compact scaled vector profile Z=F e_t+G e_phi+L e_theta and jointly chosen real scalar b, define

    D=F_t+(F+G_phi)/t,
    B=[[2F_t+b-D, G_t+(F_phi-G)/t, L_t],
       [G_t+(F_phi-G)/t, 2(F+G_phi)/t+b-D, L_phi/t],
       [L_t,L_phi/t,b-D]],
    Delta_2 b=b_tt+b_t/t+b_phiphi/t^2,
    v_m=(sin(m phi),cos(m phi),0).

All profiles may depend smoothly on theta. Longitudinal derivatives enter at the next scale, whereas the displayed mixed strain from L survives at leading order. The full 3 by 3 spectral negative part, NOT the negative part of a selected scalar contraction, occurs in

    C_j[Z,b] = integral_Theta |A(theta)|^2 {
      integral_(H_j minus K) [m^2 t^(2m-1) v_m^T B_- v_m
                  +(1/2)t^(2m+1)sin^2(m phi)(Delta_2 b)_+] dt dphi
      +m^2 sum_(phi in boundary I_j) integral_0^infty
                         t^(2m-2)(-Z.nu_j^0)_+ dt } dtheta.       (A1)

Here nu_j^0 is the inward normal to H_j (the material-outward normal), including its different signs on the two boundary rays. Profiles equal (-sigma t e_t,a_*) in a full neighborhood of K, where a_*=1 or4; thus no leading negative density is removed from K. They vanish outside a fixed t disk. Each complete original wall appears through its own two-ray term; outside the connection support the physical current is zero on that wall.

The intended whole-field expansion, to be justified below, is

    N_j(s)=Fwd+P_j^0+R_c s^(2m) C_j[Z,b]+O(s^(2m+1)),             (A2)
    P_j^0=integral_Gj [grad bar U_j (M_j^0)_+grad U_j
                                      +(W_j^0)_+|U_j|^2]>=0,
    X_j^0=d+kappa(J_j/k-d),
    M_j^0=2kappa Im(bar U_j Hess U_j)/k+R(J_j/k-d,grad kappa),
    W_j^0=k^2(J_j/k-d).grad kappa,
    R(v,z)=v tensor z+z tensor v-(v.z)Id.

This fixes the entire source background; it is not optimized over free densities. Work remaining: prove the expansion for legal exact geometry, derive a useful angular-class lower bound or a paid improvement, and assess its complete source consumer. No sign conclusion or uniqueness is asserted at this working stage.
