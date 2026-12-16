# NGC33-1. The geometric closure of bounded single-sign moment costs

The original N problem has smooth legal bodies and a prescribed coefficient-one plane at arbitrary $k>0$. This note analyzes an attempted inverse construction by finite positive-mass solves of all orders. It does not treat a nonsmooth closure as an original counterexample.

Use $p=e^{ikz}$, the same fixed modulation center on the axis and a fixed $m>0$ throughout. Write $H_A$ for the Dirichlet Laplacian in the exterior and $R_A=(H_A+m^2)^{-1}$. In accordance with N231,
\[
   K_n(A,B)=\min_g E(g),\qquad E(g)=\|\nabla(e^{-ik|x|}g)\|_2^2,
 \quad
   (R_A^\ell(p+g))|_{\partial B}=0\quad(1\le\ell\le n),              \tag{1}
\]
using $e^{-ik|x|}g\in\dot H^1(\mathbb R^3)$ with the $L^6$ convention. The data act by restriction to the fluid. The equivalent test norm in N231 uses all densities, without a cutoff of their spatial frequencies. In particular the minimization in (1) is over a Hilbert space. All statements below use complete real three-dimensional surfaces and the physical volume measure. Restricting the minimizers to axisymmetric functions loses nothing by averaging over rotations of the whole problem.

Take legal smooth coaxial $A_j\Subset B_j$ in a fixed ball and assume a fixed positive clearance $\operatorname{dist}(\bar A_j,\partial B_j)\ge b>0$. No uniform boundary charts, pressure bound, curvature bound or spectral gap are imposed. After extraction let
\[
            \bar A_j\longrightarrow K,\qquad \partial B_j\longrightarrow J
\]
in Hausdorff distance. Both limits are compact connected sets. Denote by $G$ the unbounded component of $\mathbb R^3\setminus K$. Use the actual variational Dirichlet condition in $G$, meaning local membership in $H^1_0(G)$ after cutoff, not a postulated value on the topological boundary.

We prove the following.

1. If $n_j\to\infty$ and $K_{n_j}(A_j,B_j)$ is bounded, the genuine outgoing total $U_G=p+s_G$ for that Dirichlet exterior satisfies
\[
                            U_G|_J=0 .                               \tag{2}
\]
The set $J$ lies in $G$, separates $K$ from infinity, and its meridian is contained in a finite real analytic graph of common zeros in a neighborhood of $J$. The limit $K$ cannot be a polar set for the Dirichlet energy. In particular a single point, an axial segment or a single circle is impossible. Neither a smooth outer surface nor a smooth inner obstacle has been inferred from (2).

2. For a fixed smooth outer $B$ and the same convergence of $\bar A_j$, define $K_n(K,B)$ by (1) with the variational Dirichlet Laplacian of $G$. At every fixed finite order,
\[
                   K_n(A_j,B)\longrightarrow K_n(K,B).              \tag{3}
\]
In particular some subsequence of the converging shapes admits bounded costs at orders tending to infinity **if and only if** the actual pure total for $G$ vanishes on $\partial B$. No exclusion of pockets isolated by the limit is needed. The reverse implication uses an exact repair of all the finite traces, not an estimate of their smallness. If $K$ is itself the closure of a legal inner obstacle with connected exterior, (2) for such a fixed $B$ is an original match. This last condition on $K$ is not automatic.

## 1. A direct compactness argument for the weighted meridian

We give details to keep track of collapsed openings and cracks. Let $V_j$ be the axial zero-extended Dirichlet form space on $\mathbb R^3\setminus\bar A_j$ and $V$ the one on **all** of $\mathbb R^3\setminus K$. Dirichlet form spaces are closures of compactly supported smooth functions in $H^1$, and axial averaging is allowed. Compactly supported smooth functions off $K$ eventually belong to $V_j$, giving strong recovery in $V$ by density. We show that a bounded weakly converging sequence from $V_j$ has its limit in $V$.

