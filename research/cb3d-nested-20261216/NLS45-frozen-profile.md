# NLS45-03. Frozen opposite test profiles on growing high disks at a nonlattice gate

Keep the finite low chain and the actual conditional starts $T_j$ of NDT44-07. Put $S=S_j$, $b=B_j$, $b_-=B_{j-1}$ and denote by $\sigma$ the winning sign at $T_j$. Let $U,\widetilde U$ be the two-entry true *weighted* endpoint fields (including the planes) in signed coordinates, $a,c$ the low endpoints and $A,C$ their high arguments at the start. Thus
\[
                         U(a,A)=\widetilde U(c,C)=0 .
\]
Normalize the low incidence factors as in N347, so the endpoint free input variations cancel upon subtracting $\theta$ times the last from the first, where $\theta\ne0$ is fixed on a chart. True sign determinations are retained. Then for a fixed sufficiently small $\delta>0$ put $r=\delta b_-$. There is a holomorphic function $s$ on $|z|\le 2r$ satisfying
\[
 s(0)=0,\qquad \sup|s(z)-z|\le O(r/S)+O(e^{-\kappa b_-}),\qquad
 U_\sigma(a,A+z)=\theta\widetilde U_\sigma(c,C+s(z)).              \tag{1}
\]
Moreover for some fixed $\gamma>0$,
\[
 \sup_{|z|\le r/4}
 \left|U_{-\sigma}(a,A+z)-\theta\widetilde U_{-\sigma}(c,C+s(z))\right|
                              \le e^{-\gamma b} L_{-\sigma}.         \tag{2}
\]
These hold eventually at the actual tilted starts on the proposed nonlattice event. In particular $r/\log S\to\infty$, $r/S\to0$. The suppressed factor in (2) uses the **current** final low depth $b$.

The price $L_i$ is measured at the start, separately for each sign. Here are precise sufficient choices. Take the maximum of one, the norms of the low memories on fixed buffered endpoint and edge test neighborhoods as in NCY43-08, and the absolute values of all low anchors there. Adjoin the moduli of the endpoint planes including their weights at $A,C$ and the two exterior derivative norms
\[
 \left\|\partial_t\big[U_i(a,t)-s_0\sqrt{t-a}\exp(i h(t+a))\big]\right\|,
 \quad
 \left\|\partial_t\big[\widetilde U_i(c,t)-s_1\sqrt{t-c}\exp(i h(t+c))\big]\right\|,
                                                                         \tag{3}
\]
where $i=\pm1$ is a **real sign**, $h=k/2$, and $s_0,s_1$ are the chosen fixed plane coefficients. Use buffered area norms on the whole exterior double turn, with fixed inner radius large enough and with outer radius $4S^{1+\varepsilon}$ as in NDT44-07 (take the previous price estimate on the corresponding slightly enlarged annulus). Fixed low anchors are taken inside this annulus with a fixed margin. The lower sign in (2) does not include a generic $e^{h S}$ bound when its actual state is smaller. The norms of the pole derivatives in (3) are of the true scattered terms, whose mixed equation is the same as that of the weighted total fields. They include all sine corrections. Passing from the cosine anchor to this anchor adds bounded analytic terms on fixed neighborhoods, with fixed determinations. Norms and buffers can be changed by the fixed reductions of the earlier estimates.

## 1. Signed inverse

At $T_j$, the previous signed comparison of NDT44-07 gives exterior derivative errors bounded by $e^{h S-\kappa_0 b_-}$ for some fixed $\kappa_0>0$ on the winning sign. The sine derivative costs $O(S^{(1+\varepsilon)/2})$ in the logarithm by the compact physical source and is absorbed. Every low memory has the same saving. Write $K_A=s_0\sqrt{A-a}\exp(\sigma h(A+a))$ and similarly $K_C$. Both moduli are between $e^{h S}S^{-K}$ and $e^{h S}S^K$. The low transfer and integration of the derivative to the fixed anchors say $K_A/(\theta K_C)=1+O(e^{-\kappa_1 b_-})$ with smaller $\kappa_1>0$. This is the unsquared identity with the actual determination, before the use of $\tau$ in NDT44-07. In particular $L_\sigma\le e^{hS}S^K$ after a harmless power loss.

For $|z|,|w|\le4r$ the two normalized winning profiles are
\[
 \begin{split}
 U_\sigma(a,A+z)/K_A
    &= (1+z/(A-a))^{1/2}e^{\sigma h z}-1+O(e^{-\kappa_2 b_-}),\\
 \widetilde U_\sigma(c,C+w)/K_C
    &= (1+w/(C-c))^{1/2}e^{\sigma h w}-1+O(e^{-\kappa_2 b_-}).
 \end{split}
\]
These follow by integration from the two actual zeros and $b_-\gg\log S$. The errors have the same derivative bound on smaller disks. Choose $\delta$ small enough that the cost $e^{4 h r}$ and its square do not consume the savings. For each $|z|\le2r$ the implicit equation in $w$ has exactly one solution with $|w-z|<\rho$ for fixed small $\rho>0$, by comparing on that circle after division by $e^{\sigma h z}$ with $e^{\sigma h(w-z)}-1$. The error is $O(r/S)+O(e^{-\kappa b_-})$ after reducing $\kappa$. This proves the graph, the estimate in (1), and uniqueness on the moving tube by Rouché and local inversion. The center is the actual zero. Uniformly on this tube the inverse error for a perturbed equality is bounded by the absolute error times $C e^{2 h r}/|K_A|$, as follows by the same comparison, reducing $\rho$ once and using the derivative bound.

