# NCM23-4. Simultaneous initial costs at first hits of a prescribed large height

This is a stronger and simpler replacement for NCM23-3. It gives control along a common projected **first height** for any prescribed finite number of actual toroidal angular intersections. It leaves open control at a common opposite coordinate.

Use NPH-1,2,3 and the isolated-pair alternative of NMQ. Take any fixed finite list of the components $V_i$ at one cusp $e$, with their fixed positive unsigned intersections $m_i$. Choose $R$ sufficiently large in the first height, for all the corresponding large-coordinate charts. We use a fixed inner test radius $R_0<R-4$. For each $V_i$ choose one regular lift over the same ordinary $a_*$ with $|a_*|>2R$. This is possible by the co-polar fiber conclusion of NPH-2, using a small open patch near $x=1$, avoiding all the relevant countable critical values. Run a single planar Brownian motion in $a$ from $a_*$ until it reaches $R$ or $s$, $s\to\infty$, lifting simultaneously on all these components. They continue to this stop almost surely by NPH-2 and the initial large-height restriction. The $x$ and $a$ clocks are equivalent on the compact stopped annulus.

Let $E_s$ be the event of hitting $|a|=s$ first. Write $g=\log s$, $D=o(g)$ positive, and use the large annulus
\[
                         {\cal A}_s=\{R_0<|q|<10s e^D\}.
\]
For $h=\pm k/2$ let $P_h$ denote the actual weighted complementary period in bounded-sector frames near the focus, with the common short column $D_h$ regular there, as in NCM23-1. Let $c_i$ be the terminal opposite coordinate of the $i$th lift and $\eta_i$ its NPH logarithm. Then under the conditional law given $E_s$,
\[
 \begin{split}
       &\max_i|\eta_i|=O_{\Pr}(g),\qquad c_i\to e,\\
       &\log^+\|\partial_q P_h(\cdot,c_i)\|_{L^4({\cal A}_s)}
          \le \max(0,\sup_{r\le \tau_s}\Re(h a(r)))+o_{\Pr}(s)
                                  \quad\hbox{for every }i,h .         \tag{1}
 \end{split}
\]
Here $\tau_s$ denotes the first hit and $O_{\Pr}$ means bounded in probability at the stated scale. In particular every prescribed sufficiently large $s$ is attained by actual lifts from all these components with a common first height, with cost at most $(k/2+o(1))s$ in (1) and $|\eta_i|\le g^3$. The opposite coordinates need not agree.

## Actual marking and the early traverse

The event has probability $\log(|a_*|/R)/\log(s/R)$ by logarithmic stopping. The half-plane estimate of NPH-3 for each lifted $\log\zeta$ gives probability $\le C/L$ of $\sup|\eta_i|>L$ before the stop, with a larger constant covering bounded $L$, since the analytic unit relating these logarithms has bounded log on the large-$a$ charts. Dividing by $\Pr(E_s)$ proves the first bound of (1) even for the supremum along the path. Work with cutoff $g^3$ throughout, with loss $o(1/g)$ in unconditioned probability. The limiting approach of $c_i$ to $e$ at high $|a|$ is uniform by N152 on these components.

Start with one actual continued complementary frame for each initial point. Its weighted period is single valued in the large $q$ annulus. Its equation along the lifted motion is
\[
      d(\partial_q P_h(q,c_i))
            =\left(h^2+\frac1{4(q-c_i)^2}\right)P_h(q,c_i)\,dc_i .
\]
The difference between this continued column and a bounded-sector one consists of a common sign and $O(1+g^3)$ regular short multiples up to the logarithmic cutoff. The short column and derivative cost $\exp(O(\sqrt{s e^D}+\log s+D))$ on the test annulus, and at the actual moving root one has
\[
    \log^+|P_h(a,c_i)|\le \max(0,\Re(ha))+o(s).                         \tag{2}
\]
Indeed use both true moving equations of NCM23-1, the fixed nonzero $m_i$, their regular sine terms and the bound on the short coefficient in the continued frame. The $o(s)$ is uniform here. At the starting opposite point the complementary derivative has log cost $O(\sqrt{s e^D}+\log s+D)=o(s)$ by the ordinary compact rectangle estimate of NPH-4. No small global profile maximum near $e$ is assumed.

