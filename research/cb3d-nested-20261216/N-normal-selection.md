# N173. Selection of an actual normal window without an initial growth condition

This is a research proof in the **single axial puncture** alternative. The issue is that an unconstrained maximum of the first height might have an arbitrarily expensive scattered profile. We select a different sequence. Use the full reduced union $D$ of joint curves under consideration, with no bound on the number of other sheets, as in N169. Assume an unbounded first height in this alternative, as required in the unresolved case of R2243 and N119. We may include the other physical components when forming the union. The argument below uses NCT23-01 and NCT23-02, N169 and N171, with the actual unit plane in both continued entries throughout. It does not put a new growth restriction on the physical source.

Choose the parameters of NCT23-01 with $R>4$, $L>e^{12}+R$, $K>k L$, $\alpha=3/4$, and use its continuous scale $\lambda(b)$. The letters $a,b$ are complex heights as in N169. Call a point available if $|a|\ge\lambda(b)$ and $0<|b|\le 1/4$. By NCT23-01 there are available heights tending to infinity. The uniform implication $|a|\to\infty\Rightarrow b\to0$ comes from the actual cover and the two prescribed planes in R2243.

We will prove existence of $s\to\infty$, $b_*\to0$, $w>0$ (varying with the sequence) and $|\gamma|=1$ such that, on every fixed $u$-disk,
\[
 b(u)=b_*\exp(-wu),\qquad b(u)\to0,\qquad
   |a|\le (1+o(1))s e^{\Re u}\quad\text{for all points over }b(u),       \tag{1}
\]
with some height $s(\gamma+o(1))$ at $u=0$ and $\lambda(b_*)=O(s)$. In particular on each fixed disk the whole high divisor has degree one as in N171. The little-oh in the upper bound is uniform. The width $w$ need not initially be the reciprocal of a known derivative.

## 1. An inverse function and stops

For large real $t$ define
\[
 v(t)=\min\{\log |1/b|:\ (a,b)\in D\text{ available},\ |a|\ge e^t\}.
\]
This is finite and nondecreasing, tending to infinity. The minimum is attained by the locally uniform upper height bound over a compact punctured $b$ annulus and properness of the joint set on compact coordinate ranges. There is no assertion of continuity. Use logarithmic coordinates $z$ with $b=e^{-z}$, taking $z$ modulo $2\pi i$ when comparing positions. Standard Brownian motion in the $z$ plane produces ordinary planar Brownian motion in $b$ up to conformal change of clock.

Fix a mesh $0<d<1/8$, $t_i=i d$, $v_i=v(t_i)$ and $p_i=v_{i+1}-v_i$. Discard any fixed finite initial segment as needed. If $p_i>0$, every minimizer at $v_i$ has
\[
                     e^{t_i}\le |a_i|<e^{t_i+d}.
\]
Select any such minimizer and write $z_i$ for its base point. Call the index exceptional if $p_i>0$ and some such minimizer has $\lambda(b_i)\ge e^{t_i-4}$; use one of those in this case. At a nonexceptional positive step the height is exactly $e^{t_i}$, since otherwise the strict availability and openness of the nonconstant $b$ projection give a smaller real part.

Here are common stopping conventions. Start at a chosen point on the local normalization. Brownian motion may start on the normalization itself even at a ramification point. Its nonconstant projection after conformal time change is standard Brownian motion, including from the initial branch value, by the two-dimensional martingale characterization. Alternatively one can take regular starts arbitrarily close, on using a slightly larger upper cut and taking limits. Before crossing the line $\Re z=v_{i+1}$ and on any fixed compact range of $\Re z$ in the allowed half-plane, follow the height until $|a|=R+3$ or $|a|=e^{t_i+2}$. There is no other loss before a finite projected stop under these bounds. The bounded time-changed height has a limit, and compact normalization continues the lift almost surely by the regular inverse charts since critical projection values are polar. This gives the same Brownian motion in $z$ up to each stop. It can be continued independently after an early stop when testing base events. The probability of the lower stop before or at any such stop is $O(1/t_i)$ by the bounded stopped harmonic logarithm of $|a|$. For instance it is at most
\[
                           \frac{2}{t_i+2-\log(R+3)} .                \tag{2}
\]

