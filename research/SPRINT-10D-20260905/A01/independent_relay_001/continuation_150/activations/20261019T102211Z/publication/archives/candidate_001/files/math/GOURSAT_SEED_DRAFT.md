# Actual endpoint seed by a quantitative characteristic Goursat construction

Complete author candidate; not independently accepted. The proof below uses only the actual Dirichlet trace on Q and holomorphic data on one paid tube slice. It does not invent a Neumann trace on Q. It addresses P_a!=0, including chi=0. Projection tangencies P_a=0 remain excluded from this narrow theorem and remain in the main target.

## Local theorem

Let a0 be complex with Re a0>0, and let

T={Re a>0, Re b>0, Re a Re b>(Im s)^2}.

Let U be holomorphic on T and solve 4U_ab+U_ss+kappa^2 U=0. Suppose phi(b,s) is holomorphic near (0,0), phi(0,0)=a0, and U(phi(b,s),b,s)=0 on the connected local graph portion inside T. Then U has a compatible full three-variable holomorphic Helmholtz extension near (a0,0,0), vanishing on the full local graph a=phi(b,s). No condition on 4P_aP_b+P_s^2 is required. All radii below are positive and depend on actual local data.

## 1. Actual initial data with a finite transverse radius

Put m=Re a0/4. Shrink a fixed complex bidisc for phi so Re phi>=3m throughout its closure. Choose a small positive epsilon and put S0=sqrt(m epsilon). On the complete closed polydisc |alpha|<=m, |s|<=S0 at b=epsilon, a=alpha+phi(epsilon,s) has Re a>=2m and (Im s)^2<=m epsilon<Re a epsilon. This entire initial polydisc and a neighborhood are in the actual T, provided epsilon and S0 lie in the fixed phi domain.

The actual bounded holomorphic datum is f(alpha,s)=U(alpha+phi(epsilon,s),epsilon,s). Let M be a bound on its closed polydisc. It satisfies f(0,s)=0. There is no choice of density or extra boundary trace. For two actual phases take the larger of their two finite bounds and the same geometric radii.

## 2. Transformed equation and exact recurrence

Set beta=b-epsilon and V(alpha,b,s)=U(alpha+phi(b,s),b,s). Direct differentiation transforms the equation into

4 V_{alpha b}+C V_{alpha alpha}-D V_{alpha s}-E V_alpha+V_ss+kappa^2 V=0,

where C=phi_s^2-4phi_b, D=2phi_s, E=phi_ss. These coefficients are holomorphic in b,s and independent of alpha. The boundary value is V(0,b,s)=0.

Write ordinary power series V=sum_{k>=1,n,l>=0} v_{k n l} alpha^k beta^n s^l. Its beta-zero coefficients are precisely those of f. At each beta degree n, the equation determines every coefficient v_{k,n+1,l}, k>=1, by

4k(n+1)v_{k,n+1,l}=[-C V_{alpha alpha}+D V_{alpha s}+E V_alpha-V_ss-kappa^2 V]_{alpha^{k-1} beta^n s^l}.

The right side uses only beta degrees at most n. Coefficients v_{0,n,l} are zero. This constructs a unique formal solution from f and zero Dirichlet data. No division by C, chi, phi_b or phi_s occurs.

## 3. Coefficient majorant, with the distance to the endpoint paid

Fix positive R_b,R_s and finite K, independent of sufficiently small epsilon, such that the expansions at (b,s)=(epsilon,0) of each C,D,E obey

|coefficient of beta^j s^d|<=K R_b^{-j} R_s^{-d}.

Such constants follow by Cauchy estimates on a fixed slightly larger bidisc for phi and its displayed derivatives. They depend on the already known analytic graph, not on a desired field extension.

Choose A=m/128, S=S0/2 and B=4epsilon. Decrease epsilon until B<R_b/2, S<R_s/2, the initial polydisc lies in the fixed phi domain, and

4K(B/A+B/S+B)+A B/S^2+kappa^2 A B<4.                    (G1)

This is possible: A B/S^2=16A/m=1/8, while every other term tends to zero. In particular B exceeds the entire distance epsilon from the paid slice to the missing endpoint. This is the crucial quantitative point.

For k>=1 define

