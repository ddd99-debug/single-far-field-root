Run_id: 20261218T062032Z_e83fe5a6d07f. Statement: Fix a hypothetical physical N2 match with exactly one lower axial eigenvalue. Use (R1), (M1), (M2), the phase and stream hypotheses, and the frozen strict physical inequalities as specified in U.1. For any fixed nonempty finite set of interior points, a certificate (M3) of U.2 contradicts matching. The pole-cubic bound (U4) gives an explicit test involving only quadratic wall majorizations, the physical numbers, and extrema of known kernels. These tests apply also if a wall has span at least $\pi$ with the stated choices of lower bounds. Individual short-wall tests (10) can be imposed on the same positive measures.

More precisely, fix any finite list of common holomorphic tests and any finite supplementary strict comparisons (10) as in U.1. Impose their linear moment equalities (M1) together with (M2). If the prescribed vector is outside the relative interior of the moment cone, the full-support requirement already fails. Otherwise the following are equivalent for the **relaxed** problem with these equalities and the finite strict comparisons, including the full nonlinear inequalities (U1).

* There are no simultaneous finite nonnegative measures satisfying the equalities and every strict comparison.
* For $\alpha\ge0$ there is one certificate (M3) using the span of the fixed tests and affine tangents for all nonlinear costs. For $\alpha<0$, for every vector of tangent locations there is a certificate of the same algebraic form for the associated affine tests. In this latter assertion the weights and polynomials may depend on that vector. It suffices to range over any box containing all feasible moment values L.

When exclusion fails in the relaxation, finite atomic witnesses exist and one may also require full support by a separate perturbation. No wall or bulk mass compactness assumption is needed for this finite alternative. It gives neither a realization by physical pressures nor a decision that all actual candidates are excluded.. Proof:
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
A common axisymmetric Helmholtz solution smooth up to both nested coaxial walls and through the free axis, vanishing on both walls gives equality of their pressure polynomials by the shell identity alone. The absolute formula above uses the stipulated sole unit illumination. No assumption on the phase of q or on the shell spectrum is required for these identities.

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


# Joint pressure and stream comparisons

# Lemma U.1. Inputs for the comparison

## statement

Write x for $\rho$. Take the preceding physical hypotheses of the moment theorem with $\sigma_A=\varepsilon$, $\sigma_B=-\varepsilon$. In particular use the three actual measures
\[
 d\lambda_D=x^2 |W_D|\,dl,\qquad d\eta=x s\,dx\,dz
\]
on the compact meridian arcs and the closed meridian shell respectively. Use separate copies of the three supports. All have full support. Let $b_D^*=\sigma_D(-2J,\Pi'(0),-2\Pi(0))$. The linear equalities are (M2) with those two values and (M1) for a fixed finite list of common tests.

Here and below the following strict estimates are explicit conditional inputs from the **final theorem** and Part II, respectively, of research/cb3d-n2sw-20261218/review-extrav2/manuscript.md at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef. For the shell use its Jordan disk, positive oriented stream and nonvanishing pressures with strictly monotone opposite phases, spans $\ell_D>0$ of sum below $2\pi$, midpoint phases $\beta_D$, and the strict free gaps giving $D_*>0$. All measurements are for the single actual plane. To specify the input let
\[
 s_D=\sin\ell_D,\quad \alpha=s_A s_B,\quad C=\sin(\ell_A+\ell_B),
 \quad F=s_B e^{-2i\beta_A}+s_A e^{-2i\beta_B},\quad
 D_*=2[\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B)].
\]
Writing $B_t(\mu)=-ik\int_{-1}^\mu\bar f(v)e^{-ikvt}\,dv$, put
\[
 Z=-ik\int_{-1}^1 f(v)e^{ikvt}\,dv,\quad
 M_0=\int_{-1}^1\bar B_t\,\partial_\mu B_t\,d\mu+e^{-ikt}\bar B_t(1),
 \qquad b_0=e^{-2ikt}-e^{-ikt}\bar Z .
\]
Use the positive quantities
\[
 d_D=2\Re(e^{2i\beta_D}b_0)-2\cos\ell_D\,\Re(1+M_0)+2s_D\sigma_D\Im M_0,\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2),\qquad
 \mathcal E_t=\frac{d_A d_B}{4H}\left|(\log(d_A/d_B))'\right|^2
