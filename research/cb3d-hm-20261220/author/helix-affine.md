# The affine price at the exposed ends of the same finite apparatus

HM author proof. We test (10) using the actual shape derivative and the unit plane. We do not use a Mellin extrapolation, a finite-dimensional model of the unknown velocity, or an assumption about the zero set of the center's pressure. This gives a quantitative obstruction even on smooth perturbations for which no nowhere-analytic patch is specified.

## 1. Statement

Use the assemblies of helix-global.md, including optionally the reconnection of helix-tunnel.md, with centers in the stated separated cone and (DC1). The central body, control region, cone margin, $k,a$ and cloud count ratio are as there. Use one of the small fixed radii in the reconnected case. There is a fixed $T$ enclosing all the central material and crossings of the original housing. Outside $|X|=T$ all the actual material $A$ lies strictly in $x<-c$ for fixed $c>0$, and the mirror appendage lies in $x>c$. Take $T$ also large enough to use a fixed free half-annulus on the positive side. These choices are possible by the routing in mirror-tree.md.

Write $q_A$ for the true pressure and $V$ for the outgoing Eulerian shape derivative with trace $-h q_A$ for a real smooth normal speed. Let $W=U_A+V$. For **every** fixed integer $D>0$, for all sufficiently large cloud scales $R$, sufficiently thin connections and sufficiently small subsequent smooth changes, any exact affine cancellation of (8) on an open visible patch for one fixed unit phase requires
$$
 \|W-p\|_{L^2(T<|X|<T+4,\ x>0)} > R^D,\qquad
      \inf_{B\cdot\nu=h}\|B\|_{W^{1,\infty}(\mathbb R^3)}> R^D .    \tag{Y20}
$$
Here take smooth real ambient velocity extensions $B$ on the whole space. The constants in this proof permit either inequality with an additional fixed factor on the right. As usual the bore is selected after the tree. The estimates hold uniformly in the central control family, including changes with very large higher derivatives. Thresholds can be imposed for successively larger finite $D$ along a diagonal sequence. This is not an infinite lower bound for a fixed member.

Both statements concern actual scattering. The second norm is a cost of smoothly moving the full physical material. It does not measure the size of the two unrelated complex inputs in a frozen wedge. One also has a separate absolute exclusion for members with a nowhere-analytic exposed patch by mirror-phase-rigidity.md. Such perturbations can be imposed away from all controlling supports.

## 2. One sphere

Let $\xi$ be measured from the center of a single ball of radius $a$, let $p_0(\xi)=e^{ikd\cdot\xi}$ and let $q_0$ be the pressure for this true plane and that ball. Take $[u,v]=\Im(\bar u v)$. First,
$$
                           [p_0,q_0]\not\equiv0 .
$$
Indeed the outgoing solution is minus the single layer with density $q_0$ and kernel $e^{ik|\xi|}/(4\pi|\xi|)$. This follows by extending the total by zero in the ball and taking the distributional equation for the extended total minus the plane. With outward normal of the solid, the FF4 amplitude is $-\int e^{-ik\omega\cdot \xi}q_0(\xi)\,dS$. Alternatively Green's identity inside a large sphere for the scattered correction $v_0$ gives
$$
 \frac{k}{16\pi^2}\int |F_a|^2\,d\omega
    = \Im\int_{|\xi|=a}\overline{v_0}\partial_\nu v_0
    =-\Im\int_{|\xi|=a}\overline{p_0}q_0 .
$$
Here the plane has zero net imaginary flux. The left side is strictly positive by Rellich and the nonzero plane trace.

Fix $v\in S^2$ not parallel to $d$. For each finite degree $m$, let $\mathcal P_m$ be the complex polynomial restrictions to the sphere through that degree, with norm the surface $L^2$ norm. For real $\lambda$ and $P\in\mathcal P_m$ the real-linear map
$$
  (\lambda,P)\longmapsto
     [\lambda p_0+e^{ik v\cdot\xi} P(\xi),q_0(\xi)]
                          \big|_{\text{open hemisphere}}            \tag{Y21}
$$
is injective. Indeed all factors are analytic there and on the full sphere by helix-global.md §2. At any nonpolar latitude with $q_0\ne0$, this pressure and $p_0$ are constant around the axis $d$ by rotational covariance. Parametrize the longitude by $\zeta=e^{\mathrm i\ell}$ rotating the transverse frame toward $v$. The zero determinant says that the sum of a constant and the two exponentials
$$
               e^{\pm \mathrm i b(\zeta+\zeta^{-1})}
$$
multiplied by Laurent polynomials is zero, with $b\ne0$ real. These functions extend to the punctured complex plane and are independent over the Laurent polynomials. Let $\zeta$ go to infinity on the positive and negative imaginary rays and compare the growing exponential with the other terms. Thus $P$ vanishes on all such latitudes and hence identically. The flux identity gives $\lambda=0$.

