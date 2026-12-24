# UN.2 · Interior links and the actual wall, v1

Assume a distinct match in [the fixed experiment](problem.md). This file verifies the proposed tests (2)–(6), and locates the loss of an independent inequality. All wall sources are full-wall normal derivatives. The two different letters $V$ in the question are kept separate by writing $v=U/p$ for the field quotient and $V$ for the chamber space.

## 1. Actual links, after R1966 and R1969

Choose a side $D$ for which $D'\setminus\bar D$ is nonempty. In N take the inner body and in X either side works. Somewhere in this open set the own total $U=U_D$ is nonzero by continuation. In $G_D$ the relative frontier of $E$ lies on the other wall, and has zero trace of $U$ by continuity from $E$. Thus the connected component $W$ of $\{U\ne0\}$ through that point stays in $G_D\setminus\overline E$ and is bounded. This is a nonzero component, not necessarily a full geometric chamber. No regularity of its frontier is used.

The restriction of $U$ vanishes on all its frontier and has bounded gradient, by own-wall regularity. Extend it and $v$ by zero, giving Lipschitz functions (split a segment at first and last exits). They belong to $H^1_0(W)$ by modulus truncation $(1-\epsilon/|u|)_+u$. Hence
\[
 \int_W|\nabla U|^2=k^2\int_W|U|^2,\qquad
 \int_W J_U\cdot\nabla\psi=0,\qquad
 H=\frac1{2\pi}\int_W |J_U|^2/|U|^2>0 ,
\]
using the equation with $U$ and $U\psi$ for real smooth $\psi$. Zero phase energy would give a locally constant phase and one vanishing real quadrature on the connected own fluid, contrary to the incident end.

The real rank of $v$ is two almost everywhere in $W$. Otherwise analytic minors vanish identically on $G_D$. At the far end set $s_0=r(1-d\cdot\omega)$, $f=(1-d\cdot\omega)F_D(\omega)/(4\pi)$. Away from $d$,
$v=1+e^{iks_0}(f/s_0+O(s_0^{-2}))$ with differentiated asymptotics by compact-source representation. The nonzero analytic far field (Rellich and zero wall trace) gives a nonconstant $|f|^2$ since $f(d)=0$. At some angular derivative with $\Re(\bar f\,\partial f)\ne0$ the leading derivative pair $ik f,\partial f$ at independent variables $s_0,\omega$ is real independent. This contradicts identical vanishing.

Here are details of the value-plane argument to specify precisely what is imported. Let $\mathcal J$ be positive right-angle rotation in the value plane. For $J=J_p,K(p,U),J_U$ the pushforward $v_*[(J\cdot\nabla v_i)_i\,dx]$ has an integrable density by coarea, divergence zero by testing with $f(v)-f(0)\in H^1_0(W)$. It equals $-\mathcal J\nabla\Psi_J$ with a compact potential in $W^{1,1}\cap L^2$. Indeed smooth by convolution, integrate the rotated field choosing zero outside a support disk, and pass to the limit by the planar compact-support inequality $\|a\|_2^2\le\|\partial_1a\|_1\|\partial_2a\|_1$. Write $A,B,D_0$ for these three potentials. Let $G$ be the pushforward density of the Gram matrix of $\nabla v_i$, so on a nonzero regular fiber $C_z$ its entries are line integrals of
$\nabla v_i\cdot\nabla v_j/|\nabla v_1\times\nabla v_2|$.
All are smooth at such values by compact submersion charts. The complement of those values is closed and null by compactness away from zero and Sard.

The drift equation $\Delta v=-2ikd\cdot\nabla v$ tested with the same compositions gives $\operatorname{div}G=-2\nabla A$. The symmetric divergence-free matrix $G+2AI$ therefore has a compact scalar potential
\[
 D^2\Phi=\mathcal J^t(G+2AI)\mathcal J.
\]
Indeed the rotated rows are curl free, and their primitives again form a curl-free vector by symmetry. On mollification integrate twice, subtracting the affine exterior part. The potentials converge uniformly since a compact smooth function has supremum bounded by the $L^1$ norm of its mixed second derivative. Put $R_0=\max |v|$. All potentials vanish outside the closed radius $R_0$ disk. In polar value coordinates about zero,
\[
 4\pi\Phi(0)=\int(G_{\vartheta\vartheta}-G_{rr})\,d^2z
 =\int_W(|\nabla v|^2-2|\nabla|U||^2)=4\pi H.
\]
The first identity integrates $r\Phi_{rr}-\Phi_r$ over radii and angles on smooth approximations. The last expands $\nabla v$, uses the energy identity and $\int J_U\cdot d=0$. Expanding the currents gives
\[
 B=zA-\tfrac12\nabla\Phi,\qquad D_0=\Phi-z\cdot\nabla\Phi+|z|^2A ,
\]
where a real gradient is identified with a complex number. In detail $K(p,U)=vJ_p+\nabla v/(2i)$ and $J_U=|v|^2 J_p+v_1\nabla v_2-v_2\nabla v_1$. Their pushforwards give gradients $z\nabla A+\mathcal JG(1,i)^t/(2i)$ and $|z|^2\nabla A+\mathcal JG\mathcal J z$ respectively, agreeing with the formulas by the Hessian identity. Compact support fixes constants.

