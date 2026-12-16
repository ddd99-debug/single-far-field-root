# NNT42-2. Growth at most inverse depth, up to subpowers, on the active correspondence

Under the second alternative of NNT42-1, or directly on a proper finite analytic active collar of degree $d\ge2$ there, one has
\[
 \limsup_{t\to\infty}\frac{\log s(t)}t\le 1,\qquad
 \limsup_{t\to\infty}\frac{\log(1+F(t))}t\le 1.                       \tag{1}
\]
Here $g(a)=\delta=e^{-t}$, $s(t)$ is the physical height envelope, and $F$ is a log price for any fixed compact exterior tests as in NNT42-1. This sharpens the unspecified finite upper order there. It excludes superlinear height order on the genuine terminal collar without a physical boundary chart at any point of the continuum. It is not a bound at a fixed polynomial order for the unlogged cosine itself.

Two additional steps are important for (1). The singular kernel is no longer estimated by its supremum near the continuum. The comparison of the two signs uses arbitrarily many corrections to the moving logarithmic derivative, so the two growing charts need not fit inside arbitrarily large disks of normality.

## 1. A price estimate that retains the real extremum

Keep the notation of NNT42-1, using $H=k/2>0$, and put
\[
 R(t)=\max_{\delta\le g(a)\le e^{-t_0},\,j}|\Re q_j(a)|.
\]
Take the fixed exterior test set in $F$ to include the entire anchor circle $|\phi(T)|=r_*$ of that note. This only enlarges the earlier price. Take $d_0>0$ and $\lambda_0$ as there. With $Q=s(t)$, a strengthened form of (5) there is
\[
 \begin{split}
 F(t)&\le \max\{F(t-d_0),\,H R(t)\}+E(t),\\
 E(t)&\le C\left(1+t+\sqrt{(1+t)Q}+\omega(t) Q\right),
                                  \qquad \omega(t)\longrightarrow0. \tag{2}
 \end{split}
\]
In fact for any single radial segment $\delta\le g(a)\le e^{d_0}\delta$ and any fixed $C_1\ge1$, the full bound at its endpoint on $|q|\le C_1Q,\ g(q)\ge\lambda_0\delta$, for the log of $2+|Z_h|+|\partial_q Z_h|$, is
\[
 \max\left\{F(t-d_0),
    \sup_{\rm segment}\min_j\max(0,\Re(hq_j))\right\}
        +C_{C_1}\left(1+t+\sqrt{(1+t)Q}+\omega(t) Q\right).          \tag{3}
\]
Bound (3) is sign specific and uses the same anchors and roots for the initial and terminal measurements. A subsegment starting at $g(a')=e^{d_0}\delta$ and ending before $\delta$ in the direction of decreasing $g$ has the same bound with the supremum over just that subsegment. Enlarging $F$ by any one prescribed compact exterior set causes no issue by the compact estimate below, or by taking the collar sufficiently close to $L$ from the start.

### Disjoint initial paths

We first improve the compact starting bound (6) of NNT42-1 to $F(t-d_0)+C(1+t)$. As before, $g(a')=e^{d_0}\delta$ and $g(q)\ge\lambda_0\delta$. Write the terminal chart points $z_1=\phi(a')$, $z_2=\phi(q)$ with radii $R_1',R_2'$. Thus $R_1'-R_2'\ge c(1-R_2')$. First suppose $R_2'\ge 2r_*$. Join the terminal points from $r_*$ by the bent legs
\[
 z_j(r)=r\exp(i(\theta_j\pm\kappa(R_j'-r))),\qquad r_*\le r\le R_j',
\]
where $0<\kappa<1/10$ is fixed, taking opposite signs to increase the smaller angular separation on moving backwards, with ties resolved arbitrarily. Points on the two legs at parameters $r,r'$ have chart separation at least $c\max(1-r,1-r')$. Indeed a sufficiently large radial difference suffices. Otherwise the sum of the two backward distances is bounded below by a constant times $\max(1-r,1-r')$, by the gap between the terminal radii. The angular difference is at least $\kappa$ times this sum up to a fixed factor, even at the possible overshoot of $\pi$. Each point is also separated from the opposite starting anchor by a fixed chart distance. All paths in physical coordinates are bounded and have length $O(1+t)$ by Cauchy's inequality. They remain at $g\ge e^{d_0}\delta$. If $R_2'<2r_*$ and $q$ remains in the compact range, use the fixed exterior $q$ path and antipodal $a'$ path of NNT42-1. The $q$ portion stays in a compact subannulus and the $a'$ turn, if needed, can be made at a fixed chart radius, before continuing radially in its final direction. To implement this take the antipodal radial leg out to $4r_*$, turn at that radius and continue radially. These paths then have length $O(1+t)$ as well.

We give the kernel estimate for the first pair. The second pair has the same estimates by fixed separation on the compact parts. On the physical paths write terminal points $x,y$ and initial points $b,c$. The Riemann identity of NAP36-kernel §§1–2 for (2) of NNT42-1 uses on the first leg the kernel
\[
 {\cal R}(\xi,c)=
 \sum_{n\ge0}\frac{(h^2P)^n}{(n!)^2}F_n(\theta),\quad
 P=(x-\xi)(y-c),\quad D=(x-y)(\xi-c),\quad
 \theta=P/D,\quad F_n={}_2F_1(1/2,1/2;n+1;\theta).
\]
Use the solution regular at zero continued backwards from $x$. The other leg exchanges the endpoints. In addition to endpoint and corner values times the kernel, the formula has only integrals of the initial data against $d{\cal R}$. The proof in NAP36 is algebraic in $h^2$, hence works for the present real exponents.

A terminal segment of chart length $c_0(1-R_j')$ with small fixed $c_0$ has physical length $\le C c_0 |x-y|$ by local univalent distortion and the chart separation of the terminal points. Thus $|\theta|\le1/2$ there, and the regular series and its integral of absolute first derivative cost $O(1)$. Earlier on the first leg, the distances from a chart position at $r$ to either terminal point in the chart are at least $c(1-r)$. For its own terminal point use $R_j'-r\ge c_0(1-R_j')$. The Koebe covering estimate on disks of radius proportional to $1-r$ gives
\[
 \frac{|d\xi|}{|\xi-x|}+\frac{|d\xi|}{|\xi-y|}
      +\frac{|d\xi|}{|\xi-c|}\ \le C\,\frac{dr}{1-r} .
\]
Consequently $|d\log\theta|+|d\log(1-\theta)|$ has integral $O(1+t)$. The Gauss equation for $F_0$ gives a first order system for $(F_0,\theta F_0')$ with coefficients bounded by a constant times these two log elements. In fact the second component has differential $(\theta F_0'+F_0/4)\,d\theta/(1-\theta)$. Thus their norm is $\le\exp(C(1+t))$ on the earlier leg. Also $|\theta|$ and its total variation are bounded by $C(1+t)/|x-y|$, by direct differentiation of the quotient using the fixed distance from $c$. For $n\ge1$ the exact continuation identity
\[
       P^n F_n(\theta)=D^n n\int_0^\theta(\theta-\tau)^{n-1}F_0(\tau)\,d\tau
\]
holds on this very path. In this identity the supremum of $|\theta|$ alone is $\le C/|x-y|$ and $|D|\le C|x-y|$. Hence the integral and its total first variation, including differentiation of $D^n$, cost at most $\exp(C(1+t))\,C^n(1+n)^3$, using a further factor polynomial in $1+t$ absorbed in the exponential. The factorials sum. These estimates prove the improved compact log bound using the initial trace price $F(t-d_0)$. They also apply to the compact exterior $q$ paths with the stated fixed buffers, where the $\xi$ estimates follow on the radial piece as above. At a fixed circle of intermediate turn use two radial legs and a turn strictly before the final radial leg, so no earlier point returns to its own endpoint. If the exterior $q$ leg is very short, use its regular series throughout, or use the fixed separation from $a'$ for the entire compact-exterior calculation and the elementary bounded-coefficient rectangular estimate. Cauchy for the $q$ derivative costs only $C(1+t)$ more in the log by the physical disk buffer $c\delta^6$ in NNT42-1, allowing a small decrease of $\lambda_0$ still above $e^{d_0}$.

The launch to large $|q|$ now costs $C_{C_1}(1+t+\sqrt{(1+t)Q})$ in the log since its two leg lengths are $O(1+t)$ and $O(C_1 Q)$. As in NNT42-1 the starting value of $a$ can range over the whole path to $a'$ in the launch estimate since the $q$ circle there stays far away. This proves the initial estimate required in (3).

### Moving the last short step

Put $r=\operatorname{dist}(a',L)$. The last $a$ path has length $\le C r$. Indeed $r\asymp(1-|z_1|)|\psi'(z_1)|$ by local Koebe covering and Schwarz–Pick for $\phi$ on the disk of radius $r$ about $a'$. Local distortion over a bounded chart hyperbolic distance gives the length bound. Uniformly $r\to0$ as $t\to\infty$ by compactness away from $L$. For $g(q)\ge\lambda_0\delta$ the moving multiplier in (2) of NNT42-1 is bounded by $Cw(q)$ with
\[
                        w(q)=1+|q-a'|^{-2}.
\]
In fact throughout this motion $|q-a|\ge c r$, by the chart gap and disk covering, so $|q-a'|\le C|q-a|$.

Between any two $q$ positions in the test region there are paths with $w|dq|$ length $\le C((1+t)/r+C_1 Q)$. As before use radial chart paths to a fixed compact circle for points near $L$. On such legs the chart position $z$ has separation from $z_1$ at least $c(1-|z|)$ by the radial gap. Hence
\[
 \frac{|dq|}{|q-a'|}\le C\frac{|dz|}{1-|z|},\qquad
                 |q-a'|\ge c r .
\]
For the other portions use the compact connections and ordinary outer radial legs as in NNT42-1. This proves the stated bound. Both $r^{-1}$ and $\sup w$ cost only $O(1+t)$ in the log, again by the crude lower Koebe bound.

Take the norm $\sup|\partial_q Z_h|/w$ and integrate the primitive from the best root separately at each point of the $a$ path. Its log bound by the actual identity (1) of NNT42-1 is $\min_j\max(0,\Re(hq_j))+O(1+\sqrt Q+\log Q)$. The Gronwall proof there now adds $O_{C_1}(1+t+rQ)$ in the log, proving (3) and then (2). Every root, not just the largest, lies inside the region by the strict Green gap.

## 2. Normalization using the real extremum

Suppose $\limsup A(t)/t>1$ for $A=\log s$. Fix $p>1$ strictly below that limsup. Use increasing records of $A(t)-pt$. We describe two normalizations. With $t_n$ a sequence of such records, set $\delta_n=e^{-t_n}$, $s_n=s(t_n)$, $y_n=-\delta_n$. In both cases use the scaled variable
\[
            x=\exp(y_n+i\vartheta_n+\ell_n u),\qquad
            t_n(v)=-\log(\delta_n-\ell_n v),\qquad v=\Re u .
\]
The angles will be selected below.

* If $\delta B'_+(-\delta)$ is unbounded on records, use NNT42-1 §3 with $p$ in place of the line slope $P$. The short forward trial only uses the unbounded derivative on records; the price estimate used below is now (2). Take $\ell_n=1/B'_+(y_n)$. Then $\ell_n/\delta_n\to0$, the domain tends to the plane, and $s(t_n(v))/s_n\to e^v$ on compact intervals.
* Otherwise the running maximum of $A(t)-pt$ has bounded derivative almost everywhere, by the derivative description in NNT42-1, and is locally absolutely continuous. Take any sequence of increasing records tending to infinity, with $\ell_n=\delta_n$. The domain is $\Re u<1$. The ratios $s(t_n(v))/s_n$ are locally bounded: for $v\le0$ they are at most $(1-v)^{-p}$ by the record, and for $v\ge0$ this follows from the bounded derivative of the running maximum and $t_n(v)-t_n=-\log(1-v)$.

Write $I$ for the real interval of the limiting domain and $\Pi$ for the domain. In both cases $s_n\ge c e^{p t_n}$. For every fixed $V\in I$ with $V\ge0$ the iteration of (2) gives
\[
             F(t)\le H R(t)+o_V(s_n)
       \quad(t_0\le t\le t_n(V)),                                    \tag{4}
\]
uniformly after increasing the fixed initial price if necessary. Indeed the errors sum over an arithmetic progression descending from $t$. Terms $1+t$ cost $O((1+t_n)^2)$ and the square-root terms cost $O_V((1+t_n)^{3/2}\sqrt{s_n})$. For the remaining terms use the record bound $s(t')\le s_n e^{-p(t_n-t')}$ at earlier times and the local bounded ratios over the bounded interval above $t_n$. The geometric sum with $\omega(t')\to0$ costs $o_V(s_n)$ uniformly. This estimate also holds for any chosen fixed compact exterior tests as in §1.

Pass to a subsequence so
\[
                        R(t_n(v))/s_n\to \mathscr R(v)
\]
locally uniformly on $I$. These functions are nondecreasing convex in $v$ by the maximum principle on the finite correspondence for the maximum of the absolute real parts and the affine coordinate $\log |x|$. They are locally bounded by the height ratios. In particular $\mathscr R(v)\to0$ as $v\to-\infty$.

It is important that $\mathscr R$ is not zero everywhere. To see this, first center at an angle of an actual height maximum at $v=0$, taking the increasing records in the increasing part of $s$. The symmetric functions of all $q_j(u)/s_n$ are normal on $\Pi$. The limiting multiset has one entry of modulus one at zero, and every limiting root tends uniformly to zero as $v\to-\infty$, at least as fast as $(1-v)^{-p}$ there, or $e^v$ in the plane case. If $\mathscr R$ vanished identically, every root would have purely imaginary values and thus be constant, impossible. For this elementary use of multivalued limits, away from isolated exceptional points a monic polynomial with holomorphic coefficients splits locally into finitely many distinct analytic branches with fixed multiplicities. This follows by square-free factorization over the field of meromorphic functions and deleting zeros and poles of the finitely many coefficient functions and discriminants used. Identity of polynomial coefficients then continues any conclusion through the exceptional points.

Fix $v_0$ where $\mathscr R(v_0)>0$. In a neighborhood of $v_0$ it is strictly increasing, by convexity and its left limit zero. The maximizing value of $R(t_n(v_0))$ is attained on the terminal circle for large $n$, since there is strict increase from an earlier fixed radius and the running maximum is convex. Recenter $\vartheta_n$ at these actual real maxima and take symmetric limits again. Denote the limiting multiset by $Q_1,\ldots,Q_d$. Choose a sign $\epsilon\in\{1,-1\}$ and pass to a subsequence so
\[
 \max_j\Re(\epsilon Q_j(v_0))=\mathscr R(v_0),\qquad
 |\Re Q_j(u)|\le \mathscr R(\Re u),\qquad
 |Q_j(u)|=O((1-\Re u)^{-p})\quad(\Re u\to-\infty).                   \tag{5}
\]
Write $f_{\max}(u)=\max_j\Re(\epsilon Q_j(u))$, $f_{\min}(u)=\min_j\Re(\epsilon Q_j(u))$. These are continuous even at collisions.

Consider any $u$ near $v_0$. Use (3) and (4) at $t=t_n(\Re u)$ with sign $h=\epsilon H$. If $f_{\max}(u)>0$, a maximizing root forces log modulus at least $Hs_n f_{\max}(u)+o(s_n)$ in (3) by the pure-plane identity. For fixed $v=\Re u$, the preceding radial segment starts at scaled real coordinate
\[
              v_- = v-(e^{d_0}-1)(\delta_n/\ell_n-v) .
\]
In the half-plane case this is independent of $n$ and strictly below $v$; in the plane case it tends to $-\infty$. For any intermediate fixed $w$ with $v_-<w<v$, the entire earlier part of that segment and the initial price in (3), divided by $Hs_n$, are bounded by $\mathscr R(w)+o(1)$, by (4), monotonicity and (5). The error in (3) is $o(s_n)$ by the local height ratios. The later segment has uniform convergence of the multiset on compact sets. Consequently
\[
 f_{\max}(u)
  \le \max\left(\mathscr R(w),\,\max_{w\le v'\le v}
                      \max(0,f_{\min}(v'+i\Im u))\right).             \tag{6}
\]

There is a nonempty open disk of endpoints where $f_{\max}(u)>\mathscr R(w)$ and $f_{\max}$ has a strict record **only at the endpoint** on the horizontal segment in (6), with fixed $w<v_0$. Here is one way to justify that choice without assuming unramified roots at the maximum. Choose $w$ above the starting coordinate for $v_0$, sufficiently close to $v_0$ so that $\mathscr R(w)<\mathscr R(v_0)$. Take a horizontal segment at a small imaginary perturbation avoiding the discrete exceptional set, ending at $v_0+i\eta$ where the strict inequality still holds. The maximum of its finitely many real analytic real parts takes values above $\mathscr R(w)$ for the first time along increasing records. On the compact segment one can split into finitely many intervals of fixed ordering and monotonicity by the zeros of differences and derivatives, treating identities separately. Choose an interior point of strictly increasing records with nonzero derivative. The same strict record property persists on a small disk by continuity on the earlier part and strictly positive horizontal derivative of the competing maximal branches near the endpoint. Branches with identical real parts along this horizontal line have the same positive derivative there. Shrink so the starting coordinate stays below $w$.

On this disk (6) forces $f_{\min}=f_{\max}$. Hence all $Q_j$ there differ only by imaginary constants from their common mean $Q$. The symmetric functions of $Q_j-Q$ are then constant on all of $\Pi$, by identity. By (5) they vanish at the left end. Thus the entire limit is a **single repeated function**
\[
                    q_j/s_n\longrightarrow Q(u)
           \quad\text{uniformly for the whole multiset on compacta}.  \tag{7}
\]
$Q$ is nonconstant, holomorphic, and satisfies the decay in (5).

## 3. Both growing disks exist

$\Re Q$ takes both signs. Otherwise a nonzero positive harmonic function on the left half-plane would decay uniformly as $O((1-v)^{-p})$ with $p>1$ as $v\to-\infty$. Schwarz–Harnack on this half-plane gives a lower bound $c/(1-v)$ along the horizontal ray from any interior point where the function is positive, by mapping to the disk. This applies also when $\Pi$ is the entire plane. The remaining possibility $\Re Q\equiv0$ is excluded by (5).

We give the argument that a growing disk for each sign has the necessary starting price. This is needed even though the first sign already gave (6). Fix either $h=\pm H$ and some $u_1$ with $f(u_1)=\Re(hQ(u_1))>0$. Take $v_L$ so far left that $H \mathscr R(v_L)<f(u_1)/8$. On the horizontal segment from $v_L+i\Im u_1$ to $u_1$ choose an interior strictly increasing record of $f$ above $f(u_1)/2$ and with positive derivative. A small rectangle there has $\partial_v f>c>0$, and along the preceding horizontal segments the previous maxima before the rectangle lie below the values on a smaller rectangle after a positive horizontal gap. This follows by the same elementary strict record argument as for (6). The rectangles can be taken so small that $Q,Q'$ are bounded away from zero and $f>0$ on them.

For all the paths from $v_L$ to these rectangles, the scaled $a$ derivative tends to zero uniformly. Indeed $\ell_n\le C(1-|x|)$ on compact subsets, and $(1-|x|)|\psi'(x)|\to0$ uniformly by the boundary-distance estimate of §1. We must allow the roots to pass through zeros of $Q$ on earlier portions. On a full step the new compact/exterior initial price at the next start, for the **same angle**, must not be replaced by the global $F$ at that later time. To avoid this replacement choose the initial $v_L$ also with $Q(v_L+i\Im u_1)\ne0$. Detour the horizontal paths around the finitely many zeros of $Q$ on the preceding compact segment through tiny fixed semicircles. The detours are placed where $|hQ|<f(u_1)/8$, so they do not affect the strict records. By shrinking the imaginary interval, the entire family of these paths from the starting line to the rectangles has $|Q|\ge c'>0$. This uses compactness and isolation of zeros. Thus (7) puts **all** roots on a common annulus $c_1s_n\le |q|\le C_1s_n$ throughout, with room on either side.

At the start of these paths the exterior annulus log price is at most $H s_n \mathscr R(v_L)+o(s_n)$ by (4) and the exterior launch calculation of §1, with outer radius $C_1s_n$. From here on use only this fixed exterior annulus. Its primitive oscillation costs $O(s_n)\sup|\partial_q Z_h|$. Gronwall along any initial portion adds $o(s_n)$ in log by the vanishing physical $a$ length. The primitive supplied at a root costs $s_n\max(0,\Re(hQ))+o(s_n)$ by (7). Thus the log initial cost of the smaller growing rectangle lies strictly below the growing values after a fixed horizontal gap, by a positive multiple of $s_n$.

Now (12)–(14) of NNT42-1 apply on a still smaller disk for each sign. Their derivation needs only the common annulus and the just established starting gap, $\sup|a'|=o(1)$, $\partial_v\Re(hM)\ge c s_n$ with $M=d^{-1}\sum q_j$, and (7). We obtain simple graphs there, $L=(Z_h)_q/Z_h=O(1/s_n)$, the exact differential relation
\[
       L_u+L D_h=a' V,\qquad D_h=(\partial_u Z_h)/Z_h,\qquad
              V=h^2+\frac1{4(q-a)^2},                                \tag{8}
\]
and the integer comparison (13) of that note with errors exponentially small relative to $|\Delta|$. These statements concern the actual two entries. No identification of the two growing disks is being made.

## 4. Arbitrary-order continuation of the separation comparison

Write $s=s_n$ for the rest of the proof. Join the two fixed smaller growing disks by a compact chain in $\Pi$ avoiding $\{Q Q'=0\}$, a discrete set. Enlarge the chain by a fixed positive buffer still avoiding that set. On it $|M|,|M'|\asymp s$ and every $|q_j-M|=o(s)$ uniformly. Use tubes $|q-M(u)|<c s$ with small fixed $c$, so that $q-a$ stays away from zero. All $q$ integrals below are on the straight segment in this disk. Cauchy derivatives in $u$ at fixed $q$ cost a fixed constant on a slightly smaller tube and slightly smaller neighborhood of the chain, since $M'=O(s)$. Any prescribed finite number of shrinkages is possible using the buffer, keeping the same final chain and a positive final tube radius independent of that number. Constants may depend on the number.

Define $L_0=0$ and recursively put, for each sign,
\[
 \begin{split}
 D_r(q,u)&=h(M'+a')
    +\frac1{2d}\,\frac{\partial_u\prod_j(q_j-a)}{\prod_j(q_j-a)}
    +\partial_u \left(\frac1d\sum_j\int_{q_j}^q L_r(w,u)\,dw\right),\\
 L_{r+1}(q,u)&=\frac{a'V(q,u)-\partial_u L_r(q,u)}{D_r(q,u)} .
 \end{split}                                                        \tag{9}
\]
All partial derivatives here are at fixed $q$. These expressions are defined analytically even where the roots ramify. Indeed the symmetric integral sums are single valued and locally bounded before differentiation, by the uniform tube and extension across isolated projection branch values. The product divided by $s^d$ is bounded above and away from zero. Induction gives, uniformly on the shrunk tubes for each fixed $r$,
\[
   D_r=hM'+O(1),\qquad L_r=O(s^{-1}),\qquad
           L_r=\frac{ha'}{M'}+O(s^{-2})\quad(r\ge1).                \tag{10}
\]
The integral sums are $O(1)$ before differentiation and hence afterwards on smaller tubes. The denominators in (9) have modulus $\gtrsim s$.

On the growing disk of the corresponding sign, the true $D_h$ satisfies the first line of (9) with $L$ in place of $L_r$, up to exponentially small error. This follows directly by summing the total derivatives of the root identities for $\log Z_h(q_j,u)$, and integrating $\partial_u L$ between $q_j$ and $q$. The terms $-L(q_j)q_j'$ are exactly the lower-end derivative terms in (9). Opposite signs of the identities give no derivative of a sign. The sine corrections are exponentially small with derivatives by Cauchy on the growing disk. Starting at $|L-L_0|=O(s^{-1})$, induction gives
\[
           L-L_r=O(s^{-r-1})\qquad\text{on that disk}.               \tag{11}
\]
Indeed an error of order $s^{-r-1}$ changes the first line of (9) by $O(s^{-r})$ using the $O(s)$ length and the interior Cauchy estimate. In the second line the derivative error is divided by a denominator of size $s$, and the change of its reciprocal costs $O(s^{-r-2})$. Use (8) for the exact recursion. The fixed final local disks and tubes needed for (11) are chosen before fixing $r$ by leaving an extra initial buffer inside the two growing rectangles.

Use the holomorphic symmetric comparison
\[
 \begin{split}
 T_{h,r}(q_j)&=q_j+\frac1{2h}\log\frac{q_j-a}{M-a}
                         -\frac1h\int_M^{q_j}L_r(w,u)\,dw,\\
 J_{h,r}&=d^{-2}\sum_{i,j}(T_{h,r}(q_i)-T_{h,r}(q_j))^2 .
 \end{split}
\]
The log is the one near one. These functions $J_{h,r}$ have modulus $O_r(s^2)$ on the same chain, independently of collisions. On the appropriate growing disk the integer comparison of NNT42-1 and (11) give
\[
              J_{h,r}=C_h(1+O_r(s^{-r-1})),\qquad
 C_h=d^{-2}\sum_{i,j}(i\pi n_{ij}/h)^2,\qquad c\le |C_h|\le Cs^2 .
\]
Here the error on an individual separation is $O_r(|q_i-q_j|s^{-r-1})$. The comparability to $|n_{ij}|$ and the common sign of the squared leading terms justify the relative error, as in NNT42-1.

Propagate $J_{h,r}/C_h-1$ from its own disk to the other through the **fixed** compact chain. Finitely many overlapping three-circle estimates give some exponent $\theta>0$ from the starting disk and $1-\theta$ from the global $O_r(s^2)$ bound. This $\theta$ depends only on the final chain, neighborhoods and disks, chosen independently of $r$. Choose $r$ so large that $-(r+1)\theta+2(1-\theta)<-1$ for both directions. Thus both $J_{h,r}/C_h$ are $1+o(1/s)$ on a common disk inside the positive growing region.

By (10) on that disk
\[
 T_{\pm H,r}(q_i)-T_{\pm H,r}(q_j)
    = (q_i-q_j)\left(1-\frac{a'}{M'}\ \pm\
                  \frac1{2H(M-a)}+o(s^{-1})\right).
\]
Summation of squares is again stable by the integer comparison for the positive entry. Therefore
\[
      s(J_{H,r}/J_{-H,r}-1)\longrightarrow \frac{2}{H Q(u)} .
\]
This nonconstant function cannot differ by $o(1)$ from the constant $s(C_H/C_{-H}-1)$. This proves the first bound of (1). The second follows at once by iteration of (2), since for every $\epsilon>0$ the envelope $s(t)$ is $O_\epsilon(e^{(1+\epsilon)t})$.

## 5. The critical restriction and the remaining gap

The use of $p>1$ occurs in forcing both signs in §3. With $0<p\le1$ a nonconstant $Q(u)=(1-u)^{-p}$ on $\Re u<1$, using the principal branch, obeys the same left envelope and has strictly positive real part everywhere. The repeated polynomial $(z-Q(u))^d$ gives the allowed limiting multiset in that comparison. It is not a physical field or even a proposed exact correspondence. It shows why an argument forcing a second sign just by nonconstancy on the limiting half-plane fails. No boundedness conclusion on the full collar follows from (1). In particular this calculation does not transfer through any missing terminal chart, rule out the accumulating-tie alternative of NNT42-1, or establish general N.
