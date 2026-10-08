# B003 — one explicit fixed protected family for J037

AUTHOR_RESEARCH. This supplies geometry independently of matching. It does not assert that any Z_N with N>=1 is nonempty.

## Fixed parameters and exact family

Work in y=kx coordinates, with the original p=exp(i d.y). Fix one positive integer n ONCE, a=n pi, b=(n+1)pi. No dependence on N is allowed. Let rho=1/4 and epsilon=pi/8. For a REAL axisymmetric graph g=sum_{j>=0}g_j P_j(d.omega), impose

||g||_A := sum_{j>=0} exp(rho j)(1+j)^4 |g_j| <= epsilon.

For x=a or b put D_{x,g}={r omega:0<=r<x+g(omega)}. At r=0 this notation means the origin belongs to the open material. Define K_n as the product of these two closed coefficient balls mapped to the actual material pairs. This is independent of all matching conditions and nonempty at (0,0).

The elementary Legendre bounds |P_j|<=1, |grad_S P_j|<=j(j+1)/2, and ||Hess_S P_j||<=(1+j)^4 give

|g|, |grad_S g|, ||Hess_S g|| <= epsilon.

For the Hessian bound, in the zonal polar frame the two eigenvalues are sin^2(theta)P_j''(cos theta)-cos(theta)P_j'(cos theta) and -cos(theta)P_j'(cos theta); the usual endpoint derivative bounds |P_j'|<=j(j+1)/2 and |P_j''|<=(j-1)j(j+1)(j+2)/8 suffice. They follow by differentiating the Rodrigues polynomial or its standard positive derivative expansion. At the poles the smooth limits apply. Every higher derivative has a polynomial-in-j bound, absorbed by the fixed exponential coefficient weight.

For any sequence in this coefficient ball, diagonal coefficient selection and the exponential tails give convergence of a subsequence in every C^m norm. Fatou preserves the coefficient-ball bound. The limit remains C-infinity and in the family. Thus K_n is compact in C-infinity radial-graph topology. This is a proof about an explicit family, not an inference from a single finite Holder bound.

## Lawfulness, source domains, support and distinctness

The radius is positive: r_-=x-epsilon>0. Each boundary is a smooth embedded sphere, the material is radially ball-like and simply connected, and its own exterior is connected. Smooth radial parametrization, a cutoff radial extension away from the origin and the identity near the origin give a smooth ambient diffeomorphism with a ball. No handles or limiting contacts develop.

The inner material lies inside radius a+epsilon, while the outer contains radius b-epsilon. Their fixed radial gap is at least pi-2epsilon=3pi/4. Support is inside radius b+epsilon. The ball

B_{pi/8}((a+pi/2)d)

lies in the outer material and outside the closure of the inner, with radial margin at least pi/4 on both sides. This is the SAME separating ball for every pair in K_n. Also d_H(closure(D_a),closure(D_b))>=3pi/4. Physical radii, gaps and the witness center/radius are divided by k.

The common exterior is exactly the outer own exterior, and it is connected. The inter-wall shell is fluid only for the inner material and solid for the outer; no outer physical field is evaluated there. There is no hidden common fluid and no shared wall in this family. Its restriction to nested ball-like materials is explicit; no full-CB reduction is claimed.

## Explicit reach lower bound (no curvature-only shortcut)

For one graph write r_+=x+epsilon and p=r(omega)omega. Its unit outward normal is nu_p=(r(omega)omega-grad g(omega))/sqrt(r(omega)^2+|grad g|^2). For eta with spherical angle theta from omega, chord c=|eta-omega|, theta<=(pi/2)c. Integrating g twice along the short great circle yields

|g(eta)-g(omega)-grad g(omega).eta| <= epsilon theta^2 <= (pi^2/4)epsilon c^2.

This includes the difference theta-sin theta; each of its two contributions is bounded by epsilon theta^2/2. Also |g(eta)-g(omega)|<=epsilon theta and |grad g(omega).eta|<=epsilon sin theta. Hence for q=r(eta)eta,

|(q-p).nu_p| <= [r_+/2+(pi^2/4)epsilon(1+epsilon/r_-)] c^2,
|q-p|^2 >= r_-^2 c^2.

Put C=[r_+/2+(pi^2/4)epsilon(1+epsilon/r_-)]/r_-^2. If a point z had distinct nearest boundary points p,q at distance t, then z-p is normal and equality of distances gives |(q-p).nu_p|=|q-p|^2/(2t). Thus t>=1/(2C). Compactness ensures nearest points exist. The boundary reach is therefore at least

r_reach = r_-^2/[r_+ +(pi^2/2)epsilon(1+epsilon/r_-)] >0.

Again physical reach is r_reach/k, uniform over K_n. The proof controls global nearest-point collisions, not just local principal curvatures.

## Uniform star-shaped constants used in the physical bounds

Let W_+=sqrt(r_+^2+epsilon^2). Surface area A<=A_x:=4pi r_+ W_+. The exact multiplier weight beta=y.nu=r^2/sqrt(r^2+|grad g|^2) obeys beta>=c_x:=r_-^2/W_+>0 and beta<=r_+.

These explicit constants are the only geometric inputs to B004's actual source and farfield estimates. They hold for all graphs in K_n, not just a projected root. Higher N needs no change of geometric constants. What remains unproved is actual nonempty finite matching in this SAME K_n.
