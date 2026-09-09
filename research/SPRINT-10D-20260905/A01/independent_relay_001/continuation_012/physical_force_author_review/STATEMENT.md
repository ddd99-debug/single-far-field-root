# Exact force-free physical satellites: reviewed statement and separate extension

Fix k>0, d in the real unit sphere, and the coefficient-one plane
p(x)=exp(ik d dot x). An admissible obstacle is a nonempty bounded open
set with one-sided C-infinity boundary and connected individual exterior;
multiple components are allowed. Its physical total field is the unique
solution U=p+u^s with whole zero Dirichlet trace and outgoing u^s.
Normalize the far field by u^s(r theta)=exp(ikr)f(theta)/r+O(r^-2).
With nu directed out of a component into the exterior, use

    T(U)=Re(grad U tensor grad conjugate(U))
                         -(|grad U|^2-k^2|U|^2)I/2,
    F_C=-integral_(boundary C)T(U)nu,
    Tau_C,o=-integral_(boundary C)(x-o) cross [T(U)nu].

All forces and torques use the exact total field of the whole obstacle.

## A. Scope of the reviewed native satellite theorem

For every such fixed k,d there is a fixed ball D=B_a(0), a>0, with the
following property. Beyond any prescribed distance there is a fixed
compact upstream interval [t_-,t_+] and constants epsilon_*,c_*,C_*>0
such that, for every 0<epsilon<epsilon_*, there is
t_epsilon in (t_-,t_+) for which

    D_epsilon=D union B_epsilon(-t_epsilon d)

has two separated analytic spherical boundaries and connected exterior,
and its exact physical field has

    F_satellite=0,            Tau_satellite,o=0 for every o,
    c_* epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2))
                                      <= C_* epsilon.

The endpoint configurations have strictly opposite longitudinal forces.
The order of choices is k,d; a; a fixed remote interval; epsilon;
t_epsilon. There is no uniform threshold over intervals tending to
infinity. This is the entire new native theorem audited here. The
separately mentioned whole-obstacle momentum identity is not a premise.

## B. Independently derived supporting mapping and wider longitudinal test

For any fixed admissible background D and any fixed compact C in its
exterior, adding a ball B_epsilon(c), c in C, gives the uniform exact
component-force expansion

    F_epsilon(c)=-4pi epsilon Re(conjugate(U_D(c))grad U_D(c))
                  +O(epsilon^2)
               =-2pi epsilon grad |U_D(c)|^2+O(epsilon^2).

The exact force is continuous in c. Constants can depend on D,k,C.
If U_D has no zeros on C, the complete far-field change has uniform
positive upper and lower L^2 bounds proportional to epsilon. Every added
sphere has exactly zero torque about its own center.

For every nonempty background D there exists a fixed compact exterior
radial interval C={r theta:r_+<=r<=r_-}, with theta != d, such that for
every sufficiently small epsilon the exact longitudinal force is
strictly negative at one endpoint and strictly positive at the other.
It has an exact longitudinal zero at some center in that interval, where
the full complex data still change by the stated two-sided bound.
Only in the centered-ball, rear-axis construction of A is this promoted
to a whole-vector zero by symmetry. This general-background extension
is an independent author result, not an enlargement of the native
statement being reviewed or a claimed native verification outcome.

## Excluded conclusions

Neither A nor B supplies an equal-data pair, a zero force on the complete
obstacle, zero force for every component simultaneously, or a zero
whole-vector force for every background. The signs are not asserted in
every exterior open set. The original fixed-plane inverse-obstacle
uniqueness or exact-pair problem remains unresolved by this packet.

The complete independent proof is PROOF.md; the source-bound full native
review is AUDIT.md. The complete retained M66 proof is supplied as
DEPENDENCY_M66_PROOF.md, with its exact source binding. No verdict is a
mathematical premise, and no native verifier was invoked by this author.
