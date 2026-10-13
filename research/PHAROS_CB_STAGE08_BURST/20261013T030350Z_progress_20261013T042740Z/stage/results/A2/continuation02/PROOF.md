# A2 continuation02 — joint source matrix and variational sphere comparison

AUTHOR-UNVERIFIED working derivation. No fact submission, descendant, computation,
or new physical input. Same Stage08; the superseded wall-clock stop is not used.
All previous A2 bodies are preserved.

## First formulas and fixed sign convention

We work ONLY at the strict-nesting entrance of accepted facts
4cd51a75ed22d09d and ccec61f8b1a236b2: closure(D_-) compactly contained
in D_+, both original complete smooth Dirichlet walls, their own connected
exteriors, and equality of the complete FF4 fields for the coefficient-one
plane p=exp(ik d.x). Let Omega=D_+ minus closure(D_-), u=U_-|Omega,
N=||u||^2, T=partial_d-ik, Jz=p^2 conjugate(z), r=partial_nu+ U_+.
To match the negative source sign in this continuation's task, set

    e=u-Ju,  f=Le=-4ik JTu,  kappa=r-Jr=2ip beta,
    alpha+i beta=conjugate(p)r,  L=Delta+k^2.

This simultaneously reverses e, f, and kappa relative to continuation01;
the source quadratic and every real boundary quadratic are unchanged.
Let G be the full outgoing inner-Dirichlet inverse normalized by LG=-Id,
S its trace on Gamma_+, H=Re G, and V=G(1_Omega f). Then

    S r=S conjugate(r)=0,    H r=H conjugate(r)=0,
    Re(V,f)=4k^2 N+4j,
    j=(K_c beta,beta),
    K_c(x,z)=H(x,z)cos(k d.(z-x)).                         (2.1)

Here real wall pairings use surface area. The entire antisymmetric sine
kernel K_s(x,z)=H(x,z)sin(k d.(z-x)) is retained. The stronger ACTUAL
source relations, to be proved below, are

    K_c alpha=K_s beta,     K_c beta=-K_s alpha,
    (K_c alpha,alpha)=(K_c beta,beta)=j,
    (K_c alpha,beta)=0,
    j=integral H(x,z)sin(k d.(z-x))alpha(x)beta(z).        (2.2)

Fix an admissible auxiliary sphere R and let K_R be the positive
Dirichlet Laplace Green kernel on X_R=B_R minus closure(D_-), zero on
BOTH Gamma_- and S_R. Define E_R=K_c-K_R,
Lambda_R=sup_x integral_Gamma+ |E_R(x,z)|, and the actual 2 by 2 matrices

    Q_R=((K_R sigma_i,sigma_j)), M=((sigma_i,sigma_j)),
    (sigma_1,sigma_2)=(alpha,beta).

The complete two-wall identities and the Schur estimate then give

    Q_R-Lambda_R M <= j I <= Q_R+Lambda_R M,
    L_R:=lambda_max(Q_R-Lambda_R M) <= j
                <= U_R:=lambda_min(Q_R+Lambda_R M).     (2.3)

These are signed joint bounds; Z and alpha/beta source correlations
will be printed explicitly, rather than replaced by separate norms.
If eta_R is the complete condenser potential and C_R=||grad eta_R||^2,
m_beta=integral beta=-Im F(d), then the exact scalar comparison gap is

    Re(V,f)+4Lambda_R||beta||^2
       -4k^2N-4m_beta^2/C_R
     =4||grad(Y_beta-(m_beta/C_R)eta_R)||^2
       +4[(E_R beta,beta)+Lambda_R||beta||^2].          (2.4)

The second square bracket has a nonnegative exact integral-square
decomposition. The full derivation below will preserve its signed
kernel and both boundary corrections, sharpen the first square using
the joint alpha/beta Gram, and give the explicit variational rule for R.

The immediate candidate frontier is that an upper source estimate must
control this actual complete remainder. No unconditional opposite
inequality or general N/CB/SC theorem is asserted.