Put
\[
     F_i(b)=\max(\log\lambda(b),t_i-5).
\]
On the open set where at least one joint height satisfies $R<|a|< e^{t_i+2}+1$ this is locally Lipschitz with the **same** constant for all $i$. In the nonconstant range the displayed height lies below $L\lambda$, with room at the threshold, so this follows from NCT23-01 §1. In particular along the projected motion until either height cut, the expected maximum oscillation of $F_i$ on a portion contained in a $b$-disk of radius $r$ is at most $C r$, by integration of the Green estimate of NCT23-01 §2. We can stop at any earlier time. No lift is fixed for the definition of the open set. On oscillation less than $1/4$ the upper height cut is impossible before the right line, since a first such height would be available and at least $e^{t_i+d}$. On bounded projected stops used below we may treat equality at the right line as exit.

## 2. A bound on the width of a single step

For clarity we give the estimate also for nonexceptional positive steps. Fix a sufficiently large constant $v_*> \log 4$, to be chosen independently of the indices. From $z_i$ run to the vertical boundaries $v_*,v_i+p_i$, with the height stops above. For the unrestricted base path the left-hit probability is
\[
                   P_i=\frac{p_i}{p_i+v_i-v_*}.
\]
If the height follows there without stopping, its final log size is bounded above by a fixed $C_*$ by R2243, uniformly on $|b|=e^{-v_*}$. The log-size estimate (2), with this fixed bound in place of $\log(R+3)$, also bounds the combined probability of reaching that left line on the lift or losing it at the lower cut by $O(1/t_i)$. A premature upper stop needs oscillation at least $1/4$ of $F_i$.

We estimate this oscillation relative to $P_i$. Split the path at successive first hits of $\Re z=v_i-n$ for positive integers $n$ until reaching the left line, using a shorter last interval if needed. On the portion starting at $v_i-n$, $n\ge1$, before the next such hit, the projected $b$ stays in the disk of radius $e^{-v_i+n+1}$. Its expected contribution to the oscillation is bounded by
\[
                     C e^{-v_i+n+1}\frac{p_i}{p_i+n}
\]
by the restart estimate and the unrestricted probability of reaching that line. The sum is at most $C e^{-v_*}P_i$, with an absolute constant for all large $v_i-v_*$. Indeed, for $n\ge(v_i-v_*)/2$ use twice $P_i$, and in the other half use $(v_i-v_*)P_i/n$ and the exponential decay. The first portion has expected oscillation at most
\[
                         C e^{-v_i}\min(1,\sqrt{p_i}) .               \tag{3}
\]
For $p_i<1$ first restrict to the $z$-disk of radius $\sqrt{p_i}$ about $z_i$, costing $C e^{-v_i}\sqrt{p_i}$ in the $b$ estimate. The chance of reaching this disk boundary before the right line is $O(\sqrt{p_i})$, by the half-disk harmonic measure bound. For example for $p_i<1/16$ stop in the half-disk of radius $\sqrt{p_i}/2$ centered at the perpendicular foot on the line. The circular-side probability is $O(p_i/\sqrt{p_i})$ by odd harmonic reflection of the bounded harmonic measure across the diameter and the interior gradient bound. After the restart use the entire $b$-disk of radius $e^{-v_i+1}$. This proves (3), with the trivial bound for larger $p_i$.

For $p_i\ge e^{-v_i}$ the quantity (3) is $o(P_i)$ uniformly. Taking $v_*$ large enough to absorb the other terms and applying the log estimate shows $P_i=O(1/t_i)$. Thus
\[
                      p_i\le C v_i/t_i+ e^{-v_i}.                     \tag{4}
\]
Only the resulting bound at widths above the exponentially small cutoff is used below. It rules out a single uncontrolled step absorbing the whole previously traversed distance.

## 3. The exceptional widths have negligible total length

