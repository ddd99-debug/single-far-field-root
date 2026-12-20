# A real pole by conversion between two modes in a long hidden chamber

HM author proof. The question here is whether the homogeneous part (O2) of the pure-incident test can have an actual real pole. We solve a three-dimensional limiting problem with a straight sleeve first. The solution of this problem uses **all transverse modes**. Its passage to finite smooth bodies and the separate test of (O4) are addressed in companion files. The symbol $k$ below is a dimensionless frequency variable. A successful finite frequency can be scaled to any preassigned physical frequency. No incident wave is selected by this spectral calculation.

## 1. Straight sleeve and assertion

Let $D$ be the unit disk in $u=(y,z)$ and consider the open union of the negative half-space and the chamber over $D$ up to the graph
$$
                  x=H+\ell+t h(u).
$$
Include the joining aperture $D$ at $x=0$. Here $\ell>0$ is fixed, $H$ is a large finite length, $t$ a small real parameter and $h$ a smooth real radial function compactly supported in $D$. Use the outgoing homogeneous equation $(\Delta+k^2)V=0$ in this union, zero Dirichlet values on the free plane outside $\bar D$ and the vertical side, and on the terminal cap the oblique condition of (O2)
$$
                    J\partial_\nu V=\operatorname{div}_u(t\nabla h\,V|_f).
                                                               \tag{L1}
$$
All are energy conditions at the edges, with the weak form obtained by subtracting the right side of (L1) in the boundary pairing in $du$. Near infinity use the outgoing solution after odd reflection at the free end. No boundary is placed on either internal cross-section.

Use the real normalized radial disk eigenfunctions $\phi_j$ of the Dirichlet Laplacian, eigenvalues $\rho_j^2$ increasing. Thus $\rho_j$ are the positive zeros of $J_0$. For $k$ near $\rho_2$ let
$$
 B=\sqrt{-\Delta_D-k^2},\qquad
 M=\left.\sqrt{-\Delta_{\mathbb R^2}-k^2-i0}\ {\rm Ext}_0\right|_D ,
                                                               \tag{L2}
$$
where $\Delta_D$ denotes the Dirichlet realization and the radical for a negative real argument is negative imaginary. Use outgoing continuation in $k$ for $M$ and the indicated channel variables below for $B$. We use the aperture coefficient
$$
        T=(M+B)^{-1}\big|_{k=\rho_2},\qquad T_{21}=(\phi_2,T\phi_1).
                                                               \tag{L3}
$$
Use ordinary coefficient notation with the real basis, so $T_{ij}=T_{ji}$.

**Proposition.** If $T_{21}\ne0$ and $h_{12}=\int_D h\phi_1\phi_2\ne0$, there are arbitrarily large finite $H$ and real $t_*\to0$ giving real poles $k_*>\rho_2$ tending to $\rho_2$ in the radial subspace. Near each selected pair there is exactly one pole curve in that subspace, $k=k(t)$, transverse to the real frequency axis as $t$ varies, with a one-dimensional complex kernel. In particular there are poles strictly above that axis. One may take $h$ a nonnegative smooth bump in a smaller disk about zero. The nonvanishing aperture condition concerns the unperturbed **open** end only.

## 2. Radiation and amplitude spaces

Put
$$
 k=(\rho_2^2+\gamma^2)^{1/2},\quad
 b_1=-i\beta=-i(\rho_2^2-\rho_1^2+\gamma^2)^{1/2},\qquad b_2=-i\gamma,\qquad
 b_j=\sqrt{\rho_j^2-k^2}\ (j>2).
$$
All branches are analytic near $\gamma=0$, positive square roots for the unmultiplied radicals at zero. Write $B=\operatorname{diag}b_j$. At real positive small $\gamma$ these are the physical branches. At the radial interface use $X$ with norm squared $\sum \rho_j |a_j|^2$, and $X'$ with reciprocal weights. This is the trace space at the end of a finite cylinder with zero Dirichlet side. Indeed minimizing the energy of the separated modes on a unit collar gives $\rho_j\tanh\rho_j$ as the coefficient for each free opposite end, and the exponentially decaying extensions give a right inverse. Extension by zero also gives a half-space trace: reflect a cylinder lifting across its base and extend by zero on the sides. Thus the Fourier operator in (L2) maps $X$ boundedly to $X'$ at real $k$.

