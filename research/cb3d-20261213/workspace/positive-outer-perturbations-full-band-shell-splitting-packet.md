# Splitting every comparison resonance on a prescribed band by one outward deformation

## Statement

Prove the full two conclusions of the appended source for any strictly nested pair of original sound-soft solids. In particular a strictly positive velocity on the outer wall, or a nonnegative one on a prescribed open patch, eliminates matches throughout a compact positive band even when the inner wall moves within the specified linear tolerance. Verify the two independent polarized first-order moment constraints under any differentiable continuation of a matching pair. The complete smooth boundary locally bounds the material on one side; each material and its own exterior are connected.

## Proof

# Positive outer-wall perturbations split all comparison-shell resonances in a compact band

Let \(A,B\) be any two original three-dimensional smooth sound-soft solids with \(\bar B\Subset A\), and let \(I\Subset(0,\infty)\) be a compact frequency interval. There is one strictly positive smooth speed \(h\) on \(\Gamma_A=\partial A\) with the following property. For all sufficiently small \(t\ne0\), the original body with graph \(\partial A_t=\{y+t h(y)\nu_A(y):y\in\Gamma_A\}\) cannot match \(B\) at **any** frequency in \(I\) or any unit incident direction. More quantitatively, for constants \(c,t_0>0\), the same holds for every \(B'\) that is a normal graph over \(B\) of \(C^1\) norm \(\le c|t|\), for \(0<|t|<t_0\). The experiment at \(t\) may be completely unrelated to a prescribed one. If one gives up strict positivity everywhere, the speed may be nonnegative and supported in any preassigned open outer-wall disk. When \(A\) is analytic, the global strictly positive \(h\) can be taken real analytic. No analyticity of \(B\) is needed.

This is a statement about how the equality of an arbitrary **fixed pair** behaves under perturbation, including a pair for which a match was originally hypothesized. It does not preclude a different, independently varying competitor at distance comparable to \(|t|\) or greater.

## Splitting the shell eigenvalues

Write \(W=A\setminus\bar B\). Its two complete boundaries are smooth and disjoint. It is connected: each component reaches \(\partial A\), since a path in the connected exterior of \(B\) from any shell point to infinity must first exit \(A\) and the shell portion up to this exit belongs to that component. The connected inner-side collar of \(\partial A\) is disjoint from \(\bar B\), so all these components coincide. The positive Dirichlet Laplacian on \(W\) has compact resolvent. At any matched incident experiment the true \(B\)-total vanishes on both walls, on the outer one by exterior matching. Its two real quadratures on \(W\) are linearly independent. Otherwise a real combination would vanish on \(W\) and then throughout the connected own fluid of \(B\). Its nontrivial real standing-wave incident part at infinity cannot have an \(O(1/|x|)\) exterior tail. Hence a necessary condition for every match between this strictly nested pair is a real Dirichlet eigenspace of dimension at least two at \(k^2\). This applies also to the perturbed shells.

Consider a repeated eigenvalue \(\lambda\), an \(L^2(W)\)-orthonormal real basis \(v_1,\ldots,v_m\) of its eigenspace, and the vector
\[
          p(y)=(\partial_{\nu_A}v_1(y),\ldots,\partial_{\nu_A}v_m(y)).
\]
The real span of these vectors for \(y\) in any nonempty open disk \(P\subset\Gamma_A\) is all of \(\mathbb R^m\). A vector in the annihilator would yield an eigenfunction with zero value and zero conormal on that disk. Extension by zero and elliptic unique continuation force it to vanish throughout \(W\).

For a real normal speed \(h\) at the outer wall, with inner wall fixed, the first-order slopes of all the eigenvalues emerging from \(\lambda\) are the eigenvalues of the real symmetric matrix
\[
                    -M_\lambda(h),\qquad
 (M_\lambda(h))_{ij}=\int_{\Gamma_A}h\,p_i p_j .
 \tag{1}
\]
For completeness, take an ambient smooth vector field \(V\) equal to \(h\nu_A\) on the outer wall and zero near the inner wall and let \(F_t=\mathrm{Id}+tV\). The pullback Dirichlet forms \(a_t\) and mass forms \(m_t\) on fixed \(H^1_0(W)\) have coefficients \(\det DF_t\,DF_t^{-1}DF_t^{-T}\) and \(\det DF_t\). They are real analytic in \(t\) as bounded forms for small \(t\). Via the compact Dirichlet solution operator the spectral cluster has a locally analytic Riesz projection, obtained from a contour uniformly separating the cluster by the resolvent identity after coercive shifting. A fixed basis of the cluster, transported by the projection and orthonormalized with \(m_t\), reduces it to a real analytic finite symmetric eigenproblem. Its matrix is \(\lambda\,1+tH+O(t^2)\); the terms from differentiating the basis cancel in \(H\) against its differentiated mass matrix. Thus \(H\) represents \(a'_0-\lambda m'_0\) on \(E_\lambda\). To evaluate that form use, for eigenfunctions \(u,v\), the divergence of
\[
 V(\nabla u\cdot\nabla v-\lambda uv)
     -(V\cdot\nabla u)\nabla v-(V\cdot\nabla v)\nabla u.
\]
Expansion gives exactly the differentiated energy-minus-mass integrand because \((\Delta+\lambda)u=(\Delta+\lambda)v=0\). On a zero Dirichlet boundary the tangential derivatives vanish, and the flux is \(-(V\cdot n)\partial_nu\partial_nv\). The inner term is zero here. This proves (1), and the finite-dimensional norm bound gives an \(O(t^2)\) error in the cluster values after diagonalizing \(H\).

Pick \(m\) points \(y_j\in P\) whose vectors form a basis of \(\mathbb R^m\). If the columns of \(L\) are these vectors, then
\[
    L\,\mathrm{diag}(1,\delta,\ldots,\delta^{m-1})\,L^T
\]
has simple eigenvalues for sufficiently small \(\delta>0\). Indeed its eigenvalues equal those of \(D^{1/2}(L^TL)D^{1/2}\), which lies between \(cD\) and \(CD\) as quadratic forms with \(c,C>0\) independent of \(\delta\). By min–max the successive eigenvalues lie in the disjoint intervals \([c\delta^j,C\delta^j]\), \(0\le j<m\). Replace these point masses by smooth nonnegative wall bumps of total mass the respective weights supported in \(P\). Their matrices (1) approach this simple matrix; simplicity is open. Thus one localized nonnegative \(h_\lambda\) makes the discriminant of \(M_\lambda\) nonzero.

Choose an upper energy \(L_*> \max(I)^2\) that is not a shell eigenvalue, and include every repeated cluster below it. There are finitely many such clusters. In the finite cone \(h=\sum_\mu a_\mu h_\mu\), the discriminant for each cluster is a nonzero real polynomial in the coefficients, as seen at its own single test \(h_\lambda\). The finite product of the discriminants is nonzero on an open dense subset, in particular somewhere in the strictly positive coefficient orthant. This gives a single nonnegative speed supported in \(P\) splitting them all. If there are no repeated clusters any small nonnegative speed suffices. Adding a sufficiently small positive constant gives a strictly positive speed preserving the nonzero discriminants. On an analytic embedded compact outer surface, real polynomials in the ambient coordinates uniformly approximate this strictly positive real function by Stone–Weierstrass. Only the \(C^0\) norm of \(h\) enters the finite matrices. One sufficiently close polynomial restriction is positive and retains all the simplicity tests. Its derivatives are finite; the size of \(t_0\) is permitted to depend on it.

By (1) all the distinct eigenvalues of each initially multiple cluster below \(L_*\) have spacings at least \(c_1|t|\) for small \(t\ne0\). Initially disjoint clusters have fixed positive gaps there. The first level above the chosen cutoff remains uniformly separated from \(\max(I)^2\) under all small changes, by the same variational form comparison; points at the compact band's own endpoints cause no problem. All Dirichlet eigenvalues in \(I^2\) are therefore simple for the shell \(A_t\setminus\bar B\), excluding a match at each of these experiments.

Let now \(\partial B'\) be a normal graph over \(\partial B\) of \(C^1\) norm \(\varepsilon\). The small graph Hanzawa map, extended with a cutoff in a fixed collar of \(\partial B\), is a smooth diffeomorphism whose derivative differs from the identity by \(O(\varepsilon)\); the cutoff is disjoint from all the small outer graphs. Pulling the energy and mass forms back to \(A_t\setminus\bar B\) gives multiplicative bounds \(1\pm C\varepsilon\) for both forms, with constants uniform for small \(t\). Min–max bounds each of the finitely many relevant eigenvalue displacements by \(C'\varepsilon\). Taking \(c<c_1/(3C')\) after reducing it for the cutoff margins keeps all these eigenvalues simple for \(\varepsilon\le c|t|\). This establishes the claimed uniform exclusion, including sequences of experiments or competitors that do not depend differentiably on \(t\).

## A necessary relation for the two physical quadratures

Along any differentiable matched family of strict nested pairs, put \(\lambda=k^2\) at the base and choose fixed real linear combinations \(u_1,u_2\) of \(\Re U_B,\Im U_B\) that are orthonormal in \(L^2(W)\). Apply the same linear combinations at later parameters, which are then differentiable shell eigenfunctions for eigenvalue \(k_t^2\), though no normalization at later times is required. For **every** \(v\in E_\lambda\) their weak eigen-equations, differentiated using the moving-domain pullback, give
\[
 -\int_{\Gamma_A} h_A\,\partial_{n}u_j\,\partial_{n}v
 +\int_{\Gamma_B} h_B\,\partial_{n}u_j\,\partial_{n}v
       =2k\dot k\int_W u_j v,\qquad j=1,2 .
 \tag{2}
\]
Both normal speeds use the outward normal of the respective solid. On the inner wall the shell's exterior normal is the opposite, explaining its plus sign in (2); the products of two derivatives are invariant under this normal reversal. Parameter derivatives of the eigenfunctions cancel on testing with \(v\). Thus there is no explicit direction derivative in the right side.

Taking the traceless part of (2) on \(u_1,u_2\) eliminates \(\dot k\). For either wall let \((a,b)=(\partial_nu_1,\partial_nu_2)\) and set
\[
    {\cal T}_{\Gamma}(h)
      =\int_{\Gamma}h\,\big(a^2-b^2,\;2ab\big).
\]
Then \({\cal T}_{\Gamma_A}(h_A)={\cal T}_{\Gamma_B}(h_B)\). Each map, considered on signed real speeds supported in any one open wall disk, has real rank two. Otherwise a nonzero linear form annihilates \((a^2-b^2,2ab)\) at all points of the disk. On a smaller open part where \((a,b)\ne0\), its projective direction would belong to the finite roots of one nontrivial real binary quadratic and hence would be constant on a connected smaller disk. Some fixed nonzero real combination of the orthonormal \(u_1,u_2\) would have zero Cauchy data there, contrary to connectedness of \(W\) and unique continuation. Nonzero \((a,b)\) occurs on an open subdisk by that same argument. Consequently even adjustment of frequency and incidence leaves two independent linear compatibility conditions on the motions of a given matched pair. Localized nonnegative outer speeds can violate them when the inner body is held fixed.

These necessary conditions and the finite positive spectral splitting quantify the loss of a matched branch. They do not transfer uniqueness from a dense class to a prescribed original shape. [Fixed-pair plane multiplicity](./plane-column-local-multiplicity.md) [Exposed matching graphs and singular continuation cost](./audit-20261202-exposed-shape-graph-and-cost-of-continuing-a-matched-pair.md)
