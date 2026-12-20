# A single odd degree cannot pay for a twisted equatorial crossing

This is a restriction on the **true** scattering of the unit plane for the half-turn search, with the even-degree sector completely unrestricted. It does not assume that the total, the outgoing correction or its two real components have finite spherical expansions. It uses a different mechanism from [finite.md](finite.md).

## Statement

Take the smooth star-shaped radial pair of the problem, normalized to $k=1$, $d=e_3$, $p=e^{iz}$, and $R(x,y,z)=(-x,-y,z)$. The full graph meeting set is one regular transverse circle, so it contains the two fixed poles, and the graphs are not identical along the equator. Suppose its physical crossing curve has a point in $z=0$ with nonzero twist, meaning the derivative along the curve of one unit normal-plane tangent ray to a wall has nonzero component in the other normal-plane direction perpendicular to that ray. We only need this condition at one such point. No transversality of the curve to $z=0$ is imposed.

If the far field is $R$-invariant, then its inversion-odd part
\[
                      (F(\omega)-F(-\omega))/2
\]
cannot be supported in a single spherical degree, including the possibility of empty support. The inversion-odd part consists of **odd degrees**, not odd azimuthal indices. At a half-turn match the latter are absent throughout. No assumption is made on the number of even degrees, on their azimuthal content, wall derivatives away from the meeting point, or availability of a common source ball. The argument also applies when the seam is only locally as indicated, provided there is at least one unequal equatorial pair of antipodal radii.

## 1. The derivative on the horizontal plane

Write $\rho$ for horizontal radius, $\phi$ for azimuth and $M(x,y,z)=(x,y,-z)$. Since $M=-R$, the odd part under $M$ of the scattered amplitude is precisely the stated inversion-odd part. Let its only possible degree be $l$ odd, $L=l(l+1)$. The scattered difference $(v_A-v_A\circ M)/2$ equals the outgoing spherical Hankel function $h_l^{(1)}(r)$ times a degree-$l$ harmonic on the unbounded common exterior of $A,MA$ by Rellich, with constants absorbed in the harmonic. In fact this common exterior has one component by radial visibility. Hence on each equatorial ray outside $A$ the exact physical derivative has the form
\[
      H(\rho,\phi)=(U_A)_z(\rho,\phi,0)
                 =i+C(\rho)\psi(\phi),
 \qquad C(\rho)=h_l^{(1)}(\rho)/\rho .                               \tag{84}
\]
The derivative of the incident is exactly $i$. The derivative of the angular argument supplies $1/\rho$. Here $\psi$ is a complex trigonometric polynomial, the equatorial latitude derivative of the harmonic. All jets of (84) hold from the own side at the radial endpoint. Indeed the formula holds on the exterior equatorial open set and extends with its derivatives to the wall. The Hankel Wronskian gives $C\ne0$, $\Im(C'/C)>0$ on the positive real axis. Its equation is
\[
          C''+\frac4\rho C'+D(\rho)C=0,\qquad
                   D(\rho)=1-\frac{L-2}{\rho^2}.                    \tag{85}
\]

At the selected seam point $(R_0,\phi_0,0)$ the actual two exterior total fields agree in the open common exterior of $A,B$ and have the same smooth jets from their own sides. Thus the gradient vanishes by the two transverse zero traces. In particular $H=0$, excluding empty odd support. Also $H_\rho=C'\psi\ne0$. Multiply the total and $H$ by a fixed complex factor to set $H_\rho=1$ at this point. In the remainder (84) reads $H=I+C\psi$ with $I$ a fixed nonzero constant and $\psi$ rescaled. Write $U$ for this normalized field.

Use Cartesian coordinates $(x,y,z)$ at the point with $x$ outward horizontal radial, $y$ increasing azimuth and $z$ vertical. The first nonzero homogeneous term of $U$ has degree two. The Hessian is trace-free and the polynomial vanishes on both tangent planes, hence it is a complex multiple of their real defining product. The normalization makes it real, denoted by $F_2$, and the two planes are orthogonal. Also $(F_2)_{xx}\ne0$ because both radial graph normals have nonzero radial component. Along the nearby seam the crossing remains of order two and orthogonal by continuity.

## 2. The low odd jets fix the tangent

On a smaller seam arc the twist is nowhere zero. By the real transport calculation (60) of [fold.md](fold.md) applied to $\Im U$, the weak real field has no terms of degrees through three along the **whole** smaller arc. Indeed its quadratic coefficient vanishes at the selected point, hence identically by the linear scalar equation. No cubic first transverse term is possible at a right angle. Vanishing transverse coefficients through degree three along the arc gives full jet vanishing to that order. The projection is not identically zero by the incident plane at infinity. The transport calculation only uses the common smooth jets, including all tangential derivatives, not analytic extension across the walls.

It follows that $H_\phi,H_{\rho\phi},H_{\rho\rho}$ are real at the point. Because $H_{\rho\phi}=(C'/C)H_\phi$, we have $H_\phi=0$, so $\psi'(\phi_0)=0$. Also $H_{\rho\rho}=C''/C'$. Since $\Im(C/C')\ne0$, (85) gives
\[
 R_0^2=L-2,\qquad
 \Im H_{\rho\rho\rho}=-D'(R_0)\Im(C/C')\ne0 .                       \tag{86}
\]
In particular $l=1$ is already impossible. In physical coordinates the weak homogeneous quartic $G_4$ is nonzero, with
\[
      (G_4)_{xxxz}\ne0,\qquad (G_4)_{xxyz}=0.                       \tag{87}
\]
The second equality follows because $H_\phi(\rho,\phi_0)=0$ identically as a function of $\rho$ in the formula (84), including its endpoint jets. In Cartesian derivatives at the radial ray one uses $\partial_y=\rho^{-1}\partial_\phi$ on that ray before differentiating $x$.

