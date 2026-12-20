# Ray separation in a shrinking half-turn waist

Non-author stress test of the implications sketched in native B-ring3 and B-ring3-2. The proof below supplies the varying-domain logarithmic test and the angular cap argument, including the version for an entire finite bottom cluster. The step supplying actual physical mass in every paired cone is a separate hypothesis here. No residual against tests crossing an unknown Dirichlet wall is assumed.

## 1. Assumptions and conclusion

Let $T$ be the half-turn about the vertical axis. Let $Q_j$ be open sets in the upper half of a fixed ball $B_L$ centered on the axis at the origin. Each open radial section at fixed direction is empty or one interval. Also require
\[
       \pi(Q_j)\cap T\pi(Q_j)=\varnothing,\qquad \pi(x)=x/|x|.       \tag{W1}
\]
Null exceptions in (W1) would suffice. The genuine upper portion of the difference between two half-turn-related star solids has this property. Its direction condition is $a(\omega)<a(T\omega)$, incompatible with that at $T\omega$. Mere disjointness of $Q_j$ and $TQ_j$ in space is weaker, as shown in §6.

Let $f_j,g_j\in H^1_0(Q_j)$ be nonnegative, with bounded $H^1$ norms, extended by zero, converging strongly in $L^2$ and weakly in $H^1$ to $f,g$. Suppose $fg=0$ almost everywhere, $f\ne0$, and
\[
       \|(-\Delta-1)f_j\|_{H^{-1}(Q_j)}
         +\|(-\Delta-1)g_j\|_{H^{-1}(Q_j)}\longrightarrow0.         \tag{W2}
\]
Here the dual norm tests only $H^1_0(Q_j)$. All functions are real.

**Conclusion.** There is a nonempty open angular cap $D$ compactly within the upper hemisphere such that $g$ vanishes almost everywhere in the whole cone of directions $D\cup TD$. This works simultaneously for finitely many limits $g$ satisfying these hypotheses with the same $f$. In particular two such disjoint limits cannot each have positive $L^2$ mass on every paired upper cone.

## 2. Excluding overlap along the same rays

Use the radial norms
\[
   A_I(u)(\omega)=\left(\int_I |u(r\omega)|^2 r^2\,dr\right)^{1/2},
   \qquad A(u)=A_{(0,L)}(u).
\]
The map is $1$-Lipschitz from $L^2(B_L)$ to $L^2(S^2)$ by the norm inequality in each radial fiber. On $H^1$ it satisfies
\[
       \int_{S^2}|\nabla_\omega A_I(u)|^2
                      \le L^2\int_{B_L}|\nabla u|^2.               \tag{W3}
\]
Indeed the angular derivative of a Hilbert norm has modulus bounded by the Hilbert norm of that derivative, and $|\nabla_\omega u|\le r|\nabla u|$. This follows first for smooth data by regularizing the norm at zero, then by approximation and weak lower semicontinuity. In particular all the angular weights below are uniformly bounded in $H^1(S^2)$.

Suppose $A(f)A(g)>0$ on a positive-measure set of directions. For almost every such direction the radial representatives are continuous and locally $H^1$ on $0<r<L$. They are nonnegative and do not overlap. By choosing one positive point of each and splitting each of their disjoint small intervals, then passing to a countable family of rational subintervals, we can fix four nonempty intervals with strict gaps
\[
                 I_1<I_2<J_1<J_2\Subset(0,L)
\]
such that $A_{I_1}(f), A_{I_2}(f), A_{J_1}(g), A_{J_2}(g)$ are all positive on the same set of directions of positive measure. We may interchange the two functions in this argument. Choose a smooth radial $\eta$ compactly supported in $(\sup I_1,\inf J_2)$, equal to one on the full interval from $\inf I_2$ to $\sup J_1$, with $0\le\eta\le1$. Put
\[
       \zeta_j=\min(1,A_{I_1}(f_j), A_{J_2}(g_j)),\qquad
       \psi_j(r\omega)=\eta(r)\zeta_j(\omega).
\]
Then $\psi_j$ is uniformly bounded in $H^1(\mathbb R^3)$ and by one in $L^\infty$, and converges strongly in $L^2$ to the analogous $\psi$. The fixed annulus of support is separated from the radial origin.

