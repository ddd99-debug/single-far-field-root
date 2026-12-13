# Angular cost for mixed strict choices and open analytic ties

## Statement

Let \(X\) be a finite disjoint union of finite circles with length \(dx\). An edge type \(i\) is an increasing \(C^2\) diffeomorphism \(T_i\) between open arcs. Use letters \(i,\bar i\), with inverse letter corresponding to the inverse map. There are finitely many types. Write \(D_a\) for the open source arc of letter \(a\). There is a compact set \(K_i\subset D_i\) of edges to charge and \(K_{\bar i}=T_i K_i\). There is no assumption of invariance of these compact sets.

Suppose there are pairwise disjoint open sets \(O_a\subset D_a\) for all letters, with \(O_i\) and \(T_i^{-1} O_{\bar i}\) disjoint. For a step \(a\) these alternatives at the source are called initial and final respectively. There is also an open set \(M\) disjoint from all \(O_a\). Call points of \(M\) or any \(O_a\) marked. Call the remaining **open** alternative for a step a tie:
\[
        P_a=D_a\setminus\overline{O_a\cup T_a^{-1}O_{\bar a}} .
\]
It is taken to \(P_{\bar a}\) by \(T_a\). Use chronological words where a step and its immediate inverse cancel. Consider words consisting entirely of ties, with all their intermediate steps taken on the indicated open tie arcs, not restricted to the compact sets. Assume:

1. The maps on the open tie arcs are real analytic. Any word of ties fixing a point has derivative one there.
2. No nonempty freely reduced word of ties is the identity on a nonempty open interval.
3. No nonempty freely reduced word of ties joins two marked points.