Project to the closed meridian half-plane $(\rho,z)$. The projections $K_j'$ of $\bar A_j$ are connected and converge to the projection $K'$ of $K$. Off the axis the axial $H^1$ norm on a compact chart controls the ordinary planar $H^1$ norm and conversely, since its weight is $2\pi\rho$. Suppose first that $K'$ has positive diameter. Take a smooth compact cutoff supported away from the axis and work with the resulting real functions $u_j$ in a planar chart, extended by zero, with weak limit $u$. One may work in the entire plane after cutting off on a compact set in the open half-plane. Extract a weak limit of the bounded gradient-energy measures, denoted by $\mu$. For any $x\in K'$ in the open half-plane and any sufficiently small $r>0$, all the circles centered at $x$ of radii $r<s<2r$ meet $K_j'$ for all large $j$. This follows by connectedness and by taking $2r$ smaller than the distance from $x$ to some other point of $K'$. On each such circle a smooth Dirichlet approximant vanishes at some point. The one-dimensional Poincaré estimate and integration in $s$ give
\[
       \int_{r<|y-x|<2r} |u_j|^2\,dy
          \le C r^2\int_{r<|y-x|<2r}|\nabla u_j|^2\,dy .
\]
Pass first from approximants by $H^1$ convergence, then use local $L^2$ compactness and the closed annulus on the right. The annular average of $|u|^2$ is bounded by $C\mu\{r\le |y-x|\le2r\}$ and tends to zero at **every** such $x$, even if $\mu$ has an atom at $x$.

Here is a direct density consequence not requiring a pointwise trace theorem for arbitrary compacta. Consider the nonnegative part $u^+$ and smooth it by a nonnegative annular approximate identity. Along any radii tending to zero the smooth nonnegative convolutions converge pointwise to zero on $K'$ by the last estimate, and converge to $u^+$ in $H^1$. For each small $\eta>0$ choose a sequence of them whose $H^1$ errors have sum below $\eta$. A finite initial minimum $v_\eta$ is less than $\eta$ on a neighborhood of the compact set $K'$ by the open cover property (near the axis all functions are zero). The $H^1$ distance from $u^+$ of this minimum is at most the sum of errors, since at almost every point its gradient is a gradient of one of the minimizing entries. The functions $(v_\eta-\eta)^+$ vanish near $K'$ and converge in $H^1$ to $u^+$ by continuity of positive-part truncation, using a fixed cutoff equal to one on the common compact support for the subtracted constant. Smooth approximation away from $K'$ now follows. Apply the same argument to negative parts and to real and imaginary parts.

If $K'$ is a singleton away from the axis its planar Dirichlet capacity is zero, for example by the cutoff linear in $\log r$ on the annulus from $\epsilon^2$ to $\epsilon$. The entire bounded part of the axis likewise has zero three-dimensional Dirichlet capacity, by the same logarithmic cutoff in $\rho$ with the factor $2\pi\rho$. To remove the axis and infinity in the preceding argument for arbitrary $H^1$ limits, first take a large compact cutoff and bounded value truncations, then logarithmic cutoffs near the axis, and finally pass back by density. The cut-off limit off the axis is covered by the planar argument, also for bounded truncations by continuity and the vanishing annular means. This proves the weak-limit assertion. It handles a limit disk touching itself and a closed channel independently of the number of components left in its complement.

It follows that the positive Dirichlet resolvents with zero extension converge strongly in $H^1$ on fixed $L^2$ loads. Indeed weak compactness gives the limit form equation by common compact testing, with the correct space just proved. The energy identity gives convergence of the norms in the equivalent $m$-form norm. The same holds for loads converging in $L^2$ and all fixed positive powers by induction. This acts on all components. On $G$ the limit coincides with the resolvent using just the input there, by the orthogonal decomposition of the Dirichlet form into open components.

