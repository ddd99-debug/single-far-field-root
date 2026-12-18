Run_id: 20261218T140335Z_c2887b2fbbf2. Statement: For the physical hypotheses of F1, the scalar exclusions (G1) hold at both real ranks as defined and derived in F1a. The lower point of the common pair has incident modulus $e^{kT}$. In the real rank-one configuration of F2–F4, (G2) is required for at least one common point at each prescribed height, and the simultaneous test (G3) holds with the calibrated H and any budget as specified in G3. If the real shell mode decomposition there is $\Psi=\beta v+\gamma W$ with $g_v\ne0$, then
\[
 \beta=\frac{\int_{\partial B}[(W_\rho/k)\partial_{\nu_B}(v_\rho/k)
 -(v_\rho/k)\partial_{\nu_B}(W_\rho/k)]\,dS}
 {2\pi k\int_{-1}^1 (1-\mu^2)|g_v|^2\,d\mu}.
\]
These conclusions require no restrictions on folds. They exclude ranges of inner data versus outer radius without deciding all cases.. Proof:
# Lemma F1. A common root at each prescribed height

## statement

Use any $k>0$, a unit direction d taken as positive z and the sole incident plane $p=e^{ikz}$. Assume sound-soft materials A and B are bounded nonempty connected open subsets of three-space with compact connected smooth embedded one-sided walls, connected individual exteriors, $\bar A\subset B$, both invariant about the z axis and meeting it in open material. The total fields solve the exterior Helmholtz equation with full zero wall traces, and their scattered parts are Sommerfeld outgoing with identical complex amplitudes in the convention $e^{ikr}f/r$. Assume their common total $U=U_A$ has nonzero normal derivative at a point of maximum radius of B. These are consequences or hypotheses of the physical one-lower-level configuration. Put $R_D=\max_{\bar D}\rho$ and $\Delta=R_B-R_A>0$, where $\rho$ is distance from the common axis.

For **every** $0<T<\Delta$ there exist $\rho>R_B$ and real x such that the principal exterior continuation satisfies
\[
                      U(\rho,x-iT)=U(\rho,x+iT)=0.                  \tag{F1}
\]
There is no assumption of a standing-wave extension.

## proof

Rotational invariance follows by exterior uniqueness. Rellich and continuation identify both fields outside B and $U_A$ is analytic through the B wall. Write $q=\partial_{\nu_A}U_A$ for material normal derivative. Then
\[
 U=p-S_A^+ q,\qquad
 S_A^+ q(\rho,z)=\int_{\partial A}\frac{e^{ik r}}{4\pi r}q(y)\,dS_y,
 \qquad r^2=|(\rho,0)-y_\perp|^2+(z-y_3)^2 .
\]
On real exterior arguments this follows by extending U by zero in A, obtaining source $q\,dS$ for $\Delta_{\mathbb R^3}+k^2$, and using uniqueness for the entire outgoing difference. For real $\rho>R_A$ and $|\Im z|<\rho-R_A$ the real part of the radicand is positive. The positive-real-part root gives holomorphy locally in both variables, taking the transverse square as bilinear in the complex extension. Use also $U^\#(\rho,z)=\overline{U(\bar\rho,\bar z)}$. In the strip $|\Im z|\le T$ at $\rho\ge R_B$ all simultaneous zeros are bounded. Indeed $|\Im r|\le|\Im z|$ by squaring the real and imaginary parts of the root, and the denominators tend uniformly to infinity as $\rho+|\Re z|\to\infty$. The plane is bounded below in modulus by $e^{-kT}$. This also excludes an identically zero height fiber.

Near the given maximum the meridian wall is the analytic graph $\rho=b(z)$ obtained from a regular real projection of U by the implicit function theorem. Its radial derivative in this use of the theorem is nonzero because the normal is radial. The graph cannot be constant by the fiber observation. Both U and $U^\#$ vanish along the holomorphically extended graph by the identity theorem. The real analytic maximum has finite even order, so for $\rho>R_B$ sufficiently close to $R_B$ there are simultaneous roots with $|\Im z|<T$. Indeed $R_B-b(z)$ is an even power of a local holomorphic coordinate, by factoring its zero and taking a root of the nonvanishing factor.

