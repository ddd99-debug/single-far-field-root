# Eliminating the critical radius without any fixed core

The full three-dimensional Dirichlet experiment uses one plane with coefficient one. We give a uniform exclusion for the half-turn search, including free complex pressures, freely varying seam and unbounded angular derivatives. It applies even when every proposed common source sphere shrinks to a point. It does not assume that a source representation exists. This note strengthens [the two-cone test](waist.md). The key change at equality is to force a *real projection of the actual total*, rather than just an abstract eigenvector, into a separated spherical mode.

## Two versions of the result

Set $k=1$, $d=e_3$, $p=e^{iz}$ and $R(x,y,z)=(-x,-y,z)$. Use actual smooth positive radial graphs $A,B=RA$, distinct, with the transverse meeting curves of [the physical test](core.md), allowing a finite disjoint union of curves. No other contact set is needed. Radii are measured about the origin, which may be any point on the axis with respect to which this graph condition holds. An axial change of origin changes the incident by a common constant phase, which is removed on both sides. Take $Q=B\setminus\bar A$, $O=A\cup B$ and their outer interface $\Sigma=\partial B\cap G_A$. Denote by $Z$ the physical exterior total for $O$ extended by zero, and put $\beta=(\Delta+1)Z$. With $w$ an arbitrary complex Dirichlet mode at one on the full $Q$, including the zero vector, define
\[
 L=\Delta+1,\quad
 r(w)=(-L\widetilde w)|_\Sigma + R_*\big((-L\widetilde w)|_\Sigma\big),\qquad
       e=\frac{\|\beta-r(w)\|_{\rm TV}}{\|\beta\|_{\rm TV}+\|w\|_2}.       \tag{74}
\]
Tilde denotes zero extension. Both are actual measures. $\beta$ has positive norm since its outgoing potential is $p$ in $O$. The equal far-field case supplies $w=U_A|_Q$, $e=0$ by (1)–(2), componentwise on the necessity side. Thus a lower bound on (74) obstructs an exact search over **all** linear combinations of **all** real modes on **all** rooms. There is no assertion that a small measured far-field error would imply a small error in (74).

For $a\ge0$ use $b_l(a)$ for the first positive radial endpoint past $a$ at unit energy and angular degree $l$. For $a>0$ start the radial equation in [§6](waist.md) at $a$ with data $(0,1)$. At $a=0$ start with the regular solution $r j_l^{\rm sph}(r)$. The lower bound $a=0$ imposes no fixed common interior clearance.

* With no condition on the equator there are $\eta,c>0$ depending only on $a$ such that radii in $[a,b_2(a)+\eta]$ imply $e\ge c$.
* Fix also a compact zero-$H^1$-capacity set $K$ in the equatorial plane (in three-dimensional capacity). There exist $\eta,\delta,c>0$ depending only on $a,K$ such that radii in $[a,b_4(a)+\eta]$ and $Q\cap\{z=0\}\subset\{x:\operatorname{dist}(x,K)<\delta\}$ imply $e\ge c$. An empty cut is allowed.

In particular the critical radii at zero inner bound are the first spherical $j_2,j_4$ zeros, about $5.76,8.18$, respectively. The positive increments are not computed. All lengths are multiplied by $k$ before using the tests. A count of at least three modes on $Q$ and three on $RQ$ already precludes a transverse match up to the first threshold for ordinary disjoint rooms: there are only four strictly lower modes on the ball, and equality would force an analytic eigenvector supported in the union of the closed rooms, missing an open subset of the ball. Compare the frozen housing argument in native proof step 45-BT3, which allows hidden fluids. The new assertion here includes a **uniform increment past equality** and a normalized pressure separation even with no fixed core. The proof does not deal with hidden fluids.

## 1. Actual and approximate fields

Argue by contradiction with $b_j\to b_l(a)$ as upper bounds, $e_j\to0$ and, for the second version, cut distances tending to zero. All fit a fixed ball of radius $M$. In this section use $j$ only when needed.

