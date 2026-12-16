# N333. The exact spectrum of a limiting axial dilation

Use the one-sheet finite collar, clearance and one compact member as in N327. Consider a true joint root on the **same** straight axial access with parameters
\[
          x\downarrow0,\qquad y(x)/x\longrightarrow e^{2T}>1,
                          \qquad T<\infty .                         \tag{1}
\]
In this note write $B$ for the fixed positive anchor parameter called $T$ in N327; this use as a scalar is local to this note. Use the cosine with weight $\sqrt{y-x}$ and fixed phase as there. Extract any normal limit
\[
   \mathcal F(s)=\lim_{\delta\downarrow0}F_B(\delta e^s)
\]
along a sequence, on a fixed strip $|\Im s|<a$ around the whole real axis. Such subsequences exist with uniform bound by N327 §1. Then
\[
   \mathcal F(s)=c_0+\sum_{\nu\in\Lambda_T} c_\nu e^{i\nu s},\qquad
   \Lambda_T=\left\{\nu\in\mathbb R:
       \int_{-T}^T\frac{e^{i\nu u}\,du}{\sqrt{\cosh T-\cosh u}}=0
                   \right\}.                                      \tag{2}
\]
The sum is absolutely convergent with exponentially decaying coefficients on the real axis, and on narrower strips. At every real $s$, up to a fixed nonzero common factor and additive vector, $\mathcal F(s)$ is a value of the two-entry limiting profile of N325 on a fixed compact set of the **real axial line** in $D$, with the two turns allowed. Indeed the second root must supply the compact member, since (1) tends to $a_*$. In degree two it is real on the axis by conjugation. In this last assertion we use degree two, or assume an axial compact member when the degree is higher.

## 1. Abel extraction

