# The ball and its oriented incident wave from one intensity pattern

## Statement

Let \(D\) be a nonempty bounded connected smooth sound-soft material in \(\mathbb R^3\) with compact connected embedded one-sided complete boundary and connected own exterior. Take a single coefficient-one incident plane \(e^{ikd\cdot x}\), \(k>0\), and write the scattered wave as \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). The measured intensities may have an unknown positive common gain. Set \(J=|F|^2/\int_{S^2}|F|^2\).

The following criterion characterizes balls among all such materials at **each** prescribed frequency. For some unit \(e\), \(J(\theta)=H(\theta\cdot e)\), where \(H\) extends to an entire function of one variable satisfying
\[
                       |H(w)|\le M\exp(M\sqrt{|w|})                         \tag{1}
\]
for some finite \(M\). In particular any material giving the same normalized intensity as a ball is itself a ball. Positive-area receiver data up to a positive factor suffice when they coincide with a ball pattern there. No restriction on the competitor's topology, illumination direction, size or position is used.

There are exactly two choices of axis \(e\), with opposite signs. For the sign \(e=d\), the Taylor coefficients \(c_n=[w^n]H(w)\) are strictly positive for all sufficiently large \(n\), and
\[
                \lim_{n\to\infty}\big((n!)^2 |c_n|\big)^{1/n}=2(ka)^2      \tag{2}
\]
if \(a\) is the radius. For the opposite sign the odd coefficients are eventually negative. Thus one uncalibrated single-frequency intensity identifies the **oriented** incidence and the dimensionless radius among arbitrary original competitors even if each uses its own unknown frequency and direction. At a known frequency it determines the material up to its unavoidable translation. With absolute intensity and the prescribed unit input, the frequency and radius can also be recovered separately. With full complex data at known frequency the center is determined as well.

## Proof

We use the physical finite-azimuthal-intensity theorem, whose complete proof accompanies this manuscript. If the measured intensity of one true original material is a trigonometric polynomial in the azimuth on uncountably many latitudes of \(e\), the true incidence is parallel to \(e\) and the entire material is a body of revolution about a line parallel to \(e\). Apply it with degree zero. Choose coordinates with the line as third axis and the origin on that line. Translation preserves the intensity. Write \(w=n\cdot e\) and \(d=\sigma e\), \(\sigma=\pm1\). Rotation covariance of the exterior Dirichlet solution makes its centered far field \(f(w)\) zonal. The conormal Fourier representation extends it holomorphically to the quadric \(n\cdot n=1\) with growth \(C\exp(C|n|)\). Evaluation at \(n=(\sqrt{1-w^2},0,w)\) descends to an entire function of \(w\). A half turn makes it even in the square root, removing the two branch singularities; \(|n|\le C(1+|w|)\) gives exponential type. The far field is nonzero by Rellich uniqueness and the nonvanishing incident plane on the true wall.

