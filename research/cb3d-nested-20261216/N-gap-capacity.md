# N189. Capacity of exceptional angles

Use N187 with the same fixed annulus $d_0\le |a|\le d_1$. Set
\[
 B_n=\int_{|x|<d_*}{\bf1}_{J(x)\le e^n}J(x)e^{-n}dA(x).
\]
Then $B_n\to0$ by bounded convergence and $\int B_n\,dn<\infty$. In the conformal angle of N187 the radial terminal points of level $e^n$ carrying any of the indicated roots lie in a set $E_n$ satisfying
\[
             \operatorname{cap}_{\log} E_n\le C\exp(-c/B_n).          \tag{1}
\]
Capacity is the exponential of minus minimum logarithmic energy using chord distance on the circle. Along a sequence with $n\log n\,B_n\to0$ this beats $\exp(-A n\log n)$ for every fixed $A$. The sequence exists since $\int dn/(n\log n)$ diverges. This concerns the angular parameter, not the physical size of inaccessible parts of the compactum.

Take $E_n=\{m\ge c_0\}$ with $c_0>0$ sufficiently small in N187. At a radial limit of level $e^n$ the condition $m<\infty$ implies finite path length by continuity of $J$ there, so the proof of (3) in N187 applies. We include paths with infinite $m$.

The part of $m$ below radius $1/2$ is $o(1)$ uniformly by N187. Put $f(z)=e^{-n}J(\Phi(z))|\Phi'(z)|$, a subharmonic function on $|z|>1/4$ in the disk for large $n$. Its area square integral there is at most $B_n$ by change of variables, univalence and $e^{-n}J\le1$. For $u=2^{-j}$, $j\ge1$, partition the angular circle into $2^j$ intervals $I$ of equal length. An upper bound on the integral of $f$ on any radius in $I$ at depths between $u/2$ and $u$ is
\[
 C\left(\int_{Q_I} f^2 dA\right)^{1/2}
\]
where $Q_I$ is the corresponding sector enlarged by distance $u/8$. This follows from the disk area mean inequality. The enlarged cells have bounded overlap. For any probability measure $\mu$ carried by $E_n$, integration followed by Cauchy–Schwarz gives
\[
 c_0/2\le C\sqrt{B_n}\left(\sum_I\mu(I)^2\right)^{1/2}
 \le C'\sqrt{B_n}
 \left(\iint \log\frac{10}{|\zeta-\xi|}\,d\mu(\zeta)d\mu(\xi)\right)^{1/2}.
\]
The number of common dyadic intervals containing two different angles is bounded by a constant times this logarithm. This proves (1). A pair of points has capacity zero and can separate the circle. Thus (1) alone does not control jumps of the large-height count.
