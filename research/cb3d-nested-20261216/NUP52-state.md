# NUP52-04. A logarithmic exit bound for analytic states driven in small physical area

Let $D=(D^1,\ldots,D^m)$ be a fixed finite list of complex continuous local martingales, stopped simultaneously, with each coordinate planar Brownian motion in its own scalar clock. Time may be measured by the sum of the clocks. There is no independence requirement. Before stopping, each coordinate stays in an open planar domain of area at most $E$. The domains are fixed at the start of the trial. Consider, up to this stop,
\[
                       dZ=\sum V_j(Z)\, dD^j,                       \tag{1}
\]
with Itô convention, bounded analytic fields and uniformly bounded first three derivatives on a convex buffered state ball in a complex Hilbert space. Include the first buffer exit in the stop. The main applications have all the complex bilinear brackets zero, and the analytic equations on normalization charts give (1) with no correction. For every fixed $\eta>0$ and all sufficiently small $E>0$,
\[
 \mathbb P\{\sup_t\|Z_t-Z_0\|>\eta\}
          \le C_\eta\exp\{-c_\eta/(E\log(1/E))\}.                   \tag{2}
\]
Constants may depend on $m$ and the common field bounds. Only the given solutions up to the common stop are asserted to satisfy (2). No solution on arbitrary chosen controls is required.

## 1. A planar estimate with quadratic displacement exponent

Write $T$ for the total elapsed sum clock. The free heat kernel at time $C E$ gives conditional probability at most $1/2$ for remaining in a fixed area-$E$ domain throughout this much of one scalar clock, with $C$ absolute. Iteration for each coordinate and summation give
\[
                        \mathbb P\{T>t\}\le C e^{-ct/E}.            \tag{3}
\]
From any stopping time, conditionally until the joint stop, the probability that $D$ moves by at least $R$ from its current value is at most
\[
                                   C e^{-cR^2/E}.                  \tag{4}
\]
It suffices to prove this for one planar coordinate by the union bound and adjustment of $R$. In these arguments a projected Brownian motion may be completed after its last relevant clock time. The bounds apply conditionally after each stopping time by time changing the shifted local martingale, and do not require independence from the other coordinates.

For the scalar estimate assume $R^2/E$ large. Center at the initial projected value. Cut the radial interval $[0,R]$ into $N=\lfloor c_0 R^2/E\rfloor$ successive annuli of width $w=R/N$. In at least half the annuli the domain has area at most $2E/N\le2c_0w^2$. After the first hit of the middle circle of such an annulus it is necessary to move $w/2$ before exit in order to cross the annulus. The probability of moving this far by time $\delta w^2$ is at most $1/4$ for small fixed $\delta$. The probability of being still in the domain and the annulus at that time is at most $2c_0/(2\pi\delta)$ by the free kernel. Choose $c_0$ small enough that their sum is at most $1/2$. Multiply the conditional bounds at the successive good middle circles, using the first $w/2$ motion before reaching the next middle circle. This proves (4) even for multiply connected or disconnected open sets.

## 2. Simultaneous counts of large increments

Use the sum clock and complete the stopped processes constantly. Define the complex bilinear second integral
\[
     \mathbb D_{st}^{ij}=\int_s^t(D_v^i-D_s^i)\,dD_v^j.
\]
Use Euclidean norms. For any continuous path, the count at size $R$ is the number of completed increments of size $R$ obtained by starting at zero time and restarting whenever the displacement since the latest restart first reaches $R$. Use $N_R$ for $D$ and $J_R$ for the same count with displacement replaced by $|D_{st}|+|\mathbb D_{st}|^{1/2}$ from a restart at $s$. Here $D_{st}=D_t-D_s$. Counts are finite on finite clock intervals by continuity, also for the second integral by its formula in terms of a continuous one-parameter stochastic integral.

