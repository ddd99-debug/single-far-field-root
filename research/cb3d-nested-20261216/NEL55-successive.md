# NEL55-05. Successive failed tests give an almost full pressure price from every shallow start

Work in the actual one-sheet finite expanding alternative of N442, N446 and N456. The only inputs here are N442 §1 on a single short word, N446 part 1 on a full tree at a first contact, N456 on a stopping observation, and the ordinary marginal rules already used in those results. Neither NEL55-02..04 nor a numerical lower bound stronger than $\lambda>1$ is required.

Let
\[
        L(n)=n/\log^{124} n,\qquad
        p_l(Z)=\Pr_Z\{\text{the full marginal reaches }f\ge l\},
        \qquad p(l)=p_l(0).
\]
For every **fixed** integer $K\ge1$ there exist $\kappa_K,c_K,C_K>0$ such that for all sufficiently large real $n$,
\[
 \boxed{\displaystyle
       \sup_{B(Z)\le\kappa_K L(n)}p_{n-1}(Z)
            \le C_K\big(p(n-2)+e^{-c_K L(n)}\big)^{1-2^{-K}} .}     \tag{1}
\]
All constants can depend on the physical configuration. The positions tested include any output already far from the collar. The supremum does not assume bounded logarithmic pressure on the whole trajectory, only on the indicated starting disk by NLS45-09.

## 1. Fixed test levels and a common exceptional event

Choose fixed fractions
\[
         0<r_1<b_1<r_2<b_2<\dots<r_K<b_K<1/2
\]
so that for every $i$
\[
     \frac{4r_i}{\log\lambda}<\frac{\Delta b_i}{2},
            \qquad b_i<r_{i+1}/2\quad (i<K\text{ in the second inequality}).
                                                                  \tag{2}
\]
Here $\Delta$ is from N446. These are possible by choosing successively smaller levels backwards, since $K$ is fixed. The earliest levels can be very small multiples of $n$. They are still **linear** in $n$. At the first hit of $n-1$, denoted by $T$, require the good conclusion of N446 part 1. At each earlier first root hit $T_i$ of $b_i n$ require the same conclusion in units $b_i n$. At every first hit of $r_i n$ require the existence of the N456 observation at or before the hit, with root $f\ge r_i n/2$, prefix length $o(n)$ bounded by the prescribed deterministic cut there, $B(V)\le 4r_i n$ at its selected low vertex, and $B\ge a_i n$ for some fixed $a_i>0$ on the entire prefix. One can use a higher lower root threshold from N456 if desired.

From the pole the probability of any failure on a trajectory reaching $T$ is at most
\[
                   C_K e^{-c_* L(n)}                               \tag{3}
\]
by the stated results at these finitely many fixed scales. For this use only their **instantaneous conclusions or existence statements**, not further conditions on paths used to prove them. At a contact, the low tree and the values of the short test on it are functions of the current ordered position lists, taken as unordered with multiplicities when necessary. At the earlier N456 observation the closed vertex and prefix tests likewise depend only on the then active tree and root, and on the allowed interval up to the first hit. In particular their truth does not require a history before the root first reaches $r_1 n/2$. The bounded maximum over the two short determinations is intrinsic in the disk coordinate. The use of launch estimates in the proofs of N446 and N456 establishes (3); it does not enter the definition of the retained event.

Here is how to use (3) for other starts **without multiplying the price in (1) by a Harnack factor**. Put $B_* =2\kappa_K L(n)$ and start applying the tests only after the full marginal first reaches the circle $B=B_*$. Throughout the inner disk $B\le B_*$ the short log is at most $C(1+B_*)=o(n)$ by NLS45-09 and compact boundedness. Thus no root pressure test or qualifying observation in the preceding paragraph has been missed. From the pole the landing distribution on the circle is uniform. From any $Z$ with $B(Z)\le\kappa_K L(n)$ the landing density relative to uniform is bounded by $C e^{\kappa_K L(n)}$, by the Poisson formula on that circle. Indeed its radius is $\sqrt{1-e^{-2\kappa_K L(n)}}$, and the gap to $|Z|$ is at least a constant times $e^{-\kappa_K L(n)}$. The strong Markov property now transfers the probability of the future failure event on a hit of $T$, with cost at most $C_K e^{-(c_*-\kappa_K)L(n)}$. Take $\kappa_K<c_*/4$. Only this exceptional probability is transferred by the density. All fresh conditional costs below are calculated **directly** in the law from $Z$.

## 2. The path test whose failure is decided before the next test

