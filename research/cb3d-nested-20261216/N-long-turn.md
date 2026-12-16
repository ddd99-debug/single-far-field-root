# N448. A displaced two-entry test far along a line, keeping a short displacement difference

Use N402–406. Write $n\to\infty$, $L=\lceil\log^3 n\rceil$, $D_n=n/\log^{60}n$. The low parameters $a,b$ are in the fixed compact set, $h=\pm k/2$, $\kappa=2h$, and both constants $\theta,\beta$ range over fixed compact subsets of $\mathbb C^*$. Suppose on a continuous parametrized pair $(v,u)$
\[
\begin{gathered}
 \min(\Re(hv),\Re(hu))\ge c n,\quad
    |v|+|u|\le C n^{5/4},\quad\operatorname{diam}\{v\}\ge c n,\\
 |u-v|\le C n\ \text{at one point},\qquad
       |\theta^{-2}e^{2\kappa(a-b)}-1|\ge e^{-D_n}.
\end{gathered}
\]
The last lower bound can be relaxed by a fixed multiplicative constant. In the notation of N404 suppose
\[
 \begin{split}
 |P_a(v)-\theta P_b(u)|&\le e^{-c n}|P_a(v)|,\\
 |C_a(v)+D_a(v)-\beta(C_b(u)+D_b(u))|&\le e^{-c n}.
 \end{split}                                                        \tag{1}
\]
Here $C_a,C_b$ are single valued on $c' n<|v|<C'n^{5/4}$ for sufficiently small and large fixed $c',C'$ respectively, and each is the sum of an arbitrary Laurent polynomial of degrees at most $L$ in either direction and a holomorphic remainder of log upper cost $O(n/\log^2 n)$. The two $D$ use the genuine opposite sine and the actual square roots. These hypotheses are inconsistent for all large $n$. The parameters $c,C$ need not be absolute. Replacing $L$ by any fixed multiple does not change the argument.

## 1. Small enough individual costs

Use the exact $s(v)$ from N404. In the initial half-plane with real part in the growth direction $\ge c_1 n$, the offset $\Delta$ has $|\Delta|\le C_1 n$ by the single bounded-difference point, and $\Re\Delta=O(1)$. Throughout this region one has an exact solution
\[
             s=v+\Delta-\kappa^{-1}\log(s/v)
\]
at bounded distance from $v+\Delta$, with the half-plane logarithms, by contraction. The ratio there is bounded above and below by constants. The approximate equation has just one fixed logarithm label by continuity. In particular $|u-s(v)|\le C e^{-cn}$ on the given pair, and the ratio is uniformly bounded there too (or first use the a priori $O(\log n)$ log bound from the polynomial range to deduce the bounded difference everywhere). Also $|\Delta|\ge c_2 e^{-D_n}$.

Apply N406 with $Q$ including the coefficient $\beta$ and subtract a common constant. Let $B$ be the resulting coefficient maximum. We claim
\[
          \sup_{\rm pair}|P(v)-Q(u)|\ \ge e^{-n/\log^3 n}B           \tag{2}
\]
for arbitrary such polynomials $P,Q$. Suppose the contrary, with $B=1$. All polynomial upper costs on the enlarged domain in log, including a first derivative on the required subannuli, are $O(L\log n)$. Thus replacing $u$ by $s(v)$ is permitted. The projected continuum in a disk of radius a small fixed multiple of $n$ about one of its points gives the upper bound $e^{-c_3 n/\log^3 n}$ on a smaller such disk for $P(v)-Q(s(v))$, as in N404 §2. Only the original signed clearance and a subarc of diameter comparable to $n$ are used. Call the center $v_0$.

Use $w=s-v$, $\chi=\theta^{-2}e^{2\kappa(a-b)}e^{-\kappa w}$ as in N406. At the center $|\chi_0-1|=|w_0/v_0|\ge c_4 e^{-D_n} n^{-5/4}$ by the log equation and the half-plane derivative bound. On $|w-w_0|\le e^{-2D_n}$ the rational formulas $v=w/(\chi-1)$, $s=\chi v$ stay in the indicated analytic neighborhoods by the same lower bound (the numerators and all original positions are at most polynomial, and $e^{-2D_n}/|\chi_0-1|$ is exponentially small on this scale). They give the same determination by analytic uniqueness, with $w'\ne0$ as in N406. Form
\[
      A(w,\chi)=(\chi-1)^{3L}(vs)^L(P(v)-Q(s))
\]
after this substitution. Its degrees in each variable are at most $3L$. The substituted exponential polynomial and its first $(3L+1)^2$ Taylor coefficients at $w_0$ are $\le e^{-c_5 n/\log^3 n}$ by Cauchy: the loss in log is at most $O(L\log n+ L^2 D_n)$.