## 2. Ordinary continuation to a test circle

Start the ordinary trial at $T_j$ and stop earlier when $|A'-A|=r$ or $|C'-C|=2r$, where primes denote positions, not derivatives. Include the original failure stops and the clock and displacement cutoffs of NDT44-08 §1. Both earlier high circles are outside the lower high cutoff and well inside the upper radial cutoff. Prior to the new high displacements, log heights have changed by $O(r/S)$ at most. On the common event the conditional *ordinary* probability of earlier trial loss is $o(1)$: a loss prior to either displacement is a failed trial and the $G$ density there is bounded below by a fixed positive constant. Use NDT44-07 (3). Clock and displacement losses cost $o(1)$ separately.

At all these times the true field at the moving marks is zero. On the motion with square roots of low clocks bounded by $e^{-b/4}$, the following comparison holds outside a conditional ordinary event of probability $o(1)$, simultaneously on the prefix for both signs:
\[
    |U_i(a,A')-\theta\widetilde U_i(c,C')|
                                   \le e^{-\gamma_0 b}L_i .        \tag{4}
\]
The low positions on the left are frozen at the start. Here is a detailed check. In the exterior use the two anchor derivatives in (3) as the state variables. Their differential is $V$ times the respective true scattered primitive times the low differential, with $V=h^2+1/[4(t-a)^2]$ or the version at $c$. The primitive is determined by its moving value, the negative of the weighted plane at the high zero, and integration in the test annulus. Thus until a change by $e^{-b/10}L_i$ in the derivative state, its integrand norm on the working annulus is at most $S^{K'} e^{4 h r}L_i$. For the integration estimate one may use the unweighted fixed-annulus proof of NCY43-06 §3: an area norm of a holomorphic derivative controls integration from an interior point by a polynomial in the radius in area norm, including points near the edges. Equivalently integrate first on buffered interior arcs, then along the remaining radial portions using Cauchy–Schwarz and area integration. The exterior double turn has bounded angular length. The same bound holds for the low fixed inputs at both ends. Infer the other inputs by the exact low chain equations with all low memories stopped at the analogous change. Their increments have the same polynomial-exponential bound on fixed buffered spaces by the analytic kernels. The ordinary stopped square estimates therefore cost at most $S^{K''} e^{8hr-b/2+b/5}$ per sign. This is $o(1)$ for sufficiently small fixed $\delta$, since $b_-\le b$ and $b_-\gg\log S$. Signs in (3) are fixed because these exterior paths are inside the high displacement disks.

Subtract the current actual mark identity from the evaluation at the same high position with the low input frozen. The exterior derivative change integrated from the anchor costs at most $S^{K''}e^{-b/10}L_i$. The plane changes cost at most $S^{K''}e^{4hr-b/2}L_i$ by low displacements. The remaining free anchor increments cancel in the difference of the two ends up to the low memory changes and fixed analytic low-coordinate increments with their evaluation errors. These are bounded by $S^{K''}e^{-b/10}L_i$ since the initial memories are in the price, and the true low edge equations were retained. This proves (4) with smaller $\gamma_0$.

By (1), (4) and the smallness of $\delta$ the actual moving pair satisfies
\[
                     C'-C=s(A'-A)+O(e^{-\gamma_1 b})
\]
until this stopping outside the indicated exceptions. Indeed the discrepancy is initially zero, and the moving tube boundary cannot be reached by the inverse estimate. Thus the second displacement cannot be first. In the other sign the derivative of the frozen field on the tube is at most $S^{K''}e^{4 h r} L_{-\sigma}$ by (3) and the buffered evaluation. After decreasing $\delta$ again, substitution in (4) gives (2) with exponent $\gamma_2>0$ *along the ordinary projected $A$ motion up to its test circle*, with probability tending to one.

## 3. Disk statement

For the holomorphic residual on the left of (2), a point of modulus above twice the last bound in $|z|\le r/4$ would have a strict superlevel component crossing to $|z|=r$ by the maximum principle (use a slightly smaller radius if needed). A planar Brownian motion from zero has a uniform positive probability of hitting it before leaving the disk, by a loop in an intermediate annulus. The ordinary $A$ process completed after earlier stops is such a motion. Since earlier loss and failure of the residual estimate both have probability $o(1)$ at these starts, this is impossible for all late $j$. Reducing the exponent proves (2).

Thus even the decaying entry has to agree as a *profile*, to a saving on the current depth scale in its own price. The price can include large historical memories. The two frozen profiles need not be small on their entire exterior or identical in the sense used in N347.