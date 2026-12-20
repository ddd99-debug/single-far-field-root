# Moving complex circles at a degenerate angular pole

HM author proof. This addresses the remaining multiple angular
orders from diamond-laurent.md. The two auxiliary estimates are
proved separately in diamond-moving-norm.md and
diamond-moving-energy.md. All are local results on the same
actual smooth mixed solutions, with arbitrary smooth flat nonzero
exposed displacement and a narrow holomorphic sector on the
buried side. No finite angular span is assumed.

As in diamond-gauge.md let $m<l$ be the transverse degrees,
$u,v$ the nontrivial leading real analytic angular coefficients,
$h=l-m$, $d=(m+1)(l+1)$, $t_0=(m+l)/2$. At an angular node
$\phi_0$ write $r,s$ for the respective vanishing orders and
$$
 \delta=(s-r)/h,\qquad
 b=r-(m+1)\delta,\qquad \gamma=(r+s-1)/2 .
$$
**Theorem.** The case $s>r$ and $b=0$ or $b=1$ is impossible.
Together with diamond-laurent.md this leaves only the angular
orders $(1,0),(0,1),(1,1)$ at any node. Indeed if $r>s$
then $b>1$, and if $r=s>0$ then $b=r$. This reduction by
itself does not exclude a simple isolated zero of the
higher-degree coefficient.

The point here is the double characteristic left when the polar
coefficient vanishes. A fixed circle estimate of the constant
symbol need not dominate the growing variable lower terms.
Our comparison uses a contour shrinking with logarithmic radius
and two first-order estimates on that contour. The two angular
copies are retained.

## 1. Exact local geometry and annular inputs

Let $w=\phi-\phi_0$, and take
$$
  u/v=C_0 w^{r-s}F(w),\quad F(0)=1,\qquad \rho(w)=F(w)^{1/h}.
