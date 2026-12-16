# N414. The weak price at a low vertex can be taken at its current exterior profile

Use N408 with records of both signs through the tested stop bounded by $(1+\eta)n$, $\eta<1/10$, and use either sign of the weighted physical cosine. Define
\[
 M(x)=1+\sup_{1\le |t|\le2}|Z(x,t)|.
\]
This is a current value, not a record along the previous trajectory. For any fixed $\epsilon>0$ small, the following hold off the integrable errors of the stopped estimates of N408. The separation exponent $\lambda_0$ may be taken sufficiently small, and all fixed high annulus enlargements can be specified in advance.

1. At a low vertex $x$ the whole exterior profile from modulus $1$ to $K_1 n$ equals
\[
              Z(x,t)=P(t-x)+C^0(t-x), \qquad
                    \sup|C^0|\le e^{\epsilon n},                  \tag{1}
\]
where $P$ is Laurent of a fixed degree in both directions. Both terms are single-valued on this exterior annulus and the remainder is holomorphic. The coefficient norm of $P$ is $\le C_\epsilon(M(x)+e^{\epsilon n})$.
2. For a fixed anchor $F(x)=Z(x,T)$ as in N408,
\[
 \sup_{1\le |t|\le K_1 n}|\partial_x Z(x,t)-F'(x)|
                         \le e^{2\epsilon n}(1+M(x)).
                                                                    \tag{2}
\]
3. On each actual low edge, using the same incidence factors as N408,
\[
  |\partial_x Z(x,y)-s_x F'(x)|+|\partial_y Z(x,y)-s_y F'(y)|
                       \le e^{2\epsilon n}(1+M(x)+M(y)).            \tag{3}
\]
These bounds also hold at the first violation of the corresponding estimates with strict exponent slack. No control on the free derivative $F'$ itself is implied.

## 1. A projection onto finitely many moments

Use the radial path to $x$ in the shared higher short exterior as in N408, or one of its bent paths in the edge estimate. Take the terminal part $\Lambda$ below depth $u=e^{-\delta n}$, $\delta>0$ sufficiently small. Its start is $x_0$, its length is $\le e^{-\delta n/4}$ and its physical range stays in the low disk. Denote the opposite initial anchor by $b$, $|b|=2$. On the earlier part all short costs in log are at most $C(1+\delta n)$ by polynomial pressure. Thus at $x_0$ on the exterior tests the full cosine has log price $C(1+\delta n)+o(n)$, by the two-factorial estimate of N408 (the physical path has length $\le n^{7/12}$). Equivalently get this estimate on a radial path **in $D$ itself** to $x_0$: $g_D(x_0)\ge u$ and the length is $O(1+\sqrt n)$ by N353. This works for every choice of $b$ and bend.

Apply NAP36-kernel (3) to $\Lambda$ times a path from $b$ to any exterior $t$, $1\le |t|\le K_1 n$. This rectangle has bounded multiplier, integrated size $O(n e^{-\delta n/4})$. The terms other than
\[
            Z(x,b)-\int_{\Lambda}\mathcal R_\xi(\xi,b;x,t)
                                                  Z(\xi,b)\,d\xi   \tag{4}
\]
therefore have log price $C(1+\delta n)+o(n)$. For example the series of the backward kernel is regular throughout, $\mathcal R$ bounded and its derivative on the other leg bounded by $C|\Lambda|$. The weight has trivial exterior monodromy here. The same formula (4) with second endpoint $t=y$ a separated low point will give the identical terminal contribution on that edge with $b$ its opposite starting anchor.

Put $q=x-\xi$, $v=t-x$. In the power series of $\mathcal R$ in $q$ use
\[
 A=q(v+x-b),\qquad
 \theta=-\frac{q(v+x-b)}{v(x-b-q)},\qquad
                 \mathcal R=\sum_{j\ge0}q^j R_j(v;x,b).
\]
Here $R_0=1$ and $R_j$ is Laurent of degrees between $-j$ and $j$. Its coefficient of $v^j$ is exactly $(h^2)^j/(j!)^2$. Indeed each term of index $l$ in NAP36-kernel (2) has factor $q^l(v+x-b)^l$, and any nonconstant $\theta$ power adds at least its order in $q$ without raising the highest exponent of $v$. At order $q^j$ the top power thus comes from $l=j$ alone. All coefficients at any fixed orders, and their first derivatives in $x$ with $v$ held fixed, are bounded on the indicated compactum because $|x-b|$ is bounded below. Importantly $h\ne0$.

