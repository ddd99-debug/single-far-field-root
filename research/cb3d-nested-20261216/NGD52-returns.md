# NGD52-4. Many returns in one thin pressure layer are much rarer than for one scalar projection

Use N434, NHI50, N414, N418 and NEE51-3 in the divergent setting of a power $0<p\le1$. Here is a further actual constraint: one may test many alternating visits of the high scalar $z=\Re((k/2)A)$ to the **same** levels $\pm s$, not only successively larger records. The scale $s$ is any fixed positive fraction of the overall threshold $n$, with $2s<n$. Fix the finite word selections first. All proportions may be fixed before the exceptional losses, including any finite number of dyadic scales. We prove a conditional bound of the form
\[
             2^M(C/M)^{\lfloor M/2\rfloor}+o(1)                    \tag{1}
\]
for $M$ such alternations in a layer $|z|\le(1+\eta)s$, starting from either $\pm s$ on the selected genuine high leaf. Here $\eta>0$ is suitably small but fixed independently of $M$, and $C$ is fixed before $M$. As in N434 we impose the indicated true history, depth and contact tests; paths violating them are stopped or excluded. The upper bound is for continuations **satisfying** these tests, not a lower bound on their probability. The removed portions of the original normalized family can be made arbitrarily small for any finite list of scales and fixed $M$. This is the sense in which (1) is used with Brownian sampling in NGD52-5.

## 1. A high parent with both an input-depth cap and a downstream tag

In NHI50-2 take sufficiently many marks on the original word so there are three successively ordered marked parents whose pairwise low positions lie in one fixed cell of diameter less than one fourth the spacing of the displacement lattice. Use the pigeonhole argument of NHI50-5 and separation of all ancestors at the final contact. At the finitely many earlier comparable contacts the same nonlattice separations hold up to arbitrarily small exponential exponents by persistence and low motion bounds. Denote the middle parent by $a$, the last by $c$, the high leaf of $a$ by $A$. For the word from $a$ to $c$ of length $m$, take the whole list of high-bearing descendants at that depth over $a$ as in N434, denoted $(c_i,C_i)$, $1\le i\le l$ with $l\le d^m$. This uses the finitely many ordered choices made at the earlier contacts. In the disk coordinate $X$ of $a$ put $B=\log(1/(1-|X|^2))$. N418 on the first-to-middle pair at root threshold $3s/2$ gives $B\le 2s$ at the start of its short final band (take width fraction less than $1/10$). Thus throughout earlier history in the same launch $B\le 3s$ off an exponential loss by the depth gambler bound. This use of the first pair is important: N418 for the second pair by itself would not bound this input depth. The latter $3s$ cap works throughout the retained layer visits below, which must precede that band start because its attained $|z|$ is greater than $(1+\eta)s$.

At first scalar reach $|z|=s$ on a retained path we use the established same marks from a smaller root pressure contact and their continuation. More precisely use an initial root level smaller than $s/3$ or use full launch histories as in NHI50-1. By the upper estimates there, prior to $S_{s/2}$ each high line is below $0.7s$. The part of the real trajectory up to $S_{(1+2\eta)s}$ obeys the short history ceiling $(1+3\eta)s$ on every relevant slot. That latter root contact has $|z|=(1+2\eta)s+O(\log n)$, so all proposed layer alternations up to the first exit of $|z|\le(1+\eta)s$ must precede it. Low lists and high identities are fixed through the given overall threshold. Use the N434 buffers $\epsilon_0 s<|A|,|C_i|<K_0 s$ with arbitrarily small normalized losses. For fixed finitely many scales and fixed words these follow from the same modulus cutoff and annular returns as N410, beginning at the earliest proportional level. The upper and lower modulus constants may depend on the chosen finite scale range. This dependence will not enter the fixed $C,\eta$ in (1): only the polynomial factors, compactness constants and exponential errors may depend on them.

## 2. Lock throughout either outer band

There are fixed $\gamma>0$ and $\eta>0$ sufficiently small so the following holds throughout the retained part after $S_{s/2}$ in the specified histories:
\[
 \begin{split}
 (1-2\eta)s\le \sigma z\le (1+\eta)s\quad\Longrightarrow\quad
  &\operatorname{dist}(H_i^\sigma,\{i\pi j:(-1)^j=(-1)^m\})
                                            \le e^{-\gamma s},\\
 H_i^\sigma={}&\sigma k(A+a-C_i-c_i)+\log(A-a)-\log(C_i-c_i).
 \end{split}                                                       \tag{2}
\]
Use the actual continued logs. In particular each continuous excursion in the indicated band holds to a single element for each $i$.

