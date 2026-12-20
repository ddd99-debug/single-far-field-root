# A toroidal double chamber carrying both modes over the whole angular band

This author argument gives a second, delocalized spectral construction for the half-turn experiment. It is independent of the concentrated-cell asymptotics. The incidence is $e^{iz}$ at $k=1$. The separation between an exact local two-phase solution and the two actual global chamber eigenfunctions is important.

## 1. An exactly paired local corner field, with all Taylor orders

Use the same $S,Y,Z,R$ and torus coordinates as in the double-room construction, now with $L=ca,\ c=9/5$ and $a$ large. Near the right circle take $u=y$, $v=r-a$ with $r^2=(x-L)^2+z^2$, and let $\vartheta$ be the azimuth around the line $(L,y,0)$. For fixed $0<t_*<1$ take a smooth nonnegative nonzero weight $\chi$ on $[0,t_*]$. Let $F_t$ solve the real ordinary differential equation
\[
 F_t''+(1-t^2-3/(4(a+v)^2))F_t=0,\qquad F_t(0)=1,\quad F_t'(0)=0 .
\]
Define
\[
 W_a(u,v)=\int_0^{t_*}\chi(t)
             \frac{F_0(v)-F_t(v)\cos(tu)}{t^2}\,dt .
\]
The integrand is regular by analytic dependence on $t^2$. This follows also from the uniformly convergent ODE Picard series on compact complex disks near $v=0$, with uniform bounds for $a$ sufficiently large. Hence $W_a$ is real analytic near the origin, even in $u$. Writing $I=\int\chi>0$, its leading polynomial is $I(u^2-v^2)/2$. It solves
\[
     (\partial_u^2+\partial_v^2+1-3/(4(a+v)^2))W_a=0.
\]
The two real fields $r^{-1/2}W_a\cos\vartheta,\ r^{-1/2}W_a\sin\vartheta$ are exact independent local Helmholtz solutions. Their two transverse zero sheets are $v=v_\pm(u)=\pm u+O(u^2)$, analytic with $v_+(-u)=v_-(u)$, by dividing $W_a(u,bu)$ by $u^2$ and using the implicit function theorem near $b=\pm1$. At the opposite seam use the $S$ images, with the angular coordinates transported by $S$. These two pairs of local germs agree to all orders under $R$ between the seams because they are even under $Y$. In particular **the specified corner data alone pass the full two-phase local compatibility test**. The germs are not asserted to be the actual double eigenfunctions or the physical field. The plane wave plays no role in manufacturing these local germs.

An optional limiting shape for comparison is available when $a=\infty$ so that $F_t(v)=\cos(\sqrt{1-t^2}\,v)$. Set $b_0=\pi/2$. Choose an even compactly supported nonnegative smooth function $f$ on $(-t_*/2,t_*/2)$ with positive integral. Write $f_s(x)=f(x/s)/s$ and $H=\int_{1/2}^1 (f_s*f_s)\,ds$. Use
\[
        \chi(t)=\frac{t^2 H(t)}{\cos(\sqrt{1-t^2}\,b_0)}.
\]
This is smooth, nonnegative and nonzero, with the removable value at zero. Its limiting graph $v=g(u)$ is positive for $u>0$ and stays below $b_0$. Indeed $W_\infty(u,0)>0$, and $W_\infty(u,b_0)=-\widehat H(u)/2<0$ using the unnormalized Fourier transform with kernel $e^{-itu}$. Strict positivity of $\widehat H$ follows from integrating the squares $\widehat f(su)^2$ and the isolated zeros of the nonzero entire function $\widehat f$. For $0<v\le b_0$ the $v$ derivative of $W_\infty$ is negative by
\[
   \sqrt{1-t^2}\sin(\sqrt{1-t^2}v)\le\sqrt{1-t^2}\sin v<\sin v
       \quad(t>0).
\]
In fact its negative is at least $I\sin v/2$. Hence the unique positive root tends to $b_0$ faster than every inverse power by integration of this bound and rapid decay of $\widehat H$. Also $g(u)=u+O(u^3)$ at zero. Using only the small-$u$ portion suffices below.

