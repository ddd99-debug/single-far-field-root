# NFV42-6. Exact high-girth countertest with the full radial kernel, and a nonaffine distinction

This is **not a CB pair**. It tests an attempted implication from scalar closed Volterra operators, two-entry independence, and singular through traces to $e<2n$ in the absence of a global restriction on each real edge. At every fixed $k>0$ there are finite connected simple bipartite diagrams of arbitrarily large girth and arbitrarily large $e/n$ with the following properties.

* Positions are distinct and holomorphic through the common terminal, and all true edge equations use $V(u)=(k^2+u^{-2})/4$. Every vertex has a single genuinely singular pair of input functions.
* Every closed transfer is identically the identity on arbitrary input. Each edge carries linearly independent local entries, a noncharacteristic common zero graph and a nonconstant projective transverse derivative.
* All edge heights $x_i+x_j$ are nonconstant, but each edge has $x_i-x_j$ constant. Thus these diagrams cannot come from the real complete outer wall in the question.

In particular excluding only constant-height edges does not suffice for an unrestricted through-count argument.

## 1. Finite graphs

Fix an integer $p\ge3$ and use lower vertices the $p$-subsets of $\{1,\ldots,l\}$ and upper vertices the $(p+1)$-subsets. Join by containment. For every prescribed finite girth cutoff there is a subgraph of large density retaining every lower neighbor of each retained upper vertex. Here is a direct existence proof.

Retain each upper vertex independently with probability $\eta/l$ for fixed $\eta>0$ and $l>\eta$, and keep the lower vertices. For a simple cycle of length $2q$ choose its first lower set, then successively add and remove one element at each step. The last addition must be from the first set, since the penultimate lower set differs from it and returns to it by a single exchange. Thus there are $O_{p,q}(l^{p+q-1})$ possible such cycles. The $q$ distinct upper vertices survive with probability $(\eta/l)^q$. Summing to any fixed cutoff gives expected number of short cycles $O(l^{p-1})$. Delete one upper vertex per surviving short cycle. The expected remaining upper count is at least
\[
                  \frac{\eta}{l}\binom l{p+1}-O(l^{p-1}).
\]
Since there are $\binom lp$ lower vertices, for any fixed $p$ we can make the remaining upper to lower ratio arbitrarily large by choosing $\eta$ and then $l$ sufficiently large. Each remaining upper vertex has degree $p+1$, so taking $p$ large too makes $e/n$ arbitrarily large. Keep a connected component of at least the average density. Deletion cannot create new cycles.

## 2. Actual analytic kernels and full cancellation

Assign nonzero real shifts $b_r$ with all subset sums distinct, for example binary powers. Give the vertex $I$ coordinate $x_I(s)=s+\sum_{r\in I} b_r$. Work on a small common complex disk about zero, so that the position disks are pairwise disjoint. For increasing edge $I\to I\cup\{r\}$ its directed difference is exactly $-b_r$. Choose a common ordinary base $s_0$ on the disk, away from the intended terminal, and fixed opposite tests $T_I$ avoiding all disks. Use the homogeneous weighted leg operators of NFV42-2. The normalized transfer on each edge is the exact Volterra map $G_{JI}^{-1}G_{IJ}$ of NFV42-3.

For clarity the formal gauge used here works to **all** orders with no extra logarithmic branches. Set $u=X-t$ and use a formal parameter $\lambda$. One simultaneous solution to the recursion of NFV42-2 (2) is
\[
 \sum_{n\ge0} g_n(u)\lambda^{-n}
 =\exp\big((\nu-\lambda)u/2\big)\,
       \sum_{j\ge0}\beta_j(\nu u)^{-j},\qquad
 \nu=\lambda(1-k^2/\lambda^2)^{1/2},
\]
where $\beta_0=1,\quad\beta_{j+1}=(j+\tfrac12)^2\beta_j/(j+1)$.
Indeed the formal equation for the sum is $g_{uu}+\lambda g_u+V(u)g=0$. Removing the exponential gives $B''+B'+B/(4v^2)=0$ in $v=\nu u$, which is exactly the stated recurrence. Each coefficient in $\lambda^{-1}$ is a finite Laurent polynomial in $u$. This calculation uses formal jets, with no asserted convergence of the displayed asymptotic series.

