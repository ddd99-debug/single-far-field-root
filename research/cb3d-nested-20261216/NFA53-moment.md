# NFA53-10. The pressure moment of the signed inverse measure and the direction of the comparison

Let $D$ be a single true obstacle and take $R>\sup |w_D-1|$, $R>1$. Use NFA53-6,7,8 and NCM36-03. Write $F=F(d)$, $f=F(\omega)/(4\pi)$, $a=|f|$, $J_f=\Im(\bar f\nabla_{\mathbb S^2}f)$, $f_1=\Delta_{\mathbb S^2}f/(2ik)$ and $e=k\operatorname{div}_{\mathbb S^2}((1-\mu)J_f)$. For pure illumination the following finite part exists, with a genuinely convergent subtracted integral near zero by NFA53-8:
\[
 \begin{split}
 \lim_{\epsilon\downarrow0}\left[
      4\pi^2\int_\epsilon^R t\,\bar Z_D(t)\,dt-\mathscr P/\epsilon
                             \right]
   ={}&-\tfrac12\int_{\partial D}(X\cdot\nu_D)|q_D|^2\,dS
       -\tfrac12\Re F\\
     &+\int_{\mathbb S^2}\!
          \{k\nabla_{\mathbb S^2}\mu\cdot J_f+e\log a+
                  k^2(1-\mu)\Re(\bar f f_1)\}\,d\omega .           \tag{1}
 \end{split}
\]
Here the physical spatial point $X$ is measured from the same origin as the far coefficient and the incident wave. This moment contains a full genuine wall pressure term. Its difference in a pair is exactly the usual shell Rellich identity.

To prove (1) set $H=U-p$, $s=\bar p H$, $h=|s|$. The average formula of NCM36-03 gives $\bar D_D(t)=\fint D_D(1+t e^{i\theta})\,d\theta=\int (1-t^2/h^2)_+ I$, where $I=|\nabla s|^2/2-|\nabla h|^2$. This has locally absolutely continuous dependence on $t>0$ by the uniform compact supports on compact radial intervals. At a.e. $t$,
\[
  \bar D_D'(t)/t=-2\int_{\{h>t\}} I/h^2,\qquad
  2I/h^2=\Delta\log h-2k\partial_z\arg s .
\]
The second equality follows from $\Delta h=h(|\nabla\arg H|^2-k^2)$ off zero. The flux of $\log h$ on the wall with the exterior normal integrates to $-\Re F$ for $t<1$, since $\partial_{\nu_D}h=-\Re(\bar p q_D)$ and $\int\bar p q_D=-F$. The flux on the level is $-|\nabla h|/t$. NFA53-7 (3) thus gives
\[
 \bar D_D'(t)/t=\Re F\,\mathbf1_{t<1}
            +t^{-1}\int_{\{h=t\}}|\nabla h|\,dS-4\pi^2\bar Z_D(t).
\]
For $t>1$ the superlevel boundary has no wall and the same Stokes calculation as (3) there holds. Integrate up to $R$ where $\bar D_D(R)=0$ and use coarea:
\[
         4\pi^2\int_\epsilon^R t\bar Z_D\,dt
       =\bar D_D(\epsilon)+\tfrac12(1-\epsilon^2)\Re F
                       +\int_{\{h>\epsilon\}}|\nabla h|^2\,d^3X
                            \qquad (0<\epsilon<1).
\]
The modulus energy is finite in the pure exterior. The exact finite part of NCM36-03 cancels it and proves (1).

For a matched pair the difference on the left of (1) is
$2\pi k\int_{\Omega^{\rm mer}}\rho^2\det Dw\,d\rho dz=k^2\int_\Omega |U|^2\,d^3X$
by the weighted current identity of N76, with all far terms canceling on the right. The difference of the pressure terms has exactly that value by the Dirichlet Rellich identity on the shell. Consequently (1) does not by itself obstruct matching.

## What happens to the heat comparison upon subtraction

There is also a sign obstruction to propagating the pure pole to the walls by positivity alone. Let $s=w-1$ in the shell. With notation as in NFA53-8, for every $t>0$ and $\theta$ one has
\[
 D_\Omega[t](\theta)+I_\Omega(t,R;\theta)
   =4\pi^2 k\int_{\Omega^{\rm mer},\ t<|s|<R}
       P_{\log(|s|/t)}(\theta-\arg s)\,\rho^2 \det Dw\,d\rho dz .   \tag{2}
\]
Here $R$ exceeds the whole range of $|s|$. Indeed apply $t\partial_t+\partial_\theta^2$ to the compact potential using NFA53-1 (4). Its right side is $4\pi^2 t^2(E_{\Omega,nn}-Z_\Omega)$. The signed density is bounded on compact target sets by the compact vertical proof and NFA53-8 §1, with the finite-order details in NFA53-9. Hence the signed term is integrable even up to the observation time in the heat formula. The positive energy term is treated by evaluating first at radius $t+\epsilon$ and applying the remaining heat convolution to radius $t$. Equivalently integrate the distributional equation against the heat kernel centered at $t,\theta$ between $t+\epsilon$ and $R$. The kernel is smooth over that interval and the continuous boundary values are obtained by time cutoffs. No source time atom occurs since $|s|$ is real analytic off its zeros and cannot be constant on an open set at any positive value by continuation to infinity. Let $\epsilon\downarrow0$ by monotone convergence for the positive source, boundedness of the signed density and continuity of $D_\Omega$. Since the upper boundary value is zero this gives (2).

At $t=1,\theta=\pi$ the left side is strictly positive by NFA53-8. The right side must therefore use positive orientations of actual shell inverse points in the region $|s|>1$. The pure near-end region $|s|<1$ is absent. The forward time of the heat operator is $-\log t$, so the pure pole is a terminal value, not initial data for this target. An arbitrary bound on the price only for $0<t<1$ gives no control of the signed right side in (2) at the wall. This holds as a calculation in the compact shell as well for a true mixed double wall such as R998. For the qualitative finite-order assertions there, a nontrivial real component suffices in the local proof of NFA53-9. Thus the exterior purity discriminator of NFA53-7 and the finiteness of $L_D$ in NFA53-8 require a further comparison on the **finite** radial ranges to imply separation.