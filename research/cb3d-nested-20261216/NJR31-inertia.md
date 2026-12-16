# NJR31-1. Arbitrary compressions of the two real end-normalized stream kernels

This is a limitation on a proposed proof, for the actual prescribed pure plane. It does **not** supply another wall. All the generated fields below are derivatives of the same true exterior solution. One does not know that those derivatives satisfy the Dirichlet condition on either complete wall.

## Statement

Put $p=e^{ikz}$ with its exact unit coefficient, $u=U_A$, $s=u-p$, and $D=-i\partial_z$. The true solution is axial by invariance and uniqueness. In a hypothetical strict match $u=U_B$ in the exterior of $B$ by Rellich, with $B$ also axial by tangency of the axial generator at nonzero pressure and density of those points. Fix any
\[
              R>\max_{\bar A}\rho,\qquad z_0\in\mathbb R .
\]
In particular $R$ can be an ordinary radius in the outermost part of $B$, and $(R,z_0)$ may be a point of its wall. For polynomials $P$ with $P(k)=0$ write
\[
 f=P(D)u=P(D)s,\qquad Y=f_\rho,\qquad v=f_z-ikf .
\]
Use the sesquilinear polarizations $\mathcal T,\mathcal V$ of the two quadratic forms
\[
 \mathcal T(P)=R\int_{z_0}^{\infty}\Im(\bar Y Y_\rho)(R,z)\,dz,\qquad
 \mathcal V(P)=R\int_{z_0}^{\infty}\Im(\bar v v_\rho)(R,z)\,dz.
\]
These are exactly the N223 primitives normalized from the upper remote axis, on the outer cylinder and without traversing any cut. The sign follows from $\partial_z T=-\rho\Im(\bar Y Y_\rho)$. No torus period or axis difference is set equal to zero.

Allow any finite list of homogeneous complex-linear constraints on $P$, including finite orders of wall evaluations at finitely many points, or any specified cross entries of these forms with fixed fields. Let $a$ be the outgoing amplitude of $s$, as a function of the directional cosine $c$. Fix $N\ge0$ and a bounded interval $J$ with interior. Use the cost
\[
 C(P)=\|P(kc)a(c)\|^2_{H^N(-1,1)}
  +\sum_{j+\ell\le N}\|\partial_z^j\partial_\rho^\ell f(R,\cdot)\|^2_{L^2(J)}.
\]
Then for **any** two Hermitian $m\times m$ matrices $A_1,A_2$ and any $\epsilon>0$, there exist $m$ polynomials satisfying all these constraints, with
\[
     [\mathcal T(P_i,P_j)]=A_1,\qquad
     [\mathcal V(P_i,P_j)]=A_2,\qquad
     \sum_j C(P_j)<\epsilon .                                      \tag{1}
\]
In particular arbitrarily many fixed derivatives of all remote angular moment densities can be made uniformly small. This includes the powers for each fixed additional polynomial label, by increasing $N$. If desired one can also require all generated jets through any finite order to vanish at $(R,z_0)$, so that the local $K$ entries there vanish exactly. Adding a generated field to the original solution preserves the incident wave exactly, and can preserve any finite list of actual local wall jets exactly. Equations (1) do not allow imposing all points on a wall.

## Exterior angular spectrum and density

Use the vertical transform with kernel $e^{-i\eta z}$. By the outgoing radial representation of N108 and NRP24-2, for $\eta\ne\pm k$,
\[
 \widehat{s}(R,\eta)=F(\eta)K_0(R\lambda),\qquad
 \lambda=\sqrt{\eta^2-k^2-i0},\qquad
 m(\eta)=R\partial_R\log K_0(R\lambda).
\]
Here $F$ is minus the integral of $I_0(\rho\lambda)e^{-i\eta z}\rho q_A$ on the true meridian of $A$. These formulas also follow by solving the transformed radial equation with the regular and outgoing solutions, with Wronskian $-1/R$. They involve the usual three-dimensional radial measure and regularity at the axis. In particular $F$ is entire in $\eta$, since $I_0$ is even and the wall is compact. On $|\eta|<k$ it is a nonzero constant multiple of $a(\eta/k)$ by the far-field layer formula. It is not identically zero, since a zero far field would force $s=0$ and contradict $u=0$ on $A$. Thus $\widehat s$ is nonzero almost everywhere. At the two thresholds the possible logarithms are locally square integrable. Beyond them its decay has an exponential margin $R-\max_{\bar A}\rho>0$ up to polynomial factors. All vertical traces used here are ordinary $L^2$ functions by the spherical expansion, leaving no delta functions at the thresholds.

