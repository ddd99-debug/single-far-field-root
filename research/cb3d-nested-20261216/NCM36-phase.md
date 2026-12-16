# NCM36-02. Absolute spherical limits and the phase cut flux at one body

Use the notation of NCM36-disk.md for a single actual obstacle $D$ and its actual $U=p+s$. Here $p=e^{ikd\cdot X}$, $s$ is outgoing, $w=U/p$, $q=\partial_{\nu_D}U$. Write $R=|X|$, $\omega=X/R$, $\mu=d\cdot\omega$, $F(\omega)=-\int_{\Gamma_D}e^{-ik\omega\cdot X}q\,dS_X$ and $f=F/(4\pi)$. Thus
\[
 b=w-1=e^{ikR(1-\mu)}R^{-1}(f+f_1/R+O(R^{-2})),\qquad
 f_1=\Delta_{S^2}f/(2ik).
\]
This follows by expanding the outgoing layer over the compact wall, with smooth angular remainders and their termwise radial derivatives after removing the phase. The displayed recurrence also follows by substituting in the radial equation for $Re^{-ikR}s$.

For $\lambda\ne1$ define
\[
 D_D(\lambda)=\lim_{L\to\infty}\int_{G_D\cap B_L}
 I_\lambda,\qquad I_\lambda=\tfrac12|\nabla w|^2-|\nabla |w-\lambda||^2 .
\]
This is a spherical improper limit, without any assertion of absolute convergence. Write $a=1-\lambda$, $V=U-\lambda p$, $h=|V|$, $j=J(V)$, and $\theta=\arg((w-\lambda)/a)$ modulo $2\pi$. For every smooth probability density $\eta$ on the angle circle vanishing near 0, let $\chi$ be the periodic primitive of $1-2\pi\eta$ with $\chi(0)=0$. Then
\[
 \boxed{\displaystyle
 D_D(\lambda)=\tfrac12\Re F(d)-\chi(\arg(-\lambda/a))\,\Im(\bar\lambda F(d))
 +2\pi\int_{G_D}\eta(\theta)
       \left(\frac{|j|^2}{h^2}-k d\cdot j\right).}
\]
At $\lambda=0$ the wall term is zero without evaluating its angle. The volume term has compact support in the closure of the exterior and is absolutely integrable. The convergence of the spherical integrals is locally uniform in $\lambda\ne1$ and $D_D$ is continuous there.

Indeed the differential identity in NCM36-01 for $H=p$ gives
\[
 I_\lambda=\operatorname{div}(\chi(\theta)j-\tfrac14\nabla h^2)
 +(1-\chi'(\theta))\left(\frac{|j|^2}{h^2}-k d\cdot j\right).
\]
No lifted phase is required. For the product divergence at a zero use a cutoff from 0 to 1 in $\epsilon<h<2\epsilon$. Its derivative term in the integral is bounded by a constant times $\int_{\epsilon<h<2\epsilon}|\nabla V|^2$, which tends to zero on each bounded region. The real-analytic nonconstant $w$ has level sets of zero volume. The wall flux with normal $-\nu_D$ is
$-\chi(\arg(-\lambda/a))\Im(\bar\lambda F(d))+\tfrac12\Re(\bar\lambda F(d))$,
because $\int_{\Gamma_D} j\cdot\nu_D=\Im(\bar\lambda F(d))$ and $\int_{\Gamma_D}\partial_{\nu_D}h^2=2\Re(\bar\lambda F(d))$.

At the outer sphere put $v=b/a$. There $\chi(\theta)=\Im(v-v^2/2)+O(R^{-3})$. From
$j_R/|a|^2=k\mu|1+v|^2+\Im((1+\bar v)\partial_R v)$ the outer flux density divided by $|a|^2$ is
\[
 k\mu\Im v-\tfrac12\Re\partial_R v+
 \tfrac{k\mu}2\Im v^2-\tfrac12\Re(v\partial_R v)+O(R^{-3}).
\]
In particular the nonoscillatory quadratic terms have cancelled before taking a limit. The leading term is $k(1+\mu)\Im(e^{ikR(1-\mu)}f/a)/(2R)$. All other terms of order $R^{-2}$ carry nonzero oscillatory harmonics with smooth coefficients, so vanish after spherical integration in the limit. For this computation average the smooth coefficients over rotations about $d$ to obtain smooth functions of $\mu\in[-1,1]$, then integrate by parts. The leading term has no endpoint contribution from $\mu=-1$, and its $\mu=1$ contribution, with $|a|^2$ restored, is $2\pi\Re(\bar a f(d))$. This proves the formula and local uniform convergence. Continuity follows from dominated convergence on fixed balls.

Two consequences clarify the role of the walls.

* For an omitted $\lambda$ outside the closed value image including infinity, the phase has a real lift $\Theta$ vanishing at infinity by extension of $w$ by zero through $D$. Using $\Theta$ itself in the divergence removes the volume term, and replaces $\chi(\arg(-\lambda/a))$ by the wall value of $\Theta$. Along an omitted sequence tending to 0 the latter value stays bounded by the fixed-path argument of NCM36-01, starting at a large fixed radius and ending on the wall. In particular $D_D(0)=\tfrac12\Re F(d)$ if such a sequence exists.
* At $\lambda=0$ the signed pushforward of $(|J(U)|^2/|U|^2-kd\cdot J(U))\,dX$ to $\arg w$ restricted to the punctured angle circle is constant density $(D_D(0)-\tfrac12\Re F(d))/(2\pi)$. This follows by testing every $\eta$ as above. For a physical match the difference in the order $A-B$ is strictly positive constant density, by NCM36-01. For all $\lambda\ne1$, $D_A(\lambda)-D_B(\lambda)$ equals the compact shell integral, as the two exterior integrands agree pointwise outside $B$. No ordering between the absolute single-body constants follows from this cancellation.

The forward term uses the prescribed plane and the genuine exterior. The density formula alone does not test purity. For a smooth Herglotz correction $s$ would contain both outgoing and incoming parts. The incoming linear harmonic is $k(\mu-1)\Im(e^{-ikR(1+\mu)}f_-/a)/(2R)$, giving $2\pi\Re(\bar a f_-(-d))$ after integration. Its contribution cancels the outgoing contribution of the regular Herglotz field since $f_-(-d)=-f_{+,{\rm reg}}(d)$, as follows by integrating the plane superposition by parts in its polar cosine. Quadratic harmonics still have nonzero angular frequency. This explains why the phase density by itself cannot reject R998.
