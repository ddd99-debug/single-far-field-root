# Every intermediate scale of the weak phase

HM author strengthening of throat-phase.md and throat-far.md.
Assume the second-level gap there, and take the same real
ground-orthogonal phase, its true exterior projection $\mathcal W$,
and the regular filling $H$ in $B_{1/2}$. Let
$$
               B(r)=\sup_{\bar B_r}|H|,\qquad 0<r\le1/2 .
$$
The ball filling is not identically zero by (P1) and nonzero
incidence.

**Theorem.** Along every such sequence, for *every* intermediate
choice $\epsilon\ll r\to0$,
$$
                   B(r/2)/B(r)\to0 .                       \tag{A1}
$$
Consequently for every fixed $P>0$ and every fixed derivative
order $j$ the weak phase satisfies
$$
 N+T+\sup_{|X|\le 4\epsilon}|\nabla^j H(X)|
                             =o(\epsilon^P M_0) ,           \tag{A2}
$$
with $N,T,M_0$ as in throat-phase.md. Also
$$
 \sup_{2\epsilon\le |X|\le1/2}
                  |\mathcal W(X)-H(X)|=o(\epsilon^P M_0).
                                                               \tag{A3}
$$
The normalization is the macroscopic amplitude of this same
real projection. No fixed exponent or a priori angular cutoff
for the physical field is used.

## 1. Localizing the estimates on the regular part

For any intermediate $r$ set $M_r=B(r)/r^2$. In the proof of
throat-phase.md §2 we may replace $M_0$ by $M_r$ in (P3) and
(P4). Indeed inside $B_{r/2}$ the second derivatives of $H$
are bounded by $C B(r)/r^2$ by scaling the Helmholtz equation.
For every fixed $L$ the Taylor remainder in the physical and
angular $C^2$ estimates at $2\epsilon$ and $L\epsilon$ therefore
has precisely the needed bound. The harmonic comparison for
$\mathcal W-H$ on the outer annulus still uses its exact zero
data on $|X|=1/2$, independent of the smaller choice of $r$.
The chamber annular comparison uses its own $N$ and no regular
amplitude. Thus the subsequent core comparison is unchanged.

If $N/(\epsilon M_r)$ were unbounded on a subsequence, take
a further subsequence tending to infinity. After normalization
by $\epsilon N$ the positive-side comparisons, the scaled
negative-side decay bound at every fixed radius, and the sign
and energy arguments of throat-phase.md §3 apply exactly as
there. In particular for the negative side each fixed $L$
may be used before sending $L\to\infty$, since $r/\epsilon\to
\infty$. The orthogonality and spectral contradiction are the
same. We have therefore proved
$$
 N\le C\epsilon B(r)/r^2,\qquad
 T+|H(0)|+\epsilon|\nabla H(0)|
                   \le C(\epsilon/r)^2 B(r).
                                                               \tag{A4}
$$
All constants can be taken uniform in this sequential statement:
failure for every choice would yield a sequence with ratios
unbounded and $\epsilon/r,r\to0$. The comparison of the filling
difference then gives
$$
            |\mathcal W(X)-H(X)|
                 \le C\epsilon^3 B(r)/(r^2 |X|)
                        \quad(2\epsilon\le |X|\le1/2).        \tag{A5}
$$

## 2. Excluding bounded doubling even at one intermediate scale

If (A1) failed for an intermediate sequence $r=r_j$, then
$H(r_j X)/B(r_j)$ would have a nonzero real harmonic limit
on the open unit ball along a subsequence. This follows by
interior compactness of the scaled equation and the lower
bound on the half ball. The limit $h_*$ is even in the first
coordinate. By (A5) the actual scaled projection has the same
limit on every compact subannulus in that ball.