For nonzero regular $z$, take the preimage in $W$ of a ray $z+e^{i\gamma}[0,\infty)$ avoiding zero. For almost every $\gamma$ this is a compact smooth surface $S_z$ by Sard for the angle away from the fiber and submersion at the fiber. Orient by increasing imaginary part of $e^{-i\gamma}(v-z)$, so the boundary tangent follows $\nabla v_1\times\nabla v_2$. Closed components are allowed. For each current the flux equals $\Psi_J(z)$ for almost every such angle. Coarea for the angle gives the integral of $-\mathcal J\nabla\Psi_J$ dotted with $\mathcal Je^{i\gamma}$ along the ray. The angular denominator $1/|v-z|$ is locally integrable by submersion near the fiber. Integrate the resulting radial derivative using absolute continuity on almost every radial line on countably many annuli, smoothness near $z$ and compact support at infinity. In particular for constant $z$ in the fields,
\[
 \int_{S_z} K(p,U-zp)\cdot n=-\tfrac12\nabla\Phi(z)=w,\quad
 \int_{S_z}J_{U-zp}\cdot n=\Phi(z),\quad
 \int_{S_z}J_p\cdot n=A(z).
\]

To see the open family, maximize $\Phi(z)+2w\cdot z$ on the disk for $|w|<H/(2R_0)$. The central value beats the boundary. For almost all slopes there is a unique maximizer, by differentiability a.e. of the Lipschitz convex maximum function of $w$. For detail on exceptional maximizers, mollify in the enlarged disk of radius $R_0+\epsilon$. Limits of these maximizers are maxima of the original function, interior for fixed strict slope. In an open neighborhood $O$ of the closed null exceptional values in a larger disk, the image by $\nabla\Phi_\epsilon$ of its negative-semidefinite Hessian set has area at most $4\int_O A_\epsilon^2$ by the area formula and $G_\epsilon\ge0$. Slopes $-2w$ whose maximizers are all exceptional lie in the lower limit of such images along any sequence $\epsilon\downarrow0$. Exhaust $O$ by compact sets for measurability and use $L^2$ convergence, then shrink $O$. Sard for the smooth gradient on the regular set removes singular Hessians as well. A unique regular maximizer with negative definite Hessian persists by compactness and the inverse function theorem. This gives the asserted open full-measure choice, locally smooth with invertible differential.

At each such maximum $\Phi(z)\ge H-2R_0|w|>0$ so the fiber is nonempty (a missing fiber would have vanishing Hessian). For total link length $L$,
\[
 -2A>\lambda_{\max}G\ge\tfrac12\operatorname{tr}G\ge L,
 \qquad |A|\le kL^2/(4\pi).
\]
The trace bound uses the two-vector area inequality. For the second bound use Stokes with $k(d\times x)/2$ and the periodic mean-zero Wirtinger inequality on the projected coordinates of each arclength-parametrized component after subtracting its center. Sum squared lengths, with signed areas and multiplicities. Thus $L>2\pi/k$ and $A<-\pi/k$. For $s=U-p$, linearity gives (2)
\[
 I=\int_{S_z}K(p,s)\cdot n=w+(z-1)A .
\]

## 2. Kernel with the outgoing sign

Keep $\theta$ a real unit test direction. Put $X=x-\xi,\ R=|X|,\ t=X/R,\ c=\theta\cdot t,\ u=R(1-c)$ and $H_1(u)=(e^{iku}-1)/u$ with $H_1(0)=ik$. Set $a=(X\times\theta)H_1/(4\pi R)$. The integral form of the difference quotient gives $|a|\le k/(4\pi)$. With $f=H_1/R$,
\[
 4\pi\operatorname{curl}a=X\,\partial_\theta f-\theta(X\cdot\nabla f)-2\theta f .
\]
The $t,\theta$ coefficients are $(-uH_1'-cH_1)/R$ and $(-uH_1'-H_1)/R$. Using $(uH_1)'=ik e^{iku}$ yields
\[
 X/(4\pi R^3)+\operatorname{curl}a
 = e^{iku}\,[t/R^2-ik(t+\theta)/R]/(4\pi).
\]
This proves (3), including the forward ray by continuity for $R>0$.

