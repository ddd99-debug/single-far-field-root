Run_id: 20261218T140311Z_fe9afcd82210. Statement: Under the nested physical hypotheses of Lemma F1, with no condition on the real rank, the test (F6) must hold for every $0<T<\Delta$. In particular for each $0<\theta<1$ the strictly decreasing function
\[
 B_\theta(s)=
 \sqrt{\frac{I}{R_A+s} e^{-2k\theta s} I_0(2k\theta s)}
   + \frac{2M}{\pi k(1-\theta)^2s^2},\qquad s>0                         \tag{F7}
\]
has a unique level-one point and the radial gap $\Delta$ lies strictly below it. Here $I=\Im f(1)>0$ is the forward imaginary part in $e^{ikr}/r$ units and M is any admissible source mass of F2. Lemma F2 gives a further explicit radius threshold. At real rank one the two companion equations (F5) are required at common roots, with the source bound of F2 optimized over addition of the silent direction. Real rank refers to Lemma F1a. At the lower evaluation point the plane has modulus $e^{kT}$. The estimates hold also at folded walls. They exclude intervals and do not rule out all matches.. Proof:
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

# Theorem. Radius exclusions at both real ranks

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


Use AGENTS.md to verify the above proof for the statement.