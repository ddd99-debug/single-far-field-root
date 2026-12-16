# NGC33-2. A geometric estimate in the full collar norm and its consequences for rough outer walls

The bounded-cost closure in NGC33-1 allows trapped pockets in the inner Hausdorff limit. Here we use a different hypothesis only for this quantitative result: suppose $\mathbb R^3\setminus K=G$ is still connected. The inner bodies may be arbitrarily rough along the sequence, and no regularity control on the varying outer walls is imposed. Both original topologies are allowed. The conclusion concerns this construction and the neighborhood of every fixed legal pair. There is no reduction of the original universal question to these sequences.

Use the notation and hypotheses of NGC33-1. Take a fixed compact collar region $Q\Subset G$ containing the limit outer wall $J$ in its interior, with slightly larger fixed free neighborhoods still compact in $G$. For example use a finite union of closed balls covering a neighborhood of $J$. For an integer $d\ge0$, write $X_j^d$ for the closed linear subspace of $C^d(Q)$ consisting of functions zero on $\partial B_j$, for late $j$. One can use the closure of restrictions of smooth functions with the ordinary supremum norm of all ambient derivatives up to $d$. No coordinates or Jacobian on $\partial B_j$ enter this norm.

Let $U_j$ be the **actual** exterior total for $A_j$ at the single prescribed incident plane and $k$, and let $U_G$ be its counterpart on $G$. Then $U_j\to U_G$ in every $C^d(Q)$ and
\[
 \boxed{\quad
 \operatorname{dist}_{C^d(Q)}(U_j,X_j^d)
       \le C_d\left(\sqrt{K_n(A_j,B_j)/n}+1/n\right)
 \quad}                                                             \tag{1}
\]
for all sufficiently large $j,n$, with constants independent of either index. In particular if $n_j\to\infty$ and $K_{n_j}(A_j,B_j)=o(n_j)$, there are functions converging to the actual $U_G$ in every fixed collar derivative order and vanishing **exactly** on the respective complete walls. One can take a diagonal choice of orders increasing without a specified rate. The functions are not asserted to be Helmholtz solutions. Unlike small traces measured against smooth densities, this conclusion prevents an arbitrary number of nearby sheets in the geometry.

We also obtain the following uniform one-sided inequality with the constant of N231:
\[
 \liminf_j\frac{K_{n_j}(A_j,B_j)}{n_j}
  \ \ge\ 16\pi^2\gamma_m\inf_{\eta\in\mathcal H(G,J)}\|\eta\|_{L^2(S^2)}^2,
       \quad
 \gamma_m=\frac{2m}{m^2+k^2}.                                       \tag{2}
\]
Here $\mathcal H(G,J)$ is the set of $L^2$ densities such that the total on $G$ for the incident $p+\int e^{ik\omega\cdot x}\eta(\omega)\,d\omega$ and an outgoing correction vanishes pointwise on $J$. The infimum of an empty set is infinite. Equation (2) uses *all* the components of these incident fields and cannot certify purity from finitely many modes. The norm estimate (1) also gives information about the geometry near the zero-rate case of (2).

## 1. Uniform compact-source estimates

Use the truncated exterior forms with the exact outgoing map on a fixed sphere, as in NGC33-1 §2. The same local meridian argument there gives weak-limit membership for the inner-zero form spaces in the truncated ball, leaving the outer collar free. Their inverses at $k$ are uniformly bounded in the form norm from its dual for all late $j$. Otherwise take solutions of unit form norm whose residuals tend to zero. Weak compactness, testing away from $K$ including at the sphere, and the limit-space density from NGC33-1 yield the homogeneous outgoing problem in $G$. Since the complement of $K$ is connected, uniqueness on $G$ gives zero on the **whole** limiting space. Strong $L^2$ compactness and the uniform Gårding inequality contradict normalization. This is exactly where a trapped limiting component at frequency $k$ would matter. All arguments may be made in the axial subspace. If plane directions off the axis are used below it suffices to average their plane waves around the axis before applying the inverse, since all densities and all inputs in the proof are axial.

Consequently the compact-source inverses $R_{A_j}(a)$ are uniformly bounded near $a_*=-ik$ on the outgoing side, and on a fixed complex neighborhood in the truncated problem, by continuity of the sphere map and a uniform Neumann series. They converge on strongly converging compact loads in the local sense needed here, by the same weak-limit argument and interior estimates. In particular the plane contribution
\[
      P_j(a)=(a^2+k^2)R_{A_j}(a)p
\]
is analytic with uniformly bounded derivatives in $a$ and in all spatial orders on $Q$ near $a_*$, and $P_j(a_*)=U_j\to U_G$ there. To see this explicitly, apply (5) of NGC33-1 to the plane, canceling its pole. The resulting compact forcing is smooth and uniformly bounded. These real-frequency statements require no convergence of the inner conormals.

