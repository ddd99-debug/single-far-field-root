# NRA30. Large two-sign inverse disks from any controlled high germ

Use the one-axial-puncture alternative of R2243, the **same** genuinely marked incidence as N201, and the true derivative price $\lambda_*$ of N196 with fixed constants $K,L,R$. Let $A$ be a height over $x$. Assume there is a sequence of starting germs with $S=|A|\to\infty$ and $\lambda_*(x)\le C S$, for fixed $C$. For every fixed $\varepsilon>0$ and $T>110$ the following hold for all sufficiently late starts.

There is a continuation on this very incidence to a **univalent inverse disk**
\[
                  A=s u,\quad |u-100|<3,\qquad x=x(u),
                     \qquad s\ge S,\qquad \sup |x(u)|=o(1).
\]
Here $x$ is holomorphic and nonzero on the disk, with the continued radial mark. At $u=100$,
\[
   \log^+\sup_{\sigma,\, R<|t|<Ts,\ {\rm marks}}
    |\partial_t(\sqrt{t-x}\,s_\sigma(t,x))|\le \varepsilon s .       \tag{1}
\]
The constants in the construction can depend on $\varepsilon,T,C,k$. This proof keeps the cone inner radius $R$ as in N196. The height remains above a fixed multiple of $S$ along the continuation. Its particular scale $s$ is not bounded above as a multiple of $S$.

In particular by a diagonal choice, a fixed horizontal inverse window with cost $o(s)$ is available for any fixed list of cone ratios. This is a single-end statement. It gives no bounded number of stages and does not presume that an intermediate low neighbor can be continued with a second inverse in the same window.

## 1. A planar region and an integrable metric

Write $\lambda=\lambda_*$. Large $|A|$ implies $|x|\to0$ uniformly by R2243. For each fixed $B>0$, at late enough height the open band
\[
                   |A|>S/4,\qquad \lambda(x)<B|A|
\]
is a planar graph over its projection to $x$. Indeed N201 gives uniqueness with the full projection multiplicity even on the radial cover. On every such open band $A=A(x)$ is therefore holomorphic, locally nonconstant and single valued. Constants $B$ below, however large, are chosen **before** sending $S$ to infinity. Let $\delta_S\downarrow0$ bound all the $|x|$ for $|A|>S/4$. For $|x|<e^{-2}$ put
\[
              \rho(x)=\frac{1}{|x|\log(1/|x|)}.
\]
The distance to the puncture is infinite. On each finite-length path in the band, ordinary length is at most $\delta_S\log(1/\delta_S)$ times its $\rho$-length. Furthermore for **all** the local inverses on the band,
\[
 \int_{\mathbb C}\sum_{x:A(x)=w}
       \rho(x)^2\left|\frac{dx}{dw}\right|^2\,d{\rm area}(w)
    \ \le\ \int_{|x|<\delta_S}\rho(x)^2\,d{\rm area}(x)
     =\frac{2\pi}{\log(1/\delta_S)}=o(1).                            \tag{2}
\]
This is the ordinary holomorphic area change on countably many disjoint inverse pieces, with the discrete critical locus deleted. Injectivity over **$x$**, not over $w$, is essential.

Fix $C_0>\max(C+2,10)$, a large constant $M$ specified later and the levels $S_j=M^j S$, $j\ge0$. We shall use paths in the heights in
\[
                       S_j/2<|A|<2M S_j.
\]
At a starting vertex of this stage we require $\lambda\le C_0 S_j$. On any continued subarc until $\lambda$ reaches $2 M C_0 S_j$, the function
\[
                       \max(\log\lambda,\log(M C_0 S_j))
\]
is locally Lipschitz in $x$ with uniform constant by N196, since $L M C_0 S_j>2M S_j$ with room. In particular even at the clipping level the available anchor lies on the plateau. We can use $B=20 M C_0$ in (2). A continuation of $\rho$-length at most 2 cannot encounter that price stop. To restore the initial requirement at the next stage, use instead the lower clip $\log(M C_0 S_j/2)$, which has the same property. For large $S$ the terminal price is then $\le C_0 S_{j+1}$. All these constants are uniform in $j$. If the height path avoids critical values, such a bounded-length continuation can stop nowhere else. Indeed its $x$ path has a limit in a compact punctured region at a finite endpoint and the normalized joint curve is locally proper on compact nonzero coordinate ranges. The strict height, price and projection margins give a local regular continuation there.

