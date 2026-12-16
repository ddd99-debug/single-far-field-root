# N464. A linear exponential price for the short log in the finite expanding case

Assume N462 with the actual two physical entries. Then there are fixed $c,C>0$ for which
\[
  p(n)=\Pr_0\{\sup f\ge n\}\le C e^{-cn},\quad
  \mathbb E_0 \exp(c\sup f)<\infty,\quad
  \int_M\exp(c |b|^{-1/2})\,d\ell<\infty .                           \tag{1}
\]
Here $M$ in the last integral denotes the ordinary mark set. Decrease $c$ as needed. This is the linear version of NEL55-05..07 using the alternative in N462. In this proof $M_0$ is the fixed depth coefficient called $M$ there.

## 1. Successive tests from any shallow start

For every fixed $K\ge1$ there are $\kappa_K,c_K,C_K>0$ such that
\[
 \sup_{B(Z)\le\kappa_K n}p_{n-1}(Z)
       \le C_K\left(p(n-2)+e^{-c_K n}\right)^{1-2^{-K}}.           \tag{2}
\]
Take fixed fractions
\[
 0<r_1<b_1<\cdots<r_K<b_K<1/2,\quad
 b_i<\delta r_{i+1}\ (i<K),\qquad
          (2+\sigma+M_0/\log\lambda)r_i<\Delta b_i/2 .
\]
In the marginal law from $Z$ use a trial at the first hit $S_i$ of $\delta r_i n$, with the level $r_i n$ as in N462. Require its conclusion through the first hit of $r_i n$, as well as N446 part 1 at the first hits of $r_i n$, $b_i n$ and $n-1$. All requirements on a hit of $n-1$ are about actual positions and continuations from $S_1$ on. The failure price from the pole is $\le C_K e^{-c_* n}$.

As in NEL55-05, from $B(Z)\le\kappa_K n$ first run to the circle $B=2\kappa_K n$. For small $\kappa_K$ the polynomial bound $f\le C(1+B)$ precludes all thresholds on or before this circle. The landing density compared to the uniform one from the pole is $\le C e^{\kappa_K n}$ by the Poisson kernel. Hence failures still cost exponentially little for $\kappa_K<c_*/4$. No launch history before the circle is newly imposed. The density loss applies only to those exceptions.

On the first choice continue the selected prefix by N442 §1 with threshold $u_i\to0$, where $-\log u_i\le c' n$ and $c'>0$ is sufficiently small in comparison with all $ar_i$ and the depth floor of the terminal pressure $n-2$. The whole path including its last list has length at most
\[
   2+\sigma r_i n+M_0 r_i n/\log\lambda<\lfloor\Delta b_i n\rfloor
\]
for large $n$. At $S_i$ all inputs have $t<u_i$ and all last outputs $t\ge u_i$. Declare early failure if a chosen input hits the inner cut by the first hit of $b_i n$, stopping at the first such loss. Its conditional probability at $S_i$ is $\le C u_i$ by the geometric sum N442 (3),(4). If there is no early failure, at that deadline the chosen inputs are low by N446 and have heights $t\le C e^{-c_i n}$ by polynomial pressure. A later loss up to $T=S_{n-1}$ costs exponentially little by the sum of these heights divided by the inner cut. This estimate is applied to current small positions at the deadline. Outside these exceptions N446 at $T$ forces at least one last output to have $f\ge n-2$. The conditional cost at $S_i$ of some such reach before earlier loss is at most $C p(n-2)/u_i$ by N442 (5), marginal completion and Harnack. Although $-\log u_i$ need no longer be sublinear, $e^{-u_i}$ is still at distance $\ge c'' u_i$ from the circle before which pressure $n-2$ is impossible by the choice of $c'$.

On the second choice there is no declared early failure. At the first hit of $r_i n$ at least one of the three originally compact outputs is now low, together with its own prefix. Choose one such current path there. By N446 all its heights are exponentially small. The probability of any subsequent loss up to $T$ is exponentially small by the same height bound. If it survives, N446 at $T$ forces this child to reach $n-2$. The event that **any** of the three earlier specified children does this before loss costs $\le C p(n-2)$ at $S_i$ by compact Harnack. We neither charge the prices after conditioning on survival nor sum over all possible earlier words.