Let $g$ be a trial function of finite energy in (1) of NGC33-1. Put $x=\Re a>0$. On any such larger free neighborhood
\[
       \|R_{A_j}(a)g\|_{H^2_{\rm loc}}\le C\sqrt{E(g)/x}
                        \quad\text{near }a_* .                       \tag{3}
\]
The local norm here and below refers to a fixed compact subregion. Indeed use (5) of NGC33-1 and its radial integration by parts: the free local contribution is bounded by $C\sqrt{E(g)}$ and the far integral by $C(1+x^{-1/2})\sqrt{E(g)}$. The compact inverse on the bracket is uniformly bounded by the previous paragraph. At the positive mass $m$, any fixed powers of $R_{A_j}(m)$ on $p$ or $g$ are uniformly bounded in local $H^2$ by $C$ or $C\sqrt{E(g)}$, respectively, by free positive-mass domination and local estimates. These statements use the variational boundary condition, with $p$ itself not asserted to be in its form domain.

## 2. Smoothing the test while keeping the exact zeros

Fix an integer $b$ large enough that $2b+2>d+3/2$ and put $\sigma=m^2+k^2$. For a minimizer $g$ of $K_n(A_j,B_j)$ and $n>b$ use the collar-valued holomorphic function
\[
      F(a)=(a^2+k^2)\sigma^b
          R_{A_j}(m)^b R_{A_j}(a)(p+g)\big|_Q ,
                    \qquad \Re a>0 .                              \tag{4}
\]
Products with these noncompact inputs can equivalently be defined by first truncating them, using the ordinary resolvent identity on the compact inputs and passing locally by (5) of NGC33-1 and positive-mass tails. Near $a=m$ the Taylor coefficients in $a^2-m^2$ before the prefactor are $(-1)^l R_{A_j}(m)^{b+1+l}(p+g)$. Thus the image of (4) in the quotient $C^d(Q)/X_j^d$ has a zero of order at least $n-b$ at $m$. All the smoothings are at the positive mass and cost only these $b$ orders.

Here are details of the local and global norm bounds for (4). For $0\le h\le b$ set $Y_h=R_{A_j}(m)^h R_{A_j}(a)f$ with $f=p$ or $g$. Then $L_m Y_h=Y_{h-1}$ for $h\ge1$. Away from $a=m$, use
\[
             Y_h=\frac{Y_{h-1}-R_{A_j}(m)^h f}{m^2-a^2}.             \tag{5}
\]
Hence all $Y_h$ are locally $L^2$ bounded for $f=g$ by the right side of (3) near $a_*$. Starting with (3) and applying the interior estimates on nested neighborhoods to $L_mY_h=Y_{h-1}$ gives $H^{2b+2}$ there for $Y_b$ with the same bound. For the plane, apply (5) with the pole factor $(a^2+k^2)$ included at each step. The regular analytic value at $a_*$ becomes $\sigma^{-b}U_j$ and the regular terms for the plane remain bounded in all fixed local orders with their $a$-derivatives. Thus in the unquotiented $C^d$ norm
\[
  \|F(a)-U_j\|\le C_d |a-a_*|\big(1+\sqrt{E(g)/x}\big)
                              \quad(a\text{ near }a_*).             \tag{6}
\]

There is also a fixed power $M=M(d,b)$ such that for $x\ge1/n$
\[
               \|F(a)\|\le C_d n^M(1+|a|)^M(1+\sqrt{E(g)}).         \tag{7}
\]
For clarity, away from the pole neighborhoods the free resolvent of $g$ on a fixed ball has pointwise bound $C\sqrt{E(g)}(x^{-1/2}+x^{-3/2})$ by Cauchy-Schwarz with $g/|y|$ and the free kernel times $|y|$. Its local $H^2$ bound follows by the equation with the additional polynomial factor $1+|a|^2$. For the plane use the canceled expression in $P_j$. In the compact correction of NGC33-1 (5), the spectral bound on $L^2$ of the Dirichlet inverse is at most $x^{-2}$, and local $H^2$ follows again by the equation. Formula (5) and the local estimates then suffice for each further smoothing. Near $m$, where the denominator in (5) would degenerate, use the maximum principle on a fixed small disk about $m$ with estimates on its boundary; analyticity there follows also by the positive-mass series. These arguments give (7), including near $+ik$ where no outgoing local continuation of a noncompact $g$ is used. They justify $C^d$ holomorphy by local elliptic regularity or the same formulas on compact subdisks.

