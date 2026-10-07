# Exact transfer-commutator test for a possible closed nodal surface

Status: AUTHOR_DERIVATION_NOT_FRESH_VERIFIED. This is a complete algebraic
diagnostic, followed by an explicitly unproved physical application. It is
not an original equal-data obstacle pair.

## Exact operator identity

On the unit sphere use Cartesian coordinates x,y,z and Y=x+i y. Let T be
a real rotation-invariant multiplier: on degree-l spherical harmonics it
acts by the real number a_l. Initially take finite harmonic sums. For a
real degree-l harmonic h_l, l>=1,

 Im(conjugate(Y) T(Y h_l))
   = [(a_(l-1)-a_(l+1))/(2l+1)] partial_phi h_l.             (1)

For l=0 the left side is zero. If the a_l have at most polynomial growth,
the identity extends by smooth harmonic expansion to every smooth real h.
In particular the output has zero azimuthal mean at every polar angle.

Proof: let H_l be the homogeneous harmonic polynomial with restriction h_l.
Since Delta(x_j H_l)=2 partial_j H_l and
Delta(|x|^2 partial_j H_l)=(4l+2) partial_j H_l, the polynomial

 x_j H_l - |x|^2 partial_j H_l/(2l+1)

is homogeneous harmonic of degree l+1. Its other summand has harmonic
restriction of degree l-1. Thus, on the unit sphere,

 T(x_j h_l)=a_(l+1)x_j h_l
               +(a_(l-1)-a_(l+1)) partial_j H_l/(2l+1).

Insert this for j=x,y into xT(yh_l)-yT(xh_l). The degree-l+1 terms
cancel, leaving the multiple of x partial_y H_l-y partial_x H_l, which
is partial_phi h_l. Realness of T identifies this expression with the
imaginary part in (1). This proves the assertion.

On a complex azimuthal mode with index m, the complexified multiplier is
i m(a_(l-1)-a_(l+1))/(2l+1). The real kernel therefore contains all
axisymmetric functions and also any degrees where the difference vanishes.
This shows an infinite compatibility obstruction to arbitrary phase-trace
correction by a single real shape function.

## A precise Helmholtz transfer specialization

For 0<r_1<r_2 with k^2 not a Dirichlet eigenvalue of B_(r_2), the regular
interior Helmholtz Poisson transfer from radius r_2 to radius r_1 has

 a_l=j_l(k r_1)/j_l(k r_2).

All these numbers are real. Fixed-argument large-degree Bessel asymptotics
give a_l=(r_1/r_2)^l[1+O(1/l)]. Therefore, writing rho=r_1/r_2,

 (a_(l-1)-a_(l+1))/(2l+1)
    = rho^(l-1)(1-rho^2)/(2l) [1+O(1/l)]

for large l. It is eventually nonzero but exponentially small. An arbitrary
smooth target trace need not admit a smooth inverse shape correction. No
unbounded inverse or nonlinear implicit-function theorem is invoked here.

## Direct original-counterexample test and its missing steps

The one-obstacle cavity-vortex construction being developed separately
suggests using a higher radial l=1 cavity resonance, whose limiting standing
mode j_1(kr)Y has an additional interior nodal sphere. A *closed* zero surface
inside the true connected exterior, bounding an admissible region that can
be added without disconnecting the exterior, would produce an actual second
obstacle by restriction of the same total field. This is an unproved target.

A spherical zero surface whose entire closed ball is contained in the
exterior cannot itself work: the restriction to that ball is a Dirichlet eigenfunction, a finite
spherical-mode entire solution. Its entire continuation would coincide with
the physical U on the connected exterior by unique continuation; such a
finite regular spherical-mode solution decays like 1/r and cannot equal the
coefficient-one plane plus an outgoing O(1/r) field. A non-spherical surface
with an appropriate at-least-two-dimensional eigenspace is therefore required.

For a real normal shape correction, zero-boundary linearization produces
data proportional to Y times a real function in the circular l=1 model.
Equation (1) is the exact imaginary-trace obstruction for this simplified
transfer step. It exposes the axisymmetric compatibility conditions rather
than assuming a two-boundary implicit-function theorem is invertible.

At an exactly resonant outer radius the displayed nonresonant transfer is
undefined in its resonant degree. Any application there must first impose
the Fredholm compatibility conditions and construct a reduced transfer;
this note does not silently assign values to the missing multiplier. It
also does not justify a linearization of the singular zero-window physical
problem, control the nonlinear remainder, solve the compatibility equations,
preserve a closed nodal surface, or supply the second admissible obstacle.
Those are actual remaining mathematical tasks, not established hypotheses.
