# D1 continuation 01 — source-matched outgoing resolvent test

AUTHOR CANDIDATE ONLY. No fact submission, descendants, computation, or new physical measurement. This continues the same Stage08 and D1 home. The direct human quota override and LIVE_STAGE.json were actually read; the former absolute stop is superseded. The original D1 body is preserved.

## First actual formulas

Keep both complete original obstacles and own exteriors G_j, with U_j=p-S_jq_j, p=exp(ik d.x) of coefficient one, L=Delta+k^2, and the FF4 convention. Let chi be a nonnegative real smooth compactly supported weight. On EACH own exterior set

    f_j=chi U_j,
    z_j=K_j f_j=R f_j-P_j((R f_j)|Gamma_j),
    R f=Phi_k*(1_Gj f),  L K_j f=-f,
    z_j|Gamma_j=0,  B_j=F_{z_j}.

P_j is the full outgoing exterior Dirichlet solution operator. The construction uses no interior inverse and omits no wall, hidden fluid, or resonant mode. Write gamma=k/(16 pi^2), beta=2gamma. The full mixed volume term has the derived sign

    Im integral_Gj conjugate(f_j) z_j
       = gamma integral_S2 |B_j|^2 >=0.                 (1)

Green with the ORIGINAL U_j, separately on each own exterior, gives

    M_j:=integral_Gj chi |U_j|^2
       =B_j(d)-i beta integral_S2 B_j conjugate(F_j),   (2)
    B_j(-d)=integral_Gj chi U_j^2.                     (3)

In particular the forward plane term in (2) is retained, not discarded. Under equal original data F_1=F_2=F,

    M_1-M_2=(B_1-B_2)(d)
             -i beta integral_S2(B_1-B_2)conjugate(F). (4)

The exact residue is a NEW TEST response B_1-B_2, not the given zero original response F_1-F_2. Equations (1)--(4) alone do not identify these two responses. Full proof and a measured-derivative elimination follow below as the continuation develops.

The original plane/source mixed term is visible before any estimate:

    M_j=integral_Gj chi
          -2 Re integral_Gj chi conjugate(p) S_jq_j
          +integral_Gj chi |S_jq_j|^2.                 (5)

This is an evaluated nonnegative square on the actual source, not positivity of an arbitrary free density. It is different from the previous forced test R(conjugate(h)), whose pairing was -||h||^2.