\]
where the last one is only required nonnegative. Primes here are derivatives in t. For each selected $t\in I_A$, let $r^2=x^2+(z-t)^2$, $\zeta=(z-t)/r$, and put
\[
 l_t=\zeta/r^4,\quad c_t^{\rm vol}=4\{r^{-6}+k^2(1+\zeta)(1-4\zeta)/r^4\},
 \quad L_t=\int l_t\,d\eta ,
\]
where in this part $L_t$ denotes a moment. The input is
\[
 \int c_t^{\rm vol}\,d\eta-T_t(L_t)>\mathcal E_t,\qquad
 T_t(v)=\frac{36k^2 C}{D_*}v^2+
 \frac{D_*}{H}\left|b_0'+\frac{6ikv}{D_*}(F-C b_0)\right|^2 .       \tag{U1}
\]
Additionally on short walls only, at any fixed $t_i\in I_{D_i}$ we may use
\[
 \int \kappa_i\,d\lambda_{D_i}>R_i,\qquad
 \kappa_i=h_{D_i}[-1/(w-t_i)].                                      \tag{U2}
\]
Here $R_i$ is exactly the known right side of (10) in that same manuscript. In detail, use the wall's sign $\sigma$, span $\ell$ and midpoint $\beta$. Put $c=e^{ikt}$,
$U(P,V)=[2\Re(e^{-2i\beta}P\bar V)-\cos\ell(|P|^2+|V|^2)]/\sin\ell$,
$\delta=U(c,cb_0)+2\sigma\Im M_0$. Replace $\partial_\mu B_t$ by $h(\mu)\partial_\mu B_t$ in its primitive starting at $-1$, with $h(\mu)=-ik\mu$, and include $h(1)$ multiplying the endpoint term in the definition of $M_0$ with that new primitive, obtaining $M_h$. Then $R_i=\delta'^2/(4\delta)-U(ikc,(cb_0)')-2\sigma\Im M_h$ evaluated at $t_i$. For this input $\delta>0$. No such inequality is assumed on an isolated long wall.

The coefficient of $v^2$ in $T_t(v)$ is $36k^2\alpha/H$. In all spans
\[
 c_t^{\rm vol}= V[-1/(w-t)]-12k^2l_t.                                \tag{U3}
\]

## proof

The frozen inputs have exactly these forms since $4I$ in the last theorem is the integral of $c_t^{\rm vol}$ and M.2 gives the left side of (U2). Expanding the angular factors gives $|F|^2-C^2=\alpha D_*$ and hence $|F-Cb_0|^2=\alpha D_*-CH$. In the quadratic coefficient the two C terms cancel. Equation (U3) follows by expanding $(1+\zeta)(1-4\zeta)$ and using the moment table. All kernels used on each relevant compact set are continuous, since each point singularity lies outside the set on which it is used.

# Lemma U.2. Continuous certificates and an explicit bound

## statement

For each nonlinear test take $u_{0t}+u_{1t}v\le T_t(v)$ on the interval of possible v. For $\alpha\ge0$ use an arbitrary tangent, including the affine case. For $\alpha<0$ use a secant across a proven finite interval, with the exact value as a constant on a singleton. For example (M5) gives the enclosing interval
\[
 \frac{Y_{\max}}{k^4}
 [\min(0,\min_{\bar M}l_t),\max(0,\max_{\bar M}l_t)] .
\]
Take nonnegative weights $\gamma_t,\theta_i$, of total sum one. The following three conditions are sufficient for exclusion, with $P_D$ real quadratics of degree at most two and P a common admissible holomorphic test.
\[
 \begin{split}
 h_D[P_D+P]&\ge\sum_{i:D_i=D}\theta_i\kappa_i\quad\text{on each entire wall},\\
 -V[P]&\ge\sum_t\gamma_t(c_t^{\rm vol}-u_{1t}l_t)\quad\text{on the entire closed shell},\\
 \sum_D [P_D]\cdot b_D^*&\le
 \sum_t\gamma_t(\mathcal E_t+u_{0t})+\sum_i\theta_i R_i .              \tag{M3}
 \end{split}
\]
For a restricted list of (M1) rows P belongs to its real span. Without a global lower bound, exactly the same display excludes simultaneous strict feasibility for the **affine tests** obtained by replacing T by those lines.

