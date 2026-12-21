# Adding a growing number of genuine point rows to the pressure inverse

Use all the assumptions and notation of edge-exact.md. In particular $r$ is the physical dilation, $G_r(X,Y)=rG(P+rX,P+rY)$, the actual old wall in $B_{20r}(P)$ is the analytic reference graph, and the real pressure has a simple zero with linear term $u$. Use the right-angle setting, and take a single ray $e=e_\lambda=\cos\lambda\,e_z+\sin\lambda\,e_y$, $0\le\lambda\le\pi/12$. At this step the ray may be any one in the interval. No direction changes for a given measurement.

There are small fixed $\ell_*>0$ and $\delta>0$ such that the following enlargement of (E2) still satisfies (E3)–(E4), with possibly larger constants. For $1\le m\le L$ take any distinct lengths $\ell_i\in[\ell_*-\delta,\ell_*+\delta]$. Append the $m$ real Newton rows for $i=1,\ldots,m$
$$
 [\ell_1,\ldots,\ell_i]_\ell\,
       (L_{A_f}-L_A)(P+r\ell e),                               \tag{P1}
$$
where $[\cdots]_\ell$ is the divided difference in scaled length (order $i-1$). The constants are independent of the lengths and their minimum spacing. Only a single such cluster is imposed in an individual solve. The physical pressure observations remain unchanged in notation. The height is still supported in the fixed scaled annular patch. All estimates below hold for the actual radiation field, with the other real phase retained in the kernel.

## Proof of the uniform lower bound

To $W$ of (E6) add $m$ terms with real coefficients $\gamma_i'$:
$$
 \gamma_i'[\ell_1,\ldots,\ell_i]_\ell\,
             \partial_{X_x}G_r(\ell e,Y).
$$
The coefficient vector including the old jet part has norm one. All rows have the common physical factor $1/r$ in (E6). Indeed $\partial_{X_x}$ is the derivative in the fixed physical $x$ direction in scaled coordinates. The bounds and analyticity for the imaginary part hold on the same smaller fixed disks, **regardless of how small** $\ell_*$ is, for lengths in a sufficiently small fixed closed interval around zero on the nonnegative axis. This follows by the joint through-wall estimates for the smooth imaginary kernel divided by $r^3$. Use a fixed circle of holomorphy in the length variable (or the real simplex formula and Cauchy bounds), at cost $e^{CL}$. Thus the analytic disk controlling $T$, the small disk for the simple zero of $Q/r$, the quotient and the Cauchy solution $Z$ in §4 of edge-exact.md can be sized before choosing $\ell_*$. In particular reserve a radius $4\sigma$ of regularity there. Use $\ell_*=\sigma/4$ and then $\delta<\ell_*/100$, decreasing it further as needed. On real wall subannuli bounded away from the pole at the origin the real kernels have joint analytic bounds for the inserted terms as well, since all the new poles have a common positive separation from that wall in scaled coordinates. On any fixed region separated from both the origin and the entire cluster segment use the same estimates for the real part. The divided differences cost only an exponential there by the simplex formula, since each length derivative divided by its factorial is bounded by a fixed exponential. In particular the density and fixed derivatives on the control patch have the same bounds.

Suppose the combined unit row violated the exponential lower bound. Using the meaning of negligible in edge-exact.md, (E8) still follows on the real graph annuli and on their smaller complex neighborhoods. Although the interior poles may lie above a chart, one can propagate *on the graph* by a chain of fixed sufficiently small through-graph neighborhoods avoiding them. The analytic quotient subtraction and regular Cauchy solution now give that $W_1-Z$ is negligible on a small interior ball near $(u,s)=(\sigma,0)$. Continue to both of the following surfaces, including first derivatives:
$$
 \{|X|=\ell_*/4,\ a>g(y)\},\qquad
 \{|X-\ell_* e|=\ell_*/8\}.
$$
The second lies wholly in the fluid. The first bounds a cap containing no inserted point. Uniform finite chains exist inside $|X|<3\sigma$ avoiding the origin and a closed smaller tube about the whole cluster segment, with the analytic boundary charts for the rim of the first surface. For example the cluster fits in a ball of radius $\ell_*/50$ around $\ell_* e$ whose distance to the graph is greater than $\ell_*/2$ at small scales. Routes in the half-ball outside this ball and $|X|\le\ell_*/8$ are connected with fixed clearances to the excluded poles, uniformly by compactness of the directions and small scaled slopes. Use a collar of the graph to reach the first rim.

Recover each pressure coefficient by the cap Green test of edge-exact.md on the first surface. The additional terms contribute zero flux there since they are regular solutions on that cap with zero graph values. To recover the coefficient numbered $j$ of the second group, solve the regular scaled Helmholtz equation near the second ball with zero plane value on $X_x=0$ and plane derivative
$$
                \prod_{k<j}(e\cdot X-\ell_k).
$$
Its norm with first derivatives there is at most $e^{C L}$ by the analytic Cauchy estimate, using the polynomial on a fixed complex disk, shrinking $\sigma$ in advance if needed. Its Newton divided differences on the length nodes are exactly the coordinate vector numbered $j$: earlier ones are zero, the $j$-th is one, higher ones vanish by degree. Green representation on the second sphere applied to this test therefore recovers $\gamma'_j$. The pressure pole terms are regular there. Substituting $Z$ changes the flux only negligibly, and the replaced flux is zero since the two local solutions are regular. All coefficients in both groups are negligible, contradicting unit norm. This proves the lower bound. It is essential to put the point cluster **inside the fixed Cauchy radius** and to avoid moving it towards the wall as $L$ increases in these scaled coordinates.

The Gram inverse proof of (E3) applies verbatim since there are still only $O(L^2)$ rows. The second derivatives in (E9) satisfy the same bound for (P1). On a fixed tube about the cluster the twice-differentiated fields have at most a fixed-power loss in $r^{-1}$ by the physical estimates of that proof, and interior analytic estimates and the simplex formula again give the factor $e^{C L}$. This proves (E4) with continuous choices. No interior fundamental source was added to the scattered field: those singularities occur only in the dual tests.
