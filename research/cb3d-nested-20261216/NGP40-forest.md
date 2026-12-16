# NGP40-02. Proper nested annuli with exact positive terminal prices and almost everywhere acyclic incidence

This is a countertest to a **counting argument**. It is not a counterexample to N. No Helmholtz field or physical Cauchy data are assigned. Start from N68, keeping its variables $a,b$ and $x=1/a,y=1/b$ with its reflection convention. In the physical variable the removed core is the closed unit disk. The Green function of the exterior with pole at infinity is $-\log|x|$ on the inverse disk. For any finite number $m$ one can make the choices in N68 so that the following additional facts hold.

* On each annulus the actual minimum of the two projected Green functions is the minimal Dirichlet potential of the positive central real charge, of mass exactly $4\pi$. All terminal prices in NGP40-01 are positive on dying ends. Each terminal leg meets the charge comparison, with the larger price exactly one at every joint point.
* Outside a null set on both angle circles the joint incidence graph is a forest, even after taking all finite words into account. Ordinary marks are unique. In particular every finite nonempty graph with $n$ vertices and $a$ ordinary marks satisfies $e+a\le 2n-1$. The same acyclicity holds over terminal Brownian path germs with the conformal time change.
* The summed incoming charge is $4\pi m$, with exactly two real ovals and $8\pi$ for $m=2$, and exceeding $8\pi$ for $m>2$. For two ovals the active multiplicities in the simple inner, intermediate and outer regions are precisely two, one and zero for either coordinate.

Thus even with actual conformal clocks, an exact price potential, finite degrees, a smooth one-sheet core, the involutions and nested real initial supports, the finite inequalities of N256 do not by themselves give an integrated upper bound of $8\pi$ on this diagram class. This does not disprove a bound using additional hypotheses on the analytic field identities.

## 1. The potential and its terminal prices

Write $u(s,t)=\Re f(s+it)$ for the N68 function with one choice of $L,g$. Then $g_x=u(s,t)$ and $g_y=u(-s,t)$, by reality of the Fourier coefficients. On the left half $-L<s<0$ one has $g_y-g_x>0$: the difference is harmonic, zero on $s=0$ and nonnegative, somewhere positive, on $s=-L$. The right half has the reversed sign. Hence
\[
  v=\min(g_x,g_y),\qquad -\Delta v=2u_s(0,t)\,dt\ \text{on }s=0 .
\]
The function $v$ vanishes on both ends, the derivative in the formula is positive by N68, and the integral of the derivative is $2\pi$ by the linear Fourier term. Thus this is precisely the minimal potential from the central real charge. In particular no extra source is placed at a nonreal tie. On the left half the first projection is injective all the way up to $s=0$: $f(\zeta)=L+\zeta+O(Le^{-L})$ in $C^1$ there, so the periodic lifts are injective by integration on straight segments and the exact period. Its image is the collar between the real oval and the core circle by the two boundary values and univalence. Reflection gives the right-half statement. This proves the active counts for two ovals. The proper parametrizations do not create repeated components: each annulus has ordinary boundary arcs with a unique parameter preimage and regular local inverse, by N68. Compactness of the closed annulus excludes a second inverse accumulating there. Thus the generic degree on its normalized image is one, and distinct annuli cannot share that image.

At a left joint point the positive inward derivative of $g_x$ is $(\psi^-)'(t)$, that of $g_y$ is $-(\psi^+)'(t)$, in the notation of N68. The difference of the latter and former is positive by the boundary point lemma for $g_y-g_x$. Consequently
\[
                 r_x=1,\qquad
                 r_y=\frac{(\psi^-)'(t)}{-(\psi^+)'(t)}\in(0,1).
\]
These limits hold on open joint intervals, by smooth harmonic vanishing there. Endpoints of such intervals have zero exit measure. The right boundary interchanges the roles, and at ordinary points the unique dying price is one. The change of angle has Jacobian $1/r_y$ on the left joint intervals. In particular its unsigned edge cost is just $(\psi^-)'(t)\,dt$. Adding the ordinary cost gives $2\pi$ on each end of each annulus, in exact agreement with the initial mass. The projected spherical lifetimes are finite by smooth bounded derivatives on the compact annulus and the finite exit time from its strip. The positive-angle part between the two ends causes no ambiguity in a Brownian tail, since each projection has a regular inverse near every applicable point.

## 2. Generic absence of finite cycles

Use $L_j$ and the two small supports about $\pm\theta_j$ as in N68 with strict gaps in its exclusions. Perturb each smooth even $g_j$ by small smooth even functions of integral zero supported in a fixed smaller closed pair of intervals with interior where $g_j>0$. The space of such variations is a closed linear subspace of the smooth functions, with the topology of uniform convergence of every derivative. Restrict the finite product of these spaces to a sufficiently small open neighborhood so positivity, the exact original supports, disjoint ordinary marks and the N68 exclusions persist. This is a Baire space.

