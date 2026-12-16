# NHD38-02. Crossing a price interval on an arbitrary physical set

Use own planar clocks with unit real bracket for the two projections. All charges and genuine stops concern the original pair.

## 1. A planar estimate with no logarithmic loss

Suppose a continuous real function $F$ is smooth on a planar open set. On a Borel subset $E$ of area $a$ suppose $|\nabla F|\le L$. An ordinary Brownian motion starting at $F=t$ has probability at most
\[
                    C\exp(-c b^2/(aL^2))                             \tag{1}
\]
of reaching $F=t+b$ on a path staying in $E$ throughout, $b>0$. No gradient bound across gaps in $E$ is required.

For deterministic $T>0$, on every subinterval of $[0,T]$ confined to the smooth region with gradient at most $L$, the oscillation of $F$ is bounded by a single random variable with tail $Ce^{-c u^2}$ at $u L\sqrt T$ for $u\ge1$. Apply Itô's formula to the Brownian motion $B$ from $x$ in both directions and subtract, canceling the second derivatives. In reverse time the process $B_{T-v}$ has unit Brownian part and drift $(x-B_{T-v})/(T-v)$. This follows by the conditional Gaussian mean given the endpoint, or by subtracting that integral and checking the martingale and its deterministic bracket. The drift is integrable up to the endpoint, with
$\mathbf E\int_0^T |B_s-x|ds/s\le C\sqrt T$. More precisely this integral has a Gaussian upper tail on that scale by Jensen with the probability measure $ds/(2\sqrt{sT})$ applied to $\exp(c u^2)$ and the Gaussian marginals of $(B_s-x)/\sqrt s$. The two stochastic integrals of $\nabla F$ against the forward and backward Brownian parts can both use gradient truncated to length $L$ and extended by zero outside the smooth region. Their maxima obey the same tail bound by the deterministic bracket bound. To see the simultaneous assertion first use smooth extensions on a countable compact exhaustion. On an interval where the gradient is unchanged by truncation the difference of the martingales has constant bracket, hence is constant there by Brownian time change on one event of full probability. This also handles unplanned subintervals.

Divide the ascent into $m$ equal slabs. At least half the slabs have preimage in $E$ of their middle half of area at most $2a/m$. From the midpoint of any such slab require travel to one of its quartiles. For $T=c_0(b/(mL))^2$ with $c_0$ sufficiently small this has probability at most $1/4$ by time $T$ while staying in $E$, by the preceding bound. Otherwise the free motion must be in the middle portion at time $T$, probability at most $Ca/(mT)$ by the heat kernel. Take $m=\lfloor c_1 b^2/(a L^2)\rfloor$ with small enough $c_1$ to make this at most $1/4$. Start each test at its first midpoint hit on the ascent. Every tested first quartile exit precedes the next tested midpoint whenever it is reached. Strong Markov gives $2^{-m/2}$. A bounded ratio is covered by the leading constant of (1), and zero area follows by approximation.

For an arbitrary rising subinterval in a clock of expected length $O(N^2)$, with $b\ge c>0$ and $L$ polynomially bounded in $N$, we conclude outside probability $O(N^{-K})$ that
\[
                    a\ge c_K b^2/(L^2\log N) .                        \tag{2}
\]
Indeed use deterministic times of spacing $N^{-C_2}$ up to time $N^{C_3}$, choosing $C_3$ for the desired exit tail by Markov's inequality. Choose $C_2$ large enough for the above oscillation bound to give cost $O(N^{-K})$ for an initial partial step with oscillation exceeding $b/8$, summed over the grid. From the next grid point use a fixed intermediate level in the remaining band to start (1). A polynomial number of deterministic levels, sets or prices is permissible by adjusting constants. Projections may be completed after the genuine stop for these estimates.

## 2. Compressing the clock in a region of small area

Put $j=\log_2 N$, $j^{3/4}\le h\le 10j^{40}$ and $M=C_0N\log j$. Use NHA37-displacement with the cone endpoint changed to $10M$, $T=h$ and any constant shift $O(\log j)$ of the log price accompanied by that same translation of the levels. Start the joint motion at any genuine marked state and stop no later than the safety strip of N245. Require an interval in its future wholly in the open region $W$ of NHA37-displacement §1, with the same full two-sign price restriction $\lambda<2C_1N$, both anchor alternatives and a net price increase $\ge c_0 h$, $c_0>0$ fixed. Suppose its $X$ path on this interval is confined to a prescribed Borel region $E$ of physical area
\[
                      a\le h^4/[N^2(\log h)^{30}] .                   \tag{3}
\]
The probability of this event is $O_K(h^{-K})$ for each fixed $K$. No residence in the region is required before the interval begins.