Suppose there is no simultaneous root at $|\Im z|=T$ with $\rho>R_B$. The set of radii greater than $R_B$ carrying a simultaneous root in this open strip contains a right interval and is bounded. Take the supremum of the right endpoints of the intervals starting at $R_B$ contained in the set. A sequence approaching this supremum from the left has a limiting root strictly inside the strip by compactness and the supposition. Around this root isolate a small height disk free of other zeros of U at the limiting radius, with its boundary free of zeros for all nearby radii. The product of the $U^\#$ values over the zeros of U in this disk, with multiplicities, is holomorphic in the radius. The argument principle gives their fixed count and gives the power sums of the values by integrating $(U^\#)^j U_z/U$ on the circle with factor $1/(2\pi i)$. Newton's identities give the product. The accumulating radii make this product identically zero, extending the interval, a contradiction. Thus both heights occur by conjugate reflection of the simultaneous system. This proves (F1) on the principal sheet, with no choice of a single simple branch along the whole way.

# Lemma F1a. Real rank for the matched field

## statement

Under F1 let $V$ be the real span of the two real components of $U$ restricted to the shell (in the one-lower-level application this equals the full real axial Dirichlet space at $k^2$ by the frozen spectral theorem, an identification not needed here). For $v\in V$ put
\[
 g_v(\omega)=-\frac1{4\pi}\int_{\partial A} e^{-ik\omega\cdot y}\partial_{\nu_A}v(y)\,dS_y.
\]
The real rank is the real dimension of the image of this map into complex functions of the real direction. It is one or two. At rank one there exists a unit complex $\alpha$ for which $W=\Re(\alpha U)$ satisfies $g_W=0$. Then $\Psi=\Im(\alpha U)$ complements W and for any real complementary mode $v\in V$ one has $\Psi=\beta v+\gamma W$ on the shell with real $\beta\ne0,\gamma$, and $f=i\bar\alpha\beta g_v$.

## proof

Any nontrivial real relation vanishing in the shell holds throughout the connected exterior of A by analyticity. At a fixed real height where the corresponding sinusoid of the incident plane is nonzero, let the radius tend to infinity to contradict decay of the scattered term. Thus $\dim_\mathbb R V=2$. The transform is unchanged if A is replaced by B by Green's formula on the shell with its inner normal sign. The complex-linear extension sends $U|_\Omega$ to $f$ by the layer formula in F1. If this were identically zero, Rellich and exterior continuation would force the scattered field to vanish outside A, impossible on the wall. Hence the real rank is positive. At rank one take a generator $a\Re U+b\Im U$ of the kernel with $a^2+b^2=1$. Set $\alpha=a-ib$. The two rotated projections are independent, whence the decomposition and the identity for f by linearity. Where needed, $\Omega=B\setminus\bar A$.

# Lemma F2. A direct pressure threshold

## statement

Use the far transform
\[
 f(\mu)=-\frac1{4\pi}\int_{\partial A} e^{-ik\omega\cdot y}q(y)\,dS_y,\quad
 \mu=\omega_z .
\]
One may replace q throughout the source representation by any fixed smooth axial density $q'$ with the same transform, and put $M=(4\pi)^{-1}\int_{\partial A}|q'|\,dS$. In particular, at real rank one suppose $W=\Re(\alpha U)$ is the silent real component with $|\alpha|=1$, so $g_W=0$. If $\Psi=\Im(\alpha U)=\beta v+\gamma W$ on the shell for a real complementary mode v, use
\[
             M=\frac{|\beta|}{4\pi}\inf_{\lambda\in\mathbb R}
                   \int_{\partial A}|\partial_{\nu_A}(v+\lambda W)|\,dS .       \tag{F2}
\]
For every $0<T<\Delta$ one has
\[
 1 < \frac{M}{\sqrt{\Delta^2-T^2}}
       \max_{0\le b\le1}\sqrt{1-b^2}\,e^{-kT(1-b)}.
 \quad\text{Consequently}\quad
 \Delta <\min\left\{M,\left(\frac{3\sqrt3\, M^2}{2e k}\right)^{1/3}\right\}.      \tag{F3}
\]

## proof

