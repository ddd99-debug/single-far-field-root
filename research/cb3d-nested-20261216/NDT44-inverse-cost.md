# NDT44-03. A restriction on the actual singular inverse law from the holomorphic wave numerator

Use NDT44-02, with $W$ the running width of $\Re C$ including zero and $b_a,b_c$ the two running negative log disk depths. On the common nonlattice event of a single directed edge with both pole outputs,
\[
                 \liminf_{W\to\infty}\frac{b_a}{W}\le k .            \tag{1}
\]
If the direct pivot $\det(p,B)$ of NDT44-02 is not identically zero, $k/2$ suffices in (1). The liminf here uses all path times tending to lifetime. There is also an integrable bound on an upper estimate for $b_a/e^j$ at first radii $|C|=e^j$ on bounded localizations as in §3. In particular the transition with the extremely slow angular projection of NCY43-21 cannot occur here if the two actual poles would have nonlattice displacement: in that model $b_c\le C+\log\log(2+b_a)$, whereas here $b_c/\log W\to\infty$.

## 1. Sign-specific upper price

By the last argument of NDT44-02 §1 and the equality of log-height ratios, NCY43-18 §3 applies with the final tag chosen as $C$. Thus $b_c/W\to0$ on the nonlattice event. Indeed at a large final depth every preceding depth is large and the two unsigned races use either tag. At the same time $b_c/\log W\to\infty$ by N321. We claim the following refinement of (2) in NDT44-02:
\[
  \log^+ |J|,\quad \log^+ |D|\ \le\ \kappa W+o(W),\qquad
  \kappa=\begin{cases}
     h &\det(p,B)\not\equiv0\ \text{or}\ B\equiv0,\\
     2h &\text{otherwise},
    \end{cases}\qquad h=k/2 .                                      \tag{2}
\]
These are almost-sure eventual upper bounds on the specified common event, not a priori bounds on every ordinary continuation.

In the real width bands $e^j\le W<e^{j+1}$ repeat NDT44-02 §1 with the two separate real budgets $U=\sup\Re C,\ V=\sup(-\Re C)$, including zero. The floors are $o(e^j)$ by the initial subpower and angular compression estimates. After its own low cutoff the $C$ primitive at the moving argument has log upper bound $h U+o(e^j)$ for the positive entry and $h V+o(e^j)$ for the negative. Integer-round the budgets up from the actual maximum, using $O(e^j)$ possible values, stopping at the corresponding real line or the band bound. The stopped derivative and low-memory estimates hold simultaneously by increasing the cutoff coefficient and allowing additive $O(j^2)$ in the log memory bounds, as in NDT44-02 §1. Every estimate is entrywise, since the edge kernels are scalar in the two fields. Thus the fixed anchor, exterior test derivative, memories and true high positions at $A$ have the corresponding bounds too, the last with $h(\pm\Re A)$ on the left. The true sine cost is $o(e^j)$ by the prefix modulus bounds. This gives sign-specific bounds $hU+o(W),hV+o(W)$ for the entries of $p,q,P,B,\widetilde B,L$ in (3) of NDT44-02. They hold also for $Z_c$ since $b_c=o(W)$. Every two-row determinant costs at most $hW+o(W)$. The extra multiplication by one column in the degenerate case costs at most another $hW+o(W)$, proving (2).

## 2. A tag-clock observation

Let $R_j$ be first passage of $|C|=e^j$. Write $g(C)=\log|C|+O(1)$ on the exterior. Use the $g(C)$ reference law from an ordinary chart as in NCY43-14, dominated common events, and a cemetery state on earlier death. At a high tagged start, choose an independent observation uniformly in the next $S^2/j^2$ units of the physical $C$ clock, with $S\asymp e^j$ up to fixed factors. On any preceding stops use only observations before those stops. Under ordinary law from the start, except with probability summably small in $j$,
\[
                  \log|dC/dx|\ \ge (1-\delta)\log(1/t(x))           \tag{3}
\]
at an observation with $\log(1/t(x))\ge j$, for any fixed $\delta>0$. This bound does not assume inverse univalence. In fact the expected disk Brownian clock in a band $e^{-m-1}<t(x)\le e^{-m}$ before circle exit is $O(e^{-2m})$ uniformly over starts. This follows by integrating the disk Green function in angle (the mean Green function is bounded by a constant times the negative log radius), then in radius. The projected ordinary motion may be completed after earlier killing. At failures of (3) on the band the physical high clock is at most $e^{2(1-\delta)(m+1)}$ times the disk clock. Multiply by $j^2/S^2$ and sum over $m\ge j-1$. This gives the assertion. The same estimate up to a bounded factor applies to the tagged law when initial height is $\asymp j$ and the stopped upper height is $O(j)$, by compact change of measure. Critical values on the normalized lift are polar.

On a successful observation with sufficiently large $b_a$ the identity $D=J C'(c)\,da/dC$ and NCY43-14's cone bound on $\psi'(x)$ now give
\[
                  \log |D|\le\kappa W+o(W)-(1-2\delta)b_a .        \tag{4}
\]
The current depth differs from $b_a$ by $O(\log(2+b_a))$, the loss in $\psi'$ is $O(b_a^{3/4})$, and $\log^+|C'(c)|=o(W)$ by the bound in NDT44-02 and $b_c=o(W)$. This is precisely where the $c$-side high graph is used. It is not an estimate at a randomly chosen first real contact with no area averaging.