**Why $\psi_j$ is an admissible cutoff.** A claim of almost-everywhere support in the domain would not by itself establish $H^1_0$ membership. For each fixed $j$, approximate $f_j,g_j$ by smooth functions compactly supported in $Q_j$ in the $H^1$ norm and form the same weights $\psi_{j,k}$. The two supports of the approximants are compact in $Q_j$. For every direction in the closure of the set where the angular minimum is positive there are two points of those supports at radii in $\overline I_1,\overline J_2$. This follows by taking convergent subsequences in the two compact sets. The full radial segment between the points belongs to $Q_j$ by its ray-interval property. Thus the entire closed support of $\psi_{j,k}$ is a compact subset of $Q_j$. The functions are in $H^1_0(Q_j)$ by ordinary interior approximation, converge strongly in $L^2$ and are bounded in $H^1$. Weak closedness gives $\psi_j\in H^1_0(Q_j)$. For every fixed $\delta>0$ the same conclusion holds for
\[
                         v_j=\frac{\psi_j^2}{f_j+\delta}.
\]
Indeed use $\psi_{j,k}$ in place of $\psi_j$ with the same denominator, and pass by weak closedness again. The bound for $v_j$ in $H^1$ is $C(\delta^{-1}+\delta^{-2})$, uniform in $j$, by nonnegativity and the product and Lipschitz chain rules.

Testing (W2) with $v_j$ at fixed $\delta$ gives
\[
 \int \psi_j^2 |\nabla\log(f_j+\delta)|^2
        +\int \frac{f_j}{f_j+\delta}\psi_j^2
     =2\int \psi_j\nabla\psi_j\cdot\nabla\log(f_j+\delta)+o_j(1).
\]
Consequently the limit superior of the first integral is at most $4\sup_j\|\nabla\psi_j\|_2^2$, independently of $\delta$. On the fixed annulus $\log(f_j+\delta)$ converges strongly in $L^2$ and weakly in $H^1$ for each fixed $\delta$. Multiplication of its gradients by $\psi_j$ converges weakly in $L^2$ to $\psi\nabla\log(f+\delta)$, first testing against bounded functions by strong $L^2$ convergence of the cutoffs and then using density. Thus
\[
                \int \psi^2|\nabla\log(f+\delta)|^2\le C           \tag{W4}
\]
for every $\delta>0$. There is no passage to small $\delta$ before the moving-domain residual has disappeared.

On each of the chosen almost-everywhere regular rays, the limiting $\zeta$ is positive. The limiting $f$ is positive at some point of $I_2$ and zero at some point of $J_1$ because $g$ is positive there. The one-dimensional fundamental theorem and Cauchy-Schwarz show that the radial derivative squared of $\log(f+\delta)$ integrated between these points tends to infinity as $\delta\downarrow0$. On this intervening interval $\eta=1$ and $r^2$ is bounded below. Fatou along $\delta=1/n$ contradicts (W4) on the positive-measure set. No measurable choice of the two points is needed, since the integral on the entire fixed intervening interval diverges for each such ray. This proves
\[
                 A(f)A(g)=0\quad\text{a.e. on }S^2.               \tag{W5}
\]
Also $A(f)(\omega)A(g)(T\omega)=0$ almost everywhere by (W1) at every $j$ and strong $L^2$ convergence of both angular factors. This second conclusion uses (W1), not just the ray-interval test.

## 3. The correct one-sided inequality through moving walls