## 2. Whole-band geometry

Take the two preceding exact sheets for the right and left seam collars. In torus graph variables, at the right seam and fixed $\theta$,
\[
 r^2=s^2+2L\rho(1-\cos\phi)-\rho^2\sin^2\phi,\quad y=\rho\sin\phi,\qquad
 \rho=L+s\cos\theta .
\]
Thus the graph slopes at $\phi=0$ are $\pm(L+a\cos\theta)$. Uniformly for all large $a$ the graph charts are smooth for $0\le a\phi\le 2d_0$ with $d_0>0$ fixed sufficiently small, have ordered values there except at the edge and obey $|s-a|<b_0/2$. Indeed with $s=a+v_0$ and $\phi=\tau/a$, $(u,v)$ tends smoothly on fixed small rectangles to $((c+\cos\theta)\tau,v_0)$ and the limiting implicit derivative in $v_0$ is one. The two sheets are interchanged by negative $\phi$. Keep them for $0\le a\phi\le d_0$, and blend to the following plateau for $d_0\le a\phi\le 2d_0$ by a smooth cutoff in $a\phi$. At the other end use $S$. On the middle region use
\[
 f_\pm=a\pm b_0(1+a^{-2}\sigma(\theta)),\quad
 -2\sigma(\theta)=-\tfrac34-\tfrac34(c+\cos\theta)^{-2}
       +p_0+p_1\cos2\theta+p_2\sin2\theta+p_3\sin\theta.          \tag{D}
\]
All $p_j$ range in a fixed small neighborhood of zero. Their box is chosen small enough that the plateau contains the seam values during blending. The names $p_j$ here are real shape parameters unrelated to the plane. The resulting profile is used as before, with $f=f_-$ on the upper half and $f=f_+$ shifted on the lower. The chamber covers the full half-band except for its short end tapers, independent of the polar angle $\theta$. Only the seams have zero width, always at right angles. The two solids and the auxiliary domains satisfy the same topological and transversality properties as the double-room construction. For clarity the meridian graphs are embedded for $0<s<L$, both bodies contain the central circle, and their interior, walls and own exterior are connected. The exterior of the larger Lipschitz graph is connected by passage along minor radial rays to the outside of a fixed larger round tube. The room has one open radial interval over every point of $S^1\times(0,\pi)$, hence is connected. The two walls intersect only along the two prescribed circles. The minor volume element is $s\rho\,ds\,d\theta\,d\phi$. In particular $|A\triangle RA|=2|Q|\ge c_1 a^2$ uniformly for large $a$, for example by restricting to a fixed middle third of the $\phi$ interval, integrating the plateau and using $s\rho\ge (c-1)a^2/2$ there. Both the maximum cylindrical radius and transverse extent grow with $a$. The construction below picks one finite $a$; it does not use a large obstacle limit as an answer to the physical experiment.

## 3. Proof of convergence for the reduced spectral problem

For a chamber function $\psi$ use the unitary weight $w=\sqrt{s\rho}\,\psi$ and coordinates $(v_0,\theta,\phi)$, $v_0=s-a$. The transformed Dirichlet form of $a^2(-\Delta-1)$ is
\[
 \int\left\{
 a^2(|\partial_{v_0}w|^2-|w|^2)
 +\frac{a^2}{s^2}\left(|\partial_\theta w|^2-\tfrac14|w|^2\right)
 +\frac{a^2}{\rho^2}\left(|\partial_\phi w|^2-\tfrac14|w|^2\right)
 \right\}\,dv_0\,d\theta\,d\phi.                              \tag{D1}
\]
Indeed conjugation in cylindrical coordinates by $\sqrt{\rho}$ gives the scalar potential $-1/(4\rho^2)$, and polar conjugation in the meridian by $\sqrt{s}$ gives $-1/(4s^2)$. The identities follow first for compact smooth tests by integration by parts and then by closure. The measure after conjugation is unweighted.