The leading nonzero homogeneous Taylor polynomial of $h_*$
does not vanish identically on the equator, by the harmonic
Cauchy recurrence and evenness. Hence some fixed small spherical
cap about an equatorial point contains no zeros of $h_*$ on
all radii $0<\rho\le\rho_1$ for sufficiently small fixed
$\rho_1>0$. For example take a closed cap where the leading
polynomial is bounded away from zero and dominate the Taylor
remainder there.
The same absence of zeros for the physical projection holds
eventually on every compact subinterval of these radii, with
the threshold allowed to depend on the subinterval. By the
true exposed-wall test on its negative half this cap excludes
$MC/r_j$ there. That contradicts the sector conclusion of
throat-far.md §1, which applies to every intermediate sequence
and every fixed positive truncation radius. This proves (A1).
The proof uses the tangent at zero of the intermediate-scale
surviving sign. It does not require strong geometric convergence
of the positive chambers on an entire annulus.

## 3. Iteration and consequences for the angular coefficients

For any fixed $K>0$, (A1) implies
$B(r/2)\le 2^{-K}B(r)$ throughout
$\epsilon^{1/2}\le r\le\epsilon^{1/4}$ for all sufficiently
small matching members. Otherwise one violating radius per
member on a subsequence would itself be an intermediate
sequence. Iteration and monotonicity of $B$ yield
$$
             B(\epsilon^{1/2})\le C_K\epsilon^{K/4} M_0
$$
using the uniform upper bound for the regular filling.
Taking $r=\epsilon^{1/2}$ in (A4) and (A5), and the fixed
derivative estimates in $B_{r/2}$ for $H$, gives (A2)–(A3)
since $K$ is arbitrary.

For the real rotated spherical coefficients of throat-far.md §3
we obtain, for every fixed $P>0$,
$$
 \left(\sum_{l,m}|b_{lm}|^2\right)^{1/2}=o(\epsilon^P M_0),
      \qquad
 d_{lm}+a_{lm}=o(\epsilon^P M_0)
                      \quad\text{for each fixed }l,m.        \tag{A6}
$$
Here $d_{lm}$ are the real incident coefficients. Indeed the
regular filling has coefficients
$$
       \left(d_{lm}+a_{lm}
              -b_{lm}\frac{y_l(1/2)}{j_l(1/2)}\right)j_l(r).
$$
No $j_l(1/2)$ is zero by uniqueness of the interior Dirichlet
problem.
The singular coefficient in the difference $\mathcal W-H$
at $S=2\epsilon$ therefore has multiplier
$$
          y_l(S)-y_l(1/2)j_l(S)/j_l(1/2).
$$
This has magnitude at least $|y_l(S)|/2$ uniformly for small
$S$. Indeed the ratio for $y_l$ is the bound in throat-far.md §3,
and $|j_l(S)/j_l(1/2)|\le C(2S)^l$ uniformly. For the latter use
the power series of $j_l(r)$ with leading term
$r^l/(2l+1)!!$ and successive ratios
$-r^2/[2i(2l+2i+1)]$, $i=1,2,\ldots$, as follows by its radial
equation. At $r\le1/2$ the other terms are smaller in sum
than half the leading term. Thus by Parseval and (A3),
$$
       \sum_{l,m}|b_{lm} y_l(2\epsilon)|^2
                                     = o(\epsilon^{2P}M_0^2).
$$
Since the $|y_l(2\epsilon)|$ are uniformly bounded below by
the last-term estimate there, the first bound of (A6) follows.
Finally (A2) bounds each fixed Taylor coefficient of the
regular filling, and hence each fixed coefficient of its
regular spherical expansion by the leading term of $j_l$
and angular orthogonality. This proves the second bound.

If $M_0$ is at most polynomial in $1/\epsilon$ along a
subsequence, all errors in (A6) go to zero in absolute units
faster than any fixed power of $\epsilon$. Even in this
case the second estimate is only at fixed indices. It does
not justify summing the incident coefficients as though they
were square summable. The conclusion of throat-far.md is
still needed for the contradiction in a bounded far-norm
family.