For any compact open-band-avoiding interval $I$ strictly in one of the two evanescent rays, avoiding zeros of $F$, we may approximate arbitrary smooth spectra $b$ supported in its interior by $\widehat f=P\widehat s$. This approximation holds in any fixed polynomially weighted $L^2$ including all required radial derivatives, and $P$ tends to zero in $C^N([-k,k])$. Indeed choose a positive $\delta<R-\max_{\bar A}\rho$. The target $b/((\eta-k)\widehat s)$ is smooth and compactly supported, extended by zero. Its Fourier inversion can be approximated with all derivatives up to order $N$ in the sup norm weighted by $e^{-\delta|\eta|}$ by finite sums of real-frequency exponentials. Truncate the absolutely integrable inverse transform, then take Riemann sums, using $\sup |\eta| e^{-\delta|\eta|}<\infty$. Every such exponential is in the closure of the polynomials in this norm. Otherwise a separating continuous functional would give a holomorphic function of the frequency on the strip $|\Im \zeta|<\delta$ by application to $e^{i\zeta\eta}$, with every derivative zero at zero. This proves the claim by multiplying the approximating polynomials by $\eta-k$. Radial derivative multipliers are generated by $1,m$ and the radial equation and grow at most polynomially, with $m$ bounded near the thresholds. The half-line integrals and all terms in the cost converge in this approximation.

## Half-line kernel

Initially restrict to a single such evanescent interval and write $h(\eta)=\widehat f(R,\eta)$ there. Thus $m$ is real and
\[
 \widehat Y=(m/R)h,\quad \widehat{Y_\rho}=(\eta^2-k^2-m/R^2)h,\quad
 \widehat v=i(\eta-k)h,\quad \widehat{v_\rho}=i(\eta-k)(m/R)h.
\]
Write $\alpha,\beta$ for two real coefficients, not both zero. The kernel of $\alpha\mathcal T+\beta\mathcal V$ against $\bar h(\xi)h(\eta)$, apart from the positive factor $1/[2(2\pi)^2]$ and the phase $e^{i(\eta-\xi)z_0}$, is
\[
 \frac{\alpha[(\eta^2-k^2)m(\xi)-(\xi^2-k^2)m(\eta)]
       +\beta(\xi-k)(\eta-k)[m(\eta)-m(\xi)]}{\eta-\xi}.
\]
Indeed the half-line integral gives $\pi\delta(\eta-\xi)+i\,\mathrm{pv}(\eta-\xi)^{-1}$ after removal of the phase. The skew numerator cancels the delta and removes the diagonal singularity. Put
\[
 w(x)=m(x)/(x-k),\qquad L(x)=(\alpha-\beta)x+k(\alpha+\beta),\quad
       g(x)=w(x)/L(x).
\]
Shrink the interval to avoid zeros of $L$. Upon division by $(\xi-k)(\eta-k)$ the kernel becomes
\[
       -L(\xi)L(\eta)\frac{g(\eta)-g(\xi)}{\eta-\xi}
                             +\beta(w(\xi)+w(\eta)).                    \tag{2}
\]
All omitted congruence factors are invertible on that interval. The last term has rank at most two.

## Infinite inertia with local costs

For any real $M$ the kernel of $\alpha\mathcal T+\beta\mathcal V-M C$ has infinitely many positive and infinitely many negative directions on the polynomial space. The two signs may use different rays. Here and below, infinitely many directions means definite subspaces of arbitrarily large finite dimension.

For clarity, a continuation fact used to prove this assertion is elementary. A Hermitian kernel holomorphic in its second variable and antiholomorphic in its first near a real interval, continued with these properties on an interval neighborhood joined to a connected upper-half-plane domain, cannot acquire additional negative squares. If all sample matrices on the interval have negative index at most $n$, the same holds for derivative tests at an interior point by finite differences and limits. Taylor expansion and limits give the bound throughout a small disk, including mixed matrices with previously obtained points. Repeat along finite chains of disks for any finite list of points. For the divided difference of $g$ the continued kernel is
\[
          (g(z)-\overline{g(w)})/(z-\bar w).
\]
It has the required holomorphy on the upper half-plane away from poles and in a sufficiently small disk around the starting real point, with the removable singularities there interpreted by reflection. The argument applies as well after adjoining any kernel analytic in the same variables. The positive index follows by negation.

