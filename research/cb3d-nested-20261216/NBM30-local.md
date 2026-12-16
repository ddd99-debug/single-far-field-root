# NBM30. Uniform local short-test transport under a change of level

We retain the actual two-sign, two-mark short test $J$ and the exteriors of NDT28-area. At a later level $M$ write
\[
     z=\Phi_M^{-1}(b),\qquad h(z)=M-\log J(\Phi_M(z)).
\]
The nonnegative superharmonic function $h$ is used only in $1/4<|z|<1$ where the physical argument is in the fixed small test disk. Fix $0<c<1$. For some simultaneous levels tending to infinity the following conclusion holds uniformly in every earlier level $m\le(1-c)M$ and starting point $b_0$ on or in the exterior of $K_m$ outside $K_M$. We use nonzero finite ordinary points, or infinity via the disk origin. Start planar Brownian projection there and run it to the first contact of $K_M$.

For every fixed $L>1$, along the part of the projection with $|z|>1/2$ and $0\le h(z)\le1$, including contact,
\[
          \sup_{1/2\le |t|\le L M,\ {\rm turns}}
        e^{-M}|G_\sigma(t,b)-G_\sigma(1,b)|=o_P(1),                  \tag{1}
\]
simultaneously for both signs, **provided the initial profile bound in §4 holds at shallow starts**. Here $G_\sigma$ is the weighted scattered profile with compatible determination as in NDT28-area. This price condition is verified below on the genuine trajectories to which the result is applied. The projection can be stopped earlier. Neither an assumption of uniform angular density at this start nor a lower bound for its new depth is required.

The selection uses deleted sets of zero asymptotic density in $dM/(M\log M)$ in the same sense as the selection in N213. It can be imposed at any finite set of fixed multiples and also at $M=m(\log m)^{20}$ as in NBM30-amplify. All assertions concern the physical one-puncture alternative. In particular (1) is a bound on the actual scattered terms, not a prescription of a plane identity for their derivatives.

## 1. Local depth from the earlier exterior

For fixed $R>10$ suppose $z_0=\Phi_M^{-1}(b_0)$ has $r=1-|z_0|$ small enough in terms of $R$. Then throughout $|z-z_0|\le 10 Rr$, $|z|<1$,
\[
                     h(z)\ge c_R M(1-|z|)/r.                       \tag{2}
\]
Constants may also depend on $c$. Indeed the old exterior, in the new disk, supplies a compact connected set from $z_0$ to distance $r/8$ in the closed disk of that radius about $z_0$, on which $h\ge c M$. For an interior old point take the first portion of a path to infinity in the old exterior. A boundary starting point follows by approximation by old exterior points and taking a Hausdorff limit of the truncated connected sets. One may truncate at distance $r/8$ from $z_0$ itself. The test is continuous in the physical punctured region, and the old exterior in the small physical disk satisfies $J\le e^m$.

For completeness this continuum gives $h\ge c' M$ on the disk of radius $r/32$ about $z_0$. Project it onto the line joining its two ends. The projected interval contains a segment of length $r/8$. Take a probability measure on the continuum projecting to normalized length on this segment, for example a weak limit of uniform measures over lifts of equally spaced grids. The logarithmic potential with kernel $\log((r/4)/|z-a|)$ is bounded above by an absolute constant by projection and integration of the logarithmic singularity on the segment. It is continuous since the measure of any disk of radius $t$ is at most $16t/r$, is nonpositive on the circle of radius $r/2$, and is bounded below by a positive absolute constant on the inner disk. Comparison off the continuum against a small multiple of this potential times $M$ proves the assertion.

On the annulus outside this inner disk compare $h$ to a sufficiently small multiple of
\[
   M\left[\frac12\log\!\left(1+
        \frac{(1-|z|^2)(1-|z_0|^2)}{|z-z_0|^2}\right)
                                      - C r(-\log|z|)\right].
\]
The bracket is harmonic there, is bounded above by a constant at distance $r/32$ from $z_0$, is nonpositive at $|z|=1/4$ for fixed large $C$, and vanishes at the unit circle. Nonnegativity of $h$ suffices at that circle. In the stated local window the first term is at least $c_R(1-|z|)/r$ and the subtracted term is $O(r(1-|z|))$. Taking $r$ small proves (2).

## 2. Dyadic estimates uniform in the starting depth and angle

