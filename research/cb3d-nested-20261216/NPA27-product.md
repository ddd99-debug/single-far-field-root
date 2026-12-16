# NPA27. Product control for all prices on the single-puncture alternative

Use the actual two signed scattered terms, the two radial marks, the normalized paired incidence, and the fixed parameters of N195–201. Fix a closed union of joint curve components as in those notes. This argument is conditional on N201, in particular on its use of the common single-puncture alternative. It does not assume that the two roots start at comparable heights or that the smaller can grow to the initial price with appreciable probability.

Write $m=\min(|a_1|,|a_2|)$ and $M=\max(|a_1|,|a_2|)$ for a pair of distinct marked roots, counted with multiplicity. Set $\lambda=\lambda_*$ of N196. There is an absolute threshold $R_0>R+2$ for the fixed problem, such that
\[
 \boxed{\quad m>R_0 \ \Longrightarrow\
          mM\le C R_0\max(M,\lambda(b)).\quad}                       \tag{1}
\]
Consequently along **every** sequence with $m\to\infty$ we have $mM=O(\lambda(b))$. In particular if $M$ is at least any fixed positive multiple of the price, then every other height is uniformly bounded in modulus. This sharpens the qualitative smaller-height statement in N201.

## A stopped strip estimate

We give the estimate also in a form used with small fixed cutoffs below. Work in $0<|b|<\delta<1/4$. Use a constant floor in the N196 price and, if desired, an inner test radius $r$ smaller than $R$, with $\delta<r/2$. Denote the resulting price by $T$. Fix $r<q$ and stop at $m=q$, $|b|=\delta$, or $M=U$ for any sufficiently large finite $U$. Assume on the paired band before these stops that $m\le T$ and that the open projection of this band has the local Lipschitz constant $D$ for $\log T$, with $D\delta\le D_0$ for some fixed $D_0$. We need only $q\le R_0$, $r\le R$ and a fixed envelope $(K,L)$, with $K$ as in N196. Run Brownian motion in $b$ under the common lift. The band continuation and time changes of N191 apply. In the finite band a limiting zero of $b$ is polar, and a compact limiting pair has the usual local normalization, with the countable exceptional values polar. Start at a regular point, passing to a collision by approximation if necessary.

Write $M_0,T_0$ for the starting values and $S=\max(M_0,T_0,1)$. We claim
\[
              \mathbb E\log^2\left(1+\sup M/S\right)\le C            \tag{2}
\]
uniformly in $U$, the start, $q,r,\delta$ under these assumptions. By NCT23-01 (4) the chance that $T>S v^{1/2}$ before the stops, for $v\ge 2$, is at most $2 v^{-c}$, where $c>0$ depends only on $D_0$. On the stopped band, anchor $G_j$ at the smaller root on its actual determination and integrate $H_j$ to the other one along the two-turn cone. The path is taken down to $q$, around at most two turns, and out, of length $O(M)$. The chosen geometric weight has modulus $\sqrt{|a-b|}$ at a root, uniformly comparable with $\sqrt{|a|}$ since $|b|<r/2$. Both exact plane exponents and the plateau, with $m\le T$, yield
\[
  |\Im a_j|\le C T+C\log(eT) M^{3/4}+C\log(e+M)
\]
for both roots when $M\ge1$. Indeed the smaller root has modulus at most $T$ and both of its plane values have modulus at most $C\sqrt{T}\exp(k(T+\delta)/2)$. The other root of modulus $M$ uses the growing sign there, with the integrated term bounded by $C M\exp(KT+\log(eT)M^{3/4})$. If $M<1$ the imaginary parts are at most $1$.

Stop also on first reaching $M=v S$ or $T=S v^{1/2}$. Until then each planar height stays in the strip
\[
                 |\Im a_j|\le C S v^{7/8}.
\]
Here $\log(eS\sqrt v)(Sv)^{3/4}\le C S v^{7/8}$ uniformly for $S\ge1$, and all constants are independent of the inner radius. Reaching $vS$ for large $v$ requires a displacement $\ge v S/2$ of a height in this strip. As in N191 this costs $C\exp(-c v^{1/8})$ by time change to that height clock, unconditionally. Adding the previous price loss and integrating the tail proves (2). In particular with $S$ fixed the terminal upper-stop probability decays at least as a positive power of $S/U$ for $U/S$ large.