Fix $2<p<3$. Let $A=a/\log(1/E)$ for a small fixed $a>0$ to be chosen, and let $\delta$ be dyadic with $K\sqrt E\le\delta<2K\sqrt E$ for a sufficiently large fixed $K$. Apart from a set of probability at most $C\exp(-c A/E)$, one has simultaneously
\[
 \begin{split}
 T&\le A,\\
 N_R&\le A/R^2                 &&(\delta\le R\le1,\ R\text{ dyadic}),\\
 J_R&\le C A/R^2               &&(R\le C_0\delta,\ R\text{ dyadic}).
 \end{split}                                                       \tag{5}
\]
Here $C_0$ is any prescribed fixed constant, enlarged below. The first inequality follows from (3). For $R\ge\delta$, absorb the prefactor in (4) by choice of $K$ and iterate it at the successive restart times. The probability of more than $A/R^2$ complete increments is at most $\exp(-c A/E)$, valid also when $A/R^2<1$. Summation over the $O(\log(1/E))$ levels only changes constants in the exponent.

For the last inequality in (5), from any restart the conditional chance that the next increment completes in clock time $bR^2$ or less is at most $1/16$ for $b$ sufficiently small. Use the martingale maximal bound for $D$ up to displacement $R/2$, then for its second integral up to that same stop, where the integrand has norm at most $R/2$. These give bounds $C b$ for exceeding $R/2$ and $R^2/4$, respectively. If more than $2A/(bR^2)$ increments complete by clock $A$, at least half of that initial list must be this fast. A union bound over the selected fast indices using conditional probabilities gives $C\exp(-c A/R^2)$. Summing over the indicated dyadic $R$ gives the asserted exceptional bound.

One more count will be used. Let $\tau(v)$ be the latest restart time of $D$ at scale $\delta$ before $v$ and define the matrix martingale
\[
                M_t=\int_0^t (D_v-D_{\tau(v)})\otimes dD_v .
\]
Use the predictable version of the integrand. Its norm is bounded by $\delta$. The count $P$ for displacement $\delta^2$ of $M$ is at most $C A/\delta^2$ except for the same order of exceptional probability: use the last fast-increment argument with time $b\delta^2$ and the bounded integrand. None of the assertions on a fast increment needs conditioning on the future event $T\le A$.

## 3. Controlling the full second integral

Outside these exceptions, the rough variation satisfies
\[
 \Omega=\sup_\Pi\sum_{[s,t]\in\Pi}
          \big(|D_{st}|^p+|\mathbb D_{st}|^{p/2}\big)
               \le C_p\big(A+a^{p/2}\big).                         \tag{6}
\]
Here the supremum runs over finite partitions of the stopped interval. To verify it, call a partition interval large if it contains a completed $\delta$ restart of $D$ or a completed $\delta^2$ restart of $M$, endpoints included. There are at most $C A/\delta^2$ such intervals. On every other interval $|D_{st}|\le2\delta$ and
\[
          \mathbb D_{st}= M_t-M_s+(D_{\tau(s)}-D_s)\otimes D_{st}
\]
so the rough displacement is at most $C_0\delta$ for a fixed constant. Any interval with rough displacement at least $R$ contains a completed restart counted by $J_{R/10}$. Indeed if both points are in the same restart interval with displacement from the initial point below $R/10$, Chen's identity bounds the intervening displacement by less than $R$. A smaller dyadic threshold in $[R/32,R/10]$ works as well. A restart can be charged at most twice by intervals in a partition. Thus dyadic summation with (5) bounds the contribution from all nonlarge intervals by $C_p A\sum_{R\le C_0\delta}R^{p-2}$. On large intervals the first increments $\le4\delta$ cost at most $C A\delta^{p-2}$. For larger ones use the same charging to $N_R$ at a dyadic size between one quarter and one half of the lower size in each bin (or use $N_\delta$ for the initial bin). Since $N_1=0$ for small $E$, no displacement exceeds 2. This bounds the full first contribution by $C_p A$.