The far transform formula is the large-radius expansion of the layer. Rellich and exterior continuation give the same outgoing layer on real exterior points for any such replacement, hence on the strip by analyticity. In (F2) use $q'=i\bar\alpha\beta\,\partial_{\nu_A}(v+\lambda W)$. The infimum is attained by continuity and growth at infinity, since the normal trace of W is not identically zero by Cauchy uniqueness and nontriviality. The expression is invariant under real rescaling of v and addition of W with the corresponding change of $\beta$.

Use the lower height of (F1), where the plane modulus is $e^{kT}$. For $d_y=|(\rho,0)-y_\perp|>\Delta$ write $r=a-iTb$ with $a>0$. Then $ab=x-y_3$ and $d_y^2=(a^2+T^2)(1-b^2)$, so $|b|<1$ and
\[
 |r|^2=\frac{d_y^2}{1-b^2}-T^2(1-b^2).
\]
The kernel after division by $e^{kT}$ is strictly bounded in modulus, omitting $1/(4\pi)$, by the factor in (F3) without M. This gives the first assertion. Already at a real maximum the distance to A is at least $\Delta$ and is strictly larger on a nonempty open wall patch where $q'$ is not zero somewhere. Indeed equality of the transverse distance requires the single target azimuth at positive source radius. Thus $\Delta<M$. Also $\sqrt{1-b^2}e^{-kT(1-b)}\le (e kT)^{-1/2}$ by maximizing $\sqrt{2s}e^{-kTs}$ over $s\ge0$. Use $T=\Delta/\sqrt3$ to obtain (F3).

# Lemma F3. The outer cylindrical representation

## statement

Define $K(z)=\int_0^\infty e^{-z\cosh u}\,du$ for $\Re z>0$ and use the right-hand limit at $z=-is$, $s>0$. Write $\mathsf I_0(t)$ for the modified Bessel function given by the circular mean of $e^{t\cos\varphi}$, also denoted $I_0$ in (F7) only. It is not a real-point moment. For $\rho>R_A,\ |\Im z|<\rho-R_A$,
\[
 U=e^{ikz}+\frac{k}{\pi}\int_{\mathbb R} f(\mu)e^{ik\mu z}
                         K(k\rho\,\ell(\mu))\,d\mu,\quad
 \ell(\mu)=
 \begin{cases}-i\sqrt{1-\mu^2},&|\mu|<1,\\
               \sqrt{\mu^2-1},&|\mu|>1 .
 \end{cases}                                                       \tag{F4}
\]
Use the entire continuation of the actual amplitude in the cosine variable. The two ranges are called propagating and evanescent. One has
\[
 |K(-is)|\le\sqrt{\frac{\pi}{2s}},\qquad
 \Im K(-is)=\tfrac\pi2 J_0(s).
\]

## proof

First set $v=\cosh u-1$ in K and rotate the positive v ray by $-\arg z$ in the representation
\[
 K(z)=e^{-z}\int_0^\infty e^{-zv}\frac{dv}{\sqrt{v(2+v)}}.
\]
Use the branch positive on the initial ray. For $|\arg z|<\pi/2$ the small and large arcs vanish by the integrable square-root singularity and exponential decay, respectively. On the rotated ray the bound is $e^{-\Re z}\sqrt{\pi/(2|z|)}$, using $|2+v|\ge2$. The limit to the imaginary axis at nonzero points exists by dominated convergence in the rotated formula.

For the axial Fourier transform $\widehat a(\xi)=\int e^{-i\xi z}a(z)\,dz$, first use $e^{-\lambda \sqrt{r^2+z^2}}/\sqrt{r^2+z^2}$ with $r>0$, $\lambda>0$. Substitution $z=r\sinh u$ gives transform $2K(r\sqrt{\xi^2+\lambda^2})$ by shifting the hyperbolic variable through angle $\arctan(\xi/\lambda)$ in the cosh expression. In detail, $\lambda\cosh u+i\xi\sinh u=\sqrt{\xi^2+\lambda^2}\cosh(u+i\arctan(\xi/\lambda))$ and the vertical sides decay exponentially. Both sides are analytic for $\Re\lambda>0$ with the root of positive real part, hence the identity holds there. Fourier inversion for $\lambda=\epsilon-ik$ passes to the limit $\epsilon\downarrow0$: $|\xi^2+(\epsilon-ik)^2|^2=(\xi^2-k^2)^2+2\epsilon^2(\xi^2+k^2)+\epsilon^4$. Thus the preceding bound gives integrable endpoint majorants $C|\xi^2-k^2|^{-1/4}$ and an exponential bound in the tails, uniformly on compact positive ranges of r. For real z compare imaginary parts of the limit with
\[
 \frac{\sin(k\sqrt{r^2+z^2})}{\sqrt{r^2+z^2}}
 =\frac{k}{2}\int_{-1}^1 e^{ik\mu z}J_0(kr\sqrt{1-\mu^2})\,d\mu
\]
from spherical averaging. Evenness of the kernel in $\xi$ and Fourier injectivity give the stated imaginary part, using continuity on the open band.

