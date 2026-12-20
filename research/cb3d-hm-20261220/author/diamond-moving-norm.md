# Angular and radial estimates on the actual moving contour

HM author proof of the norm statements in diamond-moving.md.
Take (M1), (M2) and the contours there. Fix $A>100/c_1$,
enlarging further below if necessary. All constants are
independent of $n$ on the selected sequence. Let
$\mathcal W(y)=e^{\psi(y)}M(y)^{-2}$ and $y_0=(1+\epsilon)\log n$.

## 1. A large moment and the full three-ray lower bound

The angular Laurent coefficients of $a(y,w)$ on any fixed
sufficiently small circle are $a_j(y)$, $j\in\mathbb Z$.
They are holomorphic for $|\Im y|<\pi/2+\epsilon_0$ at large
$\Re y$ and uniformly flat in $e^{-\Re y}$ for fixed $j$.
At least one coefficient is nonzero as a germ. Relative to
the basis $e^{2ij\theta}$ on the moving contour, the three
inputs $a,b_+,b_-$ have coefficients
$$
 M^{-8j}\big(a_j(y),\, a_j(y-i\pi/2),\,a_j(y+i\pi/2)\big).
$$
Set $b_j=A n+8j+2$ for the weight exponent in this file.
Thus the scalar weight including the moving circle is
$e^{ny}M^{-b_j}$.

For a sufficiently small $\epsilon>0$ and a subsequence of the
chosen arithmetic progression, we have $N\ge n^{(1+2\epsilon)n}$.
Otherwise take a fixed nontrivial $a_j$ and a unit interval
$Y_1\le y\le Y_1+1$ at large $Y_1$. Choose an allowed $n$
within a bounded distance of $e^{Y_1/(1+3\epsilon)}$.
Then $y\ge y_0$, $M=y$, and the unweighted norm of $a_j$
on this interval is at most
$$
 C\exp\{(1+2\epsilon)n\log n-n Y_1+
                              (A n+8j+2)\log(Y_1+1)\}
         \le C\exp(-c e^{Y_1/(1+3\epsilon)}).
$$
The argument of diamond-weight.md §1 applies with
$1+3\epsilon$ in place of $1+2\epsilon$, choosing
$\pi(1+3\epsilon)<\pi+\epsilon_0$.
Uniform first derivative bounds give the same decay with a
smaller constant on interior real intervals. Two constants
propagates it to $|\Im y|\le \pi/2+\epsilon_0/2$ by taking
these intervals as slits in fixed size rectangles. Under
$\zeta=e^{\gamma_0 y}$, with
$\pi/(\pi+\epsilon_0)<\gamma_0<1/(1+3\epsilon)$,
the resulting function on a right half-plane decays faster
than all exponentials. Shifting its vertical line integral
against $e^{t\zeta}$ for each real $t$ and using Fourier
uniqueness gives zero, a contradiction.

We prove $\|Z\|_*\ge c N$ without treating the imaginary values
as evaluations of a moving-angle holomorphic function of $y$.
Choose a fixed $J_0>20/c_1$ and take $A>16J_0+100/c_1$.
The modes $j<-J_0 n$ of all three inputs have negligible norm.
Indeed the negative Laurent coefficients on the moving circle
have bound $C(e^{-c_1 y}M^8)^{|j|}$ by the inner circle available
in (M1), even with the three imaginary shifts. This beats
$e^{ny}$ with any fixed polynomial factors. For all remaining
modes $b_j\ge c n>0$.

For fixed real $p$ on the radial half-line $y\ge y_0$, use
the sharp cutoff and the scalar multiplier calculation of
diamond-weight.md §3 for $a_j$. For every $p$ satisfying
$|\sin(p\pi/2)|\ge c_0>0$, the squared norm of the three
unscaled scalar ray values in weight $e^{py}$ is bounded by
a fixed constant times the squared norm of their combination
$-i a_j(y-i\pi/2)+i a_j(y+i\pi/2)$ in that weight, plus
$$
          C e^{2p y_0}
                 \sup_{|\alpha|\le\pi/2}|a_j(y_0+i\alpha)|^2 .
$$
This holds even for negative $p$. The stable direction of
Mellin evolution depends only on its imaginary frequency, and
the inhomogeneous bound is uniform in the real weight.
We choose $c_0$ small enough that the original $n$ satisfy
this condition.

