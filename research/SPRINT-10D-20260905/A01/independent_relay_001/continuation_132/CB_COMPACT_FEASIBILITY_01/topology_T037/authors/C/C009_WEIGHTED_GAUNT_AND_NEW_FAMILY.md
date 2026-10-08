# C009 — independent weighted-source and finite-family check

AUTHOR C, J037. This is an author reconstruction, not a final nonauthor acceptance. It supplements C008 and reads M003 and A006 as proposals, not premises. Dimensionless frequency is one throughout; physical lengths are divided by k.

## Exact weighted Gaunt estimate

Write P_i P_j=sum_l C_ij^l P_l. For s=(i+j+l)/2 an integer satisfying the triangle inequalities, Rodrigues integration gives

 integral_(-1)^1 P_i P_j P_l = 2 [s!/((s-i)!(s-j)!(s-l)!)]^2
       * (2s-2i)!(2s-2j)!(2s-2l)!/(2s+1)!.

In all other cases the integral is zero. Thus C_ij^l=(2l+1)/2 times this integral is nonnegative. Evaluation at 1 gives sum_l C_ij^l=1. Symmetry gives C_ij^l/(2l+1)=C_il^j/(2j+1). Consequently

 sum_j C_ij^l (2j+1)=2l+1.

For ||v||_*=sup_l |v_l|/(2l+1), multiplication by P_i is a contraction. This remains true for an infinite sequence, since each output uses only finitely many indices by the triangle condition. Multiplication by h=sum_i h_i P_i has norm at most rho=sum_i |h_i|. The Legendre coefficient l1 norm of h^m is at most rho^m.

The actual complete plane-source normal coefficient is Q_l=(2l+1)(-1)^l exp(-ia)/(a H_l(a)). The positive squared-Hankel polynomial gives |H_l|>=1 for every l, hence ||Q||_*<=1/a. No free source is substituted.

Tracing any word backwards from a final low degree L through m height multiplications, each of degree at most J, restricts every visited degree to at most L+mJ. Diagonal radial operators preserve degree. This is an exact dependence assertion for that output, not a truncated forward solve.

## Hessian and higher low jets

For l(l+1)/(2a)<=Lambda, differentiating the exact finite Hankel polynomial at FIXED l gives

 |H_l'(a)| <= Lambda exp(Lambda)/a,
 T_l=h_l'(a)/h_l(a)=i-1/a+E_l,
 |E_l|<=Lambda exp(Lambda)/a.

The sign of the more precise angular term is negative imaginary: E_l=-i lambda_l/a+O_Lambda(a^-2). The displayed bound suffices and does not require differentiating an asymptotic remainder.

Let W1 have trace -hQ. The quadratic Taylor coefficient W2, not the second derivative itself, has trace

 g2=h T(hQ)+h^2 Q/a=i h^2 Q+h E(hQ).

The second term has weighted low coefficients O(rho^2/a^2), by reverse paths and the preceding estimates. The outgoing low farfield multiplier has modulus at most a, so multiplying its B=A1+3A0 output by a costs only O(rho^2). The first term has farfield -i DA[h^2]. C008's exact neighboring-source estimate, uniformly for every degree <=2J, gives |DB[P_l]|<=C/a. Summing the positive-Gaunt product coefficients gives a|DB[h^2]|<=C rho^2. Hence the scaled quadratic jet of G=(H0,a(H1+3H0)) is O(rho^2).

For m=3,4 the same reverse paths, finite radial-ODE recurrences, and ||Q||_*<=1/a give boundary low coefficients O(rho^m/a), unscaled low outputs O(rho^m), and G outputs O(a rho^m). Thus higher-order cancellation is unnecessary on rho<=4/a. These are actual source estimates, not arbitrary matrix conditioning claims. Whole-wall control is a separate requirement; C010 supplies a reconstruction of that requirement.

## New geometry, explicitly distinct from B003

Use A006's four degrees j_i selected by rounding j(j+1)=2a lambda_i with lambda_i=0,pi/2,pi,3pi/2, and h_z=sum_i (-1)^(j_i+1)z_i P_j_i. Select one sufficiently large a=n*pi ONLY AFTER all uniform analytic estimates. Then hold a, its four degrees, and b=a+pi fixed. Define K_four_C(a) to be the pairs (D_(a+h_z),B_b) for real |z|_1<=4/a. This is the same fourmode family as A006, given an explicit local name here to avoid conflating it with B003.

Membership in B003's fixed exp(j/4)(1+j)^4 ball does NOT follow: the allowed coefficient radius 1/a times that weight grows, and the nonzero leading Newton coefficients occur at degrees of order sqrt(a). No B003 membership or budget is claimed.

Every graph satisfies |h|<=4/a. Its radius is positive, it is a smooth radial ball, and both its wall and exterior are connected. It and the outer ball are SC and CB. At every outer point b*omega, distance to the whole closed inner body is at least pi-4/a; thus d_H>=pi/2 for sufficiently large a. This is a Euclidean distance bound, not an assertion that radial discrepancy always equals Hausdorff distance. Support is the single ball B_b.

Here is a pole-safe sharp second derivative bound. Regard P_j(omega.d) as the normalized spherical-harmonic reproducing-kernel inner product of two unit evaluation vectors. A rotation acts unitarily, with generator spectrum among the integers -j,...,j. Along any unit-speed great circle the first and second derivative absolute values are therefore at most j and j^2. The latter is the covariant Hessian in that unit direction. Consequently ||grad_S h||<=rho J and ||Hess_S h||_op<=rho J^2, uniformly INCLUDING both poles. For J<=4sqrt(a), rho<=4/a, the rescaled graph perturbation u=h/a has C2 size at most 4/a^2+16/a^(3/2)+64/a, which tends to zero. In particular curvature remains positive for sufficiently large a. The exact second fundamental form is

 II=[f^2 sigma+2 df tensor df-f Hess_S f]/sqrt(f^2+|grad_S f|^2), f=a+h.

It gives positive principal curvatures at most 3/a once a exceeds a fixed threshold. For a smooth strictly convex closed surface this yields reach at least a/3: the support-function matrix has principal radii at least a/3, so the body is the Minkowski sum of another convex body and B_(a/3); every inside point of distance less than a/3 has a unique closest boundary point, and outside uniqueness follows from convexity. Alternatively the explicit normal-chord proof already saved in the antipodal work may be used with its constants re-evaluated for this graph.

At this FIXED a all derivatives of every order are bounded by finite constants (4/a)max_i ||nabla^m P_j_i||. The closed four-coordinate ball is compact and maps continuously into C-infinity graphs. Limits remain the same positive-radius family with the preceding gap and reach. This pays a finite smooth compact family. It does not pay one family as n changes or feasibility as N increases. Physical support, reach, and distance bounds are divided by k.

## Scope and first remaining arrow

The low jets and geometry here are independently reconstructed. The only nonlinear arrow left by this file alone is a uniform complete fifth-order physical wall remainder. C010 addresses that arrow analytically. No whole farfield zero, controlled near-root, or increasing-N realization follows from a degree-one root.
