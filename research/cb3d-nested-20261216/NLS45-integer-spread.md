# NLS45-01. Many different imaginary offsets are compulsory at successful opposite gates

Use NDT44-07,08 with every actual low chain of fixed finite length between two pole-bearing inputs. Keep their notation $T_j$, $B_j=b_m(T_j)$, $S=S_{j+1}$, $n=\log S$, fixed geometric ratio $M$, and successful signed comparisons. Localize on the proposed common nonlattice event. In particular $B_j/n\to\infty$, $B_j/S\to0$. All statements below concern the two **actual** high positions $A,C$ and low endpoints $a,c$, with the marks still outside the fixed exterior circle and coherent signs. We claim the support carrying the exponential accuracy cannot be explained by boundedly many integer choices, even far from subsequent failures.

## 1. Ordinary conditional estimate

At any sufficiently late $T_j$ on that event take the sign $\sigma$ opposite to the current winner. Along the ordinary trial of NDT44-07 continue
\[
   Z=\sigma k(A+a-C-c)+\log(A-a)-\log(C-c)-\log\tau,\qquad
                         \tau=(-1)^{m-1} .
\]
Choose any fixed initial logarithms. Winding on the lifted path is retained. The initial position $Z_0$ satisfies
\[
         \operatorname{dist}(Z_0,2\pi i\mathbb Z)\ge e^{-K n}.
\]
Indeed $|\tau(C-c)(e^{Z_0}-1)|$ is bounded below there and $|C|\le S^{1+\varepsilon}$ in the buffers. At a successful $\sigma$-gate the integer $l$ is unique with $|Z-2\pi i l|\le e^{-\kappa B_j}$ by (2) of NDT44-07, for a fixed $\kappa>0$ small enough.

For an arbitrary list $I$ of $r\ge1$ integers known at $T_j$, the conditional probability of such a success with $l\in I$ is at most
\[
      \frac{K}{B_j}\left[n+r\left(1+\log^+(S/r)\right)\right] .       \tag{1}
\]
This holds for the ordinary motion and up to a fixed factor for the $G$ transform of that note. To prove it, $Z-Z_0$ is a complex conformal local martingale in the ordinary clock. Its real part has absolute value $\le K S$ on the stopped trial. By equality of the brackets after localization, $\mathbb E|Z-Z_0|^2\le K' S^2$, also at all earlier localized stops. Thus $\log^+(1+|Z-Z_0|)$ is uniformly integrable there and limiting branch windings are legitimate. For each $l$ use subharmonic sampling (first truncate below) on
\[
                         \log \frac{|Z-2\pi i l|}{|Z_0-2\pi i l|}.
\]
The contribution of its negative part on a success with this particular integer is at least $\kappa B_j-K n$. Sum over $I$. The total expected positive part is at most
\[
        \sum_{l\in I}\log\left(1+\frac{K S}{|Z_0-2\pi i l|}\right)
          \le C n+C r(1+\log^+(S/r)).
\]
The closest integer costs $O(n)$, the next distances are bounded below by a constant times their rank, and the log factorial estimate gives the bound. This proves (1). In particular a list of size $o(B_j/(1+\log(S/B_j)))$ captures asymptotically zero ordinary probability of this opposite successful sign, whose probability itself is bounded below.

The winding uncertainty needed to interpret (1) in physical coordinates is tight. For each high projection the initial modulus is $\ge S/(2M)$ and the initial real part has modulus $\le S/M$. Its ordinary motion is stopped before leaving $|\Re q|\le S$. For any large $L$ the chance of moving by $L S$ before that exit is arbitrarily small uniformly as $L\to\infty$ by the strip bound. For initial moduli above $2 L S$ this already keeps the logarithmic change bounded except with small probability. Otherwise the planar logarithmic annulus formula, stopping at outer radius $4 L S$, bounds the probability of entering radius $\delta S$ by $O_{M,L}(1/|\log\delta|)$. Before either cutoff the logarithmic real increment is $O_{M,L,\delta}(1)$, and hence the imaginary increment is tight by the bracket argument. The bounded low displacements change the logs by $O(1)$ since the exterior cutoff exceeds twice the low-coordinate bound. All estimates apply at earlier stops and under the bounded terminal density of the $G$ transform. Consequently even any prescribed interval of length $o(B_j/(1+\log(S/B_j)))$ for the physical $\Im(A-C)$ at that opposite arrival captures asymptotically zero probability there. First truncate winding at a large constant, and then let the constant tend to infinity.

## 2. A full last-depth excursion on successive sign changes

There is a stronger pathwise conclusion for successive changes of the winning sign, grouping together intervening signed successes. Partition the trials consecutively, starting a block at a successful contact $T_j$. End the block at the first subsequent successful contact of the opposite sign, or at an earlier failed trial. After that, start at the next available successful contact (at an opposite success start there). On the common event all sufficiently late blocks end by opposite success, and for some $c>0$ infinitely many of these blocks satisfy
\[
    |\Im(A-C)_{\rm end}-\Im(A-C)_{T_j}|\ge c B_j.                    \tag{2}
\]
The intervening record is not required to be on the same integer.