For $b_j>0$ the squared weight with $M^{-2 b_j}$ is comparable
with the sum of the squared weights obtained by replacing $M$
separately by $y$ and by the constant $Y=\sqrt n$. For the
constant one the preceding inequality at $p=n$ suffices.
For the $y$ weight use the positive mixture
$$
 e^{2ny}y^{-2 b_j}=\frac1{\Gamma(2b_j)}
       \int_0^\infty t^{2b_j-1} e^{(2n-t)y}\,dt.
$$
Integrate the preceding inequality with $p=n-t/2$ only where
the sine condition holds. For each $y_0\le y\le Y$ this retains
at least half of the mixture after decreasing $c_0$ by a fixed
factor. In fact after normalization the density of $t$ is
gamma of shape $2b_j$ and rate $y$, hence unimodal with sup
bounded by $C y/\sqrt{b_j}\le C'$. For a direct sup bound
compare the maximum with its values over a distance
$\sqrt{b_j}/y$ on one side, using the second derivative of
the logarithm at the maximum and in that interval. The sum
of interval suprema of a unimodal probability density over
adjacent intervals of length four is bounded by a constant
times one plus its global sup, by monotonicity on the two
sides. The discarded fraction is thus $O(c_0)$ uniformly.
For $y>Y$ the constant weight already dominates. All errors
sum to at most $C e^{2n y_0}$ since
$$
 \sum_{j\ge-J_0 n} M(y_0)^{-2 b_j}
                \sup_{|\alpha|\le\pi/2}|a_j(y_0+i\alpha)|^2
                      \le C.
$$
This follows from a fixed outer circle for $j\ge0$ and
the inner circle $|w|=e^{-c_1 y_0}$ for $j<0$. Tonelli's
theorem and Parseval on the actual contours now give
$\|Z\|_*\ge c N$ by the strict moment margin.

## 2. Evaluating a dilation on the correct circle

Let $f(y,w)$ denote any one of the four inputs, with Laurent
coefficients $f_j(y)$. Put $v=-\log x\ge0$ for the dilation
argument $0<x\le1$. On a unit slab $b\le y\le b+1$, $b\ge y_0$,
write $B_b=C_0 n(1+b)$. We need a shifted strip norm at
$(y+v,w(y))$, where $w(y)=M(y)^{-8} e^{2i\theta}$.
For constant complex shifts $|\zeta|,|\xi|\le2/B_b$ the following
bound holds:
$$
 \begin{split}
 &\|\mathcal W(y) f(y+v+\zeta,M(y)^{-8}e^{2i(\theta+\xi)})
                                \|_{L^2([b,b+1]\times\mathbb S^1)}
 \\ &\qquad\le
 C e^{-n v/2}
     \|\mathcal W(t) f(t,w(t))\|_{L^2([b+v-1,b+v+2]\times\mathbb S^1)}
                      +C e^{-3n b}.                         \tag{MN}
 \end{split}
$$
The slab norms are evaluated in the real angular coordinate.
The three allowed input cases with imaginary radial shift and
the negative graph use their respective analytic strips.

To prove (MN), first discard the Fourier indices outside
$-J_0 n\le j\le n b/100$. On the negative side use
$|w|=e^{-c_1(y+v)}$, and on the positive side a fixed small
outer circle. Indeed for the positive indices the ratio has
size at most $(C M(y)^{-8})^j$ even on the shifted arguments.
Since $M(y)\ge\min(y_0,\sqrt n)$ tends to infinity, it beats
$e^{-5n(b+1)}$ on the discarded indices for large $n$.
The negative side has the analogous bound by the choice
of $J_0$. All these estimates are independent of $v$.

For the retained coefficients approximate each of the two
analytic functions
$$
        e^{ny} m_0(y)^{-b_j} f_j(y+v),
                     \qquad m_0(y)=y\quad\text{or}\quad Y