The smooth star-shaped estimate is the multiplier identity in [§1](waist.md) and does not use $a$. By smoothing the maximum graph from above at each fixed geometry it also bounds $Z$ in $H^1$ locally uniformly in the sequence. For clarity, approximate the two-value maximum by replacing the absolute difference by the square root of its square plus $\epsilon^2$. Zero extension across the smooth wall gives bounded $H^1$ totals on any fixed ball. Convex truncation of real and imaginary parts gives a uniform bound on their pressure measures by local $L^1$ norms, as in the proof of (68). Any weak limit at fixed geometry is zero in $O$, has the required trace since $O$ is Lipschitz, solves the equation in its exterior and retains the plane plus an outgoing layer by weak convergence of the measures. This identifies it with $Z$ by exterior uniqueness. In particular
\[
 \|\beta\|_{\rm TV}\le C_M,\qquad Z=p-S\beta,\qquad
                 \|r(w)\|_{\rm TV}\le C_M\|w\|_2 .
\]
The same local Kato estimate on single real components of $w$ holds up to arbitrary faces. The interface sign and the absence of edge charges were checked in [§1](waist.md).

Write $m=\|w\|_2$ and $V=\widetilde U_A-Z-\widetilde w$. Then
\[
 \|V\|_{L^2(B_{M+1})}\le C_M\|\beta-r(w)\|_{\rm TV}.                 \tag{75}
\]
Here is the dual argument, with further details in [the transposition check](stress-waist-physical.md), §4. Solve $Lh=f$ outgoing in $G_A$ with zero trace and a smooth compact load supported in $G_A\cap B_{M+1}$. The same multiplier bounds its local $H^1$ norm by $C_M\|f\|_2$. Also $-\Delta|\widetilde h|\le|\widetilde h|+|\widetilde f|$ by convex smoothing (subtract $\epsilon$ after taking the root of the squared modulus plus $\epsilon^2$). There is no conormal term for the smoothing because its first derivative vanishes at zero. Subtract the Newton potential of the right side in $B_{M+3}$, bounded by $C_M\|f\|_2$ since $1/r$ is locally square integrable. The subharmonic mean-value inequality gives the same bound for $|h|$ on $B_{M+1}$. The measure $LV$ differs from $r(w)-\beta$ only on $\partial A$. Pair against $\widetilde h$ bilinearly. The outgoing Wronskian vanishes at infinity, and both functions have zero own-wall trace, so
$\int Vf=\int\widetilde h\,d(r(w)-\beta)$. This is legitimate by compact cutoff and simultaneous local uniform and $H^1$ approximation of the continuous zero extension of $h$ on the source region. The extra conormal of $\widetilde h$ pairs to zero by the trace of $V$. Duality proves (75).

Since $V=U_A-w$ on $Q$, this bounds $m$ by $C_M+C_M e(C_M+m)$ and thus uniformly for large $j$. Consequently the numerator in (74) tends to zero. Also $w$ is nonzero for large $j$ since otherwise $e=1$. Its Dirichlet energy equals its squared mass, so the three-dimensional Sobolev inequality and Hölder give $m\le C |Q|^{1/3}m$, hence $|Q|\ge c>0$. As $S\beta=p$ there, the $L^2(B_M)$ norm estimate for the layer by the variation of $\beta$ implies $\|\beta\|_{\rm TV}\ge c_M>0$. Thus $m$ stays away from zero as well.

Extract local weak $H^1$, strong $L^2$ limits of $\widetilde U_A,Z,\widetilde w$ and weak-* limits of the measures. Write the limits as $U_*,Z_*,W$ and $\beta_*$. We have $W\ne0$, $Z_*W=0$, $Z_*=p-S\beta_*$. By (75), $U_*=Z_*+W$ on $B_{M+1}$ and in fact everywhere. Indeed outside $B_M$ both limiting total fields are Helmholtz solutions, so equality on the intervening annulus continues throughout that exterior. This use of the full plane survives variation of the graphs.

## 2. A local substitute for a fixed core

For every open cone pair $\mathcal C$ through an open angular patch and its $R$ image, we have
\[
  \|W\|_{L^2(\mathcal C)}>0\quad\Longrightarrow\quad
  \inf_{\alpha\in\mathbb R}\|\Re(e^{i\alpha}W)\|_{L^2(\mathcal C)}>0.        \tag{76}
\]
Indeed, if a real projection vanishes there, local Kato on that projected chamber mode, rotation and (74) imply that the same projected $\beta_*$ vanishes throughout the cone pair, excluding its vertex. Apply the Kato bound using tests strictly inside that open set. The projected $Z_*$ is therefore a real analytic Helmholtz solution in it. It vanishes on a set of positive measure by $Z_*W=0$ and thus on at least one connected component identically. Here one can use Fubini on small boxes and the one-variable analytic identity theorem successively. This component contains a ray with nonzero vertical direction. The incident real projection cannot decay on that ray, unlike the outgoing layer of a finite measure. This proves (76) by compactness of the phase circle. It does **not** say that $W$ is present in each hemisphere.

