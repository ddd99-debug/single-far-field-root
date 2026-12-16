# NBM30. A paired planar counting test and a phase countertest

## 1. Synchronized planar counting

Suppose a directed paired graph uses vertices $(u,v)$ from two directed planar multigraphs with simple, loop-free underlying graphs. Each paired edge projects to an edge of each of them with a common label among $q$ choices. Assume at most one edge of a given label enters or leaves a given vertex of either projection, meaning at most one entering and at most one leaving, and the paired graph has the same uniqueness. Edges run from one stage to the next. They may, for instance, model lifting a finite family of paths between successive target heights. This description is a hypothesis.

If at most $b$ edges connect any one directed pair of paired vertices, every finite induced paired subgraph on $U$ vertices has at most
\[
                   (10T+b(q/T)^2)\,|U|                             \tag{1}
\]
edges, for any $T\ge1$. Indeed project the finite graph and count parallel multiplicities in each projection by the number of distinct projected edges there, not the number of paired lifts. In the simple planar graphs assign each edge to one of its endpoints so that at most five are assigned to each vertex. This follows by deleting a vertex of degree at most five successively using the planar edge bound, assigning its then incident edges to that vertex. For any edge whose first projection joins two vertices with multiplicity $\le T$, assign it to the paired endpoint dictated by that first projected assignment. A paired vertex receives at most $5T$ such edges by uniqueness of the directed label at that vertex. Treat the remaining edges with second projected multiplicity $\le T$ by the other assignment. Every remaining paired edge has both multiplicities above $T$. From its source, each projection has at most $q/T$ available targets of this kind. The hypothesis on $b$ gives (1).

For fixed $b$ and sufficiently large fixed $q$ this bound with $T=q^{2/3}$ is strictly less than $q|U|$. Thus the finite-energy expansion argument from NRA30-01 would force more than $b$ genuinely simultaneous parallel edges under its corresponding assumptions on the **paired** graph. Precisely, from a root give nonnegative lengths to edges and use shortest directed distances $d$ from the root. Suppose the vertices with $d<1$ form a finite set, each having $q$ outgoing edges. If the sum of squared lengths out of this set tends to zero over successive graphs, (1) cannot hold uniformly. To verify this use $f=(1-d)_+$ and $\delta=q-10T-b(q/T)^2>0$. At every positive level $f^2>t$ at least $\delta|\{f^2>t\}|$ edges leave by (1). Integrating in $t$ gives
\[
     \delta\sum f^2
      \le\sum_{u\to w}(f(u)^2-f(w)^2)_+
      \le 2(q\sum f^2)^{1/2}(\sum_{\{f(u)>0\}}\mathrm{length}_{uw}^2)^{1/2}.
\]
Since $f$ at the root is 1 this is impossible. This counting argument avoids the generally false claim that a subgraph of a product of planar graphs always has bounded arboricity. The labels and both uniqueness conditions matter.

A direct application to NBM30-common has two gaps. That motion is close in the two projected heights on the scaled paths and does not give exact joint vertices with an entering label uniquely specified. Also the finite-energy bounds on the separate projections in NRA30-01 do not add to a summed bound over paired edges without a multiplicity estimate. For example one projected edge can be repeated for every one of many second-coordinate vertices with the same directed label. This observation does not preclude a different choice of graph or length.

## 2. Exact odd offsets defeat leading-order motion and phase alone

Here is a local analytic model of the terminal tests. It is **not** a physical double wall or Helmholtz solution. Put $v=\log M$, $\delta=1/v$, $b=\pi/k$ and on
\[
         |\Re t|\le M v,\qquad |\Im t|\le 4M/k
\]
take
\[
  C=t,\quad x=\delta\left(1+t/(4Mv)\right),\quad y=-x,\quad
  A=t+b+y-x .
\]
The two small charts are disjoint for large $M$ and separated by order $\delta$. Both are affine and nondegenerate. For each sign define the squared anchor functions on these **two local disjoint charts** by
\[
           P_\sigma(y)=(C-y)e^{\sigma ik(C+y)},\qquad
                    P_\sigma(x)=-P_\sigma(y).
\]
They are holomorphic since either coordinate recovers $t$. Individual analytic square roots can be used near the two terminal banks where $C-y$ is nonzero. There is no global analytic field postulated between the charts. The low sign transfer is exact. On both banks where $\max_\sigma|P_\sigma|=e^{2M}$, the $C$ phase and the actual log-modulus formula hold to $o(1)$ with the small endpoint retained. For the other sign tests the exact ratio is
\[
 \frac{(A-x)e^{\sigma ik(A+x)}}{P_\sigma(x)}
                  =\frac{A-x}{C-y}
                  =1+\frac{b+2(y-x)}{C-y}.                           \tag{2}
\]
Thus even on compact bank windows the leading formulas of NBM30-local have relative errors $O(1/M)$, while the difference $A-C$ stays within $o(1)$ of the nonzero odd shift $b$. The unfactored first correction in (2) has size comparable with $1/M$ on those windows. The opposite signs have exactly the same defect there.

For example run planar Brownian motion in $t$ starting at $iM/v$ until the first bank or vertical side. The horizontal boundaries at $|\Im t|=4M/k$ are inaccessible before the banks by continuity. The vertical exit probability is $O(e^{-c v})$ by the strip argument of N191. Throughout this box the first bank cannot be reached at $|\Im t|<2M/k-C_k\log M$ for large fixed $C_k$, by the upper bound $|t-y|\le C Mv$. Both lines at $|\Im t|=2M/k+C_k\log M$ already exceed the bank threshold. Hence, by continuation to these latter lines as in NBM30-amplify, the scaled joint exit law is the common strip law from zero. The displacement $A-C$ differs from its initial value uniformly by $O(\delta)$ and its normalized bracket tends to zero by the affine formulas and the expected strip exit time. Approaching zero of the large coordinates can also be excluded up to radius $M^{1/2}$ at a cost $O(\log v/v)$ by the strip Green test. Thus common signed clocks and the odd-lattice limit even with one more absolute power of precision do not alone contradict a chain. The physical mixed equation and radial weights recovered to higher accuracy in N203 or N221 contain information absent from this model.