For the loads of (1) use Hardy's inequality $\|g/|x|\|_2\le 2\sqrt{E(g)}$. They have uniform polynomial $L^2$ growth on balls for bounded cost. For the positive mass, comparison with the free Yukawa kernel gives a uniform bound on the tail of the resolvent or any fixed power applied to such loads, exponentially small on each fixed compact set as the input beyond a growing radius is removed. This follows for the first power by comparison on bounded exhaustions with zero boundary values and the kernel $e^{-m|x-y|}/(4\pi|x-y|)$, and for all powers by iteration, or by convolution with a slightly smaller exponential rate. These estimates and interior elliptic estimates apply away from $K$. A bounded sequence $g_j$ in the energy norm has a weakly convergent subsequence with strong local $L^2$ convergence, since the modulation is locally Lipschitz. Consequently for each fixed $\ell$ the potentials of $p+g_j$ converge locally uniformly in $G$ to the potentials of the weak limit, by local $H^2$ estimates and the preceding compact-input argument. For a single fixed load the differences of the corresponding potentials converge there in every $C^r$ norm: the first difference is locally homogeneous, and each higher difference has the preceding difference as source.

## 2. The outer limit and its genuine pure field

One has $\operatorname{dist}(K,J)\ge b$. A highest point of each $\partial B_j$ has height at least $b$ greater than the largest height of $\bar A_j$, by the clearance inclusion. A limit of these points belongs to $G$. Connectedness gives $J\subset G$. Any compact path from a point of $K$ to a point outside the housing must meet $J$: the starting point is eventually in $B_j$ by clearance and Hausdorff convergence, and one passes to a limit of crossings with $\partial B_j$.

Take near minimizers $g_j$ with bounded energy. For any $x\in J$ choose $x_j\in\partial B_j$ tending to $x$. The convergence just proved shows
\[
                   (R_G^\ell(p+g))(x)=0
                         \qquad \text{for every }\ell\ge1,           \tag{4}
\]
where $g$ is one and the same weak limit. In (4) there is no decreasing surface area factor, since all actual potentials have continuous traces and the tests include every density.

We detail the passage from (4) to (2), since positive-energy continuation must be used on the **unbounded** connected fluid rather than through a possible cavity pole. For $\Re a>0$ let $L_a=-\Delta+a^2$ and use $R_G(a)$ for its Dirichlet inverse. For $f=p+g$ on all of space set
\[
 u_a^0=\frac p{a^2+k^2}+\frac{e^{-a|\cdot|}}{4\pi|\cdot|}*g .
\]
Take a smooth compact cutoff $\chi$ equal to one near $\mathbb R^3\setminus G$. The exterior solution is given by
\[
 R_G(a) f=(1-\chi)u_a^0+
       R_G(a)\big[\chi f-[L_a,1-\chi]u_a^0\big],                    \tag{5}
\]
with the bracket restricted to $G$. The bracket is compactly supported and locally $L^2$. The formula is holomorphic on the open right half-plane, locally with continuous point evaluations off the wall. For positive mass it agrees with the preceding resolvent defined by truncation, first for compact inputs and then by the tail bound. The Taylor series at $m$ in $a^2-m^2$ has successive coefficients $(-1)^l R_G^{l+1}f$. This follows by the resolvent identity, differentiating on compact inputs and passing on a fixed small disk via the exponentially decaying free tails in (5). Thus (4) gives zero evaluations throughout the right half-plane at every $x\in J$.

