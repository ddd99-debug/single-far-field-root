# NBC41-01. Actual through-relations propagate on full interior components, even at rough terminal points

Use the axis-meeting, one-sheet Green alternative of N129, NRS-7, NRS-8 and N260. Thus $X=D\cup\{\infty\}$, $D=\mathbb C\setminus L$, where $L$ is a nondegenerate compact continuum in the signed meridian $K$ of the inner body. All statements use the two entries, the actual fixed plane and the physical continuation of its field. With $T$ in the exterior as in N129, write
\[
 F(s)=\sqrt{s-T}\,W(s,T),\qquad
 Z(a,c)=\sqrt{a-c}\,W(a,c),\qquad
 Z_{ac}=\tfrac14\big(k^2+(a-c)^{-2}\big)Z .
\]
Here $W$ is the two-entry cosine part, with its simultaneous sign, and the entire prescribed half-sum is retained in every regular term. Equality of one fixed-neighbor germ is not being used to identify profiles.

Consider an actual marked joint zero tail terminating at distinct $x,y\in L\cap K^\circ$. Assume the physical coordinate relation on the tail is $c=f(a)$ where $f$ is a holomorphic local diffeomorphism **through** $x$ with $f(x)=y$. This is an assumption on one germ, without an open arc on a boundary and without a regularity condition on $L$.

## 1. Local equation with unit transfer

On small separated physical disks about $x,y$ the actual germ has the representation
\[
  F(a)+\sigma F(c)+H(a,c)
   +\int_{a_0}^a K_1(a,c;s)F(s)\,ds
   +\int_{c_0}^c K_2(a,c;t)F(t)\,dt=0,\qquad |\sigma|=1.             \tag{1}
\]
The regular terms and scalar kernels are holomorphic on full smaller polydisks, including the two terminal centers. Choices of signs on the two initial branches are understood. To check the coefficient, use the full product of NRS-8. The continued zero is that of $\sqrt{a-c}\,(\pm W+H_{\rm entire})$. The fixed-neighbor traces at $T$ have coefficients of unit modulus since $W(s,T)$ and $W(T,s)$ agree up to sign by continuation of the radial symmetry, and the exchanged square roots differ by a factor $\pm i$. There is no multiplicity multiplier from a transported integral presentation. The local change-of-neighbor and rectangular Volterra proof of R2362 (4) expresses the field in terms of these two traces plus the stated integrals. In this use the kernels are those for the displayed $a,c$ equation. In detail choose compact paths from $T$ to two ordinary tail positions in $D$, then follow their coordinate tails in initially disjoint disks. Shrink each final disk to miss the compact initial path of the other coordinate; take still later interior centers $a_0,c_0$. The paths changing the opposite neighbor are separated from the corresponding final disk. The mixed Volterra equation first on the compact paths and then on the two separated disks has analytic kernels there by the factorial estimate for ordered iterates. The terms with integration of neither variable give the two traces with constant unit coefficients. The fixed initial vertical traces yield regular terms and the entire part is added once. This also proves (1) when the marked class is presented by N167, since continuation in the full product gives the actual germ, not just an arbitrary sum of independent inputs.

## 2. Full component continuation

Use a smaller open disk $U$ about $x$ and $V=f(U)$ about $y$ with closures in the respective charts, taking $f$ univalent on a neighborhood of $\bar U$. Each is chosen small enough that $L$ meets its exterior. Let $P$ be the component of $U\cap D$ containing the final tail and $Q$ the corresponding component of $V\cap D$. Then
\[
                                  f(P)=Q.                            \tag{2}
\]
Each component is simply connected. Indeed the complement in the sphere of $U\cap D$ is the connected union $L\cup U^c$. Filling the other complementary domain components of this continuum leaves a connected complement of $P$, and the same argument works for $Q$.

Here is the continuation argument without assuming local accessibility of the whole boundary. Start at a sufficiently late ordinary point. Restrict (1) to the graph, using any still smaller chart centers and absorbing the compact preceding integrals into $H$. On any path in $P$ the first input continues. After changing variables in the second integral, (1) is a scalar-kernel Volterra equation of the second kind for the two entries $F(f(s))$ with nonzero constant leading coefficient. It continues this germ on the entire path. For a piecewise smooth compact path the usual successive integrals have factorial bounds in path length; local uniqueness on overlaps gives the continued germs. One may equivalently use the primitives on the simply connected component. This gives a horizontal trace continuation along the image path in $K^\circ$. The actual full opposite profile also continues there: on the lifted path use the initial vertical profile and the new horizontal data at $T$ in the mixed Goursat construction of NRS-4 and NRS-7. The coordinate remains inside $K^\circ$ and the opposite variable in the exterior, so there is no moving diagonal collision. The result has the correct initial determinations, including all opposite continuations, by uniqueness. By the maximal first-inward definition the path therefore remains in $D$. This gives $f(P)\subset Q$ and reversing the two coordinates gives (2). The proof applies also to smaller Jordan disks with the stated compact containment and univalence. In particular a restriction of a graph to a tiny distorted disk along a word retains its **whole** component.

The germ (1) and the continued graph are genuine on this component. To keep the specific marked normalization, the configuration $(a,f(a))$ stays off the excluded diagonal and anchors and the coordinate continuation stays in $X$. Transport of the actual compact integral class in N129 along such paths is available by the moving-mark construction. Its continuation is single valued over the simply connected component. The continued zero identity holds by analytic continuation, with the given graph as one smooth normalized branch even at an isolated intersection with another branch. No new inverse determination can arise by looping in $P$.

## 3. A positive price consequence

There are only countably many choices of the analytic graph element $f$ through a terminal point needed here. It agrees on an open ordinary chart of the tail with an inverse graph from the countable normalization. Its continuation to an open disk through the end can be recorded with rational subdisks and countable ordinary chains, as in N262. The same holds for smaller rational chart choices with images under $f$, their components and the initial marked branch. The component argument uses disks containing the end, not necessarily centered at it.

On each such choice a given projected terminal Brownian germ has at most one $S$ lift of this type up to shortening: the final component and the marked analytic inverse chart on it are fixed. The same holds on the other side by (2). Partition by the first eligible choice. NGP40-01 §2 implies that both prices $r_x,r_y$ are positive for almost every such joint terminal under the charged path measure. No separate prime-end regularity or continuity of the uniformizing map at the terminal angle is used. This does not prove that arbitrary terminal edges have through-analytic physical relations, or that endpoints on the actual rim, many-sheet profiles, and several independent singular inputs satisfy (2).
