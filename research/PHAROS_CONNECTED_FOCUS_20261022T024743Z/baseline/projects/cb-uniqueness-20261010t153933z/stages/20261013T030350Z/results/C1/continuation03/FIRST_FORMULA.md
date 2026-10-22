# C1 continuation03: fixed-region saturated current, first formula

AUTHOR-UNVERIFIED work in progress. Same helper home, Stage08/T0/account/model.
No submission, descendants, computation, publication or replacement deadline.
The earlier complete bodies are unchanged.

Fix the complete original fields U_j, the ENTIRE accepted collar entrance,
one small collar s, a smooth eta equal to one near its closure, and one
fixed compact kappa equal to one near both full original walls and supp eta.
Neither s nor the support of kappa changes in the following parameter limit.
For lambda >= 0 set

    r_j=|U_j|^2, J_j=Im(bar U_j grad U_j),
    H_j,lambda=J_j/[k(1+lambda r_j)], c=kappa-eta,
    X_j,lambda=(1-kappa)d+eta V_loc+c H_j,lambda,
    a=a_loc eta.                                                (F1)

The vector and scalar have been specified before estimating. The test is
source adapted, smooth at every zero, equal to the prescribed collar pair,
and equal to (d,0) outside the SAME fixed region. Its entire wall value is
eta V_loc, so all complete negative wall fees are exactly zero under the
accepted collar hypotheses. No fluid field is extended through material.

Write R(v,z)=v tensor z+z tensor v-(v.z)Id and
G_j=Im(bar U_j Hess U_j). The full coefficient difference from the fixed
pair X_off=(1-kappa)d+eta V_loc, a=a_loc eta is

    M_j,lambda-M_off
      =2c G_j/[k(1+lambda r_j)]
       -c lambda R(J_j,grad r_j)/[k(1+lambda r_j)^2]
       +R(H_j,lambda,grad c),
    W_j,lambda-W_off
      =k^2[H_j,lambda.grad c
             -c lambda J_j.grad r_j/[k(1+lambda r_j)^2]].        (F2)

In particular the scalar a and its COMPLETE Laplacian remain in W_off.
The exact required replacement deficit is

    Delta_j(T;s,lambda)
      =int_(G_j intersect T) n_j[X_j^0,0]
       -int_((G_j intersect T) minus closure Omega_s) n_j[X_j,lambda,a]
       -int_Gamma_j (-X_j,lambda.nu_j)_+|q_j|^2,                 (F3)
    X_j^0=(1-kappa)d+kappa J_j/k,
    n_j[X,a]=grad bar U_j M_- grad U_j+W_-r_j.

The pending derivation is a fully paid quantitative estimate of F3 on this
fixed positive-size region, including zeros, not another local shrinking
profile or remote cutoff. Existing physical/constant-phase dual lower
checks remain in force and are not counted as new results.
