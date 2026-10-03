# Lead physical countertest: automatic shell moments do not solve the core

Status: historical source-specific countertest reconstructed for C102;
NOT a new theorem or new original-plane bridge. All modes are retained.

## Proposed inference tested

At an actual two-zero-wall state, every true incident variation obeys the
shell Green moments. Can these moments alone cancel the finite compatibility
left after exact tail elimination, including the actual plane forcing?

## Actual geometry, source and complete field

Take the exact C095 auxiliary round pair A=B_a, B=B_b, b=a+2*pi,
a=-pi+sqrt(pi^2+(-15+sqrt(160*pi^2-375))/4), at u=.08, v=.1,
arbitrary chi. Its ACTUAL auxiliary field is

    U0=e^(i chi)(phi0+zeta phi3 P3), zeta=u+i v.

It is zero on both entire spheres and has the stated regular incident plus
outgoing scattered decomposition. This is t=0 AUXILIARY_INCIDENT, not a
positive-t plane pair. Normals and physical fluid annulus are those of the
same field. The true plane variation produces the complete trace

    f=sum_(l>=0) (2l+1)i^l [j_l(b)-E_l j_l(a)] P_l,
    E_l=H_l(b)/H_l(a).

Every angular order is retained. In particular f0=f3=0, while infinitely
many high coefficients are nonzero. This is the actual inner ball's unit
plane response on the outer sphere, not an independently chosen load.

## Every shell moment is automatic

For any Dirichlet eigenfunction phi of -Delta at eigenvalue 1 in the actual
annulus and any entire incident variation f_inc, its physical inner total
response V=f_inc-P_A(f_inc|A) has zero inner trace. Green's identity with
phi, whose trace is zero on BOTH walls, gives

    integral_boundaryB conjugate(partial_nuB phi) M f_inc dS=0.

The inner boundary term contains V|A=0; both volume equations have the same
real frequency. This is a complex equality. No simple spectrum, missing
mode, or selected free Green load is used. It applies to the actual plane
variation. The real/imaginary seed modes alone already show why f0=f3=0,
but the identity above covers the full eigenspace without a spectral count.

## Nonetheless the complete real-wall plane equation fails at u=.08

Use the exact reflected scalar phase reduction and full shifted operator A(u)
from infinite_inverse.tex. The high rows n+3 form a two-sided infinite
inverse, in the stated analytic Hilbert completion as well as the proved
bounded coefficient class. For the two phase loads f and -i f, let the
COMPLETE high-row solutions be h^(1),h^(2). Their uncanceled rows 1,2 form
C(u), with columns (A h^(j)-r^(j))_(1,2).

The actual seed interval source, its complete recorded output, and the
analytic infinite-tail proof have been read. They give

    det C(.08) in (53365,53367).

Consequently C(.08)(cos chi,sin chi)^T cannot be zero for ANY chi. High-row
uniqueness leaves no extra high-tail homogeneous correction. Thus there is
no real inner velocity in that declared complete analytic class, together
with a real outer velocity, solving the unit plane first variation at this
seed WITHOUT incident controls. The missing rows are exactly the two
complete low compatibilities, despite all shell Green moments being zero.
Adding the two real Q controls solves those rows locally; dropping their
values would change the incident source.

As a transparent strict estimate in those fixed physical coefficient
coordinates, the recorded matrix entries at u=.08 have absolute values
bounded respectively by 241,263,873,731. Their squared sum is 1423740,
less than 1194^2=1425636. Hence ||C||_2<1194 and
sigma_min(C)>53365/1194>44. For unit phase vector the low compatibility
norm therefore exceeds 44. This elementary bound is only a conservative
consequence of the historical complete certificate; it is not a newly
computed scattering estimate or a changed-state inverse constant.

## Consequence for the current attempt

Shell moments and the redundant scalar flux must remain in the full physical
derivation, but their vanishing supplies no new core solvability. This exact
countertest uses the true plane forcing, real walls and the complete tail;
it does not rely on dimension counting or an abstract matrix model. Its
mathematics was already present in C095. A proposed new off-chart crossing
must provide further actual coupled information rather than rename this
automatic compatibility. Nothing here excludes the known compatible
interior parameter, its local full-tail section, or a nonlinear crossing
with changing geometry. CB and SC remain UNRESOLVED.

Reproduction: inspect infinite_inverse.tex definitions of A,r, shifted rows
and C; the full-tail and Hilbert proofs; seed_interval_original.py and
reproduction_001/CERT.json. No replay or new verifier call was made.
