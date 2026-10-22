# Exact adverse tests for the phase-lift route

Status: PROVED-IN-DRAFT by the written calculations below; not verifier accepted. These tests are parts of the same phase/current mechanism. Neither constructs a pair of sound-soft obstacles with equal far fields.

## Test A: a smooth simply connected Dirichlet chamber with a vortex

Fix any k>0. For t>0 put

    g(t)=sin(t)-t cos(t),     f(t)=g(t)/t^3,

and set f(0)=1/3. The power series of sine and cosine show that f is an even real analytic function at zero: its first terms are 1/3-t^2/30+t^4/840. Thus x -> f(k|x|) is real analytic in R^3.

There is a first positive zero T of g in (pi,3pi/2). Indeed, g'(t)=t sin(t), so g is strictly increasing on (0,pi), with g(0)=0 and g(pi)=pi. It is strictly decreasing on (pi,3pi/2), where its final value is -1. The intermediate value theorem and strict monotonicity give the unique zero in this interval, and there is no earlier positive zero. In particular f(t)>0 for 0<=t<T.

On the ball Omega={x:|x|<T/k}, define

    u(x)=(x_1+i x_2) f(k|x|).

Here x_1,x_2,x_3 are orthonormal Cartesian coordinates. The ball has smooth boundary and is simply connected. The field is real analytic on its closure and zero on its whole boundary. The Helmholtz equation follows directly, rather than by invoking a special-function table. For t>0,

    f'(t)=sin(t)/t^2 - 3g(t)/t^4,
    f''(t)=cos(t)/t^2 - 5sin(t)/t^3 + 12g(t)/t^5,
    f''(t)+(4/t)f'(t)=-f(t).

