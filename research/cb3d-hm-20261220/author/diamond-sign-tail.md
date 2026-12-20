# Quantitative remainder for the signed term

This is the author proof of (S1) and the cutoff bound used in (S5)
of diamond-sign.md. The inputs and scales are precisely those of
that file. We retain the full angular spectrum all the way to
the second variation estimate. The key advantages of the signed
test are that the two Mellin derivatives need not be spent on the
error and that the target error norm uses only one more inverse
power of $s$.

## 1. Costs away from a small end region

First work on $s<R/2$. All Volterra integrals use only smaller
radii, so the cutoff has no effect here. Use the slab estimates
(V1), (V2) of diamond-variable.md with the multiplier $WB$ and
the weight $q=n-1/2$. On the line restrict initially to
$|\theta|\le24\log y$, $y=-\log s$, using the enlarged boxes
of diamond-end.md §3. This treatment retains the full circle in
the case without endpoints. On each slab $b\le y\le b+1$ the
coordinate coefficients, the multipliers $WB,BJ^2/W$ and
their inverses, as well as $1/u,1/v,1/\rho$, cost a fixed
power of $1+b$. The same is true for their analytic bounds on
the boxes used in (V1). Thus they incur at most additional
logarithmic powers as described there, including when converting
an input norm in $WB$ to an output norm with another multiplier
from this list.

Put $L_*=N+\|WB K\|_q$ before the cutoff. We first use just the
row for $v$. The local corrections cost $O(R^2)$ up to logarithmic
powers. The full integral costs $O(R^2 q)$ up to such powers
by (V2) and the $x^q$ moment. Consequently
$\|WB E\|_q=o(L_*)$ on this region.

For the error $e$ in (S1) there is a division by $r^2$ in
forming the rows, then by one more $s$ in the norm. Write
$B_*=C_0 q(1+|\log R|)$. The following bounds are on the
multiplier of $L_*$, with additional fixed logarithmic powers
allowed.

* Local terms of order at least four cost $O(R)$.
* The first kernel insertion with the constant and linear terms
  removed has an extra $r^2$ after its original factor $r^2$.
  It costs $O(R B_*^2/q)$. The same bound holds for an input
  correction with an additional $(rx)^2$ in a first insertion.
* For two insertions with uncorrected inputs, subtraction either
  lowers the angular differential order by one by conjugation,
  or gains $1-x$ from the difference of dilation powers.
  The costs are $O(R B_*^3/q^2+R B_*^4/q^3)$. Indeed the
  ordered integrals also give $1-x^2$ before this gain.
  An input correction costs $O(R^3 B_*^4/q^2)$.
* At $j\ge3$ keep two powers of $1-x^2$ and sum the remaining
  terms geometrically. The total costs $O(R^3 B_*^6/q^3)$.

All estimates are $o(1)$ even with the logarithmic losses, by
$R=q^{-1-\epsilon}$. They follow by the direct (V1) strip
estimate, which controls angular derivatives including the
occurrence of $D$ in the pulled-back angular derivative.
The number of angular boxes in the line case affects just the
negligible absolute approximation errors. For $j\ge3$ any
additional $(1+b)^{Cj}$ coefficient cost is absorbed by geometric
summation since $q e^{-b}(1+b)^C=o(1)$ uniformly over the slabs.
Every term here has retained a positive power of $e^{-b}$,
so supremum over the slabs gives the stated bounds up to fixed
powers of $1+|\log R|$. Thus also
$\|BJ^2 e/(sW)\|_q=o(L_*)$ on this region.

## 2. The two end regions on the line

We cannot differentiate an angular cutoff here. Its derivative,
even tiny on the angular transition region, would pay the
unbounded extra factor $1/s$ in the estimate of (S1). Instead
we estimate the uncut subtracted error directly at the ends.
Consider $|\theta|>24\log y$ near one endpoint, with $\delta$
the original angular distance to it. Write $r=e^{-t}$ for the
physical radius. As in diamond-end.md §2,
$$
 \delta\le t^{-8},\quad
 u\asymp\delta^b,\quad v\asymp1,\quad
 \rho\asymp\delta^{b/h},\quad
 B\asymp\delta^{(b-1)/2+b t_0/h},\qquad b\ge1,
$$
where here $b$ is the fixed integer vanishing order. The useful
fact is that the norm multiplier after a possible division by
$u$ still decays:
$$
 \frac{BJ^2}{W u}
       \asymp \delta^{\,1/2+b(m-1/2)/h}.
                                                               \tag{ST}
$$
Indeed $W=J\sqrt\rho$. The exponents in (ST) and in $WB$ are
strictly positive. All endpoint computations before the norm
are now in the original physical variables, without changing
the angular derivative. The graph inputs prior to cutoff are
denoted by $F_0(r,\phi)$ as in diamond-end.md.

For each $0<x\le1$ the function $F_0(xr,\phi)$ has bounded
analytic extension to a fixed complex neighborhood of the
closed interval. The same polynomial estimate as in
diamond-end.md §2, now evaluated at complex arguments, gives
a bound on $\delta\le t^{-8}$ with complex distance to that
set at most $c t^{-4}$:
$$
 \sup |F_0(xr,\cdot)|
 \le C(1+q(1+t))^C e^{Cq/t}
          \|F_0(xr,\cdot)\|_{L^2([t^{-4},\delta_*],d\delta)}
        +C e^{-6qt}.                                         \tag{ST1}
