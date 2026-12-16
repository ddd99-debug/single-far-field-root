# NCY34-4. Recovery of the complete incident wave from one weighted action and a single terminal slice

This extends the scalar $m=1$ test to arbitrary exterior solutions, without a growth hypothesis. There is a genuine extra logarithmic solution if the original undifferentiated terminal condition of 76-CO1 is suppressed.

Let $U$ be any smooth axial Helmholtz solution outside a ball, regular on the free axis, with no radiation or polynomial growth assumption. Use $x,y,W=U/p$ of NCY34-1. Set
\[
 Z=W_{xy},\qquad h(y)=\int_0^\infty\frac{t e^{-t}}{t-iky}\,dt,\qquad
 Q=Z+yh(y)Z_y,\qquad w(y)=|1/h(y)|^2 .
\]
Only the end is used in the following characterization. One has
\[
 \int_{x+y>S_0} x w(y)|Q|^2\,dx\,dy <\infty                         \tag{1}
\]
for sufficiently large $S_0$ if and only if
\[
             U=p\{a+b[E(-ikx)+E(iky)]\}+s_{\rm out},
 \qquad E(t)=\int_0^1\frac{e^{tu}-1}{u}\,du,                          \tag{2}
\]
where $a,b$ are arbitrary complex constants and $s_{\rm out}$ is an actual outgoing Helmholtz solution on the end. Consequently (1) together with
\[
          \int_{X_0}^\infty |U(x,y_0)-p(x,y_0)|^2\,dx<\infty         \tag{3}
\]
on **one** fixed terminal ray in this chart is equivalent to the correct coefficient-one plane plus an outgoing solution. Here $y_0\ge0$ is any fixed regular slice and $X_0$ sufficiently large. The reversed slice works as well. If there is an obstacle, the characterization does not change its boundary condition. It applies to a continuation with genuine zero traces only if those traces are separately proved.

## 1. Finiteness implies temperate growth

One has $c/(1+y)\le |h(y)|\le C/(1+y)$ by continuity, strict positivity of the real part and the large-argument expansion. With $H(y)=e^{iky}h(y)/y$ the exact reconstruction is
\[
                  (Z/H)_y=e^{-iky}Q/h(y)^2 .
\]
Indeed $H'=-e^{iky}/y^2$ by the integral identity in NCY34-1. Choose $a_0>1$ larger than the housing in these coordinates. For $x\ge a_0$ the whole half-line in $y$ is available, and regularity implies $Z/H\to0$ at zero. Cauchy-Schwarz yields
\[
             y |Z(x,y)|^2\le C\int_0^\infty w(t)|Q(x,t)|^2\,dt,
\]
using $\int_0^y |1/h(t)|^2dt\le C y(1+y)^2$. For $0<x<a_0$, $y\ge a_0$, use the same calculation from $y=a_0$ with the bounded initial coefficient $Z(x,a_0)/H(a_0)$. In particular
\[
 \int_{\substack{0<x,y<L\\ \max(x,y)\ge a_0}} x y |Z|^2\,dx\,dy
                                      \le C(1+L)                    \tag{4}
\]
for every $L>2a_0$. The constant here can depend on the field on fixed compact sets.