The half-space map is the physical outward derivative at $x=0$ for the negative-side Dirichlet problem. For positive imaginary $k$ this follows by Fourier transform in $u$, with factor $e^{x\sqrt{|\xi|^2-k^2}}$. For real positive $k$ take the limit. In detail the solution at $x<0$ for smooth compact Dirichlet data is minus the outward source derivative of the reflected Dirichlet Green function, integrated against the data. The kernel is the double layer with free kernel $e^{ik|X|}/(4\pi |X|)$ and image, hence outgoing on odd extension at the far end. It has the same boundary limit by the truncated outgoing inverse with Dirichlet plane (odd spherical map and Fredholm uniqueness as in oblique.md). The Fourier pairing converges by domination. Density gives the statement on $X$ by approximation by finite disk sums and then smooth compact data in $H^1_0(D)$ for those sums. The truncated inverse gives analytic continuation near $\rho_2$ by the operator inverse series. On the physical real axis, with the inner product conjugating the first input, $\Re (g,Mg)\ge0$ and $\Im (g,Mg)<0$ for $g\ne0$. The latter follows from positivity of the propagating weight on the open Fourier disk and uniqueness for the entire Fourier transform of compactly supported data.

At $\gamma=0$ the diagonal $B$ controls the real energy of all modes above the first two. Adding a finite positive diagonal on the first two gives coercivity for $M+B$, and the strict imaginary inequality gives injectivity before the addition. Thus $M+B:X\to X'$ is invertible at zero and analytically nearby. Denote its continued inverse by $T(\gamma)$, with $T=T(0)$. The reflection map at the aperture for an incident waveguide amplitude $w$ is
$$
           R(\gamma)=(M+B)^{-1}(B-M)=-1_{\rm op}+2T(\gamma) B.
                                                               \tag{L4}
$$
Indeed the value on the cylinder is $e^{-Bx}a+e^{Bx}w$ near the aperture, so $M(a+w)=B(w-a)$. The growing exponentials here are used only for data already propagated through the sleeve or finite incoming sums. Formula (L4) is a bounded operator on all $X$. Denote the threshold constants by
$$
 b=b_1(0),\quad r=-1+2b T_{11},\quad s=2b T_{21},\quad
                   d=-2iT_{22},\quad w_0=-2iT_{12}.
$$
We have
$$
 R_{11}=r+O(\gamma),\quad R_{21}=s+O(\gamma),\quad
 R_{12}=\gamma w_0+O(\gamma^2),\quad R_{22}=-1+\gamma d+O(\gamma^2).
$$
Moreover $|r|<1$. At threshold put $a=R(0)\phi_1$. Then $g=a+\phi_1\ne0$ since $(M+B)g=2b\phi_1$. Taking imaginary parts in $(g,Mg)=(g,B(\phi_1-a))$ gives $-\beta(0)(1-|r|^2)<0$. Also $\Re d=2\Im T_{22}>0$ by testing $(M+B)g=\phi_2$ against $g$ at threshold.

## 3. Reflection at the cap

The correct reflection at the cap is different from that for an ordinary Dirichlet guide. Set the local axial variable $\sigma=x-H$, with top at $\sigma=\ell+t h$. First let $S$ denote the reflection for a field $U$ with **Dirichlet** side and cap, incoming $e^{-B\sigma}a$ and reflected $e^{B\sigma}S a$. To define this independently of convergence of incoming series, solve in the truncated cap $0<\sigma<\ell+t h$ with condition
$$
                  (-\partial_\sigma+B)U|_0=2Ba .
$$
This defines a bounded reflection $S a=U|_0-a$ analytic near $(\gamma,t)=(0,0)$ by a smooth vertical pullback fixed near zero. In fact at $t=0$ the homogeneous modes satisfying the end condition are multiples of $e^{b_j\sigma}$, constant when $b_j=0$, and cannot vanish at the top. The form has nonnegative boundary real part at the threshold and is coercive up to a compact volume term. This proves invertibility, also for arbitrary load in $X'$. The boundary trace of the inverse, denoted $N_t:X'\to X$, gives $S=-1_{\rm op}+2N_t B$.

For $V$ reflecting at this end the map near, but off, $\gamma=0$ is
$$
        P=-B S B^{-1}=1_{\rm op}-2B N_t .                        \tag{L5}