We show that
\[
                        \sum_{i<N,\ i\ {\rm exceptional}}p_i
                                          =o(v_N)                    \tag{5}
\]
for each fixed mesh. In this section the packing is on the cylinder of logarithmic coordinates with its Euclidean quotient distance. For each exceptional index define
\[
       r_i=\epsilon\min\{t_i p_i,\ \sqrt{p_i e^{v_i/2}}\},                    \tag{6}
\]
with a sufficiently small absolute $\epsilon>0$. Then $p_i/r_i\to0$, and $r_i\le v_i/100$ by (4) for large indices, reducing $\epsilon$ as necessary. If $p_i<e^{-v_i}$ use the second term of (6).

On the vertical line $v_i-\ell$, where $r_i\le\ell\le 4r_i$, consider the first unrestricted projected hit before the right line. On the subinterval $|\Im(z-z_i)|\le 4 r_i$ in an unwrapped chart its density with respect to imaginary coordinate is bounded below by $c\,p_i/r_i^2$. Indeed in a strip of width $W=\ell+p_i$ the density at signed offset $y$ on the left edge is
\[
           \frac{\sin(\pi p_i/W)}
              {2W(\cosh(\pi y/W)+\cos(\pi p_i/W))} .                 \tag{7}
\]
This follows by exponentiating to a half-plane and using its Poisson kernel. The lower bound holds also on the whole interval when it wraps around the cylinder, since we use the unwrapped path.

Except on a set of unrestricted hit probability at most
\[
  \frac{C}{t_i}+
  \begin{cases}
        C e^{-v_i+4r_i},&r_i\ge1,\\
        C_M e^{-v_i}r_i+C p_i/(M r_i),& r_i<1,
  \end{cases}                                                        \tag{8}
\]
the price $\log\lambda$ there differs from that at the chosen center by at most $1/4$. Here $M$ is a sufficiently large fixed constant. In fact the projected disk bound for $F_i$ applies until exit of the strip or a height stop. For $r_i<1$ first stop also on leaving the $z$-disk of radius $M r_i$ about the start. Its image in $b$ is in a disk of radius $C_M e^{-v_i}r_i$. The probability of that extra stop is bounded by the half-disk estimate of (3). Use (2) for the lower cut and the price change required for the upper cut. Since the original price is at least $t_i-4$, clipping never affects a comparison with oscillation at most $1/4$.

The bound (8) can be made less than $\epsilon' p_i/r_i$ for arbitrarily small fixed $\epsilon'$ by taking $M$ large, then $\epsilon$ small and then the indices large. Indeed $r_i/(t_i p_i)\le\epsilon$, and $r_i^2/p_i\le\epsilon^2 e^{v_i/2}$, which works also for $r_i\ge1$ because $4r_i\le v_i/25$. By (7) this gives agreement within $1/4$ except on a set of length at most $\eta r_i$ on the unwrapped interval, with $\eta$ as small as required.

In particular the set $E_i$ of points on the cylinder with
\[
      v_i-4r_i\le\Re z\le v_i-r_i,\qquad
        t_i-5\le\log\lambda(e^{-z})\le t_i+1
\]
has area at least $c r_i\min(1,r_i)$. Indeed at each real part the length estimate just proved gives this angular lower bound after dividing by at most $1+8r_i/(2\pi)$ for the repetitions. The sets $E_i$ have bounded overlap depending only on $d$, *without* separating the scales of their radii, because the price is a single function of the projected point. This use of the full physical profiles is important.

Consequently
\[
 \sum_{i<N,\ {\rm exceptional}} r_i\min(1,r_i)\le C_d v_N,\qquad
 \sum_{i\ {\rm exceptional}} e^{-v_i/2}r_i^2<\infty .                  \tag{9}
\]
For the second inequality use the same area bound with weight $C(1+\Re z)e^{-\Re z/2}$, which is integrable on the part of the cylinder in question and absorbs the extra factor for $r_i>1$ since $\Re z\ge0.96v_i$. By (6),
\[
                     p_i\le \epsilon^{-1}r_i/t_i
                                     +\epsilon^{-2}r_i^2 e^{-v_i/2}.
\]
The sum of the first term for $r_i\le1$ is $O_d(\sqrt{v_N})$ by Cauchy–Schwarz and $\sum 1/t_i^2<\infty$. For $r_i>1$ it is $o(v_N)$ by (9) and $t_i\to\infty$. This proves (5).

## 4. Local concavity outside the exceptional set

