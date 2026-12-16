# N180. Positive transport on the exact half-period grid and its two radiating endpoints

Work with physical three-dimensional volume and area in this note. The fields and obstacles are axial. Let $L=\pi/k$ and use a height $t$ for which both horizontal faces of $I_t=\{t<z<t+L\}$ intersect all walls transversely, if at all. Write $\eta=\sin k(z-t)$, $G_D^t=I_t\setminus\overline D$. Zero extensions of a hard total and its demodulation are indicated by superscript 0. For transverse integrals below, AC denotes the limit of the $R$-truncated disk integrals averaged over $T<R<2T$ as $T\to\infty$. Full differences are taken with the same truncation.

## The logarithmic solution

If a body $D$ intersects the open slab there is a unique real rotationally invariant $H_D$ solving
\[
 (\Delta+k^2)H_D=0\text{ in }G_D^t,\qquad H_D=0\text{ on all its boundaries},\qquad
 H_D=(\log\rho+c_D)\eta+O(e^{-b\rho})\quad(\rho\to\infty)
 \tag{1}
\]
for some real constant $c_D$ and some $b>0$, also with first derivatives of the remainder. Use local finite energy up to the wall and faces. It vanishes on bounded components and is strictly positive on the unbounded component. Extend it by zero through material. Let $g_D^-,g_D^+$ be the inward derivatives from bottom and top faces respectively, extended by zero, so they are nonnegative and equal $k(\log\rho+c_D)$ up to exponential decay remotely.

Here is a construction. Cut at any fixed $R_0$ beyond the body. Write the outer cylinder values in $\sin(nk(z-t))$. For $n=1$ extend as the trace coefficient plus $\log(\rho/R_0)$ times the first mode. For $n\ge2$ use the decaying radial factors normalized at $R_0$,
$K_0(\gamma_n\rho)/K_0(\gamma_n R_0)$ with $\gamma_n=k\sqrt{n^2-1}$. The negative radial derivative of the latter factors at $R_0$ is positive of order $n$. These facts and exponential convergence through first derivatives at large $\rho$ follow directly from
$K_0(v)=\int_0^\infty e^{-v\cosh u}du$, by separating $u\le1$ and $u>1$ and differentiating. Solve on the bounded cut domain with zero physical and planar traces. The form $\int(|\nabla h|^2-k^2|h|^2)$ augmented by the nonnegative higher mode boundary form just described has right side given by the flux $\eta/R_0$ on the cylinder. The trace form is continuous by the $H^1$ trace theorem with zero traces on the adjacent faces (equivalently use odd reflection and the sine Fourier series in the empty collar). Even the volume form is coercive on this fixed domain. Indeed after zero extension through the material, the one-dimensional Dirichlet inequality in $z$ makes it nonnegative, with null functions only constant multiples of $\eta$ on the full cylinder. These vanish on an open volume and hence vanish everywhere. Compact $H^1$ to $L^2$ embedding then gives coercivity by contradiction. This proves existence and uniqueness by the form equation and the exterior extension. On bounded components the same coercivity applies with zero lateral data. The outer profile is positive on sufficiently distant full lateral faces by the first derivative bound up to both ends. Testing with the negative part in a truncation proves nonnegativity, and the local strong principle gives strictness. All integrated Green formulas below can be used in the weak sense. For the usual face integrals, the normal derivatives are locally integrable up to transverse rims. For example the rims are convex dihedral corners of the fluid slab locally, with opening strictly less than $\pi$. Alternatively the extension by zero of a nonnegative Dirichlet solution has nonnegative distributional $(\Delta+k^2)$, by testing with a smooth nonnegative function times $\min(1,H_D/\epsilon)$ and taking the limit. This is a locally finite positive measure supported on the boundary, equal to the inward derivatives on the open faces and wall. There is no rim charge, by local $H^{-1}$ membership and the vanishing $H^1$ capacity of finite smooth curves in three dimensions (logarithmic distance cutoffs).

If both $A$ and $B$ intersect the slab, strict nesting gives, on the extensions,
\[
 H_A\ge H_B,\qquad
 \pi L(c_A-c_B)=\int_{\partial B\cap I_t} H_A\,\partial_{\nu_B}H_B\,dS>0 . \tag{2}
\]
Indeed Green's formula in $G_B^t$ first gives the equality without any ordering assumption, since the two equal logarithmic terms cancel in the Wronskian. A positive area exposed part of $B$ facing the unbounded slab component exists, by taking an outermost point of an ordinary horizontal slice through its material and varying the height slightly. That part lies in the unbounded component for $A$. Positivity and the boundary lemma therefore give the strict sign. Now $H_A-H_B\ge0$ on distant cylinders and on the entire boundary of $G_B^t$ within them. Apply the negative-part argument. The inequality is strict in the unbounded component for $B$, giving $g_A^\pm>g_B^\pm$ on its open planar faces. In particular there is no assumption that every fluid component between the two planes is accessible from the sides.