For precision, recovery of the coefficients of $A$ from this data costs $\exp(\operatorname{polylog} n)$. Use the columns $t^i e^{-j\kappa t}$, $0\le i,j\le 3L$ with $t=w-w_0$. With rows of Taylor coefficients of orders $r=0,\ldots,(3L+1)^2-1$, entries are $(-j\kappa)^{r-i}/(r-i)!$ for $r\ge i$ and zero otherwise. The matrix is invertible by the constant-coefficient equation and independence argument of N406. Factor $\kappa^r$ from rows and $\kappa^{-i}$ from columns. Multiplying each remaining row by $r!$ gives an integer matrix of nonzero determinant with entries $\le\exp(\operatorname{polylog} n)$, so the stated bound follows by cofactors. Here and below a polylog bound means a fixed polynomial bound in $1+\log n$. The extra column factors $\chi_0^j$ and translations by $w_0$ obey the same bound, also for their inverses. The linear coefficient map from $P,Q$ modulo the common constant to $A$ has integer entries of size at most $e^{C L}$ by binomial expansion and full column rank by the rational inverse substitution. A full square minor gives the same recovery estimate. This contradicts $B=1$, proving (2).

Consequently the second comparison of (1), the remainder allowance, and the entire sine bound $O(1+\sqrt{|v|}+\sqrt{|u|})$ in log imply $B\le\exp(C_6 n/\log^2 n)$. After removing the common constant, both full single-valued functions have this log-cost order on the required enlarged annuli. Replace $u$ by $s(v)$ also in the second comparison by Cauchy, losing only a fixed fraction of the exponential saving.

## 2. Continuing around a circle when the pair is far from the origin

On a disk of radius $c_7 n$ about the selected point $v_0$ the comparison with $s(v)$ has size $\le e^{-c_8 n}$ by the continuum argument. Write $R=|v_0|$. For $R\le C_7 n$ use the fixed-scale continuation of N404 to a circle of radius $C_8 n>10C_2(1+|\Delta|)$ in the notation of that proof, with the additional turn. For $R>C_7 n$ take $C_7$ so large that $s$ is the exterior solution with $s/v$ close to one throughout $R/2\le |v|\le 2R$, agreeing with the original solution. Apply three circles centered at $v_0$ from radius $c_7 n$ to $R/8$ with outer radius $R/4$ (shrink $c_7$ if needed). The weight on the small bound is at least $c_9/\log n$ since $R\le C n^{5/4}$. The opposing cost $O(n/\log^2 n)$ is negligible. A chain of a bounded number of proportional disks gives the bound $e^{-c_{10}n/\log n}$ on the full circle $|v|=R$ and on the extra turn there. All enlargements and clearances used are accommodated by fixed $C',c'$ in the statement.

Subtract the two determinations as in N404 to obtain its equation (5) with bound $e^{-c_{11}n/\log n}$ on the chosen circle. If $|\Delta|$ stays bounded, the Noetherian coefficient proof of NHI50-3 §1 gives $|\Delta|\le e^{-c_{12}n/\log n}$ on the sequence. Indeed each fixed Laurent coefficient of the normalized sine difference is bounded by the circle estimate times a fixed power of $n$, and only finitely many at each limit germ are needed. This contradicts the imposed lower bound. If $|\Delta|\to\infty$, N404 §4 applies with the small bound on a circle of radius between $c n$ and $C' n^{5/4}$, always $>10C_2(1+|\Delta|)$. The additional three-circles loss to the scale $1+|\Delta|$ costs at most one more factor $C\log n$ in the exponent. The inner sine log cost there is $O(\sqrt n+\log n)$, negligible compared with $n/\log^2 n$. The single-center turn and the translated identity (7) of N404 therefore again give a vanishing Laurent limit contrary to N402. This exhausts the cases.

The polynomial degree and the ratio $n^{1/4}$ of the two allowed radii are used quantitatively. No finite angular surrogate for the incoming wave has been taken. The sine in the last comparison must be the full physical one.
