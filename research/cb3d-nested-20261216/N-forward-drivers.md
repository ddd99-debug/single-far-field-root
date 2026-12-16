# N349. Uniform small-scale control over the input of an arbitrary finite active path with two marks

Work in the one-sheet finite expanding alternative of N285, with $L$ in the material interior. On almost every ordinary terminal path in the disk there exists a finite actually lifted forward path
\[
 X=X_0\longrightarrow X_1\longrightarrow\cdots\longrightarrow X_m
\]
of joint steps and two ordinary marks on it, the second at $m$. One can require the first mark on the path to lie at or beyond any specified initial number of joint steps. The mark at the starting position need not exist. The following consequences hold.

* On the simultaneous germs all inputs including the original one, the two ordinary positions and the memories have differentials given by bounded analytic coefficients of the $m+1$ physical low differentials, on some fixed regular state neighborhood through the limit. This is **not** merely a solvability assertion about formal variations.
* In a smaller such neighborhood, put $d_i=\operatorname{dist}(a_i,L)$ for $a_i=\psi(X_i)$ and $D_0=\max_i d_i$. At every such genuine state with all distances sufficiently small,
\[
       \sup_{d_{\rm hyp}(X',X)\le\gamma\log(1/D_0)}
             |F(\psi(X'))-F(\psi(X))|\ \le C D_0^{1/4}               \tag{1}
\]
for the actual input at a fixed remote anchor on the appropriate determination. Here $\gamma>0$ can be taken fixed on the neighborhood. One also has the sharper local estimate
\[
               (1-|X|)\left|\partial_X F(\psi(X))\right|
                           \ \le C D_0 .                            \tag{2}
\]
The path length $m$, restart choices, threshold and constants can depend on the terminal data. Neither the last depth nor the other depths are replaced by the first.

## 1. Choosing the true path

On the finite expanding collar N291 supplies positive mass of ordinary stops. Indeed a charged one-sided terminal lift has one low end, so on its final segment it is in the full active list for that low end, and its event has positive pole angular measure there by the occupation comparison. By N285 the inputs have finite limits along ordinary terminal paths, and by NRS-2–4 at most one outgoing mark is ordinary a.s. The latter applies also if the two candidate ordinary values coincide, by the difference polarity test of N285. Thus there is at least one joint successor, since $d\ge2$. By N281 or N283 a mark can be reached in finitely many joint steps a.s. The same assertions hold after any finite path by the simultaneous null-set argument of N285. First take the desired number of joint steps, then go to a marked vertex, take one more joint step, and continue to a marked vertex again. These are actual terminal legs, not the Poisson restarts of the auxiliary walk. All low clocks are finite on a late projection chart. One may discard coincidences of physical arguments of distinct vertices on this path at the terminal limit by polarity: the germs differ by strict Green expansion. This construction can also follow any prescribed finite prefix of joint steps.

Use N347 on the portion between the two marks. Recover all input velocities before the first mark by backward substitution in the differentiated joint equations of NSC22-01. Indeed the current inputs are obtained from that mark and the memories on the finite tree, and the memory differentials are known analytic coefficients times low differentials. This proves the first statement, with all other algebraic identities retained on the genuine germs.

## 2. The starting chart

The probability bound N345 (2) holds with all $m+1$ low controls and $D_0$ in place of its two-coordinate maximum. Here run ordinary Brownian motion on the **first** disk projection up to any interior disk exit as in N345. Until the state cutoff all the specified joint steps are retained forward and inside the low annulus, by smallness of the physical neighborhoods and their distance from the pole. In particular $t(X_i)\ge\lambda^i t(X)$, $t(X)=-\log |X|$. There is no earlier loss of an ordinary slot while $X$ remains in an interior compact test disk and all state buffers hold. This time it follows from forward properness and the prescribed separated chart neighborhoods. The two marked positions stay in their ordinary test disks. For continuation on this path one can avoid the countable projection exceptional set on the simultaneous normalized germs, including all interior branch values. These polar exceptions and continuation do not require a finite global normalization for the inverse path. On every low projection use the same continuum-crossing bound and exit-clock estimate. Apply the stopped isometry in the current state system, with a finite sum of physical clocks. This proves a probability $O(D_0^\alpha)$ for a displacement $D_0^{1/4}$ in any state entry, before interior disk exit, with $\alpha>0$ uniform for the chosen neighborhood.

The original input is holomorphic on the whole test disk, independent of the individual lifts along Brownian motion, by NRS-8 and the anchoring convention. The superlevel-crossing argument of N345 §2 now proves (1). It does **not** imply that all the intermediate lifts are single-valued on this disk.

For (2) a probability bounded by a sufficiently small **constant** suffices. Use fixed test radii 3 and 1 in the hyperbolic clock. A scalar superlevel crossing from the inner to the outer disk has hitting probability at least a fixed $p_0>0$ from the center, by the proof of N345 §2. Stop each low displacement at $K D_0$ instead. The probability of such a displacement is at most $C K^{-\beta}$ per slot by the same annuli, and up to this stop the probability of using $K_1 D_0^2$ clock per slot is at most $C K^2/K_1$. The state increments exceed $K_2 D_0$ before those cutoffs with probability at most $C_m K_1/K_2^2$. Choose $K,K_1,K_2$ successively so their total cost over the path is less than $p_0$. For sufficiently small $D_0$ the thresholds fit the fixed buffers. This bounds the oscillation of the true input by a fixed multiple of $D_0$ on the unit hyperbolic disk. Cauchy at its center proves (2).

The identical argument works for the starting $X$ of **any** finite forward path with two ordinary end marks and regular data in N347, or a low prefix attached to it. It supplies a geometric rate on the actual original input, but no reverse motion through arbitrary unmarked intermediate vertices. It does not apply to high end positions tending to the pole on a tilted law.
