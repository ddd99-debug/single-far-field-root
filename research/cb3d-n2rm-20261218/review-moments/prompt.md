Run_id: 20261218T060558Z_db990df7f0b5. Statement: Take strictly nested smooth coaxial axis-meeting sound-soft bodies with the regularity and connectedness of the single-wall rotation theorem above. Suppose their three-dimensional outgoing scattering fields have the same complete complex far field f in $e^{ikr}/r$ units for the coefficient-one plane $e^{ikz}$ at fixed $k>0$. Use the conditional shell hypotheses of Lemma M.1 for the inner total field, with the same physical wall derivatives as in (R1) on both walls. Let $P_D$ be any two real polynomials of degree at most two and write $[P_D]$ for their coefficient vectors in increasing powers. The following necessary conditions hold without an aperture restriction.

* Equations (M1) and (M2) hold. A nonnegative $h_D[P_D]$ gives $[P_D]\cdot b_D^*\ge0$, strictly if it is positive anywhere. No common quadratic of degree at most two can give nonnegative h on both walls with at least one strict point.
* Put $Y=k^4\int d\eta$. Whenever $h_D[w^3+P_D]\ge0$ on both whole walls,
\[
 0< Y \le Y_{\max}:=\frac{k^2}{12}\sum_D [P_D]\cdot b_D^* .             \tag{M5}
\]
The upper bound is strict if either majorization is strict anywhere. In particular a common monic real cubic with both h nonnegative is impossible. The optimum of this bound using just the two separate (M2) constraints and the cubic mass formula is given by (M4) on each wall when finite. The bound is available whenever each wall admits its own quadratic with h strictly positive including the poles.

For the following optical consequence assume also the frozen hypotheses and estimate (19) specified below. Write $\ell_D$ for the absolute pressure phase spans, $\beta_D$ for the midpoints, $0<\ell_A+\ell_B<2\pi$ with both spans positive,
$C_-=\max(0,-\sin(\ell_A+\ell_B))$,
$D_*=2[\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B)]>0$,
$X=k\Im f(1)>0$, and $u_*=[4(1+k^2\sup_M x^2)]^{-1}$.
Then every such bound must satisfy
\[
 u_*X^2 < 8X+\frac{6C_-}{D_*}\,Y_{\max}u_*^2.                         \tag{M6}
\]
In particular (M6) applies to a long wall and a short wall under the stated assumptions. No assertion of existence of the required polynomials for all walls is made.. Proof:
# Rotation about transverse axes

Use the conventions of the theorem below. Rotational invariance of U follows by exterior uniqueness. The quotient wall is a compact connected one-manifold with boundary, since it has ordinary arc charts off the axis and a smooth invariant graph of height over a transverse disk at each axis point. Such points exist by boundedness and the axis hypothesis, so the quotient is one interval. Use three-dimensional smoothness up to the wall and divide integrated currents by the common azimuthal factor $2\pi$.

# Lemma R.1. Wall flux with the material normal

## statement

For $Y=U_\rho$, $L_t=y U_\rho-\rho U_z$, with $\mathcal H=\operatorname{div}_{\partial D}\nu$,
\[
 Y=aq,\quad \partial_\nu Y=-a\mathcal H q-b\partial_\tau q,\qquad
 L_t=c_t q,\quad \partial_\nu L_t=-c_t\mathcal H q-e_t\partial_\tau q .
\]
The material-normal flux of $e^{i\varphi}L_t$ is $\Pi_D(t)$ with the above normalization.

## proof

Writing $\varphi$ for azimuth, the fields $e^{i\varphi}Y$ and $e^{i\varphi}L_t$ are $(\partial_1+i\partial_2)U$ and $[y(\partial_1+i\partial_2)-(x_1+i x_2)\partial_z]U$. Both operators commute with Helmholtz by cancellation of mixed derivatives. These angular order-one fields vanish regularly at the axis. On the wall the gradient is $q\nu$. Its Hessian entries are $\nabla^2U(\nu,\nu)=-\mathcal H q$ by the boundary decomposition of the Laplacian and zero trace, and $\nabla^2U(\tau,\nu)=\partial_\tau q$ by differentiating q. Decompose $(1,0)=a\nu-b\tau$ and $(y,-\rho)=c_t\nu-e_t\tau$. The normal derivative of the rotating coefficient is $(b,-a)$, orthogonal to $q\nu$. This proves the formulas and gives the wall flux by taking the imaginary part of $\overline{L_t}\partial_\nu L_t$ and integrating against $\rho\,dl$.

