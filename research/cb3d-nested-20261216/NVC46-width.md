# NVC46-6. All finite chart ratios at a supporting endpoint

This extends NVC46-5 case 2 to every $1<\Lambda<\infty$. It also removes the extra local reality proviso there at a regular curved limiting profile in both cases. The compact companion and real one-sheet geometry of that note are still required, with the genuine two signs, exact $k$ and unit plane. The auxiliary chart estimate uses the rational computation in NVC46-bound.py. It is included to make the strict energy constant reproducible.

## 1. A regular-axis energy with a bound independent of the chart width

Use the chart variables and the true $Z$ of NVC46-5. Write $K(\tau,\eta)$ for $x'(u)x'(v)/(x(v)-x(u))^2$, so
\[
          Z_{\tau\tau}-Z_{\eta\eta}
                 =(K-k^2 x'(u)x'(v))Z,\qquad
            u=\tau-\eta,\quad v=\tau+\eta .
\]
Use the comparison potential $V=1/(4\sinh^2\eta)$. For a supporting-endpoint scaling chart $b(t)=B(e^t)$ we have $1\le b'(t)/b(t)\le2$. Consequently its limiting $K$ satisfies
\[
       \frac1{\sinh^2(2\eta)}\le K\le\frac1{\sinh^2\eta}.
\]
The lower bound uses the Schwarzian comparison with $S_b\ge-2$ as in NVC46-5, valid at all distances. The upper uses $b'(u)b'(v)\le4 b(u)b(v)$ and $\log(b(v)/b(u))\ge 2\eta$. Up to $\eta=1.5$ also use $K\le 1/[2\sin^2(\sqrt2\eta)]$, within the first positive sine interval of the same comparison. Therefore $|K-V|\le D$, where
\[
 D_1(\eta)=\frac1{2\sin^2(\sqrt2\eta)}-\frac1{4\sinh^2\eta},
\quad D_2(\eta)=\frac3{4\sinh^2\eta},\qquad
 D=\begin{cases}\min(D_1,D_2)&\eta\le1.5,\\D_2&\eta>1.5.\end{cases}
\]
The negative deviation $V-1/\sinh^2(2\eta)=1/(4\cosh^2\eta)$ is bounded by both applicable quantities. Indeed $D_1$ starts at $1/4$ and increases, by the expansion of $\csc^2 z-z^{-2}$ with positive even coefficients on $|z|<\pi$ and substitution of $iz$ for $\sinh$. For the coefficient check one may differentiate the partial fractions of cotangent and expand $1/(z\pm n\pi)^2$ in pairs. The actual coefficient error $W=K-k^2 x'(u)x'(v)-V$ hence obeys $|W|\le D+o(1)$ uniformly up to the actual edge for late $\tau$, by compactness of all normalized charts and uniform cancellation at zero. The width may be any fixed finite limit.

Let $F_0$ be the hypergeometric function in NVC46-1 and $z=e^{-2\eta}$. The two positive solutions
\[
     Y_\infty(\eta)=\sqrt{1-z}\,F_0(z),\qquad
     Y_0(\eta)=\frac\pi2\sqrt{1-z}\,F_0(1-z)
\]
of $Y''+VY=0$ have Wronskian $Y_0'Y_\infty-Y_0Y_\infty'=1$. This follows by substitution and $Y_\infty=1+O(z)$, $Y_0=\eta+\log4+o(1)$ at infinity. For the latter constant use $F_0(1-z)=\pi^{-1}\int_0^1 [t(1-t)(1-(1-z)t)]^{-1/2}dt$. With $r=1-t$ subtract $\int_0^1 [r(r+z)]^{-1/2}dr=\log(4/z)+o(1)$. The limiting difference is $\int_0^1 ((1-r)^{-1/2}-1)\,dr/r=\log4$ by dominated convergence; changing $r+z-zr$ to $r+z$ costs $o(1)$. The derivative asymptotic follows also from the ODE and its integrable tail. At zero $Y_0\asymp\sqrt\eta$ and $Y_\infty\asymp\sqrt\eta\log(1/\eta)$, so
\[
            G(\eta)=Y_\infty(\eta)^2\int_0^\eta Y_\infty^{-2}
                        =Y_0(\eta)Y_\infty(\eta)
        \le(\eta+\log4)\left(1-z/4-7z^2/64\right)^2 .
\]
In detail $Y_\infty\le1-z/4-7z^2/64$ by $4(z\partial_z)^2Y_\infty=-z(1-z)^{-3/2}F_0(z)$, all remaining coefficients being negative. Hence $(Y_0/Y_\infty-\eta)'=Y_\infty^{-2}-1\ge0$, and its limit at infinity is $\log4$.

Put $P=Z/Y_\infty$ and $w=Y_\infty^2$. Then $P_{\tau\tau}-w^{-1}(wP_\eta)_\eta=W P$, $P=0$ at the moving edge. Crucially $P\to0$ also at zero by regularity of the original three-dimensional field. Its derivatives at zero need not be bounded: $P_\eta=O(1/(\eta\log^2\eta))$ and $P_\tau=O(1/|\log\eta|)$ on each fixed time interval, from the regular even expansion and the logarithmic solution. Thus $wP_\eta P_\tau\to0$ and the energy is finite. Integrate with a positive lower cutoff and then remove it. With $E=\tfrac12\int w(P_\tau^2+P_\eta^2)$ summed over the true entries,
\[
       |Z(\tau,\eta)|^2\le G(\eta)\int_0^{H(\tau)} w P_\eta^2 .
\]
This is Cauchy–Schwarz from zero in the new weight. Consequently the bulk energy derivative is bounded by
\[
      \left(\int_0^\infty D^2G\,d\eta+o(1)\right)^{1/2} E .
\]
The moving work term, and its uniform smallness on bounded windows relative to the supremum of energy, follow from the same multiplier as NVC46-5 supported near the positive limiting edge, now using the displayed pointwise estimate there.

