# What the axial identity forces at both spherical crossings

This note separates the local compatibility equations from the physical illumination problem. In particular the explicit example in §3 is a Helmholtz test field with a mixed incident field. It refutes a purely spherical continuation obstruction and makes no claim of a unit-plane-wave realization.

## 1. Geometry and analytic data

Let $L=\{t e:t\in\mathbb R\}$ with unit $e$ in the mirror and $w=e_x$. Let $O\perp e$, $h=|O|<R$, and assume $O\cdot w\ne0$ and $O$ is not parallel to $w$. Write
$$
 l=\sqrt{R^2-h^2},\qquad P_\pm=\pm l e,\qquad n_\pm=(P_\pm-O)/R .
$$
Let $u$ solve $(\Delta+k^2)u=0$ near both points with zero trace on the spherical patches, each of which is exposed from the outside. The zero spherical trace permits analytic continuation by the reflection argument of edge-ray-reflection.md. Suppose $\partial_x u=0$ on the two axial neighborhoods. This is the complex identity furnished by the first-mode vanishing there. On one patch write
$$
 n=n_\pm,\quad A=n\cdot w,\quad B=n\cdot e,\quad
 v=e-Bn,\quad d=w-An .
$$
Here $A,B$ are nonzero and $v,d$ are linearly independent in the tangent plane since $O,e,w$ are independent. Use local Cartesian variables $X=P_\pm+N n+T$ with $T\perp n$. The spherical wall has $N=g(T)=\sqrt{R^2-|T|^2}-R$. Put
$$
 F(T)=u(0,T),\qquad G(T)=\partial_N u(0,T)
$$
in this local coordinate system. The true pressure on the whole patch is $q(T)=\sqrt{1+|\nabla g|^2}\,\partial_N u(g(T),T)$, by the zero trace. Subscripts on analytic functions will indicate homogeneous parts.

## 2. Recursion and the leading rows

The degree-zero reading gives $Aq(0)=0$, so $q(0)=0$ at both ends. The full Cauchy expansion is
$$
 u(N,T)=\sum_{j\ge0}\frac{N^{2j}}{(2j)!}(-\Delta_T-k^2)^jF(T)
       +\sum_{j\ge0}\frac{N^{2j+1}}{(2j+1)!}(-\Delta_T-k^2)^jG(T).
$$
This expansion follows by differentiating the equation and analytic Taylor expansion. Inserting $N=g(T)$ determines $F_m$ from earlier $F$ and $G$ terms at every order. Specifically the other even contributions at degree $m$ use $F$ at levels at most $m-2j$, $j\ge1$, and the odd contributions at most $G_{m-2j-2}$ because $g=O(|T|^2)$. The homogeneous pressure $q_m$ equals $G_m$ plus terms depending only on lower orders, by the same substitution and one $N$ derivative.

At degree $m$ of the axial derivative the dependence on $G_m$ is the single functional
$$
 \mathcal L_m(G_m)=
  (A\partial_N+d\cdot\nabla_T)
  \left[\sum_{j\ge0}\frac{(-1)^j N^{2j+1}}{(2j+1)!}
                        \Delta_T^j G_m(T)\right]_{(N,T)=(B,v)} .
$$
Here the differentiation is taken before evaluation. The $k^2$ terms from $G_m$ raise the order, and $F_{m+1}$ already depends only on $G$ through $m-1$. For $m\ge1$ this functional is nonzero. Choose a complex linear functional $z(T)$ equal to $T_1+iT_2$ in a tangent orthonormal basis. For $G_m=z^m$ the bracket is simply $N z(T)^m$, and the result is $z(v)^{m-1} z(Av+mBd)$, nonzero by independence. Thus at each order one complex scalar row is imposed on a space of dimension $m+1$. This statement concerns the recursion and by itself gives no convergence assertion for arbitrary formal choices.

In particular if $q_1=a\cdot T$ with $a$ complex tangential, then
$$
               a\cdot(Av+Bd)=0 . \tag{R10}
$$
When $n=(e_z-e_x)/\sqrt2$, $e=c e_z+\gamma e_y$ and $\gamma>0$, this forces $a$ to be proportional to $(e_z+e_x)/\sqrt2$, with arbitrary complex proportionality. Thus the linear pressure is restricted to a fixed real direction, without forcing its complex magnitude or phase.

At the next order $q_2=G_2$ since $F_2=0$. The cubic part of the total is
$$
 N G_2(T)-\tfrac16 N^3\Delta_TG_2+
      \frac{|T|^2-4N^2}{2R}(a\cdot T).
$$
Indeed $F_3=|T|^2(a\cdot T)/(2R)$ and $\Delta_T(|T|^2(a\cdot T))=8(a\cdot T)$ in two tangent dimensions. Using $d\cdot v=-AB$ and (R10) gives
$$
 A\left(q_2(v)-\tfrac{B^2}{2}\Delta_Tq_2\right)
      +B\,d\cdot\nabla_T q_2(v)
  = \frac{A(1+5B^2)}{2BR}\,a\cdot v . \tag{R11}
$$
These constraints apply separately at $P_+$ and $P_-$. When $O$ is in the mirror, $A=0$ instead. The first value row then vanishes identically and symmetry already enforces the axial reading. In any continuous deformation with $A\ne0$ and both identities, the two zero pressure values must persist in the symmetric limit by continuity. This is an extra calibration requirement at a symmetric starting body.


## 3. An exact spherical Helmholtz test with nonzero pressure gradients

Introduce Cartesian coordinates $(Y,Z,t)$ centered at $O$ using the transverse basis $e_Y=O/h$ and $e_Z$ chosen so
$$
             w=\epsilon e_Y+\kappa e_Z,\quad \epsilon\kappa\ne0 .