The limit $g$ extended by zero satisfies $(-\Delta-1)g\le0$ on $\mathbb R^3$ distributionally. To check this with the given dual norms let $\varphi\in C_c^\infty(\mathbb R^3)$ be nonnegative, $b_\delta(s)=\min(1,\max(0,s/\delta))$ and $B_\delta(s)=\int_0^s b_\delta(u)\,du$. Test the residual of $g_j$ with $\varphi b_\delta(g_j)$, in $H^1_0(Q_j)$ and bounded there for fixed $\delta$. Dropping the nonnegative term $\int\varphi b_\delta'(g_j)|\nabla g_j|^2$ gives
\[
                  \int \nabla B_\delta(g_j)\cdot\nabla\varphi
                         \le \int g_j\varphi+o_j(1).
\]
Integration by parts against $\varphi$ and strong $L^2$ convergence give this inequality for $B_\delta(g)$ and $g$. Let $\delta\downarrow0$ by nonnegativity. This proves the subsolution claim without any estimate of the distributional residual of $g_j$ across the moving boundary.

## 4. A single positive direction gives a cap for all the other modes

Let $F=A(f)$ and $G=A(g)$. Pick a Lebesgue point $\omega_0$ of $F,F^2$ inside the upper hemisphere with $F(\omega_0)=c>0$. In geodesic polar coordinates $(s,\theta)$ about $\omega_0$, as $h\downarrow0$,
\[
 \frac1h\int_h^{2h}\int_0^{2\pi}
         \left(|F(s,\theta)-c|^2+|\partial_\theta F(s,\theta)|^2\right)
                                                      d\theta\,ds=o(1).
\]
For the first term use the Lebesgue point estimate on the cap of radius $2h$ and $\sin s\asymp h$ on the annulus. For the second use absolute continuity of the integral of the angular energy, which includes $|\partial_\theta F|^2/\sin s$ against $ds\,d\theta$. Therefore for arbitrarily small $s_*\in[h,2h]$ the circular $H^1$ norm of $F-c$ is arbitrarily small. Choose $s_*$ among the simultaneous almost-everywhere good sections for $F,G,G\circ T$ and (W5) with its rotated version. The one-dimensional Sobolev inequality on the unit parameter circle gives $F\ge c/2$ there in the continuous representative. It follows that $G$ and $G\circ T$ vanish almost everywhere on this circle.

For clarity, the section may also be taken to represent the lateral Sobolev trace of $g$ on the two cones of directions of angular radius $s_*$ about $\omega_0,T\omega_0$. On each compact radial annulus away from the origin and polar coordinate singularities the $H^1$ representative as a function of $s$ with values in the other variables' $L^2$ is continuous, its sections equal the traces and they agree with the Fubini sections for almost every $s$. Equivalently approximate by smooth functions in the product charts. Use countably many annuli and the two rotations. The zero radial norm for $G$ or $G\circ T$ at the selected section therefore gives zero lateral trace of $g$. The vertex has surface measure zero.

Let $K$ be either open solid cone. Since $s_*<\pi/2$ its boundary is a Lipschitz graph even at the vertex. The zero trace implies $g\,\mathbf1_K\in H^1(\mathbb R^3)$, with gradient the restriction of $\nabla g$ extended by zero. This function is nonnegative and compactly supported, so by nonnegative mollification it is an admissible test in §3. We obtain
\[
                 \int_K |\nabla g|^2\le \int_K g^2.
\]
On the other hand $g\,\mathbf1_K$ is supported in a slab of width $2L\sin s_*$ along a direction perpendicular to the cone axis. One-dimensional Dirichlet Poincaré on parallel lines gives
\[
                 \int_K g^2\le
                     (2L\sin s_*/\pi)^2\int_K|\nabla g|^2 .
\]
Choose the section so small that the factor is below one. This proves vanishing on both cones. The same section can be used for finitely many $G$ and rotated copies by intersecting their sets of good sections before choosing it. This argument uses a fixed exterior radius, with no need for a positive lower radial bound or for uniform regularity constants of the moving walls.

## 5. Finite bottom clusters and a real quadrature

Suppose the first Dirichlet eigenvalue on $Q_j$ tends to one. Along a subsequence the first $d\ge1$ eigenvalues tend to one and the next is separated above one by a fixed gap. Indeed domain monotonicity against $B_L$ uniformly bounds the number below two. Pass to limits in that fixed finite list as needed, allowing divergent eigenvalues. Take a real orthonormal basis of the first $d$ modes for each $j$, and pass to weak $H^1$ and strong $L^2$ limits of all their zero extensions. The strong limits are orthonormal. Let $V$ be their real span and $P_j$ the projection onto the first $d$ modes in $Q_j$.

