# NPY33-3. The critical power window in the phased Newton norm

Use NPY33-2, $m>0$, $x(\lambda)=m^2/(m^2+\lambda)$ and $t(\lambda)=-\log x(\lambda)$. Set
\[
 \rho=\sqrt{x_k}\in(0,1),\qquad n=\rho N+O(1)\ \text{integer},
 \qquad t_0=-2\log\rho,\qquad \delta=N^{-2/3}.
\]
For any fixed smooth wall channel $h$ with $c_h=\langle h,\Gamma U_A^{+,d}\rangle\ne0$, and every $\sigma>0$,
\[
             K_{n,N}(\mathbb C h)\ge c_\sigma N^{2/9-\sigma}
                         \quad\text{for all large }N.                 \tag{1}
\]
This lower bound is not claimed optimal. If $c_h=0$ the costs are bounded by NPY33-2. The statement is for the indicated integer windows. For general $n/N\to\rho$ the ratio alone does not specify the answer. Diagonal sequences from the two strict inequalities of NPY33-2 give bounded as well as diverging examples when $c_h\ne0$. In taking the bounded diagonal the scattered correction bound is independent of the ratio, and the evaluation term can be made smaller than one in each sequence.

The filters proving (1) are independent of $h$ and of the unknown physical trace. The hypothesis $c_h\ne0$ is still needed for their numerator after transfer to the physical geometry.

## Two signs in a local spectral band

Use $\widehat f(\omega)=\int e^{-i\omega t}f(t)\,dt$. Write $f=f_++f_-$ for the positive and negative frequency parts. For $\chi\in C_c^\infty((0,\infty))$ equal to one near $t_0$,
\[
 \mathcal N\big((\chi f)(t(H))\Gamma^*h\big)
 \le C\big(\|f\|_{L^2(\mathbb R)}+\|f_-\|_{H^1(\mathbb R)}\big).      \tag{2}
\]
The derivative only on one side is essential.

Use spectral inversion in $b=\sqrt\lambda$ with density
\[
 \frac b{\pi i}\,(R^+(b)-R^-(b))\Gamma^*h,\qquad
 R^\pm(b)=(H-(b\pm i0)^2)^{-1}.
\]
This identity follows on compact tests as in NPY33-2. The single layers and actual correction at the inner wall (76-DR545) give uniform local $L^2$ bounds and, beyond a housing,
\[
 R^\pm(b)\Gamma^*h=\frac{e^{\pm i b r}}{r}
 \big(A^\pm_0(b,\theta)+r^{-1}A^\pm_1(b,\theta)+O(r^{-2})\big).
\]
The same estimates hold after any fixed number of $b$ derivatives inside parentheses, directly from the compact kernels on the positive band. Include the smooth density factor and cutoff in the amplitudes. The local part of (2) follows by the dual Hardy inequality $\mathcal N(v)\le 2\|r v\|_2$ and Cauchy-Schwarz. The $r^{-1}A_1$ and remainder terms in parentheses cost $C\|f\|_2$ by this inequality and respectively Plancherel in $b$ and direct integration.

For the incoming leading term after modulation the radial factor is $e^{-i(b+k)r}$. Integrate by parts in $r$ against $r\psi(r,\theta)$ for a smooth compact test, with a smooth fixed spatial cutoff. Division by $b+k$ is bounded, and Plancherel in $b$ and $\|\partial_r(r\psi)\|_{L^2(dr\,d\theta)}=\|\partial_r\psi\|_{L^2(dx)}$ give cost $C\|f\|_2$, including the transition annulus. For the outgoing leading term with $f_-$, the dual Hardy inequality requires one factor $r$, paid for by one $b$ derivative in Plancherel. For the outgoing term with $f_+$ use its Fourier integral. For each $\omega>0$ the phase
\[
                       r b+\omega \log(1+b^2/m^2)
\]
has derivative $\ge c(r+\omega)$ on the band. Integration by parts in $b$ gives bounds $C_M(1+r+\omega)^{-M}$ on the end. Cauchy-Schwarz in $\omega$ pays the Hardy weight using only $\|f\|_2$. The argument first applies with smooth frequency cutoffs and extends by the indicated norms. This proves (2).