The sum $\log |a_1|+\log|a_2|$ is a bounded harmonic martingale on each stopped band. Its terminal expectation equals $\log(m_0 M_0)$. For (1) choose $R_0$ so large by N201 with $C=1$ that $m\le\lambda$ whenever $m>R_0$ and $|b|<1/4$, and all heights at $|b|\ge\delta$ are less than $R_0$ by R2243. For instance first fix $\delta<1/4$ and enlarge $R_0$ accordingly. Take $q=R_0$, $r=R$, $T=\lambda$. The Lipschitz bound follows from N196 at *every projected point* of the band by the smaller anchor. The outer $b$ stop cannot occur. At the lower stop the sum is $\log R_0+\log M$, whose second term is bounded above by $\log S+\log(1+\sup M/S)$. The upper stop contributes at most $2\log U$ times its probability, tending to zero as $U\to\infty$. Thus (2) proves (1). It is immaterial which labeled root was smaller at any time.

## A uniform form for small cutoffs

Keep the fixed $R_0$ so that $m>R_0$ implies $m\le\lambda$ in the small disk. For each $0<q<1$ use $r=q/2$, the same $K,L$, the N196 price testing both signs and marks on $|t|\ge r$, now clipped from below at $R_0+2$; write $T_q$ for it. Choose $\delta_q<q/4$ sufficiently small as follows. On the projected pair band $m>q$ in this disk we have $m\le T_q$ by the floor or N201. The proof of N196 gives a Lipschitz constant $D_q$ there, because $|V(t,b)|\le C(1+q^{-2})$ and the rest of the argument uses paths in the cone of length on the plateau at most $C T_q$ with $C$ independent of $q$. This bound is valid for every $\delta_q<q/4$, so one can additionally ensure $D_q\delta_q\le 1$. The bounds of (2) are then uniform in $q$.

Let $B_q\ge 1$ bound all heights over $|b|=\delta_q$ by R2243. If $S\ge B_q^2/q$, the sum at the extra outer stop is at most $2\log B_q\le\log(q S)$. The same optional stopping, including this new possibility, gives
\[
 \boxed{\quad |b|<\delta_q,\ M\ge B_q^2/q,\ m>q
          \quad\Longrightarrow\quad m M\le C q\max(M,T_q(b)).\quad}  \tag{3}
\]
The constant $C$ in (3) is independent of $q$. The threshold depends on $q$ and no uniform domain in $b$ was assumed.

Consequently if $b_j\to0$, a height $M_j\to\infty$ is present, and for every fixed $0<q<1$ one has
\[
                     \limsup_j T_q(b_j)/M_j\le C_1                  \tag{4}
\]
with the same $C_1$, then **every distinct neighbor over the same point tends to zero uniformly**. Indeed first apply (3) at $q=1/2$, with the sorted pair if necessary. No neighbor can be larger than $M_j$ for late indices. Now at each fixed $q$ the upper limit of the largest such neighbor is bounded by $C q\max(1,C_1)$. Let $q$ decrease. This is a statement on the actual whole fiber, not just any preselected finite list.

The argument uses the full radius in the test, the weighted mixed equation, the growing sign at the larger root, the exact plane on the smaller one, and the N201 input. A mixed incident field is not granted the common physical step N199 or the anchors used here. The argument does not rule out large pairs with $m M=O(\lambda)$ or control (4) given just the fixed-radius price $\lambda$. 

## The entire fiber pays only a single price