Take $D_j=Q_j$ for the first assertion. For the waist assertion take the intersection of $Q_j$ with an open half-space $\{\pm z>0\}$ in which $W$ has positive mass. At least one is available. In either case denote the fixed angular region by $S$ (whole sphere or chosen hemisphere). Use $\chi_j=1$ in the first case and the capacity cutoff of [§2](waist.md) in the second, restricting to $D_j$. The two real components of $\chi_j w_j$ have a uniformly positive smaller mass Gram eigenvalue by (76), and (70) applies. In particular
\[
        \limsup_j\lambda_3(D_j)\le1,\qquad
        \limsup_j\lambda_1(D_j)<1.                                  \tag{77}
\]
Here are the adjustments required for the second inequality and then the count. As in [§§3–5](waist.md), if the first level tends to one, the entire limiting bottom cluster is a finite-dimensional lattice of disjoint nonnegative generators $F_i$. The angular norms $\big(\int |F_i(r\omega)|^2\,dr\big)^{1/2}$ and the corresponding norms in the proof of (73) still belong to $H^1(S^2)$, with uniform bounds for the approximants. The angular-gradient estimate uses the exact cancellation of $r^2$ against the angular inverse metric. The mass estimate uses
$\int |f|^2/r^2\le4\int|\nabla f|^2$,
obtained by integrating $\operatorname{div}(X/r^2)=1/r^2$ against $|f|^2$ and applying Cauchy–Schwarz, first on smooth functions. All four intervals in the logarithmic test can be chosen at positive distance from zero by countable choice. Angular mass disjointness follows as before. Choose the first generator to have a nonzero coefficient in at least one limiting phase on $S$. Choose the Lebesgue point of its angular mass as in §5. Every disk centered there has positive mass for $W$. In the cone argument include the vertex if necessary by cutting off at radius $t\to0$ with derivative $O(1/t)$, at vanishing $H^1$ cost by the integrability just proved. All other generators vanish in a small cone, and all generators vanish in its rotation. This contradicts (76). This gives the strict first gap. By (70) the two cutoff phases are asymptotically orthogonal in $L^2$ to any unit first state. They supply two levels near one in addition to that first level, proving (77). No assumption is made that both halves survive.

## 3. What saturation would force on the incident plane

In the full annulus the first two $R$-odd levels are the degree-one first radial modes with azimuth $\pm1$. The third is the degree-two first radial level. Indeed $(\partial_r-2/r)u_1$ solves the degree-two equation and, at successive positive zeros of $u_1$, takes alternating signs. For $a>0$ include the initial endpoint and apply Wronskian separation between its two zeros in the first two intervals, as in [§6](waist.md). For $a=0$ the transformed regular solution is regular, nonzero, and has a zero strictly between the first and second positive zeros of $u_1$. This suffices. In the half-annulus the comparison is with degrees two and four as proved there. At zero inner endpoint the same two-step transformed regular radial solution is nonzero regular and has a zero between the first and second positive degree-two zeros. In particular for either comparison the critical third level on
\[
                 \mathcal D=\{a<r<b_l(a),\ \omega\in S\}
\]
is exactly one. Its entire eigenspace there has radial factor $u_l(r)/r$ and angular factors of degree $l$ in the indicated symmetries. When $a=0$ the missing vertex has zero capacity. These claims also follow by the ordered Dirichlet radial levels with the strict centrifugal increase.