For every nonexceptional $i$ with $p_i>0$ we have $p_{i-1}>0$. Indeed the height at the center is $e^{t_i}$ with strict room in the availability condition. A slight decrease of the real part preserves a root available above $e^{t_i-d}$. On this set of indices,
\[
                         p_i\le (1+o(1))p_{i-1}                       \tag{10}
\]
as $i\to\infty$ for fixed $d$.

To verify (10), run to the two lines $v_{i-1},v_{i+1}$ from the selected point. Stop on reaching either height $e^{t_i-2d},e^{t_i+2d}$, or when $\log\lambda$ reaches $t_i-2$. Before the stops the projected $b$ lies in the disk of radius $e^{-v_{i-1}}$ and $F_i$ has the Green oscillation estimate. Since the initial clipped price is at most $t_i-4$, the price stop has probability $o(1)$. Before this stop every height in the indicated band is available. Hence there is no upper height stop before exit at the right line, where the size is at most $e^{t_i+d}$ by approach from the left and continuity. At a left exit the size is at most $e^{t_i-d}$. For this last assertion, if it were strictly larger, strict availability and openness in the projection would contradict minimality of $v_{i-1}$. On a lower height stop the contribution to the terminal log size is no larger than at either line. The chance for unrestricted exit to the right is $p_{i-1}/(p_{i-1}+p_i)$. Thus the bounded logarithm martingale gives
\[
               0\le -d+2d\,\frac{p_{i-1}}{p_{i-1}+p_i}+o(d),
\]
which proves (10).

Since $\sum_{i<N}p_i$ differs by a fixed constant from $v_N\to\infty$, (5),(10) give
\[
                  \sum_{i<N}|p_i-p_{i-1}|=o(v_N).                    \tag{11}
\]
First sum the positive increments and then use nonnegativity for the negative ones. In particular for each fixed integer $m$ and each $\eta>0$ there are arbitrarily late nonexceptional positive indices $i$ with $|p_{i+j}/p_i-1|<\eta$ for every $|j|\le m$. To see this, a failure at $i$ requires at least $\eta p_i$ total variation within $m+1$ indices. Sum over $i$ staying that far from the endpoints. The last fixed number of indices have negligible total width by (11), which also gives $\max_{i<N} p_i=o(v_N)$ up to any fixed initial part. The total cost of failures is negligible by bounded overlap in the sum. This proves the selection.

Take meshes $d\to0$, $m d\to\infty$ and tolerances tending to zero with $m d\eta\to0$, selecting the indices successively far out for each mesh. Write
\[
              t=t_i,\quad s_0=e^t,\quad z_0=z_i,\quad w=p_i/d .
\]
We ensure $t\to\infty$ and $v_{i-m}\to\infty$. At the center there is a root with $|a_0|=s_0$ and $\lambda(e^{-z_0})\le s_0 e^{-4}$. On every fixed disk of $u$ in $z=z_0+wu$, we have $e^{-z}\to0$ uniformly and
\[
    |a|\le (1+o(1))s_0 e^{\Re u}\qquad\text{for all available roots}. \tag{12}
\]
In fact $v_{i+j}=v_i+w(jd+o(1))$ uniformly throughout the selected mesh window. For any fixed compact range of $\Re u$ take the next mesh line strictly to its right, allowing the vanishing interpolation error in real coordinate. The definition of $v_{i+j}$ gives the upper bound, with no differentiability of $v$ required.

## 5. Filling the half-plane with a deterministic bound

We show that (12) holds for **all** roots on each compact subset of $\{\Re u>-1\}$. In fact on such a compact, for all sufficiently late indices,
\[
                            \lambda(e^{-z})\le s_0 e^{\Re u}/2 .     \tag{13}
\]
This is a stronger use of the oscillation bound than reaching the endpoint of a single path.

