# Coupled repairs actually tested after the LOG obstruction

Author derivations following the submitted A.md. These are not included in req2 and are not covered by its eventual verdict. They preserve the distinction between an exact failure and an unresolved global extension. The original target remains unresolved.

## 1. Exact change of the actual crossing normals

Fix an actual old crossing of the LOG walls. Let rho=rho_a=rho_b, delta=rho_b-rho_a, n_R=theta-grad_Q g_R, and write A=n_a.dot.n_a, B=n_a.dot.n_b, C=n_b.dot.n_b. Under the exact nonvanishing outer update

    g_b^new=g_b+delta H, g_a^new=g_a,

the old crossing persists. Since grad_Q delta=rho(grad_Q g_b-grad_Q g_a) there, its new normal is

    n_b^new=(1+c)n_b-c n_a, c=rho H.                 (R1)

Thus B_new=(1+c)B-cA. On a patch where A-B!=0, the explicit local choice

    H=B/[rho(A-B)]                                  (R2)

makes B_new=0. If A C-B² and A are nonzero, its new C is (A/(A-B))²(C-B²/A), also nonzero. This gives a permitted right-angle leading nodal geometry on that WHOLE local crossing patch, not merely at sampled points. The formula is checked by substitution in (R1).

What is unproved: (R2) is a meromorphic expression globally. To turn it into an entire real-on-S² H, modulo terms divisible by delta, one must solve the actual restriction/division problem

    rho(A-B) H = B mod delta                         (R3)

on the entire complex crossing divisor, with small physical graph change. Possible zeros of the denominator on that divisor have not been classified. Even a solution of (R3) would only remove the leading nodal-angle obstruction, not solve the higher Helmholtz equations or radiation/entire-incidence problem. No holomorphic approximation theorem has been invoked to assert that arbitrary actual restrictions extend. A prescribed residual countermodel would not decide (R3).

Allowing both walls gives some real freedom but no proved global solution. If g_a changes by delta H_a and g_b by delta H_b, put alpha=rho H_a, beta=1+rho H_b and v=n_b-n_a. The new normals are n_a+alpha v and n_a+beta v. Their orthogonality equation is exactly

    A+(alpha+beta)(B-A)+alpha beta(A+C-2B)=0          (R4)

on the actual divisor. This is the remaining holomorphic geometric equation for that particular angle choice; it is not a new freely specified right-hand side.

## 2. A global flat geometry repair exists, but fails the next PDE test

One can avoid all denominators in (R2) by forcing the old normals to coincide. This is an executable global repair, and it has a decisive exact failure. Put d0=b-a and for every sufficiently small nonzero real t define

    P(t,theta)=1-delta(t,theta)²/d0²,
    H_t(theta)=-P(t,theta) exp(-delta(t,theta)²/t²)/rho_a(t,theta),
    rho_a^new=rho_a,
    rho_b^new=rho_b exp(delta H_t),                  (R5)

and set H_0=0. All functions in (R5) are entire angular at t!=0; 1/rho_a exists globally. They are real on S² and the new radii are nonzero at every finite complex angular point. They generally have infinitely many azimuthal orders, so the finite-cutoff hypothesis in A.md no longer holds for the new walls.

The change is C-infinity and flat at t=0 in every complex-compact seminorm. On each fixed compact, delta(t) tends smoothly to d0>0. Thus Re(delta(t)^2)>d0²/2 for all sufficiently small real t on that compact, while each fixed number of parameter/spatial derivatives of delta and 1/rho_a stays bounded. Differentiating exp(-delta²/t²) gives only fixed powers of 1/t times bounded factors for each fixed derivative order. Its bound by C |t|^-M exp(-d0²/(2t²)) tends to zero faster than every power. This proves flatness including all derivatives; it is not pointwise parameter convergence. The same argument on the real sphere shows that the actual graphs stay arbitrarily close to the old strictly nested graphs for small t, hence remain admissible. At both poles delta=d0, so P=0: their radii are preserved EXACTLY. Keeping the same trial field therefore retains its exact critical-pole zeros, globally entire incidence, outgoingness and flat complete residual.

