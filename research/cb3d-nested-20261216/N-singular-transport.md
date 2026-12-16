# N295. Transport to the pole and a forbidden return on the tilted paths

Use N293 and its subsequence, with ordinary stops of positive length in an active finite collar. All transforms below use the actual joint coordinates and auxiliary scalar probabilities of reaching the test gates. We do not condition any physical incident field.

## 1. Reverse transport of the pole component

For a pole output one can reverse the transport comparison in N293. Write $\tau$ for the collar exit with the input $X$. Take a fixed ordinary lifted start. The reverse comparison requires controlling a distant decision by $Y$ before $\tau$ when $X$ has not yet decided. If the latter coordinate never decides, then either $Y$ falls through $p=N/2$ before the true paired motion ends or hits the safety threshold, or at lifetime it is still high. On the event in question the first fall, up to the first subsequent short hit, costs $o(1/N)$ in the averaged probability by the overshoot estimate N291 (1) and optional sampling as in its §4. If a subsequent first short hit on the pair occurs without a prior fall, it must be by the other coordinate: the high slot stays outside the physical short disk. This contradicts failure of $X$. The safety exception costs $o(1/N)$. If the collar has been stopped earlier one can first continue the actual pair for this argument. Equivalently for a distant hit while $X$ is in the collar, a return to its inner edge before lifetime with $Y$ still high is excluded by compactness of the active outputs on that edge.

The remaining exception has probability $o(1/\log N)$. Indeed at true lifetime $Y$ then ends ordinary with physical modulus $\ge c N$. Its nonnegative Green height has terminal expectation bounded by its initial value, by harmonic sampling and Fatou. For a **fixed integrable terminal variable** the mass above $\log N-C$ is little-oh of $1/\log N$. Use the original motion to its lifetime without any threshold stopping when forming this variable. The event under test is a subset of that fixed tail. Earlier short decisions with failure in the other coordinate were already bounded in N289 and N291. This shows that a genuine gate reached in $Y$ before $\tau$ without eventual $X$ success costs $o(\alpha_N)$.

Use the same disjoint future term and Fatou as in N293, exchanging $X,Y$. Here the continuation term for $Y$ is needed as an **upper** bound, and Fatou alone would have the wrong direction if those terminal positions are noncompact. The following localization avoids that issue. Use the original comparison only for the lower bound on the $X$-side probability by the pre-$\tau$ successes of $Y$ and the disjoint continuation from the inner $X$ edge. To bound the singular part of $H(Y)$ from below by pre-$\tau$ hit probability, an additional nonconcentration argument would be needed for $p_N(Y_\tau)/\alpha_N$ near the outer circle of $Y$. We prove below the reverse comparison specifically on the **pole component**, where nonconcentration follows directly. Accordingly we use only the pole component of the proposed equality, not equality of the whole boundary transports.

