# D1 continuation03 — actual-source Schur interval and strict radiation defect

AUTHOR / UNVERIFIED. Same Stage08 and native sub26; quota-only stop.
No submission, descendants, computation, Git, new Goal or incident data.
Previous D1 bodies are preserved. This smooth gluing calculation is
explicitly for the original strict nested pair, with ALL shell modes.

The actual source is r=T_b c, M=c^*c, and the two rows remain

    T_b^*g_0=c,       Q_b Cg_0=0,
    C=N_reg(k^2)-Lambda_+(k^2).

Use the COMPLETE positive Laplace condenser on B_R minus D_- to
normalize the trace space. With its Riesz map L_0, set
T=L_0^(-1)T_b, G=T^*T, X=G^(-1/2)c. Then mathcalC=L_0^(-1)C=H-iD,
H=I+compact and D has strictly positive quadratic radiation.

ALL nonpositive modes of QH Q are kept in a finite block I, and the
whole positive complement Y is eliminated by

    A^(-1)=H_Y^(-1/2)(I+iK)(I+K^2)^(-1)H_Y^(-1/2),
    K=H_Y^(-1/2)D_YY H_Y^(-1/2).

This has no resonant single-layer inverse. Its finite Schur entries
are the convergent complete sums

    S_ab=C_ab-sum_l z_a,l z_b,l/(1-i nu_l).

For I the real diagonal h_i includes both h_i<0 and h_i=0:

    Re S_II=diag(h_i)+sum_l d_l d_l^T/(1+nu_l^2),
    R_I=-Im S_II=D_II-sum_l nu_l d_l d_l^T/(1+nu_l^2)>0.

The actual low coefficients are -S_II^(-1)S_IP X. Define
mathsfS=S_PP-S_PI S_II^(-1)S_IP=mathsfA-i mathsfR, mathsfR>0.
Then Sigma=-X^*mathsfS X. With n=dim I and

    delta_I=det R_I/(tr R_I)^(n-1),
    b_I(X)=||S_PI^*X|| ||S_IP X||/delta_I,

the evaluated real interval is

    -Re(X^*S_PP X)-b_I(X) <= Re Sigma
                       <=-Re(X^*S_PP X)+b_I(X).       [P4.3]

For I empty the correction is zero. PROOF (4.4) also gives
|Re Sigma|<=K_Re M with K_Re written as finite sums/determinants,
not a newly defined restricted norm. These constants depend on the
complete original geometry; no numerical value or one-column recovery
of them is claimed.

The stronger diagnostic concerns the ACTUAL mixed derivative. All
bases, c and forcing stay fixed as the energy parameter varies:

    [G+(z-k^2)mathsfS(z)]X(z)=G^(1/2)c,
    Sigma'=X^*mathsfS G^(-1)mathsfS X-X^*mathsfS'X.

The first matrix factor has NO adjoint. Thus

    Re Sigma'+X^*mathsfA'X
       =||G^(-1/2)mathsfA X||^2-||G^(-1/2)mathsfR X||^2.

The lossless Schur estimate replacing this by at least the first
square is strictly false on the same source rows. Put
delta_R=det mathsfR/(tr mathsfR)^(m-1). Its actual deficit is

    -||G^(-1/2)mathsfR X||^2
       <=-delta_R^2 M/(tr G)^2<0.                    [P5.5]

The COMPLETE mathsfS' is evaluated in PROOF (5.3a)--(5.3d): all
nonresonant shell coefficients -lambda_n^2/(lambda_n-k^2)^2, the
whole exterior annulus volume product, and every outgoing sphere
multiplier d_l'(k^2). Nothing at infinity or at the inner wall is
deleted to obtain this strict incompatibility.

A2 continuation01's BOTH-quadrature condenser calculation is rebuilt
in PROOF §6. With alpha+i beta=conjugate(p)r, it gives every real
combination, its cross term, and M>|F(d)|^2/(2k^2 Cap). The complete
phase-multiplier price J_R=(1+2kR)^2 yields

    |F(d)|^2/(J_R Cap)<=c^*Gc<2k^2 J_R M.

Hence the negative defect is also strictly less than
-delta_R^2 |F(d)|^2/[2k^2 Cap(tr G)^2]. MAIN08's complete bilinear
force is rederived as

    c^T K_e c=-2ikF(-d)(e.d),
    c^* K_e c=-2gamma k integral e.(d-omega)|F|^2,
    (K_e)_ij=integral_Gamma+ (e.nu_+)t_i t_j.

Both physical source quadratures remain; none cancels the radiative
deficit. Their original density moments do not determine the new
forced response matrices.

FIRST UNPAID STEP: obtain an additional source-specific comparison
of the explicit signed matrix mathsfA G^(-1)mathsfA-mathsfR G^(-1)mathsfR
with the complete mathsfA', or sharpen the interval on c satisfying
the full condenser and force rows enough to exclude the physical
solution. No sign for Re Sigma or Re Sigma' and no uniqueness claim
is made. N/X/CB/SC remain OPEN. This is a substantive natural return
with a concrete bound and a precisely rejected comparison, not a
claim of quota exhaustion or a stop of the project.
