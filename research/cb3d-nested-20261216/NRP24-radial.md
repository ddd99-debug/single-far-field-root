# NRP24-2. A radial oblique family, exact outgoing response and the grazing term

Use NRP24-1, with $C=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$, $w=e^{-ikz}U$, $M=-iC_U$ from N78, $k>0$. This note uses a real vertical frequency $\eta$ and writes $\lambda=\eta-k$. This $\lambda$ will be the constant in a radial Riccati equation, not the additive parameter of NRP24-1. We derive which radial modifications of that pencil absorb their extra term by a scalar gauge. We then test the true physical outgoing branch and both walls without cutting off a nonlocal vertical operator at a wall.

## 1. All radial additions admitting a multiplicative change of unknown

For a radial function $l(\rho)$ put $Y=M+l w$. Its correct gradient is
\[
      \nabla Y=(lI+\rho C)\nabla w+(2k\rho+l')e_\rho w .              \tag{1}
\]
The trace on each actual zero wall is $M$ and the conormal formulas on the wall are $Y_\nu=l\bar p q$, $Y_\tau=-i\rho\bar p q$. On a simply connected chart where $l^2\ne\rho^2$, one may write (1), as an identity of the operator on $w$, in the form
\[
             \nabla Y=(lI+\rho C)\psi^{-1}\nabla(\psi w)
\]
with $\psi$ nonvanishing precisely when
\[
     \frac{\rho(2k\rho+l')}{l^2-\rho^2}=\lambda\quad\text{constant}.    \tag{2}
\]
Indeed the prescribed gradient of $\log\psi$ is $(l,-i\rho)(2k\rho+l')/(l^2-\rho^2)$, which is closed exactly under (2). The case $\lambda=0$ gives the old $l=\mathrm{constant}-k\rho^2$. Otherwise
\[
  l=-\frac{\rho R'}{\lambda R},\qquad
  R''+\rho^{-1}R'=\lambda(\lambda+2k)R,\qquad
  \psi=\frac{e^{-i\lambda z}}{R(\rho)}.                                \tag{3}
\]
Direct substitution verifies (2); conversely solve $R'/R=-\lambda l/\rho$ locally. The transformed field is $U/(R e^{i\eta z})$. Its rotated gradient equals $\psi C(lI+\rho C)^{-1}\nabla Y$, divergence free with zero normal component on true zero walls. The trace still has the physical period of $M$. All these are local meridian identities. In particular $R$ logarithmic at the axis is not asserted to be a second physically admissible solution there. The original field retains its ordinary three-dimensional axis regularity.

## 2. The outgoing choice distinguishes the pure illumination

Use the normalization of N108 and the Fourier transform $\hat f(\eta)=\int e^{-i\eta z} f(z)\,dz$. For real $|\eta|\ne k$ put
\[
 \begin{split}
 R(r,\eta)&=K_0(r\sqrt{\eta^2-k^2-i0}),\quad
 I(r,\eta)=I_0(r\sqrt{\eta^2-k^2-i0}),\\
 m_r(\eta)&=rR'(r,\eta)/R(r,\eta),\qquad l_r(\eta)=-m_r(\eta)/(\eta-k).
 \end{split}
\]
Here $r$ is cylindrical radius, not spherical distance. The outgoing radial mode is nonzero at $r>0$. On the open propagating band it is $i\pi H_0^{(1)}(r\sqrt{k^2-\eta^2})/2$, so
\[
        \Im m_r(\eta)=\frac{\pi}{2|R(r,\eta)|^2},\qquad
        B_r(\eta):=\Im l_r(\eta)=\frac{\pi}{2(k-\eta)|R(r,\eta)|^2}>0 .
                                                                         \tag{4}
\]
These follow from the real Bessel Wronskian. In particular $l^2\ne r^2$ on this band. In the evanescent range both imaginary parts are zero. There the following Fourier identities use (1) and the Wronskian and require no inversion at a possible exception to $l^2\ne r^2$.

Let $f_D=U_D^0-p$, where $U_D^0$ denotes extension by zero through the material. Use $\mu_D$ for the projected measure in radius:
\[
      \int b(t)\mu_D(dt,\eta)
       =\int_{\Gamma_D^{\rm mer}} b(\rho)e^{-i\eta z}\rho q_D\,d\ell .
\]
This is the N108 measure converted from $\rho^2/2$ to $\rho$. Define
\[
       Z_D(r,\eta)=r\,\partial_r\hat f_D(r,\eta)-m_r(\eta)\hat f_D(r,\eta).
\]
At ordinary radii, allowing for the mixed test $p+\int_{S^2}h(\omega_z)e^{ik\omega\cdot x}d\omega$ of N108, the exact result is
\[
 Z_D(r,\eta)=
  -\int_{t>r}\frac{R(t,\eta)}{R(r,\eta)}\mu_D(dt,\eta)
   +{\bf1}_{|\eta|<k}\frac{4\pi^2}{k}\frac{h(\eta/k)}{R(r,\eta)} .       \tag{5}
\]
The formula is interpreted away from the two frequency endpoints. At a radius where a measure has an atom use the outer derivative for the strict inequality in the integral. To check it, use the physical Green representation of N108 with the regular axis factor $I$ at the smaller radius and outgoing $R$ at the larger. The radial operator annihilates the terms from $t<r$. At $t>r$ use $r(R I'-R'I)=1$. The additional vertical Fourier term is $(4\pi^2/k)h(\eta/k) I(r,\eta)$ in the open band. This proves (5), including its pressure and both radial radiation terms.

On a complete fluid column $r>\max_{\bar D}\rho$ use the physical primitive on the outer meridian normalized from the south axis. With $l=l_r(\eta)$ fixed for this test, take the vertical Fourier transform of $Y=M+l w$ at frequency $\eta-k$. By $M_z=i r w_r$ it equals
\[
              \widehat{Y}(r,\eta-k)=\frac{Z_D(r,\eta)}{\eta-k}.         \tag{6}
\]
The equality is at nonzero shifted frequencies on intervals avoiding the endpoints. Equivalently take the transform of $M+l w$ for a fixed external parameter first and then evaluate at that parameter's frequency; the transformed functions are smooth on these open intervals. The additive constants and the unscattered plane give only terms at the omitted frequency. Bounded primitives on the remote ends define tempered distributions by N78. Thus (6) vanishes in the pure experiment on every such column. A smooth added incident density, including one vanishing near the poles, is detected wherever it is nonzero in the open band. This does not test a change of the prescribed incident atom itself. It is essential that no artificial primitive through the material has been used in (6).

## 3. A strict identity on each outer radial slice of the true shell

Write $R_A=\max_{\bar A}\rho<R_B=\max_{\bar B}\rho$, and $W=U_A^0-U_B^0$ at a genuine match. This is a compact continuous Dirichlet shell solution. For regular radii $R_A<r<R_B$,
\[
 -\Im\int_{\mathbb R}\overline{\hat W(r,\eta)}
                 \int_{t>r}\frac{R(t,\eta)}{R(r,\eta)}
                         \mu_B(dt,\eta)\,\frac{d\eta}{2\pi}
       = \int_{-k}^{k}\frac{\pi\,|\hat W(r,\eta)|^2}{2|R(r,\eta)|^2}
                             \frac{d\eta}{2\pi} >0 .                  \tag{7}
\]
Indeed the conserved current of the compact shell has zero normal component on all its actual boundaries. Integrating the meridian divergence of $\rho\Im(\bar W\nabla W)$ over all heights makes $r\Im\int\bar W W_r dz$ constant in $r$, hence zero by compact support. This also follows distributionally by testing against smooth functions of radius, retaining the zero-trace interfaces. Subtract (5) for the two bodies. The difference of the left sides is $r\hat W_r-m_r\hat W$ and the remaining right side is the positive-sign outer pressure integral in (7). Parseval and (4) now give (7). Pairings are ordinary integrals at regular slices since $W$ is compactly supported and Lipschitz with piecewise smooth derivative, and $m_r$ grows at most linearly with $|\eta|$ by the radial Bessel expansion. In particular one can interpret the outer measure expression by its equality to the difference of the two radial expressions.

The slice $W(r,\cdot)$ is nonzero for each such $r$. The projection of the connected material $B$ on the radius axis is an interval containing values smaller than $r$ and larger than $r$. Thus on a nonempty open height interval the slice equals $U_A(r,\cdot)$. This last field is analytic along the whole line since $r>R_A$. It cannot vanish on an interval because it is $e^{ikz}+o(1)$ as $|z|\to\infty$ at fixed $r$. The same axial-end test applies to the smooth mixed correction since that correction is $O(1/|z|)$ there. The compact slice has entire Fourier transform, so it cannot vanish on the whole open band. This proves strictness. At a nonregular radius the conserved-flux identity is still valid almost everywhere; no artificial wall motion is required.

The strict sign alone does not contradict mixed or pure matching. The common incident term of (5) cancels before taking the imaginary part. In the pure case the individual $Z_A$ is zero at these radii, while the strictly nonzero response of $Z_B$ comes entirely from the actual wall outside the cylinder. Discarding this part is not justified even though the two full meridian wall traces of $w$ are zero.

## 4. An endpoint obstruction to comparing positive oblique norms

For the incoming-free test on $R_A<r<R_B$, (4) gives a different positive form associated to the gauged $Y$ itself. For a compact slice its norm
\[
          Q(W)=\int_{-k}^k B_r(\eta)|\hat W(r,\eta)|^2\frac{d\eta}{2\pi}
\]
is finite and strictly positive. However assigning this same norm separately to $f_A$ and $f_B$ creates a grazing singularity not present for $W$. For $0<\epsilon<k$ denote the truncated form through $k-\epsilon$ by $Q_\epsilon$. Let $A_0=F_A(d)/(2\pi)$, nonzero by the pure optical identity in the N108 convention. Then
\[
 \begin{split}
        Q_\epsilon(f_A)&=\tfrac14|A_0|^2\log(1/\epsilon)+O(1),\\
 Q_\epsilon(f_B)-Q_\epsilon(f_A)
        &=-\Re\{\bar A_0\hat W(r,k)\}\,\log\log(1/\epsilon)+O(1).
 \end{split}                                                          \tag{8}
\]
In particular the leading common far coefficient by itself does not justify making an unregularized relative comparison.

To prove (8), $r>R_A$ gives $\hat f_A=A(\eta)R(r,\eta)$ with $A(\eta)=-\int I(t,\eta)\mu_A(dt,\eta)=A_0+O(k-\eta)$ by compactness and the analytic regular Bessel function. Write $\delta=k-\eta$, $L_\delta=\log(1/\delta)$. The radial logarithm at the positive threshold gives
\[
           R(r,\eta)=\tfrac12 L_\delta+c_r+i\pi/2+O(\delta L_\delta)
\]
with real constant $c_r$. The first integrand, including the $1/(2\pi)$, is exactly $|A(\eta)|^2/(4\delta)$. In the difference the numerator becomes $-2\Re(\overline{A R}\hat W)+|\hat W|^2$ over $4\delta |R|^2$. Its only nonintegrable term is $-\Re(\bar A_0\hat W(r,k))/(\delta L_\delta)$, since $W$ is compact and all residual terms are $O(1/(\delta L_\delta^2)+1)$ near that end. At the other end $k-\eta$ stays bounded away from zero. These statements prove (8), including the case of zero coefficient. In fact $\hat W(r,k)$ is a physical pressure moment. At the threshold subtract the two radial equations and integrate from the outer rim where the zero extension vanishes. Then
\[
  r\,\partial_r\hat W(r,k)=\int_{t>r}\mu_B(dt,k),\qquad
  \hat W(r,k)=-\int_{t>r}\log(t/r)\,\mu_B(dt,k).
\]
The regularization therefore still involves the outer pressure, and equality of forward far fields only identifies its total mass with that of the inner pressure. No claim is made that the coefficient in the second line of (8) is always nonzero.

The local Riccati gauge restores an individual pure-incidence test in (5),(6) and strict information in (7). The first missing implication is an incompatibility of the actual outer pressure integral in (7) with the simultaneous pure boundary amplitudes. Neither the sign of (4) nor formal subtraction of two copies of (8) supplies such an implication. These are research calculations, not a decision of the original strict nesting question.