$$
Use the branch close to one on a fixed small disk. The physical
trace radius is $\rho(w)e^{-y}$, and $D=-\partial_y$ at fixed
$w$ in these new coordinates. Physical angle differentiation at
fixed original trace radius is $\partial_w-(\rho'/\rho)D$.

We use $a,b_\pm,K,E,Z,X$ of diamond-variable.md in this
parametrization, viewed at first as functions of $y,w$. There is
a $c_1>0$ and a fixed small $\eta_0>0$ such that all four inputs
are holomorphic for large $\Re y$, small $|\Im y|$, and
$$
        e^{-2c_1\Re y}<|w|<\eta_0 .                         \tag{M1}
$$
They are uniformly flat in $e^{-\Re y}$ there. Moreover
$a(y,w)$ is holomorphic for $|\Im y|<\pi/2+\epsilon_0$ on
the same annuli and $b_\pm(y,w)=a(y\mp i\pi/2,w)$.

To justify this, use the characteristic product and Taylor
estimates of hm-20261220/diamond.md §§2–4. Choose $2c_1 s<1$
and shrink the disk so the sector margins hold after scaling
by $\rho$. For either pressure the leading angular coefficient
has size at least $c e^{-2c_1 s\Re y}$ on (M1), dominating
the uniform relative quadratic Taylor remainder after removing
the degree factor. The linear root construction of diamond-angles
§2 then applies with only a fixed power loss in the trace
parameter. More explicitly on a transverse disk of radius
$|t|^{l+3}$, where $t=\rho e^{-y}$ or the corresponding continued
argument, the linear term of each $w_i(\xi,t,\phi)$ dominates
the flat constant trace and the bounded quadratic remainder.
Each has a unique such root, uniformly flat by the same Taylor
estimate. The roots agree first on fixed real angles with
nonzero pressures by the true graph, then on the annulus by
continuation. The root is single-valued there by uniqueness.
The negative graph is supplied by the buried-sector hypothesis.
As in diamond-variable.md, $a$ is a nonzero germ. It need not
extend through the missing central disk at each $y$.

For angular functions evaluated on moving contours write
$$
 Y=\sqrt n,\qquad M(y)=\min(y,Y),\qquad
 w=M(y)^{-8}e^{2i\theta},\quad 0\le\theta\le2\pi.
$$
This circle lies in (M1) for $y\ge y_0=(1+\epsilon)\log n$
and large $n$. The double covering is for a possible square root
in §3. Define
$$
 \psi(y)=ny-A n\log M(y),\qquad
 \|f\|_*=\|e^\psi M^{-2} f(y,M^{-8}e^{2i\theta})\|_{L^2(dy\,d\theta)},
 \quad y\ge y_0 ,
$$
for a fixed sufficiently large $A$ as specified in the companion
estimates. The symbol $M$ here is the truncated logarithmic
radius. The constant $\epsilon>0$ can be small. We use
$n$ in an arithmetic progression tending to infinity with
$$
 |\sin(n\pi/2)|\ge c_2,\qquad
 \operatorname{dist}\left(\gamma-\delta(n+t_0)\pm\tfrac12,
                                     \tfrac12\mathbb Z\right)\ge c_2.
                                                               \tag{M2}
$$
Such progressions exist since $\delta>0$ is rational. Take an
integer period divisible by four and the denominator of $\delta$,
and choose a real initial point away from the two discrete
obstructions.

## 2. The constraint on the moving contours

Write $N=\|a\|_*+\|b_+\|_*+\|b_-\|_*$. By
diamond-moving-norm.md there is a subsequence of (M2) such that
$$
 N\ge n^{(1+2\epsilon)n},\qquad
 \|Z\|_*\ge c_3N,\qquad
 \|E\|_*=o(N).
$$
Hence $X=2Z+E$ has norm comparable with $N$. Cut $X$ off to
zero on $y\le y_0$ and to its original value on $y\ge y_0+1$
by a fixed translated smooth cutoff. This costs $o(N)$.
That file also proves for the differential expression
$\mathscr L$ of (V4) that
$$
       \|e^\psi y^C\mathscr L X\|_{L^2(dy\,d\theta)}=o(n)N
                      \quad\text{for every fixed } C>0.       \tag{M3}
$$
In applying (V4), all derivatives are taken in the original
independent variables before the contour restriction. The
estimates include the true dilation arguments in its Volterra
integrals, which belong to the larger circle at the target
height and not in general to the source-height circle.

## 3. The double characteristic

Recall $Q=A_0''/A_0+\mu$ from diamond-gauge.md, where
$A_0$ has logarithmic derivative
$((l+1)u'/u-(m+1)v'/v)/h$. Here $\mu=k^2 a_{\rm rim}^2+1/4$.
The local order of $A_0$ is $b$, so $Q$ has at most a simple
pole. Put
$$
 \sigma(w)^2=w^2Q(w)/d,\quad
 L=w\partial_w,\quad \lambda=D+t_0,\quad
 T=L+\gamma-\delta\lambda .
$$
Choose $\sigma$ holomorphic on the double cover of the disk,
including zero in the variable $\sqrt w$. Indeed its square
vanishes to positive integer order or is identically zero.
We have $\sigma,L\sigma=O(|w|^{1/2})$.

The same calculation as (F2) and (F3) of diamond-gauge.md with
$J=w$ and $\omega=\log w$, now leaving $w^2Q$ variable, gives
$$
 \mathscr L X=h u v\, w^{-2} B^{-1}\mathcal P(BX),
 \quad B=(uv/w^{r+s})^{1/2}F^{t_0/h},
$$
$$
 \mathcal P=-T^2+\tfrac14+\sigma^2(\lambda^2-h^2/4)-\mu w^2.
                                                               \tag{M4}
$$
Here $B$ is a fixed analytic unit. The calculation is an
identity in the commuting derivatives $D,\partial_w$ at fixed
independent arguments, so no Mellin transform on a moving
contour is used. In particular the $\rho$ scale cancels the
nonmonomial radial gauge and the exponent of the monomial in
(F3) is $\gamma-\delta\lambda$.

Set $U=BX$, $T_\pm=T\pm(1/2+\sigma\lambda)$. Then exactly
$$
 \mathcal P=-T_+T_--(\sigma+L\sigma)\lambda
                           -h^2\sigma^2/4-\mu w^2 .
$$
Indeed the extra commutator in $-T_+T_-$ is
$[T,\sigma\lambda]=(L\sigma)\lambda$.
By (M3) the norm $\|e^\psi\mathcal P U\|_2$ is $o(n)N$,
since the fixed inverse powers of $w$ in the inverse multiplier
cost only fixed powers of $y$. By the last derivative estimate
of diamond-moving-norm.md,
$$
                \|e^\psi M^{-4}\lambda U\|_2=o(n)N .
$$
The remaining potential terms cost $O(N)$. Therefore
$\|e^\psi T_+ T_- U\|_2=o(n)N$.

But diamond-moving-energy.md proves
$$
       \|e^\psi T_+T_- U\|_2
              \ge c_4 n\|e^\psi M^{-2}U\|_2-o(n)N .
$$
The right side is bounded below by a fixed positive multiple
of $n N$. This contradiction proves the theorem.

The signs and the geometry matter. Shrinking the angular
circle contributes a positive first-order term at a large
positive mode $j$ precisely because $s>r$ gives $\delta>0$.
The argument does not cover a pole with a zero characteristic
slope left by a single simple pressure zero. In particular
the double-characteristic estimate is not a general replacement
for the real signed test.
