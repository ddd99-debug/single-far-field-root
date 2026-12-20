# Two independent shapes and distributional control costs

HM author corollaries of the analytic-density theorem in mirror-phase-rigidity.md, with its proof of Facts I and II in mirror-phase-estimates.md. These conclusions are for a **fixed** legal problem, with no changes of illumination.

## 1. Full far fields

For two legal obstacles $A,B$ suppose the unbounded common exterior $E$ has a relatively open patch $\Gamma$ of $\partial A$ missing $\overline B$, exposed to $E$, with no nonempty open real analytic piece. The roles of the bodies can be interchanged. Then the real-linear map
$$
 (\lambda,H_A,H_B)\longmapsto
 \lambda(F_A-F_B)+F_A'[H_A]-F_B'[H_B]                            \tag{C1}
$$
is injective for real $\lambda$ and arbitrary smooth real normal velocities on the complete walls. In particular even **independent** real first-order shape changes of both bodies cannot cancel the fixed pure-plane difference exactly.

Indeed, the true shape derivatives $V_{H_D}$ are outgoing with boundary value $-H_D q_D$, $q_D=\partial_\nu U_D$. This Eulerian condition follows by pulling a smooth deformation, equal to identity off a large ball, back to the fixed exterior. The weak problem truncated at a sphere with exact outgoing operator is invertible at zero, so its inverse depends differentiably on the deformation by operator perturbation. The material derivative has zero trace. Subtracting the deformation velocity dotted with the physical gradient gives the stated Eulerian trace. At each fixed interior point differentiation gives the homogeneous Helmholtz equation, and outside the deformation region the outgoing condition is unchanged. The far field of the derivative is the derivative of the far field by representation on a fixed enclosing sphere.

Zero output in (C1) makes $\lambda U_A+V_{H_A}$ and $\lambda U_B+V_{H_B}$ equal on $E$ by the common incident term, Rellich and continuation. The latter field $Y$ is analytic through $\Gamma$ and has trace $-H_A q_A$ there. Theorem (P1) now gives $Y=0$ on $E$ and $\lambda=0$. Both derivatives vanish on their full own exteriors. Each $H_D$ vanishes since the corresponding true pressure cannot vanish on a nonempty open wall patch. No equality in any bounded common-fluid component is needed.

## 2. The control price on every fixed negative Sobolev scale

Let $N\ge0$ be any fixed integer. For the mirror experiment of (P2) at an eligible $A$, let $P$ be a nonempty visible open plane patch and fix $|\eta|=1$. If smooth real $H_j$ satisfy
$$
       \mathcal L(A)+\mathcal L'(A)H_j\longrightarrow0
                                  \quad\text{in distributions on }P,
$$
then
$$
             \|H_j q_A\|_{H^{-N}(\partial A)}\longrightarrow\infty .
             \tag{C2}
$$
In particular $\|H_j\|_{H^{-N}}\to\infty$ as well. For (C1) with $\lambda=1$, convergence of the entire output to zero even in distributions on the sphere implies
$$
        \|H_{A,j}q_A\|_{H^{-N}(\partial A)}
            +\|H_{B,j}q_B\|_{H^{-N}(\partial B)}
                           \longrightarrow\infty .                  \tag{C3}
$$
For the two-shape claim it suffices that the first body's boundary load is pointwise a real multiple of its true pressure on $\Gamma$. The second load can be any smooth complex load. The norms in (C2)–(C3) measure the actual Dirichlet data of the outgoing corrections. Multiplication by a fixed smooth pressure is bounded on these spaces. No frequency cutoff, upper bound on the control dimension, or spectral assumption is used.

Here are the analytic details needed for the limiting argument. In a smooth own exterior $G_D$ use the outgoing Dirichlet Green function $G(x,y)$, equal to the outgoing free fundamental solution $\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)$ plus the outgoing solution in $y$ of boundary value $-\Phi_k(x-\cdot)$. At $x\in G_D$ write $t=\operatorname{dist}(x,\partial D)$. For $0<t<1$,
$$
       \|\partial_{\nu_y}G(x,\cdot)\|_{H^N(\partial D)}
                                      \le C_N t^{-N-4}.            \tag{C4}
$$
Indeed up to order $N+2$ derivatives of the free kernel on the wall are bounded by $C_N t^{-N-3}$. The Dirichlet correction with boundary data $f$ has $H^{N+2}$ norm near the wall bounded by $C_N\|f\|_{H^{N+3/2}(\partial D)}$. For this fixed-problem estimate use the $H^1$ bound by a trace lifting and the inverse truncated problem, then local smooth-boundary elliptic estimates in nested neighborhoods and the trace theorem for the first derivative. For the inverse at a large sphere, the outgoing multiplier on order $l$ is $k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)=-(l+1)/R+O(1)$ at fixed $kR$. The form is a compact perturbation of the coercive form with a positive mass and positive boundary multiplier $(l+1)/R$. The fixed direct problem has trivial kernel by radiation uniqueness. These arguments give (C4) with room in the exponent. On compact subsets away from the wall the same estimates apply after any fixed number of differentiations in $x$, using the differentiated free boundary data.

Let smooth complex Dirichlet loads $g_j$ have bounded $H^{-N}$ norm and $V_j$ be their outgoing solutions. With $\nu$ pointing into the own fluid, Green's formula gives
$$
              V_j(x)=\int_{\partial D}g_j(y)\partial_{\nu_y}G(x,y)\,dS_y .
