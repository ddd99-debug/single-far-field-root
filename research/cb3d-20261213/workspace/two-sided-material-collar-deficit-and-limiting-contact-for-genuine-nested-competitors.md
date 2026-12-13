# The material near a fixed wall for every genuinely matching nested competitor

## Statement

Fix any one original smooth sound-soft \(A\) with connected material, full compact smooth connected one-sided wall \(\Gamma\), and connected own exterior, and a compact band \(I\Subset(0,\infty)\). Incidence is always one preassigned coefficient-one plane at \(k\in I,d\in S^2\) and equality refers to its entire complex far field. The constants below are uniform over those experiments and every smooth matching competitor \(B\), including unboundedly many possible handles or arbitrarily small geometric features. Write \(\rho\) for signed distance to \(\Gamma\), positive in the exterior, on a fixed tubular collar.

If \(\bar A\subset B\), then for all sufficiently small \(\epsilon>0\),
\[
 \begin{split}
  |\{0<\rho<\epsilon\}\setminus B|&\le C\epsilon^2,\\
  \mathcal H^2\{y\in\Gamma:\mathrm{dist}(y,\mathbb R^3\setminus B)\le\epsilon\}
       &\le C\epsilon .
 \end{split}                                                                  \tag{1}
\]
If \(\bar B\subset A\), then
\[
 \begin{split}
  |B\cap\{-\epsilon<\rho<0\}|&\le C\epsilon^2,\\
  \mathcal H^2\{y\in\Gamma:\mathrm{dist}(y,\bar B)\le\epsilon\}
       &\le C\epsilon .
 \end{split}                                                                  \tag{2}
\]
The sets of wall points in the second lines admit covers by at most \(C/\epsilon\) balls of radius \(C\epsilon\), on both sides. Consequently, for a sequence of actual nested matches, possibly at varying experiments throughout the band, take any Hausdorff limit \(H\) of their full walls. Then
\[
      \operatorname{Vol}_3\!\left((H\cap\Gamma)_\epsilon\right)\le C\epsilon^2,
      \qquad \mathcal H^1(H\cap\Gamma)\le C.                                  \tag{3}
\]
Relations (1) and (2) use the volume of the actual candidate material. They allow it to approach \(\Gamma\) through small parts of the collar. In particular a family of inner screens or perforated solids whose material approaches a fixed positive-area part of \(\Gamma\) in distance cannot give exact equality along such a sequence, even when its single-plane columns converge to the target and its wall areas or genera are uncontrolled.

## Proof

The attached second-normal-zero estimate for a real quadrature \(u=\Re U_A(k,d)\) gives the following quantitative fact. The feet \(y\) whose physical outward normal has a second zero of \(u\) before distance \(\epsilon\) are covered by \(C/\epsilon\) balls of radius \(C\epsilon\), uniformly over the band and sphere. Any fixed enlargement of all these balls still has \(O(\epsilon)\) area on \(\Gamma\) and \(O(\epsilon^2)\) ambient volume. The coefficient-one traveling plane makes this real quadrature nontrivial for all parameters.

For an outer candidate, the inner physical total has zero trace on its complete wall, by Rellich on the whole connected exterior of \(B\). A normal segment from \(y\in\Gamma\) starts inside \(B\). To reach any point of its complement in \(0<\rho\le\epsilon\), it must first meet \(\partial B\) at a strictly positive distance at most \(\epsilon\). Its foot belongs to the preceding cover. All missing collar material therefore has projection onto this \(O(\epsilon)\)-area footprint. The tubular Jacobian is bounded and the thickness is \(\epsilon\), giving the first line of (1). If the ambient distance of \(y\) to the complement is at most \(\epsilon\), a nearest complement point lies in this collar (allow its outer endpoint). Its normal foot is within \(2\epsilon\) of \(y\). Enlarge the covering balls to obtain the second line including the covering assertion.

