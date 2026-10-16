# Sound-soft ramification regularity does not keep the actual cycle compact

AUTHOR_RESEARCH. This is a failed-mechanism record, not a new review packet,
an actual equal-data counterexample, or an extension of any acceptance.
It tests the next proposed use of the sound-soft condition after journal024.
The original quartic, plane wave, actual density and activation are unchanged.

## 1. The precise proposed closing step

On the real sound-soft wall the physical exterior representation is

    u_D=p-S_+ gamma_D.

Unlike a moved ambient representation, this particular original surface
has no total-field value trace. One might hope that removing the double
layer removes the obstruction to transporting a compact source cycle.
The proposed step was:

    regularity of the lifted single-layer form at q=0
      => continuation by closed cycles in a fixed source collar.

The implication is false without additional global source-domain input.
The calculation below proves the regularity and gives an exact countertest
of the implication. It does not substitute a model density for gamma_D.

## 2. Exact local calculation with the same density

Suppose a holomorphic complex source surface and its ACTUAL density form
have already been paid on one chart. This is a premise of this calculation,
not a consequence of smoothness of D or of target chi(Y)>0. Write

    q_y(v)=xi,       gamma_D dS=a(xi,t) dxi wedge dt.

Here a includes the complete source Jacobian and the actual continued
density. On the ramified chart xi=zeta^2, the whole single-layer form is

    Phi_sigma(q_y(v)) gamma_D dS
       = exp(sigma i kappa zeta)/(2 pi)
                           a(zeta^2,t) dzeta wedge dt.       (R1)

It is holomorphic at zeta=0. Both signs have the same conclusion. This is
stronger local regularity than the second-kind principal part of a general
full Green form, but says nothing about a source chart beyond its paid
domain, transport through that domain's boundary, or closure of a lift.

In particular (R1) is not presently available on every original D patch:
the task only assumes a smooth wall. On the moved source pieces of005,
the actual value trace is generally nonzero and the FULL Green form must
still be used. It is invalid to replace that moved form by (R1).

## 3. Exact collar countertest, including the positive-frequency factor

This is a one-complex-source-variable test of the proposed topological
implication, not another physical reference geometry. Fix kappa>0, put

    r=pi/kappa,       z0=r^2,

and choose 0<epsilon<R with z0<R-epsilon. The source domain is the fixed
annulus A={R-epsilon<|v|<R+epsilon}; its original cycle is |v|=R with
positive orientation. The density form dv/v is holomorphic throughout A.
Multiplication by R/i makes it precisely the positive constant arclength
density on that real circle; the irrelevant constant changes none of the
following conclusions. Define q_z(v)=z-v and use, initially at real
z>R+epsilon, the root positive at v=0 in the disk |v|<R. Then

    I(z)=integral_(|v|=R) exp(i kappa sqrt(z-v))
                                  /(v sqrt(z-v)) dv
        =2 pi i exp(i kappa sqrt(z))/sqrt(z).              (R2)

The equality follows from the residue at v=0; the kernel is holomorphic
on the whole enclosed disk at the initial target. Its right-hand side
continues along the positive real target interval to z=z0 without meeting
the true target singularity z=0. At z0 it equals -2 pi i/r, which is nonzero.

On q=zeta^2 the pulled-back one-form is exactly

    omega_z=-2 exp(i kappa zeta)/(z-zeta^2) dzeta.          (R3)

It is regular at ramification zeta=0 whenever z!=0. Also q_v=-1 everywhere:
there is no source critical point to blame for the failure below.

At z=z0, the preimage of A under v=z0-zeta^2 is a connected unbranched
twofold cover of an annulus, hence itself an annulus. To check connectedness,
the loop v=R exp(i theta) makes z0-v wind once around zero and interchanges
the two roots. Thus its closed one-cycles have one integral homology
generator. A positively oriented generator in the zeta plane surrounds
both poles +r and -r of (R3); their residues are respectively

    exp(i kappa r)/r,       -exp(-i kappa r)/r.

Their sum is 2i sin(kappa r)/r=0. Consequently EVERY closed cycle supported
in this fixed lifted collar has zero integral of omega_z0, whereas the
continued original value in (R2) is nonzero. Finite sums of such cycles
do not repair the discrepancy. This is an exact positive-kappa test, not
a limiting kappa=0 argument or a numerical example.

For general z in the interior target disk, the collar periods instead
have the regular combination proportional to

    [exp(i kappa sqrt(z))-exp(-i kappa sqrt(z))]/sqrt(z).

The continued original value contains a single root contribution. This
is the same distinction between a regular two-root period and a chosen
original lift which the actual packet004 must retain. At entry and exit
the topology of the collar's root cover changes through its boundary.
Holomorphy at the ramification point does not transport the original
closed cycle past that change inside the fixed collar.

## 4. Consequence for the actual attempted argument

The countertest refutes the proposed inference in section1 even with an
analytic source form, a noncritical divisor coordinate, the complete
exponential factor and a regular ramified pullback. It does NOT refute
any inference using additional actual AS1 or quartic information, because
neither is a hypothesis of this model. It does NOT show physical
nonuniqueness or identify a true singularity of the C143 field.

For C143, (R1) therefore cannot turn005's local continuation into a compact
far-cycle theorem. One must determine what source domain and closed lifted
cycle the SAME actual trace form reaches after the collar transitions.
The source-domain obstruction is not removed by observing chi(Y)>0,
q_v!=0, or zero ramification residue. The two-root regular period of004
also cannot be substituted for an uncomputed original lift.

The actual AS1 condition and the full quartic zero germ remain the possible
extra input. Journal024 shows that their real-cut reformulation alone
reconstructs the compact relative field. No further nonautomatic constraint
on that field has been obtained in this test. No packet is frozen.

Reproduction: direct substitution v=z-zeta^2, the two displayed residues,
and the winding of z0-R exp(i theta). No floating computation, geometry
scan, external theorem import, helper, or author verification is used.