Suppose the contrary, with $u_*$ in a fixed compact set, $x_*=\Re u_*>-1$. Put $q=\max(0,x_*)+1/2$. Run Brownian motion from $u=0$ to the first exit from a fixed large disk or the line $\Re u=q$. The disk is chosen with fixed room about the straight segments from 0 to the compact set. Lift the near-maximal root from $z_0$. Stop additionally at $|a|=R+3$, at $|a|=2 s_0 e^q$, or when $\lambda$ reaches $s_0 e^{x_*}/2$. The initial price is strictly below $s_0 e^{x_*}/4$. The upper height stop cannot occur first, by (12), as that height would be available. The lower stop costs $O(1/\log s_0)$ by the bounded logarithm argument with fixed $q$ range. On the indicated projected domain the function
\[
                  \max\{\log\lambda,\log(s_0 e^{x_*}/4)\}
\]
is locally Lipschitz with uniform constant on the open set having some height between $R$ and $2s_0 e^q+1$, because $8e^{q-x_*}<L$ with strict room. Its oscillation along the lift tends to zero in probability by NCT23-01, as the entire projected domain lies in a $b$ disk of vanishing radius. This applies in the $u$ clock by conformal time change, even if the exponential wraps. Hence the unrestricted path has probability tending to zero to reach the price threshold.

On the other hand if (13) fails at $u_*$, the open superlevel $\{\lambda>s_0 e^{x_*}/2\}$ containing that point has a connected portion reaching a fixed distance from the point in this domain. Indeed for fixed $T$ the test $\lambda>T$ is the union of the tests $\log|H_\sigma(t',b)|>w_T(|t'|)$ of NCT23-01 over **fixed** $t'$ and marks. A violated test extends on the $u$-disk by the analytic determination of that mark, as the disk is simply connected, $b$ nonzero and small. Its log modulus is subharmonic. A small component with closure in the domain is impossible by the maximum principle. Thus a Brownian path from 0 hits the price superlevel with probability bounded below, by the same small tube and winding argument as N169 §4. Choose the tube along the segment and the loop with a fixed smaller margin than the $1/2$ in $q$. The lower bound is uniform by compactness. This contradiction proves (13), hence (12) for all roots on these compacts.

## 6. Recenter before comparing the two signs

For each fixed positive integer $j$, projected Brownian motion from zero in the region $\Re u>-1/2$, $|u|<2j+5$ has positive probability to enter $|u-j|<1/j$ before exit (use $j\ge2$). Along the lift from the maximizing start $a/(a_0 e^u)$ tends to 1 uniformly in probability up to the exit by (12),(13) and the bounded-martingale argument of N169 §1. Use compact containment of the closure in the preceding half-plane. Thus there exists a hit $u_j$ with a height of modulus $(1+o(1))s_0 e^{\Re u_j}$ for each fixed $j$. Choose $j\to\infty$ sufficiently slowly, keeping (12),(13) on these growing compact sets and the relative error at the hit tending to zero. No uniform probability of reaching the remote disk is required. In the new coordinate $u-u_j$ use
\[
                 s=s_0 e^{\Re u_j},\qquad b_*=\exp(-z_0-w u_j).
\]
This gives (1) on all fixed disks with $\lambda(b_*)\le s/2$.

N169 and N171 use normality only through (1), a near-maximal start, $b\to0$ uniformly on fixed disks, and the initial cost hypothesis. In particular $b'\to0$ on compact sets by Cauchy; no lower bound on $w$ is required. For the estimates in N169 the projected coordinate is a nonconstant local conformal parameter even if $w$ is large or small. The relaxed cost condition of NCT23-02 follows from NCT23-01 (2). When using the derivative clock estimate of N169 §2 one takes $\delta_s$ to be twice the supremum of $|b|$ on the stopped disk instead of $2|b_*|$, still tending to zero. Therefore the whole conclusion of N171 holds. In particular $w$ cannot tend to infinity along a subsequence, since $b(u+2\pi i/w)=b(u)$ and the single high height would be periodic with that period. The convergence of the graph divided by $s$ to a nonzero exponential on compact subsets along a subsequence rules out periods tending to zero by its nonvanishing derivative. Every positive finite limit of $w$ has $1/w$ an integer by the same periodicity.

This selects a window from the actual one-puncture problem even if all unconstrained height maxima have uncontrolled cost. It does not identify the selected windows of different components. A single graph, with all other simultaneous roots subpower there, still has to be reconciled with or excluded by the two real walls. Nothing here classifies arbitrary many-sheet profile surfaces or the two-puncture alternative.