$$
This is a bilinear pairing. Along a subsequence $g_j\rightharpoonup g$ in $H^{-N}$. The formula and (C4) give convergence with all derivatives on interior compact sets to a Helmholtz solution $V$ and the uniform bound
$$
                 |V_j(x)|+|V(x)|\le C_N t^{-N-4}.
$$
Representation outside a fixed sphere from the converging Cauchy data there gives an outgoing limit and convergence of the far fields with all derivatives. This argument can also be used to define the interior solution and its outgoing tail for any $H^{-N}$ load by smooth approximation.

The local trace issue for these potentially singular limiting fields matters. **If the limit $V$ is smooth from inside up to an open wall patch, then its ordinary trace there is $g$ in distributions.** To prove this fix any compactly supported smooth wall test $\phi$ on the patch. Choose a smooth test $\psi$ on the fluid closure supported very near that compact support, with
$$
 \psi|=0,\qquad \partial_\nu\psi|=\phi,\qquad
 (\Delta+k^2)\psi=O(t^{N+6})
$$
near the wall. In smooth inward-distance coordinates the equation has coefficient one on the second normal derivative. Starting with the two prescribed jets, choose successive normal jets recursively to kill all coefficients of the residual through degree $N+5$. A finite Taylor polynomial with smooth cutoff equal to one near the patch gives the test. All coefficient functions remain supported over the chosen compact support. Then
$$
       \int_{G_D} V_j(\Delta+k^2)\psi\,dx=-\langle g_j,\phi\rangle .
$$
The stated bound makes passage to the limit valid by dominated convergence. Using the ordinary Green formula once again for the smooth local limit identifies its trace. This proof uses no trace continuity from merely interior smooth convergence.

To prove (C2), assume a bounded subsequence and take $g_j=-H_j q_A$. The limit satisfies $[g,q_A]=0$ distributionally. Put $W=U_A+V$. The projected residual gives the exact projected equality for $W$ on $P$ by interior convergence, hence $W=W\circ M$ in $E$ by the outgoing difference argument. On the nowhere analytic exposed patch the right-hand field $Y=W\circ M$ is analytic across that patch. Thus $V=Y-U_A$ is smooth up to the wall locally and the trace assertion applies. We obtain $Y|=g$ and $[Y,q_A]=0$ pointwise there. This contradicts (P1) since the plane coefficient of $Y$ is one. For (C3) take both weak limits. The far-field convergence gives equality on $E$ of the two limiting totals, and the comparison total from $B$ is analytic across $\Gamma$. Exactly the same trace argument and (P1) give the contradiction. Since every bounded subsequence is impossible, the divergences follow for the full sequences.

## 3. Finite tests at a prescribed budget

For each fixed $N$ and budget $R<\infty$ there exists a real $\phi\in C^\infty_c(P)$ giving strict separation
$$
   \left|\langle\mathcal L(A),\phi\rangle\right|
       > \sup_{\|Hq_A\|_{H^{-N}}\le R}
          \left|\langle \mathcal L'(A)H,\phi\rangle\right|           \tag{C5}
$$
over all smooth real $H$. In fact take all loads $g$ in the $H^{-N}$ ball satisfying $[g,q_A]=0$ distributionally on the tested exposed patch. This is a convex symmetric weakly compact subset of the real Hilbert space of complex loads. Its image by the real projected outgoing response is compact in the weak distribution topology since pairing with any compactly supported plane test is a bounded linear functional on the loads by the Green representation. The target $-\mathcal L(A)$ is outside this compact convex set by the same trace proof. A finite collection of real test pairings already separates the point from the compact set in the sense that the projected point is outside the finite-dimensional image, by the definition of the weak topology. Strict finite-dimensional separation and symmetry give (C5) by one real linear combination. The same argument on the observation sphere, using both real components of the complex data, gives separation at any fixed combined budget in (C3). In this case one may use finitely many spherical harmonic coefficients since they separate smooth far fields and each coefficient is continuous on the compact load ball in the weak topology.

This price is qualitative. It does not give a rate as a cutoff grows, or a single test separating all budgets simultaneously. It is a fixed-center obstruction to bounded linear corrections. It places no uniform restriction on a sequence of different bodies unless the needed compactness and hypotheses at the limiting geometry are proved separately.

## 4. Loss across adjoining orders and the separated annulus

The divergence at all fixed orders also has a concentration statement. Denote the norm in (C2) or the sum in (C3) by $R_{N,j}$. Under the corresponding hypothesis with **real** velocities on the full walls,
$$
                R_{N+1,j}=o(R_{N,j})\qquad(N\ge0).
$$
In fact divide the loads by $R_{N,j}$, which tends to infinity. Every weak $H^{-N}$ limit gives a homogeneous projected solution, or equal far fields of the two outgoing responses, with plane coefficient zero. The preceding trace argument and (P1) force the comparison field to vanish on $E$. By continuation the responses vanish on their own exteriors. Applying the trace argument on each whole wall now gives zero for all limiting loads. Thus the normalized loads converge weakly to zero and compact Sobolev embedding gives strong convergence at order $-N-1$. This is a statement about distributions of the pressure-weighted corrections. It does not quantify the cutoff index at which a given lower bound first appears.

For the separated annulus (F14) of mirror-full-real.md the same proofs of (C2) and (C5) apply even though its nonanalytic ring alone does not supply a nowhere analytic open face. The one change is the final obstruction to the comparison field. On the open tested side $Y=W\circ M$ is analytic, and $V=Y-U$ is smooth up to each compact subpatch. Hence (F2) holds there by the same trace argument. The entire reflected ring is a compact subset of the own fluid, so $W$ is analytic in its neighborhood, exactly what §7 of that manuscript needs. This version requires no extension of the limiting load through the original ring.

