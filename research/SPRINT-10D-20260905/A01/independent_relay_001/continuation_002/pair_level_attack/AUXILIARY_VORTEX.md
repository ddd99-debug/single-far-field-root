# Exact same-incidence outgoing field with one circular vortex

This is an auxiliary Helmholtz field. It is explicitly not the total field of an admissible sound-soft obstacle.

Keep the original arbitrary k>0 and d in S^2. Put a=1/k, z=x dot d, r=|x|, and

   V(x)=exp(ikz)-a exp(ik(r-a))/r,     r>0.

Both summands solve (Delta+k^2)V=0 away from the origin. The incident part is exactly the coefficient-one prescribed plane wave. The scattered part is C exp(ikr)/r with C=-a exp(-ika), so it is outgoing and has the constant far field C under the stated normalization. There is no scaling or change of incidence hidden in this construction.

## Exact zero set

Multiplication by the nonvanishing plane gives

   exp(-ikz)V = 1-(a/r) exp(ik(r-a-z)).

At a zero, taking absolute values gives r=a. The remaining phase equation gives exp(-ikz)=1, hence kz is in 2 pi Z. But |kz|<=kr=1. Therefore z=0. Conversely every point with r=a and z=0 is a zero. The entire zero set is exactly one circle.

There is consequently no nonempty embedded C1 two-dimensional zero surface patch. If a hypothetical sound-soft obstacle contained the origin, its whole two-dimensional boundary would need to lie in this circle, which is impossible. If it did not remove the origin from its exterior, the singularity would violate the exterior problem; placing the origin on its boundary also violates the required boundary regularity of the field. Thus this V is not a physical obstacle realization, and certainly not a distinct equal-data obstacle pair.

## Exact period +2 pi

Choose a unit vector e perpendicular to d and let 0<epsilon<=a/4. Set

   r(t)=a+epsilon cos t,    z(t)=epsilon sin t,
   gamma_epsilon(t)=sqrt(r(t)^2-z(t)^2)e+z(t)d.

The square root is positive, since r>=3a/4 and |z|<=a/4. The loop avoids the zero circle: a zero on it would require both cos t=0 and sin t=0. It lies in the half-plane with positive e coordinate and winds once around the point ae of the circular zero set.

For an exact phase calculation use the dimensionless variables R=kr, Z=kz and eta=k epsilon. After multiplication by exp(-iZ), the field is

   f(R,Z)=1-R^(-1) exp(i(R-1-Z)).

The only zero in the half-plane R>|Z|, R>0 is (R,Z)=(1,0). Its real Jacobian there, in the ordered coordinates (R,Z), is

                   [ 1   0 ]
   D(Re f, Im f) = [       ],    determinant = 1.
                   [-1   1 ]

On the positively oriented circle R=1+eta cos t, Z=eta sin t,

   f = eta[cos t+i(sin t-cos t)]+O(eta^2)

uniformly in t as eta tends to zero. The displayed linear ellipse has winding +1 because its determinant is positive. For sufficiently small eta the same is true of f by a straight-line homotopy avoiding zero. For all 0<eta<=1/4, the above zero-set computation shows that the image of the loop remains nonzero. Varying eta therefore gives a nonvanishing homotopy, so the winding is +1 throughout this entire interval. Multiplying back by exp(iZ) adds zero winding, because Z(t) is a single-valued periodic real function.

It follows exactly that

   integral_{gamma_epsilon} Im(conjugate(V) grad V)/|V|^2 dot dx = 2 pi.

This proof is a degree calculation, independent of floating-point sampling. The accompanying Python file only rechecks the normalization, exact rational Jacobian determinant, and a sampled diagnostic winding for eta=1/4; that diagnostic is not the certificate.

## What this attacks and what it leaves open

The auxiliary field satisfies the local PDE, the outgoing condition, and exactly the original incident normalization, and has a nontrivial integer phase period. Those three ingredients alone cannot provide a global real phase or force every period to vanish.

The missing ingredient is the complete physical Dirichlet realization and the second competing obstacle which creates a bounded discrepancy domain. Nothing in this auxiliary construction supplies either one. The original uniqueness problem remains unresolved.