For each large interval $[s,t]$ define $S_R(s,t)$ by taking the left sums
\[
       \sum_{[v,w]}(D_v-D_s)\otimes(D_w-D_v)
\]
on the global $R$ restart partition of $D$ restricted to $[s,t]$, including both $s,t$. Then
\[
             |\mathbb D_{st}-S_\delta(s,t)|
                         \le |M_t-M_s|+2\delta^2 .                 \tag{7}
\]
The only correction to the small-integrand martingale comes from replacing the last restart before $s$ by $s$ on the initial piece. Summed over the large intervals the right side is $O(A)$, because the $M$ increments are bounded by $\delta^2$ times 2 plus the number of internal $M$ restarts times $\delta^2$, interval by interval.

Compare $S_R$ and $S_{2R}$ by their common refinement. Inserting a vertex in an old interval changes the left sum by a tensor product of the two resulting increments. Every increment between two points in that old interval has norm at most $4R$. Thus the total cost, summed over the large intervals, is at most $C R^2(N_R+N_{2R})$, counting only inserted **interior** vertices. This works without nested restart partitions and incurs no new endpoint charge at each scale. As $S_1=0$, telescoping (7) gives
\[
              \sum_{\mathrm{large}}|\mathbb D_{st}|
                 \le C A(1+\log(1/\delta))\le C a .
\]
Taking the $p/2$ power of this bound dominates the sum of the powers. This proves (6). In particular the logarithm in (2) pays for the second-order terms at the large dyadic scales.

## 4. Uniform state estimate

For clarity we give the pathwise step. Define $\omega(s,t)$ as $t-s$ plus the variation supremum in (6) restricted to $[s,t]$. This is superadditive over adjacent intervals, continuous and vanishes on the diagonal. In fact on compact clock intervals the first and second increments are Hölder of orders $\alpha'$ and $2\alpha'$ for $1/p<\alpha'<1/2$, with a path constant, by the dyadic moment argument in NBS46-5 §2. Thus the variation of a short interval tends to zero. For continuity under moving an endpoint one may trim the partition at that endpoint, with at most one crossing increment, whose change is uniformly small by joint continuity. Write
\[
     R_{st}=Z_t-Z_s-V(Z_s)D_{st}-B(Z_s)\mathbb D_{st},
                      \qquad B_{ij}=(DV_j)V_i .
\]
On each compact chart subinterval $|R_{st}|\le H_Z|t-s|^{3\alpha'}$ with a random constant by the same argument there. That argument uses bounded bracket density in the sum clock, stochastic Taylor expansion to second order in (1), dyadic maximal moments and the identity
\[
 R_{st}-R_{su}-R_{ut}
  =(V(Z_u)-V(Z_s)-DV(Z_s)V(Z_s)D_{su})D_{ut}
               +(B(Z_u)-B(Z_s))\mathbb D_{ut}.
\]
These estimates are valid up to the stop on the fixed buffered ball by stopping all the drivers. The bounds are applicable also on compact subintervals before a potential terminal loss.

We claim $|R_{st}|\le K_1\omega(s,t)^{3/p}$ whenever $\omega(s,t)\le c_1$, for fixed constants. Start with arbitrarily small controls using $3\alpha'>3/p$ and $\omega\ge t-s$. Split a larger interval at $u$ with $\omega(s,u)=\omega(s,t)/2$, so also $\omega(u,t)\le\omega(s,t)/2$. The claimed estimate on the two pieces and $K_1 c_1^{1/p}\le1$ imply the first and first-error bounds $C\omega^{1/p}$ and $C\omega^{2/p}$. Taylor's inequality in the state ball and the identity above then extend the claimed estimate to the union with constant $2^{1-3/p}K_1+C'$. Choose $K_1$ large and $c_1$ small, giving the claim by doubling the range of controls. In particular the change in state is bounded by $C\omega(0,T)^{1/p}$ when the latter control is small. This also holds up to the end by limits. Choose $a>0$ so small that (5)–(6) imply the desired $\eta$ bound. The exceptional events above now prove (2).

This estimate depends on each of the **actual** projected coordinates being confined in small area. A first-moment clock bound alone would not give (4), and an estimate for independent first-order coordinate displacements would not control the signed second-order interactions.
