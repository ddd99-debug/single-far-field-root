# NDD42-07. Exponential itineraries with small derivative products in a measured forest

Take a measurable undirected incidence forest with finite vertex measure $\beta$ and positive edge prices $0<r(v,e)\le1$, having the symmetric change of measure of NGP40-03:
\[
            r(v,e)\,d\beta(v)= r(w,e)\,d\beta(w)
\]
along each edge $e=vw$, with the sum over incidences understood. Use no marks in this note. $Q$ denotes the total edge measure counted once, so $\int d(v)d\beta(v)=2Q$ with $d(v)=\sum_{e\ni v}r(v,e)$. Assume every edge has an oriented real score $c(v,w)=-c(w,v)$, bounded on each of an exhaustion by symmetric subsystems. In the application this is the log modulus of the physical derivative. Require that the finite chart and bounded degree restrictions exhaust the edge measure; the latter follows for finite $Q$ by first cutting prices below, then bounding the resulting finite degrees at both ends.

**If $Q>2|\beta|$**, retain a finite bounded system with strict excess. On a further induced part of positive measure there are $h>0$ and typical vertices $x$ such that for every small $\epsilon>0$ and all sufficiently large $n$ there are at least $\exp(hn)$ distinct endpoints of length-$n$ paths from $x$, with
\[
         \left|\sum_{a=i}^{j-1}c(x_a,x_{a+1})\right|\le\epsilon n
                        \qquad (0\le i\le j\le n) .                  \tag{1}
\]
The assertion only needs typical vertices on the retained part, allowing any prior conull restrictions. There is no assumption on the terminal size of an analytic trace.

## 1. A stationary walk with no immediate reversal

For some $\eta>0$ the restricted system has $Q>(2+\eta)|\beta|$. Iteratively remove vertices with remaining degree $d(v)\le2+\eta$. The loss of edge mass at each step is at most $(2+\eta)$ times removed vertex measure, by summing incident weights there. The limiting induced graph still has positive mass, and $d(v)\ge2+\eta$ there since degrees were bounded and the edges incident at a vertex eventually stabilize. Write $D$ for a degree bound in number of edges and $\kappa>0$ for a lower price bound. There are at least three incident edges at every retained vertex.

At a vertex write $r_i$ for the prices. Choose a symmetric matrix $p_{ij}$ with zero diagonal, row sums $r_i$ and off-diagonal entries at least $b>0$ uniformly. Indeed first put $b$ at every off-diagonal entry, with $D b<\kappa/2$ and $D^2 b<\eta/2$. The remaining positive row sums each have size below half their total. Partition a circle with circumference their total into intervals of the indicated lengths, and match each point with its antipode. The matrix of matched interval lengths is symmetric, has zero diagonal and gives the remaining sums. Chart ordering gives a measurable construction.

Use directed edges as states. The invariant probability is their incidence measure divided by $2Q$ of this retained graph. On arriving via $i$ at a vertex, select outgoing $j$ with probability $p_{ij}/r_i$. The column sums and the symmetric edge measure prove stationarity. Every allowed move has probability at least $b$, no immediate reversal occurs, and the probability of any one move is at most $1-b$.

## 2. Vanishing score drift

The stationary average score is zero even on each invariant part of the process. To see this precisely, for any bounded shift invariant path function $Z$ let $g(e)$ be its conditional expectation at the initial directed edge. By stationarity and the Markov property $g$ is harmonic for the transition kernel. The square norm identity for conditional expectation gives $g(e_1)=g(e_0)$ almost surely, where $e_j$ are the successive directed edges. Since every possible nonreversing transition has positive probability and there are at least three incidences at each vertex, all incoming and outgoing states there have the same $g$ almost everywhere. In particular it is unchanged by reversing a directed edge. Therefore
\[
                          \mathbb E[Z c(e_0)]=0
\]
by the symmetric incidence measure and antisymmetry of the score. The stationary ergodic theorem gives $S_n/n\to0$ almost surely for $S_n=\sum_{i<n}c(e_i)$. In particular $\max_{i\le n}|S_i|/n\to0$.

Disintegrate at the starting vertex, whose law has density proportional to $d(v)$ against $\beta$. The conditional probability of (1) tends to one for almost every such vertex, for each rational positive error. A prescribed path has probability at most $(1-b)^{n-1}$. Because the graph is a forest, the nonreversing paths starting at a single vertex are simple and different ones have distinct endpoints. This proves the claim with any fixed $0<h<-\log(1-b)$. This argument is not asserted for a graph just satisfying $e\le2n-1$, since then many paths might go to a single endpoint.