$$
Then $L$ is $Y=-h$, $Z=0$. Put $r^2=Y^2+Z^2+t^2$. For integer $j\ge0$ use the real spherical Bessel functions and write
$$
 \Phi_j(r)=r^{-j}(j_j(kr),y_j(kr)),\quad d_j=\Phi_j(R),
 \qquad f_j(r)=\det(\Phi_j(r),d_j).
$$
The product $f_j(r)H_j(Y,Z,t)$ solves Helmholtz off the center for any harmonic homogeneous polynomial $H_j$ of degree $j$ by the radial equation, and vanishes on $r=R$. The Wronskian gives $f_j'(R)=-1/(kR^{2j+2})\ne0$.

We will use the following radial identity for each integer $n\ge2$. Set $a_n=(2n+1)/k$, $b_n=(2n+3)/k$. Then
$$
 \begin{split}
 (r^2-R^2)\frac{f_n'(r)}r=-k\bigg[
 &\frac{a_n^2 f_n+r^2R^2 f_{n+1}-f_{n-1}}{a_n}\\
 &-R^2\frac{b_n^2 f_{n+1}+f_n-r^2R^2 f_{n+2}}{b_n}\bigg] .
 \end{split} \tag{R12}
$$
Indeed the standard spherical recurrences are
$\Phi_n'/r=-k\Phi_{n+1}$, $\Phi_{n-1}=a_n\Phi_n-r^2\Phi_{n+1}$ and $r^2\Phi_{n+2}=b_n\Phi_{n+1}-\Phi_n$. With $X_1=\det(\Phi_{n+1},d_n)$ and $X_2=\det(\Phi_n,d_{n+1})$, the first quotient in brackets equals $r^2 X_1+R^2 X_2$, and the second before multiplication by $R^2$ equals $X_1+X_2$. This proves the formula.


Choose $n\ge3$ and any complex affine function $p(t)$. Let $A_n(Y,t)$ be the homogeneous polynomial of degree $n$ satisfying
$$
                A_n(-h,t)=(t^2-l^2)p(t).
$$
Existence follows term by term since $h\ne0$. Extend it to a harmonic homogeneous polynomial $H_n^+$ even in $Z$ by the finite Cauchy expansion
$$
 H_n^+=\sum_{j\ge0}\frac{(-1)^j Z^{2j}}{(2j)!}
                        (\partial_Y^2+\partial_t^2)^j A_n .
$$
For any univariate polynomial $C_j(t)$ of degree at most $j-1$, similarly choose an odd-in-$Z$ harmonic homogeneous $H_j^-$ with $\partial_Z H_j^-(-h,0,t)=C_j(t)$. Namely homogenize $C_j$ to degree $j-1$ in $(Y,t)$ and use the odd powers with denominators $(2k'+1)!$ in the finite Cauchy expansion.

On the line the $x$ derivative of the even term is
$$
 \partial_x[f_n(r)H_n^+]_{L}
    =\epsilon\left[
       -h\,\frac{f_n'(r)}r(r^2-R^2)p(t)
       + f_n(r)\,\partial_Y A_n(-h,t)
       \right],\qquad r^2=h^2+t^2.
$$
By (R12) this is $\sum_{j=n-1}^{n+2}f_j(r)B_j(t)$ with $\deg B_j\le j-1$. Indeed $B_{n-1}$ from the recurrence has degree at most one, $B_n$ at most $n-1$, and the remaining two at most three. The derivative on the line of $f_jH_j^-$ is $\kappa f_j C_j$ since the odd polynomial vanishes there. Take $C_j=-B_j/\kappa$ and set
$$
             u=f_n H_n^++\sum_{j=n-1}^{n+2} f_j H_j^- .
$$
Then $u$ is analytic off $O$, has zero trace on the complete sphere and satisfies $\partial_x u=0$ on the **whole** line $L$, including both crossings by continuation. Its normal pressure restricted to the sphere in the plane $Z=0$ near either crossing is just
$$
                    f_n'(R) A_n(Y,t),\qquad Y=-\sqrt{R^2-t^2}.
$$
The odd terms vanish on this plane. At $t=\pm l$ the value is zero, and differentiation in $t$ along this curve gives
$$
            f_n'(R)\left(1+\frac{l^2}{h^2}\right)
                           2(\pm l)p(\pm l).
$$
Here one uses homogeneity $Y\partial_YA_n+t\partial_t A_n=n A_n$ and $Y'(\pm l)=(\pm l)/h$. The two values $p(l),p(-l)$ are independently prescribable. In particular the two allowed complex gradient amplitudes in (R10) can be chosen independently and nonzero.


## 4. Scope of this test

The test is compatible even with an outgoing decomposition for a different illumination. Indeed
$$
 j_j(kr)y_j(kR)-y_j(kr)j_j(kR)
   = j_j(kr)\,[y_j(kR)-i j_j(kR)]
         +i h_j^{(1)}(kr)j_j(kR).
$$
The regular incident field is a finite combination of regular spherical waves, so its angular density is smooth. Its regular coefficient at each used degree is nonzero since $j_j(kR)$ and $y_j(kR)$ cannot vanish simultaneously. A unit plane wave about $O$ instead has a nonzero incident component at every degree: its angular expansion at degree $j$ is a nonzero constant times $j_j(kr)P_j(\widehat{X-O}\cdot d)$. Thus this test does not use the stipulated incident field. It shows that sphere geometry, the complete pressure recurrence at both crossings, continuation through the ball and the radiation condition for a freely chosen regular incident field do not by themselves contradict the line identity. It gives no realization by the true auxiliary components under a single fixed incident plane wave.
