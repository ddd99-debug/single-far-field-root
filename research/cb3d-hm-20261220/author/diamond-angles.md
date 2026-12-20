# The leading angular coefficients without a finite angular span

HM author theorem. This removes (D1) from one part of the diamond argument. The change is to work near a zero of a Wronskian **on a small complex circle about it**. We obtain a transport equation on that circle with a discrete obstruction. The angular tail cannot be dropped before forming this equation.

## 1. Statement

Use the geometry of diamond.md §1, retaining only the narrow angular and radial sector condition on the **buried** side. There is **no** angular, analytic or asymptotic hypothesis on the exposed displacement beyond the original smoothness and flatness. Require this displacement to be nonzero as a germ. Take two smooth real lower mixed solutions, vanishing also on the reflected exposed face in the sector, exactly as in that file. Use the coefficients of (D4).

**Theorem.** Suppose the two leading transverse degrees agree, equal to $m$. If the Wronskian
$$
             W=A_2 A_1'-A_1 A_2'
$$
has any zero on the real circle, it is identically zero. In particular two solutions of common reflection parity with the same degree have proportional leading angular coefficients. For an actual $J$-symmetric match, or just the first pressure equation, the two-dimensional real solution space supplied by the experiment must have a basis of **different** degrees, and its first nonzero complex pressure coefficient has constant phase up to real sign on the circle. This conclusion uses both displacement traces and includes the exceptional centrifugal levels. It does not exclude two distinct degrees.

If instead the exposed germ vanishes identically, the one-sided analytic result of outer-radius.md applies and the opposite germ must also vanish identically for a pressure match. The theorem concerns the genuinely displaced case.

## 2. Local analytic representation of the displacement

Assume $W$ nontrivial, with zero of order $d\ge1$ at $\phi_0$. Take a local holomorphic coordinate $w$ with $W=w^d$ and fix the circle
$$
                  w=\eta e^{i\theta},\qquad 0\le\theta\le2\pi ,
$$
small enough that $A_1,A_2,W'$ have no zeros on it or a small closed annulus about it, within the common angular strip of diamond.md §2. The circle is not required to be real in the original angle. In the new notation $w$ denotes the coordinate only, and $u_i$ denote the fields after multiplication by the square root of the physical radius. All products, differentiations and continuations use the two individual real fields, without conjugation after continuation.

There is a holomorphic scalar $H(t,\theta)$ in a strip about this circle, uniformly flat for $|\arg t|<\pi/2+\delta_1$, such that **both**
$$
                          u_i(-H(t,\theta),t,\phi)=0 .
$$
Indeed on the product domains of diamond.md §2 the two axis traces have flat Taylor series by the actual exposed zeros on the real positive axis. The characteristic solution and (D4) have uniform Taylor estimates. As in §4 there, the simple small root in the transverse variable exists holomorphically wherever $A_i$ stays away from zero. Near ordinary real angles with both coefficients nonzero it is precisely $-h$. The roots agree by analytic continuation to the indicated complex circle. One can continue along a compact path starting at an adjacent real interval and avoiding all zeros of both coefficients. Shrink the $t$ radius once for this path and the annulus. The small root is unique, so continuation around the circle is single-valued.

$H$ is nonzero as a germ. Otherwise $u_1(0,t,\phi)$ would vanish identically for all real angles by angular analyticity. If there were open disagreements with that zero graph arbitrarily near the circle, the two exact zeros would give there
$$
 \partial_\xi u_1(0,t,\phi)=-h(t,\phi)\int_0^1(1-s)
                         \partial_{\xi\xi}u_1(s h(t,\phi),t,\phi)\,ds.
$$
Taking every fixed angular derivative, dividing by $t^{m-1}$ and taking a limit at an accumulating angle kills the entire angular Taylor series of $A_1$. This contradicts analyticity and nontriviality.

Denote the actual negative graph on the chosen complex angles by $K(r,\theta)=h(-r,\phi)$, $r>0$. Use now
$$
 a=H(r),\quad b_+=H(ir),\quad b_-=H(-ir),\quad
 Z=-i b_++i b_-,\quad E=a+K-Z,\quad \partial=r\partial_r.
$$
Use the three-ray estimates of diamond-weight.md, in the Hilbert space $L^2(d\theta)$, with $n$ in a fixed positive real arithmetic progression chosen below. The weight norm integrates also in $\theta$. The proof of large moments uses any one nonzero Fourier coefficient for a scalar lower bound, the derivative estimate follows by the same polynomial approximation with vector coefficients (or Cauchy estimates in the Hilbert norm), and the Plancherel estimate for $Z$ holds whenever $|\sin(n\pi/2)|$ stays away from zero. This last assertion follows because the coefficient of $Z$ in the homogeneous triple has modulus $2(\sin^2(n\pi/2)+\sinh^2(\pi\tau/2))^{1/2}$. We do not use the $Y_H$ estimate here. In particular $\|Z\|_n\ge cN$. Set $L_*=N+\|K\|_n$, finite by flatness.