We give the change to the integrated area argument of NDT28-area §§1–2. Use dyadic starting-depth bounds $r\in(\rho/2,\rho]$, $\rho=2^{-a}$ for integers $a\ge0$. For each dyadic $1\le j\le M^{3/4}$ and $l\ge0$ set
\[
       v_j=C_R'\rho j/M,\qquad v=2^{-l}v_j .
\]
Partition the circle in intervals $I$ of equal lengths between $v/2$ and $v$. Retain each interval having a point above it at depth between $v/2$ and $v$ with $h\le j$. These tests are global in angle and do not depend on an actual chosen earlier contact. Take $C_R'$ large enough in (2). A point at angular distance at most $4R\rho$ from $\arg z_0$, depth at most $2R\rho$, and $h\le j$ then belongs to a retained box for some $l$. Use the comparable Euclidean bound in (2), increasing its fixed window factor if needed.

Subdivide each $I$ in $2^p$ subintervals $J$ as in NDT28-area, at depth $u=2^{-p}v$. Denote the average of $h$ in each subbox at depth between $u/2$ and $u$ by $a_J$, and let $b_J=u\sup|\Phi'_M|$ there. Write $b_p$ for the resulting piecewise constant function supported on retained intervals, and $b_p[A]$ for its restriction to $a_J\le C j2^p/A$. Equations (4)–(6) of NDT28-area apply without any changes, including the per-interval inequalities
\[
       a_J\le C j2^p,\qquad \sum_{J\subset I}a_J|J|\le C j|I|.
\]
Now for fixed $j,l,p,A$ with $A\ge1$ we have
\[
 \int^{T}_{M_0}
       \sum_\rho \frac M\rho \int b_p[A]^2\,d\theta\,dM
                       \ \le C_R 2^{-l} j^2/A.                      \tag{3}
\]
Use $M$ with $j\le M^{3/4}$, as before. The area estimate of each box bounds its contribution by its angular length $O(u)$ times a constant times the physical area in that box with
$0\le M-\log J(b)\le C j2^p/A$. Multiplying by $M/\rho$ gives the common factor $C_R 2^{-p-l}j$. For fixed $M,j,l,p$ the depth intervals $[u/2,u]$ as $\rho$ runs over the dyadic values are disjoint except at boundaries. Thus this area can be summed over **all starting depths** without a factor for their number. Integrate in $M$ and use the single fixed test $J$ and the fixed containing physical disk to obtain (3). All angular sums can use the same measurable choices of partitions and retained boxes as in NDT28-area.

