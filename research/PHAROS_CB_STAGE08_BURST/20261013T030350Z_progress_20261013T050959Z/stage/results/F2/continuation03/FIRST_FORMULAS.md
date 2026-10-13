# F2 continuation03 — first carrying formulas

AUTHOR-UNVERIFIED, same Stage08 and sub27. No descendants, submission,
computation, new Goal, or replacement deadline. Earlier versions stay intact.

Keep the complete C2 spectral construction separately on each original
Omega_j=G_j intersect B_L. Write e_jl=psi_jl/sqrt(lambda_jl), retain every
lambda_jl<=k^2, and put

    D_j=diag((k^2-lambda_jl)/lambda_jl),
    E_j a=(sum_l a_l e_jl)|S_L,
    R_ij=E_i^* J_S E_j,
    h_jalpha=sum_l a_jalpha,l e_jl+h_jalpha,+,
    g_jalpha,l=<e_jl|Gamma_j,q_jalpha-e_jalpha>,
    u_jalpha=h_jalpha,+|S_L.

The complete own-wall source equation C2.26 is exactly

    (D_j+i R_jj)a_jalpha=g_jalpha-i E_j^*J_S u_jalpha.  (F3.1)

This finite matrix is invertible including its zero block. Indeed a kernel
vector has D_j a=0 and J_S^(1/2)E_j a=0. The remaining combination is a
lambda=k^2 eigenfield with zero Cauchy data at the sphere, hence is zero.
The earlier Riesz vectors are therefore computed from actual sources by

    d_jalpha=-G_j(D_j+iR_jj)^(-1)
                    (g_jalpha-iE_j^*J_Su_jalpha).       (F3.2)

For the actual pair put z_alpha=T_1alpha-T_2alpha=h_2alpha-h_1alpha on E,
Z_alpha=z_alpha|S_L, V=(E_1,E_2), C=(-E_1,E_2), and a=(a_1,a_2).
Before any Schur estimate the JOINT system is

    [D+(i/2)V^*J_S V]a
       =g-(i/2)V^*J_S(u_1+u_2)-(i/2)C^*J_S Z,
    C a=Z-u_2+u_1.                                    (F3.3)

The second row must not be dropped. The first row alone can retain
uncancelled joint zero modes.

There is also a genuine common-source correlation. Let U be the common
original field at the enclosing sphere, Lambda_S its full outgoing DtN,
and

    t_0=partial_r U-Lambda_S^* U,
    r_0=conjugate(partial_r p-Lambda_S p).

Polarized conjugate Green, and separately bilinear Green, for each original
Dirichlet pair U_j,T_jalpha give

    <t_0,Z_alpha>=0,   <r_0,Z_alpha>=0.                (F3.4)

If Pi projects in L2(S_L) onto the orthogonal complement of
span{t_0,r_0}, define eta_P=Pi K^2 t_0 and eta_K=Pi Kt_0. The COMPLETE
relative real source term for R_zeta=K^2+m^2-zeta K is

    Re<b_2zeta,e_2zeta>-Re<b_1zeta,e_1zeta>
      =Re<eta_P-zeta eta_K,Z_P-zeta Z_K>.              (F3.5)

In particular the m^2 source contribution cancels exactly between the
two original obstacles; it was not discarded on either wall. The direct
bound is |F3.5|<=||eta_P-zeta eta_K|| ||Z_P-zeta Z_K||. All fields here
come from the actual original pair, and all sphere pairings are complete.

The full proof and the constrained joint Schur estimate are in progress.
These formulas do not control the magnitude of the differentiated response
difference Z. One original incident column has not become Green equality.