The compact-source Dirichlet inverse on $G$ has a bounded outgoing limit on bounded sets as $a\to-ik$ from that half-plane. Here is a justification covering this rough obstacle. Truncate at a large smooth sphere containing the source and the entire compact complement, with a fixed free collar of the sphere. Use the form space of $H^1$ functions there with variational zero Dirichlet condition at the compact complement and free trace on the sphere. Its zero extensions through the complement are bounded in the ambient ball $H^1$ norm, so the $L^2$ embedding is compact. Impose the exact exterior outgoing Dirichlet-to-Neumann map for the free sphere at frequency $ia$. It is continuous in operator norm from $H^{1/2}$ to $H^{-1/2}$ near $ia=k$ and its real part is bounded above on $L^2$ there. In spherical harmonics this follows from the nonzero real-frequency Hankel denominators and the large degree eigenvalue asymptotic $-(l+1)/R+O(1)$ locally uniformly, by the usual spherical Hankel series. The real form is coercive after adding a large $L^2$ multiple by the collar trace inequality, so the equation at $k$ is Fredholm of index zero. The imaginary flux on the sphere, Rellich uniqueness and continuation in **connected** $G$ give uniqueness for zero forcing, hence invertibility and continuous inverse near that point. This proves the required limit without asserting any regularity of the compact obstacle.

For $a=x-ik$ with $x\downarrow0$ the compact restrictions of $(a^2+k^2)u_a^0$ converge to $p$. To see why the $g$ part dies, outside a large ball put $W(r,\theta)=r e^{-ikr}g(r\theta)$. Radial integration by parts on smooth approximations to the demodulated function gives $\|\partial_r W\|_2\le\sqrt{E(g)}$, and $\|W/r\|_2\le2\sqrt{E(g)}$ in $dr\,d\theta$. For a bounded observation point the far integral of the free kernel against $g$ has radial factors $e^{-(a-ik)r}W$ times a smooth bounded angular coefficient plus an $O(1/r)$ error with derivative $O(1/r^2)$. The same is true after a fixed number of observation derivatives in this separated region. Integrate by parts in $r$. The denominator $a-ik$ stays away from zero and the leading integral is $O(1+x^{-1/2})$ by the derivative bound. The error is controlled as well by the two radial bounds and the integrable square of $1/r$ on the far interval, including the fixed trace at its lower endpoint. The local part is uniformly bounded in local $H^2$ by the compact free kernel and local elliptic regularity. Multiplying by $a^2+k^2$ therefore kills the entire correction. This is precisely the one-sided use of the energy modulation in N231.

In (5) the remaining limiting expression is $(1-\chi)p$ minus the compact-source outgoing inverse of $[L_{-ik},1-\chi]p$. It solves the physical equation with the variational Dirichlet condition in $G$ and differs from $p$ by an outgoing field. By uniqueness it is $U_G$. The convergence is locally uniform in $G$, giving (2). A polar $K$ would leave the equation and form domain of all of space unchanged, so would give $U_G=p$, which has no zeros.

## 3. A finite analytic outer graph

Off the axis the real projection $v=\Re U_G$ solves the analytic meridian equation with coefficient $1/\rho$ and is not identically zero by its remote plane. Near any zero its leading nonzero Taylor term is a planar homogeneous harmonic polynomial. Its angular zeros are simple, so polar blowup and the analytic implicit function theorem give finitely many analytic arcs, with distinct directions and no further singular points nearby. At an axis zero the leading term in the ordinary three-dimensional analytic expansion is a nonzero zonal solid harmonic. The corresponding $P_l(\cos\theta)$ has simple zeros on $0<\theta<\pi$ and is nonzero at the two poles. The same argument in the half-plane applies, using the genuine regular axis. No segment of axis zeros is possible.

By compactness, in a neighborhood of the projected $J$ one can cover its points by finitely many such stars or regular arcs, taking smaller closed chart pieces inside the stars. Their union subdivides into a finite graph: arcs of the same analytic nodal set can overlap only along common regular continuations or meet at the isolated singular vertices, and there are only finitely many chart endpoints. On each such compact arc the imaginary projection is analytic and hence is either identically zero or has just finitely many zeros (take the pieces with analytic continuation past their endpoints, including the analytic radial parametrization at a vertex). Thus $J$ projects into a finite graph of common zero arcs with possible isolated points. Its projection is connected and cannot be a singleton: a single point or a single circle in three-space does not separate $K$ from infinity. On any open edge a connected compact subset of a finite graph either lies entirely on the edge as an interval, or can contain only intervals attached to its ends, since two missing points disconnect a middle segment from the rest. This explains the graph statement. A path in the graph can switch branches at a singular vertex. This step does not promote a piecewise analytic separator to a smooth embedded wall.

