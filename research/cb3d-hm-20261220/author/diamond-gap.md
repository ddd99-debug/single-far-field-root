# A uniform gap for a real turning potential on an angular circle

HM author lemma for diamond-gauge.md. Let $Q$ be a fixed real smooth
periodic potential on a real circle, nonzero as a function, with at
most simple zeros. This includes both the no-zero and the sign-changing
cases. Let $m,l,\mu,d$ be fixed real constants with $d>0$. Set
$$
 H(z)=-\partial_\theta^2-\mu+
             \frac{(z+m)(z+l)}{d}Q(\theta)
$$
on the periodic $H^2$ domain. For all sufficiently large $M$ there
are real $M\le n\le 2M$ with $|\sin(n\pi/2)|\ge 1/2$ such that
$$
           \|H(n+i\tau)f\|_2\ \ge c n\|f\|_2
              \qquad(\tau\in\mathbb R).                     \tag{G1}
$$
The constant $c>0$ is independent of $M$. In fact the excluded
set of $n$ for this inequality can be made of relative measure
arbitrarily small by decreasing $c$.

## Real weights

Use $n$ first as a continuous large variable. For $\|f\|_2=1$ and
$\|H(n)f\|_2\le n$ we have
$$
                      \int Q|f|^2\le -c_1<0.                \tag{G2}
$$
If this failed along a sequence, the energy identity would first
give $\limsup\int Q|f|^2\le0$, hence along a subsequence
$\int Q|f|^2\to0$ and $\|f'\|_2=o(n)$. Write $\lambda=(n+m)(n+l)/d$.
Testing the equation against $Q f$ then gives
$\lambda\|Q f\|_2^2=o(n^2)$ by integration by parts. Thus the
mass concentrates on the zeros of $Q$.
Take the real part against $\chi\overline{f'}$ for any real smooth
$\chi$. The second derivative contributes $\int\chi'|f'|^2/2$,
and the real potential contributes
$-\lambda\int(\chi Q)'|f|^2/2$. The remainder is $o(n^2)$, so
$\int(\chi Q)'|f|^2\to0$. With $\chi=Q'$ this contradicts the
positive minimum of $|Q'|$ on the zero set. If there are no zeros
the concentration is already impossible. This proves (G2).

The ordered periodic eigenvalues $\zeta_j(n)$ are locally Lipschitz
by the min-max principle and the bounded change in multiplication
potential. For each $n$ where $|\zeta_j(n)|\le n$, their right
upper derivatives are $\le-c_2 n$. Indeed on the eigenspace the
form derivative is $(2n+m+l)\int Q|f|^2/d$ on a unit vector,
negative by (G2). To see directly that this controls each
right derivative at a multiplicity, take a unit eigenvector at
$n+t$ of the same ordered eigenvalue. Its projection onto the
orthogonal complement of the eigenspace at $n$ has size $O_n(t)$
by the spectral gap there, applying $H(n)-\zeta_j(n)$ to the
equation. The contribution of this complement to the Rayleigh
quotient of $H(n)-\zeta_j(n)$ is $O_n(t^2)$ by the same equation.
The derivative bound follows without choosing differentiable
eigenvectors.

On $[M,2M]$, the eigenvalues entering $|\zeta_j(n)|\le\eta n$
for $0<\eta<1/2$ have indices $j\le C M$ by comparison with
$-\partial_\theta^2-C M^2$. Each such near-zero set has length
at most $C\eta$: in the wider band $|\zeta_j(n)|\le n$ the
function $\zeta_j(n)/n$ is strictly decreasing with derivative
$\le-c_3$ almost everywhere. It cannot reenter the smaller band
from below, by continuity and the wider band's derivative bound.
Removing a set of length at most $C\eta M$ therefore gives
$\|H(n)f\|_2\ge\eta n\|f\|_2$. Choose $\eta$ fixed small enough
that many $n$ with $|\sin(n\pi/2)|\ge1/2$ remain.

## Complex weights

For these remaining $n$, suppose there were a sequence $n\to\infty$,
$\tau\in\mathbb R$, $\|f\|_2=1$, with
$$
 h=H(n+i\tau)f,\quad \|h\|_2=o(n),\qquad
 A+iB=(n+i\tau+m)(n+i\tau+l)/d .
$$
If $\tau\to0$ along a subsequence then the operator norm of the
potential change is $o(n)$, contradicting the real gap. Thus
$T=|\tau|\ge c_4>0$ after restriction. Let $D=1+\|f'\|_2$,
$S=n+T$. We have
$$
 |B|\asymp n T,\quad |A+iB|\asymp S^2,\quad
 D^2\le C+o(n)(1+|A/B|).
$$
The last estimate follows by eliminating the real number
$\int Q |f|^2$ from the two parts of the inner product with $f$.
In particular
$$
 D=o(n/\sqrt T)\quad(c_4\le T\le n),\qquad
 D=o(\sqrt T)\quad(T\ge n).                                 \tag{G3}
$$
Testing against $Q f$ now gives $|A+iB|\|Q f\|_2^2=o(S^2)$
by integration by parts, since $D=o(S)$. Hence the mass again
concentrates near the simple zeros.

An estimate for the imaginary potential is needed before taking
a real derivative test. Expand the squared norm of
$(-\partial_\theta^2-\mu+A Q)f+iB Q f$. The cross term is bounded
by $C |B| D$ since only the derivative of $Q$ contributes after
integration by parts. Thus
$$
        |B|\|Q f\|_2 \ \le o(n)+C |B|^{1/2}D^{1/2}.            \tag{G4}
$$

If $|A|/S^2$ stays bounded below along a subsequence, the same
real test against $\chi\overline{f'}$ as above has additional
error at most
$$
 C |B| \|Q f\|_2 D
 \le o(n)D+C|B|^{1/2}D^{3/2}=o(S^2).
$$
Indeed in the first regime of (G3) the second term is
$o(n^2 T^{-1/4})$, and in the second regime it is
$o(\sqrt n\,T^{5/4})$. This yields the same contradiction by
$\chi=Q'$.

In the remaining case $|A|=o(S^2)$ one has $T\asymp n$ and
$|B|\asymp n^2$. Then (G3) gives $D=o(\sqrt n)$, and (G4) gives
$D\|Qf\|_2=o(1)$. This is impossible: on a circle with at most
simple zeros there is a constant $c_5>0$ such that
$D\|Q f\|_2\ge c_5$ on all unit vectors. To verify this,
$\|f\|_\infty^2\le C D$ by the fundamental theorem of calculus
applied to $|f|^2$ starting at a point below its mean. For small
fixed $\delta>0$, the union of intervals of radius $\delta/D$
around the finitely many zeros carries at most $1/2$ of the mass.
Outside it $|Q|\ge c_6\delta/D$. This proves the lower bound,
and completes (G1). No finite cutoff of the imaginary Mellin
frequencies was made.