Every early failure needed to reach the next trial has been decided before it. Separating trajectories on a hit of $T$ by the first trial without early failure, or by all early failures, gives
\[
 p_{n-1}(Z)\le C_K\left(e^{-c''_K n}+\prod_i u_i
                  +\sum_i \frac{p(n-2)}{u_i}\prod_{j<i}u_j\right).
\]
Take $v=p(n-2)+e^{-c_K n}$ with $0<c_K<\min(c',c''_K)$ and $u_i=v^{2^{-(K-i+1)}}$. They tend to zero by N442 and meet the required lower bounds. As in NEL55-05 the products give (2).

## 2. Outer test

Fix $0<r<1/8$ with $(2+\sigma+M_0/\log\lambda)r<\Delta/2$. At the first root hit of $\delta rn$ use N462 at scale $rn$. Take $K$ with $2^{-K}<\delta r/2$. On the first choice use the path construction with $u=e^{-\gamma n}$, $0<\gamma<\min(ar/2,\kappa_K/2)$. Its length fits the final tree at $S_n$. The height loss up to $S_n$ costs $O(u)$, and the last outputs at the choice time all have $B\le\kappa_K n$ since $t\ge u$. At least one must reach $n-1$ by N446. On the second choice choose the newly low output at $S_{rn}$, charge subsequent losses by the exponentially small heights, and require a hit of $n-1$ from one of the three earlier compact starts. In both cases the conditional cost for these final reaches from the earlier list at $S_{\delta rn}$ is bounded by (2) times a fixed constant. Thus
\[
     p(n)\le C p(\delta rn)p(n-2)^{\,1-2^{-K}}+C e^{-c_1 n}.         \tag{3}
\]
By the same induction as NEL55-06 this gives exponential decay. Explicitly the sum $\delta rn+(1-2^{-K})(n-2)$ exceeds $(1+\delta r/3)n$ eventually. Fix $H$ with $C e^{-H\delta r/3}<1/2$. Choose $n_0$ so large that $p(\delta r n_0)\le e^{-H}$, $H/n_0<c_1/2$ and $C e^{-c_1 n_0/2}\le1/2$. Then $p(n)\le e^{-H n/n_0}$ first on $[\delta r n_0,n_0]$ by monotonicity and then on successive intervals of length two by (3). This proves the first two assertions of (1).

## 3. Terminal outputs and scope

Apply the NEL55-07 proof with $u=K_0\sqrt R$ and $K_0$ a sufficiently large fixed constant. From the fixed intermediate collar, reaching physical radius $R$ before either line $|\Re(h A)|=u$ costs $\le C e^{-cR/u}$. If the parent has not reached short level $u/3$, at the first line hit with $|A|\le R$ use N454 on the higher short exterior at $u/2$. Its radial length costs $O(1+\sqrt u)$ before the usual exponential cutoff and its terminal part costs at most $e^{-c'u}$ outside an exception $\le C e^{-c''u}$ by N444. Thus the log of the nonplane term is bounded by $u/2+C_0\sqrt R+O(\log u)<3u/4$, on taking $K_0>8C_0$. This contradicts the true growing plane there. Compact Harnack and the first assertion of (1) now give $C e^{-c\sqrt R}$ for the maximal output tail. Transfer by the angular lower bound on the ordinary exits and $|b|^{-1}\le C(1+|\psi(b)|)$ as in NEL55-07 to obtain (1). In particular $(\int_M |b|^{-j}d\ell)^{1/j}\le C j^2$ by maximizing $y^{2j}e^{-cy}$.

The moment coefficient in (1) may be arbitrarily small relative to the actual growth constants. This proof uses the pure estimates of N462 and N454. It does not exclude the finite expanding alternative, control all angles pointwise or treat the other continuation alternatives.
