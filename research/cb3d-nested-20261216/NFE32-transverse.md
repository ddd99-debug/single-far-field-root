# NFE32-03. A transverse deformation that improves the entire intrinsic optimization

Use NFE32-01 and 02, and axial coordinates $(\rho,z)$, $d=e_z$. Write
\[
 Y=u_\rho,\quad v=u_z-iku,\quad E=\rho(|Y|^2+|v|^2),\quad
 \mathcal R=\rho(P_\rho,P_z),\quad S=2\rho\Im(\bar Y v).
\]
With $J_0(a,b)=(-b,a)$ these satisfy
\[
 |\mathcal R|^2+S^2=E^2,\qquad \mathcal R=J_0\nabla H,\qquad
 \Delta H=-E/\rho+2k S,
\]
using flat meridian derivatives. Only $dH$ is needed, so all the periods of an off-axis obstacle are retained. Indeed
$\nabla H=\rho(|Y|^2-|v|^2,2\Re(\bar Y v))$ and the identities follow from
$v_\rho=Y_z-ikY,\ v_z=-Y_\rho-Y/\rho-ikv$.
Also $E$ and $\nabla H$ are $O(\rho)$ along bounded axis intervals and $\partial_\nu H=\rho\nu_\rho |q|^2$ on the true wall.

Let $\Phi,\psi$ be real and locally Lipschitz on the closed meridian fluid, including the axis, with $\psi$ compactly supported and $\Phi=r+\alpha(\omega)+o(1)$ uniformly at infinity. Unlike NFE32-01, the admissibility condition is now
\[
  N=\nabla\Phi-J_0\nabla\psi,\qquad
  |N|^2+4k^2\psi^2\le (1-\psi/\rho)^2,\qquad 1-\psi/\rho\ge0 .           \tag{1}
\]
Equivalently put $X=(A,B)=(\rho+\psi,z+\Phi)$ and $w=\rho+iz$.
Then $4|\partial_{\bar w}(A+iB)|^2+4k^2(A-\rho)^2\le(2-A/\rho)^2$
with $A\le2\rho$. Only the open half-plane is used for these inequalities.

The exact formula is
\[
 \begin{split}
 C(a)-\int_{\partial D}X\cdot\nu\,|q|^2dS-\int_{S^2}\alpha\,d\eta
     =2\pi\int_{G_D^{\rm mer}}
         [(1-\psi/\rho)E-N\cdot\mathcal R+2k\psi S]\,d\rho dz \ \ge0 .  \tag{2}
 \end{split}
\]
Indeed the integrand equals $E-\nabla\Phi\cdot\mathcal R+\operatorname{div}(\psi\nabla H)$. The outward normal of the fluid on the wall is $-\nu$. The axis flux is zero by ordinary axial regularity, including at the endpoints by exhaustion. The $\Phi$ term is integrated as in NFE32-01, with no Lipschitz constraint needed there except for nonnegativity, now supplied by (1). In particular (2) uses no identification of the interior of a physical wall as additional free fluid.

## A strict gain for every actual axial body

Let $\mathcal Q_D$ be the supremum of the boundary objective in (2). Then
\[
                  \mathcal B_D<\mathcal Q_D\le C(a).                  \tag{3}
\]
To prove the first inequality take a maximizing trace in NFE32-02. It can be assumed invariant under rotations by averaging the maximizing phase itself, since the objective is linear in the phase and its remote offset. Replace by its maximal extension $\Phi_0$, which remains rotationally invariant and optimal. Then $|\nabla\Phi_0|\le1$ a.e. and on the distant end
\[
       |\nabla\Phi_0-e_r|\le C_0/r\quad\text{a.e.}
\]
Indeed a minimizing path for the value at a remote point ends with a straight segment from a fixed enclosing sphere. At differentiability points, decreasing along this segment towards the body gives derivative one in the outgoing direction. The transverse offset of the segment is uniformly bounded. The extension has uniform remote asymptotic as proved in NFE32-02.

Choose a fixed $R_1>1$ enclosing the wall. Let $\varepsilon\downarrow0$ and $R=c_0/\varepsilon$ with $c_0>0$ fixed and sufficiently small depending on $k$. Set
\[
 \psi=-\varepsilon\,\chi(r/R),\qquad
 \Phi=\Phi_0+\frac{\varepsilon}{4}
                 \int_0^r {\bf1}_{[R_1,R]}(t)\frac{dt}{t},
\]
where $\chi=1$ on $[0,1]$, $\chi=(2-t)^2$ on $[1,2]$ and zero afterwards. For $r<R$ the left side in (1) is bounded above by
$1+\varepsilon/(2r)+\varepsilon^2/(16r^2)+4k^2\varepsilon^2$ on $r\ge R_1$, and by $1+4k^2\varepsilon^2$ below that radius. The right side is at least $(1+\varepsilon/r)^2$. The bounds suffice for small $c_0$.

On $R\le r\le2R$, write $b(r)=\varepsilon\chi(r/R)$. The term involving the cross product with the transverse derivative of $\psi$ is bounded by $2C_0|b'|/r$. If a hard cutoff in $\chi$ were used, this last bound alone would not absorb the error arbitrarily close to $2R$. We therefore make the following additional correction to the displayed phase on and after the transition:
\[
 \Phi\longmapsto\Phi-\int_R^{\max(r,R)}
                      8(C_0+1)|b'(t)|\,dt/t
 \qquad(b'=0\text{ beyond }2R).
\]
Its radial derivative on the transition has size $h=8(C_0+1)|b'|/r$. Since $\nabla\Phi_0\cdot e_r\ge 3/4$ for large $R$, the squared norm of $N$ there is at most
$1-\tfrac32 h+h^2+2C_0|b'|/r+|b'|^2\le1$ for small $\varepsilon$. The last inequality uses $r|b'|=O(\varepsilon)$. The term $4k^2 b^2$ is absorbed by $2b/r$ because $b r\le 2c_0$. Beyond $2R$ the constraint holds as before. These are a.e. bounds and include meridians arbitrarily close to the axis.

The wall contribution changes by $-\varepsilon\int_{\partial D}\nu_\rho |q|^2dS$. The remote offset increases by
$\frac{\varepsilon}{4}\log(R/R_1)-O(\varepsilon/R)$.
As $\eta$ has strictly positive mass, the sum strictly increases for small enough $\varepsilon$. This proves (3). In particular the benefit persists after allowing the entirely optimized set of intrinsic point foci.