## 2. The outward graph in the height plane

Choose $q=16$. We describe $q$ fixed piecewise linear paths $\gamma_1,\ldots,\gamma_q$ from 1 to $M$, parametrized by increasing real part $t$. Their imaginary coordinates $b_l(t)$ satisfy $b_1(t)<\cdots<b_q(t)$ in the interior. The following explicit choice will ensure low profile cost at the center of an available lens.

Take large radii $r_1,\ldots,r_{q-1}$, each at least $10^4$ times the preceding one, put $r_0=1$ and $t_i=100r_i$. Take $M=200r_{q-1}$. Start with baselines $b_l=l/q$ for $2\le t\le M-1$ and interpolate to zero at the two endpoints. For each $1\le i<q$ use instead on $|t-t_i|\le5r_i$ the constants
\[
             b_l=(-10+l/q) r_i\quad(l\le i),\qquad
             b_l=(10+l/q) r_i\quad(l>i).
\]
Interpolate linearly to the baseline from $5r_i$ to $10r_i$ on each side. These modifications are disjoint. All the order inequalities and $1\le|\gamma_l(t)|\le 1.1M$ follow directly.

Multiply the paths at stage $j$ by $S_j z$, where $z$ belongs to a fixed small complex disk about 1, chosen with $|z-1|<10^{-3}/M$. The vertices in the target are $W_j=S_j z$. All edges except for their endpoints are disjoint in the target, also across levels. Every lens between edges $l<l'$ contains the disk $|w-S_j t_l|<4r_l S_j$. A path into the center through this lens can reach the disk center starting from the lower boundary just before the $l$th modification while maintaining
\[
           |\Im w|\le (15r_{l-1}+5) S_j .                            \tag{3}
\]
Here include the initial part of the lower boundary from $W_j$. Indeed let the transverse crossing from that lower boundary occur for $t_l-12r_l<t<t_l-11r_l$ on the baseline. Inside take the intermediate baseline $(l+1/2)/q$, then interpolate to height zero during the first ramp of the $l$th modification, staying at positive distance from both boundaries in the fixed coordinates. Continue horizontally to $t_l$, and correct the small multiplication by $z$ in the last central disk. This verifies (3). The total lengths of these paths divided by $S_j$ are bounded by a constant depending only on the fixed construction.

For almost every $z$ the whole countable graph avoids all critical values in the planar band, since each prescribed equality with such a value excludes only a piecewise smooth curve of parameters. Define its energy $E(z)$ by summing over all stages and edges the integral
\[
       \int_1^M \sum_{x:A(x)=S_j z\gamma_l(t)}
              \rho(x)^2\left|\frac{dx}{dw}\right|^2
                         S_j^2|z\gamma_l'(t)|^2\,dt
\]
in the same band as (2). By changing variables $z\mapsto S_j z\gamma_l(t)$ and then using the bounded overlap in $j$ of the annuli $S_j/2<|w|<2M S_j$,
\[
                    \int E(z)\,d{\rm area}(z)=o(1).                 \tag{4}
\]
The factors $|\gamma_l'|^2/|\gamma_l|^2$ have finite integral independently of the stage index. Thus we may impose $E(z)=o(1)$ outside a subset of area $o(1)$ in the fixed parameter disk. For such choices even a partial lift with regular projection has squared $\rho$-length at most $(M-1)E(z)$ up to the price stop. For pairwise distinct lifted edges these squares have the same bound **in sum**, by injectivity over $x$.

## 3. Entering the graph

