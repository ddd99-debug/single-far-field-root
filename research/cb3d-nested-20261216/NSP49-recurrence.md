# NSP49-04. Recurrence on the original clocks must admit arbitrarily long separations or lose the pressure scale

Work on the first unpriced step and a fixed eligible representation of NSP49-01. Use the input hyperbolic clock $T$ and
\[
             A(T)=\int_0^T(1-\rho^2)_+\,dt .
\]
The clock may be started on any fixed admissible final chart. On the event under consideration $A$ diverges by NPR47-08. For a fixed offset $0\le \gamma<1$ put $T_j=\inf\{T:A(T)\ge j+\gamma\}$. For $R_0>0,\eta>0$ let $I_j$ indicate that the true frozen multiplier from NSP49-01, normalized as there at $T_j$, has primitive oscillation
\[
            \sup_{d(v,i)\le R_0}|H_j(v)-H_j(i)|\ge\eta .             \tag{1}
\]
The test uses just the actual current normalized diagram and its independent output data. Arbitrary initial values may be used when a prescribed buffered element is not yet available.

Then almost surely on this event,
\[
 \sup_{L\in\mathbb N}\limsup_{J\to\infty}
          \frac1J\sum_{j=1}^J I_j\,[A(T_j+L)-A(T_j)]\le C_{\eta,R_0} .    \tag{2}
\]
In particular suppose the proportion of tests (1) has positive upper density $b>0$ for the fixed offset. Then for some $\delta>0$ and **every fixed** $L$ the fraction of consecutive gaps $T_{j+1}-T_j>L$ has upper density at least $\delta$. A common subsequence realizing this lower bound for all fixed integer $L$ can be taken. Conversely if these gaps are tight in empirical density, in the sense
\[
 \lim_{L\to\infty}\limsup_{J\to\infty}
             J^{-1}\#\{j\le J:T_{j+1}-T_j>L\}=0 ,
\]
the entire normalized pressure primitive tends to zero on compacta in density along this ladder. With two original terms the two normalized univalent physical charts then have identical limits and their normalized complex coefficients are opposite in every such degenerate limit. In angular coordinates this is cancellation throughout all fixed relative disks, not merely at a sequence of single points.

## Proof

First note the following implication on the given true path for each **fixed** $L$. Conditional on the current ordinary chart at $T_j$, the expectation of the defect over the next $L$ units of input hyperbolic time has limsup at most $C_{\eta,R_0}$ along the indicated centers $I_j=1$. To see this, take any subsequence of such centers and extract the scale limits of NSP49-01. The normalized output map $W_j$ converges on compacta with all derivatives. Its normalized primitive limit satisfies (1) by compact convergence. In a fresh trial the normalized input is standard half-plane Brownian motion from $i$ in its hyperbolic clock, up to the chart/lifetime stops. For any fixed $L$ it stays in an exhausting fixed compact region with probability tending to one as the region increases. On each such region the selected forward map for the last step is exactly the normalized element $W_j$ of NSP49-01. Thus the defect expectation up to $L$ has upper limit at most that of the limit map there, after exhaustion. Indeed $\rho$ is the hyperbolic metric derivative, the positive integrand is bounded by one, and the derivatives on each compact region converge uniformly. Earlier stopping may be treated by setting future increments to zero, which only lowers the integral. One may restart on fixed countable system charts and use the actual motion up to the first exit from the angular log strip and loss of retained buffered data, so the null assertions are simultaneous. In particular there is no use of conditional drift with a prescribed terminal angle. By NSP49-03 the limiting expectation is bounded independently of the fixed horizon $L$. This gives the claimed conditional upper estimate on the original event by subsequence contradiction.

For the pathwise passage, use clocks and diagrams restarted at ordinary states and set all tests to zero when a required initial time is unavailable. If a time is infinite the shifted defect is taken to be zero. The test at $T_j$ is measurable there, using only the specified finite buffered configuration, its current sign charts and the frozen one-variable holomorphic test continued on the compact output disk. Divide indices into residue classes modulo $L+1$. Within each class the intervals $[T_j,T_j+L]$ are disjoint and ordered since $A$ has speed at most one. The centered differences between each tested increment and its conditional expectation at $T_j$ form bounded martingale differences in that class. Their Cesàro averages tend to zero by the martingale second-moment estimate and square-subsequence argument, with bounded interpolation. Sum the finitely many classes, then impose all integer horizons simultaneously. This establishes (2), with the order of limits as displayed. The charts, supports and countable restart convention are those of NSP49-01. In particular if one chooses an offset using a continuous average, the conclusion for almost every offset follows by Fubini, not from an assertion at an arbitrary path-selected time.

Choose an integer $m>2 C_{\eta,R_0}/b+1$. If $T_{j+m}-T_j\le mL$, the increment at horizon $mL$ is at least $m$. Thus along a subsequence of $J$ for which the fraction of $I_j=1$ tends to $b$, a proportion at least $b-C_{\eta,R_0}/m$ of indices have $T_{j+m}-T_j>mL$, for every fixed $L$ in lower limit along that subsequence. At least one of the $m$ constituent gaps exceeds $L$. Counting each such gap at most $m$ times gives the positive lower bound $(b-C_{\eta,R_0}/m)/m$ up to end effects. This proves the consequence.

If the gaps are tight, apply the contrapositive at all rational thresholds and all positive integer radii. One may pass to a set of indices of density one with compact convergence to zero by a diagonal choice. In the two-term case (3) of NSP49-01 reduces on any such limit to $\alpha_1 F_1+\alpha_2 F_2=0$. Since $F_i'(i)=1$ and $\sum|\alpha_i|=1$, both coefficients have modulus $1/2$ and opposite sign, and $F_1=F_2$. The earlier physical ratio, after normalization with the current coefficients, therefore converges to the exact cancellation value on every fixed compact set along these indices.

The estimate excludes nondegenerate bursts recurring with tight inter-defect gaps. It does not exclude isolated clusters separated by increasing times. In particular the pre-existing fact $A(T)=o(T)$ is consistent with either possibility and does not itself imply the gap conclusion, since total time could be spent on an asymptotically negligible fraction of gaps. Nor does (2) bound a future increment over a horizon chosen to grow with the current scale.
