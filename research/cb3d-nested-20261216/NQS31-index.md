# NQS31. The current pair, its projective coordinate, and a wall index with no pressure phase

This calculation uses the true two outgoing derivatives of N223. Use the positive meridian orientation $d\rho\wedge dz$. Write $J_0(a,b)=(-b,a)$, $D=\partial_\rho-i\partial_z$, $\bar D=\partial_\rho+i\partial_z$. Keep $Y=u_\rho$, $v=u_z-iku$, $T,V,K,H$ of N223, with all periods retained. In this note set
\[
 F=\sqrt\rho\,(Y+i v),\qquad G=\sqrt\rho\,(Y-i v),\qquad
 E=\rho(|Y|^2+|v|^2),\qquad W=T-V,\qquad d=1/\rho.
\]
The symbols $F,W$ in this note do not denote the far amplitude or the determinant of N29. The normalizations satisfy $D F=(k-d/2)G,\ \bar D G=-(k+d/2)F$ by N17. Define the two-vector and its connection by
\[
   Z=(\bar G,F)^t,\qquad
   \mathcal A=\Im(Z^\dagger dZ)/(2E).
\]
The differential $dZ$ here and below is distinguished from the scalar radial weight $d$. We use the projective coordinate $\eta=F/\bar G$, changing chart at poles. Put
\[
 b=\frac{|F|^2-|G|^2}{2E}=-\frac{2K}{E},\quad
 \lambda=\log|F/G|,\quad \phi=\arg(FG),\quad\theta=\arg(F\bar G).
\]
Phases and logarithms are only local where defined. The functions $b,\mathcal A$, and the oriented density $\mathcal J$ below do not require a choice of those phases or of the current periods.

## 1. Relations to the square and stress identities

Let $\mathcal T$ denote the **tensor** of N71. A direct link to the two streams is
\[
 \nabla W=(kE-dK)e_\rho-\mathcal T e_\rho/2,\qquad
 \Delta_2 W=k\,\partial_\rho E-d\,\partial_\rho K.                    \tag{1}
\]
In fact with the complex convention for a vector $(f,g)\leftrightarrow f+ig$ and $Q=\bar G\bar D F-F\bar D\bar G$, expansion in $Y,v$ gives $4\bar D W=2kE-2dK-Q$. The trace and traceless entries of N71 give the first assertion and $\operatorname{div}\mathcal T=(2d^2K,0)$ gives the second. Equivalently on $FG\ne0$
\[
   2\,\frac{\bar D W}{\bar D H}
             =-i\,\partial_z\log(F/\bar G)=\phi_z-i\lambda_z,\qquad
   \det D(H,W)=-\tfrac12|\nabla H|^2\lambda_z .                       \tag{2}
\]
Here $\bar D H=F\bar G$ and the first formula follows also from $D\log(F/\bar G)=(2kE-2dK)/(F\bar G)$ and $\bar D\log(F/\bar G)=Q/(F\bar G)$. In particular the Jacobian of these streams measures a longitudinal derivative of the projective modulus.

For $L=K+\xi T+\xi^{-1}V$ in N223 the exact right side after normalization is
\[
 2K\Delta_2 L=|\nabla L|^2-
 \left|(1+\xi)\nabla T-(1+\xi^{-1})\nabla V-(kE-dK)e_\rho\right|^2
                        -(4k^2-d^2)K^2 .                            \tag{3}
\]
To check it use $l/t=\xi$ in (1) of N223. One has $\rho A=-T_z+kt\rho\Re(\bar Y v)$, $\rho B=T_\rho-kt\rho|Y|^2$, $\rho C=-V_\rho-kl\rho|v|^2$, $\rho D_{\rm there}=-V_z+kl\rho\Re(\bar Y v)$. Thus the subtracted pair is exactly the vector in (3) up to rotation and reflection. Formula (3) uses no sign assumption on $K$.

