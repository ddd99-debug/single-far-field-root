# A finite-rank exterior defect for unordered limits of hard resonators

## Statement


Let \(K\) be a bounded smooth three-dimensional hard obstacle with connected own exterior. Separate from each other and from its wall, choose finitely many disjoint smooth open rooms \(Q_i\Subset K\) with disjoint closures. Write \(M=\bar K\setminus\bigcup_i Q_i\). Let \(B_j\) be bounded smooth ordinary sound-soft obstacles with connected own exterior in a fixed housing. Suppose their hard Dirichlet spaces converge locally in the Mosco sense to the hard space for \(M\), with zero extension on the corresponding material. These assumptions allow material of \(B_j\) on either side of both the limiting room walls and the outer wall. Fix \(k>0\), and write \(m\) for the sum of the multiplicities of \(k^2\) in the rooms.

In the normalization \(S_D(s)=I+i c_s{\cal F}_D(s)\), \(c_s=s/(8\pi^2)\), the operator \({\cal F}_D\) has the two-angle kernel \(F_D(\theta,d;s)\) for genuine incident planes with far wave \(e^{isr}F_D/(4\pi r)\). On a closed interval \(J\) containing \(k\) in its interior there are decompositions
\[
             S_{B_j}(s)-S_K(s)=T_j(s)+E_j(s),\qquad
             \operatorname{rank}T_j(s)\le m,\qquad
             \sup_{s\in J}\|E_j(s)\|_{C^r(S^2\times S^2)}\to0       \tag{1}
\]
for every fixed \(r\). Both terms have smooth kernels. The rank bound holds for the actual real-frequency scattering operators after subtraction of the indicated vanishing error. No uniform norm of the physical field in any room enters. The following two specializations identify when the entire defect disappears or is determined by an actual phase.

1. Suppose every room resonating at \(k^2\) is contained in the actual fluid for every sufficiently large \(j\). The exterior, nonresonant room walls, and all interconnections can vary in either direction. Then \(S_{B_j}(s)-S_K(s)\to0\) in all the kernel norms, uniformly on some \([k,k+\epsilon]\), even at the exactly degenerate endpoint. The ordinary interior sphere Dirichlet-to-Neumann maps converge uniformly on this interval. More generally the calibrating rooms may move, under the spectral condition below.
2. Suppose \(m=1\), \(s_j\to k\), \(\zeta\ne1\) is a fixed unit phase, and normalized smooth incoming densities \(h_j\) satisfy \(S_K(s_j)^*S_{B_j}(s_j)h_j=\zeta h_j\). If after harmless choices of scalar phase \(h_j\to h\) in every smooth norm, then in all two-angle kernel norms
\[
 S_K(s_j)^*S_{B_j}(s_j)-I\ \longrightarrow\
                           (\zeta-1)h\otimes h^*.                    \tag{2}
\]
The angular density hypothesis is verified for actual narrow apertures in the companion construction.

## Proof

## Removal of the artificial sphere cluster

Take a ball \(D=B_R\) with a free outer annulus containing the common housing strictly inside its inner radius. Choose \(R\) so that \(k^2\) is not an all-Dirichlet eigenvalue of \(D\setminus\bar K\). Each ordered eigenvalue on this connected domain strictly decreases as the radius increases, by min--max and unique continuation through the added annulus. At most countably many choices fail. Write \(L_j\) for the all-Dirichlet operator on \(D\setminus\bar B_j\), \(L_0\) for the one on \(D\setminus M\), and \(G_j=(1+L_j)^{-1}\), all resolvents zero extended to \(L^2(D)\). The variational characterization, Mosco tests and compactness of \(H^1_0(D)\subset L^2(D)\) give \(\|G_j-G_0\|\to0\). In detail, for bounded right sides converging weakly along a subsequence, each sequence of solutions is bounded in the zero-extended Dirichlet norm, its weak limits belong to the limiting space, and strong test recoveries identify its unique \(L^2\) limit. The compact limiting inverse applied to the same right sides has the same limit.