Let $S_i$ be the first N456-type observation in its prescribed window from root level $r_i n/2$ up to and including the first hit of $r_i n$. If absent, abandon this chain of tests. These are stopping observations by N450 and N456. Alternatively apply the closed vertex and prefix tests to the instantaneous finite lists, localizing in compact time intervals before disk exit and to active slots strictly inside the collar, as guaranteed by the required depth bounds. Along a successful trajectory outside the exception,
\[
                       S_i<T_i<S_{i+1}<T\quad (i<K),
                              \qquad S_K<T_K<T.                     \tag{4}
\]
These inequalities use continuity at the root pressure levels, with strict gaps in (2).

Take arbitrary deterministic $u_i\downarrow0$ with $-\log u_i=o(n)$. At $S_i$ choose the indicated prefix to $V$ and then the single path of N442 §1 from $V$ using $u_i$. Its inputs are the prefix together with the added path through its last parent. Keep all $d$ outputs on the last list. The selected path at this test is a fresh choice, not a requirement to use an earlier path. In particular $t(V)<u_i$ for large $n$. By (2) and expansion, the whole chosen length including its last outputs is at most
\[
            o(n)+2+\frac{4r_i n}{\log\lambda}
                      <\lfloor\Delta b_i n\rfloor .                \tag{5}
\]
All the inputs have initial $t<u_i$. Let $D_i$ be the event that some chosen input reaches the inner cut $t=b_0$ before or at $T_i$, where the actual lift is followed only up to that first loss. Use the event of that loss within the trial, excluding earlier termination without a loss. The conditional cost at $S_i$ is at most $C u_i$ by N442 (4), including the earlier prefix by the same geometric sum. On any trajectory reaching the next ordinary test, $D_i$ has been decided before that test. There is no assertion about a child after it is lost.

Suppose $D_i$ has not occurred and $T_i$ is reached. All selected inputs are still in the collar at $T_i$ by properness and expansion, hence physically of modulus below one. On the N446 good event at $T_i$, these are genuine lows through this whole path at that instant by (5): start at the low root and use the fact that **every** bounded output of a low parent at the contact is a low child in the half-collar. Thus the initial short values at $T_i$ of all selected inputs are $b_i n+O(e^{-c n})$. In particular their heights are $\le C e^{-c_i n}$ by polynomial pressure. From $T_i$ the probability that one of them subsequently reaches the inner cut before $T$ is at most $C_K n e^{-c_i n}$ by the ordinary height martingale and the length bound. This last estimate is applied at $T_i$ to the *current* positions with the stated small heights, without conditioning on a later success or even on the future good event. Sum over the fixed $K$ tests. This is an additional exponentially small exception.

Consequently, on the event of reaching $T$ outside the exceptions, a test not failing by its own $T_i$ keeps all selected inputs through $T$. At $T$ the good tree forces at least one member of its actual last list to be low with $f\ge n-2$, since $d\ge2$ and (5) also puts this list within the final generation budget. The event that any of the $d$ last outputs reaches $n-2$ before earlier loss has conditional probability at most
\[
                         C\,p(n-2)/u_i                             \tag{6}
\]
at $S_i$ by N442 (5) and N452 §1. The varying compact Harnack bound is valid since $-\log u_i=o(n)$, while the short threshold set lies at disk depths $B\ge c n$. Each output can be completed independently for an upper bound on its marginal hit. We do not condition (6) on the later survival.

## 3. Bookkeeping and exponents

Each successful trajectory outside the exceptions either incurs every early loss $D_i$, or has a first index $i$ not incurring it. By (4), all the previous early failures are known at $S_i$. Apply (6) there, costing $Cp(n-2)/u_i$ times the probability of the previous failures, with those probabilities estimated at their own earlier stops. The all-loss cost is bounded by the product of the $Cu_j$ in just the same way. In these bounds tests not reached are not counted, and imposing later requirements can only decrease the upper estimates. We obtain directly under the starting law from $Z$
\[
 p_{n-1}(Z)\le C_K\left(
           e^{-c' L(n)}+\prod_{j=1}^K u_j+
             \sum_{i=1}^K\frac{p(n-2)}{u_i}\prod_{j<i}u_j\right).   \tag{7}
\]
This is not an independence assumption. Choosing each next $S_i$ after the preceding loss deadline, and using the small-height control at that deadline, are both necessary.

Put $v=p(n-2)+e^{-c_K L(n)}$ with $0<c_K<c'$, and
\[
                        u_i=v^{\,2^{-(K-i+1)}} .
\]
They tend to zero and all have sublinear negative logarithm. The sum of the exponents of the $u_j$ is $1-2^{-K}$. In the $i$th summand the exponent is bounded below by
$1-2^{-(K-i+1)}+\sum_{j<i}2^{-(K-j+1)}=1-2^{-K}$.
This proves (1).

The factor near one is obtained only in the test from a shallow starting disk. Applying (7) directly to the original root while charging the very first observation by an arbitrarily tiny first-hit probability need not give the desired exponent by itself. The useful separation is to apply this estimate on a *final list of a different initial test*. That permits a fixed scale in the outside first-hit factor.