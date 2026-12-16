# NHA37-01. Single-sign derivative envelopes and the reverse distant record

Assume the one-axial-puncture setting of N241 and N243 with the genuine reduced marked normalization and the physical $U_\sigma$ for signs $\sigma=\pm1$. This note concerns an average in a **freely specified winning level** $q$ for either sign, distinct from the last record selected by competition in N243 (7).

Use $N=2^j\to\infty$, $q\in[N,2N]$, and the absolute meridian start law of N241, normalized by a fixed constant if necessary. Follow the genuine pair $(X,Y)$ to a stopping time $\tau$ at or before the global stop of N243, thus in $|\Im Y|\le C N$ and $|\Im X|\le C N$. Earlier stops can depend on $q$. For one sign let $J_\sigma$ be the true short test of N243, with logarithm $a_\sigma$ including the spatial cutoff. Write $K^\sigma_q$ for its own filled compactum and $g^\sigma_q$ for the exterior Green function with pole at infinity.

For arbitrarily large dyadic blocks the following reverse record comparison holds. Let $t_q$ be the first reach of $-\sigma k\Im Y/2+\tfrac12\log N=q$. Then
\[
 \frac1N\int_N^{2N}
 \mathbf E\,\mathbf1_{\{t_q\le\tau\}}
       \left(q-\max\left\{N,\sup_{t\le t_q}a_\sigma(X_t)\right\}\right)_+
          \,dq=o(1).                                                   \tag{1}
\]
This includes the whole horizontal tail and both physical marks. Earlier records of $X$ at the same distant gate can only improve (1).

## 1. The derivative estimate on a stopped trajectory

By reflection in the real axis the two one-sign compacta are conjugate. Each superlevel with 0 adjoined is connected by the maximum principle as in NOC35-records and has the same outer radius $\ell_q$ as their filled union. Consequently the logarithmic radii $D_q=1+\log(1/\ell_q)=o(\log q)$, the capacity comparability and the interpolation bound of N183 hold for each sign. Indeed $\log J_\sigma\le q$ on the exterior near the small disk, and is bounded at the fixed outer circle where $g_q^\sigma\le D_q+C$.

Fix $|b|\le r_*$ small, and use the double cone $|t|\ge1/4$ for the scattered wave $G_\sigma(t,b)=\sqrt{t-b}\,s_\sigma(t,b)$ and $H_\sigma=\partial_tG_\sigma$. Put
\[
 V_N(b)=\log^+\sup_{|t|\ge1/4,\ {\rm marks}}
       \left( N|H_\sigma(t,b)|\exp[-\max(1,|t|/N)^{16}]\right).
\]
On the exterior of $K_q^\sigma$ in this small disk,
\[
 V_N(b)\le q+C+U_q(b)-c q\, g_q^\sigma(b)/D_q,\qquad
 U_q\ge0\text{ harmonic on the whole exterior}.                       \tag{2}
\]
Here and below constants are uniform for $q\in[N,2N]$ for large $N$. For $p=21/20$ we can arrange, on a sequence of dyadic blocks,
\[
 \frac1N\int_N^{2N}
     \mathbf E\left[\sup_{s\le\tau(X,K_q^\sigma)}U_q(X_s)^p\right]dq=o(1),
                                                                         \tag{3}
\]
where the projection can be completed by an independent planar path to that hit.

In the disk parametrization $\Phi_q^\sigma$ use the lengths of NHF29-envelope §1, with $R=R_0+R_1$ and $A=\int_{1/2}^1 |(\Phi_q^\sigma)'|^2 dr$ at each angle. All box estimates apply to this sign alone. They use the positive superharmonic deficit $q-\log J_\sigma$, the Green interpolation just proved, and the fixed test on the physical area when integrating in $q$. In particular
\[
 \int^{L}\frac{\mathbf E_\theta(R_0^2+R_1^{8/5})}{qD_q}\,dq
       =o(\log\log L),\qquad \mathbf E_\theta A\le C .
\]
For a test radius at most $Nv$, $v\ge1$, the derivative variation-of-constants estimate in NDT28-area §3, enlarged to a smaller inner radius, bounds $N e^{-q}|H|$ on the terminal ray. The early contribution is bounded by
$C(1+\sqrt A)\exp(-c q^{3/4}+C\sqrt{Nv}+C\log(Nv))$.
For the late contribution, integrate $V(t,b)G_\sigma(1,b)$ in the equation for $H$ using the homogeneous propagator costing $C\exp(C\sqrt{Nv |\Delta b|})$. The physical length after deficit at most $j$ is at most $Rj^{5/4}/q$, so the contribution is bounded by
\[
 C R \sum_{j\ {\rm dyadic}}j^{5/4}
       e^{-j/2+C\sqrt{vR}\,j^{5/8}}\ \le\ C R\exp(C(vR)^{4/3}).
\]
The logarithmic cost after sixteenth-power damping is at most $C(1+R^{16/11})$ since $(4/3)\cdot 16/(16-4/3)=16/11$. Subtracting a sufficiently large constant beyond $q$ absorbs the estimate for $R\le1$. As $16p/11<8/5$, the positive remainder of $V_N-q-C$ on the terminal circle has $p$-th moment at most $C\mathbf E_\theta(R_0^2+R_1^{8/5})+O(e^{-c q^{3/4}})$. For the early term use $\log^p(1+u)\le C_p u$ after damping. The initial and compact-circle profile is $O(N^{16/31}+\log N)$ in logarithm by the square-root growth of R2243.

