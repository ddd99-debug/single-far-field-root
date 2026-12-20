# Crossing common simple zeros in the shifted comparison

HM author extension of diamond-sign.md, including its companion
diamond-sign-tail.md. This uses the simple-node lifting argument
of hm-20261220/diamond-node.md §1. No node displacement on an
imaginary axis is postulated.

**Theorem.** In either real-circle or interval hypothesis of
diamond-sign.md, allow in the interior any finite number of
additional common simple zeros of $u$ and $v$. Thus on the circle
it suffices that $u$ and $v$ have precisely the same zero set and
each such zero is simple. On a closed interval the endpoints are
zeros of $u$ with $v$ nonzero there, and the only interior zeros
of either coefficient are common simple ones. Each case is
still impossible for a pair of different degrees.

This includes the case that $u/v$ extends to a nonvanishing
analytic function on the whole circle even without restricting
the multiplicities in advance. Indeed higher common *equal*
orders $r=s\ge2$ are excluded by condition 2 of diamond-gauge.md:
$c_*=r(r-1)>0$ and $\kappa=0$.

## 1. Analytic lifting and weights

On a small neighborhood of each common simple zero the regular
simple-root argument in diamond-variable.md does not apply
directly. Instead use diamond-node.md §1 with the first pressure
coefficient $u$. That local proof uses only the simple real zero
of the leading angular factor, irrespective of $Pu$. For clarity,
on the enlarged $t$ sector the scaled solution
$t^{-m}w_1(tv,t,\phi)$ tends with derivatives to the product of
$u(\phi)$ and a polynomial having a simple zero at $v=0$.
At the crossing the Hessian in $v,\phi$ is nonsingular. For
real $t>0$ the $v$ derivative changes sign on the real zero
graph and the resulting critical value is zero. Its holomorphic
continuation is zero. At the moving critical point the two
branches can now be separated by writing $v-v_*=b(\phi-\phi_*)$
and dividing the equation by $(\phi-\phi_*)^2$. The small slope
branch is the real graph by its $C^1$ smallness, and is flat
also in the sector by the maximum principle from the boundary of
a fixed small angular disk.
This gives the same uniformly flat holomorphic $H$ on a fixed
angular strip, with the second zero equation by continuation.
Near the interval endpoints use the $v$-coefficient solution as
in diamond-end.md. There is no loss of radial sector.

Change signs so $u/v$ is positive away from the zeros, and take
$$
 \rho=(u/v)^{1/h},\quad W=J\sqrt\rho,\qquad
 B=u\left(\frac{v}{uJ}\right)^{1/2}\rho^{t_0}
$$
on the real circle or open interval. All square roots of positive
units use the positive branch. Thus $B$ has exactly the common
simple zeros, crossing with a sign, and $B/u,B/v$ are analytic
units there. $WB$ is a fixed angular multiplier with the same
simple zeros. The lower weight comparison, strict moment margin
and three-ray multiplier relations of diamond-sign.md apply to
this new weight. In particular let $q,R,N,L_*$ have the meanings
in that file and diamond-sign-tail.md.

## 2. A loss of one derivative and how to pay it

Only compact neighborhoods of the finitely many common zeros need
an additional estimate. On the line these can be taken far from
the two ends, where the proof of diamond-sign-tail.md §2 applies
unchanged. Choose fixed nested compact angular intervals at the
common zeros with no other zeros on their closures. We explain
the estimates on the inner intervals, allowing fixed enlargements
on the outside. Work on $s<R/2$ before cutoff.

If $F$ is any of the four inputs, multiplication by $WB$ and
one angular derivative control the norm without this weight on
the inner interval. Indeed division by the nonvanishing unit is
bounded there. For a simple zero at zero, the identity
$G(x)/x=\int_0^1G'(tx)\,dt$ for $G(0)=0$ and the integrability
of $t^{-1/2}$ give the required $L^2$ estimate. In particular,
using (V1) in its two-interval version, a local unweighted
input costs a single factor $C q(1+b)$ on the slab
$b\le -\log s\le b+1$ relative to $WB F$.
More precisely first use (V1) on an enlarged compact interval to
bound a fixed derivative of $WB F$ in the real norm and apply
the preceding division bound. Use (V1) on $F$ on a smaller
interval to estimate the complex shifts or derivatives required
in a kernel. Each application permits fixed enlargement of the
real radial slab and angular box since the functions have the
uniform analytic bounds there. One can also center the angular
boxes at the simple zero and use both real sides of it. Applied
at $xs$, $0<x\le1$, the argument still costs $C q(1+b)$ with
the same dilation factor $x^q$ after summing the enlarged weighted
norms, up to the negligible outer annulus. This follows by
approximating $e^{qy} F(xe^{-y},\theta)$ on the slab, with a
bound independent of $x$. Thus no logarithm of $x$ is needed.
The argument applies equally to $E$ since it is a fixed linear
combination of the four inputs.

For a single row, multiply by $B$ before estimating the normalized
identity. This cancels the division by $A_i$ on the outside.
For the leading inputs, the conjugations are by the units
$A_i/B$ acting on $BF$. Terms in the local values with at least
two powers of $r$ and *without* $A_i$ cost
$O(R^2 q)$ up to logarithmic factors by the division estimate.
The full leading kernel costs $O(R^2 q)$, and its input
corrections cost $O(R^4 q^2)$ up to logs. Hence on these compact
neighborhoods
$$
       \|B E\|_q\le C R^2 q(1+|\log R|)^C L_*+o(q^{-M}) N
                                                           \tag{C1}
