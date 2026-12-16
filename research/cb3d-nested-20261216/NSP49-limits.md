# NSP49-01. Whole-half-plane limits and a uniform oscillation comparison at every base

Use the genuine one-sheet finite expanding case of NCC48-02 to NCC48-06 and a first unpriced step of a finite marked-start path on a typical projected terminal motion. Take one of the original forms
\[
                      B\,dc=\sum b_i\,da_i                          \tag{1}
\]
of NCC48-05, at moving disagreement order $m=1,2,4$. At order two use the eligible member with one of the representations in NCC48-03 §3. The same argument permits regular substitutions as there. Keep a fixed finite supporting diagram, chart, pivots and a determination on the terminal segment. Remove any terms with coefficient identically zero. We do not require actual trials to retain the entire diagram after a true earlier death.

Write $z,w$ for penultimate and final angular coordinates. At successive late centers indexed by $n$ put
\[
 z=z_n^0+r_n(\zeta-i),\quad w=w_n^0+S_n(v-i),
 \qquad r_n=\Im z_n^0,\quad S_n=\Im w_n^0.
\]
The center sequence may be an arbitrary subsequence of sufficiently late actual times. Write $v=W_n(\zeta)$ for the final step, $c_n(v)$ for the physical chart, and $a_{in}(\zeta)$ for the preceding physical arguments, including the penultimate one. Set
\[
 \begin{split}
 D_n&=\sum_i |b_{in}^0 a_{in}'(i)|,\qquad
 \alpha_{in}=b_{in}^0 a_{in}'(i)/D_n,\\
 F_{in}(\zeta)&=(a_{in}(\zeta)-a_{in}(i))/a_{in}'(i),\\
 H_n(v)&=D_n^{-1}\int_i^v B_n(c_n(t))\,c_n'(t)\,dt .              \tag{2}
 \end{split}
\]
Here $b_{in}^0$ are current values, and $B_n$ is the **single-variable frozen approximation** of NCC48-03 §3 and NCC48-05 §2. It agrees with $B$ at the center. In particular at order one it is $T_n^0(G'(c)+E_n^0)$, not the unknown measured wall pressure at another frequency. All these functions are defined on exhausting compact disks of the upper half-plane $\mathbb H$. After extraction they have locally uniform limits, satisfying
\[
  W:\mathbb H\to\mathbb H,\quad W(i)=i,\quad
  F_i\text{ univalent},\quad F_i(i)=0,\ F_i'(i)=1,\quad
  H(i)=0,\qquad
                  H(W(\zeta))=\sum\alpha_i F_i(\zeta),\qquad
                  \sum|\alpha_i|=1.                               \tag{3}
\]
There is a further constraint. For each finite $R>0$, simultaneously for every $\zeta\in\mathbb H$,
\[
     \sup_{d(v,W(\zeta))\le R}|H(v)-H(W(\zeta))|
              \le C_R\sum_i|\alpha_i|\,\Im\zeta\,|F_i'(\zeta)|,     \tag{4}
\]
where $d$ is hyperbolic distance. In particular $C_R$ is independent of the base $\zeta$, even when its imaginary part is very small. Constants may depend on the chart and number of slots. A small fixed positive $R$ alone suffices in NSP49-02. The normalized maps are obtained on the true physical path. We have not assigned boundary values of $W$ by interchanging two limits.

## 1. Angular charts and intrinsic data

Use the compact-half-plane separation of active roots in NPR47-08 §1. Every preceding map, normalized in its input and output coordinates by moving the center to $i$ with positive real scaling, tends to the identity on compacta. In fact its derivative at $i$ tends to one by positive pricing and the angular derivative limit, and any holomorphic half-plane limit fixing $i$ with that derivative is the identity. Inverses exist on each fixed compact disk eventually by taking a larger disk and Rouché. Choose the branches at $i$. The earlier compositions on these disks are univalent and still converge to the identity in the corresponding normalized angular variables. The last map $W_n$ is single-valued on them by the same separation, though not necessarily univalent. It has a half-plane limit along a subsequence by normalization at $i$. In particular it takes each fixed compact set into a common compact subset. Distortion and compactness for the normalized univalent physical charts give $F_i$ and the corresponding output chart. These statements do not use an inverse of the last step.

We make explicit some estimates needed away from $i$. Use $O_*(S_n^j)=O(S_n^{j-o(1)})$ on **each fixed compact disk**. By NPR47-07 and earlier pricing $r_n=S_n^{1+o(1)}$, and $D_n=S_n^{1+o(1)}$ by the pressure pivots and NPR47-02. The heights on a fixed compact normalized disk in each angular variable are comparable to their central heights there. The physical maps vary by $O_*(S_n)$ on such disks by distortion. Intrinsic estimates like $|G'|=O_*(1)$ of NCC48-05, and those for $G''$ in the regular-first-jet case or $G^{(3)}$ in the regular-second-jet case, hold on **every** such output disk. Here is one justification. The single-variable estimate of NPR47-03 and its proof on projected Brownian motion apply on the terminal event of the corresponding sup bounds, chart and eventual component. From the current point one can reach any prescribed finite collection of fixed buffered relative disks by an interior disk chain of fixed positive probability and make a surrounding loop. A scalar derivative superlevel violating the bounds with larger constants would reach the boundary of one such disk by the maximum principle, costing a fixed positive probability as in NPR47-03. The conditional probability of retaining the terminal event tends to one at all sufficiently late times on it. Components cause no obstruction since the physical position stays in its smaller buffer throughout any fixed compact angular region by distortion, and the single-valued intrinsic determinations agree there by continuation from the starting point. Use countably many enlarged compact disks. Higher derivative estimates follow by Cauchy. The same estimates are obtained on every fixed enlargement needed below.

Thus the marked scalar inverses and the frozen multipliers of NCC48-05 are defined on each fixed normalized output disk, with no requirement on a limiting germ across $L$. In the fourth-order calculation the opposite bases are held at the original centers, and the inverse marked test is valid because $G'$ is bounded there and the physical test displacement is $O_*(S_n)$. The actual and frozen formulas on the compact input disks agree to the precision of NCC48-03 and NCC48-05. For the regular endpoint continuation in NCC48-03 §1, solve first on each fixed larger compact disk about $i$ in the input normalization. The physical derivatives there are $O_*(S_n)$, including the last $c_n\circ W_n$ by Cauchy on a still larger disk. Hence the small ODE norm proof there still applies, by integration on a simply connected disk and the uniform buffers. For an extra history requiring the conditional loop argument in NCC48-03 §2, surround the entire fixed input disk from the center by a larger compact loop in $\mathbb H$. This still has fixed positive probability, and the holomorphic expression **with coefficients frozen at the center** is defined on the enclosed compact region. In particular
\[
 \partial_\zeta\left(H_n(W_n(\zeta))-\sum_i\alpha_{in} F_{in}(\zeta)\right)
                         = O_*(S_n^2)/D_n                           \tag{5}
\]
on every fixed compact set. No inverse sheet over this entire output disk was used.

## 2. Trials on compact output sets

In (2) start with the center $i$. For any fixed hyperbolic radius, a completed ordinary output Brownian path can surround that disk within a larger compact disk before hitting the circle with a probability bounded below independently of $n$. Apply NCC48-05 §§1–3 with this larger disk. The required upper estimates on the intrinsic data there are exactly those just checked. The same monitored terminal event gives a retained path and physical displacements bounded by a fixed multiple of the respective starting distances to $L$. The multiplier error, state coefficient errors and integrals are still $O_*(S_n)$, $O_*(S_n)$ and $O_*(S_n^2)$ respectively, with constants depending on this larger disk. Therefore $H_n$ is bounded on each fixed disk and has a holomorphic limit $H$ after extraction. Equations (5) and normalization at $i$ give (3). The use of loops does not require $G$ to be locally bounded in an unrestricted Euclidean neighborhood of its terminal point.

## 3. Moving the base without changing the oscillation constant

The following detail is important for (4). A trial that first reaches an arbitrary remote point may have very small probability. Charging the physical displacement to that small probability would give a useless base-dependent constant. Instead use the fixed lower loop probability **after** reaching the new input position.

Fix $\zeta\in\mathbb H$ and a small hyperbolic ball about it. From $i$ run a fresh trial in the normalized input motion to this ball along a buffered compact corridor in $\mathbb H$. The probability of the specified approach in the completed input law is bounded below by a positive constant $p_\zeta$ which may also depend on the ball. On it, until arrival the normalized output stays in a fixed compact region depending on the corridor by §1. With probability loss $o(1)$ the monitored terminal event is retained, so the entire actual path exists there. Use the ordinary stopping time at first arrival in a smaller closed ball with the corridor condition. Alternatively stop on the first failure as well and complete motions after stops. Let $\zeta'$ be the input point at arrival.

From that state the completed output has a probability $p_R>0$ of surrounding the hyperbolic disk of radius $R+1$ about $W_n(\zeta')$ before leaving a disk of radius $R+3$ there. This follows by half-plane Brownian invariance, or a fixed disk chain and loop scaled by a horizontal translation and a dilation. The bound is independent of the new base. For each earlier physical slot, after arrival charge displacements greater than $K_R$ times its **arrival** distance to $L$. Choose $K_R$ large so the sum of their conditional probabilities is below $p_R/4$, by the uniform physical continuum crossing estimate of NCC48-05. The estimate is taken at the stopping time in the new state. It does not depend on the probability of the initial approach. For fixed $\zeta$ all the displacements considered are below fixed physical chart scales for sufficiently large $n$.

Use the multiplier $B_n$ frozen at the original center throughout. On the trial up to completion of the two legs, the output remains in a compact set independent of $n$ (but allowed to depend on the approach and new base). Apply all the stopped error estimates of NCC48-05 from the original center. They give the integrated approximation with error $O_*(S_n^2)$ apart from probability $o(1)$, using fixed slack in exponential thresholds. This uses the monitored event for remaining clocks and variations and stopped isometries for the integrals. For example at order four the difference of marked slopes is still integrated from the original center. The order-two formula with $dA=\Theta dc$ uses the partner only on the retained motion. These unconditional error probabilities are small compared to the fixed $p_\zeta p_R$. We can thus retain a successful surrounding loop with the stated arrival displacement bounds. For all points on that loop, subtract the estimates for the primitive increment from the original start to arrival and to the point. The bound obtained for the increment starting at arrival is
\[
  |H_n(v)-H_n(W_n(\zeta'))|
      \le C K_R \sum_i |b_{in}^0|\,\operatorname{dist}(a_{in}(\zeta'),L)/D_n
                           +O_*(S_n^2)/D_n.                         \tag{6}
\]
Here the only constant outside $K_R$ is a fixed numerical one. There is no contribution from the displacement of the earlier positions on the initial approach.

By the maximum principle (6) holds throughout the enclosed output disk. For each fixed $\zeta'$ in the small closed approach ball, Koebe and convergence of the normalized earlier angular maps to the identity give
\[
  \operatorname{dist}(a_{in}(\zeta'),L)
                 \le C\, \Im\zeta'\,|a_{in}'(\zeta')| ,
\]
with an absolute distortion constant for all sufficiently large $n$ (threshold may depend on the ball). Indeed the earlier angular derivative in its own normalized upper half-plane tends to one and its normalized height to $\Im\zeta'$. The estimate is uniform over that ball. Divide by $D_n$ and pass to the subsequential limits. Then shrink the ball to $\zeta$. The slack of one in the enclosed disk covers the change of center. This proves (4); one can take rational bases, radii and successively smaller approach balls first and use continuity. The conditional probability comparison is always on a true ordinary restart, never conditioned in advance on a prescribed terminal point.

The hypothesis of a complete physical marked path enters through the exact scalar pressure formulas, the unpriced velocity estimates, and the common intrinsic determination. The oscillation bound cannot be inferred just from the pointwise derivative identity at the input center or from the angular stochastic model of NCC48-07.
