# A constant Robin boundary test for two arbitrary smooth strictly nested sound-soft walls

## Statement

Let \(C\Subset D\) be bounded connected smooth sound-soft solids in \(\mathbb R^3\), each with a connected compact embedded full wall and connected exterior. Let \(W=D\setminus\bar C\), \(\Gamma=\partial D\) and \(\nu=\nu_D\) on \(\Gamma\). Fix \(k>0\), \(d\in S^2\) and precisely \(p(x)=e^{ikd\cdot x}\). Write \(U_D=p+u_D^{\rm sc}\) for its true exterior total with Sommerfeld outgoing \(u_D^{\rm sc}\). Set
\[
 G:\mathbb R^2\to L^2(\Gamma;\mathbb R),\qquad
                  G=(\partial_\nu\Re U_D,\partial_\nu\Im U_D).
\]
Use the exterior-side derivatives on the actual wall. Let \(E\) be the real full Dirichlet eigenspace of \(W\) at \(k^2\), \(m=\dim E\), \(n\) the number of strictly lower full Dirichlet eigenvalues with multiplicity, and
\[
                 {\cal N}=\{\partial_\nu w|_\Gamma:w\in E\}
                       \subset L^2(\Gamma;\mathbb R).
\]
The assumptions require smoothness of both walls and a positive gap. There is no analytic continuation assumption on either wall or on \(U_D\).

For every sufficiently large **finite real constant** \(\eta>0\), define \(R_\eta g=v_g|_\Gamma\) by the ordinary local boundary problem in the whole shell
\[
 (\Delta+k^2)v_g=0,\qquad v_g|_{\partial C}=0,\qquad
                  \partial_\nu v_g+\eta v_g=g\ \text{on }\Gamma.           \tag{1}
\]
The problem is uniquely solvable, \(R_\eta\) is compact selfadjoint positive semidefinite on real \(L^2(\Gamma)\), and \(\ker R_\eta={\cal N}\). The two-by-two real matrix
\[
 K_\eta=G^*R_\eta G
\]
is positive semidefinite and \(\ker K_\eta=\{e:Ge\in{\cal N}\}\). The true complete far fields for \(C\) and \(D\) agree at this one prescribed plane if and only if \(K_\eta=0\), equivalently if and only if \(\operatorname{tr}K_\eta=0\). The same conclusions hold for any \(\eta\ge0\) for which (1) is invertible and its shifted Robin form has negative index \(n+m\).

If \(\eta_0\) is sufficiently large then for \(t\ge0\)
\[
 R_{\eta_0+t}=R_{\eta_0}(I+tR_{\eta_0})^{-1},\qquad
 \lim_{\eta\to\infty}\eta K_\eta=G^*(I-\Pi_{\cal N})G,                  \tag{2}
\]
where \(\Pi_{\cal N}\) is the \(L^2(\Gamma)\)-orthogonal projection. The limit is an ordinary \(2\times2\) matrix limit. In particular the unscaled smallness of \(K_\eta\) as the test parameter increases is universal. The scaled limit measures the squared distance of each physical real conormal combination to the full shell conormal space.

When both walls are bodies of revolution about \(d\), every assertion holds upon working entirely in the rotation-invariant real sector, using only the corresponding shell counts and eigenspace. A smooth inner-wall normal velocity \(h\), positive when \(C\) expands into \(W\), at a fixed outer \(D\) gives the exact variation
\[
              K'_{\eta,ij}[h]=-\int_{\partial C}h\, b_i b_j,\qquad
              b_i=\partial_{\nu_C}v_{G e_i}.                               \tag{3}
\]
The derivative is taken wherever (1) stays invertible. At a double shell eigenvalue the three linearized constraints retaining that double eigenvalue are the integrals against the two inner shell eigenconormals' three quadratic products, as proved in the companion shape calculation. The outer boundary condition for the diagnostic is local even in a nonconvex or multiply connected shell.

## Proof

The shell is connected. For any point of \(W\) choose a path in the connected exterior of \(C\) from that point to infinity and stop upon first contact with \(\Gamma\). Every such path meets a connected tubular strip of \(W\) along \(\Gamma\), since \(C\Subset D\) and \(\Gamma\) is connected. The conormal map \(E\to{\cal N}\) is injective by boundary Cauchy uniqueness. The same reasoning and exterior connectedness show that \(G\) is injective. Indeed if a real quadrature had zero physical conormal, its exterior Dirichlet and Neumann data on \(\Gamma\) would vanish. Its standing-plane quadrature has nonzero oscillation along an unbounded line in the \(d\) direction whereas the scattered part decays.

Let \(X=\{v\in H^1(W;\mathbb R):v|_{\partial C}=0\}\), \(Z=H^1_0(W)\), and \(\gamma v=v|_\Gamma\). The shifted Robin form is
\[
             A_\eta(v,w)=\int_W(\nabla v\cdot\nabla w-k^2vw)
                            +\eta\int_\Gamma\gamma v\,\gamma w .
\]
For \(\eta\ge0\) it is Fredholm in the \(H^1\) scalar product: addition of a sufficiently large \(L^2(W)\) mass makes it coercive, and the mass term is compact in the energy space. On \(Z\) its restriction has negative index \(n\) and radical \(E\).

