# NDT44-08. Where the ordinary loss in the summable width test must occur

Keep NDT44-07. There is a more specific ordinary necessary condition at its late starts $T_j$. Take an exterior high cutoff $R$ fixed and large enough, and choose nested buffered collars and low physical disks about the selected limits, with directions and actual continuations on the normalized diagram. Run the ordinary trial until the next real race, either high first returns to modulus $R$, or an actual low projection reaches the circle. Also stop on the chart and upper radial losses as in NDT44-07, which we bound below. Write $L_j$ for a return to $R$ or a genuine low terminal before the next real race. Then on the proposed common nonlattice event, at all sufficiently late starts,
\[
     {\bf E}_{\rm ord}\big[
       1_{L_j} |\Re(A-C)|_{\rm stop}\mid\mathcal F_{T_j}\big]
                         \ \ge c\, B_j .                            \tag{1}
\]
The expectation concerns a new ordinary continuation at the actual start. It is not an assertion about terminal positions along the conditioned path itself. In particular a rare event at which the two high real positions are still close does not pay for the loss.

## 1. Small ordinary costs

Take $B=B_j$, $S=S_{j+1}$. The low positions at the start have distances to $L$ at most $e^{-B+o(B)}$, by the common-event geometry of N297 and the running-depth bounds. The following estimates are for the ordinary future at these starts.

Until an earlier trial stop the chance that a given low position moves by $e^{-B/2}$ before reaching $L$ is at most $C e^{-c B}$. Indeed center annuli at its initial position. Since $L$ is a nondegenerate continuum and the initial distance is $\le e^{-3B/4}$, it meets both sides of each of order $B$ disjoint fourfold annuli between radii $2e^{-3B/4}$ and $e^{-B/2}$. Across a fixed slightly larger annulus ordinary Brownian motion has a uniformly positive chance of making a loop separating those sides before an outward crossing, by scaling and a fixed finite tube test. Such a loop intersects $L$. Apply the strong Markov property, taking separated annuli. The projected motion may be completed after earlier stopping. Before this displacement the probability of using more than $e^{-B/2}$ physical clock is also $O(e^{-B/2})$, by the expected exit time of the disk of radius $e^{-B/2}$. Take the union over the fixed finite chain. Small displacements retain the fixed physical buffers and the low collar membership since each physical point of $L$ has neighborhoods disjoint from compact inner subcollars. We follow the designated normalized tuple, allowing arbitrary interior permutations. There is no contour cutoff for siblings. Properness over compact input sets at each step and polarity of interior branch values suffice for continuation until the indicated stops.

At the start the high moduli are at most $S^{1+o(1)}$. The probability of hitting the upper radial cutoff $S^{1+\varepsilon}$ before the next real race is therefore bounded by $C\exp(-c S^\varepsilon)$ for the two tags, using successive vertical increments in the strip $|\Re q|<S$ as in NCY43-11. An earlier stop cannot increase this exit probability.

The signed comparison (2) of NDT44-07 holds on ordinary completions reaching the real race with failure probability at most
\[
                    C S^K e^{-c B}+C e^{-c S^\varepsilon} .
\]
Indeed on the preceding clock cutoffs the square root of every low clock is $\le e^{-B/4}$ and there is no drift. At the start the log prices are $\le h S/M+o(S)$ by §1 of NDT44-07. In the stopped square estimates there use upper caps $e^{hS-B/12}$ for the derivative and memory prices, decreasing $c_*$ in (2) once. Integrands are bounded by a fixed polynomial times $e^{h S}$ using the true high root, the fixed linear low edge equations and the annulus buffers, so the stopped estimate gives the asserted bound. One can set the nominal cap in Hilbert norm first with a little extra exponential slack for the interior sup estimates. All constant factors or polynomial losses are absorbed since $B/\log S\to\infty$. This argument is conditional on the previously achieved prices, not on success of the future path.

On the event complementary to these small errors and $L_j$ the trial reaches the real race. For example an infinite ordinary continuation in a compact portion of the domain before all the stops is impossible by the projected Brownian exit property. If continuation is lost at a noncompact end, bounded stopped low projections converge in their physical clocks and must include a point of $L$ unless all are ordinary. In the latter case properness and the angular buffers preclude the loss. At a true low terminal the designated high arguments have bounded stopped moduli and hence have finite limits in physical coordinates. This uses the earlier exterior cutoff.

## 2. Signed sampling

Use the reference trials of NDT44-07 with this fixed choice of stops and the decreased $c_*$. On the common event there are eventually no returns to $R$ nor low terminals before the next passage. The summable failure prediction there therefore applies unchanged. In particular at all sufficiently late selected starts the ordinary probability of each successful sign is at least $1/4$. For the sign opposite to that at the start, on every trial stop we have the refined bound
\[
          \log^+|F_{\sigma'}|\le K\log S + k|\Re(A-C)|.
\]
The small errors of §1 cost $o(1)$ in expectation, since the absolute real gap before stopping is at most $2S$. On all other failures only $L_j$ remains. The same subharmonic sampling of the sign with the fixed positive lower bound at the start now proves (1), since $\log S=o(B)$.

One can further discard from (1) stops with $|\Re(A-C)|<c B/2$. If only returns to $R$ contribute, the necessary gap there is in particular between the returning tag and a surviving large tag. A low terminal with all high arguments still in the exterior is different: the mark over the first low slot is ordinary. On a direct edge the other low slot then has to die too by the two-ordinary prohibition. The ordinary reverse estimate NDT44-01 applies at this type of stop. It gives no uniform constant in the magnitude of the two ordinary marks or in the incoming histories. Thus (1) has not been made impossible.