Use $s=-S^+_{\Gamma}q$ with $\Gamma=\Gamma_D$ as follows by extension of $U$ by zero in $D$. Differentiation of $-G^+$ in $2i K(h_\theta,-G^+)$ gives exactly the right side of (3) times $e^{-ik\theta\cdot\xi}$ for $h_\theta=e^{ik\theta\cdot x}$. For a compact oriented smooth surface in $G_D$ let
\[
 \psi_S(\xi)=\int_S \frac{(x-\xi)\cdot n}{4\pi|x-\xi|^3}\,dS_x,\quad
 \Psi_{\theta,S}=\psi_S+\oint_{\partial S}a_\theta(x-\xi)\cdot dx,\quad
 \mu_\theta=e^{-ik\theta\cdot\xi}q .
\]
Fubini (positive separation) and Stokes give (4)
\[
 2i\int_S K(h_\theta,s)\cdot n=\int_\Gamma \mu_\theta\Psi_{\theta,S},
 \qquad M_\theta=\int_\Gamma\mu_\theta=-F_D(\theta).
\]
Here and below surface measures are implicit in wall integrals. The flux through a positive enclosing sphere is $M_\theta/(2i)=iF_D(\theta)/2$. The difference of two solid angles for the same oriented boundary is the degree of the closed cycle projected radially from $\xi$, an integer constant on the connected wall. This applies by addition to parametrized pieces with multiplicity, including immersed surfaces. Disconnected walls allow different integers. One can add an enclosing sphere for an arbitrary integer shift on a single wall. The period is nonzero at $d$ since conservation for $J_U$ gives $\Im F_D(d)=k\int|F_D|^2/(16\pi^2)>0$.

For a smooth Herglotz correction $Hh=\int e^{ikx\cdot\eta}h(\eta)\,d\eta$ the outgoing piece alone is the negative layer with the actual recalculated pressure. For $U-p$ the left side is now the wall expression **plus** $2i\int_S K(h_\theta,Hh)\cdot n$. The incoming radial coefficient at order $1/r$ is $-2\pi h(-\omega)/(ik)$ by sphere stationary phase, so it cannot be included in the layer for $h\ne0$. The outgoing Herglotz coefficient is $2\pi h(\omega)/(ik)$ and also must be retained.

## 3. One-wall projection

Set $\theta=d$, write $\Psi=\Psi_{d,S_z}$, and let $b$ solve $-\Delta_\Gamma b=\mu-\langle\mu\rangle$ with zero mean. On a connected compact smooth surface the mean-zero Poincaré inequality and the weak Poisson equation give existence and uniqueness. Then
\[
 D_z=2i I-M\langle\Psi\rangle=\int_\Gamma\nabla_\Gamma b\cdot\nabla_\Gamma\Psi.
\]
This is bilinear. Both constant shifts in (5) cancel. With multiple components use separate means and potentials $b_j$, adding
$\sum_j M_j(\langle\Psi\rangle_j-\langle\Psi\rangle)$ to the sum of gradient pairings, where $M_j=\int_{\Gamma_j}\mu$. A global mean works in the Poisson equation only when the component means of $\mu$ coincide, and would still supply no missing chamber.

For any $e\in V$ obtain $B_De=\nabla_\Gamma b_e$ from $q_{D,e}$. Its range is finite dimensional in the complex tangent $L^2$ space, with inner product linear first. Let $P_D$ project onto that range. $T$ is injective, so the norm ratio in the prompt is bounded if $V\ne0$. For a match $\|Te\|_2^2=|\Omega|$, giving for $\Psi_*=\sum_i\alpha_i\Psi_i$
\[
 \left|\sum_i\alpha_iD_i\right|
 \le \sqrt{|\Omega|}\sup_{e\ne0}\frac{\|B_De\|_2}{\|Te\|_{L^2(\Omega)}}\,
     \|P_D\nabla_\Gamma\overline{\Psi_*}\|_2.
\]
This proves (6). The conjugation includes the weights. For fixed surfaces the exact replacement is $\sqrt{|\Omega|}(\ell G_T^{-1}\ell^*)^{1/2}$ with $\ell$ the row of the bilinear functional and $(G_T)_{ij}=\int_\Omega\overline{Te_i}Te_j$ in any basis. Zero space is already excluded.

## 4. Three ways the putative strict step loses independence

