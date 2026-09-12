# Complete proof for S3

Use the notation and explicit crossing hypotheses in S3. The proof below needs no numerical certificate or previously verified theorem. In the text, mentions of the crossings certified in A.md are replaced by the explicit crossing hypothesis of S3.

If the trace of a holomorphic radial-cover field vanishes on a whole real wall, it vanishes on its complex graph: use complexifications of two real local coordinates on the sphere and the one-variable identity theorem successively, then analytic continuation on connected Q. Q is connected because its dense chart Psi!=0 is C times C*, with coordinates mu,Psi; its complementary points are limits in smooth local charts. The radial map (r,theta)->r theta is locally biholomorphic for r!=0, so the complexified Euclidean equation and its noncharacteristic tangent-plane condition are meaningful there. The domain C* times Q is connected.

A global flat geometry repair exists, but fails the next PDE test

Consider the following explicit global update; its exact effect is proved below. Put d0=b-a and for every sufficiently small nonzero real t define

    P(t,theta)=1-delta(t,theta)²/d0²,
    H_t(theta)=-P(t,theta) exp(-delta(t,theta)²/t²)/rho_a(t,theta),
    rho_a^new=rho_a,
    rho_b^new=rho_b exp(delta H_t),                  (R5)

and set H_0=0. All functions in (R5) are entire angular at t!=0; 1/rho_a exists globally. They are real on S² and the new radii are nonzero at every finite complex angular point. No finite angular support is assumed or needed.

The change is C-infinity and flat at t=0 in every complex-compact seminorm. On each fixed compact, delta(t) tends smoothly to d0>0. Thus Re(delta(t)^2)>d0²/2 for all sufficiently small real t on that compact, while each fixed number of parameter/spatial derivatives of delta and 1/rho_a stays bounded. Differentiating exp(-delta²/t²) gives only fixed powers of 1/t times bounded factors for each fixed derivative order. Its bound by C |t|^-M exp(-d0²/(2t²)) tends to zero faster than every power. This proves flatness including all derivatives; it is not pointwise parameter convergence. The same argument on the real sphere shows that the actual graphs stay arbitrarily close to the old strictly nested graphs for small t, hence remain admissible. At both poles delta=d0, so P=0: their radii are preserved EXACTLY. All conclusions about the wall parameter jets and pole radii follow directly.

At every old crossing delta=0, however, H_t=-1/rho_a. The following expansion shows that the two new normals agree there. More precisely, with x=delta/rho_a and treating the nonzero rho_a as a holomorphic coefficient,

    delta H_t=-x+O(delta³),
    rho_b^new-rho_a
      =rho_a[(1+x)exp(-x+O(delta³))-1]
      =-delta²/(2rho_a)+O(delta³).                  (R6)

The P factor and exponential in H_t are both 1+O(delta²), which is why no quadratic term was omitted in the first equation. Hence near an old simple crossing, the new two graph hypersurfaces are distinct and tangent, with exactly a second-order gap along its old divisor. They have a common NONCHARACTERISTIC normal at the crossings assumed in S3.

Two distinct holomorphic zero hypersurfaces tangent at a point with the same noncharacteristic tangent plane cannot belong to a nonzero holomorphic Helmholtz solution. Here is the complete local proof. If F_1,F_2 are their defining functions, each has a nonzero linear part proportional to the same noncharacteristic linear form ell. Vanishing on F_1=0 divides the convergent power series U by F_1. Restricting to the distinct second smooth sheet then shows the quotient also vanishes there: F_1 is nonzero on a dense open subset of that sheet, and the identity theorem extends the quotient's zero. Thus U=F_1 F_2 V. If U is not identically zero, its lowest homogeneous Taylor polynomial p is nonzero and divisible by ell². The lowest-degree part of (Delta+1)U=0 gives Delta p=0. Since ell has nonisotropic normal, complex orthogonal coordinates make ell a nonzero multiple of x_1. A polynomial harmonic function divisible by x_1² must vanish: write its lowest x_1 power as x_1^j q(x_2,x_3), j>=2; in the Laplacian the coefficient of x_1^(j-2) is j(j-1)q, with no possible contribution from tangential derivatives or higher x_1 powers, a contradiction. Therefore U is identically zero locally and hence globally on the connected analytic domain.

Applying this argument to (R6) proves that the actual flat update (R5) still cannot support a nonzero common field in the global radial holomorphic class. The decisive PDE condition is repeated noncharacteristic tangency. The update retains the complete old formal jet, so no additional Taylor-order check can detect this failure. This proves the selected conditional statement and makes no assertion beyond its stated field domain.