w_{k n l}=M (k+n+l)!/(k! n! l!) A^{-k} B^{-n} S^{-l},

and set w_{0,n,l}=0. Initial Cauchy estimates give |v_{k0l}|<=M m^{-k}S0^{-l}<=w_{k0l}. Induction in n proves |v_{knl}|<=w_{knl} for every k,l simultaneously, as follows.

The ratio of the constant-coefficient majorant for V_{alpha alpha} to that for V_{alpha b}, at alpha^{k-1} beta^n s^l, is B/A. The corresponding ratio for V_{alpha s} is B/S, and for V_alpha it is at most B. For V_ss the ratio is A B/S^2 when k>=2, and its coefficient is zero when k=1. For V the ratio is at most A B, again with zero coefficient when k=1.

For a coefficient beta^j s^d multiplying a differentiated V, convolution introduces at most the additional factor (B/R_b)^j(S/R_s)^d. To verify this, for the second derivative terms put N=k+n+l+1. The remaining combinatorial ratio is

[n!/(n-j)!][l!/(l-d)!](N-j-d)!/N!<=1.

It follows by choosing j+d ordered distinct objects from a disjoint union containing sets of n and l objects; the denominator counts at least all choices counted by the numerator. First derivative and zeroth derivative ratios have extra reciprocal positive integers and are no larger. Summing the geometric factors gives at most 4 because B/R_b,S/R_s<1/2. Thus the total right side in the recurrence is bounded by

[4K(B/A+B/S+B)+A B/S^2+kappa^2 A B] k(n+1)w_{k,n+1,l},

which is smaller than the left side's factor 4 by (G1). This proves the induction and convergence; it is not an appeal to a formal Cauchy-Kowalevski assertion on a characteristic surface.

The majorant sums explicitly to

M[(1-alpha/A-beta/B-s/S)^{-1}-(1-beta/B-s/S)^{-1}].

Therefore the constructed V is jointly holomorphic whenever |alpha|/A+|beta|/B+|s|/S<1. Termwise differentiation proves the equation and V(0,b,s)=0. On |alpha|<A/8, |s|<S/8, |b|<epsilon/2 this sum of absolute scaled coordinates is at most 5/8, so |V|<=8M/3 there. This is a full neighborhood of the missing endpoint, not just a curve or trace.

## 4. Actual identity and positive full radius

Near the initial slice b=epsilon, the actual field is jointly holomorphic, satisfies the same transformed equation and vanishes on alpha=0. Its Taylor series has the same coefficients by the exact recurrence. Thus the constructed field agrees on a genuine three-variable open subset of T. The domain |alpha|/A+|b-epsilon|/B+|s|/S<1 contains the path alpha=s=0, 0<=b<=epsilon. For positive b this path lies in T. Open identity propagates along this path. For the final Cartesian ball, its overlap with T is connected: T is the inverse image of the convex cone of positive definite real symmetric matrices [[Re a,Im s],[Im s,Re b]] under a real linear map, and the ball is convex. The overlap meets the preceding path for all sufficiently small positive b. Hence the extension agrees with the original field on its entire tube overlap. It is not a chosen solution with only matching center values.

The inverse coordinate is (a,b,s)=(alpha+phi(b,s),b,s), with Jacobian one. On a smaller closed coordinate polydisc let L bound |phi_b|+|phi_s|. A sufficiently small Cartesian Hermitian ball can be given, conservatively, by any positive radius

rho<min{ A/[32 sqrt(2)(1+2L)], S/[32 sqrt(2)], epsilon/[8 sqrt(2)] }.

Indeed the original orthonormal-frame null-coordinate map has norm at most sqrt(2), and |alpha|<=|a-a0|+L(|b|+|s|). Shrink rho further if needed to stay in the chosen fixed phi bidisc. The preceding full polydisc bounds give all factorial Cauchy derivative estimates on a smaller ball. The zero trace on the entire local Q follows directly from V(0,b,s)=0. Helmholtz holds by the constructed equation; both phases use the same geometry and their own actual initial data, preserving the original conjugate history and coefficient-one planes.

## 5. Application to the physical tau endpoint