The limiting operator on $S^1\times(0,\pi)$, with Dirichlet endpoints and periodic $\theta$, is
\[
 \mathcal H(p)=
 -\partial_\theta^2-\tfrac14
 +(c+\cos\theta)^{-2}(-\partial_\phi^2-\tfrac14)-2\sigma(\theta). \tag{D2}
\]
Its eigenvectors are lifted by multiplying by $\chi_0(v_0)=b_0^{-1/2}\cos v_0$ on $(-b_0,b_0)$ and zero outside. The following claims hold uniformly over compact parameter boxes.

1. Each fixed ordered eigenvalue in (D1) converges to its counterpart in (D2).
2. For a separated finite cluster in (D2) with a uniform separation interval, the spectral projections of (D1), extended by zero outside the chambers, converge in operator norm to the lifted spectral projections. This holds also for the projections weighted by the corresponding rescaled eigenvalues.

To prove these assertions take any sequence with $a\to\infty$, $p\to p_*$. Extend every $w$ by zero into a fixed product slab $(-2b_0,2b_0)\times S^1\times(0,\pi)$. The radial interval is contained in $(-b_a,b_a)$ with $b_a=b_0(1+a^{-2}\sigma(\theta))$ everywhere. The first radial Dirichlet level there is $\mu_a=(1+a^{-2}\sigma)^{-2}$, so $a^2(\mu_a-1)=-2\sigma+O(a^{-2})$ uniformly. The remaining radial eigenvalues are at least $4\mu_a$. The coefficients of both angular derivatives in (D1) stay bounded above and below by positive constants. Hence bounded mass and form imply bounded full $H^1$ norm in the fixed slab. The part orthogonal in each radial interval to
\[
   \chi_a(v_0,\theta)=b_a^{-1/2}\cos(\pi v_0/(2b_a))\,1_{\{|v_0|<b_a\}}
\]
has $L^2$ norm $O(a^{-1})$ by the radial gap, with the function extended by zero through the tapered parts. Every limit after subsequence is therefore $\chi_0 f$ with $f\in H^1_0$ in the angular variables (periodic in the first one). Rellich gives convergence in mass. Radial Poincaré, the uniform limits of the coefficients, and weak lower semicontinuity give the lower bound of the limiting form (D2). This argument applies to any fixed finite number of orthogonal eigenvectors and their linear combinations. For the upper bound approximate the desired angular tests by smooth functions supported away from the endpoints of $(0,\pi)$, then use $w=\chi_a f$. On the support the interval is exactly the plateau, and $\partial_\theta\chi_a=O(a^{-2})$ in radial $L^2$, including under extension by zero because the moving-end traces vanish. The Rayleigh forms converge to (D2) on each of the fixed finite test spaces. Minimax proves the first assertion.

For an eigenvector with bounded rescaled eigenvalue, test its weak equation against the same lift of any compact angular test. The radial part integrates exactly using $\mu_a$ and the other terms converge by weak $H^1$ convergence. Thus all limiting orthonormal eigenvectors are the lifted eigenvectors at $p_*$. Their number for a separated cluster agrees by the first assertion. Finite-rank projections written as sums over these convergent orthonormal vectors converge in norm, as do the weighted sums with the corresponding eigenvalue factors. This gives the second assertion and uniformity by subsequences and continuity of (D2) in its bounded potential. At fixed $a$ the spectral compressions of (D1) are continuous in $p$. This follows by pulling back the radial intervals as in the preceding construction; the parameters only vary the walls away from the corners and at each fixed $a$ the zero extensions of the transported basis functions vary strongly in $L^2$.

## 4. Separation, then exact tuning