In particular write $\kappa_{D,t}=h_D[-1/(w-t)]$ for the common interior sources. Put
\[
 a=\frac{1}{12k^2}\max_{\bar M}\Big[-\sum_t\gamma_t(12k^2+u_{1t})l_t\Big],
 \qquad
 g_D=\sum_t\gamma_t\kappa_{D,t}+\sum_{i:D_i=D}\theta_i\kappa_i-a h_D[w^3].
\]
Use $\mathcal U_D(g)$ for the optimal upper bound (M4) on that wall at its prescribed moment. Assuming the relative interior tests pass, a necessary physical condition is
\[
 \sum_D\mathcal U_D(g_D)>
 \sum_t\gamma_t(\mathcal E_t+u_{0t})+\sum_i\theta_iR_i .             \tag{U4}
\]
This specialization uses the pole and cubic rows. It takes a single quadratic majorant per wall for a **combined** cost.

## proof

A secant of a concave quadratic lies below it between the endpoints. The proposed interval follows by nonnegativity and the mass bound. Integrate the first two comparisons in (M3), and use (M1) to cancel the common P. By (M2) this bounds the combined affine left sides by the scalar on the left in the last line. The strict comparisons require it to be strictly larger than the right side, which is impossible. In particular, for just one nonlinear test this would give exactly the desired $4I-T_t(L_t)\le\mathcal E_t$. In (U4) choose $P=\sum_t\gamma_t/(w-t)+a w^3$. By (U3), $-V[P]$ meets the second requirement, and the first is the requirement to majorize $g_D$. When the sum of upper bounds is finite, the two optimal quadratic majorants exist by M.3, giving (U4). Otherwise (U4) provides no exclusion. With only a short-wall constraint and P zero this is a one-wall bound that a true ordered short wall automatically meets. Applying it to B uses the **same** physical polynomial inferred from A. The common rows impose still further coupling.

# Lemma U.3. Duality for the joint tests

## statement

The finite alternative of the final theorem holds for the above linear moments, without any compactness assumption on their fibers.

## proof

On the disjoint union of the three compact sets let $\psi$ be the continuous vector of the equality rows. Its first two triples are the two wall moment curves extended by zero to the other components. Each common row is the triple $(h_A[P],h_B[P],-V[P])$. The prescribed vector is $b=(b_A^*,b_B^*,0,\ldots,0)$. Write K for the cone of all integrals of $\psi$ against finite nonnegative measures. Positive full support forces $b\in\operatorname{ri}K$, by the same supporting-functional argument as for M.2. Indeed a nontrivial support in the linear span at b would integrate a nonnegative, somewhere positive function to zero. This argument also works for a cone that is not closed, by taking the closure in its span and using equality of relative interiors of a convex set and its closure. Conversely for such b one can subtract a sufficiently small positive multiple of the moment of a fixed finite full-support measure and stay in K. Adding the measure back to a realization gives full support at b.

Assume now $b\in\operatorname{ri}K$. For any single continuous linear cost on this union with finite supremum at b, the proof of M.3 applies verbatim to $\psi$ in place of the wall curve. It gives a linear majorant by equality rows attaining that supremum as a dual value. In this application the coefficients are precisely the two quadratic polynomials and the combination P in (M3). No mass bound is needed. In particular when the positive mass is not controlled one cannot replace a missing majorant by a finite estimate. All linear cost values and finitely many moment values of a feasible measure can be realized by a finite atomic measure, by normalizing its mass and taking a convex combination on the compact vector image in finite dimensions. The zero measure requires no normalization. To retain strict feasibility with full support, mix a sufficiently small amount of a full-support realization at b into any feasible witness. Strictness persists by continuity in the finitely many integrals.

First take $\alpha\ge0$. On the convex fiber of measures at b write $d_i$ for each left side minus the corresponding right side of (U1) or (U2). They are concave functions of the measures. Their simultaneous hypograph in value space, i.e. the vectors componentwise below some vector of margins, is a nonempty convex lower set. If no measure gives all margins positive it is disjoint from the open positive orthant. Finite-dimensional separation against this open convex set gives nonnegative weights of total one, with weighted sum of margins at most zero on the fiber. Nonnegativity follows also by the downward rays, and the infimum on the open orthant is zero.