For the linear motions $x_I'=1$, the end symbol in this gauge at each edge is a constant-coefficient series in $D^{-1}$ depending only on its directed difference. The actual two anchored symbols are these end symbols with the vertex right factors of NFV42-2. Those factors cancel between successive transfers or conjugate a closed product at its starting vertex. In a closed word each label $r$ is added exactly as often as removed, by telescoping the indicator of $r$ in the current vertex. The end-symbol factors commute and cancel with their inverses. Thus the closed symbol is the identity to every order. Its actual kernel is analytic near the diagonal: each anchored leg has an analytic kernel on the separated charts, and inverses and finite compositions do also by the Volterra series. Hence its zero Taylor coefficients imply zero kernel. It suffices to shrink the common disk for the finitely many tree maps and fundamental circuits. Equivalently compose the kernels directly on a fixed sufficiently small convex disk. The exact identity holds for arbitrary analytic input with any common integration base in the disk.

## 3. Two singular inputs and genuine local zero fields

On a slit disk from zero take as root pair $F_0(s)=(s^{-1},s^{-2})$. Choose the base $s_0>0$ and transport by a tree, using the same regular unit kernel and the same lower base on every incidence. By §2 every other edge agrees. Every input has the form $F_I=F_0+\int_{s_0}^s K_I(s,v)F_0(v)\,dv$ with bounded analytic kernel on the full smaller disk. Along the positive ray the integral correction is at worst logarithmic in the first entry and $O(1/s)$ in the second. Every nonzero constant combination therefore remains genuinely singular.

On the product of two incident slit charts form the difference of the two one-sided fields with those input germs, with the other argument a free evaluation variable in its full small disk. These are exactly the Goursat legs with kernel $-\partial_u R$, solving $Z_{XY}=V(X-Y)Z$ by the mixed equation. Their difference vanishes on the specified graph by §2. No nonzero constant combination of the entries can vanish identically on the product: hold the opposite variable at its ordinary base, where its own leg has no integration interval, and approach the first terminal along the positive ray. The first leg still has the leading singularity just calculated. The transverse derivative on the common graph thus cannot have constant projective direction. Otherwise a nonzero constant linear combination would have zero value and zero Cauchy derivative there, contradicting uniqueness on the noncharacteristic analytic arc. Dividing by a local nonvanishing square root returns the unweighted radial equation. The same leading poles obstruct through-extension on any final slit access; the model needs no claim that a designated polar terminal is a positive-probability Brownian event.

## 4. What changes with nonparallel motions

For a further check take instead $x_i=f(s)+b_i$ on one side, $x_j=g(s)+c_j$ on the other, with $f-g$ and $f+g$ both nonconstant. Then **no four- or six-cycle** with distinct opposite coordinates can satisfy complete transfer. On any cycle the first-order test is the alternating sum of $H(f-g+\delta)$ over labels $\delta=b_i-c_j$, times $(f+g)'$. Since $f-g$ is nonconstant, the distinct simple poles of $H$ force equal counts of each label in the two directions. Adjacent labels cannot agree at a vertex. A four-cycle is therefore impossible. On a six-cycle there must be exactly three distinct labels, each occurring twice at opposite positions around the cycle. Indeed a label used more often would have at least four incidences in a cyclic list of six with no equal neighbors.

In the right gauge of §2, the oriented edge operators now depend on the two common motions and the label only, and reversing the edge takes the inverse. Thus on the six-cycle the log of the product through order minus three has only the pair-commutator terms left, since each oriented log occurs also with its negative. The leading coefficients around the list are $A,B,C,-A,-B,-C$ where, up to reversing the global order,
\[
                A=(f+g)'H(f-g+\delta_1),\quad
                B=-(f+g)'H(f-g+\delta_2),\quad
                C=(f+g)'H(f-g+\delta_3).
\]
The half-sum of commutators is, up to sign, $[A,B]+[A,C]+[B,C]=[A+B,B+C]$ with $[u,v]=vu'-uv'$. It cannot vanish: the ratio $(A+B)/(B+C)$ is nonconstant by the distinct poles at labels one and three. This is the same noncommutativity measured by NFV42-2. The argument does not rule out general longer cycles or all geometries.

None of the examples in §§1–3 uses a genuine far field, the full physical wall, or a pure incoming atom; its constant-radius edges are excluded on real complete wall branches. It tests only the proposed local inference. The real difference between physical and formal continuation, including affine comparisons in bounded cells, must be preserved.