One can reach $W_0=S z$ for an admissible choice of $z$ from the given starting germ, keeping $\lambda\le C_0 S$ at that vertex. Indeed start standard planar Brownian motion in the **scaled height** $w/S$ at the initial unit value. Stop at time 1 or on leaving $1/2<|w|/S<2$, also at a price of $C_0 S$. At a critical starting point we may first move to a regular germ with arbitrarily small slack or use the local normalized lift. The $x$ projection is itself Brownian up to a conformal clock. It stays in $|x|<\delta_S$ and its expected clock up to localization is $O(\delta_S^2)$. It cannot run into the puncture at finite time by polarity, or accumulate infinitely much clock in that small disk. Thus continuation up to the stated stops follows by local normalization as in N191. The price stop has probability $o(1)$ by the Green oscillation estimate of N196 applied with lower clip $\log((C+1)S)$. This use needs only the local Lipschitz estimate on the band containing this actual height and the shrinking $x$ disk, just as in N201. The unrestricted height process has probability bounded below of staying in the annulus and ending in the fixed parameter disk about 1. This follows from a tube around a circular arc and compactness of the starting circle. Its endpoint has bounded area density, so deletion of the $o(1)$-area exception from (4) still leaves a successful lift. Fix this $z$ and starting vertex. This step asserts analytic access, without a deterministic length estimate on the initial Brownian path.

## 4. A repeated endpoint must give a positive bounded face

Take all the lifts of the outward paths from reachable vertices and orient them toward the next stage. Use the planar drawing in $x$. Edges intersect only at their endpoints by the target disjointness and uniqueness of $A(x)$, with identical lifts identified. Work from the first vertex with distances measured by directed sums of $\rho$-lengths, denoted by $d(v)$. Every vertex reachable by distance less than 1 has its $q$ full outgoing edges. Indeed (4) gives each outgoing edge length $o(1)$ even up to the first price stop, which is then impossible by §1. Their endpoints again satisfy the next stage price condition. The same argument applies to any chosen path of length $<1$ from the first vertex.

Only finitely many vertices have $d(v)<1$. A path of $\rho$-length $<1$ lies in a compact punctured annulus depending on this first vertex. R2243 bounds all heights there. Hence only finitely many stages are reached and the graph has finite branching.

Suppose for the moment there are at most three parallel edges between any vertex with $d<1$ and each of its successors. Any finite induced graph on a subset $U$ of these vertices has at most $9|U|$ edges by the ordinary planar graph inequality after dropping multiplicities. There are no loops. Consequently at least $(q-9)|U|$ directed edges leave $U$. Let $f(v)=(1-d(v))_+$, assigning zero to vertices not reached within the budget. Integrate this outgoing count on $U=\{f^2>t\}$. We get
\[
 (q-9)\sum_v f(v)^2
  \le \sum_{v\to w}(f(v)^2-f(w)^2)_+
  \le 2\sqrt{q\sum_v f(v)^2}
                \left(\sum_{\text{edges out of }\{d<1\}}
                                  {\rm length}_\rho^2\right)^{1/2}.
\]
For the last inequality, appending an edge gives $(f(v)-f(w))_+\le {\rm length}_\rho$ also when the endpoint is outside the budget. The energy sum is $o(1)$ by (4), whereas the initial $f$ is 1. This is impossible.

There are therefore at least four parallel lifts between the same two vertices. At the initial endpoint they have the same cyclic order as the target paths, by the regular holomorphic chart. Consecutive ones in this ordered sublist form at least three disjoint open digons on the sphere, in the subdrawing consisting just of these parallel arcs. Indeed the arcs are simple and disjoint away from the endpoints, so the local sectors in their cyclic order are exactly the complementary faces by the Jordan curve theorem. Choose a consecutive pair whose intervening face contains neither $x=0$ nor $x=\infty$. Their union is a simple positive Jordan contour $\Gamma$ when following the lower target path forwards and the upper one backwards. The indicated sector is on the left by holomorphic orientation at the first endpoint. Denote the bounded enclosed $x$ domain by $Q$ and the corresponding height lens by $D$. The contour lies in $|x|\le\delta_S$, so $Q$ does too.

## 5. Filling the face, including possible holes

On $\Gamma$ the price is $<2 M C_0 S_j$. The bound $\lambda\le2 M C_0 S_j$ extends throughout $Q$ by the fixed-test maximum principle of N196 since $Q$ is simply connected and avoids zero. Both radial determinations are used. The strict margins imply that whenever a height of modulus $>0.4 S_j$ is present in $\overline Q$, the high projection is a single analytic graph by N201. Near the contour it is the specified one.

