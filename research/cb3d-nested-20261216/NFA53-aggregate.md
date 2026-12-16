# NFA53-1. Summing the physical actions through every fold

Use $w=U/p$, $p=e^{ikz}$ and N176a in the actual positive-radius meridian $(\rho,z)$ with that order of coordinates. Put $X=Dw$ as a real two-by-two matrix, $J=\det X$, $K=k\rho^2$, $F_0=Kw-M$, $V=S_w$ with
\[
 S_\alpha=S-\alpha\cdot M+\tfrac12 K|\alpha|^2,\qquad
 dV=F_0\cdot dw,\qquad DF_0=KX-\rho\operatorname{cof}X .
\]
Use the cofactor, not its transpose. Write $F_\infty$ for the **forward** coefficient with the FF4 convention of NCM36, and $P=-iF_\infty/(2\pi)$ for the upper-axis value of $M$ normalized on the lower axis in a single exterior by N78. In particular $\alpha\cdot P=\Im(\bar\alpha F_\infty)/(2\pi)$.

For a single body $D$ use the actual exterior and let
\[
 D_D(\alpha)=\lim_{R\to\infty}\int_{G_D\cap B_R}
      \big(\tfrac12|\nabla w|^2-|\nabla|w-\alpha||^2\big)\,d^3x
 \qquad (\alpha\ne1).
\]
This is the continuous spherical improper value of NCM36-02. In a genuine shell $\Omega=B\setminus\bar A$ take the compact integral $D_\Omega$ with this integrand. Then $D_\Omega=D_A-D_B$ off 1 with continuous extension across 1. In either meridian region $W$ write
\[
 {\cal S}_W=w_*\{(\rho XX^t-KJ I)d\rho\,dz\}.
\]
In the exterior this matrix measure is locally finite off the value 1.

## 1. Exterior action sum and the wall path

If $D$ meets the axis, take the upper free axis from infinity to the wall as an oriented path $\gamma$. If $D$ misses the axis, slit from a free-axis point to the wall along a simple smooth arc in the fluid. Take $\gamma$ from the upper end of the axis to that point and then along this slit to the wall. Continue along the remote outer semicircle from bottom to top and retain both banks of every cut. The upper axis has $M=P$, the lower axis $M=0$ and $S=0$ on both. Along the slit oriented from axis to wall, the signed boundary difference of $M$ is $P$ since the upper bank has this excess over the lower one. Similarly the signed difference of $S$ is zero. Thus the signed differences of $V$ and $F_0$ are $-w\cdot P$ and $-P$. These are also their upper axis values, while the lower-axis values vanish.

For almost every $\alpha\ne0,1$ let $\Theta_\gamma(\alpha)$ be the change in $\arg(w-\alpha)$ along $\gamma$. It is defined without any global phase lift, starting with the limiting value at infinity. It is a determination of $\arg(-\alpha/(1-\alpha))$. Using the chosen primitive branches on the cut-open region, one has
\[
 D_D(\alpha)=\tfrac12\Re F_\infty-\Im(\bar\alpha F_\infty)\Theta_\gamma(\alpha)
    -4\pi^2 \sum_{\substack{w(x)=\alpha\\ x\text{ interior}}}
                            \operatorname{sgn}J(x)\,V(x).            \tag{1}
\]
Indeed exclude the images of the axis, slit, wall and critical set, all null on compact exhaustions by smoothness and Sard. Away from 1 the remaining inverse set is compact and discrete. Let $\chi=\arg(w-\alpha)$ locally, with its differential used globally. The identity of NCM36-01 gives
\[
 \rho\big(\tfrac12|\nabla w|^2-|\nabla|w-\alpha||^2\big)d\rho\wedge dz
  =dS_\alpha\wedge d\chi
      -\tfrac14\operatorname{div}(\rho\nabla |w-\alpha|^2)d\rho\wedge dz .
\]
Integrate $d(S_\alpha d\chi)$ on a truncated cut domain deleting small disks around the regular inverses. Each negative circle contributes $-2\pi\operatorname{sgn}J\,S_\alpha(x)$ with $S_\alpha(x)=V(x)$ there. The smooth divergence has no such circle term. Restore the meridian factor $2\pi$. On the true wall $d\chi=0$. The two axis and slit terms together are $-2\pi(\alpha\cdot P)\Theta_\gamma$ with the remote end initially truncated. The divergence on the true wall supplies $\tfrac12\Re(\bar\alpha F_\infty)$ by the physical pressure formula.

On the large semicircle use the continuous small argument $\arg((w-\alpha)/(1-\alpha))$. Integrate $S_\alpha d\chi$ by parts there using that small argument. The resulting two endpoint terms vanish because $K=0$ on the axis and the axis currents are bounded for the chosen branches. The remaining angular flux and the spherical divergence term are the remote flux in NCM36-02, tending to $\tfrac12\Re((1-\bar\alpha)F_\infty)$. This proves (1).

## 2. Distributional second derivatives

