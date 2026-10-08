# C002 — why exact straight two-cut resonance cannot be physically fed

AUTHOR_RESEARCH; CHECKPOINT, not a terminal CB result. This strengthens the
rejection diagnostic C001. It has not received a nonauthor review or service
verification. No worldwide or repository novelty is asserted.

## Physical hypotheses

D is any nonempty bounded smooth sound-soft material with connected own
exterior G. Its actual whole field is U=p+s, p=exp(ik d.x), coefficient one,
and only s is outgoing. Handles, non-star geometry and all spectral
multiplicities are allowed. The far field convention is
s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2).

## Local constant-coefficient relation test

Suppose a constant-coefficient differential operator P(partial), of finite
order, annihilates U on a nonempty open subset of G. Suppose its symbol
theta -> P(ik theta) is not identically zero on S^2. Then no such actual U
exists.

Proof. V=P(partial)U solves Helmholtz in ALL G because the operator commutes
with Delta+k^2. It is analytic there and zero on an open set, so V=0 in the
connected G. Derivatives of an outgoing solution are outgoing and have far
field P(ik theta)F(theta). This can be checked directly from the exact
layer representation outside a sphere: differentiation of the kernel gives
ik theta at leading order, with a uniform next-order remainder. Therefore

    0=P(ik d)p + P(partial)s.

The second term is O(r^-1), whereas |p|=1, forcing P(ik d)=0. It follows
that P(partial)s=0 and hence P(ik theta)F(theta)=0 on the entire sphere.
The symbol's restriction is real analytic and not identically zero. Its
nonzero set is dense, so continuity gives F=0 everywhere. The complete
spherical-harmonic expansion of the outgoing s then vanishes, and analytic
continuation in G gives s=0. Thus U=p, whose nonzero boundary trace cannot
satisfy sound-softness on a nonempty boundary. Contradiction.

This argument does not claim that every differential relation is forbidden:
the Helmholtz operator itself has identically zero characteristic symbol.
It also does not cover variable-coefficient operators merely by replacing
P with a formal local expression; commutation and global domain are essential.

## Application to the complete straight collar in C001

In C001 let I be the complete finite resonant set, including multiplicities,
and let its distinct positive beta values be beta_1,...,beta_m. If I is
empty, U vanishes in an open collar and unique continuation already contradicts
the incident plane. Otherwise set

    P(partial)= product_{a=1}^m (partial_z^2+beta_a^2).

The COMPLETE spectral solution, not a truncation, proves P(partial)U=0 in
the collar. Its sphere symbol product(beta_a^2-k^2 theta_z^2) is not
identically zero. The preceding argument excludes the collar configuration.
Accordingly no actual original-plane field of any bounded nonempty sound-soft
obstacle has two complete zero cross sections inside an exact straight
constant-section sound-soft channel. Degenerate transverse or longitudinal
resonances do not repair it.

This result excludes the exact cell mechanism tested in C001; it does NOT
exclude curved/nonuniform channels or general nested/nonnested CB pairs.
The original possible same-data pair has not been assumed in this lemma.
It is a one-physical-field necessary test, so no field enters opponent solid.

## Round bends: an additional check, not the next main mechanism

For a ring-sector collar away from the axis, separate the angular coordinate
phi with fixed (r,z) section Omega and Dirichlet side walls. The equation is

    partial_phi^2 U = A U,
    A=-r partial_r(r partial_r)-r^2 partial_z^2-k^2 r^2.

A is self-adjoint on L^2(Omega,dr dz/r), with compact resolvent and spectrum
bounded below. Two complete zero meridional cuts select only finitely many
negative eigenvalues -beta_a^2 with beta_a L in pi*N; eigenvalue zero and
positive eigenvalues cannot contribute. Hence

    product_a (L_z^2+beta_a^2) U=0,  L_z=-y partial_x+x partial_y.

This operator commutes with Helmholtz and extends to all G. Its application
to outgoing s stays O(r^-1), since L_z is an angular derivative. If d is
parallel to the rotation axis, its action on p is the nonzero constant
product(beta_a^2)p. Otherwise its highest-degree action on p is a nonzero
polynomial in x,y times p and cannot be O(r^-1). Lower-degree terms cannot
cancel that leading polynomial. Both cases contradict the equation at infinity.
An empty resonant set again forces U=0. Thus this equally exact circular
bend does not evade the original-plane obstruction.

The polynomial in L_z used here has nonzero constant term. General rotational
relations such as L_z U=0 ARE compatible with an axially incident symmetric
obstacle, so the argument must not be broadened to arbitrary Killing-field
relations.

## Dependencies and reproducibility

Ingredients are the explicit separated ODE, the bounded-domain Dirichlet
spectral resolution, analyticity of constant-coefficient Helmholtz solutions,
outgoing kernel asymptotics and all-mode Rellich continuation. The relevant
proofs of the differential implication and all mode eliminations are included
above. No historical verdict is used. No numerical or symbolic computation
was necessary. First open construction arrow: generate a curved/nonuniform
actual full Cauchy feed and smooth zero-wall geometry jointly, without this
finite invariant spectral subspace or free modal sources.