$$
for every fixed $M$. The remaining regions already give
$o(L_*)$ for $\|WB E\|_q$. Therefore $L_*=O(N)$ as in (S1).

We need the stronger **unweighted** local estimate
$$
       \|E\|_{q,\mathrm{local}}
            \le C R^2 q^2(1+|\log R|)^C N+o(q^{-M})N .
                                                           \tag{C2}
$$
To obtain it, take one angular derivative at fixed $s$ on the
single row for $B E$. Each contribution to (C1) costs at most
one extra $Cq(1+b)$ *before* the slab supremum. This uses the
extra Cauchy loss in (V1)–(V2), including for the conjugations
by analytic units. All terms after the leading $B E$ have at
least two powers of $s$, so their slab suprema still cost at
most the stated powers at $R$. The division bound on $B E$
now gives (C2). This reasoning avoids taking a supremum of
$1+b$ alone on the infinite half-line. The estimates (C1)–(C2)
hold also on the slightly larger intervals needed for subsequent
local strip bounds, and up to $s<R$ using the uncut profiles.

## 3. The subtracted error

Consider $\|BJ^2 e/(sW)\|_q$ near a node in (S1). The factors
$J,W$ here are nonvanishing units. For all kernel terms with
uncorrected inputs the estimates of diamond-sign-tail.md §1
apply unchanged, since
$$
 B A_i^{-1}\mathcal K(A_i F)
       =(B/A_i)\mathcal K((A_i/B)BF)
$$
with analytic units. This includes the saving of one differential
order in the conjugation difference at two insertions. The local
Taylor remainder without a leading $A_i$ now costs $O(R q)$ up
to logs by the single division bound, still $o(1)$ relative to
$N$. At $j\ge2$ insertions, input corrections with at least
two additional powers of $r$ cost at most $O(R^3 q^3)$ up
to logs, including the extra division bound. To check this at
two insertions, the power after the two divisions by $r^2,s$
is $s^3$, the four derivatives and single loss cost five powers
of $q$, and the $x$ moment costs $q^{-2}$. Each additional
insertion is summable by geometric smallness of
$s q(1+|\log s|)^C$.

At one insertion a cubic or higher correction on the input
costs $O(R^2 q^2)$ up to logs. So does a quadratic correction
combined with any kernel term beyond its constant potential.

One term requires special care: a quadratic input correction
combined with the constant-potential kernel. Bounding its four
values separately with one division loss would cost $R q^2$.
Instead the sum of those four corrections inside this kernel
in row $i$ is proportional to
$$
          (rx)^2 B_i\,(a+K-Z)(rx)
                       =(rx)^2 B_i E(rx),
$$
using $B_i$ of (D4), before any outside division by $A_i$.
Indeed the constant kernel combines the two real traces and
the two imaginary ones with the same sign. Each imaginary
pressure correction gets the opposite sign because
$(\pm i)^2=-1$. This cancellation leaves exactly $E$.
Consequently the cost is $O(R q)$ up to logs times the local
norm in (C2), by two derivatives and one $x$ moment on that
input. For this last application use (V1) on $E$ on the
slightly enlarged compact neighborhood and
$\|E(xs)\|_q\le x^q\|E\|_q$ before the negligible enlarged
outer annulus. Even $O(N)$ in (C2) suffices. This proves the
error estimate in (S1) also at the nodes, without assuming
$\|H\|_q=O(\|B H\|_q)$.

## 4. The angular potential at a common zero

The factorization of (S2) is first made off the zeros. Near a
common simple zero $\phi_0$, the function
$A=u(u/v)^{(m+1)/h}$ has a simple zero and
$Q=A''/A+\mu$ has at most a simple pole. But $\Psi=B(X+r U/c)$
vanishes there too, so $Q_0\Psi$ extends as a smooth function
on each positive radius. All transformed terms are in the
required weighted spaces. The second angular derivative in
$L_0\Psi$ is the genuine derivative across a zero, with no jump,
since $B$ changes sign analytically. The estimates on the
cutoff tail of diamond-sign-tail.md §3 apply with this
removable product instead of the separate multiplier $Q_0$.
For each angular transform the form contribution of $Q_0$ is
still real by integration off the finite zero set.

If $Q$ is not identically zero, (S8) holds on functions with
these prescribed pointwise zeros. Indeed the compactness
argument there needs $Q_0 f\to0$ in distributions only on
compact subsets avoiding the poles. The limit must vanish
off the poles and the zeros of $Q_0$, and thus almost everywhere
by analyticity. The argument on the line is unchanged since
the endpoint limits are positive.

If $Q\equiv0$, the interval case is impossible by its endpoint
limits. On the circle $A$ is a real nontrivial periodic
solution of $A''+\mu A=0$, so $\sqrt\mu$ is a positive integer
and consecutive zeros are spaced by $\pi/\sqrt\mu$. The angular
transforms of $\Psi$ vanish at all those zeros. The ordinary
one-dimensional Dirichlet Poincaré inequality on each intervening
interval gives the nonnegativity of $L_0$ there in form sense.
This suffices directly for the final sign in diamond-sign.md.
The common-weight comparison, (S6) and the contradiction between
(S7) and (S8) now apply in all cases. This proves the theorem.

At no point is a nonvanishing pressure assumed at an actual
common simple zero, or a real symmetry imposed on the imaginary
radii. A zero of $v$ not shared with $u$ remains outside this
proof because the positive radial scale then becomes unbounded.