On $|q|\le e^{-\delta n/16}$ one has $|A|+|\theta|=o(1)$, also with the low test $y$ if $|y-x|\ge e^{-\lambda_0 n}$ and $\lambda_0<\delta/64$. On the current path $|q|\le e^{-\delta n/4}$. By Cauchy, after choosing fixed $L\gg 1/\delta$, the tail after $j=L$ in (4) costs at most $e^{-3n}$, even after one endpoint derivative. To verify the derivative version, keep the cutoff and path fixed for differentiation of the integrand, with endpoint variables perturbed by $e^{-\delta n/8}$, and use the $q$-series bound on this enlarged set. The loss from the derivative in $q$ and the endpoint derivative is $e^{O(\delta n)}$ and the short trace costs $\le C e^{(1+2\eta)n}$. At the moving endpoint the tail of $\mathcal R_\xi$ is zero. Thus in (4) take the Laurent polynomial
\[
 P(v)=Z(x,b)+\sum_{j=1}^{L}j R_j(v;x,b)\,m_{j-1},\qquad
           m_l=\int_{\Lambda}(x-\xi)^l Z(\xi,b)\,d\xi .             \tag{5}
\]
The terminal formula gives (1) with $\epsilon$ replaced by any prescribed smaller exponent by decreasing $\delta$ first. Bounds on its Laurent coefficients follow by integrating on a fixed circle $|v|=3/2$ in the short annulus ($|x|<1/4$). Triangular inversion in the **strictly positive** powers of $v$ yields
\[
                  \max_{0\le l<L}|m_l|
                         \le C_{\delta}(M(x)+e^{\epsilon n/4}),     \tag{6}
\]
using the smaller remainder allowance. This works for the actual leg of *each* low edge because the identical leg can be used to evaluate (4) for all exterior $t$ starting at the corresponding $b$. Different legs need not give identical polynomials. Integrating the mixed equation on the exterior, as in N408, now proves (2) from (1) and the coefficient bound.

## 2. Transferring this price to the two-low edge

Use the whole product of the two separated bent legs in the shared higher exterior and NAP36-kernel (3). The two terminal contributions are (4) and its exchange. First bound the corner and the integrals over the **earlier parts** of both legs, including their partial derivatives in the endpoints. Their price in log is $\le C(1+\delta n)+o(n)$ with an absolute $C$ independent of the separation slack within $0<\lambda_0<\delta/64$.

Here are details for uniformity under differentiation. At any point of these earlier legs, its physical distance from $L$ is $\ge c e^{-2\delta n}$ by the lower distortion bound of NLG49-3 §2. Both true endpoints have much smaller distances by band confinement; choose $\delta$ after fixing that exponent. At the cutoff the regular kernel has $|\theta|\ll 1$ by the short lengths and the separation of endpoints. In the expressions for $\theta$ and $1-\theta$ from NAP36-kernel, every varying distance of an earlier running point to either endpoint is $\ge c' e^{-2\delta n}$, and distances on the single leg to the opposite anchor are bounded below by a constant. Perturb both endpoints by at most $e^{-4\delta n}$, keeping the earlier paths unchanged. All these distances and the endpoint separation vary by bounded factors; the kernel at the fixed cutoff is still its regular germ. Its subsequent continuation backwards along the earlier leg has cost $\exp(C(1+\delta n))$, including its integrated variation. Indeed the same distortion inequalities of NLG49-3 §3 control the logarithmic derivatives of $\theta,1-\theta$ by the radial metric there, since the denominators for the perturbed endpoints are comparable to the original ones. The earlier metric length is $O(1+\delta n)$, and the estimates for the continued higher terms with $|D|\sup|\theta|\le C$ on a single leg are unchanged. This gives the bound for the zeroth kernel system and the factorial sum just as there. Thus Cauchy for the earlier integrals and corner costs at most an extra $e^{4\delta n}$. This perturbation is only for the earlier **kernel**, not for the unknown physical fields at the terminal points. Its analytic germ is the one in the endpoint differentiation of the identity: locally append the short endpoint increments to the actual paths; regularity near the cutoff is preserved and then the earlier continuation is unique. Neither endpoint of an earlier integral moves.

The partial derivatives of (4) with respect to $x,t$, except the term $\partial_x Z(x,b)$, are bounded by (5),(6). Indeed differentiating the moments on the fixed leg with the local final increment appended gives $l m_{l-1}$ for $l\ge1$ and $Z(x,b)$ for $l=0$. All coefficients at the low test and their first derivatives are bounded by $C_\delta e^{(L+1)\lambda_0 n}$. Choose $\lambda_0$ still smaller **after** fixing $L$, so this costs at most $e^{\epsilon n/4}$. The same argument applies to the second leg. Transferring the free derivative at $b$ to the chosen $T$ uses integration on the fixed short annulus with cost $C M(x)$; use N408 for the sign choices. Combining with the earlier bounds proves (3).

The argument applies at each of the stopped observations of N408. To use uniform prices one only stops on the first violation of (2),(3), expressed in terms of the actual analytic functions and short suprema with the compatible signs fixed initially. No stopping rule needs to test a retrospective best polynomial. Assertion (1) itself will be used at a single specified starting stop. The proof retains the inverse-square term and the nonzero physical $h^2$ in the exact three-dimensional Riemann kernel. Vanishing of the constant potential would invalidate (6).