Put \(f^\#(w)=\overline{f(\bar w)}\). For a nonzero positive constant \(m\), the equality \(f f^\#=m H\) extends from the real interval to the complex plane. We show that a further *real* change of axial origin makes \(f\) satisfy (1), allowing a different \(M\). Count the nonzero zeros with multiplicities. Jensen's formula for \(H\) after removing its possible zero at zero, applied on the disk of radius \(2R\), gives \(n_f(R)\le n_H(R)\le C\sqrt R\) for \(R\ge1\). The genus-zero product \(P(w)=w^s\prod_\lambda(1-w/\lambda)\) of \(f\)'s zeros therefore converges; it satisfies (1). Indeed the log of the maximum of the product of its nonzero-zero factors is at most \(\int_0^\infty n_f(t)R/[t(t+R)]\,dt=O(1+\sqrt R)\), and the finite power at zero is absorbed. Hadamard factorization of the exponential-type \(f\) gives \(f=e^{a_0+bw}P(w)\), since the genus-one convergence factors, if used, combine to a linear exponential. The entire \(H\), of order at most \(1/2\), has precisely the combined zeros of \(P P^\#\), so its genus-zero factorization is a constant times \(P P^\#\). Hence \(b+\bar b=0\). Moving the axial origin by \(t e\) multiplies \(f(w)\) by \(e^{ikt(w-\sigma)}\). Choose \(t=-\Im b/k\). The new \(f\) satisfies (1).

Write its Legendre expansion on \([-1,1]\) as \(\sum a_\ell P_\ell(w)\) with \(P_\ell(1)=1\). Cauchy's inequality at radius \(n^2\) gives \(|[w^n]f|\le C B^n/(n!)^2\) for suitable \(B\). Orthogonality to lower powers and \(|P_\ell|\le1\) on the interval give \(|a_\ell|\le(2\ell+1)\sum_{n\ge\ell}|[w^n]f|\le C B_1^\ell/(\ell!)^2\). We prove that a physical **axial** pattern with these bounds comes only from a ball centered at this new origin.

In coordinates \((r,w)\in\mathbb C^*\times\mathbb C\) set
\[
 V_\pm=e^{\pm ik\sigma rw}+\frac{e^{\pm ikr}}r A_\pm(1/r,w),\qquad
 A_+(z,w)=\frac1{4\pi}\sum_{\ell\ge0}a_\ell P_\ell(w)
       \sum_{j=0}^{\ell}\frac{(\ell+j)!}{j!(\ell-j)!}
                              \left(\frac{iz}{2k}\right)^j,\qquad
 A_-=\overline{A_+(\bar z,\bar w)} .
\]
For real \(r,w\) in physical spherical coordinates, \(V_+\) is the outgoing Hankel expansion of the incident plus scattered wave. The inverse radial polynomials follow from the exact finite half-integer Hankel formula and the leading FF4 normalization. Both \(A_\pm\) are entire in \(z,w\) and satisfy
\[
       \log^+ |A_\pm(z,w)|\le C(1+\sqrt E+E |z|),\qquad E=1+|w|.           \tag{3}
\]
Indeed \(|P_\ell(w)|\le (|w|+\sqrt{1+|w|^2})^\ell\) by the elementary Laplace integral for Legendre polynomials. The \(j\)th absolute Hankel coefficient is at most \(\binom{\ell}{j}(\ell/k)^j\) by bounding each factor in \((\ell+j)!/\ell!\) by \(2\ell\). Use \((1+s)^\ell\le 2^\ell(1+s^\ell)\). The sum of \(X^\ell/(\ell!)^2\) is bounded by \(\exp(2\sqrt X)\); the other sum is bounded by \(\exp(C E|z|)\) using \(\ell^\ell/\ell!\le e^\ell\). This proves normal convergence and (3). Real unique continuation from infinity identifies \(V_+\) throughout the connected own exterior after removing the origin if necessary. Removing a point from a connected three-dimensional domain preserves path connectivity. Its real reflected conjugate \(V_-\) vanishes along with \(V_+\) on the true wall away from that point.

We give the complex-curve argument in full. Use \(t=\sigma w-1\). At any simultaneous root of \(V_+\) and \(V_-\) write \(g=rt\). The two equations \(e^{\pm ikg}=-A_\pm(1/r,w)/r\) imply
\[
       k|\Im g|+\log|r|\le C(1+\sqrt{1+|t|}+(1+|t|)/|r|).                 \tag{4}
\]
There is no vertical curve of roots at fixed \(t\): the product equation \(r^2=A_+(1/r,w)A_-(1/r,w)\) bounds \(|r|\) uniformly for \(t\) in each compact disk. For \(T\ge1\) the common roots over \(|t|\le T\) omit \(g\in i[KT,\infty)\cup-i[KT,\infty)\) for some fixed \(K>1\). In fact on either ray \(|r|\ge K\), and the upper bound in (4) is strictly smaller than \(kKT\) on taking \(K\) sufficiently large, uniformly in \(T\ge1\).

On any positive-dimensional irreducible component \(Y\) of the common zero set, a closed analytic curve in \(\mathbb C_t\times\mathbb C^*_r\), consider
\[
                 h_T=\frac1t\Phi\!\left(\frac{rt}{KT}\right),\qquad
                 \Phi(z)=\frac{z}{1+\sqrt{1+z^2}} .
\]
The square root positive at zero is holomorphic on the plane slit along the two excluded unit imaginary rays, and there \(|\Phi|<1\), since the square of its modulus equals \(|(\sqrt{1+z^2}-1)/(\sqrt{1+z^2}+1)|\). The value at \(t=0\) is removable. On \(|t|=T\), \(|h_T|\le1/T\). At an end \(r\to0\) over \(|t|\le T\), \(h_T\to0\) uniformly by \(\Phi(z)/z\to1/2\). There are no ends \(r\to\infty\) over this disk. Thus a superlevel \(|h_T|>1/T\), if nonempty, would attain an interior maximum away from all ends. The maximum principle on the local normalization propagates constancy on the corresponding connected component of the normalized region \(|t|<T\). This component cannot stay compactly inside that region away from \(r=0\): otherwise its closure, on which the same strictly larger constant persists, would be a compact complex curve with nonconstant holomorphic projection \(t\). Normalization is locally finite and proper on compact subsets, so singularities are not additional ends. We conclude \(|h_T|\le1/T\). At each fixed point of \(Y\), send \(T\) to infinity to obtain \(|r|\le2K\).

On all of \(\mathbb C\) take \(m(t)=\sup\{|r|:(t,r)\in Y\}\), assigning zero at empty fibers. Positive suprema are attained and \(m\) is upper semicontinuous by the uniform bound, closedness in \(\mathbb C\times\mathbb C^*\), and compactness of annuli away from zero. At a point attaining a positive fiber maximum, a nonvertical normalized local branch has coordinate \(t=t_0+u^j\). The submean inequality for \(|r(u)|\) on small circles gives the submean inequality for \(m(t_0)\) by the change of angle. At \(m=0\) it is automatic. Thus \(m\) is bounded subharmonic on the plane and constant. The value is positive, so \(|r|\) attains its global maximum on the curve. The maximum principle on the connected normalization makes \(r\) constant on \(Y\).

At every off-axis real wall point the coordinates \((r,w)\), after taking a meridional section, give a smooth local real curve of simultaneous roots. Indeed rotation invariance gives a nonvanishing tangent in the azimuthal direction, and the cylindrical quotient is regular off the axis. The common complex analytic zero set at each such point therefore has a positive-dimensional germ. Its global component is horizontal by the preceding argument. The identity theorem on that horizontal complex line gives \(V_+(r,w)=0\) for all \(w\) at the wall point's radius. Fix one real \(w_0\in(-1,1)\). As a function of positive real \(r\), \(V_+(r,w_0)\) is analytic and nonzero for all sufficiently large \(r\). Its positive zeros are discrete. Off-axis points are dense in the wall; consequently its continuous radial image lies in this discrete set together with possible zero. A connected such image is a singleton and the wall has points of positive radius. A compact embedded boundary of surface dimension contained in one sphere is both open and closed there; it is the full sphere and bounds its interior material. This proves sufficiency of (1).

For the converse and the exact parameters, center a ball of radius \(a\) at the origin and take \(e=d\). Write \(\xi=ka\). Separation of the incoming plane in Legendre polynomials, followed by the zero trace at \(a\), gives
\[
             f_a(w)=\sum_{\ell\ge0} A_\ell P_\ell(w),\qquad
       A_\ell=\frac{4\pi i}{k}(2\ell+1)\frac{j_\ell(\xi)}{h_\ell^{(1)}(\xi)} .
\]
For fixed positive \(\xi\), \(j_\ell(\xi)=\xi^\ell/(2\ell+1)!!\,(1+O_\xi(1/\ell))\) and \(h_\ell^{(1)}(\xi)=-i(2\ell-1)!!/\xi^{\ell+1}\,(1+O_\xi(1/\ell))\), by the fixed-argument large-order Bessel formulas. Using the central binomial coefficient asymptotics gives the complex estimate
\[
     A_\ell=-4\pi a\,\pi\ell\,\frac{(\xi^2/4)^\ell}{(\ell!)^2}
                                      (1+O_\xi(1/\ell)).
\]
It follows immediately from the Legendre bound used in (3) that \(f_a\), \(f_a^\#\), and the intensity \(f_a f_a^\#/\int |F|^2\) satisfy (1).

Put \(s_n=[w^n]f_a\). The absolute value \(L(n,j)\) of the coefficient of \(w^n\) in \(P_{n+2j}\) is \(2^{-(n+2j)}(2n+2j)!/[j!(n+j)!\,n!]\) by Rodrigues' formula. The ratio \(L(n,j+1)/L(n,j)=(2n+2j+1)/(2(j+1))\). For large \(n\), the ratio of consecutive absolute contributions \(|A_{n+2j}|L(n,j)\) is thus at most \(C_\xi/((j+1)(n+1)^3)\), since \(|A_{\ell+2}/A_\ell|\le C_\xi/(\ell+1)^4\). The leading term \(A_n 2^{-n}\binom{2n}{n}\) has relative error \(O_\xi(n^{-3})\) in this sum. With \(B=\xi^2/2\), this yields
\[
                  s_n=-4\pi a\sqrt{\pi n}\,
                         \frac{B^n}{(n!)^2}(1+O_\xi(1/n)).
\]
Before the positive normalization, \(c_n\) is \(\sum_{p=0}^n s_p\bar s_{n-p}\), a real number. After multiplying by \((n!)^2\), its absolute value is at most \(C(n+1) B^n\binom{2n}{n}\), by summing \(\binom np^2\). For \(p,n-p\ge N\) and large fixed \(N\), \(\Re(s_p\bar s_{n-p})\ge |s_p s_{n-p}|/2\), since both high Taylor coefficients approach the negative real ray. The one midpoint term in this positive part, multiplied by \((n!)^2\), is bounded below by \(c\,n B^n\binom n{\lfloor n/2\rfloor}^2\) for large \(n\). The finitely many edge terms, after the same multiplication, are \(O_N((n+1)^{2N+1}B^n)\); thus they cannot change eventual positivity or the exponential rate \(4B\). This proves (2) and the sign assertion.

The intensity is nonconstant by these coefficients. A nonconstant zonal function on \(S^2\) cannot have two nonparallel axes of revolution: the two infinitesimal rotations and their Lie bracket generate all three rotations. Reversing the axis changes the signs of precisely the odd coefficients. Real analyticity extends equality up to gain on any positive-area aperture to the sphere. If the absolute intensity is measured, scaling gives \(\int |F_{a,k}|^2=k^{-2}\int |F_{\xi,1}|^2\) with strictly positive right-hand numerator, so that \(k\) and then \(a\) follow. Finally a translation by \(c\) multiplies the complex field by \(e^{ik(d-\theta)\cdot c}\); two such phases agreeing on the open set where \(f_a\ne0\) imply the two centers coincide. ∎

The exact partial-wave coefficients use the plane-wave and large-order formulas in [DLMF §10.60](https://dlmf.nist.gov/10.60) and [DLMF §10.19](https://dlmf.nist.gov/10.19). The axial growth argument is the axial specialization of native Rethlas Proposition 224 and is proved here directly. The previous finite-azimuthal-intensity result supplies axiality for arbitrary competitors. The passage from an uncalibrated intensity to the centered small-growth factor, the coefficient limit and the orientation test are additional steps. Earlier work determining a radius within a preassigned class of balls includes [Liu and Zou, IMA J. Appl. Math. 72 (2007)](https://www.math.cuhk.edu.hk/~zou/publication/ima_applmath07liu.pdf).
