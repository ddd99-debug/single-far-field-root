# NBR43-5. A non-through collar countertest to a proposed last inference

This is a countertest to a logical implication from the finite collar and transverse-link restrictions alone. **No physical field, genuine wall or genuine charge is constructed.** The model does not address the validity of N.

Take $0<r<1$ and use disk coordinates with two active branches
\[
             f(z)=z^2\frac{z-r}{1-rz},\qquad
             h(z)=c z^{-5},\qquad 0<c<1 .
\]
In a sufficiently small annulus $0<t(z)=-\log|z|<\delta$ they are disjoint, nonzero and inside the disk, with both $t(f(z)),t(h(z))\ge 2t(z)$. This follows from the Blaschke factor for $f$ and $t(h)=-\log c-5t(z)$ for $h$. The outer-circle winding sum is $3-5=-2$. The active two-graph projection is proper over the annulus and invariant under complex conjugation. Use the same rule for both colors. At every circle input there is exactly one ordinary output $h$ and one circle output $f$. The random walk stopped at a uniformly chosen ordinary branch is killed almost surely. The positive slope on the joint branch equals
\[
                     b(\zeta)=2+\frac{1-r^2}{|\zeta-r|^2}.
\]
It has no atom since it is real analytic nonconstant, and the joint angular map preserves normalized length by the Poisson mean-value identity at $f(0)=0$. The active and reverse local Green ratios $1$ and $1/b$ have the change-of-variables rule of NGP40-01 on the boundary. Here $1/b$ is also the actual radial limit of the lower divided by the higher Green value. This is only the local collar statement, without an identification with a global minimal source potential on the physical normalization.

Remove the countable set of preperiodic points of $f$, including their backward orbits. The two-color joint graph there is a forest. Each vertex has just one outgoing edge, so a finite undirected simple cycle would force a directed cycle by counting its outgoing edges, hence periodicity. The three incoming choices have finite lists. Every vertex is marked. All finite vertex sets of size $n>0$ have at most $2n-1$ internal edges plus ordinary marks.

We can arrange that **no** joint step is a through-analytic physical diffeomorphism, although $f$ is analytic across the chart circle. Choose a countable dense subset $S$ of that circle closed under conjugation and with $S\cap f(S)=\varnothing$. For example choose points successively from a countable basis with their conjugates, avoiding previous images, previous inverse images and the finite loci $f(\zeta)=\zeta,\bar\zeta$. Give them positive coefficients $b_\xi$ symmetric under conjugation and summable. For $1<\gamma<2$ put
\[
             \psi(z)= i\left(z^{-1}
                       +\eta\sum_{\xi\in S}b_\xi(1-z/\xi)^\gamma\right)
\]
with the branch from $z=0$. The sum is $C^{1,\gamma-1}$ up to the closed disk, by the uniform Hölder bound for the derivative of each summand. For small $\eta>0$, $\psi$ is univalent up to the circle since $|z^{-1}-w^{-1}|\ge|z-w|$ on the punctured disk and the perturbation has Lipschitz constant less than $1/2$. Its boundary derivative is nonzero, and $\psi(\bar z)=-\overline{\psi(z)}$. Its image with the simple pole at zero is the complementary domain of a nondegenerate full Jordan continuum; that continuum can be put in the interior of a large material disk for purposes of testing the projection.

At a radius $(1-s)\zeta\to\zeta\in S$,
\[
               s^{1-\gamma}
               [\psi'((1-s)\zeta)-\psi'(\zeta)]
                     \longrightarrow -i\eta b_\zeta\gamma/\zeta\ne0 .
\]
All other terms tend to zero after this rescaling by their ordinary analyticity and dominated convergence using the uniform Hölder bounds. At any point outside $S$ the same rescaled difference tends to zero on every path of displacement $O(s)$. If $\psi(f(z))=T(\psi(z))$ had a holomorphic diffeomorphism $T$ through one boundary position of an actual tail, the identity would hold in a one-sided neighborhood over an open circle interval, by continuity and the identity theorem. Choose $\zeta\in S$ there. Differentiation in $z$ and the preceding limit give a zero rescaled derivative increment on the left, since $f(\zeta)\notin S$, and a nonzero one on the right from $T'(\psi(\zeta))$. This is impossible. The same argument works for the ordinary chart $h$, whose target is interior.

Thus the through components are singletons, all the reverse-price and parallel-link restrictions concerned only with incidences are satisfied, and a stationary expanding forest persists. This does not assign the physical matrices $C,D$, the Volterra states, global analytic continuation of charged wall branches or the actual pure wave. Consequently replacing the full field pressure relations on long nonrepeating transverse paths by those incidence restrictions is an invalid inference. The countertest does not rule out a further physical argument on those paths.
