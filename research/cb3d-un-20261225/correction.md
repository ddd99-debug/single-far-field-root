# UN.5 · A lower bound for the required additional incoming norm

Author deduction from the singular multiplier. This is a quantitative purity check for a common input, not a direction-by-direction recovery of a distribution. All quantities in the bound except the putative extra norm are computed without the matching field.

Assume the same N or X geometry and complete trace space as in [the radial statement](statement.md). If a common incident $p+\mathcal Hh$ with $h\in L^2(S^2,d\omega)$, $\mathcal Hh=\int e^{ik\omega\cdot x}h(\omega)d\omega$, gives a match, write $\tau=\|h\|_2$. Let $r$ be its **recomputed** full exterior pressure, and put $F_r=-\int_{\partial\Omega} r(x)e^{-ik\omega\cdot x}\,dS_x$. The chamber membership proof applies to this total. Extension by zero gives $U=p+\mathcal Hh-S^+r$ on $E$ and $Te=p+\mathcal Hh$ inside the envelope. Thus
\[
 \|Te\|_2\le\sqrt{|\Omega|}(1+\sqrt{4\pi}\tau).
\]
The normal trace map is injective by the chamber Cauchy patches. In the following take any finite convex average of interior [point tests](point.md), denoted by $L^\#,H^\#,C^\#$. If the trace space is zero there can be no such match, since the total would be entire and zero in the open envelope and the incident angular measure cannot vanish.