Write $b_*=b_l(a)$. Let $p_j$ be a real normalized first state of $D_j$, $h_{1j},h_{2j}$ the two real cutoff quadratures. Take a unit real $L^2$ vector
\[
       f_j=t_jp_j+c_{1j}h_{1j}+c_{2j}h_{2j}
\]
whose odd extension by zero and subtraction of the rotation, $v_j=f_j-f_j\circ R$, is orthogonal to the two fixed lower modes on $\mathcal D$, extended by zero. Such a vector exists by the dimension, and its coefficients are bounded by the preceding Gram estimates. Energy and mass squared double under this extension. The energy of either phase combination differs from its mass squared by $o(1)$ for bounded coefficients by (70). Cross terms with $p_j$ tend to zero by the eigenvalue equation and the mass orthogonality above. Thus for some $g>0$,
\[
        \|\nabla v_j\|_2^2\le 2-2g|t_j|^2+o(1).
\]
Pass to limits of the coefficients and strong $L^2$, weak $H^1$ limits of $f_j,v_j$. The latter limit $v$ is odd, vanishes outside the closed comparison region and belongs to its zero-trace form domain by the Lipschitz trace criterion (fill a missing vertex). Since $\|v\|_2^2=2$ and the orthogonality persists, its energy is at least two. Therefore $t_j\to0$, convergence of $v_j$ is strong in $H^1$, and
\[
                    v(r,\omega)=\frac{u_l(r)}r\,Y_l(\omega)             \tag{78}
\]
in the comparison region, with $Y_l$ a nonzero real spherical harmonic. In particular $f=\lim f_j$ is the combination with limiting coefficients $c_1,c_2$ of the two components of $W$ in the chosen region, and $c_1^2+c_2^2>0$.

On almost every ray the angular supports of $f$ and $f\circ R$ are disjoint, by strong mass convergence and the strict radial ordering in each geometry. Choose a small open angular disk compactly in $S$ where $Y_l$ is nonzero. In its radial cylinder $a<r<b_*$ the quotient $f/v$ lies in $H^1_{\rm loc}$ and is zero or one almost everywhere. It is constant by the chain rule. Rotate the disk if necessary to make this constant one. On each compact subcylinder $f_j\to v$ strongly in $H^1$. Indeed $v_j$ agrees with $f_j$ or the negative rotated copy almost everywhere; on the rotated support the limit $f=v$ is bounded away from zero locally, so that support has vanishing measure there. Strong gradient convergence of $v_j$ gives vanishing gradient integral over the same shrinking sets. Gradients also vanish almost everywhere on zero sets. This proves the local strong convergence. In the cylinder $W\ne0$ almost everywhere, so $Z_*=0$ there and
\[
                   c_1\Re U_*+c_2\Im U_*=v .
\]

It remains essential to carry the equation across $b_*$. Take a smooth test $\psi$ supported in the open disk of directions and $a<r<\infty$. Pick a nonnegative smooth weight $\eta(r)$ with integral one supported strictly above $a$ and below both the test and $b_*$. On a compact angular neighborhood of the test form
\[
               \zeta_j(\omega)=\int \eta(r)
                          \frac{f_j(r,\omega)}{v(r,\omega)}\,dr .
\]
This tends strongly to one in angular $H^1$ by the local strong convergence. The product $\zeta_j\psi$ belongs to $H^1_0(G_{A_j})$. To see this, approximate $f_j$ at fixed $j$ in $H^1_0(D_j)$ by compact smooth functions. Every supporting direction of the resulting weight on the angular neighborhood has an inner compact point in $D_j$ below the support of the test, hence outside $A_j$. All larger radii there belong to $G_{A_j}$ by the radial graph property. Compactness gives an admissible product test, and the approximation passes in $H^1$. Testing the own equation this way and passing to the limit proves $LU_*=0$ on the entire open sector from $a$ to infinity. No uniform geometric regularity or extension through an actual wall has been used.

The real projection thus agrees with (78) on that sector up to infinity, by continuation. The radial factor decays as $1/r$ there: the equation $u_l''+u_l=l(l+1)u_l/r^2$ has bounded energy $|u_l'|^2+|u_l|^2$ near infinity by the integrable coefficient and the energy derivative inequality. On the other hand $U_*=Z_*=p-S\beta_*$ for $r>M$. Its real projection has a nondecaying sine-cosine combination on any ray of nonzero vertical component. This contradiction proves both assertions.

## Scope of this obstruction

The once-applied half-turn gives the odd comparison and the two-cone localization. The nondecaying incident at infinity enters twice, including for the specific real combination selected by the spectral projection. A decaying Herglotz illumination need not satisfy either step. We used a single radial interval on each ray and the passage to all larger radii in the own exterior. The first condition alone would not suffice for the last passage. A torus with respect to the incidence axis does not have these radial properties. There remains a search over larger radial bodies without any imposed equatorial rows, over nonradial bodies and over different exchange topologies. In particular this is not a positive lower bound on the odd far field of all asymmetric bodies in a given ball.
