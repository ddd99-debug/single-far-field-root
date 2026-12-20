# Intervals bounded by zeros of the lower-degree pressure

HM author continuation of diamond-gauge.md. Keep the notation and
hypotheses of its opening, in particular arbitrary smooth flat
nontrivial exposed displacement and the analytic narrow sector on
the buried side. Here $m<l$.

**Theorem.** It is impossible that an open real angular interval
$(\alpha,\beta)$, of length at most $2\pi$, have all these
properties:
* $u$ has zeros at both endpoints and none inside.
* $v$ is nonzero on the entire closed interval.
* $Q$ of diamond-gauge.md has at most simple zeros inside.

The endpoint zeros can be simple, can have arbitrarily high finite
order, and can represent the same point modulo $2\pi$. Thus, when
$v$ is nowhere zero, $u$ may now vanish. If $u$ has zeros and every
component of its complement has $v$ nonzero up to both ends, a
single component without a multiple turning point suffices.
The result does not treat an intervening zero of $v$.

## 1. The two real variables

Use the interval coordinate and radius scale
$$
 \theta=\log\frac{\phi-\alpha}{\beta-\phi},\qquad
 J=\frac{d\phi}{d\theta}
    =\frac{(\phi-\alpha)(\beta-\phi)}{\beta-\alpha},\qquad
 \rho=(u/v)^{1/h},\qquad r=\rho(\theta)s.
$$
Choose solution signs with both $u,v>0$ inside. As $\theta$
tends to either end of $\mathbb R$, let $\delta$ denote distance
in $\phi$ to that endpoint and $q\ge1$ the order of $u$ there.
Then
$$
 \delta\asymp e^{-|\theta|},\qquad
 J\asymp\delta,\quad
 \rho\asymp\delta^{q/h},\quad
 B=(uv/J)^{1/2}\rho^{t_0}
      \asymp\delta^{\gamma_q},\qquad
 \gamma_q=(q-1)/2+q t_0/h>0.
$$
The quotients by these powers are analytic units in $\delta$ at
the corresponding endpoints. On the entire real $\theta$ line,
the angular functions and their logarithmic derivatives thus have
uniform strip estimates after taking out their leading endpoint
powers. Shrinking the strip keeps the argument of $\rho$ in
the required margins.

The common flat root $H$ of diamond-variable.md extends as a
bounded holomorphic family in the original angle on a *fixed*
complex neighborhood of the closed interval. Indeed the leading
coefficient $v$ does not vanish there, so use the second solution
to solve for it. The root and the physical graph agree for all
real angles by uniqueness, and the first equation follows by
continuation. The negative graph already has this property.
Hence for each of $a,b_\pm,K$ from diamond-variable.md, prior
to the change $r=\rho s$, the input is $F_0(r,\phi)$ uniformly
bounded on this neighborhood and uniformly flat for $r$ in a
fixed narrow sector. Use
$$
 F(s,\theta)=F_0(\rho(\theta)s,\phi(\theta)),\qquad
 \|F\|_*=\|B F\|_n,\qquad
 \|\cdot\|_n^2=\int_0^R\!\int_\mathbb R|\cdot|^2
                      s^{-2n}d\theta\,ds/s .
$$
The norm is finite by flatness and the endpoint decay. The same
holds for fixed logarithmic and $\theta$ derivatives. Put
$N=\|a\|_*+\|b_+\|_*+\|b_-\|_*$ and $L_*=N+\|K\|_*$.
Use the large weight intervals and sine restriction in
diamond-variable.md. That proof works here in $L^2(\mathbb R)$,
using a nontrivial scalar projection supported on a compact
subinterval for the lower bound. The holomorphic function for
the ray comparison is $B(\theta)H(\rho(\theta)s,\phi(\theta))$.
In particular
$$
 \|Z\|_*\ge cN,\qquad (C/R)^n n^j=o(N)
$$
for every fixed $C,j$.

## 2. The price of cutting the two ends

Set $y=-\log s$ and $y_0=-\log R$. We show that for each fixed
$M>0$ and $p\ge0$, on $|\theta|\ge 20\log y$ the norm of
$$
                   n^M(1+y)^p BF
