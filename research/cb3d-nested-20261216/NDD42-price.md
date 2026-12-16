# NDD42-09. Sharp one-price integration of the actual through forest by clipping only a dominant incidence

This strengthens NDD42-07 and NDD42-08. Keep exactly the through, singleton-angle, continuation and acyclic hypotheses of NDD42-08, with finite charge and no ordinary marks being counted. Put
\[
       R(v)=\sup_{e\ni v} r(v,e)
\]
with zero for an empty list. Then
\[
                             Q\le\int R(v)\,d\beta(v)
                                      \le |\beta| .                  \tag{1}
\]
In particular on the two colors with $|\beta|=4\pi$, the compact physical source of mass **strictly larger than $4\pi$** cannot all exit by such steps. No strict upper discount or full source exhaustion is needed for this conditional contradiction. Acyclicity of arbitrary genuine diagrams and the other terminal hypotheses have not been proved.

## 1. The measure reduction

On the saturated good open set in NDD42-08 §1 apply NGP40-04 with vertex measure $R\,d\beta$ and prices $r/R$ on the nonempty incidence part. This does not change the edge measure. The vertex distribution remains nonatomic in angle and the same change-of-measure rule holds. The finite bound $e\le n$ there gives (1) on this part. If (1) fails, the complementary invariant part has $Q>\int R\,d\beta$.

Take an increasing exhaustion by the finite bounded systems of NDD42-07 in this complementary part, retaining a strict excess. Indeed $Q$ increases to the full value, while the maximum price within a restriction is bounded by the original one. We may thus assume a bounded number of incident edges, bounded physical derivative scores, fixed geometric buffers and bounded analytic kernels. The clipping below can make individual prices arbitrarily small. A uniform lower bound on the new prices is not needed.

Use the notation of NDD42-07. At a vertex let $d=\sum_i r_i$ and $R=\max_i r_i$. If $r_i>0$ define
\[
                a_i(v)=\frac{(2r_i-d)_+}{r_i},
\]
setting this quantity to zero for a zero price. On an undirected edge $e=vw$ use the symmetric factor $a_e=\max(a_e(v),a_e(w))$, and replace both prices by $r'_e=(1-a_e)r_e$ at their respective endpoints. This preserves symmetry of the directed incidence measure. At each vertex at most one price exceeds half the total. If there is such a price, its new value is no greater than the sum of all the others before this step. Each other new value is also at most that sum. Consequently
\[
                 R-R'\ge(2R-d)_+=\sum_{i\ni v}r_i a_i(v).
\]
By the symmetric change of measure and the bound on a maximum by a sum,
\[
 \begin{split}
     Q-Q' &=\tfrac12\int\sum_{e\ni v}r_e(v) a_e\,d\beta(v)\\
           &\le\int\sum_{e\ni v}r_e(v)a_e(v)\,d\beta(v)
                          \le\int(R-R')\,d\beta .
 \end{split}
\]
Thus $Q'-\int R'\,d\beta\ge Q-\int R\,d\beta>0$. Repeat countably many times. The prices decrease pointwise. Dominated convergence of the incidence integrals and the finite local lists preserve the strict excess in the limit. The limiting prices satisfy $2R\le d$, otherwise the dominant price would have to decrease by a fixed positive amount at every late stage. Discard the zero-price edges. In this reduced system there is positive vertex and incidence measure where
\[
                                  d>2R,                              \tag{2}
\]
since $2Q=\int d\,d\beta>2\int R\,d\beta$. Restrict to the saturation of (2) in the positive remaining graph. Saturation tests are countable, and null sets have null saturation by positive prices. The original clearance and chart properties have been retained. The weights were changed only for this selection argument, not in the physical trace equations.

## 2. The nonreversing chain can have deterministic transitions

As in NDD42-07, match incoming and outgoing weights $r_i$ at each vertex by a symmetric nonnegative zero-diagonal matrix $p_{ij}$ with the prescribed row sums. At a strict vertex (2) choose **all** off-diagonal entries positive by the preliminary small constant construction there, now using a measurable positive constant depending on that vertex. At equality $d=2R$ choose one edge of maximum weight. Match every other edge just to this edge, with the full weight of the smaller edge. This is symmetric, has the correct sums, and includes the case of exactly two equal edges. The transition on directed edges given by $p_{ij}/r_i$ is stationary with the normalized directed incidence measure and never immediately reverses.

The ergodic average of the antisymmetric score is still zero. To check the potentially reducible case, let $g$ be the conditional expectation of any bounded shift invariant function given the initial directed edge. Stationarity, harmonicity and the square norm identity as in NDD42-07 §2 give equality of $g$ at every positive transition, almost everywhere. At a strict vertex there are at least three incident edges, and the incoming and outgoing values of $g$ are all equal. At an equality vertex there may be two values: the incoming value on the chosen largest edge equals all the other outgoing values, and its outgoing value equals all the other incoming values. **Equality in the two orientations of just one edge** forces all these values to coincide at this vertex. Thus equality propagates from the strict vertices across each finite path. Our restriction to their saturation proves $g(e)=g(e^{-1})$ almost everywhere. This justifies zero conditional drift on every invariant part by the antisymmetric score test of NDD42-07. In particular every subword score on a typical path of length $n$ is $o(n)$ uniformly over its positions.

There is a positive measure of directed states whose largest transition probability is at most $1-b$ for some fixed $b>0$: take a countable union of these tests at the strict vertices, where every arriving edge has at least two positive choices. By the stationary ergodic theorem a positive-probability set of paths has limiting frequency greater than $2\eta$ of such states for some $\eta>0$. One does not need this frequency on every invariant part. Disintegrate at the initial vertex. On a positive set of vertices the conditional probability of that path event is positive, and the conditional almost sure score conclusion also holds. For such a typical vertex and all large $n$, with conditional probability bounded below by a positive constant, all subword scores have absolute value at most $\epsilon n$ and at least $\eta n$ transitions are from these states. This follows from the two almost sure limits, first for rational $\epsilon>0$. A specific qualifying path has probability at most $(1-b)^{\eta n}$. As before, a nonreversing path in the forest is simple and different paths from a given vertex have different endpoints. Thus there are at least $e^{hn}$ such endpoints with $h>0$ fixed independently of $\epsilon$.

## 3. Returning to the true charts

The conclusion of §2 is exactly the exponential itinerary input of NDD42-08 §2, on the complement of its good open set. Only the support of the reduced graph is used from here on. The box, thick-portion and kernel calculations, the free cancellation argument on the full continuations, and the persistent commutators of NDD42-08 §§2–4 now place the typical initial vertex in the good open set. This contradiction proves (1).

The additional selection is useful precisely because the cost of flushing a dominant incidence is paid by the loss of a single maximum price. It does not treat the weaker sparse diagrams with cycles, for which nonreversing paths can merge and the reduction of physical words to free words is unavailable. Nor does it show that the angular open cap comparison is present at all actual terminal germs.
