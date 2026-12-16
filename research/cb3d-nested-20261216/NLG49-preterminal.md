# NLG49-3. Coarse preterminal transfer of the full short maximum with summable loss

Assume the physical one-sheet finite expanding alternative of NNT42, with its two actual ovals, actual finite active degree $d\ge2$, and the polynomial pressure of NLS45-09. Use N287 coordinates and normalization. Write $x,y$ for physical coordinates, $X,Y$ for their disk values, and $f(x)=\max_i a_i(x)$ for the two actual short tests of N287 (logarithms, cutoff to zero in the outer region). Let $K_u$ be the filled union short compactum including $L$ for this common threshold, $\Omega_u$ its open exterior with the point at infinity. There are **no distant gates** in this proof. A first hit from the exterior before death is a genuine $f=u$ unless the path first hits $L$ itself.

Start at an ordinary fixed active point over a fixed small collar $0<t(X)<\delta$ with $t(Y)\ge\lambda t(X)$, $\lambda>1$. Use the true motion on its normalization until $\tau$, the first inner collar return or outer death of $X$. Over the open collar the finite proper correspondence does not lose a lift earlier. Fix $0<\varepsilon<1/2$. At large integer $n$ consider the event
\[
 E_n=\{\text{$f(x)$ hits $n$ before $\tau$, and up to that hit
                       $f(y)$ has never reached $(1-\varepsilon)n$}\}.
\]
There is a constant $c_*>0$ such that
\[
          \sum_n \Pr\{E_n,\ |y_{\rm hit}|\le c_* n\}<\infty.        \tag{1}
\]
The constant may depend on the true frequency and $\varepsilon$, but the assertion is from each fixed ordinary active start. Unlike a pure eventual-decision comparison it retains the opposite history **before** an ordinary death. It loses a fixed fraction of a threshold. The statement of (1) imposes no integrable first moment on the survivors.

## 1. The terminal diagonal and high physical positions

Let $\psi$ be the inverse disk chart. On this collar $(\psi(X)-\psi(Y))Y$ is bounded, holomorphic and nonzero, the last assertion by expansion and univalence. Hence its negative logarithm in absolute value plus a constant is positive harmonic. By Fatou, $\log^-(|x_\tau-y_\tau|)$ is integrable. Both physical limits exist by the ordinary stopped marginal motions of N287.

If $D=|x-y|<l$ at any stopped point with $l$ small, both physical distances to $L$ are $\le C l$. Indeed $X,Y$ have a fixed positive lower bound on their pseudohyperbolic separation, by the active inequality. Schwarz–Pick on a physical disk of radius $\operatorname{dist}(x,L)$ about $x$, and the analogous disk about $y$, give the assertion. Each continued projected Brownian motion, in its own clock, starting at such a point has probability $\le C l^\gamma$ of traveling a distance $\sqrt l$ before hitting $L$, by the annular loop estimate for a continuum of fixed positive diameter. Stopping at $\tau$ can only reduce this probability. Apply the estimate on first entering $D\le l$ and use the terminal integral just proved. For **each** fixed $\gamma_0>0$ this gives
\[
              \sum_n\Pr\{\inf_{[0,\tau)}D<e^{-\gamma_0 n}\}<\infty.
                                                                  \tag{2}
\]
This is where strict uniform expansion of the true charts is useful. No arbitrary unpriced approach to the diagonal has been assigned this estimate.

The polynomial pressure at every fixed exterior anchor gives constants $A<\infty$, $a>0$ such that
\[
              \sup_{K_u} g_D\le A e^{-a u},
             \qquad 0\le g_D-g_{\Omega_u}\le A e^{-a u}
                               \quad\hbox{on }\Omega_u .           \tag{3}
\]
Here $g_D=-\log|X|$, extended by zero on $L$. For the full $1\le |T|\le2$ short annulus transport the NLS45-09 bound from its fixed remote circle by the bounded exterior rectangle of N353, adding the bounded plane and sine terms on those tests. On a physical path to the terminal low position the length from a fixed chart level is $O(1+\sqrt{\log(1/g_D)})$ by N353 §1, so the extra log cost is absorbed by the polynomial bound. This includes both turns. The high set is thus in the first bound of (3), and so is its filling by the maximum principle. The difference of the two Green functions extends harmonically over infinity and has the stated boundary bounds. In particular ordinary fixed starts are in both exterior domains for large $n$.

## 2. Extremely short terminal pieces outside a summable exceptional set