$$
is $o(1)(\|F\|_*+N)$ with the $n$ weight. We also use this with
any fixed enlargement of the cutoff region by translation in
$y,\theta$, including $s\le eR$ on the enlarged region. The
extra part $R<s\le eR$ costs only a polynomial in $n,\log n$
times $O(R^{-n})$ by boundedness and $B\in L^2$.

Work near one endpoint in the original variables at fixed physical
$r=e^{-t}$. Then
$$
 s^{-2n}ds/s\,d\theta
       = r^{-2n}\rho^{2n}\,dr/r\,d\phi/J
$$
as positive measures, since the change is triangular. Moreover
$t=y+(q/h)|\theta|+O(1)$, so the region under consideration
satisfies $\delta\le t^{-8}$ for large $n$. Indeed
$e^{-|\theta|}(y+C|\theta|+C)^8$ is uniformly small there.
If it is nonempty at a fixed $r$, then the entire interval
$t^{-4}\le\delta\le\delta_*$ for a sufficiently small fixed
$\delta_*>0$ lies in $s<R$ at that $r$. This is because $\rho$
increases away from the endpoint there and is larger on the
comparison interval. The same argument allows $s\le eR$ on the
tiny region, since the ratio of radial scales is at least a
constant times $t^{4q/h}$. The true weight is essential here.

Approximate $F_0(r,\phi)$ on the fixed interval
$0\le\delta\le\delta_*$ by a polynomial $P$ in $\delta$ of degree
at most $C_0 n(1+t)$ with error $e^{-8nt}$. This is possible with
a fixed $C_0$ by its angular holomorphy on a fixed neighborhood,
using a cosine expansion after affine rescaling as in (V1).
On the original interval we have
$$
 \sup |P|\le C(1+n(1+t))^C e^{C n/t}
               \|P\|_{L^2([t^{-4},\delta_*])}.
