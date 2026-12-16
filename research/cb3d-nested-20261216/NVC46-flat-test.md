# NVC46-13. A genuine holomorphic flat-return model and the fixed-wall comparison

Two tests of the remaining obstruction of NVC46-12 are recorded separately from actual scattering claims.

## 1. The local activity inequalities and a Pick half-plane map permit the required flat disks

For every $0<\eta<1$ there is a holomorphic map $W$ of $\Re w>0$ into itself with all the following properties. It respects conjugation, $W(w)\to0$ and $W(w)/w\to+\infty$ on $w\downarrow0$, and
\[
      X=(1-w)/(1+w),\qquad Y=(1-W(w))/(1+W(w))
\]
obey $|Y|<|X|$ on a whole small one-sided neighborhood of $X=1$ in the disk. In a fixed logarithmic sector $Y$ is nonzero near the end. Taking the physical scaling chart to be $w$ itself, the real return $\phi(p)=\log W(e^p)$ has sequences of fixed-radius complex disks with
\[
         \max_{|z|\le r}|\phi(p_n+z)-\phi(p_n)|
                          <\exp[-(W(e^{p_n})/e^{p_n})^\eta].
\]
The chart here models local access only; no assertion of a global meridian, nonvanishing on a full outer annulus, or matching fields is made.

Choose $a_j=2^{-j}$. We use positive numbers $b_j$ increasing so rapidly that $\sum 1/b_j<1/4$. Put
\[
       V(w)=\sum_{j\ge1} a_j^{-1}\tanh(a_j/(b_j w)),\qquad W=1/V .
\]
The sum is locally uniformly convergent by the small-argument series, has positive real part term by term and is real positive on $w>0$. There $V(w)\to\infty$ at zero by the divergent sum of $a_j^{-1}$. Also $w V(w)\to0$ by domination by $1/b_j$, proving the real limits. In every fixed narrower sector $|\arg w|\le r<\pi/2$, $V$ has real part tending to infinity as $w\to0$, by keeping arbitrarily many leading terms and using $\Re\tanh z\ge\tanh(\Re z)$ for $\Re z>0$. Consequently $W\to0$ in that sector. At positive infinity $W(w)/w\to(\sum1/b_j)^{-1}>4$ by dominated convergence, so $\Re W(w)\ge4\Re w$ on the half-plane by the positive harmonic representation (or Schwarz–Pick comparing to a positive point tending to infinity). Furthermore
\[
      \Re V(w)\ge c\min\{a_1^{-1},\ b_1^{-1}\Re w/|w|^2\}>4\Re w
\]
near zero by just the first term. Hence $\Re W/(1+|W|^2)\ge\frac12\min(\Re W,\Re V)\ge2\Re w$, implying the asserted strict activity in disk coordinates.

For the flat disks fix a small $r>0$ with $r<\pi/4$. Choose $\eta<\eta'<1$. Inductively, after $b_j$ is fixed with $b_1$ large, choose $Q_j\to\infty$ so large that $Q_j/b_j\ge Q_j^{\eta'}$ with any fixed extra constant needed below. Set $w_j=a_j/Q_j$. Choose $b_{j+1}$ so large that $b_{j+1}\ge2b_j$ and
\[
                      2/b_{j+1}\le Q_j^{-1}e^{-4 Q_j^{\eta'}}.
\]
For $w=w_j e^z$, $|z|\le r$, the first $j$ hyperbolic tangents differ from one by at most $C e^{-4Q_j^{\eta'}}$ by their positive real arguments (increase the constant in choosing $Q_j/b_j$). The remaining sum is bounded by $C e^{-4Q_j^{\eta'}}/a_j$ by the small-argument estimate and the tail bound on $1/b_j$. Thus uniformly on the disk,
\[
          V(w)=(\sum_{i\le j}1/a_i)(1+O(e^{-4Q_j^{\eta'}})).
\]
Now $W(w_j)/w_j$ is comparable to $Q_j$ and logarithmic oscillation is $O(e^{-4Q_j^{\eta'}})$, proving the test. Repeating the choice with exponents tending to one is also possible. Merely sharpening an ordinary local Cauchy estimate on the return is insufficient to eliminate this scenario.

## 2. What a sufficiently well transmitted fixed zero line would imply

In the homogeneous limit equation $Z_{xt}=Z/[4(t-x)^2]$, start at $x=0$ with $Z(0,t)=G(1)-G(t)$ for $t\ge1$, and impose an exact line $Z(x,1)=0$. Here $G$ is a bounded smooth real vector, with for example bounded derivative in log time. The unique solution on $|x|<1,\ t\ge1$ is
\[
     Z(x,t)=-\int_1^t F_0\!\left(\frac{x(t-v)}{v(t-x)}\right)G'(v)\,dv ,
\]
using $F_0$ of NVC46-1. Indeed the scalar kernel obeys that PDE by its hypergeometric equation, equals one at $x=0$ and $t=v$, and has zero $x$ derivative at $t=v$. The two boundary values and mixed uniqueness follow by integration on finite rectangles. On integrating by parts and passing to infinity one obtains
\[
 A(x)=\lim_{t\to\infty}\big[Z(x,t)+G(t)\big]
     = G(1)+\int_1^\infty \frac{x}{v^2}F_0'(x/v)
                                      [G(1)-G(v)]\,dv .
\]
The derivative of the kernel is bounded by a constant times $v^{-2}$ on compact $x$ ranges through the integration by parts, justifying the limit. For $-1<x<0$ this is a strictly positive average of $G(v)$ and $G(1)$: the continuous density is $(-x)v^{-2}F_0'(x/v)>0$ by the Euler integral, its mass is $1-F_0(x)$, and the remaining atom is $F_0(x)>0$.

Thus if the image of $G$ and the limiting $A$ for any such negative $x$ are on one strictly convex graph in real coordinates, $G$ is constant by strict Jensen. For a homogeneous square graph it is enough that the $A$ relation hold on a positive segment with an interior accumulation point, since $A$ is analytic through zero.

This test identifies why an exact fixed line is useful. It is not yet a passage from NVC46-12. On a flat disk of physical size $x$ at relative delay $Q=y/x$, the scaled aperture $y=1$ is nearly fixed only over a segment of size $O(1/Q)$. One must transmit this to a genuine normalized Cauchy pair over the fixed $y$ scale; unnormalized smallness of the variation of $y$ does not by itself bound products with arbitrarily large derivatives of the normalized field. Also a line from a changed Goursat problem need not carry the physical compact profile. Neither inference is made here.