For a source transverse variable of radius $\rho_y<\rho$, averaging $K(a|(\rho,0)-y_\perp|)$ over the source azimuth yields $K(a\rho)\mathsf I_0(a\rho_y)$. Indeed $K''+K'/z-K=0$ by integrating the derivative of $\sinh u\,e^{-z\cosh u}$. Therefore the circular average solves the radial modified Helmholtz equation in the source disk with center value $K(a\rho)$, and the regular radial series is unique. This applies first at $\Re a>0$ and passes to nonzero imaginary a by the rotated representation. Substitution in the inverted layer yields (F4), since
\[
 f(\mu)=-\frac1{4\pi}\int_{\partial A}q'(y)e^{-ik\mu y_3}
               J_0(k\rho_y\sqrt{1-\mu^2})\,dS_y
\]
is entire by the even Bessel series, and the Bessel factor for $|\mu|>1$ is $\mathsf I_0(k\rho_y\sqrt{\mu^2-1})$. That factor is bounded by $\exp(k R_A\sqrt{\mu^2-1})$. Absolute convergence locally uniformly in the strip and analyticity give the extension of the formula.

# Lemma F4. The complementary field and the cost of a fixed height

## statement

In the rank-one case of F2 put $f=i\bar\alpha g_\Psi$, $H=kg_\Psi/2$, $P(z)=\Re(\alpha e^{ikz})$, $Q_0(z)=\Im(\alpha e^{ikz})$ on the real line with the real sinusoids then continued holomorphically. At each of the points (F1) with $z=x\pm iT$,
\[
 \begin{aligned}
 P(z)&=\int_{-1}^1 H(\mu) J_0(k\rho\sqrt{1-\mu^2}) e^{ik\mu z}\,d\mu,\\
 0&=Q_0(z)+\frac{2}{\pi}\int_{-1}^1 H(\mu)\Re K(-ik\rho\sqrt{1-\mu^2})e^{ik\mu z}\,d\mu\\
 &\hspace{20mm}+\frac{2}{\pi}\int_{|\mu|>1} H(\mu)K(k\rho\sqrt{\mu^2-1})e^{ik\mu z}\,d\mu .
 \end{aligned}                                                     \tag{F5}
\]
For either rank, writing $I=\Im f(1)$, one must have
\[
 \begin{split}
 1&<\sqrt{(I/R_B)e^{-2kT}\mathsf I_0(2kT)}
       +\frac{k}{\pi}\int_{|\mu|>1}|f(\mu)| K(kR_B\sqrt{\mu^2-1})\,e^{kT(\mu-1)}\,d\mu\\
 &\le\sqrt{(I/R_B)e^{-2kT}\mathsf I_0(2kT)}+\frac{2M}{\pi k(\Delta-T)^2}.
 \end{split}                                                       \tag{F6}
\]
All occurrences of $f,H$ outside the cosine interval use the analytic continuation specified in F3.

## proof

Rank one gives $\alpha f=i g_\Psi$ by linearity and the silent projection. The relation $H(-\mu)=\overline{H(\mu)}$ holds on the whole real line since the real normal density has that symmetry in F3. Multiply (F4) by $\alpha$ and split into real and imaginary parts at real heights. The integral of $H e^{ik\mu z}$ times each real even kernel on a symmetric interval is real there. The imaginary part of K from F3 gives the first row. The other component gives the second equation on a zero. Continue the two component formulas as holomorphic functions in height and use the two conjugate zeros, which kill both components separately. In particular the term for $|\mu|>1$ occurs in the companion, not in the interpolation by the entire projection. Repeating only that interpolation cannot evaluate its contribution.