Continue the proof of N327 using precisely (2) there, with $G=\pi F_B/\sqrt{B-x}$, $g_1=f/\sqrt{B-x}$. Differentiate its twice-integrated identity. The remainder from the smooth kernel $b_1$ is bounded near 0 by $\int_0^B C|g_1|<\infty$, using the proven $x^{-1/2}$ bound. The upper endpoint term $-G(B)/\sqrt{B-x}$ from differentiation is bounded there as well. Consequently for fixed $u>0$,
\[
  \lim \sqrt\delta\,f(\delta u)=
       -\int_u^\infty\frac{(d/dr)\mathcal F(\log r)}{\sqrt{r-u}}\,dr .
\]
In detail restrict the differentiated integral first to a small fixed neighborhood of zero. The derivative of the factor $(B-x)^{-1/2}$ costs only a bounded term. Change variables $x=\delta r$; the differentiated angular trace is bounded after scaling by $C/r$ and converges locally uniformly by holomorphy. This proves convergence also locally uniformly for $u>0$, by the same integrable tail bound and the translated integrable square-root singularity. In log variables the limiting normalized unweighted axial trace is
\[
       D(s)=\lim\sqrt{\delta e^s}\,f(\delta e^s)
                =-\int_0^\infty
                    \frac{\mathcal F'(s+u)}{\sqrt{e^u-1}}\,du .      \tag{3}
\]

Apply (2) of N327 at $x=\delta e^{s-T}$ and the actual $y(x)$ of (1). The weighted cosine at the root tends to zero, since the known half-sum is bounded and its weight tends to zero. The cos factor in the interval integral tends to one. Scale the interval linearly to handle both integrable endpoints and pass to the limit. Then make the change of integration parameter $r=e^{s+u}$. The identity
\[
     (r-e^{s-T})(e^{s+T}-r)=2e^s r(\cosh T-\cosh u)
\]
gives
\[
                 \int_{-T}^T\frac{D(s+u)}{\sqrt{\cosh T-\cosh u}}\,du=0 .
\]
At a nonzero real frequency the multiplier in (3) never vanishes: the integral of $e^{i\nu u}/\sqrt{e^u-1}$ on the positive half-line has strictly positive real part by the positive binomial series in $e^{-u}$, each term being the transform of a decaying exponential, with summable integrals. Fourier transformation of the bounded functions as tempered distributions therefore gives the support in (2) together with zero. All smoothing kernels used here have all moments integrable and their multipliers and derivatives are bounded, apart from the explicit first derivative.

## 2. Frequency arithmetic

Put $p=\pi/T$. Except for finitely many values the positive elements of $\Lambda_T$ form one sequence
\[
 \nu_j=p(j+3/4)+\frac{A}{j+3/4}
           +\frac{B_3}{(j+3/4)^3}+O(j^{-4}),\qquad
                 A=\frac{\coth T}{8\pi}>0 .                         \tag{4}
\]
To see this expand the kernel at $u=T-r$ as
\[
   (\sinh T)^{-1/2} r^{-1/2}
        (1+\tfrac14\coth T\,r+a_2 r^2+a_3 r^3+O(r^4)).
\]
The other end has the same expansion. With a smooth cutoff, the Fourier term of $r^{m-1/2}$ is $\Gamma(m+1/2)(i\nu)^{-m-1/2}$ up to an arbitrarily high inverse power, for $\nu>0$. This follows by exponential regularization of the full half-line and integration by parts on the cutoff complement more times than $m+1$. For the remainder use the size estimate on $r<1/\nu$ and integrate by parts five times away from zero with a scaled cutoff; the result is $O(\nu^{-9/2})$. The same argument with a factor $iu$ gives the differentiated expansion. Thus after the leading positive factor the transform equals
\[
 \cos(\nu T-\pi/4)(1+b_2/\nu^2)
       +\sin(\nu T-\pi/4)(\coth T/(8\nu)+b_3/\nu^3)+O(\nu^{-4}).
\]
The differentiated leading term shows there is one simple zero in each sufficiently late small neighborhood of a cosine zero and none elsewhere at large frequency. Substitution gives (4), with the value of $B_3$ immaterial. Negative frequencies are the reflected sequence. The entire transform is nonzero at zero, so the whole set including the extra zero frequency is uniformly separated.

This proves also the series statement. A compact smooth frequency cutoff about any one point leaves a polynomial times the corresponding exponential, by point support of the localized distribution. It is bounded by the convolution norm, so is a constant multiple. On translating the real line by any imaginary displacement inside the bounded strip, its coefficient is multiplied by $e^{-\nu\Im s}$ by the Cauchy–Riemann equations, tested after localization. The cutoff can always be chosen a translate of the same function, so its convolution norm is uniform. This gives the stated exponential bounds. The series coincides with the distribution by local frequency testing.

We record two elementary consequences for the signed nonzero frequencies.

1. For any fixed nonzero member $\nu$, for all sufficiently large $|\omega|$ in the set, the sum $\nu+\omega$ has only the unordered representation $\{\nu,\omega\}$ as a sum of two nonzero members. If one summand in another sequence of representations stays bounded, pass to a constant one. The other index then differs by a fixed integer from that of $\omega$ along a subsequence. A nonzero such offset cannot give an exactly fixed difference for arbitrarily large indices, by the nonzero $A$ term of (4) and the $O(j^{-3})$ precision after it. If both summands diverge in modulus take $\omega>0$ by reflection. Compare leading lattice terms. After subselection the constant offsets must agree exactly, since counts are integral and the remaining corrections tend to zero. For two positive large summands the sum of the two corrections is strictly larger than that at $\omega$, by the strictly positive decreasing correction eventually and each index being smaller. For opposite signs the positive term is of larger index than the negative one, so the net correction is negative. Neither can equal the positive correction at $\omega$.
2. Nonzero sums of two members have uniformly bounded representation count. It suffices to consider large summands by separation and the finite number of others. After fixing signs and the integer sum (or difference) of indices there are at most two ordered possibilities: the correction in (4) is strictly decreasing and strictly convex on large integer indices, by the $A$ term with the displayed precision. Pair sums at a fixed index sum are strictly monotone up to exchange, and differences at a fixed nonzero index difference also strictly monotone. The index sum or difference has only a bounded number of possibilities. The excluded zero sum is handled by Cauchy–Schwarz. Hence trigonometric sums $P$ on this spectrum satisfy
\[
                   \|P\|_{4,\mathrm{mean}}\le C_T\|P\|_{2,\mathrm{mean}}
\]
by expanding the square, with means on long real intervals. Vector sums use this estimate in each component.

No assumption in this calculation requires (1) to hold for an arbitrary physical root. A constant scaled trace or a root without a fixed finite limiting ratio is not excluded.