At \(\tau=(1+k^2)^{-1}\) let \(P\) project onto the limiting eigenspace, supported in the rooms. A small isolating contour gives projections \(P_j\) of \(G_j\) with \(\|P_j-P\|\to0\) and \(\mathrm{rank}\,P_j=m\). For \(m=0\) take these projections to be zero. Modify the bounded-ball problem by adding \(P_j\) to \(L_j\). Its shifted resolvent is
\[
                (I+P_jG_j)^{-1}G_j .
\]
It converges in norm to the analogous limiting resolvent. The cluster has moved from energies near \(k^2\) to energies near \(k^2+1\). All the remaining limiting eigenvalues and the shifted cluster are separated from \(k^2\), so on a sufficiently short closed \(J\) about \(k\) the entire modified Dirichlet resolvents at \(s^2\) converge in norm, uniformly.

Use the same finite-rank perturbation in the full outgoing problem, extending its \(L^2(D)\) functions by zero outside the sphere. Denote this auxiliary scattering operator by \(\widetilde S_j(s)\). Its whole exterior response tends to \(S_K(s)\). To verify this, prescribe trace \(\varphi\in H^{1/2}(\partial D)\) on the recording sphere. A bounded lift \(l\varphi\) is supported in the free annulus and satisfies \(\|\Delta l\varphi\|_2\le C\|\varphi\|_{H^{1/2}}\). Solve Laplace on a wider annulus with zero inner trace and cut off smoothly near its inner endpoint. Apply the modified Dirichlet resolvent to \((-\Delta+P_j-s^2)l\varphi\) and subtract the result from the lift. Since \(P l=0\), this gives norm convergence of the entire solution \(w_j\) in \(L^2(D)\); its limit \(w\) is the usual outer-shell solution, zero in the rooms. Therefore \(P_j w_j\to0\) in \(L^2\), uniformly as an operator on trace data on \(J\). The difference solves the free equation with this small forcing and zero trace in the outer annulus. Local boundary \(H^2\) estimates yield norm convergence of the interior normal maps. Match the true outgoing sphere operator \(N_+(s)\) by
\[
      (\widetilde\Lambda_j(s)-N_+(s))\varphi
             =\partial_r p-N_+(s)\gamma p .
\]
The limiting map is invertible by outgoing Dirichlet uniqueness and by solving with an arbitrary \(H^{-1/2}\) normal jump as a surface source on the recording sphere. The locally uniform inverse bound and perturbation establish the modified outgoing problem for all large \(j\), including compactly supported \(L^2(D)\) volume sources by the same lifting and matching. A still larger free sphere gives uniform convergence of every observation derivative by its outgoing Green formula. Differentiation of the smooth plane data on the right gives every incident angular derivative. Thus \(\widetilde S_j-S_K\) is the error claimed in (1). These steps also show why this local auxiliary modification leaves the limiting response unchanged. [Full sphere choice and outgoing jump argument](2026-12-03-one-sided-cavity-openings-at-exact-resonance-and-exclusion-of-true-fixed-wall-matches.md)

For the original true total \(u_j\) and the modified total \(\widetilde u_j\) at any common incident law, their outgoing difference solves the modified equation with source \(P_j(u_j|_D)\). This source has at most \(m\) independent spatial components for all illuminations. Its outgoing far-field image has dimension at most \(m\); this proves (1) with \(T_j=S_{B_j}-\widetilde S_j\). The proof keeps both angular variables and the whole interval.

For (2) multiply (1) on the left by \(S_K^*\), which preserves negligibility in all kernel norms since it is identity plus a smooth kernel with uniform derivative bounds. Write the relative unitary as \(V_j=I+A_j+D_j\) with rank \(A_j\le1\) and smooth \(D_j\to0\). Then
\[
    A_jh_j=(\zeta-1)h_j-D_jh_j,\qquad
    A_j^*h_j=(\bar\zeta-1)h_j-D_j^*h_j .
\]
These two smooth vectors converge in every fixed smooth norm. The scalar \(\langle h_j,A_jh_j\rangle\), with the complex inner product linear in its second argument, tends to \(\zeta-1\ne0\). A rank-one matrix equals \((A_jh_j)(A_j^*h_j)^*/(h_j^*A_jh_j)\). Substitution proves (2).

## A one-sided comparison only on resonant components