We also use the off-band estimate of NPY33-2. For
\[
      \sum_{l=0}^4\sup_{t\ge0,\; |t-t_0|>c}
                                 e^{5t}|f^{(l)}(t)|\le E,           \tag{3}
\]
where $\chi=1$ for $|t-t_0|\le 2c$, the complementary term costs $O(E)$. Indeed the even multiplier $(1+\xi^2)((1-\chi)f)(t(\xi^2))$ and its first four derivatives have integrable norms $O(E)$, so the cosine propagation estimate there applies.

## Exact power sums with one-sided frequency control

Let $L=48$, $M=140$, $\varepsilon>0$ sufficiently small, $D=\delta N^\varepsilon$ and $\beta=(2/(3\pi))\log N$. Define an input on negative times by
\[
 w(-x)=(x/\delta)^{L-i\beta}(1+x/D)^{-M},\quad x>0,
        \qquad w(s)=0\quad(s\ge0).
\]
Use the full-line multiplier
\[
   \widehat f(\omega)=B_N(i\omega)\widehat w(\omega),\qquad
   B_N(z)=\prod_{j=n}^N\frac{j-z}{j+z},\qquad
   T_N=2\sum_{j=n}^N\frac1j=t_0+O(N^{-1}).
\]
By partial fractions $B_N$ corresponds to a constant times the identity plus a causal convolution with a finite sum of exponentials $e^{-jt}$. Since $w$ vanishes on positive times, $f(t)$ there is exactly a sum of $e^{-jt}$ for $n\le j\le N$. Continuity gives the same formula at zero. Thus $f(t(H))\Gamma^*h$ uses precisely the allowed powers with $m^{2j}$ absorbed in the coefficients.

The multiplier is unimodular. Scaling $x=D y$ gives
\[
 \|f\|_2\le C N^{-1/3+\varepsilon(L+1/2)}.
\]
In the Fourier integral for $\widehat w(-q)$, $q>0$, the oscillatory term is $e^{-iqx}$. Rotate $x$ downward by $\theta=\pi-\eta$ with fixed small $\eta>0$. The only pole from the rational factor lies outside the sector, and the origin and outer arc integrals vanish by the powers $L,M$. This gives
\[
 |\widehat w(-q)|\le C_\eta D (D/\delta)^L e^{-\theta\beta}
                                          (1+qD)^{-L-1}.
\]
Indeed the logarithmic phase contributes $e^{-\theta\beta}$ and one uses $|1+e^{-i\theta}y|\ge c_\eta(1+y)$ and $e^{-qD y\sin\theta}$. Consequently
\[
       \|f_-\|_{H^1}\le C_\eta N^{1/3+\varepsilon L-2\theta/(3\pi)}.   \tag{4}
\]

The positive-time tails satisfy (3) with $E=O(N^{-1})$. For $a=5$ the Fourier transform of $e^{at}f$ is $B_N(-a+i\omega)$ times that of $e^{at}w$, directly by the causal convolution for $n>a$. The centered multiplier $C_N(\omega)=e^{iT_N\omega}B_N(-a+i\omega)$ satisfies
\[
     |\partial_\omega^l C_N|\le C_l\delta^l(1+|\delta\omega|)^{2l},
                       \qquad 0\le l\le12 .
\]
The modulus is bounded by $\prod_{j=n}^N(j+a)/(j-a)=O(1)$. For the logarithm, the first derivative after centering is $O((1+|\omega|)^2/N^2)$ from the difference of $j/(j^2-z^2)$ and $1/j$ at $z=-a+i\omega$. The second costs $O((1+|\omega|)/N^2)$ by direct differentiation, and orders $l\ge3$ cost $O_l(N^{1-l})$ since $|j\pm z|\ge j-a$. The displayed estimate follows by products. For $0\le i\le12$, $0\le l\le29$, scaling and differentiation of the input give
\[
 \|\partial_t^l(t^i e^{at}w)\|_2
      \le C(1+\beta)^{29}(D/\delta)^L D^{i+1/2-l}.
\]
The powers at zero kill the interface terms and $M$ gives integrability at infinity. Differentiating the centered Fourier product twelve times and applying Plancherel with up to five further time derivatives yields
\[
 \|(t-T_N)^{12}e^{at}f\|_{H^5}
       \le C(1+\beta)^{29}(D/\delta)^L D^{12+1/2-5}.
\]
Indeed $l$ derivatives on $C_N$ cost $\delta^l$ and at most $2l$ additional derivatives on the input each with a compensating factor $\delta\le D$. Sobolev embedding and division by $(t-T_N)^{12}$ away from $t_0$ prove the tail assertion.