## 3. Angular estimates for the exact kernels

We give details of the estimates since the angular data are infinite dimensional. All functions considered on the chosen circle extend holomorphically to a fixed strip in $\theta$. The inputs $a,b_\pm,K$ are uniformly bounded there for small real $r$. We work with $r<R=n^{-1-\epsilon}$ along the large-moment sequence, and use
$$
          B(r)=C_0 n(1+|\log r|),\qquad
          \rho_n=R B(R)=o(1).
$$
For any one of the inputs $u(r)$ the $L^2_\theta$ norm on shifts by $|\Im\theta|\le 2/B(r)$ is bounded by
$$
          C\|u(r)\|_{L^2_\theta}+C r^{4n}.                      \tag{A1}
$$
Indeed split the angular Fourier series at $B(r)$, use Plancherel below it and uniform exponential decay above it with sufficiently large $C_0$. The same proof applies to $u(rx)$ for $0\le x\le1$ with width still $2/B(r)$, right side $C\|u(rx)\|_{L^2_\theta}+C r^{4n}$ and error independent of $x$. This last uniformity will be used inside the integrals. Bounded analytic multipliers are allowed on this strip.

We use (D3) on the chosen complex circle. The formula first holds on real angles, and all Fourier orders and kernels there extend to the common strip for small $r$ by the factorial bounds or by the estimates that follow. In the new coordinate each $q(t)$ in §3 of diamond.md is a second-order differential operator with bounded analytic coefficients, $q(0)=\pm P/2$. Indeed the local coordinate change is invertible on the annulus. Before composition with the coordinate change the operators act only in the original angle, so the coefficientwise identities are unchanged. For an explicit bound on the part of $J_q$ containing $j\ge1$ factors of $q$, parametrize the integration by $y=\pm rx$, $0<x<1$. Before application to its input the kernel has the factor
$$
     r^{2j}(1-x^2)^{j-1}.                                        \tag{A2}
$$
More precisely, after dividing by this factor, its action from the strip of (A1) to the original circle costs $\le C^j B(r)^{2j}$ in the indicated shifted $L^2$ norms. The same holds with a fixed extra polynomial in $j$ for a logarithmic $r$ derivative of the kernel. For an $x$ derivative of the full kernel use $(1-x^2)^{\max(0,j-2)}$ instead of the exponent in (A2).

To see these bounds, integrate the Goursat equation for $K_q$ in the two characteristic coordinates $(r+y)/2,(r-y)/2$. The first $q$ occurs on the diagonal with one integral. Each further one has an integral in both coordinates, with independently ordered variables.
Scaling those ordered variables to unit intervals gives the stated factor including the outside $r$ from $dy$, an extra bounded linear factor in $x$, and volume $\le 1/((j-1)!)^2$. The arguments of the coefficients are bounded by $C r$, with $x$ derivatives $O(r)$. Cauchy differentiation with $j$ equal angular strip losses costs $(CjB(r))^{2j}$, absorbed as claimed by the two factorials. These estimates justify the series also on shrinking strips about the chosen circle. At fixed $j$, the expressions inside the integrals are differential operators of order at most $2j$. Conjugating each by multiplication by $A_i$, in the sense $A_i^{-1}(\cdot)A_i$, and subtracting the two results lowers this order by at least one. We use the resulting single-power saving in $B(r)$ only for $j=1,2$. It is valid also after differentiating the kernel in $r,x$, since the highest coefficients still cancel.

Here are convenient consequences. Normalize the axis inputs as in (D6) by dividing out $r^{m-1}$, so the integral kernels use $x^{m-1}$ in addition to (A2). For terms further divided by $r^a$, $a=0$ or $2$, the norm cost against an input as in (A1) is bounded, apart from negligible errors, by the integral of the factor
$$
           C^j r^{2j-a} B(r)^{2j}(1-x^2)^{j-1}
 \tag{A3}
$$
against $x^{n+m-1}dx$, using the sup in $r\le R$ first, when finite. This uses $\|u(rx)\|_n\le x^n\|u\|_n$. Here errors from $r^{4n}$ remain negligible after integration, summation and division by any fixed radial powers. A further angular derivative costs $C^j B(r)$ by one more strip shrink. A further logarithmic derivative can be taken without differentiating the input by writing $\partial u(rx)=x\partial_x u(rx)$ and integrating by parts. It costs the same prefactor with the $x$ exponent of $(1-x^2)$ reduced by one when positive, plus an endpoint for $j=1$.
For index $j\ge3$ with $a=2$ one may retain just two powers of $(1-x^2)$ before the logarithmic derivative and one afterwards. Thus the sum with one such derivative costs at most
$$
 C R^4 B(R)^6/n^2=o(1)
