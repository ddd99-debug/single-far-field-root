# NCL25. Positive radial transfer of the nonconstant face data

With (1)–(4) of NCL25-faces let $D$ denote either $G$ or $F-F_0$. These are zero-mean periodic functions of $\theta$. All the statements are for the full physical field in $r>R_A$. If $R_A<r<R_B$ this includes the open shell segments.

## A true half-period grid

Set $m=1,\ \beta=0$. For any $R_A<r_1<r_2$ one has
\[
  D(r_2,\cdot)=e^{-\delta k(r_2-r_1)}
                  \,\mu_{r_1,r_2}*D(r_1,\cdot),\qquad
                       \delta=2\sqrt3-3>0,                           \tag{5}
\]
where $\mu$ is a smooth probability density on the circle, strictly positive everywhere, the same for both choices of $D$. The angular measure in convolutions is normalized. The missing zero mode is artificially chosen only for this positive extension. Its actual physical value remains (4).

Here are details proving (5), including the sign with the cylindrical potential. At a current radius $r$ set $V(s)=3/[4(r+s)^2]$ for $s\ge0$. Put
\[
 M(\lambda)=-v_\lambda'(0),\qquad
 v_\lambda''=(\lambda+V)v_\lambda,\qquad v_\lambda(0)=1,\quad
 v_\lambda(+\infty)=0\qquad(\lambda>0).
\]
This positive decaying solution exists uniquely by the elementary half-line construction or the Green series below. For $n\ne0$ the desired infinitesimal damping is
$M_n=M(4k^2 n^2-k^2)$ by (3). We use two simultaneous estimates
\[
 M(\lambda)-\sqrt\lambda=\int_0^\infty e^{-\lambda s}d\nu(s),
 \qquad 0\le d\nu(s)\le (1-e^{-Cs})\frac{ds}{2\sqrt\pi\,s^{3/2}},
 \qquad C=3/(4r^2).                                                \tag{6}
\]

To verify (6), express $v_\lambda$ as the positive iteration of
\[
 e^{-\sqrt{\lambda+C}\,x}
  +\int_0^\infty G_{\lambda+C}(x,y)(C-V(y))v_\lambda(y)\,dy ,
\quad
 G_a(x,y)=\int_0^\infty e^{-as}
      \frac{e^{-(x-y)^2/(4s)}-e^{-(x+y)^2/(4s)}}{\sqrt{4\pi s}}\,ds .
\]
The integral operator has sup norm at most $C/(\lambda+C)$ and maps functions vanishing at infinity to such functions. It is the Dirichlet Green operator of $-\partial_x^2+a$ followed by multiplication. Each factor as a function of $\lambda$ is a Laplace transform of a positive measure, using also the elementary Gaussian formula
$e^{-\sqrt\lambda x}=\int_0^\infty e^{-\lambda s}x e^{-x^2/(4s)}ds/(2\sqrt\pi s^{3/2})$ for $x>0$. Multiplication, positive integration and increasing summation preserve this representation. The two Wronskian comparisons with the constant potentials $0$ and $C$ give, respectively,
\[
 M-\sqrt\lambda=\int e^{-\sqrt\lambda y}V(y)v_\lambda(y)\,dy,\quad
 \sqrt{\lambda+C}-M=\int e^{-\sqrt{\lambda+C}y}(C-V(y))v_\lambda(y)\,dy .
\]
Both are transforms of positive measures. Their sum has the explicit representing density on the right of (6) by direct integration. Uniqueness follows by exponential damping and polynomial approximation in $e^{-s}$, proving (6).

Define $M_0=\delta k$ for the artificial mean. We show that the circle multiplier with coefficients $M_n$ has strictly negative kernel off the origin. Write its distribution kernel as $K(\theta)=\sum_n M_n e^{in\theta}$, using Abel summation off zero. First it has its maximum there at $\pi$. Indeed put
$\Theta_s(\theta)=\sum_{n\in\mathbb Z}e^{-4k^2n^2s}e^{in\theta}$.
For $0<\theta<2\pi$,
\[
 K(\theta)-K(\pi)
 =-\int_0^\infty e^{k^2s}\big(\Theta_s(\theta)-\Theta_s(\pi)\big)
                  \left(\frac{ds}{2\sqrt\pi\,s^{3/2}}-d\nu(s)\right)
 \le0 .                                                          \tag{7}
\]
For the square root term use
$\sqrt\lambda=\int(1-e^{-\lambda s})ds/(2\sqrt\pi s^{3/2})$.
One may evaluate first as a distribution away from zero. In the difference the constant terms disappear. At small $s$ the circle heat kernel is exponentially small on compact sets away from zero by the Gaussian sum. At large $s$ its difference from the mean is $O(e^{-4k^2s})$. For the minimum of $\Theta_s$ at $\pi$, start circle heat evolution with even nonnegative smooth bumps nonincreasing from $0$ to $\pi$. Their derivative solves the Dirichlet heat equation on $(0,\pi)$ and remains nonpositive. Take bumps of mass one converging to a point.