At every old crossing delta=0, however, H_t=-1/rho_a. Formula (R1) gives n_b^new=n_a. More precisely, with x=delta/rho_a and treating the nonzero rho_a as a holomorphic coefficient,

    delta H_t=-x+O(delta³),
    rho_b^new-rho_a
      =rho_a[(1+x)exp(-x+O(delta³))-1]
      =-delta²/(2rho_a)+O(delta³).                  (R6)

The P factor and exponential in H_t are both 1+O(delta²), which is why no quadratic term was omitted in the first equation. Hence near an old simple crossing, the new two graph hypersurfaces are distinct and tangent, with exactly a second-order gap along its old divisor. They have a common NONCHARACTERISTIC normal at the large crossings certified in A.md, since its leading A is nonzero there.

Two distinct holomorphic zero hypersurfaces tangent at a point with the same noncharacteristic tangent plane cannot belong to a nonzero holomorphic Helmholtz solution. Here is the complete local proof. If F_1,F_2 are their defining functions, each has a nonzero linear part proportional to the same noncharacteristic linear form ell. Vanishing on F_1=0 divides the convergent power series U by F_1. Restricting to the distinct second smooth sheet then shows the quotient also vanishes there: F_1 is nonzero on a dense open subset of that sheet, and the identity theorem extends the quotient's zero. Thus U=F_1 F_2 V. If U is not identically zero, its lowest homogeneous Taylor polynomial p is nonzero and divisible by ell². The lowest-degree part of (Delta+1)U=0 gives Delta p=0. Since ell has nonisotropic normal, complex orthogonal coordinates make ell a nonzero multiple of x_1. A polynomial harmonic function divisible by x_1² must vanish: write its lowest x_1 power as x_1^j q(x_2,x_3), j>=2; in the Laplacian the coefficient of x_1^(j-2) is j(j-1)q, with no possible contribution from tangential derivatives or higher x_1 powers, a contradiction. Therefore U is identically zero locally and hence globally on the connected analytic domain.

Applying this argument to (R6) proves that the actual flat update (R5) still cannot support a nonzero common field in the global radial holomorphic class. This failed repair is stronger than merely observing that the old leading-azimuth proof no longer applies: its new first failed PDE condition is repeated noncharacteristic tangency. The update retains the complete old formal jet, so no additional Taylor-order check can detect this failure.

## 3. Why the original physical class remains open

The leading-angle and tangent-sheet arguments require the common total field to extend holomorphically to the indicated complex crossings. The original problem only requires an outgoing scattered field in the real obstacle exterior. LOG deliberately constructed a smaller class extending to C* times Q to guarantee full entire-angular traces. Such extension is not a consequence of the Sommerfeld condition. For example, an outgoing point source with center y!=0 inside an obstacle has the physical radial distance sqrt((r theta-y).dot.(r theta-y)); its complex singular set is not restricted to r=0. This is an example of allowed outgoing analytic-domain behavior, not a constructed equal-data obstacle pair.

Allowing the actual physical outgoing domain could escape the new obstruction, but the proof of entire-angular composition used by LOG then no longer applies. Conversely, retaining the global field class requires solving a coupled geometric/PDE problem such as (R3)/(R4), with the actual divisibility, all higher nodal conditions, real admissibility and global incidence. Neither route has a proved inverse. The current researched impasse is this coupled global extension problem, not a missing finite coefficient or another higher-order jet.

Reproducibility: (R1)–(R6) are direct differentiations and convergent local expansions of the displayed ACTUAL wall functions. They use no numerical samples or freely prescribed loads. These derivations are author-side follow-up, separate from the frozen req2/proof2 submission.