For $\lambda\in\mathbb R$ with $D=H^\#+\lambda\Pi>0$ as a form on $\mathcal R$, set
\[
 A=\max_{r\ne0}\frac{|L^\#(r)+i\lambda M(r)/2|^2}{D(r)},\qquad
 B=\max_{r\ne0}\frac{\Pi(r)}{D(r)}.
\]
Then
\[
 C^\#\ \le\ 16\pi^2\tau^2+
 \left(\sqrt A+2\pi|\lambda|\sqrt{B/k}\,\tau\right)^2 .                \tag{Q}
\]
In particular when $A<C^\#$, the positive root of equality in this increasing quadratic is a lower bound on every admissible correction norm, and not just a test on its atomic part. When $A=C^\#$, strictness in (P) still excludes the pure case. Neither inequality supplies such a choice of centers and multiplier universally.

Proof. First let $h$ be smooth. The incoming coefficient of $s=U-p$ is $-2\pi h(-\omega)/(ik)$ and its outgoing coefficient is $F_r/(4\pi)+2\pi h(\omega)/(ik)$, up to common direction-dependent phases for changing the radial origin. This follows by integrating in latitude about $\omega$ by parts (the endpoint averages are $2\pi h(\pm\omega)$). For smooth $h$ the latitude averages are smooth through the endpoints by angular averaging of Taylor expansions. The argument applies to derivatives as well, so the differentiated remainders have the required orders. The inward admixture gives exactly $16\pi^2\tau^2$ in the outward flux of the point multiplier at large radii. The integrated optical current of $s$ at the wall in direction $n$ is $-\Im M$, since $s=-p$, $\nabla s=rn-ikdp$, and $\int n=0$. Its outer flux gives
\[
 -\Im M=\Pi+ 2k\Re\int_{S^2}\frac{F_r}{4\pi}
                 \overline{\frac{2\pi h}{ik}},\qquad
 |\Im M+\Pi|\le 4\pi\sqrt{\Pi/k}\,\tau.
\]
Here the wall flux in the direction $n$ is $-\Im M$ after integration. In particular the signed defect is the outgoing interference, not the self energy of $\mathcal Hh$. The exact point identity yields
\[
 C^\#\le 2\Re L^\#-H^\#+16\pi^2\tau^2 .
\]
For clarity, both the integrated estimate and the optical estimate pass to $L^2$ data without a pointwise two-term asymptotic assumption. Approximate $h$ by smooth $h_n$ and keep the **same** layer in $s_n=\mathcal Hh_n-S^+r$. These fields need not obey the wall data or give matches. Integrate their exterior identities before taking limits, discarding the nonnegative angular energy. Convergence of the Herglotz waves and first derivatives is uniform on the compact wall by Cauchy–Schwarz. All wall fluxes thus converge to the actual ones. At infinity take the already integrated coefficient formulas and use $L^2$ convergence. No stationarity error for the nonsmooth limit has to be postulated.

Now $2\Re L^\#-H^\#=2\Re(L^\#+i\lambda M/2)-D+\lambda(\Im M+\Pi)$, so the right side apart from the incoming cost is at most
$2(\sqrt A+2\pi|\lambda|\sqrt{B/k}\tau)\sqrt D-D$.
Maximization in $\sqrt D$ gives (Q).

One can instead use the normalization estimate directly. Define
\[
 b(t)=\max_{\|Te\|_2\le\sqrt{|\Omega|}(1+\sqrt{4\pi}t)}
                 (2\Re L^\#(r_e)-H^\#(r_e)).
\]
Then $C^\#\le b(\tau)+16\pi^2\tau^2$. The maximum exists and is continuous by finite dimensionality and injectivity (rescale the same compact ball). A gap at zero therefore forces a positive incoming cost. If using a sphere instead of a ball for the normalization, the necessary lower bound is $\|Te\|_2\ge\sqrt{|\Omega|}\max(0,1-\sqrt{4\pi}t)$, and the corresponding compact annulus version is continuous at zero. In particular the strict normalized test in [the three-lobe calculation](authors/point-test.md), if used with that draft's estimates, gives a positive threshold without requiring any knowledge of the auxiliary density.

At a fixed N pair this bounds the same common correction cost measured by the incoming packet in R2506, formula (2), with the norm conversion $k/(2\pi)$. In X it applies to a **single** correction actually matching both sides. Two separately feasible split problems need not use the same correction. The R998 belt solution is therefore a check on the extra terms, not evidence for vanishing cost. Its nonzero correction is retained even when all the incident mass visible to the leading atomic test is one.

## Explicit pressure test on the R998 benchmark

Here is a quantitative check independent of the actual correction constructed there. In a sufficiently small $C^3$ smooth wall neighborhood of the C095 seed pair, at $k=1$ (also in a sufficiently small frequency neighborhood) and for **all** real unit directions, any common correction producing a match satisfies
\[
                   \|h\|_{L^2(S^2,d\omega)}>1 .                      \tag{R}
\]
The sphere measure here is unnormalized. This targets the physical gap between the unit atom and a genuine connected mixed pair. R998 already rules out pure incidence near this seed. This calculation gives a size in the convention of (Q), not a new claim of uniqueness at the seed or an assertion that the mixed construction is impossible.

Write $a=-\pi+\sqrt{\pi^2+(-15+\sqrt{160\pi^2-375})/4}$ and $b=a+2\pi$. Both are positive. At the concentric shell the only degrees are 0 and 3. Indeed for $u=r$ times the radial factor the equation is $u''+(1-\ell(\ell+1)/r^2)u=0$. Degree zero has its second Dirichlet mode. For degree three one real solution is
\[
 (15/r^3-6/r)\sin r+(1-15/r^2)\cos r ,
\]
and replacing sine by cosine and cosine by minus sine gives an independent solution (verify by differentiation and the large-radius leading terms). The sines and cosines at both endpoints agree. The determinant for the two boundary values vanishes because, up to a nonzero factor, it is
$15(b-a)^2-45ab-225-6a^2 b^2=0$ by the displayed radii. In positive degree the second eigenvalue strictly exceeds one by the Rayleigh quotient, and the first increases strictly with degree by the positive lower bound on the potential difference. This proves the assertion on all degrees. All eight real spherical harmonics in degrees zero and three occur in the full shell, since nonzero radial Dirichlet solutions have nonzero endpoint derivatives.

For the origin and $\lambda=0$, $H^\#=\|r\|_2^2$. On a sphere of radius $b$, for the sum of harmonic degrees $J$, the point functional's squared dual norm is
\[
 A_*=4\pi\sum_{\ell\in J}(2\ell+1)\left(|u_\ell'(b)|^2+|u_\ell(b)|^2\right),
 \qquad u_\ell(t)=t j_\ell(t).
\]
Indeed the projection of $e^{-itd\cdot\theta}$ in degree $\ell$ is
$(2\ell+1)(-i)^\ell j_\ell(t)P_\ell(d\cdot\theta)$ with $P_\ell(1)=1$ and squared norm of $P_\ell$ equal to $4\pi/(2\ell+1)$. For the two needed degrees this follows by integrating the Legendre polynomials $1,(5s^3-3s)/2$ against $e^{-its}$ on $[-1,1]$ using derivatives of $2\sin(t)/t$. Apply $1+it+t\partial_t$ and the $1/b$ factor, which cancels the area scaling. For $\ell=0$ the bracket equals one. For $\ell=3$ the outgoing-end normalization of the real regular radial function is the explicit sine-cosine formula above, with oscillations of limiting amplitude one. Its real energy $u'^2+(1-12/t^2)u^2$ is increasing to one by differentiation, since its derivative is $24u^2/t^3$. Therefore at $b>2\pi>6$,
\[
 A_*/(4\pi)\le 1+7/(1-12/b^2)<11.5,\qquad
 C^\#/(4\pi)=1+2b^2/3>25 .
\]
Thus $(C^\#-A_*)/(4\pi)>13.5>4\pi$, and (Q) gives (R).

The strict gap persists uniformly without symmetry or resonance persistence assumptions. Otherwise take converging geometries, frequencies and a subsequence of directions, with nonzero resonant modes realizing the maximum normalized first to unit shell $L^2$ norm. Under the radial-chart identifications the modes have bounded $H^2$ norms by the fixed-shell estimate and absorption in the main manuscript. Compactness gives strong $H^1$ convergence and strong $L^2$ convergence of the normal traces by trace compactness. The limit has unit mass, and its outer derivative is nonzero by zero-Cauchy uniqueness. Thus the ratios have subsequential limits bounded by the seed maximum. The volume integrals converge by local integrability of the center kernel. This contradicts loss of the strict gap. A zero-dimensional space was already excluded. For a fixed physical frequency one rescales both walls by $1/k$, which does not change the density norm or this dimensionless point test.