$$
on $[b-1,b+2]$. Their sup on a fixed small complex neighborhood
is at most $C e^{n(b+3)}$. For negative indices use $b_j>0$
and the fixed-circle bound for the coefficients, and for
positive ones the factor $|m_0|^{-8j}$ absorbs their possible
fixed-circle exponential growth. Use the same analytic polynomial
approximation and interior derivative bounds as (V1) of
diamond-variable.md in one variable. With sufficiently large
$C_0$ the shifted norm on $[b,b+1]$ costs at most the real
norm on $[b-1,b+2]$ times a fixed constant, plus
$C e^{-5n(b+1)}$. Indeed the approximant has degree
$O(n(1+b))$, and its $k$th derivative on the inner interval
costs $(C n(1+b))^k$ by the weighted Legendre identity there.
Taylor summation gives the shift bound. In returning to the
weight at unshifted $y$, the factor change is bounded since
$b_j/y=O(n)$ in the retained range. The angular shift also
costs only a constant.

On the real larger interval we may replace either auxiliary
weight by the larger one $e^{ny} M(y)^{-b_j}$. The exact ratio
to its source weight at $y+v$ is
$$
 e^{-nv}\left(\frac{M(y+v)}{M(y)}\right)^{b_j}
 \le \exp(-nv+ b_j v/y)\le e^{-nv/2}
$$
for large $n$, because $b_j\le A n+8 n b/100+2$ and
$y\ge b-1$. This is the gain needed when a kernel samples
a smaller physical radius on a larger angular circle.
Parseval and the finite number $O(n(1+b))$ of retained indices
give (MN).