## What a single calibrated plane supplies

For the actual plane experiment, including the possibility of a smooth angular correction in the countertest, write $w_D=e^{-ikz}U_D$. For each obstacle intersecting the slab one has
\[
 {\rm AC}\int_{\mathbb R^2}
 \{g_D^- w_D^0(x_\perp,t)-g_D^+ w_D^0(x_\perp,t+L)\}\,dx_\perp
 =i\pi L.                                                        \tag{3}
\]
To see this use the bilinear flux of $H_D\nabla U_D-U_D\nabla H_D$ on a truncation. Both traces vanish on the hard boundary. The two planar contributions give the left side before averaging times $e^{ikt}$. The incident lateral term equals
$-2\pi\int_t^{t+L}\eta e^{ikz}dz=-i\pi L e^{ikt}$. For either smooth spherical branch the remaining terms are constants times $e^{\pm ikR}\log R$ and $e^{\pm ikR}$ plus $o(1)$, whose averages vanish. This also verifies that the AC convention is on the indicated combination. A separate absolutely convergent integral of either full plane term is not intended.

## A simultaneous transport with positive weights

Set
\[
 h_t^\pm=\frac{g_A^\pm-g_B^\pm}{k(c_A-c_B)}
          \quad\text{if }A\cap I_t\ne\varnothing ,
 \qquad
 h_t^\pm=1\quad\text{otherwise}.
\]
They are nonnegative with $h_t^\pm-1$ exponentially small at large radius, strictly positive on both remote planar parts, and use only the actual geometries. At a genuine match,
\[
 {\rm AC}\int_{\mathbb R^2}
 \{h_t^- w_A^0(x_\perp,t)-h_t^+ w_A^0(x_\perp,t+L)\}\,dx_\perp=0.     \tag{4}
\]
Indeed on either face $g_B^\pm w_A^0=g_B^\pm w_B^0$, even in bounded fluid pockets by the zero choice for $g_B$. Subtract (3). If the open slab misses $A$ use instead the exact free solution $\eta$ there and its two equal inward derivatives $k$. Its lateral plane term vanishes and the same averaging deals with the spherical branches. This gives (4) also in the latter case.

For a single pure total let
\[
 Z_A(z)={\rm AC}\int_{\mathbb R^2}(w_A^0(x_\perp,z)-1)\,dx_\perp .
\]
This exists by the differentiable spherical expansion through two correction orders on the remote transverse planes, with convergent oscillatory integrals of order $1/\rho$ after the leading oscillation. Above and below the entire obstacle, respectively,
\[
 Z_A(z)=\frac{i}{2k}F_A(d),\qquad
 Z_A(z)=\frac{i}{2k}e^{-2ikz}F_A(-d).                              \tag{5}
\]
For clarity use the outward layer convention $U_A-p=-S_A^+ q_A$, $F_A(\theta)=-\int e^{-ik\theta\cdot y}q_A\,dS_y$. Integration of $e^{ik|x-y|}/(4\pi |x-y|)$ over the whole horizontal plane gives $i e^{ik|z-y_z|}/(2k)$ under AC. In polar coordinates about $y_\perp$ the outer radius of each ray in the original disk is $R-\hat r\cdot y_\perp+O(R^{-1})$ uniformly for compact $y$, so the oscillatory upper endpoint has zero mean. This proves (5) including the signs. Thus for a grid $t_j=t+jL$ of regular heights,
\[
 \boxed{\displaystyle
 \sum_{j\in\mathbb Z}\int_{\mathbb R^2}
 \big[(h_{t_j}^--1)w_A^0(x_\perp,t_j)
        -(h_{t_j}^+-1)w_A^0(x_\perp,t_{j+1})\big]\,dx_\perp
 =\frac{i}{2k}\big[F_A(d)-e^{-2ikt}F_A(-d)\big].}                    \tag{6}
\]
Only finitely many summands are nonzero and each integral converges absolutely. Rearrange (4) as the successive differences of $Z_A$. The neighboring weights at a fixed face need not be equal. By the optical identity the mean over $t$ of the real part of the right side is strictly negative.

## Countertest

For a smooth angular superposition added to the unit atom, formula (3) has *exactly the same right side*. Its entire addition gives a function of height with period $L$ in the transverse AC integral after removal of the plane phase. This follows directly from the free $\eta$ argument for (4), with no obstacle in any slab, since it has only smooth spherical ends. Thus this addition cancels between the ends of the grid, and (6) still holds with the actual scattered pattern of that experiment. For a pure experiment the optical sign is exact. Positivity of $h_t^\pm$ does not impose a sign on either $h_t^\pm-1$ or on the weighted complex values of the physical field. No inconsistency with the two-wall match has yet been established.