By (2)–(4), given any $\kappa>0$, taking $\eta$ and $\varepsilon$ sufficiently small gives
\[
                 \mathcal N(f(t(H))\Gamma^*h)
                           \le C_\kappa N^{-1/3+\kappa}.             \tag{5}
\]

## Evaluation at the turning point

The multiplier phase has cubic correction. Set
\[
 c_N=\frac{2N^2}3\sum_{j=n}^N j^{-3},\qquad b_N=(3c_N)^{1/3}.
\]
These numbers remain in compact subsets of $(0,\infty)$. Since $\arg B_N(i\omega)=-2\sum\arctan(\omega/j)$ with the continuous argument,
\[
 |B_N(i\omega)-e^{-iT_N\omega+ic_N(\delta\omega)^3}|
                        \le C N^{-2/3}|\delta\omega|^5 .
\]
The fifth-order remainder bound for $\arctan$ holds globally after increasing the constant. Replacing the multiplier by this cubic approximation costs at most $C N^{-2/3+\varepsilon L}(1+\beta)^7$ at a point, by Fourier inversion and scaling the input by $D$ (its scaled profile has integrable derivatives through order seven bounded in $L^1$ by $C(1+\beta)^7$). The inverse Fourier transform of the cubic factor is a scaled Airy function. Thus, replacing $t_0-T_N$ by zero,
\[
 f(t_0)=
   \frac1{b_N}\int_0^\infty y^{L-i\beta}(1+N^{-\varepsilon}y)^{-M}
                                      \operatorname{Ai}(y/b_N)\,dy
             +O(N^{-1/3}+N^{-2/3+\varepsilon L}(1+\beta)^7).        \tag{6}
\]
Here the scaled shift is $O(N^{-1/3})$, and the Airy derivative has integrable polynomial moments on $[-1,\infty)$. The convolution identity follows by Fourier inversion of the oscillatory Airy integral, first with smooth compact inputs, then by approximation in $L^1$ and in the Fourier $L^1$ norm. Equivalently use the contour $\Re\zeta=c>0$ in the representation $(2\pi i)^{-1}\int e^{\zeta^3/3-x\zeta}\,d\zeta$, whose limit on the imaginary axis gives the same kernel and whose fixed positive shift gives the required bounds for $x\ge -1$.

For $\Re s>0$ its Mellin integral is
\[
       \int_0^\infty x^{s-1}\operatorname{Ai}(x)\,dx
       =3^{-(s+2)/3}\frac{\Gamma(s)}{\Gamma((s+2)/3)}.
\]
Indeed integrate first in $x$ on the positive-shift contour, deform its two ends to arguments $\pm\pi/3$ leaving the middle to the right of zero, and substitute $\zeta^3/3$ to obtain the Hankel integral for reciprocal Gamma. For $s=L+1-i\beta$ the uncut integral in (6), including $1/b_N$, consequently has modulus comparable to
\[
                        \beta^{2L/3} e^{-\pi\beta/3}
                            =\beta^{2L/3} N^{-2/9}
\]
by vertical-line Stirling and $b_N$ real positive. To justify the cutoff at this precision, expand $(1+N^{-\varepsilon}y)^{-M}$ through degree $J-1$ in $N^{-\varepsilon}y$, with fixed integer $J>1/\varepsilon$. The absolute remainder integral is $O_J(N^{-J\varepsilon})$ by Taylor's theorem on the positive axis and the Airy moments. Each term of degree $1\le l<J$ has relative size $O_l(N^{-l\varepsilon}(1+\beta)^{2l/3})$ by the same Mellin formula with $s+l$. All errors are smaller than the leading term, proving
\[
                              |f(t_0)|\ge c N^{-2/9}.              \tag{7}
\]
Finally use the exact physical identity (2) of NPY33-2. Equations (5)–(7) give a lower bound $c|c_h|N^{1/9-\kappa}-C$ on the unsquared ratio, proving (1). The mixed matched example cannot use the bounded subtraction for the prescribed $p$ because its smooth additional incoming field remains. For a shell conormal $h$, $c_h=0$ already by the shell identity.

The one-sided frequency estimate, the power-window threshold and the critical Airy estimate all use the actual inner Dirichlet operator in three dimensions. No condition on the axis, spectrum or fixed topology is added. The unsolved part is a nonzero pairing for the true prescribed total or an obstruction bypassing this pairing.