On all hemispheres and all $v$ with $|v\cdot e_x|\ge\delta/2$ this map has a uniform positive lower bound on the unit sphere of the domain, by continuity of the Gram matrices and compactness. Multiplying both pressure and candidate field by the same unit scalar preserves the determinant. Also this bound persists when the pressure is close in $L^2$ on the hemisphere. Use a fixed basis of $\mathcal P_m$ at the original points and the perturbed pressure pulled back there. Replacing the field evaluated at the true points by its values at the original points is estimated separately below. This avoids a possible near-dependence among ambient polynomials vanishing on the exact sphere.

## 3. The field on a reflected free region

If $\mathcal L+\mathcal L'h=0$, the complete outgoing difference $W-W\circ M$ vanishes on $E$ by real Cauchy uniqueness there and outgoing flux at infinity as in (8). In particular it vanishes on a free strip about the visible plane outside the central ball. Reflect $W$ from the positive side to obtain a Helmholtz solution throughout $|X|>T$. Denote it by $\widetilde W$. Its difference from $p$ is outgoing by evenness on the free end. It agrees with $W$ in every part of $E$ outside the ball on the negative side, by the already proved equality. In particular on each exposed negative terminal patch
$$
                 [\widetilde W,q_A]=0                              \tag{Y22}
$$
by the actual trace (10), since reflection lands in the free positive own exterior. No assumption about $W$ inside an actual solid is used.

