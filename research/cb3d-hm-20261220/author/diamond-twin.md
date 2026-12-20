# A complex-frequency estimate at a double turning point

HM author continuation. In diamond-gap.md and its line version in
diamond-end.md, one can allow zeros of $Q$ (or $Q_0$ on the line)
of orders one **or two**, with all other hypotheses unchanged.
The lower bound in (G1) becomes $c n/(\log n)^{40}$. Consequently
the exclusions in condition 1 of diamond-gauge.md and the interval
theorem of diamond-end.md need only exclude **zeros of order at
least three** of the indicated real potential in the angular
interior. All error estimates in diamond-variable.md and
diamond-end.md are $o(n/(\log n)^{40})$ times $N$ in the final
operator constraint. Indeed every displayed error contributing
to (V3) is bounded by $C n^{1-\epsilon}(\log n)^C$, and the
endpoint and cutoff errors can be made smaller than any fixed
negative power of $n$ relative to $N$.

Write $P_L=-\partial_x^2+V+LQ$ for the angular operator on a
circle or a line, with $V$ fixed real bounded smooth as above.
Near any double zero of the real analytic $Q$ we claim
$$
 \|f\|_2\le C\frac{\log S}{S}\|P_L f\|_2
       \quad (S=|L|^{1/2}\gg1)                               \tag{T1}
$$
for functions supported in a sufficiently small fixed neighborhood.
The estimate includes complex $L$ in all directions, with the same
constant. We give a proof rather than using a real-frequency
turning point approximation.

## The exact local model

After shifting the zero to $x=0$ write $Q=\epsilon x^2 b(x)^2$,
$\epsilon=\pm1$, $b>0$ real analytic near zero. The coordinate
$y$ with $y^2=2\int_0^x t b(t)\,dt$ and positive derivative at
zero satisfies $(dx/dy)^2 Q=\epsilon y^2$. The substitution
$f=(dx/dy)^{1/2}g$ as in (F3) gives
$-\partial_y^2+\epsilon L y^2$ up to a fixed bounded potential.
All norm multipliers are bounded and invertible here. Such a
potential can be absorbed once (T1) holds for the model.

Choose $\alpha^4=\epsilon L$ with $|\arg\alpha|\le\pi/4$ and put
$$
 U(X)=e^{-X^2/2}
             \int_0^\infty t^{-1/2}e^{-t^2/4-Xt}\,dt .
$$
This is entire, solves $-U''+X^2 U=0$, and has
$U(0)>0,\ U'(0)<0$. For the equation, two derivatives under
the integral reduce to integrating
$(t^2+2Xt-1)t^{-1/2}e^{-t^2/4-Xt}$, the derivative of
$-2t^{1/2}e^{-t^2/4-Xt}$. Uniformly for $|\arg X|\le\pi/4$,
$$
 |U(X)|\le C(1+|X|)^{-1/2}e^{-\Re(X^2)/2},\qquad
 |U(-X)|\le C(1+|X|)^{-1/2}e^{\Re(X^2)/2}.                  \tag{T2}
$$
The first follows by $\Re X\ge |X|/\sqrt2$. For the second
write $X=A e^{i\gamma}$, $A\ge4$. Rotate $t$ to $e^{i\gamma}r$
for $|\gamma|<\pi/4$, using Gaussian decay on the large arc
and integrability at zero. After square completion and removal
of the prefactor $e^{X^2/2}e^{i\gamma/2}$ the integral is
$$
        \int_0^\infty r^{-1/2}
                     e^{-e^{2i\gamma}(r-2A)^2/4}\,dr .
$$
Its modulus is bounded by $C A^{-1/2}$ uniformly. The intervals
$r<1/A$ and $|r-2A|<1$ give this by absolute value. Elsewhere
integrate by parts by dividing by $-e^{2i\gamma}(r-2A)/2$.
The endpoint terms and the total variation of
$r^{-1/2}/(r-2A)$ on those intervals are $O(A^{-1/2})$.
For example on $[1/A,A]$ the two derivative integrals are
bounded by $C\int_{1/A}^A(r^{-3/2}/A+r^{-1/2}/A^2)dr$.
For $r\ge A$ outside the unit gap use the integrability of
$(r-2A)^{-2}$ there and of $r^{-3/2}$ on $[A,\infty)$.
The exponentials have modulus at most one after the completion.
Continuity of the original entire function gives (T2) at the
limiting rays as well.

The two solutions $U(\pm\alpha y)$ have Wronskian of modulus
$c|\alpha|$. Form the Green kernel using $U(-\alpha y)$ on the
left of the pole and $U(\alpha y)$ on its right, with the
normalization making the derivative jump $-1$. For all real
$y,t$, (T2) gives
$$
 |G(y,t)|\le
 \frac{C}{|\alpha|}
       (1+|\alpha y|)^{-1/2}(1+|\alpha t|)^{-1/2}.
