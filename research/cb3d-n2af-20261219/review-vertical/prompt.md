Run_id: 20261219T045737Z_d0055d1067ff. Statement: For the strictly nested axial real rank-one matches of Lemma 1, the measured scalar F satisfies (13) for arbitrary placements of vertical intersections of the two walls combined, and (V2) in the indicated high-count regime. For oblique lines (V3) holds under its hypotheses. Use the uniform exterior far bound of R2467 as in Lemma 3. For any sequence of these matches at fixed k within a common ball and any $\delta_n\downarrow0$, the sum, over both generating curves, of the lengths of the parts at distance at most $\delta_n$ from the opposite complete wall tends to zero. The corresponding surface areas also tend to zero. No uniform smoothness scale or pressure order is assumed. This conclusion is conditional on real rank one and the full shell basis assumption and does not exclude a fixed match.. Proof:
# Lemma 1. A single angular law on every line

## statement
Let $k>0$, $d=e_z$, $p(x)=e^{ikz}$. The bounded connected open sound-soft materials $A,B\subset\mathbb R^3$, $\bar A\subset B$, have compact connected smooth embedded one-sided complete boundaries and connected exteriors. They are coaxial about the z-axis and meet it in material. The physical exterior totals $U_D$ vanish on the whole respective walls, solve the Helmholtz equation, and $U_D-p$ is Sommerfeld outgoing with the same complex coefficient $f(\omega)$ in front of $e^{ik|x|}/|x|$ for both bodies. Assume the two real components of $u=U_A|_{B\setminus\bar A}$ form a basis of the real axial shell Dirichlet eigenspace at $k^2$, and that the map
\[
 g_\xi(\omega)=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y
\]
has real rank one on this space, with normals out of each material.

There is a real entire axial Helmholtz wave W, zero on both complete walls, with the following property. On every line $x=x_0+sv/k$, $|v|=1$, write $\tau=v\cdot d$ and
\[
 F=\frac{k\|f\|_{L^2(S^2)}}{\sqrt{4\pi}}=\sqrt{k\Im f(d)} .
\]
Here F is a nonnegative scalar. For some real $\theta$ and $g\in L^2([-1,1],d\mu/2)$ with $\|g\|_2\le F$, the restriction continues holomorphically to
\[
 w(s)=\tfrac12 e^{i\theta}e^{i\tau s}+\tfrac12 e^{-i\theta}e^{-i\tau s}
          +\int_{-1}^1 e^{is\mu} g(\mu)\,\frac{d\mu}{2}.                 \tag{V1}
\]
For $\tau\ne0$ it is not identically zero.

## proof
This is the entire projection in the frozen local manuscript, Lemma 1 (L1). Here are the needed details. By Rellich and unique continuation the totals agree in the exterior of B, and on each wall the shell derivative equals the physical pressure $q_D$. Rotation invariance follows from uniqueness. Shell Green identity against each exponential gives independence of $g_\xi$ from D. Choose $|\alpha|=1$ with $\Re(\alpha u)$ on the silent real line. Write $\alpha q_D=r_D+i s_D$. Let $S_D=C_D+iJ_D$ be the layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$, split into cosine and sine parts. Zero extension from the exterior gives $U_D^0=p-S_Dq_D$ since their distributional sources are both $q_D\,dS$ and their difference is entire outgoing. Hence $f=g_u$ with complex-linear extension. The real-density layer $S_Dr_D$ vanishes outside by Rellich, and $J_D r_D$ vanishes everywhere by analyticity. Since $\alpha f=i g_{\Im(\alpha u)}$, taking the real part of $\alpha U_D$ outside gives
\[
 W(x)=\Re(\alpha p(x))+J_Ds_D(x)=\Re(\alpha p(x))+
              \frac{ik\alpha}{4\pi}\int_{S^2}e^{ik\omega\cdot x} f(\omega)\,d\omega.
\]
Indeed the kernel of $J_D$ is $k/(16\pi^2)$ times the integral of $e^{ik\omega\cdot(x-y)}$ over $S^2$. Thus both walls have zero trace. The same kernel formula and real symmetry of $C_D$ give
\[
 k\|f\|_2^2=\Im\int_{\partial D}\overline{q_D}\, S_Dq_D\,dS
            =\Im\int_{\partial D}\overline{q_D}\,p\,dS=4\pi\Im f(d).
\]
For (V1) let $e^{i\theta}=\alpha p(x_0)$, and take g to be $ik\alpha$ times the azimuthal average of $e^{ik\omega\cdot x_0}f(\omega)$ about v at $\omega\cdot v=\mu$. Jensen's inequality gives the stated norm. For complex s the two exponentials continue the real-axis standing wave. The diffuse part decays along the real line at infinity by the Riemann-Lebesgue lemma, so for nonzero $\tau$ it cannot cancel the standing wave identically. The condition $\tau\ne0$ matters even in this representation class. For instance $\tau=0,\theta=\pi/2,g=0$ gives the zero function as an abstract line model.