For every S in the original whole M, PHYSICAL_ROOT_LIFT.md gives a physical continuous lift h(tau), Re h>0, and actual vanishing on a Q-open neighborhood of every point of that lift for tau<1. This is stronger than zeros only on a curve: the starting real Gamma_K patch is a maximally real analytic submanifold of the smooth complex Q; the actual holomorphic restriction is zero there, hence on a Q-open neighborhood. The identity theorem on the connected component of Q intersect T containing the continuous lift propagates that Q-open zero germ. At Y0=S+h(1)(nu+i t), a0=2h(1) has positive real part. If P_a(Y0)!=0, the holomorphic implicit function theorem supplies a=phi(b,s), with no condition on chi.

Here is the precise local connectedness argument. Write b=x+iy and s=u+iv. On a sufficiently small fixed real rectangular neighborhood in these four variables, Re phi>=3m and

g(x,y,u,v)=x Re phi(x+iy,u+iv)-v^2

has partial_x g>=2m. Choose a small x half-width e>0 and then y,u,v half-widths d>0 so that g(-e,y,u,v)<0 and g(e,y,u,v)>0 uniformly on their closed box; this is possible by the bound on Re phi and d^2<me. For every (y,u,v) in that box there is a unique continuous real analytic threshold theta(y,u,v) in (-e,e), with g=0, by strict monotonicity and the real implicit theorem. Also theta>=0 because g(0)=-v^2. Thus the graph portion in T is exactly theta(y,u,v)<x<e. It is connected, being parametrized by the connected box times (0,1) via x=theta+(e-theta)t. Re phi>0 and x>0 are automatic there.

The incoming root has b=(1-tau)h(tau), s=0 and a=(1+tau)h(tau). For tau sufficiently close to one it lies in this graph box and in T. Its already established Q-open zero germ lies in this connected portion, so holomorphic identity gives zero on the entire portion. This supplies exactly the graph zero premise, including the whole paid initial complex s disk at b=epsilon. No conclusion is inferred from curve zeros alone.

This constructs actual new endpoint charts for every physical lift with P_a!=0, including the projection-simple characteristic case chi=0. It is a source-extension result, not a claim that these charts are all outside every old chart. No arbitrary right root gets the zero label.

The exact 007 compact-leaf argument then applies with this complex a0 (its original statement already assumes only Re a0>0). For a compact required a-path choose G with closure in Re a>0, its initial disc G0, an actual new seed radius r0, epsilon_leaf<min(min_G Re a/4,r0/4), R=2epsilon_leaf, and transverse w=(b-epsilon_leaf,s). The actual tube pays |w|<epsilon_leaf, and the actual seed pays |w|<R over G0. Its homogeneous Taylor coefficients obey the original two-constants inequality with the actual finite M_r,M_R and harmonic measure omega. Choose r<epsilon_leaf so close that rho_C=min_C r^{1-omega}R^omega>epsilon_leaf; then any epsilon_leaf<r'<rho_C gives a full neighborhood of the compact leaf segment, with bound max(M_r,M_R)/(1-r'/rho_C). All new chart radii are produced from this actual seed and their matching T overlaps. The old atlas is retained unchanged.

## Scope limits and first open implication

This theorem does not require C0!=0 for source analysis. Any later use of the C149 short Y(B) carrying history still requires original C0!=0. It does not establish P_a!=0 at all physical endpoints. In particular it does not cover P_a=0,chi!=0 or P_a=chi=0, and it does not conclude a finite full-M cover of K_M. Finite coverage follows only for a compact collection already shown to have these actual charts. The full original Xi, its negative-b_s faces, both walls, every side and its nonzero ambient period remain intact.

The first main unpaid implication is an actual ambient seed on the required original leaf when its available physical endpoint has P_a=0. The one-sided smoothness proof supplies every finite derivative there but has not yet supplied a convergent field representation. No numerical bad root, finite jet, genericity claim or root count resolves this.

## Reproducibility and dependency boundary

Check the transformed equation by the chain rule, the recurrence coefficientwise, and each majorant ratio by the displayed factorials. Constants come from the actual graph and the actual initial tube slice. No external theorem on characteristic analytic regularity is imported. The theorem-search call returned 'user rejected MCP tool call'; it was not retried. Bibliographic web results have not been consumed as proof. Independent review is reserved to the coordinator after a frozen complete packet.