$$
Take the vertical derivative of the Dirichlet field. It satisfies (L1) by (O1) since the trace of the primitive is zero on the cap. On the vertical side it is Dirichlet. At the top junction the primitive has $H^2$ regularity by odd reflection across the horizontal cap near the side and Dirichlet regularity on the extended smooth side. Thus its derivative is an energy solution there. Conversely integrate $V$ from the top with zero value for $U$ there. The resulting primitive is locally $H^1$ to all faces and zero on the vertical side by the vertical integral and side trace. The Helmholtz residual has zero vertical derivative and vanishes on the open top by (O1) and (L1), hence vanishes throughout. For regularity on compact open cap patches, flatten the graph and take tangential difference quotients with a cutoff. The boundary drift in the weak oblique equation has real part of order zero after integration by parts, bounded by an arbitrarily small fraction of the energy plus a volume bound. The coefficient commutators pair first-order tangential operators on known $H^{1/2}$ traces with the energy test in $H^{1/2}$. This bounds one further tangential derivative in $H^1$, and the equation recovers the normal second derivative. Iteration gives the asserted regularity. Alternatively (O1) follows in distributions by the translated-graph proof of oblique.md. In the straight section of the sleeve the separated ODE and invertibility of $B$ give the primitive's incident and reflected coefficients from those of $V$ by multiplication by $-B^{-1}$ and $B^{-1}$ respectively. This proves the converse for the fields on the artificial section below.

The apparent singularity of (L5) has disappeared. To check the map on $X$, at $t=0$ we have $P=e^{-2B\ell}$. For the difference $N_t-N_0$, the difference solution has homogeneous bottom condition and zero side in a fixed sleeve. Its coefficients are multiples of $e^{b_j\sigma}$ there. Its bounded local volume norm gives exponential decay of the bottom coefficients uniformly for high modes by considering a fixed positive subinterval of $\sigma$. Thus $B(N_t-N_0)$ is analytic and bounded $X\to X$, with the same bounds on any smaller closed parameter neighborhood. Analyticity follows by uniform convergence of finite-mode output projections.

The first variation at $t=0$ is
$$
              P'=-2 B e^{-B\ell} h e^{-B\ell}.                    \tag{L6}
$$
Indeed for each finite input the Dirichlet solution at the flat cap is $e^{-B\sigma}a-e^{B(\sigma-2\ell)}a$. Its Eulerian derivative has value $2h B e^{-B\ell}a$ at the cap and satisfies the homogeneous bottom condition. Differentiate the analytic pullback and subtract the derivative of the change of coordinates applied to the unperturbed smooth solution. Solving by separation gives $S'=2 e^{-B\ell}h B e^{-B\ell}$ and hence (L6). The exponential estimates give the operator expansion with $O(t^2)$ remainder. By (L5), $P_{2j}(t)-P_{2j}(0)=O(\gamma t)$ for each fixed $j$. The outgoing derivative and its primitive reflect with different momentum factors.

## 4. Long sleeve and the entire tail

Let $E_H=e^{-BH}$. Work here with $\gamma\ne0$ sufficiently close to zero, so every pair of sleeve exponentials is independent. This includes the whole local neighborhood of each tuned point used below. An exact nonzero solution exists precisely when
$$
                     a=R E_H P E_H a,\quad 0\ne a\in X .          \tag{L7}
$$
In fact an outgoing coefficient $a$ at the aperture travels to the cap section, reflects there and travels back. For an energy solution the endpoint amplitudes are in $X$. Use the endpoint values to recover them for high modes via the matrix with both diagonal entries 1 and both off-diagonal entries $e^{-b_j H}$. Use the scalar ODE directly on the open sleeve for the finitely many remaining modes. Conversely the two traveling terms define an $H^1$ solution on the finite sleeve since $\int_0^H |e^{-b_j x}|^2dx\le C/\rho_j$ for high orders. The matching derivatives at both sections follow in $X'$ by the reflection equations, with incoming data exponentially smoothed by the sleeve. The side and plane are Dirichlet. There is no additional edge source.

