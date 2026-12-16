# NTL53-04. Actual tilted ascents with contracting earlier coordinates and a genuine short return at their ends

Consider the same first possible loss as in NTL53-03. Use centered angular $u=w_0$, $w=w_{m+1}$, $s=\Im w$. Put $r_n=2^{-n}$, and take the fixed payment function $h$ of N396 and $L_n,S_n,w_n,A_N$ of NCJ50-01, at a typical unpriced initial angle $x$. Here $A_N$ is the sum of relative dilation increments. The notation $w_n$ in that sum is scalar; the individual angular slots below are indexed by $i$.

For each $n$ take the canonical initial point $u=i r_n$ and the genuine N392 trial, stopped at small fixed state and angular buffers, first death, or the input side $|u|=D r_n$ with a sufficiently large fixed constant $D$. One may include any fixed number of later genuine labels ending in a compact true mark. Write $s_n^*$ for its initial $s$, and use the probability $\mathbb P_n^+$ tilted by the stopped $s/s_n^*$. It is a probability since the last log angle is bounded up to the stops. By N396, $s_n^*/S_n\to1$.

For every fixed $K>2$, consider the following events in these **actual** trials.

* First death has input endpoint $t$ with $|t-x|\le r_n$. All slots through $m$ die there, and $w$ survives with
\[
       K s_n^*<h(t)=s_{\mathrm{end}}\le |w_{\mathrm{end}}|
                         \le r_n e^{C D_6(n)} .                    \tag{1}
\]
It is a genuine ordinary opposite at the end of a shortest marked return.
* All preceding angular coordinates remain of modulus $\le C_D r_n$. For every $2\le q\le h(t)/s_n^*$, at every trial time with $s\ge q s_n^*$, each preceding height and displacement from **its own actual eventual angular endpoint** satisfy
\[
       \Im w_i\le C_D r_n/q,\qquad
       |w_i-w_{i,\mathrm{end}}|\le C_D r_n/\sqrt q
                                   \quad(0\le i\le m).             \tag{2}
\]
In particular the ascent crosses every intervening level while the earlier angles stay close to their genuine terminal endpoints.
* All preceding positions and independent memories remain within $r_n e^{C D_2(n)}$ of their original observed terminal data. One can require total preceding physical clock $\le r_n^2 e^{C D_2(n)}$.

There are constants independent of $K$ and a common subsequence of terminal indices $N$ such that, writing $B_{n,K}$ for these events,
\[
              \limsup_{N\to\infty}
          \frac{\sum_{n\le N}\mathbb P_n^+(B_{n,K})}{A_N}
                              \ge c>0 .                             \tag{3}
\]
One can use the same subsequence on which the lower bound holds for every fixed $K$. This is a sum of probabilities of separate tests, not a recurrence claim on a single trajectory. Individual probabilities can be small.

## 1. Starting on the radius and controlling the canonical graph

The initial hit in N392 has height $r_n$ and horizontal offset $O(r_n n^4)$ on the observed terminal path. One can move the start to $ir_n$ with at most a polynomial factor in the exceptional probabilities in N392 and the trial used in NTL53-03. To see this, take the larger input side $r_n n^{12}$ first and fixed small state buffers. Fixed chart/angle failures are forbidden on the canonical strip joining the two starts, by N392 and strict margins, and their future probabilities are harmonic there by the ordinary Markov property. A chain of $O(\log(n+2))$ disks via height $C r_n n^4$ gives the assertion by Harnack. The smaller side in the statement only shortens the trial. For the physical and clock bounds for earlier slots repeat NTL53-03 §1 from the radial start. Their angular heights are comparable to $r_n$ by N394. Initial physical errors use N398, and initial memory errors follow by moving on the same chain from the known hit. In detail each physical earlier coordinate on the chain and its fixed relative enlargement is in a disk of radius $r_n e^{C D_1(n)}$ by N394 and N398. The Cauchy bound on each relative disk gives total physical variation $\le C\log(n+2) r_n e^{C D_1(n)}$. Use the bounded independent memory coefficients. Thus a doubly exponential exception suffices for all these tests.