$$
by the geometric smallness of $rB(r)$ and the moment of $1-x^2$. Here and in the following, suprema of the fixed positive powers of $r$ times fixed powers of $B(r)$ occur at $R$ for large $n$. For $j=2$, $a=2$, a commutator with the order saving costs at most $C R^2 B(R)^3/n=o(1)$ after differentiation. An extra input factor $(rx)^2$ in place of the order saving gives $C R^4 B(R)^4/n=o(1)$. For $j=1$, $a=2$, the commutator estimate will be applied only to the **remainder** after retaining the constant potential, hence with one extra factor $r$. The resulting differentiated cost is $C R B(R)=o(1)$. With a factor $(rx)^2$ on the input the corresponding full cost is $C R^2 B(R)^2=o(1)$. All bounds also hold before differentiation. Only the leading constant-potential operator is retained.

## 4. Two uses of the identity

Divide each row (D3) by $r^{m-1}A_i$ on this circle. The four local values before side subtraction are
$$
 a(1+r^2 b_i+O(r^3)),\quad K(1+r^2 b_i+O(r^3)),\quad
 -i b_+(1-r^2 b_i+O(r^3)),\quad i b_-(1-r^2 b_i+O(r^3)),
 \qquad b_i=B_i/A_i.
$$
These follow from the two honest roots and (D4) by integration to the corresponding graph. Each analytic remainder has the same order with one logarithmic or angular derivative by flatness in the common smaller sectors. In the integral terms the factors $A_i$ result in the operator conjugations above.

First use just one row to bound $E$. The full integral costs prior to division by $r^2$ are at most $C R^2 B(R)^2/n$ times $L_*$ by (A3) with $a=0$. Thus $\|E\|_n=o(L_*)$, which absorbs $\|K\|_n$ into $O(N)$. Furthermore
$$
       \|\partial E\|_n+\|\partial_\phi E\|_n=o(N).
$$
For the integral terms this costs $O(R^2 B(R)^2+R^2 B(R)^3/n)$ after the two separate differentiations. For local terms with $r^2$ the cost of an angular derivative is $O(R^2 B(R))$. For logarithmic differentiation on $K$ one can now use the same weighted polynomial estimate as diamond-weight.md §2 on the real radius. The narrow uniform strip of $K$ is enough there, and the enlarged norm costs $O(N)$ since $R^{-n}=o(N)$. This gives $\|r\partial K\|_n=o(N)$ as for the other inputs.

Next subtract the two normalized rows and divide by $r^2$. All integral errors are $o(N)$ in norm with one logarithmic derivative by §3. Indeed except for input factors of order $r^2$ or higher, the same functions enter both rows, giving precisely the conjugation difference in (A2). The $j=1$ diagonal datum beyond $q(0)$ has the extra $r$ there also after an $x$ derivative. The local remainders after division by $r^2$ are of order $r$ times the four inputs so obey the same bounds. With $P_i=A_i^{-1}P A_i$ as operators and $\mathcal I_m$ from diamond.md this yields
$$
 (b_1-b_2)(2Z+E)+\tfrac14\mathcal I_m(P_1-P_2)(2Z+E)=e,
                  \qquad \|e\|_n+\|\partial e\|_n=o(N).
$$
Here the plus sign includes the reversal of the potential on the imaginary axis. Apply $\partial+m$ and use the estimates on $E$ (the operator difference is first order).
Since $b_i=-(PA_i)/(4(m+1)A_i)$, multiplying by a fixed invertible factor on the circle gives
$$
        W'(\partial-1)Z-2(m+1)W\partial_\phi Z=o(N)
$$
in weighted norm. Dividing by $W'$ converts $W\partial_\phi/W'$ to $w\partial_w/d=\partial_\theta/(i d)$.

## 5. Discrete separation and the conclusion

Choose $n=3+\sigma+4(m+1)j$ for large integers $j$, with a fixed sufficiently small positive irrational $\sigma$. Then $|\sin(n\pi/2)|$ is bounded below and $n-1$ stays a fixed positive distance from $2(m+1)\mathbb Z/d$. Use (DW) along a subsequence of this progression as above. The angular Fourier series and the radial Fourier transform in $\log r$ give the multiplier
$$
                n-1+i\tau-2(m+1)j'/d,\qquad j'\in\mathbb Z .
$$
For precision about the outer endpoint, first cut $Z$ off smoothly between $R/2$ and $R$ with bounded logarithmic derivative. The cost of the removed norm and the commutator is $O((2/R)^n)=o(N)$ by the strict margin in (DW). Flatness takes care of the other end. Plancherel now forces $\|Z\|_n=o(N)$, contrary to §2. This proves the theorem.

For a physical $J$-symmetric pair the leading determinant has a zero at a symmetry angle by evenness. If the two orders coincide their leading angular functions must be proportional, and a constant real linear combination cancels that leading term. It cannot cancel all orders by the finite-order argument of critical.md and the true plane at infinity. This is the announced reduction to unequal orders. A consequence is that the two independent components cannot have any common first-order pressure vector whose phase genuinely varies around the circle where nonzero.
