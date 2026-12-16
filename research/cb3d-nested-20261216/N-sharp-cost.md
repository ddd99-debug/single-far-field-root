# N229. Sharp mass and directional cost of resolving an inserted wall

Fix $I=[m,M]\subset(0,\infty)$ with $m<M$. On $G=G_A$ let $H$ be the Dirichlet Laplacian and $H_0$ its form split across the complete $\Gamma_B$ (direct sum on $G_B$ and $\Omega$). For real $a\in I$ put
\[
      D_a=(H+a^2)^{-1}-(H_0+a^2)^{-1}
\]
using the bounded Yukawa solutions also on a bounded input like the unit $p$. Use the actual dimension three throughout. The radial variable has any fixed center, and $r_0$ is large enough to enclose both walls. With $\ell=\pi/(2k)$ use the bounded observation
\[
  (Lg)(r,\theta)=(r+\ell)g((r+\ell)\theta)-i r g(r\theta),
       \qquad r>r_0
\]
in $L^2(dr\,d\theta)$. Define, for $\lambda\ge0$,
\[
 c_\lambda(R)=\inf\left\{\|g\|^2_{L^2(G)}+\lambda\|Lg\|^2:
          \ \sup_{a\in I}\|D_a(p+g)\|_{L^2(G)}\le e^{-R}\right\}.
\]
The norms of the differences are finite. Indeed the unsplit solution's trace on $\Gamma_B$ produces the difference by a homogeneous Yukawa extension on both sides, with zero on $\Gamma_A$ and exponential decay at infinity.

Let $\mathcal H$ consist of all $\eta\in L^2(S^2)$ for which the incident $p+\int e^{ik\theta\cdot x}\eta(\theta)d\theta$ gives an exact match. Write $\mathcal S_A\mu=\mu+ikF_A^\mu/(8\pi^2)$ with the stage's FF4 normalization. Take the origin at the radial center (otherwise insert the unitary phase factors). Then
\[
 \boxed{\displaystyle
 \lim_{R\to\infty}\frac{c_\lambda(R)}{R}
 =\frac{4\pi^2}{k^2}\gamma
 \min_{\eta\in\mathcal H}
   \left[(1+4\lambda)\|\eta\|^2+
       \|\mathcal S_A(\delta_d+\eta)-\delta_d\|^2\right].}           \tag{1}
\]
An empty minimum is $+\infty$. The constant is explicit. Normalize
\[
 d\mu(t)=\frac{c\,dt}{\sqrt{(t^2-m^2)(M^2-t^2)}}\quad(m<t<M),
 \quad B(a)=\int_I\log\left|\frac{a+t}{a-t}\right|d\mu(t),
 \quad B(m)=1,\qquad
 \gamma=\int_I\frac{2t}{t^2+k^2}\,d\mu(t).
\]
The affine space is closed by boundedness of the exterior response on Herglotz data. A minimum on it is attained by coercivity and weak lower semicontinuity. In fact its direction space embeds in the finite shell eigenspace by restriction of the matched total and uniqueness outside. An additive nonzero smooth density is not being counted as the original illumination.

## Sharp lower bound

Here we use the two real signs from 76-DR545 and 546 (the original arguments in baseline/refs/HK33.txt). The improvement needed is the exact length of the interval of constant profiles. The function $B$ is harmonic on the right half-plane off $I$, vanishes on the imaginary axis, tends to zero at infinity and equals one on $I$. Continuity at the slit follows by uniform integrability of the logarithm including the endpoint square roots. On the interior the real tangential derivative is the principal value with factor $2t/(t^2-a^2)$, zero after the substitution $u=t^2$. Indeed the arcsine Cauchy integral off $[m^2,M^2]$ is, up to sign and a real constant, $[(z-m^2)(z-M^2)]^{-1/2}$ by the affine cosine substitution then tangent half-angle. Its boundary real part is zero. Equivalently integrate its analytic primitive and take boundary values. These facts also imply $0\le B\le1$.