On the negative evanescent ray continue the square root from its positive real value into the upper half-plane. On $(-k,k)$ its upper boundary value is $-i\sqrt{k^2-x^2}$, and on $(k,\infty)$ it is $-\sqrt{x^2-k^2}-i0$. Consequently the continued $m$ has **strictly positive** boundary imaginary part on both intervals. The first assertion follows from the outgoing Hankel Wronskian. For the second, use $K_0(-t-i0)=K_0(t)+i\pi I_0(t)$, giving imaginary part $\pi/(K_0(t)^2+\pi^2 I_0(t)^2)$ for the logarithmic radial derivative. The continuation of $m$ is meromorphic in the upper half-plane, and isolated poles can be bypassed. When $\alpha\ne0$, $L(k)=2k\alpha\ne0$, so the upper boundary imaginary part of $g$ has opposite signs on small intervals immediately to the left and right of $k$. When $\alpha=0$, the denominator is $-\beta(x-k)^2$. Use the negative and positive evanescent rays separately. In the latter continuation the square root over $(-k,k)$ is $+i\sqrt{k^2-x^2}$ and the sign of $\Im m$ is reversed. This supplies both needed signs.

In the limiting compact-band test the first term of $C$ is zero. The second is an analytic kernel obtained from integrals over a **bounded** interval in $z$ of the above Fourier factors and radial derivatives. After the congruences in (2) it is still bounded near any fixed finite set of ordinary points of either continued interval away from poles, $k$ and the root of $L$. Likewise the rank-two term is bounded there. Choose arbitrarily many distinct real points $x_j$ in one of the intervals of definite boundary sign and use the continued matrix at $x_j+i\delta'$ for $\delta'\downarrow0$. Its divided-difference diagonal diverges as $\Im g(x_j+i0)/\delta'$, while all off-diagonals and the additional kernels stay bounded. The nonvanishing diagonal congruences do not alter this argument. Using the two signs gives both infinite indices by the continuation fact. Smooth test spectra approximating point masses on the original real interval retain any strict finite index witness, since the kernel there is continuous. The polynomial density already proved carries these finite-dimensional witnesses back to the physical jet space. This proof works for each fixed $M$, however large.

## Passing to arbitrary finite compressions

Intersect with the kernels of the prescribed finitely many linear constraints. Each finite-dimensional definite space loses at most their number in dimension, even if these functionals are not continuous in the spectral norm. The cost is a positive squared norm on polynomials since $a$ does not vanish identically. On its unit sphere the joint numerical range $(\mathcal T,\mathcal V)$ is convex. Indeed on the complex span of any two unit vectors this is the numerical range of one complex matrix, or directly the affine image of the two-dimensional unit sphere in $\mathbb R^3$ under a map to $\mathbb R^2$, hence filled. In each unit direction its supremum is infinite by the preceding argument with arbitrary $M>0$. For any prescribed radius choose finitely many such images with supporting values strictly larger than that radius in every direction by compactness of the circle. Their convex hull contains the corresponding disk. After scaling, any prescribed pair of real values is obtained with arbitrarily small cost.

Every pair of Hermitian matrices is a finite sum of terms $(t_j b_j b_j^*,v_j b_j b_j^*)$, by diagonalizing the two separately. For each term choose a polynomial taking the two scalar values and having arbitrarily small cost. At each step impose both forms' complex linear orthogonality to every previously chosen polynomial. This is only a finite additional list. Combining the polynomials with coefficients $\overline{(b_j)_i}$ gives (1), with costs as small as required by the triangle inequality. This proves the statement.

## Limits for the actual problem

The exact remote pure law of N223 holds for every generated field, with the outgoing amplitude multiplied by $P(kc)$. An added smooth incident density generally gives an opposite Hankel branch on the propagating band, so the pure full-column identity cannot be substituted for it. The evanescent argument can also survive mixed illumination when the scattered amplitude is nonzero, since the extra entire illumination only affects the propagating interval and the polynomial approximants there are small. Thus there is no conflict with R998. The theorem obstructs a finite-rank or finitely constrained sign transfer of the angular law to these physical half-cylinders even for the pure input. It does not bound the near-field size of a sequence of changing jets over an unbounded column. In particular it does not exclude a proof using the complete continuum of wall constraints or a nonlocal identity that couples them.