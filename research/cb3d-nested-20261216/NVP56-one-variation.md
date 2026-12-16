# NVP56-1. Absolute compact slope and exact incoming test in one unmodulated variation

Use N458 with $U=p+s$, $\nu_D$ pointing from material into fluid, $q=\partial_{\nu_D}U$, $d=e_z$. Allow the stated smooth two-branch correction as a countertest. Write
\[
 T=-i\partial_z/k,\qquad v=(\partial_z-ik)U,\qquad V_P=P(T)v.
\]
This rescales the polynomial variable of N458. For $g+if=e^{-i\alpha}U$ and $h=\Im(e^{-i\alpha}V_P)$ set
\[
 M_P(t)=\langle C_{\alpha,P}(t)\rangle_\alpha,\qquad t\ge0 ,
\]
where all angular averages are normalized. Equivalently this is the constant part of the unmodulated angular average of $\mathcal L_{\alpha,P}$, by ordinary radial Cesàro averaging in (1) of N458. In the pure problem no Cesàro averaging is needed. This quantity is an integral of the actual fields in the specified exterior. It is **not** asserted to be measured from the far pattern without knowing the exterior.

Put $Z=\{U=0\}\cap G_D$, $E(U)=|\Im(\bar U\nabla U)|^2/|U|^2$ off $Z$. Then
\[
 \boxed{M_P(t)=t\,L_P+
  2\int_{G_D\setminus Z} E(U)\left(t|\Im(V_P/U)|-1\right)_+dX,}
 \quad
 L_P=\pi\left\langle\int_{\partial D}|h q_f|\,dS+
                               \int_Z |h|\,d\sigma_f\right\rangle_\alpha.
 \tag{1}
\]
In particular $M_P'(0+)=L_P$. For $P=1$ the true-boundary part is $\frac{\pi}{2}\int|\nu_z|\,|q|^2 dS$, and a full interior regular common zero wall contributes twice the same density there.

To prove (1), take a compactly supported smooth spatial cutoff away from $U=0$. Regularize $|f|$ in $\sigma_f$ by $(f^2+\epsilon^2)^{1/2}$. The density is
\[
 \frac{\epsilon^2|\nabla f|^2}{(f^2+\epsilon^2)^{3/2}}+
 \frac{k^2\epsilon^2}{(f^2+\epsilon^2)^{1/2}} .
\]
Its mass is bounded uniformly in $\alpha$ and $\epsilon$ on compacts and fixed bounded collars by the divergence theorem. Thus for given $\alpha$ one may take weak limits against the continuous weight $(t|h|-|g|)_+$ with the cutoff, then average by dominated convergence. Conversely averaging first at a fixed spatial point, $f$ has two simple angular zeros with slope magnitude $|U|$. At them $|\nabla f|^2=E(U)$, $|g|=|U|$, and $|h|=|U||\Im(V_P/U)|$. The regularized one-variable kernel has mass 2, giving precisely the factor in (1). This convergence is dominated on the support where $|U|$ has a positive lower bound. Exhaust away from $Z$ by monotone cutoffs and add the mass on $Z$. All the terms with $t$ in a bounded range have uniformly bounded support before averaging, since $|U|\to1$ and $V_P=O(R^{-1})$. This also justifies the right slope by dominated convergence on the original measures, without requiring any regularity of the common zero set. In particular for any compact truncation the whole expression there is $O_P(t)$ for all $t\ge 0$.

For the other endpoint let
\[
 A(\mu)=ik(\mu-1)a_+(\mu),\qquad B(\mu)=ik(-\mu-1)a_-(\mu),\qquad
 \Phi(a,b)=\langle |a+b e^{i\theta}|^3\rangle_\theta,\quad a,b\ge0.
\]
Then
\[
 \boxed{\lim_{t\to\infty}t^{-3} M_P(t)
 =\frac{4k^2}{9\pi}\int_{\mathbb S^2}
       \Phi\big(|P(\mu)A(\mu)|,|P(-\mu)B(\mu)|\big)d\omega .}
 \tag{2}
\]
Indeed $E(U)=k^2+O(R^{-1})$, and
\[
 V_P/U=R^{-1}e^{-ikR\mu}
       \big(e^{ikR}P(\mu)A+e^{-ikR}P(-\mu)B\big)+O(R^{-2}).
\]
Both positive parts in the true and leading expressions vanish at radii above $C_P t$ for large $t$. Keeping only the displayed leading terms beyond a fixed radius incurs $O_P(t^2)$ error by the Lipschitz bound on the positive part. The compact truncation is $O_P(t)$. Set $R=t r$ in the leading integral. On $0<r<\delta$ its normalized size is $O(\delta^2)$. On $\delta\le r\le C_P$ one can replace $k t r,k t r\mu$ by two independent uniform angles. In fact approximate the continuous integrand uniformly by trigonometric polynomials in the two angles with continuous coefficients in $r,\mu$. Any nonconstant mode has phase $k t r(j+\ell\mu)$ with nonzero frequency for almost every $\mu$, so its integral vanishes by the one-dimensional Riemann-Lebesgue lemma and dominated convergence. Now use
\[
 \int_0^\infty r^2(x/r-1)_+\,dr=x^3/6,\quad x\ge0,\qquad
 \langle|\sin\theta|^3\rangle=4/(3\pi).
\]
Averaging the remaining relative phase gives (2). The Euclidean volume in (1), (2) is the full three-dimensional one, including the $2\pi\rho$ weight upon axial reduction.

This couples a true absolute pressure signal and an incoming-sensitive signal inside the very same nonnegative function of $t$, without extracting any nonconstant Fourier mode in $R$ or $\alpha$. Compact shell terms have at most linear growth and therefore cannot by themselves alter (2).