Stop on a region of the same lift where $0<|Y|<r$ for $r<1$ fixed small enough that its physical position is outside the cutoff and the inner $X$ edge is inaccessible. Call its exit $\tau'$. Use the distant decision alone up to this exit. On $|Y|=r$ or at any surviving position there with $Y$ ordinary, the physical coordinate lies in a fixed exterior. On this entire region one has
\[
                p_N(Y)/\alpha_N\le C_r(1+t(Y)).
\]
Indeed the probability of a distant hit before reaching $|Y|=r$ is bounded by $C t(Y)/\log N$ by stopping the positive Green height, and the boundary values divided by $\alpha_N$ are bounded on that fixed circle. The bound is valid even if starting past a gate, by increasing the constant and using the physical logarithmic growth of $t$. Completed paths can be evaluated at $\tau'$ with this integrable bound. In fact the ordinary terminal $t(Y_{\tau'})$ is integrable by Fatou. Thus dominated convergence supplies the reverse comparison on this domain. It yields
\[
 a\big[t(Y)-{\bf E}t(Y_{\tau'})\big]\ \le\
 H(X)-{\bf E}[H(X_{\tau'});\,X_{\tau'}\text{ ordinary}].           \tag{1}
\]
Here we set $t=0$ on the outer boundary. The bounded harmonic remainder $P\mu(Y)$ on $|Y|\le r$ cancels by ordinary sampling. For (1) use a dense countable family of ordinary points in these components and the common selection in N293. Those in the original dense family that lie in the open regions suffice. Both differences represent path measures as in N293. In particular a nonzero pole transform of the output reaching zero before leaving this region **requires** a nonzero $\mu$. If the singular part $\nu_s$ in N293 (5) is positive then some such region has this property: the $t(Y)$-transform path of positive mass that terminates at zero stays eventually in it, so use countably many interior restarts. Together with N293 (4)–(5) this gives
\[
                             \mu=0\ \Longleftrightarrow\ \nu_s=0.     \tag{2}
\]
This is independent of what happens to trajectories ending at ordinary positions arbitrarily close to the *other* boundary.

## 2. Absence of atoms

$\nu_s$ has no atoms by NNT42-1. The measure $\mu$ has none either. If $\xi$ is an atom then every circle successor is also an atom by N293 (4) and the finite atomic output list, while a pole successor is impossible by N293 (5). Iteration contradicts the almost-sure absorption in N293. In particular the conditional rules apply at each successor of a putative atom, without a null-set ambiguity.

## 3. No repetition of a circle angle on the conditioned forward tree along a path

For $\mu$-almost every starting angle, along **each** finite forward word of circle outputs all angles encountered on that word are different. This concerns $\mu$ and the actual conditioned lifts; no a priori extension through those angles is assumed.

Fix an integer $n\ge1$. For each starting ordinary chain $X_0,\ldots,X_n$, run the joint motion up to the first exit of an intermediate coordinate from the collar. The positive function
\[
                             A=\Re\frac{X_0+X_n}{X_0-X_n}            \tag{4}
\]
is harmonic there. Its possible terminal measure in the $X_0$ angle, in the $A$-transform, is finite, of mass at most the initial $A$. We use this observation directly on complete path laws.

Consider the countably many normalized components of chain charts with all $n+1$ slots in the collar, retaining all continued chain germs. Stop on the first collar departure in any of those slots. Every component has nonconstant projections, and ordinary motion in any slot is locally Brownian up to its clock. At lifetime on these restricted charts each slot has a disk limit by boundedness. Unless an inner edge has been reached, at least one slot reaches the outer circle by compact properness in the product of the collar domains. For a fixed ordinary start and a slot $j$ define the positive harmonic measure on compact prefixes given by
\[
  H(X_j)-{\bf E}[H(X_{j,\rm end});\, X_{j,\rm end}
                                              \text{ ordinary}].
\]
It is the $H(X_j)$ transform on paths ending on that slot's outer circle. At a stop caused by other slots, if the $j$th coordinate is still interior, it has been subtracted. We need comparison between these restricted measures **on the event that all slots reach the outer circle**. For an adjacent pair, the domination in N293 on the full active lift can be restricted to this event on the chain. To justify lifting, project to this pair and lift from a fixed regular chain chart until any other slot leaves the collar. At compact times lift uniquely off the countable branch values. If the other slots have not departed by the full pair lifetime, the entire surviving lift is determined by this projected path and its start. Under either transform of the pair compact chart branches remain polar, and the transformed projection stopped upon any earlier loss has precisely the corresponding clocked law on the chain. This follows by compact-prefix weighting as in N293. On the event in question the terminal target is a circle output. Hence after restriction the $P\mu(X_0)$ transform is dominated by the $P\mu(X_n)$ transform, by successive comparison.

On the subevent $X_{0,\rm end}=X_{n,\rm end}=\xi$ disintegrate against this common value. For $\mu$-a.e. $\xi$ the $P_\xi(X_0)$ path measure restricted to this subevent is dominated by the $P_\xi(X_n)$ path measure there. Indeed a $P_\xi$ transform ending at the circle necessarily ends at $\xi$, and the same mixture $\mu$ occurs at either slot. Test countably many compact-prefix cylinders and use measure uniqueness. Therefore on that subevent along the first transform,
\[
                    \liminf P_\xi(X_n)/P_\xi(X_0)>0                \tag{5}
\]
almost surely. For precision, use the whole unstopped-until-exhaustion harmonic transform laws. The ratios of the compact-prefix densities form a nonnegative martingale in the first law, and their limit dominates the derivative of any common submeasure, by conditional expectation. The limit exists also along continuous times by the martingale convergence theorem after the usual compact localization. The subevent used above gives such a common submeasure, proving (5).

There is almost surely a sequence approaching the terminal time nontangentially in $X_0$ under $P_\xi(X_0)$ on this event. Under the map to the half plane sending $\xi$ to infinity, the horizontal Brownian motion is recurrent and the independent positive vertical motion tends to infinity. Use horizontal returns to zero. Earlier killing of the lifted motion is immaterial on trajectories reaching this endpoint. Along this sequence $P_\xi(X_0)\asymp1/t(X_0)$, hence $|X_n-\xi|\le C t(X_0)$ by (5). It follows that
\[
              \limsup A/P_\xi(X_0)>0 .
\]
Indeed the numerator in the real part in (4) is $|X_0|^2-|X_n|^2\ge c t(X_0)$ by expansion and the denominator is $O(t(X_0)^2)$. The ratio $A/P_\xi(X_0)$ is another nonnegative harmonic-transform martingale, with a limit. A positive limit on a positive-measure event requires that the $A$-transform has positive mass ending at $X_0=\xi$: the limiting likelihood defines a submeasure of the $A$-law on the whole path space by Fatou on prefix cylinders. There can be at most countably many such $\xi$ for each fixed start. This contradicts nonatomicity.

To pass to actual terminal word germs, use a countable dense set of ordinary starts in each chain component. A null event of the indicated exit type for a fixed $\xi$ at these starts is null at any start: its $P_\xi(X_0)$-weighted probability is nonnegative harmonic in that component by the Markov property. Finally every finite chain whose intermediate limits are on the circle lies on such a chart domain on a final interval. Restart at rational positive times in the input clock and enumerate its finitely many lifts. The Markov law of the conditioned first slot applies there. This proves no return to the initial angle; applying it to successors by N293 (4) excludes all repetitions along the path.

The calculation does not by itself exclude merges between two different paths from one starting angle, nor does it force two high endpoints on the same geometric root. These are separate problems.