It would be insufficient to infer absence of holes from the outer degree alone. Take a regular value $a$ between $0.5 S_j$ and $0.7 S_j$ of the modulus of this graph and take the component of $\{|A|>a\}$ in $Q$ adjacent to $\Gamma$. Its interior boundary, if present, consists of finitely many regular level curves. This follows from local properness on compact nonzero coordinate ranges, uniqueness at this cutoff, and the uniform upper bound on heights over the fixed compact $\overline Q$ from R2243. On that component $\log|A|$ is harmonic. The outer normal flux along $\Gamma$ is the increment of $\arg A$ and is zero since the target lens avoids the origin. At each interior boundary the outer normal derivative is strictly negative. The divergence theorem rules out any such boundary. Thus $A$ is holomorphic on all of $Q$ and continues through the contour. It maps $\Gamma$ once positively onto $\partial D$. By the argument principle every point of $D$ has exactly one inverse in $Q$, counted with multiplicity, and every point exterior to $\overline D$ has none. The inverse is univalent on $D$, with its prescribed mark.

## 6. Small cost in the real-centered inverse disk

Let $l$ be the index of the lower path of the chosen pair, $s=r_l S_j$. The inverse exists on $|A-100s|<4s$. Along the path to its center in §2, the initial boundary arc in $x$ has length $o(1)$ by (4). Choose the transverse crossing with $x$ length $o(1)$ as well. Indeed on the full fixed baseline interval the straight transverse segments inside $D$ have total squared lifted lengths integrated over the starting parameter $t$ bounded by $C\int_D |dx/dw|^2\,d{\rm area}(w)\le C\pi\delta_S^2$ by Cauchy–Schwarz and the injective inverse. They begin on the prescribed boundary by local regularity and the single inverse. The rest of the inside path stays a fixed positive distance in scaled coordinates from the boundary, so its lifted length is $o(1)$ by Cauchy estimates. The number of turns of $w$ needed is uniformly bounded since the entire path stays in a fixed right half-plane in the scaled variables.

At the initial vertex of this stage the price is $\le C_0 S_j$. By N196, on every fixed cone $R<|t|\le C' S_j$,
\[
                \log^+\|H\|\le K C_0 S_j+o_{C'}(S_j).
\]
Here and below $G=\sqrt{t-x}\,s_\sigma(t,x)$ and $H=\partial_t G$ on both physical signs and marks. Enlarge the cone to include the target $Ts$ and all heights of this stage. On the path into the disk center the exact incident anchor and the mixed equation imply
\[
  |G(A,x)|=|\sqrt{A-x}\,e^{\sigma ik(A+x)/2}|,\qquad
                         H_x=( -k^2/4+1/(4(t-x)^2))\,G.
\]
Integrating $H$ in the cone from the actual marked anchor, along paths covering two turns of length $O_{C'}(S_j)$, bounds the norm of $G$ by the anchor modulus plus $O_{C'}(S_j)\|H\|$. Thus Gronwall along the lifted $x$ path of length $o(1)$ and (3) give
\[
          \log^+\|H\|_{\rm center}\le
 \max\{K C_0,\ (k/2)(15 r_{l-1}+5)\}\,S_j+o_{C'}(S_j).              \tag{5}
\]
All such estimates are uniform as $j$ varies at fixed construction, because $S_j\ge S$ and there are only finitely many cone ratios. Choose $r_1$ and every successive ratio so large that the maximum in (5) is below $\varepsilon r_l/2$. This proves (1) for the original inner radius.

For the smaller fixed test radius one may apply the same argument if the initial price also controls that annulus, or recover it directly from the actual weighted wave. For clarity the latter recovery needs a uniform continuation estimate to $1/2$ which is **not** implied by an arbitrary analytic function known only at $|t|>R$. The supplementary argument is given separately if needed.

All spectral restrictions here are inherited from the two true pure signs, especially in N201 and the last anchor equality. The planar argument alone does not turn separated strips for arbitrary mixed waves into a physical exclusion.