The projective density has its own square identity
\[
 \begin{split}
 2d\mathcal A&=\mathcal J\,d\rho\wedge dz=db\wedge d\phi,\\
 \mathcal J&=\left(k+\frac b{2\rho}\right)^2-
     \frac{|\bar D\eta|^2}{(1+|\eta|^2)^2},\\
 2\mathcal A&=-J_0\left(\nabla\log E+\frac{\nabla H}{\rho E}\right)
                      \quad\text{as vector components}.              \tag{4}
 \end{split}
\]
Indeed $2\mathcal A=d\theta+b\,d\phi$ on regular phase charts. The derivative $D\eta=((k-d/2)|G|^2+(k+d/2)|F|^2)/\bar G^2$ has normalized modulus $|k+db/2|$. The difference between its squared normalized modulus and that for $\bar D\eta$ is $4\det D(\Re\eta,\Im\eta)/(1+|\eta|^2)^2$, which equals the asserted Jacobian. Use the reciprocal coordinate at a pole. For the last identity let $M=|\nabla H|$, $n=\nabla H/M$ and $C=2k\cosh\lambda+d\sinh\lambda$. Then
\[
 D(\lambda+i\phi)=C\bar n,\qquad
 D(\log M+i\theta)=-C_\lambda\bar n
\]
in complex notation. Consequently $\nabla\phi=J_0(Cn-\nabla\lambda)$ and $\nabla\theta=-J_0(\nabla\log M+C_\lambda n)$. Now $E=M\cosh\lambda,\ b=\tanh\lambda$ and $C_\lambda-bC=d/\cosh\lambda$. This proves (4). Identities free of chart denominators extend through the separate zeros of $F,G$ by continuity. Common zeros require the local analysis below.

## 2. Local singularities, including nonanalytic true walls

It is convenient to omit the positive scalar $\sqrt\rho$ in $Z$ when taking the connection. At ordinary positive-radius points with $Y=v=0$, subtract the constant multiple of $p$ having the value of $u$ there. The resulting solution has vanishing first derivatives and leading homogeneous term of degree $m\ge2$. In local coordinates $\zeta=(\rho-\rho_*)+i(z-z_*)$ this term is $a\zeta^m+c\bar\zeta^m$ since the principal Laplacian annihilates it. Subtraction does not change either derivative field. Thus $Z/\sqrt\rho$ has leading term $2m(\bar a,c)^t\bar\zeta^{m-1}$. The coefficient vector is nonzero. Such a zero is isolated and a clockwise small circle contributes $2\pi(m-1)$ in the limit to $\int\mathcal A$. The projective sphere coordinate has bounded first derivatives there off the center, since factoring out the common anti-holomorphic power leaves a nonzero constant vector plus $O(|\zeta|)$ with bounded first derivatives. The density $\mathcal J$ is locally integrable.

At a positive-radius pressure zero on a wall the same leading form holds one-sided for $u$ itself, now vanishing on the tangent line. The normal derivative has order $m-1$ along the wall because a nonzero homogeneous planar harmonic polynomial vanishing on that line has nonzero normal derivative there away from the origin. The indented clockwise arc contributes $\pi(m-1)$.

For completeness finite order at a smooth wall follows by an elementary local frequency argument. Take a nontrivial real quadrature $f$ and make $e^{kt}f$ harmonic in one extra variable $t$ in the fluid times the real line. In smooth normal coordinates near the wall the equation is $\operatorname{div}(A\nabla g)=0$ with a symmetric smooth uniformly elliptic matrix, identity at the center after orthonormal coordinates. The normal and tangential cross entries vanish in normal coordinates. Odd reflection of the zero trace and even reflection of the coefficients give a weak solution on the full ball with Lipschitz matrix. In dimension $N=4$ put
\[
 \mu=A X\cdot X/|X|^2,\quad P=A X/\mu,\quad
 H_f(r)=\int_{\partial B_r}\mu g^2,\qquad
 D_f(r)=\int_{B_r}A\nabla g\cdot\nabla g.
\]
Here $\mu=1+O(r)$, $\nabla\mu=O(1)$, $P=X+O(r^2)$, $\nabla P=I+O(r)$ and $P\cdot\nu=r$. By integration by parts $D_f=\int_{\partial B_r}g A\nabla g\cdot\nu$. Differentiation of the surface integral gives
\[
 H_f'=(N-1)H_f/r+2D_f+O(H_f).
\]
In this step the difference between $A\nabla g\cdot\nu$ and $\mu g_r$ is tangential with vector coefficient $O(r)$ and tangential divergence $O(1)$, so apply tangential integration by parts to $g^2$. The divergence of
$P(A\nabla g\cdot\nabla g)-2(P\cdot\nabla g)A\nabla g$
is $(N-2)A\nabla g\cdot\nabla g+O(r)|\nabla g|^2$ by cancellation of second derivatives. Its boundary integral gives
\[
 D_f'=(N-2)D_f/r+
      2\int_{\partial B_r}(A\nabla g\cdot\nu)^2/\mu +O(D_f).
\]
These operations hold for almost every radius, also by integrating separately in the two reflected halves where the common fluxes cancel. Both $D_f,H_f$ are positive on small balls since otherwise the solution vanishes on an open piece by the zero trace and energy identity, contrary to interior analytic continuation. By Cauchy–Schwarz the logarithmic derivative of $rD_f/H_f$ is bounded below by a fixed negative constant. This frequency is therefore bounded above at small radii. The displayed logarithmic derivative of $H_f$ implies a power lower bound on $H_f$ as $r\downarrow0$, excluding infinite order. Taking the first nonvanishing Taylor term of the original complex solution on the smooth side is thus legitimate.

