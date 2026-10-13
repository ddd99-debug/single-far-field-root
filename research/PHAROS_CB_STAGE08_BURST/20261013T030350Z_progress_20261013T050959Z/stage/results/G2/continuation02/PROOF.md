# G2 continuation02 — coherent material test and complete nested source work

AUTHOR CANDIDATE / UNVERIFIED. Same Stage08 and same helper home. No
descendants, submission, computation, or new deadline. Previous versions
are preserved. This continuation selects the nested A2 source-work object;
it does not assume that arbitrary CB pairs are nested.

## First formula

For the actual original source q on its complete wall Gamma, set
a=conjugate(p)q, Z(y,z)=a(y)conjugate(a(z)), and

    b_x(y)=conjugate(p(x)) Phi_k(x-y) p(y),
    (C a)(x)=integral_Gamma b_x(y)a(y)dS_y, x in D.

The COMPLETE material-side layer identity is C a=1. It is an identity
of the layer potential, not an extension of the physical exterior field
through material. One concrete full two-point test is therefore

    0=||C a-1||_L2(D)^2
     =integral_(Gamma^2) P_D(y,z) Z(y,z)dS_y dS_z
       -2 Re integral_Gamma ell_D(y)a(y)dS_y+|D|,+    P_D(y,z)=integral_D b_x(y)conjugate(b_x(z))dx,
    ell_D(y)=integral_D b_x(y)dx.                       (G2d.1)

The coefficient-one linear plane term is explicit. For all x,x' in D,
the stronger same-source covariance identity is

    integral_(Gamma^2) b_x(y)conjugate(b_x'(z))Z(y,z)=1. (G2d.2)

For a strict nested original equal-data pair, with the notation developed
below, the COMPLETE A2 source work has the useful exact normalization

    Re(V,f)=4 k^2 N+2 <a_+,K_c a_+>,
    K_c(x,z)=Re G_-(x,z) cos(k d.(z-x)).                (G2d.3)

The derivation below will use (G2d.1) to pay every finite-dimensional
kernel left by the original boundary layer equation. It will bound the
whole quadratic in (G2d.3), with its inner-source plane cross term kept.
No source-mass upper bound is assumed.