Suppose the first norm in (Y20) is at most $R^D$. Apply (DC6) with a radial cutoff changing in $T+1<|X|<T+3$ to $\widetilde W-p$. Its source on this fixed annulus has $L^2$ norm at most $C R^D$ by the interior gradient estimate and even reflection. For $X=X_j+\xi$, $|\xi|\le a+1$, set $r=|X_j|$, $v=X_j/r$. For any fixed integer $m'$ the free kernel has the expansion
$$
 \frac{e^{ik|X_j+\xi-\eta|}}{|X_j+\xi-\eta|}
 =\frac{e^{ikr+ik v\cdot(\xi-\eta)}}r
      \left(\sum_{l=0}^{m'}r^{-l}P_{l,v}(\xi-\eta)
                                      +O(r^{-m'-1})\right).
$$
Indeed expand the square root of $1+2r^{-1}v\cdot z+r^{-2}z\cdot z$ at $r^{-1}=0$, $z=\xi-\eta$. Removing the constant and linear distance terms in the exponential leaves an analytic series in $1/r$ with polynomial coefficients on bounded offsets. The expansion is uniform there with one fixed derivative. Take $m'=D+2$. After integration against the source, division by the phase $p(X_j)$, and restriction to the unperturbed local sphere this gives
$$
       p_0(\xi)+e^{ik v\cdot\xi}P_j(\xi)+o(1)
$$
in the uniform norm with $\deg P_j\le m(D)$ independent of $R,j$. We have made no smallness assertion for $P_j$. The full field gradient in the unit observation shell is $O(1+R^D)$ from the kernel. Hence the same formula holds pulled back from any perturbation with position error $\le R^{-D-2}$. Connections leave a hemisphere unchanged, and further perturbations can be made that small.

Use now (Y15) for the true **own** problem and the negative list. The $L^2$ pressure argument of helix-global.md §§3–4 applies to these negative hemispheres too. In the sum of squared norms the error from $p(X_j)q_0$ is $o(N)$, also after the connections and optional bore with sufficiently small thresholds. For the bore use the strong convergence on the unchanged leaf patches as in (Y18), followed by boundary regularity. In particular some negative hemisphere has pressure, after phase division, within $o(1)$ of $q_0$ in $L^2$. Apply the stable lower bound of (Y21) to that hemisphere with $\lambda=1$. The error from the omitted field is $o(1)$ in the determinant norm. This contradicts (Y22), even if $P_j$ has large coefficients. For uniformity one can argue by contradiction along any sequence $R\to\infty$ with the stated pressure and position errors. This proves the first assertion of (Y20).

## 4. Cost in a physical velocity norm

We show that on the positive half-annulus in (Y20)
$$
        \|U_A-p\|_{L^2}\le C,\qquad
        \|V\|_{L^2}\le C\|B\|_{W^{1,\infty}},                    \tag{Y23}
$$
where connection and perturbation thresholds may be further decreased at each fixed $R$. In the second bound normalize the extension to norm at most one. The need for a bound uniform in the thickness of the attachments is why we use an ambient derivative norm.

First use the disconnected own exterior. The incident germs have norm bounded at the center and $O(\sqrt N)$ in the direct sum at the balls by (Y15). Enlarge the central receiver to include a fixed annulus wider than the observation annulus, with an extra free margin. The same estimates hold on this larger fixed region since the separated source bounds are unchanged. Local smooth Dirichlet estimates give a bounded $H^2$ norm near the central wall and square sum $O(N)$ of squared $H^2$ norms near the balls. At the central wall use the small $C^2$ graph bounds. In particular the traces $-h q_A$ have bounded $H^{1/2}$ norm on the center and $O(\sqrt N)$ Hilbert sum on the balls. Indeed the unit ambient fields give uniformly Lipschitz scalar normal speeds on these original components and multiplication is bounded on $H^{1/2}$ by the difference quotient norm.

Solve the isolated outgoing Dirichlet problems for those traces on their respective components. Their free annular source norms of (DC6) have the same bounds, by trace lifting and the truncation inverses. Superpose these fields. Their **other-component** incident germs have size $O(1)$ at the center and $O(\sqrt N)$ on the ball list. To see this use (DC10) for the two central transfers. Between balls the same proof as (DC8) works for these arbitrary sources in a fixed annulus: use $L^2$ as source space, approximate the continuous operator-valued kernel by a partition of unity and apply (DC1). Even the Hilbert–Schmidt comparison with the scalar distances gives the needed boundedness here. To cancel the incident germs on all walls add the isolated scattering responses to them and their subsequent returns, solving the same two-block system as (Y15) with the new germ vector as the right side. The bounds remain $O(1)$ and $O(\sqrt N)$ by elimination. This gives exactly the outgoing solution with traces $-h q_A$ by uniqueness, bounded on the central free annulus. The proof also applies to Lipschitz $B$ by the same multiplier estimate.

For passage to the connected geometry fix $R$ first. Work on a fixed large ball with the full radiation map. By multiplying $B$ by a cutoff we may keep its values on all walls while setting it to zero near the outer sphere and on the positive observation half-annulus, increasing its norm by at most a uniform factor. This is possible because of the fixed separations. For a smooth motion $X\mapsto X+tB(X)$ the material derivative $\dot U$ of the pulled-back total solves, on the same fixed space with zero wall trace,
$$
 a(\dot U,v)=-\int
 \big\{[(\operatorname{div} B)1-DB-DB^t]\nabla U\cdot\nabla\bar v
                   -k^2(\operatorname{div} B)U\bar v\big\}.
$$
Here $1$ is the identity matrix, and $a$ is the unperturbed truncated form. This is direct differentiation of the determinant and inverse in the volume integrals. The incident load is unchanged. The Eulerian derivative is $\dot U-B\cdot\nabla U$, and equals $\dot U$ on the indicated observation set. For a limiting Lipschitz velocity on a fixed smooth member the formula still produces the stated Eulerian solution. Indeed smooth ambient mollifications converge uniformly and almost everywhere in first derivatives with a common bound. The right sides converge strongly for the fixed total by dominated convergence. The products with $\nabla U$ converge locally in $H^1$ up to the wall by the same argument and local $H^2$ regularity. The limiting Eulerian field therefore solves the equation with the stated trace and outgoing condition. The reasoning also holds for a $C^{1,1}$ limit graph using $H^2$ regularity and smooth ambient motions.

In each limiting step of helix-global.md §4 or helix-tunnel.md §2 the base totals converge **strongly** in the common truncated energy norm after zero extension and the separated chart changes. This follows from the real-part estimate by testing with the difference from strong recovery functions, since the right side is fixed and the limiting solution satisfies its limit equation. The inverses are uniformly bounded for this step at fixed $R$. Thus the pulled-back material derivatives are bounded there as well, uniformly in unit ambient velocities. On a subsequence the velocities converge uniformly on the truncation and weak-star in first derivatives. For each recovery test the integrals above converge to the ones at the limiting velocity: the product of the two gradients converges strongly in $L^1$ and the coefficient converges weak-star in $L^\infty$. When central charts vary in $C^1$, compose the velocities with these charts first and apply the chain rule, using convergence of the inverse Jacobians. It follows that every weak limit of the material derivatives solves the limiting material derivative equation. This implies strong volume convergence of the Eulerian fields on the observation half-annulus by compactness there.

Consequently the disconnected bounds with a fixed extra margin hold uniformly for sufficiently thin connections, by contradiction with a sequence violating those bounds at fixed $R$. The same conclusion holds at the next small smooth perturbation and bore steps, with one additional margin at each. Only the **limiting** estimate at the disconnected geometry needed to be uniform in $R$. This proves (Y23) and by the first assertion of (Y20) with $D+1$ proves the second.

The proof distinguishes two effects of the pure plane. Its amplitude in every local ball coordinate has modulus one and the same direction, so the true pressure is close on some leaf to the plane pressure there. A field reflected from the free side with only polynomial size would consist on that leaf of the original plane plus a bounded-degree polynomial times a wave in a direction outside its axis. The phase test excludes precisely this combination. Coherent additions from other prescribed incidences are not covered by that argument. This is a lower bound for exact affine cancellation, not a nonlinear inference from a failed Newton step.
