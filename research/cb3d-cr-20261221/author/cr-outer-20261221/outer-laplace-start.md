# The actual pressure discrepancy on a tangent disk and its inverse transform

## LT1. Scope and a two-sided bound

We use the real geometry U10 and its prescribed unit plane, its **actual** retuned isolated complete doublet and the same orientation and pair normalization as in Y1. In the seam chart scaled by $b$ write $u$ for the physical positive meridian coordinate on the reflected open face, and take $\theta$ real. Put
$$
      F(x,\theta)=\left[\frac{p_Q-p_E}{2u}\right]_{u=1/x},
                             \qquad x\gg1 .                         \tag{LT.1}
$$
The $p_\bullet$ are the conormal pairs in Y1. They are now expressed at the physical coordinate $u$ instead of $s$ on the rotational reference. Equality is exactly that of the two physical real pressures in the given frame. All-order agreement in U gives vanishing to all orders at $u=0$. The graph and the notations for the tangent disk in PD are understood after this common scaling.

The following result concerns the cost of correcting **whole groups** of exact pressure equations with common radial complex bounds. It does not assume a positive transform gap for the starting member. In particular it supplies a test of whether such groups of critical size can be realized *near that member*. Perturbations in the lower bound move the real positive and buried geometry and recompute both pressures; the incoming wave never changes.

**Theorem LT.** The construction of U can include the angular and complex summability requirements of LT2 below. For any such fixed member there is a unique real pair $h(t,\theta)$ smooth on $\mathbb R\times S^1$, zero for $t\le0$, such that for all sufficiently large $D$ the pair $e^{-Dt}h(t,\theta)$ is Schwartz in $t$, with all angular derivatives, and
$$
             F(w,\theta)=\int_0^\infty h(t,\theta)e^{-wt}\,dt
                    \quad(\Re w>D).                               \tag{LT.2}
$$
Here $F(w,\theta)$ denotes the actual radial continuation of (LT.1). Define
$$
  T=\sup\{a\ge0:\ h(t,\theta)=0\text{ for all }0<t<a,\ \theta\in S^1\}.
$$
There is also a real data formula
$$
       T=\liminf_{n\to\infty}
        -\frac{1}{n}\log\sup_{\theta\in S^1}|F(n,\theta)|,           \tag{LT.3}
$$
with the value $+\infty$ for a term of the sequence when the supremum is zero. The value $T=\infty$ is equivalent to matching in the given frame, and here also to matching in **any** frame.

Define $\mathcal M$ as the supremum of the masses $\limsup_{\ell\to\infty}\sum_{i=1}^{m_\ell}R_{\ell i}$ of groups satisfying the following requirements, including the empty group.

1. For $r_\ell\downarrow0$ the $\ell$th group lies on a legal physical pair approaching this fixed member in all real smooth graph norms, including smooth parameterizations in the common charts, with the same seam and the same two-sided normalization convention. The true doublet and its frame persist and converge as in U10. The pairs still have exact all-order seam agreement. Their positive graphs satisfy **on one common disk** (PD.1) with the bound $C|u|^3$ and with common constants. The ordinary energy norms of the fields and the modes stay bounded; for the lower bound they converge after pullback.
2. The entire group on this pair consists of disjoint full angular graphs of exact pressure equality for both real components in its fixed frame. Their physical $u$ coordinates are $R_{\ell i}(1+o(1))$ uniformly in the index and angle, with $R_{\ell i}\in[r_\ell,2r_\ell]$. The pairs for different $\ell$ need not retain the earlier groups. No additional nonzero reading is required.

Then for a constant $c>0$,
$$
                    c\min(T,1)\ \le\ \mathcal M\ \le\ T/2 .        \tag{LT.4}
$$
When $T=\infty$ also $\mathcal M=\infty$. In particular a strictly positive mass is possible if and only if the pressure transform has a **strictly positive initial interval of vanishing**. The left inequality has a more precise implementation. For each $0<A<\min(T,1)$ and every sufficiently small $r$ one may take $m=\lfloor c A/r\rfloor$ logarithmically spaced radii in $[r,2r]$, on a single actual perturbed pair per $r$. Changes can be bounded in any prescribed finite list of real graph norms and in the common cubic complex bound by $C e^{-c_A/r}$ with $c_A>0$. These pairs can in addition retain the sector and derivative controls through any prescribed finite orders used in LT2. The convergence in all fixed real orders can be obtained by a diagonal choice. No continuation to *successive* groups of positive total mass on a single fixed member is asserted by this lower bound.

The hypotheses for the upper bound allow arbitrary motions, not just the profiles of this proof. The common cubic bound can be relaxed there if the corresponding polynomial growth of both pressures on a common tangent disk is independently proved. The upper bound detects a loss invisible in any fixed finite jet estimate. We give both bounds because limiting Blaschke obstructions alone would not yield the physical attainability result.

## LT2. Uniform power remainders for the positive graph