The cross term and truncation calculation leading to (8),(9) of NDT28-area works in the summed measure in (3). More explicitly, for $p'<p$ split using $A=2^{(p-p')/2}$. Cauchy–Schwarz and (3) cost $C_R 2^{-l}j^2 A^{-1/2}$ on the kept part. In each $p'$ subinterval the discarded $p$ intervals occupy fraction at most $C2^{-(p-p')/2}$ by the per-interval bound and comparison of lengths. The function $b_{p'}$ is constant there, giving the same integral bound on that part by Cauchy–Schwarz. Positive truncations only decrease these bounds. Keep the untruncated summands through
$P=\lceil12(\log_2\log M+l+\log_2 j+1)\rceil$
and $b_p[2^{p/2}]$ thereafter. Denote the sum by $B_{\rho,j,l}$. The tail has bounded integrated squared norm $C_R 2^{-l} j^2$ by (3) and summable square-root bounds. The lower indices cost $C_R2^{-l}j^2(1+P(T,j,l))$ by the cross estimates. Consequently
\[
 \begin{split}
 Q_R(M)&=\sum_{\rho,j,l}\rho^{-1}j^{-3}
                           \int B_{\rho,j,l}^2\,d\theta,\\
 \int_{M_0}^T M Q_R(M)\,dM&\le C_R(1+\log\log T).                   \tag{4}
 \end{split}
\]
In particular $\int M^2 Q_R(M)\,dM/(M\log M)<\infty$, by summing over dyadic ranges of $\log M$. We may select $M$ with $M^2 Q_R(M)\to0$ simultaneously for every fixed integer $R$, by diagonalization with finite-error thresholds in this measure. Include also the original NDT28-area selection for starts at depth bounded below.

## 3. A moving starting point

Fix $R$, $\rho$ and $z_0$ as above. On a window of angular length $O(R\rho)$ around its argument, the truncation at indices $p>P$ loses at most $C_R\rho (\log M)^{-6}$ in angle. Indeed for each $j,l,p$ it loses at most $C 2^{-p/2}$ times the length of each retained $I$. Intervals meeting the window have total length $O_R(\rho)$ since $v\le C_R'\rho M^{-1/4}$. Sum over $p>P$, $l,j$. Also delete angles where
\[
         M^2\sum_{j,l} j^{-3}B_{\rho,j,l}^2>\epsilon_M^2
\]
for sufficiently slowly decreasing $\epsilon_M>0$. This costs $o(\rho)$ uniformly by (4). In particular at every remaining angle in this window, whenever a dyadic $j$ has an eligible point on the ray with depth $\le v_j$, the remaining physical radial length to contact is $\le\epsilon_M j^{3/2}/M$, by summing the boxes of that retained interval. The same bound holds for a good radial point serving as an access path to another point in the same box.

The angular exit density from $z_0$ is bounded by $C/\rho$. Hence the two deletions in the slightly enlarged window have probability $o(1)$, uniformly. Except at probability $O(1/R)$ the entire disk trajectory stays within $Rr$ of $z_0$, by the disk estimate in N217 §1. Whenever a visited eligible point lies over a retained $I$ entirely deleted, the conditional probability of an exit into that deleted set is at least a fixed constant by the Poisson formula. The martingale maximal inequality rules this out at further cost $o(1)$. For the remaining trajectories one may approach each tested point of deficit at most 1 radially on a good angle of its interval and then transversely in the box. The transverse length is $O(\epsilon_M/M)$ by distortion and its $p=0$ box estimate, as in NDT28-area §4. The contact itself uses its own good angle. These statements require no choice of a future test in the definition of the old point.

## 4. Start the physical propagation at the old point

At a shallow start assume the following for some fixed $c_1>0$:
\[
 \log^+\sup_{\sigma,\ {\rm marks},\ 3/8\le|t|\le 2LM}
       |\partial_t G_\sigma(t,b_0)|\le (1-c_1)M.                      \tag{5}
\]
We need neither an old radial path of controlled length all the way to the new boundary nor (2) outside the local window. In fact, **begin** the mixed propagation at the actual $b_0$. In disk coordinates first follow the circle of depth $r$ to the selected good angle, then its ray from that depth out to the required point, with a last transverse arc as necessary. The first arc has length $O_R(1)$ in the physical plane by the distortion bound from N183 or the local Cauchy estimate on the bounded values of $\Phi_M$ near the unit circle. Its deficit is at least $c_R M$ by (2). The later radial length is at most $M$ outside an additional angular deletion of size $O(\rho M^{-2})$. Indeed by Cauchy–Schwarz between depths $\rho$ and zero the length squared integrated in angle is at most $C\rho$ times the bounded physical area. Use the same Poisson and maximal argument for this extra deletion.

Here are the propagation details specifying the role of (5). On the fixed two-turn strip in $t$ one uses $H_\sigma=\partial_tG_\sigma$,
\[
 dH_\sigma= V(t-b)
         \left(G_\sigma(1,b)+\int_1^t H_\sigma(t',b)\,dt'\right)db,
 \qquad V(w)=-k^2/4+1/(4w^2).
\]
The homogeneous propagator between each physical pair has norm at most $C_L\exp(C_L\sqrt{M|b-b'|})$ by the ordered powers of $b,t$ as in NDT28-area. The coefficient equation may use the short straight segment in the small physical disk, while the forcing uses the actual path above. The bounds on $V$ require only that the physical disk stays small relative to $3/8$, which holds uniformly for these new depths. The initial term (5), the bounded plane subtracted at the short anchor, and the entire arc at depth $r$ contribute $o(e^M/M)$ to the final derivative norm. The same holds for any radial points whose deficit exceeds the largest dyadic $j\le M^{3/4}$, by the length bound and $e^{-M^{3/4}/2+C_L\sqrt M}$. Every remaining portion of deficit from $j/2$ to $j$ (beginning with $[0,1]$) has total length and distance to the tested endpoint bounded by $C\epsilon_M j^{3/2}/M$. This follows by using the first such depth on the radial part and (2), §3, and adding the last transverse arc, whose own forcing is bounded by $C e^M$ throughout. Hence
\[
 M e^{-M}\|H_\sigma\|_\infty
   \le o(1)+ C_L\epsilon_M \sum_{j\ {\rm dyadic}\ge1}
                         j^{3/2}e^{-j/2+C_L\sqrt{\epsilon_M}j^{3/4}}
   =o(1)
\]
at the tested points, comparing either radial mark. Integrating in $t$ proves (1).

The argument for $r$ small in terms of fixed $R$ leaves probability $O(1/R)+o(1)$. For the complementary starts at depths bounded below in terms of $R$, the original NDT28-area deleted angles have probability $o(1)$ by their bounded Poisson density, and its maximal argument applies as well. It uses the original radial start with no condition (5). To make the statement unambiguous one may impose (5) at all starts $|z_0|>3/4$. First let the selected levels grow for each fixed $R$, then let $R$ grow. This proves the announced uniform convergence.

## 5. Both unit phases at the amplified common stop

Use the actual $\mathcal E$ and the amplified levels of NBM30-amplify, adding the selection of (4) at $M=m(\log m)^{20}$. The change of logarithmic variable there preserves the needed density selections. We apply the present result starting at each of $x=X_{\rho_m}$ and $y=Y_{\rho_m}$. Each is in the old exterior or on its boundary and is outside $K_M$. Indeed the exteriors are nested, and an old boundary point accessible by approximation from the exterior with $J\le e^m$ cannot lie in the filled new compactum: a nonzero boundary of the latter in the small physical disk has $J=e^M$, and its interior is inaccessible by that approximation. Condition (5) holds with probability tending to one given $\mathcal E$. For either coordinate apply the good radial access construction of NBM30-common §1 at the **old level** $m$ for every visited point in the small disk up to its own old contact. It gives short-test cost $\le e^m$ and radial plus transverse length $O(1+\ell_m\log m)$ from the fixed compact initial annulus, apart from power-small costs in the original projected laws. The ordered propagation estimate now on the larger $t$ radius $3LM$, followed by the interior Cauchy bound, yields
\[
          \log^+\sup_{\sigma,\ 3/8\le|t|\le2LM}
            |\partial_tG_\sigma(t,b_0)|\le m+C_L\sqrt M+C\log m
\]
for both marks, which is below $M/2$ here. The two marginal deletions remain negligible under (1) of NBM30-common. No assumption of an individually good interval at the later $X$ contact was needed.

Consequently at the genuine joint stop $\rho_M$, with notation $A',C',x',y'$ of NBM30-amplify and common sign $\sigma$, **both** ends satisfy
\[
 \begin{split}
       \tfrac k2|\Im A'|&=M-\tfrac12\log|A'|+o_P(1),\\
       \tfrac k2|\Im C'|&=M-\tfrac12\log|C'|+o_P(1),\\
   (A'-x')e^{\sigma ik(A'+x')-2M}
      &=e^{-2M}C_\sigma(x')^2+o_P(1)\\
      &=-e^{-2M}C_\sigma(y')^2+o_P(1)\\
      &=-(C'-y')e^{\sigma ik(C'+y')-2M}+o_P(1).                     \tag{6}
 \end{split}
\]
Indeed both short-test maxima have deficit $o(1)$ by the physical low-edge estimate used in NBM30-common. The actual projections given the earlier history are stopped Brownian paths in their own clocks, so (1) applies simultaneously to both, without independence. By the exit law in NBM30-amplify one may restrict the height sizes to $L M$ and then let $L$ grow, and their imaginary parts already identify the growing sign by N217. Apply (1) to the maximizing test, compare its anchor to the scattered value at the actual root using the coefficient-one plane, and use the corresponding opposite anchor comparison as in NDT28-phase. The regular even parts at fixed anchors are bounded, so changing compatible determinations does not alter the squares to the precision claimed. The intervening minus sign comes from the singular low-edge transfer of N215. This proves (6) on the actual edges. The previous one-sided estimate (2) of NBM30-amplify is thus strengthened and an assumption on $\alpha_M/\alpha_m$ is no longer needed for (6).

In particular $(A'-x')/(C'-y')\to1$ in probability by (1) of NBM30-amplify, the nonvanishing scaled terminal modulus and the small middle coordinates. Dividing in (6), whose normalized magnitudes tend to 1, gives
\[
        \operatorname{dist}\!\left(A'-C',
                   \frac{\pi}{k}(2\mathbb Z+1)\right)
                           \longrightarrow0\quad\text{in probability}. \tag{7}
\]
The distance is complex Euclidean distance, so the imaginary difference is $o_P(1)$ as well. Both final signs occur with conditional probabilities tending to $1/2$ from the initial data. There is no assertion that the odd integers selected at these two terminal signs must coincide. Even an identical nonzero bounded odd shift would satisfy (7), while changing the radial logarithm in N203 at order $1/M$. It still takes further information to pass that order. A different illumination would alter the full growing terms in (6).