Consider any feasible sequence with $\|g_R\|^2=O(R)$. Use $w_R$ the shell projection at $k^2$ of $(p+g_R)|_\Omega$. For a compact smooth test $h$ on the shell, $b_R=\langle h,w_R\rangle$, set
\[
    F_R(a)=(a^2+k^2)\langle h,D_a(p+g_R)\rangle,\qquad a_*=\pm ik .
\]
The local bound in 76-DR545 is $|F_R+b_R|\le C_h(1+R|a-a_*|)$ near $a_*$ for $\Re a\ge 1/R$. It uses the split pole and the unsplit norm on the test bounded by $C_h/\sqrt{\Re a}$ from the resolvent imaginary part. Globally $|F_R/(1+R(a-a_*))^8|\le C_h(1+|b_R|)$ there, by the same proof using the elementary resolvent bound and a fixed compact lift for the plane traces. In particular the plane contribution on the unsplit side after multiplication by $a^2+k^2$ is exactly $p$ minus the decaying solution with boundary $p$ on $\Gamma_A$.

For the maximum principle use $B(a)$ itself on the unshifted slit. On $\Re a=1/R$ it is bounded by $C/R$ uniformly for large $R$. On $I$ the normalized quotient is bounded by $C_h e^{-R}$ directly. The maximum principle for the log modulus (truncate at large radius) gives
\[
 |F_R(a)|\le C'_h(1+|b_R|)|1+R(a-a_*)|^8 e^{-RB(a)}.
\]
Since $RB(a_*+z/R)\to \gamma z$ for fixed real $z\ge 2$, first take $z$ fixed large to absorb the coefficient of $|b_R|$ by the local bound. A finite collection of tests gives bounded $w_R$. Thus $\limsup |F_R(a_*+z/R)|\le C''_h(1+z)^8 e^{-\gamma z}$ for every $z\ge2$.

Pass to a subsequence with convergent shell projections and weak limits of both radial profiles in $L^2(dt\,d\theta)$ (zero extension through $A$)
\[
       a_R=r e^{ikr}g_R(r\theta),\qquad
       b'_R=r e^{-ikr}g_R(r\theta),\qquad r=Rt .
\]
By 76-DR546 with this new exponent, on $0<t<\gamma$ the limits are
\[
 A_-(\theta)=\frac{2\pi i}k\eta(-\theta),\qquad
 A_+(\theta)=\frac{2\pi}{ik}
      [\mathcal S_A(\delta_d+\eta)-\delta_d](\theta),
 \quad \eta\in\mathcal H.
\]
To recall the support argument, at $a_*=-ik$ the free Green kernel with source $r\theta$ and the correction at $\Gamma_A$ have joint leading coefficient $e^{-ar}/(4\pi r)$ times the total at complex frequency $ia$ for $e^{a\theta\cdot x}$. The $O(r^{-2})$ remainder at a compact test contributes $O(R^{-1/2})$ after multiplying by $a^2+k^2$. At the other sign the limit uses the incoming resolvent. Dividing by $z$ bounds the Laplace transform of each limiting test discrepancy by a polynomial times $e^{-\gamma z}$. The moment argument with $s=e^{-t}$ gives zero discrepancy on $(0,\gamma)$. Uniqueness of continuation and injectivity on entire incidences fix the same profiles throughout this interval, and the split shell projection gives an actual zero outer trace.

On the same interval the weak incoming profile of $Lg_R$ is $-2i A_-$, since the translated weak tests differ only by a shift $\ell/R$ and the factor $e^{-ik\ell}=-i$. The outgoing profile is zero. The two modulations for the unfiltered function are asymptotically orthogonal on every fixed pair of tests by Riemann-Lebesgue. Weak lower semicontinuity, or testing against the sum of the two remodulated limits, gives
\[
 \liminf R^{-1}(\|g_R\|^2+\lambda\|Lg_R\|^2)
   \ge\gamma[(1+4\lambda)\|A_-\|^2+\|A_+\|^2].
\]
This proves the lower bound and the empty case.

## A radial construction attaining the same constant

