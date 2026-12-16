# N223. Two outgoing currents and a quadratic family of height functions

Take exactly $u=U_A$, $p=e^{ikz}$ after axial positioning, $Y=u_\rho$, $v=u_z-iku$. With the signed bracket $[f,g]=\Im(\bar f g)$, use the primitives
\[
 dT_f=\rho([f,f_z]d\rho-[f,f_\rho]dz),\qquad T=T_Y,\quad V=T_v .
\]
The respective Helmholtz operators have azimuthal orders one and zero. These forms are closed, as is
$dH=\rho((|Y|^2-|v|^2)d\rho+2\Re(\bar Y v)dz)$ (N17). Set
$J=[Y,v],\ K=\rho J$. Direct differentiation using
\[
 v_\rho=Y_z-ikY,\quad v_z=-Y_\rho-Y/\rho-ikv
\]
gives $dK=dT+dV-kdH$. Work with differentials or on a cut, normalizing $T+V=kH+K$. The free axis has its ordinary three-dimensional parity, with $Y=O(\rho)$ and $v$ even. Neither a period around an off-axis obstacle nor a difference of axis constants may be erased.

## Far end and physical walls

Use $\rho=r\sin\theta,z=r\cos\theta$, $c=\cos\theta$, and the smooth spherical branches $u-p=r^{-1}(e^{ikr}a_++e^{-ikr}a_-)+O(r^{-2})$ with differentiated expansions. Write a dot for the limiting derivative along the remote semicircle with increasing $\theta$. Then
\[
 \dot T=k^3\sin^3\theta (|a_+|^2-|a_-|^2),\qquad
 \dot V=k^3\sin\theta\big((1-c)^2|a_+|^2-(1+c)^2|a_-|^2\big).
\]
Indeed $\partial_\theta T_f=r\rho[f,f_r]$ and the spherical amplitudes of $Y,v$ are $ik(\pm\sin\theta,\pm c-1)a_\pm$. The cross terms have zero imaginary part. Also $K,\partial_\theta K=O(r^{-1})$, so $k\dot H=\dot T+\dot V$. Hence
\[
 \dot T-\tfrac{k}{2}(1+c)\dot H
   =2 k^3\sin\theta\,c(1+c)|a_-|^2 .
\]
Its vanishing on the whole interval detects the absence of the smooth incoming tail, including corrections supported away from the poles. For the prescribed incidence $a_+=F/(4\pi)$ is analytic and not identically zero. The limiting $H$ is strictly increasing, and the limiting $T$ is a strictly concave function of $H$ with slope decreasing from $k$ to zero (integrate the derivative relation through isolated zeros). Both $T,V$ are strictly increasing as well. These assertions alone do not refer to a second wall.

On either zero wall for a real physical match use $\tau=(\nu_z,-\nu_\rho)$, $q=u_\nu$, $\nu'=\kappa\tau$ with prime the arclength derivative along $\tau$. Write $h=[q,q']/|q|^2$ locally at nonzero $q$. There
\[
 K=0,\quad K_\nu=-\rho |q|^2(h+k\nu_\rho),\quad
 (H_\tau,H_\nu)=\rho |q|^2(-\nu_z,\nu_\rho),\quad
 dT=-\nu_\rho h\,dH .
\]
Here $K$ is $\rho([Y,u_z]-k\Re(\bar Y u))$ and N29 supplies the normal derivative and $dT$. Where $H_\tau\ne0$, let $T=\Phi(H)$ on the wall. One has
\[
 \partial_{\nu\nu}(T-\Phi(H))
     =\rho|q|^2(\kappa h-\nu_\rho h'/\nu_z).
\]
Indeed $\Delta_2 H=-|q|^2$ there by N17, and $\Delta_2T=2\rho(\kappa+\nu_\rho/(2\rho))|q|^2h$ by taking the determinant of the two derivatives of $g=\sqrt\rho\,Y$ in N29. Specifically $g_\nu/\sqrt\rho=-(\kappa+\nu_\rho/(2\rho))\nu_\rho q+\nu_z q'$ and $g_\tau/\sqrt\rho=(\kappa+\nu_\rho/(2\rho))\nu_z q+\nu_\rho q'$. Differentiate $\Phi'=-\nu_\rho h$ along the wall and use the full vanishing gradient of the difference. This formula imposes no sign on the pressure phase curvature.

## Exact square identity

For $t\in\mathbb R$ set $l=1-t$, $\gamma=tl$, and
\[
 L_t=l^2T+t^2 V+\gamma K=lT+tV-k\gamma H.
\]
Put $d=1/\rho$, $P=Y_\rho+dY+iktv$, $R=Y_z-iktY$,
$A=[Y,P]$, $B=[Y,R]$, $C=[v,P]$, $D=[v,R]$. All identities are polynomial in fields and their derivatives at $\rho>0$. In particular they include zeros of either derivative field. One has
\[
 2\gamma K\Delta_2 L_t
  =|\nabla L_t|^2
    -\rho^2\big((lA-tD)^2+(lB+tC+d\gamma J)^2\big)
    -4\gamma^2(k^2-d^2/4)K^2 .                       \tag{1}
\]
In fact $\nabla L_t/\rho=(lB-tC,-lA-tD)$ as
$v_\rho=R-iklY$, $v_z=-P-ikl v$. For either $f$ the stream Laplacian is
$2\rho[f_\rho+df/2,f_z]$. Insert these expressions and
$\Delta_2 H=-(|Y|^2+|v|^2)+4k\rho J$ to get
\[
 \Delta_2 L_t/(2\rho)=[P,R]-d(lB+tC)/2-k^2\gamma J.
\]
Use $J[P,R]=AD-BC$ and expand squares for (1).

In particular, for any nonzero real $\xi$ the function
$L=K+\xi T+\xi^{-1}V$ satisfies
\[
 2K\Delta_2 L\le |\nabla L|^2-4(k^2-1/(4\rho^2))K^2
\]
by taking $\xi=l/t$ and dividing (1) by $\gamma^2$ (continuity for $\xi=-1$). In $2k\rho>1$ this excludes a local minimum for $K>0$ and a local maximum for $K<0$. It does not forbid the other two cases or critical points at $K=0$. For positive $\xi$ the pure remote end has strictly increasing $L$. No single sign of $K$ in a real shell is being used.

There is a wall restriction on critical points. For finite $t$ with $\gamma\ne0$ and $q\ne0$ at positive radius, if $\nu_z\ne0$ and $dL_t=0$, the tangential derivative forces
$-(1-2t)\nu_\rho h+kt^2=0$, then the normal one forces $h=-k\nu_\rho$. Together these give
$(1-t)^2\nu_\rho^2+t^2\nu_z^2=0$, impossible. For $\nu_z=0$ the remaining scalar condition is
$h=-kt\nu_\rho$. For $\xi=-1$ the limiting combination is $-kH$, also regular at a wall point with $q\ne0$.