### Counting in the correct clock

Use $\int{\bf1}_{E}(X)dX$ and its Brownian realization in the clock $\int{\bf1}_{E}(X)d[X]$. One may first enlarge $E$ to an open set of at most twice the area. This clock has expected length at most $Ca(1+\log(N/\sqrt a))=O(j h^4/N^2)$ for positive $a$. Indeed the strip Green density from any point is bounded by $C(1+\log^+(N/|x-x_0|))$ by the heat kernel up to time $N^2$ and exponential strip survival thereafter. Integrate on a disk of area $a$ centered at the initial point to bound the integral on $E$. The compressed increments agree with the actual increments on every interval confined to $E$, by the bracket argument of §1. The free process can be completed to use the full strip exit when necessary.

For $r_l=2^l/N$, $l\in\mathbb Z$, use displacement grids of step $10^{-3}r_l$ on the compressed motion. Above $l=L=\lceil (K+20)\log_2 h\rceil$ the motion has range smaller than $.1r_L$ except for probability $O(h^{-K})$ by the maximal inequality. For $l\le L$ the expected number of completed grid steps is bounded by $Cjh^4 2^{-2l}$. By Markov's inequality, outside probability $O(h^{-K})$ the count plus one is bounded at all these scales by $h^{C_K}2^{4|l|}$. Thus the two grid properties of NHA37-displacement §4 hold with
\[
                       C_K(\log h+|l|)                                \tag{4}
\]
in place of $C(\log N+\log(1/r))$ on subintervals staying in $E$ and $W$.

For the second property, where a visit has uniformly positive chance of leaving $W$ before traversing $3r_l$, scan original time after each completed compressed grid step, stopping also on leaving $E$ or $W$. The conditional probability of leaving one of the sets within $m_0$ further compressed steps, or failing to complete them, has a fixed positive lower bound at a designated visit. Indeed up to that exit the compressed and actual increments agree, and surviving in a $3r_l$ disk for that many displacements has exponentially small probability. The unfinished current step costs at most one further step. Use the open scanning sets and compact exhaustion of NHA37-displacement. For an interval beginning after a pause of the compressed clock, discard its first partial compressed grid step. Every subsequent grid step completed in the interval is an original stopping time for the scan, when indexed from the global start. Thus no mark need be reconstructed from the compressed motion outside $E$.

### Good circles

In NHA37-displacement §2 take $\eta=h/[N(\log h)^6]$. The new cone gives $\eta M\le C h/(\log h)^5$. Anchor absorption and separation of low and high states still hold. The local Sobolev argument in §§2–3 there, including the Green occupation on the unique high sheet, gives the same good circles. To check losses, terminate the chain of offset circles there at $r_{\min}=1/(N h^{10})$. Between this and $r_L$ there are $O_K(\log h)$ scales. Below it use the unweighted price gradient bound $CM$, costing $O(Mr_{\min})$ in the circle chain. Hence an eligible circle for a step of size $r$ costs at most
\[
                     C_K(r/\eta+\eta M\log h+ M r_{\min})
\]
in price variation above $r_{\min}$, and $CMr$ below it. The proof uses precisely (3)–(7) there with the new $M$. A shift of the log price leaves the norm ratios unchanged with the corresponding shifted levels.

Decompose the actual interval by largest eligible circles reached, as in NHA37-displacement §4. The same compactness and pairing arguments apply at the rescaled dyadic radii. Above $r_{\min}$ the step count is $O_K((\log h)^2)$ by (4), and the errors below this cutoff total $O_K(Mr_{\min}\log h)$. Thus the given rise forces a displacement
\[
                         r\ge c_K h^2/[N(\log h)^8].
\]
Under (3) such a displacement in $E$ has probability $O(h^{-K})$. Indeed use a compressed displacement grid at $1/100$ of the displayed right side, discard the first partial step and from every grid start consider survival in $E$ or reaching the necessary displacement. As in NHD38-01 §2, survival for time $t$ costs $Ce^{-ct/a}$ and moving the required fraction within that time costs $Ce^{-cr^2/t}$. Use $t=c'_K r^2/\log h$ and (3). The expected number of grid starts is polynomial in $h$ by the compressed clock bound. This proves the claim.

The NPA27-product dichotomy of low and high states, which uses both physical signs, is required in §2. No uniform inverse for the other projection has been assumed.