In the inner case an actual match forces \(\Gamma\) to be real analytic. Indeed the fixed inner competitor's physical total is free in a whole neighborhood of \(\Gamma\), equals \(U_A\) in \(G_A\), and vanishes on \(\Gamma\). A nontrivial real analytic scalar quadrature has this smooth hypersurface in its zero set; the smooth zero-wall analyticity theorem in the original contact and continuation work applies. One direct local justification chooses a direction transverse to the wall where the scalar germ has finite order on the line. The leading homogeneous polynomial excludes at most a proper set of directions, so such a transverse line exists. Weierstrass preparation writes the local smooth graph as a root of a monic polynomial with analytic coefficients. To identify this smooth root, use the subanalytic graph argument. Here the analytic zero hypersurface has finitely many local strata and over the two-dimensional graph disk finitely many real roots. Partition that disk into finitely many connected definable cells on which the roots are continuous and strictly ordered with constant multiplicities. A continuous graph root selects one fixed index on each connected cell. Taking their finite union with this choice gives a subanalytic graph. Tamm's theorem upgrades its prescribed smoothness to analyticity. Thus when \(A\) has any nonanalytic wall germ the inner assertion is vacuous.

On the fixed now analytic \(\Gamma\), the actual family \(U_A(k,d)\) extends across a common two-sided collar jointly analytically and with bounded fixed smooth norms. This follows from parameter-holomorphic exterior solvability, joint analytic elliptic Dirichlet regularity on the analytic product wall and a finite cover, as in the archived uniform-interior-material-clearance-through-the-entire-frequency-band.md. The extended field itself vanishes on \(\Gamma\). Apply the second-normal-zero proof on its inward side, with \(s\) reversed. In Fermi coordinates the same equation, small-scale elliptic bounds, nontriviality, and trace-zero reflection hold; only a fixed compact collar of the known wall is used. The result is the same size bound for feet with a second inward zero.

Take \(x=y-s\nu(y)\in\bar B\), \(0<s\le\epsilon\). The inward normal segment from \(y\) first hits the closed set \(\bar B\) at \(s_*\in(0,s]\). Before that point it lies in the connected open fluid of \(B\) and inside the uniform continuation collar. The continued \(U_A\) and the actual \(U_B\) agree on an open exterior neighborhood of \(y\), and hence along the segment up to the first-hit boundary by interior unique continuation and continuity. At that boundary \(U_B\) vanishes. The foot \(y\) therefore lies in the inward-return cover. Tubular integration gives the first line of (2), and the ambient-nearest-point argument used in (1) gives the second. This reasoning uses only first hits; it does not continue the physical field through an unknown rival.

Finally for either nesting order,
\[
      \{y\in\Gamma:\mathrm{dist}(y,\partial B)\le\epsilon\}
\]
is contained in the corresponding covered set. If \(\partial B_j\to H\) in Hausdorff distance, for each sufficiently small \(\epsilon\) take one index with Hausdorff error less than \(\epsilon\). Every point of \(H\cap\Gamma\) then belongs to this covered set for that index. Enlarging the balls gives (3) uniformly, including for a sequence switching nesting order. The Hausdorff one-measure estimate follows from the scaled ball coverings. If a fixed positive-area wall subset lies within distances tending uniformly to zero of the inner material, (2) already contradicts it. The same contradiction holds for merely pointwise convergence of the distances to zero on such a subset by bounded convergence of the indicators at each fixed tolerance and then sending the tolerance to zero.

## Relation to the original constructions

The frequency-uniform earlier clearance theorem fixed the incident direction in its unrestricted positive inner clearance conclusion. Here both \(k\) and \(d\) may vary over their entire compact family; the conclusion controls actual material volume and footprints on both sides, including situations where a minimum distance might approach zero. The archived aperture constructions include sequences with data convergence and with collapsing or perforated material near an entire known wall. The estimates distinguish such convergence from exact equality for any family retaining a positive-area approach. A single pair sitting a fixed distance away still satisfies all collar estimates. Its existence is the remaining original question.

