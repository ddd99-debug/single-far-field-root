# Enlarging the budget on the very same center

This test drops both the smallness assumption relative to the point-profile margin and the velocity restrictions of (P6). It varies the system of controls while keeping the calibrated center fixed. Its conclusion is a lack of robustness and does not preclude a specially chosen successful box.

## Lemma. The two gaps for generically chosen compact normal boxes

### Statement

Fix **any** genuinely smooth physical center with the tube and graph margins above and $\mathcal R(U_A)\ne0$. In particular one can keep the center solving the prescribed finite observations exactly. Take normal graph coordinates on this center and absorb the radii into the directions $w_j$, with $x_j\in[-1,1]$. Use the space of all sequences with
\[
                 p_m(w)=\sum_j\|w_j\|_{C^m}<\infty
                          \quad\text{for every }m .
\]
Restrict to the open set where the whole box of graphs lies in a strict normal chart, with positive clearance, tube and graph margins, connected legal materials and a positive initial-to-current normal dot product. The housing need not be preserved. Given **any** one such budget, arbitrarily close in these seminorms there are budgets satisfying both
\[
 \min_x \|\mathcal R(U_{A(x)})\|_2>0,\qquad
 \min_x \|\mathcal R(U_A)+D\mathcal R_A[\textstyle\sum x_j w_j]\|_2>0 .
 \tag{B1}
\]
In fact both conditions together are open dense. The directions may furthermore be taken to have dense real linear span in $C^\infty$ and to be independent in every finite subset. For fixed positive radii use $v_j=w_j/\rho_j$. The assertion is about perturbing the control system in the specified topology. It is **not** a statement about a single prescribed system drawn from that open set before checking (B1), or about a relative perturbation bound on every high coordinate.

### Proof

Smooth normal graphs of a fixed embedded boundary with the stated strict margins are stable under small perturbations in finitely many smooth norms. Pullback to the fixed truncated exterior gives continuous dependence and continuous shape differentiation on finite-dimensional slices by the variational argument of Lemma 2. An ambient diffeomorphism equal to the identity far away preserves the legal geometry. Uniform convergence in every $C^m$ of the defining series, together with compactness of the product cube, gives a compact smooth family. Perturbations in the seminorms give uniform continuity at that family by a finite cover. The normal chart and margin requirements are thus open. These arguments and continuity of a minimum of uniformly varying functions on a fixed compact set prove openness of (B1).

For density, truncate a given system in the chosen open neighborhood. In this step only, the search parameter is a finite cube of dimension $N$. At a zero of the exact residual the vector $x$ is not zero, since the center is fixed with nonzero residual. Vary a column $w_j$ with $x_j\ne0$. This realizes arbitrary real smooth current normal speed: multiply the column increment by $x_j$ and by the positive dot product of normals, and transport by the graph. The map to the residual derivative has infinite real rank by Lemma 1 applied to the **actual** material and its pressure with the moving projection (dropping constants loses at most one dimension). Thus at a zero one can choose $N+1$ continuous real rows and $N+1$ smooth column perturbations giving an invertible minor. At a zero of the linear expression one has the very same freedom at the initial material, with derivative just the fixed real shape operator. This uses neither the point model nor small mouths.

For both maps use compactness of their zero sets in the cube and a common finite slice of all the selected column perturbations. On a sufficiently small slice no new zeros can occur outside the chosen finite open neighborhoods. If the slice has dimension $D$, the implicit function theorem on each neighborhood places all zeros inside a manifold of dimension $D-1$ in slice times parameter space, using just the selected rows. The maps extend locally beyond cube faces by the strict geometry margins. The projection of each such manifold has $D$-dimensional Lebesgue measure zero by countable charts and local Lipschitz continuity. Thus a single arbitrarily small perturbation eliminates zeros of both functions **on the entire cube**, including its boundary. Reinstating infinitely many columns initially equal to zero leaves the gaps unaltered. Openness then permits a summably small infinite tail. For example, perturb the finite list to independence by arbitrarily small changes within the open set and append a sequence of nonzero scaled smooth directions approximating a repeated countable dense sequence in successively many seminorms before scaling, avoiding every preceding finite span. The powers of the scaling constants may be chosen so the sum in each fixed seminorm converges and the chosen neighborhood is respected. This proves the claim.

The lemma tests the proposed remedy of introducing more wall and aperture controls while maintaining a compact feasible family. In particular no proof guaranteeing the fixed-family limit throughout an open neighborhood of such systems with fixed mismatched center is possible. It neither shows that the original class of materials has been narrowed nor that every compact set misses a solution. If an exceptional matching graph existed in the permitted chart it might be deliberately placed in a box.