**The exact index for a finite parameter.** Write \(\lambda_j(\eta)\) for the unshifted eigenvalues with Dirichlet inner and Robin outer boundary, and \(\mu_j\) for those with full Dirichlet boundary. Min–max shows \(\lambda_j(\eta)\le\mu_j\) and monotonicity in \(\eta\). In fact \(\lambda_j(\eta)<\mu_j\) for every finite \(\eta\ge0\). If equality held, the span of the first \(j\) full Dirichlet modes would contain a nonzero vector orthogonal in mass to all Robin modes strictly below this value. Its Robin Rayleigh quotient is at most \(\mu_j\), because it has zero trace, and at least \(\lambda_j(\eta)\) by the orthogonality. It would be an eigenfunction of both boundary problems, with both Dirichlet and Robin trace zero on the open outer boundary. Cauchy uniqueness on connected \(W\) excludes this.

For each fixed \(j\), \(\lambda_j(\eta)\uparrow\mu_j\). For completeness, along \(\eta\to\infty\) take mass-orthonormal first \(j\) Robin eigenfunctions. Their energies are uniformly bounded by \(\mu_j\). Their outer traces tend to zero in \(L^2\) by the positive penalty. Subsequential weak \(H^1\) and strong \(L^2\) limits give \(j\) mass-orthonormal members of \(Z\), and weak lower semicontinuity on every linear combination bounds all their Dirichlet Rayleigh quotients by \(\lim\lambda_j(\eta)\). Min–max proves the claim. This argument applies to the present mixed inner/outer geometry directly. For higher-order asymptotics of the Robin-to-Dirichlet spectral limit see [Ognibene](https://arxiv.org/abs/2407.19505).

Consequently \(\lambda_{n+m+1}(\eta)>k^2\) once \(\eta\) is sufficiently large, while \(\lambda_{n+m}(\eta)<k^2\) if \(n+m>0\). The shifted form is then invertible and has negative index exactly \(n+m\). For real \(g\in L^2(\Gamma)\), solve \(A_\eta(v_g,w)=\int_\Gamma g\gamma w\). Symmetry and trace compactness \(H^1(W)\to L^2(\Gamma)\) give symmetry and compactness of \(R_\eta\).

**Positivity despite the interior resonance.** Every \(v_g\) is \(A_\eta\)-orthogonal to \(Z\). Its squared form equals \(\langle g,R_\eta g\rangle\). If this were negative, adjoin \(v_g\) to an \(n\)-dimensional negative space in \(Z\). These form a negative \((n+1)\)-space orthogonal to the \(m\)-dimensional totally isotropic subspace \(E\), since \(E\) is the radical of the restriction to \(Z\). If \(m=0\) this already exceeds the full negative index. If \(m>0\), the orthogonal complement of this finite negative block is nondegenerate with negative index \(m-1\), since the whole form is nondegenerate of index \(n+m\). In that complement a totally isotropic subspace injects under projection onto its negative spectral space: an element projecting to zero would lie in its positive space where a nonzero vector has strictly positive form. This contradicts \(\dim E=m\). Thus \(R_\eta\ge0\).

If \(R_\eta g=0\), \(v_g\) belongs to the full Dirichlet eigenspace and has conormal \(g\). Conversely taking a shell eigenfunction as \(v_g\) for its conormal at \(\Gamma\) gives \(R_\eta g=0\). This proves the kernel identity. For a positive bounded operator the vanishing of \(\langle h,R_\eta h\rangle\) is equivalent to \(R_\eta h=0\), proving the matrix statement.

If both physical conormals lie in \({\cal N}\), choose their real shell eigenfunctions. Their complex combination and \(U_D\) have the same zero outer trace and the same complex outer conormal with the agreed normal. Gluing produces a weak, hence smooth across \(\Gamma\), Helmholtz solution on the exterior of \(C\), sound-soft on its full wall and equal to the given exterior total of \(D\) outside \(D\). In particular its entire incident is exactly \(p\) and its scattered part satisfies the full Sommerfeld condition. Exterior Dirichlet uniqueness yields the claimed far-field equality. Conversely, equality of full far fields gives equality outside \(D\) by Rellich and unique continuation. The inner-obstacle field restricted to \(W\) then gives the two full shell eigenfunctions and matches the needed conormals.

For two parameters in (2), solving with outer input \(g\) at \(\eta_0+t\) solves the \(\eta_0\) problem with input \(g-t\gamma v\). The asserted resolvent formula follows by rearrangement and \(R_{\eta_0}\ge0\). The spectral theorem gives \(tR_{\eta_0}(I+tR_{\eta_0})^{-1}\to I-\Pi_{\cal N}\) strongly: its scalar multiplier is \(t\lambda/(1+t\lambda)\), bounded by one and converging to the indicator of \(\lambda>0\). Multiplication by \((t+\eta_0)/t\) preserves the limit. Applying the strong limit to the two fixed columns gives (2).

For (3) take a smooth graph deformation supported near \(\partial C\), and pull (1) to the fixed shell. The bounded inverse theorem gives smooth dependence. The Eulerian derivative \(v'_i\) solves Helmholtz, has inner trace \(-h b_i\), and satisfies \(\partial_\nu v'_i+\eta\gamma v'_i=0\) at the fixed \(\Gamma\). Green's identity with \(v_j\) gives \(\langle G e_j,\gamma v'_i\rangle=-\int_{\partial C}h b_i b_j\), as the shell normal at \(\partial C\) is \(-\nu_C\). These are exactly the entries of the matrix derivative.

For rotationally invariant geometry and axial incident, rotation commutes with all variational forms, the two exterior quadratures and the physical conormal. All compactness, min–max, inertia and matching arguments restrict to that sector. An invariant field satisfying the invariant-test variational equation satisfies the unrestricted equation by rotational averaging of any test function. Gluing again gives the same physical exterior solution.