Partition the connected components of \(D\setminus M\) into the resonant rooms \(Q_i\) and the other components \(O_\ell\), which include the exterior shell. Introduce an auxiliary hard space
\[
 V_j^-=\bigoplus_{i\ {\rm resonant}}H^1_0(Q_i)
       \ \oplus\ \bigoplus_{\ell}H^1_0(O_\ell\cap(D\setminus\bar B_j)).
                                                                    \tag{3}
\]
Its zero extensions are contained in the true \(H^1_0(D\setminus\bar B_j)\) by room inclusion. Its spaces converge in Mosco sense to \(H^1_0(D\setminus M)\). The weak containment follows from inclusion in the true spaces. For strong recovery take compactly supported smooth tests in each \(O_\ell\). Multiply any true-space recovery by a smooth cutoff supported in \(O_\ell\) equal to one near that test's support. The result belongs to the corresponding space in (3) and converges strongly. Density and the unchanged room spaces finish the proof. The direct sum in (3) is closed by the disjoint interiors and the zero extensions.

Let \(G_j^-\) denote its shifted Dirichlet inverse. Then \(G_j-G_j^-\ge0\) by the variational supremum over the larger space and \(\|G_j-G_j^-\|\to0\). Also \(G_j^-\) commutes with \(P\) and has eigenvalue \(\tau\) on \(P L^2\), with a uniform complementary spectral gap. On \(P\oplus (I-P)\) write the positive difference as \(\left(\begin{smallmatrix}A&B\\B^*&H\end{smallmatrix}\right)\). The block \(A>0\) on \(P\), since a kernel vector would be a simultaneous true-ball eigenfunction supported in the rooms, zero in the free outer annulus, which contradicts unique continuation in the connected true fluid. For \(\sigma=(1+s^2)^{-1}\le\tau\), minimizing the nonnegative block form gives
\[
        0\le H-B^*(A+(\tau-\sigma)I)^{-1}B\le H .
\]
Thus the complement-compressed resolvent converges as in the sphere argument, irrespective of how fast \(A\) approaches singularity. The physical unmodified incoming lift and its Laplacian are orthogonal to \(P\). Projection changes nothing near the sphere. This gives the asserted true Dirichlet-to-Neumann and whole two-angle convergence on the right interval. Away from the common free annulus, local smooth convergence of the true totals is asserted only on compact subsets of the unbounded exterior of the limiting filled body K having a fixed eventually material-free neighborhood there. Without geometric clearance a material filament can enter a compact set while its capacity tends to zero.

One can more generally use varying comparison spaces \(V_j^-\subset H^1_0(D\setminus\bar B_j)\) with hard inverses converging to \(G_0\) in norm. Assume their entire isolated cluster near \(\tau\) is supported in closed rooms separated from a fixed outer recording annulus, and every comparison cluster eigenvalue of the shifted inverse is \(\ge\sigma_j=(1+s_j^2)^{-1}\), \(s_j\to k\). Their cluster projections \(P^-_j\) tend to \(P\), and the complements have a uniform gap. In the block inequality replace \((\tau-\sigma)I\) by the nonnegative matrix \(P_j^-(G_j^--\sigma_j)P_j^-\). Its sum with \(A\) is positive definite, since a vector in its kernel would be a true eigenfunction at \(\sigma_j\) vanishing on the annulus. The same minimization bounds the Schur correction by \(\|G_j-G_j^-\|\). The complementary inverses converge after identifying the nearby complementary spaces by the canonical near-identity unitaries for norm-close orthogonal projections. The lifts themselves are in each complement. Nothing changes near the sphere upon projection, so the true full angular responses converge at these \(s_j\). There is no imposed order between different \(B_j\) or between their outer walls.

For a varying strictly enclosing smooth reference \(A_j\) and a true inner body \(B_j\), an independent exact exclusion follows by the same comparison on a fixed housing for the bounded shells \(A_j\setminus\bar B_j\). Assume their bounded shell hard spaces converge in Mosco sense to the sum of the sealed room spaces, every resonant open room is contained in each sufficiently large finite shell, and each such shell is connected and contains a nonempty open set disjoint from the closures of all resonant rooms. Under these hypotheses form (3) for the bounded shells. The last open set and unique continuation exclude a simultaneous eigenfunction supported in the resonant rooms. The same compressed-inverse argument gives a uniform right interval at \(k\) containing no actual shell Dirichlet eigenfrequency, even though both real walls may move. Equality at a single plane would give a nonzero shell eigenfunction by exterior Rellich and the two Dirichlet traces. This excludes all such true matches throughout that interval. General CB uniqueness remains open.
