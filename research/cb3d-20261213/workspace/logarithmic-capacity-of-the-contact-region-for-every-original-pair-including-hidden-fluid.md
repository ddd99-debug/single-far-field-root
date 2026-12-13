# A logarithmically small capacity region for all competing common exteriors at one prescribed plane

## Statement

Fix any one original smooth CB solid \(A\) with connected material, connected complete smooth one-sided wall \(\Gamma\) and connected own exterior \(G_A\), and a compact positive frequency band. For each \(e=(k,d)\) use only the genuine prescribed unit plane \(p=e^{ikd\cdot x}\) and its complete complex far field. In a fixed outward tubular collar denote the normal coordinates by \(x=y+s\nu(y)\). There are constants \(C,r_0>0\) depending only on \(A\) and the band. From the true single field of \(A\) define the compact sets on \(\Gamma\)
\[
 K_\epsilon(e)=\{q_A(e,y)=0\}\ \cup\
 \overline{\{y: U_A(e,y+s\nu(y))=0\ \hbox{for some }0<s\le\epsilon\}},
 \qquad q_A=\partial_{\nu} U_A .
\]
For every \(0<\epsilon<r_0/8\),
\[
             \operatorname{cap}_{N}\{x:\mathrm{dist}(x,K_\epsilon(e))\le 3\epsilon\}
              \ \le\ \frac{C}{\log(r_0/\epsilon)}.                            \tag{1}
\]
Here Newtonian capacity uses \(\inf\int_{\mathbb R^3}|\nabla h|^2\) over compactly supported cutoffs at least one near the set.

Let \(B\ne A\) be **any** genuine matching original body and \(E\) the unbounded component of \(G_A\cap G_B\). Bounded joint-fluid components are permitted. Put \(Q=\partial E\cap\Gamma\). At every \(y\in\Gamma\setminus K_\epsilon(e)\) and \(0<s\le\epsilon\),
\[
                 {\bf1}_E(y+s\nu(y))={\bf1}_{Q}(y).                           \tag{2}
\]
Thus a single exceptional set works simultaneously for every original rival of this same column. Within the outward collar the difference between the actual common exterior and the straight normal extrusion of its exposed portion of the known wall has capacity at most (1). In particular the area on each parallel wall where these two labels disagree is \(O(\epsilon)\), and their volume discrepancy in the entire collar of width \(\epsilon\) is \(O(\epsilon^2)\). The comparison tracks the unbounded component itself and makes no field-identification assumption in hidden fluid.

For strict outer matches \(\bar A\subset B\), (1) bounds the capacity of missing material \(\{0<\rho_A\le\epsilon\}\setminus B\), including its closure; here \(\rho_A\) is signed distance positive outside \(A\). For strict inner matches \(\bar B\subset A\), one likewise has
\[
               \operatorname{cap}_{N}(\bar B\cap\{-\epsilon\le\rho_A\le0\})
                      \le C/\log(r_0/\epsilon) .                               \tag{3}
\]
These estimates exclude exact nested imitation by a sequence retaining positive Newtonian capacity in the wrong side of collars of vanishing width, including when directions and frequencies vary throughout the band.

## Proof

The attached normal-return proof and its effective singular-set estimate give, for each \(t<r_0\), a covering by \(C/t\) balls of radius \(Ct\) of the real-quadrature normal-return feet, and the same for the singular points on the wall of that quadrature. All complex return feet belong to the first set for \(u=\Re U_A\). All complex conormal zeros belong to the second, because \(u=0\) on \(\Gamma\) and all tangential derivatives vanish there. Enlarging the balls covers the closure. In particular with \(N_s(L)=\{x:\mathrm{dist}(x,L)<s\}\),
\[
       |N_{a t}(K_t(e))|\le C_a t^2,\qquad
       \mathcal H^2(\Gamma\cap N_{a t}(K_t(e)))\le C_a t
\]
for any fixed \(a>0\). The sets \(K_\epsilon(e)\) are increasing with \(\epsilon\). Consequently for every scale \(\epsilon\le t\le r_0\) these same bounds hold for \(N_{a t}(K_\epsilon(e))\).

Take a cutoff equal to one where distance to \(K_\epsilon(e)\) is at most \(4\epsilon\), zero beyond \(r_0\), and linear in the logarithm of distance on the intervening interval. The empty set requires no cutoff. On the shell of distances \([t,2t]\) its gradient squared is at most \(1/(t^2\log^2(r_0/(4\epsilon)))\), and this shell has volume at most \(C t^2\). Summing the dyadic shells gives (1) for sufficiently small \(\epsilon\); increasing \(C\) handles the rest of the indicated range. A small mollification inside the plateau margin produces admissible smooth cutoffs with the same bounds. The support remains in a fixed bounded region.

We now justify the exact label relation. If \(y\in Q\) lies on the rival wall too, the original exposed-contact theorem gives a transverse joint contact for distinct matched CB solids (Pharos fact e069ec44db95bf21). Zero trace on the rival's nearby exposed face in \(G_A\) follows from Rellich and continuation in \(E\). On approaching \(y\), the smooth fluid-side gradient of \(U_A\) annihilates the two transverse tangent planes and hence is zero. Such \(y\) lies in \(K_\epsilon(e)\). Every remaining \(y\in Q\) is in \(G_B\) and its outward fluid half-neighborhood is locally connected and meets \(E\), so its small normal segment starts in \(E\). If \(y\in\Gamma\setminus Q\), a neighborhood of \(y\) misses \(E\), since \(y\notin E\cup\partial E\). Each initial label is therefore the one on the right of (2).

For \(s>0\) in this collar the point is in \(G_A\). Any relative boundary point of \(E\) there belongs to \(\partial B\), since a fluid ball in \(G_A\cap G_B\) meeting \(E\) is wholly in \(E\) and an interior material point cannot be in its closure. By continuity from \(E\) the known total \(U_A\) vanishes there. Changing or even touching the boundary of the initial label on the segment would therefore put \(y\) among the second complex zero feet. This proves (2) for every \(s\) as claimed. Disagreements including their closure in the closed collar are within ambient distance \(\epsilon\) of the compact set \(K_\epsilon(e)\). Formula (1), the area bound at the foot and the uniformly bounded tubular Jacobians yield all three discrepancy bounds.

For a strictly outer \(B\), \(E=G_B\) and \(Q=\varnothing\). The missing material includes the actual boundary of \(B\), not included in the open set \(G_B\); any such boundary point in the collar also gives a complex return on its normal. Thus the entire missing set and its closure lie in the same tube. For a strictly inner \(B\), an exact match forces \(\Gamma\) to be real analytic by its nodal-wall regularity, as proved in the attached material-collar argument. Across this fixed analytic wall the physical field of \(A\) extends through one inward collar uniformly in \(e\). Define the inward return sets with this continuation and \(-\nu\). They have the same nested covers and capacitary estimate by the reflected normal-return proof on the inward side. Every point of the inner candidate material in that collar has a normal segment from \(\Gamma\) whose first material hit is a genuine zero of the continued field, because it agrees with the physical \(B\)-field until that first hit. This proves (3).

The estimates concern capacities on shrinking sets at the actual prescribed experiments. They do not exclude distinct pairs whose relevant walls are separated by a fixed positive distance. In particular the old constructions of nearly closed ports and weak variational limits cannot be upgraded to an exact counterexample from capacity convergence alone.