For the optical identity use Green's bracket $(4\pi)^{-1}\int(v\partial_n w-w\partial_n v)$ of $\bar U,U$ outside A. It vanishes on the wall. At infinity the incident square vanishes by regularity, the scattered square gives $ik\int_{-1}^1|f|^2$, and the two other terms give $-f(1)+\overline{f(1)}$. For example the conjugated plane against the outgoing wave has integral $\frac12\int_{-1}^1 e^{ikR(1-\mu)}(ikR(1+\mu)f+O(1))d\mu$. Integration by parts leaves the upper endpoint with minus sign. The remainders are differentiably bounded by the compact source representation, including in cosine by axial evenness at the poles. Thus $\int |f|^2=2 I/k$ on the propagating interval with $I>0$ by nontransparency (Rellich and the nonvanishing plane on A).

At the lower height of (F1) divide (F4) by the plane modulus. The absolute value of the contribution from $|\mu|<1$ is bounded by
\[
 \frac{k}{\pi}\sqrt{\frac{2I}{k}}\,
 \left(\frac{\pi}{2k\rho}\int_{-1}^1
       \frac{e^{2kT(\mu-1)}}{\sqrt{1-\mu^2}}\,d\mu\right)^{1/2}
 =\sqrt{(I/\rho)e^{-2kT}\mathsf I_0(2kT)} .
\]
Using $\rho>R_B$ is strict. For the other range K is positive decreasing, giving the first inequality of (F6). Set $\lambda=\sqrt{\mu^2-1}$. Then $|f(\mu)|\le M e^{kR_A\lambda}$, $\mu-1\le\lambda$ and $|d\mu|=\lambda\,d\lambda/\sqrt{1+\lambda^2}$ in magnitude on each side (with limits reordered). The two tails together contribute at most
\[
 \frac{2kM}{\pi}\int_0^\infty\int_0^\infty
    \lambda e^{-k(\Delta-T)\lambda\cosh u}\,du\,d\lambda
 =\frac{2M}{\pi k(\Delta-T)^2},
\]
using $R_B\cosh u-R_A-T\ge(\Delta-T)\cosh u$. This proves (F6).

# Lemma F5. Radius exclusions at both real ranks

## statement
Under the nested physical hypotheses of Lemma F1, with no condition on the real rank, the test (F6) must hold for every $0<T<\Delta$. In particular for each $0<\theta<1$ the strictly decreasing function
\[
 B_\theta(s)=
 \sqrt{\frac{I}{R_A+s} e^{-2k\theta s} I_0(2k\theta s)}
   + \frac{2M}{\pi k(1-\theta)^2s^2},\qquad s>0                         \tag{F7}
\]
has a unique level-one point and the radial gap $\Delta$ lies strictly below it. Here $I=\Im f(1)>0$ is the forward imaginary part in $e^{ikr}/r$ units and M is any admissible source mass of F2. Lemma F2 gives a further explicit radius threshold. At real rank one the two companion equations (F5) are required at common roots, with the source bound of F2 optimized over addition of the silent direction. Real rank refers to Lemma F1a. At the lower evaluation point the plane has modulus $e^{kT}$. The estimates hold also at folded walls. They exclude intervals and do not rule out all matches.

## proof

Apply F1–F4 with $T=\theta\Delta$. The factor $e^{-t}\mathsf I_0(t)$ is a circular mean of $e^{-t(1-\cos\varphi)}$, positive and strictly decreasing for $t>0$. Both terms of (F7) are continuous and strictly decreasing, and their sum has limits infinity and zero. This proves the threshold assertion. If one prefers a test without solving a scalar equation, (F3) already gives one. At the lower nonreal height $x-iT$ the incident modulus is $e^{kT}$, becoming one after division by $e^{kT}$. A diffuse incident term can change that value and the optical balance. Neither the projected wall identities for arbitrary shell solutions nor optical balance for a trial amplitude alone gives the fixed-height pair (F1).

# Lemma G1. Orthogonal parity rows at either real rank

## statement