Write $L=H+\ell$, $\zeta=e^{i\beta L}$ and $\eta=e^{i\gamma L}$. In the regime below $H\to\infty$, $|\gamma|+|t|=O(1/H)$, and the two exponentials stay bounded with bounded reciprocals. On the higher modes the norm of $E_H$ on $X$ is $O(e^{-cH})$. Therefore in the operator $R E_H P E_H$ the columns outside the first two have norm $O(e^{-cH})$ as one operator. Its remaining columns are bounded in all rows. The high block of (L7) is solvable by the norm series in terms of the first two amplitudes, with a bounded map. Substituting it gives the first two rows of $1_{\rm op}-R E_H P E_H$ on the first two columns up to an analytic $O(e^{-cH})$ error. The same estimate applies after omitting all high intermediate modes between $R$ and $E_H P$. This argument retains the actual high-mode contribution to $R$ itself in (L4).

For the two by two block of $E_H P E_H$ we obtain
$$
 \begin{pmatrix}
 \zeta^2(1-2t b h_{11})&-2t b h_{12}\zeta\eta\\
 0&\eta^2
 \end{pmatrix}+O(H^{-2}).
$$
Here $h_{ij}=\int_D\phi_i h\phi_j$. Take $|1-r\zeta^2|$ bounded below, as below. Solve for the first amplitude in terms of the second in the reduced rows. The scalar on the second amplitude is
$$
 \begin{split}
 D_*&=1+\eta^2-\gamma m(\zeta)\eta^2+
           t\frac{2b s h_{12}\zeta\eta}{1-r\zeta^2}+O(H^{-2}),\\
 m(\zeta)&=d+\frac{s w_0\zeta^2}{1-r\zeta^2}.
 \end{split}                                                      \tag{L8}
$$
Indeed the first amplitude for unit second amplitude is $(\gamma w_0\eta^2-2r t b h_{12}\zeta\eta)/(1-r\zeta^2)+O(H^{-2})$. The off-diagonal conversion in (L6) contributes at order $t$, exactly the order needed to compete with the loss at order $\gamma$. Replacing the cap by the ordinary unitary Dirichlet reflection for $V$ would give the wrong row.

## 5. Real parameters, transverse crossing

Choose $\zeta_*=e^{i\theta}$ on the unit circle with
$$
     \Re m(\zeta_*)>0,\qquad
     \Re g(\zeta_*)\ne0,\quad
     g(\zeta)=\frac{2i b s h_{12}\zeta}{1-r\zeta^2}.
$$
The first inequality holds on an open arc by the positive real part of the constant term and $|r|<1$. The second fails only at isolated points since $s h_{12}\ne0$, $g(0)=0$ and $g$ is holomorphic past that circle. Put $\epsilon=\epsilon_j>0$ so
$$
              L=\frac{\pi}{2\epsilon},\qquad
              \beta(\epsilon)L=2\pi j+\theta .
$$
For all large $j$ the unique small solution exists by strict monotonicity and tends to zero. Set $H=L-\ell$, $\gamma=\epsilon+\epsilon^2 u_*$ and $t=\epsilon v_*$. On each fixed bounded complex parameter set,
$$
 \eta=i e^{i\pi\epsilon u_*/2},\quad
 \zeta=\zeta_*+O(\epsilon^2),\qquad
 D_*/\epsilon=-i\pi u_*+m(\zeta_*)+g(\zeta_*)v_*+O(\epsilon).
                                                               \tag{L9}
$$
Analytic estimates on larger such sets give $C^1$ convergence on smaller ones. On real parameters the limit is a real-linear isomorphism plus a constant, with its unique zero at $v_*=-\Re m/\Re g\ne0$ and $u_*=\Im(m+g v_*)/\pi$. Take a fixed ball about this zero. Composition with the inverse linear part gives an invertible affine limit with derivative the identity, so the small perturbation has a unique zero in a smaller ball by contraction. It is simple in complex $u_*$, and the implicit curve $u_*(v_*)$ has slope tending to $g/(i\pi)$ with nonzero imaginary part. The change to $k$ has positive nonzero real derivative at this real root for every finite $j$. Thus real data give a true pole and also simple crossings to either open half-plane nearby. All estimates precede passage to a smooth legal housing.

This argument only seeks the auxiliary pole. In the radial experiment the primitive of this particular mode is radial and cannot equal a tangential plane. Finite-dimensionality and rotation also exclude that plane in the entire kernel including all azimuthal orders for radial smooth graphs. These facts are essential in using the construction as a physical test.
