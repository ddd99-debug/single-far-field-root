# Old-wall countertest to automatic smoothness of the single-component hull

This exact auxiliary model retains a genuine smooth old sound-soft obstacle, a connected exterior and a complete bounded GLOBAL complex-nonzero component. It changes the incident field, so it is not an original physical counterexample. It supplements PROOF.md Section5, whose periodic entire model has no old compact zero wall and infinitely many bounded cells.

Define

    j2(t)=(3/t^3-1/t) sin(t)-3 cos(t)/t^2.

Its removable value at zero follows from the sine/cosine Taylor series. Direct differentiation gives

    j2''(t)+2 j2'(t)/t+(1-6/t^2)j2(t)=0.

Let a<b be any two successive positive zeros of j2(k r), as a function of r. Such zeros exist: at t=n pi, j2(t)=-3(-1)^n/(n pi)^2 alternates sign. They are isolated and simple, since a zero with zero derivative at positive t would force the zero solution of the displayed regular second-order ODE. Thus there is a next zero after any chosen positive zero.

With r=|x| and coordinates (x1,x2,x3), put

    P(x)=x3(x1+i x2),
    u(x)=j2(k r) P(x)/r^2.

The polynomial P is harmonic and homogeneous of degree two. In polar coordinates the spherical factor P/r^2 has spherical Laplacian eigenvalue -6: substitute the homogeneous harmonic P=r^2 Y into the Euclidean polar Laplacian to verify this directly. The displayed radial ODE now gives (Delta+k^2)u=0. The Taylor series j2(t)=t^2/15+O(t^4) makes u an entire analytic Helmholtz field.

Take the smooth old obstacle D=B_a(0), which has connected exterior, and use incident field u itself. Since u is identically zero on the complete sphere r=a, the scattered field is exactly zero. Uniqueness of the outgoing homogeneous Dirichlet problem proves that this is the actual sound-soft solution for THIS altered incident field.

In the exterior let

    V={a<r<b, x3>0, x1^2+x2^2>0}.

Between the successive radial zeros the radial factor never vanishes. The complete other zeros are the plane x3=0 and the axis x1=x2=0. Hence V is a bounded GLOBAL nonzero component, homeomorphic to (a,b) times a punctured open upper hemisphere. Its angular factor has phase winding one around the axis and two independent real phases.

Its filled hull with the old obstacle is exactly

    H=closure(B_a) union {r<=b, x3>=0}.

Its complement is connected: every point can move out radially and then around a sufficiently large sphere. The outer hull boundary consists of the lower old hemisphere r=a, the upper new hemisphere r=b, and the equatorial annulus x3=0, a<=r<=b. It has right-angle edges at the two equatorial circles, and is not C1.

At the old equator the old normal derivative is

    h_D=k j2'(k a) P/a^2=0.

At the new outer edge r=b,x3=0, both factors j2(k r) and P vanish; therefore the entire gradient of u vanishes there. Thus this exact example locates both failures of the sufficient smooth-hull criterion in PROOF.md: an exposed critical old-wall derivative and an exposed critical free zero.

The smooth outer ball B_b is itself a zero-wall enlargement, so this model does NOT refute the existence of some alternate smooth conversion. Adding both upper and lower bounded components repairs the single-component corner in this example. It does refute automatic smoothness of the canonical hull of one bounded component, even with an old smooth sound-soft wall and exact global PDE compatibility.

Finally, the incident u is not a coefficient-one plane: it is zero on the entire equatorial plane and decays like 1/r with standing incoming/outgoing radial parts. Replacing it by the original plane would change the solution and is forbidden. The example also has infinitely many radial shells. Consequently neither it nor the periodic test proves failure of the complete original physical bridge, which includes the fixed incident plane, outgoing scattered part, zero-free far exterior and only finitely many bounded components.