For any radial F(r), direct differentiation gives

    Delta(x_j F(r))=x_j(F''(r)+(4/r)F'(r)),    j=1,2.

Set F(r)=f(kr) to obtain (Delta+k^2)u=0 away from zero; analyticity gives the equation at zero as well.

The zero set inside Omega is exactly the segment of the x_3-axis. Its complement W is connected. For 0<rho<T/k, the loop

    gamma(t)=(rho cos(t),rho sin(t),0),    0<=t<=2pi,

satisfies u(gamma(t))=rho f(k rho) exp(i t). Therefore integral_gamma Im(du/u)=2pi. In particular u has no real phase lift on W, despite simple connectedness of Omega and smoothness of its entire boundary.

This refutes the shortcut 'a simply connected comparison chamber is enough for the cutoff proof to force constant phase.' Removing the nodal set changes the topology. It does not refute the actual phase-lift lemma, whose hypothesis is explicitly on W. This is an auxiliary Dirichlet eigenfield, not a coefficient-one scattering field.

## Test B: an outgoing coefficient-one field with a vortex and zero net flux

Keep the prescribed k>0 and arbitrary prescribed d in S^2. There is no normalization or rescaling of the incident field. Write

    r=|x|,     z=x.d,
    a=1/(2k),
    A=(-sqrt(3)+i)/(4k)=a exp(5 pi i/6),
    U(x)=exp(i k z)+A exp(i k r)/r,     x != 0,
    s(x)=A exp(i k r)/r,
    z_0=(3-pi)/(6k).

Both terms solve (Delta+k^2)U=0 away from zero. The scattered term is exactly outgoing:

    partial_r s-i k s=-A exp(i k r)/r^2,

so r(partial_r s-i k s) tends to zero. Its far-field coefficient is the constant A. The incident coefficient is exactly one.

### Complete zero set

If U=0, taking absolute values gives r=|A|=a. On this sphere the equation becomes

    exp(i k z)=-exp(i(5pi/6+1/2))
              =exp(i(1/2-pi/6)).

Thus kz=1/2-pi/6+2pi m for some integer m. Since |kz|<=1/2 on this sphere and 3<pi<4, only m=0 is possible. Hence the zero set is exactly

    C={x:|x|=a, x.d=z_0}.

It is a circle because -a<z_0<0. Let b=sqrt(a^2-z_0^2)>0 and choose a unit vector e perpendicular to d. One point of this circle is x_0=b e+z_0 d.

### A nonzero phase period

Use local coordinates (r,z) in the meridional plane through e and d near x_0, with x=sqrt(r^2-z^2)e+z d. This chart is smooth near (a,z_0) because a>|z_0|. Divide U by its constant value exp(i k z_0) of the incident factor at x_0. At the root its first-order part is

    L(delta r,delta z)=delta r/a+i k(delta z-delta r).

To check it, the radial derivative of the scattered term at the root is (i k-1/a)(-exp(i k z_0)), and the z derivative of the incident term is i k exp(i k z_0). In real and imaginary coordinates the derivative matrix is

    [ 1/a    0 ]
    [ -k     k ],

with determinant k/a>0.

For sufficiently small epsilon>0, take the closed curve defined in these coordinates by delta r=epsilon cos(t), delta z=epsilon sin(t), 0<=t<=2pi. The resulting spatial curve lies near x_0 and misses C. Taylor's formula gives the uniformly valid expression

    exp(-i k z_0)U = epsilon L(cos(t),sin(t)) + O(epsilon^2).

Because the real-linear map L is invertible, the minimum of |L(cos(t),sin(t))| on the compact parameter circle is a positive number c. Choose epsilon so the remainder is bounded by c epsilon/2. The straight homotopy removing that remainder never meets zero. The ellipse L(cos(t),sin(t)) has winding +1: continuously remove the lower-left entry -k while keeping the positive diagonal entries 1/a and k, then continuously change those diagonal entries to one. Every matrix in these homotopies is invertible with positive determinant. Thus the original U along the spatial loop also has winding +1 and phase period 2pi. A global real phase lift on the exterior nonzero set is impossible.

Here winding can be defined as the total continuous change of argument divided by 2pi. It is an integer for a closed curve and cannot change under a homotopy through nonzero curves, because it varies continuously while taking integer values. This justifies the homotopy argument without a numerical plot or finite sample.

### The total current has zero flux through every centered sphere

For a complex field V define its current by J_V=Im(conj(V) grad V). For any R>0 put t=kR and mu=hat(x).d on the sphere |x|=R. Let d omega denote area on the unit sphere. Direct integration gives

    integral_{S^2} exp(i t mu) d omega = 4pi sin(t)/t,
    integral_{S^2} mu exp(i t mu) d omega
        = -4pi i (t cos(t)-sin(t))/t^2.

These follow by integrating 2pi integral_{-1}^1 exp(i t mu) d mu and differentiating in t. The plane-wave current contributes zero net flux because integral_{S^2} mu d omega=0. The spherical scattered wave contributes 4pi k |A|^2. The sum of the two cross terms before taking the imaginary part is

    4pi [ A exp(i t)(i t-1) sin(t)/t
          +conj(A) exp(-i t)(t cos(t)-sin(t))/t ].

Write B=A exp(i t). Its imaginary part divided by 4pi is

    sin(t) Re(B)-cos(t) Im(B)=-Im(A).

Consequently

    integral_{|x|=R} J_U.n dS = 4pi (k|A|^2-Im(A)) = 0,

because |A|=1/(2k) and Im(A)=1/(4k)=k|A|^2. This proves the flux balance directly, without using an unexamined optical-theorem citation. The field is singular at the origin, but the asserted flux identity is on spheres of every positive radius where it is smooth.

Zero net flux is a necessary property of a classical sound-soft field: div J_U=0 in the exterior, and U=0 makes J_U=0 on the obstacle boundary. Integrating over the exterior truncated by a sphere yields zero outer flux. This necessity alone is therefore too weak to exclude phase vortices.

### Why this is not a counterexample to PROBLEM.md

The only zero set of U away from its singular origin is the one-dimensional circle C. It cannot contain any nonempty smooth embedded two-dimensional obstacle boundary. For example, a local parameterization of such a boundary has rank two, whereas a surface contained in the circle would have all tangent vectors in its one-dimensional tangent space. The field also has a pole at the origin. Thus this U is not the sound-soft scattering solution of any admissible obstacle, and supplies no pair with equal data.

It does refute the proposed intermediate inference

    coefficient-one plane wave + outgoing correction + zero total flux
        => absence of nonzero phase circulation.

The obstruction remaining in the original problem must use the entire Dirichlet boundary condition and the comparison geometry, beyond this flux balance. The example also realizes the amplitude threshold from the chamber argument: |s|=a/r, so any small meridional loop around C crosses into |s|>1.
