# N82. Contracting trees based only at the root and the angle cost of ties

This note uses the characteristic system, compact chart hypotheses and nondegeneracy alternatives of R2362. In particular the unknowns consist of the actual physical meridian coordinate and both trace components. The application to a natural core is conditional, as in R1860. There is no assertion that a general inner obstacle already supplies such a core.

## A root estimate suffices

Retain all hypotheses of R2362 except replace its derivative product condition (3) by
\[
    (h_{\mathrm{root}\leadsto v})'(t_{\rm root})\le C\gamma^{|v|}
                  \quad (0<\gamma<1)
\]
for every node of the rooted tree. The same extension through the root follows. A branch of length $n$ well inside the tree need not have any uniform bound at all in terms of $n$ alone.

Here are the changes in the proof. For $\gamma<\lambda<\lambda'<1$ take exactly the scaled radii
\[
 R_v=\left(\sup_{v\leadsto w}\lambda^{-|w|+|v|}
              (h_{v\leadsto w})'(t_v)\right)^{-1}.
\]
Each lies in $(0,1]$, by multiplication by the derivative on the one finite path up to $v$, which is strictly positive. No positive lower bound independent of $v$ is needed. For a child $w$, $h_e'(t_v)R_v\le\lambda R_w$. Write the centered map as $\varphi_e(u)$. Its derivative at zero has a uniform positive lower bound and the chart second derivatives are uniformly bounded by compactness. Therefore
\[
   |\varphi_e(u)|/R_w\le\lambda(1+C_1 |u|)|u|/R_v
                       \le\lambda' |u|/R_v
       \quad (|u|\le rR_v)
\]
for a common small $r>0$.

The equations of R2362 through (7) are local and use no length estimate on paths. In particular after solving the uniformly invertible minors in its three alternatives they prescribe the derivative $H_v$ of the three unknown entries by a sum of uniformly bounded matrix multiples of $H_w(\varphi_e(u))\varphi_e'(u)$. The matrices depend analytically with uniform local bounds on integrated entries, and on path integrals of these entries with at most one derivative under the integral. Any fourth auxiliary exit coordinate in solving a minor is discarded as in R2362. The true center values are fixed. Use Taylor polynomials of the **unscaled derivatives** $H_v$ through a common degree $N$. On disks $|u|\le r R_v$ put a unit sup ball about them with differences divided by $(|u|/R_v)^N$. Division by $u^N$ in each chart, with the constant factor $R_v^N$, gives a complete space. For each fixed $N$ the polynomials are uniformly bounded after shrinking $r$, with the ultimate bound depending only on the center values and first derivative bound. All unscaled jets of each fixed order are bounded on the compact charts.

For two families at distance $D$, put $s=|u|/R_v$. Integrated entry differences and path-integral differences are at most $C_2rs^N D$, since lengths are at most $r$, child arguments have even smaller scaled modulus, and evaluation of derivatives in (7) uses unscaled derivatives. The explicit child derivative differences are bounded by $(\lambda')^N s^N D$. Hence the mapping has Lipschitz constant at most $C_3(r+(\lambda')^N)$, with no inverse of $R_v$ in $C_3$. Choose $N$ then $r$. Its defect on the polynomial centers vanishes through degree $N$ by the true equations, with a uniform $O_N(s^{N+1})$ estimate by Cauchy on a slightly larger *scaled* disk. After decreasing $r$ this gives a self-map and contraction. The true smooth derivatives on real intervals belong to the corresponding ball by Taylor's formula. Uniqueness of the real contraction and then one-sided holomorphic boundary uniqueness give the claim. This argument is insensitive to very long chains of expansion away from the root if the stated root bound holds.

## A bounded change of scale on any fixed compact set of steps

Use finitely many compact sets of admissible choices. A choice at a point $v$ specifies either a pair of steps or a single step with an ordinary exit that provides the other equation. The choices have compact graphs in the indicated charts, and the uniform buffers, identities and ranks of R2362 hold for each. Child locations are continuous within a chart, and every derivative is positive. The ambient space $X$ consists of the two compact parameter circles. Assume a natural core so no tree as above is possible. For any $\delta>0$ there is a bounded Borel function $f$ on $X$ such that every admissible choice has a step $e$ from $v$ to $w$ with
\[
                \log T_e'(v)+f(w)-f(v)\ge-\delta .                \tag{1}
\]
Here $T_e$ is the parameter map. This is a necessary constraint on every finite selection of the actual smooth arcs in the above setup.

Indeed start $f_0=0$ and at each point take
\[
 f_{j+1}(v)=\min\left(0,\min_{\mathcal C(v)}
        \max_{e\in\mathcal C(v)}\{\log T_e'(v)+\delta+f_j(T_ev)\}\right),
\]
where the inner minimum ranges over choices there, with empty minimum $+\infty$. These finite-valued functions are nonincreasing in the index and lower semicontinuous by compactness of graphs. Suppose their minima tend to $-\infty$. Start at a minimizing vertex for $f_j$ and take optimizing children whenever the remaining value is negative. Each child's value can exceed its parent's by at most a fixed constant, since log derivatives are bounded. Thus the depths at which all branches still continue tend to infinity. Along every such path of length $l$ the sum of the log derivatives plus $l\delta$ is at most
$f_j(v_{\rm root})-f_{j-l}(v_l)\le0$
by global minimality and monotonicity in the index. By compactness and diagonal extraction this yields a tree with the root estimate, contradicting naturality by the first part. Thus the limit $f$ is bounded. Passing to the limit separately on each fixed choice proves (1), since each choice has at most two children.

## A resulting necessary condition for a high-cost family

In a selected finite system of undirected compact edges suppose any two distinct edges at a vertex are an allowed choice, and on a Borel set $M$ each single edge is also an allowed choice through an ordinary exit. These are additional requirements on the *selected charts*, including compact uniform rank. Count each undirected type once, using inverse charts at the opposite ends. Let $W$ be their total cost $\sum_e\int \min(1,T_e')\,dv$. For every $\delta>0$ and $f$ above,
\[
 \sum_e\int_{\{|\log T_e'+f\circ T_e-f|\le\delta\}}
                 \min(1,T_e')\,dv\ \ge W+|M|-|X|.
\]
Indeed direct each edge outside the displayed set in the direction with adjusted log derivative less than $-\delta$. At most one such arrow can leave any vertex, and none leaves $M$. Charge that endpoint using $\min(1,T_e')\,dv=\min(1,(T_e^{-1})')\,dw$. Its total payment is at most $|X|-|M|$. No regularity or uniform bound as $\delta\to0$ of the change of scale is claimed.

Large incidence count alone cannot defeat this condition for abstract maps. On two unit circles take finitely many $T_j=h^{-1}\circ R_{\alpha_j}\circ h$ from the first circle to the second with the same $h(t)=t+\epsilon\sin t$ on both copies, $0<\epsilon<1/10$, and distinct nonzero rotations. These are analytic nonrotations, have derivative one only on a null set, and each type costs at least $(1-\epsilon)/(1+\epsilon)$ times a circle length. But $f=\log h'$ makes every adjusted log derivative exactly zero. Consequently no infinite path satisfies the contracting root bound. Restricting to compact subarcs preserves this obstruction. This example prescribes neither a Helmholtz field nor the full geometry of common zero curves. Also the cost in R1860 includes the relative closure of persistent contacts. It must not be assigned wholesale to compact charts satisfying the stronger hypotheses here.
