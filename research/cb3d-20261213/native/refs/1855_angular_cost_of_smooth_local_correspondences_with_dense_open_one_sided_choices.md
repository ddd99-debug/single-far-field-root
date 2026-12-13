# Angular cost of smooth correspondences with dense open local choices

## Statement

Let \(X\) be a finite disjoint union of finite circles with length \(dx\). An edge type \(i\) is an increasing \(C^2\) diffeomorphism \(T_i\) between open arcs, with the two ends distinguished. Use letters \(i,\bar i\), with inverse letter corresponding to the inverse map. There are finitely many types. Write \(D_a\) for the open source arc of letter \(a\). There is a compact set \(K_i\subset D_i\) of edges to charge and \(K_{\bar i}=T_i K_i\). No invariance of the compact sets under the other maps is required.

Suppose there are open sets \(O_a\subset D_a\) for all letters, pairwise disjoint on \(X\). For each type the two sets
\[
            O_i,\qquad T_i^{-1}O_{\bar i}
\]
are disjoint with dense union in \(D_i\). Also let \(M\) be an open set disjoint from all \(O_a\). Then
\[
 |M|+\sum_i\int_{K_i}\min(1,T_i'(x))\,dx\ \le\ |X|.               \tag{1}
\]
The sum is over types once, not both directions. In particular, the complementary sets of the dense unions may have positive length. The result still holds for a countable collection by finite restriction. It requires disjointness for the open choices on the arcs, even when the compact sets are small.

## Proof

Use chronological order for words. The empty word is allowed. A word is defined along compact sets at \(x\) if each successive letter has the corresponding point in its \(K_a\). Its map is then defined on an open interval about \(x\). Free reduction preserves the map there, by actual cancellation, and the intermediate steps left after reduction are a subsequence of the original steps.

### 1. The constraint on an interval

For a letter \(a\) call the sign initial if the argument lies in \(O_a\), final if its image lies in \(O_{\bar a}\). On any interval where finitely many given words are defined with all intermediate steps in their open arcs, a dense open set has a strict sign at every step of every word. This follows by pulling back the dense open alternatives by the intermediate diffeomorphisms. Along a reduced word, after the first final sign all remaining signs must be final when strict, by disjointness and absence of backtracking. In particular if on a subinterval one sign is everywhere final, the image after all steps lies on a dense open subset in the last arrival set \(O_{\bar a}\), where \(a\) is the last letter.

Here and below this gives a disjointness assertion for two different words of the same length **provided the last place at which the letters differ is at or after a forced final sign in both words**. Indeed, cancel a common suffix using injectivity, and the two earlier images are disjoint open intervals since any intersection would meet two disjoint open sets simultaneously by density. We will ensure the proviso by retaining words with the same initial block.

A nonempty reduced word cannot start and finish in \(M\) even just at one point. An open interval about that point would still start and finish there, with a dense set of strict signs, and the first would have to be final.

### 2. An obstruction to small return maps

Fix an interval \(I=(-r,r)\) in a length coordinate. Suppose two words \(g,h\) and their inverses are defined throughout \(I\), with every intermediate map in its open chart, and represent noncommuting elements of the free group on the letters. We claim that this is impossible if their maps on \(I\) are sufficiently close to the identity, with displacement at most \(\eta r\) and absolute log derivative at most \(\eta\), for an absolute small \(\eta>0\). For instance take \(\eta=10^{-5}\).

We include the group details. Noncommuting words \(g,h\) freely generate on this pair. Indeed, their subgroup acts freely on the ambient word tree by left multiplication. The quotient is a graph with this tree as its universal cover, so the subgroup is free by a spanning tree, of rank at most two by abelianization and exactly two by noncommutation. The epimorphism from the rank two group onto this subgroup is injective: a finite-rank free group is residually finite by extending the partial permutations of a finite simple path spelling a given nonempty reduced word to permutations on its vertices, one permutation per generator. Reduction ensures no conflicting prescriptions, and the path endpoints differ. A surjective endomorphism induces an injection, hence a permutation, on homomorphisms to each fixed finite group by precomposition. Thus any kernel element dies in every finite quotient. This proves the assertion after identifying the subgroup with a rank two free group.

Now use four new free generators \(c_j=g^j h g^{-j}\), \(1\le j\le4\). Freeness follows by combining runs with equal \(j\), leaving nonzero powers of \(g\) between nonzero powers of \(h\). On \((-r/2,r/2)\) these generators and their inverses have displacement below \(r/100\) and log derivative in \((-1/100,1/100)\). They are mutual inverses on the relevant overlaps. All intermediate maps of these words are defined there.

There is a finite number \(L\ge1\), depending on the words, such that two reduced expressions in the new generators with different first new letters have reduced ambient words with common prefix shorter than \(L\). To see this, let \(R\) bound the lengths of the expanded new letters. A common prefix vertex in the ambient word tree lies on both expanded paths, since it lies on their geodesics. On each path a new-letter prefix vertex is within distance \(R\) of that vertex. The two new-letter prefixes then differ by an element in the ambient ball of radius \(2R\). Only finitely many subgroup elements lie there, so their new lengths are bounded by a constant \(B\). But the distance in the new tree is the sum of the two prefix lengths there. Therefore the ambient common prefix has length at most \(RB+R\). This reasoning includes an empty prefix.

Choose a point \(z\in(-r/8,r/8)\) at which all words of ambient length at most \(L\) that are defined in the open charts have strict signs at every step. This is possible by the dense open property on their domains, omitting domain boundaries, with finitely many words. Fix a neighborhood of \(z\) of radius \(\rho<r/16\) where those defined prefixes remain defined with those signs. Among length \(L\) prefixes at \(z\), at most one can have every sign initial, by disjointness of initial choices at every vertex. Thus at most one first new letter can occur for a reduced expression with ambient length at least \(L\) and this exceptional prefix. Forbid that first letter if it exists.

Build reduced expressions of \(m\) new letters, keeping the images of \(z\) in \([-r/8,r/8]\). Whenever the image is nonnegative choose a map moving it to the left or fixing it; whenever negative choose the opposite. Each inverse pair has an option by monotonicity and inversion, and the displacements are small enough. Excluding the forbidden first letter or the inverse of the preceding letter still leaves at least three choices. There are at least \(3^m\) distinct resulting free words. Their ambient reduced lengths are at most \(Rm\), and for all sufficiently large \(m\) all are at least \(L\) by finiteness of the smaller ambient ball and freeness.

All the expanded maps on \((z-\rho e^{-m/100},z+\rho e^{-m/100})\) stay in the required open charts, by the derivative bound for each new step and the room around the center trajectory. Reduction keeps the maps there. Each image has length at least \(2\rho e^{-2m/100}\) and lies in \(I\). By the forbidden choice and the neighborhood at \(z\), the first \(L\) ambient letters of each reduced word include a forced final sign on this small interval. Retain a common length and a common prefix of length \(L\), losing at most a factor \((Rm+1)\) times the fixed number of such prefixes. By Section 1 all retained images are disjoint. Their total length tends to infinity, a contradiction.

### 3. Subexponential counts at small derivative growth

Fix \(0<\epsilon<1\). At any \(x\) consider the reduced words of length at most \(n\) defined along compact sets such that every prefix map \(F\) satisfies
\[
                   |\log F'(x)|\le\epsilon n .
\]
For all large \(n\) their number is bounded uniformly by
\[
                     C(1+n)^3 e^{6\epsilon n}.                       \tag{2}
\]
Constants may depend on the finite system and the threshold on \(\epsilon\).

In fact every such word is defined on the interval of radius \(r_n=e^{-3\epsilon n}\) at \(x\). Each prefix log derivative differs there from its center value by \(o(1)\) uniformly. Take fixed collars of all the compact sets inside their open source arcs with a uniform bound \(C_0\) for the first derivatives of the letter log derivatives. By induction all intermediate differences from the center trajectory are at most \(2 e^{\epsilon n}r_n\): the sum of log derivative errors from previous image intervals is at most \(2n C_0 e^{\epsilon n}r_n=o(1)\), and integration gives the stated bound, within the collars for large \(n\).

Group the words by output circle and endpoint in arcs of length at most \(e^{-5\epsilon n}\) using \(O(e^{5\epsilon n})\) bins, and by log derivative at \(x\) in bins of width \(\eta/100\) in the indicated range. In a group with one chosen word \(w_0\), the returns \(w w_0^{-1}\) and their inverses are defined on the interval of radius \(r_n/4\) at \(x\). Indeed both maps from the original interval have comparable derivatives, their center separation is \(o(e^{-\epsilon n}r_n)\), and the inverse of either can be used after the other on this smaller interval. Each return displacement at the center is \(o(r_n)\) by the inverse derivative bound, with absolute log derivative at most \(\eta/50\) on the smaller interval for large \(n\). Hence they satisfy Section 2, including the displacement bound there. All the returns in a group must commute in the free group.

There are at most \(4n+1\) such distinct elements. If there is a nontrivial one its centralizer acts by translations on its invariant line in the word tree, the line obtained by repeating its cyclic reduction in both directions and translating back. This line is unique since displacement away from it increases by twice the distance to it; a commuting element preserves the line and cannot reverse its translation direction. The integer translation determines the element by freeness on vertices, and has size at most word length, here at most \(2n\). The group with no nontrivial return has size one. This proves (2).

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
satisfies \(H_n=o(n)\). For the paths with all partial sums within the bound, (2) gives conditional entropy at most \(6\epsilon n+O(\log(n+1))\) at each start. All other paths have entropy at most \(n\log(1+\#\{\text{letters}\})\) conditionally and have vanishing mean probability. Split by the event at a further cost at most \(\log 2\), then let \(\epsilon\) tend to zero. These are finite distributions with measurable coefficients.

For a letter \(a\) let \(a\nu\) mean prepend \(a\) and freely reduce, a permutation of the free group. Conditional on the first step, the distributions mixing to \(\nu_x^{n+1}\) are \(a\nu_{T_a x}^n\) and, for a stay, \(\nu_x^n\). Their mean entropies integrated over the starts give \(H_n\) by stationarity. Thus \(H_{n+1}-H_n\) equals the integrated probability-weighted relative entropy of each component with respect to the mixture, by expanding the finite sums. This is nonnegative and bounds from below a quarter of the corresponding mean squared \(\ell^1\) difference: for probabilities \(p,q\) the relative entropy is at least \(2(1-\sum\sqrt{p q})=\sum(\sqrt p-\sqrt q)^2\) by \(-\log t\ge1-t\) applied to \(\sqrt{q/p}\), and use Cauchy-Schwarz. Along a subsequence the increments tend to zero by sublinear growth. Since stays have probability at least \(1/2\), the triangle inequality through the mixture gives
\[
        \sum_a\int w_a(x)\|\nu_x^n-a\nu_{T_a x}^n\|_1\,dx\longrightarrow0      \tag{3}
\]
on that subsequence. All expressions for a step of weight zero can be taken as zero after weighting.

### 5. Paying each edge once

Let \(Y\) be the union of the compact-edge orbits meeting \(M\), a Borel set by the countable words and the chart domains. On \(Y\) each point has exactly one reduced word leading along compact edges to \(M\), allowing the empty word. Existence follows by reduction and uniqueness by reversing one word and following another, using Section 1. Allocate to the first letter of that word a unit at that point if the word is nonempty, allocating nothing on \(M\). The allocations \(p_a(x)\) are measurable. For each edge in \(Y\), exactly one of its two ends allocates to it, since prepending the edge to the return word at the other end and reducing gives the unique return word here.

On \(X\setminus Y\) let \(p_a(x)\) be the \(\nu_x^n\)-probability that the reduced word starts with \(a\). Then \(\sum_a p_a\le1\). The probability of starting with \(a\) under \(a\nu_{T_a x}^n\) is exactly \(1-p_{\bar a}(T_a x)\), since prepending cancels only against \(\bar a\) and the remaining reduced suffix then cannot start with \(a\). Thus in both regions
\[
   \sum_i\int w_i(x)\,|1-p_i(x)-p_{\bar i}(T_i x)|\,dx=o(1)
\]
by (3), summing once per type. Change variables at the second end. The cost on the left of (1) excluding \(|M|\) equals \(\int \sum_a w_a p_a\,dx+o(1)\), which is at most \(|X|-|M|+o(1)\). This proves (1).