## 2. Strict numerical constant by a rational upper sum

The bound needed is
\[
                         \int_0^\infty D^2G<.245 .
\]
For $0<\eta\le1.5$ divide into 150 intervals of length $.01$. In each use $D_1$ at the right endpoint and $D_2$ at the left endpoint, taking their minimum, and use the displayed increasing bound for $G$ at the right endpoint. In the first interval the divergent second bound can be omitted. Use $\log4<1.39$. The sine-squared term of $D_1$ has denominator $1-\cos(2\sqrt2\eta)$ after rewriting; bound the cosine above by its series through order 24. Bound $\cosh(2\eta)$ below by the positive sum through the same order and above by adding twice the term of order 26. The tail ratios justify the remainders, since $2\eta\le3$. For $e^{-2\eta}$ use the lower Taylor sum through order 19. On the remaining tail use $D_2\le3e^{-2\eta}/(1-1/20)^2$ and $G\le\eta+1.39$; $e^{-3}<1/20$. The exact fraction comparison in NVC46-bound.py gives an upper sum below $.245$ (decimal value approximately $.244045872$). The following is the complete check.

~~~python
"""Rational upper sum used only in NVC46-6. Python standard library."""
from fractions import Fraction as F
from math import factorial
def exp_lower(t):
    return sum((-2*t)**j / factorial(j) for j in range(20))
def cos_up(t):
    return sum((-8*t*t)**j / factorial(2*j) for j in range(13))
def cosh_lower(t):
    return sum((2*t)**(2*j)/factorial(2*j) for j in range(13))
def cosh_upper(t):
    return cosh_lower(t)+2*(2*t)**26/factorial(26)
def up(t):
    return 1/(1-cos_up(t))-1/(2*(cosh_upper(t)-1))
def low(t):
    return 3/(2*(cosh_lower(t)-1)) if t else F(10)
def trace(t):
    z=exp_lower(t)
    assert 0<z<1
    return (t+F(139,100))*(1-z/4-7*z*z/64)**2
a=F(3,2)
b=F(1,20)
total=9*b*b/(1-b)**4*((a+F(139,100))/4+F(1,16))
for j in range(1,151):
    t=F(j,100)
    d=min(up(t),low(t-F(1,100)))
    assert d>0
    total += d*d*trace(t)/100
print(float(total))
assert total < F(245,1000)
~~~

This bound is only a sufficient constant; no numerical approximation of any physical field or geometry is used.

## 3. Normalization and elimination of the extra reality assumption

As in §2 of NVC46-5, the work term is $o(1)$ times the energy supremum over unit intervals. The new estimate yields
\[
        \sqrt E(\tau)\ge c_\beta e^{\beta\tau}
             \quad(\beta>\sqrt{.245}/2,\ \tau\ll0).
\]
If both true anchor oscillations were $O(e^{.249s})$ in physical log time, their derivatives of any fixed order would have rate $.2488$ by the same interpolation there. Thus $Z$ and its first derivatives after division by $\sqrt\eta$ have bound $O(x(\tau)^{.2488})$ on the whole moving interval by the same axis formula. At zero, the bounds above on the logarithmic normalization show that $\sqrt E$ obeys the same rate. But $x(\tau)\le C e^{.999\tau}$ and $.2488\cdot.999>\sqrt{.245}/2$. This is a contradiction. Use selection exponents $.249$ and $.2495$ in place of $.21,.22$ in NVC46-5. The second tail exponent is still strictly below $1/2$ and the real residual exponent $1/2-2\cdot.249$ is positive, so the narrow strip and normalized quarter-turn argument are unchanged. The supporting condition gives $R'(x)\ge R(x)/(2x)>1/2$, so the contraction using $16$ is unnecessary here.

Finally in **both** cases of NVC46-5 (and this extension), if the companion tends to $b_*$ with independent first and second profile derivatives, the extra reality proviso can be dropped. Use the actual relation $A(s)=\Gamma(b(s))+O(e^s)$ in the two real quadratures, where $b$ denotes the real axial parameter, not the chart $b(t)$ of §1. At the limiting point $\Im\Gamma=0$. If any imaginary component has nonzero derivative of order one or two there, then $|b(s)-b_*|=O(e^{s/2})$ by the real Taylor bound, contradicting the energy obstruction in §2 of NVC46-5 or the one above. Thus both first and second derivatives are real and independent. Replace $\Gamma(z)$ in the profile approximation by $(\Gamma(z)+\overline{\Gamma(\bar z)})/2$ locally. This is an analytic map, gives exactly the real projection on the real interval, and preserves the same analytic error estimates by reflection of the true relation since the pair and axial parameter are real there. It is locally a real graph with nonzero curvature. The normalized argument goes through. No assertion of global reality on an unrelated determination is needed.

The result remains conditional on a regular curved compact companion end, finite chart ratio and the stated access hypotheses. The comparison uses the actual weighted PDE and regular axis. It makes no assumption that the absolute log derivative of the physical aperture is integrable.
