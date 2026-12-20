# The radial estimates in the diamond comparison

HM author proof. Let $H$ be a nonzero vector-valued germ, holomorphic in a sector $|\arg z|<\pi/2+\delta$, uniformly flat at the origin there. The dimension is finite. Write $\partial=r\partial_r$ and $H_\sigma(r)=H(\sigma r)$, $\sigma=1,i,-i$. There are $\epsilon>0$ and a sequence $n\to\infty$ of positive integers $n=3\bmod 4$ such that with
$$
 R=n^{-1-\epsilon},\qquad
 \|u\|_n^2=\int_0^R |u|^2 r^{-2n}\,\frac{dr}{r},\qquad
 N=\sum_\sigma\|H_\sigma\|_n
$$
the following hold:
$$
 \begin{split}
 N&\ge n^{(1+2\epsilon)n},\\
 \|r\partial H_\sigma\|_n&=o(N),\\
 \|Z_H\|_n,\ \|Y_H\|_n&\ge c N,\qquad
 Z_H=-i H_i+i H_{-i},\qquad
 Y_H=Z_H-2H_1-H_i-H_{-i}.
 \end{split}                                                       \tag{DW}
$$
In particular $\|e^{-a/r} r^{-d}\|_n+R^{-n-d}=o(N)$ for every fixed $a>0,d\in\mathbb R$, by the gamma integral and factorial growth bound.

## 1. Where the weight is concentrated

Choose $\epsilon$ with $\pi(1+2\epsilon)<\pi+\delta$ and take a nontrivial scalar component $F$. If the first estimate failed for all large allowed $n$, the same estimate with $<$ and an extra fixed factor would hold on a fixed positive real interval $(0,r_0)$ for $F$, since the added piece costs at most $C R^{-n}$. On $s\le r\le 2s$ it follows that the unweighted $L^2(dr/r)$ norm is $O(\exp(-c s^{-1/(1+2\epsilon)}))$.
Indeed choose an allowed $n$ within four of a sufficiently small constant times $s^{-1/(1+2\epsilon)}$ in the bound $C (2s n^{1+2\epsilon})^n$. The same decay, with a smaller $c$, holds pointwise on a smaller interval by uniform boundedness of the first derivative in the scaled variable $r/s$ by the holomorphic bound. It propagates to $|\arg z|\le\pi/2+\delta/2$ at $|z|=s$ by two constants, using this interval as a slit in a fixed larger scaled annular sector whose closure is within the domain. Its harmonic measure is positive on the compact target arc uniformly in $s$.

Choose $\gamma$ strictly between $\pi/(\pi+\delta)$ and $1/(1+2\epsilon)$. The function $F(w^{-1/\gamma})$ is then holomorphic for sufficiently large $\Re w$ and decays there as $\exp(-c |w|^{1/(\gamma(1+2\epsilon))})$, faster than all exponentials. Its integral against $e^{u w}$ on any vertical line there vanishes for each real $u$ by shifting right and using this uniform decay. Fourier uniqueness on the line gives $F=0$, a contradiction. This proves the first assertion along a sequence, without an order or lower type assumption on $F$.

## 2. Paying for one differentiated lower term

Take $L(v)=e^{nv}H_\sigma(e^{-v})$ for real $v\ge v_0=-\log R$. Its squared $L^2$ norm on this half-line is $\|H_\sigma\|_n^2$. Cover by consecutive unit intervals starting at $b=v_0+j$, $j\ge0$. On the interval enlarged by one on each side, $L$ extends to a fixed complex neighborhood with sup at most $C e^{n(b+C_0)}$. Thus on that enlarged interval it has a polynomial approximant of degree $\le C_1 n(b+C_0)$ with error and first derivative error at most $C e^{-n(b+1)}$.
For a direct proof rescale the enlarged interval to $[-1,1]$, write the analytic function of $\cos\theta$ on a fixed strip and truncate its cosine series. The coefficients cost the sup above times $C e^{-\tau j}$ and the derivative of each degree-$j$ Chebyshev polynomial on the real interval costs at most $j^2$. The constant $C_1$ can thus be fixed independent of $b,n$.

For a polynomial of degree $d$ the derivative norm on the original unit interval is at most $C(d+1)$ times the polynomial norm on the enlarged interval, both in $L^2$. Indeed on $[-1,1]$ the integral of $(1-x^2)|P'|^2$ is at most $d(d+1)\int |P|^2$ by expansion in Legendre polynomials and their differential equation, or by diagonalizing the symmetric polynomial map $P\mapsto-((1-x^2)P')'$ with the same diagonal entries. The inner interval stays away from the endpoints. This linear cost is important.

Consequently on each original interval $\|L'\|_{L^2}$ costs at most $C n(b+C_0)$ times the enlarged norm plus an exponentially small error. Multiply by $e^{-v}$ and sum squares with bounded overlap. Since
$$
       \sup_{b\ge v_0} n(b+C_0)e^{-b}=O(nR\log n)=o(1)
$$
and the extra left interval costs $O(R^{-n})$, we get $\|e^{-v}L'\|_{L^2}=o(N)$. The term from differentiating the weight costs only $nR N$. This proves the second estimate of (DW).

## 3. Simultaneous estimates on the three rays

Write
$$
 G(\theta,\tau)=\int_0^R H(re^{i\theta})r^{-n-i\tau}\,\frac{dr}r,\qquad
 \alpha=\pi/2 .
$$
Then $\partial_\theta G=(in-\tau)G+iR^{-n-i\tau} H(Re^{i\theta})$ by holomorphy and integration by parts. For $\tau\ge0$ solve from $-\alpha$ upwards, and for $\tau<0$ solve from $\alpha$ downwards. The inhomogeneous terms in each value at $\{-\alpha,0,\alpha\}$ cost at most $C R^{-n}/(1+|\tau|)$ since the evolution is nonincreasing in the chosen direction and the boundary factor is bounded. Thus the total $L^2$ cost is $o(N)$.

The homogeneous triple has the form
$$
 \big(G(-\alpha),G(0),G(\alpha)\big)
             =\big(i e^{\alpha\tau}B,\ B,\ -i e^{-\alpha\tau}B\big)
$$
for some vector $B$ at each frequency, since $n=3\bmod4$. The coefficients on $B$ in $Z_H$ and $Y_H$ are respectively
$$
             -2\cosh(\alpha\tau),\qquad
             -2\cosh(\alpha\tau)-2-2i\sinh(\alpha\tau).
$$
Both moduli dominate the norm of the triple of scalar multipliers up to a fixed factor. Fourier Plancherel in $\log r$, with the omitted boundary errors just estimated, proves the last two lower bounds of (DW). No replacement of endpoint values by a Taylor series has occurred.
