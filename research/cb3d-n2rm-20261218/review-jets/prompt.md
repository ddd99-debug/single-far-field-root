Run_id: 20261218T061527Z_7e326cad8704. Statement: For a physical matched pair in the setting of the preceding rotation theorem assume the two real components of the inner total in the shell span its entire real axial Dirichlet eigenspace E at $k^2$, of dimension two. The frequency, positive z direction, origin and unit coefficient are fixed. Take any ordered real basis of E. The equal-point alternating wall integrals $Z_{n,j}$ of Lemma F1, using real rotation powers and axial derivatives, determine the **absolute complex far amplitude** $f(\mu)$ and the real determinant $\Delta$ of the expansion of the physical real and imaginary parts in this basis. No linear plane probes of the modes, moved surfaces, or analytic continuation of individual modes through either wall are needed.

In particular the prescribed nonzero leading coefficients and finite-difference rates in F2 are necessary physical tests. For the doublet with the current and strict boundary orientation in the question all three measures in (M1) are fixed by the real basis and a single determinant. Rotation gives their exact normalization, and the explicit tests of F3 are necessary at every aperture. If the two bodies are symmetric under the same axial-height reflection, such a one-lower-value physical match is impossible. The latter conclusion uses only J and the doublet orientation. None of these tests asserts that the inequalities fail in every geometry.. Proof:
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

# Equal-point differential fluxes of the real doublet

# Lemma F1. A crossed angular and translation identity

## statement

On a strictly nested coaxial shell in the final theorem, use an ordered real basis $\phi_1,\phi_2$ of the axial eigenspace and set $\Phi=\phi_1+i\phi_2$. Put $\Delta=\det M$ where $(\Re u,\Im u)=(\phi_1,\phi_2)M$ in the shell. Define the real spatial operators
\[
 D_n=\left(-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2\right)^n,\qquad
 E_j=(\partial_z/k)^j,\qquad n,j\ge0.
\]
For two real differential operators D and E from this list use the integral on **either** wall
\[
 Z(D,E)=\frac1{4\pi}\Im\int_{\partial D_{\rm body}}
 \{\overline{D\Phi}\partial_\nu(E\Phi)+\overline{E\Phi}\partial_\nu(D\Phi)\}\,dS ,
\]
with the corresponding material normal. Write $Z_{n,j}=Z(D_n,E_j)$. Then
\[
 \begin{split}
 \Delta Z_{n,j}={}&k\Re\int_{-1}^1\overline{\mathcal A^n f}\,(i\mu)^j f\,d\mu\\
 &-\Im\left\{(-i)^j(\mathcal A^n f)(1)+
 i^j\big[\mathcal A^n(\mu^j f)\big](1)\right\}.                     \tag{F1}
 \end{split}
\]
Here $\mathcal A$ is the angular operator of R.2. The first term has absolute value at most $2k\|\mathcal A^nf\|_\infty\|f\|_\infty/(j+1)$.

## proof

The operators are real, preserve axial symmetry in the displayed powers, and commute with Helmholtz. On a centered sphere $D_n$ acts as $\mathcal A^n$ since the sum of squared rotation generators equals the spherical Laplacian, directly by expansion. The imaginary cross current has zero divergence by polarization. Its imaginary part is alternating in the two real components, so integrating on either wall gives the same number and replacing $\Phi$ by u multiplies that number by $\Delta$. In particular there is no normalization choice depending on the order of differentiation. All jets exist up to each smooth wall. The physical u is the restriction of the inner exterior total, allowing evaluation of its flux on an arbitrarily large sphere. No such extension of a freely chosen abstract doublet is presumed.

On the sphere write the true total as $p+v$ with v outgoing. The incident square again gives zero. At fixed n,j the outgoing symbols are $\mathcal A^n f$ and $(i\mu)^j f$ by the differentiable expansion of R.2 (Cartesian differentiation of the leading exponential supplies $ik\mu$). The outgoing cross current divided by $4\pi$ gives the first term of (F1), including its stated bound by integration of $|\mu|^j$. The mixed part after the azimuthal integration is one half of the imaginary part of the sum of two spherical Wronskians, in each of which the incident entry is conjugated and the outgoing entry is not. Indeed the terms with the conjugated outgoing derivative can be moved by taking the negative imaginary part of their conjugate. In the first Wronskian $E_jp=i^jp$ is paired with $D_nv$. In the other, transfer $D_n$ from $D_np$ to $E_jv$ at finite radius by self-adjointness in the angular variable. At every intermediate integration the pole terms vanish by smoothness and the weight $1-\mu^2$. The same elementary endpoint calculation as in R.2 pairs $\bar p$ with any fixed outgoing symbol g to give $-2g(1)$ before taking imaginary parts. This proves (F1). The plane coefficient one is essential in these two terms. An additional smooth Herglotz wave would change the mixed Wronskians by angular integrals, and $E_j$ would weight its incident angular density rather than act by one constant on it.

