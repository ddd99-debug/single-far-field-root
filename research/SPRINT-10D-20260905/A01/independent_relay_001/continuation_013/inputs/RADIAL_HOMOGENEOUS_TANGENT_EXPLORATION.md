# A radial homogeneous tangent: a new calculation to test

Status: controller-authored exploration, not a fresh-verifier acceptance.
This does not prove that the complete first-order tangent space has dimension
one beyond the c006 direction. In particular it does not exclude other
azimuthal homogeneous directions or different base fields.

Use exactly the dimensionless M78 conventions: Psi=theta_x+i theta_y,
a,b are the first two j1 zeros, kappa_R=j1'(R), and
Wp=plane+V with Wp(R)=-kappa_R f_R Psi. Here f_R has only azimuths -1,+1,
and partial_r Wp=P_R+Psi^2 L_R has only azimuths 0,2.

For every real beta define

    Wp_beta=Wp+i beta h1(r) Psi,
    f_beta,R=f_R+beta y1(R)/kappa_R.

Since h1(R)=i y1(R), the added outgoing boundary value is
-beta y1(R)Psi. Thus Wp_beta(R)=-kappa_R f_beta,R Psi exactly at BOTH
complete spheres; the added speed is real and constant on each sphere.
It is therefore an actual homogeneous direction of the first-order real
boundary equations for the same linear incident path. This is not a claim
of an exact nonlinear equal-data family with a plane endpoint.

The raw quadratic load before the real acceleration adjustment is
F_beta,R=-2 f_beta,R partial_r Wp_beta. Put
t_R=beta y1(R)/kappa_R and v'_beta=i beta h1'(R). Expansion gives

    F_beta,R-F_R
       =-2 t_R (P_R+Psi^2 L_R)
        -2 f_R v'_beta Psi
        -2 t_R v'_beta Psi.

The first term has only azimuths 0,2. Since f_R has azimuths -1,+1,
the second term also has only azimuths 0,2. The last term is a constant
multiple of Psi and has spherical degree l=1. Consequently the projection
of the new quadratic load onto azimuth m=1 and degree l>=2 is unchanged.
The real interpolation/curvature terms remain absorbed in the adjusted
acceleration gamma=g-2f-2f^2/R, now with f=f_beta.

Thus this particular radial homogeneous freedom cannot change the forced
central coefficients c_l,z_l of M78 at l>=2. This is an elementary azimuth
selection calculation; it should be independently checked together with
the full boundary conventions before being used as a proved dependency.
It makes no assertion that other possible homogeneous tangent freedoms
are absent or that their quadratic cross terms obey the same selection rule.

The next investigation can either exploit the full high-degree commutator
structure or investigate such additional tangent freedoms. A route-specific
second-order obstruction, if proved, would still not settle unrestricted
fixed-plane obstacle uniqueness.