We specify a strengthening in choosing U10. After every fixed order $N$ of the power expansion of the positive graph $H$ at the real seam, the remainder is $O_N(|u|^{N+1})$, also with any fixed number of **real** angular derivatives, for
$$
                  0<|u|<u_0,\qquad \Re u>D_0 |u|^2.               \tag{LT.5}
$$
The coefficients are smooth real functions of $\theta$. We do not interpret the Taylor coefficients as holomorphic functions on any common angular strip. The usual cubic upper bound holds on (LT.5) also for $|\Im\theta|<c_0\Re u$. We can require absolute convergence in the corresponding real-angular remainder norms at the level of the reference displacement components, with the convention of V3 and Y19. We record details to avoid inferring (LT.5) from smoothness on the real radius alone.

In V2 each moment profile is flat, and a degree $j$ jet profile differs from its prescribed polynomial monomial by a flat function in the complex sector of V3. This follows from the factors $\exp(-1/\sqrt v)$ and the same-order powers times logs in the dual corrections, where $v=s/\delta$ is the scaled argument. The estimates hold with fixed radial derivative losses by Cauchy's inequality on narrower sectors. In the reference variable $u_0'$ of V, $s=U_*$ differs from $u_0'$ by $O(e^{-c/\sqrt{|u_0'|}})$ in the sector and the angular factor $T_l$ is $e^{il\theta}$ times a power of a base differing from one by the same flat amount. For real angles the errors caused by the base in a mode cost at most
$$
               C|l|e^{-c/\sqrt{|u_0'|}}
                         \exp(C|l|\sqrt{|u_0'|}),
$$
by the mean-value inequality for a power. On $|u_0'|\lesssim\delta$ the last exponential is bounded by (V.3). On larger arguments the unexpanded profile has the large-argument damping of V3, and the Taylor polynomial through $N$ can be estimated separately there using $|u_0'|\gtrsim\delta$. These facts give a fixed polynomial loss in $1/\delta$ and $1+|l|$ for the absolute $O_N(|u_0'|^{N+1})$ remainder norm with any fixed angular derivatives. Include the corresponding norms of the Taylor coefficients through $N$ as well. These estimates apply to the individual finite modes and hence to angular deletions. The analytic seed is a finite sum with the same property by construction.

Apply the summation argument of V3 with these additional polynomial costs. In a finite-grade correction the worst exponents of a fixed finite list of remainder norms can be included before choosing the starting index. Over that iteration all other fixed orders still give convergent sums by superpolynomial decay of the updates. In extending grade $m$ by N4 the actual total high pulse has powers $a\ge m-6$ in V3, and the Taylor jets in it have degree at least $m-6$. Thus for $N+1<m-6$ there is no Taylor subtraction on this pulse and its remainder norm is bounded as in (V.4) with power $\epsilon^{m-6-(N+1)}$ in place of $\epsilon^{m-8}$. Additional $J$ angular derivatives cost at most $M^J$ for the bandwidth $M\lesssim\epsilon^{-\sigma_1}(1+|\log\epsilon|)^C$, $\sigma_1<1/4$. The amplitude coefficients remain absolutely summable with bounded sum in this high pulse, as in V3. In particular one may impose summable tolerances up to $N,J\le\lfloor m/4\rfloor$ at all sufficiently high grades. Every lower grade already has finite bounds at each fixed order. The preliminary angular truncations converge in those norms by absolute convergence. For the joint cubic upper bound use the $|u_0'|^{-3}$ version of (V.4), possible since every jet profile has degree at least seven. These estimates apply on a smaller common sector and the angular strip of V3. They do not require convergence of the formal Taylor series.

The same choices after any **fixed** finite list of line insertions use Y19 for the additional flat profiles. At an all-order limit with the summable tolerances above, earlier angular truncations have errors smaller than any inverse power of their bandwidth in the indicated remainder norms, by summing the norms with correspondingly many extra angular weights. This holds also on the joint cubic complex domain with a smaller width: take the absolute angular sums there with the extra powers as in V3 and Y19. For V3, fixed angular powers on a component cost polynomially in its bandwidth. At large grades they can again be included by the choice $J\le\lfloor m/4\rfloor$ for the high pulse. Equivalently reserve part of the $\sqrt{|u_0'|}$ strip for that estimate. On the compact positive remainder choose the absolute angular sums on a smaller neighborhood as in V3. The reference corrections in any of these fixed orders can be taken summably small.

Finally the map to physical $u$ differs from the reference argument by an exponentially flat term from $\ell$ in V1. Use the contraction there on smaller disks, with Cauchy radii comparable to $|u|^2$, as in Y9. In passing the polynomial expansion through this substitution, the powers of $u$ in the Taylor polynomials change by flat terms and the complex remainder estimate persists. All fixed real angular derivatives of the coordinate changes are exponentially flat after subtracting the identity, by the same estimates and implicit differentiation. For the remainders one can also take the expansion through a larger fixed order first, to absorb the radial derivative losses in the composition. This proves (LT.5) and the joint bound. The same argument gives a Lipschitz bound in the cubic graph norm on a smaller common joint domain for small additive reference changes measured in the cubic norm on the original joint domain, with all maps in a bounded neighborhood. In fact the angular parameter does not change, and each displacement vector has an exponentially flat $u$ component. Its product with any radial derivative cost from the inverse change is bounded. Only the *old* displacement vector of V1 is needed below.

## LT3. Flatness of the two actual pressures in the complex radius

Use the chart of PD2 and the local deformation (PD.4) with $p=3$, after the common scaling. The desired conclusion is
$$
        \sup_{\theta}|\partial_\theta^j F(w,\theta)|
               \le C_{j,N}(1+|w|)^{-N}\qquad(\Re w>D_1)            \tag{LT.6}
$$
for every fixed $j,N$, with one common $D_1$. This requires more than the polynomial growth in PD4. We give the argument separately for each physical field, without any identification in the room.

Use $t_0>0$ for the real center called $t$ in PD2 and put $\delta=\kappa\sqrt{t_0}$. Use $(X,Y,\theta)$ for the flattened quadrant there and $Z_\lambda=X+\lambda f$ for the deformed first argument. Write $W$ for the corresponding actual real solution in the fixed real box. Since all conormal orders in U agree and no logs occur, it has a Taylor expansion to every order at the seam, including fixed real derivatives in the box. This follows from E by taking an arbitrarily high expansion first and using the scaled smooth estimates on each annulus. One can equivalently use the two solutions after the harmless common normalization and multiply out the positive analytic conjugating factor. Their jets give the same signed conormal on the shared face. Let $P_L(X,Y,\theta)$ be the polynomial through total degree $L$ for the field under consideration in its real flattened chart. It is zero on $Y=0$ and $X=0$ identically, because the true Dirichlet data there are zero.

In PD3–PD4 compare $W_\lambda$ with the lift
$$
       W^{\rm app}_\lambda=W(X,Y,\theta)
                         +P_L(Z_\lambda,Y,\theta)-P_L(X,Y,\theta).
$$
Both lifts have exactly the same box boundary data. Their residual comparison is supported in the deformation region, of sizes $O(t_0)$ and $O(\delta)$ in $X,Y$ respectively. There the real difference $W-P_L$ and any of its required fixed derivatives are $O_L(\delta^{L-C})$ for a fixed loss $C$ determined by the derivatives. Applying the deformed operator to this difference costs at most fixed powers of $t_0^{-1}$ by PD2–PD3. The residual of $P_L(Z_\lambda,Y,\theta)$ is the Jacobian factor times the original residual polynomial calculation at $Z_\lambda$, by the algebraic chain rule, using the original coefficients continued in the first variable. In the latter calculation all powers through degree $L-2$ cancel, as in the real Taylor equations. Indeed (LT.5) applies to the active argument $Z_\lambda$ with a disk margin of radius comparable to $t_0$ by choosing $\kappa$ small. The argument on the other side is the real signed $Y$ and uses only real smoothness. The angular derivatives of the continued graph have the same remainder property. Fixed additional derivatives of a continued coefficient cost at most fixed powers of $1/t_0$ by Cauchy's estimate on those disks, or the real chart bounds. Thus the remaining residual, also in any fixed derivatives needed, is bounded by
$$
                         C_L t_0^{-B}\delta^{L-C}
$$
with $B,C$ independent of the polynomial length $L$ above the required derivative threshold. For clarity, this follows by expanding the graph coefficients and their algebraic inverses to degree at least $L$ using (LT.5) and the ordinary Taylor remainder on the other side, then multiplying by the differentiated polynomial. Additional fixed first-variable derivatives of a graph remainder can be handled by expanding it a fixed number of orders farther. The angular coefficient functions in $P_L$ need no complex continuation.

Apply the polynomial-cost zero-side inverse of PD3 to $W_\lambda-W^{\rm app}_\lambda$ and then the local derivative estimates of PD4 at $(t_0,0,\theta)$. The same proof with a smooth right side uses its fixed derivative norms above, by the tangential difference quotient argument and the equation for the double normal derivative. The losses in $t_0^{-1}$ are independent of $L$. Thus by taking $L$ large the resulting errors are smaller than any prescribed power of $t_0$. In computing the signed conormal, the undeformed remainder $W-P_L$ contributes the same kind of error, and $\partial_Y Z_\lambda=0$ there. The polynomial conormal coefficients on the two sides agree to the retained order; use the same analytic graph factor of PD4, expanding to higher fixed order if desired. This proves arbitrarily high powers for their difference, also with the division by $2u$ and any fixed angular derivatives in (LT.1). Since the rectangles cover a common tangent disk by PD4, the substitution $u=1/w$ proves (LT.6). The inverse and coefficient margins are fixed at low order before the length $L$ is chosen. By Cauchy's estimate in $w$, all fixed $w$ derivatives satisfy (LT.6) on any fixed smaller half-plane.