# Lemma 2. Arbitrarily placed real zeros

## statement
Suppose (V1) holds with $|\tau|\le1$ and the function has at least N real zeros in $[-a,a]$, $a\ge0$, counting orders. An order larger than one may be used only when the corresponding vanishing derivatives are known. Put $m=\lfloor N/4\rfloor$ for $N\ge1$. If $N\ge32a$ and $|\tau|=1$, then
\[
             F+(1+F)m2^{-N}\ \ge\ \sqrt{m(m-1)/2}.                    \tag{13}
\]
For $|\tau|=1$, along any such sequence with $N\to\infty$ and $a=o(N)$,
\[
                 \liminf F^2/N^2\ge 1/2 .                           \tag{V2}
\]
The constant in (V2) is sharp in the relaxation to (V1) with no physical restrictions beyond the norm and reality on the real line. For $1/2\le|\tau|\le1$, $N\ge32a$ and $m\ge8$ one has the additional estimate
\[
       \sqrt{\pi/2}\,F+\sqrt{2m}(1+F)2^{-N}
                         \ \ge\ \sqrt{\lfloor m/8\rfloor/2}.         \tag{V3}
\]

## proof
Use the complex measure
\[
     \lambda=\tfrac12 e^{i\theta}\delta_\tau+\tfrac12 e^{-i\theta}\delta_{-\tau}
                 + g(\mu)d\mu/2 ,
\]
of variation at most $1+F$. Pick the N roots with the indicated repetitions. For $|s|=b>0$, Hermite interpolation with zero interpolation polynomial gives
\[
 |w(s)|\le (1+F)e^b(b+a)^N/N!.                                      \tag{V4}
\]
In detail, divide by the monic product of the N root factors. The quotient is the divided difference at the N roots and s, continued at coincidences. This follows from the Newton interpolation formula, or from residues of $w(\zeta)$ divided by the product of all $N+1$ factors since residues at the roots vanish for s off that list. The divided difference is the integral of $w^{(N)}$ at the barycentric combinations of the nodes over the standard N-simplex of volume $1/N!$. This formula follows for monomials of degree $N+j$ by expanding the power and using simplex monomial integrals $\prod_i a_i!/(N+\sum_i a_i)!$ for integer exponents $a_i\ge0$. The result is the sum of all degree-j monomials in the nodes with coefficient one, also the divided difference by expansion of the contour integral at infinity. Lower powers give zero. Taylor series give the entire case. Imaginary parts on this simplex have modulus at most b, so (V1) bounds the derivative by $(1+F)e^b$. This proves (V4) even for coalescing roots.

Cauchy's estimate gives
\[
  \left|\int \mu^j\,d\lambda\right|
    \le j! b^{-j}(1+F)e^b(b+a)^N/N! .                               \tag{V5}
\]
Both the Legendre polynomials $P_l$ normalized at 1 and Chebyshev polynomials $T_l$ of the first kind have sums of absolute coefficient values at most $(1+\sqrt2)^l$. Indeed the recurrences bound the next sum by twice the current plus the previous, beginning at 1 and 1. Take $b=N/16$. For $0\le j<m$, $j!b^{-j}\le4^j$ (including the zeroth term), and $N!\ge(N/e)^N$. Thus for either family $Q_l$ and $0\le l<m$,
\[
 \left|\int Q_l\,d\lambda\right|
 \le (1+F)\left[\frac{3 e^{17/16}}{32}\{4(1+\sqrt2)\}^{1/4}\right]^N
 \le(1+F)2^{-N}.                                                     \tag{V6}
\]
For instance $e^{17/16}<3$ by $e<11/4$, $e^{1/16}\le16/15$, and $1+\sqrt2<29/12$ suffices for the last bound.

For the vertical estimate we can take $\tau=1$ by reversing direction. The atomic Legendre moments $A_l$ are $\cos\theta$ on even l and $i\sin\theta$ on odd l. The two sums of $2l+1$ over the even and odd indices below m, in some order, are $m(m-1)/2$ and $m(m+1)/2$ (for $m=0$ both are zero). Consequently the Euclidean norm of $(\sqrt{2l+1} A_l)_{l<m}$ is at least $\sqrt{m(m-1)/2}$. The diffuse moment vector with those weights has norm at most F by Legendre orthogonality in $d\mu/2$. The error vector has norm at most $m(1+F)2^{-N}$ by (V6). This proves (13).