Use F1 through F4 above. Write $\tau=kT$, $s=k\rho\sqrt{1-\mu^2}$ on the open propagating band, $K_p=K(-is)$ there, and put
\[
 c(\mu)=\frac{\cosh(\tau\mu)}{\cosh\tau},\qquad
 l(\mu)=\frac{\sinh(\tau\mu)}{\sinh\tau},\qquad
 A_c=\frac{2\cosh^2\tau}{1+\mathsf I_0(2\tau)},\quad
 A_l=\frac{2\sinh^2\tau}{\mathsf I_0(2\tau)-1}.
\]
For $a=c,l$ set
\[
 E_a=\frac{k}{\pi}\int_{|\mu|>1}|f(\mu)|K(k R_B\sqrt{\mu^2-1}) |a(\mu)|\,d\mu,
 \qquad E_0=\frac{2M}{\pi k(\Delta-T)^2}.
\]
At every prescribed $0<T<\Delta$ a match at either rank requires
\[
   I>R_B\{A_c(1-E_c)_+^2+A_l(1-E_l)_+^2\},\qquad E_c\le E_l\le E_0.    \tag{G1}
\]
Here $x_+=\max(x,0)$. In particular $A_l>A_c>1$. For fixed inner data and $0<\theta<1$, substituting $T=\theta\Delta$ and $E_0$ for both costs gives an upper radius threshold determined by a single scalar equation.

## proof

Use the two zeros of F1. Take the sum and the difference (lower height minus upper) of (F4), normalized respectively by $2\cosh\tau$ and $2\sinh\tau$. The incident term is the *same* $e^{ikx}$ both times. The two propagating rows on the complex space $L^2[-1,1]$ have kernels $(k/\pi)e^{ik\mu x}K_p a$. They are orthogonal by parity even if $f$ has no symmetry. Since
\[
 \int_{-1}^1\frac{a^2}{\sqrt{1-\mu^2}}\,d\mu=\frac{\pi}{A_a},
\]
F3 bounds their squared norms by $k/(2\rho A_a)$. Each absolute output must be at least $(1-E_a)_+$ by the positive decreasing kernel off the band. Apply Bessel's inequality with $\|f\|^2=2I/k$, then use $\rho>R_B$ and $I>0$. This proves the strict sign also when both lower estimates vanish.

For $m\ge1$, $c(m)\le l(m)\le m e^{\tau(m-1)}$ by monotonicity of tanh and concavity of $1-e^{-2\tau m}$ with value zero at $m=0$. With $\lambda=\sqrt{m^2-1}$, $m\,dm=\lambda\,d\lambda$. Using $|f(\pm m)|\le M e^{kR_A\lambda}$, the same double integral as in F4 gives $E_l\le E_0$. In the open band $|l|<c<1$, and both absolute weights decrease strictly as $\tau$ increases at $0<|\mu|<1$ by the strict increase of $v\tanh v$ and $v\coth v$ for $v>0$. The integral formula proves the assertions about $A_c,A_l$. With $T=\theta\Delta$, the right side using $E_0$ is continuous, zero for small gaps and strictly increasing from zero to infinity once positive. Its unique crossing of I bounds $\Delta$ strictly from above.

# Lemma G2. The rank-one companion costs a second row

## statement

At rank one use F4 and $H(-\mu)=\overline{H(\mu)}$, with $\|H\|^2=kI/2$ on the propagating interval. Set $J=J_0(s)$ and $B_p=(2/\pi)\Re K_p$. Use the point $(\rho,x+iT)$ from F1. Put $\vartheta=kx+\arg\alpha$ and
\[
 E=\frac{2}{\pi}\int_{|\mu|>1}H(\mu)K(k\rho\sqrt{\mu^2-1})e^{ik\mu (x+iT)}\,d\mu,
 \quad e=(\Re E/\cosh\tau,\Im E/\sinh\tau)^t,
\quad
 Z=\begin{pmatrix}\cos\vartheta&-\sin\vartheta\\-\sin\vartheta&-\cos\vartheta\end{pmatrix}
      -\binom{0}{1}e^t .
\]
Writing $\|\cdot\|_*$ for the sum of singular values, one necessarily has
\[
 I>\rho A_c\|Z\|_*^2\ \ge\ \rho A_c \max(1,2-E_l)^2,\qquad
 \rho>R_B,\qquad \min_{\bar A}y_3-M\le x\le\max_{\bar A}y_3+M .        \tag{G2}
\]
Consequently $I>R_B A_c\max(1,2-E_0)^2$ for every $0<T<\Delta$. The latter bound, with $T=\theta\Delta$, also has a unique threshold in $\Delta>0$ if $I>R_A$ and already contradicts a match if $I\le R_A$.