Here are details ensuring the loss of weight at the axis does not omit an uncontrolled one-variable summand. On $a_0\le x\le L$, integrate $Z$ in $x$ from $a_0$ to obtain
\[
       \int_0^{2a_0} y |W_y(x,y)|^2\,dy\le C(1+L\log L),
\]
by Cauchy-Schwarz with the inverse weight $1/x$ and (4). On this strip any difference between $W(x,y)$ and its smooth average $f(x)$ in $a_0<y<2a_0$ of integral weight one is bounded by $C(1+L\log L)^{1/2}(1+\sqrt{|\log(y/a_0)|})$. The equation on $W$ gives
\[
        (x e^{ikx} f'(x))'=e^{ikx}g(x),
\]
where $g$ is an average against fixed compact coefficients of $W_y$, after integrating the $y$ derivatives by parts once. It has polynomial growth by the preceding bound. Integration from a fixed point gives a polynomial bound on $f$, hence an $L^2$ polynomial bound on the whole strip, and a pointwise polynomial bound along $y=a_0$. The reversed strip follows identically by integrating $Z$ in $y$, using the opposite phase in the resulting $y$ equation. In the remaining square $a_0\le x,y\le L$ use the two controlled edges, their common corner and the double integral of $Z$ bounded by (4) and Cauchy-Schwarz against $1/(xy)$. The physical volume factor $\pi(x+y)/2$ costs just one more polynomial factor. Thus $U$ defines a tempered distribution at infinity. No angular decomposition or prescribed incident growth was used in this step.

## 2. Interior angular determination

Cut the field off to zero through the housing and subtract the outgoing potential for its resulting compact smooth Helmholtz residual. The difference is an entire tempered homogeneous wave. Its Fourier transform is supported on $|\xi|=k$ with only an angular distribution, because multiplication by the defining function $|\xi|^2-k^2$ kills it. In radial coordinates this follows by writing any test vanishing on the sphere as that function times a smooth test locally. Hence the end is an outgoing wave plus a Herglotz wave of some finite-order axial distribution $\eta$. Center coordinates may first be translated to the chosen focus, with the corresponding smooth nowhere-zero translation factor on angular distributions.

Write $S=x+y$ and $\mu=(x-y)/S$. On compact interior angular intervals the incoming part of the demodulated field has leading term $e^{-ikx}F_-(\mu)/S$ in the angular distribution sense. Here $F_-$ is the angular distribution at the antipode multiplied by a known nonzero constant, with any focus phase included. We need the following precise weak limit:
\[
 S^2 e^{ikx} Q
     \ \longrightarrow\ 
       -ik S^2\partial_y\big(F_-(\mu)/S\big)
      = ik\{F_-(\mu)+(1+\mu)F_-'(\mu)\}
 \quad\text{in }\mathcal D'(-1,1).                                  \tag{5}
\]
To verify it without a pointwise expansion of a distribution, test against a smooth angular function compactly supported away from both poles. After applying the indicated derivatives to each incident exponential and multiplying by $e^{ikx}$ the angular integration has phase $kS(1+\omega\cdot\theta)/2$, where $\theta$ is the observation direction and $\omega$ the incident direction. The coefficients have full inverse-power expansions with all angular derivatives on the angular support, by the chain rule in $x,y$ there and the expansion of $yh$. Average the smooth coefficient in the azimuth about $\omega$ and integrate by parts in $\omega\cdot\theta$ repeatedly. The average has smooth derivatives through both endpoints, uniformly in every fixed number of $\omega$ derivatives: use local rotations depending smoothly on $\omega$ to reduce the average to a fixed axis, then use the even Taylor expansion at the poles. This yields the expansion of the paired kernel in $C^\infty$ of $\omega$ to any fixed order, with just the phases $1$ and $e^{ikS}$. Its coefficients are determined by integration against arbitrary smooth incident densities, for which the direct expansion in NCY34-1 gives (5), with no outgoing term surviving at this scale. Indeed $Q$ kills the first outgoing term by $1+ikyh=O(1/y)$, while on the incoming term only the derivative in $x$ hits the leading phase. This proves the asserted limit for every finite-order distribution, including the contribution of the separate smooth outgoing potential. Exactly the same test without the differential operator, multiplying $W$ by $S e^{ikx}$, gives the incoming coefficient plus a term with phase $e^{ikS}$. The incoming coefficient can then be isolated by averaging in $S$ over $[L,2L]$ and taking $L\to\infty$.

Since $x w(y)$ is comparable to $S^3$ on each such angular subinterval, (1) implies the squared angular $L^2$ norms of $S^2Q$ there are integrable in $dS$. Taking a sequence tending to infinity with these norms tending to zero, (5) gives
\[
                    ((1+\mu)F_-(\mu))'=0\quad(-1<\mu<1).
\]
This leaves exactly $C/(1+\mu)$ in the open interval. Excluding this term by asserting integrability of $F_-$ would be invalid for the distributions obtained above.

## 3. The logarithmic solution and the two pole jets

The entire physical field $p[E(-ikx)+E(iky)]$ of 75-KS2 is regular through the focus. Indeed changing $r$ to $-r$ interchanges the two summands and their power series are even in $r$ after addition. The two terms solve the demodulated equation together since their $x$ and $y$ expressions are $-ik$ and $ik$, respectively. Its mixed derivative $Z$ is identically zero. The field grows at most logarithmically. Its interior incoming coefficient is a nonzero constant times $1/(1+\mu)$. To see this directly,
\[
 E(-ikx)=-\log x+c_-+\frac{e^{-ikx}}{-ikx}+O(x^{-2}),\qquad
 E(iky)=-\log y+c_++\frac{e^{iky}}{iky}+O(y^{-2})
\]
at large positive arguments, by integrating the exact derivatives and integrating the oscillatory tails by parts. In the weak test for $S e^{ikx}W$ at the end of §2 the log and constant terms vanish by repeated integration by parts in the interior angle, and averaging in $S$ removes the outgoing phase. The incoming contribution is $2/[-ik(1+\mu)]$. Subtract the unique multiple of this entire field canceling the interior angular distribution. This changes no $Q$. The remaining incident distribution is supported on the two poles.

For an axial distribution supported there the corresponding demodulated wave is
\[
                  P_+(x,y)+e^{-ik(x-y)}P_-(x,y)
\]
with two polynomials. For a nonzero term at either pole of top axial jet order $j$, that polynomial has leading homogeneous term $c(xy)^j$ with $c\ne0$; $j=0$ means a constant. This follows because an axially invariant distribution at a pole acts on the azimuthal average of a test, hence is a finite sum of derivatives at the endpoint of the latitude coordinate. Explicitly the averaged exponential is $e^{ik\lambda z}J_0(k\rho\sqrt{1-\lambda^2})$, and the highest total degree from the $j$-th derivative at $\lambda=\pm1$ comes uniquely from the $j$-th Bessel power of $\rho^2=xy$. This argument includes arbitrary lower jets and both poles with no separation hypothesis.

The plus polynomial of top order $j\ge1$ contributes to $Q$ the leading term $cj^2(xy)^{j-1}$ of degree $2j-2$ on any compact interior angle interval. For the minus polynomial of order $j\ge0$, the mixed derivative has leading factored term $k^2 c(xy)^j$. Applying $\mathcal Q$ and using $yh=i/k+O(y^{-1})$ and $1+ikyh=2i/(ky)+O(y^{-2})$ yields the nonzero leading factored term
\[
                     ik(j+2)c (xy)^j/y
\]
of degree $2j-1$, still with phase $e^{-ik(x-y)}$. The lower-degree terms are strictly lower after the same cancellation of their carrier. The two possible leading degrees have opposite parity, so they cannot cancel each other. Every such term contradicts (1) on an interior angular interval, while the smooth outgoing solution has finite integral. This leaves only the constant plus term, proving (2).

Conversely the two displayed elementary terms in (2) have $Z=0$ and the outgoing estimate of NCY34-1 at $m=1$ proves (1). Finally along any fixed $y=y_0$, the logarithmic term grows like $-\log x$ while $s_{\rm out}=O(1/x)$ there. Condition (3) forces $b=0$ and then $a=1$. This proves the complete claim.

## Countertest and limitation

The extra entire logarithmic term is a concrete counterexample to using the single transformed energy alone as a purity certificate for unrestricted growth. It is not a double-wall counterexample. If a smooth nonzero Herglotz addition as in R998 is present, its contribution already fails (1) by the linear growth of NCY34-1. The additional ray test in (3) is genuinely part of the original undifferentiated terminal data, not an auxiliary physical incidence. Proving that no nonzero shell state can continue to a wave satisfying (1) and (3) remains open.