Fix $0<\theta<1/4$. Run first until $R$ or $s^\theta$. In N135 (3)–(5) take the time-dependent center on the actual root as in N169 §2 and take $\mu=s^{-\theta/2}$. The annular primitive constants are uniform for the large outer radius, by the outer-chord argument in NCM23-2. For each $i$ the expected clock of $a$ is $O(s^{2\theta})$ and that of $c_i$ is $O(1)$, since $c_i$ belongs to a fixed small disk throughout. Thus the expected drift bound and bracket are $O(s^\theta)$. Removing the weight costs $O(\mu s e^D)=o(s)$ for fixed $\theta$. At moving roots in this stage (2) is $o(s)$, so the log derivative norms at the intermediate hit are $o(s)$ outside probability $o(1/g)$. More explicitly use a tolerance $s^{(1+\theta)/2}$ in the martingale and drift bounds, then add the deterministic initial, forcing and weight costs. The estimate is taken before conditioning, and the exceptional probability remains negligible after dividing by $\Pr(E_s)$.

## The final traverse

From the first intermediate hit, stop at $s^{\theta^2}$ or $s$. Throughout this traverse the opposite coordinate stays within distance $\delta_s\to0$ of $e$ by N152, uniformly in the actual lifts. Conditional on the start of this traverse the expected clocks are $O(s^2)$ and $O(\delta_s^2)$. Now take
\[
                      \mu^2=\max(\delta_s,s^{-1/2})/s .
\]
The drift upper bound and bracket have expectation $o(s)$, uniformly in those starts, and the enlarged-annulus weight again costs $o(s)$. Thus outside probability $o(1)$ conditional on reaching the intermediate circle, the running analogue of (1) holds up to these stops by N135 (5) and (2). The ratio of the probability of reaching the intermediate circle to $\Pr(E_s)$ tends to $1/\theta$. It follows that for each fixed $\theta$ the error from this estimate is negligible under the desired final conditioning.

There remain trajectories reaching $s^{\theta^2}$ after $s^\theta$ and still hitting $s$ before $R$. Their conditional probability given $E_s$ is bounded above by
\[
  \frac{\log(s/R)}{\log(s^\theta/R)}
       \frac{\log(s^{\theta^2}/R)}{\log(s/R)}
                              \longrightarrow \theta
\]
by the strong Markov property and the planar annular formula. Let $\theta\downarrow0$ after the scale limit. This proves (1) in conditional probability, simultaneously for the fixed finite list. At the terminal point the bounded-sector change costs only the already estimated $O(1+g^3)$ short multiples outside negligible probability. The two-scale split avoids multiplying the unrestricted rate $\delta_s$ by $\log s$.

## Prescribed angular selection

For any fixed unit direction $\xi$ one can select the common point on $|a|=s$ so that $a/s\to\xi$ and the right side of (1) is at most
\[
                         s\max(0,\Re(h\xi))+o(s)
\]
for both signs. Indeed fix a small positive tolerance $\epsilon$. Under final conditioning, there is probability bounded below by a constant depending on $\epsilon$ that the path first reaches modulus $\epsilon s$, then follows a thin rescaled tube to a short final arc about $\xi$. From any point at that first modulus one may use an arc near the $\epsilon$ circle, then the outward target ray, keeping inside the $\epsilon$-enlargement of the prescribed directional bounds. The first-circle probability divided by $\Pr(E_s)$ tends to one, and the tube probability has a uniform positive lower bound by scaling and compactness. Thus (1) holds for some path of this kind at every large scale. Use successively smaller fixed tolerances in a diagonal choice. In particular one can achieve $o(s)$ log cost for both signs at a common height asymptotically in the imaginary direction.

## Unresolved step

The exponents in (2) are exactly those of the specified unit plane and its continued conjugate. An additional growing illumination changes this bound. The argument proves an actual conditional estimate, not a counting contradiction. It gives no control of the locations of the distinct $c_i$ relative to a common normal maximum and does not establish that any chosen point is near a global upper envelope. In NCM23-1 and NCM23-2 it is the opposite coordinate, rather than the first one, that must agree between histories. This is the remaining difference between the available initial-cost statement and that comparison.
