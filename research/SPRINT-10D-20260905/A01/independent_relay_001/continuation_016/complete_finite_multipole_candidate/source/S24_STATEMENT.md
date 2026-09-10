# Finite single-center outgoing multipoles cannot support a closed sound-soft boundary

Status: AUTHOR_PROOF_CANDIDATE, not independently fresh verified. This excludes
one exact ansatz. It does not settle the original single-far-field uniqueness
problem, and does not exclude an infinite outgoing multipole expansion.

## Statement T

Fix k>0, d in S^2, an integer L>=0, and arbitrary complex constants a_lm. Let
Y_lm be any standard basis of spherical harmonics of degree l, and put, for
x in R^3 minus {0}, r=|x|,

    u(x) = exp(ik d.x)
           + sum_{l=0}^L sum_{m=-l}^l a_lm h_l^(1)(kr) Y_lm(x/r).

There is no nonempty compact C-infinity embedded two-dimensional manifold M
without boundary in R^3 minus {0} such that u|M=0. M need not be connected.

In particular, this u cannot be the total field of any nonempty bounded
sound-soft obstacle with C-infinity boundary and with the expansion center
strictly inside the obstacle. The conclusion applies to the original
admissible subclass with connected exterior without needing that condition,
or connectedness of the obstacle or its boundary, convexity, symmetry,
nesting, or a size restriction.

The same conclusion holds with any fixed center x0: after translation the
incident wave has the nonzero scalar factor exp(ik d.x0); dividing the whole
field by that factor restores exactly the coefficient-one incident wave and
only changes the arbitrary multipole coefficients.

## Dependencies and scope

The finite spherical-Hankel formula is DLMF 10.49.1 and 10.49.6. The spherical
harmonic convention is the restriction of homogeneous harmonic polynomials.
The argument otherwise proves its needed elementary algebraic lemmas below,
using polynomial factorization over R, the Euclidean algorithm over a rational
function field, analytic implicit/inverse function theorems, and the
one-variable holomorphic identity theorem. In particular no algebraic-curve
compactification theorem or assertion about a singular locus's dimension is
an unproved dependency.

PROOF.md gives the complete proof. ADVERSE_CHECKS.md records the singular-set,
complexification, constant-propagation, and topology attacks and the precise
limits of the result. SOURCES.md records the primary retrieval and the unused
initial compact-curve approach. No code experiment, native/model call, fresh
verifier, formalization, Git, or external publication was performed.