At a free axial point where $v=0$ use the same subtraction of a multiple of $p$, which also kills the radial first derivative by parity. The first nonzero homogeneous term is $a r^m P_m(\cos\vartheta)$ with $P_m$ the Legendre polynomial, $r,\vartheta$ local polar variables from $+z$. This follows by axisymmetry and the principal Laplacian, with the usual regular choice at the pole. The leading gradient in the meridian is $a r^{m-1}B(\vartheta)$ in the notation
\[
 B(\vartheta)=e^{i(\pi/2-\vartheta)}
       (mP_m(\cos\vartheta)-i\partial_\vartheta P_m(\cos\vartheta)).
\]
Here the real and imaginary components of $B$ multiply the same complex coefficient $a$. The vector in the connection therefore has the common scalar $r^{m-1}B$ times $(\bar a,a)^t$ at leading order. $B$ never vanishes by simplicity of the interior Legendre roots and the endpoint values; its argument changes by $(m-1)\pi$ on $0\le\vartheta\le\pi$. Indeed the second factor passes the $m$ successive quarter-turn pairs of the real polynomial with alternating sign derivative at its roots, with no additional turn in each half-plane of fixed real sign. The real zeros are simple and number $m$ by orthogonality to all lower-degree polynomials, which follows from the Rodrigues formula by integration by parts. The free-axis zero has order $m-1$ for $v$ and contributes $(m-1)\pi$ to the clockwise indentation. At a wall pole with zero pressure use the expansion of $u$ without subtraction. The horizontal tangent plane forces $P_m(0)=0$, hence $m$ odd. The pressure along the meridian has order $m-1$ by $P_m'(0)\ne0$. Either quarter of the angular path contributes $(m-1)\pi/2$ by reflection symmetry. All these indented terms use actual axis regularity. As at positive radius the polar expansions with nonzero angular leading factors give bounded projective derivatives and local integrability. Away from zeros the connection vanishes on the free axis since $Z/\sqrt\rho=(i\bar v,iv)^t$ there. The expansions also imply isolation on every compact set, including the one-sided points, unless $u$ is a constant plane multiple throughout the connected fluid; the latter is excluded by the walls and the true incidence.

## 3. Wall and shell formula

Write $\delta_D=1$ for a connected rotating obstacle meeting the axis and $\delta_D=0$ for the off-axis case. At an ordinary wall point $\nu=(\cos\psi,\sin\psi)$ and
\[
                  Z/\sqrt\rho=e^{i\psi}(\bar q,q)^t.
\]
Consequently $\mathcal A=d\psi$ there. The completed meridian has boundary turn $2\pi$ for a closed off-axis generator and $\pi$ on the right-hand generator meeting the axis, both with positive material orientation. The second statement follows by reflection to the closed simple smooth curve and symmetry of the two turns. This uses the two possible generator types from the connected smooth CB assumptions. Thus the pressure phase contributes nothing on ordinary arcs even if it has vortices elsewhere.

In the positive-radius meridian of the strict shell let $N_i,N_w,N_a,N_c$ be sums of the just-computed orders at interior common zeros, ordinary wall zeros of $q$, free-axis zeros of $v$ and wall-axis corner zeros of $q$, respectively. Both walls are counted in $N_w,N_c$. Stokes' theorem applied to (4) on the indented shell gives
\[
  \boxed{\displaystyle
  \int_{\rm shell}\mathcal J\,d\rho\,dz
     =2\pi(\delta_A-\delta_B)+4\pi N_i+
                2\pi(N_w+N_a)+\pi N_c .}                           \tag{5}
\]
An inner wall zero does not change the sign of its indentation: the retained domain is on the opposite side but the arc about the deleted point remains clockwise. Formula (5) gives a nonnegative total if the two wall types agree. For an off-axis $A$ and axis-meeting $B$ the constant is $-2\pi$. The formula uses neither a single-valued pressure phase nor a single-valued primitive $T,V,H$.
