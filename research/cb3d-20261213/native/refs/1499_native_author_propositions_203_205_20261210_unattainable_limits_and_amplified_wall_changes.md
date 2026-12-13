# Native author snapshot of propositions 203–205

Statements and proofs from the ongoing native generation, pending separate independent verification.

# Proposition 203. Missing azimuthal modes and unattainable limits of hard far fields

## statement

Let an admissible solid \(A\) be invariant about an affine axis whose direction is nonparallel to \(d\). If the measured column of an admissible \(C\) differs from that of \(A\) in only finitely many observer azimuths about this axis, then \(C=A\). The same conclusion holds if the centered difference satisfies the double-factorial inequality below and has zero projection in infinitely many azimuths.

For a ball \(B\) centered at \(o\), no nonzero centered finite spherical-harmonic perturbation of its far field is the prescribed column of even a finite separated union of smooth admissible solids with connected exterior. In particular the nonzero constant shifts in the limit circle of Proposition 202 are unattainable by such hard configurations.

## proof

The physical rotational certificate in reference 193, independently checked in reference 195, states the following for an attainable complete sound-soft column of the original smooth connected class. About any line \(o+\mathbb Re\) nonparallel to \(d\), invariance of the material about that line is equivalent to
\[
 |f_{\ell m}|\le C\,\frac{A_0^\ell L^{|m|}}{(2\ell+1)!!\,|m|!}
\]
for all centered harmonic coefficients of \(e^{ik\theta\cdot o}F(\theta)\) about \(e\), with finite positive constants. Every attainable array satisfying this bound identifies its body against every admissible competitor at that same column. This is the archived physical result for one coefficient-one plane. The elementary compact-source inequality without the azimuthal factorial holds for every admissible \(C\). Indeed the harmonic coefficient is a wall-charge integral of \(j_\ell(k|y-o|)\overline{Y_\ell^m(\widehat{y-o})}\) times a constant of bounded modulus. The regular radial series bounds \(j_\ell\) by \(C A_1^\ell/(2\ell+1)!!\), and the angular addition bound contributes at most a polynomial. On a finite set of azimuths the missing \(|m|!\) is bounded. Thus \(C\) satisfies the full certificate in both cases of the statement.

Both Dirichlet solvers now commute with projection onto each angular character. Every vanishing difference character gives an entire matching incidence proportional in centered cylindrical coordinates to
\[
 e^{im(\phi-\phi_d)}J_m(k|d_\perp|\rho)e^{ik(d\cdot e)z}.
\]
These projected fields are independent and nonzero since \(d_\perp\ne0\). Lemma 1 injects the entire matching space of a distinct original pair into one finite-dimensional bounded Dirichlet eigenspace, including possible hidden fluid. This proves the first assertion.

A finite centered shift about a sphere has finite azimuthal support about every line through its center. Its associated outgoing perturbation is a finite spherical multipole at \(o\). The sphere's exact exterior series extends on \(\mathbb R^3\setminus\{o\}\), because on each compact annulus the fixed-argument spherical Bessel estimates give absolute convergence with every fixed derivative. In every sufficiently large degree its nonzero outgoing coefficient is proportional to \(j_\ell(kR)/h_\ell^{(1)}(kR)\). A finite multipole leaves all these high irregular radial coefficients intact, so the resulting germ cannot extend regularly through \(o\). If a finite separated configuration produced the shifted column, its fluid could not contain \(o\), by Rellich and continuation in the connected fluid punctured at \(o\). Keep the single component with \(o\) in its closure. The explicit field is regular throughout that component's own exterior, including the vacated solids. It has the true zero wall trace by the original configuration's separated exterior collar, also at \(o\) if \(o\) is on the wall. It would realize the same column for this one admissible body, contrary to the first assertion. Native record 72-KP6.

# Proposition 204. A local smooth displacement of a true hard wall with a finite far-field change

## statement

