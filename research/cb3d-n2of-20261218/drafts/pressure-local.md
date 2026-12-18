# Lemma L1. Infinite rank on the fixed outer wall

## statement
Consider a putative match in the question. Use $d=e_z$, the origin on the common axis, $u=U_A$ on the shell and its continuation to $G_A$, $q_D=\partial_{\nu_D}u$ with the material normal. Assume $q_B$ nowhere zero, and the smooth compact connected coaxial walls each meeting the axis at their poles. Put $E=\partial_z/k$ and $T=1+E^2$. The complex span of the functions
\[
             (E^{2j+1}T u)|_{\partial B},\qquad j=0,1,2,\ldots          \tag{L1}
\]
is infinite dimensional.

## proof
Put $R_A=\max_{\overline A}\rho$. There is an open meridian arc on B with $\rho>R_A$ by strict inclusion. The open meridian is a connected arc: locally the quotient is a smooth curve away from the axis, and at axis points a smooth invariant wall is a height graph over a transverse disk, giving one endpoint chart. The connected compact quotient with boundary is therefore an interval. On the open meridian the wall is analytic since u is analytic through B and at each point a real projection of u has nonzero normal derivative. The wall locally coincides with its regular zero curve. Neither $\rho$ nor z is constant on the meridian, by the poles. Thus we can shrink the arc to one with both coordinates strictly monotone.

Write $v=Tu$, $f(\mu)$ for the scattering amplitude in $e^{ikr}/r$ units. For each fixed $\rho>R_A$ the whole line is in $G_A$ and
\[
 \int_{\mathbb R} e^{-i\xi z}v(\rho,z)\,dz
 =2(1-\xi^2/k^2)K_0(\rho\sqrt{\xi^2-k^2})\, f(\xi/k),
 \qquad |\xi|>k,                                                    \tag{L2}
\]
where f is continued analytically, and $K_0(s)=\int_0^\infty e^{-s\cosh t}\,dt$ for $s>0$. We verify the identity including the frequency regime. The outgoing fundamental solution is $\Phi_k(x)=e^{ik|x|}/(4\pi|x|)$. Extending the Dirichlet total by zero across A gives the distributional source $q_A\,dS$ for $\Delta+k^2$, hence
$u=p-\int_{\partial A}\Phi_k(\cdot-y)q_A(y)\,dS_y$ outside A. Indeed adding the layer and subtracting p from the extended total gives an entire outgoing homogeneous solution, zero by uniqueness. It follows by azimuthal integration that
\[
 f(\mu)=-\frac1{4\pi}\int_{\partial A}
          e^{-ik\mu z_y} J_0(k\rho_y\sqrt{1-\mu^2})q_A(y)\,dS_y .
\]
The circle average $J_0(s)=(2\pi)^{-1}\int_0^{2\pi}e^{-is\cos\theta}d\theta$ is even entire, so f is entire and for $\mu=\xi/k$ in (L2) the Bessel factor becomes $I_0(\rho_y\sqrt{\xi^2-k^2})$, where $I_0(s)=J_0(is)$. Also $f\not\equiv0$ by Rellich uniqueness since p alone cannot satisfy the wall condition.

For fixed transverse distance $r>0$ the axial Fourier integral of $e^{ik\sqrt{r^2+z^2}}/\sqrt{r^2+z^2}$ at $\xi>k$ is $2K_0(r\lambda)$ with $\lambda=\sqrt{\xi^2-k^2}$. Substitute $z=r\sinh t$ and shift t by the real constant with hyperbolic tangent $k/\xi$, obtaining $\int_{\mathbb R}e^{-ir\lambda\sinh t}\,dt$. Move the contour down by $i\pi/2$. The vertical sides at $\pm M$ have modulus integral bounded by $\int_0^{\pi/2}e^{-r\lambda\cosh M\sin s}\,ds=O((r\lambda\cosh M)^{-1})$. The same answer holds at $\xi<-k$ by evenness. These improper integrals converge uniformly for transverse distances in a compact subset of $(0,\infty)$, also after bounded axial translations with their Fourier phase. This follows as well by integration by parts in the original tails where the phase derivative stays away from zero. The operator T kills p and multiplies the Fourier integral by $1-\xi^2/k^2$, since the kernel and its first derivative tend to zero. The T differentiated kernel is $O(|z|^{-2})$ for bounded r as $|z|\to\infty$ by direct differentiation, so the left side of (L2) is absolutely integrable.