* On a small regular patch let $a_0=-A>0$, $N=\mathcal J^tG\mathcal J$. For the actual selected branch
\[
 d w=(a_0 I_2-N/2)\,dz,\qquad d I=-N\,dz/2-(z-1)\,d a_0 .
\]
In particular the transverse component perpendicular to $z-1$ cannot vanish on the tangent direction perpendicular to $z-1$. Indeed $N$ is positive definite by the regular fiber. But differentiation of the wall circulation by Stokes over the swept ribbon returns that same local current. Signed sums annihilating the mean term remove a period, not this derivative. No bound making that variation too small has been proved.
* With $c=z-1$,
\[
 j-2\Re(\bar c I)=\Phi(z)-|c|^2 A>|c|^2L/2,\qquad
 j=\int_{S_z} J_s\cdot n
 =\Im\iint_{\Gamma^2}\bar q(\xi)q(\eta)
 \int_{S_z}\overline{G^+(x-\xi)}\,\partial_n G^+(x-\eta)\,dS_x\,dS_\xi dS_\eta .
\]
This follows by expanding $J_{s-cp}$. The full product, including all same-piece and cross-piece terms, is integrable by separation. There is no sign assumption on this open surface flux. For a mixed input one must further add $J_{Hh}$ and $2\Re K(s_{\rm out},Hh)$ to the outgoing self current.
* With a trial $e$, on a fixed surface in $Q_D$ its outgoing field is $s_e=e_D-Te$. Thus the difference between testing $e_D-p$ and testing its outgoing layer is exactly
\[
 2i\int_S K(h_\theta,Te-p)\cdot n,\qquad
 K(h_\theta,p)=\tfrac k2(d+\theta)e^{ik(d-\theta)\cdot x}.
\]
This holds separately in both copies of every hidden chamber. In the quadratic test, putting $\delta=Te-p$, the additional flux in $J_{e_D-p}$ over $J_{s_e}$ is that of $J_\delta+2\Re K(s_e,\delta)$, and the mixed subtraction further contributes $-2\Re(\bar c K(p,\delta))$. This prevents an algebraic substitution from creating strictness. If a test combination annihilates the range terms, what survives is a test on the prescribed plane alone, whose nonvanishing would need separate proof. Merely imposing more such tests does not supply it.

## 5. A strict lower derivative and the remaining independent estimate

There is a universal constant in the transverse derivative in §4. Write $G=\int_C g\,ds$. The pointwise real positive matrix $g$ has determinant one by the cross-product formula. Hence $\det G\ge L^2$. For instance, integrate $\operatorname{tr}(G^{-1/2}gG^{-1/2})\ge 2/\sqrt{\det G}$ to get this. On the selected patch
\[
 \lambda_{\min}(N)=\det G/\lambda_{\max}(G)>L^2/(2a_0)\ge 2\pi/k.
\]
Here the last inequality uses the signed area upper bound, with no injective projection assumption. For any real unit value-plane vector $t\perp(z-1)$, including either direction at a nonzero displacement and any direction at zero displacement, this gives
\[
 -\Re(\bar t\,D_t I)>\pi/k .                                          \tag{8}
\]
$D_t$ differentiates in $z$, not in $w$. It is enough to vary $z$ on the open regular patch. The same letter $t$ denotes its complex identification.

The solid angle derivative is well defined by taking smooth local spanning surfaces, for example transport one compact surface by ambient isotopy of the link inside $W$. To obtain this isotopy, lift the value velocity with the right inverse of $Dv$ near the compact fiber, insert a cutoff equal to one near all nearby fibers and integrate the resulting vector field. Compactness away from zero prevents extra components. The transported surface gives the same flux as the ray choice for these currents. Indeed both ray surfaces (for a common locally regular angle) and transported surfaces vary by a swept boundary ribbon, so the difference has constant closed-cycle flux. A regular angle at the initial value persists by compactness off zero and submersion near the fiber. Flux formulas true for almost every regular angle hold also at such a regular angle by local continuity. Equivalently any fixed integer period of (4) drops out upon differentiation. This gives the independent-to-compute necessary bound at the fixed link and velocity
\[
 \sqrt{|\Omega|}\sup_{e\ne0}
 \frac{\left|\int_{\Gamma_D}e^{-ikd\cdot\xi}q_{D,e}\,D_t\Psi_{d,S_z}\right|}
 {\|Te\|_{L^2(\Omega)}}>2\pi/k .
\]
One cannot differentiate only the explicit $w$ term or hold the link fixed. The right-hand threshold in this bound comes from coarea and signed area, without an exterior estimate. A uniform reverse bound for some selected fiber is missing. Using the actual trace to estimate the wall integral by differentiating the same field restores the matrix $N$ and gives no reverse bound. In particular (8) itself is an interior fact, also valid with a smooth correction in the physical input when the rank argument holds. The identification of its derivative with just the outgoing wall term would then omit the incoming term described in §2.