At $\pi$ the correction from $\nu$ is nonpositive, because it is the integral of $e^{k^2s}(\Theta_s(\pi)-1)$ against $\nu$. The base square root coefficients give the bound
\[
 K(\pi)\le \delta k-k+
        4k\sum_{n\ge1}(-1)^{n-1}\left(n-\sqrt{n^2-1/4}\right)<0 .
\]
Indeed $\sum_{n\ge1}(-1)^n n=-1/4$ in the Abel convention and the alternating sum is strictly below $1-\sqrt3/2$. These evaluations agree with the distribution calculation since the leading kernel of $|n|$ is $-1/(1-\cos\theta)$ off zero and the remaining Fourier coefficients are a sum of decreasing alternating corrections at $\pi$.

For clarity, the operator on smooth $f$ is
\[
 Mf(\theta)=M_0 f(\theta)+
 \operatorname{pv}\int (f(\theta)-f(\theta-s))[-K(s)]\frac{ds}{2\pi}.
\]
The leading $|n|$ term has this formula by direct integration. After subtracting it the coefficients are $O(1/|n|)$ by (6), so the remaining kernel belongs to $L^2$ and no point-supported correction is lost. Thus for each real projection of $e^{M_0(r-r_1)}D$ the maximum does not increase and the minimum does not decrease under $\partial_r D=-MD$. The radial dependence of $M$ is allowed. Equivalently define the propagation on *all* smooth initial data by using the above artificial mean and multiplying the other modes by $\exp(-\int_{r_1}^{r_2}M_n(r)\,dr)$. The factors decay exponentially in $|n|$ at positive times. After undoing the mean damping this is convolution by a smooth nonnegative kernel of mass one, by the preceding maximum principle. A zero of this normalized kernel at any positive time would have strictly positive time derivative there by the integral formula, contradicting nonnegativity at earlier positive times. This proves (5).

## Simultaneous control for all propagating latitudes

Fix $R>R_A$ and take any integer $m$ with $Q=2km\ge20(k+1/R)$. For both choices of $D$, every $-k<\beta<k$ and $r_2\ge r_1\ge R$,
\[
         \|D(r_2)\|_\infty\le e^{-Q(r_2-r_1)/4}\|D(r_1)\|_\infty .  \tag{8}
\]
No reality of the shifted kernel is used. On the mean-free functions the symbol splits as
\[
 M((nQ+\beta)^2-k^2)=Q|n|+\beta\operatorname{sgn}n+E_n,\qquad
 |E_n|\le\frac{2(k^2+3/(4R^2))}{Q|n|}.
\]
This follows by comparison with the two constant potentials in (6), rationalizing the square roots. The last operator has sup norm at most $4(k^2+3/(4R^2))/Q$ by Parseval and the circle $L^1$ bound.

At a maximum of the modulus normalize the function to $f(0)=1$, $\|f\|_\infty=1$, using translation and complex rescaling. Write
\[
  I=\Re |D_\theta| f(0)
    =\int \frac{1-\Re f(s)}{1-\cos s}\frac{ds}{2\pi}\ge 1/2 ,
\]
where $|D_\theta|$ denotes the multiplier $|n|$ and the last inequality uses zero mean. The real part of the $\operatorname{sgn}n$ multiplier there has absolute value at most $2\sqrt I$ by its imaginary cotangent kernel, Cauchy–Schwarz, $|\Im f|^2\le2(1-\Re f)$ and $(1-\cos s)\cot^2(s/2)\le2$. Consequently the real damping at this maximum is at least
\[
 QI-2k\sqrt I-4(k^2+3/(4R^2))/Q\ge Q/4 .
\]
This yields (8) by the upper derivative inequality for the maximum over the compact circle. If the norm vanishes the coefficients give zero thereafter. Both (5) and (8) concern the true uncut meridian data and retain all evanescent modes. They allow arbitrary regularity of a smooth extra illumination at the propagating latitudes since such an illumination changes only $F_0$ in these formulae.