## 3. Initial negative log under the pole transform

On the event in question,
\[
                  \liminf_j e^{-j}\log^-|D(R_j)|<\infty              \tag{5}
\]
almost surely. To check this, use countably many chart restarts and integer localizations so that $D$ is holomorphic up to all interior stops and $\log^+|D|\le K e^{j+1}$ on $[R_j,R_{j+1}]$ for all $j\ge j_0$. This eventual assertion follows on the event from (2), since $W\le 2 e^{j+1}$. Use a stop at first buffer or chart loss and at the stated upper bound, with the cutoff $K$ increased by one to give strict margins. Take $j_0$ deterministic sufficiently large and impose a finite bound on $\log^-|D(R_{j_0})|$; every regular point encountered avoids a zero a.s. by polarity. Discard trajectories from the estimate after earlier stops.

Put $Y_j=1_{\rm retained}\log^-|D(R_j)|$. Conditional ordinary sampling of the subharmonic $\log|D|$ gives an upper bound $Y_j+K e^{j+1}$ on the expected negative part at the next retained passage, from a retained start. Indeed truncate below first, then pass to the limit by Fatou on successful stops only. Compact exhaustion deals with any earlier loss and the uniform upper log bound applies to all stops. At $R_{j+1}$ the density with respect to ordinary motion from $R_j$ is at most $1+O(1/j)$, since the two heights are $j+1+O(1)$ and $j+O(1)$. Therefore under the tagged reference law
\[
           \mathbb E Y_{j+1}\le (1+O(1/j))(\mathbb E Y_j+K e^{j+1}).
\]
In particular $\sup e^{-j}\mathbb E Y_j<\infty$ by a geometric recursion, proving (5) via Fatou and exhaustion of the localizations. No assertion of a finite negative logarithm at a raw unweighted singular endpoint follows from ordinary Brownian polarity.

The same bound holds at the observation of §2 begun at $R_j$ and stopped also at $R_{j+1}$. The chance of $R_{j+1}$ first is summably small, by the Gaussian maximal bound and the same bounded change of measure. On the common event, failures of (3) occur only finitely often by the preceding estimate and $b_a/\log W\to\infty$. Consequently on further countable restrictions where these tests and (4) hold for all sufficiently late observations, the upper bound on $b_a(R_j)$ from (4) has expectation $O(e^j)$ against the restricted reference probability. This last statement is on the space augmented by the independent observation times; (5) itself uses no such times.

## 4. A longer test

Suppose (1) with $\kappa$ in place of $k$ fails on a positive event, localizing to $b_a\ge(\kappa+\epsilon)W$ eventually with $\epsilon>0$ fixed. Use the reference-law positive-density part and countably many localizations as in NCY43-11. By (5) select arbitrarily late observed starts at $R_j$ with $\log^-|D(R_j)|\le K_0 e^j$ for a fixed $K_0$. The conditional probability from these starts of the localized terminal event tends to one there, by the bounded terminal-indicator martingale. Localize (2) to an arbitrarily small fixed error in units $W$ and the bounds needed in (4) likewise. They apply to all future stops on the selected event. All constants in this selection are fixed before the arbitrarily late indices are used.

Choose a fixed number $M>4$ large compared with $K_0/\epsilon$. Run ordinary motion to first real width $M e^j$ and take the observation of §2 with $S=M e^j$ there. Stop on any earlier chart loss, a violation of $\log^+ |D|\le 2(\kappa+1)M e^j$, a radial test $|C|>C_* M e^j$ or width $>2M e^j$. On retained paths the width at observation is $M e^j+o_{\Pr}(M e^j)$ by the short ordinary time and the real Brownian maximal bound. For the radial loss before the width use the vertical strip from the real bounds $\pm M e^j$, started at $|C|=e^j$. The probability of a distant vertical exit before leaving the strip can be made arbitrarily small by $C_*$, also in the tagged law by its bounded density at that exit. The same holds for the additional short observation. To apply (3) after the width stop one need not assume a deterministic lower tag height there. In ordinary law the estimate is uniform in the starting position. Up to the final radial cutoff the change of density **from $R_j$** is at most $1+O_{M,C_*}(1/j)$. The ordinary failure estimate for the short observation transfers in this way.

On the confident starts the tagged probability of a completed observation with (4) is arbitrarily close to one, choosing $C_*$ large and then $j$ sufficiently late. The observable test can include the resulting inequality $\log|D|\le-(\epsilon/2)M e^j$, taking $\delta$ small in terms of $\epsilon,\kappa$. Here $b_a\ge (\kappa+\epsilon)W$ is used only on the eventual terminal event. The same high probability bound holds from below in ordinary law by the upper density ratio from $R_j$ on these successful stops. At every other stop the positive log bound is $2(\kappa+1)M e^j$ by construction. Hence subharmonic sampling of $\log|D|$ from $R_j$, with lower truncation if needed, forces
\[
                    \log|D(R_j)|\le -(\epsilon/4) M e^j .
\]
This contradicts the selected initial bound. This proves the claim.

The argument uses the paired pressure coefficients to pay for the poles of the reciprocal velocity. It does not show that the entire positive log cost is zero or $o(b_c)$; in fact the natural determinant bound is of order $W$, coming from both true signs. Thus it does not give the general lattice condition of N299(ii).