Here are details, since these are **not** assumed to be first root hits. At $S_{s/2}$ all low slots are at that pressure up to an exponentially small error, and the remaining physical displacements and square roots of clocks are $\le e^{-c_0s}$ for a fixed $c_0>0$, by NHI50-5 §1 and the depth floor from NLS45-09. Their low ancestor separations may be required $\ge e^{-\lambda_0 s}$ for any fixed small exponent, subsequently retained with a factor loss. On the whole segment up to $S_{(1+2\eta)s}$ their short ceilings have already been given. The coefficients of nonzero order up to any fixed Laurent cutoff in NGD52-2 (2) therefore stay $\le e^{(1-\gamma_1)s}$ for fixed $\gamma_1>0$, off exponential failures: use their initial $e^{(.5+o(1))s}$ bound, their differential at price $\le e^{(1+3\eta+o(1))s}$ and the stopped square estimates with the clock just given. Take $\eta\ll c_0$ and use both entries. Apply N414 with a fixed small remainder allowance and the coefficient replacement in NGD52-2 §1, fixing $\lambda_0$ sufficiently small afterwards. This gives, with a fixed exponential saving from $e^s$, the same constant coefficient on all exterior tests up to $K_0s$, and the sum of the two corresponding coefficients with the edge phases on low edges. The losses $K_0^l s^l$ for each fixed Laurent degree cost $o(s)$ in log. The assertions apply by first violation at a stop, as in NGD52-2. In particular the true values at high leaves force these constant coefficients along all the low paths to agree up to the true phases and additive errors $O(e^{(1-\gamma_2)s})$. Indeed on a low edge the physical prescribed value is bounded. On the high edge at $a$ the unit plane in the signed entry of (2) has magnitude at least $e^{(1-2\eta)s-O(1)}$ whereas the sine term costs $e^{o(s)}$. The same comparisons force the corresponding high values at $c_i$. Take $\eta$ smaller than $\gamma_2/8$. Squaring and using the exchanged weight signs gives (2). This argument works for both signs with the **absolute** ceiling on both, even when their exact pressures have already made higher records inside this layer.

## 3. Recharging the other derivative on the departing band

Consider a stopping time at $\sigma z=s$ with either orientation $\sigma$. On the proposed continuation up to first hitting $-\sigma s$, still before absolute exit from $(1+\eta)s$, first follow through the mandatory fall to $\sigma z=(1-\eta)s$. This entire initial piece is within (2). Call the observed $B$ at the starting time $B_0$. Use the analytic forms
\[
 L_i=\frac{C_i-c_i}{A-a},\qquad
             J_p^\varsigma\,dX=\sum_{i=1}^l L_i^p\,dH_i^\varsigma,
                                     \quad 1\le p\le l .
\]
As in N434 §2 these are genuine traces, holomorphic through branch collisions. In place of $D_i^p$ we have bounded analytic powers of $L_i$, with bounded reciprocals under the buffers. Thus on the controlled charts
\[
 U^\varsigma=\log\max(1,\max_p|J_p^\varsigma|)
                            \le B+C_1\log s+O(1).                  \tag{3}
\]
In detail the same small disk of radius $s^{-q}(1-|X|)$ in N434 §2 preserves the local partition and strict high buffers with constant-factor slack. The area energy estimate on those scaled disks gives the same polynomial derivative norm, and the traced form is holomorphic by the normalized local power series. The list is used without omitting any sheets. This local bound can also use the smaller clusters of NEE51-5 §1. The trace has no logarithm branch term.

On the departing segment the exact identity
\[
            dH_i^{-\sigma}=-dH_i^\sigma-2\,d\log L_i
\]
implies, outside a conditional exponentially small error event, uniformly there,
\[
       \int J_p^{-\sigma}\,dX=
              -\frac2p \sum_i [L_i^p-L_i^p({\rm start})]
                           +O(e^{-\gamma s/2}).                    \tag{4}
\]
Indeed integrate by parts on the remaining terms $L_i^p\,dH_i^\sigma$ using (2) and stop on a relaxed first lock violation. Each $L_i^p$ is a bounded analytic martingale on the stopped lift and has bounded expected bracket, so the maximal inequality suffices. This is a conditional upper estimate on paths satisfying the lock, using only currently observed initial values.

For the selected nonlattice pair at least one $L_i$ must vary by $\ge e^{-\epsilon_1s}$ on this departure, with $\epsilon_1$ arbitrarily small and fixed, when the nonlattice and low-motion tolerances have been fixed in order. Otherwise, for this pair use
\[
         H_i^\sigma=\sigma k[(1-L_i)(A-a)+2(a-c_i)]-\log L_i .
\]
The change in $A-a$ has modulus $\gtrsim\eta s$, and the low coordinates move exponentially little. If $L_i$ stays within $e^{-\epsilon_1s}$ of its initial value its log variation is $O(e^{-\epsilon_1s})$ by the lower modulus. Apply (2) at both ends to conclude $|1-L_i({\rm start})|\le e^{-\epsilon_1s/2}$, then obtain the lattice proximity of $a-c_i$ at an exponential rate by substitution, forbidden for the selected pair. This uses no inference from a real gap excursion elsewhere on the trajectory.

Consequently for some $p$ the right side of (4) has maximum modulus at least $e^{-\epsilon_2 s}$ with $\epsilon_2$ arbitrarily small by first taking $\epsilon_1$ smaller. Indeed if all the power sums stay within $\delta'$ of their initial values, the monic polynomial coefficients vary by $O(\delta')$ by Newton's identities. Each root is then within $O((\delta')^{1/l})$ of some initial value. Continuity within the clusters of these disks gives the same order of motion with a constant depending on $l$. This handles coincident roots as well.