For (V2), fix $0<\epsilon<1$, reset $m=\lfloor(1-\epsilon)N\rfloor$ and take $b=\eta N$ with $0<\eta<1$ small, so eventually $a\le b$. The bound $j!b^{-j}\le\eta^{-m}$ for $j<m$ and the coefficient bound $3^m$ show that (V6) still holds with the bracket replaced by $6e^2\eta^\epsilon\le1/2$ for sufficiently small fixed $\eta$. Thus the same lower bound with this m gives
\[
 \frac{F}{N}\ge\frac{\sqrt{m(m-1)/2}-m2^{-N}}{N(1+m2^{-N})}.
\]
Let N grow and then let $\epsilon$ decrease to zero. For sharpness prescribe vanishing to order N at zero. The first N moments must cancel exactly, so the least squared norm for a given phase is $\sum_{l<N}(2l+1)|A_l|^2$, attained by
$g=-\sum_{l<N}(2l+1)A_lP_l$. This g has $g(-\mu)=\overline{g(\mu)}$. Choosing the phase that puts all atomic weight on the parity of N gives squared norm $N(N-1)/2$ and nonzero atomic moment at degree N, so the order is exactly N. This countercheck does not realize a physical scattering column or any wall.

Finally take $\tau=\cos\beta$ with $0\le\beta\le\pi/3$, again reversing direction if needed. Relative to the arcsine probability $d\nu=d\mu/(\pi\sqrt{1-\mu^2})$ the diffuse density is $G=(\pi/2)\sqrt{1-\mu^2}\,g$. Its $L^2(d\nu)$ norm is at most $\sqrt{\pi/2}\, F$ by direct integration. The polynomials $T_l$ have orthonormalizing factors $1,\sqrt2,\sqrt2,\ldots$ for this probability by substitution $\mu=\cos t$. The atomic moments before normalization are $\cos(l\beta)$ multiplied by $\cos\theta$ for even l or $i\sin\theta$ for odd l.

Let $r=\lfloor m/2\rfloor\ge4$. For either parity $p=0,1$ use $l=2j+p$, $0\le j<r$. If $|\sin(2\beta)|\ge2/r$, the finite geometric sum yields
\[
 \sum_{j<r}\cos^2((2j+p)\beta)\ge r/2-1/(2|\sin(2\beta)|)\ge r/4 .
\]
Otherwise $2\beta<\pi/6$ since $2\beta\le2\pi/3$ and $2/r\le1/2$. Then $\beta<\pi/(2r)$ by the linear lower bound for sine on $[0,\pi/2]$. Each of the first $\lfloor r/4\rfloor$ angles is below $\pi/4$, so the sum is at least $\lfloor m/8\rfloor/2$. The normalizing factors are at least one. Combining the parity sums, the norm of the normalized atomic vector is at least the right side of (V3). Bessel's inequality with G and the error bound (V6) give (V3).

# Lemma 3. Uniform line counts and local length

## statement
In Lemma 1 suppose $\bar A,\bar B$ are contained in a fixed ball of radius R centered at the origin. Assume the frozen R2467 uniform far bound for bodies of revolution, i.e. at fixed $k,R$ the real-sphere far coefficient of the physical unit plane is uniformly bounded over this class of walls. Then there is a constant $C=C(k,R)$ such that every line with $|v\cdot d|\ge1/2$ meets the two complete walls in at most C distinct points combined. The sum of arclengths of their signed generating curves in any disk of radius h in the signed meridian plane is at most $4Ch$. In particular the total generating lengths and surface areas are uniformly bounded.

## proof
With the frozen bound there is a uniform $F_0$ bounding F. For an intersecting line take $x_0$ its point closest to the origin and $a=kR$. Each distinct wall point gives a distinct real zero, including tangencies counted once. Take C any integer at least $\max(32,32kR)$ so large that (V3) fails for $N=C$ with $F_0$ (and thus for every smaller F). The right side grows unboundedly while the left remains bounded. This excludes even C distinct points. For vertical lines (13) likewise applies to any selected finite interval using its own midpoint and dimensionless half-length a, without a housing assumption.

