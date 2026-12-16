# NFE32-01. Absolute transport cost of the actual outgoing derivative

This calculation uses only the true unit plane $p=e^{ikz}$, $z=d\cdot x$, and one of the full bodies $D$. Write $\nu$ for the material-outward normal, $u=U_D$, $s=U_D^0-p$, and $q=\partial_\nu u$. We integrate in full three dimensions. In an axial meridian the volume element after rotation is $2\pi\rho\,d\rho dz$.

Define
\[
 W=(\nabla-ikd)s,\qquad e=|W|^2,\qquad
 P=d e-2\Re(\overline{d\cdot W}\,W).
\]
All three are zero in the material. On the fluid side $W=(\nabla-ikd)u$, and on the whole wall $W=q\nu$,
\[
 P\cdot\nu=-\nu_d|q|^2,\qquad \nu_d=d\cdot\nu .
\]
In the fluid
\[
 \operatorname{div}P=0,\quad
 e^2-|P|^2=4|\Im(\overline{d\cdot W}\,W)|^2.
\]
Indeed $P=2k\Im(\bar s\nabla s)-\mathsf T_s d$, where
$\mathsf T_s=2\Re(\nabla\bar s\otimes\nabla s)-(|\nabla s|^2-k^2|s|^2)I$
is divergence free. This $P$ in the axial case has components $(-H_z,H_\rho)/\rho$ in the notation for $H$ of N223.

Let $\Phi$ be real, 1-Lipschitz in the **intrinsic length metric** of the closed fluid, with
$\Phi(R\omega)=R+\alpha(\omega)+o(1)$ uniformly at infinity. Put $a(\omega)=\lim_{R\to\infty}R e^{-ikR}s(R\omega)$, $c=\omega\cdot d$ and
\[
 d\eta=2k^2(1-c)|a|^2\,d\omega,\qquad
 C(a)=-8\pi\Re a(d)
     +2k\int_{S^2}\nabla_S c\cdot\Im(\bar a\nabla_S a)\,d\omega.
\]
Then
\[
 \begin{split}
 L_D(\Phi)&=\int_{G_D}(e-P\cdot\nabla\Phi)\,dx\\
 &= C(a)-\int_{\partial D}(x\cdot\nu+\Phi\nu_d)|q|^2dS
        -\int_{S^2}\alpha\,d\eta .                                      \tag{1}
 \end{split}
\]
For eikonal $\Phi$ the integrand multiplied by $2k^2$ is the sum of the two squares of the divergence and curl of $e^{-ik\Phi}W$. This follows from $\operatorname{div} W=-ikd\cdot W$ and $\nabla\times W=ik d\times W$, with no differentiability of second derivatives of the phase required.

## Absolute constant

For $M=x\cdot\nabla s+s-ikzs$, the vector
$J=2\Re(\bar M\nabla s)-x(|\nabla s|^2-k^2|s|^2)$
has divergence $e$ off the wall by direct expansion. Inside the material $M=0$ and $J=0$. The exterior trace uses $\nabla s=-ikp d+q\nu$ and $M=(x\cdot\nu)q-p$ so
$J\cdot\nu=(x\cdot\nu)|q|^2-2\Re(\bar p q)$.
The free outgoing layer is $s=-G_k*(q\,dS)$ since $(\Delta+k^2)s=q\,dS$. Thus $\int\bar p q\,dS=-4\pi a(d)$.

On a large sphere use $s=e^{ikR}(a/R+b/R^2+O(R^{-3}))$ with differentiated errors, $b=\Delta_S a/(2ik)$ from the equation. Then $M=ikR(1-c)s+O(R^{-2})$ and $|\nabla s|^2-k^2|s|^2=O(R^{-4})$. The flux of $J$ is
\[
 R\eta(S^2)+4k^2\int(1-c)\Re(\bar a b)\,d\omega+o(1).
\]
Integration by parts on the sphere gives the second term of $C(a)$. The radial flux density of $P$ times $R^2$ is $2k^2(1-c)|a|^2+O(R^{-1})$ and its integrated flux is exactly constant. In particular
$\eta(S^2)=-\int_{\partial D}\nu_d|q|^2dS$. The flux of $\Phi P$ on the sphere is $R\eta(S^2)+\int\alpha\,d\eta+o(1)$. Subtract these relations on a truncated fluid and pass to the limit by nonnegativity. This proves (1). The intrinsic Lipschitz hypothesis suffices by the local smooth boundary charts.

For the matched axial setting, including either topology, there is a strict lower bound
\[
        L_D(\Phi)\ \ge\ \int_{G_D}(e-|P|)\,dx\ >0.                    \tag{2}
\]
In fact $Y=u_\rho=s_\rho$, $v=u_z-iku=s_z-iks$ give
$e^2-|P|^2=4(\Im(\bar Y v))^2$. At polar angle $\theta$ to $d$, insert the same two-term outgoing expansion:
\[
 R^3\Im(\bar Y v)\ \longrightarrow\
 k\big[\sin\theta\,|a|^2+(1-\cos\theta)\Re(\bar a a_\theta)\big].
\]
If this were identically zero, $(1-\cos\theta)^2|a|^2$ would be constant, hence zero. The outgoing uniqueness theorem would force $u=p$ on the wall. Thus the real analytic determinant is nonzero on an open dense part of the connected fluid, and (2) holds also with any nonempty open portion in the last integral.

## Pure-end test

For a smooth incoming addition let $s=U_D^0-p$ keep precisely the original subtraction. Put $s\sim(e^{ikR}a_++e^{-ikR}a_-)/R$ and $A_\pm=ik(\pm\omega-d)a_\pm$. In the end, even a single focus $\Phi=|x-y|$ gives
\[
 \lim_{R\to\infty}R^{-1}\int_{G_D\cap B_R}(e-P\cdot\nabla\Phi)\,dx
          =2\int_{S^2}|A_-|^2d\omega .                                \tag{3}
\]
Indeed $\nabla\Phi=\omega+O(R^{-1})$ on remote spheres, the individual terms $A_\pm$ yield $P=\pm\omega |A_\pm|^2$ in the leading coefficient, and the cross terms oscillate at $2k$. The same conclusion holds under just the uniform value asymptotic in (1), because $\operatorname{div}P=0$ and the difference from the single-focus flux is bounded. A nonzero smooth incident density gives a nonzero incoming amplitude away from the single exceptional point $-d$, by stationary phase. Hence R998 has infinite cost. In particular $C(a)$ in (1) cannot be assigned from just the outgoing part of a mixed solution.