As a result the event of this departure and the mandatory bounds but **without** reaching
\[
                           U^{-\sigma}\ge B_0-\epsilon_3s           \tag{5}
\]
on it has conditional probability $o(1)$ for each fixed small $\epsilon_3>0$. By N434 §3 the remaining disk clock is $\le e^{-2B_0+\epsilon_3s/2}$ off an exponentially small conditional event. Stop at that cap and (5), apply the maximal inequality to the traced integrals in (4) and take $\epsilon_2<\epsilon_3/4$. The conditional estimates can use the indicated observed parameters and are uniform before later path selection. The constants in $o(1)$ may depend on all fixed cutoffs.

## 4. The receiving band and the budget

For an incoming crossing to $-\sigma s$ we need a final continuous piece within its lock band with change of $z$ of magnitude $\eta s$, **after** the departure in §3. Use successive trials from $-\sigma z=(1-\eta)s$ to either $s$ or $(1-2\eta)s$ in that signed coordinate. The desired approach is the successful trial. Each new trial after the first requires the preceding trial to reach the lower line first, of conditional probability at most $1/2$ by ordinary real Brownian completion, with earlier killing allowed. Thus the conditional expected count is at most two, and the following estimates apply to every trial without selecting the last one in advance.

If $B$ stays below $B_*$ during the stroke, scalar displacement on this successful trial requires disk clock $\ge e^{-2B_*-\epsilon_3s}$ off exponentially small conditional probability. Use the derivative bound $|dA/dX|\le C s^{q+1}e^{B_*}$ from the same local disks as (3), and stop at the proposed smaller clock before the crossing for the maximal inequality. On the trial all the integrals of $J_p^{-\sigma}$ against $dX$ stay below $e^{-\gamma s/2}$ off exponentially small probabilities, by the lock in the **receiving** sign and the integration by parts used in (4). The corresponding brackets are each $\le e^{-\gamma s/2}$ off another negligible loss by the Brownian time change bound of N434 §4. Hence there is a time on this approach with
\[
                           U^{-\sigma}\le B_*-\gamma' s             \tag{6}
\]
for fixed $\gamma'>0$, taking $\epsilon_3\ll\gamma$ and $\gamma'<\gamma/8$ smaller than the fixed depth floor. Otherwise the sum of the squared coefficients integrated in disk time contradicts those bracket bounds. The positive depth floor here is the one from $S_{s/2}$ and the ordinary retreat bound. If a proposed cap is itself smaller than this floor, those retained paths are absent.

At each stroke, from $\sigma z=s$ to the first $-\sigma s$, let $B_*$ be the fixed **predictable at its start** cap $B_0+\delta s$ for a chosen $\delta>0$. Stop on its violation as well as on all previous relaxed buffer losses. By (3),(5),(6) and the subharmonic sampling of N434 §5, the conditional probability of such a retained stroke under this cap is at most
\[
                 (\delta+\epsilon_3)/\gamma' +o(1).                 \tag{7}
\]
One first waits for the observed (5) during departure and then samples against the constant upper bound $B_*+C_1\log s+O(1)$ for the **same** $U^{-\sigma}$ until (6) or earlier cutoff. This uses the same finite list of branches throughout that stroke. The constants $\gamma',\eta$ come from the uniform entry and depth bounds, not from $M,\epsilon_0,K_0$. All lower bounds for earlier nonlattice choices can be required with sufficiently small fixed separation exponent before each finite test.

Now take $M$ consecutive strokes starting at the alternating levels $\pm s$ while remaining below $(1+\eta)s$ in absolute value. On retained paths $B\le3s$. At these finitely many stopped levels we can require that no previous depth maximum afterward loses more than $s/M$ in depth, off a vanishing loss. This is the disk gambler estimate at finitely many grid levels or with conditioning at actual first rises. In particular the sum of the rises of the within-stroke maxima above their respective starting values is at most $4s$ by telescoping. At least half of these strokes satisfy the cap in (7) with $\delta=9/M$. For any fixed choice of such strokes multiply their uniform conditional estimates by the tower property; at the others use just 1. Take $\epsilon_3<1/M$, then sum over at most $2^M$ choices. This proves (1) for large fixed $M$, with any further losses in the original normalized events taken arbitrarily small. No statement about the conditional probability of **all** of the geometrical preparatory tests is needed; these are imposed as necessary conditions on the retained successes. The bound on the probability of the capped stroke itself is conditional on its starting filtration by the stopped constructions. The maximum-retreat cost can likewise be charged by ordinary projection or omitted by imposing the actual stroke cap pattern in the success test.

This is separate from the drop of the last primitive in N432. In particular no product of an upper bound for that event with an upper bound from N434 has been used. The renewed peak in (5) occurs **after each fixed-level arrival**, using the exact logarithmic weight and the nonlattice pair. Without the coefficient-one common plane relation there is no premise for the locks in (2).