For $\rho>\rho_y$, averaging $K_0(\lambda|x_\perp-y_\perp|)$ over the source azimuth gives $K_0(\lambda\rho) I_0(\lambda\rho_y)$. In fact as a function of the transverse source variable in $|y_\perp|<\rho$ the unaveraged kernel solves $(\Delta_\perp-\lambda^2)K=0$, by the radial equation $K_0''+K_0'/s-K_0=0$ obtained by integration of the derivative of $\sinh t\,e^{-s\cosh t}$. The regular circle average is determined by its central value by the radial equation, whose regular solution of value one is $I_0$ by the circle formula. Equivalently the analytic radial series is fixed recursively by its constant term. The average and the layer formula prove (L2).

Suppose now that (L1) has complex dimension at most d. Choose $d+2$ points $(\rho_l,z_l)$ on the chosen arc in order of increasing $\rho_l$. There are at least two independent complex relations on these evaluations annihilating every function (L1). By elimination choose two with distinct first nonzero indices r and s. For either relation with coefficients $\alpha_l$ the analytic function
\[
 \sum_l\alpha_l\big(v(\rho_l,z_l+t)-v(\rho_l,z_l-t)\big)
\]
has every Taylor coefficient zero at zero. It vanishes for all real t since all the lines are in the exterior. Fourier transform in t and (L2) yield for $\xi>k$
\[
 \sum_l\alpha_l K_0(\rho_l\lambda)
 \{e^{i\xi z_l}f(\xi/k)-e^{-i\xi z_l}f(-\xi/k)\}=0 .
\]
For $r'>r_0>0$, $K_0(r'\lambda)/K_0(r_0\lambda)\le e^{-(r'-r_0)\lambda}$ directly from the integral. Divide by each leading coefficient and its Bessel factor. For both $l=r,s$ this gives
\[
 |e^{i\xi z_l}f(\xi/k)-e^{-i\xi z_l}f(-\xi/k)|
 \le C e^{-\delta\lambda}(|f(\xi/k)|+|f(-\xi/k)|)
\]
with some $\delta>0$. The two-row determinant has modulus $2|\sin(\xi(z_r-z_s))|$. There are arbitrarily large intervals of frequencies in the sense of intervals escaping to infinity on which this sine has modulus at least $1/2$, since $z_r\ne z_s$. On these intervals the inverse matrix is uniformly bounded, forcing both values of f to vanish for sufficiently large frequencies. This contradicts analyticity and nonvanishing as a function. No information about the propagating frequencies is needed.

# Lemma L2. The fixed-spectrum shape tangent and its ordered derivatives

## statement
In addition assume that the axial Dirichlet spectrum on the shell has
$\lambda_1<\lambda_2=\lambda_3=k^2<\lambda_4$, the real and imaginary parts of u form a real basis $\phi_1,\phi_2$ there, and on the open inner meridian $q=q_A\ne0$, $\Im(\bar q\partial_\tau q)\ne0$. Fix any nonempty subarc with closure inside that meridian. Allow smooth axial normal velocities h on A compactly supported in this subarc, and keep B fixed. The tangent velocities retaining that exact double eigenvalue satisfy precisely
\[
 \int_{\partial A}h q_i q_j\,dS=0,\qquad 1\le i\le j\le2,\qquad
 q_i=\partial_{\nu_A}\phi_i .                                     \tag{L3}
\]
The three equations are independent. In finite smooth deformation families containing three transverse velocities they describe the tangent to the smooth tuned submanifold.

For any real linear combination S of $E^{2j+1}T$ define $H_S$ by entries $B(\phi_i,S\phi_j)$, where $B(a,b)=(4\pi)^{-1}\int(a\partial_\nu b-b\partial_\nu a)\,dS$ with the material normal on either wall. The matrix is symmetric. Choose smooth local frames extending the true basis on tuned deformations. Among all S with $H_S=0$ at the original pair the complex-valued differentials on (L3)
\[
                   h\longmapsto \delta (H_{S,11}-H_{S,22}+2i H_{S,12})[h] \tag{L4}
\]
have infinite real-dimensional span.

## proof
The shape derivatives can be obtained on any finite set of velocities by extending the normal graphs to smooth axial diffeomorphisms equal to the identity away from the inner wall. After unitary pullback by the square root of the volume Jacobian, the Dirichlet forms and hence their inverses are smooth in the parameters on a common space. More explicitly, the coefficients and density factors vary smoothly in bounded norms with their first spatial derivatives, and inversion of the uniformly coercive forms from $H^1_0$ to its dual is smooth by the local Neumann series. Restriction and embedding give smooth compact inverses on $L^2$. A contour around $k^{-2}$ gives a smooth two-dimensional projection. Project a fixed orthonormal basis and use Gram orthonormalization. The symmetric matrix of the inverse minus $k^{-2}I$ compressed to this frame vanishes precisely at the required doublet locally, since the other eigenvalues remain separated by norm continuity. Its derivative in an orthonormal basis $F_i$ is
\[
 -k^{-4}\int_{\partial A}h\,\partial_{\nu_A}F_i\,\partial_{\nu_A}F_j\,dS .
\]
Indeed the derivative of the Dirichlet form minus $k^2$ times mass on these eigenfunctions for velocity X is the integral of the divergence of
$X(\nabla F_i\cdot\nabla F_j-k^2F_iF_j)-(X\cdot\nabla F_i)\nabla F_j-(X\cdot\nabla F_j)\nabla F_i$.
Expansion uses the equations to cancel the second derivatives. The density terms from unitary pullback vanish by the eigen-equations. This divergence gives minus the shell normal velocity times the two shell derivatives. At A the velocity is $-h$. Inverse differentiation gives $-k^{-4}$, and frame derivatives drop out at the zero compression. Changing to the physical real basis preserves the kernel of this derivative. On the chosen arc $(q_1,q_2)$ sweeps an open interval of directions because $\Im(\bar q\partial_\tau q)\ne0$. No nonzero homogeneous quadratic vanishes there. This proves independence and permits three compactly supported correcting velocities by elementary linear algebra. The implicit function theorem gives (L3) and realizes any such tangent in a finite family enlarged by the correctors.

Fluxes may always be taken on a fixed strictly separating smooth surface in the fluid, by Green's formula. Translating it slightly along z gives $B(Ea,b)=-B(a,Eb)$ by differentiation of the unchanged flux, so $S^t=-S$ and $B(a,Sb)$ is symmetric. Smoothness of finite-order fluxes follows on this surface by interior elliptic estimates. Along a tuned path use a frame agreeing initially with the physical basis by a fixed invertible recombination. Let $\dot u$ denote the Eulerian derivative of its first member plus i times its second member. It solves the Helmholtz equation in the original shell and has traces $-h q$ on A and zero on B by differentiating the moving boundary conditions. These facts also follow in the weak sense by subtracting $X\cdot\nabla u$ from the pullback derivative and differentiating on compact interior sets, then applying smooth Dirichlet regularity.

Suppose $H_S=0$. Then there is an axial Helmholtz solution W in the shell with traces $Su$ on A and zero on B. Indeed the compatibility conditions at resonance for an arbitrary smooth lift of these traces are exactly $\int_{\partial A}q_i Su=0$ by Green's formula, which follows from the vanishing matrix. The Dirichlet inverse on the orthogonal complement of the cluster solves for the correction of the lift. Put $Z=Su-W$ and $z_S=\partial_{\nu_A}Z$. Then $Z|_A=0$ and $Z|_B=Su$. The derivative (L4) is
\[
 2 B(\dot u,Su)=2B(\dot u,Z)
       =-\frac1{2\pi}\int_{\partial A} h\,q z_S\,dS .                 \tag{L5}
\]
Here the W pairing vanishes on B, since both traces vanish there. Changing frame derivatives adds modes to $\dot u$ and has no effect by $H_S=0$. Changing W by modes makes no difference by (L3).

If (L4) had finite real rank, there would be a real subspace of finite codimension among all S on which $H_S=0$ and (L4) vanishes identically on (L3). For each S in it, (L5) gives $qz_S\in\mathrm{span}_{\mathbb C}(q_1^2,q_1q_2,q_2^2)$ on the chosen open subarc. This follows by factorization of a functional vanishing on the kernel of the three moments, with arbitrary compactly supported real axial tests. Thus all such $z_S$ on the patch belong to a fixed complex space of dimension at most three by division by q. The corresponding Z have zero trace there, so their span has dimension at most three by Cauchy uniqueness. Indeed vanishing Cauchy data on the open patch allow zero extension as a local distributional Helmholtz solution and continuation in the connected shell. Consequently their traces $Su$ on B have finite span. Adding finitely many complementary S still gives finite span, contrary to L1. This proves L2.

# Theorem. Arbitrarily many independent finite flux obstructions under local spectrum-preserving deformation

## statement
Assume a physical match of smooth strictly nested coaxial sound-soft materials at the fixed k for the sole incident plane $p=e^{ikz}$ of coefficient one, with the full one-lower-value doublet and pressure hypotheses of L1 and L2. Suppose the two axial pressure far patterns
\[
 g_i(\mu)=-\frac1{4\pi}\int_{\partial A}e^{-ik\omega\cdot x}q_i(x)\,dS,\qquad
 \mu=\omega_z,
\]
are independent over $\mathbb R$. Fix any open inner meridian patch away from the poles and any positive integer N. There exist three spectrum-correcting velocities and N more smooth real axial velocities supported in that patch with the following properties.

In the resulting normal graph family of dimension $3+N$, keeping B fixed, the locus of the prescribed axial double eigenvalue with precisely one lower eigenvalue is locally a smooth N-dimensional submanifold. On it there are N real tests made from finitely many ordered flux matrices, vanishing at the base pair and with independent differentials there. Their common zero is locally isolated on this submanifold. Every other sufficiently close tuned member fails simultaneous proportionality of those matrices and cannot match. On enlarging the family by any finite number of independent smooth velocities on the same patch, the compatible locus in the tuned manifold is locally contained in a smooth submanifold of codimension N. No uniform derivative-order bound is asserted. This is a local obstruction around a putative match and does not exclude that base match.

## proof
For a real pair of commuting-with-Helmholtz operators P,Q write $H(P,Q)$ for the symmetric polarization of $B(P\phi,Q\phi)$ on real modes. Use as possible anchors $H(T,E^jT)$ and $H(T,E^jUT)$ for $j\ge0$, where $U=[A_0,E]$ and $A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2$. The operators in each pair kill p, so under a physical match both outputs on u are outgoing. At infinity $B(Pu,Qu)=0$ forces $H(P,Q)$ to be scalar in the physical basis by real and imaginary parts. Its scalar equals
$-(k/2)\Im\int_{-1}^1\overline{h_P}h_Q\,d\mu$ because $B(\overline{Pu},Qu)=ik\int_{-1}^1\overline{h_P}h_Q\,d\mu$ and its real part is twice that scalar. Here $h_P$ denotes the outgoing amplitude. These flux evaluations follow by inserting the leading outgoing wave and radial derivative, with material normal matching the outward sphere by Green's formula. The derivative asymptotics follow by differentiating the fixed compact layer representation in L1. The symbols on axial waves are $E=i\mu$, $T=w=1-\mu^2$ and $A_0=-\partial_\mu(w\partial_\mu)$ by the angular Laplacian. Thus for $h=wf$ the two anchor pairs have amplitudes
\[
  (h,(i\mu)^j h),\qquad (h,(i\mu)^j i(2\mu h-2w h')) .
\]

At least one anchor $H_*$ is nonzero at the base pair. Otherwise the odd j in the first family force $|h|^2$ even and those in the second force $w\Im(\bar h h')$ even, since a continuous function orthogonal to every odd monomial has zero odd part by polynomial density. Thus $|f|^2$ and $\Im(\bar f f')$ are even in the open interval. Choose an interval free of zeros there. For a local phase of f the derivative is $\Im(\bar f f')/|f|^2$, so $f(-\mu)/\overline{f(\mu)}$ has modulus one and zero derivative. Therefore $f(-\mu)=\zeta\overline{f(\mu)}$ everywhere on the real interval by real analyticity. But $f=g_1+i g_2$ by L1 and $g_i(-\mu)=\overline{g_i(\mu)}$ by axiality and reality. The $g_i$ are also complex independent, since a complex linear relation gives its conjugate-coefficient relation by reflecting and conjugating, hence a nonzero real relation. The last identity for f would require both $1=\zeta$ and $i=-i\zeta$, a contradiction.

For S as in L2 the tested $H_S$ is itself a linear combination of allowed fluxes. Indeed with $Y=\partial_{x_1}/k$, for $m=2j+1$ one has
\[
 H(1,E^mT)=2 H(Y,E^mY)
\]
by moving Y across B using a transverse translation and averaging $Y^2$ over the azimuth on axial inputs, giving $-T/2$. These order-one fields kill p. Therefore on any matched nearby doublet the $H_S$ must be proportional to the anchor whenever it is nonzero. In fact in the basis of real and imaginary parts of the matched total all these matrices are scalar by the same bilinear identity, including the transverse pair, and returning to the chosen frame is a common real congruence. Independence of those parts holds because a real projection vanishing in the shell would vanish throughout the connected exterior by continuation, impossible for a nonzero projection of $e^{ikz}+O(1/|z|)$ along the positive axis.

For $H_S=0$ at the base use the complex quantity
\[
 \mathcal D_S=(H_{S,11}-H_{S,22}+2iH_{S,12})
 -\frac{\operatorname{tr} H_S}{\operatorname{tr} H_*}
       (H_{*,11}-H_{*,22}+2iH_{*,12}) .
\]
All entries are computed in the same smooth frame fixed initially at the physical basis. The denominator stays nonzero locally since the initial anchor is a nonzero scalar matrix. Proportionality implies $\mathcal D_S=0$. Its derivative is exactly (L4), since both the trace numerator and the anchor's traceless part vanish at the base point. By L2 choose N linearly independent real components, selecting real or imaginary parts, and N velocities in (L3) making their evaluation matrix nonsingular. Indeed if the span of all real and imaginary components were finite dimensional, the complex-valued differentials would have finite real span as well. Each S uses only finitely many derivatives. Add the three correcting velocities of L2. All may be confined to a smaller subarc with closure in the chosen patch. For small parameters smooth normal graphs preserve embedding, connectedness, strict inclusion and the axis conditions via collar diffeomorphisms. L2 supplies the tuned manifold and tangent basis. The inverse function theorem on that manifold gives the isolated zero, and the implicit function theorem after adding any further independent velocities gives the stated codimension. The result controls the local exceptional set and leaves the existence question for individual matches open.
