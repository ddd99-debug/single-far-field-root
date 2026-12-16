# NEL55-01. Adaptive initial pressure tree with full payment on branches that leave and return

Work in the actual one-sheet finite expanding option of N442, N446 and N456. Use their disk clock, $t(X)=-\log|X|$, $B(X)=\log(1/(1-|X|^2))$, $p(l)=p_l(0)$ and the compact cut $t=b_0$ of N446. All choices made in this note are measurable at an **earlier stopping time** $S$, before the first root contact $T=S_n$. Write $G_n$ for the successful hit satisfying N446 part 1 on the entire genuine low tree through generation $D=\lfloor\Delta n\rfloor$. The discarded hit probability is $\le Ce^{-cn}$, without conditioning on $S$. Use $l=n-1$, so every low at that hit has $f\ge l$.

## 1. A static choice with time-dependent validity

At $S$ take an active word, all inputs followed in their current actual charts up to the full inner cut $t=b_0$, and let $Z$ be an output in the list over the last input $U$. The word may be chosen adaptively using the entire observed tree at $S$. Let $H_Z$ be the event consisting of $G_n$, persistence of all the inputs through $U$ until $T$ and $Z$ low at $T$ on the continued list. We always cap generations at $D$. Individual occurrences are counted with their ancestry, including shared positions when necessary. Define
\[
                     q(Z)=\mathbb P(H_Z\mid\mathcal F_S).
\]
Thus positions in the next generation have the additional persistence requirement on $Z$ itself. The following two estimates are valid simultaneously:
\[
\begin{split}
 q(Z)&\le p_l(Z),\\
 q(Z)&\le C\,p(l)t(Z)+
          \frac{1}{|I|-1}\sum_{i\in I}q(Z_i)
       \qquad(0<t(Z)<b_0,\ \# I\ge2).                    \tag{1}
\end{split}
\]
In the second estimate use any subset $I$ of the $d$ active outputs $Z_i$ of $Z$ at $S$, if the next generation is available. Use the value at $S$ in all spatial right sides.

For the first inequality, complete the marginal $Z$ in its disk clock at earlier ancestor loss. On $H_Z$ it reaches the desired short threshold. For the second inequality first suppose that $Z$ reaches the compact cut before the root contact or at it, while the preceding inputs still persist. This costs at most $t(Z)/b_0$ by the positive height martingale. In order to be low at $T$, the same $Z$ must reach $l$ **after** that cut. Its own marginal is still available while $U$ persists: $Z$ remains an output over $U$ even if no longer an input for the next step. Compact Harnack at the cut and ordinary marginal completion cost $\le C p(l)$ conditionally there. This pays the first term in (1), with an absolute constant independent of generation. No previous attainment of $l$ by $Z$ excuses this fresh cost.

On the remaining part of $H_Z$, the position $Z$ itself persists as input through $T$. All preceding inputs are in the collar and hence physically low, and N446 part 1 applies through this actual path. At least $|I|-1$ elements of the continued designated list are low at $T$, even if a different label from the one predicted earlier turns high. The corresponding $H_{Z_i}$ occur. This proves the second term. We have **not** charged $Cp(l)$ to a discarded element that goes high. At a compact initial $t(Z)\ge b_0$, simply use $q(Z)\le Cp(l)$. Properness gives the continuation of each ordered list in the active charts up to the designated cuts. As in N442 and N446, the respective projected critical and crossing sets are polar. Coincident cuts have the same upper estimates. Because the tests are on a finite tree known at $S$, ordinary completion and conditional bounds apply separately before selection of a successful path. No upper estimate given $G_n$ is used.

## 2. Weighted leaf bound

Unroll the tree starting at an output with $t(Z)>0$. At each interior node with $t<b_0$ choose an arbitrary subset $I$ of size at least two and give every selected child its parent weight divided by $|I|-1$. Terminate when $t\ge b_0$. Give the root of this auxiliary tree weight one. Let $L(Z)$ denote the sum of leaf weights, minimized over these finite static choices. This is a measurable numerical function of the available lists. For a subtree at an internal node its outgoing weight is at least $d/(d-1)$ times its incoming weight. Consequently the sum of its internal node weights over the entire tree is at most $(d-1)(L(Z)-1)$ by telescoping. Iterating (1) yields
\[
               q(Z)\le C' p(l)L(Z).                                \tag{2}
\]
The finite height of this tree is guaranteed by expansion when the generation budget is sufficient. In particular
\[
 L(Z)\le \Big(\frac d{d-1}\Big)^{\lceil\log_+(b_0/t(Z))/\log\lambda\rceil}
       \le C\max(1,t(Z)^{-\alpha}),\qquad
             \alpha=\frac{\log(d/(d-1))}{\log\lambda}.                \tag{3}
\]
Take the whole $d$-list at each step to obtain this bound. A large jump in $t$ saves the corresponding levels. In (2) we may use the optimized leaf mass, even if the maximizing losses in the terminal tree are heavily correlated. Another always available bound, when $t\ge u\gg e^{-c_0 n}$ for $c_0$ sufficiently small, is $q(Z)\le Cp(l)/u$ from (1) and the varying compact Harnack estimate of N452. No artificial boundedness assumption on the conditional pressure hitting law is required.

## 3. Application after the early observation

Choose $0<r<1$ such that $4r/\log\lambda<\Delta$, and any fixed sufficiently small $\rho_0>0$. Apply N456 at $rn$. Except at unconditional cost $C\exp(-c n/\log^{124}n)$ on the event of hitting $n$, there is the stated earlier stopping observation $S$, with the root already at least $(1-\rho_0)rn$, and a selected vertex $V$ with $c_1rn\le B(V)\le4rn$ on a prefix of length $o(n)$. Use N442 to continue from $V$ through arbitrarily selected inputs at heights $t<u$ until all $d$ final outputs have $t\ge u$, for a deterministic $u\downarrow0$ with $-\log u=o(n)$. The inputs through that final parent include the original prefix. Their conditional loss probability is at most $Cu$ by expansion and the height martingale as in N442 (4).

If none of them is lost before $T$, at least $d-1$ final outputs are low. Each such output is now tested by the tree of §2. The total generation required for either the preparation or any extra continuation down to $b_0$ is bounded by $o(n)+2+4rn/\log\lambda<D$ for large $n$, by applying expansion along the **whole** word from $V$ before any loss. All lists refer to $S$ here. Thus, with $\alpha_*=\min(1,\alpha)$,
\[
 p(n)\le C p((1-\rho_0)rn)
            \{u+p(n-1)u^{-\alpha_*}\}
                    +C e^{-c n/\log^{124}n}.                      \tag{4}
\]
The factor with $u^{-\alpha_*}$ follows by the better of the two tests on each final output. All probabilities on the right are ordinary marginals. This conditioning is performed only at $S$, and does not divide the error in N446 by a small success probability.

Put $\gamma=1/(1+\alpha_*)$. For every $\sigma<1$ positive use $u=p(n-1)^\gamma+e^{-n^\sigma}$. It tends to zero, has the required sublinear logarithm and gives
\[
       p(n)\le C p((1-\rho_0)rn)\,p(n-1)^\gamma
                         +C_\sigma e^{-c_\sigma n^\sigma}.         \tag{5}
\]
This strictly improves the square root when $\lambda>d/(d-1)$. More generally the same proof works with any smaller exponent in (3) if a uniform leaf bound of that order is proved on the actual lists used, with a fixed multiplicative constant. Neither such a bound nor the strict numerical condition on $\lambda$ is a premise of the original N problem.

For $0<a<1$ such that $((1-\rho_0)r)^a+\gamma>1$, (5) implies $p(n)\le C_a e^{-c_a n^a}$. Indeed take $\sigma>a$ and bound $(1-1/n)^a\gamma+((1-\rho_0)r)^a$ below by $1+\nu$ eventually. Choose $H$ large to absorb the constant of the first term with $e^{-\nu H}$, then choose $n_0$ large for the second term and for $p((1-\rho_0)rn_0)\le e^{-H}$. The same induction as N452 now works on successive unit intervals with bound $e^{-H(n/n_0)^a}$. N452 §2 gives the ordinary inverse-survivor moment with exponent $a/(1+a)$ upon using this bound.

The initialization and low transfer use the prescribed single plane through N446, N456. No assumption that the output remains high after an earlier contact or remains low after an earlier low is used. In particular the ordinary motion at a failed input is only charged again if that very output returns low under still persistent ancestors. A mixed belt changes the pure high estimates entering N446 and N456, so this recursion is not an independent obstruction for mixed incidence.