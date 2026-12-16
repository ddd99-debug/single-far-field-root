# NCM36-03. The physical pole of the single-body phase energy

Keep the conventions of NCM36-phase.md. At $\lambda=1$ put $h=|s|$, $j=J(s)$, $I=I_1$, $z=d\cdot X$, $a=|f|$, $J_f=\Im(\bar f\nabla_{S^2} f)$,
\[
 c=k^2(1-\mu)a^2,\qquad e=2k^2(1-\mu)\Re(\bar f f_1)-k\nabla_{S^2}\mu\cdot J_f.
\]
All unlabeled angular integrals use area on the unit sphere. The weights $c,e$ depend only on the measured outgoing amplitude. The second weight is $k\operatorname{div}_{S^2}((1-\mu)J_f)$ by the recurrence for $f_1$. In particular $\int e=0$ and $|e|\le C a$.

The two absolute asymptotics for the true outgoing solution are
\[
\begin{split}
 \mathcal C_D
 &=\lim_{L\to\infty}\left(\int_{G_D\cap B_L}I-L\int c\right)\\
 &=k\int\nabla_{S^2}\mu\cdot J_f-\tfrac12\int_{\Gamma_D}(X\cdot\nu_D)|q|^2
   -\Re F(d)-\int_{G_D}|\nabla h|^2,\\
 \fint_{0}^{2\pi}D_D(1+t e^{i\theta})\,d\theta
 &=\frac{2}{3t}\int c a+\mathcal C_D+
   \int e\log a+\int k^2(1-\mu)\Re(\bar f f_1)+o(1)
   \qquad(t\downarrow0).
\end{split}
\]
Use $e\log a=0$ on the angular zero set. The last two angular terms are finite. In particular a matched pair has $\mathcal C_A-\mathcal C_B=\int_\Omega I$ with all far-dependent terms cancelling, including these logarithmic terms. Neither a single sign nor absence of vortices in $s$ is imposed.

## Proof of the spherical finite part

The outgoing expansion gives $|\nabla h|\le|\nabla s-ik\omega s|=O(R^{-2})$ a.e., even without an angular lower bound on $f$. Hence $\int_{G_D}|\nabla h|^2$ is finite. Direct differentiation gives
$R^2 I=c+e/R+O(R^{-2})$ uniformly a.e. Define
\[
 T=2\Re(\nabla\bar s\otimes\nabla s)-(|\nabla s|^2-k^2 h^2)\operatorname{Id}.
\]
The Helmholtz equation yields $\operatorname{div} T=0$, $\operatorname{div}j=0$ and
\[
 \tfrac12|\nabla w|^2=\operatorname{div}(\tfrac12 T X+\tfrac12\nabla h^2-k z j).
\]
At the wall $\nabla s=\nu_D q-ikdp$ and $s=-p$, whence
$T\nu_D=\nu_D|q|^2+2kd(j\cdot\nu_D)$ and $\tfrac12\partial_{\nu_D}h^2=-\Re(\bar p q)$. With the exterior normal this gives precisely the displayed wall and forward terms. At the outer sphere
\[
 R^2 T_{RR}/2=k^2 a^2+2k^2\Re(\bar f f_1)/R+O(R^{-2}),\quad
 R^2 j_R=k a^2+2k\Re(\bar f f_1)/R+O(R^{-2}).
\]
The gradient of $h^2$ contributes $o(1)$ there. The constant term of the spherical integral is $\int 2k^2(1-\mu)\Re(\bar f f_1)=k\int\nabla_{S^2}\mu\cdot J_f$ by the identity for $e$. This proves the first formula.

## Proof for the moving circle

At a.e. point the integrand $I_\lambda$ is
$-\tfrac12\Re[(\overline{w-\lambda}/(w-\lambda))(\nabla w\cdot\nabla w)]$
with bilinear dot product. The angular mean of the ratio for $\lambda=1+t e^{i\theta}$ is zero for $|w-1|<t$, and is $\overline{w-1}/(w-1)$ times $1-t^2/|w-1|^2$ otherwise. This follows by geometric series on either side, or direct substitution at equality. Using local uniformity in NCM36-02 on this fixed circle gives
\[
 \fint D_D(1+t e^{i\theta})\,d\theta=\int_{G_D}(1-t^2/h^2)_+ I,
\]
with zero weight at $h=0$. The zero set of $s$ has zero volume, since $s\not\equiv0$ by its boundary data. Thus bounded regions and the integrable $O(R^{-2})$ radial remainder on $R>R_0$ contribute their full limiting integrals.