On any simply connected target neighborhood away from 0 and 1 take a smooth determination $\vartheta(\alpha)=\arg(-\alpha/(1-\alpha))$. Then
\[
 \operatorname{cof} D_\alpha^2
       [D_D(\alpha)+\Im(\bar\alpha F_\infty)\,\vartheta(\alpha)]
                     =4\pi^2{\cal S}_{G_D^{\rm mer}} .             \tag{2}
\]
This is an equality of distributions **through all interior critical values**. Different determinations change the quantity in brackets by an affine function.

Put $n=(\Theta_\gamma-\vartheta)/(2\pi)$ locally. With $dA$ the ordinary area form, write $\eta_j=\iota_{e_j}dA$ on the target for $j=1,2$. Then
\[
 \langle \partial_j n,\varphi\rangle
                  =-\int_\gamma \varphi(w)\,w^*\eta_j .             \tag{3}
\]
Indeed on small target disks close the oriented image path from 0 back to 1 outside the disk. Its winding function differs from $n$ by a constant. The distributional derivative follows from Green's formula with winding numbers, or polygonal approximation. For the latter, local integrability follows by integrating $1/|y-w|$ over the rectifiable curve. Polygonal approximations give distributional convergence by this same kernel formula after pairing with a smooth test. The upper axial tail is rectifiable in the target since $w(0,z)=1+a_+(1)/z+O(z^{-2})$ for large positive $z$, with differentiable remainders. One can also truncate outside each target disk.

Write $T=w_*(VJ\,d\rho dz)$ in scalar density notation. Its density is the signed sum in (1) almost everywhere by change of variables on the regular charts. On a test supported in one of the target disks,
\[
 \begin{split}
 \langle\partial_j T,\varphi\rangle
 &= -\int_W V\,d(\varphi(w)w^*\eta_j)\\
 &= \int_W J(F_0)_j\varphi(w)\,d\rho dz
               -\int_{\partial W} V\,\varphi(w)w^*\eta_j .
 \end{split}
\]
The first term uses $dV=F_0\cdot dw$. In the second the only remaining traces are $-w\cdot P$ along $\gamma$, with the two banks included. By (3) this gives
\[
                \partial_j(T+n\alpha\cdot P)
                         = w_*((F_0)_j J\,d\rho dz)+n P_j.
\]
Differentiating again by the same integration by parts cancels the traces $-P_j$ against the derivative of $nP_j$. The interior Hessian is
\[
       D^2(T+n\alpha\cdot P)
          =w_*\{(KJ I-\rho\,\operatorname{cof}(XX^t))d\rho dz\}.
\]
Indeed the expression is $DF_0(\operatorname{cof}X)^t$ as a polynomial in derivatives. Since cofactor in dimension two is linear and involutive, (1) now gives (2).

## 3. Compact cancellation at a true match

In the shell, globally on the **entire** value plane,
\[
                 \operatorname{cof} D^2 D_\Omega
                              =4\pi^2{\cal S}_{\Omega^{\rm mer}}.   \tag{4}
\]
Subtracting (2) gives (4) away from 0 and 1. Here is a direct proof including both omitted values. The compact matrix measure $\mathcal S={\cal S}_{\Omega^{\rm mer}}$ is divergence-free by N76, which uses all complete zero traces and the radial weights. Let $G(y)=|y|^2\log|y|/(8\pi)$. Then $\Delta^2G=\delta_0$ by two radial differentiations and the planar flux of the logarithm. Its Hessian is $[(2\log|y|+1)I+2yy^t/|y|^2]/(8\pi)$ as a locally integrable matrix. In distributions, with a colon for summed matrix convolution here,
\[
 D_\Omega=-8\pi^2({\cal S}-\tfrac12\operatorname{tr}{\cal S}\, I):D^2G
                 =4\pi^2\,(\operatorname{tr}{\cal S})*\Delta G .
\]
The first equality is the algebraic integrand for $D_\Omega$ with the normalized vector $(w-\alpha)/|w-\alpha|$ wherever defined. The trace-free part cancels the scalar logarithmic term. The second uses $\operatorname{div}{\cal S}=0$. Thus the two sides of (4) have the same trace and divergence. Their difference is a trace-free divergence-free symmetric tensor, so both independent entries are harmonic distributions by the Cauchy–Riemann equations. They vanish at infinity by the convolution formula for second derivatives off the compact support. Hence the harmonic entries vanish everywhere.

In particular $D_\Omega/(4\pi^2)$ is the compact Airy potential of the pressure stress of N76. It vanishes at infinity since $\int\operatorname{tr}{\cal S}=0$ by compact divergence-freeness, and its Hessian vanishes off the value image. It may be nonzero affine inside omitted bounded components. Its Hessian is a finite matrix measure. The two-scale pressure determinant in N76 is thus attached to the actual continuous phase energy. None of these identities asserts a sign of the Hessian. The individual interior identities use the same physical equation in a mixed experiment, so purity must enter through the remote terms or a further argument.