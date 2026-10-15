# Exact radial phases and weighted meridian equation

Status: AUTHOR_RESEARCH; identities are not an exclusion theorem.

## Definitions

Remove only the constant nonzero phase exp(ik d dot c), setting V=exp(-ik d dot c)U. Put A=ka, t=kr, h_l=j_l+i y_l, and

    R_l(t,A)=j_l(t)y_l(A)-y_l(t)j_l(A),
    C_l(A)=(2l+1)i^(l+1)/h_l(A).

For real t,A>0, R_l is real. The exact full expansion is

    V(t,mu)=sum_(l>=0) C_l(A) R_l(t,A) P_l(mu).        (1)

Indeed j_l(t)-j_l(A)h_l(t)/h_l(A)=i R_l(t,A)/h_l(A). Nothing has been truncated. C059's derivative majorants apply to this identical series on every compact t>0 interval.

## Boundary normalization

The Wronskian j_l y_l'-j_l' y_l=1/t^2 gives

    R_l(A,A)=0,  partial_t R_l(A,A)=-1/A^2.

Thus

    partial_r V(a,mu)= -k/A^2 sum_l C_l(A)P_l(mu).

The entire angular phase correlation is in the fixed coefficients C_l. A real radial propagation does not make the full field constant-phase: the C_l are not generally collinear in C.

## Meridian equation, including the axis

Use cylindrical coordinates rho=|y-(y dot d)d|, z=y dot d. Away from rho=0,

    V_rhorho + rho^(-1)V_rho + V_zz + k^2 V=0,
    partial_rho(rho V_rho)+partial_z(rho V_z)+k^2 rho V=0.       (2)

The weight rho is essential. Cartesian smoothness on the axis means V is locally an analytic function of rho^2 and z; in particular V_rho(0,z)=0. Multiplying by sqrt(rho), w=sqrt(rho)V, changes (2) into

    w_rhorho+w_zz+[k^2+1/(4rho^2)]w=0,

not the unweighted two-dimensional Helmholtz equation. This transform is singular on the axis and cannot discard its endpoint conditions.

## Current and its exact limitation

Let f=Re V and g=Im V. The weighted current

    J=rho(f grad g-g grad f)

has zero two-dimensional divergence for rho>0. On a common zero wall J=0. The integrated current of V over every concentric sphere is also zero: angular orthogonality reduces it to the sum of Im(conj(C_l)C_l R_l partial_r R_l), each term zero. Local convergence justifies the integral and the sum. Hence the ordinary conserved flux supplies no nonzero obstruction to a second zero wall.

## Countertest to a geometry-only argument

For any k>0, W(x)=(1+i) sin(k|x|)/|x| solves Helmholtz away from zero and has full simultaneous real/imaginary zero spheres |x|=n pi/k. It is axisymmetric, has zero current and obeys the weighted meridian equation. This is not the stipulated plane-wave sphere field and is not a counterexample to T_sph. It refutes an inference from axisymmetry plus that PDE plus zero flux alone to exclusion of nested zero walls.

## First unproved line

No sign or nonvanishing conclusion for V, its meridian Jacobian, or any proposed pairing follows yet from the special C_l(A). Any successful continuation must use their exact correlations in a way absent from the countertest.