The space $V$ is closed under absolute values. For any fixed coefficient vector let $v_j$ be its combination in the moving bases, $v$ the limit. The gradient norm and the $L^2$ norm are unchanged by taking the absolute value of the real function. Hence
\[
  \|\nabla |v_j|\|_2^2-\lambda_{1,j}\|v_j\|_2^2=o(1),
  \qquad
  \|(I-P_j)|v_j|\|_{H^1_0(Q_j)}=o(1).
\]
For the second assertion expand in the Dirichlet basis and note that $\lambda_{l,j}-\lambda_{1,j}\ge c(1+\lambda_{l,j})$ for all $l>d$ and large $j$. Thus $|v|\in V$ by the converging bases, and also $(-\Delta-1)|v_j|\to0$ in $H^{-1}(Q_j)$ by that $H^1$ estimate and the cluster convergence. In particular any normalized nonnegative element of $V$ admits a nonnegative approximating sequence satisfying (W2).

Here is a direct finite-dimensional decomposition. Let $v_i$ be the limiting basis, $W=\sum_i |v_i|\in V$, and form $v_i/W$ on $\{W>0\}$. These normalized functions generate a space of dimension $d$ under the identification $v\mapsto v/W$, containing constants and closed under modulus, maxima and minima. Each function in this space has at most $d$ essential values. Otherwise choose $d+1$ ordered distinct essential values and $d+1$ thresholds, the first below the smallest and the others between successive values. The positive parts above the thresholds are linearly independent by triangular evaluation at the essential values. This evaluation is valid for an almost-everywhere identity because the tested piecewise linear functions are continuous. Take the finite joint partition by the values of all $v_i/W$, retaining positive-measure cells. The indicator of each cell belongs to the normalized space by piecewise linear separation of each finite value set followed by a minimum. Multiplying back by $W$ and normalizing gives a disjoint nonnegative basis of $V$.

Pick one such basis member $f$ and apply §§2–4 to all the others. The restriction of $V$ to the resulting paired cone has dimension at most one. Thus for **any two** real limits in $V$ some nonzero real pair of coefficients gives a linear combination vanishing on that cone. For $d=1$ this is automatic. To use this with physical fields the mass statement must apply to all nonzero real coefficient pairs, not just the two original projections separately. Also one must establish that the two relevant limits lie in $V$, for example by strong $L^2$ approximation by the moving cluster. These two inputs do not follow just from a spectral gap or from disjointness of the two moving chambers.

## 6. Failure if only spatial disjointness is retained

There is a concrete counterexample to weakening (W1) to spatial disjointness for abstract open sets. Take two disjoint radial intervals $(a_i,b_i)$ above $\sqrt6$, one strictly beyond the other. Choose each length so the first Dirichlet eigenvalue of $-d^2/dr^2+6/r^2$ on that interval equals one. This is possible starting at either $a_i>\sqrt6$ by continuity in length, the Dirichlet lower bound for short intervals and the sine test for long ones. Let $u_i>0$ be the corresponding one-dimensional first modes. Use the first interval on directions $\omega_Z>0,\omega_X>0$, the second on $\omega_Z>0,\omega_X<0$, with no other points. The resulting open set has one interval on each nonempty ray and is spatially disjoint from its half-turn. It is not a half-turn difference of the required star graphs.

The two separate functions $r^{-1}u_i(r)|\omega_X|\omega_Z$ on their respective components, zero on the other, are nonnegative disjoint eigenfunctions with eigenvalue one. Indeed $\omega_X\omega_Z$ is the degree-two spherical harmonic with angular eigenvalue six, and each component has the correct zero trace. Normalize and use constant sequences. Each has positive mass on every nonempty paired upper cone because the half-turn interchanges the two angular quarter-spheres. This does not affect the genuine star-graph application, where (W1) is automatic. It locates exactly why rotating the cap argument requires the angular version.
