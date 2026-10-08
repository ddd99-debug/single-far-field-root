# Supplement: radial J+iY convention and the complete testing transform

This is an append-only normalization detail for INTERFACE_001, not a new response or sign result. SAME J034/v1, normalized c=2.

## Standing-wave convention

The H_n used in files001–003 is normalized to exp(i c xi)/xi. If a regular real J_n and real second solution Y_n with the usual common radial phase are desired, define

    mathcal H_n = (-i)^(n+1) H_n/c = J_n+i Y_n.

The identity I_n=alpha_n(H_n-epsilon_n conjugate(H_n)) gives

    I_n=2 i^n S_n(1) J_n,
    J_n Y_n'-J_n' Y_n=1/[c(xi^2-1)],
    mathcal H_n~(-i)^(n+1) exp(i c xi)/(c xi).

Thus J_n is the regular radial solution; it is not silently identified with Re H_n for every n. The physical normal coefficients and far-field coefficients in this convention are

    Q_tn=-2 i^(n+1) S_n(1)/[c P(t) mathcal H_n(t)],
    (F_t)_n=8 pi i S_n(1) J_n(t)/mathcal H_n(t).

These reproduce exactly the earlier formulas and the project 1/(4 pi) far-field convention. No coefficient-one illumination is rescaled.

## Why the axial Herglotz transform is diagonal

Let L_y^2 be the positive squared angular momentum in Euclidean y coordinates and put C_y=L_y^2-c^2 partial_y3^2 on Helmholtz solutions. It commutes with Delta_y+1. Integration by parts in the spherical angular variable theta shows

    C_y int_S2 S_n(theta3) exp(-i theta.y)dtheta
       =int_S2 [L_theta^2+c^2 theta3^2]S_n(theta3)
                     exp(-i theta.y)dtheta
       =lambda_n int_S2 S_n(theta3) exp(-i theta.y)dtheta.

The rotation generators on theta and y act on the kernel with opposite signs; their squares therefore agree. The translation term gives +c^2 theta3^2 because partial_y3^2 exp(-i theta.y)=-theta3^2 exp(-i theta.y).

In prolate coordinates the joint equations (Delta+1)V=0, C_y V=lambda_n V separate into the displayed radial equation and A_c S=lambda_n S. This can be checked by substitution of the metric coefficients in file001; it is the Euclidean separation operator with focal length c. Smooth axisymmetric angular regularity leaves the one-dimensional regular eigenspace spanned by S_n. The regular entire field is therefore a multiple of I_n(xi)S_n(mu). On the positive axis mu=1, its integral is 2 pi I_n(-xi)=2 pi epsilon_n I_n(xi), which fixes the coefficient as 2 pi epsilon_n/S_n(1). This proves the testing transform stated in file001.

Alternatively the same identity can be checked by differentiating the explicit azimuth-integrated kernel 2 pi exp(-i c xi mu t) J_0(c sqrt(xi^2-1)sqrt(1-mu^2)sqrt(1-t^2)); there is no replacement of the spheroidal basis by spherical harmonics.

The nonaxial first-shape responses use the full m angular/radial system in file001. Only the base incident source, residual and adjoint are axial. No nonaxial nonlinear or second-order error is estimated by the axial formulas.