Under the strict nested hypotheses of Proposition 202 fix any \(y\in\partial A\). There are original connected hard obstacles \(C_n\subset C'_n\Subset B\) with \(C'_n=\Psi_n(C_n)\), where the ambient diffeomorphisms converge to the identity in every \(C^j\) and equal the identity outside \(B_{\epsilon_n}(y)\), \(\epsilon_n\downarrow0\). The deformed surface is a nonnegative normal bump of the original smooth wall of \(A\). The columns satisfy \(F_{C_n}\to F_B\) and \(\liminf\|F_{C'_n}-F_{C_n}\|_2>0\). The concentric balls of Proposition 202 give an unconditional example.

## proof

Choose smooth \(h\ge0\) positive on an open subpatch of the cap, and expand \(A\) there by the normal displacement \(th\). A smooth ambient extension \(I+tX\) is supported in the cap ball and fixes a collar of the outer wall. In the pullback of the Dirichlet form on \(W=B\setminus\bar A\), the compression of the first variation of stiffness minus \(k^2\) times mass to the whole real resonant basis \(\phi_i\) is
\[
 H_{ij}=\int_{\partial A}h\,\partial_\nu\phi_i\,\partial_\nu\phi_j\,dS .
\]
Indeed differentiation gives the divergence of \(X(\nabla\phi_i\cdot\nabla\phi_j-k^2\phi_i\phi_j)-(X\cdot\nabla\phi_i)\nabla\phi_j-(X\cdot\nabla\phi_j)\nabla\phi_i\). The outward velocity for the room is \(-h\) on the moving Dirichlet bank. Green's formula gives the stated sign. Cauchy uniqueness on the positive patch makes \(H\) positive definite. Eliminating the invertible complementary Dirichlet space gives a block \(tH+O(t^2)\). If \(b_i\) are the true unchanged outer conormals, the interior Dirichlet-to-Neumann map consequently has pole \(-t^{-1}\sum b_i(H^{-1})_{ij}b_j^*\) and a real symmetric regular part. The pullback forms are analytic in \(t\), including for a smooth spatial profile \(h\).

Use the full outer sheet in Propositions 201 and 202. The positive pole matrix has the same range \(V=\operatorname{span}\{b_i\}\) on every cap. At \(t=\eta/s+\tau/s^2\) choose its positive eigenvalue \(\eta\) and the real detuning \(\tau\) by the argument of Proposition 202. The lower bound uses only the projection of the actual \(q_B\) on \(V\), the dimension, and the upper and lower singular bounds for the true radiation map on \(V\). These are independent of the cap. The unperturbed sheet experiment tends to \(F_B\) by Proposition 201 or its full-wall projection. For a one-dimensional \(V\) the detuning still traverses the entire limit circle.

At fixed \(s,t\) realize the sheet by the identical inward surface arrays and thin connecting trees of Proposition 202 in the two experiments. Attach to an unaffected open part of \(\partial A\) and route the finitely many branches outside the cap ball. This is possible in the connected own exterior using an ordinary collar at the cap and taking its radius small. All smooth attachments are then carried by \(\Psi=I+tX\). No volume balls are needed. At each cap choose \(s\) sufficiently large that the two far-field estimates hold and \(t\|X\|_{C^n}<1/n\), then take the finite mesh and tube widths sufficiently small for the prescribed accuracy. The surfaces away from the cap agree in the two finite experiments. Their backgrounds vary with \(n\).

At any finite sheet strength, equality to \(F_B\) forces trace zero on the sheet by exterior uniqueness. The transmission jump is the sheet coefficient times this same trace, so removing the sheet gives the identical physical solution for the bare core. Conversely a matching bare solution satisfies the sheet equation. Thus finite-strength tuning itself adds no exact roots. Native record 72-KP7.

# Proposition 205. Local hard-wall amplification at an exposed crossing

## statement

Suppose an original equal pair has globally transverse wall intersections, and consider an exposed seam at which the true bounded room \(W_0\) of \(G_A\setminus\bar E\) meets \(E\), the unbounded common exterior. Choose a relatively compact own-wall patch of \(\partial A\cap\partial W_0\) away from the seam. At every point of this patch there are original connected solids related by the shrinking smooth displacements of Proposition 204, with baseline columns tending to the original common column and a strictly positive limiting lower bound for the difference. All the new solids lie in one fixed ball.

## proof

Keep all bounded components \(W_j\) of \(G_A\setminus\bar E\), including whatever hidden common fluid belongs to them. Smooth compact transverse intersections consist of finitely many closed curves. The communicating faces \(\Sigma_j\) at \(\partial E\cap G_A\) have ordinary edge charts where they meet the own wall. Every room has an open such face by connectedness of \(G_A\). In a transverse chart the pair of defining functions straightens the faces. The trace on the communicating face of a field zero on the own wall is the space with finite zero-extension \(H^{1/2}\) norm there. One direction follows by extension by zero through the hard wall. In flat coordinates use odd reflection of the face data through the hard plane and an even Poisson extension in the normal variable to obtain a bounded lifting. Cutoffs away from the rim are dense in that norm, using the fractional seminorm and its edge weight \(\int |f|^2/\operatorname{dist}(x,\mathrm{rim})\).

Take a positive face weight \(a\) tapering smoothly and sufficiently rapidly to zero at the edges that each weighted conormal \(a b_i\) extends smoothly by zero, with \(b_i\in L^2(a\,dS)\), also ensuring integrability for the exterior pressure. There are only finitely many room modes. A smooth exhaustion by compact face interiors and successively smaller positive coefficients achieves all these bounds, since the conormals are smooth off the rims. In the resulting weighted trace domain interior cutoffs still converge by absolute continuity of the weighted norm. Thus the conormal functionals are represented by \(a b_i\) without a spurious rim term.

Put a strong sheet of coefficient \(s/a\) on the complete set of communicating faces and make the actual cap deformation of Proposition 204 in \(W_0\) alone. The unperturbed rooms \(W_j\), \(j\ne0\), impose exact orthogonality of the interface trace to their individual resonant conormals. Their free eigenfunction coefficients implement the corresponding normal equations. These faces are disjoint from \(\Sigma_0\), so the whole conormal range of \(W_0\) survives. All other room contributions on the complementary trace space are real symmetric. The exterior radiation quadratic form is strictly positive on this range by Rellich and trace uniqueness. Moreover the actual pressure on \(\Sigma_0\) is the conormal of the nonzero physical eigenfunction \(U_A|_{W_0}\), by continuation from \(E\). Its weighted projection is nonzero. The cap shape pole and the compression argument of Propositions 201, 202 and 204 therefore give the cap-independent positive signal. With zero displacement the original matched field solves every such sheet comparison because its communicating trace vanishes.

At fixed finite parameters approximate the positive sheet by bounded profiles supported away from edges, increasing to its coefficient. The trace density just proved, positive form bound and uniqueness give the outgoing limit as in Proposition 201. For uniqueness, zero exterior radiation kills the exterior field, after which both Cauchy data vanish on a communicating open face of each intact room. Realize each bounded supported sheet by the finite hard arrays of Proposition 202, attached outside the chosen cap through the actual connected own fluid. The positive face-interior clearance permits the same arrays and attachments for both bodies. Selecting the parameters in the order of Proposition 204 gives the asserted original finite geometries and column estimates. This is a consequence of hypothetical equality. Native record 72-KP8.