Here are the conditional estimates. From any successful contact at a large index, the ordinary chance of a successful next trial with the *same* sign is at most $0.6$. Indeed on that event the signed real part of $A$ at the next stop is at least $S-K\log S$, on the remaining part at least $-S$, and its initial signed value is at most $S/M$. Use its stopped martingale property. At each trial cap the density under the $G$ transform is bounded by $1+\varepsilon+o(1)$ as in NDT44-07 §3. Thus the number $L$ of trials in a block has a uniform geometric tail under both laws. In particular the starting indices of the blocks on a surviving path with only finitely many failures grow at most linearly in block number almost surely. This follows by iterating a uniform conditional exponential-moment bound and using the summable upper-tail estimate at a sufficiently large linear threshold. One may start at any fixed late success and stop the block scheme at its first failure for this last assertion, then use countably many restarts.

Throughout the block continue the single logarithm $Z$ chosen at the beginning for the desired opposite sign. Its initial separation from the lattice is as before, and $|Z_{\rm end}-2\pi i l|\le e^{-\kappa B_j}$ at every opposite success by monotonicity of depths. At its stop the ordinary probability that both high moduli are $\le S^{1/2}$ is $\le K_0/n$. For each trial apply to one tag in that trial the strip map
\[
                 w=\tan(\pi q/(4 S_{\rm next}))
\]
taking $|\Re q|< S_{\rm next}$ to the disk. Its starting modulus is bounded below in terms of $M$ since $|q|\ge S_{\rm next}/(2M)$. The circle $|q|=S^{1/2}$ maps inside $|w|\le C S^{-1/2}$. Optional sampling of $-\log|w|$ gives the bound per trial. Sum with the geometric tail for reaching each trial. At all other block stops the terminal $G$ density relative to ordinary starts is bounded below by a fixed constant, using $G_{\rm start}=O(n)$. The likelihood formula holds by summing over the finite trial of termination.

We record the estimates for log sampling over a block. For the actual completed block and also for all earlier localized stops, putting $D=|Z-Z_0|$,
\[
        {\bf E}_{\rm ord}\!\left[1_E\log(1+D)\right]
                       \le C n\,\Pr_{\rm ord}(E)+C                 \tag{3}
\]
for every event $E$. Indeed the high moduli are bounded by $\exp(C(n+L))$ by the successive radial caps, and the real log changes are $O(n+L)$. The imaginary increments of the logarithms have uniformly bounded logarithmic moment, including the running maxima. For any trial the log argument of $w$ reaches absolute increment $u$ with probability $\le C_M/u$. In the left half-plane $\log w$ starts within bounded real distance of its boundary. For planar Brownian motion the probability of reaching imaginary displacement $u$ before the boundary is at most twice the probability of exiting with absolute imaginary displacement at least $u$, by the strong Markov property at the first such hit. Use the half-plane Poisson kernel. The difference $\arg q-\arg w$ has bounded determination since $q$ and $w$ have real and imaginary parts with the same signs in each quadrant, and $q/w$ is regular nonzero at zero. The low offsets change either log argument by a bounded amount in the fixed exterior. For a block, assign trial number $r$ the share $c_1 u/r^2$ of the angular budget with sum $u$. The geometric reach probabilities and the union bound give the same $O_M(1/u)$ angular tail for the whole block. This proof gives uniform integrability of the positive log costs by the geometric and angular tails, and proves (3). In particular subharmonic sampling of the log ratios of §1 is valid over the block.

Let $R=\epsilon_0 B_j$ with small fixed $\epsilon_0>0$, and take the list of integers within $2R$ vertically of $Z_0$. It has $O(R)$ elements. On $D\le R$ its total positive log cost is $\le C(n+R)$ by the rank estimate with $R$ replacing $K S$. On $D>R$ the total cost in expectation is at most
\[
                    C n+C R(1+n\,\Pr_{\rm ord}(D>R))
\]
by (3), with the possibly very close initial integer charged separately. The total expected negative part on an opposite success with $D\le R$ is at least $(\kappa B_j-Kn)$ times its probability. Thus for $\epsilon_0$ sufficiently small, either the ordinary probability of a failed block plus the probability of a large displacement on an opposite success with a high modulus above $S^{1/2}$ is at least $1/n$, or these bounds contradict each other: in the latter case $\Pr_{\rm ord}(D>R)\le(K_0+1)/n$ and the small-displacement opposite successes have probability tending to one. More precisely the same contradiction results if *only* failures above that high cutoff and large opposite successes above it have combined probability $<1/n$, by the small-modulus estimate already given. Hence this combined event has conditional $G$ probability at least $c_2/n$.

The real increments of $Z$ at two successful endpoints are $O(n+L)$ by alignment, and the log arguments have the just-proved $O(1/u)$ tail also under $G$ by the one-trial upper densities and geometric reach probabilities. Thus removal of $L>c_3 R$ and of log-argument changes $>R/4$ costs $o(1/n)$ for small fixed $c_3>0$ since $B_j/n\to\infty$. Each remaining large success yields (2), with a fixed smaller constant. The sum of the lower bounds $c_2/(2n)$ over the disjoint late blocks is infinite on the common event by the linear index bound. Conditional Borel–Cantelli forces infinitely many such successes or failed blocks there. The latter are eventually absent by NDT44-07, proving (2).

This result rules out a bounded or slowly changing imaginary offset as a way of realizing the residual common path. It is not a contradiction: the scale $B_j$ is still $o(S_j)$, and a successful opposite contact need not immediately follow the preceding one.