Both leading polynomials use only the normal plane because the lower transverse coefficients vanish along the seam. They are harmonic there and vanish along the two same orthogonal rays. Write them in a complex normal coordinate $\xi$ as
\[
             F_2=\Re(c\xi^2),\qquad G_4=b\Im(c^2\xi^4)
\]
with $c\ne0$, $b$ real nonzero. Indeed the harmonic quartics vanishing along those two rays form exactly the real span of the indicated polynomial. The real and imaginary parts of $\xi$ are equally scaled orthogonal linear coordinates on the normal plane. We can set $\xi_z=1$ by complex rescaling since $(F_2)_{xz}=1$. Now $\Re(c\xi_y)=0$ by $H_\phi=0$. Write $c\xi_y=i\lambda$, $\lambda$ real. By (87),
\[
            0=\Im(c^2\xi_x^2\xi_y)=\lambda\Re(c\xi_x^2).
\]
The second factor is nonzero by the graph property. Thus $\xi_y=0$ and the seam tangent is the horizontal azimuthal direction. In particular the proof must handle contact with the equatorial plane, not just an ordinary crossing of that plane.

## 3. Ruling out an arbitrarily flat departure from the equator

Write
\[
      F_2=A(x^2-z^2)+xz,\quad A\ne0,\qquad
      G_4=b_1\Im\{(A-i/2)^2(x+iz)^4\}.
\]
Thus $(G_4)_{xxxz}=24b_1(A^2-1/4)\ne0$, $(G_4)_{xxzz}=24b_1 A$. Denote a nearby seam point by $(R_0+\delta,\phi_s,t)$ in cylindrical coordinates and put $\rho_s=R_0+\delta$. Suppose there is a sequence of such points with $t\ne0$ converging to the selected point. There is no prescribed order of tangency.

At the horizontal projections $(\rho_s,\phi_s,0)$ use the right-hand formula $I+C\psi$ of (84) to evaluate $H$ and its derivatives. The following estimates hold there:
\[
\begin{split}
 \Re H&=2At+o(|t|),\qquad \Im H=O(|t|^3),\\
 \Im H_\rho&=O(t^2),\qquad
 \Im H_{\rho\rho}=-(G_4)_{xxzz}\,t+o(|t|).                         \tag{88}
\end{split}
\]
They follow by Taylor expansion in $z$ from the nearby seam point: the true gradient vanishes there, the weak projected field vanishes through order three, and the second and fourth derivatives converge to the indicated derivatives at the selected point. Radial directions at $\phi_s$ converge to $e_x$.

For precision the horizontal projections could be in the material. Use any smooth local extension of $U_A$ up to the finite differentiability order needed in these Taylor formulas, with the original smooth one-sided derivatives. Such an extension through a smooth graph is available also by finite linear combinations of normal reflections with weights matching the finitely many derivatives. At the equatorial own-wall endpoint on the ray $\phi_s$ its vertical derivative and all the needed radial derivatives agree with (84). The endpoint is within $O(|t|)$ of the horizontal projection by the smooth radial graph and $R_0>0$. Thus the difference between these Taylor evaluations and the formula, including derivatives through the second radial one, is $O(|t|^4)$ on using enough derivatives at the endpoint. This justifies (88) without using an equation inside the material.

Taking imaginary parts of $H_{\rho\rho}+4H_\rho/\rho+D(H-I)=0$ first gives $\delta=O(|t|)$, since $D$ has a simple zero at $R_0$ and $\Im I=-\Im(C/C')\ne0$ there. For fixed $\phi_0$, the functions $\Im H(\rho,\phi_0)$ and $\Im H_\rho(\rho,\phi_0)$ are respectively $O(|\delta|^3)$ and $O(\delta^2)$ by their derivatives at $R_0$. Subtract from (88). The two real functionals $q\mapsto\Im(C q),\Im(C'q)$ are uniformly independent near $R_0$ by the Wronskian. Consequently
\[
                   \psi(\phi_s)-\psi(\phi_0)=O(t^2).
\]
Comparing the real part of $H$ and the imaginary part of $H_{\rho\rho}$ with their expansions on the ray $\phi_0$ now yields
\[
       \frac{\delta}{t}\ \longrightarrow\
              2A,\qquad
       \frac{\delta}{t}\ \longrightarrow\
              -\frac{(G_4)_{xxzz}}{(G_4)_{xxxz}}
              =-\frac{A}{A^2-1/4}.                                  \tag{89}
\]
Equality would require $A^2=-1/4$, impossible. The argument works even for a departure flat to every order.

Therefore the local seam is in $z=0$. Along that arc $H=0$, $H_\rho$ remains nonzero and real and $H_{\rho\rho}$ is real by the same weak jet vanishing. Equation (85) forces $\rho=R_0$ there as well. Since $\phi$ varies on an interval, (84) forces the trigonometric polynomial $\psi$ to be constant. The odd harmonic is then zonal. Indeed the $M$-odd harmonic vanishes at the equator and its first latitude derivative is constant. Subtract any azimuthal rotation and apply angular Cauchy uniqueness for the difference (all normal derivatives follow from the angular eigenvalue equation). The [antipodal overlap obstruction](roots-parity.md) rules out this last case. Its equatorial hypothesis holds: if all antipodal equatorial radii agreed then the single regular seam on the direction sphere would contain that entire equator, and hence equal it, despite containing both poles.

This proves the assertion. In particular the obstruction tests a parity sector without controlling the other sector, at an actual material surface. It leaves a single odd degree with an untwisted equatorial meeting unclassified by this argument. Several or infinitely many odd degrees can also defeat the common radial ODE (85); the conclusion cannot be passed to them by truncating an actual field.
