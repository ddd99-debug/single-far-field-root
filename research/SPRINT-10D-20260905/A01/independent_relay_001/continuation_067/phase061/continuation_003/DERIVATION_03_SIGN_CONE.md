# Downstream physical objective test, after req1 dispatch

AUTHOR_RESEARCH at creation. This is within mechanism P. It is not covered by the already submitted req1 and is not yet independently accepted.

## Actual objective and real controls

Keep the complete physical setup of S(A-D). Fix a finite-dimensional complex smooth normal space N on B and its orthogonal projection Q. In the shell construction N=N(E), with the entire fixed inner A retained. Define

    F(C)=Q partial_nuB U_(B union C),
    J(C)=1/2 ||F(C)||_L2(B)^2.

This uses the ACTUAL same-unit-plane solution on every perturbed obstacle. It is a complete boundary norm, not sampled data. Suppose the base geometry is stationary for every real smooth shape supported in Xi and F!=0. Put z=F, v_z|B=conjugate(z), v_z|C=0, v_z outgoing, q=partial_nuC v_z. Then the exact first adjoint gives Re(gq)=0 on Xi, g=partial_nuC U. On a small nonzero-g patch, write g=R exp(i theta), q=i b conjugate(g), with real smooth b.

For each actual straight normal graph t rho,

    J''(0)=||Q J1(rho)||^2 + <z,J2(rho)>_R.       (1)

Every background interaction and normal layer is retained in these exact response operators. No moving B term arises because B is fixed. The curvature term in the second derivative disappears only by the exact stationarity condition Re(gq)=0.

## Full symmetric operator and sign

Write the full CC DtN as Lambda=Rop+i Iop, where Rop and Iop have real kernels and are bilinearly symmetric. Rop is order1 with principal symbol -|xi|; Iop is smoothing, not zero. Write g=u+i v (here v is a real boundary function, distinct from the field v_z). Multiplication by f is M_f. The real quadratic form H_z(rho)=<z,J2(rho)> has symmetric operator

    A = M_v [M_b,Rop] M_u - M_u [M_b,Rop] M_v
        - (M_(bu) Iop M_u + M_u Iop M_(bu)
           +M_(bv) Iop M_v + M_v Iop M_(bv)).      (2)

Indeed expansion of 2 Re integral rho q Lambda(g rho) gives 2 integral rho b(v Rop(u rho)-u Rop(v rho)) minus 2 integral rho b(u Iop(u rho)+v Iop(v rho)); symmetrization gives (2) exactly. Thus no diagonal multiplier or radiation term was discarded.

Let T=[M_b,Rop]. The order0 principal symbol is -i db dot xihat. The first line of (2) is M_v[T,M_u]-M_u[T,M_v], so it is order-1; ALL order0 terms cancel as operators, not merely away from the kernel diagonal. Lower symbols of Rop contribute order-2 after the two commutators. With the standard left-quantization rule sigma([T,M_u])=(1/i) partial_xi sigma(T) dot du, its order-1 symbol is

    sigma_-1(A)(x,xi)
      = R^2 [db dot dtheta -(db dot xihat)(dtheta dot xihat)]/|xi|.
                                                        (3)

The metric is the induced surface metric. The identity u dv-v du=R^2 dtheta fixes the sign. In the two-dimensional tangent plane this equals

    R^2 (db dot tau)(dtheta dot tau)/|xi|,

where tau is a unit tangent perpendicular to xi. This is a principal symbol, not a complete sign description of A.

## Actual descent consequence to be checked

If db,dtheta are nonparallel at some point, their product on suitable tau is negative. If db=lambda dtheta with lambda<0 and dtheta!=0, it is negative as well. Choose a coordinate phase psi with nonzero differential and a real smooth bump a supported where (3) is strictly negative. Set rho_n=a cos(n psi). The cross-boundary first response is smoothing since B and C are separated; repeated integration by parts in the smooth kernel gives ||Q J1 rho_n||=O(n^-L) for every L. The PDO expansion gives

    <rho_n,A rho_n> = (1/(2n)) integral a^2 sigma_-1(A)(x,dpsi) dS + o(n^-1).

Both frequency signs have the same real symbol; cross oscillatory terms decay. Therefore (1) is negative for sufficiently large but FINITE n. Fix that smooth real rho_n, then the actual C2 physical Taylor expansion yields J(C_(t,rho_n))<J(C) for all sufficiently small nonzero t. Large derivatives of rho_n only shrink the permitted t; no fixed-size deformation or uniform inverse is claimed. Embeddedness, all components and connected exteriors persist by the actual ambient diffeomorphism.

Consequently a nonzero local minimum in any C^m normal-graph topology with m large enough for the physical derivatives, or in C-infinity, must satisfy on every nonzero-g patch

    db=lambda dtheta, lambda>=0 wherever dtheta!=0.          (4)

This follows from elementary two-dimensional linear algebra: a product of two nonzero real linear forms is nonnegative in every direction only if they are positive scalar multiples. At dtheta=0 this principal-symbol test alone gives no pointwise restriction. In a phase flowbox, (4) says b=beta(theta), beta'>=0. It does NOT force beta to be constant.

## Hostile test: the remaining phase-lock is locally compatible

Take any actual two-ball (or other analytic separated-boundary) background B union C with the original fixed unit plane. There exists an analytic C patch where g!=0 and dtheta!=0: otherwise the phase would be constant on a nonempty patch, already contradicted by actual unit-plane Cauchy uniqueness. Choose a local analytic branch theta. The analytic Cauchy data

    v_local|C=0,
    partial_nu v_local=i theta conjugate(g)

have a local analytic Helmholtz solution by the noncharacteristic analytic Cauchy construction. On this patch b=theta, so Re(g q)=0 and (3) is nonnegative, nonzero in transverse frequency directions. This uses the actual physical U for g; it does NOT give a globally outgoing v_z with sources confined to B, and is NOT an original physical counterexample or a local minimum of J. It demonstrates the exact failure of trying to exclude (4) from local homogeneous PDE and zero C trace alone. The missing global adjoint extension cannot be supplied by local Cauchy existence or Runge approximation.

## First unresolved implication after this downstream test

Does the WHOLE-C outgoing adjoint with B data conjugate(Q g_B) permit the variable monotone phase-lock (4), or must some actual descent direction remain? Even a proof excluding every positive-residual local minimum would not by itself give compact geometry, a uniform correction, or attained zero. The original full-class terminal alternative is not proved by this objective test.