For (2) take $U_q$ to be the exterior Poisson extension of that positive remainder. The subharmonic inequality applies to $V_N-q-C+c q g_q^\sigma/D_q$ when $c$ is small enough for the fixed outer circle. Extend its positive part by zero across that circle. For fixed $q$ all intermediate radii obey a bound $C_q+C\log(1+A)$ by the earlier propagation with the full radial length and damping. Almost every terminal point is nonzero and ordinary, and the supremum is continuous there by the compact-parameter square-root bound and the two marks. Therefore radial domination justifies the disk Poisson inequality. The compact start has bounded angular density. The harmonic martingale maximal inequality in $L^p$ proves (3) along dyadic blocks since $D_q\le C\log q$ and the above integral is $o(\log\log L)$. More explicitly the dyadic block means, summed with weights $1/j$, have mean tending to zero in that weighting. Intersect finitely many shifted block conditions by summing nonnegative errors before selecting.

For any fixed $M<\infty$ and any $c_0>0$ one also has
\[
 \frac1N\int_N^{2N}\Pr\left\{
  \sup_{s\le\tau(X,K_q^\sigma),\ |X_s|\le r_*}
     \sup_{1/4\le |t|\le M N} N e^{-q}|H_\sigma(t,X_s)|>c_0
                        \right\}dq=o(1).                             \tag{4}
\]
Indeed the same positive-part argument without a Green term uses the boundary logarithmic excess above $c_0/2$ for this undamped finite range. The late bound tends to zero as $R\to0$, so its positive part after taking that logarithm has vanishing averaged $p$-th moment for every fixed $c_0$. The argument for (3) applies. Countably many choices of fixed $M,c_0$ can be used by diagonal selection.

## 2. Comparing the actual distant value to the earlier short record

At $t_q\le\tau$, $|Y|\ge c N$ so $X$ lies in the small disk by escape. On the correct determination,
\[
 |G_\sigma(Y,X)|=\sqrt{|Y-X|}\exp(-\sigma k\Im(Y+X)/2)\ge c'e^q .
\]
Let $T\ge T_0$ be dyadic with $T_0$ a sufficiently large constant. If the positive gap in (1) is greater than $T$, then $q-T\ge N$ and $X$ has not reached $K_{q-T}^\sigma$. The short value $|G_\sigma(1,X)|$ on a compatible determination is bounded by $e^{q-T}+O(1)$. Integrating $H$ on the two-turn cone to $Y$ gives
\[
 c'e^q \le e^{q-T}+O(1)+
  C V\exp\{q-T+C+U_{q-T}(X)+C V^{16}\},\quad V=\max(1,|Y|/N).
\]
Here (2) is used with the same block $N$, and the path has length $O(N V)$. Either $V\ge c T^{1/16}$ or $U_{q-T}(X)\ge c T$. In the confined strip the former costs $C\exp(-c T^{1/16})$ by the planar projection, uniformly under all the stops. For the latter, integrate over $q$ by the translation $q\mapsto q-T$ and use (3) to obtain $o(1)T^{-p}$. Summing with weight $T$ over dyadic $T\ge T_0$ gives a quantity tending to zero after $T_0\to\infty$. Bounded gaps have cost tending to zero because reaching $|Y|\ge c N$ before its own short $K^\sigma_{2N}$ hit has probability $O(D_{2N}/\log N)=o(1)$ by the Green martingale from a fixed start. This proves (1). The true plane identity at the full complex height is essential. The same estimate has not been proved with an additional Herglotz correction.