The squared source norms on the right of (MN) sum over consecutive
slabs with bounded overlap. The single extra part below $y_0$
costs $C e^{n y_0}$ by uniform boundedness. Cauchy estimates in
$\zeta,\xi$ now permit $k$ derivatives in the **independent**
variables $D,L$ with cost $(C k B_b)^k$, by nested equal strip
losses. In taking them hold the base contour point $w(y)$
fixed, varying the free arguments of the holomorphic function.
This works even across the corner of $M$. The original angular
derivative is $w^{-1}L-(\rho'/\rho)D$, so each such derivative
has in addition at most a fixed power of $1+b$, using
$|w|^{-1}=M^8\le (b+1)^8$. The same is true of all fixed
coefficient or inverse pressure factors and the scaled
Taylor remainders, on shrinking the available strip.
The constants may be raised to the number of insertions but
do not depend on the slab or on $n,v$.

## 3. The differential identity on the moving contours

The rows of (D3) persist at the given fixed complex angular
points for real $s=e^{-y}$ by analytic continuation as in
diamond-variable.md. On smaller dilation arguments $sx$
the same point is still in (M1). Normalize by
$(\rho s)^{m_i-1}A_i$ and set
$L_* = N+\|K\|_*$. We recall the steps leading to (V3) to
specify exactly which losses are taken.

After $j\ge1$ potential insertions, before dividing by
$(\rho s)^2$, the ordered integral contributes
$(\rho s)^{2j}(1-x^2)^{j-1}$ and two ordered factorials as
in (V2). The $2j$ derivatives, with up to two more $D$
derivatives, cost at most
$(C j B_b)^{2j+2}(1+b)^{C(j+1)}$ by (MN).
After division by the factorials this is bounded by
$C^{j+1} B_b^{2j+2}(1+b)^{C(j+1)}$.
The Cauchy estimates are applied on constant shifts of the two
independent variables at each base point, as just explained.
All Taylor coefficients are analytic on these strips with
polynomial costs in $1+b$ through the factors $1/A_i$.
These estimates also justify convergence and evaluation of
the angular series at the moving complex angles.
The $x^{n/2}$ of (MN) replaces the original $x^n$ in the
dilation estimates. It gives the same powers of $1/n$ in each
fixed moment of $1-x^2$ or $1-x$. Errors $e^{-3nb}$ remain
negligible throughout after summation and fixed polynomial
losses. As in (V2), $j\ge3$ terms sum geometrically since
$e^{-b}n(1+b)^C=o(1)$ for every fixed $C$.

For a single row, local corrections and kernels therefore
give $\|E\|_*=o(L_*)$ since their largest bound is
$O(R^2 n)$ up to fixed logarithms, where $R=e^{-y_0}$.
This gives $L_*=O(N)$. In the subtraction divided by
$(\rho s)^2$ the retained terms are the same as in (V3):
$$
 (B_1/A_1-B_2/A_2)X+
     \tfrac14(\mathcal I_m P_1-\mathcal I_l P_2)X=e.
$$
Here $B_i$ are the pressure coefficients and
$P_i=A_i^{-1}P A_i$ in the original physical angle.
Each $\mathcal I_i$ uses dilation at the same angular point,
before changing contours. In the error with up to two $D$
derivatives, the local remainder costs $R n^2$, and all
$j\ge3$ terms cost $R^4 n^5$ after retaining two powers
of $1-x^2$. At $j=2$, the conjugation difference saves one
derivative or the dilation difference gains one $1-x$.
Either costs at most $R^2 n^3$. At $j=1$ after subtracting
the constant term there is one extra radius and the analogous
two savings give $R n^2$. Input corrections of quadratic
order at $j=1,2$ cost $R^2 n^3$ and $R^4 n^4$ respectively.
All costs multiply $O(N)$ and allow arbitrary additional fixed
powers of $1+y$ in the output, with corresponding logarithmic
losses. Indeed every bound has a fixed positive power of
$e^{-b}$, so the slab supremum is at $y_0$ up to a constant.
They are all $o(n)N$, even after changing the output weight
from $\mathcal W$ to $e^\psi$ by the factor $M^2$.

Apply the same two derivatives and coefficients as in (V4).
The identity $(D+i)\mathcal I_i=1$ is used in the independent
variables before contour restriction (here $i$ is a real
degree). The cutoff at $y_0$ changes the norm of any fixed
derivative of the equation by at most $e^{n(y_0+1)}$ times a
fixed polynomial in $n,1+y_0$, negligible by §1. The resulting
estimate is exactly (M3).

## 4. The remaining single logarithmic derivative

The factorization of (M4) also uses an estimate on
$M^{-4}\lambda U$. A direct use of (MN) would incur $n(1+b)$
on the entire unbounded tail, where $M=Y$ no longer grows.
Instead use the first-order inequalities of
diamond-moving-energy.md. They are proved there independently
of (M3). The bulk inequality (H3) retains a fixed positive
multiple of $\|S f\|^2+\|(\partial_y+K) f\|^2$ on its left
in the following sense:
$$
 \|S f\|_2+\|(\partial_y+K) f\|_2
               \le C\|H f\|_2+C e^{-nY/2}
$$
for $f_1,f_2$ there. This follows from the displayed absorption
estimates in §2 of that proof by using, for example, only half
the $\|S f\|^2$ when absorbing the product and commutator errors.
The real part of $a$ is bounded below and all first-order
coefficients are bounded. Therefore
$$
 \|L f\|_2+\|\partial_y f\|_2
      \le C\big(\|H f\|_2+n\|f\|_2+e^{-nY/2}\big).
$$
We need this estimate with an extra multiplier $M^{-3}$.
It is valid in the form
$$
 \|M^{-3} L f\|_2+\|M^{-3}\partial_y f\|_2
      \le C\big(\|H f\|_2+n\|M^{-3} f\|_2+e^{-nY/2}\big).
$$
Indeed solve for $L f$ from $S f$, then for $\partial_y f$
from $(\partial_y+K) f$, bounding $M^{-3}S f$ and
$M^{-3}(\partial_y+K) f$ by their unweighted norms. This
introduces no derivative of the multiplier.

Use $f=f_1=e^\psi M^{-1}U$ and the minus operator of (H1).
In solving for $\lambda$ the weight derivative costs at most
$C n$ and $M'/M$ is bounded. Also the commutator of $T_-$
with $M^{-1}$ costs $O(\|e^\psi M^{-2}U\|_2)=O(N)$ in the
weighted equation. Thus
$$
 \begin{split}
 \|e^\psi M^{-4}\lambda U\|_2
 &\le C\|e^\psi M^{-1}T_-U\|_2+
              C n\|e^\psi M^{-4}U\|_2+O(N)\\
 &\le C n^{-1/2}\|e^\psi T_+T_- U\|_2+o(n)N .
 \end{split}
$$
The second step uses the first composition estimate in
diamond-moving-energy.md §4 and $M\ge y_0\to\infty$.
Insert this in the exact factorization of (M4), using (M3)
and $|\sigma|+|L\sigma|\le C M^{-4}$. The coefficient
$C n^{-1/2}$ multiplying the composition can be absorbed.
This gives $\|e^\psi T_+T_-U\|_2=o(n)N$ and hence the claimed
$\|e^\psi M^{-4}\lambda U\|_2=o(n)N$ for the constrained input.
