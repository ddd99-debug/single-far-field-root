# NCM36-04. Actual negative, zero and positive wall stream constants for pure axial illumination

This countertest concerns the **total** field $U$, not a freely chosen local solution or an extra illumination. Fix any $k>0$ and $d=e_z$ after rotation. For an axial material let $J=\Im(\bar U\nabla U)$ and extend it by zero through the material. In meridian coordinates use
\[
 \Psi(\rho,z)=\int_0^\rho rJ_z(r,z)\,dr,\qquad
 \Psi_z=-\rho J_\rho.
\]
The latter equality follows by integrating the divergence equation with the regular axis end. There is no surface current in this extension, since $U=0$ on the entire wall. Thus $\Psi$ is constant on a connected material and its complete boundary. It is normalized to zero on the axis. For the unit incident plane and the genuine outgoing scattered field, the wall constant for a legal axial toroidal body can be strictly negative, strictly positive or exactly zero. In fact the negative examples also have $J_z(0,0)<0$ in the central cavity. The examples use no restriction on the original $k$. They disprove a proposed rule that an off-axis physical wall has positive, or even nonzero, normalized total stream constant. They are single bodies, not a matched pair.

## 1. The two physical pressure phases

In scaled coordinates take the unit sphere $S$, wave number $x\in\{1/2,1\}$, and the same coefficient-one plane $e^{ixz}$. Denote the outward total pressures for the solid ball by $q_N,q_S$ at the north and south poles $N,S_-$ respectively. We will use
\[
 \operatorname{sgn}\Im(\bar q_S q_N)=+1\quad (x=1/2),\qquad
 \operatorname{sgn}\Im(\bar q_S q_N)=-1\quad(x=1).                         \tag{1}
\]
Here is a rational check. Put $H_\ell=x e^{-ix}h_\ell^{(1)}(x)$ for the spherical Hankel functions. Then
\[
 H_0=-i,\quad H_1=-1-i/x,\quad
 H_{\ell+1}=(2\ell+1)H_\ell/x-H_{\ell-1}.
\]
The pressure at pole $\sigma=\pm1$ equals $-i e^{-ix}\sum_{\ell\ge0}(2\ell+1)(i\sigma)^\ell/H_\ell$. Indeed the radial solution in each incident plane harmonic is
$j_\ell(xr)-j_\ell(x)h_\ell^{(1)}(xr)/h_\ell^{(1)}(x)$ and its derivative at 1 is $-i/(x h_\ell^{(1)}(x))$ by the Wronskian. For $\ell\ge1$ induction gives $|H_{\ell+1}|\ge2\ell |H_\ell|$, so the sum from $\ell=9$ on is bounded by $\sum_{\ell\ge9}(2\ell+1)/(2^{\ell-1}(\ell-1)!)<3\cdot10^{-6}$. The partial sums from 0 to 8, before the common unit factor, satisfy the following componentwise bounds by the displayed recurrence using only Gaussian rationals. Each component differs from the indicated decimal by $<0.001$.
\[
\begin{array}{c|cc}
 x&N&S_-\\ \hline
 1/2&-0.962+0.081i&1.339+1.227i\\
 1&-0.191-0.882i&2.366+1.429i
\end{array}
\]
These intervals already separate the two signs in (1).

## 2. Two holes and their exact weak equation

Remove two open chordal caps $C_N,C_S$ of radius $\epsilon$ from the sphere, leaving the closed band $\Sigma$. For this intermediate screen impose zero Dirichlet trace on $\Sigma$ and continuity of the field and derivative through the caps. This screen will be replaced by a smooth legal material. The trace space is
\[
 X_\epsilon=\{g\in H^{1/2}(S):g=0\ \text{a.e. on }\Sigma\}.
\]
Inside use the regular ball solution with trace $g$, which exists uniquely since $x<\pi$, the first positive Dirichlet wave number. Outside use the solid-ball scattering solution plus the outgoing solution with trace $g$. Write $\Lambda_i,\Lambda_e$ for the derivative operators of the trace solutions in the direction of increasing radius on either side. Equality of the derivatives on the holes in the variational sense is
\[
 \langle v,(\Lambda_i-\Lambda_e)g\rangle=\int_S\bar v q,\qquad v\in X_\epsilon,     \tag{2}
\]
where $q$ is the actual solid-ball pressure. This construction solves the weak screen problem also for tests whose traces extend up to the cap edges. In particular $g$ is the trace of the **total** field in the holes.