On the inner boundary of the truncated exterior the fluid normal is $-\nu$. Conservation of $\Im(\bar v\nabla v)$ for $v=e^{i\varphi}L_t$ gives equality of the sphere flux with the material-normal flux. For an axisymmetric solution smooth through the free axis and up to two nested zero walls, apply conservation in the shell with signs minus on A and plus on B. This proves equality of their polynomials without computing either or ensuring a positive leading coefficient. For a physical match take the inner total in the shell. Rellich uniqueness and unique continuation give equality with the outer total in the connected exterior of B, hence the same pressure on B by smoothness.

# Lemma R.2. The full angular flux at infinity

## statement

On recentering at $t e_z$ and dividing by $e^{ikt}$ use $f_t=e^{ikt(\mu-1)}f$. The rotation flux is
\[
 k\int_{-1}^1(1-\mu^2)|f_t'|^2\,d\mu-4\Im f_t'(1).
\]
If the incidence is changed by adding $\int_{\mathbb S^2}H(\omega_z)e^{ik\omega\cdot x}d\omega$ with smooth H, use the new scattered amplitude in $f_t$ and add
\[
 -4\pi\Im\int_{-1}^1\overline{H_t}\,\mathcal A f_t\,d\mu,
 \quad H_t=e^{ikt(\mu-1)}H,\quad \mathcal A=-\partial_\mu((1-\mu^2)\partial_\mu).
\]

## proof

Write the normalized original field as $P+v$ on the centered sphere of radius R, with $P=e^{ikR\mu}$ and v outgoing. Translation of the outgoing radial phase gives the stated $f_t$. The expansion $v=e^{ikR}R^{-1}(f_t+O(R^{-1}))$ holds with any fixed number of angular derivatives, and $\partial_R v=e^{ikR}R^{-1}(ik f_t+O(R^{-1}))$ likewise. Indeed the exterior Green representation from a fixed enclosing sphere uses the outgoing kernel and its source normal derivative. Removing $e^{ikR}/R$ leaves functions smooth in observation direction and $1/R$ down to zero, integrated against fixed data. For axial smooth functions the same control for fixed $\mu$ derivatives at the endpoints follows by even Taylor expansion in transverse radius near the poles, starting with sufficiently many angular derivatives.

Rotation gives $\partial_\theta$ in centered coordinates, in particular $-ik\rho P$ for the plane. The flux is $R^2\Im\int_{-1}^1(1-\mu^2)\overline{(P+v)_\mu}\,\partial_R(P+v)_\mu\,d\mu$. The incident square vanishes by regularity and conservation in the ball. The outgoing square tends to $k\int(1-\mu^2)|f_t'|^2$. Integrate the cross terms by parts on the finite sphere. Both endpoints vanish by the weight and smoothness. Conjugating the second term inside the imaginary part gives
\[
 R^2\Im\int_{-1}^1(\bar P\,\partial_R\mathcal A v-\partial_R\bar P\,\mathcal A v)\,d\mu .
\]
Put $g=\mathcal A f_t$. Before taking imaginary parts this equals
\[
 \int_{-1}^1 e^{ikR(1-\mu)}\{ikR(1+\mu)g(\mu)+O(1)\}\,d\mu .
\]
The remainder in braces is bounded in $C^1$, hence its oscillatory integral tends to zero. Integrating the leading term once gives $-2g(1)$ and an integral tending to zero. The south endpoint vanishes by $1+\mu$, while $g(1)=2 f_t'(1)$.