## proof

Write $He^{ik\mu x}=h_c+ih_l$ with real even and real odd parts on the real line. The two equations (F5), split at the upper complex height, give
\[
  Z=\int_{-1}^1 \binom J{B_p} (c h_c,\,-l h_l)\,d\mu .
\]
Indeed the imaginary part of the first integral in (F5) is $-\int J h_l\sinh(\tau\mu)$ and the companion row has target $-Q_0-E$. The norm of the normalized tail vector is bounded by $E_l$: its integrand is $(2/\pi)K(c h_c,-l h_l)^t$ off the band with $c\le |l|$ there and $2|H|=k|f|$. The first row of Z has length one, while the unperturbed matrix has two unit singular values, so the triangle inequality gives $\|Z\|_*\ge\max(1,2-E_l)$.

On the band $|l|\le c$. Use the triangle inequality for the nuclear norm, the product formula for a rank-one matrix, and scalar Cauchy–Schwarz. This gives
\[
 \|Z\|_*^2\le\int c^2(J^2+B_p^2)\,d\mu\ \int |H|^2\,d\mu
  < \frac{2}{k\rho A_c}\frac{kI}{2}.
\]
Indeed $J^2+B_p^2=4|K_p|^2/\pi^2$, and F3's ray estimate is strict for each $s>0$ because $|2+iv|>2$ at $v>0$ on the rotated ray. For the x bound, at the lower zero of F1 use $|\Im r|\le T$ and $|r|^2\ge\Re(r^2)>(x-y_3)^2$. The outgoing layer must equal the plane of modulus $e^\tau$, forcing the stated distance bound to the height interval. The threshold claim follows by strict increase, as in G1, with the right-hand limit at gap zero equal to $R_A$.

# Lemma G3. Simultaneous interpolation and the flux budget

## statement

Under G2 take $t>0$, $d_t=t(1+\mu^2)+(1-\mu^2)$, and use the real Hilbert space of Hermitian functions on $[-1,1]$ with inner product $\Re\int d_t H_1\bar H_2$. For any finite set of real double height zeros of $W=\Re(\alpha U)$ in its entire representation (including open wall radius extrema), take the two rows
\[
 J e^{-ik\mu x}/d_t,\quad -i\mu J e^{-ik\mu x}/d_t
 \quad\text{with targets }\cos\vartheta,\ -\sin\vartheta .
\]
At any upper nonreal height zero of the entire W take
\[
   J e^{-ik\mu x} c/d_t,\quad -i J e^{-ik\mu x} l/d_t
   \quad\text{with targets }\cos\vartheta,\ -\sin\vartheta .
\]
Use each point's own $\rho,x,T$, including any further known W contact. For the points of F1 include also both rows with $B_p$ replacing $J$ and targets the second row of $Z$. Use only one calibrated phase and one actual continued H for every tail. Write $K_t$ for the real Gram matrix of all the listed vectors and b for the target column.

Take $X=U_z/k-iU,\ Y=U_\rho/k$. Write $\Gamma_F=\int_{\partial B}\Im(\bar F\partial_{\nu_B} F)\,dS$. For any common budget $\Gamma_X^2/D_X+\Gamma_Y^2/D_Y\le \mathcal B$ with finite positive $D_X,D_Y$ (e.g. when supplied by a shell estimate), necessarily $b\in\operatorname{Ran}K_t$ and
\[
 \frac{8\pi}{k}b^t K_t^\dagger b
 \ \le\ t\Gamma_X+\Gamma_Y
 =\frac{8\pi}{k}\|H\|_{d_t}^2
 \ \le\sqrt{\mathcal B(t^2D_X+D_Y)} .                                \tag{G3}
\]
A procedure separating the new companion equations from the standing-wave interpolation is given in the proof.

## proof