$$
Indeed for equal signs the growing factor is at the smaller
distance to zero, and for opposite signs both are nonincreasing.
For a compactly supported $g$ the integral of $G$ against its
model operator equals $g$ by integration by parts, irrespective
of any global radiation convention. On a fixed bounded interval
the kernel has Hilbert–Schmidt norm at most
$C\log(2+|\alpha|)/|\alpha|^2$. This proves (T1) for the model
and hence for the actual operator.

## The spectral estimates with logarithmic losses

Use $L=(n+i\tau+m)(n+i\tau+l)/d$ and $b_n=\log n$ for large
$n$. For real weights and unit $f$, the replacement for (G2) is
$$
 \|P_L f\|_2\le n/b_n^4
      \quad\Longrightarrow\quad
                \int Q|f|^2<- b_n^{-6}.                    \tag{T3}
$$
Indeed if false along a sequence, the real energy identity gives
$\|f'\|_2=O(n/b_n^3)$.
As in diamond-gap.md, testing by $Qf$ implies
$\|Q f\|_2\to0$, so the mass concentrates at the zeros.
For each double zero apply (T1) to a fixed compact cutoff
times $f$. The commutator costs $C(1+\|f'\|_2)$, giving
$o(1)$ mass norm there by (T1). Thus mass can only concentrate
at simple zeros. The real derivative test in diamond-gap.md
with $\chi=Q'$ then forces $\int(Q'Q)' |f|^2\to0$, impossible
since $(Q'Q)'$ is strictly positive on those remaining zeros.
This proves (T3).

The real eigenvalue slope in the band $|\zeta_j(n)|\le n/b_n^4$
is now at most $-c n/b_n^6$. In $[M,2M]$ there are still at
most $C M$ possible indices by the same min-max comparison.
In particular the set $|\zeta_j(n)|\le n/b_n^8$ has length
$O((\log M)^{-2})$ per index. To justify the no-reentry
argument use $\zeta_j(n)/n$ and a fixed wider band of radius
$\tfrac12(\log(2M))^{-4}$ on this interval. On the wider band
the derivative is negative with magnitude at least a constant
times $(\log M)^{-6}$. The total excluded fraction tends to
zero, and we may select real weights as in diamond-gap.md with
real gap at least $n/b_n^8$.

For these weights suppose there were complex-frequency residuals
$o(n/b_n^{40})$ on unit vectors. Write $T=|\tau|$,
$S_1=n+T$, $D_1=1+\|f'\|_2$ and $L=A+iB_1$.
The real gap excludes $T\le c b_n^{-8}$ for some fixed small
$c>0$ by the norm of the potential change. Otherwise the
real and imaginary parts of the energy give
$$
 D_1=o(n T^{-1/2} b_n^{-20})\quad(T\le n),\qquad
 D_1=o(\sqrt T\, b_n^{-20})\quad(T\ge n).
$$
In particular $D_1\log S_1/S_1\to0$ in both cases.
Again testing by $Q f$ gives $\|Q f\|_2\to0$, and (T1) with
fixed cutoffs, now using $|L|^{1/2}\asymp S_1$, excludes mass
at the doubles even at arbitrarily high imaginary frequencies.

For completeness, the squared norm cross term yields
$|B_1|\|Q f\|_2\le o(n/b_n^{40})+C|B_1|^{1/2}D_1^{1/2}$.
The real derivative test thus has extra error bounded by
$o(n)D_1+C |B_1|^{1/2}D_1^{3/2}=o(S_1^2)$. For $T\le n$
the second term is $o(n^2 T^{-1/4} b_n^{-30})$,
and $T\ge c b_n^{-8}$ suffices. For $T\ge n$ use
$o(\sqrt n\,T^{5/4})$. If $|A|/S_1^2$ stays bounded below,
this derivative test contradicts concentration at the simple
zeros exactly as above. Otherwise along a subsequence
$T\asymp n$, $|B_1|\asymp n^2$, and the squared norm estimate
implies $D_1\|Q f\|_2=o(1)$. This contradicts the short-interval
bound around the simple zeros in diamond-gap.md, applied only
inside their fixed neighborhoods, since these now carry
$1-o(1)$ of the mass. This proves the claimed complex gap.

For higher-order zeros the local scaling already indicates the
limitation of this proof. At a real zero of order $p>2$, a
normalized cutoff of width $n^{-2/(p+2)}$ has real operator norm
$O(n^{4/(p+2)})$ by balancing its second derivative and the
potential. This is smaller than $n/(\log n)^{40}$, so the
uniform real gap asserted here would be false without further
input in that case. This test is at operator level and does not
supply a physical matching pair.