With added H the whole incident square still vanishes. The added normalized radial terms are $R^{-1}(a_+ e^{ikR}+a_-e^{-ikR})$, $a_+=2\pi H_t(\mu)/(ik)$, $a_-=-2\pi H_t(-\mu)/(ik)$. Integrate the smooth circle average of the translated density in cosine relative to the observation direction twice by parts. Endpoint values are the indicated density values with circle factor $2\pi$. The $O(R^{-2})$ remainder is valid after a radial derivative as well by applying the argument to the cosine-weighted density. The conjugated $a_-$ contribution cancels against the outgoing wave in the Wronskian. The $a_+$ term gives $\Im\int 2ik\bar a_+ g$ as asserted.

# Theorem. Physical rotation polynomial

## statement
Let D be a bounded connected open sound-soft body in three dimensions with smooth compact connected embedded one-sided boundary and connected exterior. Suppose D is rotationally invariant about the z axis and meets that axis in open material. Let $U=e^{ikz}+U^s$ be the physical Dirichlet total for any fixed $k>0$, with $U^s$ Sommerfeld outgoing and leading term $e^{ikr}f(\mu)/r$ in the original coordinates, $\mu=\cos\theta$ from the positive z axis. On the wall meridian let the material normal be $\nu=(a,b)$ in $(\rho,z)$ coordinates and use $\tau=(-b,a)$ from south to north, arclength l, $q=\partial_\nu U$, $W=\Im(\bar q\partial_\tau q)$. For every real t put $y=z-t$, $c_t=ya-\rho b$, $e_t=\rho a+yb$ and
\[
 \Pi_D(t)=-\int_{\Gamma_D}\rho W c_t e_t\,dl .
\]
Then
\[
 \Pi_D(t)=k\int_{-1}^{1}(1-\mu^2)|f'(\mu)+ikt f(\mu)|^2d\mu
 -4\Im\{f'(1)+ikt f(1)\}.                                      \tag{R1}
\]
Its leading coefficient J and vertex $t_*$ satisfy
\[
 \begin{split}
 J&=-\int\rho ab W\,dl=k^3\int_{-1}^1(1-\mu^2)|f|^2\,d\mu>0,\\
 \Pi_D'(t)&=\int\rho W j_t\,dl=2J(t-t_*),\qquad
 j_t=\rho(a^2-b^2)+2(z-t)ab,\\
 Jt_*&=2k\Re f(1)-k^2\int_{-1}^1(1-\mu^2)\Im(\bar f f')\,d\mu .
 \end{split}                                                     \tag{R2}
\]
A common Helmholtz solution vanishing on both nested coaxial walls gives equality of their pressure polynomials by the shell identity alone. The absolute formula above uses the stipulated sole unit illumination. No assumption on the phase of q or on the shell spectrum is required for these identities.

## proof

The two lemmas give (R1). Differentiating $-c_t e_t$ gives $a e_t+b c_t=j_t$, then $-2ab$. The linear coefficient at infinity is $2k^2\int(1-\mu^2)\Im(\bar f f')-4k\Re f(1)$. Comparison of coefficients gives (R2). The scattered amplitude cannot vanish identically by Rellich uniqueness and connectedness, since the incident plane alone cannot have zero trace. Thus J is positive. Independently $e^{i\varphi}Y$ annihilates the plane and has outgoing amplitude $ik e^{i\varphi}\sqrt{1-\mu^2} f$, so its current gives exactly the same J with the material-normal sign of Lemma R.1.

# Lemma M.1. A finite-shell identity for the actual pressure derivatives

## statement

Use $x=\rho$, $w=z+ix$, $\nu=(a,b)$ the material outer normal, $N=a+ib$, $\tau=(-b,a)$ from south to north. Let M be the positive-radius shell meridian between smooth strictly nested coaxial axis-meeting bodies with the two pole-to-pole arcs and the two free axis segments as boundary. Let $u$ be a smooth complex axial Helmholtz solution on the shell, regular up to the free axis and all poles in three dimensions, zero on both walls. Use its actual derivatives $q_D=\partial_\nu u$, $W_D=\Im(\bar q_D\partial_\tau q_D)$ there. Suppose
\[
 S_x=x\Im(\bar u u_z),\qquad S_z=-x\Im(\bar u u_x),\qquad
 S|_{\partial M}=0,\qquad s=\varepsilon S>0\text{ in }M,
 \qquad \operatorname{sign}W_A=\varepsilon=-\operatorname{sign}W_B
\]
on the open wall arcs, $\varepsilon=\pm1$. No monotonicity of height is assumed. On the compact closures of the wall arcs and M respectively put
\[
 d\lambda_D=x^2|W_D|\,dl,\qquad d\eta=xs\,dx\,dz.
\]
Let P be holomorphic in a neighborhood of the closed shell meridian in the w-plane and its reflection, with $P(\bar w)=\overline{P(w)}$. Define
\[
 F_P=\Im P(w),\qquad
 h_D[P]=\Im(N^2P(w))/x,\qquad
 V[P]=\frac{(4k^2+x^{-2})(F_P)_{xx}-3x^{-3}(F_P)_x+3x^{-4}F_P}{2x}.
\]
Both h and V extend continuously to their full respective compact sets, and
\[
 \sum_{D=A,B}\int h_D[P]\,d\lambda_D=\int V[P]\,d\eta .                 \tag{M1}
\]

## proof

We recompute the averaged stress of Part II of the frozen review-extrav2 manuscript (commit 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, research/cb3d-n2sw-20261218). The underlying two-component construction is motivated by N71, research/cb3d-nested-20261216/N-spin-stress.md, which uses the opposite meridional tangent. We need only a bounded region.

In the $(x,z)$ plane let $\partial=\partial_x-i\partial_z$, $\bar\partial=\partial_x+i\partial_z$. For $\kappa=\pm k$ use the same u to form
\[
 Y_1=u_x,\quad v=u_z-i\kappa u,\quad
 A_1=\sqrt{x}(Y_1+iv),\quad B_1=\sqrt{x}(Y_1-iv),\quad
 p_1=\kappa-\frac1{2x},\qquad p_2=\kappa+\frac1{2x}.
\]
The equation $u_{xx}+x^{-1}u_x+u_{zz}+k^2u=0$ gives
$(Y_1)_x+v_z=-Y_1/x-i\kappa v$ and $v_x-(Y_1)_z=-i\kappa Y_1$. Thus $\partial A_1=p_1 B_1$ and $\bar\partial B_1=-p_2 A_1$. Define a real symmetric tensor $T_\kappa$ by its trace $T_0$ and complex difference $Q=T_{11}-T_{22}+2iT_{12}$ (entries here of $T_\kappa$):
\[
 T_0=p_1|B_1|^2+p_2|A_1|^2=2\kappa x(|Y_1|^2+|v|^2)-2\Im(\bar Y_1 v),
 \qquad Q=\bar B_1\bar\partial A_1-A_1\bar\partial\bar B_1 .
\]
The complex representation of the divergence is
\[
 \tfrac12(\partial Q+\bar\partial T_0)
   =p_1'|B_1|^2+p_2'|A_1|^2=2\Im(\bar Y_1v)/x.
\]
Indeed $\bar\partial\partial A_1=p_1'B_1-p_1p_2 A_1$ and
$\bar\partial\partial\bar B_1=-p_2'\bar A_1-p_1p_2\bar B_1$. The other terms of $\partial Q$ are $-p_2\bar A_1\bar\partial A_1-p_1 B_1\bar\partial\bar B_1$ and cancel with those of $\bar\partial T_0$, since terms containing $\bar\partial B_1$ and $\bar\partial\bar A_1$ there cancel each other.

Set $T=(T_k+T_{-k})/2$, $D_1=\Im(\bar u_x u_z)$. By expanding $|v|^2$,
\[
 \operatorname{tr}T=-4k^2 S_x-2D_1,\qquad
 \operatorname{div}T=(2D_1/x,0),\qquad 2D_1=\operatorname{div}(\nabla S/x).
\]
The last equation follows by differentiating the stream. The derivatives of $\sqrt x$ cancel in Q. Expanding the average gives
\[
 Q_{\rm av}=x\big[(\bar\partial\bar u)\bar\partial^2u
   -(\bar\partial u)\bar\partial^2\bar u
   -k^2\bar u\,\bar\partial u+k^2u\,\bar\partial\bar u\big].
\]
In particular $T=O(x)$ at the axis, uniformly up to the poles, since $u_x=O(x)$ by smooth axial regularity. Near a wall pole this estimate also follows in coordinates flattening the wall graph $z=z_0+\psi(x^2)$, where the smooth axial function on one side has bounded derivatives and vanishing radial derivative at radius zero.

On a wall $\bar\partial u=Nq_D$ and $\bar\partial^2u=N^2(cq_D+2i\partial_\tau q_D)$ with real c. Indeed the tangential second derivative in the Hessian is a real curvature multiple of $q_D$ by the zero trace, the normal second derivative is a real multiple by Helmholtz, and the mixed derivative is $\partial_\tau q_D$ since $\partial_\tau\nu$ is tangent. Applying the same formulas to $\bar u$ gives $\operatorname{tr}T=0$ and $Q_{\rm av}=-4x N^3 W_D$. Thus the complex traction $(\operatorname{tr}T\,N+Q_{\rm av}\bar N)/2$ equals $-2xN^2W_D$.

Write $X_c=i\overline{P(w)}=F+iG$, $F=F_P$. This is holomorphic in $x+iz$ because $\bar w=-i(x+iz)$ and P has the reflection symmetry. Regard $X_c$ as a real vector. Its symmetric gradient is $F_x$ times the identity. With $H_1=F_x-F/x$,
\[
 \operatorname{div}(TX_c)=-4k^2S_x F_x-H_1\operatorname{div}(\nabla S/x).
\]
On $M\cap\{x>\delta\}$ integrate the first term once and the second twice. With n the integration normal the boundary integrand on the right is
\[
 -4k^2 S F_x n_x+(S\partial_n H_1-H_1\partial_n S)/x .
\]
The bulk coefficient of S is
\[
 4k^2F_{xx}-\operatorname{div}(\nabla H_1/x)
 =4k^2F_{xx}-x^{-1}\Delta_2 H_1+x^{-2}(H_1)_x=2xV[P],
\]
since $\Delta_2 F=0$, $\Delta_2 H_1=2F_x/x^2-2F/x^3$ and $(H_1)_x=F_{xx}-F_x/x+F/x^2$.

At the axis F has a locally convergent odd expansion in x, uniformly with derivatives near the compact free segments including endpoints. In V the contribution of a monomial $c_n(z)x^n$ is
\[
 c_n(z)\left[2k^2 n(n-1)x^{n-3}+\tfrac12(n-1)(n-3)x^{n-5}\right].
\]
In particular no negative powers survive and the limit is $12k^2 c_3+4c_5$. At a pole $a/x$ has a finite continuous limit by the smooth graph there. The expression
$h_D[P]=(a^2-b^2)F/x+2b(a/x)\Re P$ tends to $-P'(z_0)+2b(0)\lim(a/x)P(z_0)$ with $b(0)$ the normal z-component at the pole. These arguments prove both continuity assertions.

The boundary integrand on the right vanishes on the walls since $S=\nabla S=0$ there. Near the axis $H_1=O(x^2)$ and $\nabla H_1=O(x)$. Also $\nabla S=O(x)$ and $S=O(x^2)$ uniformly. For the latter estimate integrate horizontally from the axis or the nearest intervening wall, where the stream vanishes. Thus the cutoff terms tend to zero, including the left flux since $T=O(x)$ and $X_c$ is bounded. For small $\delta$ the cutoff meets only the polar graph patches, transversally, and its total length stays bounded. On B the shell normal is $\nu$, on A it is $-\nu$. Since $\Re(N^2\bar X_c)=\Im(N^2 P)$, the remaining left flux is $2\varepsilon\sum_D\int h_D[P]d\lambda_D$. The right bulk is $2\varepsilon\int V[P]d\eta$. This proves (M1).


# Lemma M.2. A single positive measure on each wall

## statement

For each wall let $\mathbf h_D=(h_D[1],h_D[w],h_D[w^2])$. Under Lemma M.1 and (R1)–(R2) on both walls with common polynomial $\Pi$ and leading coefficient J, put
\[
 p_f=(-2J,\Pi'(0),-2\Pi(0)),\qquad b_D^*=\sigma_D p_f,\qquad
 \sigma_A=\varepsilon,\quad\sigma_B=-\varepsilon .
\]
Then
\[
 \int\mathbf h_D\,d\lambda_D=b_D^*\in
 \operatorname{ri}\operatorname{cone}\{\mathbf h_D(Q):Q\in\overline{\Gamma_D}\}.       \tag{M2}
\]
Here cone means all finite sums with nonnegative coefficients without taking closure. For the bulk terms,
\[
 \begin{array}{c|cccccc}
 P&1&w&w^2&w^3&w^4&w^5\\ \hline
 V[P]&0&0&0&-12k^2&-48k^2 z&4+40k^2 x^2-120k^2 z^2 .
 \end{array}
\]
For real $t\in I_A$, $r^2=x^2+(z-t)^2$, one has
\[
 V[-1/(w-t)]=4\left\{r^{-6}+k^2\big(1-4(z-t)^2/r^2\big)r^{-4}\right\},
 \qquad
 h_D[-1/(w-t)]=\frac{x(a^2-b^2)-2(z-t)ab}{xr^2}.
\]

## proof

For $P=(w-t)^2$, $\Im(N^2P)=2c_te_t$ by direct multiplication with $c_t=(z-t)a-xb$ and $e_t=xa+(z-t)b$. Thus
\[
 \int h_D[(w-t)^2]\,d\lambda_D=-2\sigma_D\Pi(t).
\]
Comparing coefficients gives (M2), including the sign of the constant moment from the quadratic term in t. Formula (M1) alone gives cancellation of these three moments across walls. Using the individual numbers computed by (R1) requires the physical normalization of the incoming field.

For a continuous vector function on a compact set any finite positive measure integrates it to a vector in the stated cone. Indeed its normalized average is a limit of convex combinations, and the convex hull is compact in finite dimensions. For the latter fact, in dimension d an affine dependence allows elimination of one coefficient at a time, preserving positivity of the others in the weak sense, until at most $d+1$ points suffice. To see relative interior here, choose a basis of the span among values on the open wall, possible by continuity and finite dimension. On disjoint small neighborhoods of these points the integrals against $\lambda_D$ still form a basis since each neighborhood has positive mass and the normalized averages approximate those values. Varying the density multiplier independently on each neighborhood around 1 fills a relative neighborhood of $b_D^*$ in the cone. The zero-dimensional case is immediate.

For the table use the monomial calculation of Lemma M.1. The first three imaginary parts are $0,x,2zx$. The last three are $3z^2x-x^3$, $4z^3x-4zx^3$, $5z^4x-10z^2x^3+x^5$. For the pole test the pole is outside the whole closed shell and its mirror. Here $F=x/r^2$, $H_1=-2x^2/r^4$, $F_{xx}=2x(r^{-4}-4(z-t)^2r^{-6})$, and $\operatorname{div}(\nabla H_1/x)=-8x/r^6$. Substitution gives the asserted V and direct multiplication gives h. In particular $\int h_D[-1/(w-t)]\,d\lambda_D=\sigma_D K_D(t)$ with $K_D(t)=\int x W_D[x(a^2-b^2)-2(z-t)ab]r^{-2}\,dl$. For this separate wall evaluation the pole may be anywhere in $I_D$.

# Lemma M.3. Optimal wall bounds without a closed-cone hypothesis

## statement

Fix one of the above continuous curves $\mathbf h=\mathbf h_D$ on the compact wall arc, with $b_*=b_D^*$ in the relative interior of its cone. For any real continuous g on this arc, the supremum of $\int g\,d\lambda$ over all finite nonnegative measures with $\int\mathbf h\,d\lambda=b_*$ equals
\[
 \inf\{c\cdot b_*:c\in\mathbb R^3,\ c\cdot\mathbf h\ge g\text{ on the entire arc}\}.       \tag{M4}
\]
If finite, the infimum is attained. If the majorant set is empty, there is a sequence of finite atomic measures with the exact prescribed three moments and cost tending to $+\infty$. These statements concern the relaxed wall measures alone.

## proof

Let K be the moment cone in its linear span E. For $y\in K$ write $\Phi(y)$ for the supremum at moment y. Feasible measures exist by definition, and finite atomic measures suffice for taking each supremum by applying the compact convex hull argument to $(\mathbf h,g)$. Every majorant bounds $\Phi$ from above at the corresponding moment. If $\Phi(b_*)$ is infinite the conclusions follow. Otherwise $\Phi$ is finite everywhere on K. Indeed for any fixed $y\in K$ there is $a>0$ with $b_*-ay\in K$. Adding one measure for $b_*-ay$ to a times a sequence of measures for y proves the claim. Superadditivity and homogeneity for positive scalars follow from addition and rescaling, so $\Phi$ is concave and $\Phi(0)=0$.

In $E\times\mathbb R$ the hypograph $\{(y,v):y\in K,\ v\le\Phi(y)\}$ is convex and has nonempty interior, since its projection has interior and each vertical fiber contains a downward ray. The point $(b_*,\Phi(b_*))$ lies on the boundary. By finite-dimensional convex separation applied to the open interior and this point, there is a nonzero supporting linear functional, with the inequality extending to all of the hypograph by convexity. Its coefficient on v for an upper support is nonnegative because of the downward rays, and cannot vanish since $b_*$ is interior in E. After normalization we get
\[
 \Phi(y)\le \Phi(b_*)+c\cdot(y-b_*)\quad(y\in K)
\]
for some c extended to the ambient space. Taking $y=0,2b_*$ shows $c\cdot b_*=\Phi(b_*)$. A unit point mass at any Q then gives $g(Q)\le c\cdot\mathbf h(Q)$. This proves (M4) without assuming the primal optimizer exists or that the moment cone is closed. If the majorant set is empty the atomic sequence must have unbounded mass since g is bounded. The argument does not assert these atomic measures can be realized by pressures or by a common shell stream.


# Theorem. Rotational moments and an upper bound for the positive shell stream

## statement
Take strictly nested smooth coaxial axis-meeting sound-soft bodies with the regularity and connectedness of the single-wall rotation theorem above. Suppose their three-dimensional outgoing scattering fields have the same complete complex far field f in $e^{ikr}/r$ units for the coefficient-one plane $e^{ikz}$ at fixed $k>0$. Use the conditional shell hypotheses of Lemma M.1 for the inner total field, with the same physical wall derivatives as in (R1) on both walls. Let $P_D$ be any two real polynomials of degree at most two and write $[P_D]$ for their coefficient vectors in increasing powers. The following necessary conditions hold without an aperture restriction.

* Equations (M1) and (M2) hold. A nonnegative $h_D[P_D]$ gives $[P_D]\cdot b_D^*\ge0$, strictly if it is positive anywhere. No common quadratic of degree at most two can give nonnegative h on both walls with at least one strict point.
* Put $Y=k^4\int d\eta$. Whenever $h_D[w^3+P_D]\ge0$ on both whole walls,
\[
 0< Y \le Y_{\max}:=\frac{k^2}{12}\sum_D [P_D]\cdot b_D^* .             \tag{M5}
\]
The upper bound is strict if either majorization is strict anywhere. In particular a common monic real cubic with both h nonnegative is impossible. The optimum of this bound using just the two separate (M2) constraints and the cubic mass formula is given by (M4) on each wall when finite. The bound is available whenever each wall admits its own quadratic with h strictly positive including the poles.

For the following optical consequence assume also the frozen hypotheses and estimate (19) specified below. Write $\ell_D$ for the absolute pressure phase spans, $\beta_D$ for the midpoints, $0<\ell_A+\ell_B<2\pi$ with both spans positive,
$C_-=\max(0,-\sin(\ell_A+\ell_B))$,
$D_*=2[\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B)]>0$,
$X=k\Im f(1)>0$, and $u_*=[4(1+k^2\sup_M x^2)]^{-1}$.
Then every such bound must satisfy
\[
 u_*X^2 < 8X+\frac{6C_-}{D_*}\,Y_{\max}u_*^2.                         \tag{M6}
\]
In particular (M6) applies to a long wall and a short wall under the stated assumptions. No assertion of existence of the required polynomials for all walls is made.

## proof

Lemmas M.1 and M.2 give the identities. Each positive density has full support on its compact set. The strict single-wall test follows by continuity, and a common quadratic has zero sum by (M1). The cubic identity is
\[
 Y=-\frac{k^2}{12}\sum_D\int h_D[w^3]\,d\lambda_D .
\]
This proves (M5) and its strictness, including the contradiction for a common cubic since $b_A^*+b_B^*=0$. Lemma M.3 applied to $g=-h_D[w^3]$ proves the assertion on the separate wall optima. If $h_D[Q_D]>0$ on the compact arc, then taking $P_D=Q_D\max(-h_D[w^3]/h_D[Q_D])$ suffices. The same positive quadratic also bounds the wall mass by $([Q_D]\cdot b_D^*)/\min h_D[Q_D]$.

For an explicit formula take any real m, chosen independently for each wall, such that $h_D[w-m]=j_m/x>0$ on the closed arc using the continuous pole values. Put
\[
 M_D=\max_{\overline{\Gamma_D}}\left\{x^2+(z-m)^2-\frac{4(z-m)c_m e_m}{j_m}\right\}.
\]
This quotient uses $2c_me_m/x=h_D[(w-m)^2]$ and $j_m/x=h_D[w-m]$, so it extends continuously. The scalar identity $(w-m)^3=2(z-m)(w-m)^2-(x^2+(z-m)^2)(w-m)$ gives
$-h_D[(w-m)^3]\le M_D h_D[w-m]$. Expansion of $w^3$ now permits
\[
 P_D=(M_D-3m^2)(w-m)-3m(w-m)^2-m^3,\qquad
 [P_D]\cdot b_D^*=\sigma_D\{(M_D-3m^2)\Pi'(m)+6m\Pi(m)+2m^3J\}.
\]
This uses the individual constant and linear terms of the physical polynomial, not just its leading coefficient.

For clarity the inherited optical input is (19) in research/cb3d-n2sw-20261218/review-size/manuscript.md at the commit named in Lemma M.1. It assumes the matched pair above with disk meridian between the two free intervals and walls, nonzero pressures with strictly monotone phases of the indicated opposite signs and spans, positive oriented stream and the stated strict $D_*>0$. For every wall of span $\ell_j<\pi$ put $n_j=\lfloor k|I_j|/\pi\rfloor$ and let $r_j\in(0,\pi-\ell_j)$ solve $\sin(\ell_j+r_j)=r_j$. Put $L_*=\max_{\ell_j<\pi} n_j[1+\cos(\ell_j+r_j)]/2$. The input is
\[
 X>L_*,\qquad u_*X^2 < 8X+(6C_-/D_*)Y u_*^2 .
\]
Substitution of (M5) gives (M6) since $C_-\ge0$. If $u_*L_*>8$, monotonicity of $X(u_*X-8)$ above that threshold further requires
$6C_-Y_{\max}u_*^2>D_* L_*(u_*L_*-8)$.
No bound from two short arcs has been used. For $C_-=0$ the substitution provides no improvement to the cap input. For $C_->0$ the right side uses a computable upper bound on the unknown stream mass. This last comparison uses (R1) and the specified optical input for the pure plane, whereas (M1) itself uses only the shell field.


Use AGENTS.md to verify the above proof for the statement.