# Weighted interpolation bound using the ALREADY COMPUTED global node maxima
This improves the actual continuous-error estimate without requiring new nodes or a new sampled norm. It applies to the exact 64-by64, n=16 atlas already running.

Let P be the tensor polynomial interpolant of one field component at the 16x16 Gauss-Chebyshev nodes of one patch. Its degree is <=15 in each variable. Thus |P|^2 has degree <=30 separately, and exact product Gauss-Chebyshev quadrature yields
  integral_[−1,1]^2 |P|^2 /sqrt((1-t^2)(1-s^2)) dt ds
  =(pi/16)^2 sum_(i,j) |P(t_i,s_j)|^2.
Unweighted integration is bounded by this because the weight is >=1. Scaling each patch by h=1/64 and bounding its physical Jacobian by |y_u||y_v|<=smax^2 with smax=787/1000, then summing all6*64^2 patches, gives
  ||piecewise P||_(L2(Sigma)) <= smax*pi*sqrt(6)*m <(61/10)m
when EVERY exact node modulus is <=m.
The exact rational comparison uses pi<22/7 and sqrt(6)<49/20:
  (787/1000)*(22/7)*(49/20) <61/10.

If the previously proved uniform interpolation remainders are E0,E1, then Minkowski and sqrt(area)<17/5 give the continuous physical norms
  G <= (61/10)*m0 + (17/5)*E0,
  T <= (17/5)*[(61/10)*sqrt(mu^2+mv^2)+(17/5)*sqrt(2)*E1].
Here m0,mu,mv include their distinct proven arithmetic allowances. The tangent estimate uses the already proved physical metric bound 3/R<17/5. Derivative data are separately interpolated; we do NOT differentiate the value interpolant. No boundary jump across artificial patch seams matters for these pointwise approximations to the actual smooth function, and no piecewise interpolant is asserted to solve the PDE.

This can be applied by a new exact combiner to the entire existing384-stripe output; its validity still requires every stripe to finish. It is a standard quadrature identity used as a sharper certificate norm bound, not by itself a new physical exclusion.