For the two leading terms write $a_R=Rh$, $W(y,x)=(1-y^2/x^2)_+$ for $x>0$ and $W(y,0)=0$. First replace $W(tR,a_R)$ by $W(tR,a)$. Integrating the model directly in $R>R_0$ gives
\[
 \int_{R_0}^\infty W(tR,a)(c+e/R)\,dR
 =2ca/(3t)-cR_0+e(\log a-\log(tR_0)-1/2)+o(1)
\]
in angular $L^1$. For $a>tR_0$ the omitted terms are $c t^2R_0^3/(3a^2)$ and $e t^2 R_0^2/(2a^2)$, bounded and tending to zero pointwise. For $0<a\le tR_0$ the model vanishes, and the indicated terms tend uniformly to zero using $|e|\le C a$, $c\le C a^2$. The angle-independent multiples of $e$ integrate to zero.

The difference of the actual and model weights has a finite nonzero effect on $c$. We have $|a_R-a|\le C_0/R$. At $a>0$ fixed, $R(a_R-a)\to\gamma=\Re(\bar f f_1)/a$. For $R\le 2C_0/a$ the absolute integrated difference after multiplication by $c+e/R$ is bounded by $C(a+a|\log a|)$ and tends to zero pointwise in the angle after radial integration. For $R>2C_0/a$ the difference is at most
\[
 C\frac{(tR)^2}{a^3R}\mathbf 1_{tR\le 2a}
 \quad\text{and also at most}\quad C/(aR).
\]
The latter bound handles $e/R$ by dominated convergence. For $c$ use $y=tR$ and the former bound. The difference divided by $t$ tends at fixed $a>0$, $y\ne a$, to $2y\gamma\,\mathbf1_{0<y<a}/a^3$. Its integral in $y$ tends to $\gamma/a$, and after multiplication by $c$ the absolute integral is at most $C a$ uniformly. The contribution at $a=0$ is zero. Thus the correction is $\int c\gamma/a=\int k^2(1-\mu)\Re(\bar f f_1)$, as claimed. No estimate with an unintegrated reciprocal far-field amplitude is used.

## Purity and countertest

For comparison take an actual smooth mixed illumination retaining $p$ and adding a smooth Herglotz wave. The residual $s=U-p$ has both spherical waves $R^{-1}(e^{ikR}f_++e^{-ikR}f_-)$ to leading order. Put $A=|f_+|$, $B=|f_-|$ in this paragraph only. Then
\[
 \lim_{L\to\infty}L^{-1}\int_{G_D\cap B_L}|\nabla h|^2
 =2k^2\int\min(A^2,B^2).
\]
Indeed the angular gradient of $h$ in physical units is $O(R^{-2})$. For a fixed direction with leading amplitude not identically zero, the radial mean of $R^2(\partial_R h)^2$ is the period mean of the squared derivative of $|e^{ikR}f_++e^{-ikR}f_-|$. To see convergence even at standing-wave zeros, split into successive fixed periods and use pointwise convergence in the period coordinate away from the finitely many zeros and the uniform bound by $R^2|\partial_R s|^2$. In a direction with both coefficients zero the limit is zero. Angular dominated convergence applies as well. The period mean is $k^2(A^2+B^2)-k^2|A^2-B^2|$ by subtracting the phase energy, whose mean for $A\ne B$ follows from integrating $1/(A^2+B^2+2AB\cos t)$ by the tangent half-angle substitution. At $A=B$ the phase term vanishes a.e.

A strictly detecting weighted version retains the momentum flux. The identity $\operatorname{div}(2kj-Td)=0$ gives
$-\tfrac12\int_{\Gamma_D}(d\cdot\nu_D)|q|^2=k^2\int[(1-\mu)A^2-(1+\mu)B^2]$.
The leading gradient energy $R^2|\nabla w|^2/2$ is $k^2[(1-\mu)A^2+(1+\mu)B^2]+O(R^{-1})$, as $(\omega-d)\cdot(-\omega-d)=0$. Hence
\[
\begin{split}
 &\lim_{L\to\infty}\frac1L\int_{G_D\cap B_L}
 \left(\tfrac12|\nabla w|^2-\tfrac{1+\mu}{2}|\nabla h|^2\right)
 +\tfrac12\int_{\Gamma_D}(d\cdot\nu_D)|q|^2\\
 &=k^2\int (1+\mu)\big(2B^2-\min(A^2,B^2)\big)
 \ \ge\ k^2\int (1+\mu)B^2 .
\end{split}
\]
It vanishes for the prescribed pure wave and is strictly positive for every nonzero smooth Herglotz addition as in R998. This is a single-body test. Both volume limits for the two bodies agree automatically on subtracting them at a physical match, and so do the momentum terms by stress conservation on the shell. The strict detector does not yet exclude a pure double wall.