Truncation at radius $R/m$ alone does not prove (1). Choose positive $t_j\in I$ with
\[
    R^{-1}\sum_j\delta_{t_j}\longrightarrow\mu,\qquad
    I_R(a)=\prod_j\frac{t_j-a}{t_j+a},\qquad
    \max_I |I_R|\le e^{-R-\sqrt R}.
\]
For example take an $N$-point quantile mesh of the probability $\mu/\mu(I)$. Its average potential has minimum on $I$ at least $1/\mu(I)-o(1)$: truncate the log kernel above, use uniform convergence for the continuous truncated kernel and then uniform monotone convergence for the limiting potentials. Thus one can take $N/R\to\mu(I)$ from above with enough excess to give the estimate (first use any fixed relative excess and then diagonalize). The product has modulus one on the imaginary axis.

For either $\omega=\pm k$, choose a smooth compactly supported bump $\psi$ far out on the positive half-line, with nonzero Laplace transform $\Psi(i\omega)$. Its support starts beyond a fixed radius $L_0$ exceeding the distances from all source centers below to $\bar B$, with positive margin. Form
\[
   J_R(a)=\frac{\Psi(a)I_R(a)}{\Psi(i\omega)I_R(i\omega)},\qquad
   \int_0^\infty e^{-ar} h_R(r)\,dr=\frac{J_R(a)}{a-i\omega}.
\]
These are ordinary causal convolutions. Each factor has kernel $-\delta_0+2t_j e^{-t_j r}{\bf1}_{r>0}$. The function $h_R$ vanishes through $L_0$, is smooth, and differs from $e^{i\omega r}$ by exponentially decaying terms at infinity for each fixed $R$ since $J_R(i\omega)=1$.

For every fixed $j\ge0$, on the positive real radius one has
\[
  (i\omega)^j e^{i\omega r}-h_R^{(j)}(r)
     =(i\omega)^j e^{i\omega r}{\bf1}_{r<\gamma R}+o_{L^2(dr)}(\sqrt R).   \tag{2}
\]
Indeed the Laplace transform on the left has numerator $(i\omega)^j-a^jJ_R(a)$ and denominator $a-i\omega$. At $a=i\omega+i\xi/R$ the product ratio tends to $\exp(-i\gamma\xi)$ by differentiating the log of each factor, whose derivative at $i\omega$ is $-2t_j/(t_j^2+\omega^2)$. The second derivatives are uniformly bounded per factor near $i\omega$. On the imaginary axis the numerator is bounded by $C_j\min(1,|\xi|)$ in this scaling by smooth rapid decay of $\Psi$, unimodularity and a derivative bound $O(R)$ near $i\omega$. Divide the transform by $R$, apply dominated convergence with majorant $C_j\min(1,1/|\xi|)$ in $L^2(d\xi)$, and use Plancherel. The estimate is independent of the centers.

First take an exact match for which $s=U-p$ outside a ball is a finite superposition or a compact-source integral of spatial derivatives of bounded order of $e^{i\omega|x-y|}/(4\pi|x-y|)$ at the two signs, with finite measures of centers $y$. Replace the remote parts by subtracting the same superposition $v_R$ with $h_R$ in place of $e^{i\omega r}$. Thus $g_R=s-v_R$ on $G$, unchanged on a neighborhood of $\bar B$. By (2),
\[
 g_R=s\,{\bf1}_{|x|<\gamma R}+o_{L^2(G)}(\sqrt R).
\]
To see this, work outside a fixed large ball. Derivatives produce bounded combinations of the radial derivatives in (2) divided by $|x-y|$ and higher inverse powers. Each centered cutoff differs from the original cutoff on an interval of bounded radial width. Its norm error for the fixed free kernels is $O(1)$, and integration against the finite measures preserves the estimates. In the fixed ball the subtracted kernels vanish by increasing $L_0$ initially. By the two far expansions, the scaled cost tends to $\gamma[(1+4\lambda)\|A_-\|^2+\|A_+\|^2]$. A shell of fixed width about the cutoff is negligible in the shifted norm.