At $p=0$ formula (D2) becomes $-\partial_\theta^2-1+(c+\cos\theta)^{-2}(-\partial_\phi^2-1)$. Its $\sin(n\phi)$ subspace is invariant for every positive integer $n$. At $n=1$ the first level is $-1$, followed by the exact double level zero spanned by $\cos\theta\sin\phi$, $\sin\theta\sin\phi$. For $n=2$ the first eigenvalue is at most
\[
   -1+\frac{1/2+3}{c^2+1/2} =-1+\frac{175}{187}<-0.06,
\]
using the trial function $c+\cos\theta$, and the second is at least $3/(c+1)^2>0.38$ by minimax on the circle. For $n\ge3$ the first is at least $8/(c+1)^2-1=1/49$. Thus the zero pair are levels 3 and 4 with gap at least $1/49$ to the others. For sufficiently small fixed $p$, the pair stays inside $(-1/200,1/200)$ and all other levels outside $[-1/60,1/60]$ by the bounded potential perturbation. At all sufficiently large $a$ the same cluster has rank two on $(-1/100,1/100)$, and the neighboring levels remain outside $[-1/70,1/70]$.

Use the lifted orthonormal cosine and sine pair at $p=0$ as two fixed ambient functions. Project them onto the pair at finite $a,p$ and orthonormalize by the positive inverse square root of their mass Gram matrix. This is well-defined by the projection convergence and smallness of the parameter box. The resulting real two-by-two matrix $M_a(p)$ of the rescaled form on the frame tends uniformly to the limiting matrix $M_\infty(p)$ computed by the analogous compression of (D2). Both vectors in the finite cluster are $S$-even by the symmetry of the test vectors and the commuting spectral projection. At zero the limiting matrix vanishes. Its differential in $(p_0,p_1,p_2)$ is
\[
  (b_0',b_1',b_2')\ \longmapsto\
  \begin{pmatrix} b_0'+b_1'/2 & b_2'/2 \\ b_2'/2 & b_0'-b_1'/2 \end{pmatrix}.
\]
Indeed the frame derivatives drop out at the zero matrix, and the formula is the direct integral of the potential derivative. Smooth dependence of the limiting compression follows by the resolvent identity for the bounded potential perturbation on a fixed contour about the pair. The differential displayed is invertible. For every sufficiently small fixed $p_3\ne0$ there is a nearby zero of the limiting three equations with invertible differential, by the ordinary implicit function theorem. On a small closed ball about this zero the Brouwer degree is nonzero. Uniform matrix convergence preserves the degree for large $a$. Thus **on an actual finite chamber**, with $p_3\ne0$, the pair is exactly double at frequency one without changing any seam data, and the gap to either neighboring eigenvalue is at least $1/(70 a^2)$ in the physical squared-frequency variable. The fixed nonzero first sine coefficient in (D) breaks $Z$ independently of the other three parameters. The two seam centers show, exactly as in the preceding construction, that there is no pair-preserving isometry taking $e_z$ to $-e_z$.

The three real Hadamard rows are independent on paired $S$-even open disks of either face by the conormal ratio argument of the preceding construction. Thus further small deformations on the other face can be compensated exactly at a fixed $a$, including small smooth perturbations flat on the seam circles for which affine radial interpolation is smooth. Constants for this last statement may depend on the finite room, in particular on its shrinking spectral gap.

At the exact roots the entire pair is spread over the angular band in the following precise sense. Along $a\to\infty$ take converging subsequences of the parameters within the above fixed small box. Every normalized sequence of eigenvectors has a further mass-convergent subsequence with limit $\chi_0(v_0) f(\theta)\sin\phi$, since the limiting cluster comes solely from the $n=1$ sector. The limit $f$ is a nonzero solution of a smooth scalar second-order equation on the circle. It cannot vanish on any open interval. In particular the room mass on each fixed nonempty open angular rectangle has a positive lower bound for all sufficiently large $a$, uniformly over unit vectors in the pair. Otherwise a subsequence would have limit zero there. This excludes a reduction of this construction to a cell of bounded physical dimensions. It does not give alignment of the two local analytic germs of §1 with the two global eigenvectors.