In fact all labels can be charged together. Fix $q=R_0$ as in (1), or any $0<q<1$ as in (3). Use the respective prices $T$, radii $\delta$ and thresholds. Let $n$ be the number of labels above $2q$ at the starting point, including multiplicity. It is finite by compact normalization and R2243. If $n\ge2$, label a largest one by $a_1$ and put $M_0=|a_1|$. On $|b|<\delta$ we have
\[
    \sum_{j=2}^n \log (|a_j|/q)
          \le \log^+(T(b)/M_0)+ C_q+C\log\log(e+n).                \tag{5}
\]
Here $C$ is independent of $q$ in the small-cutoff setting. Also $C_q$ in (5) can be taken uniform in that setting if $M_0$ exceeds a threshold depending on $q$. Hence for instance
\[
 \sum_{j=2}^n\big(\log(|a_j|/(2q))+\tfrac12\log 2\big)
                  \le \log^+(T(b)/M_0)+ C'_q                        \tag{6}
\]
with the same uniformity. This bounds a whole sum of heights and multiplicities even when their number has no initial bound.

To prove (5), freeze each label at its first visit to modulus $q$, and stop all when there is only one unfrozen label left, or at the earlier stops $M=U$ or $|b|=\delta$. Here $M$ is the maximum modulus among the unfrozen labels. Multiple simultaneous lower exits are allowed. Before these stops the two smallest active labels give an anchor at modulus $\le T$, and the uniform price Lipschitz bound holds on the projected set of at least two marked labels above $q$. This projection is open by nonconstant finite local projections including multiplicity, or one may work away from the countable critical values. All active labels satisfy the same strip estimate as above by integration from this one anchor. Thus the tail in (2) is now bounded by
\[
              2v^{-c}+\min(1,C n e^{-c v^{1/8}})
\]
for large $v$. The expectation of $\log(1+\sup M/S)$ is at most $C+C\log\log(e+n)$. Indeed split the integral in $dv/v$ where $c v^{1/8}=2\log(e+C n)$, using the exponential tail beyond that. There is no requirement to keep all labels simultaneously above the lower stop.

Sum the bounded martingales $\log(|a_j|/q)$ stopped by the indicated rules. Up to the upper error tending to zero for fixed $n$ as $U\to\infty$, at most one contribution survives at the last lower stop. At the extra outer stop for $q<1$, the full surviving sum is bounded by a fixed $A_q<\infty$ by local properness on $|b|=\delta_q$, $q\le |a|\le B_q$. For $M_0\ge q e^{A_q}$ this is no more than $\log(S/q)$. For a general start increase the constant by $A_q$. Taking expectations gives the bound $\log(S/q)+C_q+C\log\log(e+n)$ on the initial sum. Since the small-cutoff price is clipped at $R_0+2>1$, $S=\max(M_0,T_0)$. Subtracting the largest term proves (5), and absorbing the double logarithm into $\tfrac12(n-1)\log 2$ proves (6). As in (1), simultaneous lifts from coincident marks interpreted via multiplicity are obtained by sufficiently close regular starts and continuity on finite bands. No global finite degree is used.

## Radial and probabilistic high contacts

Two consequences give concrete uses of the fixed inner cutoffs.