# Lemma F2. Extraction by real subsequences

## statement

Set $h=f/\Delta$ and $Q_n(j)=[\mathcal A^n(\mu^j h)](1)$ on the nonnegative integers. This extends to a polynomial of degree at most n. For n positive, along $j=4m$ the real sequence $Z_{n,j}$ equals a real polynomial in j plus $O_n((1+j)^{-1})$ with nonconstant coefficients those of $-\Im Q_n(j)$. Along $j=4m+1$ the corresponding nonconstant coefficients are those of $-\Re Q_n(j)$. For fixed n the (n+1)-st forward differences of either sequence with step four are $O_n((1+j)^{-n-2})$. Moreover
\[
 [j^n]Q_n=2^n n!\,h(1),\qquad
 [j]Q_n=n\,2^n n!\,h^{(n-1)}(1)+
 \text{a known linear combination of derivatives of lower orders}. \tag{F2}
\]
In particular $Z_{n,4m}/(4m)^n$ tends to $-2^n n!\Im h(1)\ne0$.

## proof

Divide (F1) by the nonzero real determinant. The $(-i)^j$ term is constant on each residue class and the smooth integral has the indicated decay. Its (n+1)-st difference inserts a factor $(\mu^4-1)^{n+1}$. The integral of $|\mu|^j(1-|\mu|)^{n+1}$ is $O_n((1+j)^{-n-2})$ by elementary integration, giving the stronger rate since $1-\mu^4\le4(1-|\mu|)$.

With $v=\mu-1$, direct application of $\mathcal A$ to $v^r$ gives $2r^2v^{r-1}+r(r+1)v^r$ for positive r and kills constants. Thus only terms through order n of the Taylor polynomial are needed to compute $Q_n$, and the multiplier for $v^n$ is $2^n(n!)^2$. Its Taylor coefficient in $\mu^j h$ is
$\sum_{a=0}^n \binom ja h^{(n-a)}(1)/(n-a)!$.
The recurrence computes every lower multiplier. In particular only the term $a=n$ gives degree n in j, and the highest jet contributing to the linear coefficient has $a=1$ in the order n term. This proves (F2). The optical identity $2\Im f(1)=k\int_{-1}^1|f|^2>0$ follows also from (F1) with $n=j=0$, where $Z_{0,0}=0$ by the zero trace. Nontransparency follows from R.2 and exterior uniqueness as in (R2).

The polynomials on the two residue classes are uniquely read from their asymptotics, successively taking limits after division by the highest power and subtracting the recovered term. Thus the linear coefficients give the full complex Taylor jet of h recursively. Axial f is analytic through $[-1,1]$. In fact the far-field Green integral over a fixed enclosing sphere is entire in the complex observation vector. Near either real pole the restriction to $(v,0,\pm\sqrt{1-v^2})$ is even analytic in v by axial invariance, hence analytic in $\mu$ there. Local analytic continuation along the real interval therefore determines h uniquely. The optical identity gives
\[
 \Delta=\frac{2\Im h(1)}{k\int_{-1}^1|h|^2},\qquad f=\Delta h .       \tag{F3}
\]
Changing real basis rescales the two factors inversely. These are exact determination statements, without a claim of numerical stability.

# Lemma F3. Calibration of all pressure and stream measures

## statement

