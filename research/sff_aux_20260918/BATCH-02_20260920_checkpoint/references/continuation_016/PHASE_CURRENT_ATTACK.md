# A tested phase-current route and its precise failure

ROOT EXPLORATION ONLY. No new native verification or original uniqueness conclusion is claimed. Written while M104/M105 run; this note does not change their inputs.

A possible global approach is to use the conserved current of a complex Helmholtz field, J=Im(conj(U) grad U). Where U=g exp(i theta) with real g, J=g^2 grad theta and div J=0. On a Dirichlet wall the current vanishes. One might try to integrate div(theta J) over a bounded mismatch region and conclude that the phase is constant, then contradict the prescribed incoming plane wave. The missing premise is a globally defined sufficiently regular real phase theta on that region, including its zero set. Local phases do not justify that integration.

The exact auxiliary shell seed already supplies an adverse test. In dimensionless coordinates, let a<b be consecutive positive zeros of j1 and put

    Q={a<r<b}, U=j1(r)(x+i y)/r, r=sqrt(x^2+y^2+z^2).

This is a smooth Helmholtz solution on the shell, zero on both entire spheres. Direct differentiation, with f(r)=j1(r)/r real, gives

    J=f(r)^2(-y,x,0), div J=0.

The derivative of f^2 is radial and orthogonal to (-y,x,0), which proves the last equality. J vanishes at both walls and also on the axis, but it is not identically zero. Away from the axis and the walls the phase is the azimuthal angle, up to a constant sign phase for j1. For a circle at a fixed radius r in (a,b), lying in the equatorial plane,

    integral_circle grad theta dot dl=2 pi.

Therefore no single-valued real phase lift exists on the nonzero set of U. A branch cut has a nonzero jump and cannot be omitted in the proposed integration by parts. In spherical coordinates rho=sin(theta_polar), the formal phase-energy density is

    |U|^2 |grad arg U|^2=j1(r)^2/r^2.

It has the finite, strictly positive integral

    integral_Q |U|^2 |grad arg U|^2 dx
                                  =4 pi integral_a^b j1(r)^2 dr>0.

This checks the failure directly: smoothness of U and zero flux on the complete walls do not force vanishing phase energy. The test does not use a limiting numerical residual.

The seed is not a physical counterexample for the target plane wave. Its incident part is a spherical standing wave, and it does not have the required coefficient-one plane-wave incoming data. The test only rules out a proposed inference based on the local Helmholtz equation, two Dirichlet walls and current conservation alone. A successful global current argument would still need a new consequence of the exact plane-wave/outgoing condition that controls these phase periods. Neither the finite-multipole theorem nor the auxiliary affine-branch obstruction currently provides that consequence.

## An exact check of the surviving scalar first-order freedom

There is also a direct check that the scalar freedom in the M105 candidate is real mathematical freedom, not an artefact of taking derivatives. Keep the auxiliary incident field U0=j1(r)chi fixed. For a real parameter q near zero set

    c(q)=-q/(q+i)=(-q^2+i q)/(1+q^2),
    U_q=[j1(r)+c(q)h1(r)]chi
                  =i/(q+i)[j1(r)-q y1(r)]chi.

At q=0 both a and b are simple zeros of the real radial factor. The real implicit-function theorem therefore gives smooth distinct positive radii a(q),b(q), with a(0)=a and b(0)=b, on which U_q vanishes identically. Its scattered part relative to the fixed U0 is c(q)h1(r)chi, exactly outgoing. The two balls thus have the same scattered field for this auxiliary spherical incident wave. They are not a pair for the required plane-wave incident field.

The complete parameter derivatives, taken at q=0, are

    partial_q U_q=i h1(r)chi,
    partial_q^2 U_q=-2h1(r)chi,
    partial_q r(q)=y1(r)/j1'(r), r=a,b.

Replacing q by eta epsilon gives precisely G_eta=i eta h1 chi as the first homogeneous derivative. The imaginary scalar trace of its second derivative is -2eta^2 y1(r)rho at BOTH walls. This directly corroborates the degree-one term in the independently derived source-change formula. It creates no degree l>=2 term, but it does require the finite real outgoing coefficient -2eta^2. Thus removing that low coefficient or treating the one-dimensional kernel as fictitious would be wrong. This exact check does not supply the all-m classification or the selected plane-forcing QTAIL failure, both of which remain the subjects of the running independent audits.
