# Eliminating the zero-slope resonance at a multiple angular node

HM author extension of condition 2 in diamond-gauge.md. Keep its
notation $r=\operatorname{ord}_{\phi_0}u$,
$s=\operatorname{ord}_{\phi_0}v$ for the two nonnegative integer
orders, and $m<l$, both $2\bmod4$. At least one of $r,s$ is
positive. Put
$$
 b=((l+1)r-(m+1)s)/h,\quad c_*=b(b-1),\quad
 \kappa=(r-s)/h,\quad \gamma=(r+s-1)/2,\quad d=(m+1)(l+1).
$$
**Claim.** If $c_*\ne0$, the only orders not excluded by the
complex-circle test and the extra argument below are
$(1,0)$ and $(0,1)$. This assertion concerns a single node.
A separate signed test can exclude more cases using real arcs.

## 1. The arithmetic of the remaining slope

It suffices by diamond-gauge.md §3 to treat
$c_*=d\kappa^2,\ \gamma\in\mathbb Z$.
Expanding or comparing the principal polar coefficient in (F1)
gives the equivalence
$$
       \frac{r(r-1)}{m+1}=\frac{s(s-1)}{l+1}.
$$
If either numerator vanishes, both vanish and $c_*\ne0$
forces one of the two orders in the exception. Otherwise
$2\le r<s$. If $s=r+1$, multiplying out gives
$h(r-1)=2(m+1)$, impossible since $4$ divides $h$ and
$m+1$ is odd. Thus $s-r>1$, so $\gamma>r$.

On the small circle $w=\eta e^{i\theta}$ and with the unscaled
angular gauge unit $B$ and complex radius scale $\rho=F(w)^{1/h}$
of diamond-gauge.md §3, precisely the Fourier coefficient
$j=-\gamma$ can escape the uniform $c n$ lower bound in (F3).
Indeed the zero slope factor on all other modes has modulus at
least one, while the other slope is nonzero. The same real
weight selection avoids zeros of this latter factor.
For such weights, orthogonal projection to $j\ne-\gamma$
in the constant part of (F3), moving the bounded potential to
the other side, gives
$$
                  \|\Pi_{j\ne-\gamma} B X\|_n=o(N)
$$
by (V4) and $\|X\|_n=O(N)$. The radial cutoff commutes with
angular projections. The symbol is diagonal on the full angular
spectrum.

## 2. Information from the actual axis trace

The exceptional mode $-\gamma$ lies strictly below $-r$.
We show that all these negative Laurent modes beyond order $r$
have norm $o(N)$ as well. The reason is that the *trace of the
first actual field*, not necessarily the graph displacement,
is holomorphic through the whole angular disk. No assumption
that the flat root extends through a multiple zero is needed.

To distinguish angular orders from radius, write $t=\rho(w)y$
for the positive trace parameter with $0<y<R$, and let
$\sigma=1,i,-i$. As in diamond-variable.md, use
$H(\sigma t,\phi(w))$ for the exposed flat root with sign
chosen by $w_1(-H,\sigma t,\phi(w))=0$. Here $w_1$ denotes
the conjugated physical first field. Put
$f_1(t,\phi)=w_1(0,t,\phi)$ and $u(\phi(w))=w^r u_0(w)$,
with $u_0$ a unit. On the fixed complex circle Taylor from
the root gives
$$
 (\sigma t)^{1-m} f_1(\sigma t,\phi(w))
       =H(\sigma t,\phi(w))\big(u(\phi(w))+O(y^2)\big)
$$
uniformly for all three rays. Since $\rho$ is analytic and
close to one on the entire disk and $f_1$ is holomorphic
in the angular strip and on the enlarged positive radial
sector, the left hand side is holomorphic on that disk
for every fixed $y>0$. The same holds after multiplying
it by $B(w)/u_0(w)$.

Thus $w^r B(w)H(\sigma t,\phi(w))$ differs from an angular
function with no negative Fourier coefficients by
$O(y^2)|H(\sigma t,\phi(w))|$. In the weighted norm of
diamond-variable.md this gives
$$
          \|\Pi_{j<-r} B H(\sigma t,\cdot)\|_n
                    \le C_\eta R^2 N .
$$
The fixed factor $\eta^{-r}$ and all holomorphic units are
absorbed in $C_\eta$. Since $X=2Z+E$, $\|E\|_n=o(N)$ and
$Z$ uses just the two imaginary inputs, we obtain
$\|\Pi_{j=-\gamma} B X\|_n=o(N)$. This contradicts
$\|X\|_n\ge cN$ and the invertibility of $B$ on the circle.
This proves the claim.

For clarity, when $c_*=0$ and the orders are unequal one
necessarily has $s>r$, and
$$
        r=(m+1)(s-r)/h\quad\hbox{or}\quad
        r=1+(m+1)(s-r)/h .
$$
In particular $4\mid(s-r)$, because $4\mid h$ and $m+1$
is odd. At these orders the polar normalization of (F3)
with constant $c_*$ does not apply. The present proof makes
no conclusion in those cases.