1. In the setting of NMA26-price, for $b=\Phi_n(e^{i\theta})$ and the angular function $A_n$ there, at almost every $\theta$ one has for each fixed $0<q<1$
\[
              T_q(b)\le C n+C_q(1+\log(1+A_n(\theta)))              \tag{7}
\]
with $C$ independent of $q$ and sufficiently large $n$ depending on $q$. In fact, start the radial propagation when $b$ is in a compact punctured annulus with $|b|<q/32$, keeping that upper bound for the remainder by choosing the initial radial cutoff $C_*(q)\ell_n$ as in NMA26-reciprocal. Use the NSH26-exponent ordered integrals on the enlarged two-turn log strip $q/4<|t|<2D$, $D\ge2$. The $V$ bound and path lengths give homogeneous cost $\exp(C_q\sqrt D)$ for any two endpoints. The initial scattered profile costs $\exp(C_q\sqrt D)$, the forcing uses $|G(1,b)|\le e^n+O(1)$, and path length is at most $C_q+\sqrt{A_n}$. Apply the interior derivative estimate. Taking dyadic $D$ gives on both signs and marks
\[
      \log^+|H(t,b)|\le n+C_q(1+\sqrt{|t|}+\log(1+A_n)),
                     \qquad |t|\ge q/2 .
\]
For $T'=C n+C'_q(1+\log(1+A_n))$, $C$ sufficiently large fixed, the plateau $KT'$ dominates this up to $LT'$ when $n$ is sufficiently large depending on $q$. The derivative of $\log(eT')r^{3/4}$ dominates that of $C_q\sqrt r$ beyond. This proves (7). In particular at a fixed threshold $B>0$ the whole label count above $B$ has $L^p(d\omega_n)$ norm $O_{p,B}(1+\log n)$ for each fixed finite $p\ge1$, by taking $2q<B$ in (6), using $M_0\ge B$ when the count is positive and $\mathbb E A_n\le C\ell_n^2$. The largest height itself need not have bounded moments.

2. At the NSH26-visible first contacts with a genuine high label of size $\ge c_0 N$ the same conclusion as (4), up to negligible losses, holds on the *whole* fiber. More precisely for any fixed $\epsilon>0$ and $c_0>0$, outside a further event of probability $O_{\epsilon,c_0}(1/N)$ all other labels there have modulus at most $\epsilon$. This refinement does not require averaging the level within $N\le n\le2N$. It concerns the first $b$ contact, and does not control relative distance to another label at an earlier contact.

Here is the small-radius detail for this last assertion. Fix $0<q<1$, use the two-turn strip enlarged to $q/4<|t|<2D$ with logarithmic angular margin, and use the common $b$ clock stopped at level $n$, radius $1/4$ or time $N$ as in NSH26-exponent and N201. The extra time stop costs $O(1/N)$. On the successful trajectories the terminal $b$ is in $|b|<q/32$ for late indices by R2243. In the region $|b|<q/16$ use the forced propagation of NSH26-all-heights (4) for the **scattered** terms, with the single frame $W(0,b)$ and indicator of this region in the stochastic integral. The fixed frame is defined on the entire small disk by holomorphy of the coefficients there. The anchor $G(1,b)$ on each determination is adapted along the lifted path and has modulus at most $e^n+C$ prior to the level. It can be continued along the whole $b$ path before the stop since $b$ avoids zero. By the same ordered-integral bound as in (7), the expected square of the running supremum of the log-strip area norm of this integral is at most
\[
                      C_q N\, e^{2n+C_q\sqrt D}.
\]
Polynomial factors of $D$ from the area, the forcing operator and margins are absorbed in $C_q\sqrt D$. For the final excursion inside the small disk, the stochastic term in this frame is an increment of that single integral, bounded by twice its maximum. There is no optional sampling at a nonadapted last crossing. Indeed the local frame equation holds simultaneously on each excursion by applying it from rational times in the small disk to the next exit and using continuity. The initial state of this last excursion is on the compact circle $|b|=q/16$ or at the fixed starting point, with cost $\exp(C_q(1+\sqrt D))$ by R2243. Use $D=2^{j+1}$, $j\ge0$, and a slack factor $N(1+j)^2$ on the root mean square estimates. The sum of error probabilities is $O(N^{-2})$. The interior area and derivative bounds, undoing the common frame, now give
\[
      \log^+|H(t,b)|\le n+C_q(1+\log N+\sqrt{|t|}),\qquad |t|\ge q/2.
\]
Both signs and determinations have been included. As in (7), $T_q\le C N$ with $C$ fixed independently of $q$ for $N$ sufficiently large depending on $q$. Apply (3) using one sufficiently small fixed $q$ depending on $\epsilon,c_0$. If a second root exceeded $\epsilon$, the larger of that root and the chosen one is at least $c_0N$ and the smaller exceeds $\epsilon$ for large $N$, contradicting (3).

These estimates still permit the regime $m,M\to\infty$ with $m M\lesssim\lambda$ in noncontact fibers and leave the relative thickness, projection and timing of tiny neighbors undetermined. They provide neither a proof of strict nesting uniqueness nor a legal physical counterexample.