Let $M$ be the positive multiplier $2\ell+1$ on spherical harmonics, and $\|v\|_M^2=\langle v,Mv\rangle$. The difference $\Lambda_i-\Lambda_e-M$ is bounded on $L^2(S)$. In fact the diagonal entries of $\Lambda_i,\Lambda_e$ are respectively $x j'_\ell(x)/j_\ell(x)=\ell+O(1)$ and $x(h_\ell^{(1)})'(x)/h_\ell^{(1)}(x)=-\ell-1+O(1)$. The first estimate follows from the power series of $j_\ell$ with leading term $x^\ell/(2\ell+1)!!$ and relative remainder $O(1/(\ell+1))$, also after differentiating the normalized series. The second follows from $x h_{\ell-1}/h_\ell-(\ell+1)$ and the recurrence above. The norm of $M$ as a form is equivalent to the $H^{1/2}$ norm squared. By $H^{1/2}(S)\subset L^4(S)$ and the cap area bound,
\[
 \|v\|_2\le C\epsilon^{1/2}\|v\|_M,\qquad
 \|v\|_1\le C\epsilon^{3/2}\|v\|_M,\qquad v\in X_\epsilon.
\]
The error form is therefore of norm $O(\epsilon)$ in the $M$ norm. For small $\epsilon$, (2) has a unique solution with $\|g\|_M=O(\epsilon^{3/2})$ and $\|g\|_1=O(\epsilon^3)$.

Let $P_\epsilon$ send a forcing density to the solution in $X_\epsilon$ with the left side of (2) replaced by the $M$ form, and define
\[
 b_\pm=\mathbf1_{C_N}\pm\mathbf1_{C_S},\qquad
 m_\pm=\int_S b_\pm P_\epsilon b_\pm .
\]
Reflection in the equator preserves the form, so the mixed moments vanish. Both $m_\pm$ are real and comparable to $\epsilon^3$. The upper bound follows by the preceding $L^1$ estimate. For the lower bound use
$m_\pm=\sup_{v\ne0}|\int b_\pm v|^2/\|v\|_M^2$ over $X_\epsilon$. A fixed nonnegative smooth bump of diameter proportional to $\epsilon$ supported inside the north cap has integral comparable to $\epsilon^2$ and squared $H^{1/2}$ norm $O(\epsilon)$, by the $L^2$ and $H^1$ interpolation bound in local coordinates.

Replacing $q$ by its polar constants and the left form by $M$ incurs error $O(\epsilon^{5/2})$ in $\|g\|_M$ by smoothness of $q$ and the error-form bound. The resulting moment errors are $O(\epsilon^4)$. Hence, writing $G_N=\int_{C_N}g$, $G_S=\int_{C_S}g$,
\[
 G_N+G_S=\tfrac12m_+(q_N+q_S)+O(\epsilon^4),\qquad
 G_N-G_S=\tfrac12m_-(q_N-q_S)+O(\epsilon^4).
\]
In particular
\[
 \Im(\bar G_S G_N)=\tfrac14 m_+m_- \Im(\bar q_S q_N)+O(\epsilon^7).           \tag{3}
\]
This avoids any assumption that the two aperture coefficients are equal or that coupling between the apertures can be dropped.

## 3. Flux through the central cross section

The real self-adjoint interior operator $\Lambda_i$ has a smooth kernel at separated arguments and
$K=\Lambda_i(S_-,N)<0$. To check the sign, the interior Poisson kernel with source at $N$ is nonnegative by approximation with nonnegative smooth data and the maximum principle below the first eigenvalue. The latter follows by testing the equation against the negative part. The kernel is positive at the center by the radial mean formula and is positive inside by the strong minimum principle, since it is superharmonic. It vanishes smoothly at $S_-$, so the outer derivative there is strictly negative by the boundary point lemma. Smoothness away from the source follows from Dirichlet Green function regularity.

The total $J_z$ flux $\Phi$ across the equatorial disk of the ball is minus the outward flux through the southern aperture by conservation on the lower half-ball. This statement holds for $g\in H^{1/2}$ in the sense of the dual trace pairing. For example, multiply the interior equation by a smooth real cutoff of the lower half-ball times the conjugate field and take imaginary parts, passing to the equatorial limit in a collar where the solution is smooth up to the sphere. The contribution of the south-south block is real by self-adjointness. Thus
\[
 \Phi=-\Im\langle\mathbf1_{C_S}g,\Lambda_i(\mathbf1_{C_N}g)\rangle
      =-K\Im(\bar G_S G_N)+O(\epsilon^7).
\]
The two cap restrictions here are smooth cutoffs on the support of $g$. The error follows from smoothness of the separated kernel and $\|g\|_1=O(\epsilon^3)$. By (1) and (3) the equatorial flux has opposite strict signs at the two chosen wave numbers. Interior regularity and the spherical mean formulas also give
\[
 U(0)=(G_N+G_S)/(4\pi j_0(x)),\qquad
 U_z(0)=x(G_N-G_S+O(\epsilon^5))/(4\pi j_1(x)).
\]
Indeed the $\ell=1$ moment uses the polar cosine, which is $\pm1+O(\epsilon^2)$ in the caps. Therefore the central axial current has the same strict sign, since $j_0,j_1>0$ on $[1/2,1]$.