$$
The approximation is of degree $C_0q(1+t)$ on the fixed
endpoint interval, with exponentially small error on a common
complex neighborhood, independently of $x$. The complex bound
for each Chebyshev polynomial of degree $j$ from the comparison
interval is $e^{Cj/t^2}$: after affine rescaling a point
$O(t^{-4})$ from the endpoint, both roots of
$z+z^{-1}=2z_{\rm point}$ have modulus $\le1+C t^{-2}$.
Use the usual two-power formula for that polynomial. Its
coefficients in the expansion of the approximant cost at most
a polynomial in the degree times the comparison $L^2$ norm
of the approximant by the Legendre bound there. This proves
(ST1) with the same dependence on $t$ as on the real interval.

Estimate the two normalized rows separately for this purpose.
Before normalization by $A_i$ every local coefficient and the
analytic remainder after subtracting its cubic Taylor polynomial
have bounded analytic multipliers in the original angular strip.
More explicitly the remainder after division by $r^{m_i-1}$
is $r^4$ times a bounded multiplier of the respective graph input,
by integration to the actual graph and (D4). This statement
does not divide by the vanishing pressure $u$. Likewise the
inputs inside each kernel prior to angular differentiation have
their factors $A_i$ or other analytic coefficients and bounded
Taylor remainders, without inverse $A_i$.

For the angular derivatives in the kernels take Cauchy losses
on the complex neighborhood in (ST1). The ordered bounds
(V2) apply with strip inverse $C t^4$ in place of $B_b$,
since the supremum is known on that neighborhood. Thus all
$2j$ derivatives at $j$ insertions cost $(C j t^4)^{2j}$,
absorbed by the two ordered factorials up to $C^j t^{8j}$.
After removal of the leading and linear kernel terms as in
(S1), all remainders carry at least $r^4$ before the division
by $r^2$. For $j\ge2$ this follows directly from $r^{2j}$ and
the summable geometric factor $C r^2 t^8$.
For the single insertion use the analytic quadratic remainder
of the potential and the quadratic corrections of the four
inputs. We need no subtraction gain here. Consequently after
the division by $r^2 s$ the cost is bounded by a fixed power
of $1+t$ times the right side of (ST1), with at most one
exterior factor $1/u$ or $1/v$. Indeed $r^2/s=\rho r$ is
bounded. This bound is used at $x=1$ for the local remainder
and integrated against $dx$ for the others. The estimate on
$WB E$ also follows directly from (ST1) for the four inputs,
without any kernels.

To check the weights, at fixed $r$ the angular measure from
$s^{-2q}ds/s\,d\theta$ is $\rho^{2q}d\delta/J$, with radial
part $r^{-2q}dr/r$. By (ST) the exterior output multipliers
are integrable in square against $d\delta/J$ at zero. The
upper bound for $\rho^q$ on the tiny interval is
$(Ct^{-8b/h})^q$. In the comparison interval the square root of
the density $(WB)^2\rho^{2q}/J$ relative to $d\delta$ is
at least $c t^{-C}(c t^{-4b/h})^q$. Moreover the whole comparison
interval occurs at $s<R$ if the tiny interval at this physical
radius is nonempty. This follows from the monotone increase of
$\rho$ away from the endpoint. Therefore the ratio needed when
converting (ST1) into the norm of a dilated input is at most
$$
 C(1+q(1+t))^C e^{Cq/t}(C t^{-4b/h})^q,
$$
which is uniformly $o(1)$, absorbing all fixed powers of $t,q$,
as $t\ge-\log R-C$. The absolute error in (ST1) remains
exponentially small after radial weighting by $e^{qt}$.
The integrated main comparison norm costs at most
$x^q\|WB F\|_q$ by changing the physical radius to $x r$ on
the comparison set. Integrate the resulting bound over $x$ or
use $x=1$ for the local terms.
This proves the $o(L_*)$ estimates up to the actual endpoints
without any angular truncation in the identity.

The direct bound at $s\ge R/2$ up to the original outer cutoff
for the inputs and $WB E$ is $O((2/R)^q)$ by boundedness and
integrability of $WB$ in angle. Thus $\|WB E\|_q=o(L_*)$ and
$L_*=O(N)$ by $K=Z-a+E$. This proves the two required estimates
on $s<R/2$.

## 3. Radial cutoff and the two output weights

After cutting all inputs as in diamond-sign.md, define $e$
by the left of (S1) on the entire line of log radii. On
$s\ge R/2$ it is enough to estimate $e_1=-4d J^2 B e/(hp)$
by its expression in (S2). Both the $L^2_\theta$ norms of
$e_1$ and of $e_1/W$ are bounded uniformly there. Indeed
$\Psi,L_0\Psi,sW^2 BU$ and the same expressions divided by $W$
are bounded in $L^2_\theta$ uniformly for all $s>0$, including
all cutoff derivatives needed for the angular changes. On
the interval, if $B/W$ grows at an end, use a fixed sufficiently
high order of the uniform flatness in $r=\rho s$ of each
uncut input and its fixed scaled derivatives in order to
absorb this growth by the factor $\rho^j$. The inputs are
supported in $s<R$ after cutoff. The inverse $\Lambda(D)^{-1}$
is the composition of two dilation averages with integrable
kernels since $m,l>0$, and commutes with the fixed angular
weights. These bounds hold also after those averages without
any support claim.

It follows that $\|e_1/(sW)\|_q$ on $s\ge R/2$ is
$O((2/R)^{q+1})$, and $\|e_1\|_n$ there is $O((2/R)^n)$.
These are negligible compared with $N$ and $\sqrt R N$,
respectively. This completes the proof of (S1) and (S5).