Write $d_j=\operatorname{dist}_{C^d(Q)}(U_j,X_j^d)$, and let $\pi_j$ denote the quotient. On $x=1/n$, (6)–(7) give for a sufficiently large fixed integer $P$
\[
     \left\|\frac{\pi_j F(a)}{(1+n(a-a_*))^P}\right\|
           \le C_d\left(d_j+n^{-1}+\sqrt{E(g)/n}\right).
\]
Near the pole use (6) and the quotient norm of $U_j$ itself. Away from it take $P>2M+4$ in (7). Divide also by
\[
           \left(\frac{a-m}{a+m-2/n}\right)^{n-b}.
\]
This power has modulus one on the indicated line and a removable zero in the quotient expression. The maximum principle applied against norm-one linear functionals preserves the bound on $x\ge1/n$; at infinity the denominator in the first quotient dominates the polynomial growth. At $a=a_*+z/n$ for fixed real $z\ge2$ the modulus of the displayed power tends to $\exp(-\gamma_m(z-1))$. Combine with (6) to get
\[
 d_j \le C_d(z/n+\sqrt{z E(g)/n})
        +C'_d(1+z)^P e^{-\gamma_m(z-1)}
                         (d_j+n^{-1}+\sqrt{E(g)/n})
\]
for all sufficiently large $n$ at that fixed $z$. Taking $z$ large enough to absorb the term in $d_j$ proves (1). All constants here are independent of the shape derivatives of $B_j$. In particular the result controls an ambient extension of the zero-trace error, not just a norm in which small portions of a surface may be ignored.

## 3. The varying-shape lower slope

Suppose along a subsequence realizing the lower limit that $E(g_j)=K_{n_j}\le C n_j$. Use (4) with $b=0,d=0$. The same maximum argument gives for each fixed $z\ge2$ and $y_j\in\partial B_j$,
\[
 \limsup_j |F(a_*+z/n_j)(y_j)|\le C(1+z)^P e^{-\gamma_m z}.           \tag{8}
\]
The uniform bound on $U_j$ on the collar has been used here. With $W_j=r e^{-ikr}g_j$, take a weak limit $A(t,\theta)$ in $L^2(dt\,d\theta)$ of
\[
             \left.\frac{e^{2ikr}}{-2ik}\partial_r W_j
                                            \right|_{r=n_jt}.
\]
Its squared norm is at most the lower-limit cost divided by $4k^2$.

Take $y_j\to y\in J$ in (8). We record the limit of the actual resolvent evaluation to explain the uniformity when the obstacles vary. Outside a fixed large source radius, the kernel acting on a source at $r\theta$, after extraction of $e^{-ar}/(4\pi r)$, equals
\[
        C_j(a,y_j,\theta)+O(1/r), \qquad
        C_j(a_*+z/n_j,y_j,\theta)\longrightarrow
                                U_G^{+,\delta_{-\theta}}(y).
\]
As indicated above, axial averaging in $\theta$ is understood on both sides if necessary. Indeed near the whole housing the free kernel times the extracted inverse factor equals $e^{a\theta\cdot x}+O(1/r)$ in every fixed spatial derivative, with radial derivative of the remainder $O(1/r^2)$. Impose the true interior material Dirichlet condition via the fixed compact cutoff in (5) of NGC33-1. The compact-source inverses are uniformly bounded and converge on the smooth incident lift family, which is compact in its data topology. The same estimates apply to the radial remainder. This proves the claimed convergence uniformly in the angular variable and bounds the remainder after imposing the actual inner wall. The integral over the fixed source ball contributes $O(\sqrt{E(g_j)})$ before the pole factor, by the compact-source bound. Radial integration by parts as in NGC33-1 on the far integral gives the leading factor $(a+ik)/(4\pi)$ multiplying the integral of $e^{-(a-ik)r}\partial_r W_j$ against $C_j$. All error terms after multiplication by $a^2+k^2$ tend to zero for fixed $z$.

Consequently the expression on the left inside (8) tends to the absolute value of
\[
  U_G^p(y)-\frac{ikz}{2\pi}\int_0^\infty e^{-zt}
           \int_{S^2} U_G^{+,\delta_{-\theta}}(y) A(t,\theta)\,d\theta\,dt .
\]
Write $\eta_t(\theta)=-ik A(t,-\theta)/(2\pi)$. The Laplace transform of the discrepancy $U_G^{+,\delta_{e_z}+\eta_t}(y)$ has size at most $C(1+z)^P e^{-\gamma_m z}$ for all $z\ge2$. The moment argument of 76-DR546 gives zero discrepancy for almost every $0<t<\gamma_m$. Briefly, push its product with $e^{-2t}dt$ to $s=e^{-t}$; the moments imply a convergent Cauchy-transform series outside $|s|\le e^{-\gamma_m}$. Analytic continuation across the real interval above that radius and the Cauchy jump formula against compact smooth tests give no measure on that interval. Use a countable dense subset of $J$ and continuity in the observation point to obtain one full-measure set of times for all points. Thus $\eta_t\in\mathcal H(G,J)$ there. The radial derivative bound gives
\[
   \liminf_j E(g_j)/n_j
       \ge 4k^2\|A\|^2
       \ge 16\pi^2\int_0^{\gamma_m}\|\eta_t\|^2\,dt ,
\]
proving (2). Neither a common shell eigenprojection nor a continuation through a changing hidden pocket has been assumed.