Use the strict sign hypotheses of the N2 doublet. With either wall put $Q_\Phi=\partial_\nu\Phi$, $W_\Phi=\Im(\overline{Q_\Phi}\partial_\tau Q_\Phi)$ and $J_\Phi=-\int\rho ab W_\Phi\,dl$. Let $S_\Phi$ have zero boundary values and gradient $\rho(\Im(\bar\Phi\Phi_z),-\Im(\bar\Phi\Phi_\rho))$. Necessarily
\[
 J_\Phi\ne0,\qquad
 0<\frac{J_\Phi}{2k^2\Im h(1)}<1,\qquad
 \Lambda=\left|\frac{J}{J_\Phi}\right|=|\Delta| .
\]
The three positive measures of the moment problem are exactly
\[
 d\lambda_D=\Lambda\rho^2|W_\Phi|\,dl,\qquad
 d\eta=\Lambda\rho |S_\Phi|\,d\rho\,dz .                               \tag{F4}
\]
Thus in the strict physical comparison (U1), equivalently the last theorem of the frozen review-extrav2 at commit 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, one can use $I=\Lambda I_\Phi$, $L=\Lambda L_\Phi$, where the two shell integrals use $|S_\Phi|$ instead of s. In particular if $C=\sin(\ell_A+\ell_B)\ge0$ one must have $I_\Phi(t)>0$ at every $t\in I_A$. At any aperture the exact cost of the physical stream mass is $Y=\Lambda k^4\int_M\rho |S_\Phi|$. These substitutions require that frozen comparison as a conditional premise only for its consequences.

## proof

Both the wall Wronskian and the current are alternating in the two real components. Consequently $W_D=\Delta W_\Phi$ and $S=\Delta S_\Phi$, which gives existence with the stated boundary normalization from the corresponding physical stream. By (R2), $J=\Delta J_\Phi>0$. Division by the optical identity gives the displayed ratio as $\int(1-\mu^2)|f|^2/\int|f|^2$, strictly between zero and one since f is continuous and nonzero somewhere. Formula (F4) and the consequences follow by substitution. For clarity, $I_\Phi(t)$ integrates $\rho|S_\Phi|[r^{-6}+k^2(1+\zeta)(1-4\zeta)r^{-4}]$, $L_\Phi(t)$ integrates $\rho|S_\Phi|\zeta/r^4$, with $r^2=\rho^2+(z-t)^2$ and $\zeta=(z-t)/r$. When C is nonnegative every term on the right side of the frozen strict comparison is nonnegative. We do not infer that the kernel in $I_\Phi$ is positive.

Finally suppose both walls are invariant under the same reflection $R:(\rho,z)\mapsto(\rho,2m-z)$. Composition with R preserves the real axial doublet, with determinant $\chi=\pm1$ since it is an involution. On each meridian it reverses the tangent order while preserving material normals as transformed vectors. Consequently $-W_\Phi(RP)=\chi W_\Phi(P)$. The strict sign throughout the open arc forces $\chi=-1$. Thus $W_\Phi$ is reflection even, while $ab$ is odd. This gives $J_\Phi=0$, a contradiction. This proof does not assume the physical illumination is invariant under R.

# Theorem. Complex recovery from real shell modes by local rotation and translation fluxes

## statement
For a physical matched pair in the setting of the preceding rotation theorem assume the two real components of the inner total in the shell span its entire real axial Dirichlet eigenspace E at $k^2$, of dimension two. The frequency, positive z direction, origin and unit coefficient are fixed. Take any ordered real basis of E. The equal-point alternating wall integrals $Z_{n,j}$ of Lemma F1, using real rotation powers and axial derivatives, determine the **absolute complex far amplitude** $f(\mu)$ and the real determinant $\Delta$ of the expansion of the physical real and imaginary parts in this basis. No linear plane probes of the modes, moved surfaces, or analytic continuation of individual modes through either wall are needed.

In particular the prescribed nonzero leading coefficients and finite-difference rates in F2 are necessary physical tests. For the doublet with the current and strict boundary orientation in the question all three measures in (M1) are fixed by the real basis and a single determinant. Rotation gives their exact normalization, and the explicit tests of F3 are necessary at every aperture. If the two bodies are symmetric under the same axial-height reflection, such a one-lower-value physical match is impossible. The latter conclusion uses only J and the doublet orientation. None of these tests asserts that the inequalities fail in every geometry.

## proof

Lemmas F1 and F2 prove reconstruction including absolute scale. F3 proves the remaining assertions. In (F4) the geometric basis and one measured scalar are enough for the calibration. This does not turn arbitrary positive measures into shell modes. Tests for the normalized angular intensity by translation moments alone appear in the frozen R1589. The proof here uses rotation powers to obtain the two independent real parts of every complex forward jet by the terms of positive degree in j. It does not assume that intensity determines phase.


Use AGENTS.md to verify the above proof for the statement.