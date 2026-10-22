# Exact complementary first-order shape/incidence results

This is one complete scoped verification object. It is NOT a uniqueness
theorem for the original single-plane problem and NOT a nonlinear physical
counterexample. All fields below solve the homogeneous Helmholtz equation;
physical scattered parts are outgoing and total fields vanish on the
entire boundary. Real deformations define actual smooth bounded balls
with connected exteriors for sufficiently small parameters.

First use dimensionless k=1. Write j_l,y_l for the real spherical Bessel
and Neumann functions and h_l=j_l+i y_l for the outgoing spherical Hankel
function. Far fields use V(r theta)=exp(ir)V_infinity(theta)/r+O(r^-2).

## R. Constant-phase obstruction with the full spectrum

Let a>0 and n a positive integer, b=a+n*pi. For the incident field
v0(x)=j0(|x|), the total field for either spherical obstacle is the same
field U0(r)=exp(-ia)sin(r-a)/r on the common exterior. Consider any
differentiable real smooth normal deformations of the two spheres and a
common incident path with derivative exp(ix dot d)-j0(r), d in S2.
Their full scattered far fields cannot have equal first derivatives.
Equivalently, no outgoing V smooth up to r=a and real smooth velocities
f_a,f_b satisfy

    exp(ix dot d)-j0(r)+V = -f_R partial_r U0(R) on r=R,
    R=a,b.

More generally the same obstruction holds for any physical two-sphere
base with common total field U0(r,theta)=gamma F_L(r)Y(theta), where
|gamma|=1, Y is a nonzero real spherical harmonic of degree L, F_L is a
nonzero real radial Helmholtz solution, F_L(a)=F_L(b)=0 and both radial
derivatives are nonzero. Assume its entire incident field v0 contains
only degree L, with outgoing physical scattered field and the complete
zero Dirichlet traces at both spheres. For incident derivative
exp(ix dot d)-v0, equality of full far-field derivatives under real smooth
normal deformations is again impossible. This includes the unscattered
incident j_L(r)Y at two distinct positive j_L zeros.

The proof permits the finite annular resonance set. At every other
degree the required far field equals

    2*pi*i [delta_d-gamma^2 delta_{-d}]

modulo finitely many spherical harmonics. Its two nonzero Dirac
singularities contradict the smooth far field of a physical outgoing
solution. No imaginary part of an outgoing field is presumed outgoing.

## C. A genuinely complex base admits the full plane direction

Let a,b be the unique roots of sin r-r cos r in (4493/1000,4494/1000)
and (7725/1000,7726/1000), respectively. Put

    Psi(theta)=theta_x+i theta_y,
    U0(x)=j1(|x|)Psi(x/|x|),
    v_epsilon=(1-epsilon)U0+epsilon exp(ix_z).

The value at x=0 is its entire extension; U0 is the Herglotz wave with
density (omega_x+i omega_y)/(4*pi*i). Both base spheres have zero
scattered field. There exist globally real analytic real-valued
functions f_a,f_b on S2, each zero at both poles, such that for

    D_epsilon={r theta:0<=r<a+epsilon f_a(theta)},
    H_epsilon={r theta:0<=r<b+epsilon f_b(theta)},

the two physical scattered far fields for the same v_epsilon have
identical derivatives at epsilon=0. Their difference is o(epsilon)
in each C^m(S2), for every fixed nonnegative integer m. The domains
are smooth, bounded, strictly nested, and have connected exteriors
for all sufficiently small real epsilon.

This assertion includes the full infinite angular spectrum, a convergent
genuine outgoing common derivative, real smooth division at the polar
zeros of the base normal derivative, and all low-degree boundary
equations. The computer-assisted proof uses the exact finite Arb/Acb
certificate supplied in full, together with the written all-order
Hankel bounds and infinite Neumann inverse. A finite truncation alone
is not its proof.

## S. Exact local real standing-wave control

For v_epsilon=(1-epsilon)j0(r)+epsilon cos(x dot d), there are real
analytic radial graphs near the two radii pi and 2*pi on which this
entire real field is exactly zero. For sufficiently small real epsilon
they bound smooth strictly nested star-shaped balls with connected
exteriors. For both balls the physical scattered field is identically
zero, so their complete far fields agree exactly along this small-
epsilon family. This incidence is a real standing-wave interpolation,
not the prescribed single complex plane.

## Scaling and limits

For any fixed physical k>0 and d in S2, rotate and scale x to give the
same conclusions with all radii and normal velocities divided by k.
In R the Dirac prefactor becomes 2*pi*i/k. In C the endpoint plane
at epsilon=1 has exactly coefficient one and direction d, but reaching
that endpoint is NOT proved. C asserts no exact equality for nonzero
epsilon, and S asserts no continuation to epsilon=1. No nonlinear
same-data pair for the original single-plane problem is constructed.

The complete author manuscripts are preserved unchanged; a separate
pre-submission addendum spells out the passage from fixed-domain H1
shape differentiability to all C^m far-field norms. All those complete
files and the exact certificate are part of the submitted proof.