For clarity we prove that one affine tangent choice suffices, even if the measures do not have a converging subsequence. For the fixed weights the objective is of the form
\[
 y-\sum_j A_j v_j^2,\qquad A_j>0 .
\]
Here y is affine including the constants and all weighted affine terms, and $v_j$ are the moments $L_t$ with strictly positive weighted quadratic coefficients. Zero weights are ignored and affine terms need no optimization. Write $m\le0$ for the supremum, finite since the fiber is nonempty. Take a maximizing sequence. Its moment vectors are Cauchy, since the value at the midpoint of any two members equals their mean value plus $\sum_j A_j(v_j-v'_j)^2/4$ and is at most m. Hence the vectors tend to $v^*$ and y tends to $y^*=m+\sum A_j(v_j^*)^2$. The closure of the affine image $(v,y)$ is convex, and its objective is still bounded above by m by continuity. From the limiting point to any other point of the image take the one-sided derivative of the objective along their segment. This gives
\[
 y-\sum_j A_j(2v_j^* v_j-(v_j^*)^2)\le m .
\]
With no positive quadratic coefficients just use the affine bound. We have obtained a weighted affine majorization of the margins with supremum at most zero, exactly by using tangents to T. Applying the preceding linear duality to its nonconstant integral part produces (M3). The converse is U.2.

Finally let $\alpha<0$. For concave T each tangent is an upper bound, so strict feasibility after replacing T by any set of tangents implies strict feasibility of the original inequalities for that very measure. Conversely at any strict witness take the tangent at its actual L for each t. Thus feasibility is the union over tangent vectors of affine strict feasibility. Any box containing all feasible L suffices, or take the whole real space without such a bound. Negation requires **every** vector to admit an affine-test exclusion. The already proved affine case gives precisely (M3) for each vector. One tangent alone, unlike a valid secant, does not give a global exclusion in this case.

# Theorem. Exact finite moment alternative and physical upper comparisons

## statement
Fix a hypothetical physical N2 match with exactly one lower axial eigenvalue. Use (R1), (M1), (M2), the phase and stream hypotheses, and the frozen strict physical inequalities as specified in U.1. For any fixed nonempty finite set of interior points, a certificate (M3) of U.2 contradicts matching. The pole-cubic bound (U4) gives an explicit test involving only quadratic wall majorizations, the physical numbers, and extrema of known kernels. These tests apply also if a wall has span at least $\pi$ with the stated choices of lower bounds. Individual short-wall tests (10) can be imposed on the same positive measures.

More precisely, fix any finite list of common holomorphic tests and any finite supplementary strict comparisons (10) as in U.1. Impose their linear moment equalities (M1) together with (M2). If the prescribed vector is outside the relative interior of the moment cone, the full-support requirement already fails. Otherwise the following are equivalent for the **relaxed** problem with these equalities and the finite strict comparisons, including the full nonlinear inequalities (U1).

* There are no simultaneous finite nonnegative measures satisfying the equalities and every strict comparison.
* For $\alpha\ge0$ there is one certificate (M3) using the span of the fixed tests and affine tangents for all nonlinear costs. For $\alpha<0$, for every vector of tangent locations there is a certificate of the same algebraic form for the associated affine tests. In this latter assertion the weights and polynomials may depend on that vector. It suffices to range over any box containing all feasible moment values L.

When exclusion fails in the relaxation, finite atomic witnesses exist and one may also require full support by a separate perturbation. No wall or bulk mass compactness assumption is needed for this finite alternative. It gives neither a realization by physical pressures nor a decision that all actual candidates are excluded.

## proof

U.1 identifies all quantities and their normalizations, U.2 proves the continuous certificates and (U4), and U.3 proves the alternative. If the two strict positive quadratic wall controls of the moment theorem are available, (M2) bounds each wall mass by its prescribed integral divided by the positive minimum. With the cubic row included, (M5) then bounds the volume mass. In that case the equality fiber is weakly compact by compactness of bounded positive measures on compact metric spaces and continuity of the rows. The alternative itself did not take any limit of actual obstacles, or assume that a finite family of moments determines the three physical measures.


Use AGENTS.md to verify the above proof for the statement.