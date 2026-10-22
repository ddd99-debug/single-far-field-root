# Minimal local tests of the transport mechanism

Status: unverified supporting proof checks; not physical counterexamples.
These tests do not open a target-counterexample or fixed-family route.

## 1. Closed loops alone have infinitely many admissible germs

Fix k>0, a radius R>0, and b=k/2. In cylindrical coordinates
(r,theta,z), consider only an annular neighborhood of the circle
C={r=R,z=0}. For every integer l>=0, let f_l be the analytic solution near
R of the ordinary differential equation

    f_l''+(1/r)f_l'+(k^2-b^2-l^2/r^2)f_l=0,
    f_l(R)=0, f_l'(R)=1.

This is an ordinary point of the equation, so the two initial values specify
a convergent analytic local solution. Equivalently it can be given by the
standard J_l,Y_l Wronskian combination at sqrt(k^2-b^2)R.
The functions

    u_l(r,theta,z)=f_l(r) sin(bz) exp(i l theta)

are single-valued analytic Helmholtz solutions on one common annular
neighborhood after restricting each germ as needed. Direct substitution in
Delta=partial_rr+r^-1 partial_r+r^-2 partial_thetatheta+partial_zz verifies
(Delta+k^2)u_l=0. They vanish on both the cylinder r=R and the plane z=0,
which cross orthogonally along the whole closed circle. Their leading
normal terms are b(r-R)z exp(i l theta). Their restrictions, and therefore
their full Cauchy germs, are linearly independent for different l, by
Fourier independence along the circle.

The normals e_r and e_z have tau=0; both graph cubic coefficients are zero.
For l>0, the leading amplitude has nonconstant phase around C. This
confirms that nonzero twist is essential to the constant-phase assertion
and that a closed loop and two zero sheets do not give a finite-dimensional
space of all local Helmholtz germs. These fields are not asserted to be
sound-soft plane-wave responses on any complete obstacle exterior.

## 2. Nonzero twist alone still permits all even normal orders locally

Fix a real constant tau_0!=0 and a straight axis gamma(s)=(0,0,s), with
normal frame rotating by tau_0 s. In its tube coordinates, the two surfaces
x=0 and y=0 are orthogonal helicoid patches. The frame twist is tau_0,
kappa_1=kappa_2=0, and all four graph coefficients in the candidate vanish.
For each even integer m>=2, define

    R_m(r)=r^m sum_(j>=0) c_j r^(2j),
    c_0=1,
    c_j=-(k^2-m^2 tau_0^2)c_(j-1)/(4j(m+j)).

The series converges for every finite r, as its ratio has a quadratic
denominator in j. Then R_m(r)sin(m phi), expressed in the rotating frame,
solves the full Helmholtz equation: the radial equation is

    R_m''+r^-1 R_m'+(k^2-m^2 tau_0^2-m^2/r^2)R_m=0.

It vanishes on the two helicoid patches, has leading term Im(x+iy)^m, and
its constant amplitude satisfies 2 tau_0 a'=0. The complex sum of two
different even-order solutions is allowed by the local PDE. This is a check
of the local transport equation and a refutation of the stronger inference
that constant leading phase makes the entire field a fixed-phase real field.
The axis is not a closed curve; no closed-loop counterexample is claimed.

## 3. Fixed Sobolev Cauchy norms do not make continuation bounded

In the half-space x>0, for integers N>k put lambda_N=sqrt(N^2-k^2) and

    v_N(x,y,z)=exp(-Na/2) sinh(lambda_N x) exp(iNy)/lambda_N,

where a>0 is a fixed continuation distance. These are Helmholtz solutions
zero on x=0; the normal datum there is exp(-Na/2)exp(iNy).
Every fixed-order Sobolev norm on a bounded wall patch tends to zero,
because its polynomial frequency factor is dominated by exp(-Na/2).
On a fixed interior box at positive x near a, the field instead grows
exponentially. This is a local check that unique Cauchy continuation is a
partial, unstable operation; it does not supply a bounded map on arbitrary
wall Sobolev data. No claim about physical radiation is made.

## Consequence for the proof plan

The candidate uses only a derived one-dimensional leading-coefficient
equation, for every possible leading order. It neither assumes a finite
space of full germs nor reconstructs a field from arbitrary initial data.
The general full Cauchy relation on restrictions of a pre-existing global
solution is tautological until an independently testable restriction is
derived. The geometric transport conditions are proposed as such a
restriction, with their narrower scope explicitly retained.