Take the entire plane $(x,0,z)$ with x signed. At nonzero radius the nonzero infinitesimal rotation is tangent to the wall, orthogonal to this plane. At the poles the wall tangent plane must be horizontal by symmetry. Thus intersection gives compact smooth curves without boundary, including at poles. The positive-radius parts give the ordinary generating curves, with their reflections on the other half-plane. For the two orthogonal directions $(\pm1,1)/\sqrt2$ in the plane, apply the one-dimensional area formula for perpendicular projection of the pieces of these curves lying in a given disk onto the normals to those directions. Each integral of absolute tangential projection speed is at most $2hC$ by the line count. The sum of the speeds is at least one on every unit tangent. This gives $4hC$. Taking $h=R$ (or a decreasing limit of larger radii) gives the global bound, and ordinary surface area uses $2\pi\rho$ times positive-meridian arclength.

# Theorem. Cost of real intersections and vanishing length of close wall portions

## statement
For the strictly nested axial real rank-one matches of Lemma 1, the measured scalar F satisfies (13) for arbitrary placements of vertical intersections of the two walls combined, and (V2) in the indicated high-count regime. For oblique lines (V3) holds under its hypotheses. Use the uniform exterior far bound of R2467 as in Lemma 3. For any sequence of these matches at fixed k within a common ball and any $\delta_n\downarrow0$, the sum, over both generating curves, of the lengths of the parts at distance at most $\delta_n$ from the opposite complete wall tends to zero. The corresponding surface areas also tend to zero. No uniform smoothness scale or pressure order is assumed. This conclusion is conditional on real rank one and the full shell basis assumption and does not exclude a fixed match.

## proof
Lemma 1 puts every intersection in the same zero set, so the cost inequalities follow from Lemma 2. For the remaining assertion take coordinates as above. If the axes vary, translate each transversely to the vertical through the origin. This preserves p, changes f by a unit-modulus factor, and increases the housing radius by at most a fixed amount since each axis meets the material. A common rotation to put d vertical is harmless.

Pass on any subsequence to a further subsequence with $\alpha_n$ convergent on the unit circle and $f_n$ weakly convergent in $L^2(S^2)$ by R2467. Thus $W_n$ converge smoothly on compact sets to a real entire axial Helmholtz wave $W_\infty$ with the same representation. Indeed, the angular kernels of each spatial derivative form a compact family in $L^2$ on compact spatial sets. The limiting wave is nontrivial by the vertical line argument in Lemma 1.

The restriction of $W_\infty$ to the signed meridian has isolated critical zeros. Away from the axis, the equation is
\[
 (\partial_x^2+x^{-1}\partial_x+\partial_z^2+k^2)W_\infty=0 .
\]
At a zero of order l the first nonzero homogeneous polynomial is planar harmonic. Its gradient has no zero on the unit circle since its angular factor is a nonzero sinusoid of order l. The restriction cannot vanish identically by rotation invariance. At a zero on the axis the leading term in three dimensions is an axial homogeneous harmonic polynomial, hence a nonzero multiple of $r^lP_l(Z/r)$ in centered coordinates $(x,Z)$ on the meridian, $r^2=x^2+Z^2$. This follows from the spherical harmonic equation for the invariant sector. Its meridian gradient does not vanish on the unit circle either, since $P_l$ has simple interior roots and is nonzero at both endpoints. In both cases the gradient of the leading term dominates the differentiated analytic remainder everywhere on sufficiently small punctured disks. The critical zero set is closed and hence finite in the closed housing disk.

Every accumulation point of pairs of points on distinct signed wall curves with mutual distance tending to zero must lie in that critical zero set. Indeed it is a zero by convergence. At a regular zero choose a small open rectangle in orthogonal coordinates where one partial derivative has fixed strict sign and values on the opposite faces perpendicular to this direction have opposite signs. The same conditions hold for $W_n$ for large n, so the entire zero set in the rectangle is one connected implicit graph over the other coordinate interval. A signed wall meeting it contains this whole graph: its intersection is relatively closed since the wall is closed, and relatively open by inclusion of one smooth curve without boundary into the other of the same dimension. Thus both disjoint walls cannot meet this rectangle. This argument includes pole points.

By axial rotation the nearest point on the other wall to a point of a positive generating curve may always be chosen in the same half-plane, since aligning azimuth minimizes squared distance for prescribed radii and heights. Hence for any fixed $h>0$ all the indicated close portions eventually lie in the h-disks around the finitely many critical zeros. Otherwise compactness gives a contrary accumulation point. Lemma 3 bounds their total length by $4Ch$ times the number of those zeros. Sending h to zero gives the asserted convergence along the further subsequence and therefore on the entire sequence. The area assertion follows by the same $2\pi\rho$ factor.


Use AGENTS.md to verify the above proof for the statement.