Then
\[
                    |M|+\sum_i\int_{K_i}\min(1,T_i')\,dx\le |X|,    \tag{1}
\]
where the sum counts each type once. These assumptions and the bound also work for countably many types by finite restriction. No measure-zero assumption on the sets where no open alternative holds is needed.

## Proof

A word is defined along compact sets if each letter is used at a point of its \(K_a\); it is then defined on an open neighborhood in the original arc domains. Reduction preserves the map and leaves intermediate steps taken from the original trajectories. We treat words also as formal elements in the free group on the types.

### 1. Propagation of a marked direction

For any finite set of words defined on an interval, a dense open set of points there has one of the three open alternatives at every step. This follows by pulling back open dense sets by intermediate diffeomorphisms. A nonempty reduced word cannot take a point of \(M\) to \(M\). If so one could arrange all steps to have open alternatives since these endpoint conditions are open. An all-tie path is excluded. A first strict step after ties must be final: otherwise it is initial at a marked point reached from \(M\), or initial at the very start in \(M\). Between consecutive strict steps a final then an initial is impossible: for a nonempty tie segment it joins two marks, and for an empty one it violates disjointness or reduction. A last final sign cannot end in \(M\), even after a tie segment.

Define \(Q\) to be the open set from which a marked point can be reached by a reduced tie path, including the empty path. That path is unique as a formal word. Otherwise reverse one and follow the other; free reduction would leave a nonempty tie path between marks. At a point of \(Q\) designate a preferred letter: the first step of its nonempty path, or, for an already marked point in \(O_a\), the letter \(a\). A point of \(M\) has no preferred letter. Each of these alternatives on \(Q\) is open, including the particular path and final mark.

Starting in an interval in \(Q\), when the first letter is not preferred there, a reduced word propagates a preferred direction back toward the start. Precisely, at all points where the three alternatives suffice, its final point is in \(Q\) with preferred letter inverse to the last letter used. For a single step it cannot be initial. A final step gives the claim directly, and for a tie prepend the reverse step to the unique path to the mark, which is reduced because the step was not preferred. Iteration proves the assertion. Thus for two such reduced words of the same length with different formal values their images of this interval are disjoint. Cancel a common suffix by injectivity. The two images up to the last different letter have different preferred letters on dense open subsets, so cannot overlap on any open interval.

### 2. Local analytic maps with no hyperbolic returns

We need a fact about analytic ties. Suppose \(G,H\) are increasing real analytic maps given together with their inverses on \((-r,r)\), by words using ties only there, and their absolute displacements are less than \(10^{-7}r\) and absolute log derivatives less than \(10^{-7}\). Then they cannot be formally noncommuting under assumptions 1 and 2. Here a composite need only be defined where all intermediate points lie in its domains.

First we prove a growth fact. For any finite collection of maps with inverses, obtained by such tie words and restricted to compact subsets of open tie domains, derivatives of all length \(n\) trajectories obey
\[
                      |\log T_w'|=o(n)\quad\text{uniformly}.          \tag{2}
\]
Use inverse restrictions paired by taking the compact image. If (2) fails, reversal gives trajectories with average log derivative bounded above by a negative constant. Regard the trajectories as paths of point and letter in a compact space. Give the system an additional identity step everywhere to extend finite paths to bi-infinite ones. The bi-infinite path space is closed, since each allowed transition is on a compact set. The time averages of point masses along the bad segments have a weak limit along a subsequence invariant under shift, of negative mean for the continuous log derivative observable. Birkhoff's theorem and Poincaré recurrence give a forward trajectory with negative limiting average and with arbitrarily close returns of its starting point. Recurrence here follows by using a countable base. The identity step has zero log derivative.

The derivatives \(d_j\) of its prefixes, including \(d_0=1\), now have finite sum. In fixed collars of the compact domains the log derivatives of the individual maps are uniformly Lipschitz. A sufficiently small interval of radius \(\delta\) about the start follows all steps in these open collars with prefix derivatives at most \(2d_j\). Indeed inductively the variation of a prefix log derivative from the central value is at most \(2C\delta\sum_j d_j<\log 2\), and all image radii fit in the collars. At a sufficiently close late return this gives a strict contraction of the closed starting interval into itself, with a fixed point and derivative less than one. Every intermediate step is on its open tie domain, contradicting assumption 1. This proves (2).

For such a compact restriction take a positive Borel density
\[
                  R_\epsilon(x)=\sup_w e^{-\epsilon |w|}T_w'(x),
\]
over all admissible paths starting there, including the empty one. It is finite and uniformly bounded for fixed \(\epsilon>0\) by (2). For each allowed step
\[
        e^{-\epsilon} R_\epsilon(x)
       \le T_a'(x) R_\epsilon(T_a x)
       \le e^{\epsilon} R_\epsilon(x) .                              \tag{3}
\]
This follows by prepending the step and by using its inverse. Thus on each allowed interval the mass of its image is within factors \(e^{\pm\epsilon}\) of the original mass. No bound on \(R_\epsilon\) uniform in \(\epsilon\) is assumed.

Here is the local consequence we need, also valid for other words with the same local estimates. At a center \(x\) suppose the largest of the two forward absolute displacements of \(G,H\) is \(D>0\), their maps and inverses are defined on the interval of radius \(100D\) and have absolute log derivatives below \(10^{-5}\) there. On the interval of radius \(80D\) each displacement is below \(2D\) by the mean value theorem (for inverses first use inversion at the center), and a largest forward map, inverted if necessary, gives a map \(F\) moving every point to the right by between \(D/2\) and \(2D\). Apply (3) to compact restrictions on the interval of radius \(80D\) and inverse restrictions, using only smaller intervals when necessary. Normalize \(R_\epsilon\,dx\) to a measure \(\mu_\epsilon\) giving \([x,Fx]\) mass one. The interval of radius \(40D\) has bounded mass as \(\epsilon\downarrow0\): consecutive translates of this fundamental interval by \(F,F^{-1}\) cover it with a bounded number of steps staying in the restrictions.

For \(A=G,H\) and their inverses, the signed lengths
\(\mu_\epsilon([y,Ay])\) differ from the corresponding central signed length by \(o(1)\) uniformly for \(|y-x|<30D\). Subtract the signed lengths at \(x\) and at \(y\), then compare the mass from \(x\) to \(y\) with its image using (3). For inverse letters the central lengths are opposite up to \(o(1)\). Consequently for the commutator \(W=[G,H]\) and \(G W G^{-1}\) the signed displacements in this measure tend uniformly to zero within \(4D\) of \(x\), by adding signed lengths along the words. These two maps must have a common fixed point on \([x,Fx]\). If not, near each point of this compact interval one of the maps has nonzero displacement. That point lies inside a slightly shifted interval from \(y\) to the chosen image of \(y\), with \(|y-x|<4D\), by continuity. A finite such cover would have mass tending to zero. This contradicts the normalization.

Apply this consequence first at the center of \((-r,r)\) (or at a point within \(r/10\) with a nonzero displacement, since otherwise the maps are locally the identity). Suppose the two words were formally noncommuting. They freely generate on this pair. For completeness, the subgroup acts freely on the ambient word tree by left multiplication, so is free by the graph quotient and a spanning tree. Its rank is at most two by abelianization and exactly two by noncommutation. A surjection of the free group of rank two onto itself is injective: the group is residually finite by extending the partial permutations along a finite simple path spelling a given nonempty reduced word to permutations of its vertices, one per generator. Reduction ensures consistency and the endpoints differ. Precomposition with a surjection permutes the finite set of homomorphisms to each fixed finite group, so its kernel dies in every finite quotient.

The words \(W\) and \(G W G^{-1}\) are formally noncommuting. For example use \([G,H]=GHG^{-1}H^{-1}\); the two product orders have different reduced forms in this free pair. At their common fixed point both derivatives are one. Their commutator is analytic and cannot agree identically with the identity near the point by assumption 2. It therefore has no fixed point on a sufficiently short punctured interval. Apply the local consequence again with \(W,G W G^{-1}\) as the two maps and a center on this punctured interval arbitrarily near the common fixed point. Their maximum displacement is positive and is little-oh of distance to the fixed point, and all log derivatives tend to zero, including for the local inverses. Thus the required \(100D\) interval fits strictly in the punctured interval and all the word domains. The new commutator must have a fixed point there, a contradiction. This proves the local analytic fact.

### 3. Slow derivative growth permits few reduced words

Fix \(0<\delta<1\). At any starting point \(x\) count the reduced words of length at most \(n\) defined along compact sets and satisfying
\[
               |\log T_v'(x)|\le\delta n
                         \quad\text{for every prefix }v .
\]
We claim the count is at most
\[
                         C(1+n)^3 e^{7\delta n}                     \tag{4}
\]
for sufficiently large \(n\), uniformly in \(x\) for fixed \(\delta\) and system.

On the interval of radius \(r_n=e^{-3\delta n}\) about \(x\), these words are defined in their open charts. All prefix log derivatives differ from their central values by \(O(n e^{-2\delta n})\). Indeed work with fixed collars of the compact sets inside their letter charts and a uniform Lipschitz bound for the log derivatives there. Inductively all image radii are at most \(2 e^{\delta n}r_n\); summing the log derivative errors of the previous steps gives the stated estimate, which in turn gives the radius bound by integration.

Group the words by endpoint circle and location in bins of length \(e^{-5\delta n}\), and by their log derivative at the start in bins of width \(e^{-\delta n}\). For a representative \(w_0\) in each bin the formal returns \(w w_0^{-1}\) and their inverses are defined throughout the interval of radius \(r_n/2\) about \(x\). Indeed the two endpoint maps have comparable derivatives, with center separation at most \(e^{-5\delta n}\), whereas the images of the full interval have room on each side of order at least \(e^{-\delta n}r_n\). The returns have log derivative \(O(e^{-\delta n})\) and displacement \(O(e^{-\delta n}r_n)\), by the inverse derivative bound and integration. Within each such return any intermediate log derivative varies by \(O(n e^{-2\delta n})\) there: for the reversed portion use the difference of the corresponding prefix and full log derivatives evaluated at the return image. Reduction preserves these controls.

We prove that any two returns \(g,h\) in a bin commute formally. Otherwise they freely generate as above. Work also with the three free generators
\[
                      u=g^2,\qquad v=h,\qquad w=g h g^{-1}.
\]
They form a basis of the subgroup of even \(g\)-parity in the free pair, as seen from its two-vertex covering graph with \(h\)-loops at both vertices and two directed \(g\)-edges interchanging the vertices, using one \(g\)-edge as spanning tree. New letters include the inverses. Their ambient word lengths are at most \(R=6n\).

We give details to ensure that a branch in the formal tree is accessible within the small interval. The ambient geodesics from the identity to the values of two reduced new words with different first new letters have common initial length at most
\[
                              B=(6(R+1)+1)^2 .
\]
Indeed any common vertex occurs along both expanded paths in the ambient tree, possibly after backtracking. Take the first visit along each path to each such vertex; these visits occur in order outward along the common geodesic since every path to a farther vertex must pass the nearer ones. Choose for each such visit a new-letter prefix followed by an offset inside one expanded new letter (allow empty offset at the end). For a fixed pair of offsets, including the two letter names, the quotient of the two prefix values is fixed: if \(p_1 s_1=p_2 s_2\) then \(p_1^{-1}p_2=s_1s_2^{-1}\). Because the new letters freely generate and the words start differently, the new length of that quotient equals the sum of the two new prefix lengths. Both prefix lengths are nondecreasing along the first visits (use the offset zero at letter starts). Hence repetition of a pair of offsets would keep both prefix lengths fixed, giving the very same vertex. Thus each pair of offsets accounts for at most one vertex.


In particular at a reduced new-letter concatenation the amount of ambient cancellation is at most \(B\), by applying the bound to the reversed inverse of the first block and the second block. Take the three words \(u^L,u^{-L},v^L\) with \(L=4B+10\). Their ambient lengths are at least \(L\) by cyclic reduction of a nonidentity power. The tripod center \(p\) of their three vertices lies within \(B\) of the ambient identity and on at least one of the three geodesics from it. Indeed it is a longest pairwise common-prefix vertex. The first directions from \(p\) to the three vertices are different and remain so when any of the three words is extended in reduced new letters, since cancellation eats at most \(B\) from the original end.

The map for \(p\) is available as a prefix after reduction of an expanded power. On \(|z-x|<r_n/3\) each of these polynomially long initial powers stays in the open charts: after every completed return the displacement from its initial point is at most \(O(L e^{-\delta n} r_n)=o(r_n)\), and the log derivative of each completed sequence is \(O(L e^{-\delta n})=o(1)\). This concerns the completed return steps, not their interiors, for which the original chart controls apply. In particular \(P=T_p\) has log derivative variation \(o(1)\) on this interval, by the intermediate variation estimate even if the prefix ends within a return. Put \(d=P'(x)\), \(x_*=P(x)\). The image contains the interval of radius \(d r_n/4\) about \(x_*\) in a length chart, with \(d r_n=o(1)\) by the prefix derivative bounds (intermediate derivatives are bounded by \(O(e^{\delta n})\) using the return endpoint and the corresponding original prefix). Use radius
\[
                            r_*=d r_n/100 .
\]

If the interval of radius \(r_*\) at \(x_*\) misses \(Q\), consider the returns \(p^{-1}g p,p^{-1}h p\) and their inverses. These are defined in a neighborhood of the interval of radius \(r_*/2\) there, have displacement \(o(r_*)\) and absolute log derivative \(o(1)\) by conjugation and the variation of \(P'\) in logarithms. Their endpoints still miss \(Q\). On reducing these words every step must be a tie throughout that smaller open interval. Indeed generically all steps have open alternatives. A first strict step could not be initial since the preceding tie path would put the start in \(Q\). A last strict step could not be final for the same reason at the end, and final followed by initial with only ties between is impossible by Section 1. Thus no strict step occurs on the dense open set, hence none anywhere by openness. Since every intermediate image is open, every step is then a tie. Section 2 gives a contradiction for large \(n\), because the two conjugates are formally noncommuting.

Otherwise choose an open subinterval there in \(Q\) with constant preferred choice (possibly none). Among the three initial powers select one whose initial direction from \(p\) is not preferred. Start from a point \(z_*\) in that subinterval, apply \(p^{-1}\) and this power, and then extend by arbitrarily many reduced new letters. The chosen power ends within \(r_n/20\) of \(x\), as \(P^{-1}(z_*)\) is within \(2r_n/100\) and the power has displacement \(o(r_n)\). For the next \(m\) steps choose new letters keeping the center image within \(r_n/10\) of \(x\), by moving left or fixing it when at or to the right of \(x\), and the opposite when to its left. Each of three inverse pairs has such a choice by monotonicity and inversion. The movements are less than \(r_n/100\), and avoiding the inverse of the previous letter leaves at least two choices. Each new letter has absolute log derivative below \(1/100\) on the interval of radius \(r_n/5\) at \(x\), for large \(n\).

For this fixed large \(n\), take a sufficiently small constant \(\rho>0\). The starting interval of radius \(\rho e^{-m/100}\) about \(z_*\) remains in the chosen subinterval, and all selected words are defined on it. Indeed \(p^{-1}\) and the initial power have bounded derivatives on a fixed smaller closed neighborhood and their composite has derivative bounded below by a positive constant there. During the extension the radius about the center trajectory increases by at most \(e^{m/100}\) times the radius after the initial part. Taking \(\rho\) small ensures the required chart room. Each final image has length at least \(c_n e^{-2m/100}\) with \(c_n>0\) independent of \(m\).

There are at least \(2^m\) distinct reduced ambient words from \(p\), since the new words are distinct and one prepends \(p^{-1}\). Their lengths are at most \(B+R(L+m)\), and their first letters are the chosen nonpreferred direction by the tripod argument. Keep those of one common length, losing at most the length bound plus one as a factor. Their images are disjoint by Section 1, contradicting finite length as \(m\to\infty\). This excludes noncommutation also in this case.

All returns in a bin thus commute formally. There are at most \(4n+1\) of them: if one is nontrivial, commuting elements preserve its unique translation axis in the ambient word tree and act by translations there. The axis comes from repeating the cyclic reduction in both directions and translating back, and is exactly the locus of minimal displacement since distance off it adds twice that distance. Translation determines the element by freeness on vertices; its signed length has modulus at most \(2n\). If all returns are trivial there is only one. The number of endpoint bins is \(O(e^{5\delta n})\) and of log derivative bins \(O((1+n)e^{\delta n})\). This proves (4).
### 4. A reversible walk on the labels

Set \(w_a(x)={\bf1}_{K_a}(x)\min(1,T_a'(x))\), extended by zero. The measure \(w_a(x)\,dx\) is carried to \(w_{\bar a}(y)\,dy\) by \(y=T_a x\). At each \(x\) take step \(a\) with probability \(\lambda w_a(x)\), with a fixed sufficiently small \(\lambda>0\) giving total move probability at most \(1/2\), and stay otherwise, using a separate empty label. The walk preserves \(dx/|X|\), and its Markov operator \(P\) on that probability space is a positive semidefinite self-adjoint contraction: \(2P-I\) is itself a reversible Markov operator. We retain the labels, even when the point alone would not distinguish them.

Start at stationarity. Let \(Z_j\) be the log derivative of step \(j\), zero on a stay. These bounded variables are antisymmetric on reversing the labeled step. Put \(f(x)\) equal to the conditional mean of the outgoing log derivative. The incoming conditional mean at the same point is \(-f(x)\). Hence for \(l\ge1\)
\[
                  \mathbb E[Z_j Z_{j+l}]=-\langle f,P^{l-1}f\rangle\le0 .
\]
This follows by conditioning at the end of step \(j\) and using the Markov property. Every partial sum through \(j\le n\) has second moment at most \(n\|Z_1\|_\infty^2\). The probability that any such sum exceeds \(\epsilon n\) in absolute value tends to zero. Indeed check a fixed sufficiently fine subdivision of \([0,n]\) using the second moment estimate with threshold \(\epsilon n/2\), then use the bounded increments, rounding to integer times. This works for every fixed \(\epsilon>0\).

Write \(\nu_x^n\) for the distribution of the ambient reduced word after \(n\) steps starting at \(x\), deleting stays. All its prefixes on a path have derivatives given by partial sums in logarithms along the original path, since at each erased subwalk the map cancels identically. Consequently the mean entropy
\[
           H_n=\int_X H(\nu_x^n)\frac{dx}{|X|},\qquad
           H(\nu)=-\sum_v \nu(v)\log\nu(v)
\]
satisfies \(H_n=o(n)\). For the paths with all partial sums within the bound, (4) with \(\delta=\epsilon\) gives conditional entropy at most \(7\epsilon n+O(\log(n+1))\) at each start. All other paths have entropy at most \(n\log(1+\#\{\text{letters}\})\) conditionally and have vanishing mean probability. Split by the event at a further cost at most \(\log 2\), then let \(\epsilon\) tend to zero. These are finite distributions with measurable coefficients.

For a letter \(a\) let \(a\nu\) mean prepend \(a\) and freely reduce, a permutation of the free group. Conditional on the first step, the distributions mixing to \(\nu_x^{n+1}\) are \(a\nu_{T_a x}^n\) and, for a stay, \(\nu_x^n\). Their mean entropies integrated over the starts give \(H_n\) by stationarity. Thus \(H_{n+1}-H_n\) equals the integrated probability-weighted relative entropy of each component with respect to the mixture, by expanding the finite sums. This is nonnegative and bounds from below a quarter of the corresponding mean squared \(\ell^1\) difference: for probabilities \(p,q\) the relative entropy is at least \(2(1-\sum\sqrt{p q})=\sum(\sqrt p-\sqrt q)^2\) by \(-\log t\ge1-t\) applied to \(\sqrt{q/p}\), and use Cauchy-Schwarz. Along a subsequence the increments tend to zero by sublinear growth. Since stays have probability at least \(1/2\), the triangle inequality through the mixture gives
\[
        \sum_a\int w_a(x)\|\nu_x^n-a\nu_{T_a x}^n\|_1\,dx\longrightarrow0      \tag{5}
\]
on that subsequence. All expressions for a step of weight zero can be taken as zero after weighting.

### 5. Paying each edge once

Let \(Y\) be the union of the compact-edge orbits meeting \(M\), a Borel set by the countable words and the chart domains. On \(Y\) each point has exactly one reduced word leading along compact edges to \(M\), allowing the empty word. Existence follows by reduction and uniqueness by reversing one word and following another, using Section 1. Allocate to the first letter of that word a unit at that point if the word is nonempty, allocating nothing on \(M\). The allocations \(p_a(x)\) are measurable. For each edge in \(Y\), exactly one of its two ends allocates to it, since prepending the edge to the return word at the other end and reducing gives the unique return word here.

On \(X\setminus Y\) let \(p_a(x)\) be the \(\nu_x^n\)-probability that the reduced word starts with \(a\). Then \(\sum_a p_a\le1\). The probability of starting with \(a\) under \(a\nu_{T_a x}^n\) is exactly \(1-p_{\bar a}(T_a x)\), since prepending cancels only against \(\bar a\) and the remaining reduced suffix then cannot start with \(a\). Thus in both regions
\[
   \sum_i\int w_i(x)\,|1-p_i(x)-p_{\bar i}(T_i x)|\,dx=o(1)
\]
by (5), summing once per type. Change variables at the second end. The cost on the left of (1) excluding \(|M|\) equals \(\int \sum_a w_a p_a\,dx+o(1)\), which is at most \(|X|-|M|+o(1)\). This proves (1).