Use $v=(1-\varepsilon)n$ and choose fixed constants
\[
       0<\gamma_0\ll\gamma_1\ll\gamma_2\ll\min(a,\varepsilon,1).
\]
The ratios can be taken arbitrarily large in the indicated order. In particular take $\gamma_1>20\gamma_0,\ \gamma_2>40\gamma_1$, and finally take $\gamma_2$ sufficiently small. Set $u_j=e^{-\gamma_j n}$. On $E_n$ let $x,y$ refer to the positions at the hit. Draw a radial physical leg to $x$ in the exterior of $K_n$, using its disk parameter with the pole at zero. Call the point at disk depth $1-r=u_2$ on this leg $x_0$, and the subsequent short leg $\Lambda$. Then, off events with summable probabilities,
\[
 \operatorname{length}\Lambda\le u_2^{1/4},\qquad
                 \operatorname{dist}(x,L)\le u_2^{1/4}.             \tag{4}
\]
For $|y|\le1$ draw either of the two bent legs to $y$ in $\Omega_v$ as in NLG37-low, starting on physical modulus 2. On both choices the portion with $1-r\le u_1$ has length at most $u_1^{1/4}$, with zero length if absent, again outside summable exceptional events.

Here are details on the probabilities. The $x$ hit angle has bounded density by completion of the projected marginal up to its exit from $\Omega_n$ from the fixed ordinary start. The disk starting point stays in a fixed compact disk by (3). In every exterior chart used here the inverse map $\Phi$ has uniformly bounded image area on the fixed outer collar, by univalence and N287 compactness. Thus
$\int(\int_{1-u}^1 |\Phi'(r\xi)|\,dr)^2d\ell\le C u$.
At a stopped interior position with $1-r\le u$ one may append its marginal disk exit. Conditionally with probability at least a fixed constant its exit angle differs from the stopped argument by $\le1-r$. On this event derivatives on any of the remaining bent terminal pieces down to depth $u$ are comparable to the derivatives at the same radii on that completed radius, by Koebe distortion as in NLR37-1 §2. This gives the same $C u$ squared-length expectation bound on $E_n$. This use is legitimate at the hit because on $E_n$ the $y$ motion has stayed in $\Omega_v$, and one can first stop at the earlier of all indicated exits. For the second part of (4), $1-|X|\le A e^{-a n}$ by (3). Use the same completion in $D$ itself and $\operatorname{dist}(x,L)\le C(1-|X|)|\psi'(X)|$ by conformal radius and the quarter theorem, or apply the quarter theorem to the direct disk map on the physical disk about $x$. The product on the right is bounded by a constant times the radial length on the completed angle from depth $2A e^{-a n}$ onward by distortion on one subinterval. Markov's inequality gives summable losses in (4) and the $y$ estimate. At a genuine boundary hit the radial interpretation follows from ordinary harmonic measure, finite length on a.e. radius and the uniqueness of the physical limit at the actual contact, as in N289.

By (3), $x_0$ belongs to $\Omega_v$, with disk depth there comparable to $u_2$. In fact it has $g_D(x_0)=-\log(1-u_2)+O(e^{-a n})$, and $g_D> A e^{-a v}$ excludes $K_v$. In $\Omega_v$ draw the usual increasing-separation pair of bent legs ending at $x_0,y$. Write $\Lambda_y$ for its complete $y$ leg, beginning at $b$ of physical modulus 2. Throughout its part at depth $\ge u_1$ all positions are at physical distance $\ge c u_1^2$ from $L$. To verify the lower bound, for an exterior inverse map $\Phi$ and an evaluation point $w$ choose $p\in L$ at distance at least half the diameter of $L$ from $\Phi(w)$. Apply ordinary distortion to $1/(\Phi-p)$, univalent in the whole disk and with derivative at zero bounded below uniformly by the capacity bounds. This gives $|\Phi'(w)|\ge c(1-|w|)$ and the quarter theorem on a local disk gives the claimed distance, with a uniform constant for the radii here bounded below. The leg starts at a radius bounded below because the capacities are bounded below. Its remaining part stays within $u_1^{1/4}$ of $y$. Combining (2), (4) and the chosen scales, every point of $\Lambda$ thus has distance at least $c u_1^2$ from every point of $\Lambda_y$, and the entire length of $\Lambda_y$ is $O(1+n)$ by integrating $C/(1-r)$ on its earlier part.

## 3. One lower-threshold rectangle

We claim for the genuine two determinations, both short signs and every $z\in\Lambda_y$,
\[
                    |Z_i(x_0,z)|\le \exp(v+C\gamma_2 n+o(n)).
                                                                    \tag{5}
\]
Use the product of the bent leg ending at $x_0$ in $\Omega_v$ and the **prefix** of $\Lambda_y$ ending at $z$. The paths avoid one another by the bending in NLG37-low §2. Their initial anchors have physical modulus 2, the opposite points have uniformly positive separation from the other anchor, and the initial traces on the two legs are at most $C e^v$ by the definition of $K_v$, N287 and exchange. Here the fixed physical portion outside the short cutoff uses compactness and bounded values also at the remote starts. We detail a uniform kernel estimate, since a bound on the hyperbolic length all the way to $y$ would not suffice.

Use the exact Riemann formula in NLG37-low (5), with terminal pair $(x_0,z)$ and the kernel transported backwards from the terminal corners. Along a running leg the cross ratio is $\theta=P/Q$ there. $|Q|\asymp D'=|x_0-z|$ on the single leg with the opposite argument held at its initial anchor. The initial regular portion of each backwards continuation may be taken to be a small radial fraction of the terminal disk depth, shortened to the start if needed. Indeed during that fraction the physical displacement is $\le c_1 D'$ for fixed small $c_1$, by distortion and separation from the opposite terminal parameter by a fixed fraction of the disk depth. The latter follows from the increasing-separation geometry for the **whole original pair of paths** at every pair of parameters, including the truncated endpoint. In fact the chart gap is at least
$c(|r-r'|+\min(r,r')(1-\min(r,r')))$, from the two opposite bends and the relative terminal parameter gap explained next. For clarity if the two original terminal radii are both interior and angles coincide, the bound at that pair requires a relative radial gap. Here $x_0$ has depth $\asymp u_2$. If $y$ is shallower than half that depth or deeper than twice it the gap is automatic. If depths are comparable, the last segment of the $y$ leg is short and $|x_0-y|\ge u_0/2$ while $\operatorname{dist}(x_0,K_v)\le 2u_2^{1/4}$ by (4) and $L\subset K_v$. Distortion therefore excludes a small relative chart gap. The two remaining radial distances increase the angular separation on going back along either path, giving the displayed inequality on their product. When $z$ is at depth below $u_1$, extend its regular part backwards to depth $u_1$ if longer: the whole displacement there is $\le u_1^{1/4}$ and $D'\ge u_0/2$, since this is the final part at $y$. Thus in all regular parts $\theta$ stays in the regular disk and the total kernel variation there is bounded, by the length over $D'$ estimate of NLG37-low (6). A leg ending close to its start can be entirely regular.

The rest of the two paths has total metric length $\int |dr|/(r(1-r))\le C(1+\gamma_2 n)$. Away from those terminal fractions, the distances to each relevant endpoint, and to the opposite anchor, bound $r(1-r)|\Phi'|$ from below up to constants by distortion and the parameter separation. Thus $|d\log\theta|+|d\log(1-\theta)|$ costs at most a constant times this metric, as in NLG37-low (7). The continued Fuchsian system for $F_0,\theta F_0'$ costs $\exp(C(1+\gamma_2 n))$. For the higher terms use the continued integral identity of NLD38-4, $D'\sup|\theta|\le C$, $D'\int |d\theta|\le C(1+\gamma_2 n)$, $|Q|\le C D'$ and the factorial denominators. These estimates give the same exponential bound on the full kernel and its integrated variation, with enlarged absolute constants depending on the fixed geometry and frequency. In particular no cost depending on an unknown final log depth occurs. Applying the formula proves (5). This calculation concerns $Z_i=\sqrt{x-y}\,U_i$, retaining the inverse-square term.

## 4. Contradiction on the final rectangle

Choose the short sign $i$ attaining $e^n$ at $x$ and the genuine determination giving the actual zero at $(x,y)$. At $x_0$ all its exterior short anchors cost at most $C e^v$. Along $\Lambda$ they are at most $C e^n$. The mixed equation on $\Lambda$ times a fixed connecting path in the test annulus, allowing an extra turn to realize the maximizing mark, gives
\[
                    |Z_i(x,b)|\ge (1-o(1))e^n.                    \tag{6}
\]
Indeed the multiplier is bounded and the two earlier endpoint values cost $O(e^v)$, while the integral costs $O(e^n u_2^{1/4})$. This is NLG37-low (4) with the present genuine lower starting threshold.

On $\Lambda\times\Lambda_y$ the bounded-in-terms-of-$n$ multiplier now costs $C u_1^{-4}$ and its integrated norm is at most $C(1+n)u_2^{1/4}u_1^{-4}=o(1)$. The two initial traces are bounded by $C e^n$ and (5), respectively. For $C\gamma_2<\varepsilon/2$, the latter is $o(e^n)$. The rectangular Volterra identity and absorption give a supremum $O(e^n)$ and
\[
                  Z_i(x,y)=Z_i(x,b)+o(e^n),
\]
contradicting (6) and the genuine zero. This treats $|y|\le1$.

For $1<|y|\le c_* n$ join a modulus-2 anchor to $y$ in the physical exterior $|z|\ge1$, with length $O(1+|y|)$ on either turn. The position $x_0$ has $g_D(x_0)\asymp u_2$. The fixed-anchor exterior transport estimate N353 §1, N355 §1 for the weighted cosine gives a log upper bound $C(1+\gamma_2 n)+C(1+\gamma_2 n)^{1/4}\sqrt{1+c_* n}$ on this path. The exact plane contributes at most $(k/2)c_* n+O(\log n)$ in log, and the sine error $O(1+\sqrt n+\log n)$. On choosing $c_*>0$ sufficiently small and shrinking $\gamma_2$ as needed the total bound is $o(e^n)$ in modulus. Here the multiplier on the final product is uniformly bounded. The preceding short-rectangle argument applies and proves (1).

This proof is specific to the physical finite expanding alternative through polynomial pressure, the compact exterior growth estimates and the true determinations on the product. In R998 the additional entire belt cannot be included in the compact-source remainder of those antecedents (NRY47-6 §2). The proof does not show that a large ordinary survivor is impossible.
