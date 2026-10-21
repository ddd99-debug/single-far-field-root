# Sharper norms for the same continuous certificate

Author derivation, independent review NONE. This incorporates the fully read
coordinator notes WEIGHTED_NODE_MAX_BOUND_005 and PHYSICAL_POINT_KERNEL_BOUND_006,
with their complete argument reconstructed below. It changes no node, source,
field, physical geometry, or observation. Earlier bounds remain valid.

## Exact weighted interpolation estimate

On a patch with coordinate halfwidth h, let P be the tensor interpolant of
one complex field component at n Gauss-Chebyshev nodes per coordinate.
Its separate degrees are at most n-1. The real polynomial |P|^2 has
separate degrees at most 2n-2. Product Gauss-Chebyshev quadrature is exact:

    integral |P(t,s)|^2 /sqrt((1-t^2)(1-s^2)) dt ds
      = (pi/n)^2 sum_ij |P(t_i,s_j)|^2.

One may prove the identity directly by expanding the polynomial in T_a(t)T_b(s):
cosine orthogonality makes both the integral and the nodal sum vanish for
every nonconstant basis term of separate degree at most 2n-1. The constant
term agrees. Since the weight is at least one, the unweighted integral is
no larger. The true physical Jacobian obeys |y_u cross y_v|<=smax^2,
smax=787/1000, by the real derivative bound in SURFACE_CERTIFICATE_PROOF.
For the existing atlas h=1/64, n=16, there are 6*64^2 patches. If every
exact nodal modulus is at most m, summing the scaled patch integrals yields

    ||P_piecewise||_L2(Sigma)^2 <=6*smax^2*pi^2*m^2,
    ||P_piecewise||_L2(Sigma) < (61/10)m.

Indeed sqrt(6)<49/20 and pi<22/7 give the last strict inequality by rational
comparison. There is no omission at seams, which have surface measure zero.
No derivative of a piecewise interpolant is taken.

Let m0,mu,mv be the three global nodal bounds INCLUDING their distinct
arithmetic allowances. Let E0,E1 be the separately proved uniform tensor
interpolation errors for g and for each of g_u,g_v. Minkowski's inequality,
sqrt(area)<17/5, and the pointwise metric inverse bound 3/R<17/5 give

    G <= (61/10)m0+(17/5)E0,
    T <= (17/5)[(61/10)sqrt(mu^2+mv^2)+(17/5)sqrt(2)E1].

For the second line, first apply the scalar L2 estimates to the pair of
derivative interpolants using the product Hilbert norm. Its interpolation
error has pointwise pair norm at most sqrt(2)E1. Then apply the metric bound.
The estimates require all 384 stripe records; partial maxima are insufficient.

For a later finite frequency polynomial, fix any real frequency in its
interval and apply this same argument to that frequency's interpolant. A
uniform bound on the nodal sums of the moduli of its Chebyshev coefficients
gives the same m, because |T_l(zeta)|<=1. This extension is uniform in the
frequency and does not assume absolute power coefficients are small.

## Uniform observation-kernel norms

Keep the original observation x0=r_*e2 and let z=x0/rho, Z=|z|. Write
y=r(theta)theta on the ORIGINAL quartic surface. Its radial area Jacobian
is r(theta)^3/(y.nu), by projecting its surface element onto the unit sphere.
The physical geometry gives .786<r_*<=r(theta)<.89 and y.nu>=r_*, so this
Jacobian is less than .9. Also Z>1.02 for rho<=.77. With mu=theta.e2,

    |z-y|^2=(Z-r)^2+2Zr(1-mu)
            > a+b(1-mu), a=169/10000, b=8/5.

Here Z-r>.13 and 2Zr>2*1.02*.786>1.6. Both are uniform over the entire
original box. Spherical angular integration therefore gives

    I2=integral_Sigma |z-y|^-2 dS
       < (2*pi*.9/b)log((a+2b)/a) <19,
    I4=integral_Sigma |z-y|^-4 dS
       < 4*pi*.9/[a(a+2b)] <210.

The logarithmic bound log((a+2b)/a)<53/10 follows because the first30
positive Taylor terms of exp(53/10) already exceed the argument.
All rational comparisons are executed in check_weighted_kernel_003.py.
This argument uses the complete smooth surface, without numerical quadrature.

For the outgoing kernel Phi=exp(i*kappa*r)/(4*pi*r), kappa<13,

    ||Phi(z-.)||_2 <sqrt(19)/(4*pi)<11/30,
    ||partial_nu_y Phi(z-.)||_2
       <=[kappa*sqrt(I2)+sqrt(I4)]/(4*pi)<6.

The normal projection is bounded in modulus by one. The second inequality
retains both the kappa/r and 1/r^2 differentiated-kernel terms. Use
sqrt(19)<22/5, sqrt(210)<29/2 and pi>3 for its rational comparison.

For the exact outgoing error w=u_h-U_K, full Green representation is
w=Dg-Sq. Hence the previously established exterior multiplier estimate
X=||q||_2<=31G+(17/5)T implies

    |w(x0/rho)| <6G+(11/30)X <(35/2)G+(5/4)T.

Every mode and resonance remains covered by the continuous PDE estimate.
The older 60G+5T is a valid superseded estimate, not a failed proof.

## Executable assembly and scope

combine_anchor_certificate_003.py uses these inequalities, exact integer
square-root upper bounds, and the same full-log and arithmetic-audit checks
as combiner002. Neither this method lemma nor its rational constant check
asserts a positive physical margin. The final positive inequality must be
executed only after the full unchanged anchor evaluation completes.