Write $r=r_n$. Above a bottom $\epsilon=\exp(-\exp(n^b))$ for sufficiently small fixed $b>0$, the entire true graph contains the region $|u|\le 4D r$, with power slack in the bottom and angular width by N392. On that region $s=\Im w$ is positive harmonic. For $|u|\le D r$ and $\Im u\ge\epsilon$ Harnack gives
\[
                             s(u)\le C_D r\,s_n^*/\Im u .          \tag{4}
\]
Indeed apply disk Harnack on the disk of center $u+i a$ and radius $a+\Im u-\epsilon/2$ with $a$ a fixed multiple of $Dr$, first comparing its center to $ir$ by a fixed chain. Use a fixed wider original region for this construction. Thus $s\ge q s_n^*$ implies $\Im u\le C_D r/q$ above the bottom. On that same graph N394 gives $|\partial_u w_i|\le C$ and $\Im w_i\le C\Im u$ for earlier slots, decreasing the cutoff exponent first. After the first bottom hit all those projected angles, including the input, move by at most $r^2$ up to death except for probability $O(\epsilon/r^2)$ by completion. This is still negligible under the tilt since $s$ is bounded and $s_n^*\ge c r$. The same remark applies to all doubly exponential exceptions. Thus it suffices to consider input displacements before the first bottom, including the bottom point. We may restrict $q\le e^{C D_6(n)}$ by (1), so $r^2$ is smaller than $r/q$ for all large $n$.

## 2. Input paths conditioned on their actual exit

Complete the input motion to upper-half-plane exit, temporarily ignoring lifted stops. For each $t$ in $[x-r,x+r]$ use the usual law conditioned on terminal location $t$, equivalently Poisson weighting at ordinary stopping times. Uniformly over these $t$ it stays inside $|u|<D r$ with probability at least $1-C/D$, by optional comparison of the Poisson kernel on the side with its value at $ir$. Write $\tilde t=t-x$.

At the first hit of height $h_0=C_0 r/q$, with $q$ large enough that $h_0<r$, consider the event of ever subsequently having $|u-\tilde t|\ge L r/\sqrt q$ before death. Its conditional probability is $\le C_{C_0}/(L\sqrt q)$ for large fixed $L$ and $q$ above a fixed threshold. Here is a direct verification. Before endpoint conditioning, the first-hit real coordinate on the horizontal line has density bounded by $C/r$ when $h_0\le r/2$. Under the conditioning this is multiplied by $P_{h_0}(\tilde t-\cdot)/P_r(\tilde t)$, where $P_h(v)=h/(\pi(h^2+v^2))$. Thus the chance to be outside radius $b=L r/\sqrt q$ already at the hit is $\le C h_0/b$. From an inside point, the ordinary chance to reach that circle and then exit with terminal density at $\tilde t$ is at most $C/b$ times the probability of reaching it. To integrate over first-hit positions, for points with $|\Re u-\tilde t|\le b/2$ the circle-reaching probability is $\le C h_0/b$ by a half-disk comparison. Integrated against the unconditioned density over length $b$ and divided by $P_r(\tilde t)$ this gives $\le C h_0/b$. For the remaining positions use their conditioned tail bound at radius $b/2$. This proves the estimate. It applies to the entire future after first reaching the small height, not just at that first hit.

Take dyadic $q$ and use $C_0$ at least the constant in (4). The probabilities are summable with sum as small as desired by increasing $L$. Finitely many lower $q$ are covered by the side bound and enlargement of the final constants. Thus a fixed positive fraction of the input exit density at every $t$ satisfies the confinement and horizontal conclusions needed simultaneously for all $q$, including intermediate $q$ by doubling. Before the bottom, the Lipschitz estimates on $w_i$ transfer the displacement between any such point and the bottom point to that slot, since the truncated disk is convex. If $s\ge q s_n^*$ is first seen after the bottom, each earlier slot is already within $O(r^2)$ of its endpoint. This proves (2) on the retained input paths up to the stated negligible exceptions.

## 3. Amount of the tilt accounted for

On a retained genuine death with $h(t)>0$ the weight is exactly $h(t)/s_n^*$, by N396 and shortening-invariant null transfer. The true labels at the preceding slots are the dying prefix of length $m$. A failure of the lifted tests charged in §1 has negligible unweighted probability and can be subtracted at cost $C/s_n^*$ times that probability. The set missed by the upper bound for $|w_{\rm end}|$ in (1) is negligible in the same sense by NTL53-03, with passage from exponential to dyadic scales and adjustment of the constant. The input exit density is at most $C/r$, and $h$ is bounded. Consequently
\[
 \mathbb P_n^+(B_{n,K})\ \ge\
  \frac{c}{r^2 L_n}
       \int_{|t-x|\le r,\ h(t)>2K S_n} h(t)\,dt
                    -e^{-\exp(n^{b_1})}
\]
for some $b_1>0$ and all sufficiently large $n$. Use NCJ50-01 (4) and its common terminal subsequence. This proves (3).

These are controlled **moving** payments. Even uniform angular estimates on the shorter path do not by themselves bound a mark that may approach the omitted continuum as (1) varies. The argument supplies no lower bound on the new ordinary physical pressure pivot independent of the displacement scale.