## 4. Exact finite-order recovery for a fixed outer wall

For fixed smooth $B$, each finite affine set in (1) for $G$ is nonempty. Indeed take a smooth compact truncation of $p$ equal to $p$ on a large ball containing both boundaries. Subtract it as the first part of $g$ and call the remaining incident load $f$. For $u=R_G^n f$ take a compact smooth cutoff $\xi$ in a fixed collar of $\partial B$ in $G$, equal to one on a smaller collar. Subtract $L_m^n(\xi u)$ as the second part of $g$. This is a smooth compact correction since $f$ vanishes near the collar. For $\ell\le n$ its image under $R_G^\ell$ equals $L_m^{n-\ell}(\xi u)$, exactly canceling $R_G^\ell f$ near the wall. The minimizing affine sets are closed by the continuity estimates above, so a unique minimum-energy element exists at each order.

For a fixed $n$, weak lower semicontinuity and the positive-mass convergence of the potentials give the lower bound in (3). For the upper bound take a minimizer $g$ for $G$, and put
\[
 u_j=R_{A_j}^n(p+g),\qquad u=R_G^n(p+g),\qquad
 g_j=g-L_m^n\big(\xi(u_j-u)\big).                                   \tag{6}
\]
The difference $u_j-u$ tends to zero with every derivative in the collar by §1, because the loads there are the same before applying the resolvents. Thus the correction in (6) tends to zero in energy. On the smaller collar where $\xi=1$, for $1\le\ell\le n$,
\[
 R_{A_j}^\ell(p+g_j)
   =R_{A_j}^\ell(p+g)-L_m^{n-\ell}(u_j-u)
   =R_G^\ell(p+g).
\]
In the first equality use that the cut-off difference is smooth compactly supported in the fluid for every sufficiently large $j$, and so is in the domain of every needed power. This repairs the exact finite list of complete traces. It gives (3) without any estimate uniform in $n$.

If $U_G$ satisfies (2) for $J=\partial B$, extend it by zero through the compact complement and take $g=U_G-p$. This belongs to the energy space by the local variational Dirichlet condition and the outgoing expansion $e^{-ikr}(U_G-p)=O(1/r)$ with gradient $O(1/r^2)$ at infinity. In $G$, $R_G U_G=U_G/(m^2+k^2)$ by the equation. For example multiply $U_G$ by expanding large cutoffs and apply the positive-mass inverse to the compactly supported equation; the cutoff commutators at infinity tend to zero on compact sets by the exponential tail bound. Thus this one $g$ satisfies all positive-mass moments. Equation (3) allows selection of a strictly increasing sequence of indices at orders $n\to\infty$ with costs at most $E(g)+1$. The forward implication is §2. A bounded sequence of orders depending on the shapes is not required to have a rate of convergence of the geometries.

## Consequences and open issue

For fixed $B$, if no compact connected axial Hausdorff limit of admissible inner materials at a prescribed clearance has a variational exterior field satisfying (2), the infimum of $K_n$ over **all** those smooth inner materials goes to infinity. Conversely a bounded-cost sequence gives exactly such a limiting field. This is an actual closure theorem, including geometric degenerations in the interior. It does not assert that an arbitrary compact connected set can be approximated by legal smooth bodies. Only genuine limits of the indicated approximating class enter.

The argument would fail with the opposite modulation at the one-sided passage in §2. At a true mixed double wall the bounded-energy correction with a nonzero smooth incoming tail is not available in that sign; the test continues to select the sole prescribed plane, consistently with N231 and R998. The open mathematical issue is to produce or rule out the actual limiting field with its separating zero graph at fixed clearance. A limit with only a crack, collapsed topology, or an outer graph with corners would still need a separate proof promoting it to a legal exact pair before any negative answer to the original question.
