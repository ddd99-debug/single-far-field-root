# The all-positive-radius outgoing class is a research restriction

Root derivation, 2026-09-08. This is a scope countertest for the proposed
log-radius function space, not a sound-soft counterexample. No native
verdict is asserted by this source file.

In the proposed space, outgoing coefficients gamma_lm satisfy

    sup_(l,m) T^l |gamma_lm| (2l-1)!! < infinity
    for every T>0.

The complete finite-Hankel estimate in the companion proof implies
normal convergence on C* times Q. On real points this supplies a
smooth Helmholtz field at every x in R^3 except the origin. Thus this
space imposes a continuation property inside the smaller base ball,
in addition to all actual exterior radiation and boundary conditions.
The original problem does not impose this continuation property.

Here is an explicit outgoing trial direction allowed by the original
exterior PDE but excluded by this space. Fix a nonzero real vector y
with |y|<a/2, and at k=1 define

    s_y(x)=exp(i|x-y|)/|x-y|,  x != y.

The radial differentiation identity about y gives
(Delta+1)s_y=0 off y. Writing x=r theta gives

    |r theta-y|=r-theta.y+O(1/r),
    s_y(r theta)=exp(ir)/r * [exp(-i theta.y)+O(1/r)],

uniformly in real theta with the differentiated expansion. In
particular (partial_r-i)s_y=O(r^-2), so it is genuinely outgoing.
It is smooth on whole real collars of both spheres r=a and r=b,
and on the complete exterior of any sufficiently small radial
perturbation of either ball. The singularity stays inside both
obstacles. Scaling s_y by any fixed nonzero small constant preserves
these properties and makes it arbitrarily small in each prescribed
finite collection of physical exterior norms.

Suppose its exterior restriction agreed with a series in the above
supergeometric outgoing class. Let S denote the smooth extension of
that series to R^3\{0}. On the connected open set

    Omega=R^3\{0,y},

both S and s_y solve the constant-coefficient Helmholtz equation and
agree on a nonempty exterior open set. Local analyticity and unique
continuation imply equality on Omega. But S is smooth in a full
neighborhood of y because y!=0, whereas for x approaching y through
real points

    |s_y(x)|=1/|x-y| -> infinity.

This is a contradiction. Thus no such coefficient sequence can
represent this exterior field.

The countertest uses a trial scattered-field direction; it does not
claim that p+s_y vanishes on either entire boundary, nor that s_y is
the scattering solution of either base ball for the original plane.
It proves precisely that the trial outgoing class used in the
all-growth global angular formulation is a proper subclass of the
outgoing fields permitted on the relevant physical exteriors.

A convergent construction in this subclass would still be useful and
could produce actual physical solutions. A failure in this subclass,
or in an open product formulation using it, cannot establish
nonexistence in the original exterior class. Allowing internal
singularities away from the origin would require a different domain
for complex radial composition and a fresh global-entire incident
compatibility argument; those are not supplied by the present test.