## 4. Passing to a genuine smooth material

Fix an $\epsilon$ small enough for both strict signs. With $c_0=1-\epsilon^2/2$, $r=|X|$ and $\mu=z/r$ take for small $\delta>0$
\[
 D_\delta=\{(r,\mu): ((r-1)/\delta)^2+(\mu/c_0)^2<1\}
\]
rotated about the axis. These are open connected solid tori with connected smooth embedded full boundary, connected own exterior and positive clearance from the axis. Their closures decrease to the closed screen. The screen field is the strong $H^1$ limit on each fixed enclosing ball of the genuine total scattering fields extended by zero in $D_\delta$. Here are details sufficient for the limit on the ball of radius $3/2$.

Use the variational exterior problem with the exact outgoing DtN operator on this outer sphere, moving its action on the fixed incident field to the right side. The subspaces $V_\delta$ of $H^1$ functions vanishing in $D_\delta$ increase as $\delta$ decreases. Their union is dense in $V_0$ of functions with trace zero on $\Sigma$. For density first truncate to bounded real and imaginary parts. Cut off near the two smooth edge circles by a function zero at distances $\le a^2$ and one at distances $\ge a$ with logarithmic interpolation. Its squared gradient has integral $O(1/|\log a|)$ in tubular coordinates, so this approximation is strong in $H^1$. Away from the edges the zero trace permits a further cutoff in a thin two-sided normal collar. The cost of the derivative in that cutoff is controlled by the integral of the squared normal derivative in a shrinking collar, by the one-dimensional zero-trace estimate. Local partitions of unity give approximation by functions zero on a neighborhood of the whole screen, each then belonging to $V_\delta$ for small $\delta$.

The weak form is bounded, and adding a fixed multiple of the $L^2$ inner product makes its real part coercive uniformly on the subspaces. Indeed the outgoing DtN eigenvalues at radius $3/2$ have real parts negative in high degree, of order $-\ell$, by the same Hankel recurrence at $3x/2\le3/2$. Any remaining finite trace term is controlled by the compact trace estimate. The volume term is $\int(|\nabla v|^2-x^2|v|^2)$. For fixed right side, unbounded $H^1$ norms would allow normalization to norm one, weak $H^1$ and strong $L^2$ convergence on a subsequence, and zero forcing in the limit. Testing first in the union gives a homogeneous solution in $V_0$, necessarily zero by (2) and uniqueness of the ball and exterior Dirichlet problems. Coercivity after the shift would then force convergence to zero in norm, a contradiction. With the uniform bound the same test argument identifies the weak limit as the screen field. Strong convergence follows by testing with the solution minus a strongly convergent sequence of approximants to that weak limit in $V_\delta$ and using shifted coercivity again. Interior smooth convergence near the center follows by the equation there.

In particular the zero-extended currents converge in $L^1$. At every $|z|\le1/3$ the circle on $r=1$ lies in the material, so the axial flux inside that circle is exactly $2\pi\Psi_{\Gamma_{D_\delta}}$. Average in the indicated $z$ interval and pass to the limit using $L^1$ convergence. The limiting flux is the same $\Phi$ on every such slice by conservation inside the screen and the zero band trace. Thus for sufficiently small **positive** $\delta$ both signs of the complete wall constant are realized at the two chosen wave numbers for the very same smooth body.

For that fixed body the field depends continuously on $x\in[1/2,1]$ in local $H^1$ by uniqueness and continuity of the bounded-ball variational operators. On the outer sphere norm continuity of DtN from $H^{1/2}$ to $H^{-1/2}$ follows by splitting off $-(\ell+1)/(3/2)$ with uniformly bounded remainder and using continuity of finitely many modes. Invertibility follows from the shifted coercivity, compact volume embedding and exterior uniqueness. The same slice average gives continuity of the wall constant. There is therefore an intermediate $x$ with wall constant exactly zero. Finally rescale each body by $x/k$ to achieve the originally prescribed $k$ with the same coefficient-one plane. The stream constant changes by the positive factor $x/k$ and the signs survive. The examples do not require a wall pressure phase choice or any assumption about vortices. They do not give two complete zero walls in a common exterior.