## 4. Automatic geometric regularity away from finitely many critical orbits

Suppose $K_{n_j}/n_j\to0$. Then $U_G=0$ on $J$ by (1), and the graph conclusion of NGC33-1 §3 applies. By (1) for successively larger fixed $d$, after a diagonal choice take complex functions $v_j$ with $v_j|_{\partial B_j}=0$ and $v_j\to U_G$ in every fixed interior derivative norm on a neighborhood of $J$. Only finitely many derivatives of any one $v_j$ need be available. At a point where a real projection of $U_G$ has nonzero gradient, the zero set of the same projection of $v_j$ is a single smooth graph on a smaller product box for all sufficiently large $j$. The wall in this box is contained in that graph. By Hausdorff convergence it meets the graph, and in a box where the graph traverses the entire base it covers it: the wall is relatively closed and locally open as a same-dimensional embedded submanifold there. Thus the true surfaces converge smoothly on compact pieces of the regular graph. In particular the limiting graph cannot have an endpoint in the free open half-plane at such a point.

There are only finitely many critical orbits on $J$, by the planar analytic expansions of NGC33-1 applied even to one nontrivial real projection. Uniform local upper area bounds also hold at these exceptional orbits. At any $y\in J$ choose the first nonzero homogeneous Taylor term of $\Re U_G$ there, of degree $s\ge1$ in the actual three-dimensional coordinates. It is nonzero on an open set of directions. Choose three linearly independent unit directions $a_i$ there. On a fixed ball about $y$, each directional derivative $\partial_{a_i}^s\Re v_j$ has a strict sign for all late $j$, by shrinking the ball and using derivative convergence. Along any line in that direction, the restriction to the ball has at most $s$ distinct zeros by Rolle's theorem. Orthogonal projection along these directions and the area formula give on every subball of radius $r$
\[
  \int_{\partial B_j\cap\mathrm{subball}}|\nu\cdot a_i|\,dS
             \le s\pi r^2 .
\]
Since the three directions span space, the sum controls area. A finite cover gives a uniform upper bound $C r^2$ on every sufficiently small ball meeting the walls, with no dependence on $j$ for late indices. The same proof on the meridian uses two independent directions and the nonzero leading meridian Taylor term, including at the axis. It gives a length bound $Cr$ there. These statements do not divide by a pressure that could vanish.

It follows that meridian arclength converges to ordinary arclength on the limit graph and surface area converges to area on its rotation, with multiplicity one. Indeed outside arbitrarily small neighborhoods of the finitely many critical meridian points and axis endpoints, this follows by smooth single-graph convergence. The length in those neighborhoods is $O(r)$ uniformly, and so is surface area by rotation in a fixed housing. They carry no missing measure in the limit. Near every off-axis vertex the limiting valence is even: take a small transverse circle about the vertex intersecting only regular open edges, once on each incident ray. For large $j$ the intersection count is unchanged by the smooth convergence there and separation from the rest by Hausdorff convergence. A smooth complete meridian has an even number of transverse intersections with such a circle away from the axis. In particular a limit edge cannot simply be traversed twice to hide a slit from the outer sign tests.

If the real and imaginary gradients do not vanish together anywhere on $J$, it is itself a compact connected smooth embedded rotational surface. Smooth single-graph convergence and the tubular neighborhood of that surface imply the late walls are diffeomorphic to it by normal projection, and the bounded side contains $K$ by clearance. This gives a legal outer body. It would still take a legal inner body and a construction of the zero-rate sequence to obtain an original counterexample.

## Scope

The connected-complement hypothesis in (1)–(2) holds near every fixed legal inner body in the sequential sense just used. A sequence whose limit has other fluid components at a Dirichlet eigenvalue may have no uniform compact-source inverse. The bounded-cost conclusion of NGC33-1 still applies there. Positive zero order, bounded area and smooth convergence off critical orbits do not remove possible crossings or corners at those orbits. R998 uses a different complete incoming density; (2) charges the entire nonzero correction there, as in N231. None of these estimates implies that the true single plane cannot vanish on a second complete analytic wall.