The entire representation follows by the standing component formula in F4 (equivalently take the real part of the rotated outgoing formula there on $\rho>R_A$ and continue the real solution). Its right side is entire by the Bessel series. On either wall take real exterior limits, and differentiate tangentially at a radial extremum, where the tangent is vertical. The W equations follow by direct real and imaginary parts as in G2, and by $\partial_z/k$ at the double points. In particular for real points the derivative uses $-i\mu$ in the representative because the second argument of the inner product is conjugated. The companion rows follow from G2. All rows are in the Hilbert space by F3's square integrable endpoint bound and $d_t\ge 2\min(t,1)>0$. For the row operator $R$ one has $K_t=RR^*$, whose range equals the range of $R$ by finite-dimensional orthogonality. If compatible, the least norm solution is $R^*K_t^\dagger b$ by orthogonal decomposition into the row span and its orthogonal complement.

For example, start with the standing rows, with least norm solution $H_s$ and row-span projection $\Pi_s$. Let $D$ send H to the remaining companion outputs, with targets $b_d$. Check
\[
  r=b_d-DH_s\ \in\operatorname{Ran}G,\qquad G=D(1-\Pi_s)D^* .
\]
The minimum squared norm increases by exactly $r^tG^\dagger r$ by the same argument in the orthogonal complement. This is a necessity with frozen tails. When only bounds on tails are available one may weaken it by minimizing over the allowed tails. There is no extension assertion for the minimizing interpolant.

The outgoing solutions $X$ and $e^{i\phi}Y$ (azimuth $\phi$) arise from $(\partial_z/k-i)$ and $(\partial_{x_1}+i\partial_{x_2})/k$ annihilating p, with the second expression smooth on the axis. Their amplitudes are $i(\mu-1)f$ and $ie^{i\phi}\sqrt{1-\mu^2}f$. Integrating the imaginary Green identity to infinity, the azimuthal factor contributes no normal derivative on the axial wall. Thus their material fluxes are $2\pi k$ times the integrals of $(1-\mu)^2 |f|^2$ and $(1-\mu^2)|f|^2$. Now $|f|^2=4|H|^2/k^2$ is even. The two identities yield (G3) by projection and by the two-term Cauchy inequality respectively. In unweighted angular norm the real rows at one radius alone are orthogonal with squared norms $I_0,I_2$ (the two moments of $J^2$ of orders zero and two), yielding $kI\ge2(\cos^2\vartheta/I_0+\sin^2\vartheta/I_2)$.

# Theorem. Joint conditional exclusions for one fixed plane

## statement
For the physical hypotheses of F1, the scalar exclusions (G1) hold at both real ranks as defined and derived in F1a. The lower point of the common pair has incident modulus $e^{kT}$. In the real rank-one configuration of F2–F4, (G2) is required for at least one common point at each prescribed height, and the simultaneous test (G3) holds with the calibrated H and any budget as specified in G3. If the real shell mode decomposition there is $\Psi=\beta v+\gamma W$ with $g_v\ne0$, then
\[
 \beta=\frac{\int_{\partial B}[(W_\rho/k)\partial_{\nu_B}(v_\rho/k)
 -(v_\rho/k)\partial_{\nu_B}(W_\rho/k)]\,dS}
 {2\pi k\int_{-1}^1 (1-\mu^2)|g_v|^2\,d\mu}.
\]
These conclusions require no restrictions on folds. They exclude ranges of inner data versus outer radius without deciding all cases.

## proof
The numerator multiplied by $\beta$ equals $\Gamma_Y$ by the real and imaginary components of the rotated Y. Its far amplitude gives the denominator times $\beta^2$ since $f=i\bar\alpha\beta g_v$. The denominator is positive by continuity and nonvanishing as a function. The real basis change $v\mapsto av+bW$, $a\ne0$, scales the numerator by $a$, denominator by $a^2$ and $\beta$ by $1/a$, leaving H fixed. Apply G1–G3 at the roots supplied by F1. The real W interpolation with a given aligned H is automatic at its own zeros. The actual additional equations use simultaneous vanishing of the companion and the specified two values of the unit plane. An added incident superposition can alter both the parity targets and the derivative fluxes.


Use AGENTS.md to verify the above proof for the statement.