$$
Indeed on the smaller comparison interval the sup is bounded
by $C(\deg P+1)$ times the $L^2$ norm by the Legendre expansion
and $|P_j|\le1$ on $[-1,1]$ for the usual normalization. The latter
inequality also follows by differentiating
$P_j^2+(1-z^2)(P_j')^2/(j(j+1))$, which is largest at the
endpoints by the Legendre equation. The coefficients of the
Chebyshev expansion on this comparison interval cost at most
twice that sup. Evaluation at a distance $t^{-4}$ outside it
costs at most $\exp(C \deg P\,t^{-2})$ per basis element by
the hyperbolic cosine formula. This proves the bound.

In the measure $B^2\rho^{2n}d\phi/J$, the square root of the
mass on $\delta\le t^{-8}$ is at most
$C(Ct^{-8q/h})^n$ by $\gamma_q>0$. On the comparison interval
the square root of the density relative to $d\delta$ is at least
$c t^{-C}(c t^{-4q/h})^n$. Consequently the weighted angular
norm on the discarded piece is bounded by
$$
       C(1+n(1+t))^C e^{C n/t}(C t^{-4q/h})^n
          \|F_0(r,\cdot)\|_{\rm comparison}
          + C e^{-6nt}.
$$
Here comparison means the same weighted angular norm on the
larger interval. The error term absorbs both polynomial
approximation errors, including the norm-to-sup cost, since
$t\to\infty$ uniformly. Multiply by $e^{nt}$, absorb the fixed
powers of $n,1+y$ using $y\le t+C$, and integrate in $t$. The
coefficient remains smaller than every fixed inverse power of
$n$ uniformly over $t\ge y_0-C$. This proves the claim.

We require the same negligibility on a slightly narrower end piece
for first derivatives of $BF$ in $y,\theta$. Cover the transition
$20\log y+2\le|\theta|\le 24\log y$ by unit boxes. On each
enlargement by one unit in $y,\theta$, approximate the weighted
analytic functions $e^{ny} BF$ by polynomials of degree
$C n(1+y)$ in each real variable with exponentially small error.
More explicitly use the proof of (V1) with the cosine substitution
in *both* variables. The integral derivative norm on the interior
box costs $C n(1+y)$ by its Legendre estimate. Conjugating the
weight adds at most $n$. The enlarged boxes have bounded overlap
and remain in a region of the preceding estimate with at most
fixed shifts of $y,\theta$. The number of angular boxes per
radial unit interval is $O(1+\log y)$, harmless for the absolute
exponential errors. This proves the required derivative estimate
on the transition; the same proof allows any fixed number of
derivatives and polynomial factors in $n,1+y$.

## 3. Kernel estimates on the remaining angular region

Use $|\theta|\le24\log y$, enlarged by two units in each local
variable when needed. The original angular derivative now acts as
$$
        J^{-1}\left(\partial_\theta-
                       (\partial_\theta\log\rho)D\right).
$$
On such a box and its fixed sufficiently small complex neighborhood,
$1/J,1/u,1/v,\rho,1/\rho,B,1/B$ are bounded by fixed powers of
$1+y$. Their fixed derivatives satisfy the same type of estimates.
The four inputs have the uniform analytic bounds used above even
at these endpoint scales.

The proof of (V1) and (V2) in diamond-variable.md applies box by
box to $BF$ with the two-cosine version and unit intervals also in
$\theta$. Multiplication by $B$ commutes with radial dilations.
Conjugating each kernel by $B$ only adds the bounded multiplier
and its inverse on the same fixed strips, with the above powers
of $1+y$. In detail, on a slab $b\le y\le b+1$, the $j$-insertion
kernel with up to two extra $D$ derivatives, divided by $r^2$,
costs at most
$$
 C^j(1+b)^{C(j+1)}e^{-(2j-2)b}
    (1-x^2)^{j-1}\big(C_0 n(1+b)\big)^{2j+2}
$$
times the (V1) norm of the dilated input, with its exponentially
small error. Here $x$ denotes the dilation parameter, not a physical
coordinate. This follows by using $O(j)$ equal Cauchy strip losses
after paying the coefficient bounds, then the two ordered factorials
as in (V2). The early powers in that estimate are unchanged: for
$j=1$ after retaining the constant potential there is one extra
$e^{-b}$, and the subtractions for $j=1,2$ have either the same
single derivative saving or an extra factor $1-x$. Conjugation by
the common $B$ does not alter the highest coefficient cancellation.
An input correction of order $r^2$ pays two more powers of $e^{-b}$,
up to polynomial factors. The normalized pressure remainders used
here follow first in the original angular strip before dividing
by $u$ or $v$. These divisions have exactly the stated costs.
The estimates therefore do not assume a uniform inverse pressure
at the ends.

Summation of all $j\ge3$ is geometric after retaining the first
two powers of $1-x^2$, since
$e^{-b}n(1+b)^C=o(1)$ uniformly for $b\ge y_0$ with every fixed
$C$. Each remaining error bound in (V3) has an extra fixed power
of $1+y_0$ at most, since fixed positive powers of $e^{-b}$
dominate all these logarithms.
Thus each remains $o(n)$ even if multiplied by an additional fixed
power of $1+y$ in the norm. Before subtraction, a single row
costs $o(1)$ in the estimate for $BE$, since the same calculation
uses the two extra factors of $e^{-b}$ prior to division by $r^2$
and needs no extra derivative. The (V1) norms after summation again
cost $C x^n(\|F\|_*+CR^{-n})$ by bounded overlap and changing
$s$ to $xs$. The number of boxes only affects the negligible
absolute errors.

By §2 the omitted ends of the four weighted inputs are
$o(1)(L_*+N)$. The single row therefore gives
$\|E\|_*=o(L_*)$, so $L_*=O(N)$ and $\|X\|_*\ge c N$. Moreover
(V4) holds on the remaining region, with the residual multiplied
by $B$ and by any fixed power of $1+y$, still $o(n)N$ in
$\|\cdot\|_n$. This uses only the two $D$ derivatives already
estimated and multiplication by fixed angular coefficients.

## 4. Angular operator on the line

Put $\Psi=B X$. With $z$ replaced throughout by $D$ in (F2)
and with the real interval coordinate above, we get
$$
 \mathcal H(D)\Psi=
       \frac{J^2 B}{h g}\mathscr L X,\qquad
 \mathcal H(z)=-\partial_\theta^2+V(\theta)
             +\frac{(z+m)(z+l)}d\,Q_0(\theta),
$$
$$
    V=\frac14-\mu J^2,\qquad Q_0=J^2 Q,\qquad g=uv .
$$
Indeed the logarithmic derivative $T=J_\theta/J$ satisfies
$T^2/4-T_\theta/2=1/4$ for this logistic coordinate.
The radial multiplier $\rho$ cancels the $z$-dependent angular
factor as in diamond-gauge.md. In particular $V,Q_0$ are real
smooth bounded with bounded derivatives, and $Q_0$ tends at either
end to
$$
          \frac{(l+1)q}{h}
                  \left(\frac{(l+1)q}{h}-1\right)>0 .
$$

Multiply $\Psi$ by a smooth cutoff equal to one for
$|\theta|\le21\log y$ and zero for $|\theta|\ge23\log y$, obtained
from a fixed function of $\theta/\log y$. Also take the radial
cutoff in diamond-variable.md. The new function has norm at least
$c N$, and its image by $\mathcal H(D)$ has norm $o(n)N$.
Indeed on the remaining region $J^2/(h g)$ costs at most a fixed
power of $1+y$. The angular cutoff derivatives through order two
are bounded and their commutators need only the first derivatives
on the transition, controlled by §2. Terms from the radial cutoff
cost $O((2/R)^n)$ up to polynomial factors by boundedness and the
decay of $B$. Both cutoff errors are negligible. All fixed
derivatives of the cut function are in the weighted $L^2$ space
for each $n$ by flatness. Thus the Fourier transform in $\log s$
reduces the problem to $\mathcal H(n+i\tau)$ on $\mathbb R$.

Here (G1) of diamond-gap.md remains true. We give the changes
for this noncompact angular coordinate. For real $n\in[M,2M]$
the potential outside a fixed compact interval is $\ge c M^2$
at large $M$. Splitting off both tails with Neumann conditions
enlarges the form domain. The two tails have form at least
$c M^2$, while on the middle interval the Neumann Laplacian
minus $C M^2$ is a lower bound. By min-max there are at most
$C M$ spectral dimensions below $c M^2/2$. Indeed any subspace
of greater dimension contains a vector orthogonal on the middle
interval to the first $C M$ Neumann modes, forcing the full
Rayleigh quotient above that threshold. The spectral theorem
therefore gives isolated finite-dimensional eigenvalues in the
near-zero band. Ordered min-max levels, taken with their usual
continuation at the bottom of essential spectrum, are locally
Lipschitz by boundedness of the potential change. Wherever a
level is in the near-zero band the eigenspace argument for its
slope applies exactly as on the circle.

For the remaining estimates in diamond-gap.md replace the
constant potential $-\mu$ by bounded real $V$. This changes
only an $O(1)$ energy term and terms of size $O(1+D_1)$ in
the derivative tests, where $D_1=1+\|f'\|_2$. The squared norm
cross term is unchanged. Concentration from $\|Q_0f\|_2\to0$
must occur near a fixed finite set of simple zeros since $Q_0$
is bounded away from zero on the tails. The lower bound
$D_1\|Q_0f\|_2\ge c$ on unit vectors follows by the identical
interval argument with $\|f\|_\infty^2\le 2\|f\|_2\|f'\|_2$
on the line. Integrations by parts hold by $H^2$ approximation
with compactly supported functions. This proves (G1) on the line.
Choosing the weights in the large moment intervals contradicts
the two norms of the cutoff solution by Plancherel.

The use of endpoint weights has a direction. A zero of $v$
with $u$ nonzero makes $\rho$ increase without bound. The
comparison in §2 would then reverse, and the physical trace domain
would not be preserved. The theorem does not invoke that step
at such a zero.