Since the matched $U$ is a bounded generalized eigenfunction of both Laplacians, $D_a U=0$ (divide by $a^2+k^2$ and use bounded Yukawa uniqueness). For the tail $v_R$ the free Yukawa potential near $\bar B$ is exponentially small. In fact for one undifferentiated tail at $y$ it is
\[
       \frac1{4\pi}
       \frac{\sinh(a|x-y|)}{a|x-y|}
                  \frac{J_R(a)}{a-i\omega}.
\]
The identity follows by the spherical average of the Yukawa kernel at radius larger than $|x-y|$, obtained by integrating in the cosine of the polar angle. All needed spatial derivatives satisfy the same bound $C e^{-R-\sqrt R}$ uniformly for $a\in I$ near the walls, by differentiating the smooth expression there. The free potential restricts to each domain and its Dirichlet corrections on both sides have the same small $L^2$ bound by compact boundary lifting and the uniform positive mass. Hence $D_a(p+g_R)=-D_a v_R$ satisfies the requirement for all large $R$.

## General exact corrections

For an arbitrary $\eta\in\mathcal H$, the actual scattered wave is the outgoing potential of a compactly supported smooth source after cutting off inside a fixed large sphere, by the free equation and outgoing uniqueness. Approximate the incident density correction by fixed finite spherical harmonic sums $\eta_n$ in $L^2$. Each finite Herglotz sum outside a sphere has the required two-sign representation. For instance apply the constant-coefficient harmonic polynomials in $(ik)^{-1}\partial_x$ to the identity $\int e^{ik\theta\cdot x}d\theta=4\pi\sin(kr)/(kr)$. Apply the construction to the scattered wave and this finite sum, **keeping the actual scattered wave of $\eta$**. Treat the remaining Herglotz wave by cutting off directly at $2R/m$. Its removed part has free Yukawa potential near $\bar B$, with each fixed number of derivatives, bounded by $C(1+R)e^{-2R}\|\eta-\eta_n\|$ by the uniform pointwise bound. Its retained $L^2$ norm is at most $C\sqrt R\|\eta-\eta_n\|$ by majorizing the ball by a smooth scaled bump and using the Schur estimate for its Fourier transform on the sphere, as in 76-DR547. The same bound holds after $L$. Thus the combined input remains feasible for large $R$ for each fixed $n$. The limiting two amplitudes of the finite construction converge in angular $L^2$ to $A_\pm$ above. The triangle inequality in the combined norm and $n\to\infty$ prove the upper bound. No claim of a finite-mode matching experiment has been used.

## Consequences and limit of the argument

If the affine set is nonempty then
\[
 \lim_{\lambda\to\infty}\frac1\lambda
       \lim_{R\to\infty}\frac{c_\lambda(R)}R
       =\frac{16\pi^2}{k^2}\gamma\,\operatorname{dist}(0,\mathcal H)^2 .
\]
This follows by testing the minimum with a minimum-norm correction and dropping nonnegative terms for the reverse bound. In a pure match the costs per $R$ remain bounded uniformly in the fixed penalties after passage to the limit. In a match with no pure realization the limiting slope is strictly positive. In particular this detects the R998 correction, since the absence of a pure solution there already follows from the zonal result. No extension of the smooth uniqueness claim to arbitrary $L^2$ is needed. The finiteness of the unpenalized cost does not suffice.

For fixed finite $\lambda$, a sequence attaining a finite limit in (1) to $o(R)$ has the strong scaled approximation
\[
    g_R(r\theta)=r^{-1}\big(e^{ikr}A_+(\theta)+e^{-ikr}A_-(\theta)\big)
           {\bf1}_{0<r<\gamma R}+o_{L^2(G)}(\sqrt R).
\]
This follows from equality in the lower bound for the unfiltered norm and the two weak profiles, as the cost minimum is attained only at the unique optimizing density. The open step is to force a strictly positive slope or infinite cost from the actual two-wall structure. No such lower bound follows merely from the positive real-mass tests in this proof.