Fold both angle circles into one interval $[0,\pi]$, using distance modulo $2\pi$ to $\pi/2$ on the first and to $-\pi/2$ on the second. At a joint incidence on either boundary the resulting edge is
\[
       s_j(t)=\psi^-_j(t)\ \longrightarrow\
       q_j(t)= \operatorname{dist}(\psi^+_j(t),2\pi\mathbb Z),
                        \qquad 0<t<\pi .
\]
Here $s_j$ increases diffeomorphically from $0$ to $\pi$, by oddness and the small derivative perturbation. Only open gaps outside the support of $g_j$ are used for $t$. Remove endpoints and points mapping to $0,\pi$. On each fixed sign and integer branch the two entries are real analytic with nonzero derivatives: the first series is analytic across the full real line, and the second is analytic on gaps by reflection. All the edge correspondences are thus local diffeomorphisms, with finitely many smooth pieces for each $j$ since $\psi^+_j$ is bounded and strictly decreasing on each gap.

We claim that generically there is no simple cycle through any specified rational interior root in this folded graph. This includes a loop and a cycle of two parallel distinct edges. For such a cycle the source parameter $t$ of every occurrence of a fixed $j$ is distinct: equality would give exactly the same directed edge, and the two opposite traversals of one edge are not a cycle. With the initial vertex fixed, continue around the cycle, using the designated local forward or inverse edge at each step. The return value varies differentiably under each smooth perturbation. For a variation $h$ of one $g_j$ the derivative of the return value is a sum over its occurrences of terms
\[
        A_i\,\delta\psi_j^+(t_i)+B_i\,\delta\psi_j^-(t_i),
                                     \qquad A_i\ne0 .
\]
Indeed for forward traversal at a fixed source one differentiates the target and subtracts the target-to-source derivative times the source variation. For backward traversal solve for the source by the inverse rule. Each subsequent edge multiplies this direct variation by a nonzero derivative; the sign of the folded target is fixed on the chosen piece.

That linear functional cannot vanish on all the allowed perturbations. For completeness, the $\delta\psi^-$ kernel on the small positive source interval is real analytic through the whole real circle by exponential decay. So is the part of $\delta\psi^+$ using $\coth(2nL)-1$. Its remaining kernel, up to a fixed nonzero multiple, is
\[
               \cot((t_i+w)/2)+\cot((t_i-w)/2)
\]
as a function of the integration variable $w$ on the positive source interval. This follows by summing the Abel series of $\sin(nt_i)\cos(nw)$ there. If the functional vanished, its even kernel would have to be constant on the interior of that interval by testing all smooth zero-integral variations. The analytic terms are holomorphic on a full strip about the real axis and the cotangents are meromorphic there. The identity theorem would force that constant off their poles as well. But each $t_i\in(0,\pi)$ is distinct for the chosen $j$, and $w=t_i$ carries its own simple pole with nonzero coefficient. This is impossible.

For fixed length, indices, traversal directions, sign and integer pieces, the finite composition from a fixed rational root is defined on an open set of the parameters. One can specify the particular gap as well, so that each required inverse is unique by monotonicity. Impose the open restrictions that intermediate vertices are different from one another and the start, and the traversed edges are distinct. On this open set equality of the final value with the start is relatively closed and by the variation calculation has empty interior. It is nowhere dense also in the full parameter neighborhood, since the boundary of that open set has empty interior. There are only countably many specified itineraries and rational roots. Choose parameters avoiding them all. Any simple cycle through a variable root with a fixed itinerary now occurs only at isolated zeros of a real analytic return equation on open intervals. Otherwise an identity on an interval would give a rational root as well. The roots of cycles are therefore countable. Delete them, the previously omitted endpoints and their entire saturations under the countably many words. This still deletes a countable set.

Unfolding does not introduce a cycle on the remaining set. Each folded edge with its given $j,t$ has exactly one incidence at a specified lift of its source vertex to either original angle circle, and exactly one at a specified lift of its target. This follows from the two exchanged boundary formulas and the two signs of $t$. Hence a nonbacktracking cycle would project to a nonbacktracking closed walk in the folded forest. For terminal path germs on the original circles, every incident regular local inverse maps the whole tail to its companion tail, with a unique reverse inverse. The same projection argument therefore excludes a cycle of path germs. Countably many deleted angles have zero harmonic measure.

## 3. What this test leaves available

Every finite forest has $e\le n-1$ and the ordinary marks are unique, so all the claimed finite inequalities follow. They hold even though the variation used to break identities leaves the total positive-price mass unchanged. The example does not evade R2362 or N82 under their **actual field** hypotheses. Indeed near much of the circle there are many strongly contracting inverse branches, and this construction has not supplied the actual traces, the nondegenerate differential alternatives or compatible incoming/outgoing normalization. Its purpose is to isolate a failure of passing from finite diagrams and clock alignment to total charge. It gives no physical counterexample, including for a mixed incident field.
