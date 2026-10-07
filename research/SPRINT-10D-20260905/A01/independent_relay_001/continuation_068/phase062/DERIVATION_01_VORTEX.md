# Regular-zero test of the complete stationary Hessian

AUTHOR_RESEARCH pending fresh review. All fields, Q, E and the residual are the actual self-consistent shell data fixed in NEXT_ACTION. Let g=partial_nuC U, z=Q partial_nuB U!=0, and q=partial_nuC v_z. Stationarity on an open C patch gives Re(gq)=0. Suppose x0 is a regular zero: the differential of (Re g,Im g) on the two-dimensional surface is invertible at x0.

Use (x,y)=(Re g,Im g) as smooth coordinates, so g=x+i y exactly. Write q=q1+i q2. Stationarity is x q1-y q2=0. At x=0, q2(0,y)=0 for y!=0, hence everywhere by continuity. The explicit smooth division

    q2(x,y)=x b(x,y),
    b(x,y)=integral_0^1 partial_x q2(tx,y)dt

then gives q1=y b, first for x!=0 and then everywhere. Consequently q=i b conjugate(g) with b REAL SMOOTH ACROSS the zero. In particular q(x0)=0. No division by g was performed.

Assume for contradiction that the whole objective Hessian is nonnegative for every real smooth control in some neighborhood of x0. The already proved exact E symbol/descent test, applied only at nonzero-g points of the punctured coordinate disk, forces db=lambda dtheta, lambda>=0, where theta=arg(x+i y). Since dtheta applied to the radial vector is zero, b is constant on every radial segment. Continuity at the origin makes all these constants equal to b(0,0). Thus b is constant throughout the disk.

Now v_z-i b(0,0) conjugate(U) has zero value and normal derivative on an open C patch. LOCAL zero extension and unique continuation in the actual connected exterior give v_z=i b(0,0) conjugate(U) there globally. For b(0,0)!=0 this contradicts v_z=O(1/r) and U=unit plane+O(1/r); for b(0,0)=0 it gives v_z=0 and hence z=0. Both contradict z!=0.

Therefore every neighborhood of a regular zero contains a real smooth rho with J''(rho,rho)<0. This is the COMPLETE objective Hessian, including ||QJ1(rho)||^2. At stationarity a fixed such rho gives actual descent for both sufficiently small nonzero signs of the deformation parameter, with all old components and original incoming/radiation conditions retained.

This changes the earlier missing g=0 chart: a regular boundary vortex is incompatible with full stationary semistability. It does NOT prove that any actual g must have a regular zero, or that every zero is regular. Nor does it establish a stationary seed, a local minimum, or exact zero attainment.

## Hostile degenerate-zero check

In an auxiliary flat boundary chart put

    R0=x^2+y^2, P=x^2+i y^2,
    g=R0 P,
    q=i (y^2-x^2) conjugate(P).

Both are exact smooth polynomial data, g has an isolated but degenerate zero, and Re(gq)=0. Away from the origin

    q=i b conjugate(g), b=(y^2-x^2)/(x^2+y^2).

This b has no continuous extension at the origin. On each quadrant theta=arg(P), with t=tan(theta)=y^2/x^2, gives b=(t-1)/(t+1), so db/dtheta=2 sec(theta)^2/(tan(theta)+1)^2>0. Thus the old monotone principal-symbol condition can hold without the new regular-zero conclusion. This is a precise failure of the smooth-division step at a degenerate zero.

These are not actual outgoing physical fields. If homogeneous local PDE data are desired, for either degree-four polynomial f define

    W_f(x,y,t)=sum_(j=0)^2 (Delta_xy^j f)/j! * partial_lambda^j[sin(t sqrt(lambda))/sqrt(lambda)]_(lambda=k^2).

Since Delta_xy^3 f=0, differentiation of the scalar ODE shows (Delta+k^2)W_f=0 exactly, W_f|t=0=0 and partial_t W_f|t=0=f. This makes the countertest an exact local homogeneous model, without providing the required B data, unit incident plane or outgoing adjoint. It refutes only extension of the smooth-division proof to all degenerate zeros.
